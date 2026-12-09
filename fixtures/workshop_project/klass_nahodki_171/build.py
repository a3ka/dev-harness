#!/usr/bin/env python3
"""Pinned existing doors + small shared construction. Mutant bindings are code."""
from pathlib import Path
import shutil
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = 'aaf59bc7b64e9016a60bee0dc04877386c5dca72'
# Grammar/registry are pinned after 232; old door construction stays on BASE.
GRAMMAR_BASE = '815cda9ff6e5c73386b70eb36da57f8c2f9de6a7'
GRAMMAR_FILES = ('scripts/lib_karta_sdachi.sh', 'scripts/karta_registry.py',
                 'registry/karta-exceptions.json', 'registry/karta-exceptions.schema.json',
                 'scripts/validate_std.sh', 'scripts/validate_std_json.py', 'ops/server/validators.tsv')
FILES = ('scripts/pre_judge.sh', 'scripts/pre_critic.sh', 'scripts/zamok_predmeta.sh',
         'scripts/lib_karta_sdachi.sh', 'scripts/profile_resolver.sh', 'scripts/next_id.sh',
         'ops/server/user/orch-tablo')


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR_NOT_UNIQUE ' + repr(old))
    return text.replace(old, new, 1)


TABLO = '''
def branch_behind(repo, branch):
    root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))))
    p = subprocess.run(['bash', root + '/scripts/profile_resolver.sh', '--repo', repo], capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError('PROFILE_UNAVAILABLE')
    data = json.loads(p.stdout)
    limit = (data.get('git') or {}).get('value', {}).get('behindWarningCommits')
    if limit is None:
        return None
    p = subprocess.run(['git', '-C', repo, 'rev-list', '--count', branch + '..origin/main'], capture_output=True, text=True)
    if p.returncode:
        raise RuntimeError('REF_UNAVAILABLE')
    fact = int(p.stdout)
    if fact > limit:  # behind-boundary
        return f'ОТСТАВАНИЕ {branch}: {fact} > {limit}'
    return None


if '--behind' in sys.argv:
    import argparse
    p = argparse.ArgumentParser()
    p.add_argument('--behind', action='store_true')
    p.add_argument('--repo', required=True)
    p.add_argument('--branch', required=True)
    args = p.parse_args()
    try:
        line = branch_behind(args.repo, args.branch)
        if line:
            print(line)
        sys.exit(0)
    except (OSError, ValueError, RuntimeError) as error:
        print('NOT_IMPLEMENTED: BEHIND_UNAVAILABLE ' + str(error), file=sys.stderr)
        sys.exit(2)

'''

