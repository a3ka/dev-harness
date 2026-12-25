"""Reference = immutable 027 source + the local selector delta, never production edits."""
OLD = r'contractPath.match(/^contracts\/(0+\d+)-/)'
SELECTOR = r'contractPath.match(/^(?:\.harness\/)?contracts\/([0-9]+)-/)'


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: reference anchor ' + repr(old))
    return text.replace(old, new, 1)


def prepare(files, mutation=''):
    files = dict(files)
    source = replace(files['scripts/doc_contract.ts'], OLD, SELECTOR)
    changes = {
        'station-only': (SELECTOR, r'contractPath.match(/^contracts\/([0-9]+)-/)'),
        'project-only': (SELECTOR, r'contractPath.match(/^\.harness\/contracts\/([0-9]+)-/)'),
        'leading-zero-only': (SELECTOR, r'contractPath.match(/^(?:\.harness\/)?contracts\/(0+\d+)-/)'),
        'unanchored': (SELECTOR, r'contractPath.match(/(?:\.harness\/)?contracts\/([0-9]+)-/)'),
        'normalize-tag-number': ('const nnn = m[1]', 'const nnn = String(parseInt(m[1], 10))'),
        'foreign-root': ('const nnn = m[1]', 'root = process.cwd()\n  const nnn = m[1]'),
        'working-tree-spec': ('const spec = parseSpecFromMarkdown(show.stdout)',
                              "const spec = parseSpecFromMarkdown(readFileSync(join(root, contractPath), 'utf-8'))"),
        'lowest-version': ('if (v > maxV) maxV = v', 'if (maxV === 0 || v < maxV) maxV = v'),
        'root-path-for-project': ('`${commit}:${contractPath}`',
                                  r"`${commit}:${contractPath.replace(/^\.harness\//, '')}`"),
    }
    if mutation in changes:
        source = replace(source, *changes[mutation])
    elif mutation == 'swallow-unavailable':
        files['scripts/check_document.ts'] = replace(files['scripts/check_document.ts'],
            'process.exit(2)\n}', 'process.exit(0)\n}')
    elif mutation:
        raise RuntimeError('NOT_IMPLEMENTED: unknown mutation ' + mutation)
    files['scripts/doc_contract.ts'] = source
    return files
