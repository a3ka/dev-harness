#!/usr/bin/env python3
"""234: read highest frozen blobs, never rely on current contract prose."""
import json
import re
import subprocess
import sys
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
OWN = {
 'architect': ['contracts/234-vynos-zashityh-znachenij.md', 'fixtures/workshop_project/vynos_znachenij_234/'],
 'implementer': ['.omp/extensions/spawn-guard.ts', 'scripts/profile_resolver.sh', 'harness.project.json', 'ops/server/user/orch-tablo', 'config/subject-groups.json', 'scripts/zamok_predmeta.sh', 'scripts/lib_agent_state.sh', 'scripts/spawn_agent.sh', 'scripts/make_task.sh', 'scripts/orch_restart.sh', 'ops/server/user/orch-loop', 'ops/server/root/orch-peak', 'ops/server/README.md', 'fixtures/workshop_project/proektnaja_raskladka_161/', 'fixtures/fix_090_orch_peak_home/', 'fixtures/ops_server/orch_loop_997/', 'fixtures/ops_server/red_cikl_perezapuska_085.sh', 'fixtures/dver_bugfiks_080/', 'fixtures/ops_granica/', 'fixtures/ops_server/red_server_obvjazka_074.sh'],
 'orchestrator': ['registry/ci-steps.tsv', 'registry/ci-zamery.tsv', '.github/workflows/ci.yml']}
def git(*a):
 return subprocess.run(['git','-C',str(ROOT),*a],check=True,capture_output=True,text=True).stdout

def collect():
 tags = {}
 for tag in git('for-each-ref','--format=%(refname:short)','refs/tags/frozen/contracts/').splitlines():
  m = re.fullmatch(r'frozen/contracts/([0-9]{3})/([0-9]+)',tag)
  if m and (m[1] not in tags or int(m[2]) > tags[m[1]][0]): tags[m[1]]=(int(m[2]),tag)
 evidence=[]; declarations=set()
 for n,(_,tag) in sorted(tags.items()):
  paths=[p for p in git('ls-tree','-r','--name-only',tag,'--','contracts/').splitlines() if re.fullmatch('contracts/'+n+r'-[^/]+\.md',p)]
  if len(paths)!=1: raise RuntimeError('FROZEN_PATH_AMBIGUOUS '+tag)
  text=git('show',tag+'^{commit}:'+paths[0]); hits=[]
  for no,line in enumerate(text.splitlines(),1):
   m=re.fullmatch(r'ЗОНА ([^:]+): (.+)',line)
   if not m: continue
   for old in m[2].split():
    for role,owns in OWN.items():
     for own in owns:
      overlap=old==own or old.endswith('/') and own.startswith(old) or own.endswith('/') and old.startswith(own)
      if overlap and (m[1]!=role or role=='implementer'):
       reason='только перенос источника данных 234; неизменные обязательства сохраняются, конфликтующие перечислены в разделе Совместимость'
       declarations.add(f'ПЕРЕСЕЧЕНИЕ {role}: {own} — {n} {reason}')
       hits.append({'line':no,'text':line})
  if hits or n == '018':
   evidence.append({'tag':tag,'commit':git('rev-parse',tag+'^{commit}').strip(),'path':paths[0],'zones':hits,'obligations':[{'line':i,'text':l} for i,l in enumerate(text.splitlines(),1) if re.search(r'TMPDIR|ORCH_MARK|ORCH_RESTART_MARKER|3/3/3|POLICY|R0191|повторн|повтор |манифест|каноническ',l)]})
 if not declarations: raise RuntimeError('EMPTY_CENSUS')
 return sorted(declarations),evidence
if __name__=='__main__':
 rows,evidence=collect()
 if '--write' in sys.argv:
  contract=ROOT/'contracts/234-vynos-zashityh-znachenij.md'
  text=contract.read_text()
  begin='<!-- BEGIN FROZEN CENSUS -->'; end='<!-- END FROZEN CENSUS -->'
  before,rest=text.split(begin); _,after=rest.split(end)
  contract.write_text(before+begin+'\n'+'\n'.join(rows)+'\n'+end+after)
  print('FROZEN_CENSUS',len(rows))
 else:
  print(json.dumps({'declarations':rows,'evidence':evidence},ensure_ascii=False,indent=2))