# (file, old, replacement, [(cell, exact battery reason)]).
MUTATIONS = {
    'no-stop': ('scripts/lib_klass_nahodki.py', 'if len({n for n, _ in evidence}) < 2:  # second-subject', 'if True:  # second-subject', [('repeat', 'RESULT_RC')]),
    'same-subject-counts': ('scripts/lib_klass_nahodki.py', 'if len({n for n, _ in evidence}) < 2:  # second-subject', 'if len(evidence) < 2:  # second-subject', [('same-subject', 'RESULT_RC')]),
    'clean-is-block': ('scripts/lib_klass_nahodki.py', "if status != 'блок':  # block-status", 'if False:  # block-status', [('clean', 'RESULT_RC')]),
    'accept-is-fail': ('scripts/lib_klass_nahodki.py', "if text.splitlines()[0:1] != ['FAIL']:  # fail-only", 'if False:  # fail-only', [('accept', 'RESULT_RC')]),
    'foreign-repo-counts': ('scripts/lib_klass_nahodki.py', "e.get('repoId') == repo_id", 'True', [('foreign-repo', 'RESULT_RC')]),
    'arbiter-blocked': ('scripts/lib_klass_nahodki.py', "if role == 'arbiter':  # arbiter-escape", 'if False:  # arbiter-escape', [('arbiter', 'RESULT_RC')]),
    'receipt-any-author': ('scripts/lib_klass_nahodki.py', "if author == 'arbiter':  # arbiter-author", 'if True:  # arbiter-author', [('wrong-author', 'RESULT_RC')]),
    'receipt-any-scope': ('scripts/lib_klass_nahodki.py', "record['scope'] == scope and record['repoId'] == repo_id", 'True', [('wrong-scope', 'RESULT_RC')]),
    'receipt-any-class': ('scripts/lib_klass_nahodki.py', "record['class'] == klass and len(subjects) == 2", 'len(subjects) == 2', [('wrong-class', 'RESULT_RC')]),
    'wrong-diagnosis': ('scripts/lib_klass_nahodki.py', "'ОТКАЗ: ODIN_KLASS '", "'ОТКАЗ: OBJECT_UZHE_SUZHEN '", [('repeat', 'RESULT_DIAG')]),
    'receipt-any-path': ('scripts/lib_klass_nahodki.py', "if Path(path).is_relative_to(Path(verdict_dir) / 'arbitration'):  # receipt-path", 'if True:  # receipt-path', [('off-path-receipt', 'RESULT_RC'), ('project-off-path-receipt', 'RESULT_RC')]),
    'receipt-prefix-path': ('scripts/lib_klass_nahodki.py', "Path(path).is_relative_to(Path(verdict_dir) / 'arbitration')", "str(path).startswith(str(Path(verdict_dir) / 'arbitration'))", [
        ('prefix-dir-receipt', 'RESULT_RC'), ('prefix-file-receipt', 'RESULT_RC'),
        ('project-prefix-dir-receipt', 'RESULT_RC'), ('project-prefix-file-receipt', 'RESULT_RC')]),
    'receipt-case-insensitive-path': ('scripts/lib_klass_nahodki.py', "Path(path).is_relative_to(Path(verdict_dir) / 'arbitration')", "str(path).lower().startswith(str(Path(verdict_dir) / 'arbitration').lower() + '/')", [
        ('case-title-receipt', 'RESULT_RC'), ('case-upper-receipt', 'RESULT_RC'),
        ('project-case-title-receipt', 'RESULT_RC'), ('project-case-upper-receipt', 'RESULT_RC')]),
    'receipt-parts-anywhere': ('scripts/lib_klass_nahodki.py', "Path(path).is_relative_to(Path(verdict_dir) / 'arbitration')", "'arbitration' in Path(path).parts", [
        ('misplaced-component-receipt', 'RESULT_RC'), ('project-misplaced-component-receipt', 'RESULT_RC')]),
    'prejudge-unwired': ('scripts/pre_judge.sh', '# klass171-prepare\n  klass171 "$R" "$SOSTOJANIE" "$ROLE171" || exit "$?"', '# klass171-prepare\n  :', [('prepare', 'RESULT_DIAG')]),
    'precritic-unwired': ('scripts/pre_critic.sh', '# klass171-precritic\nif [ -n "$SOSTOJANIE" ]; then klass171 "$BASE" "$SOSTOJANIE" critic || exit "$?"; fi', '# klass171-precritic\n:', [('precritic', 'RESULT_DIAG')]),
    'spawn-unwired': ('scripts/zamok_predmeta.sh', 'if [ "$in_j" -eq 1 ]; then klass171 "$REPO" "$SOST" "$agent" || exit "$?"; fi', ':', [('spawn-wiring', 'RESULT_DIAG')]),
    'arbiter-prepare-blocked': ('scripts/pre_judge.sh', 'klass171 "$R" "$SOSTOJANIE" "$ROLE171"', 'klass171 "$R" "$SOSTOJANIE" critic', [('prepare-arbiter', 'RESULT_DIAG')]),
    'behind-off-by-one': ('ops/server/user/orch-tablo', 'if fact > limit:  # behind-boundary', 'if fact >= limit:  # behind-boundary', [('behind-equal', 'RESULT_STDOUT')]),
    'behind-constant': ('ops/server/user/orch-tablo', "limit = (data.get('git') or {}).get('value', {}).get('behindWarningCommits')", 'limit = 50', [('behind-above', 'RESULT_STDOUT')]),
    'historical-silent': (
        'scripts/lib_klass_nahodki.py',
        "print('ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(\n"
        "                    {'commit': commit, 'path': path, 'reason': p.stdout.strip()},\n"
        "                    ensure_ascii=False, separators=(',', ':')), file=sys.stderr)  # historical-warning",
        'pass  # historical-warning',
        [('historical-empty', 'RESULT_DIAG')]),
    'historical-swallow-errors': (
        'scripts/lib_klass_nahodki.py', 'return 2', 'return 0',
        [('historical-git-error', 'RESULT_RC'), ('historical-profile-error', 'RESULT_RC'),
         ('historical-ledger-error', 'RESULT_RC'), ('historical-record-error', 'RESULT_RC'),
         ('historical-record-schema-error', 'RESULT_RC'), ('historical-state-error', 'RESULT_RC')]),
    'historical-guess-classes': (
        'scripts/lib_klass_nahodki.py', 'continue  # historical-skip-whole',
        'p.stdout = "".join(f\'К-{n:02}\\t{"блок" if n == 6 else "н/п"}\\n\' for n in range(1, 18))\n'
        '                p.returncode = 0',
        [('historical-empty', 'RESULT_RC'), ('historical-missing-call', 'RESULT_RC'),
         ('historical-extended-status', 'RESULT_RC'), ('historical-phrase', 'RESULT_RC')]),
    'historical-stop-early': (
        'scripts/lib_klass_nahodki.py', 'continue  # historical-skip-whole', 'return 0',
        [('historical-mixed', 'RESULT_RC')]),
    'historical-only-090': (
        'scripts/lib_klass_nahodki.py',
        'if p.returncode == 1 and p.stdout and not p.stderr:  # historical-invalid',
        "if p.returncode == 1 and p.stdout and not p.stderr:  # historical-invalid\n"
        "                if 'contracts-090-' not in path:\n"
        "                    raise RuntimeError('KARTA_INVALID ' + p.stdout)",
        [('historical-empty', 'RESULT_RC'), ('historical-missing-call', 'RESULT_RC'),
         ('historical-phrase', 'RESULT_RC')]),
    'historical-warning-no-path': (
        'scripts/lib_klass_nahodki.py', "'path': path", "'path': ''",
        [('historical-empty', 'RESULT_DIAG')]),
    'historical-warning-no-commit': (
        'scripts/lib_klass_nahodki.py', "'commit': commit", "'commit': ''",
        [('historical-empty', 'RESULT_DIAG')]),
    # Production :149-151 chooses HEAD instead of the committed blob. Bind only
    # worlds where that choice changes the observable result (review Б-1/О-1).
    'blob-uses-head': (
        'scripts/lib_klass_nahodki.py',
        'karta_proverit "$text" "$3" "$4" --content',
        'karta_proverit "$text" "$3" "$4"',
        [('blob-side-fail', 'RESULT_RC'), ('blob-both-side-fail', 'RESULT_RC'),
         ('blob-archive-fail', 'RESULT_RC'), ('blob-deleted-fail', 'RESULT_RC'),
         ('blob-overwritten-fail', 'RESULT_RC'), ('blob-heavy-head', 'RESULT_RC'),
         ('blob-invalid-side', 'RESULT_DIAG'), ('blob-invalid-overwritten', 'RESULT_DIAG')]),
    # Production :230-231: non-content tool failure must not continue.
    'karta-tool-continue': (
        'scripts/lib_klass_nahodki.py',
        "raise RuntimeError('KARTA_UNAVAILABLE ' + p.stdout + p.stderr)",
        'continue', [('karta-tool-error', 'RESULT_RC')]),
    # Production :221: stderr distinguishes tool failure from invalid content.
    'karta-ignore-stderr': (
        'scripts/lib_klass_nahodki.py',
        'if p.returncode == 1 and p.stdout and not p.stderr:  # historical-invalid',
        'if p.returncode == 1 and p.stdout:  # historical-invalid',
        [('karta-stderr-error', 'RESULT_RC')]),
    # Hotfix ODIN-KLASS-UTF8: non-UTF-8 blob is skipped with an addressed warning.
    'non-utf8-warning-stdout': (
        'scripts/lib_klass_nahodki.py',
        'file=sys.stderr)  # non-utf8-warning',
        'file=sys.stdout)  # non-utf8-warning',
        [('historical-non-utf8', 'RESULT_STDOUT')]),
    'non-utf8-counts': (
        'scripts/lib_klass_nahodki.py',
        'continue  # non-utf8-skip-whole',
        'pass  # non-utf8-skip-whole',
        [('historical-non-utf8', 'RESULT_DIAG')]),
}
# Production :206-207: even an archived/deleted accept is not FAIL evidence.
MUTATIONS['accept-is-fail'][3].extend([
    ('blob-side-accept', 'RESULT_RC'), ('blob-archive-accept', 'RESULT_RC'),
    ('blob-deleted-accept', 'RESULT_RC')])


