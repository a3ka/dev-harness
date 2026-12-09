#!/usr/bin/env python3
"""Public CLIs; independent Git worlds; expected effects captured before execution."""
import argparse
import io
import json
import os
from pathlib import Path
import shutil
import select
import signal
import subprocess
import sys
import tarfile
import tempfile
import time

sys.dont_write_bytecode = True
import model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DOC = json.loads((HERE / 'source.json').read_text())


def env():
    out = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'HARNESS_', 'ORCH_', 'S136_', 'SHIM_', 'METERING_'))}
    out.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
               GIT_AUTHOR_NAME='architect', GIT_AUTHOR_EMAIL='architect@dev-harness.local',
               GIT_COMMITTER_NAME='architect', GIT_COMMITTER_EMAIL='architect@dev-harness.local',
               PYTHONDONTWRITEBYTECODE='1')
    return out


def run(args, cwd=None, environment=None, timeout=90):
    return subprocess.run([str(a) for a in args], cwd=cwd, env=environment or env(),
                          capture_output=True, timeout=timeout)


def checked(args, cwd=None, environment=None):
    p = run(args, cwd, environment)
    if p.returncode:
        raise RuntimeError('WORLD_COMMAND ' + repr(args) + ' ' + p.stderr.decode()[-1500:])
    return p.stdout


def put(path, text, executable=False):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)
    if executable:
        path.chmod(0o755)


def install(base):
    data = checked(['git', '-C', ROOT, 'archive', DOC['base']])
    tools = base / 'installation'
    tools.mkdir()
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        archive.extractall(tools, filter='data')
    return tools


def set_files(tools, files):
    for key, text in files.items():
        put(tools / key, text, key != 'roles/orchestrator.md')
    checked(['node', tools / 'scripts/gen-harness.ts', '--into', tools / '.omp/agents'])


def git(root, *args):
    return checked(['git', '-C', root, '-c', 'core.hooksPath=/dev/null', *args])


def trace_case(base, tools, name):
    project = base / 'project'
    project.mkdir()
    git(project, 'init', '-q', '-b', 'main')
    put(project / 'README.md', 'independent project\n')
    git(project, 'add', '.')
    git(project, 'commit', '-qm', 'world')
    git(project, 'remote', 'add', 'origin', 'https://github.com/probe/project.git')
    expected_model = json.loads((tools / 'config/agent_models.json').read_text())
    tier = expected_model['roles']['orchestrator']
    expected = 'orchestrator\t' + expected_model['models'][expected_model['tiers'][tier]['model'][1:]] + '\tallowed\n'
    trace = project / '.harness/registry/trace.tsv'
    if name != 'trace-missing':
        put(trace, expected if name == 'trace-same' else 'orchestrator\tx/другая-модель\tallowed\n')
    if name == 'trace-bad-config':
        (tools / 'config/agent_models.json').rename(tools / 'config/agent_models.saved')
    stub = base / 'launcher'
    put(stub, '#!/bin/sh\nprintf "%s\\0" "$@" > "$SHM_ARGV"\n', True)
    put(base / 'bin/omp', '#!/bin/sh\nprintf "omp/v10\\n"\n', True)
    put(base / 'home/.config/dev-harness/secrets.env', 'METERING_PROXY_TOKEN=synthetic-244-token\n')
    environment = env()
    environment.update(HOME=str(base / 'home'), PATH=str(base / 'bin') + ':' + environment['PATH'],
                       S136_PSTATE_BASE=str(base / 'state'), S136_WORKSHOP=str(stub),
                       SHM_ARGV=str(base / 'argv'), HARNESS_PROJECT_LAYER_ROOT=str(project))
    before = git(project, 'rev-parse', 'HEAD')
    p = run(['bash', tools / 'scripts/connect_project.sh', project], base, environment)
    if name == 'trace-bad-config':
        (tools / 'config/agent_models.saved').rename(tools / 'config/agent_models.json')
        return p.returncode == 1 and b'trassa-net-konfiga' in p.stderr and not (base / 'argv').exists()
    argv = (base / 'argv').read_bytes().split(b'\0')[:-1] if (base / 'argv').exists() else []
    launched = len(argv) == 4 and argv[:3] == [b'--yolo', str(project).encode(), b'--'] and bool(argv[3])
    event = any(line.startswith('ИНФО trace-model:') for line in p.stderr.decode().splitlines())
    record = any(line.startswith('ИНФО trace-model:') and 'orchestrator\tx/другая-модель\tallowed' in line
                 for line in p.stderr.decode().splitlines())
    ok = p.returncode == 0 and launched and trace.read_text() == expected and git(project, 'rev-parse', 'HEAD') == before
    ok = ok and (event and record if name == 'trace-other' else not event)
    if not ok:
        print('OBSERVED', name, 'rc', p.returncode, p.stderr.decode()[-500:].replace('\n', '|'))
    return ok


