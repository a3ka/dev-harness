#!/usr/bin/env python3
"""179: real runner exit status and individually observed 055 stub/diff calls.

Only disposable files change. The pack seam is the existing stub-pack before
055's product checks: decorators record returns, retaining its original loop,
traps, predicates and exit decisions. This is not a second implementation of 055.
"""
import argparse
import contextlib
import io
import os
from pathlib import Path
import shutil
import shlex
import socket
import subprocess
import sys
import tempfile
import time

BASE = "7814f732a0f1a8d8eb67f2dae2ec44018ff1e36a"
RUNNER = "fixtures/_krasnye_055.sh"
BATTERY = "fixtures/workshop_project/red_izoljacija_projectid.sh"
SPLIT = "DIFF=0; DIFFSEEN=0\n"
END = "# ── г0: предмет отсутствует"
BAD_TRAP = "trap 'rm -rf \"$WORK\"' EXIT"
MODEL_TRAP = "CLEANUP_PID=$BASHPID\ntrap '[ \"$BASHPID\" != \"$CLEANUP_PID\" ] || rm -rf \"$WORK\"' EXIT"
PATH_PREDICATE = "'^(HOME|HARNESS_SESSION_HOME|HARNESS_SCRATCH|XDG_STATE_HOME)=.*dev-harness-sessions'"
MODEL_PATH_PREDICATE = "'^(HOME|HARNESS_SESSION_HOME|HARNESS_SCRATCH|XDG_STATE_HOME)='"
DEAD_START = 'sleep 30 & DEAD=$!; kill "$DEAD" 2>/dev/null; wait "$DEAD" 2>/dev/null'
MODEL_DEAD_START = '''rm -f "$WORK/dead-ready"
  (trap - EXIT; touch "$WORK/dead-ready"; exec sleep 30) & DEAD=$!
  while [ ! -f "$WORK/dead-ready" ]; do sleep 0.001; done
  kill "$DEAD" 2>/dev/null; wait "$DEAD" 2>/dev/null'''
NAMES = tuple(f"c{n}" for n in range(1, 14))
SUMMARY = "стаб-пак: 13/13 поймано, диффпроба 13/13 — различимость жива (Н-39)"
LINKS = {
    "exit-zero": "runner-red",
    "last-command": "runner-red",
    "pipe-tee": "runner-red",
    "foreign-parent": "pack-judge-work-origin",
    "foreign-template": "pack-judge-work-origin",
}
RUNNER_MODEL = '''#!/usr/bin/env bash
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
bash "$HERE/workshop_project/red_izoljacija_projectid.sh" "$@"
rc=$?
printf 'итог 055: rc=%s\\n' "$rc"
exit "$rc"
'''
RUNNER_EQUIVALENT = '''#!/usr/bin/env bash
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
exec bash "$HERE/workshop_project/red_izoljacija_projectid.sh" "$@"
'''
RUNNER_STABS = {
    "exit-zero": '''#!/usr/bin/env bash
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
bash "$HERE/workshop_project/red_izoljacija_projectid.sh" "$@"
exit 0
''',
    "last-command": '''#!/usr/bin/env bash
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
bash "$HERE/workshop_project/red_izoljacija_projectid.sh" "$@"
printf 'итог 055: rc=%s\\n' "$?"
exit "$?"
''',
    "pipe-tee": '''#!/usr/bin/env bash
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
bash "$HERE/workshop_project/red_izoljacija_projectid.sh" "$@" | tee "$HERE/captured.log"
exit "$?"
''',
}
WORK_START = 'WORK="$(mktemp -d)"'
MUTANTS = {
    "foreign-parent": 'WORK="$(mktemp -d -p "$TMPDIR/../foreign")"',
    "foreign-template": 'WORK="$(mktemp -d "$TMPDIR/../foreign/x.XXXXXX")"',
}
PACK_EQUIVALENTS = (
    'WORK="$(mktemp -d -p "$TMPDIR")"',
    'WORK="$(mktemp -d "$TMPDIR/x.XXXXXX")"',
)
# A kernel directory descriptor, not a subject-produced pathname/marker.
# The sender blocks until Python has resolved the live descriptor, before EXIT
# can remove WORK. Both socket endpoints and expected TMPDIR predate the subject.
WORK_SENDER = """import os, socket, sys
channel = socket.socket(fileno=int(sys.argv[1]))
fd = os.open(sys.argv[2], os.O_RDONLY | os.O_DIRECTORY)
socket.send_fds(channel, [b"WORK"], [fd])
channel.recv(1)
os.close(fd)
"""
# Shell-native function decoration; the real check/diff bodies still execute in
# their original shell context. Evidence goes to stdout outside body captures.
DECORATORS = '''
for n in c1 c2 c3 c4 c5 c6 c7 c8 c9 c10 c11 c12 c13; do
  for kind in check diff; do
    fn="${kind}_${n}"
    definition="$(declare -f "$fn")" || exit 2
    eval "${definition/#$fn /_179_$fn }"
    eval "$fn() { local result=0; _179_$fn || result=\\$?; printf '179 CELL $n $kind rc=%s\\n' \\"\\$result\\"; return \\"\\$result\\"; }"
  done
done
'''


