#!/usr/bin/env python3
"""Pre-implementation acceptance: production is red only on new grant cells.

This is not the post-implementation runner: after cutover use W --repo . directly.
"""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[3]
EXPECTED = {'grant-interruption', 'grant-environment', 'grant-stop',
            'grant-second-use', 'grant-replayed-row', 'grant-future-refs', 'grant-content-repeat'}

def main():
    result = subprocess.run(['bash', 'fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh',
                             '--repo', '.'], cwd=ROOT, capture_output=True, text=True, timeout=1500)
    sys.stdout.write(result.stdout)
    sys.stderr.write(result.stderr)
    red = {line.split()[0] for line in result.stdout.splitlines() if ' KRASNO ' in line}
    print('PRODUCTION_RC', result.returncode, 'NEW_RED', len(red))
    return 0 if result.returncode == 1 and red == EXPECTED else 1


if __name__ == '__main__':
    raise SystemExit(main())
