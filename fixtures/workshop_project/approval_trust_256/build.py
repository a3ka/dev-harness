#!/usr/bin/env python3
"""Исторический субъект + адресная дельта; production не изменяется."""
from pathlib import Path
import subprocess

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = 'c0fdb4b2d6b9b837282af245bc41fd1188aefa57'
SUBJECT = 'scripts/check_architecture_contract.sh'
CALL = '  out="$(cd "$ARCH187_MODEL_DIR" && node tooling/checks/cli.js check --base "$ARCH187_SNAPSHOT" --base-digest "$digest" 2>"${errf:-/dev/null}")" || rc=$?'
PREPARE = '''  local trust="" root pin
  local -a trust_args=()
  if [ -f "$ARCH187_MODEL_DIR/tooling/checks/approval-channel.js" ]; then
    root="${ARCHITECTURE_ROOT:-}"
    [ -n "$root" ] || root="$(jq -r '.clone // empty' "$repo/architecture.lock.json")"
    pin="$(arch187_pin "$repo")"
    # root сохраняет смысл относительно cwd двери, не каталога git -C fetch.
    root="$(cd -- "$root" && pwd -P)" || return 2
    trust="$ARCH187_MODEL_DIR/.approval-trust.json"
    # Частный Git-мир нужен и channel, и историческому anchor approvals.js.
    # Единственный protectedRef — точный pin, не изменяемый origin/main донора.
    if ! git init --bare -q "$ARCH187_MODEL_DIR/.git" ||
       ! git -C "$ARCH187_MODEL_DIR" fetch -q --no-tags "$root" "$pin" ||
       ! git -C "$ARCH187_MODEL_DIR" update-ref refs/remotes/origin/main "$pin" ||
       ! node - "$ARCH187_MODEL_DIR/tooling/checks/approval-channel.js" "$trust" "$ARCH187_MODEL_DIR" <<'NODE256'
const { prepareApprovalTrust } = require(process.argv[2]);
prepareApprovalTrust(process.argv[3], process.argv[4]);
NODE256
    then
      ARCH187_REFUSAL="ARCH_NOT_EVALUATED: канал доверия закреплённой модели не подготовлен"
      return 2
    fi
    trust_args=(--approval-trust "$trust")
  fi
'''
TRUST_CALL = CALL.replace('"$digest" 2>', '"$digest" "${trust_args[@]}" 2>')
# Н-39: различающий вход и честный сосед принадлежат исполняемому каталогу.
LINKS = {
    'omit-trust': ('pinned', 'legacy'),
    'candidate-trust': ('candidate-channel', 'legacy'),
    'donor-head': ('head-differs', 'legacy'),
    'empty-trust': ('pinned', 'legacy'),
    'ignore-channel-failure': ('source-hash', 'pinned'),
    'self-digest': ('digest-mismatch', 'pinned'),
    'skip-check': ('check-fail', 'pinned'),
    'collapse-rc2': ('check-unavailable', 'pinned'),
    'gate-ignored': ('gate-not-pass', 'pinned'),
    'always-trust': ('legacy', 'pinned'),
    'trust-fetch-relative-root': ('relative-root', 'pinned'),
    'trust-root-without-option-end': ('dash-root', 'relative-root'),
    'deps-cmp-without-option-end': ('dash-root-deps', 'deps-absolute'),
    'deps-cmp-without-option-end-lock': ('dash-lock-clone-deps', 'deps-absolute'),
    'deps-node-modules-without-option-end': ('dash-root-deps', 'deps-absolute'),
    'repo-without-option-end': ('dash-product', 'deps-absolute'),
    'minus-donor-oldpwd': ('minus-root', 'minus-root-dotted'),
    'minus-legacy-oldpwd': ('legacy-minus-root', 'legacy-minus-root-dotted'),
    'minus-repo-oldpwd': ('minus-product', 'minus-product-dotted'),
}


def source():
    p = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':' + SUBJECT],
                       capture_output=True, text=True, check=True)
    if p.stdout.count(CALL) != 1:
        raise RuntimeError('PINNED_CALL_DRIFT')
    return p.stdout


