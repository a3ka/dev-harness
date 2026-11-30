"""168 v2: registered usage comes from the station; public doors, real Git."""
from pathlib import Path
import shutil
import tempfile

from regressions import notice_rows

SCRIPT = 'scripts/make_task.sh'
HEADER = 'projectId\tscript\n'
INDEX_STATES = {'header-only': HEADER, 'absent': None, 'zero-byte': '',
                'malformed': HEADER + 'registered\tnot-a-script\n'}


def index_cases(ledger, emit):
    pending = '\n'.join(emit(row) for row in ledger[:2])
    for suffix, ack, local, expected, mutant in (
        ('missing usage ack', None, None, (1, 'NOTICE_ACK_INVALID'), 'registered_silence'),
        ('ack zero no usage', '0', None, (0, pending), 'require_registered_usage'),
        ('ack latest no usage', '3', None, (0, ''), 'require_registered_usage'),
        ('foreign local usage', '0', {'scripts/zamok_predmeta.sh'}, (0, pending), 'local_usage_source'),
        ('malformed local usage', '0', 'malformed', (0, pending), 'validate_registered_usage'),
        ('invalid ack no usage', 'invalid', None, (1, 'NOTICE_ACK_INVALID'), 'registered_silence'),
        ('missing ack valid usage', None, {SCRIPT}, (1, 'NOTICE_ACK_INVALID'), 'registered_ack_default'),
    ):
        yield ('BRIEF registered ' + suffix,
               dict(stage='brief', used={SCRIPT}, acknowledged=ack, registered=True,
                    local_used=local), expected, mutant)
    for stage in ('station_land', 'station_done'):
        for state in INDEX_STATES:
            yield (stage + ' index ' + state,
                   dict(stage=stage, used=set(), acknowledged='0', changed=(SCRIPT,),
                        contract='168', index_state=state),
                   (0, '') if state == 'header-only' else (2, 'NOT_IMPLEMENTED'),
                   'reject_explicit_zero' if state == 'header-only' else 'accept_' + state)
    yield ('LAND registered no local usage missing record',
           dict(stage='land_project', used={SCRIPT}, acknowledged='0', changed=(SCRIPT,),
                contract='168', registered=True, local_used=None),
           (1, 'MECHANISM_NOTICE_MISSING:' + SCRIPT), 'skip_registered_land')


