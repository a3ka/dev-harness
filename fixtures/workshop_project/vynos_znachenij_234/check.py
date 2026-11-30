#!/usr/bin/env python3
"""234 canonical format checks, not a replacement parser for Bash or JSON."""
import sys
sys.dont_write_bytecode = True
import json
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import jsonschema
import build
import probe
import audit_source
HERE=Path(__file__).resolve().parent
ROOT=build.ROOT
STRING={'type':'string','minLength':1}
STRINGS={'type':'array','items':STRING}
GROUP={'type':'object','additionalProperties':False,'required':['repo','cap'],'properties':{'repo':{'type':'string','pattern':'^[A-Za-z0-9_.-]+$'},'cap':{'type':'integer','minimum':1}}}
SCHEMA={'$schema':'https://json-schema.org/draft/2020-12/schema','type':'object','additionalProperties':False,'required':['processEkrany','opsDashboard','groups'],'properties':{
 'processEkrany':{'type':'object','additionalProperties':False,'required':['remotes','policyPath','policyBlob','modelFamily'],'properties':{'remotes':{'type':'array','minItems':1,'uniqueItems':True,'items':STRING},'policyPath':{'type':'string','pattern':r'^(?!/)(?!.*(?:^|/)\.\.(?:/|$))[^\t\r\n]+$'},'policyBlob':{'type':'string','pattern':'^[0-9a-f]{40}$'},'modelFamily':STRING}},
 'groups':{'type':'object','additionalProperties':False,'required':['harness','mob','back'],'properties':{g:GROUP for g in ('harness','mob','back')}},
 'opsDashboard':{'type':'object','additionalProperties':False,'required':['stationRepo','stationSessions','projects'],'properties':{'stationRepo':STRING,'stationSessions':STRINGS,'projects':{'type':'object','additionalProperties':False,'required':['mob','back'],'properties':{g:{'type':'object','additionalProperties':False,'required':['repo','tokens','sessions','pr'],'properties':{'repo':STRING,'tokens':{'type':'array','minItems':1,'items':STRING},'sessions':STRINGS,'pr':{'type':'boolean'}}} for g in ('mob','back')}}}}}}

def main():
 canonical={'processEkrany':build.POLICY,'opsDashboard':build.DASH,'groups':build.GROUPS}
 jsonschema.Draft202012Validator.check_schema(SCHEMA)
 jsonschema.validate(canonical,SCHEMA)
 equivalent=json.loads(json.dumps(canonical,sort_keys=True))
 jsonschema.validate(equivalent,SCHEMA)
 source={'base':build.BASE,'audit':audit_source.validate(),'cells':probe.CELLS,'mutants':probe.MUTANTS}
 if json.loads((HERE/'source.json').read_text())!=json.loads(json.dumps(source)): raise RuntimeError('CATALOG_DRIFT')
 expected=''.join(f'{name}\t{cell}\n' for name,(_,cells) in probe.MUTANTS.items() for cell in cells)
 if (HERE/'stabs.tsv').read_text()!=expected: raise RuntimeError('LINK_CATALOG_DRIFT')
 for file in HERE.glob('*.py'): compile(file.read_text(),str(file),'exec')
 shellcheck=os.environ.get('VALIDATE_STD_SHELLCHECK') or shutil.which('shellcheck') or '/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck'
 runner=HERE/'red_vynos_znachenij_234.sh'
 subprocess.run(['bash','-n',str(runner)],check=True)
 subprocess.run([shellcheck,str(runner)],check=True)
 (ROOT/'tmp').mkdir(exist_ok=True)
 with tempfile.TemporaryDirectory(prefix='format234-',dir=ROOT/'tmp') as tmp:
  installation=Path(tmp)
  build.installation(installation,ROOT,True)
  for path in (build.LOCK,*build.STATE,*build.MARKERS,'scripts/lib_agent_state.sh'):
   subprocess.run(['bash','-n',str(installation/path)],check=True)
  compile((installation/build.TABLO).read_text(),str(installation/build.TABLO),'exec')
  subprocess.run(['node','--check',str(installation/build.HOOK)],check=True)
 print('FORMAT 0 CATALOG 0 CELLS',len(probe.CELLS),'STABS',len(probe.MUTANTS),'LINKS',sum(len(c) for _,c in probe.MUTANTS.values()))
 return 0
if __name__=='__main__':
 try: raise SystemExit(main())
 except (OSError,RuntimeError,subprocess.CalledProcessError,jsonschema.ValidationError) as e:
  print('NOT_IMPLEMENTED:',e); raise SystemExit(2)
