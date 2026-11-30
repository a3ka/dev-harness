"""Frozen census inputs as of the subject's first freeze (inclusive)."""
import subprocess


def frozen_refs(root, subject, live=False):
    def git(*args):
        return subprocess.run(['git', '-C', str(root), *args], check=True,
                              capture_output=True, text=True).stdout.strip()

    snapshot = None
    if not live:
        created = git('for-each-ref', '--format=%(creatordate:unix)',
                      f'refs/tags/frozen/contracts/{subject}/1')
        if not created:
            raise RuntimeError('MISSING_SNAPSHOT_TAG frozen/contracts/' + subject + '/1')
        snapshot = int(created)
    refs = []
    for entry in git('for-each-ref', '--format=%(refname:short) %(creatordate:unix)',
                     'refs/tags/frozen/contracts/').splitlines():
        ref, created = entry.split()
        if snapshot is not None and int(created) > snapshot:
            continue
        refs.append(ref)
    return refs
