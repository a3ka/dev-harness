#!/usr/bin/env python3
"""Materialize machine catalogs from code and live frozen Git blobs, before judging."""
import hashlib
import json
import argparse
from pathlib import Path
import context
import probe
import audit_source
ROOT=probe.ROOT
HERE=Path(__file__).resolve().parent
# Re-located code literals; audit_source separately accounts for every audit line.
AUDIT={
 '.omp/extensions/spawn-guard.ts':['openai-codex/gpt-6.1-sol','https://github.com/a3ka/Complior-mob.git','ssh://git@github.com/a3ka/Complior-mob.git','git@github.com:a3ka/Complior-mob.git','docs/context/OWNER-DECISIONS-F0.md','215246a1f0ddbe374797bc845dc8c5ea5aa65ff0','timeout: 5000'],
 'ops/server/user/orch-tablo':['/home/harness/.local/state/dev-harness-sessions/','--home-harness-dev-harness--','complior-mob','--home-harness-projects-Complior-mob--',"'a3ka/dev-harness'","'a3ka/Complior-mob'","txt.count('Complior-mob')","txt.count('Complior-back')","t.count('Complior-mob')","t.count('Complior-back')",'registry/pauzy.tsv'],
 'scripts/zamok_predmeta.sh':['CAP_HARNESS=3','CAP_MOB=3','CAP_BACK=3',"GRP_MOB_REPO='Complior-mob'","GRP_BACK_REPO='Complior-back'",'base="${url##*/}"','cap="$CAP_HARNESS"','cap="$CAP_MOB"','cap="$CAP_BACK"'],
 'scripts/spawn_agent.sh':['${TMPDIR:-/tmp}','dev-harness-project-state/$PROJECT_STATE_KEY','PROJECT_STATE_DIR/context','PROJECT_STATE_BASE/dev-harness-worktrees/','$ROOT/.omp/context/$p.tsv','повторный спавн запрещён'],
 'scripts/make_task.sh':['${TMPDIR:-/tmp}','dev-harness-project-state/$PROJECT_STATE_KEY','PROJECT_STATE_DIR/context','$_man_dir/$_man_num.tsv'],
 'scripts/orch_restart.sh':['${ORCH_RESTART_MARKER:-/tmp/dev-harness-verify/orch-restart}','${ORCH_SESSION_START:-/tmp/dev-harness-verify/orch-session-start}'],
 'ops/server/user/orch-loop':['${ORCH_MARK:-/tmp/dev-harness-verify/orch-restart}','${ORCH_GRACE:-20}','${ORCH_MIN_LIFE:-120}','${ORCH_EARLY_WAIT:-60}','${ORCH_EARLY_MAX:-3}','${ORCH_MEM_MAX:-32G}','odelixhq'],
 'ops/server/root/orch-peak':['${ORCH_MARK:-/tmp/dev-harness-verify/orch-restart}','${ORCH_PEAK_GRACE:-900}','${ORCH_PEAK_POLL:-60}','${ORCH_CTX_SOFT:-500000}','${ORCH_CTX_HARD:-600000}','${ORCH_IDLE:-1800}','${ORCH_IDLE_MAX:-3}','${ORCH_SUB_LIVE:-300}','${ORCH_HARD_GRACE:-1800}','${ORCH_HARD_POLL:-60}','/var/lib/orch-peak','--home-harness-dev-harness--'],
 'scripts/overlay.sh':['anthropic|openai-codex'],
 'scripts/connect_project.sh':['ZAI_API_KEY|MINIMAX_API_KEY'],
 'scripts/check_architecture_pin.sh':['a3ka/CompliorOS-architecture'],
 'scripts/merge_architecture_pr.sh':['a3ka/CompliorOS-architecture'],
 'scripts/gitw':['ssh://git@github.com/a3ka/dev-harness.git'],
 'scripts/lib_session.sh':['--home-harness-dev-harness--'],
 'ops/server/install.sh':['/var/lib/orch-agent','/var/lib/ci-artifacts','/var/lib/ci-runner','ORCH_USER=%s','ORCH_REPO=%s','ORCH_SESS_GLOB=%s'],
 'ops/server/root/gh-runner-complior-tmpdir.conf':['/var/lib/ci-runner/tmp1'],
 'ops/server/root/gh-runner-complior-ci-artifacts.conf':['/var/lib/ci-artifacts/Complior-mob'],
 'config/metering.json':['8765','127.0.0.1:9999'],
 'scripts/check_ci_gate.sh':['https://api.github.com/repos/'],
 'scripts/ci_klass.sh':['GITHUB_API_URL','https://api.github.com/repos/'],
 '.omp/extensions/wait-guard.ts':['DEFAULT_MIN = 8','TIMEOUT_MS = 20000','MAX_BUFFER = 8 * 1024 * 1024'],
 'scripts/check_sdacha.sh':['TIMEOUT_SEK="${TIMEOUT_SEK:-300}"','BUDZHET_SEK="${BUDZHET_SEK:-900}"'],
 '.omp/extensions/path-guard.ts':["process.env.TMPDIR || '/tmp'"],
 'scripts/check_metering.sh':['PORT="0"'],
 'scripts/check_approval.sh':['http://check-approval.invalid'],
 'ops/server/root/systemd/run-ops093-ci.sh':['/tmp/dev-harness-verify','/var/lib/orch-peak','/var/lib/ci093-agent'],
 'ops/server/README.md':['/root/','consultant-','8770','8771']}

