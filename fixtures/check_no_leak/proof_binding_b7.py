"""Rev044B7d Б-1: real CLI races, with per-input defective controls (Н-39).

The observer is the reviewer's abab.py state machine, not a git/PATH double.
Only the public --snapshot/--check interfaces construct and inspect manifests.
"""
import os
from pathlib import Path
import subprocess
import tempfile
import threading


ATTACKS = ("abab-u-keep", "abab-t-keep", "abab-u-rev", "abab-t-rev",
           "abab-u-keep-2000", "abab-t-keep-2000")
CONTROLS = ("aba-u", "aba-t", "post-u", "post-t", "aba-u-mv", "aba-t-del", "late-u")
CASES = ATTACKS + CONTROLS
# Each binding runs in its OWN real Git world. S-aba-u/t remain in the old family.
BINDINGS = {
    "S-abab-repeat": ATTACKS,  # P(A) between equal m1(B), m2(B).
    "S-proof-before": ("abab-u-keep", "abab-t-keep"),  # P(A), then m1(B).
    "S-publish-m2": ("post-u", "post-t"),  # proves m1(A), publishes m2(B).
    "S-refusal-success": ("aba-u", "aba-t"),  # mismatching body, but rc 0.
}


def tree_rows(body):
    """Structural fields only; .git metadata is not the (а) byte oracle."""
    return tuple(line for line in body.splitlines()
                 if line.startswith((b"TRACKED:", b"UNTRACKED:")))


def write_b(root, mode):
    if mode == "aba-t-del":
        (root / "tracked.txt").unlink()
    elif "-t" in mode:
        (root / "tracked.txt").write_bytes(b"secret edit\n")
    else:
        (root / "aba-leak.txt").write_bytes(b"aba leak\n")


def rollback(root, work, mode):
    if "-t" in mode:
        (root / "tracked.txt").write_bytes(b"baseline\n")
    else:
        leak = root / "aba-leak.txt"
        if leak.exists():
            if mode == "aba-u-mv":
                os.rename(leak, work / "moved-out.txt")
            else:
                leak.unlink()


def observe(root, env, snap, work, mode):
    tmp = Path(env["TMPDIR"])
    seen = {p.name for p in tmp.iterdir()}
    stop = threading.Event()
    log, failures = [], []

    def tmps():
        return {p.name for p in tmp.iterdir() if p.name.startswith("tmp.")}

    def porcelain_tmp():
        try:
            return any(p.name.startswith(".porcelain.tmp.") for p in snap.parent.iterdir())
        except FileNotFoundError:
            return False

    def watch():
        phase = 0
        try:
            while not stop.is_set():
                if phase == 0:
                    new = tmps() - seen
                    if new:
                        seen.update(new)
                        if not mode.startswith(("post-", "late-")):
                            write_b(root, mode)
                            log.append("B@m1")
                        else:
                            log.append("A@m1")
                        phase = 1
                elif phase == 1:
                    seen.update(tmps())
                    if porcelain_tmp():
                        if not mode.startswith(("post-", "late-")):
                            rollback(root, work, mode)
                        log.append("A@porcelain.tmp")
                        if mode.startswith("aba-"):
                            return
                        phase = 2
                elif phase == 2:
                    new = tmps() - seen
                    if new:
                        seen.update(new)
                        if mode.startswith("late-"):
                            phase = 3
                        else:
                            write_b(root, mode)
                            log.append("B@m2")
                            phase = 4
                elif phase == 3:
                    if not tmps():
                        write_b(root, mode)
                        log.append("B@after-m2")
                        return
                elif phase == 4:
                    # Unlike the review probe, rollback is ONLY after publication,
                    # never merely because a refused temporary file disappeared.
                    if mode.endswith("-rev"):
                        if snap.exists():
                            rollback(root, work, mode)
                            log.append("A@after-publish")
                            return
                    else:
                        return
        except Exception as exc:
            failures.append(repr(exc))

    thread = threading.Thread(target=watch, daemon=True)
    thread.start()
    return stop, thread, log, failures


