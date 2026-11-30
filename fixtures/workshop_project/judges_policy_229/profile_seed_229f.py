#!/usr/bin/env python3
"""229f: ABSENT/layer controls survive policy-enabled station seeds."""
import json
import os
from pathlib import Path
import sys
import tempfile

sys.dont_write_bytecode = True
import probe as p


def main():
    production = p.ROOT
    scratch = Path(os.environ.get('TMPDIR') or production / 'tmp').resolve()
    scratch.mkdir(parents=True, exist_ok=True)
    p.old.GIT_ENV['TMPDIR'] = str(scratch)
    with tempfile.TemporaryDirectory(prefix='jp229-seed-', dir=scratch) as tmp:
        seed = Path(tmp)
        (seed / 'registry').mkdir()
        station = json.loads((production / 'harness.project.json').read_bytes())
        station['judges'] = {'policy': 'station'}
        (seed / 'harness.project.json').write_text(json.dumps(station))
        layer = json.loads((production / 'registry/harness-project.json').read_bytes())
        layer['defaults']['judges'] = {'policy': dict(p.DATA['defaults'], interruptionRetries=9)}
        (seed / 'registry/harness-project.json').write_text(json.dumps(layer))
        # Only profile()'s input seed changes; Git and the production resolver
        # remain real, and resolve still runs against each generated world.
        p.ROOT = seed
        try:
            for name in ('policy-absent', 'policy-layer'):
                error = p.cell(production, name)
                print('STATION_SEED', name, 'KRASNO ' + error if error else 'ok')
                p.check(error is None, 'STATION_SEED ' + str(error))
        finally:
            p.ROOT = production
    return 0


if __name__ == '__main__':
    raise SystemExit(main())
