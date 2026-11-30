"""Calendar inputs have literal date oracles; the public subject sees a fixed UTC clock."""
from pathlib import Path
import shutil
import tempfile

from regressions import notice_rows

SEED_TODAY = '2026-11-30'
CALENDAR_TODAY = '2027-01-10'
SCRIPT = 'scripts/make_task.sh'


def ledger_text(ledger):
    return '\t'.join(ledger[0]) + '\n' + ''.join(
        '\t'.join(row.values()) + '\n' for row in ledger)


def fixed_clock(base, env, today=SEED_TODAY):
    # Only the clock is replaced, not Bash, Git, the parsers or public doors.
    # GNU date still parses/formats/calculates; -u remains observable (local TZ
    # is deliberately a different calendar date at the fixed instant).
    clock = Path(base) / ('clock-' + today)
    clock.mkdir(exist_ok=True)
    date = clock / 'date'
    date.write_text('''#!/usr/bin/env bash
set -euo pipefail
args=()
explicit=0
while [ "$#" -gt 0 ]; do
  case "$1" in
    -d|--date)
      explicit=1
      value="$2"
      case "$value" in
        now|today) value="$NOTICE_FIXTURE_T 00:30:00 UTC" ;;
        yesterday) value="$NOTICE_FIXTURE_T 00:30:00 UTC -1 day" ;;
        tomorrow) value="$NOTICE_FIXTURE_T 00:30:00 UTC +1 day" ;;
        *[0-9][0-9][0-9][0-9]-[0-9][0-9]-[0-9][0-9]*) ;;
        *) value="$NOTICE_FIXTURE_T 00:30:00 UTC $value" ;;
      esac
      args+=("$1" "$value")
      shift 2 ;;
    --date=*|-r|--reference|--reference=*|--version|--help)
      explicit=1; args+=("$1"); shift ;;
    *) args+=("$1"); shift ;;
  esac
done
if [ "$explicit" -eq 0 ]; then
  args+=("--date=$NOTICE_FIXTURE_T 00:30:00 UTC")
fi
exec /usr/bin/date "${args[@]}"
''', encoding='utf-8')
    date.chmod(0o755)
    return dict(env, PATH=str(clock) + ':' + env.get('PATH', '/usr/bin:/bin'),
                NOTICE_FIXTURE_T=today, TZ='Pacific/Honolulu')


def calendar_cases(ledger, emit):
    # The worked example crosses the year boundary. Never derive expected
    # inclusion with the reference implementation's calendar predicate.
    rows = tuple(dict(ledger[0], record_id=str(i), date=date, change='calendar ' + str(i))
                 for i, date in enumerate(('2027-01-10', '2026-12-11',
                                           '2026-12-12', '2027-01-11'), 1))
    today, old, lower, future = rows
    unrelated = dict(today, record_id='5', affected_scripts='scripts/zamok_predmeta.sh')
    rows += (unrelated,)
    for label, selected, expected, legacy, used, ledger_state, mutant in (
        ('T-29 included', (lower,), emit(lower), None, {SCRIPT}, 'valid', 'exclude_lower'),
        ('T included', (today,), emit(today), None, {SCRIPT}, 'valid', 'exclude_today'),
        ('T-30 excluded', (old,), '', None, {SCRIPT}, 'valid', 'include_too_old'),
        ('T+1 excluded', (future,), '', None, {SCRIPT}, 'valid', 'include_future'),
        ('other mechanism', (unrelated,), '', None, {SCRIPT}, 'valid', 'all_projects'),
        ('ledger order', rows, emit(today) + '\n' + emit(lower), None, {SCRIPT}, 'valid', 'sort_dates'),
        ('legacy absent', rows, emit(today) + '\n' + emit(lower), None, {SCRIPT}, 'valid', 'require_ack'),
        ('legacy arbitrary', rows, emit(today) + '\n' + emit(lower), 'foreign\nnot an ack', {SCRIPT}, 'valid', 'validate_ack'),
        ('legacy cursor ignored', rows, emit(today) + '\n' + emit(lower), '999999', {SCRIPT}, 'valid', 'legacy_cursor'),
        ('invalid local usage', rows, 'NOTICE_USAGE_INVALID', None, 'malformed', 'valid', 'accept_bad_usage'),
        ('invalid ledger', rows, 'NOTICE_LEDGER_INVALID', None, {SCRIPT}, 'malformed', 'accept_bad_ledger'),
    ):
        rc = 1 if label.startswith('invalid ') else 0
        yield ('CALENDAR ' + label,
               dict(stage='brief', ledger=selected, used=used, acknowledged=legacy,
                    registered=False, today=CALENDAR_TODAY, ledger_state=ledger_state),
               (rc, expected), mutant)


