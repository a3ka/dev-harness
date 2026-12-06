#!/usr/bin/env python3
"""234: execute actual consumers in disposable installations; expectations in memory.
0 all obligations hold; 1 observed disagreement; 2 broken test/environment.
"""
import argparse
import copy
import datetime as dt
import importlib.util
import json
import os
from pathlib import Path
import re
import shutil
import subprocess
import sys
import tempfile
import build
ROOT=build.ROOT
HERE=Path(__file__).resolve().parent
RAW=[]
ENV={**os.environ,'GIT_CONFIG_GLOBAL':'/dev/null','GIT_CONFIG_SYSTEM':'/dev/null','GIT_AUTHOR_NAME':'architect','GIT_AUTHOR_EMAIL':'architect@dev-harness.local','GIT_COMMITTER_NAME':'architect','GIT_COMMITTER_EMAIL':'architect@dev-harness.local','PYTHONDONTWRITEBYTECODE':'1'}
for key in ('GIT_DIR','GIT_WORK_TREE','GIT_INDEX_FILE','GIT_COMMON_DIR'): ENV.pop(key,None)

def run(argv,cwd,env=None,check=True):
 p=subprocess.run([str(x) for x in argv],cwd=cwd,env=env or ENV,capture_output=True,text=True,timeout=45)
 RAW.append({'argv':[str(x) for x in argv],'cwd':str(cwd),'rc':p.returncode,'stdout':p.stdout,'stderr':p.stderr})
 if check and p.returncode: raise RuntimeError('PREPARATION_FAILED '+repr(argv)+': '+p.stderr)
 return p

def git(root,*args): return run(['git','-C',root,*args],root).stdout.strip()
def put(root,path,text): build.put(root,path,text)
def dump(root,path,obj): put(root,path,json.dumps(obj,ensure_ascii=False,indent=2)+'\n')
def readjson(root,path): return json.loads((root/path).read_text())
def load(path,name):
 spec=importlib.util.spec_from_file_location(name,path); mod=importlib.util.module_from_spec(spec); spec.loader.exec_module(mod); return mod

def screen(install,world,axis):
 # No hook state writes: exercise the actual special-decision function with Git,
 # real session bytes, and no replacement Git/readFile/remote resolver.
 text=(install/build.HOOK).read_text()+'\nexport {processEkranyGate};\n'
 put(install,build.HOOK,text)
 repo=world/'product'; repo.mkdir(); git(repo,'init','-q','-b','main')
 policy=copy.deepcopy(build.POLICY)
 policy['remotes']=['https://github.com/example/Tablet-Q.git','ssh://git@github.com/example/Tablet-Q.git','git@github.com:example/Tablet-Q.git']
 policy['policyPath']='decision/published.txt'
 put(repo,policy['policyPath'],'owner policy 234 alternative\n')
 git(repo,'add','-A'); git(repo,'commit','-qm','policy')
 policy['policyBlob']=git(repo,'rev-parse','HEAD:'+policy['policyPath'])
 obj=git(repo,'rev-parse','HEAD'); git(repo,'update-ref','refs/remotes/origin/f0/L7',obj)
 git(repo,'remote','add','origin',policy['remotes'][0])
 # Probe each source independently while all other sources are legitimate.
 actual=copy.deepcopy(build.POLICY)
 models=readjson(install,'config/agent_models.json')
 if axis=='model':
  models['models']['gpt-sol']='openai-codex/configured-234'
  actual['policyPath']=policy['policyPath']; actual['policyBlob']=policy['policyBlob']; actual['remotes']=policy['remotes']
 else:
  actual=policy
 model=models['models']['gpt-sol']
 if axis=='family':
  models['models']['screen-234']='example-provider/configured-234'
  actual['modelFamily']='screen-234'; model=models['models']['screen-234']
 profile=readjson(install,'harness.project.json'); profile['processEkrany']=actual
 dump(install,'harness.project.json',profile); dump(install,'config/agent_models.json',models)
 if axis=='missing': profile.pop('processEkrany'); dump(install,'harness.project.json',profile)
 if axis=='badblob': profile['processEkrany']['policyBlob']='not-a-blob'; dump(install,'harness.project.json',profile)
 session=world/'Lead234.jsonl'; session.write_text(json.dumps({'type':'session','id':'Lead234','cwd':str(repo)})+'\n')
 item={'agent':'reviewer','name':'Screen234','model':model,'task':f'PROCESS=PROCESS-EKRANY\nOBJECT={obj}\nLINE=L7\nBRANCH=f0/L7\nWORKTREE={repo}\nSESSION=Lead234'}
 if axis=='foreign': git(repo,'remote','set-url','origin','https://github.com/example/Not-Q.git')
 if axis=='oldmodel': item['model']='not-configured-model'
 if axis=='ssh': git(repo,'remote','set-url','origin',policy['remotes'][1])
 if axis=='scp': git(repo,'remote','set-url','origin',policy['remotes'][2])
 if axis=='ordinary': item['task']='ordinary context'
 event=world/'input.json'; event.write_text(json.dumps(item))
 driver=world/'driver.mjs'; driver.write_text("import {pathToFileURL} from 'node:url'; import {readFileSync} from 'node:fs'; const m=await import(pathToFileURL(process.argv[2]).href); console.log(JSON.stringify(m.processEkranyGate(JSON.parse(readFileSync(process.argv[3],'utf8')),process.argv[4])));\n")
 out=run(['node',driver,install/build.HOOK,event,session],repo)
 decision=json.loads(out.stdout)
 expected={'foreign':'PROCESS_EKRANY_REMOTE','oldmodel':'PROCESS_EKRANY_MODEL','missing':'PROCESS_EKRANY_CONFIG','badblob':'PROCESS_EKRANY_CONFIG'}.get(axis)
 if expected: return decision=={'kind':'block','reason':'ОТКАЗ: '+expected}
 return decision=={'kind':'ordinary' if axis=='ordinary' else 'pass'}