def catalog():
 (HERE/'source.json').write_text(json.dumps({'base':probe.build.BASE,'audit':audit_source.snapshot(),'cells':probe.CELLS,'mutants':probe.MUTANTS},ensure_ascii=False,indent=2)+'\n')
 (HERE/'stabs.tsv').write_text(''.join(f'{name}\t{cell}\n' for name,(_,cells) in probe.MUTANTS.items() for cell in cells))
 print('CELLS',len(probe.CELLS),'STABS',len(probe.MUTANTS),'LINKS',sum(len(c) for _,c in probe.MUTANTS.values()))

def main():
 ap=argparse.ArgumentParser(); ap.add_argument('--catalog-only',action='store_true'); a=ap.parse_args()
 if a.catalog_only:
  catalog()
  return
 rows=[]
 for path,needles in AUDIT.items():
  data=(ROOT/path).read_bytes(); lines=data.decode().splitlines()
  for needle in needles:
   matches=[{'line':i,'text':line} for i,line in enumerate(lines,1) if needle in line]
   rows.append({'path':path,'sha256':hashlib.sha256(data).hexdigest(),'literal':needle,'matches':matches,'status':'found' if matches else 'drift-not-found'})
 declarations,evidence=context.collect()
 (HERE/'audit.json').write_text(json.dumps(rows,ensure_ascii=False,indent=2)+'\n')
 (HERE/'frozen.json').write_text(json.dumps(evidence,ensure_ascii=False,indent=2)+'\n')
 (HERE/'intersections.txt').write_text('\n'.join(declarations)+'\n')
 catalog()
 print('AUDIT',len(rows),'FOUND',sum(bool(r['matches']) for r in rows),'DRIFT',[r['path']+': '+r['literal'] for r in rows if not r['matches']])
 print('CELLS',len(probe.CELLS),'STABS',len(probe.MUTANTS),'LINKS',sum(len(c) for _,c in probe.MUTANTS.values()),'INTERSECTIONS',len(declarations))
 for e in evidence:
  if e['tag'].split('/')[2] in ('018','023','072','085','090','095','140','157','161','167','208','211','229','997'):
   print(e['tag'],e['commit'],e['path'])
   for l in e['obligations']:
    if not l['text'].startswith('ПЕРЕСЕЧЕНИЕ ') and any(t in l['text'] for t in ('TMPDIR','ORCH_MARK','ORCH_RESTART_MARKER','POLICY','3/3/3')): print(str(l['line'])+': '+l['text'])
if __name__=='__main__': main()
