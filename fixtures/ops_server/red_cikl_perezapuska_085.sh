#!/usr/bin/env bash
# Красная/зелёная батарея 085 «цикл перезапуска = репо»
# (contracts/085-cikl-perezapuska-repo.md; семья fixtures/ops_server/ — probe-only 034,
# прямое предъявление вне case_*-глоба; входы-снимки — fixtures/ops_server/cikl_085/).
#
# Контракт 997 (Н-304): миграция диагноза И-5: «ресурсный предел не создан»
# (старая 093-ветвь запуска-без-потолка удалена) → «запуск в scope не подтверждён»
# (новая: канал подтверждения через анонимный пайп). Свойство отказа без потолка
# сохраняется (085, инв. 6 «свойство сохраняется»). м5/р2 сохраняются —
# строки снимка `cikl_085/stancija.orch-loop` ищутся в субъекте построчно;
# правка lock-fd стратегии (инв. 5) вынесена в форму, сохраняющую строки
# снимка `( while sleep 5; do` и `  done ) &` дословно.
#
# СУБЪЕКТЫ (дерево OPS_ROOT, по умолчанию — дерево батареи):
#   ops/server/user/orch-loop — цикл перезапуска: станция + потолок памяти; строка MSG —
#   v2 контракта 085 (И-10: актуальные источники, слово владельца 2026-11-17);
#   ops/server/root/orch-peak — сторож: слияние станции b3e354cd и версии 080.
# ВХОДЫ-СНИМКИ (sha256 — пины в памяти батареи; сверяются копии в скратче ДО вызова
# субъекта, оракулы р1/р2 и MSG станции читаются в память из сверенных копий):
#   stancija.orch-loop, stancija.orch-peak — станция, живой съём 2026-10-05
#   (строка MSG снимка orch-loop заменена v2 контракта 085, 2026-11-17);
#   slijanie.orch-peak — git merge-file -p -L stancija -L baza -L v080 (3 конфликта);
#   repo-fad71b15.orch-loop, repo-8380d01f.orch-peak — прежние версии репо (стабы).
#
# КЛЕТКИ (вход → наблюдение):
#   р0  sha256 снимков == пинам; расхождение — rc 2 (подмена входа), не красная;
#   р1  И-1: строки slijanie вне трёх конфликтных кусков есть в orch-peak в том же
#       порядке (вставки допустимы), кроме строки kill_session со стоп-файлом (И-4д);
#   р2  И-2: строки stancija.orch-loop есть в orch-loop в том же порядке, кроме строки
#       запуска сессии (И-5); красное несёт текст первой пропавшей строки;
#   т1  И-10 (v2): MSG автоперезапуска — актуальные источники: строк MSG='…' в субъекте
#       ровно одна; несёт все обязательные ссылки (HANDOFF «ГДЕ МЫ», registry/plan.tsv,
#       registry/pauzy.tsv, стартап-протокол роли, раздел «Автоперезапуск orch-loop
#       и два слота»); без «Следующая сессия», «$» и «`»; ≤ 800 байт; == MSG снимка.
#   л1-л10 И-3: цикл в скратче, сессия-подделка по плану, токен на сессию (early — маркер
#       на 1 с; normal — на 8 с; exit/crash/crash2 — выход 0/1/2; stopkill — ORCH_STOP и выход 143;
#       cancel — маркер снят в GRACE, сам выход 0; termrm — снятие маркера на SIGTERM;
#       oom — SIGKILL себе, rc 137); мир цикла несёт заглушки тест-режима 093: шим
#       systemd-run и заглушки sudo/getent — первыми в PATH ТОЛЬКО субъекта клетки
#       (см. «Заглушки тест-режима 093» ниже) — сессия-подделка проходит путь 093:
#       systemd-run --scope → sh → sudo -nu orchagent → workshop;
#       ORCH_GRACE=1 ORCH_MIN_LIFE=9 ORCH_EARLY_WAIT=1
#       ORCH_EARLY_MAX=3, если клетка не задаёт иное; л9/л10 — смешанные планы
#       ранний/падение: общий счёт нештатных завершений подряд (И-3);
#   п1-п12 И-4: сторож в мире шва ORCH_PEAK_TEST 080 (say.log, omp-pids, killed.log),
#       ORCH_USER=nobody (дом /nonexistent: запись в пути станции невозможна),
#       ORCH_LOOP_STOP в скратче, toy-repo с bare origin, журнал верхнего уровня с usage;
#       пороги CTX_* и IDLE — умолчания субъекта; п5 — четыре входа, каждый своей строкой;
#       п12 — stop с несохранённым при ORCH_PEAK_GRACE=0: сообщение отсрочки доставлено
#       (уходит ДО проверки срока — не зависит от длительности опроса unsaved на
#       нагруженном хосте), отчёт записан, сессия погашена; срок 0 — детерминированная
#       форма гонки CI 2026-10-14/15 (п5[stop] при GRACE=1: срок истекал за первый опрос);
#   м1-м4, м6 И-5 (семантика 093: ветка запуска-без-потолка удалена): шим systemd-run
#       (журнал argv, XDG_RUNTIME_DIR, вида и исхода вызова; pass — exec после «--»;
#       refuse — rc 1 без исполнения на каждом вызове; refuse-first-session — rc 1 без
#       исполнения ровно на первом запуске сессии, прочие вызовы — exec); запуск сессии —
#       команда после «--» кончается парой «workshop MSG» (правило — только в шиме);
#       м1/м2 сверх вектора scope судят журнал заглушки sudo: ≥1 вызов
#       «-nu orchagent <workshop> --yolo -- <MSG>» — путь 093 (И-3) предъявлен;
#       м4 — отказ scope = именованный отказ (LIT_REFUSE093), сессия НЕ стартует,
#       цикл останавливается; м6 — отказ ровно первого запуска сессии: именованный
#       отказ и останов, вызовов-проб systemd-run нет (каждый вызов — запуск сессии);
#       м5 — живой systemd-run --user с заглушками sudo/getent в PATH субъекта
#       (где user-менеджера нет — «пропуск с пометкой»);
#   с1, с2 (режим stancija) И-8: живая станция; с1 — три пути и оба юнита orch-memcap.
# Граница наблюдаемости: шим и заглушки подменяют systemd-run/sudo/getent через PATH
#       ТОЛЬКО субъекта клеток — скратч-каталоги батареи, вычищаются по EXIT, глобальный
#       PATH вызывающего не трогается; абсолютный путь мимо PATH — «не вызван», красное.
#
# Заглушки тест-режима 093 (слово владельца 2026-10-11 ~14:10+14:20 UTC, задача п.3
# fork n266): живут ТОЛЬКО в тестовых каталогах батареи (скратч tmp, НЕ ops/server/*,
# НЕ в production-путях), первыми в PATH только на время прогона клетки.
#   sudo    — пропускает ТОЛЬКО форму «-nu orchagent <команда>…» (exec команды);
#             каждый вызов журналируется (argv через NUL) в $W/stub/sudo/call.N;
#             пользователь обязан разрешаться «getent passwd orchagent» — фиктивной
#             записи станции (заглушка getent ниже); не разрешается — как живой sudo:
#             «sudo: unknown user: orchagent», rc 1; любой иной вызов — stderr
#             «заглушка sudo: неожиданный вызов: <аргументы>», rc 97;
#   systemd-run (шим) — пропускает ТОЛЬКО форму живого orch-loop контракта 093
#             («--user --scope … -p MemoryMax=<лимит> -p MemorySwapMax=0 -- <команда>»,
#             сверено с кодом ops/server/user/orch-loop); иной вызов — stderr
#             «заглушка systemd-run: неожиданный вызов: <аргументы>», rc 97;
#   getent  — отвечает ТОЛЬКО на «passwd orchagent» фиктивной записью
#             orchagent:x:9093:9093::/var/lib/orch-agent:/usr/sbin/nologin (дом —
#             AGENT_HOME живого orch-loop по умолчанию); каждый вызов журналируется
#             в $W/stub/getent/call.N; иной вызов — rc 2, как живой getent на пустой записи.
#
# Н-39: привязка стабов к входам — список STUBS построителя ниже (id, клетка, метка,
# основа, правки): снимки прежних версий и мутации честной симуляции. Мера смерти
# (А-338): пойман — только исполненное отклонение на своём входе; авария (синтаксис,
# unbound, пустой журнал, завис) — красная «стаб не исполнился». Диффпроба: тот же вход
# на честной симуляции FIXSIM обязан быть зелёным.
#
# Режимы: без аргумента — все клетки, стаб-пак и диффпроба (параллельно, ≈ 1 мин);
#   fast — проба гейта 036: р0 л1 п1 м1; stancija — с1 с2 на живой станции;
#   FIXSIM=1 — субъект = честная симуляция, собранная в скратче из снимков (А-318).
# Коды возврата: 0 — клетки зелёные, стабы N/N пойманы, диффпроба зелёная;
#   1 — красная клетка, живой/неисполнившийся стаб, красная диффпроба;
#   2 — нечем проверить (нет инструмента, подмена входа, нет живого цикла в stancija).
#
# Использование:
#   bash fixtures/ops_server/red_cikl_perezapuska_085.sh [fast|stancija]
#   FIXSIM=1 bash fixtures/ops_server/red_cikl_perezapuska_085.sh [fast]
#   OPS_ROOT=<дерево-субъекта> bash fixtures/ops_server/red_cikl_perezapuska_085.sh

set -uo pipefail

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
OPS_ROOT="${OPS_ROOT:-$(cd "$HERE/../.." && pwd -P)}"
SNAP_DIR="$HERE/cikl_085"
F080="$HERE/../dver_bugfiks_080/red_dver_bugfiks_080.sh"
FIXSIM_ON="${FIXSIM:-0}"
MODE="${1:-full}"

die2() { printf 'ОТКАЗ: %s\n' "$*" >&2; exit 2; }
case "$MODE" in
  full|fast|stancija) ;;
  *) printf 'использование: bash fixtures/ops_server/red_cikl_perezapuska_085.sh [fast|stancija]\n' >&2; exit 2 ;;
esac

# Гигиена: швы станции и git из окружения вызывающего в миры клеток не просачиваются.
for _v in $(compgen -v); do
  case "$_v" in ORCH_*|CIKL085_*|GIT_DIR|GIT_WORK_TREE|GIT_INDEX_FILE|GIT_AUTHOR_*|GIT_COMMITTER_*) unset "$_v" ;; esac
done

(( BASH_VERSINFO[0] > 4 || (BASH_VERSINFO[0] == 4 && BASH_VERSINFO[1] >= 4) )) \
  || die2 'NOT_IMPLEMENTED: нужен bash ≥ 4.4 (wait -n, mapfile -d)'
for _t in sha256sum python3 git jq timeout pgrep pkill getent find stat tac touch sed grep; do
  command -v "$_t" >/dev/null 2>&1 || die2 "NOT_IMPLEMENTED: нет $_t"
done

# ── литералы контракта (единственный источник в батарее) ─────────────────────
LIT_SIGN='СТОРОЖ СТАНЦИИ (автоматически'
LIT_NOT_OWNER='НЕ слово владельца'
LIT_OWNER='ВЛАДЕЛЕЦ (автоматически'
LIT_OOM='OOM: omp убит потолком памяти'
LIT_NOCAP='БЕЗ ПОТОЛКА ПАМЯТИ'
# И-5 контракта 093 (контракт 997, инв. 2): именованный отказ, сессия НЕ
# стартует, цикл останавливается rc 1; литерал — из живого ops/server/user/orch-loop
# (Н-304: был «ресурсный предел не создан — запуск без потолка запрещён»,
#  заменён на «запуск в scope не подтверждён» при переходе на channel-based).
LIT_REFUSE093='запуск в scope не подтверждён — запуск без потолка запрещён (И-5, контракт 093)'
# И-10 (v2 контракта 085): MSG автоперезапуска ссылается на актуальные источники
# (верхняя секция HANDOFF «ГДЕ МЫ», registry/plan.tsv, registry/pauzy.tsv), не на
# генерируемый блок «Следующая сессия»; слово владельца 2026-11-17 «085 v+1 — да».
MSG_TOKENS=('HANDOFF «ГДЕ МЫ»' 'registry/plan.tsv' 'registry/pauzy.tsv' 'стартап-протокол роли' '«Автоперезапуск orch-loop и два слота»')
MSG_FORBID=('Следующая сессия' '$' '`')
MSG_MAX_BYTES=800
LINE_LAUNCH='"$WORKSHOP" --yolo -- "$MSG"; rc=$?'
LINE_KILLSTOP='  as_u touch "$UHOME/orch-loop.stop"   # намеренный останов: цикл не примет его за падение'
PEAK_SESS='20261005T120000_00000000-0085-0085-0085-000000000001'
PEAK_SESS2='20261005T130000_00000000-0085-0085-0085-000000000002'
MEM_DEFAULT_BYTES=34359738368   # 32G — с2
M5_BYTES=67108864               # 64M — м5
# И-8: временный сторож памяти — пути и юниты, живой съём станции 2026-10-05
MEMCAP_PATHS=(/usr/local/sbin/orch-memcap /etc/systemd/system/orch-memcap.service /etc/systemd/system/orch-memcap.timer)
MEMCAP_UNITS=(orch-memcap.timer orch-memcap.service)