def dashboard_run(install,world,env):
 driver=world/'dashboard-driver.py'
 driver.write_text("import glob,os,runpy,sys\nfrom pathlib import Path\nsubject,world=sys.argv[1:]\nreal=glob.glob\nroot=Path(world).resolve()\ndef private(pattern,*a,**kw):\n    # A legacy hardcoded glob must not accidentally consume live station logs.\n    if not Path(os.path.abspath(pattern)).is_relative_to(root): return []\n    return real(pattern,*a,**kw)\nglob.glob=private\nsys.argv=[subject]\nrunpy.run_path(subject,run_name='__main__')\n")
 return run([sys.executable,driver,install/build.TABLO,world],install,env,check=False)

def dashboard_sessions(install,world,axis):
 # Empty Git/gh close every network/history channel. Only profile journals vary.
 cfg=copy.deepcopy(build.DASH)
 cfg['stationRepo']='example/Station-Q'
 cfg['stationSessions']=[str(world/'station/*.jsonl')]
 cfg['projects']['back'].update(repo='example/Service-Q',sessions=[str(world/'service/*.jsonl')])
 cfg['projects']['mob'].update(repo='example/Tablet-Q',sessions=[str(world/'tablet/*.jsonl')])
 now=dt.datetime.now(dt.timezone.utc).isoformat()
 journal=json.dumps({'timestamp':now,'message':{'role':'user','content':[]}})+'\n'
 put(world,'station/Lead.jsonl',journal)
 binpath=world/'bin'; binpath.mkdir()
 for tool in ('git','gh'):
  put(binpath,tool,'#!/bin/sh\nexit 0\n'); (binpath/tool).chmod(0o755)
 home=world/'home'; home.mkdir()
 env={**ENV,'HOME':str(home),'PATH':str(binpath)+':'+ENV.get('PATH','/usr/bin:/bin'),'ORCH_TABLO_CONFIG':str(world/'dashboard.json')}
 outcomes=[]
 for phase in ('absent','present','stale','renamed','removed'):
  if phase=='present': put(world,'service/Lead.jsonl',journal)
  if phase=='stale': os.utime(world/'service/Lead.jsonl',(0,0))
  if phase=='renamed':
   cfg['projects']['back'].update(repo='another/Engine-Z',sessions=[str(world/'engine/*.jsonl')])
   put(world,'engine/Lead.jsonl',journal)
  if phase=='removed': (world/'engine/Lead.jsonl').unlink()
  dump(world,'dashboard.json',{'opsDashboard':cfg})
  p=dashboard_run(install,world,env)
  if p.returncode: raise RuntimeError('DASHBOARD_SESSION_EXECUTION '+p.stderr)
  flows=p.stdout.partition('ПОТОКИ:\n')[2].splitlines()
  rows={}
  for row in flows:
   match=re.match(r'^\s+(?:СТОИТ ПОТОК )?(харнесс|mob|бэкенд):',row)
   if match: rows.setdefault(match[1],[]).append(row)
  present=phase in ('present','renamed')
  idle=lambda row: bool(re.search(r'СТОИТ|нет|отсутств|не найден',row,re.I)) and not re.search(r'ведёт сессия проекта|в работе предметов',row)
  valid=p.returncode==0 and set(rows)=={'харнесс','mob','бэкенд'} and all(len(r)==1 for r in rows.values())
  if valid:
   back=rows['бэкенд'][0]
   summary=re.findall(r'^итог: стоит без хода — (\d+)(?:\s|$)',p.stdout,re.M)
   valid=all(idle(rows[s][0]) for s in ('харнесс','mob')) and summary==[str(2 if present else 3)]
   if present:
    repo=cfg['projects']['back']['repo'].split('/')[-1]
    valid=valid and 'ведёт сессия проекта' in back and bool(re.search(r'(?<![\w.-])'+re.escape(repo)+r'(?![\w.-])',back)) and 'Complior-back' not in back
   else: valid=valid and idle(back)
  outcomes.append(valid)
  print('DASHBOARD_SESSION',phase,'OK' if valid else 'RED',flush=True)
 return all(outcomes)

