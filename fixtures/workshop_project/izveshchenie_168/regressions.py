"""Rev168 Б-1/Б-2: shared case inputs, literal oracles, and real public doors."""
from pathlib import Path
import shutil
import tempfile


USED = 'scripts/make_task.sh'
UNUSED = 'scripts/notice_unconsumed.sh'
BRANCHES = ('wip/int-999/architect', 'fix/notice-168')


def regression_cases():
    for writer in ('land_agent', 'land_project'):
        for branch in BRANCHES:
            yield (f'{writer} unused {branch}',
                   dict(stage=writer, used={USED}, acknowledged='0', changed=(UNUSED,),
                        contract='168', branch=branch), (0, ''), 'eager_contract')
            # Same branch shape, with one determinate frozen subject. Historical
            # records 161/166 must not authorize this contract's used-path change.
            yield (f'{writer} used missing {branch}',
                   dict(stage=writer, used={USED}, acknowledged='0', changed=(USED,),
                        contract='168', branch=branch),
                   (1, 'MECHANISM_NOTICE_MISSING:' + USED), 'skip_used')
    yield ('BRIEF registered missing usage ack',
           dict(stage='brief', used=None, acknowledged=None, registered=True),
           (1, 'MECHANISM_USAGE_DRIFT'), 'registered_silence')
    yield ('BRIEF unregistered missing usage ack',
           dict(stage='brief', used=None, acknowledged=None),
           (0, ''), 'require_toy_usage')
    yield ('BRIEF registered valid usage ack',
           dict(stage='brief', used={USED}, acknowledged='3', registered=True),
           (0, ''), 'reject_registered')


def notice_rows(output):
    lines = output.splitlines()
    if lines.count('=== NOTICES ===') != 1 or lines.count('=== END NOTICES ===') != 1:
        return None
    start, end = lines.index('=== NOTICES ==='), lines.index('=== END NOTICES ===')
    return '\n'.join(lines[start + 1:end]) if end > start else None