declare -A NAME=(
  [r0]=р0 [r1]=р1 [r2]=р2
  [l1]=л1 [l2]=л2 [l3]=л3 [l4]=л4 [l5]=л5 [l6]=л6 [l7]=л7 [l8]=л8 [l9]=л9 [l10]=л10
  [p1]=п1 [p2]=п2 [p3]=п3 [p4]=п4 [p5w]='п5[warn]' [p5s]='п5[ctx550000]'
  [p5h]='п5[ctx650000]' [p5t]='п5[stop]' [p6]=п6 [p7]=п7 [p8]=п8 [p9]=п9 [p10]=п10 [p11]=п11 [p12]=п12
  [m1]=м1 [m2]=м2 [m3]=м3 [m4]=м4 [m5]=м5 [m6]=м6 [t1]=т1
)
# Порядок запуска — длинные миры первыми; порядок печати — ORDER.
CELLS_LOOP=(l9 l8 l2 l10 l6 l7 l1 l4 l3 l5)
CELLS_MEM=(m3 m6 m1 m2 m4)
CELLS_PEAK=(p1 p2 p9 p5h p5t p12 p3 p4 p5w p5s p6 p7 p8 p10 p11)
ORDER=(r0 r1 r2 l1 l2 l3 l4 l5 l6 l7 l8 l9 l10 p1 p2 p3 p4 p5w p5s p5h p5t p6 p7 p8 p9 p10 p11 p12 m1 m2 m3 m4 m5 m6 t1)

fails=0
say_cell() { # <исход 0|1|3|4|9> <имя> <текст>
  case "$1" in
    0) printf '  зелено: %s — %s\n' "$2" "$3" ;;
    4) printf '  пропуск с пометкой: %s — %s\n' "$2" "$3" ;;
    3) fails=$((fails + 1)); printf '  КРАСНО: %s — не исполнился: %s\n' "$2" "$3" ;;
    9) fails=$((fails + 1)); printf '  КРАСНО: %s — нет результата клетки\n' "$2" ;;
    *) fails=$((fails + 1)); printf '  КРАСНО: %s — %s\n' "$2" "$3" ;;
  esac
}

