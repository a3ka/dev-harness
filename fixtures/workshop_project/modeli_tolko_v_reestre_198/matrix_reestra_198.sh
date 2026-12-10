#!/usr/bin/env bash
# Батарея-матрица 198 «переставленный реестр» (правка R-0841; страж CI).
#
# Принцип 198 (слово владельца): смена реестра config/agent_models.json
# переключает всех потребителей без правки кода — и БАРЬЕРЫ не должны
# краснеть или падать оттого, что живой реестр переставлен (owner-PR в духе
# #1719 «автофолбек OpenAI→GLM» / #1000 «критик → иное семейство»: все судьи
# на одном семействе). Прежний вывод «чужой» модели в клетке
# c_door_verdict_foreign_fb падал IndexError именно на такой перестановке.
#
# Что делает: строит одноразовые миры — полные копии дерева СВОИМ .git
# (git archive HEAD + git init; правится ТОЛЬКО config/agent_models.json,
# код не трогается) — и гоняет на каждом набор барьеров, читающих живой
# реестр. Семейства выбираются ПОЗИЦИОННО из реестра мира (правило 17: в
# коде нет литералов внешних моделей и их семейств).
#
# Перестановки (судейские роли/тиры; тир steward-arch предмета 186 не
# трогается):
#   sudji-odno-semejstvo  — все судьи на ОДНОМ семействе (ином, чем критик):
#                           форма IndexError-отказа; фолбек — туда же;
#   sudji-vtoroe-semejstvo— все судьи на ВТОРОМ ином семействе;
#   roli-perestavleny     — тиры судейских ролей переставлены циклом;
#   folbek-vtoroe-semejstvo — фолбеки судейских тиров на иное семейство.
#
# Набор барьеров: 186 и 198 (названы предметом R-0841) + читающие живой
# реестр 222 и 173 (смежные; зелёные на перестановках — замер ниже).
# Расширение набора (grep -rln agent_models.json fixtures/ scripts/)
# — отдельный предмет по слову оркестратора, не молчаливое расширение.
#
# Пустая выборка — красное: счётчики миров/прогонов печатаются, ноль
# отказ. Результат — код возврата, не печатное «PASS».
set -uo pipefail
root=$(git -C "$(dirname "$0")" rev-parse --show-toplevel) || exit 2
scratch=$(mktemp -d "${TMPDIR:-/tmp}/matrix198-XXXXXX") || exit 2
trap 'rm -rf "$scratch"' EXIT

# Все временные миры — под собственной границей Git-discovery. Без неё
# клетка 186 no_git после удаления .git находит репозиторий судьи, если
# его TMPDIR лежит внутри checkout. Собственные .git соседних миров видны.
scratch=$(cd "$scratch" && pwd -P) || exit 2
export TMPDIR="$scratch" GIT_CEILING_DIRECTORIES="$scratch"

# ── перестановка реестра мира: семейства позиционно, без литералов ──────────
permute() { # $1 = мир, $2 = имя перестановки
  python3 - "$1" "$2" <<'PYEOF'
import json
import sys

world, kind = sys.argv[1], sys.argv[2]
p = world.rstrip('/') + '/config/agent_models.json'
with open(p, encoding='utf-8') as f:
    reg = json.load(f)
judges = ('critic', 'adversary', 'reviewer', 'arbiter')
jt = {j: reg['roles'][j] for j in judges if j in reg.get('roles', {})}
fams = sorted(reg.get('models', {}))
critic_fam = reg['tiers'][jt['critic']]['model'].lstrip('@')
alts = [f for f in fams if f != critic_fam]
fam_alt = alts[0] if alts else critic_fam
fam_third = alts[1] if len(alts) > 1 else critic_fam
if kind == 'sudji-odno-semejstvo':
    for t in jt.values():
        reg['tiers'][t]['model'] = '@' + fam_alt
        reg['tiers'][t]['fallback'] = '@' + fam_alt
elif kind == 'sudji-vtoroe-semejstvo':
    for t in jt.values():
        reg['tiers'][t]['model'] = '@' + fam_third
        reg['tiers'][t]['fallback'] = '@' + fam_third
elif kind == 'roli-perestavleny':
    order = [j for j in judges if j in jt]
    old = {j: reg['roles'][j] for j in order}
    for i, j in enumerate(order):
        reg['roles'][j] = old[order[(i + 1) % len(order)]]
elif kind == 'folbek-vtoroe-semejstvo':
    for t in jt.values():
        fam = reg['tiers'][t]['model'].lstrip('@')
        reg['tiers'][t]['fallback'] = '@' + (fam_alt if fam != fam_alt else critic_fam)
else:
    sys.exit('matrix198: неизвестная перестановка: ' + kind)
with open(p, 'w', encoding='utf-8') as f:
    json.dump(reg, f, ensure_ascii=False, indent=2)
PYEOF
}

# ── миры: одноразовый КЛОН дерева своим .git (история и теги frozen/*
# нужны барьерам 173/222: git show frozen/contracts/… и REFERENCE_BASE),
# правка только реестра ──────────────────────────────────────────────────────
build_world() { # $1 = путь мира, $2 = перестановка
  git clone -q "$root" "$1" || return 1
  permute "$1" "$2" || return 1
}

# ── барьеры: имя:команда с плейсхолдером @WORLD@ (запускаются из мира) ──────
BARRIERS=(
  '198-model:fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --model'
  '198-repo:fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --repo @WORLD@'
  '186-model:fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --model'
  '222-model:fixtures/workshop_project/lyubaja_model_222/red_lyubaja_model_222.sh --model'
  '173-model:fixtures/workshop_project/sud_model_173/red_sud_model_173.sh --model'
)
PERMUTATIONS=(sudji-odno-semejstvo sudji-vtoroe-semejstvo roli-perestavleny folbek-vtoroe-semejstvo)

worlds=0
runs=0
failures=0
for perm in "${PERMUTATIONS[@]}"; do
  w="$scratch/$perm"
  if ! build_world "$w" "$perm"; then
    printf 'MATRIX мир %s: ПОСТРОЕНИЕ КРАСНО\n' "$perm"
    failures=$((failures + 1))
    continue
  fi
  worlds=$((worlds + 1))
  for entry in "${BARRIERS[@]}"; do
    name=${entry%%:*}
    cmd=${entry#*:}
    runs=$((runs + 1))
    read -r -a argv <<< "${cmd//@WORLD@/$w}"
    if bash "$w/${argv[0]}" "${argv[@]:1}"; then
      printf 'MATRIX %s / %s OK\n' "$perm" "$name"
    else
      printf 'MATRIX %s / %s КРАСНО\n' "$perm" "$name"
      failures=$((failures + 1))
    fi
  done
done

# Пустая выборка — красное: ни миров, ни прогонов «не бывает зелёным».
if [ "$worlds" -eq 0 ] || [ "$runs" -eq 0 ]; then
  printf 'MATRIX worlds=%d runs=%d — пустая выборка, это красное\n' "$worlds" "$runs"
  exit 1
fi
printf 'MATRIX_WORLDS=%d MATRIX_RUNS=%d FAILURES=%d\n' "$worlds" "$runs" "$failures"
[ "$failures" -eq 0 ]