def session_case(base, tools, name):
    station, home, project = base / 'station', base / 'home', base / 'project'
    if name == 'session-dom':
        home = station / 'project-home'
    ma, pa = station / '.omp/profiles/dev/agent', home / '.omp/profiles/dev/agent'
    ma.mkdir(parents=True)
    pa.mkdir(parents=True)
    project.mkdir()
    for f in ('config.yml', 'models.db', 'skill-descriptions.db', 'agent.db'):
        put(ma / f, 'independent-' + f + '\n')
        if f != 'agent.db':
            shutil.copyfile(ma / f, pa / f)
    (pa / 'agent.db').symlink_to(ma / 'agent.db')
    shutil.copytree(tools / '.omp/agents', pa / 'agents')
    prompt = checked(['node', tools / 'scripts/gen-harness.ts', '--prompt', 'orchestrator']).decode()
    rules = checked(['node', tools / 'scripts/gen-harness.ts', '--agents-rules', tools / 'AGENTS.md']).decode()
    put(base / 'main.prompt', prompt + rules)
    put(base / 'project.prompt', prompt + rules + '\nproject-only\n')
    policy = tools / '.omp/config.yml'
    station_cwd = tools
    if name == 'session-installation':
        station_cwd = base / 'new-station'
        put(station_cwd / '.omp/config.yml', 'new policy\n')
        put(station_cwd / '.omp/agents/stale.md', 'new station role\n')
        put(station_cwd / '.omp/extensions/new.ts', '//new\n')
        put(base / 'main.prompt', 'new station rules\n')
    extensions = sorted((tools / '.omp/extensions').glob('*.ts'))
    model_id = 'toy/new' if name in ('session-model', 'session-both') else 'toy/old'
    if name in ('session-cache', 'session-both'):
        put(pa / 'models.db', 'different cache\n')
    if name == 'session-cache-link':
        (pa / 'models.db').unlink()
        (pa / 'models.db').symlink_to(ma / 'models.db')
    if name == 'session-policy-bad':
        policy = base / 'wrong-config'
        put(policy, 'wrong\n')
    if name == 'session-role-bad':
        put(pa / 'agents/orchestrator.md', 'wrong role\n')
    if name == 'session-rules-bad':
        put(base / 'project.prompt', 'wrong rules\n')
    if name == 'session-extension-bad':
        extensions = extensions[1:]
    if name == 'session-config-bad':
        put(pa / 'config.yml', 'wrong cache config\n')
    if name == 'session-agent-db':
        (pa / 'agent.db').unlink()
        put(pa / 'agent.db', 'project-owned-244\n')
    if name == 'session-sev-missing':
        (ma / 'config.yml').unlink()
    if name == 'session-models-missing':
        (pa / 'models.db').unlink()
    if name == 'session-history-link':
        put(ma / 'sessions/live.jsonl', 'unique live session\n')
        (home / 'foreign-history').symlink_to(ma / 'sessions')
    main = ['--profile', 'dev', '--model', 'toy/old', '--tools', 'read,bash', '--append-system-prompt', str(base / 'main.prompt')]
    proj = ['--profile', 'dev', '--model', model_id, '--config', str(policy), '--tools', 'read,bash', '--append-system-prompt', str(base / 'project.prompt')]
    for path in extensions:
        proj += ['-e', str(path)]
    put(base / 'main.argv', '\n'.join(main) + '\n')
    put(base / 'project.argv', '\n'.join(proj) + '\n')
    put(base / 'main.env', f'HOME={station}\nPWD={station_cwd}\n')
    put(base / 'project.env', f'HOME={home}\nPWD={project}\nHARNESS_TOOLS_ROOT={tools}\n')
    reasons = {'session-cache-link': 'models-db', 'session-policy-bad': 'politika',
               'session-role-bad': 'agenty', 'session-rules-bad': 'pravila',
               'session-extension-bad': 'rasshireniya', 'session-config-bad': 'config-yml',
               'session-history-link': 'ne-sessii', 'session-agent-db': 'agent-db',
               'session-models-missing': 'models-db'}
    expected = []
    if name in ('session-cache', 'session-both'):
        expected.append('ИНФО models-db')
    if name in ('session-model', 'session-both'):
        expected.append('ИНФО model')
    if name in reasons:
        expected.append('РАСХОЖДЕНИЕ ' + reasons[name])
    if name == 'session-dom':
        expected = ['РАСХОЖДЕНИЕ ' + field for field in
                    ('dom', 'config-yml', 'models-db', 'skill-descriptions-db')]
    if name == 'session-sev-missing':
        expected = ['НЕЧЕМ-ПРОВЕРИТЬ osnovnaya-bez-config-yml']
    command = ['bash', tools / 'scripts/check_project_session.sh']
    for flag in ('main-argv', 'main-env', 'project-argv', 'project-env'):
        command += ['--' + flag, base / flag.replace('-', '.')]
    p = run(command, base)
    expected_rc = 2 if name == 'session-sev-missing' else int(name in reasons or name == 'session-dom')
    ok = p.returncode == expected_rc and p.stdout.decode().splitlines() == expected
    if not ok:
        print('OBSERVED', name, 'rc', p.returncode, repr(p.stdout.decode()), p.stderr.decode()[-300:])
    return ok


