#!/usr/bin/env python3
"""266: real omp + synthetic HTTP; complete expected data is held before each run."""
import argparse
import ast
import copy
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import time

sys.dont_write_bytecode = True
import cases
import reference

HERE, ROOT = reference.HERE, reference.ROOT
BASE_ROSTER = json.loads(reference.blob('config/agent_models.json'))
BASE_BYTES = {path: reference.blob(path) for path in reference.PROTECTED}
STAND = reference.helper129()


def collapsed(values):
    result = []
    for value in values:
        if not result or value != result[-1]:
            result.append(value)
    return tuple(result)


def run_command(argv, cwd, env=None, timeout=90):
    try:
        return subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True, timeout=timeout)
    except subprocess.TimeoutExpired as error:
        raise RuntimeError('NOT_IMPLEMENTED: runtime timeout: ' + str(argv[0])) from error


def build(subject, world, case, model, mutation):
    roster = json.loads((subject / 'config/agent_models.json').read_text())
    mapped, replacements = STAND.remap(roster)
    project = world / 'proj'
    (project / '.omp/agents').mkdir(parents=True)
    (project / '.omp/extensions').mkdir()
    (project / 'config').mkdir()
    role = case['role']
    shutil.copyfile(subject / ('.omp/agents/' + role + '.md'), project / ('.omp/agents/' + role + '.md'))
    configured = copy.deepcopy(roster)
    configured['models'] = mapped
    if 'auto_fallback' in case:
        configured['tiers'][configured['roles'][role]]['autoFallback'] = case['auto_fallback']
    (project / 'config/agent_models.json').write_text(json.dumps(configured))
    original_cfg = (subject / '.omp/config.yml').read_text()
    cfg = '\n'.join(line for key in ('modelRoles', 'retry', 'task', 'isolation')
                    for line in STAND.top_block(original_cfg, key)) + '\n'
    for selector in sorted(replacements, key=len, reverse=True):
        cfg = cfg.replace('"' + selector + '"', '"' + replacements[selector] + '"')
    if 'auto_fallback' in case and case['auto_fallback'] is not True:
        # Same generator consequence as autoFallback=false/null; default rescue must
        # not bring the disabled fallback back to a singleton judge.
        tier = configured['roles'][role]
        cfg = '\n'.join(line for line in cfg.splitlines() if not line.startswith('    ' + tier + ':')) + '\n'
    (project / '.omp/config.yml').write_text(cfg)
    source = reference.extension(mutation) if model else (subject / reference.EXTENSION).read_text()
    (project / reference.EXTENSION).write_text(source)
    git = ['git', '-C', str(project), '-c', 'user.name=stand266', '-c', 'user.email=stand266@invalid']
    for args in (['init', '-q'], ['add', '-A'], ['commit', '-qm', 'synthetic world 266']):
        result = run_command(git + args, ROOT)
        if result.returncode:
            raise RuntimeError('NOT_IMPLEMENTED: Git world: ' + result.stderr)
    modes = {family: 'ok' for family in mapped}
    modes.update(case['modes'])
    item = {'agent': role, 'name': 'Child266', 'task': 'M129\nOBJECT=' + '1' * 40 + '\nyield.', 'isolated': True}
    if case.get('assigned'):
        item['model'] = mapped[case['assigned']]
    plan = {'_marker': 'M129', '_sib_marker': 'SIB129', 'models': modes,
            '_provider_base': str(world / 'provider129.py'),
            '_main_script': [{'name': 'task', 'args': {'i': 'Spawn quota subject', 'context': 'synthetic 266', 'tasks': [item]}}]}
    (world / 'provider129.py').write_bytes(reference.blob('fixtures/workshop_project/fallback_subagent_129/stub_provider.py'))
    (world / 'plan.json').write_text(json.dumps(plan))
    (world / 'requests.jsonl').write_text('')
    home = world / 'home'
    agent = home / '.omp/agent'
    agent.mkdir(parents=True)
    (agent / 'config.yml').write_text(json.dumps({'task': {'perCallModel': 'on'},
                                               'modelRoles': {'vision': mapped[case.get('assigned', 'opus')]}}))
    (world / 'sessions').mkdir()
    providers = {}
    for family, selector in mapped.items():
        provider, model_id = selector.split('/', 1)
        providers.setdefault(provider, {'baseUrl': '', 'api': 'openai-completions', 'auth': 'none', 'models': []})['models'].append(
            {'id': model_id, 'name': model_id, 'contextWindow': 200000, 'maxTokens': 8192})
    providers['stub-main'] = {'baseUrl': '', 'api': 'openai-completions', 'auth': 'none',
                              'models': [{'id': 'main', 'name': 'main', 'contextWindow': 200000, 'maxTokens': 8192}]}
    parent = mapped[case['parent']] if case.get('parent') else 'stub-main/main'
    return project, home, agent, providers, parent, mapped


