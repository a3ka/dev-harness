#!/usr/bin/env python3
"""Публичная дверь 187а: Git-пин → настоящий channel → argv/rc check."""
import argparse
import ast
import hashlib
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SNAPSHOT = 'governance/baseline/approved.json'
SOURCE = 'governance/decisions/approval-trust-source.json'
CONTRACT = '.harness/contracts/777-work.md'
CELLS = {
    'pinned': (0, ''),
    'renamed-values': (0, ''),
    'candidate-channel': (0, ''),
    'head-differs': (0, ''),
    'future-refs': (0, ''),
    'clone-lock': (0, ''),
    'legacy': (0, ''),
    'relative-root': (0, ''),
    'relative-lock-clone': (0, ''),
    'dash-root': (0, ''),
    'dash-lock-clone': (0, ''),
    'deps-absolute': (0, ''),
    'dash-root-deps': (0, ''),
    'dash-lock-clone-deps': (0, ''),
    'deps-mismatch-absolute': (2, 'ARCH_BRIEF_DEPS'),
    'dash-root-deps-mismatch': (2, 'ARCH_BRIEF_DEPS'),
    'dash-lock-clone-deps-mismatch': (2, 'ARCH_BRIEF_DEPS'),
    'dash-root-deps-lock-missing': (2, 'ARCH_BRIEF_DEPS'),
    'dash-lock-clone-deps-lock-missing': (2, 'ARCH_BRIEF_DEPS'),
    'dash-root-deps-no-modules': (2, 'ARCH_BRIEF_DEPS'),
    'dash-lock-clone-deps-no-modules': (2, 'ARCH_BRIEF_DEPS'),
    'dash-root-runtime-no-lock': (2, 'ARCH_BRIEF_DEPS'),
    'dash-lock-clone-runtime-no-lock': (2, 'ARCH_BRIEF_DEPS'),
    'dash-root-runtime-empty': (0, ''),
    'dash-lock-clone-runtime-empty': (0, ''),
    'dash-product': (0, ''),
    'legacy-dash-root': (0, ''),
    'legacy-dash-lock-clone': (0, ''),
    'legacy-dash-root-deps': (0, ''),
    'legacy-dash-lock-clone-deps': (0, ''),
    'legacy-relative-root': (0, ''),
    'legacy-relative-lock-clone': (0, ''),
    'empty-channel': (1, 'ARCH_CHECK'),
    'source-hash': (2, 'ARCH_NOT_EVALUATED'),
    'source-unmerged': (2, 'ARCH_NOT_EVALUATED'),
    'source-malformed': (2, 'ARCH_NOT_EVALUATED'),
    'digest-mismatch': (1, 'ARCH_CHECK'),
    'check-fail': (1, 'ARCH_CHECK'),
    'check-unavailable': (2, 'ARCH_NOT_EVALUATED'),
    'gate-not-pass': (2, 'ARCH_NOT_EVALUATED'),
    'tool-input': (2, 'ARCH_NOT_EVALUATED'),
    'minus-root': (0, ''),
    'minus-root-dotted': (0, ''),
    'minus-lock-clone': (0, ''),
    'minus-lock-clone-dotted': (0, ''),
    'legacy-minus-root': (0, ''),
    'legacy-minus-root-dotted': (0, ''),
    'legacy-minus-lock-clone': (0, ''),
    'legacy-minus-lock-clone-dotted': (0, ''),
    'minus-product': (0, ''),
    'minus-product-dotted': (0, ''),
}
CHANNEL_FAILURES = {'source-hash', 'source-unmerged', 'source-malformed'}
LEGACY_CELLS = {name for name in CELLS if name.startswith('legacy')}
DASH_CELLS = {name for name in CELLS if 'dash' in name}
RELATIVE_CELLS = {'relative-root', 'relative-lock-clone',
                  'legacy-relative-root', 'legacy-relative-lock-clone',
                  *(DASH_CELLS - {'dash-product'})}
