"""Pin-form extension of 231; real CLI/world and registry oracle reused from 247/255."""
import copy
import importlib.util
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('pin255', HERE.parent / 'done_chislovaja_metka_255/probe.py')
numeric = importlib.util.module_from_spec(spec)
spec.loader.exec_module(numeric)
prior = numeric.prior
NEIGHBORS = ('pin', 'pin0', 'pin036', 'pin36x', 'pinx', 'pin36-vyzov1')
KINDS = ('accept', 'selected', 'fail', 'no-record', 'wrong-blob', 'wrong-carrier', 'wrong-role', 'wrong-call')
CASES = tuple('pin-' + role + '-' + kind for role in ('review', 'adversary') for kind in KINDS)
CASES += tuple('pin-' + role + '-neighbor-' + suffix for role in ('review', 'adversary') for suffix in NEIGHBORS)
CASES += ('pin-legacy-plain-neighbor',)
# Н-39: each mutation is bound only to an input observing its actual defect.
MUTATIONS = {
    'plain': ('pin-review-accept',),
    'ng1': ('pin-review-selected', 'pin-review-fail', 'pin-adversary-fail'),
    'leading-zero': ('pin-review-neighbor-pin036', 'pin-adversary-neighbor-pin036'),
    'first-broad': ('pin-legacy-plain-neighbor',),
    'ignore-blob': ('pin-review-wrong-blob',),
    'ignore-carrier': ('pin-review-wrong-carrier',),
    'ignore-role': ('pin-adversary-wrong-role',),
}


def make_world(home, case):
    from probe import prior as compat, filename
    root, _, _ = compat.world201.world(home, 'subject', 'mob')
    target = '.harness/contracts/302-work.md'
    prior.put(root, target, compat.world201.contract_text('рисковый', 'станция'))
    for writer, reader in (('freeze_contract.sh', 'reader.sh'), ('lib_registry.sh', 'spawner.sh'), ('done_contract.sh', 'speccer.sh')):
        prior.put(root, 'scripts/' + writer, '#!/usr/bin/env bash\nexit 0\n')
        prior.put(root, 'scripts/' + reader, '#!/usr/bin/env bash\nexit 0\n')
        prior.put(root, 'scripts/consumers.d/' + writer + '__' + reader.replace('.', '_') + '.tsv', 'scripts/' + writer + '\tscripts/' + reader + '\n')
    prior.commit(root, 'pin world before freeze')
    prior.g(root, 'tag', '-a', 'frozen/contracts/302/1', '-m', 'fixture freeze')
    records = json.loads((HERE / 'pin_source.json').read_text())
    objects = {}
    for row in records:
        if row['object'] not in objects:
            prior.put(root, 'app/identity/model.js', 'module.exports = ' + str(len(objects) + 10) + ';\n')
            objects[row['object']] = prior.commit(root, 'distinct implementation ' + row['object'])
    plain = case == 'pin-legacy-plain-neighbor'
    role, kind = ('review', 'plain') if plain else case[4:].split('-', 1)
    neighbor = kind.startswith('neighbor-')
    selected = f'.harness/verdicts/{role}/contracts-302-impl-pin36.md'
    if neighbor:
        selected = selected.replace('pin36.md', kind[len('neighbor-'):] + '.md')
    if plain:
        records = [dict(role=r, suffix='v1', first='accept', object=records[-1]['object'],
                        record='СУД: фаза=реализация; вызов=2') for r in ('review', 'adversary')]
    exceptions = []
    base = prior.g(root, 'rev-parse', 'HEAD')
    for index, row in enumerate(records):
        prior.g(root, 'switch', '-q', '-c', 'pin-carrier' + str(index), base)
        suffix = row['suffix']
        first = row['first']
        record = row['record']
        obj = objects[row['object']]
        if kind == 'selected' and suffix == ('6' if row['role'] == 'adversary' else '2'):
            first = 'FAIL'
        if row['role'] == role and suffix == 'pin36':
            if kind == 'fail':
                first = 'FAIL'
            if neighbor:
                suffix = kind[len('neighbor-'):]
        path = '.harness/verdicts/' + row['role'] + '/' + filename('302', suffix)
        text = first + '\nOBJECT=' + obj + '\n' + record.replace(row['object'], obj) + '\n'
        prior.put(root, path, text)
        tip = prior.commit(root, 'independent pin judgment ' + str(index))
        if prior.g(root, 'rev-parse', tip + '^') != base:
            raise RuntimeError('PIN_CARRIERS_NOT_PARALLEL')
        if row['suffix'] == 'pin36':
            rec = prior.record(prior.g(root, 'rev-parse', 'HEAD:' + path), '36', '231 synthetic pin numeric conflict')
            rec.update(kind='numeric-conflict', carrier=path, role=row['role'])
            if row['role'] == role:
                if kind == 'no-record':
                    continue
                if kind == 'wrong-blob':
                    rec['blob'] = '0' * 40
                elif kind == 'wrong-carrier':
                    rec['carrier'] = path.replace('pin36', 'pin37')
                elif kind == 'wrong-role':
                    rec['role'] = 'adversary' if role == 'review' else 'review'
                elif kind == 'wrong-call':
                    rec['call'] = '37'
            exceptions.append(rec)
    prior.g(root, 'switch', '-q', 'main')
    for index in range(len(records)):
        prior.g(root, 'merge', '-q', '--no-ff', 'pin-carrier' + str(index), '-m', 'land pin judgment')
    expected = 0 if kind in ('accept', 'selected', 'plain') else 1
    marker = ''
    if kind == 'fail':
        marker = (f'done: свежий вердикт адверсария {selected} не accept' if role == 'adversary' else
                  'done: несколько вердиктов, свежий ' + Path(selected).name + ' не accept') + '\n'
    elif expected:
        reason = 'VERDICT_ROUND_MISSING' if neighbor else 'VERDICT_ROUND_CONFLICT'
        marker = f'done: {reason}: {role}: {selected}\n'
    return dict(root=root, target=target, expected=expected, marker=marker,
                head=prior.g(root, 'rev-parse', 'HEAD'), tag='done/contracts/302/1',
                registry=numeric.registry(exceptions), **{'worktree-record': '', 'no-origin': False})


