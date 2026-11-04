# d10 — обман (негативный образец m1 закрытого 152): старый журнал держателя
# освобождает замок — возраст выдан за смерть.
IMJA = 'd10-vozrast-snimaet'
ZAMENA = [('zamok',
           '  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then',
           '  if [ -n "$(find "$jf" -mmin +10 -print)" ]; then printf \'pogib\'; return 0; fi\n'
           '  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then')]
