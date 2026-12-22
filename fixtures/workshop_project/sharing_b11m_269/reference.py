"""Pinned baseline and satisfiability model. Production is never rewritten here."""
from pathlib import Path
import subprocess

ROOT = Path(__file__).resolve().parents[3]
BASE = '76deca2db12b81b8d3e340f72f63ed7490c63779'
BATTERY = 'fixtures/workshop_project/red_profil_dva_sloja.sh'
RESOLVER = 'scripts/profile_resolver.sh'
FOOTER = '\nrun_stub_pack || exit 1\n'
START = 'cell_b11m() {'
END = '\n# ── КЛЕТКИ СЛИЯНИЯ barriers'


def blob(path):
    return subprocess.check_output(['git', '-C', str(ROOT), 'show', BASE + ':' + path], text=True)


def split_cell(source):
    if source.count(START) != 1 or source.count(END) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: b11m boundary')
    head, tail = source.split(START)
    cell, rest = tail.split(END, 1)
    return head, START + cell, END + rest


def definitions(source):
    if source.count(FOOTER) != 1:
        raise RuntimeError('NOT_IMPLEMENTED: battery footer')
    return source.split(FOOTER)[0]


def model(source, stub=None):
    head, cell, tail = split_cell(source)
    # Reuse the already exercised b11 synchronous readlink seam (054 round 7).
    # At pathname readlink: capture the internal target, replace the link, return
    # the captured target. Open runs only after return, independent of scheduler.
    shim_start = "  cat > \"$shimdir/setup.sh\" <<'SHIM'\n"
    shim = source.split(shim_start, 1)[1].split('\nSHIM\n', 1)[0]
    # 059 also calls readlink -z: pass unrelated requests through byte-for-byte.
    # Command substitution in the old b11 shim would strip its NUL terminator.
    passthrough = '''  case "${@: -1}" in
    *harness.project.json) ;;
    *) /usr/bin/readlink "$@"; return $? ;;
  esac
'''
    shim = shim.replace('  local result\n', passthrough + '  local result\n', 1)
    race_start = '  (\n    local n=0\n'
    left, right = cell.split(race_start, 1)
    _, right = right.split('  local RACE_N=128 ok=0 refused=0 leak=0\n', 1)
    right = right.split('  kill "$swap_pid"', 1)[0]
    right = right.replace('    out="$(HARNESS_PROJECT_LAYER_ROOT=',
                          '    rm -f "$r/harness.project.json"\n'
                          '    ln -s "$internal" "$r/harness.project.json"\n'
                          '    out="$(B11_EXTERNAL="$external" BASH_ENV="$shimdir/setup.sh" HARNESS_PROJECT_LAYER_ROOT=')
    conclusion = '''  printf 'b11m: ok=%d refused=%d leak=%d (RACE_N=%d, мутант check-then-open)\\n' "$ok" "$refused" "$leak" "$RACE_N" >&2
  [ "$leak" -eq "$RACE_N" ]
}
'''
    setup = '  local shimdir="$WORK/b11m-shim"\n  mkdir -p "$shimdir"\n'
    setup += shim_start + shim + '\nSHIM\n'
    generated = left + setup + '  local RACE_N=128 ok=0 refused=0 leak=0\n' + right + conclusion
    if stub == 'probabilistic':
        generated = cell
    elif stub == 'barrier-removed':
        generated = generated.replace('BASH_ENV="$shimdir/setup.sh"', '')
    elif stub == 'alternator-pass':
        generated = generated.replace('B11_EXTERNAL="$external"', 'B11_EXTERNAL=""')
    elif stub == 'threshold-zero':
        generated = generated.replace('[ "$leak" -eq "$RACE_N" ]', '[ "$leak" -ge 0 ]')
    elif stub == 'readlink-text-only':
        generated = generated.replace(passthrough, '')
    elif stub == 'counter-only':
        generated = '''cell_b11m() {
  local RACE_N=128
  printf 'b11m: ok=0 refused=0 leak=%d (RACE_N=%d, мутант check-then-open)\\n' "$RACE_N" "$RACE_N" >&2
  return 0
}
'''
    elif stub is not None:
        raise RuntimeError('NOT_IMPLEMENTED: unknown stub ' + stub)
    return head + generated + tail
