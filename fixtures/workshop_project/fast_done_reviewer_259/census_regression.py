#!/usr/bin/env python3
"""Настоящий Git: frozen на боковой ветке остаётся в историческом census."""
import json
from pathlib import Path
import subprocess
import tempfile

import context


def main():
    with tempfile.TemporaryDirectory(prefix='census259-') as scratch:
        root = Path(scratch)

        def git(*args):
            return subprocess.check_output(['git', '-C', str(root), *args], text=True).strip()

        git('init', '-q', '--initial-branch=main')
        git('config', 'user.name', 'Fixture')
        git('config', 'user.email', 'fixture@example.invalid')
        git('commit', '-qm', 'seed', '--allow-empty')
        seed = git('rev-parse', 'HEAD')
        git('checkout', '-qb', 'freeze')
        contract = root / 'contracts/099-fixture.md'
        contract.parent.mkdir()
        contract.write_text('ЗОНА implementer: .github/workflows/ci.yml\n')
        git('add', '.')
        git('commit', '-qm', 'foreign frozen on sibling')
        sibling = git('rev-parse', 'HEAD')
        git('tag', 'frozen/contracts/099/1')
        git('checkout', '-q', 'main')
        inherited = root / 'fixtures/workshop_project/fast_track_258/context.json'
        inherited.parent.mkdir(parents=True)
        inherited.write_text(json.dumps({'tags': ['frozen/contracts/099/1']}))
        git('add', '.')
        git('commit', '-qm', 'historical census knows sibling')
        git('tag', 'frozen/contracts/258/1')
        base = git('rev-parse', 'HEAD')
        assert subprocess.run(['git', '-C', str(root), 'merge-base', '--is-ancestor', sibling, base]).returncode == 1
        context.ROOT, context.BASE = root, base
        expected_tags = ['frozen/contracts/099/1', 'frozen/contracts/258/1']
        expected_row = 'ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только 235; остальное неизменно'
        tags = context.capture_tags()
        assert tags == expected_tags, ('SIBLING_FROZEN_MISSING', tags)
        census = context.load('census235_regression259', context.HERE.parents[2] / 'fixtures/workshop_project/zakryt_spawn_235/context.py')
        census.ROOT = root
        census.ZONES = {'orchestrator': ['.github/workflows/ci.yml']}
        records, rows = census.census(tags)
        assert rows == [expected_row], ('CROSS_ROLE_INTERSECTION_MISSING', rows)
        # Будущие собственная версия и чужая заморозка не меняют снимок BASE.
        for number, version in (('259', '2'), ('099', '2'), ('777', '1')):
            contract = root / ('contracts/' + number + '-fixture.md')
            contract.parent.mkdir(exist_ok=True)
            contract.write_text('ЗОНА implementer: .github/workflows/ci.yml future\n')
            git('add', '.')
            git('commit', '-qm', 'later freeze ' + number)
            git('tag', 'frozen/contracts/' + number + '/' + version)
        assert context.capture_tags() == expected_tags, 'FUTURE_CAPTURE_DRIFT'
        assert census.census(tags) == (records, rows), 'PINNED_REPLAY_DRIFT'
        assert git('rev-parse', 'main') != seed, 'EMPTY_GIT_CONTROL'
        print('CENSUS_REGRESSION sibling=1 cross_role=1 future_own=1 future_foreign=1 honest_ancestor=1')
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
