#!/usr/bin/env python3
"""247: полный CLI двери done в одноразовых Git-мирах; оракул в памяти.

Ожидания (rc/маркер/тег/HEAD) и blob-ключи записей снимаются ДО вызова
субъекта (правило 8); реестр публикации живёт в origin/main установки,
управляемой батареей, — не в рабочем дереве проверки."""
import argparse
import importlib.util
import json
import os
import re
import shutil
import subprocess
import hashlib
import sys
import tempfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('round224', HERE.parent / 'svezhest_verdikta_done_224/probe.py')
prior = importlib.util.module_from_spec(spec)
spec.loader.exec_module(prior)
g, put, commit, run, checked = prior.g, prior.put, prior.commit, prior.run, prior.checked

NN = '777'
TAG = f'done/contracts/{NN}/1'
RISK_CASES = {'hit-adversary', 'numeric-adversary', 'hotfix-kept-adversary'}
MARKER = 'вызов=узкий №3 (ОДИН узкий вызов)'
MARKER_PLAIN = 'вызов=узкий №2 (проба plain)'
# Форма хотфикса stable/16 (config/done_call_blobs.tsv): adversary impl-N,
# метка «узкий №N …», call=N из имени; запись после миграции — без map.
MARKER_HOTFIX = 'вызов=узкий №7 по слову владельца R-0742'
VARIANT_TAIL = 'примечание=побайтово иной исторический текст\n'
DATE_LINE = 'дата=2026-12-01'

# Клетки: rc — ожидание честной модели; маркер — целая строка отказа.
CASES = (
    'hit-review', 'hit-adversary',
    'miss-other-blob-review', 'no-record-review', 'empty-registry-review',
    'broken-registry-review', 'incomplete-record-review', 'call-space-review',
    'call-zero-review', 'call-negative-review', 'uppercase-blob-review',
    'duplicate-blob-review', 'worktree-registry-review', 'subject-registry-review',
    'duplicate-key-registry',
    'prefix-blob-review', 'call-mismatch-review', 'plain-marker-review',
    'other-path-record-review', 'other-subject-record-review', 'no-origin-review',
    'numeric-review', 'numeric-adversary', 'hotfix-kept-adversary',
    'numeric-schema-review', 'numeric-extra-field-review',
    'numeric-no-carrier-review', 'numeric-map-review',
)


def record(blobsha, call, reason='историческая нечисловая метка вызова 247 (синтез батареи)'):
    return {'blob': blobsha, 'call': call, 'reason': reason,
            'author': 'fixture', 'date': '2026-12-09', 'owner_ref': 'R-9999'}


def registry_with(records):
    data = json.loads((ROOT / 'registry/karta-exceptions.json').read_text())
    data['exceptions'].extend(records)
    return json.dumps(data, ensure_ascii=False, indent=2) + '\n'


def plain_registry():
    return (ROOT / 'registry/karta-exceptions.json').read_text()


def hash_object(root, payload):
    p = subprocess.run(['git', '-C', str(root), 'hash-object', '--stdin'],
                       input=payload, capture_output=True, timeout=60)
    if p.returncode:
        raise RuntimeError('HASH_OBJECT ' + repr(p.stderr))
    return p.stdout.decode().strip()


def verdict_text(obj, role, call):
    text = 'accept\nOBJECT=' + obj + '\n'
    if call is not None:
        text += ('СУД: repo=fixture; предмет=' + NN + '; фаза=реализация; роль=' + role
                 + '; ' + call + '; ' + DATE_LINE + '; сессия=fixture\n')
    return text


