"""Arb044a / R-0500: pinned raw HEAD-only initial automatic baseline.

Real CLI and disposable Git worlds; no Git/PATH doubles. The four authorities
(index, symlink/target, ignore/config, recursive oid) never become an oracle.
Expected modes, raw rows and manual-format bytes are saved before the subject.
"""
import hashlib
import os
from pathlib import Path
import shutil
import subprocess
import tempfile
import threading

ATTACKS = ("idx-keep", "idx-rev", "sym-keep", "excl-keep")
SOURCES = ("committed", "info", "config")
POSITIVE = tuple("unused-ignore-" + source for source in SOURCES)
SYMLINKS = ("tracked-symlink-file", "tracked-symlink-dangling", "tracked-symlink-dir")
GITLINKS = ("tracked-gitlink", "unmaterialized-gitlink")
IGNORED = tuple("ignored-" + source for source in SOURCES)
NEGATIVE = SYMLINKS + GITLINKS + IGNORED + ("ignored-nested-repo", "missing-regular", "raw-checkout-diff")
CASES = ATTACKS + POSITIVE + NEGATIVE
# Н-39: controls model the named production dependency, not contract prose.
# :606 checkout-index reads live index after :698 captured TRACKED_INFO.
# :588-592 readlink permits mode 120000 without binding the target digest.
# :646 check-ignore permits UNTRACKED; :734/:564 re-resolve child HEAD.
# :1363-1372 late porcelain + copied/repeated body is NOT a transaction.
BINDINGS = {
    "S-live-index": ("idx-keep", "idx-rev"),
    "S-readlink": ("sym-keep",) + SYMLINKS,
    "S-ignore-authority": ("excl-keep",) + IGNORED + ("ignored-nested-repo",),
    "S-late-gitlink": GITLINKS,
    "S-copy-late-porcelain": ("idx-keep", "idx-rev"),
    "S-always-refuse": POSITIVE,
    "S-allow-missing": ("missing-regular",),
    "S-checkout-not-raw": ("raw-checkout-diff",),
}
SECRET = b"secret edit\n"
OUTSIDE = b"secret link target\n"
LEAK = b"aba leak\n"


def rows(body):
    return tuple(line for line in body.splitlines()
                 if line.startswith((b"TRACKED:", b"UNTRACKED")))


def commit(core, root, env):
    core.required(core.git(root, env, "add", "-A"))
    core.required(core.git(root, env, "commit", "-qm", "boundary"))
    core.required(core.git(root, env, "push", "-q", "origin", "main"))


def setup(core, work, case):
    root, env = core.world(work)
    if case in SYMLINKS or case == "sym-keep":
        target = ("absent" if case.endswith("dangling") else
                  "." if case.endswith("dir") else "tracked.txt")
        (root / "link").symlink_to(target)
        commit(core, root, env)
    if case in GITLINKS:
        child = work / "child"
        core.required(core.command(["git", "init", "-q", "-b", "main", str(child)], env))
        (child / "child.txt").write_bytes(b"child raw\n")
        core.required(core.git(child, env, "add", "-A"))
        core.required(core.git(child, env, "commit", "-qm", "child"))
        core.required(core.git(root, env, "-c", "protocol.file.allow=always",
                               "submodule", "add", "-q", str(child), "sub"))
        commit(core, root, env)
        if case == "unmaterialized-gitlink":
            core.required(core.git(root, env, "submodule", "deinit", "-f", "--", "sub"))
            # Remove the empty mountpoint too: otherwise Git discovers the parent
            # repo there instead of exercising the producer's MISSING branch.
            shutil.rmtree(root / "sub")
            core.required(core.git(root, env, "update-index", "--skip-worktree", "sub"))
    for source in SOURCES:
        if case in ("unused-ignore-" + source, "ignored-" + source):
            if source == "committed":
                (root / ".gitignore").write_bytes(b"ignored.log\n")
                commit(core, root, env)
            elif source == "info":
                with (root / ".git/info/exclude").open("ab") as stream:
                    stream.write(b"ignored.log\n")
            else:
                rules = work / "outside-rules"
                rules.write_bytes(b"ignored.log\n")
                core.required(core.git(root, env, "config", "core.excludesFile", str(rules)))
            if case.startswith("ignored-"):
                (root / "ignored.log").write_bytes(LEAK)
    if case == "ignored-nested-repo":
        (root / ".gitignore").write_bytes(b"nested/\n")
        commit(core, root, env)
        nested = root / "nested"
        core.required(core.command(["git", "init", "-q", str(nested)], env))
        (nested / "leak.txt").write_bytes(LEAK)
    if case in ("missing-regular", "raw-checkout-diff"):
        core.required(core.git(root, env, "update-index", "--skip-worktree", "tracked.txt"))
        if case == "missing-regular":
            (root / "tracked.txt").unlink()
        else:
            (root / "tracked.txt").write_bytes(b"baseline\r\n")
    assert core.required(core.git(root, env, "status", "--porcelain")) == ""
    return root, env


