"""Literal fence inputs and production mutants for the I1/I8 regressions."""
import ast
from functools import lru_cache
import os
from pathlib import Path
import shutil
import subprocess
import tempfile

CLASS = 'КЛАСС РИСКА: быстрый'
VECTORS = {
    'mixed': ['```', '~~~', CLASS, '```'],
    'short-close': ['````', '```', CLASS, '````'],
    'text-close': ['```', '``` x', CLASS, '```'],
    'tilde-mixed': ['~~~', '```', CLASS, '~~~'],
    'mixed-crlf': ['```', '~~~', CLASS, '```'],
    'unclosed-mixed': ['```', '~~~', CLASS],
    'closed': ['```text', 'example', '```', CLASS],
    'longer-close': ['```', 'example', '`````', CLASS],
    'indented-close': ['   ~~~text', 'example', '  ~~~~\t ', CLASS],
    'single-unclosed': ['```text', CLASS],
    'same-inside': ['~~~text', CLASS, '~~~'],
    'heading-boundary': ['```', '## Boundary inside fence', '```', CLASS],
    'bt-info': ['``` x`y', '```', CLASS, '```'],
    'u2028': ['Проза до\u2028' + CLASS + '\u2028проза после'],
    'fs': ['Проза до\x1c' + CLASS + '\x1cпроза после'],
    'lazy-quote': ['> цитата владельца', CLASS],
    'lazy-quote-crlf': ['> цитата владельца', CLASS],
    'tilde-bt-info-inside': ['~~~ x`y', CLASS, '~~~'],
    'tilde-bt-info-closed': ['~~~ x`y', '~~~', CLASS],
    'quote-blank': ['> цитата владельца', '', CLASS],
    'quote-blank-crlf': ['> цитата владельца', '', CLASS],
    'single': [CLASS],
    'u2028-lf': ['Проза до\u2028проза после', CLASS],
    'close-four': ['```', '    ```', CLASS, '```'],
    'close-three': ['```', '   ```', CLASS],
}


def apply(lines, case):
    suffix = case.split('-fence-', 1)[1] if '-fence-' in case else None
    if suffix in VECTORS:
        if case.startswith('make-'):
            # Keep ТЕСТ outside both parsers: the mutation must be observable
            # at the class gate, not masked by fast_shape rejecting the card.
            lines.pop(1)
            index = lines.index('')
            lines[index:index] = VECTORS[suffix]
        else:
            lines[1:2] = VECTORS[suffix]
    return lines


PATHSPEC_ENV = {
    'literal': 'GIT_LITERAL_PATHSPECS', 'glob': 'GIT_GLOB_PATHSPECS',
    'noglob': 'GIT_NOGLOB_PATHSPECS', 'icase': 'GIT_ICASE_PATHSPECS',
}


def subject_env(case):
    return {PATHSPEC_ENV[case.split('-env-', 1)[1]]: '1'} if '-env-' in case else {}


def replace_once(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('MUTANT_ANCHOR: ' + repr(old))
    return text.replace(old, new)


@lru_cache(maxsize=None)
def mutant(root, kind):
    """Change only the named production function in a private scripts copy."""
    target = Path(tempfile.mkdtemp(prefix='mutant258-', dir=os.environ.get('TMPDIR', '/tmp')))
    subprocess.run(['git', 'clone', '--shared', '--quiet', str(root), str(target)],
                   check=True, capture_output=True)
    shutil.copytree(root / 'scripts', target / 'scripts', dirs_exist_ok=True)
    path = target / 'scripts/lib_fast_track.py'
    text = path.read_text()
    if kind == 'indent':
        for field in ('FENCE_OPEN', 'FENCE_CLOSE'):
            old = next(line for line in text.splitlines() if line.startswith(field + ' = '))
            text = replace_once(text, old, old.replace('{0,3}', '*'))
        path.write_text(text)
        return target
    names = {'boolean': 'preamble', 'stderr': 'resolve', 'splitlines': 'split_lines',
             'bt-info': 'fence_marker', 'tilde-info': 'fence_marker',
             'lazy': 'preamble', 'pathspec': 'git_env', 'omit-scope': 'scope'}
    name = names[kind]
    node = next(n for n in ast.parse(text).body if isinstance(n, ast.FunctionDef) and n.name == name)
    lines = text.splitlines(keepends=True)
    original = ''.join(lines[node.lineno - 1:node.end_lineno])
    if kind == 'boolean':
        replacement = '''def preamble(text):
    result, fenced = [], False
    for line in text.splitlines():
        if line.startswith('## '):
            break
        if line.startswith('```') or line.startswith('~~~'):
            fenced = not fenced
            continue
        if not fenced:
            result.append(line)
    return result
'''
    elif kind == 'splitlines':
        replacement = 'def split_lines(text):\n    return text.splitlines()\n'
    elif kind == 'bt-info':
        replacement = replace_once(original, "if marker[0] == '`' and '`' in line[match.end():]:",
                                   "if False:")
    elif kind == 'tilde-info':
        replacement = replace_once(original, "if marker[0] == '`' and '`' in line[match.end():]:",
                                   "if '`' in line[match.end():]:")
    elif kind == 'lazy':
        replacement = replace_once(original, 'if quote:', 'if False:')
    elif kind == 'pathspec':
        replacement = replace_once(original,
            "env = {key: value for key, value in os.environ.items() if not key.startswith('GIT_')}",
            'env = dict(os.environ)')
        # Две резервирующие защиты: одиночный rollback маскируется второй.
        for door in ('check_fast_track_scope', 'done_contract', 'make_task', 'spawn_agent', 'zamok_predmeta'):
            shell = target / ('scripts/' + door + '.sh')
            shell.write_text(replace_once(shell.read_text(),
                'GIT_LITERAL_PATHSPECS GIT_GLOB_PATHSPECS GIT_NOGLOB_PATHSPECS GIT_ICASE_PATHSPECS', ''))
    elif kind == 'omit-scope':
        replacement = replace_once(original, "if raw in hit.split(b'\\0'):", 'if False:')
    else:
        if original.count('capture_output=True') != 1:
            raise RuntimeError('MUTANT_ANCHOR: resolve capture')
        replacement = original.replace('capture_output=True', 'stdout=subprocess.PIPE')
    lines[node.lineno - 1:node.end_lineno] = [replacement]
    path.write_text(''.join(lines))
    return target