def make_world(work, case):
    """Одноразовый субъект: мир 224/231 + носители с меткой; факты — в память."""
    risk = case in RISK_CASES
    root, _target, _ = prior.world201.world(work, 'subject', 'station')
    target = f'contracts/{NN}-work.md'
    put(root, target, prior.world201.contract_text('рисковый' if risk else 'обычный', 'станция'))
    for writer, reader in (('freeze_contract.sh', 'reader.sh'),
                           ('lib_registry.sh', 'spawner.sh'),
                           ('done_contract.sh', 'speccer.sh')):
        put(root, 'scripts/' + writer, '#!/usr/bin/env bash\nexit 0\n')
        put(root, 'scripts/' + reader, '#!/usr/bin/env bash\nexit 0\n')
        put(root, 'scripts/consumers.d/' + writer + '__' + reader.replace('.', '_') + '.tsv',
            'scripts/' + writer + '\tscripts/' + reader + '\n')
    commit(root, 'world before freeze')
    put(root, 'app/identity/model.js', 'module.exports = 2;\n')
    commit(root, 'freeze original contract')
    g(root, 'tag', '-a', f'frozen/contracts/{NN}/1', '-m', 'fixture freeze')
    put(root, 'app/identity/model.js', 'module.exports = 3;\n')
    obj = commit(root, 'real implementation')

    def carrier(role, name, call, tail=''):
        path = f'verdicts/{role}/contracts-{NN}-{name}.md'
        put(root, path, verdict_text(obj, role, call) + tail)
        commit(root, 'judgment ' + role + ' ' + name)
        return path

    plain_case = case == 'plain-marker-review'
    marker = MARKER_PLAIN if plain_case else MARKER
    review_numeric = risk or case == 'numeric-review'
    review_path = carrier('review', 'impl-v2-x' if plain_case else 'impl-3',
                          'вызов=3/9' if review_numeric else marker,
                          tail=VARIANT_TAIL if case == 'miss-other-blob-review' else '')
    adversary_path = ''
    if risk:
        if case == 'hotfix-kept-adversary':
            adversary_path = carrier('adversary', 'impl-7', MARKER_HOTFIX)
        else:
            adversary_path = carrier('adversary', 'impl-3',
                                     marker if case == 'hit-adversary' else 'вызов=3/9')
    foreign_path = ''
    if case == 'other-subject-record-review':
        foreign_path = 'verdicts/review/contracts-778-impl-3.md'
        put(root, foreign_path, verdict_text(obj, 'review', 'вызов=узкий №3 (чужой предмет)'))
        commit(root, 'foreign subject carrier')

    # ── ключи записей: ТОЧНЫЕ blob-и носителей на HEAD, сняты до субъекта ──
    review_blob = g(root, 'rev-parse', 'HEAD:' + review_path)
    adversary_blob = g(root, 'rev-parse', 'HEAD:' + adversary_path) if adversary_path else ''
    contract_blob = g(root, 'rev-parse', 'HEAD:' + target)
    foreign_blob = g(root, 'rev-parse', 'HEAD:' + foreign_path) if foreign_path else ''
    marker_blob = review_blob
    pristine = verdict_text(obj, 'review', marker)
    variant = case == 'miss-other-blob-review'
    if variant:
        # Тот же текст метки, ДРУГОЙ blob: ключ записи — blob нетронутого текста.
        marker_blob = hash_object(root, pristine.encode())

    rec = record(marker_blob, '4' if case == 'call-mismatch-review' else '3')
    if case == 'prefix-blob-review':
        tail = review_blob[8:]
        rec = record(review_blob[:8] + ('0' if tail[0] != '0' else '1') + tail[1:], '3')
    if case == 'other-path-record-review':
        rec = record(contract_blob, '3')
    if case == 'other-subject-record-review':
        rec = record(foreign_blob, '3')
    if case == 'uppercase-blob-review':
        rec = record(review_blob.upper(), '3')
    if case == 'call-space-review':
        rec = record(review_blob, ' 3')
    if case == 'call-zero-review':
        rec = record(review_blob, '0')
    if case == 'call-negative-review':
        rec = record(review_blob, '-1')
    if case == 'incomplete-record-review':
        rec = {k: v for k, v in record(review_blob, '3').items() if k != 'call'}
    if case == 'plain-marker-review':
        rec = record(review_blob, '5')
    hit_record = record(
        adversary_blob if case in ('hit-adversary', 'hotfix-kept-adversary') else review_blob,
        '7' if case == 'hotfix-kept-adversary' else '3',
        reason='миграция stable/16: строка config/done_call_blobs.tsv в реестр 232 (синтез батареи)'
        if case == 'hotfix-kept-adversary'
        else 'историческая нечисловая метка вызова 247 (синтез батареи)')

    registry, worktree_record, subject_record, no_origin = plain_registry(), '', False, False
    if case in ('hit-review', 'hit-adversary', 'hotfix-kept-adversary'):
        registry = registry_with([hit_record])
    elif case in ('miss-other-blob-review', 'no-record-review'):
        registry = registry_with([rec]) if variant else plain_registry()
    elif case == 'empty-registry-review':
        registry = '{"version": 1, "exceptions": []}\n'
    elif case == 'broken-registry-review':
        registry = '{\n'
    elif case == 'duplicate-key-registry':
        # Один повтор верхнеуровневого ключа при валидной адресной записи:
        # JSON Schema видит последнее значение, повторы судит отдельный читатель.
        registry = registry_with([hit_record]).replace(
            '"version": 1,', '"version": 1, "version": 1,', 1)
    elif case in ('incomplete-record-review', 'call-space-review', 'call-zero-review',
                  'call-negative-review', 'uppercase-blob-review', 'duplicate-blob-review',
                  'prefix-blob-review', 'call-mismatch-review', 'plain-marker-review',
                  'other-path-record-review', 'other-subject-record-review'):
        doubles = [record(review_blob, '3'), record(review_blob, '4')] \
            if case == 'duplicate-blob-review' else [rec]
        registry = registry_with(doubles)
    elif case == 'worktree-registry-review':
        registry, worktree_record = plain_registry(), registry_with([record(review_blob, '3')])
    elif case == 'subject-registry-review':
        subject_record = True
    elif case in ('numeric-schema-review', 'numeric-extra-field-review',
                  'numeric-no-carrier-review', 'numeric-map-review'):
        # A disjoint numeric record must not poison a valid nonnumeric hit.
        # Malformed neighbors must invalidate the entire published registry.
        numeric = record('a' * 40, '3')
        numeric.update(kind='numeric-conflict',
                       carrier='verdicts/adversary/contracts-778-impl-3.md',
                       role='adversary')
        if case == 'numeric-extra-field-review':
            numeric['extra'] = 'forbidden'
        elif case == 'numeric-no-carrier-review':
            del numeric['carrier']
        elif case == 'numeric-map-review':
            numeric['map'] = [f'К-{n:02d}: чисто' for n in range(1, 18)]
        registry = registry_with([hit_record, numeric])
    elif case == 'no-origin-review':
        registry, no_origin = registry_with([record(review_blob, '3')]), True

    if subject_record:
        put(root, 'registry/karta-exceptions.json', registry_with([record(review_blob, '3')]))
        commit(root, 'subject self-served registry')

    head = g(root, 'rev-parse', 'HEAD')
    expected = 0 if case in ('hit-review', 'hit-adversary', 'numeric-review',
                             'numeric-adversary', 'hotfix-kept-adversary',
                             'numeric-schema-review') else 1
    refusing = review_path
    marker_line = '' if expected == 0 else f'done: VERDICT_ROUND_CONFLICT: review: {refusing}\n'
    return {'root': root, 'target': target, 'expected': expected, 'marker': marker_line,
            'head': head, 'registry': registry, 'worktree-record': worktree_record,
            'no-origin': no_origin, 'tag': TAG}