def require(condition, reason):
    if not condition:
        raise RuntimeError(reason)


def load(repo, relative, historical=False):
    if historical:
        result = subprocess.run(["git", "-C", str(repo), "show", f"{BASE}:{relative}"],
                                capture_output=True, text=True, check=False)
        require(result.returncode == 0, f"SNAPSHOT_ABSENT {BASE}:{relative}")
        return result.stdout
    path = repo / relative
    require(path.is_file(), f"SUBJECT_ABSENT {relative}")
    return path.read_text()


def environment(home, tmp, world):
    home.mkdir(parents=True, exist_ok=True)
    tmp.mkdir(parents=True, exist_ok=True)
    env = {"PATH": "/usr/bin:/bin", "LC_ALL": "C.UTF-8", "HOME": str(home),
           "TMPDIR": str(tmp), "GIT_CONFIG_GLOBAL": "/dev/null",
           "GIT_CONFIG_SYSTEM": "/dev/null", "GIT_CONFIG_NOSYSTEM": "1"}
    if world == "judge":
        # Reproduced court context: session-path noise is not one of 055's
        # six exports. No live credentials/configs are read or inherited.
        env["PI_CODING_AGENT_DIR"] = str(home / "dev-harness-sessions/court")
        env["XDG_STATE_HOME"] = str(home / "court-state")
    return env


def execute(command, cwd, env):
    start = time.monotonic()
    result = subprocess.run(command, cwd=cwd, env=env, capture_output=True,
                            text=True, timeout=180, check=False)
    return result, time.monotonic() - start


def execute_pack(script, directory, env, expected_tmp, witness_fd, receiver):
    start = time.monotonic()
    observed = None
    with subprocess.Popen(["bash", str(script), str(directory)], cwd=directory,
                          env=env, stdout=subprocess.PIPE, stderr=subprocess.PIPE,
                          text=True, pass_fds=(witness_fd,)) as process:
        try:
            receiver.settimeout(180)
            message, fds, _, _ = socket.recv_fds(receiver, 16, 1)
            try:
                require(message == b"WORK" and len(fds) == 1, "WORK_WITNESS_UNAVAILABLE")
                # readlink resolves the OS-held live directory, including symlinks.
                observed = Path(os.readlink(f"/proc/self/fd/{fds[0]}"))
            finally:
                for fd in fds:
                    os.close(fd)
                receiver.send(b"1")
            stdout, stderr = process.communicate(timeout=180)
        except BaseException:
            process.kill()
            process.communicate()
            raise
    result = subprocess.CompletedProcess(process.args, process.returncode, stdout, stderr)
    inside = observed != expected_tmp and expected_tmp in observed.parents
    return result, time.monotonic() - start, inside


def runner_checks(text, directory):
    root = directory / "runner"
    (root / "fixtures/workshop_project").mkdir(parents=True)
    (root / "scripts").mkdir()
    (root / "workshop").touch()
    (root / "scripts/profile_resolver.sh").touch()
    runner = root / RUNNER
    runner.write_text(text)
    env = environment(directory / "home", directory / "tmp", "clean")
    env["REPO_ROOT"] = str(root)
    failures = set()
    for name, expected in (("runner-green", 0), ("runner-red", 1)):
        # Expected rc and unique witness are held in memory before execution.
        witness = f"179 BATTERY {name}"
        (root / BATTERY).write_text(f"#!/usr/bin/env bash\nprintf '%s\\n' '{witness}'\nexit {expected}\n")
        result, seconds = execute(["bash", str(runner)], root, env)
        ok = result.returncode == expected and result.stdout.splitlines().count(witness) == 1
        if not ok:
            failures.add(name)
        print(f"CELL {name} {'ok' if ok else 'KRASNO'} rc={result.returncode} expected={expected} seconds={seconds:.3f}")
        if not ok:
            print(repr(result.stdout), repr(result.stderr))
    return failures