LOCK_CELLS = {'clone-lock', *(name for name in CELLS if 'lock-clone' in name)}
DEPS_CELLS = {name for name in CELLS if 'deps' in name} | {'dash-product'}
DEPS_FAILURES = {name for name, (_, reason) in CELLS.items() if reason == 'ARCH_BRIEF_DEPS'}
MINUS_CELLS = {name for name in CELLS if 'minus' in name}
MINUS_PRODUCTS = {'minus-product', 'minus-product-dotted'}
CLI = r'''"use strict";
const fs = require('node:fs');
const path = require('node:path');
const root = path.resolve(__dirname, '../..');
const config = JSON.parse(fs.readFileSync(path.join(root, 'fixture.json')));
const args = process.argv.slice(2);
const options = {};
let bad = args[0] !== 'check';
for (let i = 1; i < args.length; i += 2) {
  const key = args[i];
  if (!['--base', '--base-digest', ...(config.legacy ? [] : ['--approval-trust'])].includes(key)
      || !args[i + 1] || Object.hasOwn(options, key)) bad = true;
  options[key] = args[i + 1];
}
let trust = null;
let trustPath = null;
try {
  if (options['--approval-trust']) {
    trustPath = path.resolve(options['--approval-trust']);
    trust = JSON.parse(fs.readFileSync(trustPath));
  }
} catch { bad = true; }
fs.appendFileSync(process.env.TRACE256, JSON.stringify({
  args, cwd: process.cwd(), trustPath, trust, config: config.token
}) + '\n');
const emit = (rc, gate, findings = []) => {
  console.log(JSON.stringify({status: gate === 'PASS' ? 'NOT_EVALUATED' : 'FAIL',
    requiredModelGate: gate, unresolved: ['latency.command-acceptance'], findings}));
  process.exit(rc);
};
if (bad || config.behavior === 'input') {
  console.log(JSON.stringify({code: 'ARCHITECTURE_TOOL_INPUT', findings: []}));
  process.exit(2);
}
if (options['--base'] !== 'governance/baseline/approved.json' ||
    options['--base-digest'] !== config.digest) emit(1, 'FAIL', [{code: 'BASELINE_DIGEST_MISMATCH'}]);
if (!config.legacy && JSON.stringify(trust) !== JSON.stringify(config.expected))
  emit(1, 'FAIL', [{code: 'APPROVAL_RELEASE_UNTRUSTED'}]);
if (config.behavior === 'fail') emit(1, 'FAIL');
if (config.behavior === 'unavailable') emit(2, 'NOT_EVALUATED');
if (config.behavior === 'gate') emit(0, 'NOT_EVALUATED');
emit(0, 'PASS');
'''
# Только шов семантики fixture-CLI: source/hash/ancestry проверяет подлинный
# approval-channel.js из пина, не этот loader. Настоящие подписи/anchor — --pinned.
LOADER = "'use strict';\nexports.loadApprovalTrust = (file) => JSON.parse(require('node:fs').readFileSync(file));\n"


def run(*args, cwd=None, env=None, timeout=60):
    return subprocess.run([str(x) for x in args], cwd=cwd, env=env,
                          capture_output=True, text=True, timeout=timeout)


def git(root, *args):
    p = run('git', '-C', root, *args)
    if p.returncode:
        raise RuntimeError('GIT_WORLD: ' + p.stderr)
    return p.stdout.strip()


def put(root, name, value):
    p = root / name
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(value if isinstance(value, str) else json.dumps(value, ensure_ascii=False) + '\n')
    return p


def init(root):
    root.mkdir()
    git(root, 'init', '-q', '-b', 'main')
    git(root, 'config', 'user.name', 'Fixture')
    git(root, 'config', 'user.email', 'fixture@local')
    git(root, 'config', 'core.hooksPath', '/dev/null')
    git(root, 'config', 'commit.gpgsign', 'false')


def commit(root, message):
    git(root, 'add', '-A')
    git(root, 'commit', '-qm', message)
    return git(root, 'rev-parse', 'HEAD')


