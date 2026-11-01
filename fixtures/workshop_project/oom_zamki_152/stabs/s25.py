# Installer produces executable files but verify accepts mode-only drift.
IMJA = 's25-verify-ignores-mode'
ZAMENA = [('install',
           ('      [ -x "$dst/dvojniki-strogo/${f##*/}" ] || { echo "ОТКАЗ: mode-only дрейф ${f##*/}" >&2; exit 1; }',
            '      : # пропущена проверка исполнимости'))]
