#!/usr/bin/env python3
"""259 переиспользует неизменённые ноги эталона 258, заменена только ревью-нога."""
import os
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parent.parent / 'fast_track_258'))
import model as prior
import v2
prior.required_test = v2.required_test

if __name__ == '__main__':
    # Запуск файлом (__main__), импорт model здесь разрешает именно соседнюю семью 258.
    prior.MUTATION = os.environ.get('FAST258_MUTATION', '')
    if os.environ.get('FAST259_DOOR') == 'lib':
        repo = sys.argv[sys.argv.index('--repo') + 1]
        card = sys.argv[sys.argv.index('--card') + 1]
        if not prior.card_class(prior.git(repo, 'show', 'HEAD:' + card).decode()):
            print('FAST_TRACK_NOT_FAST', file=sys.stderr)
            sys.exit(1)
    rc = prior.main()
    if rc == 0 and prior.MUTATION == 'writes-register':
        repo = Path(sys.argv[sys.argv.index('--repo') + 1])
        (repo / 'intermediate-registry').write_text('forbidden intermediate state\n')
    sys.exit(rc)