def fingerprint(root):
    return (git(root, 'rev-parse', 'HEAD'), git(root, 'show-ref'),
            git(root, 'status', '--porcelain'),
            tuple((str(p.relative_to(root)), hashlib.sha256(p.read_bytes()).hexdigest())
                  for p in sorted(root.rglob('*')) if p.is_file() and '.git' not in p.parts))


def profile(product):
    # Форма мира 187/probe.py; policy 226 объявлена явно.
    put(product, 'harness.project.json', {
        'schemaVersion': 1, 'repoId': 'Toy-other', 'language': 'javascript',
        'hooks': {'archBrief': 'other/Product'},
        'projectLayer': {'version': '1', 'profilePath': '.harness/project-layer.json'},
        'workflowPaths': {'contracts': '.harness/contracts', 'verdicts': '.harness/verdicts',
                          'registry': '.harness/registry', 'fixtures': '.harness/fixtures'},
        'git': {'canonicalRemote': 'ssh://git@example.invalid/toy.git'},
        'commands': dict.fromkeys(('test', 'build', 'typecheck', 'lint'), 'true'),
        'ci': {'workflow': '.github/workflows/toy.yml'},
        'barriers': {'mandatory': [], 'optional': []},
        'contextPack': {'rows': [{'kind': 'map', 'path': 'STRUCTURE.md', 'roles': 'architect',
                                  'mandatory': True, 'why': 'project structure'}],
                        'adrPath': 'decisions', 'lessonsPath': '.harness/registry/lessons.tsv'}})
    put(product, '.harness/project-layer.json', {
        'schemaVersion': 1, 'version': '1', 'projectId': 'toy', 'workspaceId': 'toy', 'defaults': {}})
    put(product, '.github/workflows/toy.yml', 'name: toy\non: push\njobs: {}\n')
    put(product, 'STRUCTURE.md', '# Toy\n')
    put(product, '.harness/registry/lessons.tsv', '# Toy\n')
    for name in ('contracts', 'verdicts', 'registry', 'fixtures'):
        (product / '.harness' / name).mkdir(exist_ok=True)


