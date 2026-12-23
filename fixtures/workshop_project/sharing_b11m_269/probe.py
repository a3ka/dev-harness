#!/usr/bin/env python3
"""Run actual 054 cells and resolver under same-core contention; observe raw effects."""
import argparse
import ast
import json
import os
from pathlib import Path
import re
import shutil
import signal
import subprocess
import sys
import tempfile

import cases
import reference as ref
import stabs

HERE = Path(__file__).resolve().parent
STATS = re.compile(r'^b11([hm]): ok=(\d+) refused=(\d+) leak=(\d+) \(RACE_N=(\d+)(?:, мутант check-then-open)?\)$', re.M)
TRIAL = re.compile(r'^TRIAL269 (\d+) ([01])$', re.M)


class Missing(RuntimeError):
    pass


def require():
    for binary in ('bash', 'python3', 'git', 'jq', 'taskset', 'nice'):
        if shutil.which(binary) is None:
            raise Missing('runtime ' + binary)
    if not hasattr(os, 'sched_getaffinity') or not os.sched_getaffinity(0):
        raise Missing('cpu affinity')


def run_cell(source, cell, count, refusal=False):
    require()
    # Expected counts and classifications are fixed here BEFORE executing subject.
    expected_trials = [(str(i), '0' if cell == 'b11h' or not refusal else '1')
                       for i in range(1, count + 1)]
    with tempfile.TemporaryDirectory(prefix='race269-', dir=os.environ.get('TMPDIR')) as tmp:
        work = Path(tmp)
        runner = work / 'battery.sh'
        subject = work / 'profile_resolver.sh'
        subject.write_text(ref.blob(ref.RESOLVER))
        if refusal:
            subject.write_text('#!/usr/bin/env bash\nexit 1\n' + subject.read_text())
        observer = work / 'observer.jsonl'
        runner.write_text(ref.definitions(source) + '''
bash() {
  local capture269 status269
  capture269="$(command bash "$@" 2>&1)"; status269=$?
  printf '%s' "$capture269" | command jq -Rsc --argjson rc "$status269" '{rc:$rc, output:.}' >> "$RACE269_OBSERVER"
  printf '%s\\n' "$capture269"
  return "$status269"
}
mv() {
  command nice -n 19 python3 -c 'sum(range(100000000))'
  command nice -n 19 mv "$@"
}
for ((trial269=1; trial269 <= $3; trial269++)); do
  "cell_$4" "$2"
  rc269=$?
  printf 'TRIAL269 %d %d\\n' "$trial269" "$rc269" >&2
done
exit 0
''')
        syntax = subprocess.run(['bash', '-n', str(runner)], capture_output=True, text=True)
        if syntax.returncode:
            raise Missing('candidate syntax ' + syntax.stderr)
        cpu = str(min(os.sched_getaffinity(0)))
        burner = subprocess.Popen(['taskset', '-c', cpu, 'nice', '-n', '19',
            sys.executable, '-c', 'import os\nwhile os.times().user < 0.03: sum(range(20000))\nprint("READY", flush=True)\nwhile True: sum(range(20000))'],
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, start_new_session=True)
        try:
            # /proc is an independent witness that contention was actually applied.
            stat = Path('/proc') / str(burner.pid) / 'stat'
            before = 0
            if burner.stdout.readline() != b'READY\n':
                raise Missing('load startup')
            env = dict(os.environ, PYTHONDONTWRITEBYTECODE='1')
            env['RACE269_OBSERVER'] = str(observer)
            env.pop('BASH_ENV', None)
            proc = subprocess.Popen(['taskset', '-c', cpu, 'bash', str(runner), str(ref.ROOT),
                str(subject), str(count), cell], cwd=ref.ROOT, env=env,
                stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True, start_new_session=True)
            try:
                stdout, stderr = proc.communicate(timeout=3300)
            except BaseException:
                os.killpg(proc.pid, signal.SIGKILL)
                proc.communicate()
                raise
            after = int(stat.read_text().split()[13])
            if burner.poll() is not None or after <= before:
                raise Missing('load was not exercised')
        finally:
            os.killpg(burner.pid, signal.SIGKILL)
            burner.communicate()
        rows = [tuple(map(int, row[1:])) for row in STATS.findall(stderr)
                if row[0] == cell[-1]]
        trials = TRIAL.findall(stderr)
        if proc.returncode != 0 or len(rows) != count or len(trials) != count:
            raise Missing('cell did not execute: ' + stderr[-4000:])
        observed = [json.loads(line) for line in observer.read_text().splitlines()] if observer.exists() else []
        actual = []
        for start in range(0, len(observed), cases.RACE_N):
            counts = [0, 0, 0, cases.RACE_N]
            for record in observed[start:start + cases.RACE_N]:
                rc = record['rc']
                if rc not in (0, 1):
                    raise Missing('resolver crashed rc=' + str(rc))
                if rc == 1:
                    counts[1] += 1
                else:
                    rid = json.loads(record['output'])['repoId']['value']
                    if rid not in ('r_internal', 'r_external'):
                        raise Missing('resolver output domain')
                    counts[0 if rid == 'r_internal' else 2] += 1
            actual.append(tuple(counts))
        if len(observed) != count * cases.RACE_N or actual != rows:
            return False, {'reason': 'OBSERVER_MISMATCH', 'reported': rows, 'actual': actual,
                           'invocations': len(observed), 'samples': observed[:2], 'stderr': stderr}
        if any(n != cases.RACE_N or ok + refused + leak != n for ok, refused, leak, n in rows):
            return False, {'reason': 'RACE_N_OR_CENSUS', 'rows': rows, 'stderr': stderr}
        verdicts = [rc for _, rc in trials]
        if refusal:
            good = all(leak == 0 for _, _, leak, _ in rows) and trials == expected_trials
        elif cell == 'b11m':
            good = all(leak == cases.RACE_N for _, _, leak, _ in rows) and trials == expected_trials
        else:
            good = all(leak == 0 for _, _, leak, _ in rows) and trials == expected_trials
        return good, {'rows': rows, 'trials': trials, 'stdout': stdout, 'stderr': stderr,
                      'cpu': cpu, 'load_ticks': after - before, 'verdicts': verdicts,
                      'samples': observed[:2],
                      'zero_leak_runs': sum(leak == 0 for _, _, leak, _ in rows),
                      'runs': count, 'resolver_invocations': count * cases.RACE_N}


