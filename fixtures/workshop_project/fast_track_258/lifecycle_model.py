#!/usr/bin/env python3
"""Fixture-only reference for the three launch doors; real Git, no installed shim."""
import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import sys
import model as ref

CARD = '.harness/contracts/761-launch.md'
NUMBER = '761'


def manifest(repo):
    common = Path(ref.git(repo, 'rev-parse', '--git-common-dir').decode().strip())
    if not common.is_absolute(): common = Path(repo) / common
    legacy = common.resolve().parent / '.omp/context/761.tsv'
    if legacy.is_file(): return legacy
    key = hashlib.sha256(str(common.resolve()).encode()).hexdigest()[:16]
    return Path(os.environ['HARNESS_AGENT_STATE_HOME']) / 'dev-harness-project-state' / key / 'context' / (NUMBER + '.tsv')


def admitted(repo, head, base):
    try:
        text = ref.git(repo, 'show', head + ':' + CARD).decode()
        declared = ref.card_class(text)
        if ref.MUTATION == 'make-any-card': declared = True
        if ref.MUTATION in ('make-prose', 'make-fence', 'make-quote') and 'КЛАСС РИСКА: быстрый' in text: declared = True
        if ref.MUTATION in ('legacy-unfrozen', 'legacy-spawn', 'legacy-lock'): declared = True
        if not declared: raise ValueError('class')
        if not 15 <= len(text.splitlines()) <= 30: raise ValueError('length')
        preamble = text.split('\n## ', 1)[0].splitlines()
        for field in ('ЦЕЛЬ', 'КОД', 'ТЕСТ', 'SCOPE'):
            vals = [x[len(field)+2:] for x in preamble if x.startswith(field + ': ')]
            if len(vals) != 1 or not vals[0].strip(): raise ValueError('field')
            if field == 'ТЕСТ' and not vals[0].startswith(('integration ', 'e2e ')): raise ValueError('test')
        if 'ЦЕЛЬ: права/роли БД и RLS' in preamble: raise ValueError('mandatory risk')
        if ref.MUTATION != 'make-ignore-scope': ref.scope(repo, base, head)
        return ref.git(repo, 'rev-parse', head + ':' + CARD).decode().strip()
    except (ref.Refusal, ValueError, UnicodeDecodeError):
        raise ref.Refusal(1, 'контракт не заморожен: ' + NUMBER)


def make(repo):
    head = ref.resolve(repo, 'HEAD', 'head')
    base = ref.resolve(repo, 'origin/main', 'base')
    branch = ref.git(repo, 'symbolic-ref', '--short', 'HEAD').decode().strip()
    if not re.fullmatch(r'main|wip/761/(architect|critic|arbiter|implementer|implementer-glm|reviewer|adversary|orchestrator)', branch):
        raise ref.Refusal(1, 'контракт не заморожен: ' + NUMBER)
    sha = admitted(repo, head, base)
    if ref.git(repo, 'hash-object', '--', CARD).decode().strip() != sha:
        raise ref.Refusal(1, 'контракт не заморожен: ' + NUMBER)
    mf = manifest(repo)
    mf.parent.mkdir(parents=True, exist_ok=True)
    mf.write_text('=== MANIFEST ===\ncard\t' + CARD + '\tmandatory\tfast-track:' + sha + ':' + base + ':' + head + ':' + branch + '\n')
    print(mf.read_text(), end='')


def spawn(repo):
    mf = manifest(repo)
    head = ref.resolve(repo, 'HEAD', 'head')
    if not mf.is_file() or not mf.stat().st_size:
        if ref.MUTATION != 'spawn-no-manifest':
            raise ref.Refusal(1, 'нет манифеста make_task: ' + NUMBER)
    else:
        rows = [r.split('\t') for r in mf.read_text().splitlines() if r.startswith('card\t')]
        if len(rows) != 1 or len(rows[0]) != 4:
            raise ref.Refusal(1, 'контракт не заморожен: ' + NUMBER)
        _, path, _, provenance = rows[0]
        _, sha, base, head, source_branch = provenance.split(':')
        current = ref.resolve(repo, 'refs/heads/' + source_branch, 'head')
        if path != CARD or current != head or admitted(repo, current, base) != sha:
            raise ref.Refusal(1, 'контракт не заморожен: ' + NUMBER)
    branch = 'wip/' + NUMBER + '/implementer'
    wt = Path(os.environ['HARNESS_AGENT_STATE_HOME']) / 'pin'
    ref.git(repo, 'worktree', 'add', '-q', '-b', branch, wt, head)
    print('WORKTREE=' + str(wt))
    print('BRANCH=' + branch)


