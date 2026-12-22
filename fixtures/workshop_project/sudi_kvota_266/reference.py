"""Pinned historical helpers; the control is a disposable extension overlay."""
from pathlib import Path
import subprocess
import types

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '9bef08aacee048d3cb3090ca7d82d0751c976545'
EXTENSION = '.omp/extensions/fallback-route.ts'
PROTECTED = ('config/agent_models.json', 'scripts/gen-harness.ts', '.omp/config.yml',
             'scripts/check_sud_model.sh', 'scripts/models_actual.sh', 'scripts/judge_gate.sh',
             'scripts/pre_judge.sh')


def blob(path):
    result = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':' + path], capture_output=True)
    if result.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: pinned source unavailable: ' + path)
    return result.stdout


def helper129():
    path = 'fixtures/workshop_project/fallback_subagent_129/battery.py'
    module = types.ModuleType('stand129_266')
    module.__file__ = str(ROOT / path)
    exec(compile(blob(path), module.__file__, 'exec'), module.__dict__)
    return module


def extension(mutation=''):
    legacy = blob(EXTENSION).decode()
    anchor = 'export default function register('
    if legacy.count(anchor) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: historical registration anchor')
    guard = (HERE / 'quota_guard.ts').read_text()
    marker = "const QUOTA_MUTATION = '';"
    if guard.count(marker) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: mutation anchor')
    guard = guard.replace(marker, 'const QUOTA_MUTATION: string = ' + repr(mutation) + ';')
    return (legacy.replace(anchor, 'function registerLegacy(') + '\n' + guard +
            '\nexport default function register(pi: QuotaApi): void { registerLegacy(pi); registerQuota266(pi); }\n')
