"""Pinned real public seam, selector repair and explicit child-status control.

This executable control is not the oracle: cases/worlds fix literal outcomes
before invoking it. No production source is modified outside disposable worlds.
"""
import io
from pathlib import Path
import subprocess
import tarfile

ROOT = Path(__file__).resolve().parents[3]
BASE = 'b52e7cb4bf30eefda85f77166a91923da0ea9422'
GUARD = 'scripts/gitw_teg_130.sh'
OLD = '  if [ "${#names[@]}" -eq 0 ]; then\n'
SELECTOR = '''  local _st_has=0
  for p in "${names[@]}"; do
    [[ "$p" =~ ^${dir}/${nnn}-[^/]+\\.md$ ]] && { _st_has=1; break; }
  done
  if [ "$_st_has" -eq 0 ]; then
'''


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: MUTATION_ANCHOR ' + repr(old))
    return text.replace(old, new, 1)


def tree_read(project=False):
    indent = '    ' if project else '  '
    path = '.harness/$dir/' if project else '$dir/'
    return indent + 'mapfile -d \'\' -t names < <(objgit ls-tree -z --name-only "$commit" -- "' + path + '" 2>/dev/null)\n'


def checked_read(project=False):
    indent = '    ' if project else '  '
    path = '.harness/$dir/' if project else '$dir/'
    # mapfile consumes all NUL records; wait observes the process-substitution
    # child's exit status, which mapfile itself cannot propagate.
    return tree_read(project) + indent + '''if ! wait "$!"; then
''' + indent + '  otkaz "$short" "дерево под тегом не читается" "ls-tree ' + path + ' упал"\n' + indent + '  return 1\n' + indent + 'fi\n'


def repair_reads(text):
    for project in (False, True):
        text = replace_once(text, tree_read(project), checked_read(project))
    return text


def pinned(path):
    p = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':' + path],
                       capture_output=True)
    if p.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: PINNED_SOURCE ' + path)
    return p.stdout


def materialize(destination, mutation=''):
    p = subprocess.run(['git', '-C', str(ROOT), 'archive', BASE, 'scripts'],
                       capture_output=True)
    if p.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: BASE_SCRIPTS')
    with tarfile.open(fileobj=io.BytesIO(p.stdout)) as archive:
        archive.extractall(destination, filter='data')
    guard = destination / GUARD
    text = repair_reads(replace_once(guard.read_text(), OLD, SELECTOR))
    if mutation == 'whole-directory-empty':
        text = replace_once(text, SELECTOR, OLD)
    elif mutation == 'always-project':
        text = replace_once(text, '  if [ "$_st_has" -eq 0 ]; then\n', '  if true; then\n')
    elif mutation == 'any-markdown':
        text = replace_once(text, '^${dir}/${nnn}-[^/]+\\.md$', '^${dir}/[^/]+\\.md$')
    elif mutation == 'skip-blob':
        text = replace_once(text, '  if ! [ "$blob_main" = "$blob_tag" ]; then\n', '  if false; then\n')
    elif mutation == 'skip-verdict':
        text = replace_once(text, '  vk=1\n', '  vk=$((v + 1))\n')
    elif mutation == 'project-verdict-at-root':
        text = replace_once(text, 'vpath="${pre}verdicts/critic/', 'vpath="verdicts/critic/')
    elif mutation == 'ignore-duplicates':
        text = replace_once(text, '  if [ "$n" -ne 1 ]; then\n', '  if [ "$n" -eq 0 ]; then\n')
    elif mutation in ('swallow-first-read', 'swallow-second-read', 'hotfix-selector-only'):
        reads = {'swallow-first-read': (False,), 'swallow-second-read': (True,),
                 'hotfix-selector-only': (False, True)}[mutation]
        for project in reads:
            text = replace_once(text, checked_read(project), tree_read(project))
    elif mutation:
        raise RuntimeError('NOT_IMPLEMENTED: UNKNOWN_MUTATION ' + mutation)
    guard.write_text(text)
    return destination / 'scripts'
