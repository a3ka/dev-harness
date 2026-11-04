# d02 — обман: остаток равен потолку, текущее потребление игнорируется.
IMJA = 'd02-ostatok-ot-potolka'
ZAMENA = [('dopusk',
           'if [ "$cur" -gt "$maks" ]; then printf \'0\'; else printf \'%s\' "$(( maks - cur ))"; fi',
           'if [ "$cur" -gt "$maks" ]; then printf \'0\'; else printf \'%s\' "$maks"; fi')]