def world(base, name):
    donor, product = base / 'donor model', base / 'candidate project'
    init(donor)
    init(product)
    if name in DASH_CELLS:
        product = product.rename(base / '-product')
    if name in DASH_CELLS:
        donor = donor.rename(product / '-donor')
    if name in MINUS_PRODUCTS:
        product = product.rename(base / '-')
    elif name in MINUS_CELLS:
        donor = donor.rename(product / '-')
    token = 'другая редакция' if name == 'renamed-values' else 'approved-A'
    digest = hashlib.sha256(token.encode()).hexdigest()
    document = put(donor, 'governance/decisions/ACCEPT.md', '# ' + token + '\n')
    original = commit(donor, 'published original')
    ref = {'commit': original, 'path': 'governance/decisions/ACCEPT.md',
           'sha256': hashlib.sha256(document.read_bytes()).hexdigest()}
    entry = {'id': 'https://github.com/a3ka/CompliorOS-architecture/blob/' + original + '/' + ref['path'],
             'sha256': ref['sha256'], 'number': 24, 'class': 'L3', 'value': token}
    trust = {'format': 'complior.decision-journal/1', 'journal': [entry],
             'releases': [{'number': 24, 'value': token, 'digest': digest}]}
    journal = put(donor, 'governance/decisions/journal.json',
                  {'format': trust['format'], 'journal': trust['journal']})
    releases = put(donor, 'governance/decisions/releases.json', {'releases': trust['releases']})
    publication = commit(donor, 'published journal and release')
    manifest = {'format': 'complior.approval-trust-source/1',
                'documents': [dict(ref, id=entry['id'])],
                'journal': {'commit': publication, 'path': str(journal.relative_to(donor)),
                            'sha256': hashlib.sha256(journal.read_bytes()).hexdigest()},
                'releases': {'commit': publication, 'path': str(releases.relative_to(donor)),
                             'sha256': hashlib.sha256(releases.read_bytes()).hexdigest()}}
    if name == 'source-unmerged':
        git(donor, 'checkout', '-qb', 'side-publication')
        put(donor, 'side.txt', 'unmerged\n')
        manifest['journal']['commit'] = commit(donor, 'side-only same journal bytes')
        git(donor, 'checkout', '-q', 'main')
    if name == 'source-hash':
        manifest['journal']['sha256'] = '0' * 64
    put(donor, SOURCE, '{broken\n' if name == 'source-malformed' else manifest)
    if name == 'empty-channel':
        (donor / SOURCE).unlink()
    put(donor, SNAPSHOT, {'digest': digest})
    put(donor, 'expected-digest', digest + '\n')
    config = {'token': token, 'digest': digest, 'expected': trust,
              'legacy': name in LEGACY_CELLS, 'behavior': {
                  'check-fail': 'fail', 'check-unavailable': 'unavailable',
                  'gate-not-pass': 'gate', 'tool-input': 'input'}.get(name, '')}
    put(donor, 'fixture.json', config)
    put(donor, 'tooling/checks/cli.js', CLI)
    put(donor, 'tooling/checks/approvals.js', LOADER)
    if name not in LEGACY_CELLS:
        put(donor, 'tooling/checks/approval-channel.js', (HERE / 'approval-channel.js').read_text())
    if name in DEPS_CELLS:
        put(donor, 'package-lock.json', '{"lockfileVersion":3}\n')
        if not name.endswith('no-modules'):
            (donor / 'node_modules').mkdir()
    if 'runtime-' in name:
        put(donor, 'package.json', {
            'dependencies': {'fixture': '1.0.0'} if name.endswith('no-lock') else {}})
    pin = commit(donor, 'pinned model A')
    git(donor, 'update-ref', 'refs/remotes/origin/main', pin)
    if name in {'head-differs', 'future-refs'}:
        # B полностью валиден, но не тот pin. Его канал отличается от A.
        changed = dict(trust, releases=[{'number': 25, 'value': 'unapproved-B'}])
        release = put(donor, 'governance/decisions/releases.json', {'releases': changed['releases']})
        newer = commit(donor, 'publication B')
        manifest['releases'] = {'commit': newer, 'path': str(release.relative_to(donor)),
                                'sha256': hashlib.sha256(release.read_bytes()).hexdigest()}
        put(donor, SOURCE, manifest)
        head = commit(donor, 'newer model B')
        git(donor, 'update-ref', 'refs/remotes/origin/main', head)
        if name == 'future-refs':
            git(donor, 'tag', 'frozen/contracts/256/9')
            git(donor, 'tag', 'frozen/contracts/999/99')
    # Незакоммиченный источник донора не является истиной.
    if name.endswith('deps-mismatch') or name == 'deps-mismatch-absolute':
        put(donor, 'package-lock.json', '{"lockfileVersion":2}\n')
    if name.endswith('deps-lock-missing'):
        (donor / 'package-lock.json').unlink()
    put(donor, SOURCE, '{"format":"forged-worktree"}\n')
    lock = {'format': 'complioros-architecture-pin/1', 'commit': pin,
            'snapshotDigest': 'f' * 64 if name == 'digest-mismatch' else digest}
    if name in LOCK_CELLS:
        lock['clone'] = os.path.relpath(donor, product) if name in RELATIVE_CELLS else str(donor)
    put(product, 'architecture.lock.json', lock)
    put(product, CONTRACT, '# Work\nКЛАСС ЗАДАЧИ: кодовый.\n')
    profile(product)
    # Намеренно точная копия: content-only оракул не ловил бы источник кандидата.
    put(product, 'approval-trust.json', trust)
    commit(product, 'candidate with decoy trust')
    return donor, product, trust, digest