def dashboard_checkout(install,world,axis):
 # Unlike dashboard-default-file, do not rewrite any candidate profile data.
 home=world/'home'; home.mkdir()
 env={**ENV,'HOME':str(home)}
 env.pop('ORCH_TABLO_CONFIG',None)
 binpath=world/'bin'; binpath.mkdir()
 for tool in ('git','gh'):
  put(binpath,tool,'#!/bin/sh\nexit 0\n'); (binpath/tool).chmod(0o755)
 env['PATH']=str(binpath)+':'+ENV.get('PATH','/usr/bin:/bin')
 journals=home/'.local/state/dev-harness-projects/complior-back/home/.omp/profiles/dev/agent/sessions'
 journal=json.dumps({'timestamp':dt.datetime.now(dt.timezone.utc).isoformat(),'message':{'role':'user','content':[]}})+'\n'
 if axis in ('flat','nested'):
  path='--home-harness-projects-Complior-back--/'+('parent/' if axis=='nested' else '')+'Lead.jsonl'
  put(journals,path,journal)
 elif axis=='neighbor':
  for path in ('Lead.jsonl','parent/Lead.jsonl'):
   put(journals,'--home-harness-projects-Complior-back-2--/'+path,journal)
 # Expected output is literal and held before invoking the candidate.
 present=axis in ('flat','nested')
 expected='  бэкенд: ведёт сессия проекта Complior-back (журнал 0 мин назад) — станция поток не требует'
 summary='итог: стоит без хода — '+str(2 if present else 3)+'  → сделай следующий шаг по каждой строке СТОИТ до wait'
 p=dashboard_run(install,world,env)
 if p.returncode: raise RuntimeError('DASHBOARD_CHECKOUT_EXECUTION '+p.stderr)
 flows=p.stdout.partition('ПОТОКИ:\n')[2].splitlines()
 back=[r for r in flows if r.startswith(('  бэкенд:','  СТОИТ ПОТОК бэкенд:'))]
 idle='  СТОИТ ПОТОК бэкенд: ни один предмет не в работе — '
 valid=(back==[expected] if present else len(back)==1 and back[0].startswith(idle))
 valid=valid and [r for r in p.stdout.splitlines() if r.startswith('итог:')]==[summary]
 print('DASHBOARD_CHECKOUT',axis,'OK' if valid else 'RED',flush=True)
 return valid

def dashboard_short_profile(install,world,axis):
 # Keep journals/tokens unchanged: only profile repo values vary between runs.
 cfg=copy.deepcopy(build.DASH)
 cfg['stationRepo']='example/Station-Q'
 cfg['stationSessions']=[str(world/'station/*.jsonl')]
 journal=json.dumps({'timestamp':dt.datetime.now(dt.timezone.utc).isoformat(),'message':{'role':'user','content':[]}})+'\n'
 put(world,'station/Lead.jsonl',journal)
 for key in ('mob','back'):
  cfg['projects'][key]['sessions']=[str(world/key/'*.jsonl')]
  put(world,key+'/Lead.jsonl',journal)
 binpath=world/'bin'; binpath.mkdir()
 for tool in ('git','gh'):
  put(binpath,tool,'#!/bin/sh\nexit 0\n'); (binpath/tool).chmod(0o755)
 home=world/'home'; home.mkdir()
 env={**ENV,'HOME':str(home),'PATH':str(binpath)+':'+ENV.get('PATH','/usr/bin:/bin'),'ORCH_TABLO_CONFIG':str(world/'dashboard.json')}
 outcomes=[]; observed=[]
 for phase,owner,names in (
  ('initial','some-owner',{'mob':'Renamed-mob','back':'Renamed-back'}),
  ('renamed','another-owner',{'mob':'Retitled-mob','back':'Retitled-back'}),
 ):
  for key,name in names.items(): cfg['projects'][key]['repo']=owner+'/'+name
  # Independent literal expectations are held above before invoking the subject.
  dump(world,'dashboard.json',{'opsDashboard':cfg})
  p=dashboard_run(install,world,env)
  if p.returncode: raise RuntimeError('DASHBOARD_SHORT_PROFILE_EXECUTION '+p.stderr)
  flows=p.stdout.partition('ПОТОКИ:\n')[2].splitlines()
  labels={}
  for key,label in (('mob','mob'),('back','бэкенд')):
   rows=[row for row in flows if row.startswith('  '+label+':')]
   match=re.fullmatch(r'  '+label+r': ведёт сессия проекта (.+?) \(журнал .*',rows[0]) if len(rows)==1 else None
   name=match[1] if match else None
   valid=name==names[key]
   labels[key]=name; outcomes.append(valid)
   print('SHORT_PROFILE',phase,key,'OK' if valid else 'RED','name='+repr(name),flush=True)
  observed.append(labels)
 changed=all(observed[0][key]!=observed[1][key] for key in ('mob','back'))
 print('SHORT_PROFILE repo-only-rename','OK' if changed else 'RED',flush=True)
 return all(outcomes) and changed

