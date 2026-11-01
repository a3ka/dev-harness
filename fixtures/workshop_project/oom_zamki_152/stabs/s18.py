# Installer omits all guard files while installing orch-loop.
IMJA = 's18-installer-omits-doublets'
ZAMENA = [('install',
           ('    cp -R "$src/dvojniki" "$dst/dvojniki-strogo"',
            '    : # omission'))]