def launch_case(base, tools, name):
    environment = env()
    environment.update(SHM_TOOLS=str(tools), SHM_MODE=name, TMPDIR=str(base))
    p = run(['bash', HERE / 'launch.sh'], base, environment)
    if p.returncode == 2:
        raise RuntimeError('LAUNCH_WORLD ' + p.stderr.decode()[-2000:])
    if p.returncode:
        print('OBSERVED', name, p.stdout.decode()[-500:], p.stderr.decode()[-500:])
    elif name in ('launch-w8', 'launch-sev-missing', 'launch-fresh-no-models',
                  'launch-w8-no-models', 'launch-empty-refusal', 'launch-fresh-no-agentdb',
                  'launch-r0', 'launch-dev'):
        print(p.stdout.decode(), end='')
    return p.returncode == 0


LOOP_PHASE_SHIM = r'''#!/usr/bin/env python3
import os
from pathlib import Path
import subprocess
import sys

def phase(label):
    with open(os.environ['SHM_EVENTS'], 'w') as stream:
        stream.write(label + '\n')
    with open(os.environ['SHM_RELEASE'], 'rb', buffering=0) as stream:
        if stream.read(3) != b'go\n':
            raise RuntimeError('PHASE_NOT_RELEASED')

number = len(Path(os.environ['SHM_CALLS']).read_text().splitlines()) if Path(os.environ['SHM_CALLS']).exists() else 0
if Path(sys.argv[0]).name == 'sleep':
    if sys.argv[1:] == ['1']:
        phase('idle ' + str(number))
        sys.exit(0)
    os.execv(os.environ['SHM_REAL_SLEEP'], [os.environ['SHM_REAL_SLEEP'], *sys.argv[1:]])
data = sys.stdin.buffer.read()
waiting = 'именованный отказ старта (rc=1); жду маркера '.encode() in data
if waiting:
    phase('before ' + str(number))
result = subprocess.run([os.environ['SHM_REAL_TEE'], *sys.argv[1:]], input=data)
if result.returncode:
    sys.exit(result.returncode)
if waiting:
    phase('published ' + str(number))
'''