def control(core, root, env, case, variant, canonical_rows, head):
    """Executable *final-state* control, not an automatic-snapshot implementation.

    Real manual snapshots expose the candidate bytes. A manual snapshot is allowed
    to contain dirty bytes; the model removes that diagnostic artifact and refuses
    automatic publication unless those exact rows equal the pre-subject oracle.
    No decision depends on an observer event or on a later porcelain sample.
    """
    snap = core.snapshot(root, env)
    if variant == "S-proof-before":
        core.required(core.git(root, env, "status", "--porcelain"))
    first = core.real("--snapshot", root, env)
    if first.returncode:
        return first
    m1 = snap.read_bytes()
    core.drop_snapshot(snap)
    # The honest control rejects BEFORE another tree read; no m2 window is needed.
    if variant in ("model", "S-refusal-success") and tree_rows(m1) != canonical_rows:
        if variant == "S-refusal-success":
            return subprocess.CompletedProcess(first.args, 0, "", "ОТКАЗ: тело снимка не доказано\n")
        return core.refused()
    if variant in ("model", "S-abab-repeat", "S-publish-m2"):
        # P is a distinct sample on purpose: this is the defective dependency.
        status = core.git(root, env, "status", "--porcelain")
        if status.returncode or status.stdout.strip():
            return core.refused()
        if variant == "S-publish-m2" and tree_rows(m1) != canonical_rows:
            return core.refused()
        second = core.real("--snapshot", root, env)
        if second.returncode:
            return second
        if variant == "S-abab-repeat" and tree_rows(snap.read_bytes()) != tree_rows(m1):
            core.drop_snapshot(snap)
            return core.refused()
        if variant == "model" and tree_rows(snap.read_bytes()) != canonical_rows:
            core.drop_snapshot(snap)
            return core.refused()
    else:
        # S-proof-before publishes the already-read m1; no proof of those rows.
        snap.write_bytes(m1)
        snap.chmod(0o444)
    message = core.AUTO.format(root=root, head=head) + "\n"
    checked = core.real("--check", root, env)
    return subprocess.CompletedProcess(checked.args, checked.returncode,
                                       message + checked.stdout, message + checked.stderr)


def trial(core, case, variant, base):
    with tempfile.TemporaryDirectory(prefix="b7-proof-", dir=base) as directory:
        work = Path(directory)
        big = case.endswith("-2000")
        mode = case.removesuffix("-2000")
        root, env = core.world(work, 2000 if big else 0)
        snap = core.snapshot(root, env)
        head = core.required(core.git(root, env, "rev-parse", "HEAD"))
        # Entire expectation is captured BEFORE the observer and subject start.
        core.required(core.real("--snapshot", root, env))
        canonical_rows = tree_rows(snap.read_bytes())
        core.drop_snapshot(snap)
        stop, thread, log, failures = observe(root, env, snap, work, mode)
        try:
            result = (core.real("--check", root, env) if variant == "repo" else
                      control(core, root, env, case, variant, canonical_rows, head))
        finally:
            stop.set()
            thread.join(5)
        errors = []

        def need(condition, reason):
            if not condition:
                errors.append(reason)

        need(not thread.is_alive() and not failures, f"observer failure: {failures}")
        need(bool(log), "observer missed m1 (empty sample)")
        # Early rejection of m1 is valid; requiring m2 would reject a correct fix.
        # A published snapshot must have exercised the complete requested attack.
        if snap.exists() and mode.startswith("abab-"):
            need("B@m2" in log, "publication without exercising m2")
            if mode.endswith("-rev"):
                need("A@after-publish" in log, "publication rollback not observed")
        need(result.returncode == 1, f"check rc={result.returncode}, expected 1")
        need(not snap.exists() and not snap.is_symlink(), "refusal published a snapshot")
        need(any(line.startswith("ОТКАЗ:") for line in result.stderr.splitlines()),
             "stderr lacks named refusal")
        need("АВТОСНИМОК" not in result.stdout + result.stderr, "refusal emitted AUTO")
        # Replay the SAME bytes after any rollback: laundering them into the
        # snapshot is observable even if the original check happened to return 1.
        if mode == "aba-t-del":
            (root / "tracked.txt").write_bytes(b"secret edit\n")
        else:
            write_b(root, mode)
        dirty = core.git(root, env, "status", "--porcelain")
        need(dirty.returncode == 0 and bool(dirty.stdout.strip()), "replay tree is not dirty")
        again = core.real("--check", root, env)
        need(again.returncode != 0, "replayed dirty bytes were accepted by --check")
        print(f"OBS={','.join(log)} SNAP={'PRESENT' if snap.exists() else 'ABSENT'} "
              f"REPLAY_RC={again.returncode}", flush=True)
        return errors, [result.returncode, again.returncode]
