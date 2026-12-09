#!/usr/bin/env python3
"""248: real CLI, independent Git worlds; expectations captured before subject."""
import argparse
import copy
import importlib.util
import json
import os
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

sys.dont_write_bytecode = True
import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
spec = importlib.util.spec_from_file_location('round224', HERE.parent / 'svezhest_verdikta_done_224/probe.py')
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
g, put, commit, run = prior.g, prior.put, prior.commit, prior.run
NN = '777'
ADV = f'verdicts/adversary/contracts-{NN}-impl-3.md'
REVIEW = f'verdicts/review/contracts-{NN}-impl-3.md'
TAG = f'done/contracts/{NN}/1'
POSITIVE = {'hit', 'crlf', 'equivalent-json', 'long-owner', 'future-installation-tags',
            'same-object', 'same-object-broken-registry'}
CASES = (
    'hit', 'same-text-new-blob', 'wrong-from', 'wrong-to', 'bad-owner', 'owner-newline',
    'reverse-record', 'reviewer-record', 'other-subject', 'no-record', 'absent-registry',
    'same-object', 'same-object-broken-registry',
    'prefix-blob', 'substring-blob', 'short-blob', 'regex-blob', 'prefix-from', 'prefix-to',
    'uppercase-blob', 'uppercase-from', 'uppercase-to',
    'installation-worktree', 'installation-head', 'subject-head', 'no-origin',
    'duplicate-target', 'duplicate-identical', 'duplicate-json-key',
    'comment-only', 'blank-file', 'comment-before-record', 'crlf', 'equivalent-json',
    'long-owner', 'broken-json', 'late-invalid-record', 'extra-role',
    'missing-schema', 'broken-schema', 'adversary-fail', 'adversary-no-object',
    'future-installation-tags',
)


def checked(args):
    result = run(args)
    if result.returncode:
        raise RuntimeError(f'COMMAND {args!r} rc={result.returncode} stdout={result.stdout!r} stderr={result.stderr!r}')
    return result.stdout.decode().strip()


def encoded(records):
    return json.dumps({'version': 1, 'transfers': records}, ensure_ascii=False, indent=2) + '\n'


def hash_text(root, text):
    p = subprocess.run(['git', '-C', str(root), 'hash-object', '--stdin'],
                       input=text.encode(), capture_output=True, check=True)
    return p.stdout.decode().strip()


def different(oid, at=0):
    return oid[:at] + ('1' if oid[at] == '0' else '0') + oid[at + 1:]


