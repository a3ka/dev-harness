"""Apply the supplied hotfix only in disposable installations; stabs are semantic deltas."""
from pathlib import Path

HERE = Path(__file__).resolve().parent


def replace(source, old, new):
    if source.count(old) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: reference anchor ' + repr(old))
    return source.replace(old, new, 1)


def prepare(source, mutation=''):
    hunks = (HERE / 'hotfix.diff').read_text().split('@@ ')
    additions = []
    for hunk in hunks[1:]:
        additions.append('\n'.join(line[1:] for line in hunk.splitlines()
                                   if line.startswith('+') and not line.startswith('+++')) + '\n')
    if len(additions) != 2 or 'def object_transfer(' in source:
        raise RuntimeError('NOT_IMPLEMENTED: hotfix snapshot')
    source = replace(source, 'def source_name(name):', additions[0] + 'def source_name(name):')
    source = replace(source, '    sync_tail(repo, base, obj, head, directory)\n', additions[1])
    changes = {
        'no-transfer': (additions[1], '    sync_tail(repo, base, obj, head, directory)\n'),
        'ignore-blob': ('cells[0] == blob', 'True'),
        'ignore-object': ('cells[1] == obj', 'True'),
        'ignore-head': ('cells[2] == target', 'True'),
        'loose-decision': ("re.fullmatch(r'R-[0-9]{4,}', cells[3])", 'True'),
        'four-only': ('len(cells) >= 4', 'len(cells) == 4'),
        'missing-authorizes': ('    except (Refusal, UnicodeDecodeError):\n        return None',
                               "    except (Refusal, UnicodeDecodeError):\n        return 'R-1397'"),
        'short-row-authorizes': ("        cells = line.split('\\t')",
                                 "        cells = line.split('\\t')\n        if len(cells) == 3:\n            cells.append('R-1397')"),
        'first-row-only': ('for line in rows.splitlines():', 'for line in rows.splitlines()[:1]:'),
        'reject-duplicates': ('    for line in rows.splitlines():',
                              '    if len(rows.splitlines()) != len(set(rows.splitlines())):\n        return None\n    for line in rows.splitlines():'),
        'project-source': ("installation_blob('config/done_object_transfer.tsv')",
                           "(Path(repo) / 'config/done_object_transfer.tsv').read_bytes()"),
        'worktree-source': ("installation_blob('config/done_object_transfer.tsv')",
                            "(Path(installation()[0]) / 'config/done_object_transfer.tsv').read_bytes()"),
        'index-source': ("installation_blob('config/done_object_transfer.tsv')",
                         "git_out(installation()[0], 'show', ':config/done_object_transfer.tsv')"),
        'notice-missing': ("        sys.stderr.write('done: OBJECT reviewer %s перенесён %s → %s решением владельца %s\\n'\n                         % (path, obj, head, decision))\n", ''),
        'early-return': ('    commit = git_out(repo, \'log\', \'-1\', \'--format=%H\', head, \'--\', path)',
                         '    if object_transfer(repo, head, path, obj):\n        return\n    commit = git_out(repo, \'log\', \'-1\', \'--format=%H\', head, \'--\', path)'),
    }
    if mutation in changes:
        source = replace(source, *changes[mutation])
        if mutation == 'loose-decision':
            source = replace(source, '            return cells[3]', "            return cells[3] or 'R-1397'")
    elif mutation == 'all-refusals':
        # Incorrect broad exception around the whole fast gate instead of tail only.
        wrapper = '''
_original_fast_done_274 = fast_done
def fast_done(repo, card_rel, reason):
    try:
        return _original_fast_done_274(repo, card_rel, reason)
    except Refusal:
        head = git_out(repo, 'rev-parse', 'HEAD').decode().strip()
        profile = json.loads(git_out(repo, 'show', head + ':harness.project.json'))
        directory = verdicts_directory(profile)
        entries = git_out(repo, 'ls-tree', '-r', '--name-only', head).decode().splitlines()
        for path in entries:
            if not path.startswith(directory + '/review/contracts-') or not path.endswith('.md'):
                continue
            text = git_out(repo, 'show', head + ':' + path).decode()
            objects = re.findall(r'^OBJECT=([0-9a-f]{40})$', text, re.M)
            if len(objects) == 1 and object_transfer(repo, head, path, objects[0]):
                decision = object_transfer(repo, head, path, objects[0])
                number = re.search(r'contracts-([0-9]{3})-', path)[1]
                git_out(repo, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local',
                        'tag', '-a', 'done/contracts/' + number + '/1', '-m', reason, head)
                sys.stderr.write('done: OBJECT reviewer %s перенесён %s → %s решением владельца %s\\n'
                                 % (path, objects[0], head, decision))
                return 'v1'
        raise

'''
        source = replace(source, "if __name__ == '__main__':", wrapper + "if __name__ == '__main__':")
    elif mutation:
        raise RuntimeError('NOT_IMPLEMENTED: unknown mutation ' + mutation)
    compile(source, '<fixture-reference274>', 'exec')
    return source
