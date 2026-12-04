#!/usr/bin/env python3
"""Build fixture-only reference and single-defect mutants, never production."""
import ast
from pathlib import Path
import shutil
import subprocess
from reference import ROOT_LINE

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '820199cbeaab2446718a6da36ba9c7ed67f9f231'

# N-39: branch links belong in code. The original implementation's head-only
# lookup is scripts/push_product.sh:169-187; each mutation weakens exactly one
# corresponding proposed decision, not a prose prediction in the contract.
MUTATIONS = {
    'head-only': ('if scope(slug, old) == scope(slug, info):  # @match',
                  "if scope(slug, old) == scope(slug, info) and row['head']['ref'] == branch:  # @match", 'duplicate-branch'),
    'subject-only': ("return (slug.lower(), info['subject'], info['frozen'], info['phase'])  # @key",
                     "return (slug.lower(), info['subject'])  # @key", 'separate-phase'),
    'allow-stale': ("if info['frozen'] != registered or info['version'] != version:  # @current",
                    'if False:  # @current', 'revision-stale'),
    'reuse-other-object': ("if same and old['object'] == sha and key(slug, old) == key(slug, info):  # @reuse",
                          'if same:  # @reuse', 'reuse-object-drift'),
    'no-pin': ("info['object'] != sha):  # @pin", "False) and False:  # @pin", 'identity-object'),
    'implicit-replace': ("if info.get('replaces') != row['number']:  # @duplicate", 'if False:  # @duplicate', 'duplicate-branch'),
    'drop-obligations': ("if not set(old['obligations']).issubset(info['obligations']):  # @obligations", 'if False:  # @obligations', 'replacement-obligations'),
    'no-history': ("gh('pr', 'comment', str(row['number']), '--repo', slug, '--body', note)  # @history", 'pass  # @history', 'replacement'),
    'no-close': ("gh('pr', 'close', str(row['number']), '--repo', slug)  # @close", 'pass  # @close', 'replacement'),
    'clone-lock': ("hashlib.sha256(slug.lower().encode()).hexdigest()", "hashlib.sha256(repo.encode()).hexdigest()", 'concurrent-clones'),
    'no-pagination': ("pages = json.loads(gh('api', '--paginate', '--slurp',", "pages = json.loads(gh('api', '--slurp',", 'duplicate-page-two'),
    'no-schema': ('if not validator.is_valid(obj):  # @schema-validation', 'if False:  # @schema-validation', 'identity-newline'),
    'duplicate-json-keys': ('json.loads(lines[0][len(PREFIX):-len(SUFFIX)], object_pairs_hook=unique)',
                            'json.loads(lines[0][len(PREFIX):-len(SUFFIX)])', 'identity-duplicate-json'),
    'ignore-stale-open': ('if scope(slug, old) == scope(slug, info):  # @match',
                          'if key(slug, old) == key(slug, info):  # @match', 'revision-old-open'),
    'ignore-registry-vmax': ("registered != actual.stdout.strip()):  # @registry-vmax",
                             'False):  # @registry-vmax', 'registry-diverged'),
    'ignore-registry-read': ("raise Refusal('PUBLICATION_REGISTRY_UNAVAILABLE', 2)  # @registry-read",
                             'return  # @registry-read', 'registry-unreadable'),
    'first-version': ('version = str(max(versions))  # @vmax',
                       'version = str(min(versions))  # @vmax', 'revision-numeric-maximum'),
    'lexical-version': ('version = str(max(versions))  # @vmax',
                         'version = max(map(str, versions))  # @vmax', 'revision-numeric-maximum'),
    'fixed-registry': ("resolved['workflowPaths']['registry']['value']",
                       "'.harness/registry'", 'registry-profile-path'),
    'reuse-stale-branch': ("if same and old['object'] == sha and key(slug, old) == key(slug, info):  # @reuse",
                           "if same and old['object'] == sha:  # @reuse", 'revision-old-open-same-branch'),
    'identity-before-preflight': (
        'p = preflight(transport, argv)  # @preflight',
        "identity(Path(argv[argv.index('--body-file') + 1]).read_text() if '--body-file' in argv else '', load_identity_validator())\n"
        '        p = preflight(transport, argv)  # @preflight',
        'priority-g2-no-identity'),
    'module-schema-load': (
        "HERE = Path(__file__).resolve().parent",
        "HERE = Path(__file__).resolve().parent\nSCHEMA = json.loads((HERE / 'publication.schema.json').read_text())",
        'schema-missing-g2'),
    'module-validator-import': (
        "HERE = Path(__file__).resolve().parent",
        "import jsonschema\nHERE = Path(__file__).resolve().parent",
        'jsonschema-missing-g2'),
    'dependency-traceback': (
        'except (ImportError, OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):  # @dependency-failure',
        'except (KeyError, TypeError, subprocess.TimeoutExpired):  # @dependency-failure', 'schema-missing-after'),
}

DEPENDENCY_MUTATIONS = ('module-schema-load', 'module-validator-import', 'dependency-traceback')
GREEN_NEIGHBORS = {
    'identity-before-preflight': ('priority-identity-after-g6',),
    **{name: ('transport-g1', 'transport-g2', 'transport-g6', 'first',
              'priority-identity-after-g6', 'canonical-json-equivalent')
       for name in DEPENDENCY_MUTATIONS},
}
MUTATION_WITNESSES = {
    'module-schema-load': ('schema-unreadable-g2', 'schema-invalid-json-g2'),
    'dependency-traceback': ('schema-unreadable-after', 'schema-invalid-json-after',
                             'jsonschema-missing-after', 'jsonschema-import-error-after'),
}


def replace_once(source, old, new):
    if source.count(old) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: ANCHOR_COUNT ' + old)
    return source.replace(old, new, 1)


def build(directory, mutation=None):
    directory.mkdir(parents=True, exist_ok=True)
    source = (HERE / 'reference.py').read_text()
    if mutation:
        old, new, _ = MUTATIONS[mutation]
        source = replace_once(source, old, new)
    ast.parse(source)
    (directory / 'reference.py').write_text(source)
    shutil.copyfile(HERE / 'publication.schema.json', directory / 'publication.schema.json')
    # Transport is the named historical commit, not future HEAD or origin refs.
    p = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':scripts/push_product.sh'],
                       capture_output=True, check=True, text=True)
    transport = replace_once(p.stdout, ROOT_LINE, 'ROOT=' + repr(str(ROOT)))
    scripts = directory / 'scripts'
    scripts.mkdir()
    (scripts / 'push_product.sh').write_text(transport)
    (scripts / 'profile_resolver.sh').symlink_to(ROOT / 'scripts/profile_resolver.sh')
    entry = directory / 'model'
    entry.write_text('#!/usr/bin/env python3\nimport sys\nfrom pathlib import Path\nfrom reference import main\nsys.exit(main(Path(__file__).parent / "scripts/push_product.sh", sys.argv[1:]))\n')
    entry.chmod(0o755)
    return entry


def subject_copy(door, directory):
    """Private dependency surface; never alter the oracle or shared candidate."""
    if door.suffix != '.sh':
        shutil.copytree(door.parent, directory, symlinks=True)
    else:
        directory.mkdir(parents=True)
        source = replace_once(door.read_text(), ROOT_LINE, 'ROOT=' + repr(str(door.resolve().parents[1])))
        (directory / door.name).write_text(source)
        (directory / 'profile_resolver.sh').symlink_to(door.parent / 'profile_resolver.sh')
        shutil.copyfile(HERE / 'publication.schema.json', directory / 'publication.schema.json')
    return directory / door.name, directory / 'publication.schema.json'
