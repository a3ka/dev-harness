"""Migrate v3 production projection without rewriting its historical oracle/data."""
from contextlib import contextmanager
import importlib.util
import json
from pathlib import Path
import sys

import yaml

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('battery273_regression', HERE / 'verify.py')
battery = importlib.util.module_from_spec(spec)
spec.loader.exec_module(battery)
v3 = battery.v3


def real_pin(target):
    p = target / 'scripts/qualified_runners_259/contexts/manifest.json'
    manifest = json.loads(p.read_bytes())
    manifest['contexts'][0]['runner']['source'] = 'complior-back-184a9a.py'
    p.write_text(json.dumps(manifest))
    # The historical product's direct qualified_reference also needs its old
    # product registration, alongside the synthetic fixture registrations.
    p = target / 'scripts/qualified_runners_259/manifest.json'
    manifest = json.loads(p.read_bytes())
    record = {'canonicalRemote': 'https://github.com/a3ka/Complior-back.git',
              'profile': 'harness.project.json', 'path': battery.RUNNER,
              'source': 'complior-back-184a9a.py', 'dependencies': [],
              'provenance': 'unchanged historical 259 product pin'}
    if not any(row['canonicalRemote'] == record['canonicalRemote'] for row in manifest['runners']):
        manifest['runners'].append(record)
    p.write_text(json.dumps(manifest))
    battery.world.prior.git(target, 'add', '-A')
    battery.world.prior.git(target, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                            'commit', '-qm', 'historical real pin before candidate')


def historical_legacy(target):
    """Use unchanged saved 271 and real public CLI; refusal must be read-only."""
    spec = importlib.util.spec_from_file_location('history273', battery.FAMILY / 'ci_context_v3/historical.py')
    history = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(history)
    # Reuse the existing world/API builder and intercept its subprocess boundary
    # only to take an additional in-memory refusal oracle before the real CLI.
    original = history.waited_run
    observed = []

    def observe(command, **kwargs):
        is_done = any(str(arg).endswith(('scripts/done_contract.sh', 'scripts/lib_fast_track.py'))
                      for arg in command)
        if not is_done:
            return original(command, **kwargs)
        root = Path(kwargs['cwd'])
        before = history.snapshot(root)
        refs = history.git(root, 'show-ref')
        index = (root / '.git/index').read_bytes()
        result = original(command, **kwargs)
        output = (result.stdout + result.stderr).decode(errors='replace')
        observed.append(result.returncode == 1 and output in (
            'FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n',
            'done: FAST_TRACK_TEST_CI CONTEXT_NOT_QUALIFIED\n')
            and before == history.snapshot(root) and refs == history.git(root, 'show-ref')
            and index == (root / '.git/index').read_bytes())
        return result

    history.waited_run = observe
    records = json.loads((battery.FAMILY / 'ci_context_v3/context.json').read_bytes())
    rows = [history.cell(target, door, records['271'], '271') for door in battery.catalog.DOORS]
    okay = len(observed) == len(battery.catalog.DOORS) and all(observed)
    print('LEGACY_271_REFUSED', okay, json.dumps(rows), flush=True)
    return okay


def run(repo, reference=False):
    failures = []
    oracle = battery.canon.expected(lambda path: battery.historical(repo, path))
    with battery.installation(repo, reference) as (target, manifest_raw):
        complete = battery.canon.evaluate(target, 'static', 'canon-complete', oracle, manifest_raw)
        bindings = battery.canon.evaluate(target, 'static', 'canon-manifest', oracle, manifest_raw)
        if complete['failures'] or bindings['failures']:
            print('REGRESSION_CANON_REFUSED', json.dumps([complete, bindings]), flush=True)
            return 1
        real_pin(target)
        old_canon, old_raw, old_execute = v3.CANON, v3.RAW, v3.prefix_inputs.execute
        # Candidate builders use the independent pinned v4 document, never the
        # offered production document as its own expected canonical value.
        v3.CANON = oracle[0]
        v3.RAW = yaml.safe_dump(v3.CANON, sort_keys=False).encode()

        def no_install_code(w, case):
            if not case.startswith('lifecycle-'):
                return None
            root = w['root']
            before = (root / battery.RUNNER).read_bytes()
            result = battery.waited_run(['bash', '-e', '-c', battery.root_command(v3.CANON)],
                                        cwd=root, env=w['env'])
            if result.returncode or before != (root / battery.RUNNER).read_bytes():
                raise RuntimeError('NOT_IMPLEMENTED: v4 migrated npm fixture')
            return {'npm_rc': 0, 'runner_unchanged': True}

        v3.prefix_inputs.execute = no_install_code
        try:
            for door in battery.catalog.DOORS:
                for case in v3.CASES:
                    okay, row = v3.evaluate(target, door, case)
                    print('GREEN' if okay else 'RED', json.dumps(row), flush=True)
                    if not okay:
                        failures.append(row['cell'])
            if not historical_legacy(target):
                failures.append('historical-271-v4-refusal')
        finally:
            v3.CANON, v3.RAW, v3.prefix_inputs.execute = old_canon, old_raw, old_execute
    # Old acceptance still works in its explicitly pinned historical installation.
    with battery.installation(repo, True) as (target, manifest_raw):
        (target / battery.catalog.CANON_PATH).write_bytes(battery.historical(repo, battery.catalog.CANON_PATH))
        real_pin(target)
        if v3.historical(target):
            failures.append('historical-271-v3-reference')
    print('REGRESSION_V3_CELLS', len(v3.CASES) * len(battery.catalog.DOORS),
          'FAILURES', len(failures), json.dumps(failures), flush=True)
    return int(bool(failures))
