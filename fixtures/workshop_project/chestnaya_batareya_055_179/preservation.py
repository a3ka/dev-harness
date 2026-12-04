"""Finite packaging canon, derived only from the pinned trusted Git object.

This is a byte-template with enumerated edit slots, not a Bash parser or a
semantic-equivalence claim. All bytes outside those slots remain protected,
including heredocs, helpers, inputs, loops and the entire honest section.
"""
import re
import subprocess
from pathlib import Path

BASE = "7814f732a0f1a8d8eb67f2dae2ec44018ff1e36a"
BATTERY = "fixtures/workshop_project/red_izoljacija_projectid.sh"
TRUSTED_REPO = Path(__file__).resolve().parents[3]
WORK_START = 'WORK="$(mktemp -d)"'
PACK_EQUIVALENTS = (
    'WORK="$(mktemp -d -p "$TMPDIR")"',
    'WORK="$(mktemp -d "$TMPDIR/x.XXXXXX")"',
)
BAD_TRAP = 'trap \'rm -rf "$WORK"\' EXIT'
MODEL_TRAP = 'CLEANUP_PID=$BASHPID\ntrap \'[ "$BASHPID" != "$CLEANUP_PID" ] || rm -rf "$WORK"\' EXIT'
DEAD_START = 'sleep 30 & DEAD=$!; kill "$DEAD" 2>/dev/null; wait "$DEAD" 2>/dev/null'
MODEL_DEAD_START = '''rm -f "$WORK/dead-ready"
  (trap - EXIT; touch "$WORK/dead-ready"; exec sleep 30) & DEAD=$!
  while [ ! -f "$WORK/dead-ready" ]; do sleep 0.001; done
  kill "$DEAD" 2>/dev/null; wait "$DEAD" 2>/dev/null'''
PATH_PREDICATE = "'^(HOME|HARNESS_SESSION_HOME|HARNESS_SCRATCH|XDG_STATE_HOME)=.*dev-harness-sessions'"
MODEL_PATH_PREDICATE = "'^(HOME|HARNESS_SESSION_HOME|HARNESS_SCRATCH|XDG_STATE_HOME)='"
FORMAT_COMMENT = '# 179: packaging only\n'


def snapshot():
    result = subprocess.run(
        ["git", "-C", str(TRUSTED_REPO), "show", f"{BASE}:{BATTERY}"],
        capture_output=True, text=True, check=False)
    if result.returncode:
        raise RuntimeError(f"SNAPSHOT_ABSENT {BASE}:{BATTERY}")
    return result.stdout


class Canon:
    def __init__(self):
        self.base = snapshot()
        # Each slot is anchored to its position in the trusted baseline, never
        # discovered from candidate definitions. Adjacent bytes are not holes.
        slots = []

        def slot(old, alternatives, count):
            starts = [m.start() for m in re.finditer(re.escape(old), self.base)]
            if len(starts) != count:
                raise RuntimeError(f"CANON_SEAM_CHANGED {old!r}: {len(starts)} != {count}")
            for start in starts:
                slots.append((start, start + len(old), (old, *alternatives)))

        slot('#!/usr/bin/env bash\n', ('#!/usr/bin/env bash\n' + FORMAT_COMMENT,), 4)
        # The above shebang slots include embedded script headers; inserting
        # this exact comment there is also a harmless, finite formatting form.
        slot(WORK_START, PACK_EQUIVALENTS, 1)
        slot(BAD_TRAP, (MODEL_TRAP,), 1)
        slot(DEAD_START, (MODEL_DEAD_START,), 3)
        for dump, base, count in (("d1", "$WORK/base", 2), ("h7", "$hbase", 1)):
            old = f'grep -Eq {PATH_PREDICATE} "$WORK/{dump}.env"'
            new = (f'grep -E {MODEL_PATH_PREDICATE} "$WORK/{dump}.env"'
                   f' | grep -Fq "{base}/dev-harness-sessions/"')
            slot(old, (new,), count)
        slot("grep -Fq 'dev-harness-sessions'\n}",
             ('grep -Fq "$hbase/dev-harness-sessions/"\n}',), 1)
        for old, new in (
            ('СТАБ-ПАК (9 обманных стабов', 'СТАБ-ПАК (13 обманных стабов'),
            ('клетки h1..h13', 'клетки h1..h17'),
            ('стаб-пак пойман (9/9) И честная часть зелёная (13/13)',
             'стаб-пак пойман (13/13) И честная часть зелёная (17/17)'),
            ('стаб-пак: клетки c1..c9,', 'стаб-пак: клетки c1..c13,'),
        ):
            slot(old, (new,), self.base.count(old))
        slots.sort()
        pieces = []
        end = 0
        for start, stop, alternatives in slots:
            if start < end:
                raise RuntimeError("CANON_OVERLAPPING_SLOTS")
            pieces.extend((re.escape(self.base[end:start]),
                           '(?:' + '|'.join(re.escape(x) for x in alternatives) + ')'))
            end = stop
        pieces.append(re.escape(self.base[end:]))
        self.pattern = re.compile(''.join(pieces))
        self.slots = tuple(slots)

    def accepts(self, text):
        return self.pattern.fullmatch(text) is not None

    def model(self):
        text = self.base.replace(BAD_TRAP, MODEL_TRAP).replace(DEAD_START, MODEL_DEAD_START)
        for dump, base in (("d1", "$WORK/base"), ("h7", "$hbase")):
            text = text.replace(
                f'grep -Eq {PATH_PREDICATE} "$WORK/{dump}.env"',
                f'grep -E {MODEL_PATH_PREDICATE} "$WORK/{dump}.env"'
                f' | grep -Fq "{base}/dev-harness-sessions/"')
        return text.replace("grep -Fq 'dev-harness-sessions'\n}",
                            'grep -Fq "$hbase/dev-harness-sessions/"\n}')