def install247(home, carrier, tools_repo, registry_text, schema_text, origin=True):
    tools = home / 'tools'
    shutil.copytree(tools_repo / 'scripts', tools / 'scripts')
    (tools / 'scripts/done_contract.sh').write_bytes(carrier)
    checked(['bash', '-n', tools / 'scripts/done_contract.sh'])
    g(tools, 'init', '-q', '-b', 'main')
    for path in ('config/done_forms.json', 'config/done_forms.schema.json',
                 'ops/server/validators.tsv'):
        put(tools, path, (tools_repo / path).read_text())
    put(tools, 'registry/karta-exceptions.json', registry_text)
    put(tools, 'registry/karta-exceptions.schema.json', schema_text)
    commit(tools, 'installed done 247')
    if origin:
        bare = home / 'origin247.git'
        run(['git', 'init', '--bare', '-q', '-b', 'main', bare])
        g(tools, 'remote', 'add', 'origin', str(bare))
        run(['git', '-C', tools, 'push', '-q', 'origin', 'main'])
        run(['git', '-C', tools, 'fetch', '-q', 'origin'])
    return tools / 'scripts/done_contract.sh'


def clean_env():
    env = {k: v for k, v in os.environ.items() if not k.startswith(('GIT_', 'HARNESS_PROJECT_'))}
    env['GIT_CONFIG_GLOBAL'] = env['GIT_CONFIG_SYSTEM'] = '/dev/null'
    return env