def loop_schedule_case(base, tools, name):
    """Control publication and idle phases, never infer ordering from a delay."""
    home, mark, stop = base / 'home', base / 'restart', base / 'stop'
    count, log = base / 'calls', base / 'loop.log'
    home.mkdir()
    events, release = base / 'events', base / 'release'
    os.mkfifo(events)
    os.mkfifo(release)
    event_fd = os.open(events, os.O_RDWR | os.O_NONBLOCK)
    release_fd = os.open(release, os.O_RDWR)
    put(base / 'bin/systemd-run', '#!/bin/sh\nwhile [ "$1" != -- ]; do shift; done\nshift\nexec "$@"\n', True)
    put(base / 'bin/systemctl', '#!/bin/sh\nexit 1\n', True)
    for binary in ('tee', 'sleep'):
        put(base / 'bin' / binary, LOOP_PHASE_SHIM, True)
    put(base / 'bin/date', '#!/bin/sh\nif [ "$1" = +%s ]; then printf "1700000000\\n"; else exec "' + shutil.which('date') + '" "$@"; fi\n', True)
    put(base / 'agent', '#!/bin/sh\nprintf "launch %s %s\\n" "$ORCH_EARLY" "$ORCH_CRASH" >> "$SHM_CALLS"\nexit 1\n', True)
    environment = env()
    environment.update(HOME=str(home), ORCH_REPO=str(tools), ORCH_ENV=str(base / 'absent'),
                       ORCH_LOOP_AGENT_CMD=str(base / 'agent'), ORCH_RESTART_MARKER=str(mark),
                       ORCH_STOP=str(stop), ORCH_LOG=str(log), ORCH_MIN_LIFE='120',
                       ORCH_EARLY_WAIT='0', ORCH_EARLY_MAX='3', ORCH_EARLY='2', ORCH_CRASH='2',
                       SHM_CALLS=str(count), SHM_EVENTS=str(events), SHM_RELEASE=str(release),
                       SHM_REAL_TEE=shutil.which('tee'), SHM_REAL_SLEEP=shutil.which('sleep'),
                       PATH=str(base / 'bin') + ':' + environment['PATH'])
    # Oracle captured before the subject. These are the complete diagnostic messages.
    expected_calls = 'launch 2 2\n' * 2
    expected_messages = [
        message for n in (1, 2) for message in (
            f'сессия #{n}: старт',
            f'сессия #{n}: scope подтверждён (канал запуска); файловая метка не используется',
            f'сессия #{n}: именованный отказ старта (rc=1); жду маркера {mark}')]
    phases = []
    with (base / 'stdout').open('wb') as stdout, (base / 'stderr').open('wb') as stderr:
        process = subprocess.Popen(['bash', str(tools / 'ops/server/user/orch-loop')], env=environment,
                                   cwd=base, stdout=stdout, stderr=stderr, start_new_session=True)
        try:
            def expect(label, action=None):
                if not select.select([event_fd], [], [], 8)[0]:
                    raise AssertionError('PHASE_TIMEOUT ' + label)
                actual = os.read(event_fd, 4096).decode().strip()
                phases.append(actual)
                if actual != label:
                    raise AssertionError('PHASE_EXPECTED ' + label + ' ACTUAL ' + actual)
                if action:
                    action()
                os.write(release_fd, b'go\n')

            def before():
                assert count.read_text() == 'launch 2 2\n'
                assert not mark.exists() and not Path(str(mark) + '.go').exists()
                assert [line.partition(' ')[2] for line in log.read_text().splitlines()] == expected_messages[:2]
                if name == 'loop-marker-in-window':
                    mark.touch()

            def published():
                assert [line.partition(' ')[2] for line in log.read_text().splitlines()] == expected_messages[:3]
                if name == 'loop-marker-after-publication':
                    mark.touch()
                    # Ordered writes can share a filesystem clock tick. This
                    # valid touch stays strictly newer for the cutoff mutant's
                    # honest neighbor; phase ordering still uses FIFOs.
                    stamp = max(mark.stat().st_mtime_ns, log.stat().st_mtime_ns + 1)
                    os.utime(mark, ns=(stamp, stamp))

            def idle():
                assert process.poll() is None and count.read_text() == expected_calls
                assert not mark.exists() and not Path(str(mark) + '.go').exists()
                assert [line.partition(' ')[2] for line in log.read_text().splitlines()] == expected_messages
                # No new request: a second refusal has reached its blocking wait.
                # STOP ends this wait, never licenses a third launch.
                stop.touch()

            expect('before 1', before)
            expect('published 1', published)
            expect('before 2')
            expect('published 2')
            expect('idle 2', idle)
            code = process.wait(timeout=8)
            assert code == 0 and count.read_text() == expected_calls and not mark.exists()
            print('SCHEDULE', name, 'PHASES', ','.join(phases), 'CALLS', 2, 'COUNTERS', '2/2')
            return True
        except (AssertionError, subprocess.TimeoutExpired) as error:
            print('OBSERVED', name, str(error), 'PHASES', phases, 'rc', process.poll(),
                  'calls', count.read_text() if count.exists() else '',
                  'log', log.read_text() if log.exists() else '')
            return False
        finally:
            if process.poll() is None:
                os.killpg(process.pid, signal.SIGTERM)
                process.wait(timeout=5)
            os.close(event_fd)
            os.close(release_fd)


