#!/usr/bin/env python3
"""Synthetic installed adapter: exercise delivery before the build boundary."""
import json
import os
from pathlib import Path
import subprocess
import sys

request = json.load(sys.stdin)
try:
    json.loads(Path(os.environ['STEND_AVTO_DEPLOY']).read_text())
    config = json.loads(Path(os.environ['STEND_AVTO_CONFIG']).read_text())
except (KeyError, OSError, ValueError):
    reason, code = 'NEEDS_ENV', 2
else:
    subprocess.run(['git', '-C', config['back'], 'checkout', '--detach',
                    request['target']['back']], capture_output=True, text=True, check=False)
    reason, code = 'BUILD_FAILED', 1
print(json.dumps({'version': 1, 'ok': False, 'reason': reason, 'candidate': 'synthetic-installed'}))
raise SystemExit(code)
