#!/usr/bin/env python3
"""Scoped 234 correction evidence; run before and after the battery repair."""
import argparse
import copy
import json
import sys
import build
import probe

BACK=(build.TABLO,"tokens('back', txt)","txt.count('Complior-back')")

def adversary_repair():
 cells=['dashboard-repo-collision','dashboard-repo-distinct']
 expected={'dashboard-repo-collision':False,'dashboard-repo-distinct':True}
 with probe.tempfile.TemporaryDirectory(prefix='before-basename-fix-',dir=build.ROOT/'tmp/j') as directory:
  source=probe.Path(directory)
  build.installation(source,build.ROOT)
  old=probe.run(['git','-C',build.ROOT,'show','add0f09d18d679a336e64405b1215327241aede9:'+build.TABLO],build.ROOT).stdout
  build.put(source,build.TABLO,old)
  actual=probe.execute(source,False,cells)
  if actual!=expected: return 1
 for mutation,selected in (
  ((build.LOCK,'and .cap==(.cap|floor)','and (.cap|floor)==.cap'),['cap-fractional','groups-caps']),
  ((build.TABLO,'pauzy_pr[_repo] = pauzy_parse(','pauzy_pr[str(_repo)] = pauzy_parse('),cells),
 ):
  if not all(probe.execute(build.ROOT,True,selected,mutation).values()): return 1
 print('HISTORICAL_BASELINE',json.dumps(actual,sort_keys=True),'EQUIVALENT_CONTROLS 2')
 # Persist observations, including the actual historical dashboard output.
 build.put(build.ROOT,'tmp/j/234-repair-raw.json',json.dumps(probe.RAW,ensure_ascii=False,indent=2)+'\n')
 return 0

def reviewer_repair():
 cells=['dashboard-checkout-'+axis for axis in ('flat','nested','neighbor','absent')]
 expected=dict(zip(cells,(False,False,True,True)))
 temp=build.ROOT/'tmp/j'; temp.mkdir(parents=True,exist_ok=True)
 with probe.tempfile.TemporaryDirectory(prefix='before-checkout-fix-',dir=temp) as directory:
  source=probe.Path(directory)
  build.installation(source,build.ROOT)
  historical=probe.run(['git','-C',build.ROOT,'show','2edf114bf21fce4d1e861949a8fe4a6caa8a993b:harness.project.json'],build.ROOT).stdout
  build.put(source,'harness.project.json',historical)
  actual=probe.execute(source,False,cells)
  if actual!=expected: return 1
  # Same data, different JSON order and glob order: all honest cases stay green.
  profile=probe.readjson(build.ROOT,'harness.project.json')
  profile['opsDashboard']['projects']['back']['sessions'].reverse()
  build.put(source,'harness.project.json',json.dumps(profile,sort_keys=True,ensure_ascii=True)+'\n')
  if not all(probe.execute(source,False,cells).values()): return 1
 equivalent=(build.LOCK,"printf '-'","printf '%s' '-'")
 if not probe.execute(build.ROOT,True,['groups-unknown'],equivalent)['groups-unknown']: return 1
 print('HISTORICAL_PROFILE',json.dumps(actual,sort_keys=True),'EQUIVALENT_CONTROLS 2')
 build.put(build.ROOT,'tmp/j/234-reviewer-raw.json',json.dumps(probe.RAW,ensure_ascii=False,indent=2)+'\n')
 return 0

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--back-attack',action='store_true'); ap.add_argument('--sessions-equivalent',action='store_true'); ap.add_argument('--adversary-repair',action='store_true'); ap.add_argument('--reviewer-repair',action='store_true'); a=ap.parse_args()
 if a.adversary_repair: return adversary_repair()
 if a.reviewer_repair: return reviewer_repair()
 if a.sessions_equivalent:
  controls=[
   ((build.TABLO,'ни один предмет не в работе —','нет активных предметов; '),'back-sessions-absent'),
   ((build.TABLO,"CONFIG['projects'][key]['repo']","CONFIG['projects'][key]['repo'].split('/')[-1]"),'back-sessions-absent'),
   ((build.LOCK,'and .cap>=1 ','and .cap>0 '),'cap-zero'),
   ((build.TABLO,"short_repo(CONFIG['projects'][key]['repo'])","CONFIG['projects'][key]['repo'].split('/')[-1]"),'short-profile-name'),
  ]
  for mutation,cell in controls:
   if not probe.execute(build.ROOT,True,[cell],mutation)[cell]: return 1
  print('EQUIVALENT_CONTROLS',len(controls),'KRASNYH 0')
  return 0
 if a.back_attack:
  result=probe.execute(build.ROOT,True,list(probe.CELLS),BACK)
  print('MUTATION back configured tokens -> legacy literal; KLETKI',len(result),'KRASNYH',sum(not x for x in result.values()))
  return int(not all(result.values()))
 import audit_source
 canonical=audit_source.snapshot()
 # JSON key order and escaping are not semantically significant.
 equivalent=json.loads(json.dumps(canonical,sort_keys=True,ensure_ascii=True))
 audit_source.validate(catalog=equivalent)
 print('AUDIT equivalent JSON GREEN')
 for name,blob,catalog in (
  ('changed-source',audit_source.PATH.read_bytes()+b'\n',canonical),
  ('omitted-selected-line',None,{**canonical,'lines':[r for r in canonical['lines'] if r['line']!=31]}),
  ('omitted-residual-line',None,{**canonical,'lines':[r for r in canonical['lines'] if r['line']!=16]}),
  ('changed-source-pin',None,{**canonical,'sha256':'0'*64}),
 ):
  try: audit_source.validate(data=blob,catalog=catalog)
  except ValueError as e: print('AUDIT',name,'RED',str(e))
  else: raise RuntimeError('AUDIT_MUTATION_ALIVE '+name)
 return 0

if __name__=='__main__':
 try: raise SystemExit(main())
 except Exception as e: print('NOT_IMPLEMENTED:',e,file=sys.stderr); raise SystemExit(2)