def make_world(home, case):
    root, target, _ = prior.world201.world(home, 'subject', 'station')
    put(root, target, prior.world201.contract_text('рисковый', 'станция'))
    # Existing 201/224/247 constructor convention: real consumers gate, fixture
    # writers/readers fixed before F, never replacement Git or replacement done.
    for writer, reader in (('freeze_contract.sh', 'reader.sh'), ('lib_registry.sh', 'spawner.sh'),
                           ('done_contract.sh', 'speccer.sh')):
        for name in (writer, reader):
            put(root, 'scripts/' + name, '#!/usr/bin/env bash\nexit 0\n')
        put(root, 'scripts/consumers.d/' + writer + '__' + reader.replace('.', '_') + '.tsv',
            f'scripts/{writer}\tscripts/{reader}\n')
    commit(root, 'before freeze')
    g(root, 'tag', '-a', f'frozen/contracts/{NN}/1', '-m', 'fixture freeze')
    put(root, 'app/identity/model.js', 'module.exports = 2;\n')
    origin = commit(root, 'adversary object')
    put(root, 'app/identity/model.js', 'module.exports = 3;\n')
    target_object = commit(root, 'reviewer object')
    if case.startswith('same-object'):
        origin = target_object

    def verdict(role, obj, decision='accept', number=NN):
        text = decision + '\n'
        if obj is not None:
            text += 'OBJECT=' + obj + '\n'
        return text + f'СУД: repo=fixture; предмет={number}; фаза=реализация; роль={role}; вызов=3/9; дата=2026-12-01; сессия=fixture\n'

    adv_text = verdict('adversary', None if case == 'adversary-no-object' else origin,
                       'FAIL' if case == 'adversary-fail' else 'accept')
    if case == 'same-text-new-blob':
        adv_text += '\n'
    put(root, ADV, adv_text)
    commit(root, 'adversary verdict')
    put(root, REVIEW, verdict('review', target_object))
    commit(root, 'reviewer verdict')
    blob = g(root, 'rev-parse', 'HEAD:' + ADV)
    record = {'blob': blob, 'from': origin, 'to': target_object,
              'owner_ref': 'R-9999', 'reason': 'синтез формы stable/17'}
    if case == 'same-text-new-blob':
        record['blob'] = hash_text(root, verdict('adversary', origin))
    if case == 'wrong-from':
        record['from'] = target_object
    if case == 'wrong-to':
        record['to'] = origin
    if case == 'bad-owner':
        record['owner_ref'] = 'R-999'
    if case == 'owner-newline':
        record['owner_ref'] += '\n'
    if case == 'long-owner':
        record['owner_ref'] = 'R-10000'
    if case == 'reverse-record':
        record['from'], record['to'] = record['to'], record['from']
    if case == 'reviewer-record':
        record['blob'] = g(root, 'rev-parse', 'HEAD:' + REVIEW)
    if case == 'other-subject':
        record['blob'] = hash_text(root, verdict('adversary', origin, number='778'))
    for field in ('blob', 'from', 'to'):
        if case == 'prefix-' + field:
            record[field] = different(record[field], 8)
        if case == 'uppercase-' + field:
            record[field] = record[field].upper()
    if case == 'substring-blob':
        record['blob'] = different(blob, 0)
    if case == 'short-blob':
        record['blob'] = blob[:8]
    if case == 'regex-blob':
        record['blob'] = '[0-9a-f]{40}'
    if case == 'extra-role':
        record['role'] = 'reviewer'
    records = [record]
    if case == 'duplicate-target':
        other = dict(record, to=origin)
        records.append(other)
    if case == 'duplicate-identical':
        records.append(copy.deepcopy(record))
    if case == 'late-invalid-record':
        records.append(dict(record, owner_ref='invalid'))
    data = encoded(records)
    valid_data = encoded([record])
    if case in ('no-record', 'same-object', 'installation-worktree', 'installation-head', 'subject-head'):
        data = encoded([])
    if case in ('broken-json', 'same-object-broken-registry'):
        data = '{\n'
    if case == 'duplicate-json-key':
        data = data.replace('"owner_ref": "R-9999"', '"owner_ref": "R-0001", "owner_ref": "R-9999"')
    if case == 'comment-only':
        data = '# ' + json.dumps(record) + '\n'
    if case == 'blank-file':
        data = '\n\t \n'
    if case == 'comment-before-record':
        data = '# comment\n' + data
    if case == 'crlf':
        data = data.replace('\n', '\r\n')
    if case == 'equivalent-json':
        # Same strings, different key order, whitespace and Unicode escaping.
        data = json.dumps({'transfers': [dict(reversed(list(record.items())))], 'version': 1}, ensure_ascii=True)
    if case == 'subject-head':
        put(root, build.DATA, valid_data)
        commit(root, 'project self-served transfer')
    expected = int(case not in POSITIVE)
    diagnostic = ''
    if case == 'adversary-fail':
        diagnostic = f'done: свежий вердикт адверсария {ADV} не accept\n'
    elif case == 'adversary-no-object':
        diagnostic = f'done: вердикт адверсария {ADV} без строки OBJECT=<40 hex> — объект не назван\n'
    elif expected:
        diagnostic = f'done: accept адверсария {ADV} на объект {origin}, ревьюера — на {target_object}: требуется тот же объект\n'
    elif case not in ('same-object', 'same-object-broken-registry'):
        diagnostic = f"done: accept адверсария {ADV} перенесён {origin} → {target_object} решением владельца {record['owner_ref']}\n"
    return {'root': root, 'target': target, 'data': data, 'valid_data': valid_data,
            'expected': expected, 'diagnostic': diagnostic, 'head': g(root, 'rev-parse', 'HEAD')}


