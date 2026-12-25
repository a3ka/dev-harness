#!/usr/bin/env python3
"""Build fixture-only full CLI candidates from the named base, never production."""
import hashlib
import json
from pathlib import Path
import re
import subprocess
import sys
sys.dont_write_bytecode = True
from catalog import BASE, MERGED, frozen, inventory

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
DATA = json.loads((HERE / 'policy.json').read_bytes())


def original(path):
    return subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':' + path],
                          check=True, capture_output=True).stdout.decode()


def one(text, before, after):
    if text.count(before) != 1:
        raise RuntimeError('ANCHOR ' + repr(before) + ': ' + str(text.count(before)))
    return text.replace(before, after)


def put(path, text):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text)


RESOLVER = r'''
# 229: optional units read from the same already-open validated profile FDs.
_judge_self="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
for _src in repo project; do
  if [ "$_src" = repo ]; then _file="$REPO_JSON_FD"; _prefix=''; else _file="$PROJECT_JSON_FD"; _prefix='defaults.'; fi
  jq -e "(.${_prefix}judges == null or (.${_prefix}judges | type) == \"object\")" "$_file" >/dev/null || die_p 'judges: object required'
  if jq -e ".${_prefix}judges | has(\"policy\")" "$_file" >/dev/null 2>&1; then
    _policy="$(jq -c ".${_prefix}judges.policy" "$_file")"
    printf '%s' "$_policy" | python3 "$_judge_self/judges_policy.py" validate >/dev/null || die_p 'judges.policy: POLICY_INVALID'
  fi
done
_judges="$(jq -nc --slurpfile r "$REPO_JSON_FD" --slurpfile p "$PROJECT_JSON_FD" '
  if ($r[0].judges // {} | has("policy")) then {"judges.policy":{value:$r[0].judges.policy,origin:"repo"}}
  elif ($p[0].defaults.judges // {} | has("policy")) then {"judges.policy":{value:$p[0].defaults.judges.policy,origin:"project"}}
  else {} end')"
MERGED="$(jq -nc --argjson old "$MERGED" --argjson judges "$_judges" '$old + $judges')"
# Hook shape belongs to 227; this additive control uses its argv-array seam.
_hook="$(jq -nc --slurpfile r "$REPO_JSON_FD" --slurpfile p "$PROJECT_JSON_FD" '
 if ($r[0].hooks // {} | has("judgeSetup")) then {"hooks.judgeSetup":{value:$r[0].hooks.judgeSetup,origin:"repo"}}
 elif ($p[0].defaults.hooks // {} | has("judgeSetup")) then {"hooks.judgeSetup":{value:$p[0].defaults.hooks.judgeSetup,origin:"project"}}
 else {} end')"
printf '%s' "$_hook" | jq -e 'all(.[]; (.value|type)=="array" and (.value|length)>0 and all(.value[]; type=="string" and (contains("\u0000")|not)))' >/dev/null || die_p 'hooks.judgeSetup: argv required'
MERGED="$(jq -nc --argjson old "$MERGED" --argjson hook "$_hook" '$old + $hook')"
'''

POLICY_START = r'''
# 229: malformed known policy fails closed before any lock/ledger mutation.
JUDGE_POLICY="$(python3 "$(dirname "${BASH_SOURCE[0]}")/judges_policy.py" resolve --repo "$REPO")" \
  || otp BITYJ_VHOD 'judges.policy: POLICY_INVALID'
'''

RETRY = r'''    if [ "$klass" = sudja ] && [ "$JUDGE_POLICY" != null ]; then
      retry_status="$(python3 "$(dirname "${BASH_SOURCE[0]}")/judges_policy.py" accounting \
        --repo "$REPO" --ledger "$LEDGER" --repo-id "$REPO_ID" --subject "$sv" --role "$rol" --object "$obj")" || {
          mutexi_snyat_vse; otp BITYJ_VHOD 'judges.policy accounting unavailable'; }
      if [ "$retry_status" = ARBITRATION_REQUIRED ] || [ "$retry_status" = BUDGET_EXHAUSTED ]; then
        mutexi_snyat_vse
        otp OBJECT_UZHE_SUZHEN "$retry_status repo=$REPO_ID subject=$sv role=$rol object=$obj"
      fi
      case "$retry_status" in
        WARNING\ *) : ;;
      esac
    fi
'''

