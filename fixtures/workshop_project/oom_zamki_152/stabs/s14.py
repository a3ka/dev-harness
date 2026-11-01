# Parent session_exit falsely releases the live holder.
IMJA = 's14-parent-dead-holder-live'
ZAMENA = [('zamok',
           ('  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then',
            '  if grep -Fq \'"customType":"session_exit"\' "$(dirname "$(dirname "$jf")")/$(basename "$(dirname "$jf")").jsonl" 2>/dev/null; then printf \'pogib\'; return 0; fi\n  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then'))]
