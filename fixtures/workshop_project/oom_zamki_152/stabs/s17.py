# Doublets exist but scope receives neither PATH nor marker.
IMJA = 's17-scope-env-not-delivered'
ZAMENA = [('orch',
           ('  SCOPE+=(--setenv="PATH=$DVOS:$PATH" --setenv=ORCH_SESSION_SCOPE=1)',
            '  : # scope env deliberately not delivered'))]