ENV_CHECK = r'''      if [ "$first" = 'БЛОК-СРЕДЫ' ]; then
        [ "$JUDGE_POLICY" != null ] || continue
        printf '%s\n' "$blob" | grep -Eq '^СРЕДА-КОМАНДА: .+$' || continue
        printf '%s\n' "$blob" | grep -Eq '^СРЕДА-RC: ([1-9]|[1-9][0-9]|1[0-9][0-9]|2[0-4][0-9]|25[0-5])$' || continue
        return 3
      fi
'''

# Mutations target actual subject operations; every mapping is executable below.
MUTATIONS = {
    'env-counts-as-court': ('scripts/zamok_predmeta.sh',
        '$l.prichina == "obryv_bez_verdikta" or $l.prichina == "blok_sredy"',
        '$l.prichina == "obryv_bez_verdikta"', ['env-retry']),
    'env-is-interruption': ('scripts/zamok_predmeta.sh',
        "    elif [ \"$verdict_rc\" = 3 ]; then\n      prichina='blok_sredy'\n",
        "    elif [ \"$verdict_rc\" = 3 ]; then\n      prichina='obryv_bez_verdikta'\n", ['env-release']),
    'unlimited-retries': ('scripts/judges_policy.py',
        "if args.phase == 'spawn' and (interruptions > value['interruptionRetries'] or environment > value['environmentRetries']):",
        'if False:', ['interruption-cap', 'environment-cap']),
    'one-not-two': ('scripts/judges_policy.py',
        "interruptions > value['interruptionRetries']", "interruptions >= value['interruptionRetries']",
        ['second-retry']),
    'ignore-scope': ('scripts/judges_policy.py',
        "if row.get('repoId') != repo_id or row.get('subjectId') != subject:",
        'if False:', ['foreign-scope']),
    'release-oldest': ('scripts/judges_policy.py',
        'for start in reversed(starts):', 'for start in starts:', ['reused-holder']),
    'skip-hook': ('scripts/judges_policy.py', 'if hook:', 'if False:', ['setup-hook']),
    'skip-object': ('scripts/judges_policy.py',
        "if git('rev-parse', 'HEAD') != args.object:", 'if False:', ['setup-wrong-object']),
    'skip-branch': ('scripts/judges_policy.py',
        "if git('symbolic-ref', '--short', 'HEAD') != f'wip/{args.subject}/{args.role}':", 'if False:', ['setup-wrong-branch']),
    'bad-is-missing': ('scripts/judges_policy.py',
        "return None if value is None else validate(value)",
        'return None', ['policy-causal']),
}
MUTATIONS['env-opens-reviewer'] = (
    'scripts/zamok_predmeta.sh', '      [ "$_judge_rc" = 3 ] && continue\n',
    '      :\n', ['env-not-adversary'])
MUTATIONS['ignore-exhaustion-action'] = (
    'scripts/judges_policy.py',
    "print('ARBITRATION_REQUIRED' if value['onExhaustion'] == 'arbiter' else 'BUDGET_EXHAUSTED')",
    "print('ARBITRATION_REQUIRED')", ['policy-stop-action'])