def loop_case(base, tools, name):
    if name in ('loop-marker-in-window', 'loop-marker-after-publication'):
        return loop_schedule_case(base, tools, name)
    home = base / 'home'
    home.mkdir()
    mark, stop, count = base / 'restart', base / 'stop', base / 'calls'
    waiting = name in ('loop-refusal', 'loop-stale-marker')
    early_marker = name == 'loop-early-marker-rc1'
    stop_file = name == 'loop-stop-file-rc1'
    put(base / 'bin/systemd-run', '#!/bin/sh\nwhile [ "$1" != -- ]; do shift; done\nshift\nexec "$@"\n', True)
    put(base / 'bin/systemctl', '#!/bin/sh\nexit 1\n', True)
    rc = 1 if waiting or early_marker or stop_file else 17 if name == 'loop-crash' else 0
    agent = '#!/bin/sh\nprintf "launch\\n" >> "$SHM_CALLS"\nprintf "workshop ОТКАЗ: synthetic-start\\n" >&2\n'
    if early_marker:
        # A fourth call ends the defective uncounted loop, never a successful verdict.
        agent += '[ "$(wc -l < "$SHM_CALLS")" -le 3 ] || exit 0\ntouch "$ORCH_RESTART_MARKER"\n'
    if stop_file:
        agent += 'touch "$ORCH_STOP"\n'
    put(base / 'agent', agent + 'exit ' + str(rc) + '\n', True)
    if name == 'loop-stale-marker':
        # A request from before this loop/session is not permission after refusal.
        mark.touch()
    if early_marker or stop_file:
        # Pin life=0, not elapsed host wall time; retain real dates for log timestamps.
        date = shutil.which('date')
        put(base / 'bin/date', '#!/bin/sh\nif [ "$1" = +%s ]; then printf "1700000000\\n"; else exec "' + date + '" "$@"; fi\n', True)
    environment = env()
    environment.update(HOME=str(home), ORCH_REPO=str(tools), ORCH_ENV=str(base / 'absent'),
                       ORCH_LOOP_AGENT_CMD=str(base / 'agent'), ORCH_RESTART_MARKER=str(mark),
                       ORCH_STOP=str(stop), ORCH_LOG=str(base / 'loop.log'), ORCH_MIN_LIFE='120',
                       ORCH_EARLY_WAIT='0', ORCH_EARLY_MAX='3',
                       ORCH_EARLY='0' if early_marker else '2',
                       ORCH_CRASH='0' if early_marker else '2', SHM_CALLS=str(count),
                       PATH=str(base / 'bin') + ':' + environment['PATH'])
    with (base / 'stdout').open('wb') as stdout, (base / 'stderr').open('wb') as stderr:
        process = subprocess.Popen(['bash', str(tools / 'ops/server/user/orch-loop')], env=environment,
                                   cwd=base, stdout=stdout, stderr=stderr, start_new_session=True)
        try:
            log = ''
            deadline = time.monotonic() + 8
            while time.monotonic() < deadline and process.poll() is None:
                log = (base / 'loop.log').read_text() if (base / 'loop.log').exists() else ''
                if 'жду маркера' in log:
                    break
                time.sleep(0.03)
            if not waiting and process.poll() is None and 'жду маркера' in log:
                print('OBSERVED', name, 'unexpected refusal-wait instead of prior marker/stop/crash/clean semantics',
                      'calls', count.read_text(), 'stop_exists', stop.exists(), 'log', log)
                return False
            if waiting:
                log = (base / 'loop.log').read_text()
                first = process.poll() is None and count.read_text() == 'launch\n' and 'жду маркера' in log
                time.sleep(0.15)
                first = first and process.poll() is None and count.read_text() == 'launch\n' and not mark.exists()
                if not first:
                    print('OBSERVED', name, 'no causal wait', 'rc', process.poll(), 'calls', count.read_text(), 'log', log)
                    return False
                # Restart is causal: changing the launcher before the new marker yields the next model.
                put(base / 'agent', '#!/bin/sh\nprintf "new-model %s %s\\n" "$ORCH_EARLY" "$ORCH_CRASH" >> "$SHM_CALLS"\nexit 0\n', True)
                mark.touch()
                code = process.wait(timeout=8)
                ok = code == 0 and count.read_text() == 'launch\nnew-model 2 2\n'
            else:
                code = process.wait(timeout=8)
                log = (base / 'loop.log').read_text()
                # Canon ab33301a0, 085: shared early count, EARLY_MAX=3, stop consumed.
                messages = [line.partition(' ')[2] for line in log.splitlines()]
                if early_marker:
                    expected = [
                        'сессия #1: маркер через 0с (< 120с) — новая сессия через 0с (1/3)',
                        'сессия #2: маркер через 0с (< 120с) — новая сессия через 0с (2/3)',
                        'сессия #3: маркер через 0с (< 120с) 3 раз подряд — цикл остановлен']
                    ok = (code == 3 and count.read_text() == 'launch\n' * 3
                          and [m for m in messages if ': маркер через ' in m] == expected
                          and 'жду маркера' not in log and not mark.exists())
                elif stop_file:
                    ok = (code == 1 and count.read_text() == 'launch\n' and not stop.exists()
                          and 'сессия #1: завершилась без маркера (rc=1, 0с) — цикл остановлен' in messages
                          and 'жду маркера' not in log)
                else:
                    ok = code == (17 if name == 'loop-crash' else 0) and count.read_text() == 'launch\n'
            if not ok:
                print('OBSERVED', name, 'rc', process.poll(), 'calls', count.read_text(),
                      'stop_exists', stop.exists(), 'log', (base / 'loop.log').read_text())
            return ok
        finally:
            if process.poll() is None:
                os.killpg(process.pid, signal.SIGTERM)
                process.wait(timeout=5)


