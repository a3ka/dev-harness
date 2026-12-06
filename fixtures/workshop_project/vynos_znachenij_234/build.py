#!/usr/bin/env python3
"""234 reference: narrow overlay over the actual baseline, not replacement doors.
Only disposable installations receive these changes. Production stays untouched.
"""
import json
import shutil
import subprocess
from pathlib import Path
ROOT = Path(__file__).resolve().parents[3]
BASE = '369ab0e1e84f14a6b510d7aadbde468b66900756'
HOOK = '.omp/extensions/spawn-guard.ts'
TABLO = 'ops/server/user/orch-tablo'
LOCK = 'scripts/zamok_predmeta.sh'
STATE = ('scripts/make_task.sh','scripts/spawn_agent.sh')
MARKERS = ('scripts/orch_restart.sh','ops/server/user/orch-loop','ops/server/root/orch-peak')
POLICY = {'remotes':['https://github.com/a3ka/Complior-mob.git','ssh://git@github.com/a3ka/Complior-mob.git','git@github.com:a3ka/Complior-mob.git'], 'policyPath':'docs/context/OWNER-DECISIONS-F0.md','policyBlob':'215246a1f0ddbe374797bc845dc8c5ea5aa65ff0','modelFamily':'gpt-sol'}
GROUPS = {'harness':{'repo':'dev-harness','cap':3},'mob':{'repo':'Complior-mob','cap':3},'back':{'repo':'Complior-back','cap':3}}
DASH = {'stationRepo':'a3ka/dev-harness','stationSessions':['${HOME}/.local/state/dev-harness-sessions/*/zones/dev/.omp/profiles/dev/agent/sessions/--home-harness-dev-harness--/*/*.jsonl'], 'projects':{'mob':{'repo':'a3ka/Complior-mob','tokens':['Complior-mob','Слот 2'],'sessions':['${HOME}/.local/state/dev-harness-projects/complior-mob/home/.omp/profiles/dev/agent/sessions/--home-harness-projects-Complior-mob--/*.jsonl','${HOME}/.local/state/dev-harness-projects/complior-mob/home/.omp/profiles/dev/agent/sessions/--home-harness-projects-Complior-mob--/*/*.jsonl'],'pr':True},'back':{'repo':'a3ka/Complior-back','tokens':['Complior-back','back','beka'],'sessions':['${HOME}/.local/state/dev-harness-projects/complior-back/home/.omp/profiles/dev/agent/sessions/--home-harness-projects-Complior-back--/*.jsonl','${HOME}/.local/state/dev-harness-projects/complior-back/home/.omp/profiles/dev/agent/sessions/--home-harness-projects-Complior-back--/*/*.jsonl'],'pr':False}}}

def schema_rows(obj, prefix='repo'):
 rows=[]
 for key,value in obj.items():
  path=prefix+':'+key
  rows.append('  '+path+':optional\n')
  if isinstance(value,dict): rows.extend(schema_rows(value,path))
 return rows
PROFILE_SCHEMA=''.join(schema_rows({'processEkrany':POLICY,'opsDashboard':DASH}))

def replace(text, old, new):
 if text.count(old)!=1: raise RuntimeError('REFERENCE_ANCHOR_CARDINALITY '+repr(old))
 return text.replace(old,new)

def put(root,path,text):
 p=root/path; p.parent.mkdir(parents=True,exist_ok=True); p.write_text(text)

def baseline(path):
 return subprocess.run(['git','-C',str(ROOT),'show',BASE+':'+path],check=True,capture_output=True,text=True).stdout