MUTATIONS.update({
    'remove-exhaustion-enum': (
        'config/judges-policy.json',
        '"onExhaustion": {\n        "enum": [\n          "arbiter",\n          "stop"\n        ]\n      }',
        '"onExhaustion": {}', ['policy-exhaustion-unknown', 'policy-exhaustion-padded']),
    'phase-counts-technical': (
        'scripts/judges_policy.py',
        "substantive = sum(s['state'] == 'verdikt_zakommiten' for s in phase)",
        'substantive = len(phase)', ['phase-critic-stop-interruption', 'phase-reviewer-arbiter-environment']),
    'phase-ignores-role': (
        'scripts/judges_policy.py',
        "s.get('rol') == role and (obj is None or s.get('object') == obj)",
        "(obj is None or s.get('object') == obj)",
        ['phase-critic-stop-other-role', 'phase-adversary-arbiter-other-role']),
    'phase-off-by-one': (
        'scripts/judges_policy.py', "substantive + (args.phase == 'spawn') > limit",
        "substantive + (args.phase == 'spawn') >= limit",
        ['phase-critic-stop-below', 'phase-reviewer-arbiter-below']),
    'phase-no-limit': (
        'scripts/judges_policy.py', "if limit is not None and substantive + (args.phase == 'spawn') > limit:",
        'if False:', ['phase-critic-stop-one', 'phase-adversary-arbiter-one']),
    'g4-refuses-spawn': (
        'scripts/zamok_predmeta.sh', 'WARNING\\ *) : ;;',
        'WARNING\\ *) mutexi_snyat_vse; otp ARBITRATION_REQUIRED \"${retry_status#* }\" ;;',
        ['phase-critic-stop-one', 'own229-warning-journal']),
    'g4-no-account': (
        'scripts/judges_policy.py',
        "stream.write(json.dumps(record, ensure_ascii=False, sort_keys=True) + '\\n')",
        'pass', ['phase-adversary-arbiter-at', 'own229-warning-journal']),
    'g4-no-arbiter': (
        'scripts/judges_policy.py', "action = 'ARBITRATION_REQUIRED'",
        "action = 'STOP'", ['phase-reviewer-stop-above', 'own229-warning-journal']),
    'g4-refuses-freeze': (
        'scripts/judges_policy.py', "print('WARNING ' + message)",
        "print('WARNING ' + message)\n        if args.phase == 'freeze':\n            return 1",
        ['own229-warning-journal']),
    'g4-freeze-skips-open': (
        'scripts/judges_policy.py',
        "substantive += sum(s['state'] == 'open' for s in phase)",
        'substantive += 0', ['own229-warning-journal']),
    'phase-resets-on-object': (
        'scripts/judges_policy.py',
        'phase = rounds(Path(args.ledger), args.repo_id, args.subject, args.role, None)',
        'phase = rounds(Path(args.ledger), args.repo_id, args.subject, args.role, args.object)',
        ['phase-critic-stop-other-object', 'phase-reviewer-arbiter-other-object']),
})
MUTATIONS.update({
    'retry-without-start': (
        'scripts/zamok_predmeta.sh',
        '      >> "$LEDGER"\n    printf \'PUSCHEM',
        '      | cat >/dev/null\n    printf \'PUSCHEM',
        ['own229-retries-interruption', 'own229-retries-environment']),
    'retry-counts-substantive': (
        'scripts/judges_policy.py',
        "substantive = sum(s['state'] == 'verdikt_zakommiten' for s in phase)",
        'substantive = len(phase)', ['own229-retries-interruption', 'own229-retries-environment']),
    'retry-renames-position': (
        'scripts/zamok_predmeta.sh',
        'jq -nc --arg t START --arg r "$REPO_ID"',
        'jq -nc --arg t internal_retry --arg r "$REPO_ID"',
        ['own229-retries-interruption', 'own229-retries-environment']),
})
MUTATIONS.update({
    'station-policy-absent': (
        'harness.project.json', '"judges": {\n    "policy": "station"\n  }',
        '"judges": {}', ['station-policy']),
    'hook-launch-policy-invalid': (
        'scripts/judges_policy.py',
        "        except OSError as error:\n            hook_rc = 127 if isinstance(error, FileNotFoundError) else 126\n"
        "            print(f'БЛОК-СРЕДЫ: hooks.judgeSetup rc={hook_rc}', file=sys.stderr)\n"
        "            print(f'HOOK_COMMAND={json.dumps(hook)}: {error}', file=sys.stderr)\n            return 2",
        "        except OSError:\n            raise",
        ['setup-hook-missing', 'setup-hook-not-executable']),
})
MUTATIONS.update({
    'grant-ignored': (
        'scripts/judges_policy.py', 'if not technical_grant(args, states):', 'if True:',
        ['grant-interruption', 'grant-environment', 'grant-stop']),
    'grant-reusable': (
        'scripts/judges_policy.py',
        "            spent.add(current)\n            granted = False\n            continue\n",
        '            continue\n',
        ['grant-second-use', 'grant-replayed-row']),
    # R-1411: право разовое на КАЖДЫЙ owner-коммит — израсходованный коммит не
    # возвращается повтором строки, а новый коммит даёт ровно одно право.
    'grant-spent-replay': (
        'scripts/judges_policy.py',
        '        if authorization in spent:\n            continue\n', '',
        ['grant-replayed-row']),
    'grant-once-ever': (
        'scripts/judges_policy.py',
        "            spent.add(current)\n            granted = False\n            continue\n",
        '            return False\n',
        ['grant-new-commit']),
    'grant-ignore-address': (
        'scripts/judges_policy.py',
        'if not all(row.get(key) == value for key, value in address.items()):',
        'if False:',
        ['grant-other-repo', 'grant-other-subject', 'grant-other-role', 'grant-other-object']),
    'grant-trust-unpublished': (
        'scripts/judges_policy.py', 'if ancestor.returncode:', 'if False:',
        ['grant-unpublished']),
    'grant-trust-ledger': (
        'scripts/judges_policy.py', 'if grant_lines == [canonical.encode()]:',
        'if True:', ['grant-forged-message', 'grant-owner-mismatch']),
    'grant-no-intent': (
        'scripts/judges_policy.py',
        "if not isinstance(decision, str) or not re.fullmatch('R-[0-9]+/V-[0-9]+', decision):",
        'if False:', ['grant-malformed']),
    'grant-content-bypass': (
        'scripts/judges_policy.py',
        "if any(s['state'] == 'verdikt_zakommiten' for s in states):",
        'if False:', ['grant-content-limit']),
    'grant-no-kind': (
        'scripts/judges_policy.py',
        "if row.get('t') != 'SANKCIJA' or row.get('kind') != 'tekhnicheskij-dopusk':",
        "if row.get('t') != 'SANKCIJA':", ['grant-ordinary-sanction']),
    'grant-as-d11': (
        'scripts/zamok_predmeta.sh',
        '.rol == $roli and .object == $o and .kind != "tekhnicheskij-dopusk")',
        '.rol == $roli and .object == $o)', ['grant-content-repeat']),
    'grant-rewrite-history': (
        'scripts/judges_policy.py', '    return granted\n',
        "    if granted:\n        Path(args.ledger).write_bytes(b'')\n    return granted\n",
        ['grant-interruption']),
    'grant-extra-field-accepted': (
        'scripts/judges_policy.py', 'if row != expected:', 'if False:',
        ['grant-extra-field']),
    'context-skips-same-role': (
        'context.py', 'if any(overlaps(path, other) for author, other in foreign)',
        'if any(overlaps(path, other) and role != author for author, other in foreign)',
        ['context-same-role']),
    'context-word-role-only': (
        'context.py', "ROLE = r'[A-Za-z0-9_-]+'", "ROLE = r'\\w+'",
        ['context-hyphen-role']),
    'context-one-way-parent': (
        'context.py', " or other.startswith(path + '/')", '',
        ['context-own-parent']),
    'context-no-foreign-parent': (
        'context.py', " or path.startswith(other + '/')", '',
        ['context-foreign-parent']),
})
MUTATIONS.update({
    'grant-read-replaced-objects': (
        'scripts/judges_policy.py',
        "git = ['git', '--no-replace-objects', '-C', args.repo]",
        "git = ['git', '-C', args.repo]", ['grant-git-replace']),
    'grafts-env-enabled': (
        'scripts/judges_policy.py',
        "git_env = {**os.environ, 'GIT_GRAFT_FILE': os.devnull}",
        "git_env = dict(os.environ)", ['grant-git-grafts', 'grant-git-grafts-env']),
    'grant-normalize-crlf': (
        'scripts/judges_policy.py', "message.split(b'\\n')",
        "message.replace(b'\\r\\n', b'\\n').split(b'\\n')", ['grant-crlf-line']),
    'grant-first-of-many': (
        'scripts/judges_policy.py', 'if grant_lines == [canonical.encode()]:',
        'if canonical.encode() in grant_lines:', ['grant-two-lines']),
    'grant-collapse-duplicate-key': (
        'scripts/judges_policy.py', 'if len(pairs) != len(dict(pairs)):',
        'if False:', ['grant-duplicate-key']),
    'grant-owner-type-only': (
        'scripts/judges_policy.py',
        "if not isinstance(decision, str) or not re.fullmatch('R-[0-9]+/V-[0-9]+', decision):",
        'if not isinstance(decision, str):', ['grant-owner-suffix']),
})
# Same public positive control for each newly weakened predicate.
MUTATION_CONTROLS = {name: ['grant-interruption'] for name in (
    'grant-read-replaced-objects', 'grant-normalize-crlf', 'grant-first-of-many',
    'grant-collapse-duplicate-key', 'grant-owner-type-only', 'grafts-env-enabled')}

