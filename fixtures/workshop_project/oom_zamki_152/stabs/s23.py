# Installed bytes are correct but every guard is mode 644.
IMJA = 's23-installed-noexec'
ZAMENA = [('install',
           ('    for f in "$dst"/dvojniki-strogo/*; do chmod 755 "$f"; done',
            '    for f in "$dst"/dvojniki-strogo/*; do chmod 644 "$f"; done'))]
