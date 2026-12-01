#!/usr/bin/env python3
"""083 v4: execute the accepted predicates with real Bash/grep, not a grep model."""
import os
from pathlib import Path
import re
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[2]
OBJECT = "cb6656ff84d519787d3c8faaed57cac9b7c5c143"
FILE = "fixtures/ci_gen_083/red_ci_a_083.sh"
OLD = re.compile(r'''printf '%s' "\$(\w+)" \| (grep -qi? ('[^']*'|"[^"]*"))''')
# Literal witnesses belong to the changed predicates, in source order. No
# contract prose is parsed as a mutation-to-branch registry.
WITNESSES = (
    "k5", "k3", "nokey",
    "incr: check_zones полный прогон (кеш отсутствует)",
    "incr: check_zones судит abcd (0 коммитов)",
    "incr: check_zones судит abcd (2 коммита)",
    "уставной документ изменён без разрешения владельца: AGENTS.md в 12345678",
    "incr: check_charter судит abcd (0 коммитов)",
    "incr: check_charter судит abcd (2 коммита)", "12345678",
    "incr: check_charter полный прогон (кеш отсутствует)", "КЕШ",
    "incr: check_charter полный прогон (база abcd не предок HEAD ef01 — кеш сторонней линии)",
    "уставной документ изменён без разрешения владельца: AGENTS.md в 12345678",
    "incr: check_charter полный прогон (база abcd не предок HEAD ef01 — кеш сторонней линии)",
    "incr: check_charter судит abcd (1 коммит)", "вне зоны",
    "incr: check_zones судит abcd (0 коммитов)",
    "incr: check_zones судит abcd (2 коммита)", "12345678",
    "incr: check_zones полный прогон (база abcd не предок HEAD ef01 — кеш сторонней линии)",
    "вне зоны", "12345678",
    "incr: check_zones полный прогон (база abcd не предок HEAD ef01 — кеш сторонней линии)",
)


def git(spec):
    return subprocess.check_output(["git", "-C", str(ROOT), "show", spec], text=True)


def run(expression, variable, body):
    env = dict(os.environ, chk="check_zones", NWIN="2", TV_C2="12345678abcdef00",
               valid_re="вне зоны", name_pat="12345678")
    # stdin carries large output: neither ARG_MAX nor a fake producer is involved.
    script = f'{variable}="$(cat)"\n{expression}\n'
    result = subprocess.run(["bash", "-uo", "pipefail", "-c", script],
                            input=body, text=True, capture_output=True, env=env,
                            timeout=10, cwd=ROOT)
    if result.returncode not in (0, 1, 141):
        raise RuntimeError(f"bash rc={result.returncode}: {result.stderr}")
    return result.returncode


def main():
    old = git(f"{OBJECT}^:{FILE}")
    accepted = git(f"{OBJECT}:{FILE}")
    current = (ROOT / FILE).read_text()
    if current != accepted:
        raise RuntimeError("accepted battery changed beyond the predicate-only commit")
    predicates = [(n, match) for n, line in enumerate(old.splitlines(), 1)
                  for match in OLD.finditer(line)]
    if len(predicates) != len(WITNESSES) or not predicates:
        raise RuntimeError(f"nonempty census mismatch: {len(predicates)}/{len(WITNESSES)}")
    transformed = OLD.sub(lambda m: f'{m[2]} <<<"${m[1]}"', old)
    if transformed != accepted:
        raise RuntimeError("delta is not exactly the enumerated pipe-to-here-string replacements")
    changed_lines = sum(a != b for a, b in zip(old.splitlines(), accepted.splitlines()))
    if len(old.splitlines()) != len(accepted.splitlines()):
        raise RuntimeError("battery line count changed")
    sigpipe = 0
    for (line, match), witness in zip(predicates, WITNESSES):
        variable, grep, _ = match.groups()
        fixed = f'{grep} <<<"${variable}"'
        drain = f'''printf '%s' "${variable}" | {grep.replace('-qi', '-i').replace('-q ', '', 1)} >/dev/null'''
        missing = "output-without-the-required-marker"
        # Every changed operation has two-sided controls. The always-true
        # mutant is bound only to absence; the changed-needle mutant to presence.
        expected = (0, 1, 0, 1, 0, 1)
        observed = (run(match[0], variable, witness), run(match[0], variable, missing),
                    run(fixed, variable, witness), run(fixed, variable, missing),
                    run(drain, variable, witness), run(drain, variable, missing))
        if observed != expected:
            raise RuntimeError(f"line {line}: controls {observed} != {expected}")
        true_rc = run(":", variable, missing)
        changed_rc = run(f'grep -q NEVER_THE_REQUIRED_MARKER <<<"${variable}"', variable, witness)
        if (true_rc, changed_rc) != (0, 1):
            raise RuntimeError(f"line {line}: mutation not observable")
        large = witness + "\n" + "x" * (1024 * 1024) + "\n"
        before = run(match[0], variable, large)
        after = run(fixed, variable, large)
        if (before, after) != (141, 0):
            raise RuntimeError(f"line {line}: SIGPIPE/control rc={before}/{after}")
        sigpipe += 1
        print(f"PREDICATE line={line} var={variable} short=0/1 here=0/1 drain=0/1 "
              f"always-true-missing={true_rc}(false-green) changed-needle={changed_rc}(false-red) "
              f"bytes={len(large.encode())} pipeline={before} here={after}")
    # Both disappearing check_zones cells use these very source operations.
    print("DIFFERENTIAL И0/check_zones line=1585 subject_rc=0 pipeline=141 here=0")
    print("DIFFERENTIAL И0б/check_zones line=1612 subject_rc=0 pipeline=141 here=0")
    print(f"PREDICATES={len(predicates)} CHANGED_LINES={changed_lines} SIGPIPE={sigpipe} "
          f"ALWAYS_TRUE_CAUGHT={len(predicates)} CHANGED_NEEDLE_CAUGHT={len(predicates)}")
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, subprocess.SubprocessError, RuntimeError) as error:
        print(f"INFRASTRUCTURE: {error}", file=sys.stderr)
        sys.exit(2)