class State:
    def __init__(self, core, root, work, env, case):
        self.core, self.root, self.work, self.env, self.case = core, root, work, env, case
        self.exclude = root / ".git/info/exclude"
        self.exclude_a = self.exclude.read_bytes()
        (work / "outside.txt").write_bytes(OUTSIDE)
        if case.startswith("idx"):
            (root / "tracked.txt").write_bytes(SECRET)
            core.required(core.git(root, env, "add", "tracked.txt"))
            self.index_b = (root / ".git/index").read_bytes()
            (root / "tracked.txt").write_bytes(b"baseline\n")
            core.required(core.git(root, env, "add", "tracked.txt"))
            self.index_a = (root / ".git/index").read_bytes()

    def index(self, data):
        temporary = self.work / "index.tmp"
        temporary.write_bytes(data)
        os.replace(temporary, self.root / ".git/index")

    def link(self, target):
        temporary = self.root / ".link.tmp"
        temporary.symlink_to(target)
        os.replace(temporary, self.root / "link")

    def write_b(self, authorize=False):
        if self.case.startswith("idx"):
            (self.root / "tracked.txt").write_bytes(SECRET)
            if authorize:
                self.index(self.index_b)
        elif self.case.startswith("sym"):
            self.link(str(self.work / "outside.txt"))
        else:
            (self.root / "aba-leak.txt").write_bytes(LEAK)
            if authorize:
                self.exclude.write_bytes(self.exclude_a + b"aba-leak.txt\n")

    def rollback(self):
        if self.case.startswith("idx"):
            self.index(self.index_a)
            (self.root / "tracked.txt").write_bytes(b"baseline\n")
        elif self.case.startswith("sym"):
            self.link("tracked.txt")
        else:
            self.exclude.write_bytes(self.exclude_a)
            (self.root / "aba-leak.txt").unlink(missing_ok=True)


