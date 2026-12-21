"""Н-39: адресные связи живут в коде; у каждого дефекта свой честный сосед."""
import ast
import shutil
import subprocess

from adapter import contextmanager, temporary_directory

LINKS = {
    'exists-only': ('shell/fail', 'shell/verdict-descendant'),
    'no-object': ('shell/nonancestor', 'shell/verdict-descendant'),
    'equal-only': ('shell/verdict-descendant', 'shell/approved-no-verdict'),
    'any-tail': ('shell/tail-code', 'shell/verdict-descendant'),
    'first-accept': ('shell/late-fail', 'shell/verdict-descendant'),
    'any-role': ('shell/role-adversary', 'shell/verdict-descendant'),
    'foreign-record-role': ('shell/record-role-critic', 'shell/empty-reviews'),
    'untracked': ('shell/untracked', 'shell/verdict-descendant'),
    'self-author': ('shell/self-author', 'shell/verdict-descendant'),
    'require-approved': ('shell/empty-reviews', 'shell/verdict-descendant'),
    'swallow-unknown': ('shell/unknown-object', 'shell/verdict-descendant'),
    'writes-register': ('shell/verdict-descendant', 'shell/fail'),
    'regex-object-count': ('shell/duplicate-object-invalid', 'shell/empty-reviews'),
}
from v2 import LINKS as V2_LINKS
LINKS.update(V2_LINKS)
from f1f2 import LINKS as F1F2_LINKS
LINKS.update(F1F2_LINKS)
from cli_environment import LINKS as CLI_LINKS
LINKS.update(CLI_LINKS)


@contextmanager
def regex_object_mutant(repo):
    """Живой production-мутант: меняется только счёт полей OBJECT."""
    with temporary_directory('mutant259-') as target:
        # Собственная одноразовая установка; не клон и не общий .git.
        # Поверхность дверей: грамматика/схема/пины/реестр + сами scripts.
        for part in ('scripts', 'config', 'ops', 'registry'):
            shutil.copytree(repo / part, target / part)
        for args in (('init', '-q'), ('add', '-A'),
                     ('-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
                      'commit', '-qm', 'fixture installation snapshot')):
            subprocess.run(['git', '-C', str(target), *args], capture_output=True, check=True)
        path = target / 'scripts/lib_fast_track.py'
        source = path.read_text()
        function = next(node for node in ast.parse(source).body
                        if isinstance(node, ast.FunctionDef) and node.name == 'reviewer_accept')
        # Границы — decision и первый Git-запрос OBJECT; остальные ноги прежние.
        decision = next(node for node in function.body if isinstance(node, ast.If)
                        and 'REVIEW_DECISION' in ast.unparse(node.test))
        resolve = next(node for node in function.body if isinstance(node, ast.Expr)
                       and isinstance(node.value, ast.Call)
                       and isinstance(node.value.func, ast.Name) and node.value.func.id == 'git_out')
        if decision.end_lineno >= resolve.lineno - 1:
            raise RuntimeError('MUTANT_ANCHOR: reviewer OBJECT')
        lines = source.splitlines(keepends=True)
        lines[decision.end_lineno:resolve.lineno - 1] = [
            "    objects = re.findall(r'^OBJECT=([0-9a-f]{40})$', text, re.M)\n"
            "    if len(objects) != 1:\n"
            "        raise Refusal(1, 'FAST_TRACK_REVIEW object')\n"
            "    obj = objects[0]\n"]
        path.write_text(''.join(lines))
        yield target