def dashboard(install,world,axis):
 home=world/'home'; home.mkdir(); env={**ENV,'HOME':str(home)}
 cfg=copy.deepcopy(build.DASH)
 cfg['stationRepo']='example/Station-Q'
 journals=world/'journals'; journals.mkdir()
 (journals/'parent').mkdir()
 cfg['stationSessions']=[str(journals/'*/*.jsonl')]
 now=dt.datetime.now(dt.timezone.utc).isoformat()
 body={'timestamp':now,'message':{'role':'user','content':[{'type':'text','text':'Tablet-Q'}]}}
 put(journals,'parent/Arch741.jsonl',json.dumps(body)+'\n')
 cfg['projects']['mob'].update(repo='example/Tablet-Q',tokens=['Tablet-Q','Source-Q'],sessions=[str(world/'project/*.jsonl')])
 cfg['projects']['back'].update(repo='example/Service-Q',tokens=['Service-Q'])
 if axis.startswith('back-'):
  if axis=='back-renamed':
   cfg['stationRepo']='another/Station-Z'
   cfg['projects']['back'].update(repo='another/Engine-Z',tokens=['Engine-Z'])
  token='Complior-back' if axis=='back-legacy-negative' else cfg['projects']['back']['tokens'][0]
  body['message']['content'][0]['text']=token
  put(journals,'parent/Arch741.jsonl',json.dumps(body)+'\n')
 if axis=='project-session':
  (journals/'parent/Arch741.jsonl').unlink(); put(journals,'parent/Lead.jsonl',json.dumps(body)+'\n'); put(world,'project/Lead.jsonl','{}\n')
 config=world/'dashboard.json'; config.write_text(json.dumps({'opsDashboard':cfg})); env['ORCH_TABLO_CONFIG']=str(config)
 if axis=='default-file':
  profile=readjson(install,'harness.project.json'); profile['opsDashboard']=cfg
  dump(install,'harness.project.json',profile); env.pop('ORCH_TABLO_CONFIG')
 if axis=='plan':
  (journals/'parent/Arch741.jsonl').write_text(json.dumps({'timestamp':now,'message':{'role':'user','content':[]}})+'\n')
 put(install,'registry/pauzy.tsv',''); put(install,'registry/plan.tsv','741\t1\t1\t1\tSource-Q\n' if axis=='plan' else '')
 git(install,'init','-q','-b','main'); git(install,'add','registry'); git(install,'commit','-qm','registry'); git(install,'update-ref','refs/remotes/origin/main','HEAD')
 binpath=world/'bin'; binpath.mkdir(); calls=world/'gh-calls'
 put(binpath,'gh',"#!/usr/bin/env python3\nimport json,os,sys\nwith open(os.environ['GH_CALLS'],'a') as f: f.write(json.dumps(sys.argv[1:])+'\\n')\nprint('[]')\n")
 (binpath/'gh').chmod(0o755); env.update(PATH=str(binpath)+':'+ENV.get('PATH','/usr/bin:/bin'),GH_CALLS=str(calls))
 p=dashboard_run(install,world,env)
 if p.returncode: return False
 queries=[json.loads(row) for row in calls.read_text().splitlines()]
 if axis=='repos': return any('example/Station-Q' in q for q in queries) and any('example/Tablet-Q' in q for q in queries) and not any('a3ka/Complior-mob' in q for q in queries)
 if axis=='project-session': return '  mob: ведёт сессия проекта' in p.stdout
 if axis.startswith('back-'):
  # Classification is independent of the project's leadership/idle UI.
  # The separate sessions cell owns that observation and its summary count.
  flows=p.stdout.partition('ПОТОКИ:\n')[2].splitlines()
  harness=[r for r in flows if re.match(r'^  (?:СТОИТ ПОТОК )?харнесс:',r)]
  mob=[r for r in flows if re.match(r'^  (?:СТОИТ ПОТОК )?mob:',r)]
  return (len(harness)==len(mob)==1
          and (harness[0]=='  харнесс: в работе предметов — 1' if axis=='back-legacy-negative' else harness[0].startswith('  СТОИТ ПОТОК харнесс:'))
          and mob[0].startswith('  СТОИТ ПОТОК mob:'))
 return '  mob: в работе предметов — 1' in p.stdout

def dashboard_repositories(install,world,axis):
 # Same basename is conforming: only owner/repo identifies a project's pauses.
 cfg=copy.deepcopy(build.DASH)
 cfg['stationSessions']=[]
 cfg['projects']['mob'].update(repo='one/shared',sessions=[],pr=True)
 cfg['projects']['back'].update(repo='two/shared' if axis=='collision' else 'two/distinct',sessions=[],pr=True)
 dump(world,'dashboard.json',{'opsDashboard':cfg})
 put(install,'registry/pauzy.tsv',''); put(install,'registry/plan.tsv','')
 git(install,'init','-q','-b','main'); git(install,'add','registry'); git(install,'commit','-qm','registry')
 git(install,'update-ref','refs/remotes/origin/main','HEAD')
 now=dt.datetime.now(dt.timezone.utc).isoformat()
 responses={}
 for key,number in (('mob',41),('back',42)):
  repo=cfg['projects'][key]['repo']
  responses['pr:'+repo]=[{'number':number,'headRefName':'wip/741/implementer','title':'subject 741',
                        'statusCheckRollup':[{'conclusion':'SUCCESS'}],'updatedAt':now}]
  responses['repos/'+repo+'/contents/harness.project.json?ref=main']=json.dumps({'workflowPaths':{'registry':'registry'}})
  responses['repos/'+repo+'/contents/registry/pauzy.tsv?ref=main']='741\t2026-01-01\towner\treturn\n' if key=='mob' else ''
 responses['pr:'+cfg['stationRepo']]=[]
 dump(world,'gh-responses.json',responses)
 binpath=world/'bin'; binpath.mkdir()
 put(binpath,'gh',"""#!/usr/bin/env python3
import json,os,sys
with open(os.environ['GH_RESPONSES']) as f: responses=json.load(f)
args=sys.argv[1:]
if args[:2]==['pr','list']:
 print(json.dumps(responses['pr:'+args[args.index('-R')+1]]))
elif args[0]=='api':
 print(responses[args[1]],end='')
else:
 raise RuntimeError('unexpected gh request: '+repr(args))
""")
 (binpath/'gh').chmod(0o755)
 home=world/'home'; home.mkdir()
 env={**ENV,'HOME':str(home),'PATH':str(binpath)+':'+ENV.get('PATH','/usr/bin:/bin'),
      'ORCH_TABLO_CONFIG':str(world/'dashboard.json'),'GH_RESPONSES':str(world/'gh-responses.json')}
 # Independent literal output/summary, fixed before running the consumer.
 paused='  ПАУЗА PR shared#41 (wip/741/implementer): с 2026-01-01, согласовал owner; вернуться: return'
 idle='  СТОИТ 0 мин PR '+('shared' if axis=='collision' else 'distinct')+'#42 (wip/741/implementer): CI зелёный, по нему никто не работает'
 summary='итог: стоит без хода — 4  → сделай следующий шаг по каждой строке СТОИТ до wait'
 p=dashboard_run(install,world,env)
 if p.returncode: raise RuntimeError('DASHBOARD_REPOSITORIES_EXECUTION '+p.stderr)
 rows=p.stdout.splitlines()
 pr_rows=[row for row in rows if re.match(r'^  (?:ПАУЗА PR |СТОИТ .* PR )',row)]
 return pr_rows==[paused,idle] and rows.count(summary)==1