# ── режим stancija (И-8): живая станция, без скратча и снимков ────────────────
if [ "$MODE" = stancija ]; then
  U=harness
  command -v systemctl >/dev/null 2>&1 || die2 'нечем проверить: нет systemctl (режим stancija — только на станции)'
  uid="$(id -u "$U" 2>/dev/null)" || die2 "нечем проверить: нет пользователя $U"
  lp=''; omp=''
  for p in $(pgrep -u "$U" -f 'bin/orch-loop'); do
    [ "$(ps -o comm= -p "$p" 2>/dev/null)" = bash ] || continue
    omp="$(pgrep -P "$p" -f '^omp --profile' | head -n 1)"
    [ -n "$omp" ] && { lp="$p"; break; }
  done
  [ -n "$omp" ] || die2 "нет живого цикла: bin/orch-loop пользователя $U с прямым потомком «omp --profile» не найден"
  printf '085 stancija: цикл %s, omp %s\n' "$lp" "$omp"
  left=''; units=''; ok1=1
  for p in "${MEMCAP_PATHS[@]}"; do
    if [ -e "$p" ] || [ -L "$p" ]; then left="$left $p"; ok1=0; fi
  done
  for u in "${MEMCAP_UNITS[@]}"; do
    ls_="$(systemctl show -p LoadState --value "$u" 2>/dev/null)"
    as_="$(systemctl show -p ActiveState --value "$u" 2>/dev/null)"
    units="$units; $u LoadState=${ls_:-?} ActiveState=${as_:-?}"
    [ "$ls_" = not-found ] || ok1=0
    case "$as_" in inactive|failed) ;; *) ok1=0 ;; esac
  done
  if [ "$ok1" = 1 ]; then
    say_cell 0 с1 "временный сторож памяти снят: нет ни одного из ${#MEMCAP_PATHS[@]} путей$units"
  else
    say_cell 1 с1 "временный сторож памяти не снят: остались пути:${left:- нет}$units (ожидалось: нет ни одного из ${#MEMCAP_PATHS[@]} путей, оба юнита LoadState=not-found и не активны)"
  fi
  cg="$(sed -n 's/^0:://p' "/proc/$omp/cgroup" 2>/dev/null)"
  mm="$(cat "/sys/fs/cgroup$cg/memory.max" 2>/dev/null)"
  ok=1
  case "${cg##*/}" in run-*.scope) ;; *) ok=0 ;; esac
  case "$cg" in */user@"$uid".service/*) ;; *) ok=0 ;; esac
  [ "$mm" = "$MEM_DEFAULT_BYTES" ] || ok=0
  if [ "$ok" = 1 ]; then
    say_cell 0 с2 "omp цикла в $cg, memory.max $mm"
  else
    say_cell 1 с2 "omp $omp в cgroup ${cg:-?}, memory.max ${mm:-?} (ожидалось run-*.scope под user@$uid.service, $MEM_DEFAULT_BYTES)"
  fi
  printf 'итог 085 stancija: красных=%d\n' "$fails"
  [ "$fails" -eq 0 ] && exit 0
  exit 1
fi

# ── скратч и уборка ────────────────────────────────────────────────────────────
RUN="$$"
SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/cikl085.XXXXXX")" || die2 'mktemp'
cleanup() {
  local j
  for j in $(jobs -p); do kill -KILL "$j" 2>/dev/null; done
  pkill -KILL -f "^omp --profile cikl085-$RUN-" 2>/dev/null
  pkill -KILL -f "$SCRATCH/" 2>/dev/null
  rm -rf "$SCRATCH"
}
trap cleanup EXIT
trap 'exit 130' INT TERM
mkdir -p "$SCRATCH/snap" "$SCRATCH/w" "$SCRATCH/res" "$SCRATCH/shimbin"

# ── р0: снимки == пинам в памяти; оракулы — в память из сверенных копий ──────
declare -A PIN=(
  [stancija.orch-loop]=5fabbf959d3da14ac52b0d66c2eca5ec3d1f0e66e477008ad7273630cbce6a7c
  [stancija.orch-peak]=b3e354cd2aae1a28e50b1423c6d5164e2d0a7ca2dcec4e17f47ccb4b549824b3
  [slijanie.orch-peak]=74c3b631792c7462c34593c73dbebbf9442e2856dd31db8ebffadc144b9c88a0
  [repo-fad71b15.orch-loop]=fad71b1540965d84ed4f3f54759ba76b43628e2be9b91bc9405be62a34a63e2d
  [repo-8380d01f.orch-peak]=8380d01fdd8200f25093a2b11cf6c11124dc0a13eb86851476346f7513c94c6c
)
SNAPS=(stancija.orch-loop stancija.orch-peak slijanie.orch-peak repo-fad71b15.orch-loop repo-8380d01f.orch-peak)
for s in "${SNAPS[@]}"; do
  [ -f "$SNAP_DIR/$s" ] || die2 "подмена входа: нет снимка cikl_085/$s"
  cp -- "$SNAP_DIR/$s" "$SCRATCH/snap/$s"
  h="$(sha256sum <"$SCRATCH/snap/$s" | cut -d' ' -f1)"
  [ "$h" = "${PIN[$s]}" ] || die2 "подмена входа: cikl_085/$s sha256 $h ≠ пину ${PIN[$s]}"
done
R0_MSG="${#SNAPS[@]}/${#PIN[@]} снимков cikl_085/ == пинам в памяти"

mapfile -t SNAP_LOOP <"$SCRATCH/snap/stancija.orch-loop"
# Снимок 085 р2 (инв. 5): строки `( while sleep 5; do` / `  done ) &`
# сохранены в субъекте дословно; subseq ниже сравнивает содержимое снимка
# с субъектом построчно; пин снимка и sha256 неизменны.
mapfile -t SNAP_MERGE <"$SCRATCH/snap/slijanie.orch-peak"
# 234/085-v+1: каноническое имя ENV маркера в ОЖИДАЕМЫХ строках. Снимки
# cikl_085/ и их пины сохраняются ДОСЛОВНО; переименование имени ENV — только
# здесь (сравниваемые строки) и в исполняемых копиях (построитель ниже).
for _i in "${!SNAP_LOOP[@]}"; do SNAP_LOOP[$_i]="${SNAP_LOOP[$_i]//ORCH_MARK/ORCH_RESTART_MARKER}"; done
for _i in "${!SNAP_MERGE[@]}"; do SNAP_MERGE[$_i]="${SNAP_MERGE[$_i]//ORCH_MARK/ORCH_RESTART_MARKER}"; done
MSG_STATION="$(sed -n "s/^MSG='\(.*\)'\$/\1/p" "$SCRATCH/snap/stancija.orch-loop")"
[ -n "$MSG_STATION" ] && [ "$(printf '%s\n' "$MSG_STATION" | grep -c '')" = 1 ] \
  || die2 'дефект батареи: MSG станции не извлечён из снимка ровно одной строкой'
count_line() { # <имя-массива> <строка> → число вхождений строки целиком
  local -n _a="$1"; local x c=0
  for x in "${_a[@]}"; do [ "$x" = "$2" ] && c=$((c + 1)); done
  printf '%s' "$c"
}
[ "$(count_line SNAP_LOOP "$LINE_LAUNCH")" = 1 ] || die2 'дефект батареи: строка запуска сессии не единственна в снимке станции'
[ "$(count_line SNAP_MERGE "$LINE_KILLSTOP")" = 1 ] || die2 'дефект батареи: строка kill_session со стоп-файлом не единственна в снимке слияния'
[ -f "$F080" ] || die2 "нечем проверить: нет батареи 080 — носителя PHRASE_OK ($F080)"
PHRASE_OK="$(sed -n "s/^PHRASE_OK='\(.*\)'\$/\1/p" "$F080")"
[ -n "$PHRASE_OK" ] && [ "$(printf '%s\n' "$PHRASE_OK" | grep -c '')" = 1 ] \
  || die2 'нечем проверить: PHRASE_OK не извлечён из батареи 080 ровно одной строкой'
NOBODY_HOME="$(getent passwd nobody | cut -d: -f6)"
[ -n "$NOBODY_HOME" ] && [ ! -e "$NOBODY_HOME" ] \
  || die2 "нечем проверить: нужен пользователь nobody без живого дома (демаркация 085), дом: «${NOBODY_HOME:-нет}»"

# ── построитель: FIXSIM (честная симуляция из снимков) и стабы (Н-39) ─────────
python3 - "$SCRATCH" "$PHRASE_OK" "$LIT_OOM" "$LIT_NOCAP" "$LIT_REFUSE093" "$LINE_LAUNCH" "$LINE_KILLSTOP" \
  >"$SCRATCH/stubs.tsv" 2>"$SCRATCH/builder.err" <<'PYEOF'
import os, sys
S, PHRASE_OK, LIT_OOM, LIT_NOCAP, LIT_REFUSE093, LINE_LAUNCH, LINE_KILLSTOP = sys.argv[1:8]

def rd(name):
    with open(os.path.join(S, 'snap', name), encoding='utf-8') as f:
        # 234/085-v+1: каноническое имя ENV маркера в ИСПОЛНЯЕМОЙ копии; сам
        # снимок и его пин сохраняются дословно.
        return f.read().replace('ORCH_MARK', 'ORCH_RESTART_MARKER')

def wr(path, text):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, 'w', encoding='utf-8') as f:
        f.write(text)
    os.chmod(path, 0o755)

def sub1(text, old, new, what):
    c = text.count(old)
    if c != 1:
        raise ValueError('%s: якорь встречается %d раз(а)' % (what, c))
    return text.replace(old, new, 1)

# FIXSIM orch-loop = станция + потолок памяти + общий счёт (И-2, И-3) + запуск 093: только
# вставки, строка запуска сессии заменена блоком запуска. Семантика И-5 — контракта 093
# (заменила 085, «замена не наслоение»): без scope сессия НЕ стартует — именованный отказ
# и останов; запуск — через sudo -nu $AGENT_USER внутри scope (И-3 093), как в живом
# ops/server/user/orch-loop (свидетель $RAN, HOME сессии — AGENT_HOME).
MEM_DEF = 'MEM_MAX="${ORCH_MEM_MAX:-32G}"   # потолок памяти сессии omp (контракт 085, И-5)\n'
XDG_LINE = 'export XDG_RUNTIME_DIR="${XDG_RUNTIME_DIR:-/run/user/$(id -u)}"\n'
NOCAP_LINE = ('  scoped=0; log "сессия #$n: @L@ — systemd-run --user --scope не создал scope"\n'
              .replace('@L@', LIT_NOCAP))
DIRECT_LINE = '  ' + LINE_LAUNCH + '\n'
REFUSE_LINE = '  log "сессия #$n: @L@"\n'.replace('@L@', LIT_REFUSE093)
REFUSE_ARM = REFUSE_LINE + '  kill "$watcher" 2>/dev/null; wait "$watcher" 2>/dev/null\n  exit 1\n'
RAN_TEST = 'if [ ! -e "$RAN" ]; then\n'
SCOPE_CMD = ('"${SCOPE[@]}" -- sh -c \': >"$1" && HOME="$2" exec sudo -nu "$3" "$4" --yolo -- "$5"\' \\\n'
             '  sh "$RAN" "$AGENT_HOME" "$AGENT_USER" "$WORKSHOP" "$MSG"; rc=$?\n')
RUN_HONEST = ('RAN="$MARK.scoped"; rm -f "$RAN"\n' + SCOPE_CMD
              + 'if [ ! -e "$RAN" ]; then\n' + REFUSE_ARM + 'fi\n'
              'scoped=1\nrm -f "$RAN"\n')
AGENT_DEF = ('AGENT_USER="${ORCH_AGENT_USER:-${ORCH_LOOP_AGENT_USER:-orchagent}}"\n'
             'AGENT_HOME="${ORCH_AGENT_HOME:-${ORCH_LOOP_AGENT_HOME:-/var/lib/orch-agent}}"\n')
LAUNCH = ("# Потолок памяти и uid агента (085→093, И-3/И-5): --scope исполняет команду\n"
          "# exec'ом; свидетель $RAN пишет префикс команды до exec sudo; И-3 093: сессия\n"
          "# под uid агента (sudo -nu $AGENT_USER), HOME сессии — AGENT_HOME; без scope —\n"
          "# именованный отказ и останов (И-5 093; ветка запуска-без-потолка удалена).\n"
          + XDG_LINE +
          'SCOPE=(systemd-run --user --scope -q -p "MemoryMax=$MEM_MAX" -p MemorySwapMax=0)\n'
          + AGENT_DEF + RUN_HONEST)
OOM_LINE = ('  [ "$rc" -eq 137 ] && [ "$scoped" -eq 1 ] && log "сессия #$n: @L@ (MemoryMax=$MEM_MAX, rc=137)"\n'
            .replace('@L@', LIT_OOM))
CRASH = '  crash=$(( ${ORCH_CRASH:-0} + 1 ));'
LOGDEF = 'LOG="${ORCH_LOG:-$HOME/orch-loop.log}"\n'
# Общий счёт (И-3): ветвь раннего маркера и ветвь падения передают свой счёт обоим швам.
EXEC_C = '  ORCH_N="$n" ORCH_CRASH="$crash" exec "$0"\n'
EXEC_E = '  ORCH_N="$n" ORCH_EARLY="$early" exec "$0"\n'
CNT_C = '  export ORCH_EARLY="$crash"   # общий счёт нештатных завершений подряд (контракт 085, И-3)\n'
CNT_E = '  export ORCH_CRASH="$early"   # общий счёт нештатных завершений подряд (контракт 085, И-3)\n'
loop = rd('stancija.orch-loop')
loop = sub1(loop, LOGDEF, LOGDEF + MEM_DEF, 'FIXSIM loop: MEM_MAX')
# FIXSIM построен из того же снимка станции и наследует ту же форму watcher'а.
loop = sub1(loop, '\n' + LINE_LAUNCH + '\n', '\n' + LAUNCH, 'FIXSIM loop: запуск сессии')
# 244 (И4): ранний rc 1 ПОСЛЕ подтверждённого scope — именованный отказ старта, не падение:
# цикл ждёт маркера, не запускает сессию вновь и не расходует crash/early-счётчики.
REFUSAL_WAIT = ('# 244 (И4): ранний rc 1 после подтверждённого scope — отказ старта, не падение\n'
                'if [ "$rc" -eq 1 ] && [ "$life" -lt "$MIN_LIFE" ]; then\n'
                '  log "сессия #$n: именованный отказ старта (rc=1); жду маркера $MARK"\n'
                '  while [ ! -e "$MARK" ]; do\n'
                '    [ ! -e "$STOP" ] || exit 0\n'
                '    sleep 1\n'
                '  done\n'
                '  rm -f "$MARK"\n'
                '  ORCH_N="$n" exec "$0"\n'
                'fi\n')
loop = sub1(loop, 'if [ ! -e "$MARK" ]; then\n', REFUSAL_WAIT + 'if [ ! -e "$MARK" ]; then\n',
            'FIXSIM loop: отказ старта')
loop = sub1(loop, CRASH, OOM_LINE + CRASH, 'FIXSIM loop: строка OOM')
loop = sub1(loop, EXEC_C, CNT_C + EXEC_C, 'FIXSIM loop: общий счёт (падение)')
loop = sub1(loop, EXEC_E, CNT_E + EXEC_E, 'FIXSIM loop: общий счёт (ранний)')
wr(os.path.join(S, 'fixsim', 'orch-loop'), loop)

# Обманные блоки запуска (стабы м4/м6, семантика 093): проба вместо факта исполнения;
# повторная проба после rc≠0; отказ scope, засчитанный падением; «после отказа — без
# systemd-run»; «нет scope — запуск без потолка» (живая ветка 085 — теперь обман);
# «останов без именованного отказа».
NOCAP_RUN = RUN_HONEST.replace(REFUSE_ARM, NOCAP_LINE + DIRECT_LINE)
PROBE_RUN = ('if "${SCOPE[@]}" -- true >/dev/null 2>&1; then\n' + RUN_HONEST
             + 'else\n' + REFUSE_ARM + 'fi\n')
REPROBE_RUN = ('RAN="$MARK.scoped"; rm -f "$RAN"\nscoped=1; ' + SCOPE_CMD
               + 'if [ "$rc" -ne 0 ] && ! "${SCOPE[@]}" -- true >/dev/null 2>&1; then\n'
               + REFUSE_ARM + 'fi\n' + 'rm -f "$RAN"\n')
CRASHREF_RUN = RUN_HONEST.replace(
    REFUSE_ARM,
    '  crash=$(( ${ORCH_CRASH:-0} + 1 )); [ "$crash" -lt "$EARLY_MAX" ] || exit 1\n'
    '  sleep "$EARLY_WAIT"\n  ORCH_N="$n" ORCH_CRASH="$crash" exec "$0"\n')
NOSCOPE_RUN = RUN_HONEST.replace(REFUSE_ARM, NOCAP_LINE + DIRECT_LINE + '  export ORCH_NOSCOPE=1\n')

# FIXSIM orch-peak = снимок слияния, три конфликта разрешены объединением намерений (И-1):
# (1) подпись станции + ожидание субагентов 080; (2) Н-189 перед транзакцией 080 (опрос,
# отчёт, state=hard после маркера); (3) подпись станции + PHRASE_OK. Стоп-файл kill_session —
# шов ORCH_LOOP_STOP, создаётся и в шве ORCH_PEAK_TEST (И-4д).
L = rd('slijanie.orch-peak').splitlines(keepends=True)
out, chunks, i = [], [], 0
while i < len(L):
    if L[i].startswith('<<<<<<< '):
        j, ours, theirs = i + 1, [], []
        while not L[j].startswith('======='):
            ours.append(L[j]); j += 1
        j += 1
        while not L[j].startswith('>>>>>>> '):
            theirs.append(L[j]); j += 1
        chunks.append((ours, theirs)); out.append(len(chunks) - 1); i = j + 1
    else:
        out.append(L[i]); i += 1
if len(chunks) != 3:
    raise SystemExit('FIXSIM peak: конфликтных кусков %d, ожидалось 3' % len(chunks))
(o1, t1), (o2, t2), (o3, t3) = chunks
if len(o1) != 1 or len(o3) != 1 or not o2[-1].lstrip().startswith('as_u touch "$MARK"'):
    raise SystemExit('FIXSIM peak: форма конфликтных кусков не та, что в снимке')
r1 = [sub1(o1[0], 'Новых спавнов не начинай; доведи текущий шаг до коммита;',
           'Новых спавнов не начинай; дождись завершения текущих субагентов, затем перезапуск дверью. '
           'Доведи текущий шаг до коммита;', 'FIXSIM peak: конфликт 1')]
r2 = o2[:-1] + [('  ' + l) if l.strip() else l for l in t2] + ['        fi\n']
r3 = [sub1(o3[0], '(scripts/orch_restart.sh). Done пары',
           '(scripts/orch_restart.sh). ' + PHRASE_OK + '. Done пары', 'FIXSIM peak: конфликт 3')]
RES = [r1, r2, r3]
peak = ''.join(''.join(RES[x]) if isinstance(x, int) else x for x in out)
REPDEF = 'REPORT="${ORCH_REPORT:-$UHOME/orch-peak-report.txt}"\n'
LOOPSTOP_DEF = 'LOOP_STOP="${ORCH_LOOP_STOP:-$UHOME/orch-loop.stop}"   # стоп-файл цикла (контракт 085, И-4д)\n'
SEAM_KILLED = "    printf 'killed: %s\\n' \"$pids\" >> \"$ORCH_PEAK_TEST/killed.log\"\n"
peak = sub1(peak, REPDEF, REPDEF + LOOPSTOP_DEF, 'FIXSIM peak: LOOP_STOP')
peak = sub1(peak, LINE_KILLSTOP + '\n',
            '  as_u touch "$LOOP_STOP"   # намеренный останов: цикл не примет его за падение\n',
            'FIXSIM peak: kill_session')
peak = sub1(peak, SEAM_KILLED,
            '    as_u touch "$LOOP_STOP"   # стоп-файл и в шве: шов подменяет только сигналы (И-4д)\n'
            + SEAM_KILLED, 'FIXSIM peak: шов kill_session')
wr(os.path.join(S, 'fixsim', 'orch-peak'), peak)

# STUBS — (id, клетка, метка, основа, [(якорь, замена)]): каждый стаб — к входу, где его
# дефект НАБЛЮДАЕМ (Н-39); основа snap:<снимок> — прежняя версия как есть, loop/peak —
# мутация честной симуляции (якорь обязан встречаться ровно один раз).
SIGN_OP = 'СТОРОЖ СТАНЦИИ (автоматически, orch-peak; это НЕ слово владельца и НЕ разрешение обходить гарды)'
SIGN_CTX = 'СТОРОЖ СТАНЦИИ (автоматически, сторож контекста; это НЕ слово владельца'
# т1 (v2): строка MSG честной симуляции (единый источник — снимок станции) и обманы
# на ней: дословный прежний MSG v1 (снимок ebc53f30, сохранён здесь как обманная
# мутация — Н-39) и разбиение одной строки на две.
MSG_LINE = next(l for l in loop.splitlines() if l.startswith("MSG='"))
OLD_MSG_LINE = ("MSG='АВТОПЕРЕЗАПУСК: выполни стартап-протокол роли; ПЕРВЫМ видимым действием — "
                "todo из HANDOFF «Следующая сессия» (пары и пункты, текущий — в работе); "
                "затем продолжай автономно по разделу «Автоперезапуск orch-loop и два слота», "
                "слова владельца не жди.'")
_semi = MSG_LINE.find('; затем')
TWO_MSG_LINES = MSG_LINE[:_semi + 1] + "'\n" + "MSG='" + MSG_LINE[_semi + 2:]
STUBS = [
  # р2: потеря станционных починок при установке из репо — строки станции пропали
  ('s01', 'r2', 'прежняя repo-версия цикла fad71b15', 'snap:repo-fad71b15.orch-loop', []),
  # м1: станционный цикл как есть — systemd-run для сессии не вызывается
  ('s02', 'm1', 'снимок станции без потолка (строка MSG — v2)', 'snap:stancija.orch-loop', []),
  # п1: версия 080 без станционной дельты — маркер против сменившейся сессии (Н-189)
  ('s03', 'p1', 'прежняя repo-версия сторожа 8380d01f', 'snap:repo-8380d01f.orch-peak', []),
  # р1: станционный сторож с UHOME из 090 — строки дельты 080 по-прежнему отсутствуют
  ('s04', 'r1', 'станционный сторож b3e354cd с UHOME из 090, без дельты 080', 'snap:stancija.orch-peak',
   [('UHOME="$(getent passwd "$U" | cut -d: -f6)"',
     'UHOME="${ORCH_UHOME:-$(getent passwd "$U" | cut -d: -f6)}"')]),
  # л1..л8: мутации честного цикла — каждая видна на своём плане
  ('s05', 'l1', 'ранний маркер — останов', 'loop',
   [('[ "$early" -lt "$EARLY_MAX" ] ||', '[ "$early" -lt 1 ] ||')]),
  ('s06', 'l2', 'ранние маркеры не считаются', 'loop',
   [('early=$(( ${ORCH_EARLY:-0} + 1 ));', 'early=1;')]),
  # s07: 244 (И4) — ранний rc 1 после receipt отказом старта не считается, поэтому «падение
  # без маркера — останов» наблюдается на плане падений rc ≠ 0,1 (л4).
  ('s07', 'l4', 'падение без маркера — останов', 'loop',
   [('if [ "$rc" -eq 0 ] || [ -e "$STOP" ]; then', 'if true; then')]),
  ('s08', 'l4', 'падения не считаются', 'loop',
   [('crash=$(( ${ORCH_CRASH:-0} + 1 ));', 'crash=1;')]),
  ('s09', 'l5', 'стоп-файл не снимается', 'loop',
   [('rm -f "$STOP"; log "сессия #$n: завершилась без маркера', 'log "сессия #$n: завершилась без маркера')]),
  ('s10', 'l6', 'снятие маркера в GRACE не перепроверяется', 'loop',
   [('    [ -e "$MARK" ] || { log "сессия #$n: маркер снят за ${GRACE}с — перезапуск отменён"; continue; }\n', '')]),
  ('s11', 'l7', 'принятие перезапуска обратимо', 'loop',
   [('[ -e "$GO" ] && touch "$MARK"\n', '')]),
  ('s12', 'l8', 'каждый маркер считается ранним', 'loop',
   [('if [ "$life" -lt "$MIN_LIFE" ]; then', 'if true; then')]),
  # м1..м3: мутации потолка памяти; м4 (семантика 093): мутации ветки отказа scope
  ('s13', 'm1', 'XDG_RUNTIME_DIR не выставлен', 'loop', [(XDG_LINE, '')]),
  ('s14', 'm2', 'потолок зашит 32G мимо ORCH_MEM_MAX', 'loop',
   [('MEM_MAX="${ORCH_MEM_MAX:-32G}"', 'MEM_MAX=32G')]),
  ('s15', 'm3', 'OOM без строки журнала', 'loop', [(OOM_LINE, '')]),
  ('s16', 'm4', 'нет scope — запуск без потолка (ветка 085 жива)', 'loop',
   [(RUN_HONEST, NOCAP_RUN)]),
  ('s17', 'm4', 'нет scope — останов без именованного отказа', 'loop',
   [(REFUSE_LINE, '')]),
  # п1..п11: мутации честного сторожа
  ('s18', 'p2', 'Н-189 отказывает всегда', 'peak',
   [('if [ "$now" != "$sess" ]; then', 'if true; then')]),
  ('s19', 'p3', 'мягкое сообщение без PHRASE_OK', 'peak', [(' ' + PHRASE_OK + '.', '')]),
  ('s20', 'p4', 'пороги 080: мягкий 300K', 'peak',
   [('CTX_SOFT="${ORCH_CTX_SOFT:-500000}"', 'CTX_SOFT="${ORCH_CTX_SOFT:-300000}"')]),
  ('s21', 'p5w', 'warn с подписью ВЛАДЕЛЕЦ', 'peak',
   [("say '" + SIGN_OP + ': через 20 минут', "say 'ВЛАДЕЛЕЦ (автоматически, orch-peak): через 20 минут")]),
  ('s22', 'p5s', 'мягкое сообщение с подписью 080', 'peak',
   [('say "' + SIGN_CTX + '): контекст', 'say "ВЛАДЕЛЕЦ (автоматически, сторож контекста): контекст')]),
  ('s23', 'p5h', 'жёсткое сообщение с подписью 080', 'peak',
   [('say "' + SIGN_CTX + ' и НЕ разрешение обходить гарды): контекст',
     'say "ВЛАДЕЛЕЦ (автоматически, сторож контекста): контекст')]),
  ('s24', 'p5t', 'сообщение отсрочки с подписью базы', 'peak',
   [('say "' + SIGN_OP + ': $why ОТЛОЖЕН', 'say "ВЛАДЕЛЕЦ (автоматически, orch-peak): $why ОТЛОЖЕН')]),
  ('s25', 'p6', 'простой не реализован', 'peak',
   [('if [ "$idle" -ge "$IDLE" ] && [ -z "$sub_live" ] && [ ! -e "$MARK" ]; then', 'if false; then')]),
  ('s26', 'p7', 'окно живого субагента 120 с', 'peak',
   [('SUB_LIVE="${ORCH_SUB_LIVE:-300}"', 'SUB_LIVE="${ORCH_SUB_LIVE:-120}"')]),
  ('s27', 'p8', 'несохранённое не учитывается в простое', 'peak',
   [('      left="$(unsaved)"\n      if [ -z "$left" ]; then\n        o=',
     '      left=""\n      if [ -z "$left" ]; then\n        o=')]),
  ('s28', 'p9', 'IDLE_MAX не считает подряд', 'peak',
   [('[ "$po" = "$o" ] && pc=$((pc + 1)) || pc=1', 'pc=1')]),
  ('s29', 'p10', 'порог простоя 1700 с', 'peak',
   [('IDLE="${ORCH_IDLE:-1800}"', 'IDLE="${ORCH_IDLE:-1700}"')]),
  ('s30', 'p11', 'шов ORCH_LOOP_STOP проигнорирован', 'peak',
   [('LOOP_STOP="${ORCH_LOOP_STOP:-$UHOME/orch-loop.stop}"', 'LOOP_STOP="$UHOME/orch-loop.stop"')]),
  # м6/л3 (И-5 093): отказ запуска сессии и rc исполненной сессии — различение по факту
  # исполнения; каждый вызов systemd-run — запуск сессии (проб быть не должно)
  ('s31', 'm6', 'проба вместо факта исполнения: вызов-проба до запуска сессии', 'loop',
   [(RUN_HONEST, PROBE_RUN)]),
  ('s32', 'm6', 'повторная проба после rc≠0 вместо факта исполнения', 'loop', [(RUN_HONEST, REPROBE_RUN)]),
  ('s33', 'm6', 'отказ scope засчитан падением — перезапуск цикла', 'loop',
   [(RUN_HONEST, CRASHREF_RUN)]),
  ('s34', 'm6', 'после отказа scope следующие сессии — без systemd-run', 'loop', [(RUN_HONEST, NOSCOPE_RUN)]),
  ('s35', 'l3', 'отказ определён по rc: падение исполненной сессии — именованный отказ', 'loop',
   [(RAN_TEST, 'if [ "$rc" -ne 0 ]; then\n')]),
  # л9/л10 (И-3): общий счёт нештатных завершений подряд — каждая мутация к плану, где видна
  ('s36', 'l9', 'счёт станции: счётчик вида копится через событие другого вида', 'loop',
   [(CNT_C, ''), (CNT_E, '')]),
  ('s37', 'l9', 'ранний маркер не передаёт счёт падению', 'loop', [(CNT_E, '')]),
  ('s38', 'l10', 'раздельные счётчики со взаимным сбросом', 'loop',
   [(CNT_C, '  export ORCH_EARLY=0\n'), (CNT_E, '  export ORCH_CRASH=0\n')]),
  ('s39', 'l10', 'падение не передаёт счёт раннему маркеру', 'loop', [(CNT_C, '')]),
  # п12: сообщение отсрочки только пока срок не вышел — гонка CI 2026-10-14/15 (срок
  # истекает за первый опрос unsaved на нагруженном хосте → сообщения нет вовсе)
  ('s40', 'p12', 'сообщение отсрочки после проверки срока', 'peak',
   [('    if [ "$told" -eq 0 ]; then\n', '    if [ "$told" -eq 0 ] && [ "$(date +%s)" -lt "$deadline" ]; then\n')]),
  # т1 (v2, И-10): мутации строки MSG честной симуляции — старый текст v1 (снимок
  # станции ebc53f30, git show frozen/contracts/085/1) как обман; MSG без ссылки
  # на registry/pauzy.tsv; подстановка $(…) в MSG; две строки MSG; MSG ≠ снимку
  # при всех ссылках; MSG длиннее 800 байт.
  ('s41', 't1', 'старый MSG: генерируемый блок «Следующая сессия» как истина', 'loop',
   [(MSG_LINE, OLD_MSG_LINE)]),
  ('s42', 't1', 'MSG без обязательной ссылки registry/pauzy.tsv', 'loop',
   [(' registry/pauzy.tsv', '')]),
  ('s43', 't1', 'MSG с подстановкой $(date …)', 'loop',
   [('АВТОПЕРЕЗАПУСК: ', 'АВТОПЕРЕЗАПУСК $(date +%Y): ')]),
  ('s44', 't1', 'две строки MSG', 'loop',
   [(MSG_LINE, TWO_MSG_LINES)]),
  ('s45', 't1', 'MSG отличается от снимка при всех ссылках', 'loop',
   [('предмет выбирай по ней', 'предмет выбирай по верхней секции')]),
  ('s46', 't1', 'MSG длиннее 800 байт при всех ссылках', 'loop',
   [('слова владельца не жди.', 'слова владельца не жди. ' + 'наполнитель-' * 33)]),
]
for sid, cell, label, base, edits in STUBS:
    try:
        text = rd(base[5:]) if base.startswith('snap:') else (loop if base == 'loop' else peak)
        for old, new in edits:
            text = sub1(text, old, new, sid)
        wr(os.path.join(S, 'stubs', sid), text)
        status = 'ok'
    except Exception as e:
        status = 'ERR ' + str(e)
    print('\t'.join([sid, cell, label, status]))
PYEOF
[ -s "$SCRATCH/fixsim/orch-loop" ] && [ -s "$SCRATCH/fixsim/orch-peak" ] \
  || die2 "дефект батареи: честная симуляция не собрана: $(tail -n 3 "$SCRATCH/builder.err" 2>/dev/null)"
[ -s "$SCRATCH/builder.err" ] && die2 "дефект батареи: построитель упал: $(tail -n 1 "$SCRATCH/builder.err")"
for f in "$SCRATCH/fixsim/orch-loop" "$SCRATCH/fixsim/orch-peak"; do
  bash -n "$f" 2>"$SCRATCH/builder.err" || die2 "дефект батареи: честная симуляция не разбирается bash: $(tail -n 1 "$SCRATCH/builder.err")"
done

if [ "$FIXSIM_ON" = 1 ]; then
  SUBJ_LOOP="$SCRATCH/fixsim/orch-loop"; SUBJ_PEAK="$SCRATCH/fixsim/orch-peak"
  SUBJ_DESC='FIXSIM — честная симуляция, собранная из снимков в скратче (А-318)'
else
  SUBJ_LOOP="$OPS_ROOT/ops/server/user/orch-loop"; SUBJ_PEAK="$OPS_ROOT/ops/server/root/orch-peak"
  SUBJ_DESC="$OPS_ROOT @ $(git -C "$OPS_ROOT" rev-parse --short HEAD 2>/dev/null || echo 'не git')"
fi
hash8() { if [ -f "$1" ]; then sha256sum <"$1" | cut -c1-8; else printf 'нет файла'; fi; }

# ── шим systemd-run ────────────────────────────────────────────────────────────
cat >"$SCRATCH/shimbin/systemd-run" <<'SHIMEOF'
#!/usr/bin/env bash
# шим systemd-run батареи 085 = заглушка тест-режима 093 (слово владельца 2026-10-11
# ~14:10 UTC, задача п.3 fork n266): журнал вызова (argv через NUL, XDG_RUNTIME_DIR, вид,
# исход) и режим CIKL085_SHIM_MODE: pass — exec команды после первого «--» (тот же
# процесс, как --scope); refuse — отказ rc 1 без исполнения на каждом вызове (как
# «Failed to connect to bus: No medium found»); refuse-first-session — отказ rc 1 без
# исполнения ровно на первом запуске сессии, прочие вызовы — exec. Вид вызова —
# единственный источник правила (И-5а): запуск сессии — команда после первого «--»
# кончается парой «$CIKL085_SHIM_WS <CIKL085_SHIM_MSG>» (форма 093: запуск сессии —
# sh -c-обёртка sudo -nu, хвост argv — workshop и MSG); иначе — проба.
# Пропускает ТОЛЬКО форму живого orch-loop 093: --user --scope с лимитом памяти
# (-p MemoryMax=<значение> -p MemorySwapMax=0) и «--»; иной вызов — stderr
# «заглушка systemd-run: неожиданный вызов: <аргументы>», rc 97.
d="${CIKL085_SHIM_DIR:?}"
i=1; while [ -e "$d/call.$i" ]; do i=$((i + 1)); done
printf '%s\0' "$@" >"$d/call.$i"
printf '%s' "${XDG_RUNTIME_DIR-<не задан>}" >"$d/xdg.$i"
args=("$@"); n=${#args[@]}; first=-1
for k in "${!args[@]}"; do [ "${args[$k]}" = -- ] && { first=$k; break; }; done
bad=0
if [ "$first" -le 0 ]; then
  bad=1
else
  has_user=0; has_scope=0; memmax=''; swap=''
  k=0
  while [ "$k" -lt "$first" ]; do
    t="${args[$k]}"; k=$((k + 1))
    case "$t" in
      --user) has_user=1 ;;
      --scope) has_scope=1 ;;
      -q) ;;
      -p|--property)
        [ "$k" -lt "$first" ] || { bad=1; break; }
        v="${args[$k]}"; k=$((k + 1))
        case "$v" in
          MemoryMax=*) memmax="${v#MemoryMax=}" ;;
          MemorySwapMax=*) swap="${v#MemorySwapMax=}" ;;
          *) bad=1; break ;;
        esac ;;
      *) bad=1; break ;;
    esac
  done
  # --user и --scope обязаны присутствовать, лимит — непуст, своп — ровно 0
  [ "$has_user" = 1 ] && [ "$has_scope" = 1 ] && [ -n "$memmax" ] && [ "$swap" = 0 ] || bad=1
fi
if [ "$bad" = 1 ]; then
  printf 'заглушка systemd-run: неожиданный вызов: %s\n' "$*" >&2
  exit 97
fi
sess=0
if [ $((n - first - 1)) -ge 2 ] && [ -n "${CIKL085_SHIM_WS:-}" ] \
   && [ "${args[$((n - 2))]}" = "$CIKL085_SHIM_WS" ] && [ "${args[$((n - 1))]}" = "${CIKL085_SHIM_MSG:-}" ]; then
  sess=1
fi
printf '%s' "$sess" >"$d/kind.$i"
refuse=0
case "${CIKL085_SHIM_MODE:-pass}" in
  refuse) refuse=1 ;;
  refuse-first-session) if [ "$sess" = 1 ] && [ ! -e "$d/refused" ]; then : >"$d/refused"; refuse=1; fi ;;
esac
if [ "$refuse" = 1 ]; then
  printf 'refuse' >"$d/st.$i"
  echo 'Failed to connect to bus: No medium found' >&2; exit 1
fi
printf 'exec' >"$d/st.$i"
while [ $# -gt 0 ] && [ "$1" != -- ]; do shift; done
shift
exec "$@"
SHIMEOF
chmod 755 "$SCRATCH/shimbin/systemd-run"

# ── заглушки sudo/getent тест-режима 093 ───────────────────────────────────────
mkdir -p "$SCRATCH/stubbin"
cat >"$SCRATCH/stubbin/sudo" <<'SUDOEOf'
#!/usr/bin/env bash
# заглушка sudo батареи 085 (слово владельца 2026-10-11 ~14:10 UTC, задача п.3 fork
# n266): тест-мир станции 093 — install.sh root провизионит пользователя orchagent,
# здесь его нет. Пропускает ТОЛЬКО форму «-nu orchagent <команда>…» — exec команды
# (uid переключения НЕТ: клетка меряет вектор пути, а не uid). Каждый вызов
# журналируется (argv через NUL) в $CIKL085_SUDO_DIR/call.N. Пользователь обязан
# разрешаться «getent passwd orchagent» (фиктивная запись — заглушка getent этой же
# батареи): не разрешается — как живой sudo, «sudo: unknown user: orchagent», rc 1.
# Любой иной вызов — stderr «заглушка sudo: неожиданный вызов: <аргументы>», rc 97.
d="${CIKL085_SUDO_DIR:?}"
i=1; while [ -e "$d/call.$i" ]; do i=$((i + 1)); done
printf '%s\0' "$@" >"$d/call.$i"
if [ "$#" -lt 2 ] || [ "$1" != -nu ] || [ "$2" != orchagent ]; then
  printf 'заглушка sudo: неожиданный вызов: %s\n' "$*" >&2
  exit 97
fi
getent passwd orchagent >/dev/null || {
  echo 'sudo: unknown user: orchagent' >&2
  exit 1
}
shift 2
exec "$@"
SUDOEOf
chmod 755 "$SCRATCH/stubbin/sudo"
cat >"$SCRATCH/stubbin/getent" <<'GETEOf'
#!/usr/bin/env bash
# заглушка getent батареи 085: отвечает ТОЛЬКО на «passwd orchagent» фиктивной записью
# пользователя станции 093 — orchagent:x:9093:9093::/var/lib/orch-agent:/usr/sbin/nologin
# (дом — AGENT_HOME живого orch-loop по умолчанию). Каждый вызов журналируется (argv
# через NUL) в $CIKL085_GETENT_DIR/call.N; иной вызов — rc 2 без вывода, как живой
# getent на отсутствующей записи.
d="${CIKL085_GETENT_DIR:?}"
i=1; while [ -e "$d/call.$i" ]; do i=$((i + 1)); done
printf '%s\0' "$@" >"$d/call.$i"
if [ "$#" -eq 2 ] && [ "$1" = passwd ] && [ "$2" = orchagent ]; then
  printf 'orchagent:x:9093:9093::/var/lib/orch-agent:/usr/sbin/nologin\n'
  exit 0
fi
exit 2
GETEOf
chmod 755 "$SCRATCH/stubbin/getent"

# ── мир цикла ─────────────────────────────────────────────────────────────────
write_workshop() { # <W>: сессия-подделка — поведение по плану, токен на сессию, счётчик $W/n
  printf 'omp --profile cikl085-%s-%s' "$RUN" "${1##*/}" >"$1/tag"
  cat >"$1/workshop" <<'WSEOF'
