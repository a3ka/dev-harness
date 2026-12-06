#!/usr/bin/env bash
# Тестер = CI: гейт ПЕРЕД вызовом судей (решение владельца 2026-08-20, D4б).
#
# «Не зелёный — судью не звать»: адверсарий судит пачку только после того, как
# чистый чекаут внешнего CI прошёл по ЗАПУШЕННОМУ HEAD. Прогон на локальном
# дереве ничего не доказывает — «работает на моём» ловится именно actions/checkout.
#
# ПРОВЕРЯЕТСЯ ЖИВОЙ ПРОГОН, поэтому сам в CI не исполняется (круг: текущий прогон
# не завершён, пока идёт) — объявленное исключение паритета с причиной.
#
# Два режима (контракт 098, решение 2; без флага семантика 4б/087 НЕ меняется):
#
# 1. Гейт 4б/087 — «все check-runs»:
# Предмет по шагам, каждый отказ называет шаг и факт:
#   1. sha (умолчание HEAD) разрешается в коммит корня;
#   2. sha лежит на origin/main (git merge-base --is-ancestor): незапушенное
#      не имеет прогона CI вовсе — «судить нечего» называется явно;
#   3. политика итогов (контракт 243): если в корне есть harness.project.json,
#      его читает ПОЛНЫЙ scripts/profile_resolver.sh (отказ — именованный
#      CI_REQUIRED_CHECKS_PROFILE); необязательный ключ ci.requiredChecks — карта
#      «событие → имя итога». Событие берётся из workflow_run проверяемого sha
#      (максимальный id среди head_sha == sha и path == ci.workflow), а НЕ из
#      GITHUB_EVENT_NAME вызывающего процесса;
#   4. GitHub API отдаёт check-runs коммита (curl; токен опционален —
#      GITHUB_TOKEN, иначе GH_TOKEN; публичному репозиторию хватит и без него):
#      непустой полный список, все завершены, conclusion ∈ {success, skipped};
#   5. без ключа — все НЕпропущенные проверки success, таких минимум одна; с
#      ключом — итог активного события присутствует и success
#      (CI_REQUIRED_CHECKS_REQUIRED), skipped итогов ДРУГИХ событий карты не
#      требует доказательства, любой иной skipped принимается лишь по
#      `ci_klass.sh dokaz` (тяжёлое по кодовому хешу, 087 И-3).
#
#   bash scripts/check_ci_gate.sh [корень] [sha]
#   bash scripts/check_ci_gate.sh <sha>        # форма 008: один аргумент — sha
#                                              # (так зовёт judge_gate.sh; корень
#                                              # — каталог скрипта)
#
# 2. Писатель строки check (контракт 098, решение 2; Р4-3б–г гасятся):
#
#   bash scripts/check_ci_gate.sh <корень> <M-sha> --check-row <object_id> <ключ>
#
# Регламент владельца 2026-10-13-perehodnyj-reglament.md:85 (подписан):
# «Требование `check_ci_gate.sh` о достижимости кандидата из `origin/main`
# заменяется проверкой опубликованного кандидата на **нецелевой ссылке**. Для
# первого исправляющего PR внешний CI удостоверяется независимо по GitHub API;
# самоподтверждение изменённым кодом кандидата недостаточно.»
# В писателе требования «M на origin/main» НЕТ: дерево исполнения —
# `M-sha^{tree}` ИЗ АРГУМЕНТА (доказательство ДО публикации). Сопоставление
# СТРУКТУРНОЕ: имя прогона ЛИТЕРАЛЬНО == <ключ> (подстрока display-имени больше
# не источник истины — Р4-3в), прогон обязан стоять на коммите M-sha
# (head_sha); ПРОИСХОЖДЕНИЕ — ИЗ ОТВЕТА CI, не из локальной доски писателя
# (блокер критика круга 2): исполнитель прогона (поле app.slug ответа)
# сверяется литерально с пином ciApp= принятой политики, sha256 ИСПОЛНЕННОГО
# определения (поле wfsha ответа) — с sha256 принятого файла
# harness/checks/<ключ>.cmd; неподходящее происхождение — именованный отказ, не
# перебор до подходящего. Отбор — ПОСЛЕДНИЙ одноимённый прогон по id, исход
# прогона НЕ влияет на выбор; порядок сверок head_sha → исполнитель → версия →
# заключение (чужой красный прогон не порождает ни ok, ни fail). Последний
# доверенный прогон записывается В ОБЕ СТОРОНЫ (арбитраж 098): success →
# строка ok, rc 0; завершённый с иным заключением → строка fail и rc 1 —
# отрицательный результат есть факт журнала, прежний ok с меньшим run им
# перекрывается; не завершён — именованный отказ без строки (Н-204: частичный
# прогон ≠ вердикт); нет одноимённого прогона на M — «нет обязательной
# проверки». Журнал — <корень>/registry/candidates.tsv принятой стороны
# (вне проверяемой ветки, Б-6; создаётся писателем при отсутствии — контракт
# 098). Лишние аргументы — именованный отказ rc 1,
# не 127 (Р4-3г).
#
# Коды возврата: 0 — CI зелёный по запушенному коммиту / строка check записана,
# 1 — отказ с названной причиной, 2 — нечем проверять (нет curl/jq/git).
set -euo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DATABASE \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

