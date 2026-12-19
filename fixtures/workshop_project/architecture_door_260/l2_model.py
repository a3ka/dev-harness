#!/usr/bin/env python3
"""Fixture reference for the explicit L2 path; never installed by the author."""
import hashlib
import json
from pathlib import Path
import subprocess
import sys
import tempfile
from jsonschema import Draft202012Validator, SchemaError

SOURCE = 'governance/decisions/architecture-merges.json'
PROTECTED = 'refs/remotes/origin/main'
SCHEMA = Path(__file__).resolve().parents[1] / 'config/architecture_l2.schema.json'


def deny(reason):
    print(reason)
    raise SystemExit(1)


def run(argv, project, accepted=(0,)):
    p = subprocess.run(argv, cwd=project, capture_output=True)
    if p.returncode not in accepted:
        print('DOOR_INFRA_ERROR: L2 tool unavailable', file=sys.stderr)
        raise SystemExit(2)
    return p


def trusted_blob(project, ref, path):
    entry = run(['git', 'ls-tree', ref, '--', path], project).stdout.split()
    if not entry or entry[0] != b'100644':
        deny('L2_OWNER_APPROVAL_REQUIRED')
    return run(['git', 'show', ref + ':' + path], project).stdout


def load_schema():
    """Require a valid 2020-12 schema AND the act's distinguishing structure.

    The envelope requires format/approvals; array items reference an object
    with all nine binding fields both declared and required. This is a
    structural minimum, not a second instance-validation grammar.
    """
    try:
        schema = json.loads(SCHEMA.read_text())
        Draft202012Validator.check_schema(schema)
        keys = {'decision', 'repository', 'pr', 'head', 'baseCommit',
                'beforeDigest', 'afterDigest', 'deltaSha256', 'snapshot'}
        if not isinstance(schema, dict) or schema.get('type') != 'object':
            raise ValueError('missing envelope object')
        properties = schema.get('properties', {})
        approval = schema.get('$defs', {}).get('approval', {})
        approvals = properties.get('approvals', {})
        if (not {'format', 'approvals'} <= set(schema.get('required', []))
                or not {'format', 'approvals'} <= properties.keys()
                or approvals.get('type') != 'array'
                or approvals.get('items') != {'$ref': '#/$defs/approval'}
                or approval.get('type') != 'object'
                or not keys <= set(approval.get('required', []))
                or not keys <= approval.get('properties', {}).keys()):
            raise ValueError('missing act grammar')
        return schema
    except (OSError, ValueError, TypeError, SchemaError) as error:
        print('DOOR_INFRA_ERROR: schema unavailable: ' + str(error), file=sys.stderr)
        raise SystemExit(2)


def main():
    project, number, sha, repository = sys.argv[1:]
    try:
        protected = run(['git', 'rev-parse', PROTECTED], project).stdout.decode().strip()
        source = json.loads(trusted_blob(project, protected, SOURCE))
        schema = load_schema()
        if next(Draft202012Validator(schema).iter_errors(source), None):
            deny('L2_OWNER_APPROVAL_INVALID')
        matches = [r for r in source['approvals'] if r['repository'] == repository
                   and r['pr'] == int(number) and r['head'] == sha]
        if len(matches) != 1:
            deny('L2_OWNER_APPROVAL_BINDING_MISMATCH')
        record = matches[0]
        base = record['baseCommit']
        for ref in (sha, protected):
            if run(['git', 'merge-base', '--is-ancestor', base, ref], project, (0, 1)).returncode:
                deny('L2_OWNER_APPROVAL_BINDING_MISMATCH')
        delta = run(['git', 'diff', '--binary', '--full-index', '--no-ext-diff',
                     '--no-renames', base, sha, '--'], project).stdout
        if hashlib.sha256(delta).hexdigest() != record['deltaSha256']:
            deny('L2_OWNER_APPROVAL_BINDING_MISMATCH')
        before = trusted_blob(project, base, 'governance/baseline/approved.json')
        approved = trusted_blob(project, protected, record['snapshot'])
        with tempfile.TemporaryDirectory(prefix='l2-260-') as directory:
            tmp = Path(directory)
            before_path, approved_path = tmp / 'before.json', tmp / 'approved.json'
            before_path.write_bytes(before)
            approved_path.write_bytes(approved)
            cli = ['node', 'tooling/checks/cli.js']
            trust = tmp / 'trust.json'
            run(['node', 'tooling/checks/approval-channel.js', '--out', str(trust)], project)
            digest_code = "require('./tooling/checks/release.js').digest(JSON.parse(require('node:fs').readFileSync(process.argv[1], 'utf8')))"
            before_digest = run(['node', '-p', digest_code, str(before_path)], project).stdout.decode().strip()
            if before_digest != record['beforeDigest']:
                deny('L2_OWNER_APPROVAL_BINDING_MISMATCH')
            def check(baseline, digest, report):
                p = run(cli + ['check', '--base', str(baseline), '--base-digest', digest,
                               '--approval-trust', str(trust), '--report', str(report)], project, (0, 1, 2))
                return p.returncode, json.loads(p.stdout)
            rc, initial = check(before_path, before_digest, tmp / 'initial-report.json')
            findings = initial.get('findings', [])
            level = (initial.get('changeClassification') or {}).get('minimumLevel')
            protected_sections = {'resources', 'authority', 'policies', 'repositoryLayout', 'systemModel', 'changeScenarios'}
            if level == 'L3' or any(f.get('section') in protected_sections for f in findings):
                deny('L3_OWNER_APPROVAL_REQUIRED')
            if level != 'L2':
                deny('BASELINE_LEVEL_MISMATCH')
            report = json.loads((tmp / 'initial-report.json').read_text())
            baseline_findings = report.get('baseline', {}).get('findings', [])
            if (rc != 1 or not baseline_findings
                    or [f for f in findings if f.get('severity') == 'error']
                    != [f for f in baseline_findings if f.get('severity') == 'error']):
                deny('BASELINE_NOT_PASS')
            snapshot = tmp / 'candidate.json'
            info = json.loads(run(cli + ['snapshot', '--out', str(snapshot)], project).stdout)
            if info.get('digest') != record['afterDigest']:
                deny('L2_OWNER_APPROVAL_BINDING_MISMATCH')
            # The baseline below is owner-published, NOT the generated candidate.
            rc, final = check(approved_path, record['afterDigest'], tmp / 'final-report.json')
            if (rc != 0 or final.get('baselineStatus') != 'PASS'
                    or final.get('requiredModelGate') != 'PASS'
                    or final.get('incompatibleContracts')):
                deny('BASELINE_NOT_PASS')
        return 0
    except (ValueError, KeyError, TypeError, UnicodeError):
        deny('L2_OWNER_APPROVAL_INVALID')


if __name__ == '__main__':
    sys.exit(main())
