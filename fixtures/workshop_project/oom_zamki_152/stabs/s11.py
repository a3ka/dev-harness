# s11 — недоступный systemctl ломает цикл (exit 2) вместо именованного fallback.
IMJA = 's11-degradacija-slomana'
ZAMENA = [
    ('orch',
     ('  log "сессия #$n: OOM_RESULT_NEDOSTUPEN (rc=$rc)"',
      '  log "сессия #$n: OOM_RESULT_NEDOSTUPEN (rc=$rc)"; exit 2')),
]
