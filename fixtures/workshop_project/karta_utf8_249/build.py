#!/usr/bin/env python3
"""249: apply an address-only model delta to a disposable pinned installation."""
import io
import subprocess
import tarfile
from pathlib import Path

BASE = '9e9ec0b0eca96ebb87e7a80b2a72da4c88f66fa2'
LINKS = {
    'silent-skip': ('history-8192', 'clean-reference'),
    'all-errors': ('registry-invalid', 'clean-reference'),
    'current-replace': ('current-head', 'clean-direct'),
    'missing-found': ('missing-reference', 'clean-reference'),
    'parent-dir-only': ('moved-to-other-subdir', 'history-subdir-absent'),
}


def replace(path, old, new):
    text = path.read_text()
    if text.count(old) != 1:
        raise RuntimeError('MODEL_DELTA_NOT_UNIQUE ' + str(path))
    path.write_text(text.replace(old, new))


def install(repo, target, model=False, stab=None):
    data = subprocess.run(['git', '-C', str(repo), 'archive', BASE, 'scripts', 'registry', 'config', 'ops/server/validators.tsv'],
                          capture_output=True, check=True).stdout
    target.mkdir()
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        archive.extractall(target, filter='data')
    if not model:
        # External candidate supplies production, not a local mock.
        import shutil
        for name in ('scripts', 'registry', 'config'):
            shutil.copytree(repo / name, target / name, dirs_exist_ok=True)
        return
    registry = target / 'scripts/karta_registry.py'
    replace(registry, '    return p.stdout.decode()\n', '    return p.stdout\n')
    replace(registry, "        body = git(root, 'cat-file', '-p', blob)\n", '''        raw = git(root, 'cat-file', '-p', blob)
        try:
            body = raw.decode('utf-8')
        except UnicodeDecodeError as error:
            if len(sys.argv) != 6 or sys.argv[3] != '--historical':
                raise
            commit, path = sys.argv[4:6]
            # Never tolerate any blob still present in the current critic tree.
            entries = subprocess.run(['git', '-C', root, 'ls-tree', '-r', 'HEAD', '--',
                                      'verdicts/critic/'], capture_output=True, check=True).stdout
            if any(row.split(b'\\t', 1)[0].split()[-1].decode() == blob
                   for row in entries.splitlines()):
                raise
            print('ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(
                {'commit': commit, 'path': path, 'blob': blob, 'reason': 'blob не UTF-8: ' + str(error)},
                ensure_ascii=False, separators=(',', ':')), file=sys.stderr)
            return 3
''')
    library = target / 'scripts/lib_karta_sdachi.sh'
    replace(library, '    python3 -B "$K232_SCRIPTS/karta_registry.py" "$1" "$2"\n',
            '    python3 -B "$K232_SCRIPTS/karta_registry.py" "$@"\n')
    old = '''        telo="$(karta_tekst_bloha "$root" "$blob")" || { printf '%s' "$telo"; return 1; }'''
    new = '''        rc=0
        telo="$(karta_tekst_bloha "$root" "$blob" --historical "${blob_kommit[$blob]:-}" "$f")" || rc=$?
        [ "$rc" != 3 ] || continue
        [ "$rc" = 0 ] || { printf '%s' "$telo"; return 1; }'''
    replace(library, old, new)
    if stab == 'silent-skip':
        replace(registry, "            print('ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(\n                {'commit': commit, 'path': path, 'blob': blob, 'reason': 'blob не UTF-8: ' + str(error)},\n                ensure_ascii=False, separators=(',', ':')), file=sys.stderr)\n", '')
    elif stab == 'all-errors':
        replace(library, '[ "$rc" != 3 ] || continue', '[ "$rc" = 0 ] || continue')
    elif stab == 'current-replace':
        replace(registry, '        body = raw.decode()\n', "        body = raw.decode('utf-8', 'replace')\n")
        replace(registry, "            body = raw.decode('utf-8')\n", "            body = raw.decode('utf-8', 'replace')\n")
    elif stab == 'missing-found':
        replace(library, '''[ -n "${K193_TEKST[$nom]:-}" ] || { printf 'отсутствует вызов %s (%s)' "$nom" "$klass"; return 1; }''',
                '''[ -n "${K193_TEKST[$nom]:-}" ] || { printf 'чисто'; return 0; }''')
        replace(library, '                    [ -z "${videli[$nom]:-}" ] || continue',
                '                    [ -n "${K193_TEKST[$nom]:-}" ] || continue\n'
                '                    [ -z "${videli[$nom]:-}" ] || continue')
    elif stab == 'parent-dir-only':
        replace(registry, "                                      'verdicts/critic/'], capture_output=True, check=True).stdout\n",
                "                                      str(Path(path).parent)], capture_output=True, check=True).stdout\n")