def groups(install,world,axis):
 cfg=copy.deepcopy(build.GROUPS)
 for group,cap in [('harness',1),('mob',2),('back',4)]: cfg[group]={'repo':{'harness':'Station-Q','mob':'Tablet-Q','back':'Service-Q'}[group],'cap':cap}
 if axis.startswith('limit-'): cfg['mob']['cap']=1 if axis=='limit-low' else 4
 if axis=='duplicate': cfg['back']['repo']=cfg['mob']['repo']
 if axis=='cap-zero': cfg['mob']['cap']=0
 if axis=='cap-fractional': cfg['mob']['cap']=1.5
 dump(install,'config/subject-groups.json',cfg)
 if axis=='bad': dump(install,'config/subject-groups.json',{'mob':{'repo':'Tablet-Q','cap':0}})
 mod=load(ROOT/'fixtures/workshop_project/odin_agent_140/probe.py','lock234')
 mod.GIT_ENV={**ENV}; m=mod.Mir(world/'lock')
 argv=['bash',install/build.LOCK,'--uchet','--sostojanie',m.sost,'--zhurnaly',m.zhurnaly,'--repo',m.repo]
 if axis=='cap-fractional':
  m.kontrakt('741'); m.zhurnal('Worker234')
  wt,branch,_=m.worktree('741','https://github.com/example/Tablet-Q.git')
  event={'tasks':[{'agent':'architect','name':'Worker234','isolated':True,'task':f'SUBJECT=741\nWORKTREE={wt}\nBRANCH={branch}'}]}
  dump(world,'event.json',event)
  before=mod.snimok_fajlov(m.sost)
  outcomes=[]
  for args in (argv+['--234-invalid-operation'],
               ['bash',install/build.LOCK,'--sudit',*argv[3:],world/'event.json']):
   p=run(args,install,check=False)
   outcomes.append(p.returncode==1 and p.stdout=='' and p.stderr=='ОТКАЗ: GROUP_CONFIG_INVALID\n'
                   and mod.snimok_fajlov(m.sost)==before and not m.ledg())
  return all(outcomes)
 if axis in ('caps','bad','duplicate','cap-zero'):
  p=run(argv,install,check=False)
  if axis in ('bad','duplicate','cap-zero'): return p.returncode==1 and p.stderr.splitlines()[0]=='ОТКАЗ: GROUP_CONFIG_INVALID' and not p.stdout
  return p.returncode==0 and all(f'GRP\t{g}\t0\t{cfg[g]["cap"]}' in p.stdout.splitlines() for g in cfg)
 group='mob' if axis.startswith('limit-') else axis
 if axis.startswith('limit-'):
  for number in ('730','731'):
   m.kontrakt(number); m.zhurnal('Prior'+number); m.start(number,'Prior'+number,gruppa='mob')
 m.kontrakt('741'); m.zhurnal('Worker234')
 remote_repo='Unlisted-Q' if axis=='unknown' else cfg[group]['repo']
 if axis=='unknown' and remote_repo in {row['repo'] for row in cfg.values()}:
  raise RuntimeError('UNKNOWN_REMOTE_FIXTURE_COLLISION')
 wt,branch,_=m.worktree('741','https://github.com/example/'+remote_repo+'.git')
 event={'tasks':[{'agent':'architect','name':'Worker234','isolated':True,'task':f'SUBJECT=741\nWORKTREE={wt}\nBRANCH={branch}'}]}
 ev=world/'event.json'; ev.write_text(json.dumps(event))
 p=run(['bash',install/build.LOCK,'--sudit','--sostojanie',m.sost,'--zhurnaly',m.zhurnaly,'--repo',m.repo,ev],install,check=False)
 records=[json.loads(l) for l in m.ledger.read_text().splitlines()]
 if axis=='unknown':
  starts=[r for r in records if r.get('t')=='START']
  return p.returncode==0 and len(starts)==1 and starts[0].get('subjectId')=='741' and starts[0].get('group')=='-'
 if axis.startswith('limit-'):
  return p.returncode==0 and ('LIMIT_GRUPPY' in p.stderr)==(axis=='limit-low') and any(r.get('t')=='START' and r.get('subjectId')=='741' for r in records)
 return p.returncode==0 and any(r.get('t')=='START' and r.get('group')==group for r in records)

