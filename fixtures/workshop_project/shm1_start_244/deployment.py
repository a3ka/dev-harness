#!/usr/bin/env python3
"""Read-only live removal proof; run by privileged deployment operator, never in CI."""
import argparse
import os
from pathlib import Path
import sys


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--pointer', type=Path, default=Path('/root/session-pointer.sh'))
    parser.add_argument('--watcher', type=Path, default=Path('/root/reseed-nudge.sh'))
    parser.add_argument('--back-task', type=Path, default=Path('/home/harness/consultant/back-autostart.md'))
    parser.add_argument('--mob-task', type=Path, default=Path('/home/harness/consultant/mob-autostart.md'))
    parser.add_argument('--installed-loop', type=Path, required=True)
    args = parser.parse_args()
    if os.geteuid() != 0:
        print('NOT_IMPLEMENTED: ROOT_REQUIRED_FOR_COMPLETE_PROCESS_CENSUS', file=sys.stderr)
        return 2
    failures = []
    for path in (args.pointer, args.watcher):
        if path.exists() or path.is_symlink():
            failures.append('POINTER_ARTIFACT_REMAINS ' + str(path))
    for path in (args.back_task, args.mob_task):
        text = path.read_text()
        if not text.strip():
            raise RuntimeError('EMPTY_STARTUP_TASK ' + str(path))
        if any(token in text for token in ('session-check.json', 'session-pointer.sh', 'reseed-nudge.sh')):
            failures.append('POINTER_STARTUP_REQUIREMENT ' + str(path))
    expected = Path(__file__).resolve().parents[3] / 'ops/server/user/orch-loop'
    if args.installed_loop.read_bytes() != expected.read_bytes():
        failures.append('INSTALLED_LOOP_DRIFT')
    viewed = 0
    forbidden = {args.pointer.name, args.watcher.name}
    for entry in Path('/proc').iterdir():
        if not entry.name.isdigit():
            continue
        try:
            tokens = (entry / 'cmdline').read_bytes().split(b'\0')
        except FileNotFoundError:
            continue
        viewed += 1
        # Option values on our own command line are not executing processes.
        if int(entry.name) == os.getpid():
            continue
        if any(Path(os.fsdecode(token)).name in forbidden for token in tokens if token):
            failures.append('POINTER_PROCESS_REMAINS ' + entry.name)
    if viewed == 0:
        raise RuntimeError('EMPTY_PROCESS_CENSUS')
    for failure in failures:
        print(failure)
    print('PROCESSES_VIEWED', viewed, 'FAILURES', len(failures))
    return int(bool(failures))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