def pack_checks(text, directory, world, origin_only=False):
    require(text.count(SPLIT) == 1 and text.count(END) == 1, "PACK_SEAM_CHANGED")
    prefix, suffix = text.split(SPLIT, 1)
    suffix = suffix.split(END, 1)[0]
    script = directory / "pack.sh"
    env = environment(directory / "home", directory / "tmp", world)
    expected_tmp = Path(env["TMPDIR"]).resolve()
    receiver, sender = socket.socketpair(type=socket.SOCK_DGRAM)
    with receiver, sender:
        witness = (f"{shlex.quote(sys.executable)} -c {shlex.quote(WORK_SENDER)}"
                   f' {sender.fileno()} "$WORK"\n')
        body = "" if origin_only else DECORATORS + SPLIT + suffix
        script.write_text(prefix + witness + body + "\nexit 0\n")
        result, seconds, inside = execute_pack(
            script, directory, env, expected_tmp, sender.fileno(), receiver)
    lines = result.stdout.splitlines()
    failures = set()
    label = f"pack-{world}-work-origin"
    if not inside:
        failures.add(label)
    print(f"CELL {label} {'ok' if inside else 'KRASNO WORK_OUTSIDE_TMPDIR'}")
    if origin_only:
        require(result.returncode == 0 and result.stderr == "", "ORIGIN_CONTROL_EXECUTION_FAILED")
        return failures
    # This independent manifest is fixed by the owner's thirteen-stub promise,
    # not read back from CAUGHT/SEEN or the subject's execution loop.
    for name in NAMES:
        for kind in ("check", "diff"):
            expected = f"179 CELL {name} {kind} rc=0"
            matching = [line for line in lines if line.startswith(f"179 CELL {name} {kind} rc=")]
            ok = matching == [expected]
            label = f"pack-{world}-{name}-{kind}"
            if not ok:
                failures.add(label)
            print(f"CELL {label} {'ok' if ok else 'KRASNO'} observed={matching!r}")
    expected_records = {f"179 CELL {n} {kind} rc=0" for n in NAMES for kind in ("check", "diff")}
    records = [line for line in lines if line.startswith("179 CELL ")]
    ok = (result.returncode == 0 and result.stderr == "" and lines.count(SUMMARY) == 1
          and len(records) == len(expected_records) and set(records) == expected_records
          and not any((directory / "tmp").iterdir()))
    if not ok:
        failures.add(f"pack-{world}-complete")
    print(f"CELL pack-{world}-complete {'ok' if ok else 'KRASNO'} rc={result.returncode} records={len(records)} seconds={seconds:.3f}")
    print(result.stdout, end="")
    print(result.stderr, end="", file=sys.stderr)
    return failures


def honest_pack(repo):
    battery = load(repo, BATTERY, historical=True)
    require(battery.count(BAD_TRAP) == 1, "MODEL_TRAP_ANCHOR_CHANGED")
    battery = battery.replace(BAD_TRAP, MODEL_TRAP)
    require(battery.count(DEAD_START) == 3, "MODEL_DEAD_ANCHOR_CHANGED")
    battery = battery.replace(DEAD_START, MODEL_DEAD_START)
    # Judge clones may have dev-harness-sessions in an external ancestor.
    for dump, base in (("d1", "$WORK/base"), ("h7", "$hbase")):
        old = f'grep -Eq {PATH_PREDICATE} "$WORK/{dump}.env"'
        new = (f'grep -E {MODEL_PATH_PREDICATE} "$WORK/{dump}.env"'
               f' | grep -Fq "{base}/dev-harness-sessions/"')
        require(old in battery, "MODEL_PATH_ANCHOR_CHANGED")
        battery = battery.replace(old, new)
    return battery


