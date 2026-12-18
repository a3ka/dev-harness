#!/usr/bin/env python3
"""Capture frozen context once; thereafter verify immutable Git objects only."""
import argparse
import ast
import fnmatch
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
from pinned import ROOT, BASE

HERE = Path(__file__).resolve().parent
CONTRACT = ROOT / 'contracts/260-dver-arhitektury-l2-vneshnij-objekt.md'
BEGIN, END = '<!-- BEGIN FROZEN CENSUS -->', '<!-- END FROZEN CENSUS -->'


def git(*args):
    p = subprocess.run(['git', '-C', str(ROOT), *args], capture_output=True, check=True)
    return p.stdout.decode('utf-8')


def zones(text):
    result = set()
    for line in text.splitlines():
        if line.startswith('ЗОНА '):
            author, _, paths = line[5:].partition(':')
            result.update((author, p) for p in paths.split() if not p.startswith('verdicts/'))
    return result


def overlap(a, b):
    a, b = a.rstrip('/'), b.rstrip('/')
    return a == b or a.startswith(b + '/') or b.startswith(a + '/') or fnmatch.fnmatchcase(a, b) or fnmatch.fnmatchcase(b, a)


def records():
    latest = {}
    for tag in git('tag', '-l', 'frozen/contracts/*').splitlines():
        m = re.fullmatch(r'frozen/contracts/(\d{3})/([1-9][0-9]*)', tag)
        if m and m[1] != '260' and int(m[2]) > latest.get(m[1], (0, ''))[0]: latest[m[1]] = int(m[2]), tag
    if not latest: raise RuntimeError('EMPTY_FROZEN_SAMPLE')
    result = []
    current = zones(CONTRACT.read_text())
    for number, (_, ref) in sorted(latest.items()):
        commit = git('rev-parse', ref + '^{commit}').strip()
        paths = [p for p in git('ls-tree', '-r', '--name-only', commit, 'contracts').splitlines()
                 if re.fullmatch('contracts/' + number + r'-[^/]+\.md', p)]
        if len(paths) != 1: raise RuntimeError('FROZEN_CONTRACT_AMBIGUOUS ' + ref)
        body = git('show', commit + ':' + paths[0])
        if any(overlap(a, b) for _, a in current for _, b in zones(body)):
            result.append({'number': number, 'ref': ref, 'commit': commit, 'path': paths[0],
                           'sha256': hashlib.sha256(body.encode()).hexdigest()})
    return {'base': BASE, 'sample': len(latest), 'sources': result}


def rows(context):
    result = set()
    for item in context['sources']:
        body = git('show', item['commit'] + ':' + item['path'])
        if hashlib.sha256(body.encode()).hexdigest() != item['sha256']: raise RuntimeError('FROZEN_SOURCE_DRIFT')
        for role, path in zones(CONTRACT.read_text()):
            if any(overlap(path, other) for _, other in zones(body)):
                reason = ('только явный L2 и внешняя фаза/исключение; прочие обязательства 252 сохраняются'
                          if item['number'] == '252' else 'только предмет 260; остальные обязательства сохраняются')
                result.add(f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {item["number"]} {reason}')
    return result


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument('--capture', action='store_true')
    a = ap.parse_args()
    if a.capture:
        context = records()
        (HERE / 'context.json').write_text(json.dumps(context, ensure_ascii=False, indent=2) + '\n')
        before, tail = CONTRACT.read_text().split(BEGIN)
        _, after = tail.split(END)
        CONTRACT.write_text(before + BEGIN + '\n' + '\n'.join(sorted(rows(context))) + '\n' + END + after)
    context = json.loads((HERE / 'context.json').read_text())
    expected = rows(context)
    actual = {line for line in CONTRACT.read_text().splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ ')}
    missing, extra = expected - actual, actual - expected
    print('FROZEN', context['sample'], 'SOURCES', len(context['sources']), 'INTERSECTIONS', len(expected),
          'MISSING', len(missing), 'EXTRA', len(extra))
    def literal_count(filename, name):
        tree = ast.parse((HERE / filename).read_text())
        values = [node.value for node in tree.body if isinstance(node, ast.Assign)
                  and any(isinstance(target, ast.Name) and target.id == name for target in node.targets)]
        if len(values) != 1 or not isinstance(values[0], ast.Dict):
            raise RuntimeError('COUNT_SOURCE_AMBIGUOUS')
        keys = [ast.literal_eval(key) for key in values[0].keys]
        if not keys or len(keys) != len(set(keys)):
            raise RuntimeError('EMPTY_OR_DUPLICATE_CATALOG')
        return len(keys)
    print('AST_CELLS', literal_count('probe.py', 'CELLS') + literal_count('judge_probe.py', 'CELLS'),
          'AST_STABS', literal_count('build.py', 'LINKS'))
    if not expected or not context['sources']: raise RuntimeError('EMPTY_CENSUS')
    for line in sorted(missing | extra): print(line)
    return int(bool(missing or extra))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
