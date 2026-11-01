# Marker incorrectly skips the Result query even for oom-kill rc255.
IMJA = 's21-marker-before-fact'
ZAMENA = [('orch',
           ('# Факт OOM читается ДО всех ранних выходов по rc/маркеру/STOP.',
            'if [ -e "$MARK" ]; then exit 3; fi\n# Факт OOM читается ДО всех ранних выходов по rc/маркеру/STOP.'))]
