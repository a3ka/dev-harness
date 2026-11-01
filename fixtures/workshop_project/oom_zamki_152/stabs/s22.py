# Stop incorrectly skips the Result query before reporting the outcome.
IMJA = 's22-stop-before-fact'
ZAMENA = [('orch',
           ('# Факт OOM читается ДО всех ранних выходов по rc/маркеру/STOP.',
            'if [ -e "$STOP" ]; then exit "$rc"; fi\n# Факт OOM читается ДО всех ранних выходов по rc/маркеру/STOP.'))]
