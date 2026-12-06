#!/usr/bin/env python3
"""Save raw commands, outputs and rc; never turn a failure into a success marker."""
import json
import os
import subprocess
import time
import shutil
import sys
import tempfile
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
BAT='fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh'
CONTRACT='contracts/234-vynos-zashityh-znachenij.md'
COMMANDS=[
 ('Inventory',['python3','-B',str(HERE/'inventory.py')],0),
 ('Audit-source',['python3','-B',str(HERE/'audit_source.py')],0),
 ('Corrections',['python3','-B',str(HERE/'corrections.py')],0),
 ('Back-attack',['python3','-B',str(HERE/'corrections.py'),'--back-attack'],1),
 ('Model',['bash',BAT,'--model'],0),
 ('Stabs',['bash',BAT,'--stabs'],0),
 ('Catalog',['bash',BAT,'--catalog'],0),
 ('Format',['bash',BAT,'--sintaksis'],0),
 ('Repo-before',['bash',BAT,'--repo','.'],1),
 ('Precision',['bash','scripts/check_precision_gate.sh','.',CONTRACT],0),
 ('Spec',['bash','scripts/check_spec_ready.sh','.',CONTRACT],0),
 ('Wiring',['bash','scripts/check_provodka.sh','--grammar','.',CONTRACT],0),
 ('Pre-critic',['bash','scripts/pre_critic.sh','--repo','.',CONTRACT],0),
 ('Sdacha',['bash','scripts/check_sdacha.sh','.',CONTRACT,'--run'],0),
]