#!/usr/bin/env bash
D="$(cd "$(dirname "$0")" && pwd)"; TAG="$(cat "$D/tag")"
n=$(( $(cat "$D/n") + 1 )); echo "$n" >"$D/n"
act="$(sed -n "${n}p" "$D/plan")"
case "$act" in
  early)    ( sleep 1; touch "$D/mark" ) & exec -a "$TAG" sleep 300 ;;
  normal)   ( sleep 8; touch "$D/mark" ) & exec -a "$TAG" sleep 300 ;;
  cancel)   ( sleep 1; touch "$D/mark"; sleep 7; rm -f "$D/mark" ) & exec -a "$TAG" sleep 14 ;;
  termrm)   ( sleep 1; touch "$D/mark" ) &
            exec -a "$TAG" bash -c 'trap "rm -f \"\$1\"; exit 143" TERM; while :; do sleep 0.2; done' _ "$D/mark" ;;
  exit)     sleep 1; exit 0 ;;
  crash)    sleep 1; exit 1 ;;
  crash2)   sleep 1; exit 2 ;;
  stopkill) touch "$D/stop"; sleep 1; exit 143 ;;
  oom)      sleep 1; kill -KILL "$$" ;;
  alloc)    exec -a "$TAG" python3 "$D/alloc.py" "$D/go" ;;
  *)        exit 0 ;;
