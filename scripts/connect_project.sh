#!/usr/bin/env bash
# НЕ БАРЬЕР: инструмент оркестратора — одна команда подключения проекта (контракт 125 И-5…И-7);
# её приёмка — красная батарея fixtures/workshop_project/sessii_125/red_sessii_125.sh (контракт 125 §ПРОВОДКА).
# scripts/connect_project.sh — ОДНА команда подключения чужого репозитория к режиму
# проекта (контракт 125, И-5…И-7; хвост задания — 136 И-4): клон HTTPS через
# gh-учётные двойника станции (или уже существующий git-клон) → раскладка
# харнеса под `.harness/` и профиль `.harness/harness.project.json` (А10, 184) → ровно один запуск
# сессии проекта: `workshop --yolo <корень> -- <MSG>` (корень — отдельный
# позиционный аргумент ДО `--`, MSG — непустой, единственный после; последний
# argv — MSG; дописывать корень в MSG запрещено — 136 v2, Rev136-B1).
#
# CLI: ровно один аргумент —
#   https://github.com/<владелец>/<имя>[.git]  |  путь к git-клону
# Имя URL кладётся в `${HARNESS_PROJECTS_DIR:-$HOME/projects}/<имя>`; projectId —
# это имя в нижнем регистре, символ вне `[a-z0-9_-]` заменён на `-` (класс 055).
#
# Раскладка (И-6): в дереве проекта новое — ТОЛЬКО `.harness/` (профиль — внутри). Секреты
# приходят из дома секретов станции в `.harness/.env` (режим 600, локальное
# исключение `.git/info/exclude`), значения не печатаются и не попадают ни в индекс,
# ни в HEAD. Именованные отказы (каждый rc 1 ДО сессии, сессия не запускается):
#   projectid-vne-klassa — имя не даёт projectId класса `^[a-z0-9][a-z0-9_-]*$`;
#   env-v-indekse         — `.harness/.env` уже отслеживается git проекта: секреты
#                           не пишутся, файл не трогаем (снять с учёта: `git rm
#                           --cached .harness/.env`);
#   sekret-v-dereve       — значение СЕКРЕТНОГО ключа дома секретов нашлось в файле,
#                           который git
#                           проекта может проиндексировать (отслеживаемом или
#                           неигнорируемом), под ЛЮБЫМ именем — судим рабочую копию
#                           на КАЖДОМ входе, повторный вход не слабее первого.
# Повтор (И-7): досоздаётся только отсутствующее; объявления проекта (свой профиль,
# свой HANDOFF, пин в `config/harness_pin.json`) не переписываются и не дублируются.
#
# rc 0 — сессия проекта запущена (exec `workshop --yolo <корень> -- <MSG>`,
# код сессии — её код);
# rc 1 — именованный отказ (см. список выше), сессия НЕ запускалась;
# rc 2 — неверный вызов (аргумента не ровно один).
set -u
HERE=$(cd "$(dirname "$0")/.." && pwd)
otkaz() { printf 'connect ОТКАЗ: %s\n' "$*" >&2; exit 1; }
[ $# -ge 1 ] && [ $# -le 3 ] || { printf 'connect ОТКАЗ: вход — URL или путь [--task-file F]\n' >&2; exit 2; }
TASKFILE_ARG=""
if [ "${1:-}" = "--task-file" ]; then
  TASKFILE_ARG="${2:?}"
  shift 2
fi
[ $# -eq 1 ] || { printf 'connect ОТКАЗ: ровно один вход — URL или путь\n' >&2; exit 2; }
IN=$1

# ── корень и имя проекта ────────────────────────────────────────────────────
case "$IN" in
  https://github.com/*/*)
    printf '%s' "$IN" | grep -Eqx 'https://github\.com/[A-Za-z0-9_.-]+/[A-Za-z0-9_.-]+' \
      || otkaz "URL вне грамматики: $IN"
    IMYA=${IN##*/}; IMYA=${IMYA%.git}
    KOREN="${HARNESS_PROJECTS_DIR:-$HOME/projects}/$IMYA" ;;
  *)
    [ -d "$IN/.git" ] || otkaz "вход не URL и не git-клон: $IN"
    KOREN=$(cd "$IN" && pwd); IMYA=${KOREN##*/} ;;
esac

# ── projectId: имя в нижнем регистре, класс 055 ─────────────────────────────
PID=$(printf '%s' "$IMYA" | tr 'A-Z' 'a-z' | tr -c 'a-z0-9_-' '-')
printf '%s' "$PID" | grep -Eqx '[a-z0-9][a-z0-9_-]*' \
  || otkaz "projectid-vne-klassa: имя «$IMYA» не даёт projectId класса ^[a-z0-9][a-z0-9_-]*$"

if [ ! -d "$KOREN/.git" ]; then
  # URL: клон HTTPS с учётными двойника gh; `-c credential.helper=` гасит.helper
  # из конфигурации машины, чтобы маршрут к токену был один — наш.
  mkdir -p "$(dirname "$KOREN")"
  git -c credential.helper= -c 'credential.helper=!gh auth git-credential' clone -q "$IN" "$KOREN" \
    || otkaz "клон не удался: $IN"
fi
cd "$KOREN" || otkaz "нет корня: $KOREN"

# ── 136: пин сессии проекта (НАБЛ-П3): worktree ПОД $PSTATE, вне дерева ──────
PSTATE_BASE="${S136_PSTATE_BASE:-$HOME/dev-harness-projects}"
PSTATE="$PSTATE_BASE/$PID"
mkdir -p "$PSTATE/wt"
PIN_WT="$PSTATE/wt/wip-136-demo"
PIN_BR="wip/136/demo"
if [ ! -e "$PIN_WT" ]; then
  git worktree add -q -b "$PIN_BR" "$PIN_WT" \
    || { printf 'connect ОТКАЗ: worktree-пин не создан\n' >&2; exit 1; }
fi

# 136 v3-достройка (Rev136c-B1): путь реестра — из ЕДИНОГО project_paths_resolve
# (frozen И-6 «путь трассы — из ЕДИНОГО project_paths_resolve»; ПЕРЕСЕЧЕНИЕ
# implementer «103 профильные пути — единственный источник»), образец —
# scripts/done_wave.sh:117-124; библиотека next_id.sh — сиблинг установки
# ($HERE/scripts). Никаких собственных jq-разборов пути реестра: на законном
# профиле БЕЗ workflowPaths (996 repo:workflowPaths:optional → FALLBACK-
# NO-WORKFLOW, эффективный реестр $REPO/registry) собственный jq давал
# .harness/registry ≠ резолверу — дверь сеет/сверяет одно место, make_task
# читает другое (обход X Rev136c). Порядок: сперва конфиг трассы (нет jq/
# конфига → trassa-net-konfiga ДО резолвера — резолверу тоже нужен jq, отказ
# остаётся именованным по трассе, b5); резолв реестра — НИЖЕ, ПОСЛЕ того как
# каркас установит профиль и слой проекта: на СВЕЖЕМ проекте резолв ДО
# профиля даёт LEGACY-FALLBACK корневой registry ≠ эффективному реестру
# подключённого проекта (профиль с workflowPaths) — тот же класс
# рассогласования дверь↔make_task, что и собственный jq (R136c-B1, мир 125).
ORCH_MODEL="$(jq -er '.roles.orchestrator as $r | .tiers[$r].model as $m | .models[$m[1:]]' "$HERE/config/agent_models.json" 2>/dev/null)" \
  || { printf 'connect ОТКАЗ: trassa-net-konfiga: %s/config/agent_models.json\n' "$HERE" >&2; exit 1; }

# 136 (НАБЛ-П11): процедура субагентных пинов — дверь кладёт в $PSTATE/bin
# скрипт выдачи: каждому субагенту сессии — свой linked worktree под $PSTATE/wt
# и пара WORKTREE=/BRANCH= в его задание. Повторная выдача того же <автор> —
# существующий worktree, без дублирования (И-7).
mkdir -p "$PSTATE/bin"
if [ ! -e "$PSTATE/bin/subagent-pin.sh" ]; then
  {
    printf '#!/usr/bin/env bash\n'
    printf '# 136: пин субагента сессии проекта (НАБЛ-П11). Usage: subagent-pin.sh <NNN> <avtor>\n'
    printf 'set -u\n'
    printf '[ $# -eq 2 ] || { printf "subagent-pin ОТKAZ: NNN avtor\\n" >&2; exit 2; }\n'
    printf 'BASE="${S136_PSTATE_BASE:-$HOME/dev-harness-projects}/%s"\n' "$PID"
    printf 'WT="$BASE/wt/wip-$1-$2"; BR="wip/$1/$2"\n'
    printf 'mkdir -p "$BASE/wt"\n'
    printf '[ -e "$WT" ] || git -C "%s" worktree add -q -b "$BR" "$WT" || { printf "subagent-pin OTKAZ: worktree\\n" >&2; exit 1; }\n' "$KOREN"
    printf 'printf "WORKTREE=%%s\\nBRANCH=%%s\\n" "$WT" "$BR"\n'
  } > "$PSTATE/bin/subagent-pin.sh"
  chmod +x "$PSTATE/bin/subagent-pin.sh"
fi

# Стартовое сообщение (НАБЛ-П6): --task-file | NEXT_TASK.md | служебный бриф.
if [ -n "$TASKFILE_ARG" ]; then
  [ -f "$TASKFILE_ARG" ] || { printf 'connect ОТКАЗ: нет файла задания: %s\n' "$TASKFILE_ARG" >&2; exit 1; }
  MSG="$(cat "$TASKFILE_ARG")"
elif [ -s .harness/NEXT_TASK.md ]; then
  MSG="$(cat .harness/NEXT_TASK.md)"
else
  MSG="Сессия проекта поднята без задания: прочитай .harness/HANDOFF.md и .harness/ROADMAP.md проекта, выбери предмет, доложи план."
fi
# 136: распознаём ВСЕ декларации в задании по токенизатору 032/066, включая
# inline pin:WORKTREE=...:BRANCH=... и пустые/половинные декларации. Регулярное
# выражение токена совпадает с path-guard.ts; пустое значение явно отвергается.
# Значения сравниваются только с парой этой двери, до exec workshop.
PIN_TOKENS="$(printf '%s\n' "$MSG" | grep -Eo '(^|[:;,])[[:space:]]*(WORKTREE|BRANCH)=[^[:space:],;:]*' || true)"
_wt_count=0 _br_count=0 _pin_wrong=0
while IFS= read -r _token; do
  [ -n "$_token" ] || continue
  [[ "$_token" =~ (WORKTREE|BRANCH)=(.*)$ ]] || continue
  _key="${BASH_REMATCH[1]}"
  _value="${BASH_REMATCH[2]}"
  # Страж 066 снимает терминальную пунктуацию с непустых значений.
  _value="$(printf '%s' "$_value" | sed -E 's/[.,;:!?]+$//')"
  if [ "$_key" = WORKTREE ]; then
    _wt_count=$((_wt_count+1))
    [ "$_value" = "$PIN_WT" ] || _pin_wrong=1
  else
    _br_count=$((_br_count+1))
    [ "$_value" = "$PIN_BR" ] || _pin_wrong=1
  fi
done <<< "$PIN_TOKENS"
if [ "$_pin_wrong" -ne 0 ] || [ "$_wt_count" -ne "$_br_count" ]; then
  otkaz "PIN_CHUZHOJ: задание несёт чужую либо половинную декларацию пина"
fi
if [ "$_wt_count" -gt 1 ]; then
  otkaz "PIN_DUBL: повтор пин-пары в задании"
fi
if [ "$_wt_count" -eq 0 ]; then
  MSG="$MSG
WORKTREE=$PIN_WT
BRANCH=$PIN_BR"
fi

# ── Adv125-Б: инструменты сканера секретов — fail-closed ДО записи секретов
# и запуска сессии. Без них `sekret-v-dereve` ниже = лотерея: `awk: command not
# found` оставлял пустой список значений и код шёл до `exec workshop`. Хотя бы
# один нужный инструмент отсутствует — отказ.
for _need in sed grep git mktemp xargs; do
  command -v "$_need" >/dev/null 2>&1 \
    || otkaz "нет инструмента сканера секретов: $_need (sekret-v-dereve нуждается в нём)"
done

# ── А10/184: профиль репо — ТОЛЬКО .harness/harness.project.json ─────────────
# Корневой профиль и внутренний рядом — именованный отказ profil ДО записи
# секретов и сессии: ни fallback, ни молчаливое слияние двух профилей.
if [ -e harness.project.json ] || [ -L harness.project.json ]; then
  if [ -e .harness/harness.project.json ] || [ -L .harness/harness.project.json ]; then
    otkaz "profil: корневой harness.project.json рядом с .harness/harness.project.json — fallback нет; удалите корневой профиль"
  fi
fi

# ── секреты: сперва отказ «уже отслеживается», лишь потом запись ──────────────
git ls-files --error-unmatch -- .harness/.env >/dev/null 2>&1 \
  && otkaz "env-v-indekse: .harness/.env отслеживается git проекта — секреты не пишутся; снять с учёта: git rm --cached .harness/.env"
DOM_SEKRETOV="$HOME/.config/dev-harness/secrets.env"

# ── каркас слоя проекта: только то, чего ещё нет ────────────────────────────
ORIGIN=$(git remote get-url origin 2>/dev/null || printf '%s' "$KOREN")
mkdir -p .harness/contracts .harness/verdicts .harness/registry .harness/fixtures

# `.env` — ключи списка bootstrap_env лаунчера, из дома секретов (вне дерева
# проекта), режим 600; корень проекта — наследие подключения до 125.
if [ ! -f .harness/.env ] && [ ! -f .env ]; then
  [ -f "$DOM_SEKRETOV" ] || otkaz "нет дома секретов: $DOM_SEKRETOV"
  ( umask 077; grep -E '^(ZAI_API_KEY|MINIMAX_API_KEY|METERING_PROXY_URL|METERING_PROXY_TOKEN)=' "$DOM_SEKRETOV" > .harness/.env || true )
fi
# Исключение локальное (вне дерева): индекс и HEAD проекта секрет не видят.
grep -qxF '.harness/.env' .git/info/exclude 2>/dev/null || printf '.harness/.env\n' >> .git/info/exclude

# Пин версии omp — версия УСТАНОВЛЕННОГО omp; пин наследия в config/ не дублируется.
if [ ! -f .harness/harness_pin.json ] && [ ! -f config/harness_pin.json ]; then
  VER=$(omp --version 2>/dev/null | sed 's|^omp/||')
  [ -n "$VER" ] || otkaz "omp --version пуст — пин не поставить"
  printf '{"version":"%s"}\n' "$VER" > .harness/harness_pin.json
fi

git config --local receive.denyCurrentBranch refuse

# Профиль — внутри `.harness/` (его читает резолвер 996 и инструменты харнесса);
# объявления проекта поверх не трогаем. Прежний корневой профиль (подключение до А10)
# переносится в `.harness/harness.project.json` ПОБАЙТНО, значения не теряются.
if [ ! -e .harness/harness.project.json ] && { [ -e harness.project.json ] || [ -L harness.project.json ]; }; then
  [ -f harness.project.json ] && [ ! -L harness.project.json ] \
    || otkaz "profil: корневой harness.project.json не обычный файл — перенос не выполнен"
  if git ls-files --error-unmatch -- harness.project.json >/dev/null 2>&1; then
    git mv -- harness.project.json .harness/harness.project.json \
      || otkaz "profil: git mv корневого профиля в .harness/ не удался"
  else
    mv -- harness.project.json .harness/harness.project.json \
      || otkaz "profil: перенос корневого профиля в .harness/ не удался"
  fi
fi
if [ ! -f .harness/harness.project.json ]; then
  YAZYK=bash
  if [ -f Cargo.toml ]; then YAZYK=rust
  elif ls package.json ./*/package.json >/dev/null 2>&1; then YAZYK=typescript
  fi
  jq -n --arg pid "$PID" --arg origin "$ORIGIN" --arg lang "$YAZYK" \
    '{schemaVersion:1,repoId:$pid,language:$lang,
      workflowPaths:{contracts:".harness/contracts",verdicts:".harness/verdicts",
        registry:".harness/registry",fixtures:".harness/fixtures",state:".harness"},
      git:{canonicalRemote:$origin},
      contextPack:{rows:[{kind:"map",path:".harness/HANDOFF.md",
        roles:"orchestrator,architect,implementer,reviewer,adversary",mandatory:true,
        why:"каркас подключения 125: состояние проекта"}]},
      projectLayer:{version:"v1",profilePath:".harness/project-layer.json"}}' \
    > .harness/harness.project.json
fi
[ -f .harness/project-layer.json ] \
  || jq -n --arg pid "$PID" '{schemaVersion:1,version:"v1",projectId:$pid,workspaceId:$pid}' \
     > .harness/project-layer.json
[ -s .harness/HANDOFF.md ] \
  || printf '## ГДЕ МЫ (подключение %s)\n\n- проект подключён одной командой; предмет не выбран.\n' "$PID" \
     > .harness/HANDOFF.md
[ -s .harness/NABLIUDENIA.md ] || printf '# Наблюдения проекта %s\n' "$PID" > .harness/NABLIUDENIA.md
[ -s .harness/ROADMAP.md ]    || printf '# ROADMAP проекта %s\n' "$PID"    > .harness/ROADMAP.md

# 136 v3-достройка (Rev136c-B1): путь реестра — из ЕДИНОГО project_paths_resolve
# (frozen И-6 «путь трассы — из ЕДИНОГО project_paths_resolve»; ПЕРЕСЕЧЕНИЕ
# implementer «103 профильные пути — единственный источник»), образец —
# scripts/done_wave.sh:117-124; библиотека next_id.sh — сиблинг установки
# ($HERE/scripts). Резолв — ПОСЛЕ каркаса выше: профиль и слой уже установлены
# (на свежем проекте резолв ДО профиля = LEGACY-FALLBACK корневой registry ≠
# эффективному реестру подключённого проекта; собственный jq давал
# .harness/registry ≠ резолверу — дверь сеет/сверяет одно место, make_task
# читает другое, обход X Rev136c). Библиотеки нет в установке — именованный
# отказ net-rezolvera-putej (никакого собственного jq-заместителя).
NEXT_ID_LIB=1 source "$HERE/scripts/next_id.sh" \
  || { printf 'connect ОТКАЗ: net-rezolvera-putej: %s/scripts/next_id.sh\n' "$HERE" >&2; exit 1; }
KOREN_ABS="$(cd "$KOREN" && pwd -P)"
PPR_JSON="$(project_paths_resolve "$KOREN_ABS")" \
  || otkaz "profil-ne-razreshaetsja: $KOREN_ABS"
REG_ABS="$(printf '%s' "$PPR_JSON" | jq -r '.registry')"
[ -n "$REG_ABS" ] || otkaz "profil-bez-registry: $KOREN_ABS"
REG_REL="${REG_ABS#"$KOREN_ABS"/}"
[ "$REG_ABS" != "$REG_REL" ] || otkaz "registry-vne-kornja: $REG_ABS"
mkdir -p "$REG_REL"

# Трасса (семантика — см. блок резолва выше): подмена (чужая модель, дубль
# строк, лишняя строка, read-only файл) — trassa-rashozhdenie rc 1 ДО exec,
# файл не изменяется: ни молчаливое принятие, ни перезапись, ни дописывание
# (И-7: повтор пишет только отсутствующее; пустой файл = отсутствующее);
# равен конфигу — повтор без записи, сессия поднимается.
TRASSA="$(printf 'orchestrator\t%s\tallowed\n' "$ORCH_MODEL")"
if [ -s "$REG_REL/trace.tsv" ]; then
  [ "$(cat "$REG_REL/trace.tsv" 2>/dev/null)" = "$TRASSA" ] \
    || otkaz "trassa-rashozhdenie: $REG_REL/trace.tsv ≠ конфигу установки $HERE/config/agent_models.json"
else
  printf '%s\n' "$TRASSA" > "$REG_REL/trace.tsv"
fi

# 136 (НАБЛ-П10): сев ПУСТОГО перечня исключений паритета CI в workflowPaths
# проекта (заполнение — объявления проекта с причинами, НЕ дело двери);
# корневой config/ дереву проекта не пишется (И-6 125). И-7: повтор не пишет.
[ -e "$REG_REL/ci_parity_exceptions.txt" ] || : > "$REG_REL/ci_parity_exceptions.txt"

# ── последний страж: значение дома секретов в файле, который git проиндексирует ──
# Adv125-А: парсер как у workshop `load_env` (срез парных кавычек — `sed
# 's/^["'"'"']//;s/["'"'"']$//'`); значения ЛЮБОЙ длины (контракт И-6 порога
# не задаёт — короткое значение = секрет, не пустышка); в файле значений ОБЕ
# формы записи — дословная (как в secrets.env) и без обрамляющих кавычек, —
# иначе значение `"<secret>"` в файле данных не совпадёт со значением,
# которое `sed`-парсер забрал. Без awk (Adv125-Б — `awk: command not found`
# раньше оставлял пустой ZNACH и сканер шёл дальше). Под ЛЮБЫМ именем файла;
# в отказе — имя файла, не значение.
if [ -f "$DOM_SEKRETOV" ]; then
  # 142 v2 (слово владельца 2026-10-27 ~15:10 UTC, вариант (а)): ЛЮБОЙ байт
  # NUL (0x00) в СЫРОМ файле дома секретов — именованный отказ sekret-v-dereve
  # ДО разбора парсером и ДО workshop: bash `read` молча удаляет NUL (замер
  # арбитража contracts-142-impl-arbitraz: единственный удаляемый байт из 256),
  # и строка `FOO_URL\0=<значение>` нормализовалась бы в адресное имя класса
  # И-3 — без нормализации и без исключения И-3 для строки с NUL. Отказ — на
  # ЛЮБОЙ строке с NUL (имя, значение, комментарий, пропускаемая, без
  # хвостового LF); в отказе — имя файла и категория «NUL», не значение.
  # Ошибка инструмента предпроверки (grep rc ≥ 2) — отказ, не пропуск.
  if LC_ALL=C grep -qaP '\x00' -- "$DOM_SEKRETOV"; then
    otkaz "sekret-v-dereve: NUL (байт 0x00) в доме секретов «$DOM_SEKRETOV» — файл не читается как KEY=VALUE; сессия не запускается"
  elif [ "$?" -ne 1 ]; then
    otkaz "sekret-v-dereve: предпроверка NUL дома секретов не исполнилась — сессия не запускается"
  fi
  ZNACH=$(mktemp) || otkaz "нет mktemp"
  # 142 (skaner-sekretov, слово владельца 2026-10-26): страж судит только
  # значения СЕКРЕТНЫХ ключей дома секретов; адреса и прочие параметры дома
  # секретов (адресный суффикс имени И значение без учётных данных) не
  # сканируются. Секретный маркер в имени сильнее адресного суффикса;
  # неизвестное имя — СЕКРЕТ (fail-closed: перечень секретов открыт —
  # DATABASE_URL с учётными данными, PRIVATE_KEY, *_PASSPHRASE, AUTH, COOKIE…).
  # Канон предиката — ТРИ строки ниже (побайтово из source.json батареи 142,
  # единый источник; клетка r1 сверяет их в субъекте); IMYA_RE — грамматика
  # имени ключа 125 (вердикт adv contracts-142-impl-v1, блокер 1: только ключ
  # грамматики может получить исключение И-3; клетка r2 сверяет её в субъекте).
  SEKRET_MARKERY="KEY TOKEN SECRET PASSWD PASSWORD PASSPHRASE PRIVATE AUTH COOKIE CREDENTIAL"
  ADRES_SUFFIKSY="_URL _HOST _PORT _ADDR _ENDPOINT _NAME URL HOST PORT ADDR ENDPOINT NAME"
  # 142 v4 (слово владельца 2026-10-28, R142-S1; арбитраж
  # verdicts/arbitration/contracts-142-v4-arbitraz.md — критик 2/2 исчерпан,
  # сужения OBJECT 25bda098 относительно v3 отменены): ДВЕ ветви одной
  # канон-строки. (1) Токен-ветвь `^([^/?#[:space:]]*:)?//[^/?#[:space:]]+@`
  # судит authority ВНЕШНЕГО адреса — абсолютного (`https://<токен>@host`) и
  # scheme-relative (`//<токен>@host`): от начала значения необязательная
  # `схема:`, `//`, непустой фрагмент без `/`/`?`/`#`/пробела, `@`; якорь `^`
  # и класс без `/?#` эквивалентны «первому `://`» (POSIX ERE без lookahead
  # «первый» не выражает; вложенный `://…@` достижим только после `?`/`/`/`#`
  # внешнего адреса — не ловится); токен длины 1 судим, пустой `://@host` —
  # нет. (2) Двоеточие-ветвь `[^/@[:space:]]*:[^/@[:space:]]*@` — строка
  # v1/v3 БАЙТ В БАЙТ, без якоря и без границ `?`/`#`: ЛЮБОЙ фрагмент
  # `user:pass@`/`:pass@` в значении (DSN без схемы, пустой пользователь
  # `:pass@`, `mailto:`, пароль с сырыми `?`/`#`, неразделимая с ним пара
  # порт+`@` в запросе/фрагменте — осознанный fail-closed, паритет v3).
  # Канон v4 содержит канон-строку v3 буквальной альтернативой — множество
  # судимых значений v4 ⊇ v3 по построению (И-4); расширение — токен-ветвь.
  # scp-форма `git@host:path` и токен без `://` — вне канона
  # (§НЕ ЗАЩИЩАЕТ контракта); судейство — один grep -Eq по сырой строке
  # (r1, байт в байт).
  USERINFO_RE='(^([^/?#[:space:]]*:)?//[^/?#[:space:]]+@|[^/@[:space:]]*:[^/@[:space:]]*@)'
  IMYA_RE='[A-Za-z_][A-Za-z0-9_]*'
  sekretnyj_marker() { for _m in $SEKRET_MARKERY; do case " $1 " in *" $_m "*) return 0 ;; esac; done; return 1; }
  adresnyj_suffiks() { for _s in $ADRES_SUFFIKSY; do [ "$1" != "${1%$_s}" ] && return 0; done; return 1; }
  # Парсим KEY=VALUE как workshop (125 дословно): разрез по первому «=», ключ —
  # alphanumeric с подчёркиванием; CRLF — снять ДО разбора значения; идиома
  # последней строки — `read` возвращает ≠0 на неполной строке, без
  # `|| [ -n "$k" ]` значение ПОСЛЕДНЕЙ строки secrets.env терялось (Рв125b-2);
  # пустое значение — пропускаем (пустой шаблон grep -f матчит все файлы);
  # значения ЛЮБОЙ длины — порога нет, короткое значение секретного ключа =
  # секрет; в файле значений ОБЕ формы — дословная и без обрамляющих кавычек.
  while IFS='=' read -r k v || [ -n "$k" ]; do
    v="${v%$'\r'}"
    case "$k" in ''|'#'*) continue ;; esac
    k="${k%% *}"
    [ -n "$v" ] || continue
    _ku=$(printf '%s' "$k" | tr 'a-z' 'A-Z')
    _kt=${_ku//_/ }
    if sekretnyj_marker "$_kt"; then :
    elif printf '%s' "$k" | grep -Eqx -- "$IMYA_RE" \
      && adresnyj_suffiks "$_ku" && ! printf '%s' "$v" | grep -Eq -- "$USERINFO_RE"; then
      continue # параметр дома секретов: адрес/порт/имя без учётных данных; исключение И-3 — только имени грамматики IMYA_RE (adv 142-impl-v1)
    fi
    printf '%s\n' "$v"
    u=$(printf '%s' "$v" | sed 's/^["'"'"']//;s/["'"'"']$//')
    [ -n "$u" ] && printf '%s\n' "$u"
  done < "$DOM_SEKRETOV" > "$ZNACH"
  HIT=""
  if [ -s "$ZNACH" ]; then
    HIT=$(git ls-files -z --cached --others --exclude-standard | xargs -0r grep -lsF -f "$ZNACH" -- | sed -n 1p)
  fi
  rm -f "$ZNACH"
  unset ZNACH _need _ku _kt
  [ -z "$HIT" ] || otkaz "sekret-v-dereve: значение дома секретов в файле «$HIT», который git может проиндексировать — сессия не запускается"
fi

# Финальный оракул — ТОЛЬКО настоящий extract-pin 066 на ЦЕЛОМ MSG, а не на
# отдельно выданных WT/BR. 136 v2 (Rev136-B2а): собственного сканера-замены у
# двери НЕТ; стража нет или нечем его исполнить — именованный отказ strazh-net
# ДО exec, никакой «эквивалентной» подмены оракулом двери.
command -v node >/dev/null 2>&1 \
  || otkaz "strazh-net: нечем исполнить страж установки (node): $HERE/.omp/extensions/path-guard.ts"
[ -f "$HERE/.omp/extensions/path-guard.ts" ] \
  || otkaz "strazh-net: страж установки отсутствует: $HERE/.omp/extensions/path-guard.ts"
_extracted="$(node "$HERE/.omp/extensions/path-guard.ts" --extract-pin "$MSG")" \
  || otkaz "PIN_CHUZHOJ: невозможно извлечь итоговый пин"
[ "$(printf '%s' "$_extracted" | jq -r '.worktree // empty')" = "$PIN_WT" ] \
  || otkaz "PIN_CHUZHOJ: итоговый текст не извлекается в пин двери"

# ── одна сессия + хвост задания (093 И-5) ────────────────────────────────────
export HARNESS_PROJECT_LAYER_ROOT="${HARNESS_PROJECT_LAYER_ROOT:-$KOREN}"
WORKSHOP_BIN="${S136_WORKSHOP:-$HERE/workshop}"
exec "$WORKSHOP_BIN" --yolo "$KOREN" -- "$MSG"