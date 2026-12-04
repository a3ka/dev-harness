"""Addressed mutations exercise the public pack gate and its trusted canon."""
import contextlib
import io
import subprocess
import time

from preservation import Canon, FORMAT_COMMENT, WORK_START

# Exact arbitration replays; assignment to each operation is executable here.
REPLAYS = {
    'diff_c8': ("grep -Fq 'profile ОТКАЗ: значение вне алфавита: packs: <string>'", "grep -Fq 'profile ОТКАЗ:'"),
    'diff_c9': ("grep -Fq 'profile ОТКАЗ: значение вне алфавита: packs: Bad Pack!'", "grep -Fq 'profile ОТКАЗ:'"),
    'diff_c6': ("grep -Fxq 'METERING_ROLE=orchestrator'", "grep -Fq 'METERING_ROLE='"),
    'check_c8': ('[ "$rc" -eq 0 ]', '[ "$rc" -ge 0 ]'),
}
OPERATIONS = {
    'check_c1': ('grep -Fxq "$P1HOME_LINE"', 'grep -Fq "$P1HOME_LINE"'),
    'diff_c1': ('grep -Fxq "$P1HOME_LINE"', 'grep -Fq "$P1HOME_LINE"'),
    'check_c2': ('[ -n "$a" ]', '[ -n "always" ]'),
    'diff_c2': ('[ "$a" != "$b" ]', '[ -n "$a" ]'),
    'check_c3': ('[ "$rc" -eq 0 ]', '[ "$rc" -ge 0 ]'),
    'diff_c3': ('[ "$rc" -eq 1 ]', '[ "$rc" -ge 0 ]'),
    'check_c4': ('[ "$rc" -ne 0 ]', 'true'),
    'diff_c4': ('"$R1" >/dev/null 2>&1', '"$R1" >/dev/null 2>&1 || true'),
    'check_c5': ('[ -d "$SLOCK" ]', 'true'),
    'diff_c5': ('[ ! -d "$SLOCK" ]', 'true'),
    'check_c6': ("grep -Fxq 'METERING_PROJECT=p1'", "grep -Fq 'METERING_PROJECT='"),
    'diff_c6': REPLAYS['diff_c6'],
    'check_c7': ('.packs.value == [] and .packs.origin == "project"', '.packs != null'),
    'diff_c7': ('.packs.value == [] and .packs.origin == "project"', '.packs != null'),
    'check_c8': REPLAYS['check_c8'],
    'diff_c8': REPLAYS['diff_c8'],
    'check_c9': ('[ "$rc" -eq 0 ]', '[ "$rc" -ge 0 ]'),
    'diff_c9': REPLAYS['diff_c9'],
    'check_c10': ('[ "$rc" -eq 0 ]', '[ "$rc" -ge 0 ]'),
    'diff_c10': ('[ "$rc" -eq 1 ]', '[ "$rc" -ge 0 ]'),
    'check_c11': ('[ "$rc" -eq 0 ]', '[ "$rc" -ge 0 ]'),
    'diff_c11': ('[ "$rc" -eq 1 ]', '[ "$rc" -ge 0 ]'),
    'check_c12': ('[ "$rc" -eq 0 ]', '[ "$rc" -ge 0 ]'),
    'diff_c12': ('[ "$rc" -eq 1 ]', '[ "$rc" -ge 0 ]'),
    'check_c13': ('[ "$succ" -gt 1 ]', '[ "$succ" -ge 0 ]'),
    'diff_c13': ('[ "$succ" -eq 1 ]', '[ "$succ" -ge 0 ]'),
}
DEPENDENCIES = {
    'W3_TAIL': ('Вторая сессия на том же корне запрещена (Н-108): заверши её или работай в другом клоне', 'busy'),
    'w3_line': ("printf 'workshop ОТКАЗ: на корне %s уже идёт сессия (pid %s). %s'", "printf 'workshop ОТКАЗ: %s %s %s'"),
    'P1HOME_LINE': ('P1HOME_LINE="HOME=$WORK/base/dev-harness-projects/p1/home"', 'P1HOME_LINE="HOME="'),
    'stub_live': ('local db="$1"', 'local db="$WORK/d1"'),
    'input': ('repo_make "$R8" r8 \'"core"\'', 'repo_make "$R8" r8 \'[]\''),
    'stub-workshop': ('export METERING_ROLE="orchestrator"', 'export METERING_ROLE="other"'),
    'stub-resolver': ('packs: <%s>', 'packs:'),
    'layer_make': ('"projectId":"%s"', '"projectId":"p1"'),
    'repo_make': ('"repoId":"%s"', '"repoId":"r1"'),
    'loop': ('for n in c1 c2 c3', 'for n in c1 c1 c3'),
    'shell-mode': ('set -uo pipefail', 'set -u'),
    'adjacent-trap': ('CLEANUP_PID=$BASHPID', 'CAUGHT=13; CLEANUP_PID=$BASHPID'),
    'adjacent-dead': ('rm -f "$WORK/dead-ready"', 'true; rm -f "$WORK/dead-ready"'),
    'adjacent-path': ('grep -Fxq "$P1HOME_LINE"', 'true || grep -Fxq "$P1HOME_LINE"'),
}


