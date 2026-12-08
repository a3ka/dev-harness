#!/usr/bin/env python3
"""Закреплённая настоящая установка; единственная модельная дельта — кеш карты."""
from pathlib import Path
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = 'a84e8409ea1211b4fcf5f552b845410265cdc682'
FILES = ('scripts/zamok_predmeta.sh', 'scripts/check_closed_subject.sh', 'scripts/lib_closed_subject.sh',
         'scripts/lib_klass_nahodki.py', 'scripts/lib_karta_sdachi.sh', 'scripts/karta_registry.py',
         'registry/karta-exceptions.json', 'registry/karta-exceptions.schema.json',
         'config/subject-groups.json')
# Н-39: (мутация, различающий вход, точная причина); честный сосед указан отдельно.
MUTATIONS = {
    'blind-tree': ('head, sorted(history)', "'unchanged', []",
                   [('tree-change', 'TREE_NOT_INVALIDATED'),
                    ('history-change', 'HISTORY_NOT_INVALIDATED')], 'warm-read'),
    'beside-map': ("directory = state / 'karta-cache'", "directory = repo / 'verdicts' / '.karta-cache'",
                   [('first-write', 'CACHE_IN_REPO')], 'uncached-policy'),
    'blind-object': ('str(repo.resolve()), object_id, head', "str(repo.resolve()), 'constant', head",
                     [('object-change', 'OBJECT_NOT_INVALIDATED')], 'warm-read'),
    'blind-map': ('path, blob, composition]', 'path, blob, []]',
                  [('map-change', 'MAP_NOT_INVALIDATED'), ('grammar-change', 'MAP_NOT_INVALIDATED')], 'warm-read'),
    'no-write': ('if result.returncode == 0:', 'if False:', [('warm-read', 'CACHE_NOT_READ')], 'uncached-policy'),
    'no-read': ('if row is not None:', 'if False:', [('warm-read', 'CACHE_NOT_READ')], 'first-write'),
    'invalid-not-cached': ("elif result.returncode == 1 and result.stdout and result.stderr == '':",
                           'elif False:', [('invalid-map', 'INVALID_NOT_CACHED')], 'warm-read'),
    'accept-empty': ('if valid_entry(row[0], row[1]):', 'if True:',
                     [('cache-empty', 'CORRUPT_CACHE_ACCEPTED'),
                      ('cache-truncated', 'CORRUPT_CACHE_ACCEPTED')], 'warm-read'),
    'all-refs': ("'rev-list', 'HEAD'", "'rev-list', '--all'",
                 [('future-refs', 'CACHE_NOT_READ'),
                  ('foreign-future-refs', 'CACHE_NOT_READ')], 'history-change'),
}


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('MODEL_ANCHOR_CHANGED ' + repr(old))
    return text.replace(old, new, 1)


def source(target, candidate=None, mutant=None):
    target.mkdir(parents=True)
    archive = subprocess.run(['git', '-C', str(ROOT), 'archive', BASE, 'scripts', 'registry',
                              'harness.project.json', 'ops/server/validators.tsv'], capture_output=True)
    if archive.returncode:
        raise RuntimeError('PINNED_BASE_UNAVAILABLE ' + archive.stderr.decode())
    subprocess.run(['tar', '-xf', '-', '-C', str(target)], input=archive.stdout, check=True)
    if candidate is not None:
        (target / 'config').mkdir(exist_ok=True)
        for path in FILES:
            if not (candidate / path).is_file():
                raise RuntimeError('SUBJECT_UNAVAILABLE ' + str(candidate / path))
            shutil.copyfile(candidate / path, target / path)
        return
    lib = target / 'scripts/lib_klass_nahodki.py'
    text = lib.read_text()
    text = replace(text, 'import argparse\n', 'import argparse\nfrom cache239 import cached_karta\n')
    text = replace(text, 'def check(root, repo, state, role):', 'def check(root, repo, state, role, object_id=None):')
    text = replace(text, 'p = karta(root, repo, path, blob)',
                   'p = cached_karta(karta, root, repo, path, blob, state, object_id)')
    text = replace(text, "p.add_argument('--repo', type=Path, required=True)",
                   "p.add_argument('--object', default=None)\n    p.add_argument('--repo', type=Path, required=True)")
    text = replace(text, 'args.repo, args.sostojanie, args.role)',
                   'args.repo, args.sostojanie, args.role, args.object or None)')
    lib.write_text(text)
    door = target / 'scripts/zamok_predmeta.sh'
    text = replace(door.read_text(), 'python3 "$seam" --repo "$1" --sostojanie "$2" --role "$3"',
                   'python3 "$seam" --repo "$1" --sostojanie "$2" --role "$3" --object "${4:-}"')
    text = replace(text, 'critic|adversary|reviewer) klass171 "$REPO" "$SOST" "$agent" || exit "$?" ;;',
                   'critic|adversary|reviewer)\n          o="$(object_iz "$task")"\n'
                   '          case "$o" in ok:*) o="${o#ok:}" ;; *) o="" ;; esac\n'
                   '          klass171 "$REPO" "$SOST" "$agent" "$o" || exit "$?" ;;')
    door.write_text(text)
    cache = HERE.joinpath('cache_model.py').read_text()
    if mutant:
        old, new, _, _ = MUTATIONS[mutant]
        cache = replace(cache, old, new)
    (target / 'scripts/cache239.py').write_text(cache)
