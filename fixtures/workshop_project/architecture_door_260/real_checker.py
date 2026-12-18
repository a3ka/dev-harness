#!/usr/bin/env python3
"""Read-only API proof on the real #63 checker, not owner approval or merge."""
import argparse
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HEAD = '0d6fb22a800d59b4b5b4d0c45ca62d3dd1cd6567'
BEFORE = '07403a39ef3a1c82d0bbe8ef34aea420485bd502157d6dadd3a2a6a146bd63b2'
AFTER = 'a4a0a50739bfea9c5f3b4eaa3e5b0fb10ca904881d653eca2d51b37a97307136'
NODE = '/home/harness/.local/share/node-v24.21.0/bin/node'


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--repo', required=True, type=Path)
    a = p.parse_args()
    def run(args):
        r = subprocess.run(list(map(str, args)), cwd=a.repo, capture_output=True, text=True)
        print(json.dumps({'argv': list(map(str, args)), 'rc': r.returncode,
                          'stdout': r.stdout, 'stderr': r.stderr}, ensure_ascii=False))
        return r
    head = run(['git', 'rev-parse', 'HEAD'])
    if head.returncode or head.stdout.strip() != HEAD:
        print('NOT_IMPLEMENTED: REAL_CHECKER_SNAPSHOT_UNAVAILABLE', file=sys.stderr)
        return 2
    with tempfile.TemporaryDirectory(prefix='checker-260-') as directory:
        tmp = Path(directory)
        cli = [NODE, 'tooling/checks/cli.js']
        trust = tmp / 'trust.json'
        r = run([NODE, 'tooling/checks/approval-channel.js', '--out', trust])
        if r.returncode: return 2
        r = run(cli + ['check', '--base', 'governance/baseline/approved.json', '--base-digest', BEFORE,
                       '--approval-trust', trust, '--report', tmp / 'initial.json'])
        initial = json.loads(r.stdout)
        errors = [(f.get('code'), f.get('section')) for f in initial['findings'] if f.get('severity') == 'error']
        if r.returncode != 1 or initial['changeClassification']['minimumLevel'] != 'L2' or errors != [('BASELINE_MISMATCH', 'moduleBoundaries')]:
            return 1
        snapshot = tmp / 'candidate.json'
        r = run(cli + ['snapshot', '--out', snapshot])
        if r.returncode or json.loads(r.stdout)['digest'] != AFTER: return 1
        # API control only: this generated file has NO authority to authorize a merge.
        r = run(cli + ['check', '--base', snapshot, '--base-digest', AFTER,
                       '--approval-trust', trust, '--report', tmp / 'final.json'])
        final = json.loads(r.stdout)
        if r.returncode or final['baselineStatus'] != 'PASS' or final['requiredModelGate'] != 'PASS': return 1
    print('REAL_CHECKER_API 0')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
