#!/usr/bin/env python3
"""Run unchanged historical assertions with explicit v3 publication inputs.

Only world inputs and gh protocol support are migrated. Original rc/reason,
ref/TSV/token expectations, mutants and their links execute byte-for-byte.
No allow-legacy switch or marker is passed to the production door.
"""
import argparse
import csv
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]


def prepare(world, sha):
    git = (world / 'real_git').read_text().strip()
    clone = world / 'clone'
    tag = 'frozen/contracts/124/1'
    p = subprocess.run([git, '-C', str(clone), 'rev-parse', '--verify', tag], capture_output=True, text=True)
    if p.returncode:
        subprocess.run([git, '-C', str(clone), '-c', 'user.name=fixture124',
                        '-c', 'user.email=fixture124@dev-harness.local',
                        'tag', '-a', tag, '-m', 'v3 legacy input envelope'], check=True,
                       capture_output=True)
        p = subprocess.run([git, '-C', str(clone), 'rev-parse', tag], capture_output=True, text=True, check=True)
    info = {'subject': '124', 'version': '1', 'frozen': p.stdout.strip(),
            'phase': 'implementation', 'object': sha, 'obligations': ['transport/v1']}
    # Migrate only the input envelope, never the frozen transport assertions.
    registry = clone / '.harness/registry/contracts.tsv'
    registry.parent.mkdir(parents=True, exist_ok=True)
    registry.write_text(f'124 → {info["frozen"]}\n')

    def body(value):
        return '<!-- publication-124: ' + json.dumps(value, separators=(',', ':')) + ' -->\nHistorical transport world.\n'

    (world / 'v3.body').write_text(body(info))
    store = world / 'gh/prs.json'
    previous = {(r['repo'], r['number']): r for r in json.loads(store.read_text())} if store.exists() else {}
    rows = []
    with (world / 'gh/prs.tsv').open() as stream:
        for slug, number, head, base, state, title in csv.reader(stream, delimiter='\t'):
            old = dict(info)
            # The historical unrelated PR is an explicit distinct phase.
            if head == 'other':
                old['phase'] = 'contract'
            row = previous.get((slug, int(number)), {
                'repo': slug, 'number': int(number), 'head': {'ref': head, 'sha': sha},
                'base': {'ref': base}, 'body': body(old), 'comments': [], 'merged_at': None,
                'html_url': f'https://github.com/{slug}/pull/{number}'})
            row.update(state=state, title=title)
            rows.append(row)
    store.write_text(json.dumps(rows))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', type=Path, default=ROOT)
    parser.add_argument('--prepare', type=Path)
    parser.add_argument('--sha')
    args = parser.parse_args()
    if args.prepare:
        prepare(args.prepare, args.sha)
        return 0
    original = (HERE / 'red_124.sh').read_text()
    for old, new in (
        ('HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"', 'HERE=' + repr(str(HERE))),
        ('ROOT="$(cd "$HERE/../../.." && pwd -P)"', 'ROOT=' + repr(str(args.repo.resolve()))),
        ('make_world() {', 'original_make_world() {'),
        ('run_door() {', 'original_run_door() {'),
        ('--title "$TITLE" >"$W/out"', '--title "$TITLE" --body-file "$W/v3.body" >"$W/out"'),
    ):
        if original.count(old) != 1:
            raise RuntimeError('NOT_IMPLEMENTED: LEGACY_ANCHOR ' + old)
        original = original.replace(old, new, 1)
    marker = '# ── Прогон '
    if original.count(marker) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: LEGACY_RUN_ANCHOR')
    position = original.index(marker)
    adapter = '''make_world() {
  original_make_world "$@"
  rm -f "$W/bin/gh"
  ln -s "$HERE/gh_publication.py" "$W/bin/gh"
  python3 -B "$HERE/legacy.py" --prepare "$W" --sha "$SHA" || exit 2
}
run_door() {
  python3 -B "$HERE/legacy.py" --prepare "$W" --sha "$SHA" || exit 2
  original_run_door "$@" --body-file "$W/v3.body"
}
'''
    with tempfile.TemporaryDirectory(prefix='legacy124-v3-', dir=os.environ.get('TMPDIR')) as tmp:
        runner = Path(tmp) / 'red_124_migrated.sh'
        runner.write_text(original[:position] + adapter + original[position:])
        env = dict(os.environ, RED124_DOOR=str(args.repo.resolve() / 'scripts/push_product.sh'))
        return subprocess.run(['bash', str(runner)], env=env, check=False).returncode


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, subprocess.SubprocessError) as exc:
        print(str(exc), file=sys.stderr)
        sys.exit(2)