die()  { printf 'ОТКАЗ: %s\n' "$*" >&2; exit 1; }
skip() { printf 'NOT_IMPLEMENTED: %s\n' "$*" >&2; exit 2; }

command -v git  >/dev/null 2>&1 || skip "нет git — историю прочитать нечем"
command -v curl >/dev/null 2>&1 || skip "нет curl — ответ CI не получить"
command -v jq   >/dev/null 2>&1 || skip "нет jq — ответ CI не разобрать"

MODE=g087
if [ "${3:-}" = "--check-row" ]; then MODE=writer; fi

if [ "$MODE" = writer ]; then
  # ── писатель строки check (контракт 098, решение 2; см. шапку) ────────────
  [ $# -eq 5 ] || die "check-row: <корень> <M-sha> --check-row <object_id> <ключ> — аргументов $# , нужно 5 (лишние аргументы отвергаются именованным отказом, не 127)"
  ROOT="$1"; MSHA="$2"; OID="$4"; KEY="$5"
  case "$OID" in ''|*[!0-9a-f]*) die "object_id не 64 hex: $OID" ;; esac
  [ "${#OID}" -eq 64 ] || die "object_id не 64 hex: $OID"
  case "$MSHA" in ''|*[!0-9a-f]*) die "sha не 40 hex: $MSHA" ;; esac
  [ "${#MSHA}" -eq 40 ] || die "sha не 40 hex: $MSHA"
  case "$KEY" in ''|*[!A-Za-z0-9._-]*) die "ключ вне алфавита: $KEY" ;; esac
  [ -d "$ROOT" ] || die "корня нет: $ROOT"
  ROOT="$(cd "$ROOT" && pwd)"
  git -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1 || die "$ROOT не репозиторий git"
  JOURNAL="$ROOT/registry/candidates.tsv"
  # журнал создаётся писателем при отсутствии (контракт 098: append-only)
  [ -f "$JOURNAL" ] || { : >"$JOURNAL" || die "журнал: не создать: $JOURNAL"; }
  mand="$(sed -nE 's/^mandatory=//p' "$ROOT/harness/policy" | head -1)"
  [ -n "$mand" ] || die "политика принятой стороны: нет mandatory"
  case ",$mand," in *",$KEY,"*) ;; *) die "ключ вне обязательных: $KEY" ;; esac
  ciapp="$(sed -nE 's/^ciApp=//p' "$ROOT/harness/policy" | head -1)"
  [ -n "$ciapp" ] || die "политика принятой стороны: нет ciApp"
  DEFF="$ROOT/harness/checks/$KEY.cmd"
  [ -f "$DEFF" ] || die "нет доверенного определения: $KEY"
  wfsha="$(sha256sum <"$DEFF" | cut -d' ' -f1)"
  # дерево ИСПОЛНЕНИЯ — из аргумента: требования «на origin/main» НЕТ (098)
  mtree="$(git -C "$ROOT" rev-parse --verify --quiet "$MSHA^{tree}" 2>/dev/null || true)"
  [ -n "$mtree" ] || die "коммит не разрешается: $MSHA"
  remote_url="$(git -C "$ROOT" remote get-url origin 2>/dev/null || true)"
  [ -n "$remote_url" ] || die "remote origin не объявлен — репозиторий CI не узнать"
  repo="$(printf '%s' "$remote_url" \
    | sed -nE 's#^(ssh://git@github\.com/|git@github\.com:|https://github\.com/)([^/]+)/(.+?)(\.git)?$#\2/\3#p' | head -1)"
  repo="$(printf '%s' "$repo" | sed -E 's/\.git$//')"
  [ -n "$repo" ] || die "из «$remote_url» не извлекается OWNER/REPO github — гейт понимает ssh://git@github.com/, git@github.com: и https://github.com/ формы"
  auth=()
  if [ -n "${GITHUB_TOKEN:-${GH_TOKEN:-}}" ]; then auth=(-H "Authorization: Bearer ${GITHUB_TOKEN:-${GH_TOKEN:-}}"); fi
  if ! body="$(curl -fsS -m 20 -H 'Accept: application/vnd.github+json' \
        -H 'X-GitHub-Api-Version: 2022-11-28' "${auth[@]}" \
        "https://api.github.com/repos/${repo}/commits/${MSHA}/check-runs?per_page=100" 2>&1)"; then
    die "CI не ответил по $MSHA (curl): $(printf '%s' "$body" | head -2 | tr '\n' ' ')"
  fi
  total="$(printf '%s' "$body" | jq -r '.total_count // -1' 2>/dev/null)" || total=-1
  [ "$total" -ge 0 ] || die "ответ CI не разобран: total_count нет — $(printf '%s' "$body" | head -c 200)"
  # имя — ЛИТЕРАЛЬНОЕ равенство (не подстрока); отбор — ПОСЛЕДНИЙ одноимённый
  # прогон по id, исход прогона НЕ влияет на выбор (арбитраж 098)
  best="$(printf '%s' "$body" | jq -c --arg k "$KEY" '[.check_runs[] | select(.name == $k)] | sort_by(.id) | last' 2>/dev/null || true)"
  { [ -n "$best" ] && [ "$best" != "null" ]; } || die "нет обязательной проверки: $KEY"
  rid="$(printf '%s' "$best" | jq -r '.id' 2>/dev/null || true)"
  concl="$(printf '%s' "$best" | jq -r '.conclusion // ""' 2>/dev/null || true)"
  hsha="$(printf '%s' "$best" | jq -r '.head_sha // ""' 2>/dev/null || true)"
  case "$rid" in ''|*[!0-9]*) die "ответ CI: id прогона не разобран: $KEY" ;; esac
  [ "$hsha" = "$MSHA" ] || die "прогон не того коммита: $KEY"
  aslg="$(printf '%s' "$best" | jq -r '.app.slug // ""' 2>/dev/null || true)"
  # исполнитель прогона — пин ciApp политики; происхождение РАНЬШЕ заключения
  # (чужой красный прогон не пишет fail — арбитраж 098, порядок сверок)
  [ "$aslg" = "$ciapp" ] || die "проверка чужой обвязки: $KEY"
  wfr="$(printf '%s' "$best" | jq -r '.wfsha // ""' 2>/dev/null || true)"
  # происхождение — поле wfsha ОТВЕТА CI; локально вычисленный хеш источником
  # строки не является (блокер критика круга 2)
  [ "$wfr" = "$wfsha" ] || die "проверка не доверенной версии: $KEY"
  [ -n "$concl" ] || die "прогон не завершён: $KEY (Н-204: частичный прогон ≠ вердикт)"
  if [ "$concl" != "success" ]; then
    # отрицательный результат — ФАКТ журнала: прежний ok с меньшим run
    # перекрывается (арбитраж 098); дверь судит по последней строке по run
    printf 'check\t%s\t%s\tfail\t%s\t%s\t%s\n' "$OID" "$KEY" "$rid" "$wfsha" "$mtree" >>"$JOURNAL" \
      || die "журнал: check-строка не записана: $JOURNAL"
    die "обязательная проверка красна: $KEY"
  fi
  printf 'check\t%s\t%s\tok\t%s\t%s\t%s\n' "$OID" "$KEY" "$rid" "$wfsha" "$mtree" >>"$JOURNAL" \
    || die "журнал: check-строка не записана: $JOURNAL"
  printf 'check-строка записана: %s %s run=%s дерево=%s\n' "$OID" "$KEY" "$rid" "$mtree"
  exit 0