def live_index_cases(root, World, require, ledger, emit, invoke, failures):
    cases = tuple(index_cases(ledger, emit))  # independent literal oracles in memory
    ledger_text = '\t'.join(ledger[0]) + '\n' + ''.join(
        '\t'.join(row.values()) + '\n' for row in ledger)
    with tempfile.TemporaryDirectory(prefix='fixture-168-index-') as tmp:
        base = Path(tmp)
        station = base / 'installed-station'
        shutil.copytree(root / 'scripts', station / 'scripts')
        shutil.copytree(root / 'registry', station / 'registry')
        (station / 'registry/mechanism-changes.tsv').write_text(ledger_text, encoding='utf-8')
        for number, (label, inputs, expected, _) in enumerate(cases):
            world = World(base, f'index-project-{number}')
            env = dict(world.env, HARNESS_PROJECT_LAYER_ROOT=str(world.main))
            stage = inputs['stage']
            index = HEADER + f'index-project-{number}\t{SCRIPT}\nother-project\tscripts/zamok_predmeta.sh\n'
            if stage.startswith('station_'):
                index = INDEX_STATES[inputs['index_state']]
                world.put('registry/mechanism-changes.tsv', ledger_text)
                if index is not None:
                    world.put('registry/project-mechanisms.tsv', index)
            else:
                (station / 'registry/project-mechanisms.tsv').write_text(index, encoding='utf-8')
                local = inputs.get('local_used')
                if local is not None:
                    content = 'broken local file\n' if local == 'malformed' else 'script\n' + '\n'.join(sorted(local)) + '\n'
                    world.put('.harness/registry/mechanisms.tsv', content)
                ack = inputs['acknowledged']
                if ack is not None:
                    world.put('.harness/registry/mechanism-notices.ack', ack + '\n')
            world.put('.harness/registry/trace.tsv',
                      'architect\topenai-codex/gpt-6-sol\tdenied\n'
                      'orchestrator\topenai-codex/gpt-6-sol\tdenied\n')
            if stage == 'brief':
                require(world.git('add', '-A'), label + ' stage')
                require(world.git('commit', '-qm', 'brief index fixture'), label + ' commit')
                before = world.foreign_snapshot()
                tags = require(world.git('show-ref'), label + ' refs')
                result = invoke('bash', station / 'scripts/make_task.sh', '--repo', world.main,
                                '--role', 'orchestrator', '--kind', 'brief', env=env)
                if expected[0]:
                    good = (result.returncode == expected[0] and not result.stdout
                            and diagnostic(result, expected[1]))
                else:
                    good = (result.returncode == 0 and notice_rows(result.stdout) == expected[1])
                if world.foreign_snapshot() != before or require(world.git('show-ref'), label + ' final refs') != tags:
                    failures.append(label + ' MUTATED_PROJECT')
            else:
                target = '.harness/contracts/168-index-notice.md'
                world.put(target,
                          '# Contract 168\nКЛАСС РИСКА: обычный\nПРОДУКТ: станция\n'
                          'ЗОНА architect: scripts/\nПРОВОДКА:\n'
                          '- role=roles/notice.md «Fixture notice norm.»\n')
                world.put('roles/notice.md', '# Fixture role\nFixture notice norm.\n')
                world.put(SCRIPT, '#!/bin/sh\nprintf baseline\n')
                # Existing consumer gate prerequisites, unchanged before F.
                for writer, reader in (('freeze_contract.sh', 'reader.sh'),
                                       ('lib_registry.sh', 'spawner.sh'),
                                       ('done_contract.sh', 'speccer.sh')):
                    world.put('scripts/' + writer, '#!/bin/sh\nexit 0\n')
                    world.put('scripts/' + reader, '#!/bin/sh\nexit 0\n')
                    world.put('scripts/consumers.d/' + writer + '__' + reader.replace('.', '_') + '.tsv',
                              'scripts/' + writer + '\tscripts/' + reader + '\n')
                world.put('.harness/verdicts/review/land.md', 'accept\n')
                require(world.git('add', '-A'), label + ' baseline stage')
                require(world.git('commit', '-qm', 'publication fixture before freeze'), label + ' baseline')
                require(world.git('tag', '-a', 'frozen/contracts/168/1', '-m', 'fixture frozen'), label + ' freeze')
                branch = 'wip/168/architect'
                if stage == 'station_done':
                    world.put(SCRIPT, '#!/bin/sh\nprintf changed\n')
                    require(world.git('add', '-A'), label + ' implementation stage')
                    require(world.git('commit', '-qm', 'implementation'), label + ' implementation')
                    obj = require(world.git('rev-parse', 'HEAD'), label + ' object').strip()
                    world.put('.harness/verdicts/review/contracts-168-impl-v1.md', f'accept\nOBJECT={obj}\n')
                    require(world.git('add', '-A'), label + ' review stage')
                    require(world.git('commit', '-qm', 'review implementation'), label + ' review')
                    command = ('bash', root / 'scripts/done_contract.sh', target, 'fixture note', world.main)
                else:
                    candidate = base / f'index-candidate-{number}'
                    require(world.git('worktree', 'add', '-q', '-b', branch, candidate), label + ' worktree')
                    (candidate / SCRIPT).write_text('#!/bin/sh\nprintf changed\n', encoding='utf-8')
                    require(world.git('add', '-A', where=candidate), label + ' candidate stage')
                    require(world.git('commit', '-qm', 'candidate implementation', where=candidate), label + ' candidate')
                    candidate_tip = require(world.git('rev-parse', 'HEAD', where=candidate), label + ' candidate tip').strip()
                    command = (('bash', root / 'scripts/land_agent.sh', '--root', world.main,
                                '--branch', branch, '--worktree', candidate)
                               if stage == 'station_land' else
                               ('bash', station / 'scripts/land_project.sh', '--repo', world.main,
                                '--branch', branch))
                before = world.foreign_snapshot()
                refs = require(world.git('show-ref'), label + ' refs')
                result = invoke(*command, env=env)
                if expected[0]:
                    good = result.returncode == expected[0] and diagnostic(result, expected[1])
                    if world.foreign_snapshot() != before or require(world.git('show-ref'), label + ' final refs') != refs:
                        failures.append(label + ' MUTATED_GIT')
                elif stage == 'station_done':
                    done_tip = world.git('rev-parse', '--verify', 'refs/tags/done/contracts/168/1^{commit}')
                    good = (result.returncode == 0 and done_tip.returncode == 0
                            and done_tip.stdout == before[0][0]
                            and world.foreign_snapshot() == before)
                else:
                    parents = require(world.git('rev-list', '--parents', '-n', '1', 'HEAD'), label + ' parents').split()
                    identity = require(world.git('log', '-1', '--format=%an:%cn'), label + ' identity').strip()
                    good = (result.returncode == 0 and len(parents) == 3 and parents[2] == candidate_tip
                            and identity == 'orchestrator:orchestrator'
                            and (world.main / SCRIPT).read_text(encoding='utf-8') == '#!/bin/sh\nprintf changed\n')
            if good:
                print(f'{label} ok rc={result.returncode}')
            else:
                failures.append(f'{label} KRASNO: rc={result.returncode} stdout={result.stdout!r} '
                                f'stderr={result.stderr!r} expected={expected!r}')


def diagnostic(result, wanted):
    return any(line == wanted or line.startswith(wanted + ':') or line.startswith(wanted + ' ')
               for line in (result.stdout + result.stderr).splitlines())
