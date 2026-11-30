#!/usr/bin/env python3
"""Exercise the real shell aggregator, not a reimplementation of its reduction.

Only child probe exit codes are injected using the critic's exported-function
seam. Other Python calls, the legacy cells and shell dispatch remain real.
"""
import argparse
import itertools
from pathlib import Path
import os
import subprocess
import tempfile

HERE = Path(__file__).resolve().parent
RUNNER = HERE / 'red_ci_proekta_122.sh'
# Both orders of invalid+red matter: measurement error must dominate rc1.
# The full runner also executes all 74 legacy cells on every invocation. Both
# mixed error orders exercise that second call site; the shared reducer's full
# truth table is covered at the cheap --stabs entry, not repeated nine times.
CASES = {
    '--stabs': tuple(itertools.product((0, 1, 2), repeat=2)),
    '--model': ((1, 2), (2, 1))
}
ANCHOR = '''aggregate_rc() {
  local rc
  for rc in "$@"; do [ "$rc" != 2 ] || return 2; done
  for rc in "$@"; do [ "$rc" = 0 ] || return 1; done
  return 0
}'''
COLLAPSED = '''aggregate_rc() {
  local rc
  for rc in "$@"; do [ "$rc" = 0 ] || return 1; done
  return 0
}'''
INJECT = '''function python3() {
  case "$1" in
    */roots_probe.py) return "$ROOTS122_RC" ;;
    */witness_probe.py) return "$WITNESS122_RC" ;;
    */aggregate_probe.py) return 0 ;;
    *) command python3 "$@" ;;
  esac
}
export -f python3
bash "$1" "$2"
'''


def observe(runner):
    failures = 0
    for mode, pairs in CASES.items():
        for roots, witness in pairs:
            expected = 2 if 2 in (roots, witness) else int(bool(roots or witness))
            env = dict(os.environ, ROOTS122_RC=str(roots), WITNESS122_RC=str(witness),
                       PYTHONDONTWRITEBYTECODE='1')
            proc = subprocess.run(['bash', '-c', INJECT, '_', str(runner), mode],
                                  env=env, capture_output=True, text=True, timeout=90)
            ok = proc.returncode == expected
            failures += not ok
            print('AGGREGATE122 %s roots=%d witness=%d rc=%d want=%d %s' %
                  (mode, roots, witness, proc.returncode, expected, 'GREEN' if ok else 'RED'), flush=True)
    return int(bool(failures))


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--stabs', action='store_true')
    parser.add_argument('--mutation', action='store_true')
    parser.add_argument('--census', action='store_true')
    args = parser.parse_args()
    if args.census:
        print('AGGREGATE122 CASES=%d STABS=1' % sum(map(len, CASES.values())))
        return 0
    if not args.mutation:
        rc = observe(RUNNER)
        if not args.stabs:
            return rc
        if rc:
            print('AGGREGATE122 INVALID_CONTROL')
            return 2
    source = RUNNER.read_text()
    if source.count(ANCHOR) != 1:
        print('AGGREGATE122 ORACLE_TAMPERED rc-collapse')
        return 2
    # Same-directory runner retains the real BATT/repo path. No copied subject.
    with tempfile.NamedTemporaryFile(mode='w', prefix='.aggregate-', suffix='.sh', dir=HERE) as mutant:
        mutant.write(source.replace(ANCHOR, COLLAPSED))
        mutant.flush()
        rc = observe(Path(mutant.name))
    if args.mutation:
        return rc
    print('AGGREGATE122 STABS=1 CAUGHT=%d' % (rc == 1))
    return int(rc != 1)


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, subprocess.TimeoutExpired) as exc:
        print('AGGREGATE122 UNMEASURABLE ' + str(exc))
        raise SystemExit(2)
