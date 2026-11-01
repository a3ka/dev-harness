# Missing guard directory logs yet agent still launches unprotected.
IMJA = 's19-missing-guard-fail-open'
ZAMENA = [('orch',
           ('  exit 1\nfi\nPGID="$MARK.pgid"',
            '  : # unsafe fall-through\nfi\nPGID="$MARK.pgid"'))]