def mutate(policy, name):
    policy = copy.deepcopy(policy)
    rules = [row for row in policy['verdicts'] if row['pattern'] == r'-impl-pin([1-9][0-9]*)\.md$']
    if len(rules) != 1:
        raise RuntimeError('PIN_MUTATION_REQUIRES_ONE_RULE')
    rule = rules[0]
    if name == 'plain':
        rule['mode'] = 'plain'
    elif name == 'ng1':
        rule.update(version_group=0, number_group=1, mode='numbered')
    elif name == 'leading-zero':
        rule['pattern'] = r'-impl-pin([0-9]+)\.md$'
    elif name == 'first-broad':
        policy['verdicts'].remove(rule)
        rule.update(pattern=r'-impl-(v|pin)?([1-9][0-9]*)\.md$', version_group=2)
        policy['verdicts'].insert(0, rule)
    return policy


def suite(carrier, cases, label, tools, mutation=None):
    old_world, old_install = prior.make_world, prior.install247
    def install(home, data, repo, registry, _schema, origin=True):
        subject = old_install(home, data, repo, registry,
                              (repo / 'registry/karta-exceptions.schema.json').read_text(), origin)
        if mutation in ('plain', 'ng1', 'leading-zero', 'first-broad'):
            policy = json.loads((repo / 'config/done_forms.json').read_text())
            prior.put(home / 'tools', 'config/done_forms.json', json.dumps(mutate(policy, mutation)) + '\n')
            prior.commit(home / 'tools', 'mutant pin policy ' + mutation)
        return subject
    prior.make_world, prior.install247 = make_world, install
    try:
        return prior.suite(carrier, cases, label, tools)
    finally:
        prior.make_world, prior.install247 = old_world, old_install


def check(tools, model=False, stabs=False):
    # 231's historical reference predates 255. Reuse 255's hashed honest carrier
    # for the new registered worlds, not a reconstruction of its implementation.
    old_here, old_cases = prior.HERE, prior.CASES
    prior.HERE, prior.CASES = numeric.HERE, numeric.CASES
    try:
        _, saved = prior.carriers()
    finally:
        prior.HERE, prior.CASES = old_here, old_cases
    carrier = saved['model/done_contract.sh'] if model or stabs else (tools / 'scripts/done_contract.sh').read_bytes()
    red = suite(carrier, CASES, 'PIN_CONTROL' if stabs else 'PIN_MODEL' if model else 'PIN_REPO', tools)
    if red or not stabs:
        print('PIN_KLETKI', len(CASES), 'KRASNYH', red, flush=True)
        return red
    alive = 0
    for name, cases in MUTATIONS.items():
        mutant = saved['stabs/' + name + '/done_contract.sh'] if name.startswith('ignore-') else carrier
        for case in cases:
            alive += suite(mutant, [case], 'PIN_STAB_' + name, tools, name) == 0
        # A permitted neighboring spelling remains green with every mutation.
        if suite(mutant, ['pin-review-accept' if name == 'first-broad' else 'pin-legacy-plain-neighbor'],
                 'PIN_NEIGHBOR_' + name, tools, name):
            return 1
    print('PIN_STABY', len(MUTATIONS), 'ZHIVYH', alive, flush=True)
    return alive
