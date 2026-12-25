#!/usr/bin/env python3
"""Assigned 252 v2 checks; canonical contract exists only in disposable Git clone."""
import argparse
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
PREFIX = 'fixtures/workshop_project/architecture_actors_252/'
CONTRACT = 'contracts/252-architecture-actors.md'
NODE_BIN = '/home/harness/.local/share/node-v24.21.0/bin'


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--gates', action='store_true')
    p.add_argument('--live-repo', type=Path)
    args = p.parse_args()
    scratch = ROOT / 'tmp/252v2'
    scratch.mkdir(parents=True, exist_ok=True)
    env = dict(os.environ, PATH=NODE_BIN + os.pathsep + os.environ['PATH'],
               TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1',
               VALIDATE_STD_SHELLCHECK='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck',
               SDACHA_TIMEOUT_SEK='900', SDACHA_BUDZHET_SEK='1800')
    records = []
    def run(argv, expected, cwd):
        start = time.monotonic()
        result = subprocess.run(list(map(str, argv)), cwd=cwd, env=env,
                                capture_output=True, text=True, timeout=1800)
        records.append({'argv': list(map(str, argv)), 'cwd': str(cwd), 'expected': expected,
                        'rc': result.returncode, 'seconds': round(time.monotonic() - start, 2),
                        'stdout': result.stdout, 'stderr': result.stderr})
        print('CHECK', ' '.join(map(str, argv)), 'RC', result.returncode, 'EXPECTED', expected, flush=True)
        return result
    if args.gates:
        with tempfile.TemporaryDirectory(prefix='gates-', dir=scratch) as directory:
            candidate = Path(directory) / 'candidate'
            run(['git', 'clone', '--no-hardlinks', str(ROOT), str(candidate)], 0, ROOT)
            shutil.copytree(HERE, candidate / PREFIX, dirs_exist_ok=True)
            shutil.copyfile(HERE / 'contract-v2-draft.md', candidate / CONTRACT)
            env['TMPDIR'] = str(candidate / 'tmp/252v2')
            Path(env['TMPDIR']).mkdir(parents=True)
            for name in ('check_spec_ready.sh', 'check_provodka.sh', 'check_threat_model.sh',
                         'check_precision_gate.sh', 'check_sdacha.sh'):
                argv = ['bash', 'scripts/' + name]
                if name == 'check_provodka.sh':
                    argv += ['--grammar']
                argv += ['.', CONTRACT]
                if name == 'check_sdacha.sh':
                    argv += ['--run']
                run(argv, 0, candidate)
    else:
        report = ['bash', PREFIX + 'red_report_252.sh']
        historical = ['bash', PREFIX + 'red_actors_252.sh']
        for mode, expected in (('model', 0), ('stabs', 0), ('red-before', 1), ('catalog', 0), ('sintaksis', 0)):
            run(report + ['--' + mode], expected, ROOT)
        run(report + ['--repo', '.'], 1, ROOT)
        for mode in ('model', 'stabs', 'catalog', 'sintaksis', 'legacy'):
            run(historical + ['--' + mode], 0, ROOT)
        run(historical + ['--repo', '.'], 0, ROOT)
        run(['python3', '-B', PREFIX + 'report_context.py'], 0, ROOT)
        run(['python3', '-B', PREFIX + 'red_actors_252_context.py'], 0, ROOT)
        run(['bash', 'fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh',
             '--repo', '.'], 0, ROOT)
        if args.live_repo:
            live = args.live_repo.resolve()
            run(report + ['--model', '--case', 'live-cli', '--live-repo', str(live)], 0, ROOT)
            run(report + ['--stabs', '--live-repo', str(live)], 0, ROOT)
            run(report + ['--red-before', '--case', 'live-cli', '--live-repo', str(live)], 1, ROOT)
            cli = [NODE_BIN + '/node', 'tooling/checks/cli.js', 'check', '--base',
                   'governance/baseline/approved.json', '--report']
            run(cli, 1, live)
            with tempfile.TemporaryDirectory(prefix='live-facts-', dir=scratch) as directory:
                target = Path(directory) / 'report.json'
                result = run(['npm', 'run', 'check', '--', '--base',
                              'governance/baseline/approved.json', '--report', target], 1, live)
                report_value = json.loads(target.read_text())
                records[-1]['report_projection'] = {
                    'format': report_value.get('format'), 'baseline': report_value.get('baseline'),
                    'contractReadiness_keys': sorted(report_value.get('contractReadiness', {})),
                    'has_baselineStatus': 'baselineStatus' in report_value,
                    'has_top_level_findings': 'findings' in report_value,
                }
                if result.returncode != 1:
                    print('LIVE_PROTOCOL_DRIFT', file=sys.stderr)
    suffix = '-gates' if args.gates else ''
    (HERE / ('evidence-v2' + suffix + '.json')).write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
    (HERE / ('evidence-v2' + suffix + '.txt')).write_text('\n'.join(
        'COMMAND ' + ' '.join(r['argv']) + '\nRC ' + str(r['rc']) + '\nEXPECTED ' + str(r['expected']) +
        '\nSTDOUT\n' + r['stdout'] + '\nSTDERR\n' + r['stderr'] for r in records))
    unexpected = sum(r['rc'] != r['expected'] for r in records)
    print('UNEXPECTED', unexpected)
    return int(bool(unexpected))


if __name__ == '__main__':
    sys.exit(main())
