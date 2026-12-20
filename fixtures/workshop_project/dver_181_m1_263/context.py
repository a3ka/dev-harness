#!/usr/bin/env python3
"""263: reuse census 235; write canonical intersections and live frozen evidence."""
import argparse
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import shutil

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CARD = 'contracts/263-dver-181-m1-pereimenovannyj-fail.md'
ZONES = {
    'architect': [CARD, 'fixtures/workshop_project/dver_181_m1_263/',
                  'fixtures/workshop_project/remont_dverej_181/probe.py'],
    'implementer': ['scripts/lib_karta_sdachi.sh'],
    'orchestrator': ['registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml'],
}


def census():
    spec = importlib.util.spec_from_file_location('census235', ROOT / 'fixtures/workshop_project/zakryt_spawn_235/context.py')
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    module.ZONES = ZONES
    return module


def forward():
    scratch = ROOT / 'tmp'
    scratch.mkdir(exist_ok=True)
    with tempfile.TemporaryDirectory(prefix='forward263-', dir=scratch) as temporary:
        clone = Path(temporary) / 'repo'
        env = {k: v for k, v in __import__('os').environ.items() if not k.startswith('GIT_')}
        def command(argv, check=True):
            p = subprocess.run([str(x) for x in argv], cwd=ROOT, env=env, capture_output=True, timeout=600)
            print('COMMAND', ' '.join(map(str, argv)), 'RC', p.returncode)
            print(p.stdout.decode(), end='')
            print(p.stderr.decode(), end='')
            if p.returncode and check:
                raise RuntimeError('FORWARD_COMMAND_FAILED')
            return p.stdout
        command(['bash', ROOT / 'scripts/gitw', 'clone', 'ssh://git@github.com/a3ka/dev-harness.git', clone])
        full235 = ['python3', '-B', clone / 'fixtures/workshop_project/zakryt_spawn_235/context.py']
        print('FULL235_BASELINE')
        command(full235, check=False)
        def g(*args):
            return command(['git', '-C', clone, '-c', 'core.hooksPath=/dev/null',
                '-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
                '-c', 'commit.gpgsign=false', *args])
        (clone / CARD).write_bytes((ROOT / CARD).read_bytes())
        target = clone / 'fixtures/workshop_project/dver_181_m1_263'
        shutil.copytree(HERE, target, ignore=shutil.ignore_patterns('evidence*', 'context.json'))
        g('add', CARD, str(target))
        g('commit', '-qm', '263 forward candidate in disposable clone')
        runner = target / 'red_dver_181_m1_263.sh'
        before = command(['bash', runner, '--model', '--case', 'same-sdacha'])
        g('tag', '-a', 'frozen/contracts/263/999', '-m', 'own later version')
        foreign = list((clone / 'contracts').glob('991-*.md'))
        if len(foreign) > 1:
            raise RuntimeError('FOREIGN_WORLD_AMBIGUOUS')
        put = foreign[0] if foreign else clone / 'contracts/991-future.md'
        put.write_text('# unrelated later contract\n')
        g('add', str(put))
        g('commit', '-qm', 'unrelated future')
        g('tag', '-a', 'frozen/contracts/991/999', '-m', 'foreign later version')
        after = command(['bash', runner, '--model', '--case', 'same-sdacha'])
        if before != after:
            raise RuntimeError('FUTURE_TAG_DRIFT')
        print('FULL235_AFTER')
        command(full235, check=False)
        command(['python3', '-B', target / 'forward_probe.py'])
        print('SCOPED_FORWARD235 True FUTURE_TAG_INVARIANCE True; FULL235 rc reported above')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    parser.add_argument('--source', type=Path, help='author-only live census clone; requires --write')
    parser.add_argument('--forward', action='store_true')
    args = parser.parse_args()
    if args.forward:
        forward()
        return 0
    module = census()
    if args.source:
        if not args.write:
            raise RuntimeError('SOURCE_REQUIRES_WRITE')
        module.ROOT = args.source.resolve()
    path = HERE / 'context.json'
    if args.write:
        tags = module.frozen_tags()
        records, raw = module.census(tags)
        payload = {'tags': tags, 'records': records}
        path.write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
    else:
        payload = json.loads(path.read_text())
        records, raw = module.census(payload['tags'])
        if not records or records != payload['records']:
            raise RuntimeError('FROZEN_CONTEXT_DRIFT')
    rows = [r.replace('только 235; остальное неизменно',
                      'только 263 (М1 и собственный CI-шаг); остальные обязательства сохранены') for r in raw]
    canonical = '\n'.join(rows) + '\n'
    begin, end = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
    card = ROOT / CARD
    before, tail = card.read_text().split(begin, 1)
    _, after = tail.split(end, 1)
    if args.write:
        (HERE / 'intersections.txt').write_text(canonical)
        card.write_text(before + begin + '\n' + canonical + end + after)
    elif (HERE / 'intersections.txt').read_text() != canonical or tail.split(end, 1)[0] != '\n' + canonical:
        raise RuntimeError('INTERSECTION_DRIFT')
    print('FROZEN_SOURCES', len(records), 'INTERSECTIONS', len(rows))
    for r in records:
        if any('scripts/lib_karta_sdachi.sh' in z for z in r['zones']):
            print('LIVE_GIT_SHOW', r['tag'] + '^{commit}:' + r['path'], r['commit'])
            print('\n'.join(r['zones']))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
