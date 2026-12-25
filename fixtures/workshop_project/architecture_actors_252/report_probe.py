#!/usr/bin/env python3
"""252 v2: real door CLI, file evidence, immutable protocol, optional real checker."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import build
import probe
import report_model

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '7f6602e10f2ee9fdf43dac06a939951fb7ebf23c'
CLI_HEAD = '260d991f14ea963b5568259c9185d0a17e79f409'
CLI_HASHES = {
    'tooling/checks/cli.js': 'd8a285224e6b9a4f90624f35323f054ee3bbcfa8047dbf2cde9213f61fa650d0',
    'package.json': '9b04a458ed8724d66c5c2c3f92a328de4354ca90b1e97ec20d89e49e4f3ff963',
    'tooling/checks/baseline.js': 'd2af2ac259a9dfddb64682c584aa4ee1af5bda09a8bad61ffee0ace8515da4ba',
    'tooling/checks/contract-readiness.js': '74d8e6ff5460d6983ce02593974ad31f01579ad0969d6720c9d8b0e55119beb2',
}
CELLS = {
    'report-rc0': (0, None), 'report-rc2': (0, None),
    'report-no-stdout': (0, None), 'report-banner': (0, None),
    'report-stdout-conflict': (0, None),
    'report-empty': (2, 'DOOR_INFRA_ERROR:'),
    'report-malformed': (2, 'DOOR_INFRA_ERROR:'),
    'report-missing': (2, 'DOOR_INFRA_ERROR:'),
    'report-array': (2, 'DOOR_INFRA_ERROR:'),
    'report-readiness-array': (2, 'DOOR_INFRA_ERROR:'),
    'report-section-array': (2, 'DOOR_INFRA_ERROR:'),
    'report-symlink': (2, 'DOOR_INFRA_ERROR:'),
    'report-hardlink': (2, 'DOOR_INFRA_ERROR:'),
    'report-replaced': (2, 'DOOR_INFRA_ERROR:'),
    'report-directory': (2, 'DOOR_INFRA_ERROR:'),
    'report-fifo': (2, 'DOOR_INFRA_ERROR:'),
    'report-rc1': (2, 'DOOR_INFRA_ERROR:'),
    'report-incompatible': (1, 'BASELINE_NOT_PASS'),
    'live-cli': (2, 'DOOR_INFRA_ERROR:'),
    **{case: probe.CELLS[case] for case in
       ('ci-red', 'ci-page-two-red', 'checkout-main', 'checkout-dirty', 'l2', 'l3', 'baseline-fail')},
}


def live_source(path):
    path = path.resolve()
    if probe.git(path, 'rev-parse', 'HEAD') != CLI_HEAD:
        raise RuntimeError('REAL_CLI_SNAPSHOT_UNAVAILABLE')
    for name, digest in CLI_HASHES.items():
        if hashlib.sha256((path / name).read_bytes()).hexdigest() != digest:
            raise RuntimeError('REAL_CLI_SOURCE_DRIFT ' + name)
    if not (path / 'node_modules').is_dir():
        raise RuntimeError('REAL_CLI_DEPENDENCIES_UNAVAILABLE')
    return path


def cell(script, case, live=None):
    observations = {}
    def factory(project):
        shutil.copytree(live, project, symlinks=True)
        probe.git(project, 'switch', '-qc', 'pr-42')
        return probe.git(project, 'rev-parse', 'HEAD'), probe.git(project, 'rev-parse', 'HEAD^')
    def setup(tmp, project, harness, env, argv, sha):
        probe.write(tmp, 'bin/npm', (HERE / 'npm_report_fixture.py').read_text()).chmod(0o755)
        env['REPORT_252_CASE'] = case
        if case == 'live-cli' and live is not None:
            executable = shutil.which('npm')
            if not executable:
                raise RuntimeError('REAL_NPM_UNAVAILABLE')
            env['REPORT_252_REAL_NPM'] = executable
        env['TMPDIR'] = str(tmp / 'reports')
        (tmp / 'reports').mkdir()
    def observe(tmp, events, result):
        npm = [event for event in events if event[0] == 'npm']
        before = [event for event in events if event[0] == 'report-before']
        if case in ('ci-red', 'ci-page-two-red', 'checkout-main', 'checkout-dirty'):
            return not npm
        transport = (len(npm) == 1 and len(npm[0]) == 8 and
                     npm[0][1:7] == ['run', 'check', '--', '--base',
                                      'governance/baseline/approved.json', '--report'])
        observations['transport'] = transport
        valid = transport and len(before) == 1
        if before:
            filename = Path(before[0][1])
            valid = (valid and before[0][2:] == [0o700, 0o600]
                     and filename.is_absolute() and tmp / 'reports' in filename.parents
                     and not filename.exists() and not filename.parent.exists())
        if case == 'live-cli':
            reports = [event for event in events if event[0] == 'live-report']
            valid = valid and reports == [['live-report', 'complioros-architecture-report/2.3',
                                          'NOT_EVALUATED', 1, False, False]]
        observations['file_lifecycle'] = valid
        return valid
    ok, result = probe.cell(script, case, setup=setup, expectation=CELLS[case], observe=observe,
                            project_factory=factory if case == 'live-cli' and live is not None else None)
    return ok, result, observations


def syntax():
    for path in HERE.glob('*.py'):
        ast.parse(path.read_text(), filename=str(path))
    with tempfile.TemporaryDirectory(dir=os.environ.get('TMPDIR')) as directory:
        subject = probe.write(Path(directory), 'report-model.sh', report_model.model())
        for args in (['bash', '-n', subject],
                     [os.environ.get('VALIDATE_STD_SHELLCHECK', 'shellcheck'), '-s', 'bash', subject]):
            p = probe.call(args, ROOT)
            if p.returncode:
                raise RuntimeError('SYNTAX ' + p.stdout + p.stderr)
    print('SYNTAX 0')
    return 0


def main():
    p = argparse.ArgumentParser()
    group = p.add_mutually_exclusive_group(required=True)
    for mode in ('model', 'stabs', 'catalog', 'sintaksis', 'red-before'):
        group.add_argument('--' + mode, action='store_true')
    group.add_argument('--repo', type=Path)
    p.add_argument('--case', choices=CELLS)
    p.add_argument('--live-repo', type=Path)
    args = p.parse_args()
    if args.catalog:
        for name, expectation in CELLS.items():
            print('CELL', name, *expectation)
        for name, (bad, good, _, _) in report_model.LINKS.items():
            if bad not in CELLS or good not in CELLS:
                raise RuntimeError('BAD_LINK ' + name)
            print('LINK', name, bad, good)
        print('CELLS', len(CELLS), 'STABS', len(report_model.LINKS))
        return 0
    if args.sintaksis:
        return syntax()
    live = live_source(args.live_repo) if args.live_repo else None
    if args.repo:
        script = (args.repo.resolve() / build.SUBJECT).read_text()
    elif args.red_before:
        old = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':' + build.SUBJECT],
                             capture_output=True, text=True)
        if old.returncode:
            raise RuntimeError('PINNED_BASE_UNAVAILABLE')
        script = old.stdout
    else:
        script = report_model.model()
    failures = 0
    cases = [args.case] if args.case else CELLS
    for case_name in cases:
        ok, result, observation = cell(script, case_name, live)
        print('CELL', case_name, 'OK' if ok else 'RED', 'rc=' + str(result.returncode),
              json.dumps({'stdout': result.stdout, 'stderr': result.stderr, **observation}, ensure_ascii=False))
        failures += not ok
    if args.stabs and not failures:
        for name, (bad, good, _, _) in report_model.LINKS.items():
            changed = report_model.mutate(script, name)
            bad_ok, bad_result, observation = cell(changed, bad, live)
            neighbor_ok, _, _ = cell(changed, good, live)
            # Exact, controlled policy misclassifications are observable too;
            # random rc2/tracebacks never count as a caught mutation.
            wrong_policy = (name == 'rc2-rejected' and bad_result.returncode == 2
                            and bad_result.stderr.strip() == 'DOOR_INFRA_ERROR: npm run check: unsupported return code')
            wrong_level = (name in ('l2-unchecked', 'stdout-authority') and bad_result.returncode == 1
                           and bad_result.stdout == 'BASELINE_NOT_PASS\n' and not bad_result.stderr)
            old_transport = (name == 'old-stdout' and observation.get('transport') is False
                             and bad_result.returncode == 2
                             and 'MISSING_OPTION_VALUE' in bad_result.stderr)
            caught = (not bad_ok and neighbor_ok and
                      (bad_result.returncode == 0 or wrong_policy or wrong_level or old_transport))
            print('STAB', name, 'NAMED_RED', caught, 'HONEST_NEIGHBOR', neighbor_ok)
            failures += not caught
        print('ЖИВЫХ', failures)
    print('CELLS', len(cases), 'STABS', len(report_model.LINKS) if args.stabs else 0,
          'FAILURES', failures, 'CLI_BACKEND', 'live' if live else 'pinned-protocol-snapshot')
    return int(bool(failures))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
