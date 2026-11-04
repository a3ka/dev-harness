# d08 — обман: факт собственного session_exit не читается — погибший держит замок.
IMJA = 'd08-fakt-smerti-net'
ZAMENA = [('zamok',
           '  if grep -Fq \'"customType":"session_exit"\' "$jf"; then printf \'pogib\'; return 0; fi',
           '  # стаб: факт смерти не читается')]
