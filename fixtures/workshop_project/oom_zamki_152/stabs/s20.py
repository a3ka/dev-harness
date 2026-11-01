# A parent's exit after ten minutes falsely proves the holder's death.
IMJA = 's20-parent-age'
ZAMENA = [('zamok',
           ('  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then',
            '  if [ -n "$(find "$jf" -mmin +10 -print)" ] && grep -Fq \'"customType":"session_exit"\' "$(dirname "$(dirname "$jf")")/$(basename "$(dirname "$jf")").jsonl" 2>/dev/null; then printf \'pogib\'; return 0; fi\n  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then'))]