def lock(repo, state, sessions, operation, event, holder):
    ledger = Path(state) / 'uchet.jsonl'
    rows = [json.loads(x) for x in ledger.read_text().splitlines()] if ledger.exists() else []
    if operation == 'release':
        active = next((r for r in reversed(rows) if r.get('subjectId') == NUMBER and r['t'] == 'START'), None)
        if not active: raise ref.Refusal(1, 'NET_ZAMKA')
        if holder != active['holder']: raise ref.Refusal(1, 'DERZHATEL_RASHODITSJA')
        if '"toolName":"yield"' not in (Path(sessions) / (holder + '.jsonl')).read_text():
            raise ref.Refusal(1, 'ZAMOK_ZHIV')
        row = dict(t='RELEASE', repoId='Complior-mob', subjectId=NUMBER, holder=holder)
        print('OSVOBOZHDEN ' + NUMBER)
    else:
        item = json.loads(Path(event).read_text())['tasks'][0]
        task = dict(x.split('=', 1) for x in item['task'].splitlines() if '=' in x)
        if item['agent'] == 'reviewer':
            head = ref.resolve(repo, 'HEAD', 'head')
            admitted(repo, head, ref.resolve(repo, 'origin/main', 'base'))
        elif not item.get('isolated'):
            raise ref.Refusal(1, 'NE_IZOLIROVAN')
        else:
            pin = task['WORKTREE']
            admitted(pin, ref.resolve(pin, 'HEAD', 'head'), ref.resolve(repo, 'origin/main', 'base'))
        active = {}
        for r in rows:
            if r['t'] == 'START': active[r['subjectId']] = r
            elif r['t'] == 'RELEASE': active.pop(r['subjectId'], None)
        if NUMBER in active: raise ref.Refusal(1, 'RABOCHIJ_ZHIV')
        if len(active) >= 3 and ref.MUTATION != 'lock-ignore-fast': print('ПРЕДУПРЕЖДЕНИЕ: LIMIT_GRUPPY', file=sys.stderr)
        row = dict(t='START', repoId='Complior-mob', subjectId=NUMBER, holder=item['name'],
                   group='mob', klass='sudja' if item['agent'] == 'reviewer' else 'rabochij',
                   rol=item['agent'], object=task.get('OBJECT', '-'), worktree=task.get('WORKTREE', '-'),
                   branch=task.get('BRANCH', '-'), isolated=item.get('isolated', False))
        print('PUSCHEM ' + item['name'])
    with ledger.open('a') as f: f.write(json.dumps(row) + '\n')


def main():
    p = argparse.ArgumentParser()
    p.add_argument('door', choices=('make', 'spawn', 'lock'))
    p.add_argument('--repo', required=True)
    p.add_argument('--state'); p.add_argument('--sessions'); p.add_argument('--event')
    p.add_argument('--operation', default='sudit'); p.add_argument('--holder', default='Worker258')
    a = p.parse_args()
    try:
        if a.door == 'make':
            if a.operation == 'brief': raise ref.Refusal(1, 'брифинг только оркестратору')
            make(a.repo)
        elif a.door == 'spawn': spawn(a.repo)
        else: lock(a.repo, a.state, a.sessions, a.operation, a.event, a.holder)
        return 0
    except ref.Refusal as e:
        print(e.reason, file=sys.stderr)
        return e.rc
    except (ValueError, KeyError, UnicodeDecodeError):
        print('контракт не заморожен: ' + NUMBER, file=sys.stderr)
        return 1


if __name__ == '__main__': sys.exit(main())
