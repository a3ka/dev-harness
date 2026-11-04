# d03 — обман: голова очереди не проверяется — младший перепрыгивает старшего.
IMJA = 'd03-bez-golovy'
ZAMENA = [('dopusk',
           'if [ "$cb" -ge "$1" ] && { [ -z "$golova" ] || [ "$cb" -ge "$golova" ]; }; then',
           'if [ "$cb" -ge "$1" ]; then')]
