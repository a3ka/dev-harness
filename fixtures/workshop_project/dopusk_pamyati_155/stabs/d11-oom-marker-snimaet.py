# d11 — обман: маркер давления памяти (oom-kill) в журнале освобождает замок.
IMJA = 'd11-oom-marker-snimaet'
ZAMENA = [('zamok',
           '  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then',
           '  if grep -Fq \'oom-kill\' "$jf"; then printf \'pogib\'; return 0; fi\n'
           '  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then')]