def live_calendar_cases(root, World, require, ledger, emit, invoke, failures):
    cases = tuple(calendar_cases(ledger, emit))
    with tempfile.TemporaryDirectory(prefix='fixture-168-calendar-') as tmp:
        base = Path(tmp)
        station = base / 'installed-station'
        shutil.copytree(root / 'scripts', station / 'scripts')
        shutil.copytree(root / 'registry', station / 'registry')
        (station / 'registry/project-mechanisms.tsv').write_text('projectId\tscript\n', encoding='utf-8')
        for number, (label, inputs, expected, _) in enumerate(cases):
            world = World(base, f'calendar-{number}')
            world.put('.harness/registry/trace.tsv',
                      'architect\topenai-codex/gpt-6-sol\tdenied\n'
                      'orchestrator\topenai-codex/gpt-6-sol\tdenied\n')
            content = ledger_text(inputs['ledger'])
            if inputs['ledger_state'] == 'malformed':
                content += 'incomplete\trow\n'
            (station / 'registry/mechanism-changes.tsv').write_text(content, encoding='utf-8')
            world.put('.harness/registry/mechanisms.tsv',
                      'broken local file\n' if inputs['used'] == 'malformed' else 'script\n' + SCRIPT + '\n')
            # Keep HEALTH invariant while the legacy file is added/removed.
            world.put('.gitignore', '.harness/registry/mechanism-notices.ack\n')
            if inputs['acknowledged'] is not None:
                world.put('.harness/registry/mechanism-notices.ack', inputs['acknowledged'] + '\n')
            require(world.git('add', '-A'), label + ' stage')
            require(world.git('commit', '-qm', 'calendar inputs'), label + ' commit')
            env = fixed_clock(base, dict(world.env, HARNESS_PROJECT_LAYER_ROOT=str(world.main)),
                              inputs['today'])
            clock = invoke('date', '-u', '+%F', env=env)
            if clock.returncode or clock.stdout != inputs['today'] + '\n':
                raise RuntimeError('fixed UTC clock is not available: ' + repr(clock))
            before = world.foreign_snapshot()
            refs = require(world.git('show-ref'), label + ' refs')
            command = ('bash', station / 'scripts/make_task.sh', '--repo', world.main,
                       '--role', 'orchestrator', '--kind', 'brief')
            result = invoke(*command, env=env)
            if world.foreign_snapshot() != before:
                failures.append(label + ' MUTATED_PROJECT_FIRST')
            if expected[0]:
                good = (result.returncode == expected[0] and not result.stdout
                        and any(line == expected[1] or line.startswith(expected[1] + ':')
                                for line in result.stderr.splitlines()))
            else:
                good = result.returncode == 0 and notice_rows(result.stdout) == expected[1]
                repeat = invoke(*command, env=env)
                good = good and (repeat.returncode, repeat.stdout, repeat.stderr) == (
                    result.returncode, result.stdout, result.stderr)
                if world.foreign_snapshot() != before:
                    failures.append(label + ' MUTATED_PROJECT_REPEAT')
                # Same project, same clock, same sources; legacy files are the
                # sole changed input, and full public output must be identical.
                if label.startswith('CALENDAR legacy ') and inputs['acknowledged'] is not None:
                    without = world.main / '.harness/registry/mechanism-notices.ack'
                    without.unlink()
                    before_absent = world.foreign_snapshot()
                    absent = invoke(*command, env=env)
                    good = good and (absent.returncode, absent.stdout, absent.stderr) == (
                        result.returncode, result.stdout, result.stderr)
                    if world.foreign_snapshot() != before_absent:
                        failures.append(label + ' MUTATED_PROJECT_WITHOUT_ACK')
                    # Restore exactly the input before comparing the snapshot.
                    world.put('.harness/registry/mechanism-notices.ack', inputs['acknowledged'] + '\n')
            if world.foreign_snapshot() != before or require(world.git('show-ref'), label + ' final refs') != refs:
                failures.append(label + ' MUTATED_PROJECT')
            if good:
                print(label + ' ok rc=' + str(result.returncode))
            else:
                failures.append(f'{label} KRASNO: rc={result.returncode} stdout={result.stdout!r} '
                                f'stderr={result.stderr!r} expected={expected!r}')