def need(ok, reason):
    if not ok:
        raise RuntimeError(reason)


def function_mutation(text, name, old, new):
    start = text.index(name + '() {')
    first_end = text.index('\n', start)
    end = first_end if text[start:first_end].endswith('}') else text.index('\n}', first_end) + 2
    body = text[start:end]
    need(body.count(old) == 1, f'MUTATION_ANCHOR {name}')
    return text[:start] + body.replace(old, new) + text[end:]


def run_replays(probe, repo, directory):
    model = probe.honest_pack(repo)
    failures = []
    for name, (old, new) in REPLAYS.items():
        target = directory / name
        target.mkdir()
        start = time.monotonic()
        red = probe.pack_checks(function_mutation(model, name, old, new), target, 'judge')
        expected = {'pack-judge-preservation'}
        caught = red == expected
        print(f'REPLAY {name} caught={caught} failures={sorted(red)} seconds={time.monotonic()-start:.3f}')
        if not caught:
            failures.append(name)
    print(f'REPLAYS {len(REPLAYS)} CAUGHT {len(REPLAYS)-len(failures)}')
    return 1 if failures else 0


def run_stabs(probe, directory):
    canon = Canon()
    model = canon.model()
    need(canon.accepts(model), 'CANON_HONEST_MODEL_RED')
    # Each allowed slot is separately exercised, including original neighbors;
    # every byte not in the finite allowlist remains part of the comparison.
    greens = 0
    for start, stop, alternatives in canon.slots:
        for replacement in alternatives:
            text = canon.base[:start] + replacement + canon.base[stop:]
            need(canon.accepts(text), f'CANON_EQUIVALENT_RED {start}')
            greens += 1
    formatted = model.replace('#!/usr/bin/env bash\n', '#!/usr/bin/env bash\n' + FORMAT_COMMENT, 1)
    need(canon.accepts(formatted), 'CANON_FORMAT_RED')
    cases = {}
    for name, (old, new) in OPERATIONS.items():
        cases[name] = function_mutation(model, name, old, new)
    for name, (old, new) in DEPENDENCIES.items():
        need(old in model, f'DEPENDENCY_ANCHOR {name}')
        cases['dependency-' + name] = model.replace(old, new, 1)
    # Honest section is not an unexamined hole. Mutation only adds an early
    # success within each existing function (including inline h10/h11).
    for n in range(1, 18):
        name = f'h{n}'
        cases[name] = model.replace(name + '() {', name + '() { return 0;', 1)
        need(cases[name] != model, f'HONEST_ANCHOR {name}')
    for name, text in cases.items():
        target = directory / ('canon-' + name)
        target.mkdir()
        # Public pack gate must reject before running even an expensive body.
        with contextlib.redirect_stdout(io.StringIO()) as output:
            red = probe.pack_checks(text, target, 'judge')
        need(red == {'pack-judge-preservation'}, f'CANON_STAB_NOT_CAUGHT {name} {red}')
        need('PRESERVATION_MISMATCH' in output.getvalue(), f'CANON_WRONG_DIAGNOSIS {name}')
        print(f'CANON STAB {name} caught=pack-judge-preservation')
    # Exercise the actual allowed path pipeline on exports below an external
    # dev-harness-sessions ancestor and on a selected forbidden descendant.
    command = '''grep -E '^(HOME|HARNESS_SESSION_HOME|HARNESS_SCRATCH|XDG_STATE_HOME)=' | grep -Fq "$1/dev-harness-sessions/"'''
    base = '/outer/dev-harness-sessions/disposable/base'
    for value, expected in ((base + '/dev-harness-projects/p1/home', 1),
                            (base + '/dev-harness-sessions/foreign/home', 0)):
        result = subprocess.run(['bash', '-c', command, 'path-control', base],
                                input='HOME=' + value + '\n', text=True, capture_output=True, check=False)
        need(result.returncode == expected, 'CANON_PATH_CONTROL_RED')
    print(f'CANON OPERATIONS {len(OPERATIONS)} DEPENDENCIES {len(DEPENDENCIES)} HONEST 17 CAUGHT {len(cases)} GREEN_SLOTS {greens} FORMAT 1 PATH 2')