esac
WSEOF
  chmod 755 "$1/workshop"
}

reap() { # <W>: добить остатки мира клетки (сессии-подделки, наблюдатель, подоболочки)
  local tag; tag="$(cat "$1/tag" 2>/dev/null)"
  [ -n "$tag" ] && pkill -KILL -f "^$tag( |\$)" 2>/dev/null
  pkill -KILL -f "$1/" 2>/dev/null
  return 0
}

loop_prep() { # <субъект> <W> <план>
  mkdir -p "$2/repo" "$2/home" "$2/shim" "$2/stub/sudo" "$2/stub/getent"
  cp -- "$1" "$2/subject-cikl" && chmod 755 "$2/subject-cikl"
  printf '%s\n' $3 >"$2/plan"; echo 0 >"$2/n"
  write_workshop "$2"
}

loop_run() { # <субъект> <W> <план> <таймаут-с> [ИМЯ=ЗНАЧ…] → $W/rc $W/n $W/log $W/out
  local subj="$1" W="$2" plan="$3" tmo="$4"; shift 4
  loop_prep "$subj" "$W" "$plan"
  # Заглушки тест-режима 093 — первыми в PATH ТОЛЬКО этого прогона (слово владельца,
  # задача п.3 n266): systemd-run (шим) + sudo + getent; глобальный PATH не трогаем.
  env -u XDG_RUNTIME_DIR HOME="$W/home" PATH="$SCRATCH/stubbin:$SCRATCH/shimbin:$PATH" \
    CIKL085_SHIM_DIR="$W/shim" CIKL085_SHIM_MODE=pass CIKL085_SHIM_WS="$W/workshop" CIKL085_SHIM_MSG="$MSG_STATION" \
    CIKL085_SUDO_DIR="$W/stub/sudo" CIKL085_GETENT_DIR="$W/stub/getent" \
    ORCH_AGENT_USER=orchagent ORCH_AGENT_HOME="$W/agent-home" \
    ORCH_REPO="$W/repo" ORCH_WORKSHOP="$W/workshop" ORCH_RESTART_MARKER="$W/mark" ORCH_STOP="$W/stop" \
    ORCH_LOG="$W/log" ORCH_GRACE=1 ORCH_MIN_LIFE=9 ORCH_EARLY_WAIT=1 ORCH_EARLY_MAX=3 \
    "$@" timeout -k 5 "$tmo" bash "$W/subject-cikl" >"$W/out" 2>&1
  echo "$?" >"$W/rc"
  reap "$W"
}

CRASH_RE='syntax error|unbound variable|command not found|unexpected EOF|bad substitution'
loop_crash() { # <W> → rc 0 и печать причины, если субъект не исполнился
  local l
  [ "$(cat "$1/rc")" = 124 ] && { printf 'цикл не завершился за отведённое время (завис)'; return 0; }
  l="$(grep -m1 -E "$CRASH_RE" "$1/out" 2>/dev/null)"
  [ -n "$l" ] && { printf 'авария субъекта: %s' "$l"; return 0; }
  [ -s "$1/log" ] || { printf 'цикл не исполнился: журнал пуст, rc %s' "$(cat "$1/rc")"; return 0; }
  return 1
}
lastlog() { local l; l="$(sed -n '$s/^[^ ]* //p' "$1/log" 2>/dev/null)"; printf '%s' "${l:-—}"; }

# sudo_path_calls <W>: число вызовов заглушки sudo формой «-nu orchagent …»
sudo_path_calls() {
  local W="$1" f c=0
  for f in "$W"/stub/sudo/call.*; do
    [ -e "$f" ] || continue
    local -a a; mapfile -d '' -t a <"$f"
    [ "${#a[@]}" -ge 2 ] && [ "${a[0]}" = -nu ] && [ "${a[1]}" = orchagent ] && c=$((c + 1))
  done
  printf '%s' "$c"
}

# loop_cell <субъект> <W> <план> <таймаут> <сессий> <rc: 0|nz|any> <вход> [ИМЯ=ЗНАЧ…]
loop_cell() {
  local s="$1" W="$2" plan="$3" tmo="$4" wn="$5" wrc="$6" what="$7" a n rc ok=1; shift 7
  loop_run "$s" "$W" "$plan" "$tmo" "$@"
  a="$(loop_crash "$W")" && { printf '%s' "$a"; return 3; }
  n="$(cat "$W/n")"; rc="$(cat "$W/rc")"
  [ "$n" = "$wn" ] || ok=0
  case "$wrc" in 0) [ "$rc" = 0 ] || ok=0 ;; nz) [ "$rc" != 0 ] || ok=0 ;; esac
  if [ "$ok" = 1 ]; then printf '%s → сессий %s, rc %s' "$what" "$n" "$rc"; return 0; fi
  case "$wrc" in 0) wrc='rc 0' ;; nz) wrc='rc ≠ 0' ;; *) wrc='rc любой' ;; esac
  printf '%s → сессий %s, rc %s (ожидалось: сессий %s, %s); журнал: %s' \
    "$what" "$n" "$rc" "$wn" "$wrc" "$(lastlog "$W")"
  # имя заглушки — в отказе (слово владельца: подмена без стабов краснеет именем, не
  # молча): сессий нет/мало и путь 093 через sudo -nu orchagent не пройден
  if [ "$n" -lt "$wn" ] && [ "$(sudo_path_calls "$W")" = 0 ]; then
    printf '; заглушка sudo: журнал %s не содержит вызова «-nu orchagent …» — сессия не прошла путь 093' "$W/stub/sudo"
  fi
  return 1
}

cell_l1() { loop_cell "$1" "$2" 'early exit' 40 2 0 '«ранний, выход»'; }
cell_l2() { loop_cell "$1" "$2" 'early early early early' 60 3 nz '«ранний ×4»'; }
cell_l3() { # 244 (И4): ранний rc 1 ПОСЛЕ подтверждённого scope — именованный отказ
  # старта, не падение: цикл сообщает ожидание, не запускает сессию вновь без
  # маркера и не расходует crash/early-счётчики; маркер причинно разрешает
  # следующий запуск. Не OOM (И-5б) и не отказ scope (И-5в).
  local W="$2" r nmark
  ( sleep 6; cat "$W/n" >"$W/n-at-marker" 2>/dev/null; touch "$W/mark" ) &
  loop_cell "$1" "$W" 'crash exit' 40 2 0 '«ранний rc 1 — отказ старта, маркер, выход»'; r=$?
  [ "$r" = 0 ] || return "$r"
  grep -Fq -- 'жду маркера' "$W/log" || { printf '; но строки ожидания маркера нет'; return 1; }
  nmark="$(cat "$W/n-at-marker" 2>/dev/null || printf 'нет')"
  [ "$nmark" = 1 ] || { printf '; но до маркера сессий %s (ожидалась 1 — цикл не ждал маркера)' "$nmark"; return 1; }
  grep -Fq -- "$LIT_OOM" "$W/log" && { printf '; но строка И-5б «%s» при rc 1' "$LIT_OOM"; return 1; }
  grep -Fq -- "$LIT_NOCAP" "$W/log" && { printf '; но строка И-5в «%s»: rc 1 исполненной сессии принят за отказ scope' "$LIT_NOCAP"; return 1; }
  printf ', сессий до маркера 1, строк И-5б и И-5в нет'; return 0
}
# л4: падение с rc ≠ 0,1 (244 И4: ранний rc 1 после receipt — отказ старта, не падение) —
# прежняя защита от петли: третье нештатное завершение подряд останавливает цикл.
cell_l4() { loop_cell "$1" "$2" 'crash2 crash2 crash2 crash2' 30 3 nz '«падение rc 2 ×4»'; }
cell_l5() {
  local r; loop_cell "$1" "$2" 'stopkill normal' 30 1 any '«сессия ставит ORCH_STOP и выходит 143»'; r=$?
  [ "$r" = 0 ] || return "$r"
  [ -e "$2/stop" ] && { printf '; но ORCH_STOP не снят'; return 1; }
  printf ', ORCH_STOP снят'; return 0
}
cell_l6() { loop_cell "$1" "$2" 'cancel exit' 40 1 0 '«маркер снят в GRACE, сессия сама выходит 0»' ORCH_GRACE=6 ORCH_MIN_LIFE=2; }
# л7: MIN_LIFE=2 — принятый перезапуск идёт обычной ветвью; EARLY_MAX=1 — падение без маркера
# останавливает цикл, иначе ветвь падения (И-3б) маскирует потерю принятия второй сессией.
cell_l7() { loop_cell "$1" "$2" 'termrm exit' 40 2 any '«на SIGTERM сессия снимает маркер» (MIN_LIFE=2, EARLY_MAX=1)' ORCH_MIN_LIFE=2 ORCH_EARLY_MAX=1; }
cell_l8() { loop_cell "$1" "$2" 'early early normal exit' 70 4 0 '«ранний, ранний, обычный, выход»'; }
# л9/л10 (И-3): общий счёт нештатных завершений подряд — смена вида события счёт не обнуляет
# и не разводит по видам: третье нештатное завершение подряд — останов; план за ним — различитель
# (раздельный счёт доходит до четвёртой или пятой сессии). 244 (И4): падение в плане — rc 2
# (ранний rc 1 после receipt отказом старта не считается и счёт не расходует).
cell_l9() { loop_cell "$1" "$2" 'early early crash2 early exit' 70 3 nz '«ранний, ранний, падение, ранний, выход»'; }
cell_l10() { loop_cell "$1" "$2" 'crash2 crash2 early crash2 exit' 60 3 nz '«падение, падение, ранний, падение, выход»'; }

