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


@lru_cache(maxsize=None)
def mutant(root, kind):
    """Change only the named production function in a private scripts copy."""
    target = Path(tempfile.mkdtemp(prefix='mutant258-', dir=os.environ.get('TMPDIR', '/tmp')))
    subprocess.run(['git', 'clone', '--shared', '--quiet', str(root), str(target)],
                   check=True, capture_output=True)
    shutil.copytree(root / 'scripts', target / 'scripts', dirs_exist_ok=True)
    path = target / 'scripts/lib_fast_track.py'
    text = path.read_text()
    name = 'preamble' if kind == 'boolean' else 'resolve'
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
    else:
        if original.count('capture_output=True') != 1:
            raise RuntimeError('MUTANT_ANCHOR: resolve capture')
        replacement = original.replace('capture_output=True', 'stdout=subprocess.PIPE')
    lines[node.lineno - 1:node.end_lineno] = [replacement]
    path.write_text(''.join(lines))
    return target