def runtime_case(subject, case, model=False, mutation=''):
    # Copies precede the subject; the disk of the subject is NEVER reread as oracle.
    expected = copy.deepcopy(case)
    with tempfile.TemporaryDirectory(prefix='quota266-', dir=ROOT / 'tmp/j') as directory:
        world = Path(directory)
        project, home, agent, providers, parent, mapped = build(subject, world, case, model, mutation)
        protected = {p: p.read_bytes() for p in (project / 'config/agent_models.json', project / '.omp/config.yml')}
        process = subprocess.Popen([sys.executable, '-I', '-B', str(HERE / 'stub_provider.py'),
                                    str(world / 'port'), str(world / 'plan.json'), str(world / 'requests.jsonl')],
                                   cwd=ROOT, stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True)
        try:
            for _ in range(100):
                if (world / 'port').exists():
                    break
                if process.poll() is not None:
                    raise RuntimeError('NOT_IMPLEMENTED: provider startup: ' + process.communicate()[1])
                time.sleep(0.05)
            else:
                raise RuntimeError('NOT_IMPLEMENTED: provider did not bind')
            port = int((world / 'port').read_text())
            for provider in providers.values():
                provider['baseUrl'] = f'http://127.0.0.1:{port}/v1'
            (agent / 'models.yml').write_text(json.dumps({'providers': providers}))
            overlay = {'async': {'enabled': False}, 'retry': {'maxRetries': 1, 'baseDelayMs': 1, 'fallbackOn': 'any'}}
            if case.get('role_effort'):
                tier = BASE_ROSTER['roles'][case['role']]
                family = BASE_ROSTER['tiers'][tier]['model'][1:]
                overlay['modelRoles'] = {tier: mapped[family] + ':' + case['role_effort']}
            (world / 'overlay.yml').write_text(json.dumps(overlay))
            env = {'PATH': os.environ['PATH'], 'HOME': str(home), 'TMPDIR': str(world), 'TERM': 'dumb'}
            result = run_command(['omp', '-p', '--no-title', '--no-lsp', '--no-skills', '--no-rules',
                '--thinking', 'off', '--config', str(world / 'overlay.yml'), '--auto-approve',
                '--session-dir', str(world / 'sessions'), '--model', parent, 'Run the stand.'], project, env)
        finally:
            process.terminate()
            try:
                process.communicate(timeout=5)
            except subprocess.TimeoutExpired:
                process.kill()
                process.communicate()
        requests = [json.loads(line) for line in (world / 'requests.jsonl').read_text().splitlines()]
        traffic = [row for row in requests if row['turn'] and not row['parent']]
        if not traffic:
            raise RuntimeError('NOT_IMPLEMENTED: empty child transport sample: ' + result.stdout + result.stderr)
        children = []
        for path in (world / 'sessions').rglob('*.jsonl'):
            rows = [json.loads(line) for line in path.read_text().splitlines()]
            init = next((r for r in rows if r.get('type') == 'session_init' and 'M129' in r.get('task', '')), None)
            if init:
                children.append((init, rows))
        if len(children) != 1:
            summaries = []
            for path in (world / 'sessions').rglob('*.jsonl'):
                for line in path.read_text().splitlines():
                    row = json.loads(line)
                    if row.get('type') == 'session_init':
                        summaries.append({key: row.get(key) for key in ('agent', 'task', 'modelRole')})
            raise RuntimeError('NOT_IMPLEMENTED: child journal absent/ambiguous: ' + json.dumps(summaries) + result.stdout + result.stderr + json.dumps(requests)[:15000])
        init, entries = children[0]
        results = STAND.read_task_results(result.stdout + result.stderr)
        if len(results) != 1:
            raise RuntimeError('NOT_IMPLEMENTED: single-task result changed')
        status, body = results[0]
        actual_status = 'completed' if status == 'completed' else 'failed' if status == 'failed (exit 1)' else status
        reverse = {value: key for key, value in mapped.items()}
        changes = collapsed(reverse.get(row['model'], row['model']) for row in entries if row.get('type') == 'model_change')
        trace = collapsed(row['model'] for row in traffic)
        receipts = [row.get('data') for row in entries if row.get('customType') == 'fallback-route-266']
        errors = []
        if result.returncode != 0:
            # Parent success only confirms delivery. Child rc is judged separately.
            raise RuntimeError('NOT_IMPLEMENTED: parent process failed: ' + str(result.returncode) + ' ' + result.stderr)
        if actual_status != expected['status']:
            errors.append('CHILD_RC')
        if trace != expected['trace']:
            errors.append('TRANSPORT_TRACE')
        if changes != expected['trace']:
            errors.append('MODEL_CHANGE_TRACE')
        if len(traffic) > expected.get('max_requests', 6):
            errors.append('REQUEST_BOUND')
        wanted_receipts = [] if expected['receipt'] is None else [expected['receipt']]
        if receipts != wanted_receipts:
            errors.append('NAMED_REFUSAL')
        if expected['status'] == 'failed' and ('"marker"' in body or any(row.get('type') == 'custom' and row.get('customType') == 'yield' for row in entries)):
            errors.append('YIELD_AFTER_REFUSAL')
        if any(path.read_bytes() != content for path, content in protected.items()):
            errors.append('CONFIG_MUTATED')
        if any(p.is_file() for p in world.rglob('*') if ('verdicts' in p.parts or '.review' in p.parts) or p.name == 'candidates.tsv'):
            errors.append('VERDICT_AFTER_REFUSAL')
        return errors, {'child': actual_status, 'trace': trace, 'changes': changes, 'receipts': receipts,
                        'parent_rc': result.returncode, 'requests': len(traffic), 'init_chain': init.get('retryFallback')}


