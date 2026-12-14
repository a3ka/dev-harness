#!/usr/bin/env python3
"""255: reuse 247's real CLI oracle/world, extend inputs, never mock done."""
import argparse
import importlib.util
import json
import os
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('metki247', HERE.parent / 'done_metki_247/probe.py')
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
original_world = prior.make_world
original_install = prior.install247
CASES = (
    'hit-review', 'hit-adversary', 'explicit-review', 'explicit-adversary',
    'explained-number', 'sankcija-number', 'fraction-number', 'future-tags',
    'wrong-blob', 'changed-byte', 'wrong-call', 'wrong-path', 'wrong-role',
    'no-record', 'legacy-entry', 'missing-owner', 'unknown-kind-field',
    'unknown-kind', 'duplicate-blob', 'duplicate-key', 'worktree-record',
    'subject-record', 'no-origin', 'broken-registry', 'new-kind-nonnumeric',
    'leading-zero', 'long-denominator', 'repeat-call', 'phase-conflict',
    'old-nonnumeric', 'matching-number', 'matching-broken-registry',
    'equivalent-json',
)
POSITIVE = {
    'hit-review', 'hit-adversary', 'explicit-review', 'explicit-adversary',
    'explained-number', 'sankcija-number', 'fraction-number', 'future-tags',
    'old-nonnumeric', 'matching-number', 'matching-broken-registry', 'equivalent-json',
}


def registry(records):
    return json.dumps({'version': 1, 'exceptions': records}, ensure_ascii=False, indent=2) + '\n'


def make_world(home, case):
    adversary = case in ('hit-adversary', 'explicit-adversary')
    facts = original_world(home, 'hit-adversary' if adversary else 'no-record-review')
    root = facts['root']
    role = 'adversary' if adversary else 'review'
    old = f'verdicts/{role}/contracts-777-impl-3.md'
    explicit = case.startswith('explicit-') or case == 'phase-conflict'
    path = f'verdicts/{role}/contracts-777-impl-v2-vyzov3.md' if explicit else old
    body = (root / old).read_text()
    obj = next(line[7:] for line in body.splitlines() if line.startswith('OBJECT='))
    token = {
        'explained-number': '1 (третий по учёту задания)',
        'sankcija-number': 'SANKCIJA 1 (третий по учёту задания)',
        'fraction-number': '1/6',
        'old-nonnumeric': 'узкий №3 (исторический)',
        'new-kind-nonnumeric': 'узкий №3 (не тот режим)',
        'matching-number': '3/6', 'matching-broken-registry': '3',
        'leading-zero': '01', 'long-denominator': '1/1234567890',
    }.get(case, '1')
    call = 'вызов=' + token
    if case == 'repeat-call':
        call += '; вызов=1'
    if explicit:
        call = 'фаза=реализация v' + ('3' if case == 'phase-conflict' else '2') + '; ' + call
    text = prior.verdict_text(obj, role, call)
    if path != old:
        (root / old).unlink()
    prior.put(root, path, text)
    prior.commit(root, '255 carrier')
    sha = prior.g(root, 'rev-parse', 'HEAD:' + path)
    rec = prior.record(sha, '3', '255 synthetic numeric conflict')
    if case != 'old-nonnumeric':
        rec.update(kind='numeric-conflict', carrier=path, role=role)
    if case == 'wrong-blob':
        rec['blob'] = '0' * 40
    elif case == 'changed-byte':
        rec['blob'] = prior.hash_object(root, (text + 'примечание=другие байты\n').encode())
    elif case == 'wrong-call':
        rec['call'] = '4'
    elif case == 'wrong-path':
        rec['carrier'] = path.replace('impl-3', 'impl-4')
    elif case == 'wrong-role':
        rec['role'] = 'adversary'
    elif case == 'legacy-entry':
        for key in ('kind', 'carrier', 'role'):
            rec.pop(key)
    elif case == 'missing-owner':
        rec.pop('owner_ref')
    elif case == 'unknown-kind-field':
        rec['unused'] = 'forbidden'
    elif case == 'unknown-kind':
        rec['kind'] = 'any-number'
    records = [rec]
    if case == 'no-record':
        records = []
    elif case == 'duplicate-blob':
        records += [dict(rec)]
    published = registry(records)
    worktree = ''
    if case in ('worktree-record', 'subject-record'):
        published = registry([])
        if case == 'worktree-record':
            worktree = registry([rec])
        else:
            prior.put(root, 'registry/karta-exceptions.json', registry([rec]))
            prior.commit(root, 'subject self-served record')
    elif case in ('broken-registry', 'matching-broken-registry'):
        published = '{\n'
    elif case == 'duplicate-key':
        published = published.replace('"version": 1,', '"version": 1, "version": 1,')
    elif case == 'equivalent-json':
        published = json.dumps(json.loads(published), sort_keys=True, separators=(',', ':'))
    if case == 'future-tags':
        prior.g(root, 'tag', '-a', 'frozen/contracts/255/99', '-m', 'future own')
        prior.g(root, 'tag', '-a', 'frozen/contracts/888/99', '-m', 'future foreign')
    expected = 0 if case in POSITIVE else 1
    facts.update(head=prior.g(root, 'rev-parse', 'HEAD'), expected=expected,
                 marker='' if not expected else f'done: VERDICT_ROUND_CONFLICT: {role}: {path}\n',
                 registry=published, **{'worktree-record': worktree, 'no-origin': case == 'no-origin'})
    return facts


