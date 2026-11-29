#!/usr/bin/env python3
"""Manual full-W evidence on isolated production or explicit reference candidates."""
import argparse
import json
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile

sys.dont_write_bytecode = True
import probe


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--reference', action='store_true')
    mutations = json.loads((probe.HERE / 'stabs/mutations.json').read_text())
    names = ('carrier-log-rc-off', 'carrier-log-sha-off',
             'carrier-first-parent-filter-off', 'carrier-first-parent-filter-all-merges',
             'carrier-first-parent-history-only')
    parser.add_argument('--mutation', choices=names)
    options = parser.parse_args()
    reference = options.reference
    if options.mutation:
        names = (options.mutation,)
    bad = 0
    for name in names:
        mutation, = [m for m in mutations if m['name'] == name]
        with tempfile.TemporaryDirectory(prefix=name + '-', dir=probe.SCRATCH) as tmp:
            clone = Path(tmp) / 'repo'
            subprocess.run(['git', 'clone', '--quiet', '--no-hardlinks', str(probe.ROOT), str(clone)],
                           cwd=probe.ROOT, env=probe.ENV, check=True, timeout=120)
            if not (clone / '.git').is_dir():
                raise RuntimeError('MUTATION_CLONE_WITHOUT_OWN_GIT')
            if reference:
                # Pre-implementation specification only: never patch production
                # in ROOT or fabricate a production anchor that does not exist.
                candidate = probe.materialize(Path(tmp) / 'reference', model=True)
                for gate in (*probe.GATES, 'lib_owner'):
                    shutil.copyfile(candidate / 'scripts' / (gate + '.sh'),
                                    clone / 'scripts' / (gate + '.sh'))
                shutil.copyfile(candidate / 'registry/owner-overrides.tsv',
                                clone / 'registry/owner-overrides.tsv')
            target = clone / mutation['file']
            original = target.read_text()
            if not reference:
                # -s and --no-patch are equivalent Git spellings. Normalize
                # only the single enumeration anchor in the disposable clone.
                anchor = 'owner_file_commits="$(g log --format=%H -s --no-renames'
                if anchor in original:
                    original = probe.build.replace_once(
                        original, anchor,
                        'owner_file_commits="$(g log --format=%H --no-patch --no-renames')
            mutant = probe.build.replace_once(original, mutation['old'], mutation['new'])
            # Mutations preserve both rc capture and the SHA enumeration.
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
            exact = name in ('carrier-log-rc-off', 'carrier-log-sha-off')
            matched = got.returncode == 1 and (red == expected if exact
                                              else set(expected) <= set(red))
            bad += int(not matched)
            print(f'PRODUCTION_MUTATION={name} ANCHORS=1 RAW_RC={got.returncode} '
                  f'RED={red!r} REQUIRED={expected!r} MATCH={int(matched)} '
                  f'CANDIDATE={"reference" if reference else "production"}', flush=True)
    return int(bad != 0)


if __name__ == '__main__':
    sys.exit(main())