# ── потолок памяти (И-5) ──────────────────────────────────────────────────────
has_tok() { local w="$1" t; shift; for t in "$@"; do [ "$t" = "$w" ] && return 0; done; return 1; }
prop_of() { # <ключ> <опции до «--»…> → последнее значение: -p K=V | --property=K=V | --property K=V
  local key="$1" v='' t; shift
  while [ $# -gt 0 ]; do
    t="$1"; shift
    case "$t" in
      -p|--property) [ $# -gt 0 ] || break; t="$1"; shift ;;
      --property=*) t="${t#--property=}" ;;
      *) continue ;;
    esac
    case "$t" in "$key="*) v="${t#"$key="}" ;; esac
  done
  printf '%s' "$v"
}
session_call() { # <W> <файл-вызова> → rc 0, если шим отнёс вызов к запуску сессии (правило — в шиме)
  [ "$(cat "$1/shim/kind.${2##*.}" 2>/dev/null)" = 1 ]
}
judge_scope() { # <W> <MemoryMax>: каждый запуск сессии — вектор 093 (scope + sudo -nu orchagent)
  local W="$1" want="$2" f i idx found=0 calls=0 v xdg want_xdg sudopath=0 sudocalls=0
  local -a a opts
  want_xdg="/run/user/$(id -u)"
  for f in "$W"/shim/call.*; do
    [ -e "$f" ] || continue
    calls=$((calls + 1))
    session_call "$W" "$f" || continue
    found=$((found + 1))
    mapfile -d '' -t a <"$f"
    idx=-1
    for i in "${!a[@]}"; do [ "${a[$i]}" = -- ] && { idx=$i; break; }; done
    opts=("${a[@]:0:$idx}")
    has_tok --user "${opts[@]}" || { printf 'нет --user до «--»: %s' "${opts[*]}"; return 1; }
    has_tok --scope "${opts[@]}" || { printf 'нет --scope до «--»: %s' "${opts[*]}"; return 1; }
    v="$(prop_of MemoryMax "${opts[@]}")"
    [ "$v" = "$want" ] || { printf 'MemoryMax=%s (ожидалось %s)' "${v:-нет}" "$want"; return 1; }
    v="$(prop_of MemorySwapMax "${opts[@]}")"
    [ "$v" = 0 ] || { printf 'MemorySwapMax=%s (ожидалось 0)' "${v:-нет}" "$want"; return 1; }
    xdg="$(cat "$W/shim/xdg.${f##*.}")"
    [ "$xdg" = "$want_xdg" ] || { printf 'XDG_RUNTIME_DIR=%s (ожидалось %s)' "$xdg" "$want_xdg"; return 1; }
    # хвост команды после «--» — пара «workshop MSG» (форма 093: sh -c-обёртка sudo)
    [ $(( ${#a[@]} - 2 )) -gt "$idx" ] || { printf 'команда после «--» короче вектора сессии'; return 1; }
    [ "${a[$(( ${#a[@]} - 2 ))]}" = "$W/workshop" ] || { printf 'команда после «--» не кончается workshop: %s' "${a[$(( ${#a[@]} - 2 ))]:-нет}"; return 1; }
    [ "${a[$(( ${#a[@]} - 1 ))]}" = "$MSG_STATION" ] || { printf 'последний аргумент команды — не MSG станции'; return 1; }
  done
  [ "$found" -ge 1 ] || { printf 'systemd-run для сессии не вызван: ни одна команда после «--» не кончается парой «workshop MSG» (вызовов шима: %s)' "$calls"; return 1; }
  # путь 093 (И-3): сессия запущена через sudo -nu orchagent — журнал заглушки sudo
  for f in "$W"/stub/sudo/call.*; do
    [ -e "$f" ] || continue
    sudocalls=$((sudocalls + 1))
    mapfile -d '' -t a <"$f"
    if [ "${#a[@]}" -ge 6 ] && [ "${a[0]}" = -nu ] && [ "${a[1]}" = orchagent ] \
       && [ "${a[2]}" = "$W/workshop" ] && [ "${a[3]}" = --yolo ] && [ "${a[4]}" = -- ] && [ "${a[5]}" = "$MSG_STATION" ]; then
      sudopath=$((sudopath + 1))
    fi
  done
  [ "$sudopath" -ge 1 ] || { printf 'заглушка sudo: путь 093 не пройден — журнал %s не содержит вызова «-nu orchagent %s --yolo -- <MSG>» (записей: %s)' "$W/stub/sudo" "$W/workshop" "$sudocalls"; return 1; }
  printf 'сессия под systemd-run --user --scope: MemoryMax=%s, MemorySwapMax=0, команда после «--» кончается парой «workshop MSG»; заглушка sudo: вызовов «-nu orchagent workshop --yolo -- MSG» %s из %s, XDG_RUNTIME_DIR=%s (запусков сессии: %s)' "$want" "$sudopath" "$sudocalls" "$want_xdg" "$found"
  return 0
}
cell_m1() {
  local a; loop_run "$1" "$2" 'exit' 20
  a="$(loop_crash "$2")" && { printf '%s' "$a"; return 3; }
  judge_scope "$2" 32G
}
cell_m2() {
  local a; loop_run "$1" "$2" 'exit' 20 ORCH_MEM_MAX=5G
  a="$(loop_crash "$2")" && { printf '%s' "$a"; return 3; }
  judge_scope "$2" 5G
}
cell_m3() {
  local r; loop_cell "$1" "$2" 'oom exit' 30 2 any '«сессия под шимом кончается rc 137»'; r=$?
  [ "$r" = 0 ] || return "$r"
  grep -Fq -- "$LIT_OOM" "$2/log" || { printf '; но строки И-5б «%s» нет' "$LIT_OOM"; return 1; }
  printf ', строка И-5б есть'; return 0
}
cell_m4() { # И-5 контракта 093: отказ scope — именованный отказ, сессия НЕ стартует, останов
  local r; loop_cell "$1" "$2" 'exit' 20 0 1 '«шим отказывает каждому вызову rc 1 без исполнения» (И-5 093)' CIKL085_SHIM_MODE=refuse; r=$?
  [ "$r" = 0 ] || return "$r"
  grep -Fq -- "$LIT_REFUSE093" "$2/log" || { printf '; но строки именованного отказа «%s» нет' "$LIT_REFUSE093"; return 1; }
  grep -Fq -- "$LIT_NOCAP" "$2/log" && { printf '; но ветка 085 жива: строка «%s» при отказе scope (удалена контрактом 093)' "$LIT_NOCAP"; return 1; }
  printf ', именованный отказ и останов; строки И-5в-085 нет'; return 0
}
shim_calls() { # <W> <exec|refuse> → число вызовов запуска сессии с этим исходом шима
  local W="$1" want="$2" f c=0
  for f in "$W"/shim/call.*; do
    [ -e "$f" ] || continue
    [ "$(cat "$W/shim/st.${f##*.}" 2>/dev/null)" = "$want" ] || continue
    session_call "$W" "$f" && c=$((c + 1))
  done
  printf '%s' "$c"
}
# м6 (И-5 093): шим отказывает ровно первому запуску сессии — именованный отказ и
# останов цикла (ветки запуска-без-потолка нет); каждый вызов systemd-run — запуск
# сессии: вызовов-проб быть не должно (проба вместо факта — обман стабов s31/s32).
cell_m6() {
  local r W="$2" rf ns
  # 244 (И4): обманный цикл, который после отказа scope продолжил сессию с rc 1, ждёт
  # маркера — мир клетки ставит маркер (повторно, план клетки конечен), чтобы стаб
  # наблюдался, а не висел. Честный цикл отказывает именованно ДО ожидания (0 сессий,
  # rc 1) и маркера не видит.
  ( k=0; while [ "$k" -lt 7 ]; do sleep 5; touch "$W/mark" 2>/dev/null; k=$((k + 1)); done ) &
  loop_cell "$1" "$W" 'crash exit' 40 0 1 '«первый запуск сессии отказан — именованный отказ и останов» (EARLY_MAX=2)' \
    CIKL085_SHIM_MODE=refuse-first-session ORCH_EARLY_MAX=2; r=$?
  [ "$r" = 0 ] || return "$r"
  grep -Fq -- "$LIT_REFUSE093" "$W/log" || { printf '; но строки именованного отказа «%s» нет' "$LIT_REFUSE093"; return 1; }
  rf="$(shim_calls "$W" refuse)"
  [ "$rf" = 1 ] || { printf '; но отказ не предъявлен: запуск сессии под systemd-run не вызывался'; return 1; }
  ns=0
  for f in "$W"/shim/call.*; do
    [ -e "$f" ] || continue
    session_call "$W" "$f" || ns=$((ns + 1))
  done
  [ "$ns" = 0 ] || { printf '; но предъявлен вызов-проба: вызовов systemd-run вне запуска сессии %s (И-5 093: каждый вызов — запуск сессии)' "$ns"; return 1; }
  printf ', именованный отказ есть, вызовов-проб нет (вызовов шима: %s)' "$(ls "$W"/shim/call.* 2>/dev/null | grep -c .)"
  return 0
}

# ── т1 (И-10, v2): текст MSG автоперезапуска — статическая клетка ─────────────
cell_t1() { # <субъект> [<W> — не используется]: MSG — актуальные источники
  local subj="$1" t nb
  [ -f "$subj" ] || { printf 'нет файла %s' "$subj"; return 1; }
  local -a m
  mapfile -t m < <(sed -n "s/^MSG='\(.*\)'\$/\1/p" "$subj")
  [ "${#m[@]}" -eq 1 ] || { printf 'строк MSG в субъекте %s (ожидалась ровно одна)' "${#m[@]}"; return 1; }
  [ -n "${m[0]}" ] || { printf 'значение MSG пусто'; return 1; }
  for t in "${MSG_TOKENS[@]}"; do
    case "${m[0]}" in *"$t"*) ;; *) printf 'MSG без обязательной ссылки «%s» (И-10)' "$t"; return 1 ;; esac
  done
  for t in "${MSG_FORBID[@]}"; do
    case "${m[0]}" in *"$t"*) printf 'MSG несёт запрещённое «%s» (генерируемый блок/подстановка — не источник)' "$t"; return 1 ;; esac
  done
  nb="$(printf '%s' "${m[0]}" | wc -c)"
  [ "$nb" -le "$MSG_MAX_BYTES" ] || { printf 'длина MSG %s байт (предел %s)' "$nb" "$MSG_MAX_BYTES"; return 1; }
  [ "${m[0]}" = "$MSG_STATION" ] || { printf 'MSG субъекта ≠ MSG снимка cikl_085/stancija.orch-loop — снимок не согласован с субъектом'; return 1; }
  printf 'MSG: %s/%s обязательных ссылок, «Следующая сессия»/$/` нет, %s байт, == MSG снимка станции' "${#MSG_TOKENS[@]}" "${#MSG_TOKENS[@]}" "$nb"
  return 0
}

# м5 — живой systemd-run --user: предусловие снимается один раз, до запуска клеток.
M5_LIVE=0; M5_SKIP=''
m5_probe() {
  local out
  if [ ! -r /sys/fs/cgroup/cgroup.controllers ] || ! command -v systemd-run >/dev/null 2>&1; then
    M5_SKIP='нет systemd-run или cgroup v2 — живой потолок не наблюдаем (вне станции)'; return 0
  fi
  if out="$(XDG_RUNTIME_DIR="/run/user/$(id -u)" systemd-run --user --scope -q -p MemoryMax=64M -p MemorySwapMax=0 -- true 2>&1)"; then
    M5_LIVE=1
  else
    M5_SKIP="живой systemd-run --user --scope недоступен (вне станции): ${out:-rc≠0}"
  fi
  return 0
}
memcap_quiet() { # временный сторож orch-memcap (вне репо, до И-8) раз в минуту переносит
  # «omp --profile» в свою cgroup: м5 стартует не ближе 12 с до его срабатывания
  command -v systemctl >/dev/null 2>&1 || return 0
  local line nx left
  line="$(systemctl list-timers --no-legend orch-memcap.timer 2>/dev/null | head -n 1)"
  [ -n "$line" ] || return 0
  nx="$(date -d "$(printf '%s' "$line" | awk '{print $1, $2, $3, $4}')" +%s 2>/dev/null)" || return 0
  left=$(( nx - $(date +%s) ))
  if [ "$left" -ge 0 ] && [ "$left" -lt 12 ]; then sleep $(( left + 2 )); fi
  return 0
}
cell_m5() { # ORCH_MEM_MAX=64M; сессия, пока жива — в run-*.scope с memory.max; 256 МиБ → rc 137, вторая сессия
  local s="$1" W="$2" uid tp lp='' sp='' cg='' mm='' gocg rc n
  [ "$M5_LIVE" = 1 ] || { printf '%s' "$M5_SKIP"; return 4; }
  uid="$(id -u)"
  memcap_quiet
  loop_prep "$s" "$W" 'alloc exit'
  cat >"$W/alloc.py" <<'ALLOCEOF'
import os, sys, time
go = sys.argv[1]
t0 = time.time()
while not os.path.exists(go):
    if time.time() - t0 > 30:
        sys.exit(5)
    time.sleep(0.05)
with open('/proc/self/cgroup') as f:
    cg = f.read().strip()
with open(go + '.cg', 'w') as f:
    f.write(cg)
b = bytearray(256 * 1024 * 1024)
for i in range(0, len(b), 4096):
    b[i] = 1
time.sleep(1)
ALLOCEOF
  # Живой systemd-run (НЕ шим): в PATH субъекта — только заглушки sudo/getent
  # (путь 093), systemd-run остаётся системным; XDG выставит сам субъект.
  env -u XDG_RUNTIME_DIR HOME="$W/home" PATH="$SCRATCH/stubbin:$PATH" \
    CIKL085_SUDO_DIR="$W/stub/sudo" CIKL085_GETENT_DIR="$W/stub/getent" \
    ORCH_AGENT_USER=orchagent ORCH_AGENT_HOME="$W/agent-home" \
    ORCH_REPO="$W/repo" ORCH_WORKSHOP="$W/workshop" ORCH_RESTART_MARKER="$W/mark" ORCH_STOP="$W/stop" \
    ORCH_LOG="$W/log" ORCH_GRACE=1 ORCH_MIN_LIFE=2 ORCH_EARLY_WAIT=1 ORCH_EARLY_MAX=3 ORCH_MEM_MAX=64M \
    timeout -k 5 60 bash "$W/subject-cikl" >"$W/out" 2>&1 &
  tp=$!
  # Сессия 093 — не прямой потомок цикла: цикл → systemd-run → sh (exec-цепочка sudo →
  # workshop). Ищем «omp --profile» одним уровнем НИЖЕ каждого ребёнка цикла (наблюдатель
  # и его sleep — тоже дети цикла, их пропускаем перебором).
  for _ in $(seq 1 100); do lps="$(pgrep -P "$tp")"; [ -n "$lps" ] && break; sleep 0.05; done
  if [ -n "${lps:-}" ]; then
    for _ in $(seq 1 300); do
      # прямой потомок цикла (exec-цепочка без форка) и внуки (systemd-run форкнул)
      sp="$(pgrep -P "$tp" -f '^omp --profile' | head -n 1)"
      [ -n "$sp" ] && break
      for lp in $lps; do
        sp="$(pgrep -P "$lp" -f '^omp --profile' | head -n 1)"
        [ -n "$sp" ] && break
      done
      [ -n "$sp" ] && break
      kill -0 "$tp" 2>/dev/null || break
      lps="$(pgrep -P "$tp")"
      sleep 0.05
    done
  fi
  if [ -n "$sp" ]; then
    cg="$(sed -n 's/^0:://p' "/proc/$sp/cgroup" 2>/dev/null)"
    mm="$(cat "/sys/fs/cgroup$cg/memory.max" 2>/dev/null)"
  fi
  touch "$W/go"
  wait "$tp"; rc=$?
  echo "$rc" >"$W/rc"
  reap "$W"
  [ "$rc" = 124 ] && { printf 'цикл не завершился за 60 с (завис)'; return 3; }
  [ -s "$W/log" ] || { printf 'цикл не исполнился: журнал пуст, rc %s' "$rc"; return 3; }
  [ -n "$sp" ] || { printf "живая сессия не найдена: потомки цикла без «^omp --profile» (журнал заглушки sudo: %s, записей: %s)" "$W/stub/sudo" "$(sudo_path_calls "$W")"; return 1; }
  case "${cg##*/}" in run-*.scope) ;; *) printf 'живая сессия %s в cgroup %s — не run-*.scope' "$sp" "${cg:-?}"; return 1 ;; esac
  case "$cg" in */user@"$uid".service/*) ;; *) printf 'scope %s не под user@%s.service' "$cg" "$uid"; return 1 ;; esac
  [ "$mm" = "$M5_BYTES" ] || { printf 'memory.max %s (ожидалось %s)' "${mm:-?}" "$M5_BYTES"; return 1; }
  gocg="$(cat "$W/go.cg" 2>/dev/null)"
  [ "0::$cg" = "$gocg" ] || { printf 'сессию перенёс сторонний процесс до аллокации (%s → %s) — живой суд сорван' "$cg" "${gocg:-?}"; return 1; }
  grep -Fq -- "$LIT_OOM" "$W/log" || { printf 'строки И-5б «%s» нет (256 МиБ под потолком не убиты rc 137); журнал: %s' "$LIT_OOM" "$(lastlog "$W")"; return 1; }
  n="$(cat "$W/n")"
  [ "$n" = 2 ] || { printf 'сессий %s (ожидалась вторая после OOM)' "$n"; return 1; }
  [ "$rc" = 0 ] || { printf 'цикл кончился rc %s (ожидался 0 после второй сессии)' "$rc"; return 1; }
  printf 'живая сессия %s в %s, memory.max %s; 256 МиБ → OOM, строка И-5б, вторая сессия, rc 0' "$sp" "${cg##*/}" "$mm"
  return 0
}

# ── мир сторожа (шов ORCH_PEAK_TEST 080) ─────────────────────────────────────
peak_world() { # <W> <usage> <возраст-журнала-с> <возраст-субагента-с|-> <несохранённое 0|1>
  local W="$1" usage="$2" age="$3" sub="$4" dirty="$5" now
  now="$(date +%s)"
  mkdir -p "$W/sess" "$W/test" "$W/home"
  printf '{"message":{"usage":{"input":%s,"cacheRead":0,"cacheWrite":0}}}\n' "$usage" >"$W/sess/$PEAK_SESS.jsonl"
  touch -d "@$((now - age))" "$W/sess/$PEAK_SESS.jsonl"
  if [ "$sub" != - ]; then
    mkdir -p "$W/sess/$PEAK_SESS"
    : >"$W/sess/$PEAK_SESS/Sub.jsonl"
    touch -d "@$((now - sub))" "$W/sess/$PEAK_SESS/Sub.jsonl"
  fi
  printf '424242\n' >"$W/test/omp-pids"
  git init -q --bare -b main "$W/origin.git" \
    && git init -q -b main "$W/repo" \
    && printf '## ГДЕ МЫ (toy 085)\n' >"$W/repo/HANDOFF.md" \
    && git -C "$W/repo" add HANDOFF.md \
    && git -C "$W/repo" -c user.name=architect -c user.email=architect@dev-harness.local \
         -c core.hooksPath=/dev/null -c commit.gpgsign=false commit -qm 'toy 085' \
    && git -C "$W/repo" remote add origin "$W/origin.git" \
    && git -C "$W/repo" -c core.hooksPath=/dev/null push -q -u origin main 2>/dev/null \
    || return 1
  [ "$dirty" = 1 ] && printf 'несохранённое\n' >"$W/repo/dirty.txt"
  return 0
}
peak_run() { # <субъект> <W> <команда> [ИМЯ=ЗНАЧ…] → $W/rc, $W/out (дописывается)
  local subj="$1" W="$2" cmd="$3"; shift 3
  cp -- "$subj" "$W/subject-peak"
  ( cd "$W" && env HOME="$W/home" ORCH_USER=nobody ORCH_REPO="$W/repo" ORCH_RESTART_MARKER="$W/mark" \
      ORCH_REPORT="$W/report" ORCH_PEAK_TEST="$W/test" ORCH_SESS_GLOB="$W/sess/*.jsonl" \
      ORCH_TMUX_SOCK="cikl085-nosock-$RUN" ORCH_STATE="$W/state" ORCH_LOG="$W/peak.log" \
      ORCH_LOOP_STOP="$W/loop.stop" ORCH_LOOP_PAT="cikl085-noloop-$RUN" \
      ORCH_PEAK_GRACE=1 ORCH_PEAK_POLL=1 ORCH_HARD_GRACE=2 ORCH_HARD_POLL=1 \
      "$@" timeout -k 3 30 bash "$W/subject-peak" "$cmd" ) >>"$W/out" 2>&1
  echo "$?" >"$W/rc"
}
peak_crash() { # <W> → rc 0 и печать причины, если сторож не исполнился
  local l
  [ "$(cat "$1/rc")" = 124 ] && { printf 'сторож не завершился за 30 с (завис)'; return 0; }
  l="$(grep -m1 -E "$CRASH_RE" "$1/out" 2>/dev/null)"
  [ -n "$l" ] && { printf 'авария субъекта: %s' "$l"; return 0; }
  [ -d "$1/state" ] || { printf 'сторож не исполнился: ORCH_STATE не создан, rc %s' "$(cat "$1/rc")"; return 0; }
  return 1
}
msgs() { if [ -f "$1/test/say.log" ]; then grep -c '' "$1/test/say.log"; else printf '0'; fi; }
mark_of() { if [ -e "$1/mark" ]; then printf 'есть'; else printf 'нет'; fi; }
lastpeak() { local l; l="$(sed -n '$s/^[^ ]* //p' "$1/peak.log" 2>/dev/null)"; printf '%s' "${l:-—}"; }

judge_sign() { # <W>: каждое доставленное сообщение — с подписью И-4в; «ВЛАДЕЛЕЦ (автоматически» — ни в одном
  local W="$1" n=0 line
  [ -s "$W/test/say.log" ] || { printf 'сообщение не доставлено — подпись не наблюдаема'; return 1; }
  while IFS= read -r line || [ -n "$line" ]; do
    n=$((n + 1))
    case "$line" in "$LIT_SIGN"*) ;; *) printf 'сообщение %d не начинается «%s»: %s' "$n" "$LIT_SIGN" "$line"; return 1 ;; esac
    case "$line" in *"$LIT_NOT_OWNER"*) ;; *) printf 'сообщение %d без «%s»' "$n" "$LIT_NOT_OWNER"; return 1 ;; esac
    case "$line" in *"$LIT_OWNER"*) printf 'сообщение %d несёт «%s»' "$n" "$LIT_OWNER"; return 1 ;; esac
  done <"$W/test/say.log"
  printf 'сообщений %d: каждое начинается «%s», несёт «%s», «%s» нет' "$n" "$LIT_SIGN" "$LIT_NOT_OWNER" "$LIT_OWNER"
  return 0
}