COMMON = '''
klass171() {
  python3 "$(dirname "${BASH_SOURCE[0]}")/lib_klass_nahodki.py" --repo "$1" --sostojanie "$2" --role "$3"
}
'''


def reference(dest):
    for path in FILES:
        pin = GRAMMAR_BASE if path in GRAMMAR_FILES else BASE
        data = subprocess.run(['git', '-C', str(ROOT), 'show', pin + ':' + path], check=True, capture_output=True).stdout.decode()
        if path == 'scripts/pre_judge.sh':
            data = replace(data, "# ── разбор argv", COMMON + '\n# ── разбор argv')
            data = replace(data, "MODE=''; REPO_ARG=", "ROLE171=critic\nMODE=''; REPO_ARG=")
            data = replace(data, '    --repo)', '    --role) ROLE171="$2"; is_judge_role "$ROLE171" || usage; shift 2 ;;\n    --repo)')
            data = replace(data, '  # Публикация авторской ветки:', '  # klass171-prepare\n  klass171 "$R" "$SOSTOJANIE" "$ROLE171" || exit "$?"\n\n  # Публикация авторской ветки:')
        elif path == 'scripts/pre_critic.sh':
            data = replace(data, 'REPO_ARG=""', COMMON + '\nSOSTOJANIE=""\nREPO_ARG=""')
            data = replace(data, '    --repo)', '    --sostojanie) SOSTOJANIE="$2"; shift 2 ;;\n    --repo)')
            data = replace(data, '# Контракт существует и читается', '# klass171-precritic\nif [ -n "$SOSTOJANIE" ]; then klass171 "$BASE" "$SOSTOJANIE" critic || exit "$?"; fi\n\n# Контракт существует и читается')
        elif path == 'scripts/zamok_predmeta.sh':
            data = replace(data, 'sudit() {', COMMON + '\nsudit() {')
            data = replace(data, '    if [ "$in_w" -eq 1 ]; then', '''    # klass171-spawn: before locks, D11 and any START.
    if [ "$in_j" -eq 1 ]; then klass171 "$REPO" "$SOST" "$agent" || exit "$?"; fi
    if [ "$in_w" -eq 1 ]; then''')
        elif path == 'scripts/profile_resolver.sh':
            data = replace(data, '  repo:git:canonicalRemote:required', '  repo:git:canonicalRemote:required\n  repo:git:behindWarningCommits:optional')
            data = replace(data, '  project:defaults:git:canonicalRemote:required', '  project:defaults:git:canonicalRemote:required\n  project:defaults:git:behindWarningCommits:optional')
            anchor = '# ci.workflow репо и canonicalRemote репо'
            validation = '''for spec171 in "$REPO_JSON_FD:git" "$PROJECT_JSON_FD:defaults.git"; do
  file171="${spec171%:*}"; key171="${spec171##*:}"
  jq -e --arg p "$key171" 'getpath($p|split(".")) | if has("behindWarningCommits") then .behindWarningCommits | type == "number" and . >= 0 and . == floor else true end' "$file171" >/dev/null 2>&1 || die_p 'значение вне алфавита: behindWarningCommits'
done

'''
            data = replace(data, anchor, validation + anchor)
            old = '''      if $r.git and $r.git.canonicalRemote != null then { value: { canonicalRemote: $r.git.canonicalRemote }, origin: "repo" }
      elif $p.defaults and $p.defaults.git and $p.defaults.git.canonicalRemote != null then { value: { canonicalRemote: $p.defaults.git.canonicalRemote }, origin: "project" }'''
            new = '''      if $r.git and $r.git.canonicalRemote != null then { value: ((($p.defaults.git // {}) + $r.git) | with_entries(select(.key == "canonicalRemote" or .key == "behindWarningCommits"))), origin: "repo" }
      elif $p.defaults and $p.defaults.git and $p.defaults.git.canonicalRemote != null then { value: ($p.defaults.git | with_entries(select(.key == "canonicalRemote" or .key == "behindWarningCommits"))), origin: "project" }'''
            data = replace(data, old, new)
        elif path == 'ops/server/user/orch-tablo':
            data = replace(data, 'WINDOW = int', TABLO + 'WINDOW = int')
            data = replace(data, '# ── потоки:', '''# Same pure calculation for ordinary station display, not a second threshold rule.
for ref171 in sh('git', '-C', REPO, 'for-each-ref', '--format=%(refname:short)', 'refs/remotes/origin/wip/').splitlines():
    try:
        line171 = branch_behind(REPO, ref171)
        if line171:
            print('  ' + line171)
    except (OSError, ValueError, RuntimeError) as error:
        print('  ОТСТАВАНИЕ НЕИЗВЕСТНО: ' + str(error))

# ── потоки:''')
        out = dest / path
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_text(data)
    shutil.copyfile(HERE / 'reference.py', dest / 'scripts/lib_klass_nahodki.py')
    for path in GRAMMAR_FILES:
        if path in FILES:
            continue
        data = subprocess.run(['git', '-C', str(ROOT), 'show', GRAMMAR_BASE + ':' + path],
                              check=True, capture_output=True).stdout
        out = dest / path
        out.parent.mkdir(parents=True, exist_ok=True)
        out.write_bytes(data)


def mutate(dest, name):
    path, old, new, _ = MUTATIONS[name]
    file = dest / path
    file.write_text(replace(file.read_text(), old, new))
