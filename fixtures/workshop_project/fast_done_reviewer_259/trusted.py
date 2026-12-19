"""Finite fixture-only pins, loaded before the candidate; not a Python purity oracle.

Production uses scripts/qualified_runners_259/ from the fixed installation commit.
The production adapter registers this separate synthetic set in a disposable
installation, never through an argument or file in the candidate repository.
"""
from contextlib import contextmanager
import json
from pathlib import Path
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
REMOTE = 'https://github.com/fixture/fast258.git'
RUNNER = 'tests/tools/run_backend_ci.py'
DECLARATION = "LANES = {'postgres': [('runtime', 'scenario', ['node', '--test', '--test-concurrency=1', 'test/integration.cjs'])], 'backend': []}\n"
READONLY = ("def selected(lane, **options):\n    return LANES.get(lane)\n"
            "keys = list(LANES.keys())\nselected('postgres', LANES=None)\n")
BASE = (HERE / 'pins/synthetic.py').read_bytes()
REAL = (HERE / 'pins/complior-back-184a9a.py').read_bytes()
# This enumeration belongs to the checker, not to the candidate or its catalog.
SOURCES = {
    'base': BASE,
    'readonly': BASE + READONLY.encode(),
    'kind': BASE.replace(b"'runtime'", b"'not-a-kind'", 1),
    'title': BASE.replace(b"'scenario'", b"''", 1),
    'nonliteral': BASE.replace(b"['node', '--test', '--test-concurrency=1', 'test/integration.cjs']", b'argv()', 1),
    'wrong-lane': BASE.replace(b"'postgres'", b"'temporary'", 1).replace(b"'backend'", b"'postgres'", 1),
    'similar': BASE.replace(b'test/integration.cjs', b'test/integration.cjs.other'),
    'flag': BASE.replace(b"['node',", b"['node', '--import=untrusted',", 1),
    'dependency': b'import lane_helper\n' + BASE,
    'real': REAL,
}
DEPENDENCY = b'# fixed fixture dependency\n'


def entries():
    return tuple((name, raw, {'lane_helper.py': DEPENDENCY} if name == 'dependency' else {})
                 for name, raw in SOURCES.items())


def qualified(raw, profile, repo, head, git, refusal, mutation, variant='normal'):
    # The fixture process was given this trusted variant by its caller, not by H.
    if variant == 'unreadable':
        try:
            (HERE / 'pins/unreadable-source.py').read_bytes()
        except OSError:
            if mutation == 'v2-trust-unreadable-as-denial':
                raise refusal(1, 'FAST_TRACK_TEST_CI')
            raise refusal(2, 'NOT_DETERMINED: runner')
        raise RuntimeError('FIXTURE_DRIFT: unreadable source became readable')
    pins = entries()
    if mutation == 'v2-trust-candidate' and b'QUALIFIED_RUNNER = True' in raw:
        return True
    if profile['git']['canonicalRemote'] != REMOTE:
        return False
    for name, expected, dependencies in pins:
        if raw != expected:
            continue
        for path, content in dependencies.items():
            entry = git(repo, 'ls-tree', '-z', head, '--', path)
            if mutation != 'v2-trust-ignore-dependency' and (
                    not entry.startswith((b'100644 blob ', b'100755 blob '))
                    or git(repo, 'show', head + ':' + path) != content):
                return False
        return True
    return mutation in ('v2-lane-ignore-writes', 'v2-lane-ignore-mutations',
                        'v2-trust-ignore-bytes')


@contextmanager
def installation(repo, variant='normal'):
    """Real production code, a fixture-only trust snapshot, a separate .git."""
    from adapter import temporary_directory
    with temporary_directory('qualified259-') as target:
        for part in ('scripts', 'config', 'ops', 'registry'):
            shutil.copytree(repo / part, target / part)
        trust = target / 'scripts/qualified_runners_259'
        trust.mkdir(exist_ok=True)
        records = []
        for name, raw, dependencies in entries():
            source = name + '.py'
            if variant != 'unreadable':
                (trust / source).write_bytes(raw)
            dependency_records = []
            for path, content in dependencies.items():
                stored = name + '-dependency.py'
                (trust / stored).write_bytes(content)
                dependency_records.append({'path': path, 'source': stored})
            records.append({'canonicalRemote': REMOTE, 'profile': 'harness.project.json',
                            'path': RUNNER, 'source': source, 'dependencies': dependency_records,
                            'provenance': '259 fixture-only pin ' + name})
        (trust / 'manifest.json').write_text(json.dumps({'version': 1, 'runners': records}))
        for args in (('init', '-q'), ('add', '-A'),
                     ('-c', 'user.name=architect', '-c', 'user.email=architect@dev-harness.local',
                      'commit', '-qm', 'fixture trust installation before candidate')):
            subprocess.run(['git', '-C', str(target), *args], capture_output=True, check=True)
        yield target
