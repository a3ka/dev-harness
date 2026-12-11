#!/usr/bin/env python3
"""253: pinned installation, real Git worlds, addressable dishonest deltas."""
from pathlib import Path
import json
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '9dcec3fb7089fa2f08bf8aaf56c07e056a0def6f'
FILES = ('scripts/lib_klass_nahodki.py', 'scripts/lib_karta_sdachi.sh',
         'scripts/karta_registry.py', 'scripts/validate_std.sh',
         'registry/karta-exceptions.json', 'registry/karta-exceptions.schema.json',
         'ops/server/validators.tsv')
# Only code owns the distinguishing branch and honest neighbour (Н-39).
LINKS = {
    'blind-tool': ('tool-grammar', 'COMPOSITION_NOT_INVALIDATED', 'warm-object'),
    'blind-reference': ('reference-removed', 'REFERENCE_STALE', 'warm-object'),
    'blind-integrity': ('cache-truncated', 'CORRUPT_CACHE_ACCEPTED', 'warm-object'),
    'cached-decision': ('ledger-live', 'LIVE_DECISION_CACHED', 'warm-object'),
    'legacy-accepted': ('legacy239', 'LEGACY239_ACCEPTED', 'warm-object'),
    'always-cold': ('warm-object', 'CACHE_NOT_REUSED', 'cold-direct'),
    'blob-blind': ('second-blob', 'BLOB_ALIAS', 'warm-object'),
    'phase-blind': ('reference-phase', 'REFERENCE_STALE', 'warm-object'),
    'blind-schema': ('tool-schema', 'COMPOSITION_NOT_INVALIDATED', 'warm-object'),
    'blind-data': ('tool-data', 'COMPOSITION_NOT_INVALIDATED', 'warm-object'),
    'mixed-rc0-cold': ('cache-mixed-rc0', 'CACHE_NOT_REUSED', 'negative-warm'),
    'blind-history': ('reference-history-only', 'REFERENCE_STALE', 'reference-warm'),
}
MUTATIONS = {
    'blind-tool': ('composition = [(name, digest((root / name).read_bytes())',
                   'composition = [(name, "constant" if name.endswith(".sh") else digest((root / name).read_bytes())'),
    'blind-reference': ('context = [str(repo.resolve()), path, digest(history), digest(current)]',
                        'context = [str(repo.resolve()), path]'),
    'blind-integrity': ('return bool(payload) and digest(payload.encode()) == checksum', 'return bool(payload)'),
    'always-cold': ('if row is not None and valid(*row):', 'if False:'),
    'blob-blind': ('json.dumps([blob, composition, context]', 'json.dumps(["constant", composition, context]'),
    'phase-blind': ('context = [str(repo.resolve()), path, digest(history), digest(current)]',
                    'context = [str(repo.resolve()), digest(history), digest(current)]'),
    'blind-schema': ('composition = [(name, digest((root / name).read_bytes())',
                     'composition = [(name, "constant" if name.endswith("schema.json") else digest((root / name).read_bytes())'),
    'blind-data': ('composition = [(name, digest((root / name).read_bytes())',
                   'composition = [(name, "constant" if name.endswith("exceptions.json") else digest((root / name).read_bytes())'),
    'mixed-rc0-cold': ('cacheable = result.stdout and (result.returncode == 0 or',
                       'cacheable = warnings_only and result.stdout and (result.returncode == 0 or'),
    'blind-history': ('context = [str(repo.resolve()), path, digest(history), digest(current)]',
                      'context = [str(repo.resolve()), path, "constant", digest(current)]'),
}


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('MODEL_DELTA_NOT_UNIQUE ' + old)
    return text.replace(old, new, 1)