def preservation(source, repo):
    baseline = ref.blob(ref.BATTERY)
    oldhead, _, oldtail = ref.split_cell(baseline)
    head, cell, tail = ref.split_cell(source)
    # Narrow clean cutover: only the b11m body, not its dispatcher/cell list,
    # may change. Existing b11 readlink seam can be reused inline.
    errors = []
    if (head, tail) != (oldhead, oldtail):
        errors.append('OUTSIDE_B11M')
    if 'local RACE_N=128' not in cell:
        errors.append('RACE_N')
    for path in ('registry/ci-steps.tsv', 'package.json', 'fixtures/_krasnye_054.sh',
                 'fixtures/_krasnye_058.sh', 'fixtures/workshop_project/red_sharing_agentdb.sh'):
        if (repo / path).read_text() != ref.blob(path):
            errors.append(path)
    diff = subprocess.run(['git', '-C', str(repo), 'diff', '--no-ext-diff', ref.BASE, '--',
        ref.BATTERY, 'registry/ci-steps.tsv', 'package.json', 'fixtures/_krasnye_054.sh',
        'fixtures/_krasnye_058.sh', 'fixtures/workshop_project/red_sharing_agentdb.sh'],
        capture_output=True, text=True)
    if diff.returncode:
        raise Missing('git diff ' + diff.stderr)
    return not errors, {'errors': errors, 'git_diff': diff.stdout}


def execute(source, name, repo, count):
    if name == 'preservation':
        return preservation(source, repo)
    if name == 'threshold':
        return run_cell(source, 'b11m', 1, refusal=True)
    return run_cell(source, 'b11h' if name == 'honest-load' else 'b11m', count)


def report(source, names, repo, count):
    failed = []
    for name in names:
        good, result = execute(source, name, repo, count)
        print(('GREEN ' if good else 'RED ') + name + (' OBSERVED' if good else ' DETERMINISM'), flush=True)
        print(json.dumps({'case': name, 'observation': result}, ensure_ascii=False), flush=True)
        if not good:
            failed.append(name)
    print('CELLS', len(names), 'FAILURES', len(failed), flush=True)
    return failed




def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--repo', type=Path)
    mode.add_argument('--model', action='store_true')
    mode.add_argument('--stabs', action='store_true')
    mode.add_argument('--catalog', action='store_true')
    mode.add_argument('--sintaksis', action='store_true')
    mode.add_argument('--measure-baseline', action='store_true')
    parser.add_argument('--case', choices=cases.CELLS)
    parser.add_argument('--before-implementation', action='store_true')
    args = parser.parse_args()
    if args.catalog:
        assert len(cases.CELLS) == len(set(cases.CELLS)) and cases.K >= 200
        assert all(c in cases.CELLS and n in cases.CELLS for _, c, n in cases.LINKS)
        print(json.dumps({'cells': cases.CELLS, 'links': cases.LINKS, 'K': cases.K, 'RACE_N': cases.RACE_N}))
        return 0
    if args.sintaksis:
        for path in HERE.glob('*.py'):
            ast.parse(path.read_text(), str(path))
        for path in HERE.glob('*.sh'):
            subprocess.run(['bash', str(ref.ROOT / 'scripts/validate_std.sh'), 'bash', str(path)], check=True)
        print('SYNTAX_FILES', len(list(HERE.glob('*.py'))) + len(list(HERE.glob('*.sh'))))
        return 0
    if args.stabs:
        return stabs.run(execute)
    repo = args.repo.resolve() if args.repo else ref.ROOT
    source = (repo / ref.BATTERY).read_text() if args.repo else ref.blob(ref.BATTERY)
    if args.model:
        source = ref.model(source)
    if args.measure_baseline:
        _, result = run_cell(source, 'b11m', cases.BATCHES)
        print(json.dumps(result, ensure_ascii=False))
        return 0
    names = (args.case,) if args.case else cases.CELLS
    failed = report(source, names, repo, cases.BATCHES)
    if args.before_implementation:
        return int(set(failed) != cases.BEFORE_RED)
    return int(bool(failed))


if __name__ == '__main__':
    def interrupted(signum, _frame):
        raise Missing('observer interrupted signal=' + str(signum))

    signal.signal(signal.SIGTERM, interrupted)
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