fi

# ── гейт 4б/087 (семантика НЕ ослабляется; батарея fixtures/ci_b_087/ зелёная) ─
[ $# -le 2 ] || die "лишние аргументы: семантика 087 — [корень] [sha]"
ROOT="${1:-$(cd "$SELF_DIR/.." && pwd)}"
if [ ! -d "$ROOT" ]; then
  # форма 008 «sha первым» (judge_gate передаёт один <sha> — пин
  # check_judge_gate.sh): не-каталог в $1 — это sha, корень — каталог скрипта
  # (гашение Р4-3а: живой вызов больше не умирает «корня нет: <sha>»)
  SHA_ARG="$ROOT"
  ROOT="$(cd "$SELF_DIR/.." && pwd)"
else
  SHA_ARG="${2:-HEAD}"
fi
[ -d "$ROOT" ] || die "корня нет: $ROOT"
ROOT="$(cd "$ROOT" && pwd)"
git -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1 || die "$ROOT не репозиторий git"

g() { git -C "$ROOT" "$@"; }

# 1. sha
sha="$(g rev-parse --verify --quiet "${SHA_ARG}^{commit}" || true)"
[ -n "$sha" ] || die "коммит не разрешается: $SHA_ARG"
short="$(printf '%s' "$sha" | head -c 12)"

# 2. запушен ли: sha обязан быть достижим от origin/main
g rev-parse --verify --quiet refs/remotes/origin/main >/dev/null 2>&1 \
  || die "ветки origin/main нет локально — прогон CI по $short не существует; сделай fetch"
g merge-base --is-ancestor "$sha" refs/remotes/origin/main \
  || die "коммит $short не на origin/main — CI по нему не запускался; запушь и дождись прогона"

# 3. репозиторий из remote origin (ssh и https формы), токен опционален
remote_url="$(g remote get-url origin 2>/dev/null || true)"
[ -n "$remote_url" ] || die "remote origin не объявлен — репозиторий CI не узнать"
repo="$(printf '%s' "$remote_url" \
  | sed -nE 's#^(ssh://git@github\.com/|git@github\.com:|https://github\.com/)([^/]+)/(.+?)(\.git)?$#\2/\3#p' | head -1)"
repo="$(printf '%s' "$repo" | sed -E 's/\.git$//')"
[ -n "$repo" ] || die "из «$remote_url» не извлекается OWNER/REPO github — гейт понимает ssh://git@github.com/, git@github.com: и https://github.com/ формы"

auth=()
if [ -n "${GITHUB_TOKEN:-${GH_TOKEN:-}}" ]; then
  auth=(-H "Authorization: Bearer ${GITHUB_TOKEN:-${GH_TOKEN:-}}")
fi

# 3а. политика итогов CI (контракт 243, И2): репозиторий либо объявляет
# ci.requiredChecks в harness.project.json, либо нет. Профиль судит ТОЛЬКО полный
# resolver (грамматика, слой, пин версии) — второго разбора профиля у двери нет, а
# ошибка resolver есть именованный отказ, не «ключа нет». Слой проекта — прежний
# binding HARNESS_PROJECT_LAYER_ROOT, иначе корень (как у check_sdacha.sh). Имя
# проверки из профиля — ДАННЫЕ: оно сравнивается как строка и печатается, нигде не
# исполняется. Нет файла профиля — умолчание И5 (ниже). Запись, существующая не
# обычным файлом (битая ссылка, каталог), тоже отдаётся resolver: он откажет, а не
# превратит её молча в «ключа нет».
required_checks=null
ci_workflow='""'
if [ -e "$ROOT/harness.project.json" ] || [ -L "$ROOT/harness.project.json" ]; then
  if ! merged="$(HARNESS_PROJECT_LAYER_ROOT="${HARNESS_PROJECT_LAYER_ROOT:-$ROOT}" \
        bash "$SELF_DIR/profile_resolver.sh" --repo "$ROOT")"; then
    die "CI_REQUIRED_CHECKS_PROFILE: профиль репозитория не принят resolver — политика итогов CI неизвестна"
  fi
  required_checks="$(printf '%s' "$merged" | jq -c '.ci.value.requiredChecks // null')" \
    || die "CI_REQUIRED_CHECKS_PROFILE: merged-профиль не разобран"
  ci_workflow="$(printf '%s' "$merged" | jq -c '.ci.value.workflow // ""')" \
    || die "CI_REQUIRED_CHECKS_PROFILE: merged-профиль не разобран"
fi

# 3б. событие активного итога (контракт 243, И3) — ТОЛЬКО при объявленном ключе
# (без ключа дополнительного запроса нет). Источник — workflow_run ПРОВЕРЯЕМОГО
# sha, а не GITHUB_EVENT_NAME вызывающего: берётся максимальный целочисленный id
# среди записей с точными head_sha == sha и path == эффективный ci.workflow,
# независимо от их conclusion (первый или первый зелёный дали бы старый ответ при
# перезапуске). Событие обязано стоять в карте. Ошибка, отсутствие или неполнота
# ответа (total_count не целое либо не равно числу записей) — именованный отказ, а
# не выбор другого события. Аргументы python — sha, ci.workflow и карта (JSON);
# вывод — две строки: событие и имя его итога либо пустая строка и причина отказа.
required_name=''
if [ "$required_checks" != null ]; then
  if ! runs_body="$(curl -fsS -m 20 \
        -H 'Accept: application/vnd.github+json' \
        -H 'X-GitHub-Api-Version: 2022-11-28' \
        "${auth[@]}" \
        "https://api.github.com/repos/${repo}/actions/runs?head_sha=${sha}&per_page=100" 2>&1)"; then
    die "CI_REQUIRED_CHECKS_API: workflow_runs по $short не получены (curl): $(printf '%s' "$runs_body" | head -2 | tr '\n' ' ')"
  fi
  ev="$(printf '%s' "$runs_body" | python3 -c '
import json, sys
sha, workflow, checks = sys.argv[1], json.loads(sys.argv[2]), json.loads(sys.argv[3])
def emit(event, note):
    print(event + "\n" + note)
    sys.exit(0)
try:
    d = json.load(sys.stdin)
    runs = d["workflow_runs"]
    if type(d["total_count"]) is not int or type(runs) is not list or d["total_count"] != len(runs):
        emit("", "ответ неполон: total_count не целое либо не равно числу workflow_runs")
    # Неполная запись проверяемого sha (или запись без строкового head_sha) не
    # даёт определить применимость прогона: именованный отказ, а не выбор другого
    # события. Честная запись ДРУГОГО sha к выбору не относится и отказа не даёт.
    for r in runs:
        if type(r) is dict and type(r.get("head_sha")) is str and r["head_sha"] != sha:
            continue
        if not (type(r) is dict and type(r.get("id")) is int
                and type(r.get("head_sha")) is str and type(r.get("path")) is str
                and type(r.get("event")) is str):
            emit("", "запись workflow_run неполна: нужны целый id и строковые head_sha, path, event")
    mine = [r for r in runs if type(r) is dict and r.get("head_sha") == sha and r.get("path") == workflow]
    if not mine:
        emit("", "нет workflow_run с этим sha и ci.workflow")
    if any(type(r.get("id")) is not int for r in mine):
        emit("", "id workflow_run не целое")
    top = max(r["id"] for r in mine)
    events = {r.get("event") for r in mine if r["id"] == top}
    if len(events) != 1:
        emit("", "последний workflow_run неоднозначен по событию")
    event = events.pop()
    if type(event) is not str or event not in checks:
        emit("", "событие последнего workflow_run не объявлено в ci.requiredChecks")
    emit(event, checks[event])
except (ValueError, KeyError, TypeError):
    emit("", "ответ workflow_runs не разобран")
' "$sha" "$ci_workflow" "$required_checks")" || ev=$'\nответ workflow_runs не разобран'
  mapfile -t E <<< "$ev"
  [ -n "${E[0]:-}" ] \
    || die "CI_REQUIRED_CHECKS_EVENT: ${E[1]:-ответ workflow_runs не разобран} (sha $short, ci.workflow $ci_workflow)"
  required_name="${E[1]:-}"
fi

# 4. check-runs: любой сбой сети/HTTP — «не ответил», не молчание
if ! body="$(curl -fsS -m 20 \
        -H 'Accept: application/vnd.github+json' \
        -H 'X-GitHub-Api-Version: 2022-11-28' \
        "${auth[@]}" \
        "https://api.github.com/repos/${repo}/commits/${sha}/check-runs?per_page=100" 2>&1)"; then
  die "CI не ответил по $short (curl): $(printf '%s' "$body" | head -2 | tr '\n' ' ')"
fi
total="$(printf '%s' "$body" | jq -r '.total_count // -1' 2>/dev/null)" || total=-1
[ "$total" -ge 0 ] || die "ответ CI не разобран: total_count нет — $(printf '%s' "$body" | head -c 200)"
[ "$total" -gt 0 ] || die "прогонов CI по $short нет: чек-раны пусты — workflow не запускался"

bad_run="$(printf '%s' "$body" | jq -r '[.check_runs[] | select(((.conclusion // "") != "success") and ((.conclusion // "") != "skipped"))][0] | if . then ((.name | tostring) + " → " + ((.conclusion // "без завершения") | tostring)) else "" end')" \
  || die "ответ CI не разобран: check_runs не список — $(printf '%s' "$body" | head -c 200)"
[ -z "$bad_run" ] || die "CI не зелёный по $short: $bad_run — судью не звать, чинить пачку"

# И4/И5 (087 И-6 → 243): разбор в памяти через python (разовая зависимость —
# есть в образе ubuntu-latest). Аргументы: карта «событие → имя» (JSON) либо null
# и имя итога активного события (пусто без ключа). Четыре строки вердикта: total,
# отказ (первый красный либо нарушение политики; пусто — нет), число skipped,
# требующих доказательства тяжёлого, число skipped всего. Список непустой и полный
# (total_count — целое, не bool, равно числу записей), все записи завершены.
#   Без ключа (И5): все НЕпропущенные success, таких минимум одна; доказательство
#   не требуется. С ключом (И4): итог активного события присутствует и ВСЕ
#   совпавшие записи success, иначе CI_REQUIRED_CHECKS_REQUIRED с его именем;
#   skipped явно НЕактивных итогов (имя другого события карты, отличное от
#   активного) доказательства не требует, любой иной skipped — требует. Имя
#   сравнивается литерально: ровно имя либо имя + « (» (начало matrix-display);
#   произвольный префикс и подстрока не совпадают.
verdict="$(printf '%s' "$body" | python3 -c '
import json, sys
checks = json.loads(sys.argv[1])
required = sys.argv[2] or None
def emit(total, bad="", need=0, skipped=0):
    print("%d\n%s\n%d\n%d" % (total, bad.replace("\n", " "), need, skipped))
    sys.exit(0)
try:
    d = json.load(sys.stdin)
    runs = d["check_runs"]; total = d["total_count"]
    ok = (type(total) is int and type(runs) is list and total == len(runs)
          and all(type(r) is dict and type(r.get("name")) is str for r in runs))
except (ValueError, KeyError, TypeError):
    ok = False
if not ok:
    emit(-1)
def conclusion(r):
    c = r.get("conclusion") if r.get("status") == "completed" else None
    return c if type(c) is str and c else "без завершения"
named = lambda name, key: name == key or name.startswith(key + " (")
bad = ""; need = 0; skipped = 0
for r in runs:
    c = conclusion(r)
    if c == "skipped":
        skipped += 1
        if checks is not None and not any(key != required and named(r["name"], key) for key in checks.values()):
            need += 1
    elif c != "success" and not bad:
        bad = "%s → %s" % (r["name"], c)
if not bad and required is not None:
    chosen = [r for r in runs if named(r["name"], required)]
    if not chosen or any(conclusion(r) != "success" for r in chosen):
        bad = "CI_REQUIRED_CHECKS_REQUIRED: " + required
if not bad and required is None and skipped == len(runs):
    bad = "CI_REQUIRED_CHECKS_EMPTY: нет ни одной непропущенной проверки"
emit(total, bad, need, skipped)
' "$required_checks" "$required_name")" || verdict=$'-1\n\n0\n0'
mapfile -t V <<< "$verdict"
total="${V[0]:--1}"; bad="${V[1]:-}"; need="${V[2]:-0}"; skipped="${V[3]:-0}"
[ "$total" -ge 0 ] || die "ответ CI не разобран: $(printf '%s' "$body" | head -c 200)"
[ "$total" -gt 0 ] || die "прогонов CI по $short нет: чек-раны пусты — workflow не запускался"
[ -z "$bad" ] || die "CI не зелёный по $short: $bad — судью не звать, чинить пачку"

if [ "$need" -eq 0 ]; then
  if [ "$skipped" -eq 0 ]; then
    # Полный прогон без пропусков — прежний байтовый канон.
    printf '  ok   CI зелёный: проверок %s, все success, по %s (%s)\n' "$total" "$short" "$repo" >&2
  elif [ -n "$required_name" ]; then
    printf '  ok   CI зелёный: обязательный итог «%s» success, пропущены итоги других событий (%s из %s), по %s (%s)\n' \
      "$required_name" "$skipped" "$total" "$short" "$repo" >&2
  else
    printf '  ok   CI зелёный: все непропущенные проверки success (пропущено %s из %s), по %s (%s)\n' \
      "$skipped" "$total" "$short" "$repo" >&2
  fi
  exit 0
fi

# Есть skipped, не названный неактивным итогом, — тяжёлое принято по кодовому
# хешу с другого sha: `ci_klass.sh dokaz <sha>`.
# API-база — производная от $repo, чтобы не зависеть от remote_url в cwd вызова
# (адверсарий 045: cwd вызова и remote могут расходиться; для гейта важна
# текущая remote). Передаём GITHUB_REPOSITORY (через CI_KLASS_API формат
# «repos/<o>/<r>»), тогда ci_klass.sh dokaz идёт по этому base.
# Н-1 (reviewer 087 круг 1): ci_klass.sh читает git в СВОЁМ cwd, не в $ROOT —
# явный `cd "$ROOT"` перед вызовом (гейт уже несёт явный корневой аргумент,
# дефект был в под-вызове dokaz в неявном cwd вызывающего).
set +e
dk="$(cd "$ROOT" && CI_KLASS_API="https://api.github.com/repos/${repo}" bash "$SELF_DIR/ci_klass.sh" dokaz "$sha" 2>&1)"
drc=$?
set -e
case "$drc" in
  0) printf '  ok   CI зелёный: лёгкое по %s, тяжёлое — по кодовому хешу, %s\n' "$short" "$dk" >&2
     exit 0 ;;
  2) die "CI не ответил по $short (доказательство тяжёлого): $dk" ;;
  *) die "тяжёлые джобы по $short пропущены, а $dk" ;;
esac
