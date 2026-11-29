#!/usr/bin/env python3
"""Manual Arb228 evidence: full W against two isolated production mutants."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
import probe


def main():
    mutations = json.loads((probe.HERE / 'stabs/mutations.json').read_text())
    names = ('carrier-log-rc-off', 'carrier-log-sha-off')
    bad = 0
    for name in names:
        mutation, = [m for m in mutations if m['name'] == name]
        with tempfile.TemporaryDirectory(prefix=name + '-', dir=probe.SCRATCH) as tmp:
            clone = Path(tmp) / 'repo'
            subprocess.run(['git', 'clone', '--quiet', '--no-hardlinks', str(probe.ROOT), str(clone)],
                           cwd=probe.ROOT, env=probe.ENV, check=True, timeout=120)
            if not (clone / '.git').is_dir():
                raise RuntimeError('MUTATION_CLONE_WITHOUT_OWN_GIT')
            target = clone / mutation['file']
            original = target.read_text()
            mutant = probe.build.replace_once(original, mutation['old'], mutation['new'])
            # Neither operation deletes the rc capture or the enumeration itself.
            capture = ' || owner_log_rc=$?'
            if original.count(capture) != 1 or mutant.count(capture) != 1:
                raise RuntimeError('MUTATION_CHANGED_RC_CAPTURE')
            probe.put(target, mutant)
            command = ['bash', str(probe.HERE / 'red_owner_overrides_228.sh'), '--repo', str(clone)]
            print('COMMAND ' + repr(command), flush=True)
            got = subprocess.run(command, cwd=probe.ROOT, env=probe.ENV,
                                 stdout=subprocess.PIPE, stderr=subprocess.PIPE, timeout=600)
            sys.stdout.buffer.write(got.stdout)
            sys.stderr.buffer.write(got.stderr)
            sys.stdout.flush()
            red = [line.split(': ', 1)[0].removeprefix('KRASNO ')
                   for line in got.stdout.decode().splitlines() if line.startswith('KRASNO ')]
            expected = mutation['cells']
            matched = got.returncode == 1 and red == expected
            bad += int(not matched)
            print(f'PRODUCTION_MUTATION={name} ANCHORS=1 RAW_RC={got.returncode} '
                  f'RED={red!r} EXPECTED={expected!r} MATCH={int(matched)}', flush=True)
    return int(bad != 0)


if __name__ == '__main__':
    sys.exit(main())
