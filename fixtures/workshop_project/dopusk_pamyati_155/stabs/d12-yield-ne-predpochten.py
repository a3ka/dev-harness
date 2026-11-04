# d12 — обман: session_exit проверяется РАНЬШЕ сдачи — сдавший до смерти
# считается погибшим, судью к нему не пускают.
IMJA = 'd12-yield-ne-predpochten'
ZAMENA = [('zamok',
           '  if grep -Fq \'"toolName":"yield"\' "$jf"; then printf \'yield\'; return 0; fi',
           '  if grep -Fq \'"customType":"session_exit"\' "$jf"; then printf \'pogib\'; return 0; fi\n'
           '  if grep -Fq \'"toolName":"yield"\' "$jf"; then printf \'yield\'; return 0; fi')]