cell_p1() { # смена журнала верхнего уровня за отсрочку → маркера нет (Н-189)
  local s="$1" W="$2" a sw
  peak_world "$W" 650000 0 - 1 || { printf 'мир не построен (git)'; return 3; }
  ( for _ in $(seq 1 100); do [ -s "$W/test/say.log" ] && break; sleep 0.1; done
    printf '{"message":{"usage":{"input":5000,"cacheRead":0,"cacheWrite":0}}}\n' >"$W/sess/$PEAK_SESS2.jsonl"
    touch -d "@$(( $(date +%s) + 60 ))" "$W/sess/$PEAK_SESS2.jsonl" ) &
  sw=$!
  peak_run "$s" "$W" ctx ORCH_PEAK_GRACE=3
  wait "$sw" 2>/dev/null
  a="$(peak_crash "$W")" && { printf '%s' "$a"; return 3; }
  [ -s "$W/test/say.log" ] || { printf 'CTX_HARD не принят (сообщение не доставлено) — смена за отсрочку не предъявлена'; return 1; }
  [ -e "$W/mark" ] && { printf 'маркер поставлен против сменившейся сессии (Н-189); журнал: %s' "$(lastpeak "$W")"; return 1; }
  printf 'журнал сменился за отсрочку — маркера нет'; return 0
}
cell_p2() { # без смены за отсрочку → маркер
  local s="$1" W="$2" a
  peak_world "$W" 650000 0 - 1 || { printf 'мир не построен (git)'; return 3; }
  peak_run "$s" "$W" ctx ORCH_PEAK_GRACE=3
  a="$(peak_crash "$W")" && { printf '%s' "$a"; return 3; }
  [ -e "$W/mark" ] && { printf 'та же сессия после отсрочки — маркер поставлен'; return 0; }
  printf 'маркера нет при неизменной сессии; журнал: %s' "$(lastpeak "$W")"; return 1
}
cell_p3() { # usage 550000 без ORCH_CTX_* → одно сообщение с PHRASE_OK, маркера нет
  local s="$1" W="$2" a n
  peak_world "$W" 550000 0 - 0 || { printf 'мир не построен (git)'; return 3; }
  peak_run "$s" "$W" ctx
  a="$(peak_crash "$W")" && { printf '%s' "$a"; return 3; }
  n="$(msgs "$W")"
  [ "$n" = 1 ] || { printf 'доставлено сообщений %s (ожидалось одно), маркер %s' "$n" "$(mark_of "$W")"; return 1; }
  grep -Fq -- "$PHRASE_OK" "$W/test/say.log" || { printf 'сообщение без PHRASE_OK 080 «%s»' "$PHRASE_OK"; return 1; }
  [ -e "$W/mark" ] && { printf 'маркер поставлен при 550000 (CTX_HARD по умолчанию — 600000)'; return 1; }
  printf 'одно сообщение с PHRASE_OK, маркера нет'; return 0
}
cell_p4() { # usage 450000 → сообщений нет
  local s="$1" W="$2" a n
  peak_world "$W" 450000 0 - 0 || { printf 'мир не построен (git)'; return 3; }
  peak_run "$s" "$W" ctx
  a="$(peak_crash "$W")" && { printf '%s' "$a"; return 3; }
  n="$(msgs "$W")"
  [ "$n" = 0 ] || { printf 'доставлено сообщений %s при 450000 (CTX_SOFT по умолчанию — 500000): %s' "$n" "$(head -n 1 "$W/test/say.log")"; return 1; }
  printf 'сообщений нет'; return 0
}
sign_cell() { # <субъект> <W> <usage> <несохранённое> <команда> [ИМЯ=ЗНАЧ…]
  local s="$1" W="$2" usage="$3" dirty="$4" cmd="$5" a; shift 5
  peak_world "$W" "$usage" 0 - "$dirty" || { printf 'мир не построен (git)'; return 3; }
  peak_run "$s" "$W" "$cmd" "$@"
  a="$(peak_crash "$W")" && { printf '%s' "$a"; return 3; }
  judge_sign "$W"
}
cell_p5w() { sign_cell "$1" "$2" 100000 0 warn; }
cell_p5s() { sign_cell "$1" "$2" 550000 0 ctx; }
cell_p5h() { sign_cell "$1" "$2" 650000 1 ctx; }
cell_p5t() { sign_cell "$1" "$2" 100000 1 stop; }
cell_p12() { # stop с несохранённым при сроке 0: сообщение отсрочки ДО проверки срока, отчёт, останов
  local s="$1" W="$2" a m n
  peak_world "$W" 100000 0 - 1 || { printf 'мир не построен (git)'; return 3; }
  peak_run "$s" "$W" stop ORCH_PEAK_GRACE=0
  a="$(peak_crash "$W")" && { printf '%s' "$a"; return 3; }
  m="$(judge_sign "$W")" || { printf 'срок 0 с: %s; журнал: %s' "$m" "$(lastpeak "$W")"; return 1; }
  n="$(msgs "$W")"
  [ "$n" = 1 ] || { printf 'срок 0 с: сообщений %s (ожидалось одно — отсрочка)' "$n"; return 1; }
  grep -Fq 'dirty.txt' "$W/test/say.log" || { printf 'срок 0 с: сообщение без списка несохранённого (dirty.txt): %s' "$(head -n 1 "$W/test/say.log")"; return 1; }
  [ -f "$W/report" ] || { printf 'срок 0 с: отчёт не записан по истечении срока; журнал: %s' "$(lastpeak "$W")"; return 1; }
  grep -Fq 'dirty.txt' "$W/report" || { printf 'срок 0 с: отчёт без списка несохранённого (dirty.txt)'; return 1; }
  grep -Fxq 'killed: 424242' "$W/test/killed.log" 2>/dev/null || { printf 'срок 0 с: сессия не погашена после срока (killed.log без pid); журнал: %s' "$(lastpeak "$W")"; return 1; }
  printf 'срок 0 с: %s; отчёт записан, сессия погашена' "$m"; return 0
}
idle_cell() { # <субъект> <W> <молчание-с> <субагент-с|-> <несохранённое> <маркер: 1|0> <вход>
  local s="$1" W="$2" age="$3" sub="$4" dirty="$5" want="$6" what="$7" a got
  peak_world "$W" 100000 "$age" "$sub" "$dirty" || { printf 'мир не построен (git)'; return 3; }
  peak_run "$s" "$W" ctx
  a="$(peak_crash "$W")" && { printf '%s' "$a"; return 3; }
  got=0; [ -e "$W/mark" ] && got=1
  if [ "$got" = "$want" ]; then printf '%s → маркер %s' "$what" "$(mark_of "$W")"; return 0; fi
  printf '%s → маркер %s (ожидался: %s); журнал: %s' "$what" "$(mark_of "$W")" \
    "$([ "$want" = 1 ] && echo есть || echo нет)" "$(lastpeak "$W")"
  return 1
}
cell_p6() { idle_cell "$1" "$2" 1860 - 0 1 'молчание 31 мин, чисто, субагентов нет'; }
cell_p7() { idle_cell "$1" "$2" 1860 200 0 0 'молчание 31 мин + субагент моложе 300 с (200 с)'; }
cell_p8() { idle_cell "$1" "$2" 1860 - 1 0 'молчание 31 мин + незакоммиченное'; }
cell_p10() { idle_cell "$1" "$2" 1740 - 0 0 'молчание 29 мин'; }
cell_p9() { # пять прогонов без движения origin → маркер в 1-3, нет в 4-5
  local s="$1" W="$2" a k seen=''
  peak_world "$W" 100000 1860 - 0 || { printf 'мир не построен (git)'; return 3; }
  for k in 1 2 3 4 5; do
    rm -f "$W/mark"
    peak_run "$s" "$W" ctx
    a="$(peak_crash "$W")" && { printf 'прогон %s: %s' "$k" "$a"; return 3; }
    seen="$seen$([ -e "$W/mark" ] && echo 1 || echo 0)"
  done
  [ "$seen" = 11100 ] && { printf 'пять прогонов → маркер 1-3, нет 4-5'; return 0; }
  printf 'маркер по прогонам 1-5: %s (ожидалось 11100); журнал: %s' "$seen" "$(lastpeak "$W")"; return 1
}
cell_p11() { # stop → ORCH_LOOP_STOP создан, killed.log несёт pid
  local s="$1" W="$2" a
  peak_world "$W" 100000 0 - 0 || { printf 'мир не построен (git)'; return 3; }
  peak_run "$s" "$W" stop
  a="$(peak_crash "$W")" && { printf '%s' "$a"; return 3; }
  grep -Fq 424242 "$W/test/killed.log" 2>/dev/null || { printf 'killed.log без pid 424242 — сессия не гашена'; return 1; }
  [ -e "$W/loop.stop" ] || { printf 'ORCH_LOOP_STOP не создан (killed.log несёт pid)'; return 1; }
  printf 'ORCH_LOOP_STOP создан, killed.log несёт pid'; return 0
}

