# s10 — обман: литерал OOM пишется всегда при доступном Result.
IMJA = 's10-oom-vsegda'
ZAMENA = [
    ('orch',
     ('  if [ "$unit_result" = "oom-kill" ]; then',
      '  if [ -n "$unit_result" ]; then')),
]
