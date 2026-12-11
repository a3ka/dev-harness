#!/usr/bin/env python3
"""Reference delta to the pinned 186 door; not a production patch."""
from pathlib import Path
import subprocess

BASE = '1304c788278bb0efbb53eec3a9cfaaef6b9fdcbf'
SUBJECT = 'scripts/merge_architecture_pr.sh'
DEPENDENCIES = ('scripts/check_sud_model.sh', 'scripts/models_actual.sh', 'scripts/roles.ts')
ROOT = Path(__file__).resolve().parents[3]


def pinned(path):
    p = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':' + path],
                       capture_output=True, check=True)
    return p.stdout.decode('utf-8')


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('MODEL_ANCHOR ' + repr(old))
    return text.replace(old, new)


def model():
    text = pinned(SUBJECT)
    text = replace(text, '[ "$#" -eq 2 ] || usage',
                   '[ "$#" -eq 12 ] || { printf "%s\\n" EVIDENCE_ARGUMENT_INVALID; exit 1; }')
    text = replace(text, 'exec python3 - "$PROJECT" "$PR_NUMBER" "$ARCH_REPO" "$CRITIC_LOGINS" "$REGISTRY"',
                   'exec python3 - "$PROJECT" "$PR_NUMBER" "$ARCH_REPO" "$CRITIC_LOGINS" "$REGISTRY" "${@:3}"')
    text = replace(text, 'import json\n', 'import json\nimport os\nimport tempfile\nfrom pathlib import Path\n')
    start = text.index("operator_response = gh_json(")
    end = text.index('\nruns = []', start)
    text = text[:start] + (Path(__file__).parent / 'evidence_model.py').read_text() + text[end:]
    return text


# Each mutation has one distinguishing input and a conformant neighbor.
# Infrastructure errors, a wrong refusal, and syntax errors never count as a catch.
LINKS = {
    'foreign-head': ('other-head', 'one-account', "if evidence_object != sha:", "if False:"),
    'fail-accepted': ('fail', 'one-account', "if lines[0] != 'accept':", "if False:"),
    'self-judge': ('critic-is-author', 'one-account', "if len({author_session, critic_session, merger_session}) != 3:", "if False:"),
    'wrong-model': ('model-foreign', 'one-account', "if fields['модель-факт'] != critic_model:", "if False:"),
    'worktree-evidence': ('worktree-repair', 'one-account', "raw = git_evidence('show', evidence_ref + ':' + verdict)", "raw = (harness / verdict).read_text()"),
    'unreachable': ('unreachable-ref', 'one-account', "if not admitted:", "if False:"),
    'skip-trace': ('trace-author-denied', 'one-account', "if row != (role, model, 'allowed', session, expected_object):", "if False:"),
    'unpinned-merge': ('one-account', 'ci-red', "'--merge', '--match-head-commit', sha", "'--merge'"),
}

def mutate(text, name):
    _, _, old, new = LINKS[name]
    return replace(text, old, new)
