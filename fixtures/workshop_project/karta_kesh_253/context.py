#!/usr/bin/env python3
"""253: pinned frozen overlap census and real-blob corpus; capture only at authoring."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
sys.dont_write_bytecode = True
from build import BASE, FILES, HERE, ROOT, LINKS
from probe import CELLS

CONTRACT = ROOT / 'contracts/253-karta-kesh-kljuch.md'
START, END = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'
EXPLICIT = 'ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_klass_nahodki.py — 251 только ключ/сохранение результата 253 после ленда 251; полный stderr/warnings и live check 251 сохраняются'


def git(*args):
    return subprocess.check_output(['git', '-C', str(ROOT), *args]).decode()


def sha(body):
    return hashlib.sha256(body.encode()).hexdigest()


def zones(text):
    return {(role, path) for role, body in re.findall(r'^ЗОНА ([A-Za-z0-9_-]+): (.*)$', text, re.M)
            for path in body.split() if not path.startswith('verdicts/')}


def overlaps(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return a == b or a.startswith(b + '/') or b.startswith(a + '/')


def rows(source, text):
    result = set()
    for record in source['sources']:
        body = git('show', record['commit'] + ':' + record['path'])
        if sha(body) != record['sha256']:
            raise RuntimeError('FROZEN_SOURCE_CHANGED')
        for role, path in zones(text):
            if any(overlaps(path, other) for _, other in zones(body)):
                result.add(f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {record["number"]} только кеш-ключ 253; прочие обязательства и чужие строки сохраняются')
    return result


def corpus():
    candidates = []
    for row in git('ls-tree', '-r', BASE, '--', 'verdicts/critic/').splitlines():
        meta, name = row.split('\t', 1)
        blob = meta.split()[-1]
        if not name.endswith('.md'):
            continue
        try:
            body = git('cat-file', '-p', blob)
        except UnicodeDecodeError:
            continue
        lines = [line for line in body.splitlines() if re.fullmatch(r'К-\d{2}: (?:чисто|блок|н/п) — .+', line)]
        if len(lines) == 17 and '## Карта классов' in body and 'без изменений' not in body:
            candidates.append(dict(path=name, blob=blob, sha256=sha(body)))
    unique = {item['blob']: item for item in candidates}
    candidates = sorted(unique.values(), key=lambda item: item['path'])
    if len(candidates) < 12:
        raise RuntimeError('CORPUS_TOO_SMALL ' + str(len(candidates)))
    return [candidates[i * (len(candidates) - 1) // 11] for i in range(12)]


def main():
    parser = argparse.ArgumentParser(); parser.add_argument('--capture', action='store_true')
    args = parser.parse_args()
    text = CONTRACT.read_text()
    if args.capture:
        latest = {}
        for tag in git('tag', '-l', 'frozen/contracts/*').splitlines():
            match = re.fullmatch(r'frozen/contracts/(\d{3})/(\d+)', tag)
            if match:
                number, version = match.groups()
                if int(version) > latest.get(number, (0, ''))[0]:
                    latest[number] = int(version), tag
        records = []
        for number, (_, tag) in sorted(latest.items()):
            if number == '253':
                continue
            commit = git('rev-parse', tag + '^{commit}').strip()
            names = [name for name in git('ls-tree', '-r', '--name-only', commit, 'contracts').splitlines()
                     if re.fullmatch('contracts/' + number + r'-[^/]+\.md', name)]
            if len(names) != 1:
                raise RuntimeError('AMBIGUOUS_FROZEN ' + tag)
            name = names[0]; body = git('show', commit + ':' + name)
            if any(overlaps(a, b) for _, a in zones(text) for _, b in zones(body)):
                records.append(dict(number=number, ref=tag, commit=commit, path=name,
                                    blob=git('rev-parse', commit + ':' + name).strip(), sha256=sha(body)))
        context = dict(frozen_sample=len(latest), sources=records)
        (HERE / 'context.json').write_text(json.dumps(context, ensure_ascii=False, indent=2) + '\n')
        before, after = text.split(START)[0], text.split(END)[1]
        CONTRACT.write_text(before + START + '\n' + '\n'.join(sorted(rows(context, text))) + '\n' + END + after)
        inputs = {name: dict(blob=git('rev-parse', BASE + ':' + name).strip(),
                            sha256=sha(git('show', BASE + ':' + name))) for name in FILES}
        consumers = {str(path.relative_to(ROOT)): path.read_text()
                     for path in sorted((ROOT / 'scripts/consumers.d').glob('*.tsv'))}
        manifest = dict(base=BASE, sources=inputs, cells=list(CELLS), links=LINKS,
                        corpus=corpus(), consumers=consumers,
                        concurrent251=dict(commit='0bd18e6a4d859d34978617561cb3777d8daf01d4', frozen=False))
        (HERE / 'source.json').write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
        (HERE / 'stabs.tsv').write_text(''.join('\t'.join((name, *values)) + '\n' for name, values in LINKS.items()))
    context = json.loads((HERE / 'context.json').read_text())
    manifest = json.loads((HERE / 'source.json').read_text())
    if manifest['cells'] != list(CELLS) or manifest['links'] != {k: list(v) for k, v in LINKS.items()}:
        raise RuntimeError('CATALOG_DRIFT')
    if len({item['blob'] for item in manifest['corpus']}) != 12:
        raise RuntimeError('EMPTY_OR_DUPLICATED_CORPUS')
    for name, record in manifest['sources'].items():
        if record['sha256'] != sha(git('show', BASE + ':' + name)):
            raise RuntimeError('SOURCE_DRIFT ' + name)
    expected = rows(context, CONTRACT.read_text()) | {EXPLICIT}
    declared = {line for line in CONTRACT.read_text().splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ ')}
    missing, extra = expected - declared, declared - expected
    print('FROZEN', context['frozen_sample'], 'SOURCES', len(context['sources']),
          'INTERSECTIONS', len(expected), 'CELLS', len(CELLS), 'STABS', len(LINKS),
          'CORPUS', len(manifest['corpus']), 'MISSING', len(missing), 'EXTRA', len(extra))
    if not expected or not context['sources']:
        raise RuntimeError('EMPTY_CENSUS')
    for row in sorted(missing | extra):
        print(row)
    return int(bool(missing or extra))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr); sys.exit(2)