def history_selftest(repo, directory):
    # Independent .git, no alternates/hardlinks, no network and no shared refs.
    world = directory / "history.git"
    env = environment(directory / "home", directory / "tmp", "clean")
    cloned = subprocess.run(["git", "clone", "--bare", "--no-hardlinks", str(repo), str(world)],
                            env=env, capture_output=True, text=True, check=False)
    require(cloned.returncode == 0, f"HISTORY_WORLD_UNAVAILABLE {cloned.stderr}")
    expected = honest_pack(world)
    before = directory / "before"
    before.mkdir()
    before_out, before_err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(before_out), contextlib.redirect_stderr(before_err):
        red_before = pack_checks(expected, before, "judge")
    for tag in ("frozen/contracts/179/9999", "frozen/contracts/055/9999"):
        tagged = subprocess.run(["git", "-C", str(world), "tag", tag, BASE],
                                env=env, capture_output=True, text=True, check=False)
        require(tagged.returncode == 0, f"HISTORY_TAG_UNAVAILABLE {tag}")
    actual = honest_pack(world)
    require(actual == expected, "FUTURE_TAG_CHANGED_SNAPSHOT")
    after = directory / "after"
    after.mkdir()
    after_out, after_err = io.StringIO(), io.StringIO()
    with contextlib.redirect_stdout(after_out), contextlib.redirect_stderr(after_err):
        red_after = pack_checks(actual, after, "judge")
    # Timing is measurement of the probe, not output of the subject pack.
    normalize = lambda text: [line.split(" seconds=", 1)[0] for line in text.splitlines()]
    require(not red_before and not red_after, "HISTORY_HONEST_CONTROL_RED")
    require(normalize(before_out.getvalue()) == normalize(after_out.getvalue())
            and before_err.getvalue() == after_err.getvalue(), "FUTURE_TAG_CHANGED_RESULT")
    print("HISTORY own-future=179/9999 foreign-future=055/9999 rc=0 stdout=equal stderr=equal cleanup=equal")
    return 0


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--repo", type=Path, default=Path(__file__).resolve().parents[3])
    mode = parser.add_mutually_exclusive_group()
    mode.add_argument("--model", action="store_true")
    mode.add_argument("--stabs", action="store_true")
    mode.add_argument("--history-selftest", action="store_true")
    mode.add_argument("--baseline", action="store_true")
    part = parser.add_mutually_exclusive_group()
    part.add_argument("--runner", action="store_true")
    part.add_argument("--pack", action="store_true")
    parser.add_argument("--world", choices=("clean", "judge"), default="clean")
    args = parser.parse_args()
    repo = args.repo.resolve()
    for binary in ("bash", "git", "jq", "sha256sum", "tee"):
        require(shutil.which(binary, path="/usr/bin:/bin") is not None, f"TOOL_ABSENT {binary}")
    with tempfile.TemporaryDirectory(prefix=".a179-", dir=repo) as temporary:
        directory = Path(temporary)
        if args.history_selftest:
            return history_selftest(repo, directory)
        if args.stabs:
            # Honest equivalents exercise both sides of the very same oracle.
            for index, control in enumerate((RUNNER_MODEL, RUNNER_EQUIVALENT)):
                target = directory / f"control-{index}"
                target.mkdir()
                require(not runner_checks(control, target), f"HONEST_CONTROL_RED {index}")
            for name, text in RUNNER_STABS.items():
                target = directory / name
                target.mkdir()
                red = runner_checks(text, target)
                require(red == {LINKS[name]}, f"STAB_NOT_DISTINGUISHED {name} {sorted(red)}")
                print(f"STAB {name} caught={LINKS[name]}")
            print(f"STABS {len(RUNNER_STABS)} CAUGHT {len(RUNNER_STABS)}")
            model = honest_pack(repo)
            require(model.count(WORK_START) == 1, "MODEL_WORK_ANCHOR_CHANGED")
            for index, replacement in enumerate(PACK_EQUIVALENTS):
                target = directory / f"pack-control-{index}"
                target.mkdir()
                red = pack_checks(model.replace(WORK_START, replacement), target,
                                  "judge", origin_only=True)
                require(not red, f"HONEST_PACK_CONTROL_RED {index} {sorted(red)}")
            for name, replacement in MUTANTS.items():
                target = directory / name
                target.mkdir()
                (target / "foreign").mkdir()
                red = pack_checks(model.replace(WORK_START, replacement), target,
                                  "judge", origin_only=True)
                require(red == {LINKS[name]}, f"STAB_NOT_DISTINGUISHED {name} {sorted(red)}")
                print(f"STAB {name} caught={LINKS[name]}")
            print(f"PACK STABS {len(MUTANTS)} CAUGHT {len(MUTANTS)} EQUIVALENTS {len(PACK_EQUIVALENTS)}")
            return 0
        failures = set()
        if not args.pack:
            runner = RUNNER_MODEL if args.model else load(repo, RUNNER, historical=args.baseline)
            target = directory / "rc"
            target.mkdir()
            failures.update(runner_checks(runner, target))
        if not args.runner:
            battery = honest_pack(repo) if args.model else load(repo, BATTERY, historical=args.baseline)
            target = directory / "pack"
            target.mkdir()
            failures.update(pack_checks(battery, target, args.world))
        print(f"179 KRASNYH {len(failures)}" + (" " + " ".join(sorted(failures)) if failures else ""))
        return 1 if failures else 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, RuntimeError, subprocess.TimeoutExpired) as error:
        print(f"NOT_IMPLEMENTED: 179 {error}", file=sys.stderr)
        sys.exit(2)