def source(target, candidate=None, mutant=None, canonical=False):
    target.mkdir(parents=True)
    archive = subprocess.run(['git', '-C', str(ROOT), 'archive', BASE, 'scripts', 'registry',
                              'harness.project.json', 'ops/server/validators.tsv',
                              'config/subject-groups.json'], capture_output=True, check=True)
    subprocess.run(['tar', '-xf', '-', '-C', str(target)], input=archive.stdout, check=True)
    if canonical:
        return
    if candidate is not None:
        for path in FILES:
            shutil.copyfile(candidate / path, target / path)
        return
    lib = target / 'scripts/lib_klass_nahodki.py'
    text = replace(lib.read_text(), 'import argparse\n', 'import argparse\nfrom cache253 import cached\n')
    start = text.index('    if kesh is None:\n', text.index('def karta_cached('))
    end = text.index('\n\ndef negative_razbor(', start)
    text = text[:start] + '    return cached(karta, root, repo, path, blob, kesh)\n' + text[end:]
    if mutant == 'cached-decision':
        text = replace(text, 'def check(root, repo, state, role, object_id=None):',
                       'def uncached_check(root, repo, state, role, object_id=None):')
        wrapper = '''
def check(root, repo, state, role, object_id=None):
    import io
    import contextlib
    target = state / 'dishonest-decision.json'
    if target.exists():
        rc, stdout, stderr = json.loads(target.read_text())
    else:
        out, err = io.StringIO(), io.StringIO()
        with contextlib.redirect_stdout(out), contextlib.redirect_stderr(err):
            rc = uncached_check(root, repo, state, role, object_id)
        stdout, stderr = out.getvalue(), err.getvalue()
        target.write_text(json.dumps([rc, stdout, stderr]))
    print(stdout, end='')
    print(stderr, end='', file=sys.stderr)
    return rc

'''
        text = replace(text, 'def main():\n', wrapper + 'def main():\n')
    lib.write_text(text)
    model = (HERE / 'cache_model.py').read_text()
    if mutant in MUTATIONS:
        model = replace(model, *MUTATIONS[mutant])
    if mutant == 'legacy-accepted':
        model = replace(model, "entry_key = key(root, repo, path, blob)",
                        "entry_key = key(root, repo, path, blob)\n    "
                        "legacy = cache.prochitat(cache.kljuch(path, blob))\n    "
                        "if legacy is not None:\n        return subprocess.CompletedProcess([], 0, legacy, '')")
    (target / 'scripts/cache253.py').write_text(model)


def git(repo, *args, author='critic'):
    p = subprocess.run(['git', '-C', str(repo), '-c', 'user.name=' + author,
                        '-c', 'user.email=' + author + '@test.local', '-c', 'commit.gpgsign=false', *args],
                       capture_output=True, check=True)
    return p.stdout.decode().strip()


def put(repo, name, body):
    path = repo / name
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(body)


def verdict(subject='361', call=1, status='блок', linked=False):
    text = f'FAIL\nOBJECT={"a" * 40}\nСУД: предмет={subject}; роль=critic; вызов={call}; сессия=Judge{subject};\n## Карта классов\n'
    for number in range(1, 18):
        value = status if number == 6 else 'н/п'
        text += f'К-{number:02}: ' + ('без изменений с вызова 1' if linked else value + ' — вход') + '\n'
    return text


def world(base, installation):
    repo, state = base / 'repo', base / 'state'
    repo.mkdir(); state.mkdir()
    git(repo, 'init', '-q', '-b', 'main')
    git(repo, 'remote', 'add', 'origin', 'https://example.invalid/world253.git')
    profile = json.loads((installation / 'harness.project.json').read_text())
    profile.pop('contextPack', None)
    profile['repoId'] = 'world253'
    profile['git']['canonicalRemote'] = 'https://example.invalid/world253.git'
    profile['judges'] = {}
    put(repo, 'harness.project.json', json.dumps(profile))
    put(repo, 'registry/harness-project.json', (installation / 'registry/harness-project.json').read_text())
    put(repo, '.github/workflows/ci.yml', 'name: fixture\n')
    records = []
    paths = []
    for subject in ('361', '362'):
        path = f'verdicts/critic/contracts-{subject}-v1.md'
        put(repo, path, verdict(subject))
        git(repo, 'add', '.'); git(repo, 'commit', '-qm', subject)
        records.append(dict(t='START', repoId='world253', subjectId=subject,
                            klass='sudja', rol='critic', object='a' * 40, holder='Judge' + subject))
        paths.append(path)
    (state / 'uchet.jsonl').write_text(''.join(json.dumps(row) + '\n' for row in records))
    return repo, state, paths, records
