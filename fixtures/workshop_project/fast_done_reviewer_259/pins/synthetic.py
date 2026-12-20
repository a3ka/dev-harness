"""Fixture-only qualified consumer; never a production runner registration."""
import argparse
import subprocess
import sys

LANES = {'postgres': [('runtime', 'scenario', ['node', '--test', '--test-concurrency=1', 'test/integration.cjs'])], 'backend': []}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--lane', choices=sorted(LANES), required=True)
    parser.add_argument('--out')
    args = parser.parse_args()
    failed = False
    for kind, title, argv in LANES[args.lane]:
        failed |= subprocess.run(argv, check=False).returncode != 0
    return int(failed)


if __name__ == '__main__':
    sys.exit(main())