def tag_invariance(carrier, tools):
    """Same code/input/HEAD; only future refs differ between two real CLI runs."""
    import tempfile
    with tempfile.TemporaryDirectory(prefix='tags255-', dir=os.environ['TMPDIR']) as temp:
        home = Path(temp)
        facts = make_world(home, 'hit-review')
        schema = (HERE / 'model/karta-exceptions.schema.json').read_text()
        subject = original_install(home, carrier, tools, facts['registry'], schema)
        command = ['bash', subject, facts['target'], 'fixture done', facts['root']]

        def observe():
            result = prior.run(command, cwd=facts['root'], env=prior.clean_env())
            tags = prior.g(facts['root'], 'tag', '-l', 'done/contracts/*').splitlines()
            effect = [(tag, prior.g(facts['root'], 'cat-file', '-t', tag),
                       prior.g(facts['root'], 'rev-parse', tag + '^{commit}')) for tag in tags]
            return (result.returncode, result.stdout, result.stderr, effect,
                    prior.g(facts['root'], 'rev-parse', 'HEAD'))

        expected = (0, b'', b'', [(facts['tag'], 'tag', facts['head'])], facts['head'])
        before = observe()
        if before != expected:
            raise RuntimeError('FUTURE_TAG_HONEST_CONTROL ' + repr(before))
        prior.g(facts['root'], 'tag', '-d', facts['tag'])
        for root in (facts['root'], home / 'tools'):
            for tag in ('frozen/contracts/255/99', 'frozen/contracts/888/99'):
                prior.g(root, 'tag', '-a', tag, '-m', 'later unrelated frozen')
        prior.g(home / 'tools', 'push', '-q', 'origin', '--tags')
        after = observe()
        if after != expected or before != after:
            raise RuntimeError('FUTURE_TAG_CHANGED ' + repr(after))
        print('FUTURE_TAG_INVARIANCE SAME_RC_PIPES_HEAD_ANNOTATED_TAG')
    return 0


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--repo', type=Path)
    for flag in ('model', 'stabs', 'catalog', 'sintaksis', 'tag-invariance'):
        modes.add_argument('--' + flag, action='store_true')
    args = parser.parse_args()
    os.environ.setdefault('TMPDIR', '/tmp')
    prior.HERE = HERE
    prior.CASES = CASES
    prior.make_world = make_world
    source, saved = prior.carriers()
    tools = (args.repo or ROOT).resolve()
    if args.repo:
        def install(home, carrier, repo, text, _schema, origin=True):
            return original_install(home, carrier, repo, text,
                                    (repo / 'registry/karta-exceptions.schema.json').read_text(), origin)
        prior.install247 = install
    if args.catalog:
        print('KLETKI', len(CASES), 'STABY', len({x['stab'] for x in source['stab_vhod']}),
              'SVJAZI', len(source['stab_vhod']))
        print('\n'.join(CASES))
        return 0
    if args.sintaksis:
        for path, data in saved.items():
            if path.endswith('.sh'):
                subprocess.run(['bash', '-n'], input=data, capture_output=True, check=True)
        for path in ('model/done_contract.sh', 'red_done_chislovaja_metka_255.sh'):
            prior.checked(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / path])
        for path in HERE.glob('*.py'):
            compile(path.read_bytes(), str(path), 'exec')
        prior.checked(['bash', ROOT / 'scripts/validate_std.sh', 'json',
                       HERE / 'model/karta-exceptions.schema.json', ROOT / 'registry/karta-exceptions.json'])
        print('SINTAKSIS', len(saved), 'SHELLCHECK 2 SCHEMA_SELF_APPLICATION')
        return 0
    model = saved['model/done_contract.sh']
    if args.tag_invariance:
        return tag_invariance(model, tools)
    if args.stabs:
        if prior.suite(model, CASES, 'CONTROL', tools):
            return 1
        alive = 0
        for link in source['stab_vhod']:
            alive += prior.suite(saved[link['stab']], [link['case']], link['stab'], tools) == 0
        print('STABY', len({x['stab'] for x in source['stab_vhod']}),
              'SVJAZI', len(source['stab_vhod']), 'ZHIVYH', alive)
        return int(alive != 0)
    carrier = model if args.model else (tools / 'scripts/done_contract.sh').read_bytes()
    red = prior.suite(carrier, CASES, 'MODEL' if args.model else 'REPO', tools)
    print('KLETKI', len(CASES), 'KRASNYH', red)
    return int(red != 0)


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