def suite(carrier, cases, label, tools_repo):
    red = 0
    schema = (HERE / 'model/karta-exceptions.schema.json').read_text()
    with tempfile.TemporaryDirectory(prefix='metki247-', dir=os.environ['TMPDIR']) as temp:
        work = Path(temp)
        for index, case in enumerate(cases):
            home = work / str(index)
            home.mkdir()
            facts = make_world(home, case)
            subject = install247(home, carrier, tools_repo, facts['registry'], schema,
                                 origin=not facts['no-origin'])
            if facts['worktree-record']:
                put(home / 'tools', 'registry/karta-exceptions.json', facts['worktree-record'])
            result = run(['bash', subject, facts['target'], 'fixture done', facts['root']],
                         cwd=facts['root'], env=clean_env())
            if result.returncode not in (0, 1):
                raise RuntimeError('SUBJECT_ENV ' + case + repr(result.stderr))
            errors = []
            if result.returncode != facts['expected']:
                errors.append('RC')
            stderr = result.stderr.decode(errors='surrogateescape')
            if facts['marker']:
                if stderr != facts['marker']:
                    errors.append('DIAGNOSIS')
            elif stderr:
                errors.append('PIPES')
            if result.stdout:
                errors.append('PIPES')
            tags = g(facts['root'], 'tag', '-l', 'done/contracts/*').splitlines()
            if facts['expected'] == 0:
                if tags != [facts['tag']] \
                        or g(facts['root'], 'rev-parse', facts['tag'] + '^{commit}') != facts['head'] \
                        or g(facts['root'], 'cat-file', '-t', facts['tag']) != 'tag':
                    errors.append('ANNOTATED_TAG')
            elif tags:
                errors.append('TAG_ON_REFUSAL')
            if g(facts['root'], 'rev-parse', 'HEAD') != facts['head']:
                errors.append('HEAD_CHANGED')
            red += bool(errors)
            print(label, case, 'RED' if errors else 'GREEN', ','.join(errors),
                  'RAW_RC', result.returncode,
                  repr(result.stderr) if errors else '', flush=True)
    return red


def carriers():
    source = json.loads((HERE / 'source.json').read_text())
    saved = {}
    for path, sha in source['nositeli'].items():
        data = (HERE / path).read_bytes()
        if hashlib.sha256(data).hexdigest() != sha:
            raise RuntimeError('CARRIER_CHANGED ' + path)
        saved[path] = data
    links = source['stab_vhod']
    if not CASES or len(CASES) != len(set(CASES)) or not links:
        raise RuntimeError('EMPTY_OR_DUPLICATE_CATALOG')
    if any(x['case'] not in CASES or x['stab'] not in saved for x in links):
        raise RuntimeError('UNKNOWN_LINK')
    if (HERE / 'stabs.tsv').read_text() != ''.join(x['stab'] + '\t' + x['case'] + '\n' for x in links):
        raise RuntimeError('STAB_TSV_CHANGED')
    return source, saved


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--repo', type=Path)
    for mode in ('model', 'stabs', 'sintaksis', 'catalog'):
        modes.add_argument('--' + mode, action='store_true')
    args = parser.parse_args()
    scratch = ROOT / 'tmp/scratch-arch247'
    scratch.mkdir(parents=True, exist_ok=True)
    os.environ.setdefault('TMPDIR', str(scratch))
    for name in ('git', 'bash', 'jq', 'date', 'python3'):
        if not shutil.which(name):
            raise RuntimeError('MISSING_TOOL ' + name)
    source, saved = carriers()
    model = saved['model/done_contract.sh']
    tools = (args.repo or ROOT).resolve()
    if args.catalog:
        print('KLETKI', len(CASES), 'STABY', len({x['stab'] for x in source['stab_vhod']}),
              'SVJAZI', len(source['stab_vhod']))
        print('\n'.join(CASES))
        return 0
    if args.sintaksis:
        for path, data in saved.items():
            if path.endswith('.py'):
                compile(data, path, 'exec')
        for path in saved:
            if path.endswith('.sh'):
                subprocess.run(['bash', '-n'], input=saved[path], capture_output=True, check=True)
        for path in ('model/done_contract.sh', 'red_done_metki_247.sh'):
            checked(['bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / path])
        for path in HERE.glob('*.py'):
            compile(path.read_bytes(), str(path), 'exec')
        # Self-application includes old map/mapless and numeric-conflict 255.
        checked(['bash', ROOT / 'scripts/validate_std.sh', 'json',
                 HERE / 'model/karta-exceptions.schema.json', ROOT / 'registry/karta-exceptions.json'])
        print('SINTAKSIS', len(saved) + 1, 'SHELLCHECK', 2)
        return 0
    if args.stabs:
        if suite(model, CASES, 'CONTROL', tools):
            return 1
        alive = 0
        for link in source['stab_vhod']:
            carrier = saved[link['stab']]
            alive += suite(carrier, [link['case']], link['stab'], tools) == 0
        print('STABY', len({x['stab'] for x in source['stab_vhod']}), 'SVJAZI',
              len(source['stab_vhod']), 'ZHIVYH', alive)
        return int(alive != 0)
    candidate = model if args.model else (tools / 'scripts/done_contract.sh').read_bytes()
    red = suite(candidate, CASES, 'MODEL' if args.model else 'REPO', tools)
    print('KLETKI', len(CASES), 'KRASNYH', red)
    return int(red != 0)


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', str(error), file=sys.stderr)
        sys.exit(2)