def evaluate(subject, name, model=False, mutation=''):
    case = copy.deepcopy(cases.CASES[name])
    if case.get('kind') == 'protected':
        differences = [path for path, before in BASE_BYTES.items() if not (subject / path).is_file() or (subject / path).read_bytes() != before]
        return (['PROTECTED_SOURCE_CHANGED'] if differences else []), {'differences': differences}
    if case.get('kind') == 'gate':
        with tempfile.TemporaryDirectory(prefix='gate266-', dir=ROOT / 'tmp/j') as directory:
            trace = Path(directory) / 'trace.tsv'
            selector = BASE_ROSTER['models'][case['family']]
            trace.write_text('adversary\t' + selector + '\tdenied\tQuota266\t' + '1' * 40 + '\n')
            result = run_command(['bash', str(subject / 'scripts/check_sud_model.sh'), '--verdict', 'adversary',
                '--trace', str(trace), '--object', '1' * 40, '--session', 'Quota266', '--root', str(subject)], subject)
            errors = [] if result.returncode == case['expected_rc'] else ['GATE_RC']
            if case['expected_rc'] == 1 and 'фолбэк вне списка тира' not in result.stderr:
                errors.append('GATE_REASON')
            return errors, {'rc': result.returncode, 'stdout': result.stdout, 'stderr': result.stderr}
    return runtime_case(subject, case, model, mutation)


