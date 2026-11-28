#!/usr/bin/env python3
"""K-06: read-only live acceptance; isolated replay of a proposed data repair.

--replay is a diagnostic, not authorization to modify a critic's signed verdict.
No production/model/stab carrier is patched. Expectations: 193 I5/I7, 204 I1-I3.
"""
import argparse
import os
from pathlib import Path
import subprocess
import tempfile

ROOT = Path(__file__).resolve().parents[3]
CURRENT = 'verdicts/critic/contracts-193-v4.md'
SOURCE = 'verdicts/critic/contracts-193-v3.md'
REFERENCE = 'К-06: без изменений с вызова 9.\n'.encode()
DIRECT = 'К-06: н/п — вход: прямой статус К-06 Crit193V9, contracts-193-v3.md; новое суждение не производится.\n'.encode()
# Literal statuses from the two signed maps, not computed by the subject.
EXPECTED = ''.join(f'К-{n:02d}\t' + ('н/п' if n in (6, 13, 17) else 'чисто') + '\n'
                   for n in range(1, 18)).encode()
ENV = dict(os.environ, GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
for key in ('GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE', 'GIT_OBJECT_DIRECTORY',
            'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'GIT_TEMPLATE_DIR', 'BASH_ENV', 'ENV'):
    ENV.pop(key, None)


def run(argv, data=None):
    return subprocess.run([str(x) for x in argv], input=data, capture_output=True,
                          env=ENV, timeout=120, check=False)


def git(root, *args):
    p = run(['git', '-C', root, *args])
    if p.returncode:
        raise RuntimeError((p.returncode, p.stdout, p.stderr))
    return p.stdout


def observe(label, p):
    print(label, 'rc=', p.returncode, 'stdout=', repr(p.stdout.decode()),
          'stderr=', repr(p.stderr.decode()), flush=True)


def gate(root, target=CURRENT):
    return run(['bash', ROOT / 'scripts/check_verdict_karta.sh', root, target])


def api(root, target=CURRENT):
    # The exact original bytes are sent to the real public library API via stdin.
    return run(['bash', '-c',
                'source "$1"; body="$(cat)"; karta_proverit "$body" "$2" "$3"',
                'phase-k06', ROOT / 'scripts/lib_karta_sdachi.sh', root, target],
               git(root, 'cat-file', '-p', 'HEAD:' + target))


def acceptance(target):
    p = gate(ROOT, target)
    observe('LIVE', p)
    if p.returncode:
        return p.returncode
    p = api(ROOT, target)
    observe('LIVE_MAP', p)
    return int(p.returncode != 0 or p.stdout != EXPECTED or p.stderr != b'')


def replay():
    # Capture oracle inputs before invoking the subject. The disposable world is
    # the minimal committed snapshot: both exact HEAD artifacts, no rewritten Git.
    bodies = {path: git(ROOT, 'cat-file', '-p', 'HEAD:' + path)
              for path in (CURRENT, SOURCE)}
    if bodies[CURRENT].count(REFERENCE) != 1:
        raise RuntimeError('Replay requires the original single K-06 reference')
    print('BASE', git(ROOT, 'rev-parse', 'HEAD').decode().strip())
    for path in bodies:
        print('BLOB', path, git(ROOT, 'rev-parse', 'HEAD:' + path).decode().strip())
    scratch = ROOT / 'tmp'
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='phase-k06-', dir=scratch) as tmp:
        world = Path(tmp)
        git(world, 'init', '-q')
        for path, body in bodies.items():
            target = world / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(body)
        git(world, 'add', '--', CURRENT, SOURCE)
        git(world, '-c', 'user.name=architect', '-c',
            'user.email=architect@dev-harness.local', 'commit', '-qm', 'Exact signed artifact snapshot')
        head = git(world, 'rev-parse', 'HEAD')
        before = gate(world)
        observe('REPLAY_BEFORE', before)
        expected_error = ('ОТКАЗ: ' + CURRENT + ': отсутствует вызов 9 (К-06)\n').encode()
        if (before.returncode, before.stdout, before.stderr) != (1, b'', expected_error):
            return 1
        if git(world, 'rev-parse', 'HEAD') != head or any(
                (world / path).read_bytes() != body for path, body in bodies.items()):
            raise RuntimeError('Subject changed the snapshot')
        # Hypothetical B only in this disposable snapshot; not a signed reissue.
        (world / CURRENT).write_bytes(bodies[CURRENT].replace(REFERENCE, DIRECT))
        git(world, 'add', '--', CURRENT)
        git(world, '-c', 'user.name=architect', '-c',
            'user.email=architect@dev-harness.local', 'commit', '-qm', 'Hypothetical direct K-06 only')
        after = gate(world)
        observe('REPLAY_HYPOTHETICAL_B', after)
        resolved = api(world)
        observe('REPLAY_HYPOTHETICAL_B_MAP', resolved)
        return int((after.returncode, after.stdout, after.stderr) !=
                   (0, 'КАРТА: 17/17 зелёный\n'.encode(), b'') or
                   (resolved.returncode, resolved.stdout, resolved.stderr) != (0, EXPECTED, b'') or
                   (world / SOURCE).read_bytes() != bodies[SOURCE])


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--replay', action='store_true')
    parser.add_argument('--file', default=CURRENT,
                        help='Committed authorized replacement; default is the original v4 artifact')
    args = parser.parse_args()
    try:
        return replay() if args.replay else acceptance(args.file)
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        print('NOT_IMPLEMENTED:', error)
        return 2


if __name__ == '__main__':
    raise SystemExit(main())