def observe(installation, name, donor, product, trust, digest, env, cwd, repo_arg):
    """Один запуск: все ожидания и before фиксируются до субъекта."""
    trace = Path(env['TRACE256'])
    if trace.exists():
        trace.unlink()
    before = (fingerprint(donor), fingerprint(product))
    expected_rc, reason = CELLS[name]
    p = run('bash', installation / build.SUBJECT, '--repo', repo_arg,
            '--model-only', CONTRACT, cwd=cwd, env=env)
    events = [json.loads(line) for line in trace.read_text().splitlines()] if trace.exists() else []
    errors = []
    if p.returncode != expected_rc:
        errors.append('RC')
    if reason and not any(line.startswith(reason + ':') for line in p.stderr.splitlines()):
        errors.append('REASON')
    if expected_rc == 0 and not p.stdout.rstrip().endswith('ARCH_187A_OK: архитектура сходится с закреплённой моделью'):
        errors.append('RESULT')
    if expected_rc and 'ARCH_187A_OK:' in p.stdout:
        errors.append('FALSE_GREEN')
    if before != (fingerprint(donor), fingerprint(product)):
        errors.append('SOURCE_CHANGED')
    if name in CHANNEL_FAILURES or name in DEPS_FAILURES:
        if events:
            errors.append('CHECK_AFTER_PREPARATION_FAILURE')
    elif len(events) != 1:
        errors.append('CHECK_NOT_CALLED_ONCE')
    else:
        event = events[0]
        args = event['args']
        expected_digest = 'f' * 64 if name == 'digest-mismatch' else digest
        if args[:5] != ['check', '--base', SNAPSHOT, '--base-digest', expected_digest]:
            errors.append('BASE_ARGV')
        if name in LEGACY_CELLS:
            if args != ['check', '--base', SNAPSHOT, '--base-digest', digest]:
                errors.append('LEGACY_ARGV')
        else:
            if len(args) != 7 or args[5] != '--approval-trust':
                errors.append('TRUST_ARGV')
            if event['trust'] != (dict(trust, journal=[], releases=[]) if name == 'empty-channel' else trust):
                errors.append('PINNED_TRUST_BYTES')
            if event['trustPath']:
                path = Path(event['trustPath'])
                if path.is_relative_to(product) or path.is_relative_to(donor):
                    errors.append('CANDIDATE_OR_DONOR_TRUST')
                if Path(event['cwd']).exists() or path.exists():
                    errors.append('TEMP_NOT_CLEANED')
    if name in DASH_CELLS or name in DEPS_CELLS or name in MINUS_CELLS:
        leftovers = sorted(path.name for path in Path(env['TMPDIR']).iterdir())
        print('TMP_LEFT', leftovers, flush=True)
        if leftovers:
            errors.append('TEMP_NOT_CLEANED')
    infrastructure = any(mark in p.stderr for mark in ('SyntaxError', 'syntax error', 'Traceback', 'command not found'))
    # JSON источника нарочно битый; его SyntaxError — предметный rc2, не сбой теста.
    if name == 'source-malformed' and p.returncode == 2 and 'ARCH_NOT_EVALUATED:' in p.stderr:
        infrastructure = False
    return errors, p, infrastructure


