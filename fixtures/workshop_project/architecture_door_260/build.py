#!/usr/bin/env python3
"""Reference delta over immutable production 252; mutations are executable links."""
from pathlib import Path
from pinned import blob, replace, SUBJECT

HERE = Path(__file__).resolve().parent


def model():
    text = blob(SUBJECT)
    text = replace(text, '[ "$#" -eq 12 ] ||', '[ "$#" -eq 12 ] || [ "$#" -eq 14 ] ||')
    text = replace(text, 'options = sys.argv[5:]', "options = sys.argv[5:]\nlevel = 'L1'\nif options[-2:] == ['--level', 'L2']:\n    level = 'L2'\n    options = options[:-2]")
    text = replace(text, "fields['фаза'] != 'L1'", "fields['фаза'] != level")
    text = replace(text, "(?:нет|SANKCIJA-[A-Za-z0-9._-]+)", "(?:нет|SANKCIJA-[A-Za-z0-9._-]+|R-[0-9]{4})")
    start = text.index("check = subprocess.run(['npm'")
    stop = text.index("\ncall(['gh', 'pr', 'merge'", start)
    old = text[start:stop]
    new = """if level == 'L2':
    l2 = subprocess.run(['python3', str(harness / 'scripts/architecture_l2.py'),
                         project, number, sha, repo], capture_output=True, text=True)
    if l2.returncode:
        print(l2.stdout, end='')
        print(l2.stderr, end='', file=sys.stderr)
        raise SystemExit(l2.returncode)
else:
""" + ''.join('    ' + line + '\n' for line in old.splitlines())
    return text[:start] + new + text[stop:]


# Each link names a discriminating case and an honest equivalent input.
LINKS = {
    'owner-absent': ('l2-no-record', 'l2-owner', 'l2', "if len(matches) != 1:", "if not matches:\n            return 0\n        if len(matches) != 1:"),
    'foreign-pair': ('l2-other-head-record', 'l2-owner', 'l2', "and r['pr'] == int(number) and r['head'] == sha", "and True"),
    'stale-before': ('l2-stale-before', 'l2-owner', 'l2', "if before_digest != record['beforeDigest']:", "if False:"),
    'stale-delta': ('l2-stale-delta', 'l2-owner', 'l2', "hashlib.sha256(delta).hexdigest() != record['deltaSha256']", "False"),
    'pr-record': ('l2-pr-record-only', 'l2-owner', 'l2', "source = json.loads(trusted_blob(project, protected, SOURCE))", "source = json.loads((Path(project) / SOURCE).read_text()) if (Path(project) / SOURCE).is_file() else json.loads(trusted_blob(project, protected, SOURCE))"),
    'schema-no-check': ('l2-schema-invalid-keyword', 'l2-owner', 'l2', 'Draft202012Validator.check_schema(schema)', 'pass'),
    'schema-empty-allowed': ('l2-schema-empty', 'l2-owner', 'l2', 'Draft202012Validator.check_schema(schema)', 'Draft202012Validator.check_schema(schema)\n        if schema == {}:\n            return schema'),
    'schema-error-is-record': ('l2-schema-type-invalid', 'l2-owner', 'l2', "print('DOOR_INFRA_ERROR: schema unavailable: ' + str(error), file=sys.stderr)\n        raise SystemExit(2)", "deny('L2_OWNER_APPROVAL_INVALID')"),
    'base-not-protected': ('l2-base-outside-protected', 'l2-owner', 'l2', 'for ref in (sha, protected):', 'for ref in (sha,):'),
    'candidate-is-baseline': ('l2-owner-snapshot-differs', 'l2-owner', 'l2', "check(approved_path, record['afterDigest'], tmp / 'final-report.json')", "check(snapshot, record['afterDigest'], tmp / 'final-report.json')"),
    'phase-wrong-level': ('l1-l2-phase', 'l1', 'merge', "fields['фаза'] != level", "fields['фаза'] not in ('L1', 'L2')"),
    'exception-any-text': ('exception-text', 'exception-r', 'merge', "r'(?:нет|SANKCIJA-[A-Za-z0-9._-]+|R-[0-9]{4})'", "r'.*'"),
    'wrong-head': ('other-head', 'l1', 'merge', 'if evidence_object != sha:', 'if False:'),
    'red-ci': ('ci-red', 'l1', 'merge', "if any(run.get('status') != 'completed' or run.get('conclusion') != 'success'", "if any(False"),
    'self-author': ('critic-is-author', 'l1', 'merge', 'if len({author_session, critic_session, merger_session}) != 3:', 'if False:'),
    'self-merger': ('merger-is-critic', 'l1', 'merge', 'if len({author_session, critic_session, merger_session}) != 3:', 'if False:'),
    'trace-unbound': ('trace-other-head', 'l1', 'merge', "for session, roles in ((author_session, ('architect', 'architecture-steward')),\n                       (critic_session, ('critic',)), (merger_session, ('orchestrator',))):", "for session, roles in ():"),
    'baseline-bypass': ('l2-final-fail', 'l2-owner', 'l2', "if (rc != 0 or final.get('baselineStatus') != 'PASS'\n                    or final.get('requiredModelGate') != 'PASS'\n                    or final.get('incompatibleContracts')):", "if False:"),
    'no-head-pin': ('l2-owner', 'ci-red', 'merge', "'--merge', '--match-head-commit', sha", "'--merge'"),
    'external-no-trace': ('external-trace-other-head', 'external-verdict', 'judge', 'if gate.returncode:', 'if False:'),
}


def files():
    wrapper = '''case "${1:-}" in
    architecture-prepare|architecture-verdict)
        exec python3 "$(dirname "${BASH_SOURCE[0]}")/architecture_object.py" "$@" ;;
esac
'''
    judge = replace(blob('scripts/pre_judge.sh'), 'set -uo pipefail', wrapper + 'set -uo pipefail')
    return {SUBJECT: model(), 'scripts/architecture_l2.py': (HERE / 'l2_model.py').read_text(),
            'config/architecture_l2.schema.json': (HERE / 'approval.schema.json').read_text(),
            'scripts/pre_judge.sh': judge, 'scripts/architecture_object.py': (HERE / 'judge_model.py').read_text()}


def mutated(name, source=None):
    result = files() if source is None else dict(source)
    _, _, target, old, new = LINKS[name]
    path = (SUBJECT if target == 'merge' else 'scripts/architecture_object.py'
            if target == 'judge' else 'scripts/architecture_l2.py')
    result[path] = replace(result[path], old, new)
    return result