def suite(subject, names, model=False, mutation=''):
    outcomes = {}
    for name in names:
        errors, observed = evaluate(subject, name, model, mutation)
        outcomes[name] = errors
        print('CELL', name, 'RED' if errors else 'GREEN', ','.join(errors) or '-', json.dumps(observed, ensure_ascii=False), flush=True)
    print('CELLS', len(outcomes), 'FAILURES', sum(bool(value) for value in outcomes.values()), flush=True)
    return outcomes


def stabs(subject):
    controls = suite(subject, list(cases.CASES), model=True)
    if any(controls.values()):
        raise RuntimeError('NOT_IMPLEMENTED: honest control is red')
    alive = 0
    for mutation, (red, neighbour) in cases.STABS.items():
        if mutation == 'config-route':
            with tempfile.TemporaryDirectory(prefix='source266-', dir=ROOT / 'tmp/j') as directory:
                copied = Path(directory)
                for path in (*reference.PROTECTED, 'scripts/roles.ts'):
                    target = copied / path
                    target.parent.mkdir(parents=True, exist_ok=True)
                    shutil.copyfile(subject / path, target)
                roster_path = copied / 'config/agent_models.json'
                roster = json.loads(roster_path.read_text())
                roster['tiers']['advisor']['autoFallback'] = False
                roster_path.write_text(json.dumps(roster))
                results = suite(copied, [red, neighbour], model=True)
        else:
            results = suite(subject, [red, neighbour], model=True, mutation=mutation)
        control = not controls[red] and not controls[neighbour]
        named = bool(results[red])
        honest = not results[neighbour]
        alive += not (control and named and honest)
        print('STAB', mutation, 'CONTROL', control, 'NAMED_RED', named, 'HONEST_NEIGHBOR', honest, flush=True)
    print('STABS', len(cases.STABS), 'ZHIVYH', alive)
    return int(bool(alive))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--repo', type=Path, default=ROOT)
    group = parser.add_mutually_exclusive_group()
    for flag in ('model', 'stabs', 'catalog', 'sintaksis'):
        group.add_argument('--' + flag, action='store_true')
    parser.add_argument('--case', choices=cases.CASES)
    args = parser.parse_args()
    (ROOT / 'tmp/j').mkdir(parents=True, exist_ok=True)
    if args.catalog:
        assert cases.CASES and cases.STABS
        for mutation, pair in cases.STABS.items():
            assert len(pair) == 2 and pair[0] != pair[1] and all(name in cases.CASES for name in pair), mutation
        print('CELLS', len(cases.CASES), 'STABS', len(cases.STABS))
        return 0
    if args.sintaksis:
        for path in HERE.glob('*.py'):
            ast.parse(path.read_text(), filename=str(path))
        for path in HERE.glob('*.sh'):
            result = run_command(['bash', str(ROOT / 'scripts/validate_std.sh'), 'bash', str(path)], ROOT)
            if result.returncode:
                print(result.stdout, result.stderr)
                return result.returncode
        with tempfile.TemporaryDirectory(prefix='syntax266-', dir=ROOT / 'tmp/j') as directory:
            for mutation in ('', *[m for m in cases.STABS if m != 'config-route']):
                path = Path(directory) / 'fallback-route.ts'
                path.write_text(reference.extension(mutation))
                result = run_command(['node', '--check', str(path)], ROOT)
                if result.returncode:
                    print(result.stdout, result.stderr)
                    return result.returncode
        print('SYNTAX')
        return 0
    if shutil.which('omp') is None:
        raise RuntimeError('NOT_IMPLEMENTED: real omp unavailable; runtime NOT_RUN')
    subject = args.repo.resolve()
    if args.stabs:
        return stabs(subject)
    outcomes = suite(subject, [args.case] if args.case else list(cases.CASES), model=args.model)
    return int(any(outcomes.values()))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError, STAND.OmpFormatChanged) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