def install(home, carrier, tools_repo, facts, case, schema_text):
    tools = home / 'tools'
    shutil.copytree(tools_repo / 'scripts', tools / 'scripts')
    (tools / 'scripts/done_contract.sh').write_bytes(carrier)
    checked(['bash', '-n', tools / 'scripts/done_contract.sh'])
    g(tools, 'init', '-q', '-b', 'main')
    for path in ('config/done_forms.json', 'config/done_forms.schema.json', 'ops/server/validators.tsv'):
        put(tools, path, (tools_repo / path).read_text())
    if case != 'absent-registry':
        put(tools, build.DATA, facts['data'])
    if case != 'missing-schema' and schema_text is not None:
        put(tools, build.SCHEMA, '{' if case == 'broken-schema' else schema_text)
    commit(tools, 'installed candidate')
    if case != 'no-origin':
        bare = home / 'origin.git'
        checked(['git', 'init', '--bare', '-q', '-b', 'main', bare])
        g(tools, 'remote', 'add', 'origin', str(bare))
        checked(['git', '-C', tools, 'push', '-q', 'origin', 'main'])
        checked(['git', '-C', tools, 'fetch', '-q', 'origin'])
    if case in ('installation-worktree', 'installation-head'):
        put(tools, build.DATA, facts['valid_data'])
        if case == 'installation-head':
            commit(tools, 'unpublished installation self-served transfer')
    if case == 'future-installation-tags':
        for name in ('frozen/contracts/248/99', 'frozen/contracts/998/99'):
            g(tools, 'tag', '-a', name, '-m', 'unrelated later freeze')
            checked(['git', '-C', tools, 'push', '-q', 'origin', 'refs/tags/' + name])
    return tools / 'scripts/done_contract.sh'


def clean_env():
    env = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'HARNESS_PROJECT_'))}
    env['GIT_CONFIG_GLOBAL'] = env['GIT_CONFIG_SYSTEM'] = '/dev/null'
    return env


def suite(carrier, cases, label, tools_repo):
    observations = {}
    # Production schema is part of the subject, not a fixture replacement.
    # Before implementation it is absent; the same five positive cells stay red.
    schema_path = tools_repo / build.SCHEMA if label == 'REPO' else HERE / 'schema.json'
    schema_text = schema_path.read_text() if schema_path.exists() else None
    with tempfile.TemporaryDirectory(prefix='perenos248-', dir=os.environ['TMPDIR']) as temp:
        for index, case in enumerate(cases):
            home = Path(temp) / str(index)
            home.mkdir()
            facts = make_world(home, case)
            subject = install(home, carrier, tools_repo, facts, case, schema_text)
            result = run(['bash', subject, facts['target'], 'fixture done', facts['root']], cwd=facts['root'], env=clean_env())
            if result.returncode not in (0, 1):
                raise RuntimeError('SUBJECT_ENV ' + case + repr(result.stderr))
            errors = []
            if result.returncode != facts['expected']:
                errors.append('RC')
            if result.stderr != facts['diagnostic'].encode():
                errors.append('TRANSFER_DIAGNOSIS')
            if result.stdout:
                errors.append('STDOUT')
            tags = g(facts['root'], 'tag', '-l', 'done/contracts/*').splitlines()
            if not facts['expected']:
                if tags != [TAG] or g(facts['root'], 'cat-file', '-t', TAG) != 'tag' or g(facts['root'], 'rev-parse', TAG + '^{commit}') != facts['head']:
                    errors.append('ANNOTATED_TAG')
            elif tags:
                errors.append('TAG_ON_REFUSAL')
            if g(facts['root'], 'rev-parse', 'HEAD') != facts['head']:
                errors.append('HEAD_CHANGED')
            observations[case] = errors
            print(label, case, 'RED' if errors else 'GREEN', ','.join(errors), 'RAW_RC', result.returncode,
                  repr(result.stderr) if errors else '', flush=True)
    return observations