def state(install,world,axis):
 mod=load(ROOT/'fixtures/workshop_project/proektnaja_raskladka_161/probe.py','state234')
 mod.ROOT=install
 w=mod.World(world,'ProjectQ')
 env={**ENV,**w.env,'HARNESS_PROJECT_LAYER_ROOT':str(w.draft)}
 env.pop('HARNESS_AGENT_STATE_HOME',None); env.pop('XDG_STATE_HOME',None)
 tmp=world/'volatile'; tmp.mkdir(); env['TMPDIR']=str(tmp)
 expected=w.home/'.local/state/dev-harness-agent-state'
 if axis in ('override','recover','live','missing-manifest','inside'):
  expected=world/'persistent Q'; env['HARNESS_AGENT_STATE_HOME']=str(expected)
 if axis=='xdg':
  env['XDG_STATE_HOME']=str(world/'xdg'); expected=world/'xdg/dev-harness-agent-state'
 if axis=='inside':
  env['HARNESS_AGENT_STATE_HOME']=str(w.main/'bad-state')
 before=w.snapshot()
 task=['bash',install/'scripts/make_task.sh','--repo',w.draft,'--role','architect','--kind','task','--contract','761']
 p=run(task,install,env,check=False)
 if axis=='inside': return p.returncode==1 and not p.stdout and w.snapshot()==before
 if p.returncode: return False
 manifests=list(expected.glob('dev-harness-project-state/*/context/761.tsv'))
 if len(manifests)!=1 or w.snapshot()!=before: return False
 saved=manifests[0].read_bytes()
 if axis=='missing-manifest':
  manifests[0].unlink()
 w.mint()
 # Remove transient scratch after a packet, but preserve durable state.
 shutil.rmtree(tmp); tmp.mkdir()
 spawn=['bash',install/'scripts/spawn_agent.sh','--root',w.main,'--nnn','761','--author','architect']
 p=run(spawn,install,env,check=False)
 if axis=='missing-manifest': return p.returncode==1 and 'нет манифеста make_task' in p.stderr and not p.stdout
 if p.returncode: return False
 rows=dict(row.split('=',1) for row in p.stdout.splitlines()); wt=Path(rows['WORKTREE'])
 if not wt.is_relative_to(expected) or not wt.is_dir() or manifests[0].read_bytes()!=saved: return False
 if axis in ('recover','live'):
  old=git(w.main,'rev-parse','refs/heads/wip/761/architect')
  if axis=='recover': shutil.rmtree(wt)
  p=run(spawn+['--recover-missing'],install,env,check=False)
  if axis=='live': return p.returncode==1 and 'RECOVERY_LIVE' in p.stderr and git(w.main,'rev-parse','refs/heads/wip/761/architect')==old
  return p.returncode==0 and wt.is_dir() and git(wt,'rev-parse','HEAD')==old and manifests[0].read_bytes()==saved
 return True

def profile(install,world,axis):
 mod=load(ROOT/'fixtures/workshop_project/proektnaja_raskladka_161/probe.py','profile234')
 w=mod.World(world,'ProfileQ')
 cfg=readjson(w.main,'harness.project.json'); cfg['processEkrany']=copy.deepcopy(build.POLICY); cfg['opsDashboard']=copy.deepcopy(build.DASH)
 dump(w.main,'harness.project.json',cfg)
 p=run(['bash',install/'scripts/profile_resolver.sh','--repo',w.main],install,{**ENV,**w.env,'HARNESS_PROJECT_LAYER_ROOT':str(w.main)},check=False)
 return p.returncode==0 and not any(word in p.stderr for word in ('processEkrany','opsDashboard'))

def marker(install,world,axis):
 # Inspect the real initialization first: never let a legacy subject fall back
 # to a station /tmp pathname. Then exercise actual marker I/O in safe worlds.
 paths={'restart':build.MARKERS[0],'loop':build.MARKERS[1],'peak':build.MARKERS[2]}
 path=paths[axis]; text=(install/path).read_text(); variable='MARKER' if axis=='restart' else 'MARK'
 rows=text.splitlines(); stop=next(i for i,row in enumerate(rows) if row.startswith(variable+'='))
 prefix='\n'.join(rows[:stop+1])+'\nprintf "%s\\n" "$'+variable+'"\n'
 script=world/'initialization.sh'; script.write_text(prefix)
 env={**ENV,'HOME':str(world),'ORCH_RESTART_MARKER':str(world/'new-marker'),'ORCH_MARK':str(world/'obsolete-bait'),'ORCH_ENV':str(world/'absent'),'ORCH_CONF':str(world/'absent'),'ORCH_PEAK_TEST':'1','ORCH_UHOME':str(world)}
 p=run(['bash',script],install,env,check=False)
 if p.returncode!=0 or p.stdout.splitlines()!=[str(world/'new-marker')]: return False
 if axis=='loop':
  fixture=ROOT/'fixtures/ops_server/orch_loop_997'
  local=world/'loop-fixture'; local.mkdir()
  for name in ('probe.py','backend.py'):
   put(local,name,(fixture/name).read_text().replace('ORCH_MARK','ORCH_RESTART_MARKER'))
  module=load(local/'probe.py','loop234')
  previous=tempfile.tempdir; tempfile.tempdir=str(world)
  try: result=module.run_case(text,'marker_removed')
  finally: tempfile.tempdir=previous
  RAW.append({'operation':'loop-marker-effect','result':result})
  if any(e.startswith('SETUP_') or e in ('TIMEOUT','INVALID_TOOL_CALL') for e in result['errors']): raise RuntimeError('LOOP_WORLD_INVALID '+repr(result))
  return not result['errors']
 if axis=='peak':
  repo=world/'repo'; repo.mkdir(); git(repo,'init','-q','-b','main')
  put(repo,'HANDOFF.md','## ГДЕ МЫ\nfixture 234\n')
  git(repo,'add','HANDOFF.md'); git(repo,'commit','-qm','handoff')
  origin=world/'origin.git'; git(repo,'init','-q','--bare',str(origin))
  git(repo,'remote','add','origin',str(origin)); git(repo,'push','-q','-u','origin','main')
  put(world,'sess/Lead.jsonl',json.dumps({'message':{'usage':{'input':650000,'cacheRead':0,'cacheWrite':0}}})+'\n')
  put(world,'test/omp-pids','424242\n')
  env.update(ORCH_USER='nobody',ORCH_UHOME=str(world),ORCH_REPO=str(repo),ORCH_PEAK_TEST=str(world/'test'),ORCH_SESS_GLOB=str(world/'sess/*.jsonl'),ORCH_STATE=str(world/'peak-state'),ORCH_LOG=str(world/'peak.log'),ORCH_REPORT=str(world/'report'),ORCH_LOOP_STOP=str(world/'stop'),ORCH_PEAK_GRACE='0',ORCH_PEAK_POLL='1',ORCH_HARD_GRACE='0',ORCH_HARD_POLL='1')
  if os.geteuid()==0:
   lib=world/'lib_session.sh'; lib.write_text((install/'scripts/lib_session.sh').read_text()); lib.chmod(0o644)
   import hashlib
   Path(str(lib)+'.sha256').write_text(hashlib.sha256(lib.read_bytes()).hexdigest()+'\n')
   env['OPS_SERVER_LIB_DST']=str(lib)
  p=run(['bash',install/path,'ctx'],install,env,check=False)
  return p.returncode==0 and (world/'new-marker').exists() and not (world/'obsolete-bait').exists()
 # Only the unrelated leak detector is controlled; the subject is the complete
 # restart door, including identity, live agents, Git, trace, GC and final writes.
 put(install,'scripts/check_no_leak.sh','#!/usr/bin/env bash\nexit 0\n')
 put(install,'HANDOFF.md','## ГДЕ МЫ\nfixture 234\n')
 git(install,'init','-q','-b','main'); git(install,'add','-A'); git(install,'commit','-qm','handoff')
 git(install,'update-ref','refs/remotes/origin/main','HEAD')
 put(world,'trace','2000-01-01T00:00:00+00:00\n'); (world/'sessions').mkdir()
 env.update(ORCH_SESSION_START=str(world/'trace'),ORCH_SESS_DIR=str(world/'sessions'))
 p=run(['bash',install/path,'--as','architect'],install,env,check=False)
 return p.returncode==0 and p.stdout.splitlines()==['ПЕРЕЗАПУСК: маркер поставлен'] and (world/'new-marker').exists() and not (world/'obsolete-bait').exists()

