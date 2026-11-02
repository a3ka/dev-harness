# Start a scope with systemd's generated name; query the unrelated SESSION_UNIT.
IMJA = 's27-unit-not-bound'
ZAMENA = [('orch', ('"${SCOPE[@]}" --unit="$SESSION_UNIT" -- sh -c',
                    '"${SCOPE[@]}" -- sh -c'))]
