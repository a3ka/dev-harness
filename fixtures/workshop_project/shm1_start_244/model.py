"""244: transformations apply only to an immutable disposable installation."""


def one(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR_NOT_UNIQUE ' + repr(old))
    return text.replace(old, new, 1)


TRACE_OLD = '''if [ -s "$REG_REL/trace.tsv" ]; then
  [ "$(cat "$REG_REL/trace.tsv" 2>/dev/null)" = "$TRASSA" ] \\
    || otkaz "trassa-rashozhdenie: $REG_REL/trace.tsv ≠ конфигу установки $HERE/config/agent_models.json"
else
  printf '%s\\n' "$TRASSA" > "$REG_REL/trace.tsv"
fi'''
TRACE_NEW = '''if [ -s "$REG_REL/trace.tsv" ] && [ "$(cat "$REG_REL/trace.tsv")" != "$TRASSA" ]; then
  printf 'ИНФО trace-model: прежнее назначение=%s; обновляю %s\\n' "$(cat "$REG_REL/trace.tsv")" "$REG_REL/trace.tsv" >&2
fi
printf '%s\\n' "$TRASSA" > "$REG_REL/trace.tsv" || otkaz 'trace-write: не записать трассу'
'''
LOOP_REFUSAL = '[ "$rc" -eq 1 ] && [ "$life" -lt "$MIN_LIFE" ]'
LOOP_NEW = '''if ''' + LOOP_REFUSAL + ''' && [ ! -e "$MARK" ] && [ ! -e "$GO" ] && [ ! -e "$STOP" ]; then
  log "сессия #$n: именованный отказ старта (rc=1); жду маркера $MARK"
  while [ ! -e "$MARK" ]; do
    [ ! -e "$STOP" ] || exit 0
    sleep 1
  done
  rm -f "$MARK"
  ORCH_N="$n" exec "$0"
fi
'''
LAUNCH_NEW = '''SHM_CHECK="$PSTATE/session-check"
mkdir -p "$SHM_CHECK"
printf '%s\\n' --profile "$PROFILE" --model "$LIVE_MODEL" --tools "$TOOLS" --append-system-prompt "$PROMPT_FILE" > "$SHM_CHECK/main.argv"
printf 'HOME=%s\\nPWD=%s\\n' "${SEV_SRC%/.omp/profiles/*}" "$HERE" > "$SHM_CHECK/main.env"
printf '%s\\n' --profile "$PROFILE" --model "$LIVE_MODEL" --config "$POLICY_CFG" "${POLICY_EXT_ARGS[@]}" "${OVERLAY[@]}" "${RESUME_ARGS[@]}" "${YOLO_ARGS[@]}" --append-system-prompt "$PROMPT_FILE" --tools "$TOOLS" "$@" > "$SHM_CHECK/project.argv"
printf 'HOME=%s\\nPWD=%s\\nHARNESS_TOOLS_ROOT=%s\\n' "$HOME" "$PROJECT" "$HERE" > "$SHM_CHECK/project.env"
bash "$HERE/scripts/check_project_session.sh" --main-argv "$SHM_CHECK/main.argv" --main-env "$SHM_CHECK/main.env" --project-argv "$SHM_CHECK/project.argv" --project-env "$SHM_CHECK/project.env" || die 'session-check: отказ сверки с установкой'
'''


def honest(files):
    files = dict(files)
    files['scripts/connect_project.sh'] = one(files['scripts/connect_project.sh'], TRACE_OLD, TRACE_NEW)
    files['scripts/connect_project.sh'] = one(files['scripts/connect_project.sh'], '''# Трасса (семантика — см. блок резолва выше): подмена (чужая модель, дубль
# строк, лишняя строка, read-only файл) — trassa-rashozhdenie rc 1 ДО exec,
# файл не изменяется: ни молчаливое принятие, ни перезапись, ни дописывание
# (И-7: повтор пишет только отсутствующее; пустой файл = отсутствующее);
# равен конфигу — повтор без записи, сессия поднимается.
''', '# Трасса — обновляемая запись назначения; изменение не запирает старт.\n')
    key = 'scripts/check_project_session.sh'
    text = files[key]
    text = one(text, 'import hashlib, os, stat, sys', 'import hashlib, os, stat, sys, subprocess')
    text = one(text, 'ras = set()\n', '''ras = set()
info = set()
tools = pe.get("HARNESS_TOOLS_ROOT")
if not tools or not os.path.isdir(tools):
    nechem("tools-root-otsutstvuet")
''')
    text = one(text, 'or os.path.samefile(p, m) or sha(p) != sha(m)):', 'or os.path.samefile(p, m) or (pole != "models-db" and sha(p) != sha(m))):')
    text = one(text, '# agent.db — ровно симлинк W8 на базу агентов dev (058)', '''if os.path.isfile(os.path.join(PA_, "models.db")) and os.path.isfile(os.path.join(MA_, "models.db")) and sha(os.path.join(PA_, "models.db")) != sha(os.path.join(MA_, "models.db")):
    info.add("models-db")

# agent.db — ровно симлинк W8 на базу агентов dev (058)''')
    text = one(text, 'mag = sha_karty([os.path.join(MA_, "agents"), os.path.join(me["PWD"], ".omp/agents")], ".md")', 'mag = sha_karty([os.path.join(tools, ".omp/agents")], ".md")')
    text = one(text, 'if not pravila_dostavleny(pravila_osnovnoj(odino(ma, "--append-system-prompt"), me["PWD"]),', '''base_prompt = subprocess.check_output(["node", os.path.join(tools, "scripts/gen-harness.ts"), "--prompt", "orchestrator"]).decode()
rules_text = subprocess.check_output(["node", os.path.join(tools, "scripts/gen-harness.ts"), "--agents-rules", os.path.join(tools, "AGENTS.md")]).decode()
if not pravila_dostavleny((base_prompt, tuple(l for l in rules_text.splitlines() if l.strip())),''')
    text = one(text, 'mpol = rp(os.path.join(me["PWD"], ".omp/config.yml"))', 'mpol = rp(os.path.join(tools, ".omp/config.yml"))')
    text = one(text, '    ras.add("model")', '    info.add("model")')
    text = one(text, 'mext = {rp(e) for e in znacheniya(ma, "-e")}', 'mext = set()')
    text = one(text, 'ed = os.path.join(me["PWD"], ".omp/extensions")', 'ed = os.path.join(tools, ".omp/extensions")')
    text = one(text, 'for pole in POLYA:\n', 'for pole in POLYA:\n    if pole in info:\n        print("ИНФО " + pole)\n')
    files[key] = text
    key = 'workshop'
    anchor = 'exec omp --profile "$PROFILE" --model "$LIVE_MODEL" --config "$POLICY_CFG"'
    files[key] = one(files[key], anchor, LAUNCH_NEW + anchor)
    key = 'ops/server/user/orch-loop'
    files[key] = one(files[key], 'if [ ! -e "$MARK" ]; then\n', LOOP_NEW + 'if [ ! -e "$MARK" ]; then\n')
    key = 'roles/orchestrator.md'
    files[key] = '\n'.join(line for line in files[key].split('\n') if not line.startswith('Сессию внешнего проекта подключаю одной командой'))
    return files


def mutate(files, name):
    out = dict(files)
    if name == 'trace-no-record':
        key = 'scripts/connect_project.sh'
        out[key] = one(out[key], "  printf 'ИНФО trace-model: прежнее назначение=%s; обновляю %s\\n' \"$(cat \"$REG_REL/trace.tsv\")\" \"$REG_REL/trace.tsv\" >&2", '  :')
    elif name == 'trace-no-rewrite':
        key = 'scripts/connect_project.sh'
        out[key] = one(out[key], "printf '%s\\n' \"$TRASSA\" > \"$REG_REL/trace.tsv\" || otkaz 'trace-write: не записать трассу'", '[ -s "$REG_REL/trace.tsv" ] || printf \'%s\\n\' "$TRASSA" > "$REG_REL/trace.tsv"')
    elif name == 'trace-old-refusal':
        out['scripts/connect_project.sh'] += '\n# trassa-rashozhdenie — устаревшие ворота\n'
    elif name == 'trace-always-record':
        key = 'scripts/connect_project.sh'
        out[key] = one(out[key], 'if [ -s "$REG_REL/trace.tsv" ] && [ "$(cat "$REG_REL/trace.tsv")" != "$TRASSA" ]; then', 'if [ -s "$REG_REL/trace.tsv" ]; then')
    elif name == 'model-hard':
        key = 'scripts/check_project_session.sh'
        out[key] = one(out[key], '    info.add("model")', '    ras.add("model")')
    elif name == 'cache-hard':
        key = 'scripts/check_project_session.sh'
        out[key] = one(out[key], '(pole != "models-db" and sha(p) != sha(m))', 'sha(p) != sha(m)')
    elif name == 'cache-link-soft':
        key = 'scripts/check_project_session.sh'
        out[key] = one(out[key], '\n        ras.add(pole)\n', '\n        (info if pole == "models-db" else ras).add(pole)\n')
    elif name == 'station-policy':
        key = 'scripts/check_project_session.sh'
        out[key] = one(out[key], 'mpol = rp(os.path.join(tools, ".omp/config.yml"))', 'mpol = rp(os.path.join(me["PWD"], ".omp/config.yml"))')
    elif name == 'policy-open':
        key = 'scripts/check_project_session.sh'
        out[key] = one(out[key], '    ras.add("politika")', '    pass')
    elif name == 'launch-no-check':
        out['workshop'] = one(out['workshop'], LAUNCH_NEW, '')
    elif name == 'launch-ignores-check':
        out['workshop'] = one(out['workshop'], "|| die 'session-check: отказ сверки с установкой'", '|| true')
    elif name == 'launch-w8-continues':
        out['workshop'] = one(out['workshop'],
                              "|| die 'session-check: отказ сверки с установкой'",
                              '''|| { [ -f "$AGENTDB_PROJDB" ] && [ -s "$AGENTDB_PROJDB" ]; }''')
    elif name == 'launch-empty-relinked':
        out['workshop'] = one(out['workshop'],
                              "|| die 'session-check: отказ сверки с установкой'",
                              '''|| {
  if [ -f "$AGENTDB_PROJDB" ] && [ ! -s "$AGENTDB_PROJDB" ]; then
    ln -sf -- "$AGENTDB_DEVDB" "$AGENTDB_PROJDB"
  fi
  die 'session-check: отказ сверки с установкой'
}''')
    elif name == 'checker-warning-only':
        key = 'scripts/check_project_session.sh'
        out[key] = one(out[key], 'sys.exit(1 if ras else 0)', 'sys.exit(0)')
    elif name == 'checker-missing-warning':
        key = 'scripts/check_project_session.sh'
        out[key] = one(out[key], '    sys.exit(2)', '    sys.exit(0)')
    elif name == 'refusal-crashes':
        key = 'ops/server/user/orch-loop'
        out[key] = one(out[key], LOOP_NEW, '')
    elif name == 'crash-waits':
        key = 'ops/server/user/orch-loop'
        out[key] = one(out[key], '[ "$rc" -eq 1 ] && [ "$life" -lt "$MIN_LIFE" ]', '[ "$rc" -ne 0 ] && [ "$life" -lt "$MIN_LIFE" ]')
    elif name == 'refusal-counted':
        key = 'ops/server/user/orch-loop'
        out[key] = one(out[key], '  log "сессия #$n: именованный отказ старта (rc=1); жду маркера $MARK"', '  export ORCH_EARLY=3 ORCH_CRASH=3\n  log "сессия #$n: именованный отказ старта (rc=1); жду маркера $MARK"')
    elif name == 'refusal-priority':
        key = 'ops/server/user/orch-loop'
        out[key] = one(out[key], LOOP_REFUSAL + ' && [ ! -e "$MARK" ] && [ ! -e "$GO" ] && [ ! -e "$STOP" ]', LOOP_REFUSAL)
    elif name == 'stale-marker-permits':
        key = 'ops/server/user/orch-loop'
        out[key] = one(out[key], 'rm -f "$MARK" "$GO"; n=', 'rm -f "$GO"; n=')
    elif name in ('rm-after-log', 'publication-only'):
        key = 'ops/server/user/orch-loop'
        log = '  log "сессия #$n: именованный отказ старта (rc=1); жду маркера $MARK"'
        # A publication cutoff rejects requests predating the journal write;
        # the unconditional repair also loses legitimate post-publication requests.
        cutoff = ('  rm -f "$MARK" "$GO"' if name == 'rm-after-log'
                  else '  [[ "$MARK" -nt "$LOG" ]] || rm -f "$MARK" "$GO"')
        out[key] = one(out[key], log, log + '\n' + cutoff)
    elif name == 'role-old-gate':
        out['roles/orchestrator.md'] += '\nСессию внешнего проекта подключаю одной командой scripts/connect_project.sh и до раздачи работы предъявляю scripts/check_project_session.sh rc 0 против основной сессии.\n'
    else:
        raise RuntimeError('UNKNOWN_MUTATION ' + name)
    return out