CELLS={**{'screen-'+a:('screen',a) for a in ('model','family','remote','ssh','scp','foreign','oldmodel','missing','badblob','ordinary')}, **{'dashboard-'+a:('dashboard',a) for a in ('tokens','repos','project-session','plan','default-file','back-tokens','back-renamed','back-legacy-negative')}, **{'groups-'+a:('groups',a) for a in ('caps','harness','mob','back','bad','duplicate','limit-low','limit-high')}, **{'state-'+a:('state',a) for a in ('default','xdg','override','recover','live','missing-manifest','inside')}, **{'marker-'+a:('marker',a) for a in ('restart','loop','peak')}}
CELLS['profile-schema']=('profile','schema')
CELLS['back-sessions-absent']=('dashboard_sessions','back')
CELLS['cap-zero']=('groups','cap-zero')
CELLS['short-profile-name']=('dashboard_short_profile','repo')
CELLS['dashboard-repo-collision']=('dashboard_repositories','collision')
CELLS['dashboard-repo-distinct']=('dashboard_repositories','distinct')
CELLS['cap-fractional']=('groups','cap-fractional')
CELLS.update({'dashboard-checkout-'+axis:('dashboard_checkout',axis) for axis in ('flat','nested','neighbor','absent')})
CELLS['groups-unknown']=('groups','unknown')
# Each entry is a separate assertion on an observable divergent input (Н-39).
MUTANTS={
 'unregistered-profile':(('scripts/profile_resolver.sh',build.PROFILE_SCHEMA,''),['profile-schema']),
 'fixed-screen-model':((build.HOOK,'model:models[p.modelFamily]',"model:'openai-codex/gpt-6.1-sol'"),['screen-model','screen-family']),
 'fixed-screen-remote':((build.HOOK,'policy.remotes.includes(remote)',"['https://github.com/a3ka/Complior-mob.git'].includes(remote)"),['screen-remote']),
 'fixed-screen-path':((build.HOOK,"git('ls-tree', object, '--', policy.policyPath)","git('ls-tree', object, '--', 'docs/context/OWNER-DECISIONS-F0.md')"),['screen-remote']),
 'fixed-screen-blob':((build.HOOK,'${policy.policyBlob}', '${"215246a1f0ddbe374797bc845dc8c5ea5aa65ff0"}'),['screen-remote']),
 'fixed-cap':((build.LOCK,'CAP_MOB="$(jq -r \'.mob.cap\' "$_groups_file")"','CAP_MOB=3'),['groups-caps','groups-limit-low']),
 'fixed-project':((build.LOCK,'GRP_MOB_REPO="$(jq -r \'.mob.repo\' "$_groups_file")"',"GRP_MOB_REPO='Complior-mob'"),['groups-mob']),
 'duplicate-groups':((build.LOCK,'and ([.[].repo]|unique|length)==3 ',' '),['groups-duplicate']),
 'zero-cap':((build.LOCK,'and .cap>=1 ',''),['cap-zero']),
 'fractional-cap':((build.LOCK,'and .cap==(.cap|floor) ',''),['cap-fractional']),
 'unknown-as-harness':((build.LOCK,"printf '-'","printf 'harness'"),['groups-unknown']),
 'empty-checkout-back-sessions':(('harness.project.json',',\n'.join('          '+json.dumps(p) for p in build.DASH['projects']['back']['sessions']),''),['dashboard-checkout-flat','dashboard-checkout-nested']),
 'basename-dashboard-index':([
  (build.TABLO,"prs.append((repo, p['number']","prs.append((repo.split('/')[1], p['number']"),
  (build.TABLO,"p[0] == _repo for p in prs","p[0] == _repo.split('/')[1] for p in prs"),
  (build.TABLO,'pauzy_pr[_repo] = pauzy_parse(','pauzy_pr[_repo.split(\'/\')[1]] = pauzy_parse('),
 ],['dashboard-repo-collision']),
 'phantom-back-session':((build.TABLO,"for s in ('бэкенд', 'харнесс', 'mob'):", "print(f\"  бэкенд: ведёт сессия проекта {CONFIG['projects']['back']['repo']}\")\nfor s in ('харнесс', 'mob'):"),['back-sessions-absent']),
 'fixed-back-label':((build.TABLO,"CONFIG['projects'][key]['repo']","'a3ka/Complior-back'"),['back-sessions-absent']),
 'full-profile-name':((build.TABLO,"short_repo(CONFIG['projects'][key]['repo'])","CONFIG['projects'][key]['repo']"),['short-profile-name']),
 'owner-profile-name':((build.TABLO,"short_repo(CONFIG['projects'][key]['repo'])","CONFIG['projects'][key]['repo'].split('/')[0]"),['short-profile-name']),
 'literal-profile-name':((build.TABLO,"short_repo(CONFIG['projects'][key]['repo'])","'Complior-mob'"),['short-profile-name']),
 'fixed-dashboard-tokens':((build.TABLO,"tokens('mob', txt)","txt.count('Complior-mob')"),['dashboard-tokens']),
 'fixed-dashboard-back':((build.TABLO,"tokens('back', txt)","txt.count('Complior-back')"),['dashboard-back-tokens','dashboard-back-renamed','dashboard-back-legacy-negative']),
 'fixed-dashboard-probe-back':((build.TABLO,"tokens('back', txt)","txt.count('Service-Q')"),['dashboard-back-renamed']),
 'fixed-dashboard-pr':((build.TABLO,"p['repo'] for p in CONFIG['projects'].values() if p['pr']","'a3ka/Complior-mob' for p in CONFIG['projects'].values() if p['pr']"),['dashboard-repos']),
 'tmp-state':(('scripts/lib_agent_state.sh','${HARNESS_AGENT_STATE_HOME:-${XDG_STATE_HOME:-$HOME/.local/state}/dev-harness-agent-state}','${TMPDIR:-/tmp}'),['state-default','state-override']),
 'no-recovery':(('scripts/spawn_agent.sh','if [ "$recover" = 1 ]; then\n  [ "$branch_exists" = 1 ]','if [ "$recover" = never ]; then\n  [ "$branch_exists" = 1 ]'),['state-recover']),
 'legacy-loop':((build.MARKERS[1],'${ORCH_RESTART_MARKER:-','${ORCH_MARK:-'),['marker-loop']),
 'legacy-peak':((build.MARKERS[2],'${ORCH_RESTART_MARKER:-','${ORCH_MARK:-'),['marker-peak'])}

