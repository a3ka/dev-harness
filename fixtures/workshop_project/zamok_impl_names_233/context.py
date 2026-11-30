#!/usr/bin/env python3
"""Read canonical frozen ownership and report source provenance (no product writes)."""
from pathlib import Path
import hashlib
import json
import subprocess
import sys

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
TARGETS = [('architect', 'contracts/233-zamok-verdikt-impl-v.md'),
           ('architect', 'fixtures/workshop_project/zamok_impl_names_233/'),
           ('implementer', 'scripts/zamok_predmeta.sh'),
           ('orchestrator', 'registry/ci-steps.tsv'),
           ('orchestrator', 'registry/ci-zamery.tsv'),
           ('orchestrator', '.github/workflows/ci.yml')]


def command(argv):
    p = subprocess.run(argv, cwd=ROOT, capture_output=True, text=True, timeout=120)
    if p.returncode:
        raise RuntimeError(f'{argv!r}: rc={p.returncode}: {p.stderr}')
    return p.stdout


def main():
    refs = command(['git', 'for-each-ref', '--format=%(refname:short)',
                    'refs/tags/frozen/contracts/']).splitlines()
    latest = {}
    for tag in refs:
        nnn, version = tag.split('/')[-2:]
        if nnn not in latest or int(version) > int(latest[nnn].rsplit('/', 1)[1]):
            latest[nnn] = tag
    overlaps = set()
    sources = {}
    for nnn, tag in sorted(latest.items()):
        files = command(['git', 'ls-tree', '-r', '--name-only', tag + '^{commit}', '--', 'contracts/']).splitlines()
        files = [p for p in files if Path(p).name.startswith(nnn + '-')]
        if not files:
            raise RuntimeError('FROZEN_CONTRACT_MISSING ' + tag)
        for path in files:
            body = command(['git', 'show', tag + '^{commit}:' + path])
            relevant = nnn in {'140', '154', '167', '199', '208', '211', '229'}
            for line in body.splitlines():
                if not line.startswith('ЗОНА ') or ': ' not in line:
                    continue
                author, paths = line.removeprefix('ЗОНА ').split(': ', 1)
                for owned in paths.split():
                    for own_author, own_path in TARGETS:
                        if author != own_author and nnn != '233' and (
                                owned == own_path or (owned.endswith('/') and own_path.startswith(owned))):
                            overlaps.add((own_author, own_path, nnn))
                            relevant = True
            if relevant:
                sources[tag + ':' + path] = {
                    'commit': command(['git', 'rev-parse', tag + '^{commit}']).strip(),
                    'sha256': hashlib.sha256(body.encode()).hexdigest(),
                    'ownership': [s for s in body.splitlines() if s.startswith('ЗОНА ')],
                    'release_obligations': [s for s in body.splitlines() if any(
                        word in s for word in ('obryv_bez_verdikta', 'verdikt_zakommiten', 'D11', 'Г-3'))],
                }
    if not overlaps:
        raise RuntimeError('EMPTY_FROZEN_SAMPLE')
    report = {'sources': sources, 'overlaps': sorted(overlaps),
              'incidents': {'cb4d6a27': 'object absent in supplied repository',
                            'Adversary148C2': 'no match in git log --all -G over verdicts/',
                            'Reviewer149': 'no match in git log --all -G over verdicts/',
                            'Reviewer225d': 'no match in git log --all -G over verdicts/'}}
    if '--capture' in sys.argv:
        (HERE / 'context.json').write_text(json.dumps(report, ensure_ascii=False, indent=2) + '\n')
    for author, path, nnn in sorted(overlaps):
        print(f'ПЕРЕСЕЧЕНИЕ {author}: {path} — {nnn} только предметная дельта 233; чужие обязательства и строки сохраняются')
    print(f'FROZEN_SOURCES={len(sources)} OVERLAPS={len(overlaps)}')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.TimeoutExpired) as exc:
        print('NOT_IMPLEMENTED: ' + str(exc), file=sys.stderr)
        sys.exit(2)