def main():
    parser = argparse.ArgumentParser()
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--repo', type=Path)
    for mode in ('model', 'stabs', 'catalog', 'sintaksis', 'migration'):
        group.add_argument('--' + mode, action='store_true')
    parser.add_argument('--case', choices=CASES)
    args = parser.parse_args()
    if 'TMPDIR' not in os.environ:
        raise RuntimeError('TMPDIR_REQUIRED_OUTSIDE_CHECKOUT')
    source = json.loads((HERE / 'source.json').read_text())
    if source != build.manifest():
        raise RuntimeError('MANIFEST_DRIFT')
    links = source['links']
    tsv = ''.join(f"{x['stab']}\t{x['case']}\t{x['neighbor']}\n" for x in links)
    if (HERE / 'stabs.tsv').read_text() != tsv or not CASES or len(CASES) != len(set(CASES)):
        raise RuntimeError('CATALOG_DRIFT')
    if any(x['case'] not in CASES or x['neighbor'] not in CASES for x in links):
        raise RuntimeError('BAD_LINK')
    if args.catalog:
        print('CELLS', len(CASES), 'STABS', len(build.MUTATIONS), 'LINKS', len(links))
        print('\n'.join(CASES))
        return 0
    if args.migration:
        checked(['bash', ROOT / 'scripts/validate_std.sh', 'json', ROOT / build.SCHEMA, ROOT / build.DATA])
        actual = json.loads((ROOT / build.DATA).read_text())
        frozen = json.loads((HERE / 'migration.json').read_text())
        if any(row not in actual['transfers'] for row in frozen['transfers']):
            print('RED HOTFIX_244_R0840_MISSING')
            return 1
        print('MIGRATION_244_R0840', len(frozen['transfers']))
        return 0
    carriers = build.carriers()
    if args.sintaksis:
        for name, carrier in carriers.items():
            subprocess.run(['bash', '-n'], input=carrier, capture_output=True, check=True)
        for path in HERE.glob('*.py'):
            compile(path.read_bytes(), str(path), 'exec')
        with tempfile.TemporaryDirectory(dir=os.environ['TMPDIR']) as tmp:
            model = Path(tmp) / 'done_contract.sh'
            model.write_bytes(carriers['model'])
            checked(['bash', ROOT / 'scripts/validate_std.sh', 'bash', model])
        checked(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / 'red_done_perenos_248.sh'])
        checked(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / 'hygiene.sh'])
        checked(['bash', ROOT / 'scripts/validate_std.sh', 'json', HERE / 'schema.json', HERE / 'migration.json'])
        print('SINTAKSIS', len(carriers), 'SELF_APPLICATION_GREEN')
        return 0
    tools = (args.repo or ROOT).resolve()
    cases = (args.case,) if args.case else CASES
    if args.stabs:
        control = suite(carriers['model'], CASES, 'CONTROL', tools)
        if any(control.values()):
            return 1
        alive = 0
        for link in links:
            result = suite(carriers[link['stab']], (link['case'], link['neighbor']), link['stab'], tools)
            # Broken runtime/traceback never counts as a killed stab: require the
            # addressed result-effect assertion, and a passing honest neighbor.
            killed = bool(result[link['case']]) and not result[link['neighbor']]
            alive += not killed
            print('LINK', link['stab'], link['case'], 'NAMED_RED', bool(result[link['case']]),
                  'HONEST_NEIGHBOR', not result[link['neighbor']], flush=True)
        print('STABS', len(build.MUTATIONS), 'LINKS', len(links), 'ZHIVYH', alive)
        return int(bool(alive))
    carrier = carriers['model'] if args.model else (tools / 'scripts/done_contract.sh').read_bytes()
    result = suite(carrier, cases, 'MODEL' if args.model else 'REPO', tools)
    red = [case for case, errors in result.items() if errors]
    print('CELLS', len(cases), 'FAILURES', len(red), 'RED_CELLS', ','.join(red), flush=True)
    return int(bool(red))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