def installation(dest, source=None, model=False, mutation=None):
 # Real dependencies, no fake profile resolver, Git, make_task or spawn_agent.
 source = source or ROOT
 for name in ('scripts','config'):
  shutil.copytree(source/name,dest/name,dirs_exist_ok=True)
 for path in (HOOK,TABLO,*MARKERS,'harness.project.json'):
  put(dest,path,(source/path).read_text())
 if not model: return
 for path in (HOOK,TABLO,LOCK,*STATE,*MARKERS,'scripts/profile_resolver.sh'): put(dest,path,baseline(path))
 text=(dest/HOOK).read_text()
 start=text.index("const EK_REMOTE =")
 end=text.index('\ntype EkranyDecision',start)
 text=text[:start]+'''function ekPolicy(): {remotes:string[]; policyPath:string; policyBlob:string; model:string} {
  const cfg = JSON.parse(readFileSync(join(HERE, '..', '..', 'harness.project.json'), 'utf8'));
  const p = cfg.processEkrany;
  const models = JSON.parse(readFileSync(CFG_PATH, 'utf8')).models;
  if (!p || !Array.isArray(p.remotes) || p.remotes.length === 0 ||
      p.remotes.some((v:unknown)=>typeof v !== 'string' || v.length === 0) ||
      typeof p.policyPath !== 'string' || !/^(?!\\/)(?!.*(?:^|\\/)\\.\\.(?:\\/|$))[^\\t\\r\\n]+$/.test(p.policyPath) ||
      !/^[0-9a-f]{40}$/.test(p.policyBlob) || typeof p.modelFamily !== 'string' ||
      typeof models[p.modelFamily] !== 'string' || !models[p.modelFamily]) throw Error('processEkrany config');
  return {...p, model:models[p.modelFamily]};
}
''' + text[end:]
 text=replace(text,"  if (requested.length === 0) return { kind: 'ordinary' };", "  if (requested.length === 0) return { kind: 'ordinary' };\n  let policy: ReturnType<typeof ekPolicy>;\n  try { policy = ekPolicy(); } catch { return {kind:'block',reason:'ОТКАЗ: PROCESS_EKRANY_CONFIG'}; }")
 for old,new in [('EK_MODEL','policy.model'),('[EK_REMOTE, EK_REMOTE_SSH, EK_REMOTE_SCP]','policy.remotes'),('EK_POLICY_PATH','policy.policyPath'),('EK_POLICY_BLOB','policy.policyBlob')]: text=text.replace(old,new)
 put(dest,HOOK,text)
 profile=json.loads((dest/'harness.project.json').read_text()); profile['processEkrany']=POLICY; profile['opsDashboard']=DASH
 put(dest,'harness.project.json',json.dumps(profile,ensure_ascii=False,indent=2)+'\n')
 text=(dest/'scripts/profile_resolver.sh').read_text()
 text=replace(text,"SCHEMA_LEVELS='\n","SCHEMA_LEVELS='\n"+PROFILE_SCHEMA)
 text=replace(text,'local known_branches="projectLayer workflowPaths commands git ci barriers contextPack sourceCanon hooks pack"','local known_branches="projectLayer workflowPaths commands git ci barriers contextPack sourceCanon hooks pack processEkrany opsDashboard opsDashboard.projects opsDashboard.projects.mob opsDashboard.projects.back"')
 put(dest,'scripts/profile_resolver.sh',text)
 # Literal group IDs are the format; repo names and caps are data.
 put(dest,'config/subject-groups.json',json.dumps(GROUPS,indent=2)+'\n')
 text=(dest/LOCK).read_text()
 block='''_groups_file="$(dirname "${BASH_SOURCE[0]}")/../config/subject-groups.json"
if ! jq -e 'type == "object" and (keys|sort)==["back","harness","mob"] and ([.[].repo]|unique|length)==3 and all(.[]; type=="object" and (keys|sort)==["cap","repo"] and (.cap|type)=="number" and .cap>=1 and .cap==(.cap|floor) and (.repo|type)=="string" and (.repo|test("^[A-Za-z0-9_.-]+$")))' "$_groups_file" >/dev/null 2>&1; then
  printf 'ОТКАЗ: GROUP_CONFIG_INVALID\\n' >&2; exit 1
fi
CAP_HARNESS="$(jq -r '.harness.cap' "$_groups_file")"
CAP_MOB="$(jq -r '.mob.cap' "$_groups_file")"
CAP_BACK="$(jq -r '.back.cap' "$_groups_file")"
GRP_HARNESS_REPO="$(jq -r '.harness.repo' "$_groups_file")"
GRP_MOB_REPO="$(jq -r '.mob.repo' "$_groups_file")"
GRP_BACK_REPO="$(jq -r '.back.repo' "$_groups_file")"
'''
 text=replace(text,'CAP_HARNESS=3\nCAP_MOB=3\nCAP_BACK=3\n',block)
 text=replace(text,"GRP_MOB_REPO='Complior-mob'\nGRP_BACK_REPO='Complior-back'\n",'')
 text=replace(text,"[ \"$base\" = 'dev-harness' ]",'[ "$base" = "$GRP_HARNESS_REPO" ]')
 put(dest,LOCK,text)
 # State root is selected once per caller by the same shell primitive.
 state_body='''agent_state_base() {
  printf '%s' "${HARNESS_AGENT_STATE_HOME:-${XDG_STATE_HOME:-$HOME/.local/state}/dev-harness-agent-state}"
}
'''
 put(dest,'scripts/lib_agent_state.sh','#!/usr/bin/env bash\n# НЕ БАРЬЕР: единый источник размещения рабочего состояния (234).\n'+state_body)
 for path in STATE:
  text=(dest/path).read_text()
  anchor='  local base="${TMPDIR:-/tmp}" canon\n  [ -d "$base" ] || return 1\n  canon="$(cd "$base" 2>/dev/null && pwd -P 2>/dev/null)" || return 1'
  repl='''  local base canon
  base="$(agent_state_base)"
  canon="$(_state_path_canonical "$base")" || return 1
  _state_base_is_safe "$root" "$canon" || return 1
  mkdir -p "$canon" || return 1
  canon="$(cd "$canon" 2>/dev/null && pwd -P 2>/dev/null)" || return 1'''
  text=replace(text,anchor,repl)
  text=replace(text,'_state_base_canonical() {', '. "$(dirname "${BASH_SOURCE[0]}")/lib_agent_state.sh"\n_state_base_canonical() {')
  put(dest,path,text)
 # Recovery is explicit, not an implicit retry of an existing/live worktree.
 path='scripts/spawn_agent.sh'; text=(dest/path).read_text()
 text=replace(text,'root_arg=""','root_arg=""\nrecover=0')
 text=replace(text,'    --root)   root_arg="${2:?}"; shift 2 ;;','    --root)   root_arg="${2:?}"; shift 2 ;;\n    --recover-missing) recover=1; shift ;;')
 text=replace(text,'if "$GIT_BIN" -C "$ROOT" show-ref --verify --quiet "refs/heads/$branch"; then','branch_exists=0\nif "$GIT_BIN" -C "$ROOT" show-ref --verify --quiet "refs/heads/$branch"; then\n  branch_exists=1\n  if [ "$recover" = 0 ]; then')
 text=replace(text,'  printf \'ОТКАЗ: ветка %s уже существует — повторный спавн запрещён\\n\' "$branch" >&2\n  exit 1\nfi','  printf \'ОТКАЗ: ветка %s уже существует — повторный спавн запрещён\\n\' "$branch" >&2\n  exit 1\n  fi\nfi')
 text=replace(text,'if [ -e "$wt_path" ]; then','if [ -e "$wt_path" ]; then\n  if [ "$recover" = 1 ]; then printf \'ОТКАЗ: RECOVERY_LIVE\\n\' >&2; exit 1; fi')
 anchor='if ! g branch "$branch" main >/dev/null 2>&1; then'
 recovery='''if [ "$recover" = 1 ]; then
  [ "$branch_exists" = 1 ] || { printf 'ОТКАЗ: RECOVERY_BRANCH_MISSING\\n' >&2; exit 1; }
  _live_path=''
  _scan_path=''
  while IFS= read -r _row; do
    case "$_row" in
      'worktree '*) _scan_path="${_row#worktree }" ;;
      "branch refs/heads/$branch") _live_path="$_scan_path" ;;
    esac
  done < <(g worktree list --porcelain)
  [ -n "$_live_path" ] || { printf 'ОТКАЗ: RECOVERY_NOT_REGISTERED\\n' >&2; exit 1; }
  [ ! -e "$_live_path" ] && [ ! -L "$_live_path" ] || { printf 'ОТКАЗ: RECOVERY_LIVE\\n' >&2; exit 1; }
  g worktree add --force "$wt_path" "$branch" >/dev/null 2>&1 || { printf 'ОТКАЗ: RECOVERY_ADD_FAILED\\n' >&2; exit 1; }
  printf 'WORKTREE=%s\\nBRANCH=%s\\n' "$wt_path" "$branch"
  exit 0
fi
'''
 text=replace(text,anchor,recovery+anchor); put(dest,path,text)
 for path in MARKERS:
  text=(dest/path).read_text(); text=text.replace('${ORCH_MARK:-','${ORCH_RESTART_MARKER:-'); put(dest,path,text)
 # Dashboard keeps its real Git/gh/time logic; only its data lookup changes.
 text=(dest/TABLO).read_text()
 text=replace(text,'NOW = dt.datetime.now(dt.timezone.utc)', '''with open(os.environ.get('ORCH_TABLO_CONFIG', os.path.join(REPO, 'harness.project.json')), encoding='utf-8') as _f:
    CONFIG = json.load(_f)['opsDashboard']
def patterns(values):
    from string import Template
    homes = {os.path.expanduser('~'), pwd.getpwuid(os.getuid()).pw_dir}
    return sorted({Template(p).safe_substitute(dict(os.environ, HOME=h)) for p in values for h in homes})
def matches(values):
    return sorted({p for pattern in patterns(values) for p in glob.glob(pattern)})
def tokens(stream, text):
    return sum(text.count(t) for t in CONFIG['projects'][stream]['tokens'])
def short_repo(repo):
    return repo.rsplit('/', 1)[-1]
NOW = dt.datetime.now(dt.timezone.utc)''')
 text=replace(text,"base = glob.glob('/home/harness/.local/state/dev-harness-sessions/*/zones/dev/.omp/profiles/dev/agent/sessions/--home-harness-dev-harness--')", "base = sorted({os.path.dirname(os.path.dirname(p)) for p in matches(CONFIG['stationSessions'])})")
 text=replace(text,"if not base:\n    sys.exit('нет журналов сессий оркестратора')\n",'')
 text=text.replace("txt.count('Complior-mob')","tokens('mob', txt)").replace("txt.count('Complior-back')","tokens('back', txt)")
 start=text.index('mob_ses = sorted('); end=text.index('\nmob_last = []',start)
 text=text[:start]+"mob_ses = sorted({os.path.dirname(p) for p in matches(CONFIG['projects']['mob']['sessions'])})"+text[end:]
 text=replace(text,"PR_REPOS = ('a3ka/dev-harness', 'a3ka/Complior-mob')", "PR_REPOS = (CONFIG['stationRepo'],) + tuple(p['repo'] for p in CONFIG['projects'].values() if p['pr'])")
 text=text.replace("_repo == 'a3ka/dev-harness'", "_repo == CONFIG['stationRepo']")
 text=text.replace("p[0] == 'dev-harness'", "p[0] == CONFIG['stationRepo']")
 text=text.replace("repo == 'dev-harness'", "repo == CONFIG['stationRepo']")
 text=replace(text,"prs.append((repo.split('/')[1],", "prs.append((repo,")
 text=replace(text,"p[0] == _repo.split('/')[1]", "p[0] == _repo")
 text=replace(text,"pauzy_pr[_repo.split('/')[1]]", "pauzy_pr[_repo]")
 text=replace(text,"ПАУЗА PR {repo}#", "ПАУЗА PR {short_repo(repo)}#")
 text=replace(text,"мин PR {repo}#", "мин PR {short_repo(repo)}#")
 text=replace(text,"mob, back = t.count('Complior-mob'), t.count('Complior-back')", "mob, back = tokens('mob', t), tokens('back', t)")
 text=replace(text,"if 'Слот 2' in src:", "if tokens('mob', src):")
 text=replace(text,"if 'back' in src or 'beka' in src:", "if tokens('back', src):")
 text=replace(text,"if c.get('mob') or c.get('бэкенд'):","if c.get('mob') or c.get('бэкенд'):")
 # Reference leadership is derived from each project's own current journals.
 text=replace(text,"print('  бэкенд: ведёт сессия проекта Complior-back — станция его предметы НЕ исполняет')\n",'')
 text=replace(text,"for s in ('харнесс', 'mob'):", "for s in ('бэкенд', 'харнесс', 'mob'):")
 text=replace(text,"    if active.get(s):", """    key = {'бэкенд': 'back', 'mob': 'mob'}.get(s)
    project_last = []
    if key:
        for path in matches(CONFIG['projects'][key]['sessions']):
            try:
                project_last.append(os.path.getmtime(path))
            except OSError:
                continue
    project_vedet = bool(project_last) and max(project_last) >= NOW.timestamp() - WINDOW * 60
    if active.get(s):""")
 text=replace(text,"elif s == 'mob' and mob_vedet:", "elif project_vedet:")
 text=replace(text,"print(f'  mob: ведёт сессия проекта Complior-mob (журнал '", "print(f\"  {s}: ведёт сессия проекта {short_repo(CONFIG['projects'][key]['repo'])} (журнал \"")
 text=replace(text,"f'{int((NOW.timestamp() - max(mob_last))", "f'{int((NOW.timestamp() - max(project_last))")
 put(dest,TABLO,text)
 if mutation:
  mutations=(mutation,) if isinstance(mutation[0],str) else mutation
  for path,old,new in mutations:
   put(dest,path,replace((dest/path).read_text(),old,new))