def evaluate_minus(installation, name, base, donor, product, trust, digest, env):
    """Литеральный '-' и его соседи в одном мире, с OLDPWD и без него."""
    decoy = base / 'oldpwd-decoy'
    decoy.mkdir()
    errors, infrastructure, results = [], False, []
    product_operand = name in MINUS_PRODUCTS
    absolute = str(product if product_operand else donor)
    forms = [absolute, './-']
    if not name.endswith('-dotted'):
        forms.append('-')
    # Ожидание decoy закреплено до первого вызова субъекта.
    skip = (0, 'ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)\n', '')
    for oldpwd in (None, str(decoy)):
        if oldpwd is None:
            env.pop('OLDPWD', None)
        else:
            env['OLDPWD'] = oldpwd
        for operand in forms:
            cwd, repo_arg = product, product
            if product_operand:
                cwd, repo_arg = base, operand
            elif name in LOCK_CELLS:
                lock = json.loads((product / 'architecture.lock.json').read_text())
                lock['clone'] = operand
                put(product, 'architecture.lock.json', lock)
                env.pop('ARCHITECTURE_ROOT', None)
            else:
                env['ARCHITECTURE_ROOT'] = operand
            found, p, infra = observe(installation, name, donor, product, trust, digest,
                                      env, cwd, repo_arg)
            print('MINUS_FORM', name, repr(operand), 'OLDPWD',
                  'unset' if oldpwd is None else 'decoy', 'ERRORS', ','.join(found),
                  'SUBJECT_RC', p.returncode, flush=True)
            errors.extend(found)
            infrastructure |= infra
            results.append((p.returncode, p.stdout, p.stderr))
        if product_operand:
            trace = Path(env['TRACE256'])
            if trace.exists():
                trace.unlink()
            before = (fingerprint(donor), fingerprint(product))
            q = run('bash', installation / build.SUBJECT, '--repo', decoy,
                    '--model-only', CONTRACT, cwd=base, env=env)
            if ((q.returncode, q.stdout, q.stderr) != skip
                    or (trace.exists() and trace.read_text())
                    or before != (fingerprint(donor), fingerprint(product))
                    or any(decoy.iterdir())):
                errors.append('OLDPWD_CONTROL')
    if any(result != results[0] for result in results[1:]):
        errors.append('RELATIVE_PATH_EQUIVALENCE')
    return list(dict.fromkeys(errors)), p, infrastructure


def evaluate(installation, name):
    with tempfile.TemporaryDirectory(prefix='approval-256-') as scratch:
        base = Path(scratch)
        donor, product, trust, digest = world(base, name)
        # Иная глубина обязательна для различения относительного git -C fetch.
        door_tmp = base / 'door-tmp' / 'deep'
        door_tmp.mkdir(parents=True)
        env = {'PATH': os.environ['PATH'], 'HOME': str(base), 'TMPDIR': str(door_tmp),
               'LANG': 'C.UTF-8', 'TRACE256': str(base / 'trace.jsonl'),
               'ARCHITECTURE_ROOT': str(donor),
               'GIT_CONFIG_GLOBAL': '/dev/null', 'GIT_CONFIG_SYSTEM': '/dev/null',
               'COMPLIOR_APPROVAL_TRUST': str(product / 'approval-trust.json')}
        if name in MINUS_CELLS:
            return evaluate_minus(installation, name, base, donor, product, trust, digest, env)
        errors, infrastructure = [], False
        results = []
        forms = [str(donor)]
        if name in RELATIVE_CELLS:
            relative = os.path.relpath(donor, product)
            forms.extend(['./' + relative, relative])
        for root in forms:
            if name in LOCK_CELLS:
                # Тот же источник clone, а не ENV, включая абсолютного соседа.
                lock = json.loads((product / 'architecture.lock.json').read_text())
                lock['clone'] = root
                put(product, 'architecture.lock.json', lock)
                env.pop('ARCHITECTURE_ROOT', None)
            else:
                env['ARCHITECTURE_ROOT'] = root
            found, p, infra = observe(installation, name, donor, product, trust, digest,
                                      env, product, product)
            errors.extend(found)
            infrastructure |= infra
            # Именованный отказ содержит путь; сравниваем всё, кроме его формы.
            results.append((p.returncode, p.stdout, p.stderr.replace(root, '<ROOT>')))
        if name == 'dash-product':
            found, p, infra = observe(installation, name, donor, product, trust, digest,
                                      env, base, '-product')
            errors.extend(found)
            infrastructure |= infra
            results.append((p.returncode, p.stdout, p.stderr.replace(str(donor), '<ROOT>')))
        if any(result != results[0] for result in results[1:]):
            errors.append('RELATIVE_PATH_EQUIVALENCE')
        return list(dict.fromkeys(errors)), p, infrastructure


def suite(installation, names):
    failed = []
    for name in names:
        errors, p, infra = evaluate(installation, name)
        print('CELL', name, 'RED' if errors else 'GREEN', ','.join(errors), 'SUBJECT_RC', p.returncode, flush=True)
        if errors:
            print('SUBJECT_STDERR', p.stderr.strip(), flush=True)
            failed.append(name)
        if infra and errors:
            raise RuntimeError('SUBJECT_INFRA_ERROR ' + name)
    print('CELLS', len(names), 'FAILURES', len(failed), flush=True)
    return int(bool(failed))


