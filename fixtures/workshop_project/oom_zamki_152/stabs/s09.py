# s09 — обман: факт oom-kill юнита выключен; нет OOM даже при Result.
IMJA = 's09-fakt-vyklyuchen'
ZAMENA = [
    ('orch',
     ('  if [ "$unit_result" = "oom-kill" ]; then',
      '  if [ "$unit_result" = "oom-kill-ignored" ]; then')),
]
