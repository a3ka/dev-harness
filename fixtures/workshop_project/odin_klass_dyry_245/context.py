#!/usr/bin/env python3
"""245: mint a pinned census once; permanent check never consults future tags."""
import argparse
import fnmatch
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
CONTRACT = 'contracts/245-odin-klass-dyry-sessii.md'
OWN = {
    'architect':[CONTRACT,'fixtures/workshop_project/odin_klass_dyry_245/'],
    'implementer-glm':['scripts/models_actual.sh','scripts/gc_agent_branches.sh',
        'scripts/lib_klass_nahodki.py','.omp/extensions/spawn-guard.ts',
        'fixtures/zashchita_main_104/_mir.sh',
        'fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh',
        'fixtures/workshop_project/odin_agent_140/process_ekrany_140.py',
        'fixtures/workshop_project/kesh_karty_239/probe.py','ops/server/README.md','.omp/config.yml'],
    'orchestrator':['registry/ci-steps.tsv','registry/ci-zamery.tsv','.github/workflows/ci.yml'],
}
CASES = ['trace-mixed','trace-valid','trace-explicit-bad','trace-only-bad',
         'bind-newline-basename','bind-multi-bad-basename',
         'bind-nested-lf-dir','bind-trailing-lf-basename',
         'gc-wide','gc-small','gc-error','cache-invalid','cache-valid','cache-error',
         'cache-timeout','cache-live-ledger','cache-object','cache-grammar',
         'cache-corrupt','cache-future','hook-responsive','hook-warning',
         'hook-map-timeout','hook-deadline','hook-ok','cache-budget',
         'hook-config','hook-config-equivalent','cache-history',
         'cache-future-verdict','hook-once','gc-empty-wide','hook-warning-only',
         'kids-count','hook-bare-rc2','config-timeout-above-budget',
         'hook-consumer-race','hook-abort-signal']


def git(*args):
    return subprocess.check_output(['git','-C',str(ROOT),*args]).decode().strip()


def overlaps(left, right):
    left, right = left.rstrip('/'), right.rstrip('/')
    return (left == right or left.startswith(right+'/') or right.startswith(left+'/')
            or fnmatch.fnmatchcase(left,right) or fnmatch.fnmatchcase(right,left))


def snapshot():
    latest = {}
    for ref in git('for-each-ref','--format=%(refname:short)','refs/tags/frozen/contracts/').splitlines():
        m = re.fullmatch(r'frozen/contracts/([0-9]{3})/([1-9][0-9]*)',ref)
        if m and m[1] != '245' and (m[1] not in latest or int(m[2]) > latest[m[1]][0]):
            latest[m[1]] = int(m[2]),ref
    declarations, sources = set(),[]
    for number,(_,ref) in sorted(latest.items()):
        paths = [p for p in git('ls-tree','-r','--name-only',ref,'--','contracts/').splitlines()
                 if re.fullmatch('contracts/'+number+r'-[^/]+\.md',p)]
        if len(paths) != 1: raise RuntimeError('FROZEN_AMBIGUOUS '+ref)
        path = paths[0]
        raw = subprocess.check_output(['git','-C',str(ROOT),'show',ref+':'+path])
        text = raw.decode()
        zones = []
        for line in text.splitlines():
            match = re.fullmatch(r'ЗОНА ([^:]+): (.+)',line)
            if not match: continue
            for old in match[2].split():
                for author,owned in OWN.items():
                    for new in owned:
                        if not old.startswith('verdicts/') and overlaps(new,old):
                            zones.append(line)
                            declarations.add(f'ПЕРЕСЕЧЕНИЕ {author}: {new} — {number} только И1–И5 и v2 245; остальные обязательства сохранены')
        if zones or number in ('080','074','016','140','104','174','171','193','204','232','235','239'):
            sources.append(dict(ref=ref,commit=git('rev-parse',ref+'^{}'),path=path,
                blob=git('rev-parse',ref+':'+path),sha256=hashlib.sha256(raw).hexdigest(),
                zones=sorted(set(zones)),clauses=[dict(line=i,text=line) for i,line in enumerate(text.splitlines(),1)
                    if line.startswith(('И','2. **Грамматика','1. **Точка','8.','33.'))]))
    if not sources or not declarations: raise RuntimeError('EMPTY_CENSUS')
    return dict(base=git('rev-parse','HEAD'),cases=CASES,sources=sources,declarations=sorted(declarations))


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--snapshot',action='store_true')
    p.add_argument('--write',action='store_true')
    args = p.parse_args()
    if args.snapshot: (HERE/'source.json').write_text(json.dumps(snapshot(),ensure_ascii=False,indent=2)+'\n')
    data = json.loads((HERE/'source.json').read_text())
    if data['cases'] != CASES: raise RuntimeError('CATALOG_DRIFT')
    for row in data['sources']:
        raw = subprocess.check_output(['git','-C',str(ROOT),'show',row['commit']+':'+row['path']])
        if hashlib.sha256(raw).hexdigest() != row['sha256']: raise RuntimeError('SOURCE_DRIFT')
    declarations = '\n'.join(data['declarations'])+'\n'
    if args.write:
        (HERE/'intersections.txt').write_text(declarations)
        contract = ROOT/CONTRACT
        text = contract.read_text()
        before,tail = text.split('<!-- BEGIN FROZEN CENSUS -->\n')
        _,after = tail.split('<!-- END FROZEN CENSUS -->')
        contract.write_text(before+'<!-- BEGIN FROZEN CENSUS -->\n'+declarations+'<!-- END FROZEN CENSUS -->'+after)
    actual = [line for line in (ROOT/CONTRACT).read_text().splitlines() if line.startswith('ПЕРЕСЕЧЕНИЕ ')]
    if actual != data['declarations']: raise RuntimeError('INTERSECTION_DRIFT')
    if (HERE/'intersections.txt').read_text() != declarations: raise RuntimeError('GENERATED_DRIFT')
    print('FROZEN_SOURCES',len(data['sources']),'INTERSECTIONS',len(actual),'CELLS',len(data['cases']),'MISSING',len(set(data['declarations'])-set(actual)))
    return 0


if __name__ == '__main__':
    try: sys.exit(main())
    except (OSError,ValueError,RuntimeError,subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:',error,file=sys.stderr);sys.exit(2)
