# Query Result before the scope exists; the requested unit cannot have a Result yet.
IMJA = 's26-query-before-scope'
_QUERY = '''# Факт OOM читается ДО всех ранних выходов по rc/маркеру/STOP.
# Доступный Result=success/signal (включая rc 137) исключает диагноз OOM.
# Недоступный Result именуется отдельно: код возврата НЕ свидетельство OOM.
if unit_result="$(systemctl --user show "$SESSION_UNIT" --property=Result --value 2>/dev/null)" && [ -n "$unit_result" ]; then
  if [ "$unit_result" = "oom-kill" ]; then
    log "сессия #$n: OOM: omp убит потолком памяти (MemoryMax=$MEM_MAX, rc=$rc, Result=$unit_result)"
  fi
else
  log "сессия #$n: OOM_RESULT_NEDOSTUPEN (rc=$rc)"
fi
'''
_UNIT = 'SESSION_UNIT="orch-session-$loop_pid-$n.scope"\n'
ZAMENA = [('orch', (_QUERY, '')),
          ('orch', (_UNIT, _UNIT + _QUERY.replace('$rc', '${rc:-?}')))]
