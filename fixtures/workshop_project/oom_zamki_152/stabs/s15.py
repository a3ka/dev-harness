# rc137 falsely taken as OOM even with Result=dead.
IMJA = 's15-rc137-false-oom'
ZAMENA = [('orch',
           ('  if [ "$unit_result" = "oom-kill" ]; then',
            '  if [ "$unit_result" = "oom-kill" ] || [ "$rc" -eq 137 ]; then'))]