def scoped_v2(repair_stabs=False):
 """Run the scoped impl-v2 acceptance only in a disposable candidate clone."""
 records=json.loads((HERE/'results.json').read_text()) if repair_stabs else []
 failures=[]
 def command(name,argv,cwd,env,expected=0,contains=()):
  start=time.monotonic()
  p=subprocess.run(argv,cwd=cwd,env=env,capture_output=True,text=True,timeout=1500)
  matched=p.returncode==expected and all(s in p.stdout for s in contains)
  records.append({'name':name,'argv':[str(x) for x in argv],'cwd':str(cwd),'expected':expected,'rc':p.returncode,'seconds':round(time.monotonic()-start,3),'stdout':p.stdout,'stderr':p.stderr,'observations':list(contains),'matched':matched})
  (HERE/'results.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
  print('$',' '.join(str(x) for x in argv),flush=True)
  print(p.stdout,end='',flush=True); print(p.stderr,end='',flush=True)
  print(name,'rc',p.returncode,'expected',expected,flush=True)
  if not matched: failures.append(name)
  return p
 tmpbase=ROOT/'tmp'; tmpbase.mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(prefix='accept234-v2-',dir=tmpbase) as directory:
  scratch=Path(directory); repo=scratch/'repo'; temp=scratch/'scratch'; temp.mkdir()
  env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
  env.update(TMPDIR=str(temp),ORCH_RESTART_MARKER=str(temp/'restart'),ORCH_MARK=str(temp/'obsolete'),PYTHONDONTWRITEBYTECODE='1')
  p=command('Clone-repair' if repair_stabs else 'Clone',['git','clone','--quiet','--no-hardlinks',str(ROOT),str(repo)],ROOT,env)
  if p.returncode: return 2
  # Include the exact pending fixture revision without changing production.
  shutil.copytree(HERE,repo/HERE.relative_to(ROOT),dirs_exist_ok=True)
  rel=HERE.relative_to(ROOT)
  if repair_stabs:
   for name,arg,contains in [
    ('Stabs-repaired','--stabs',['STABY 19 SVJAZI 24 ZHIVYH 0']),
    ('Catalog-repaired','--catalog',[]),
    ('Format-repaired','--sintaksis',['CELLS 39 STABS 19 LINKS 24']),
   ]:
    command(name,['bash',BAT,arg],repo,env,0,contains)
   print('REPAIR_OBSERVED 3 MISMATCHES',len(failures),flush=True)
   return int(bool(failures))
  for name,args,expected,contains in [
   ('Repo-before',['--repo','.'],1,['RED back-sessions-absent','OK cap-zero','KLETKI 39 KRASNYH 1']),
   ('Model',['--model'],0,['KLETKI 39 KRASNYH 0']),
   ('Stabs',['--stabs'],0,['STABY 19 SVJAZI 24 ZHIVYH 0']),
   ('Catalog',['--catalog'],0,[]),
   ('Format',['--sintaksis'],0,['CELLS 39 STABS 19 LINKS 24']),
   ('Cap-zero-honest',['--repo','.','--cell','cap-zero'],0,['OK cap-zero','KLETKI 1 KRASNYH 0']),
  ]:
   command(name,['bash',BAT,*args],repo,env,expected,contains)
  command('Equivalent-controls',['python3','-B',str(rel/'corrections.py'),'--sessions-equivalent'],repo,env,0,['EQUIVALENT_CONTROLS 3 KRASNYH 0'])
  lock=repo/'scripts/zamok_predmeta.sh'; original=lock.read_bytes()
  text=original.decode(); anchor='and .cap>=1 '
  if text.count(anchor)!=1: raise RuntimeError('CAP_ZERO_MUTATION_ANCHOR')
  try:
   lock.write_text(text.replace(anchor,''))
   command('Cap-zero-mutant',['bash',BAT,'--repo','.','--cell','cap-zero'],repo,env,1,['RED cap-zero','KLETKI 1 KRASNYH 1'])
  finally:
   lock.write_bytes(original)
  command('Cap-zero-restored',['bash',BAT,'--repo','.','--cell','cap-zero'],repo,env,0,['OK cap-zero','KLETKI 1 KRASNYH 0'])
  for name,argv in [
   ('104',['bash','fixtures/_krasnye_104.sh']),
   ('140',['bash','fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh']),
   ('161',['bash','fixtures/workshop_project/proektnaja_raskladka_161/red_proektnaja_raskladka_161.sh','--repo','.']),
   ('997',['bash','fixtures/ops_server/orch_loop_997/probe.sh','--cases']),
   ('080',['bash','fixtures/_krasnye_080.sh']),
   ('074',['bash','fixtures/_krasnye_074.sh']),
  ]:
   command(name,argv,repo,env)
 command('Production-unchanged',['git','diff','--exit-code','4049723533017e014730c82ee2ac57c15c884e8c','--','scripts/','ops/'],ROOT,env)
 print('OBSERVED',len(records),'MISMATCHES',len(failures),flush=True)
 return int(bool(failures))

def scoped_v4():
 """Prove short-profile-name red/green in one private, sequential installation."""
 import probe
 base='05723f926053e481ed7e3baccf04af7175db04e8'
 production='50f3707909c2bb72106571b854298a55b61bb5a8'
 old=json.loads(subprocess.run(['git','-C',str(ROOT),'show',base+':'+str(HERE.relative_to(ROOT)/'source.json')],check=True,capture_output=True,text=True).stdout)
 current=json.loads(json.dumps({'cells':probe.CELLS,'mutants':probe.MUTANTS}))
 for key in ('cells','mutants'):
  if any(current[key].get(name)!=value for name,value in old[key].items()):
   raise RuntimeError('PREVIOUS_COVERAGE_CHANGED '+key)
 coverage={'unchanged_cells':len(old['cells']),'unchanged_stabs':len(old['mutants']),'unchanged_links':sum(len(v[1]) for v in old['mutants'].values())}
 print('UNCHANGED_COVERAGE',json.dumps(coverage),flush=True)
 records=[]; failures=[]
 def command(name,argv,cwd,env,expected=0,contains=()):
  start=time.monotonic()
  p=subprocess.run([str(x) for x in argv],cwd=cwd,env=env,capture_output=True,text=True,timeout=1500)
  matched=p.returncode==expected and all(s in p.stdout.splitlines() for s in contains)
  records.append({'name':name,'argv':[str(x) for x in argv],'cwd':str(cwd),'expected':expected,'rc':p.returncode,'seconds':round(time.monotonic()-start,3),'stdout':p.stdout,'stderr':p.stderr,'observations':list(contains),'matched':matched})
  (HERE/'results-v4.json').write_text(json.dumps({'base':base,'production':production,'coverage':coverage,'commands':records},ensure_ascii=False,indent=2)+'\n')
  print('$',' '.join(str(x) for x in argv),flush=True)
  print(p.stdout,end='',flush=True); print(p.stderr,end='',flush=True)
  print(name,'rc',p.returncode,'expected',expected,flush=True)
  if not matched: failures.append(name)
  return p
 tmpbase=ROOT/'tmp'; tmpbase.mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(prefix='accept234-v4-',dir=tmpbase) as directory:
  scratch=Path(directory); repo=scratch/'repo'; temp=scratch/'scratch'; temp.mkdir()
  env={k:v for k,v in os.environ.items() if not k.startswith('GIT_')}
  env.update(TMPDIR=str(temp),ORCH_RESTART_MARKER=str(temp/'restart'),ORCH_MARK=str(temp/'obsolete'),PYTHONDONTWRITEBYTECODE='1')
  if command('Clone',['git','clone','--quiet','--no-hardlinks',ROOT,repo],ROOT,env).returncode: return 2
  if command('Base',['git','-C',repo,'switch','--detach',base],repo,env).returncode: return 2
  shutil.copytree(HERE,repo/HERE.relative_to(ROOT),dirs_exist_ok=True)
  for name,args,expected,contains in [
   ('Repo-before',['--repo','.'],1,['RED short-profile-name','KLETKI 40 KRASNYH 1']),
   ('Model',['--model'],0,['KLETKI 40 KRASNYH 0']),
   ('Stabs',['--stabs'],0,['STABY 22 SVJAZI 27 ZHIVYH 0',*[f'LINK {name} short-profile-name RED' for name in ('full-profile-name','owner-profile-name','literal-profile-name')]]),
   ('Catalog',['--catalog'],0,[]),
   ('Format',['--sintaksis'],0,['FORMAT 0 CATALOG 0 CELLS 40 STABS 22 LINKS 27']),
  ]:
   command(name,['bash',repo/BAT,*args],repo,env,expected,contains)
  command('Equivalent-controls',['python3','-B',repo/HERE.relative_to(ROOT)/'corrections.py','--sessions-equivalent'],repo,env,0,['EQUIVALENT_CONTROLS 4 KRASNYH 0'])
  # Apply only the separately accepted subject bytes, never the source checkout.
  tablo=subprocess.run(['git','-C',str(ROOT),'show',production+':'+probe.build.TABLO],check=True,capture_output=True).stdout
  (repo/probe.build.TABLO).write_bytes(tablo)
  command('Repo-combined',['bash',repo/BAT,'--repo','.'],repo,env,0,['OK short-profile-name','KLETKI 40 KRASNYH 0'])
 print('SCOPED_V4_MISMATCHES',len(failures),flush=True)
 return int(bool(failures))

def adversary_repair():
 """Record the assigned q repair, including the actual pre-fix dashboard."""
 commands=[
  ('Repo',['bash',BAT,'--repo',str(ROOT)]),
  ('Model',['bash',BAT,'--model']),
  ('Stabs',['bash',BAT,'--stabs']),
  ('Historical-and-equivalent',['python3','-B',str(HERE/'corrections.py'),'--adversary-repair']),
  ('Format',['bash',BAT,'--sintaksis']),
  ('Regression-140',['bash','fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh']),
 ]
 records=[]; failures=[]
 temp=ROOT/'tmp/j'; temp.mkdir(parents=True,exist_ok=True)
 env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','TMPDIR':str(temp)}
 for name,argv in commands:
  start=time.monotonic()
  p=subprocess.run(argv,cwd=ROOT,env=env,capture_output=True,text=True,timeout=1500)
  record={'name':name,'argv':argv,'expected':0,'rc':p.returncode,'seconds':round(time.monotonic()-start,3),'stdout':p.stdout,'stderr':p.stderr}
  if name in ('Repo','Model','Stabs'):
   raw=json.loads((temp/'234-raw.json').read_text())
   record['observations']=[r for r in raw['commands'] if any(cell in r.get('cwd','') for cell in ('dashboard-repo-collision','dashboard-repo-distinct','cap-fractional'))]
  if name=='Historical-and-equivalent' and p.returncode==0:
   record['observations']=json.loads((temp/'234-repair-raw.json').read_text())
  records.append(record)
  (HERE/'results-adversary-q.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
  print('$',' '.join(argv),flush=True)
  print(p.stdout,end='',flush=True); print(p.stderr,end='',flush=True)
  print(name,'rc',p.returncode,'expected 0',flush=True)
  if p.returncode: failures.append(name)
 print('OBSERVED',len(records),'MISMATCHES',len(failures),flush=True)
 return int(bool(failures))

def reviewer_repair():
 """Record reviewer 234's checkout-data and unknown-remote counterexamples."""
 commands=[
  ('Historical-and-equivalent',['python3','-B',str(HERE/'corrections.py'),'--reviewer-repair']),
  ('Repo',['bash',BAT,'--repo',str(ROOT)]),
  ('Model',['bash',BAT,'--model']),
  ('Stabs',['bash',BAT,'--stabs']),
  ('Format',['bash',BAT,'--sintaksis']),
  ('Regression-175',['bash','fixtures/workshop_project/tablo_demo_175/red_tablo_demo_175.sh','--repo',str(ROOT)]),
  ('Regression-140',['bash','fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh']),
 ]
 records=[]; failures=[]
 temp=ROOT/'tmp/j'; temp.mkdir(parents=True,exist_ok=True)
 env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1','TMPDIR':str(temp)}
 for name,argv in commands:
  start=time.monotonic()
  p=subprocess.run(argv,cwd=ROOT,env=env,capture_output=True,text=True,timeout=1500)
  record={'name':name,'argv':argv,'expected':0,'rc':p.returncode,'seconds':round(time.monotonic()-start,3),'stdout':p.stdout,'stderr':p.stderr}
  if name in ('Repo','Model','Stabs'):
   raw=json.loads((temp/'234-raw.json').read_text())
   record['observations']=[r for r in raw['commands'] if any(cell in r.get('cwd','') for cell in ('dashboard-checkout-','groups-unknown'))]
  if name=='Historical-and-equivalent' and p.returncode==0:
   record['observations']=json.loads((temp/'234-reviewer-raw.json').read_text())
  records.append(record)
  (HERE/'results-reviewer-s.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
  print('$',' '.join(argv),flush=True)
  print(p.stdout,end='',flush=True); print(p.stderr,end='',flush=True)
  print(name,'rc',p.returncode,'expected 0',flush=True)
  if p.returncode: failures.append(name)
 print('OBSERVED',len(records),'MISMATCHES',len(failures),flush=True)
 return int(bool(failures))

def main():
 records=[]; failures=[]
 for name,argv,expected in COMMANDS:
  start=time.monotonic()
  p=subprocess.run(argv,cwd=ROOT,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'},capture_output=True,text=True,timeout=1500)
  records.append({'name':name,'argv':argv,'expected':expected,'rc':p.returncode,'seconds':round(time.monotonic()-start,3),'stdout':p.stdout,'stderr':p.stderr})
  (HERE/'results.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
  print('$',' '.join(argv),flush=True)
  print(p.stdout,end='',flush=True)
  print(p.stderr,end='',flush=True)
  print(name,'rc',p.returncode,'expected',expected,flush=True)
  if p.returncode!=expected: failures.append(name)
 print('OBSERVED',len(records),'MISMATCHES',len(failures))
 return int(bool(failures))
if __name__=='__main__':
 if sys.argv[1:]==['--scoped-v2']: raise SystemExit(scoped_v2())
 if sys.argv[1:]==['--repair-stabs']: raise SystemExit(scoped_v2(repair_stabs=True))
 if sys.argv[1:]==['--scoped-v4']: raise SystemExit(scoped_v4())
 if sys.argv[1:]==['--adversary-repair']: raise SystemExit(adversary_repair())
 if sys.argv[1:]==['--reviewer-repair']: raise SystemExit(reviewer_repair())
 raise SystemExit(main())
