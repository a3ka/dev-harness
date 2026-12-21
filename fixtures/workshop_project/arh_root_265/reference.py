#!/usr/bin/env python3
"""265: pinned real adapter plus the single proposed delta; mutations by branch."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
BASE = '48760092f91179e7c6f4a754a5baafc170444986'
SUBJECT = 'scripts/architecture_object.py'
ROOT_PAIR = ", '--root', a.repo"
GATE_TAIL = "'--object', a.head, '--session', a.critic_session"


def blob(path):
    p = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':' + path], capture_output=True)
    if p.returncode:
        raise RuntimeError('PINNED_OBJECT_UNAVAILABLE ' + path)
    return p.stdout


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('MODEL_ANCHOR ' + repr(old))
    return text.replace(old, new)


def repair(original):
    return replace(original.decode(), GATE_TAIL + ROOT_PAIR, GATE_TAIL).encode()


# red, honest neighbor, exact wrong outcome. Only observable branches are named.
LINKS = {
    'return-judge-root': ('project-accept', 'station-accept', (1, 'CRITIC_TRACE_REJECTED\n', '')),
    'always-accept': ('project-wrong-pr', 'project-accept', (0, 'EXTERNAL_VERDICT_READY\n', '')),
    'skip-trace-gate': ('project-other-object', 'project-accept', (0, 'EXTERNAL_VERDICT_READY\n', '')),
    'model-from-trace': ('project-other-model', 'project-accept', (0, 'EXTERNAL_VERDICT_READY\n', '')),
}


def mutant(name, original):
    text = repair(original).decode()
    if name == 'return-judge-root':
        text = replace(text, GATE_TAIL, GATE_TAIL + ROOT_PAIR)
    elif name == 'always-accept':
        text = replace(text, '    a = ap.parse_args()\n',
                       "    a = ap.parse_args()\n    print('EXTERNAL_VERDICT_READY')\n    return 0\n")
    elif name == 'skip-trace-gate':
        text = replace(text, '    if gate.returncode:\n', '    if False:\n')
    elif name == 'model-from-trace':
        text = replace(text, GATE_TAIL,
                       GATE_TAIL + ", '--assigned-model', rows.split('\\t')[1]")
    else:
        raise ValueError(name)
    return text.encode()
