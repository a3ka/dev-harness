#!/usr/bin/env python3
"""Pinned report protocol, or the real npm/cli.js when explicitly provided.

Only network is always fake. No decision or authorization is manufactured for
live cli.js: its measured rc1 remains a fail-closed door outcome.
"""
import json
import os
from pathlib import Path
import stat
import subprocess
import sys


def event(value):
    with open(os.environ['TOY_EVENTS'], 'a', encoding='utf-8') as stream:
        stream.write(json.dumps(value) + '\n')


def main():
    args = sys.argv[1:]
    event(['npm'] + args)
    expected = ['run', 'check', '--', '--base', 'governance/baseline/approved.json', '--report']
    if args[:6] != expected or len(args) not in (6, 7):
        return 43
    case = os.environ['REPORT_252_CASE']
    target = Path(args[6]) if len(args) == 7 else None
    if target is not None:
        st = target.lstat() if target.exists() else None
        event(['report-before', str(target), stat.S_IMODE(target.parent.stat().st_mode),
               stat.S_IMODE(st.st_mode) if st is not None else None])
    if case == 'live-cli' and os.environ.get('REPORT_252_REAL_NPM'):
        result = subprocess.run([os.environ['REPORT_252_REAL_NPM']] + args,
                                capture_output=True, text=True)
        sys.stdout.write(result.stdout)
        sys.stderr.write(result.stderr)
        if target is not None and target.is_file():
            value = json.loads(target.read_text())
            event(['live-report', value.get('format'), value.get('baseline', {}).get('status'),
                   result.returncode, 'baselineStatus' in value, 'findings' in value])
        return result.returncode
    if case == 'live-cli' and target is None:
        sys.stderr.write(json.dumps({'findings': [{'code': 'MISSING_OPTION_VALUE'}]}) + '\n')
        return 1
    baseline = {'status': 'PASS', 'findings': [],
                'compatibility': {'metrics': {'incompatibleContracts': []}}}
    if case == 'l2':
        baseline['findings'] = [{'code': 'BASELINE_MISMATCH', 'section': 'moduleBoundaries'}]
        baseline['status'] = 'FAIL'
    if case == 'l3':
        baseline['findings'] = [{'code': 'BASELINE_MISMATCH', 'section': 'resources'}]
        baseline['status'] = 'FAIL'
    if case == 'baseline-fail':
        baseline['status'] = 'FAIL'
    if case == 'report-incompatible':
        baseline['compatibility']['metrics']['incompatibleContracts'] = ['contract.changed']
    if case == 'live-cli':
        baseline.update(status='NOT_EVALUATED', compatibility=None)
    value = {'format': 'complioros-architecture-report/2.3', 'baseline': baseline,
             'contractReadiness': {'gate': 'NOT_EVALUATED', 'unresolved': []}}
    if case == 'report-readiness-array':
        value['contractReadiness'] = ['invalid']
    if case == 'report-section-array':
        baseline['findings'] = [{'code': 'BASELINE_MISMATCH', 'section': ['invalid']}]
    stdout = json.dumps(value)
    if case == 'report-stdout-conflict':
        decoy = json.loads(stdout)
        decoy['baseline']['status'] = 'FAIL'
        stdout = json.dumps(decoy)
    if target is not None:
        if case == 'report-missing':
            target.unlink()
        elif case == 'report-empty':
            target.write_bytes(b'')
        elif case == 'report-malformed':
            target.write_text('{')
        elif case == 'report-array':
            target.write_text('[]')
        elif case == 'report-symlink':
            external = target.parent / 'external.json'
            external.write_text(json.dumps(value))
            target.unlink()
            target.symlink_to(external)
        elif case == 'report-hardlink':
            target.write_text(json.dumps(value))
            os.link(target, target.parent / 'second-link.json')
        elif case == 'report-replaced':
            replacement = target.parent / 'replacement.json'
            replacement.write_text(json.dumps(value))
            os.replace(replacement, target)
        elif case == 'report-directory':
            target.unlink()
            target.mkdir()
        elif case == 'report-fifo':
            target.unlink()
            os.mkfifo(target)
        else:
            target.write_text(json.dumps(value))
        if case == 'live-cli':
            event(['live-report', value['format'], baseline['status'], 1, False, False])
    if case == 'report-no-stdout':
        stdout = ''
    elif case == 'report-banner':
        stdout = '> check\n> node tooling/checks/cli.js check\n' + stdout + '\nnotice: complete'
    sys.stdout.write(stdout + ('\n' if stdout else ''))
    return 1 if case in ('report-rc1', 'live-cli') else 2 if case == 'report-rc2' else 0


if __name__ == '__main__':
    sys.exit(main())
