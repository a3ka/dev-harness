# Move diagnostic after rc-zero return: skips Result=oom-kill with rc=0.
IMJA = 's16-oom-after-early-return'
ZAMENA = [('orch',
           ('# Факт OOM читается ДО всех ранних выходов по rc/маркеру/STOP.',
            'if [ "$rc" -eq 0 ]; then exit 0; fi\n# Факт OOM читается ДО всех ранних выходов по rc/маркеру/STOP.'))]
