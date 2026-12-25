"""275 immutable source and executable case/mutation bindings (Н-39)."""
BASE = 'cdb1b59b824f679b350dd4f005d5db810bfd12a4'
CONTRACT = 'contracts/275-doc-frozen-project-layout.md'
FILES = ('scripts/doc_contract.ts', 'scripts/check_document.ts', 'scripts/check_document.sh')
# id, full relative contract path, construction, CLI rc. The library oracle is
# the literal spec/version and the builder's commit, captured before invocation.
CASES = (
    ('project-185', '.harness/contracts/185-yozh.md', 'honest', 0),
    ('station-185', 'contracts/185-yozh.md', 'honest', 0),
    ('station-275', 'contracts/275-yozh.md', 'honest', 0),
    ('project-999', '.harness/contracts/999-yozh.md', 'honest', 0),
    ('legacy-001', 'contracts/001-yozh.md', 'honest', 0),
    ('legacy-01', 'contracts/01-yozh.md', 'honest', 0),
    ('legacy-027', 'contracts/027-yozh.md', 'honest', 0),
    ('legacy-099', 'contracts/099-yozh.md', 'honest', 0),
    ('project-027', '.harness/contracts/027-yozh.md', 'honest', 0),
    ('no-tag', '.harness/contracts/185-yozh.md', 'no-tag', 2),
    ('no-tag-station', 'contracts/027-yozh.md', 'no-tag', 2),
    ('wrong-number-tag', '.harness/contracts/185-yozh.md', 'wrong-number-tag', 2),
    ('missing-path', '.harness/contracts/185-yozh.md', 'missing-path', 2),
    ('missing-station-path', 'contracts/185-yozh.md', 'missing-path', 2),
    ('false-docs', 'docs/contracts/185-yozh.md', 'invalid', 2),
    ('false-nested', '.harness/other/contracts/185-yozh.md', 'invalid', 2),
    ('false-prefix', '.harnessx/contracts/185-yozh.md', 'invalid', 2),
    ('false-number-alpha', '.harness/contracts/abc-yozh.md', 'invalid', 2),
    ('false-number-tail', '.harness/contracts/185x-yozh.md', 'invalid', 2),
    ('false-number-prefix', '.harness/contracts/x185-yozh.md', 'invalid', 2),
    ('dual-project', '.harness/contracts/185-yozh.md', 'dual', 0),
    ('dual-station', 'contracts/185-yozh.md', 'dual', 0),
    ('working-copy-project', '.harness/contracts/185-yozh.md', 'working-copy', 0),
    ('working-copy-station', 'contracts/027-yozh.md', 'working-copy', 0),
    ('latest-project', '.harness/contracts/185-yozh.md', 'latest', 0),
    ('latest-station', 'contracts/027-yozh.md', 'latest', 0),
    ('foreign-cwd-project', '.harness/contracts/185-yozh.md', 'foreign-cwd', 0),
    ('foreign-cwd-station', 'contracts/027-yozh.md', 'foreign-cwd', 0),
    ('bad-package-project', '.harness/contracts/185-yozh.md', 'bad-package', 1),
    ('bad-package-station', 'contracts/027-yozh.md', 'bad-package', 1),
)
# Each named cell MUST independently distinguish its own mutant. A neighbor is
# evaluated on the same mutant as well as on the honest control.
LINKS = {
    'station-only': (('project-185',), 'station-185'),
    'project-only': (('station-185',), 'project-185'),
    'leading-zero-only': (('project-185', 'station-185'), 'legacy-027'),
    'unanchored': (('false-docs', 'false-nested', 'false-prefix'), 'project-185'),
    'normalize-tag-number': (('legacy-001', 'legacy-01', 'legacy-027', 'legacy-099'), 'station-185'),
    'foreign-root': (('foreign-cwd-project', 'foreign-cwd-station'), 'project-185'),
    'working-tree-spec': (('working-copy-project', 'working-copy-station'), 'project-185'),
    'lowest-version': (('latest-project', 'latest-station'), 'project-185'),
    'root-path-for-project': (('dual-project',), 'dual-station'),
    'swallow-unavailable': (('no-tag', 'no-tag-station'), 'project-185'),
}
# Exact red set measured on BASE; the addressable stage door is never CI/done.
BEFORE_RED = frozenset(name for name, path, _, rc in CASES
                       if rc != 2 and not path.startswith('contracts/0'))