def real_regressions(root, World, require, ledger, invoke, failures):
    # Snapshot all expectations before any subject runs. Production is copied
    # unchanged; only the station's input data differs in this disposable world.
    cases = tuple(regression_cases())
    ledger_text = '\t'.join(ledger[0]) + '\n' + ''.join(
        '\t'.join(row.values()) + '\n' for row in ledger)
    with tempfile.TemporaryDirectory(prefix='fixture-168-review-') as tmp:
        base = Path(tmp)
        station = base / 'installed-station'
        shutil.copytree(root / 'scripts', station / 'scripts')
        shutil.copytree(root / 'registry', station / 'registry')
        (station / 'registry/mechanism-changes.tsv').write_text(ledger_text, encoding='utf-8')
        for index, (label, inputs, expected, _) in enumerate(cases):
            world = World(base, f'notice-review-{index}')
            env = dict(world.env, HARNESS_PROJECT_LAYER_ROOT=str(world.main))
            index_text = 'projectId\tscript\n'
            if inputs.get('registered'):
                index_text += f'notice-review-{index}\t{USED}\n'
            elif inputs['stage'] != 'brief':
                index_text += f'other-registered-project\t{USED}\n'
            (station / 'registry/project-mechanisms.tsv').write_text(index_text, encoding='utf-8')
            if inputs['used'] is not None:
                world.put('.harness/registry/mechanisms.tsv', 'script\n' + USED + '\n')
                world.put('.harness/registry/mechanism-notices.ack', inputs['acknowledged'] + '\n')
            world.put('.harness/registry/trace.tsv',
                      'architect\topenai-codex/gpt-6-sol\tdenied\n'
                      'orchestrator\topenai-codex/gpt-6-sol\tdenied\n')
            if inputs['stage'] == 'brief':
                require(world.git('add', '-A'), label + ' stage')
                require(world.git('commit', '-qm', 'brief fixture inputs'), label + ' commit')
                before = world.foreign_snapshot()
                result = invoke('bash', station / 'scripts/make_task.sh', '--repo', world.main,
                                '--role', 'orchestrator', '--kind', 'brief', env=env)
                if expected[0]:
                    # Both names are permitted by §1/Rev168: drift or a named
                    # invalid-usage refusal. A different gate cannot count.
                    reasons = {line.partition(':')[0] for line in result.stderr.splitlines()}
                    good = (result.returncode == 1 and not result.stdout and
                            bool(reasons & {'MECHANISM_USAGE_DRIFT', 'NOTICE_USAGE_INVALID'}))
                else:
                    good = result.returncode == 0 and notice_rows(result.stdout) == expected[1]
                if world.foreign_snapshot() != before:
                    failures.append(label + ' MUTATED_PROJECT')
            else:
                script = inputs['changed'][0]
                branch = inputs['branch']
                world.put(script, '#!/bin/sh\nprintf baseline\n')
                world.put('.harness/verdicts/review/notice.md', 'accept\n')
                # Multiple frozen subjects expose Б-1 on the unused path;
                # the used twin keeps one determinate subject on the SAME branch.
                subjects = ('168', '169') if not expected[0] else ('168',)
                for number in subjects:
                    world.put(f'.harness/contracts/{number}-notice.md',
                              f'# Contract {number}\nЗОНА architect: scripts/\n')
                if inputs['stage'] == 'land_agent':
                    world.put('registry/project-mechanisms.tsv', index_text)
                    world.put('registry/mechanism-changes.tsv', ledger_text)
                require(world.git('add', '-A'), label + ' stage')
                require(world.git('commit', '-qm', 'land fixture inputs'), label + ' commit')
                for number in subjects:
                    require(world.git('tag', '-a', f'frozen/contracts/{number}/1',
                                      '-m', 'fixture frozen'), label + ' freeze')
                candidate = base / f'candidate-{index}'
                require(world.git('worktree', 'add', '-q', '-b', branch, candidate), label + ' worktree')
                content = '#!/bin/sh\nprintf changed\n'
                (candidate / script).write_text(content, encoding='utf-8')
                require(world.git('add', '-A', where=candidate), label + ' candidate stage')
                require(world.git('commit', '-qm', 'change shared script', where=candidate),
                        label + ' candidate commit')
                tip = require(world.git('rev-parse', 'HEAD', where=candidate), label + ' tip').strip()
                before = world.foreign_snapshot()
                tags = require(world.git('show-ref', '--tags'), label + ' tags')
                if inputs['stage'] == 'land_agent':
                    result = invoke('bash', root / 'scripts/land_agent.sh', '--root', world.main,
                                    '--branch', branch, '--worktree', candidate, env=env)
                else:
                    result = invoke('bash', station / 'scripts/land_project.sh', '--repo', world.main,
                                    '--branch', branch, env=env)
                if expected[0]:
                    good = (result.returncode == 1 and any(
                        line == expected[1] or line.startswith(expected[1] + ' ')
                        for line in (result.stdout + result.stderr).splitlines()))
                    if world.foreign_snapshot() != before:
                        failures.append(label + ' MUTATED_PROJECT')
                else:
                    parents = require(world.git('rev-list', '--parents', '-n', '1', 'HEAD'),
                                      label + ' merge parents').split()
                    identity = require(world.git('log', '-1', '--format=%an:%cn'), label + ' identity').strip()
                    good = (result.returncode == 0 and len(parents) == 3 and parents[2] == tip
                            and identity == 'orchestrator:orchestrator'
                            and (world.main / script).read_text(encoding='utf-8') == content)
                    if inputs['stage'] == 'land_agent':
                        good = good and any(line.startswith('LANDED main=')
                                            for line in result.stdout.splitlines())
                if require(world.git('show-ref', '--tags'), label + ' final tags') != tags:
                    failures.append(label + ' MUTATED_TAGS')
            if good:
                print(f'{label} ok rc={result.returncode}' +
                      (' LANDED' if inputs['stage'] != 'brief' and expected[0] == 0 else ''))
            else:
                failures.append(f'{label} KRASNO: rc={result.returncode} '
                                f'stdout={result.stdout[:180]!r} stderr={result.stderr[:220]!r} '
                                f'expected={expected!r}')
