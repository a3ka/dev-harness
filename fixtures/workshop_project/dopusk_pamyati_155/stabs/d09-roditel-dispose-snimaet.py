# d09 — обман (негативный образец m1b закрытого 152): dispose РОДИТЕЛЯ
# освобождает замок при живом держателе.
IMJA = 'd09-roditel-dispose-snimaet'
ZAMENA = [('zamok',
           '  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then',
           '  if grep -lF \'"reason":"dispose"\' "$ZHUR"/*.jsonl >/dev/null 2>&1; then printf \'pogib\'; return 0; fi\n'
           '  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then')]
