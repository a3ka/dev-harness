#!/usr/bin/env python3
"""Author-only runtime/source observation; never a substitute for provider replay."""
import argparse
import hashlib
import json
from pathlib import Path
import shutil
import subprocess
import sys

import reference


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--write', action='store_true')
    args = parser.parse_args()
    executable = shutil.which('omp')
    if executable is None:
        raise RuntimeError('NOT_RUN: omp unavailable')
    binary = Path(executable).read_bytes()
    # These are observed embedded-source function signatures in pinned 18.18.8,
    # not semantic predicates pretending to validate an arbitrary later omp.
    needles = {'role-resolution': b'function Hx(e, n, r, i) {',
               'child-chain': b'function Pj(t, s, a) {',
               'runtime-chain-union': b'  retryFallbackChainKeys(e, t = this.#e.model(), s) {',
               'spawn-chain': b'function xj(t) {',
               'retry-walk': b'  async#pe(e, t, s) {'}
    excerpts = {}
    for name, needle in needles.items():
        offset = binary.find(needle, 170_000_000)
        if offset < 0:
            raise RuntimeError('NOT_RUN: embedded source shape changed: ' + name)
        length = 4000 if name == 'role-resolution' else 1500
        excerpts[name] = {'offset': offset, 'source': binary[offset:offset + length].decode('utf8', errors='strict')}
    chains = subprocess.run(['omp', 'config', 'get', 'retry.fallbackChains', '--json'], cwd=reference.ROOT, capture_output=True, text=True, check=True)
    version = subprocess.run(['omp', '--version'], cwd=reference.ROOT, capture_output=True, text=True, check=True)
    payload = {'base': reference.BASE, 'version': version.stdout.strip(),
               'binary_sha256': hashlib.sha256(binary).hexdigest(),
               'effective_chains': json.loads(chains.stdout), 'embedded_source': excerpts}
    if args.write:
        (reference.HERE / 'runtime-evidence.json').write_text(json.dumps(payload, ensure_ascii=False, indent=2) + '\n')
    print(json.dumps(payload, ensure_ascii=False, indent=2))
    return 0


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, RuntimeError, subprocess.SubprocessError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
