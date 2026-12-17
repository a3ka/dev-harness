#!/usr/bin/env python3
"""257 CLI: all behavior is red when the new production subject is absent."""
import argparse
import ast
import json
import os
from pathlib import Path
import subprocess
import tempfile

import jsonschema

from cases import BUDGET_VARIANTS, CASES, check, load
import installation
import live
import bridge
import proxy_cases
import host_cases
import cli_cases

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SUBJECT = 'ops/server/stend/agent/stend_agent.py'
ALL_CASES = (*CASES, *bridge.CASES, 'schema-canon', *proxy_cases.CASES,
             *host_cases.CASES, host_cases.DOC_CASE, *cli_cases.CASES)
# defect -> distinguishing conformant input, unaffected honest neighbour,
# required diagnosis of the *checker*, not the subject's red text.
STABS = {
    'public-port': ('prepare', 'probe', 'PUBLIC_AGENT_PORT'),
    'no-health': ('prepare', 'probe', 'AGENT_HEALTH_MISSING'),
    'writable': ('prepare', 'probe', 'PROFILE_NOT_READ_ONLY'),
    'raw-api': ('prepare', 'probe', 'RAW_SERVICE_SECRET_IN_API'),
    'root-role': ('prepare', 'probe', 'ENGINE_ROLE_NOT_ISOLATED'),
    'mode': ('prepare', 'probe', 'PUBLIC_PRIVATE_FILE'),
    'rotate': ('repeat', 'probe', 'CREDENTIALS_ROTATED_ON_REPEAT'),
    'grants': ('engine-privileged', 'probe', 'RC_OR_CLOSED_OUTPUT'),
    'missing-key-green': ('missing-key', 'probe', 'RC_OR_CLOSED_OUTPUT'),
    'skip-health': ('health-refused', 'prepare', 'RC_OR_CLOSED_OUTPUT'),
    'skip-check': ('service-refused', 'prepare', 'RC_OR_CLOSED_OUTPUT'),
    'receipt-green': ('pending-receipt', 'prepare', 'RC_OR_CLOSED_OUTPUT'),
    'empty-answer': ('llm-empty', 'prepare', 'RC_OR_CLOSED_OUTPUT'),
    'foreign-turn': ('foreign-turn', 'prepare', 'RC_OR_CLOSED_OUTPUT'),
    'replace-primary': ('privacy-cleanup-oserror', 'prepare', 'RC_OR_CLOSED_OUTPUT'),
    'duplicate': ('duplicate-key', 'equivalent-json', 'RC_OR_CLOSED_OUTPUT'),
}
for stage in ('config', 'bootstrap', 'audit', 'up', 'health', 'service', 'cleanup'):
    for defect, fault in (('stderr', 'status'), ('stdout', 'status'), ('argv', 'status'),
                          ('repr', 'timeout'), ('exception', 'timeout')):
        STABS[stage + '-' + defect] = ('privacy-' + stage + '-' + fault, 'prepare', 'PRIVATE_DIAGNOSTIC_DISCLOSED')
for operation in ('prepare', 'probe', 'live'):
    neighbor = 'budget-' + operation + '-lower'
    for label, change in BUDGET_VARIANTS.items():
        defect = 'budget-ignore' if change is None else 'budget-ignore-' + change[0]
        if label == 'attempt-nonfinite':
            defect = 'budget-nonfinite'
        STABS[defect + ':' + operation + '-' + label] = (
            'budget-' + operation + '-' + label, neighbor, 'RC_OR_CLOSED_OUTPUT')
    for label in ('host-policy-missing', 'host-policy-mismatch'):
        STABS['budget-host-unchecked:' + operation + '-' + label] = (
            'budget-' + operation + '-' + label, neighbor, 'RC_OR_CLOSED_OUTPUT')
STABS.update({
    'budget-daily-only': ('budget-live-missing-attemptUsd', 'budget-live-lower', 'RC_OR_CLOSED_OUTPUT'),
    'budget-string': ('budget-live-attempt-string', 'budget-live-lower', 'RC_OR_CLOSED_OUTPUT'),
    'budget-unwired': ('prepare', 'probe', 'BUDGET_POLICY_NOT_WIRED'),
    'budget-retry': ('live-answer', 'probe', 'LIVE_ATTEMPT_COUNT'),
})
STABS.update({
    'bridge-skip': ('bridge-enabled', 'bridge-disabled', 'AGENT_BRIDGE_MISSING'),
    'bridge-force-enabled': ('bridge-disabled', 'bridge-enabled', 'LEGACY_254_CHANGED'),
    'bridge-swallow-needs-env': ('bridge-needs-env', 'bridge-failed', 'BRIDGE_REFUSAL_NOT_PROPAGATED'),
    'bridge-swallow-failed': ('bridge-failed', 'bridge-needs-env', 'BRIDGE_REFUSAL_NOT_PROPAGATED'),
})
STABS.update(proxy_cases.STABS)
STABS.update(host_cases.STABS)
STABS.update(cli_cases.STABS)