def model(mutation=''):
    text = source()
    # Канон пути: исторический субъект предшествует ремонту `cd --` 3ccfdcf24.
    # Дефис безопасен и в package-lock, и в node_modules, и в --repo.
    text = text.replace('cmp -s "$tmp/package-lock.json"', 'cmp -s -- "$tmp/package-lock.json"')
    text = text.replace('cd "$root/node_modules"', 'cd -- "$root/node_modules"')
    text = text.replace('repo="$(cd "$repo"', 'repo="$(cd -- "$repo"')
    prepare, call = PREPARE, TRUST_CALL
    if mutation == 'omit-trust':
        call = CALL
    elif mutation == 'candidate-trust':
        prepare = prepare.replace('trust_args=(--approval-trust "$trust")',
                                  'trust_args=(--approval-trust "$repo/approval-trust.json")')
    elif mutation == 'donor-head':
        prepare = prepare.replace('pin="$(arch187_pin "$repo")"',
                                  'pin="$(git -C "$root" rev-parse HEAD)"')
    elif mutation == 'empty-trust':
        prepare = prepare.replace('    trust_args=(--approval-trust "$trust")',
                                  '''    printf '%s\\n' '{"format":"complior.decision-journal/1","journal":[],"releases":[]}' > "$trust"
    trust_args=(--approval-trust "$trust")''')
    elif mutation == 'ignore-channel-failure':
        prepare = prepare.replace('      return 2', '      return 0')
    elif mutation == 'self-digest':
        call = call.replace('"$digest"', '"$(cat "$ARCH187_MODEL_DIR/expected-digest")"')
    elif mutation == 'skip-check':
        call += '\n  if [ "$rc" = 1 ]; then return 0; fi'
    elif mutation == 'collapse-rc2':
        call += '\n  if [ "$rc" = 2 ]; then rc=1; fi'
    elif mutation == 'gate-ignored':
        text = text.replace('[ -n "$gate" ] && [ "$gate" != "PASS" ]', '[ "$gate" = "IMPOSSIBLE" ]')
    elif mutation == 'always-trust':
        prepare += '  trust_args=(--approval-trust "${trust:-$repo/approval-trust.json}")\n'
    elif mutation == 'trust-fetch-relative-root':
        prepare = prepare.replace('    root="$(cd -- "$root" && pwd -P)" || return 2\n', '')
    elif mutation == 'trust-root-without-option-end':
        prepare = prepare.replace('cd -- "$root"', 'cd "$root"')
    elif mutation in {'deps-cmp-without-option-end', 'deps-cmp-without-option-end-lock'}:
        text = text.replace('cmp -s -- "$tmp/package-lock.json"', 'cmp -s "$tmp/package-lock.json"')
    elif mutation == 'deps-node-modules-without-option-end':
        text = text.replace('cd -- "$root/node_modules"', 'cd "$root/node_modules"')
    elif mutation == 'repo-without-option-end':
        text = text.replace('repo="$(cd -- "$repo"', 'repo="$(cd "$repo"')
    elif mutation and mutation not in {
            'minus-donor-oldpwd', 'minus-legacy-oldpwd', 'minus-repo-oldpwd'}:
        raise ValueError(mutation)
    # Суффикс /. сохраняет любой каталог, но исключает специальный операнд cd '-'.
    # Применяется после прежних мутаций: снятие -- всё ещё различимо на -donor.
    prepare = prepare.replace('"$root" && pwd -P', '"$root/." && pwd -P')
    text = text.replace('repo="$(cd -- "$repo"', 'repo="$(cd -- "$repo/."')
    text = text.replace('repo="$(cd "$repo"', 'repo="$(cd "$repo/."')
    if mutation == 'minus-donor-oldpwd':
        prepare = prepare.replace('"$root/." && pwd -P', '"$root" && pwd -P')
    elif mutation == 'minus-legacy-oldpwd':
        # Исторический prepare не вызывает cd на root; вносим именно ошибочную
        # канонизацию, условие — наличие ABI, не имя клетки или значение пути.
        anchor = '  if ! git -C "$root" cat-file'
        text = text.replace(anchor,
                            '  if [ ! -f "$root/tooling/checks/approval-channel.js" ]; then\n'
                            '    root="$(cd -- "$root" && pwd -P)" || return 1\n'
                            '  fi\n' + anchor)
    elif mutation == 'minus-repo-oldpwd':
        text = text.replace('repo="$(cd -- "$repo/."', 'repo="$(cd -- "$repo"')
    return text.replace(CALL, prepare + call)


def write_installation(destination, mutation=''):
    scripts = destination / 'scripts'
    scripts.mkdir(parents=True)
    (scripts / 'check_architecture_contract.sh').write_text(model(mutation))
    # Настоящий resolver и его зависимости — из того же исторического снимка.
    for name in ('profile_resolver.sh', 'lib_profile_json.sh'):
        p = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':scripts/' + name],
                           capture_output=True, check=False)
        if p.returncode == 0:
            (scripts / name).write_bytes(p.stdout)
    return destination