def exercise(base, tools, files, cases):
    set_files(tools, files)
    results = {}
    for case in cases:
        world = base / case
        world.mkdir(parents=True)
        scenario = case
        if case.startswith('future-'):
            if not (tools / '.git').exists():
                git(tools, 'init', '-q', '-b', 'main')
                git(tools, 'commit', '-q', '--allow-empty', '-m', 'later independent installation')
                git(tools, 'tag', 'frozen/contracts/244/99')
                git(tools, 'tag', 'frozen/contracts/777/1')
            case = case.removeprefix('future-')
        if case == 'trace-old-refusal':
            ok = 'trassa-rashozhdenie' not in files['scripts/connect_project.sh']
        elif case.startswith('trace-'):
            ok = trace_case(world, tools, case)
        elif case.startswith('session-'):
            ok = session_case(world, tools, case)
        elif case.startswith('launch-'):
            ok = launch_case(world, tools, case)
        elif case.startswith('loop-'):
            ok = loop_case(world, tools, case)
        else:
            ok = 'check_project_session' not in files['roles/orchestrator.md']
        results[scenario] = ok
        print('GREEN' if ok else 'RED', scenario, flush=True)
    return results


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--repo', type=Path)
    for key in ('model', 'stabs', 'catalog', 'sintaksis'):
        modes.add_argument('--' + key, action='store_true')
    parser.add_argument('--case', choices=DOC['cases'])
    args = parser.parse_args()
    cases, links = DOC['cases'], DOC['links']
    if (not cases or len(cases) != len(set(cases))
            or any(len(linked) < 2 or len(set(linked)) != len(linked)
                   or any(case not in cases for case in linked) for linked in links.values())):
        raise RuntimeError('INVALID_CATALOG')
    if args.case:
        if not (args.repo or args.model):
            parser.error('--case requires --repo or --model')
        cases = [args.case]
    if args.catalog:
        print('KLETKI', len(cases), 'STABY', len(links))
        print(DOC['boundary'])
        print('\n'.join(cases))
        return 0
    if args.sintaksis:
        compile(LOOP_PHASE_SHIM, 'loop-phase-shim', 'exec')
        for path in HERE.glob('*.py'):
            compile(path.read_bytes(), str(path), 'exec')
        original = {key: checked(['git', '-C', ROOT, 'show', DOC['base'] + ':' + key]).decode()
                    for key in DOC['subjects']}
        honest = model.honest(original)
        for variant in [honest, *(model.mutate(honest, name) for name in links)]:
            for key, text in variant.items():
                if key == 'roles/orchestrator.md':
                    continue
                p = subprocess.run(['bash', '-n'], input=text.encode(), capture_output=True)
                if p.returncode:
                    raise RuntimeError('BASH_SYNTAX ' + key + repr(p.stderr))
        for path in HERE.glob('*.sh'):
            p = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', path])
            sys.stdout.buffer.write(p.stdout)
            sys.stderr.buffer.write(p.stderr)
            if p.returncode:
                return p.returncode
        return 0
    with tempfile.TemporaryDirectory(prefix='shm1-244-') as name:
        base = Path(name)
        tools = install(base)
        original = {key: (tools / key).read_text() for key in DOC['subjects']}
        honest = model.honest(original)
        if args.stabs:
            if not all(exercise(base / 'control', tools, honest, cases).values()):
                raise RuntimeError('HONEST_CONTROL_RED')
            alive = 0
            for name, linked in links.items():
                red_cases, green = linked[:-1], linked[-1]
                results = exercise(base / name, tools, model.mutate(honest, name), linked)
                killed = all(not results[red] for red in red_cases) and results[green]
                alive += not killed
                print('STAB', name, 'NAMED_RED', all(not results[red] for red in red_cases),
                      'HONEST_NEIGHBOR', results[green])
            print('STABY', len(links), 'ZHIVYH', alive)
            return int(alive != 0)
        files = {key: (args.repo.resolve() / key).read_text() for key in DOC['subjects']} if args.repo else honest
        results = exercise(base / 'cases', tools, files, cases)
        print('KLETKI', len(results), 'KRASNYH', sum(not x for x in results.values()))
        return int(not all(results.values()))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, tarfile.TarError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
