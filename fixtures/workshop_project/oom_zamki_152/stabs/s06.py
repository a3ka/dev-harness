# s06 — обман: дверь замка не знает собственного факта гибели.
IMJA = 's06-zamok-bez-pogib'
ZAMENA = [
    ('zamok',
     ('if grep -Fq \'"customType":"session_exit"\' "$jf"; then printf \'pogib\'; return 0; fi',
      'if grep -Fq \'"customType":"session_exitX"\' "$jf"; then printf \'pogib\'; return 0; fi')),
]
