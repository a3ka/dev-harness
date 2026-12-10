#!/usr/bin/env python3
"""250 reference overlay; never applied to the candidate tree."""
import inspect
from pathlib import Path

BASE = 'e2c879d7be04b0bb5cc00b1826d6c96df8c4884a'
SUBJECT = 'fixtures/workshop_project/zakryt_spawn_235/context.py'
LINKS = {'always-green': ('new-overlap-missing', 'clean'),
         'ignore-new': ('new-overlap-missing', 'clean'),
         'count-only': ('old-rewritten', 'clean'),
         'author-token-only': ('author-with-space', 'author-with-space-declared')}


def zone_rows(text):
    """Existing census split-at-first-colon grammar; retain the literal author."""
    for line in text.splitlines():
        if not line.startswith('ЗОНА '):
            continue
        role, delimiter, body = line[len('ЗОНА '):].partition(':')
        if not delimiter or not role.strip() or '\t' in role:
            raise ValueError('INVALID_ZONE_AUTHOR ' + line)
        for path in body.split():
            yield role, path, line

TAIL = r'''
# Explicit snapshot of ref identities; live additions are checked forward.
def frozen_tags():
    return sorted(t for t in g('tag', '-l', 'frozen/contracts/*/*').splitlines()
                  if re.fullmatch(r'frozen/contracts/[0-9]{3}/[1-9][0-9]*', t))


def verify(snapshot, live, records, rows):
    import jsonschema
    jsonschema.validate(snapshot, {
        'type': 'object', 'minProperties': 1,
        'patternProperties': {r'^frozen/contracts/[0-9]{3}/[1-9][0-9]*$':
                              {'type': 'string', 'pattern': '^[0-9a-f]{40}$'}},
        'additionalProperties': False})
    for tag, oid in snapshot.items():
        if tag not in live or g('rev-parse', tag).strip() != oid:
            raise AssertionError('SNAPSHOT_TAG_CHANGED ' + tag)
    expected_records, expected_rows = census(list(snapshot))
    assert records == expected_records, 'frozen context drift'
    assert rows == expected_rows, 'intersection drift'
    for tag in sorted(set(live) - set(snapshot)):
        number = tag.split('/')[2]
        if number == '235':
            continue  # Later own versions do not amend this historical census.
        paths = [p for p in g('ls-tree', '-r', '--name-only', tag, '--', 'contracts/').splitlines()
                 if re.fullmatch('contracts/' + number + r'-[^/]+\.md', p)]
        assert len(paths) == 1, 'FROZEN_CONTRACT_AMBIGUOUS ' + tag
        text = g('show', tag + '^{commit}:' + paths[0])
        for role, path, _ in zone_rows(text):
            if role in ('critic', 'adversary', 'reviewer', 'arbiter'):
                continue
            if any(overlaps(path, own) for owner, own_paths in ZONES.items()
                   if owner not in ('critic', 'adversary', 'reviewer', 'arbiter')
                   for own in own_paths):
                pattern = r'^ПЕРЕСЕЧЕНИЕ ' + re.escape(role + ': ' + path) + r' — 235 [^\r\n]+$'
                assert re.search(pattern, text, re.M), 'NEW_INTERSECTION_MISSING ' + tag + ' ' + path


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    live = frozen_tags()
    assert live, 'EMPTY_FROZEN_CENSUS'
    snapshot_path = HERE / 'snapshot.json'
    if args.write:
        snapshot = {tag: g('rev-parse', tag).strip() for tag in live}
        records, rows = census(live)
        snapshot_path.write_text(json.dumps(snapshot, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'context.json').write_text(json.dumps(records, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'intersections.txt').write_text('\n'.join(rows) + '\n')
    else:
        snapshot = json.loads(snapshot_path.read_text())
        records = json.loads((HERE / 'context.json').read_text())
        rows = (HERE / 'intersections.txt').read_text().splitlines()
        verify(snapshot, live, records, rows)
    begin, end = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
    text = (ROOT / 'contracts/235-zakryt-spawn.md').read_text()
    frozen = g('show', 'frozen/contracts/235/1^{commit}:contracts/235-zakryt-spawn.md')
    assert text.split(begin, 1)[1].split(end, 1)[0] == frozen.split(begin, 1)[1].split(end, 1)[0], 'frozen contract intersection drift'
    print(f'FROZEN_SOURCES={len(records)} INTERSECTIONS={len(rows)}')
'''


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('MODEL_DELTA_NOT_UNIQUE ' + old[:80])
    return text.replace(old, new)


def model(source, mutant=None):
    source = replace(source, 'def census():', 'def census(tags=None):')
    source = replace(source, "for tag in g('tag', '-l', 'frozen/contracts/*/*').splitlines():",
                     "for tag in (g('tag', '-l', 'frozen/contracts/*/*').splitlines() if tags is None else tags):")
    source = replace(source, 'def census(tags=None):',
                     inspect.getsource(zone_rows) + '\n\ndef census(tags=None):')
    source = replace(source, """            for line in text.splitlines():
                if not line.startswith('ЗОНА '): continue
                for old in line.split(':', 1)[1].split():
                    for role, news in ZONES.items():
                        # Verdict directories are shared append-only channels, not foreign files.
                        if role in ('critic', 'adversary', 'reviewer', 'arbiter'): continue
                        for new in news:
                            if overlaps(new, old):
                                intersections.add((role, new, n))
                                matched.append(line)""",
                     """            for _, old, line in zone_rows(text):
                for role, news in ZONES.items():
                    # Verdict directories are shared append-only channels, not foreign files.
                    if role in ('critic', 'adversary', 'reviewer', 'arbiter'): continue
                    for new in news:
                        if overlaps(new, old):
                            intersections.add((role, new, n))
                            matched.append(line)""")
    source = source.split("if __name__ == '__main__':", 1)[0] + TAIL
    if mutant == 'always-green':
        source = replace(source, '        verify(snapshot, live, records, rows)', '        pass')
    elif mutant == 'ignore-new':
        source = replace(source, '    for tag in sorted(set(live) - set(snapshot)):', '    for tag in ():')
    elif mutant == 'count-only':
        source = replace(source, '        verify(snapshot, live, records, rows)',
                         "        assert len(snapshot) == len(live), 'TAG_COUNT_CHANGED'")
    elif mutant == 'author-token-only':
        source = replace(source, '        for role, path, _ in zone_rows(text):',
                         """        for role, path in ((role, path)
                           for role, body in re.findall(r'^ЗОНА ([A-Za-z0-9_-]+): (.+)$', text, re.M)
                           for path in body.split()):""")
    elif mutant is not None:
        raise RuntimeError('UNKNOWN_MUTANT ' + mutant)
    compile(source, str(Path(SUBJECT)), 'exec')
    return source
