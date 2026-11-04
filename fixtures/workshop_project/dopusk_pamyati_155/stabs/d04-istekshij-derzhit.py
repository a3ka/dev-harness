# d04 — обман: истёкшие записи не собираются — мёртвый ожидатель голодит живых.
IMJA = 'd04-istekshij-derzhit'
ZAMENA = [('dopusk',
           'if [ "$dl" -lt "$now" ]; then rm -f -- "$f"; continue; fi',
           'if false; then rm -f -- "$f"; continue; fi')]