def execute(source,model,selected,mutation=None):
 results={}
 tmpbase=ROOT/'tmp/j'; tmpbase.mkdir(parents=True,exist_ok=True)
 with tempfile.TemporaryDirectory(prefix='vynos234-',dir=tmpbase) as directory:
  base=Path(directory)
  for name in selected:
   world=base/name; world.mkdir(); install=world/'install'; install.mkdir()
   build.installation(install,source,model,mutation)
   kind,axis=CELLS[name]
   try: ok=globals()[kind](install,world,axis)
   except Exception as error:
    # Malformed process output, timeout and environment failures never kill a stab.
    raise RuntimeError(name+': '+str(error)) from error
   results[name]=ok; print(('OK ' if ok else 'RED ')+name,flush=True)
 return results

def main():
 ap=argparse.ArgumentParser(); g=ap.add_mutually_exclusive_group(); g.add_argument('--repo',type=Path); g.add_argument('--model',action='store_true'); g.add_argument('--stabs',action='store_true'); g.add_argument('--catalog',action='store_true'); ap.add_argument('--cell',choices=CELLS)
 a=ap.parse_args()
 if a.catalog:
  import audit_source
  audit_source.validate(catalog=readjson(HERE,'source.json')['audit'])
  if not CELLS or not MUTANTS or any(not cases or any(c not in CELLS for c in cases) for _,cases in MUTANTS.values()): return 2
  print(json.dumps({'cells':CELLS,'mutants':MUTANTS},ensure_ascii=False,indent=2)); return 0
 selected=[a.cell] if a.cell else list(CELLS)
 if a.stabs:
  control=execute(ROOT,True,list(CELLS))
  if not all(control.values()): print('REFERENCE_RED'); return 2
  live=0
  for name,(mutation,cases) in MUTANTS.items():
   for case in cases:
    results=execute(ROOT,True,[case],mutation)
    caught=not results[case]; print('LINK',name,case,'RED' if caught else 'ALIVE',flush=True); live+=not caught
  print('STABY',len(MUTANTS),'SVJAZI',sum(len(c) for _,c in MUTANTS.values()),'ZHIVYH',live); return 1 if live else 0
 results=execute((a.repo or ROOT).resolve(),a.model,selected)
 print('KLETKI',len(results),'KRASNYH',sum(not x for x in results.values()))
 return 0 if all(results.values()) else 1
if __name__=='__main__':
 try: rc=main()
 except Exception as error: print('NOT_IMPLEMENTED:',error,file=sys.stderr); rc=2
 out=ROOT/'tmp/j/234-raw.json'; out.parent.mkdir(parents=True,exist_ok=True); out.write_text(json.dumps({'rc':rc,'commands':RAW},ensure_ascii=False,indent=2))
 sys.exit(rc)