def syntax():
    for p in HERE.glob('*.py'):
        ast.parse(p.read_text(), filename=str(p))
    with tempfile.TemporaryDirectory(prefix='syntax-256-') as scratch:
        for mutation in ('', *build.LINKS):
            subject = Path(scratch) / (mutation or 'model')
            subject.write_text(build.model(mutation))
            p = run('bash', '-n', subject)
            if p.returncode:
                print(p.stderr)
                return 1
    p = run('bash', ROOT / 'scripts/validate_std.sh', 'bash', HERE / 'red_approval_trust_256.sh')
    print(p.stdout, p.stderr, end='')
    return p.returncode


def pinned(root):
    pin = '0609cecf3417a7b66cdc3d4597e5ab56271a40ca'
    if git(root, 'rev-parse', pin + '^{commit}') != pin:
        raise RuntimeError('PIN24_UNAVAILABLE')
    with tempfile.TemporaryDirectory(prefix='real-pin-256-') as scratch:
        base = Path(scratch)
        product = base / 'product'
        product.mkdir()
        put(product, 'architecture.lock.json', {'commit': pin,
            'snapshotDigest': 'd8244ee592a334b0046ade418fe4b451a0e27ad52605ecf7d90f5e595ded18df'})
        put(product, CONTRACT, 'КЛАСС ЗАДАЧИ: кодовый.\n')
        profile(product)
        installation = build.write_installation(base / 'honest')
        env = dict(os.environ, ARCHITECTURE_ROOT=str(root))
        p = run('bash', installation / build.SUBJECT, '--repo', product, '--model-only', CONTRACT,
                cwd=product, env=env, timeout=300)
        print(p.stdout, p.stderr, end='')
        print('REAL_PIN', pin, 'RC', p.returncode)
        return p.returncode


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group(required=True)
    modes.add_argument('--repo', type=Path)
    modes.add_argument('--model', action='store_true')
    modes.add_argument('--stabs', action='store_true')
    modes.add_argument('--catalog', action='store_true')
    modes.add_argument('--sintaksis', action='store_true')
    modes.add_argument('--pinned', type=Path)
    parser.add_argument('--case', choices=CELLS)
    args = parser.parse_args()
    names = [args.case] if args.case else list(CELLS)
    if args.catalog:
        assert build.LINKS and CELLS
        assert all(a in CELLS and b in CELLS for a, b in build.LINKS.values())
        print('CELLS', len(CELLS), 'STABS', len(build.LINKS))
        return 0
    if args.sintaksis:
        return syntax()
    if args.pinned:
        return pinned(args.pinned.resolve())
    if args.repo:
        return suite(args.repo.resolve(), names)
    with tempfile.TemporaryDirectory(prefix='subject-256-') as scratch:
        base = Path(scratch)
        honest = build.write_installation(base / 'honest')
        if args.model:
            return suite(honest, names)
        if suite(honest, list(CELLS)):
            raise RuntimeError('HONEST_CONTROL_FAILED')
        alive = []
        for mutation, (cell, neighbor) in build.LINKS.items():
            installation = build.write_installation(base / mutation, mutation)
            errors, p, infra = evaluate(installation, cell)
            neighbor_errors, _, neighbor_infra = evaluate(installation, neighbor)
            caught = bool(errors) and not infra
            green = not neighbor_errors and not neighbor_infra
            print('STAB', mutation, 'CASE', cell, 'NAMED_RED', caught,
                  'HONEST_NEIGHBOR', green, 'ERRORS', ','.join(errors), 'SUBJECT_RC', p.returncode, flush=True)
            if not caught or not green:
                alive.append(mutation)
        print('STABS', len(build.LINKS), 'ZHIVYH', len(alive))
        return int(bool(alive))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