for _path, _rules in DATA['norms'].items():
    for _g, _line in _rules.items():
        _case = f'norm-{_g}-{Path(_path).stem}'
        MUTATIONS[_case] = (_path, _line + '\n', '', [_case])


def build():
    model = HERE / 'model'
    helper = (model / 'judges_policy.py').read_text()
    helper = one(helper, "    from jsonschema import Draft202012Validator\n",
                 "    if value == 'station':\n        value = load_config()['defaults']\n    from jsonschema import Draft202012Validator\n")
    put(model / 'scripts/judges_policy.py', helper)
    put(model / 'context.py', (HERE / 'context.py').read_text())
    put(model / 'config/judges-policy.json', json.dumps(DATA, ensure_ascii=False, indent=2) + '\n')
    station = json.loads((ROOT / 'harness.project.json').read_bytes())
    station.pop('contextPack', None)
    station['ci'] = {'workflow': 'ci.yml'}
    station['judges'] = {'policy': 'station'}
    put(model / 'harness.project.json', json.dumps(station, ensure_ascii=False, indent=2) + '\n')
    layer = json.loads((ROOT / 'registry/harness-project.json').read_bytes())
    layer['defaults'].pop('contextPack', None)
    layer['defaults'].pop('judges', None)
    layer['defaults']['ci'] = {'workflow': 'ci.yml'}
    put(model / 'registry/harness-project.json', json.dumps(layer, ensure_ascii=False, indent=2) + '\n')
    put(model / 'ci.yml', 'name: fixture\n')
    resolver = original('scripts/profile_resolver.sh')
    resolver = one(resolver, "  repo:pack:maxBytes:optional\n", "  repo:pack:maxBytes:optional\n  repo:judges:optional\n  repo:judges:policy:optional\n  project:defaults:judges:optional\n  project:defaults:judges:policy:optional\n  repo:hooks:optional\n  repo:hooks:judgeSetup:optional\n  project:defaults:hooks:optional\n  project:defaults:hooks:judgeSetup:optional\n")
    resolver = one(resolver, ' sourceCanon pack"', ' sourceCanon pack judges hooks"')
    resolver = one(resolver, '_BAD_KIND_ROW=', RESOLVER + '\n_BAD_KIND_ROW=')
    resolver = one(resolver, '_CW_PATH_TMP=$(mktemp)\n', r'''TMPDIR="${TMPDIR:-$REPO/tmp}"
mkdir -p -- "$TMPDIR" || die_p 'TMPDIR_UNWRITABLE'
export TMPDIR
_CW_PATH_TMP=$(mktemp) || die_p 'TMPDIR_UNWRITABLE'
''')
    put(model / 'scripts/profile_resolver.sh', resolver)
    lock = original('scripts/zamok_predmeta.sh')
    for code in MERGED:
        lock = re.sub(r'\botp ' + code + r'\b', 'otp BITYJ_VHOD', lock)
    lock = one(lock, 'ts_now() {', POLICY_START + '\nts_now() {')
    lock = one(lock, '$l.prichina == "obryv_bez_verdikta" then',
               '$l.prichina == "obryv_bez_verdikta" or $l.prichina == "blok_sredy" then')
    lock = one(lock, '    [ "$(stare_holder "$h")" = \'yield\' ] && return 0\n', r'''    if [ "$JUDGE_POLICY" != null ]; then
      _judge_obj="$(jq -rs --arg h "$h" --arg r "$REPO_ID" --arg n "$1" '[.[] | select(.t=="START" and .holder==$h and .repoId==$r and .subjectId==$n)] | last | .object' "$LEDGER")"
      verdict_sessii "$1" "$h" "$2" "$_judge_obj"; _judge_rc=$?
      [ "$_judge_rc" = 3 ] && continue
    fi
    [ "$(stare_holder "$h")" = 'yield' ] && return 0
''')
    lock = one(lock, '    # [D11 uzhe-suzhen] повторный круг', RETRY + '    # [D11 uzhe-suzhen] повторный круг')
    lock = one(lock, '              and .rol == $roli and .object == $o)',
               '              and .rol == $roli and .object == $o and .kind != "tekhnicheskij-dopusk")')
    lock = one(lock, 'case "$first" in accept|FAIL)', 'case "$first" in accept|FAIL|БЛОК-СРЕДЫ)')
    lock = one(lock, '      return 0\n    done < <(git -C "$REPO" diff-tree',
               ENV_CHECK + '      return 0\n    done < <(git -C "$REPO" diff-tree')
    lock = one(lock, '    if verdict_sessii "$NNN_ARG" "$h_holder" "$h_rol" "$h_obj"; then\n',
               '    verdict_sessii "$NNN_ARG" "$h_holder" "$h_rol" "$h_obj"; verdict_rc=$?\n    if [ "$verdict_rc" = 0 ]; then\n')
    lock = one(lock, "      prichina='verdikt_zakommiten'\n    else\n", "      prichina='verdikt_zakommiten'\n    elif [ \"$verdict_rc\" = 3 ]; then\n      prichina='blok_sredy'\n    else\n")
    put(model / 'scripts/zamok_predmeta.sh', lock)
    pre = original('scripts/pre_judge.sh')
    pre = one(pre, 'set -uo pipefail\n', r'''set -uo pipefail
if [ "${1:-}" = setup ]; then
  shift
  exec python3 "$(dirname "${BASH_SOURCE[0]}")/judges_policy.py" setup "$@"
fi
''')
    put(model / 'scripts/pre_judge.sh', pre)
    # Static delivery cells prove the norm exists, not an LLM's compliance.
    for path, rules in DATA['norms'].items():
        put(model / path, '## Политика судей 229\n\n' + '\n'.join(rules.values()) + '\n')
    for name, (path, before, after, _) in MUTATIONS.items():
        put(HERE / 'stabs' / name / path, one((model / path).read_text(), before, after))
    carriers = [p for p in model.rglob('*') if p.is_file()] + [p for p in (HERE / 'stabs').rglob('*') if p.is_file()]
    manifest = {'base': BASE, 'frozen': frozen(), 'refusals': dict(inventory(original('scripts/zamok_predmeta.sh'))),
                'fates': {code: ('BITYJ_VHOD' if code in MERGED else code)
                          for code in inventory(original('scripts/zamok_predmeta.sh'))},
                'nositeli': {str(p.relative_to(HERE)): hashlib.sha256(p.read_bytes()).hexdigest() for p in sorted(carriers)},
                'stab_controls': MUTATION_CONTROLS,
                'stab_vhod': {name: values[3] for name, values in MUTATIONS.items()}}
    put(HERE / 'source.json', json.dumps(manifest, ensure_ascii=False, indent=2) + '\n')
    print('CARRIERS', len(carriers), 'STABS', len(MUTATIONS), 'LINKS', sum(len(v[3]) for v in MUTATIONS.values()))


if __name__ == '__main__':
    build()
