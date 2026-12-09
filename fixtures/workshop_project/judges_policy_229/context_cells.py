"""Census regression through the real CLI and private, versioned Git objects."""
from pathlib import Path
import tempfile

CONTEXT_CASES = ('context-same-role', 'context-hyphen-role',
                 'context-own-parent', 'context-foreign-parent')


def context_case(p, source, name):
    own_role, foreign_role, own_path, foreign_path = {
        'context-same-role': ('implementer', 'implementer', 'scripts/door.sh', 'scripts/door.sh'),
        'context-hyphen-role': ('implementer-glm', 'implementer-glm', 'scripts/door.sh', 'scripts/door.sh'),
        'context-own-parent': ('implementer', 'architect', 'fixtures/family/', 'fixtures/family/probe.py'),
        'context-foreign-parent': ('implementer', 'architect', 'fixtures/family/probe.py', 'fixtures/family/'),
    }[name]
    with tempfile.TemporaryDirectory(prefix='jp229-context-', dir=p.old.GIT_ENV['TMPDIR']) as tmp:
        repo = Path(tmp)
        def git(*args):
            result = p.run(['git', '-C', str(repo), '-c', 'user.name=fixture',
                            '-c', 'user.email=fixture@example.invalid', *args])
            p.command(result, 0)
        git('init', '-q')
        (repo / 'contracts').mkdir()
        foreign = repo / 'contracts/111-foreign.md'
        foreign.write_text('ЗОНА architect: unrelated/file\n')
        git('add', 'contracts')
        git('commit', '-qm', 'earlier non-overlap')
        git('tag', 'frozen/contracts/111/1')
        foreign.write_text(f'ЗОНА {foreign_role}: {foreign_path}\n'
                           'ЗОНА reviewer: verdicts/review/\n')
        git('add', 'contracts')
        git('commit', '-qm', 'latest overlap')
        git('tag', 'frozen/contracts/111/2')
        contract = repo / 'contracts/229-g1-g9-judges-policy.md'
        zones = (f'ЗОНА {own_role}: {own_path}\n'
                 'ЗОНА reviewer: verdicts/review/\nЗОНА architect: unrelated-neighbor/file\n')
        declared = f'ПЕРЕСЕЧЕНИЕ {own_role}: {own_path} — 111 только тест; остальные обязательства сохранены\n'
        tool = p.HERE / 'context.py' if source == p.ROOT else source / 'context.py'
        argv = ['python3', '-B', str(tool), '--repo', str(repo)]
        # Literal oracle precedes both subjects; no census result defines truth.
        expected_green = b'FROZEN 1 BLOBS 1 OVERLAPS 1 MISSING 0\n'
        expected_red = ('FROZEN 1 BLOBS 1 OVERLAPS 1 MISSING 1\n'
                        f'MISSING {own_role} {own_path} 111\n').encode()
        contract.write_text(zones + declared)
        green = p.run(argv)
        p.command(green, 0)
        p.check(green.stdout == expected_green, 'CONTEXT_COMPLETE ' + repr(green.stdout))
        contract.write_text(zones)
        red = p.run(argv)
        p.command(red, 1)
        p.check(red.stdout == expected_red, 'CONTEXT_MISSING ' + repr(red.stdout))