def run_cells(path, chosen=None):
    failures = 0
    for name in chosen or ALL_CASES:
        if not path.is_file():
            errors = ['SUBJECT_MISSING']
        else:
            folder = Path(tempfile.mkdtemp(prefix='agent257-cell-'))
            try:
                if name in cli_cases.CASES:
                    errors = cli_cases.check(path, name, folder)
                elif name in proxy_cases.CASES:
                    proxy = HERE / 'proxy_reference.py' if path.parent == HERE else path.parent / 'model_proxy.py'
                    errors = proxy_cases.check(proxy, name, folder)
                elif name in host_cases.CASES:
                    errors = host_cases.check(load(path), name, folder)
                elif name == host_cases.DOC_CASE:
                    documentation = (host_cases.DAILY_HEADING + host_cases.DAILY_TEXT if path.parent == HERE
                                     else (path.parents[2] / 'README.md').read_text())
                    errors = host_cases.check_document(documentation)
                elif name in bridge.CASES:
                    adapter = HERE / 'bridge_reference.py' if path.parent == HERE else path.parents[1] / 'adapter/stend_adapter.py'
                    errors = bridge.check(adapter, name, folder)
                elif name == 'schema-canon':
                    schema = HERE / 'profile.schema.json' if path.parent == HERE else path.parent / 'profile.schema.json'
                    errors = [] if schema.read_bytes() == (HERE / 'profile.schema.json').read_bytes() else ['SCHEMA_CANON_CHANGED']
                else:
                    errors = check(load(path), name, folder)
            except Exception:
                errors = ['SUBJECT_LOAD_FAILED']
        print('CELL', name, 'RED' if errors else 'GREEN', ','.join(errors))
        failures += bool(errors)
    print('CELLS', len(chosen or ALL_CASES), 'FAILURES', failures)
    return int(bool(failures))


def stabs():
    # A full honest control is mandatory before mutant attribution.
    if run_cells(HERE / 'reference.py'):
        print('RED: HONEST_CONTROL_FAILED')
        return 1
    survivors = 0
    for name, (case, neighbor, diagnosis) in STABS.items():
        if case in cli_cases.CASES:
            red = cli_cases.check(HERE / 'reference.py', case, Path(tempfile.mkdtemp(prefix='agent257-mutant-')),
                                 name.split(':', 1)[0])
            green = cli_cases.check(HERE / 'reference.py', neighbor, Path(tempfile.mkdtemp(prefix='agent257-neighbor-')),
                                   name.split(':', 1)[0])
        elif case in proxy_cases.CASES:
            mutant = Path(tempfile.mkdtemp(prefix='agent257-proxy-mutant-')) / 'model_proxy.py'
            mutant.write_text((HERE / 'proxy_reference.py').read_text().replace(
                'DEFECT = None', 'DEFECT = ' + repr(name.removeprefix('proxy-').split(':', 1)[0])))
            red = proxy_cases.check(mutant, case, Path(tempfile.mkdtemp(prefix='agent257-mutant-')))
            green = proxy_cases.check(mutant, neighbor, Path(tempfile.mkdtemp(prefix='agent257-neighbor-')))
        elif case == host_cases.DOC_CASE:
            red = host_cases.check_document(host_cases.DAILY_HEADING + 'AGENT-HOST исполняет лимит $2 в сутки.\n')
            green = host_cases.check(load(HERE / 'reference.py'), neighbor, Path(tempfile.mkdtemp(prefix='agent257-neighbor-')))
        elif case in host_cases.CASES:
            module = load(HERE / 'reference.py')
            module.DEFECT = name.split(':', 1)[0]
            red = host_cases.check(module, case, Path(tempfile.mkdtemp(prefix='agent257-mutant-')))
            green = host_cases.check(module, neighbor, Path(tempfile.mkdtemp(prefix='agent257-neighbor-')))
        elif case in bridge.CASES:
            mutant = Path(tempfile.mkdtemp(prefix='agent257-bridge-mutant-')) / 'adapter.py'
            mutant.write_text((HERE / 'bridge_reference.py').read_text().replace(
                'DEFECT = None', 'DEFECT = ' + repr(name.removeprefix('bridge-'))))
            red = bridge.check(mutant, case, Path(tempfile.mkdtemp(prefix='agent257-mutant-')))
            green = bridge.check(mutant, neighbor, Path(tempfile.mkdtemp(prefix='agent257-neighbor-')))
        else:
            module = load(HERE / 'reference.py')
            stages = ('config', 'bootstrap', 'audit', 'up', 'health', 'service', 'cleanup')
            targeted = name.startswith(tuple(stage + '-' for stage in stages))
            module.DEFECT = name.split('-', 1)[1] if targeted else name.split(':', 1)[0]
            module.DEFECT_AT = name.split('-', 1)[0] if targeted else None
            red = check(module, case, Path(tempfile.mkdtemp(prefix='agent257-mutant-')))
            green = check(module, neighbor, Path(tempfile.mkdtemp(prefix='agent257-neighbor-')))
        named = diagnosis in red
        honest = not green
        print('STAB', name, 'NAMED_RED', named, 'HONEST_NEIGHBOR', honest)
        survivors += not (named and honest)
    print('STABS', len(STABS), 'ZHIVYH', survivors)
    return int(bool(survivors))