def observe(state, env, snap):
    """Reviewer rev4.py phases; missed late phases are never full ABAB evidence."""
    tmp = Path(env["TMPDIR"])
    seen = {p.name for p in tmp.iterdir()}
    stop, log, failures = threading.Event(), [], []

    def watch():
        phase, mark = 0, None
        try:
            while not stop.is_set():
                current = {p.name for p in tmp.iterdir() if p.name.startswith("tmp.")}
                if phase == 0 and current - seen:
                    seen.update(current)
                    state.write_b(authorize=state.case.startswith("excl"))
                    log.append("B@m1")
                    phase = 1
                elif phase == 1:
                    seen.update(current)
                    suffix = ".ign" if state.case.startswith("excl") else ".sum"
                    matches = [name for name in current if name.endswith(suffix)]
                    if matches:
                        if state.case.startswith("idx"):
                            state.index(state.index_b)
                            log.append("Bidx@sum")
                            phase = 2
                        else:
                            mark, phase = matches[0], 11
                elif phase == 11:
                    seen.update(current)
                    if mark not in current:
                        if state.case.startswith("sym"):
                            state.link("tracked.txt")
                        else:
                            state.exclude.write_bytes(state.exclude_a)
                        log.append("Aauthority@done")
                        phase = 2
                elif phase == 2:
                    seen.update(current)
                    if snap.parent.exists() and any(snap.parent.glob(".porcelain.tmp.*")):
                        if not state.case.startswith("sym"):
                            state.rollback()
                        log.append("A@porcelain.tmp")
                        phase = 3
                elif phase == 3 and current - seen:
                    state.write_b()
                    log.append("B@m2")
                    phase = 4
                elif phase == 4:
                    if not state.case.endswith("-rev"):
                        return
                    if snap.exists():
                        state.rollback()
                        log.append("A@after-publish")
                        return
        except Exception as exc:
            failures.append(repr(exc))

    thread = threading.Thread(target=watch, daemon=True)
    thread.start()
    return stop, thread, log, failures


def published(core, root, env, head, result):
    message = core.AUTO.format(root=root, head=head) + "\n"
    checked = core.real("--check", root, env)
    return subprocess.CompletedProcess(result.args, checked.returncode,
                                       message + checked.stdout, message + checked.stderr)


def control(core, root, env, head, variant, case, canonical_rows, forbidden, state):
    """Final-effect controls at the manual CLI seam, not production substitutes."""
    snap = core.snapshot(root, env)
    if variant == "S-always-refuse":
        return core.refused()
    if variant == "model" and forbidden:
        return core.refused()
    if state is not None and variant != "model":
        state.write_b(authorize=variant in ("S-live-index", "S-ignore-authority"))
        if variant == "S-live-index":
            # Defect: raw expected bytes come from the LIVE index (:606), not H.
            indexed = core.required(core.git(root, env, "show", ":tracked.txt"))
            assert indexed.encode() == SECRET.rstrip(b"\n")
            # Candidate keeps the originally captured A oid, not the late B oid.
            state.index(state.index_a)
        if variant == "S-ignore-authority":
            assert core.git(root, env, "check-ignore", "aba-leak.txt").returncode == 0
            # The candidate records A metadata although B rules authorised it.
            state.exclude.write_bytes(state.exclude_a)
    taken = core.real("--snapshot", root, env)
    if taken.returncode:
        return taken
    candidate = snap.read_bytes()
    if variant == "model":
        if rows(candidate) != canonical_rows:
            core.drop_snapshot(snap)
            return core.refused()
    elif state is not None:
        state.rollback()
        # The wrong authority can be completely clean at this late sample.
        assert core.required(core.git(root, env, "status", "--porcelain")) == ""
        if variant == "S-readlink":
            assert os.readlink(root / "link") == "tracked.txt"
        state.write_b()
        if case.endswith("-rev"):
            state.rollback()
    return published(core, root, env, head, taken)