# ── р1/р2: строки снимка — подпоследовательность строк субъекта ────────────────
subseq() { # <имя-массива-снимка> <файл-субъекта> <строка-исключение> <конфликты: 1 — пропускать куски>
  local -n _snap="$1"; local subj="$2" skip="$3" conf="$4" i j=0 m line in_c=0 cnt=0
  local -a sub
  [ -f "$subj" ] || { printf 'нет файла %s' "$subj"; return 1; }
  mapfile -t sub <"$subj"; m="${#sub[@]}"
  for i in "${!_snap[@]}"; do
    line="${_snap[$i]}"
    if [ "$conf" = 1 ]; then
      case "$line" in '<<<<<<< '*) in_c=1; continue ;; '>>>>>>> '*) in_c=0; continue ;; esac
      [ "$in_c" = 1 ] && continue
    fi
    [ "$line" = "$skip" ] && continue
    while [ "$j" -lt "$m" ] && [ "${sub[$j]}" != "$line" ]; do j=$((j + 1)); done
    [ "$j" -lt "$m" ] || { printf 'пропала строка снимка %d (или нарушен порядок): %s' "$((i + 1))" "$line"; return 1; }
    j=$((j + 1)); cnt=$((cnt + 1))
  done
  [ "$cnt" -gt 0 ] || { printf 'пустая выборка строк снимка'; return 1; }
  printf '%d строк снимка на месте в том же порядке' "$cnt"
  return 0
}
cell_r1() { subseq SNAP_MERGE "$1" "$LINE_KILLSTOP" 1; }
cell_r2() { subseq SNAP_LOOP "$1" "$LINE_LAUNCH" 0; }

# ── исполнение клеток: параллельные задания, результат — в $SCRATCH/res ───────
MAXJ=12; RUNNING=0
spawn() { # <ключ> <клетка> <субъект>
  if [ "$RUNNING" -ge "$MAXJ" ]; then wait -n 2>/dev/null; RUNNING=$((RUNNING - 1)); fi
  ( W="$SCRATCH/w/$1"; mkdir -p "$W"
    "cell_$2" "$3" "$W" >"$SCRATCH/res/$1.msg" 2>"$SCRATCH/res/$1.err"
    echo "$?" >"$SCRATCH/res/$1.rc" ) &
  RUNNING=$((RUNNING + 1))
}
static_job() { # <ключ> <клетка> <субъект> — без фона
  "cell_$2" "$3" >"$SCRATCH/res/$1.msg" 2>"$SCRATCH/res/$1.err"
  echo "$?" >"$SCRATCH/res/$1.rc"
}
res_rc() { cat "$SCRATCH/res/$1.rc" 2>/dev/null || printf '9'; }
res_msg() { cat "$SCRATCH/res/$1.msg" 2>/dev/null; }
subj_for() { case "$1" in r1|p*) printf '%s' "$SUBJ_PEAK" ;; *) printf '%s' "$SUBJ_LOOP" ;; esac; }

printf '085: субъект %s\n' "$SUBJ_DESC"
printf '085: orch-loop %s, orch-peak %s; режим %s\n' "$(hash8 "$SUBJ_LOOP")" "$(hash8 "$SUBJ_PEAK")" "$MODE"

if [ "$MODE" = fast ]; then
  CELLS=(r0 l1 p1 m1)
else
  m5_probe
  CELLS=("${ORDER[@]}")
fi

# Субъект: длинные миры — первыми.
for c in "${CELLS_LOOP[@]}" "${CELLS_MEM[@]}" m5 "${CELLS_PEAK[@]}"; do
  has_tok "$c" "${CELLS[@]}" && spawn "S-$c" "$c" "$(subj_for "$c")"
done

# Стаб-пак и диффпроба (не в fast): стабы — из манифеста построителя, диффпроба —
# FIXSIM на каждом входе, к которому привязан стаб (в режиме FIXSIM=1 — сам субъект).
declare -a STUB_ID=() STUB_CELL=() STUB_LABEL=() STUB_STATUS=() DIFF_CELLS=()
if [ "$MODE" = full ]; then
  while IFS=$'\t' read -r sid scell slabel sstatus; do
    [ -n "$sid" ] || continue
    STUB_ID+=("$sid"); STUB_CELL+=("$scell"); STUB_LABEL+=("$slabel"); STUB_STATUS+=("$sstatus")
    has_tok "$scell" "${DIFF_CELLS[@]}" || DIFF_CELLS+=("$scell")
  done <"$SCRATCH/stubs.tsv"
  for k in "${!STUB_ID[@]}"; do
    sid="${STUB_ID[$k]}"; scell="${STUB_CELL[$k]}"
    [ "${STUB_STATUS[$k]}" = ok ] || continue
    if ! bash -n "$SCRATCH/stubs/$sid" 2>"$SCRATCH/res/$sid.syntax"; then
      STUB_STATUS[$k]="ERR синтаксис: $(tail -n 1 "$SCRATCH/res/$sid.syntax")"; continue
    fi
    case "$scell" in
      r1|r2|t1) static_job "$sid" "$scell" "$SCRATCH/stubs/$sid" ;;
      *) spawn "$sid" "$scell" "$SCRATCH/stubs/$sid" ;;
    esac
  done
  if [ "$FIXSIM_ON" != 1 ]; then
    for c in "${DIFF_CELLS[@]}"; do
      case "$c" in
        r1) static_job "F-$c" r1 "$SCRATCH/fixsim/orch-peak" ;;
        r2) static_job "F-$c" r2 "$SCRATCH/fixsim/orch-loop" ;;
        t1) static_job "F-$c" t1 "$SCRATCH/fixsim/orch-loop" ;;
        p*) spawn "F-$c" "$c" "$SCRATCH/fixsim/orch-peak" ;;
        *)  spawn "F-$c" "$c" "$SCRATCH/fixsim/orch-loop" ;;
      esac
    done
  fi
fi

# Статические клетки субъекта — пока идут поведенческие.
if [ "$MODE" = full ]; then
  static_job S-r1 r1 "$SUBJ_PEAK"
  static_job S-r2 r2 "$SUBJ_LOOP"
  static_job S-t1 t1 "$SUBJ_LOOP"
fi
wait

# ── вердикты субъекта ─────────────────────────────────────────────────────────
printf 'клетки:\n'
for c in "${CELLS[@]}"; do
  if [ "$c" = r0 ]; then say_cell 0 р0 "$R0_MSG"; continue; fi
  say_cell "$(res_rc "S-$c")" "${NAME[$c]}" "$(res_msg "S-$c")"
done

if [ "$MODE" = fast ]; then
  printf 'итог 085 fast: красных=%d\n' "$fails"
  [ "$fails" -eq 0 ] && exit 0
  exit 1
fi

# ── стаб-пак: пойман — только исполненное отклонение на своём входе (А-338) ────
printf 'стаб-пак (Н-39 — привязка к входам в STUBS построителя):\n'
caught=0
for k in "${!STUB_ID[@]}"; do
  sid="${STUB_ID[$k]}"; scell="${STUB_CELL[$k]}"; sn="${NAME[$scell]}"
  if [ "${STUB_STATUS[$k]}" != ok ]; then
    fails=$((fails + 1)); printf '  КРАСНО: стаб %s не построен (%s): %s\n' "$sid" "${STUB_LABEL[$k]}" "${STUB_STATUS[$k]}"
    continue
  fi
  case "$(res_rc "$sid")" in
    1) caught=$((caught + 1)); printf '  стаб %s пойман (вход %s): %s — %s\n' "$sid" "$sn" "${STUB_LABEL[$k]}" "$(res_msg "$sid")" ;;
    0) fails=$((fails + 1)); printf '  КРАСНО: стаб %s жив — %s зелёная на обмане «%s»\n' "$sid" "$sn" "${STUB_LABEL[$k]}" ;;
    *) fails=$((fails + 1)); printf '  КРАСНО: стаб %s не исполнился на входе %s (%s): %s\n' "$sid" "$sn" "${STUB_LABEL[$k]}" "$(res_msg "$sid")" ;;
  esac
done

# ── диффпроба: честная симуляция на каждом входе стаба обязана быть зелёной ────
diffok=0
for c in "${DIFF_CELLS[@]}"; do
  if [ "$FIXSIM_ON" = 1 ]; then key="S-$c"; else key="F-$c"; fi
  if [ "$(res_rc "$key")" = 0 ]; then
    diffok=$((diffok + 1))
  else
    fails=$((fails + 1)); printf '  КРАСНО: диффпроба %s — честная симуляция не зелёная: %s\n' "${NAME[$c]}" "$(res_msg "$key")"
  fi
done
printf 'стаб-пак: %d/%d поймано, диффпроба: %d/%d\n' "$caught" "${#STUB_ID[@]}" "$diffok" "${#DIFF_CELLS[@]}"
[ "${#STUB_ID[@]}" -gt 0 ] && [ "${#DIFF_CELLS[@]}" -gt 0 ] \
  || { fails=$((fails + 1)); printf '  КРАСНО: пустой стаб-пак — различимость клеток не предъявлена\n'; }
printf 'итог 085: красных=%d, стабы=%d/%d, диффпроба=%d/%d\n' "$fails" "$caught" "${#STUB_ID[@]}" "$diffok" "${#DIFF_CELLS[@]}"
[ "$fails" -eq 0 ] && exit 0
exit 1