def syntax():
    for path in HERE.glob('*.py'):
        ast.parse(path.read_text(), filename=str(path))
    schema = json.loads((HERE / 'profile.schema.json').read_text())
    jsonschema.Draft202012Validator.check_schema(schema)
    failures = 0
    for path in HERE.glob('*.sh'):
        result = subprocess.run(['bash', str(ROOT / 'scripts/validate_std.sh'), 'bash', str(path)],
                                capture_output=True, text=True, timeout=60)
        if result.returncode:
            print(result.stdout, end='')
            print(result.stderr, end='')
        failures += bool(result.returncode)
    print('SYNTAX', failures)
    return int(bool(failures))


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--repo', type=Path)
    group.add_argument('--model', action='store_true')
    group.add_argument('--stabs', action='store_true')
    group.add_argument('--catalog', action='store_true')
    group.add_argument('--sintaksis', action='store_true')
    group.add_argument('--installation', action='store_true')
    group.add_argument('--live', action='store_true')
    parser.add_argument('--config', type=Path)
    parser.add_argument('--case', choices=ALL_CASES)
    args = parser.parse_args()
    os.environ['PYTHONDONTWRITEBYTECODE'] = '1'
    if args.catalog:
        print('CELLS', len(ALL_CASES), 'STABS', len(STABS))
        for name, data in CASES.items():
            print('CASE', name, 'OPERATION', data[0], 'RC', data[2], 'OUT', data[3])
        for name, (case, neighbor, diagnosis) in STABS.items():
            print('BINDING', name, 'CASE', case, 'NEIGHBOR', neighbor, 'DIAGNOSIS', diagnosis)
        for name in bridge.CASES:
            print('CASE', name, 'BOUNDARY', 'stage/ready')
        print('CASE schema-canon BOUNDARY JSON-Schema-byte-canon')
        for name in proxy_cases.CASES:
            print('CASE', name, 'BOUNDARY', 'model-proxy-CLI/HTTP')
        for name in host_cases.CASES:
            print('CASE', name, 'BOUNDARY', 'operator-host-prepare')
        print('CASE', host_cases.DOC_CASE, 'BOUNDARY', 'daily-limit-documentation-canon')
        for name, (operation, seam, payload, rc, output) in cli_cases.CASES.items():
            print('CASE', name, 'OPERATION', operation, 'BOUNDARY', 'CLI/__main__/' + seam,
                  'RC', rc, 'OUT', output.rstrip('\n') or '<empty-signal-control>')
        return 0
    if args.sintaksis:
        return syntax()
    if args.stabs:
        return stabs()
    if args.installation:
        return installation.check(ROOT)
    if args.live:
        return live.run(ROOT, args.config)
    return run_cells(HERE / 'reference.py' if args.model else args.repo.resolve() / SUBJECT,
                     [args.case] if args.case else None)


if __name__ == '__main__':
    raise SystemExit(main())