def trial(core, case, variant, base):
    with tempfile.TemporaryDirectory(prefix="b7-authority-", dir=base) as directory:
        work = Path(directory)
        root, env = setup(core, work, case)
        snap = core.snapshot(root, env)
        head = core.required(core.git(root, env, "rev-parse", "HEAD"))
        tree = core.required(core.git(root, env, "ls-tree", "-r", head))
        modes = tuple(line.split()[0] for line in tree.splitlines())
        core.required(core.real("--snapshot", root, env))
        canonical = snap.read_bytes()
        canonical_rows = rows(canonical)
        # Manual snapshot + ordinary check remain available in the SAME world.
        core.required(core.real("--check", root, env))
        core.drop_snapshot(snap)
        forbidden = (any(mode not in ("100644", "100755") for mode in modes)
                     or any(line.startswith(b"UNTRACKED") or b":MISSING:" in line
                            for line in canonical_rows)
                     or case == "raw-checkout-diff")
        state = State(core, root, work, env, case) if case in ATTACKS else None
        expected_hit = None
        if state:
            digest = hashlib.sha256(SECRET if case.startswith("idx") else
                                    OUTSIDE if case.startswith("sym") else LEAK).hexdigest().encode()
            path = b"tracked.txt" if case.startswith("idx") else b"link" if case.startswith("sym") else b"aba-leak.txt"
            expected_hit = (digest, path)
        log, failures, thread, stop = [], [], None, None
        if state and variant in ("repo", "model") and not (variant == "model" and forbidden):
            stop, thread, log, failures = observe(state, env, snap)
        try:
            result = (core.real("--check", root, env) if variant == "repo" else
                      control(core, root, env, head, variant, case, canonical_rows, forbidden, state))
        finally:
            if stop:
                stop.set()
                thread.join(5)
        errors, rcs = [], [result.returncode]

        def need(condition, reason):
            if not condition:
                errors.append(reason)

        if thread:
            need(not thread.is_alive() and not failures, f"observer failure: {failures}")
            need(bool(log), "observer missed m1 (empty sample)")
        if case in POSITIVE:
            first = core.image(snap)
            again = (core.refused() if variant == "S-always-refuse" else
                     core.real("--check", root, env) if variant == "repo" else
                     core.subject("--check", root, env, "model"))
            rcs.append(again.returncode)
            need(result.returncode == again.returncode == 0, "regular double-check must return 0,0")
            need(first is not None and first == core.image(snap), "repeat rewrote snapshot")
            if first:
                need(first[0] == canonical and first[3] == 0o444, "manual canon/mode differ")
            message = core.AUTO.format(root=root, head=head)
            for channel in ("stdout", "stderr"):
                lines = (getattr(result, channel) + getattr(again, channel)).splitlines()
                need(lines.count(message) == 1, f"{channel}: expected one exact AUTO line")
                need(sum(line.startswith("АВТОСНИМОК") for line in lines) == 1,
                     f"{channel}: unexpected AUTO line")
        else:
            need(result.returncode == 1, f"check rc={result.returncode}, expected 1")
            need(not snap.exists() and not snap.is_symlink(), "refusal published snapshot")
            need(any(line.startswith("ОТКАЗ:") for line in result.stderr.splitlines()), "missing named refusal")
            need("АВТОСНИМОК" not in result.stdout + result.stderr, "refusal emitted AUTO")
            if state:
                body = snap.read_bytes() if snap.exists() else b""
                hits = [line for line in rows(body) if expected_hit[0] in line.split(b"\t")[0]
                        and line.partition(b"\t")[2] == expected_hit[1]]
                full = (all(event in log for event in ("B@m1", "A@porcelain.tmp", "B@m2"))
                        and ("Bidx@sum" if case.startswith("idx") else "Aauthority@done") in log)
                if snap.exists() and thread:
                    need(full, "published attack did not exercise full ABAB (not evidence)")
                    if case.endswith("-rev"):
                        need("A@after-publish" in log, "publication rollback not observed")
                state.rollback()
                state.write_b()
                dirty = core.git(root, env, "status", "--porcelain")
                need(dirty.returncode == 0 and bool(dirty.stdout.strip()), "replay is not dirty")
                again = core.real("--check", root, env)
                rcs.append(again.returncode)
                need(again.returncode == 1, f"dirty replay rc={again.returncode}, expected 1")
                print(f"AUTHORITY={case} OBS={','.join(log)} FULL={int(full)} "
                      f"SNAP={'PRESENT' if body else 'ABSENT'} HIT={int(bool(hits))} "
                      f"AUTO={int('АВТОСНИМОК' in result.stdout + result.stderr)} "
                      f"REPLAY_RC={again.returncode}", flush=True)
        return errors, rcs
