#!/usr/bin/env python3
"""Save raw commands, outputs and rc; never turn a failure into a success marker."""
import json
import os
import subprocess
import time
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
BAT='fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh'
CONTRACT='contracts/234-vynos-zashityh-znachenij.md'
COMMANDS=[('Model',['bash',BAT,'--model'],0),('Stabs',['bash',BAT,'--stabs'],0),('Catalog',['bash',BAT,'--catalog'],0),('Format',['python3','-B',str(HERE/'check.py')],0),('Repo-before',['bash',BAT,'--repo','.'],1),('Precision',['bash','scripts/check_precision_gate.sh','.',CONTRACT],0),('Wiring',['bash','scripts/check_provodka.sh','--grammar','.',CONTRACT],0)]

def main():
 records=[]; failures=[]
 for name,argv,expected in COMMANDS:
  start=time.monotonic()
  p=subprocess.run(argv,cwd=ROOT,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'},capture_output=True,text=True,timeout=240)
  records.append({'name':name,'argv':argv,'expected':expected,'rc':p.returncode,'seconds':round(time.monotonic()-start,3),'stdout':p.stdout,'stderr':p.stderr})
  print(name,'rc',p.returncode,'expected',expected,flush=True)
  if p.returncode!=expected: failures.append(name); print(p.stdout,p.stderr,flush=True)
 (HERE/'results.json').write_text(json.dumps(records,ensure_ascii=False,indent=2)+'\n')
 print('OBSERVED',len(records),'MISMATCHES',len(failures))
 return int(bool(failures))
if __name__=='__main__': raise SystemExit(main())
