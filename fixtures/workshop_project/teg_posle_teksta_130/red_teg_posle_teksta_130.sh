#!/usr/bin/env bash
# Батарея контракта 130 «тег после текста»: push тега заморозки через scripts/gitw уходит на цель
# только когда текст контракта под тегом (тот же blob по тому же пути) и вердикты критика
# v1..v (первая строка accept) уже в main ЦЕЛИ; иначе — именованный отказ, тег остаётся локальным.
#
#   red_teg_posle_teksta_130.sh                    продукт: scripts/ этого дерева
#   red_teg_posle_teksta_130.sh --candidate <клон> продукт: <клон>/scripts
#   red_teg_posle_teksta_130.sh --model            честная модель (podmena.py model) поверх scripts/ дерева
#   red_teg_posle_teksta_130.sh --stabs            каждый обманный стаб podmena.py: контроль модели в его
#                                                  клетке сходится, стаб расходится → ПОЙМАН
#   ... --cell <id>  одна клетка;  --seed <n>  номер контракта и версия мира от seed
#   ... --repo <клон> = --candidate; --legacy — только прежние клетки и их стабы;
#       --catalog — перечни и счётчики CELLS/STABS без вызова субъекта.
#
# Мир клетки — mktemp: bare-цель + клон; цель канонична ручкой GIT_EXCHANGE_GUARD_CANONICAL
# (единственная ручка 045). Сеть и GitHub не нужны. Ожидания — в памяти раннера ДО вызова субъекта;
# состояние цели после вызова читается из bare-репо (не со слов субъекта).
#
# Коды: 0 — все клетки сошлись / все стабы пойманы; 1 — расхождение / непойманный стаб;
#       2 — нечем судить (нет git/python3/npm/jq/curl, подмена не легла, нет такой клетки).
# Скрипт не печатает PASS: итог — код возврата и строка ИТОГ.
set -uo pipefail
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null LC_ALL=C.UTF-8

HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
ROOT="$(cd "$HERE/../../.." && pwd)"

CELLS=(c01-chestnyj c02-tolko-wip c03-staryj-blob c04-bez-verdikta c05-verdikt-fail
       c06-lokalnyj-main c07-tracking c08-tags c09-korotkoe-imya c10-done c11-id
       c12-net-main c13-main-ne-lokalno c14-origin-nedostupen c15-071-ne-oslablen
       c16-hold-lend-publikaciya c17-vmeste c18-follow-tags c19-plans c20-vne-grammatiki
       c21-push-option-o c22-push-option-dlinnaya c23-receive-pack c24-razdelitel
       c25-pereimenovanie c26-force c27-mirror c28-all c29-head-v-teg c30-c-followtags
       c31-publikaciya-do-lenda c32-tihij-q c33-tihij-dlinnaya c34-ne-porcelain
       c35-ne-dry-run c36-verbose c37-progress c38-tiho-legitimno c39-perestanovka
       c40-sokraschenie c41-batl-flagov
       c42-opt-no-dr c43-opt-no-po c44-opt-no-d c45-opt-sokr-dry c46-opt-neizvestnaya
       c47-push-option-znachenie c48-atomic-legitimno
       c49-kontrakt-i-draft c50-dva-kontrakta c51-tolko-draft
       c52-draft-bak c53-draft-registr c54-draft-bez-versii c55-draftx c56-chuzhoj-draft
       c57-draft-v1 c58-draft-v0 c59-draft-v12 c60-draft-v02
       c61-proekt-kontrakt-i-draft c62-proekt-dva-kontrakta c63-proekt-tolko-draft
       c64-koren-kontrakt-proekt-draft c65-koren-draft-proekt-kontrakt
       c66-proekt-staryj-blob c67-proekt-bez-verdikta
       c68-dva-lf c69-dva-kavychka c70-dva-backslash
       c71-dva-kirillica c72-dva-accent c73-odin-kirillica c74-odin-accent
       c75-proekt-dva-lf c76-proekt-odin-unicode c77-draft-lf c78-draft-unicode
       c79-odin-lf c80-odin-kavychka c81-odin-backslash
       c82-odin-lf-staryj-blob c83-odin-kavychka-bez-accept)

mode=product; cand=""; only=""; seed="${RANDOM}"
legacy=0; catalog=0
while [ $# -gt 0 ]; do
  case "$1" in
    --candidate|--repo) cand="${2:?--repo/--candidate без клона}"; shift 2 ;;
    --model) mode=model; shift ;;
    --stabs) mode=stabs; shift ;;
    --cell) only="${2:?--cell без имени}"; shift 2 ;;
    --seed) seed="${2:?--seed без числа}"; shift 2 ;;
    --legacy) legacy=1; shift ;;
    --catalog) catalog=1; shift ;;
    *) printf 'NOT_IMPLEMENTED: аргумент не распознан: %s\n' "$1" >&2; exit 2 ;;
  esac
done
if [ "$legacy" -eq 1 ]; then CELLS=( "${CELLS[@]:0:48}" ); fi
if [ "$catalog" -eq 1 ]; then
  printf 'CELLS %d\n' "${#CELLS[@]}"
  printf '%s\n' "${CELLS[@]}"
  python3 "$HERE/podmena.py" catalog || exit 2
  exit 0
fi
for t in git python3 npm jq curl; do
  command -v "$t" >/dev/null 2>&1 || { printf 'NOT_IMPLEMENTED: нет %s в PATH\n' "$t" >&2; exit 2; }
done
if [ -n "$only" ]; then
  found=0; for c in "${CELLS[@]}"; do [ "$c" = "$only" ] && found=1; done
  [ "$found" -eq 1 ] || { printf 'NOT_IMPLEMENTED: нет такой клетки: %s\n' "$only" >&2; exit 2; }
  CELLS=( "$only" )
fi

RANDOM="$seed"
# RANDOM — только в текущем процессе: подстановка $(…) пересевает его в подоболочке.
printf -v NNN '%03d' $(( 100 + RANDOM % 800 ))
V=$(( 1 + RANDOM % 2 ))

WORK="$(mktemp -d "${TMPDIR:-/tmp}/teg130.XXXXXX")"
trap 'rm -rf "$WORK"' EXIT

g()  { git -C "$C" -c user.name=Фикстура -c user.email=fixture@local -c commit.gpgsign=false \
           -c core.hooksPath=/dev/null "$@"; }
gq() { g "$@" >/dev/null 2>&1; }

# ── строители мира ──────────────────────────────────────────────────────────
mir() {  # mir <клетка> [ветка-по-умолчанию]
  W="$WORK/$1.$RANDOM"; B="$W/b.git"; C="$W/c"
  mkdir -p "$W"
  git init -q --bare -b "${2:-main}" "$B"
  git clone -q "$B" "$C" 2>/dev/null
  gq checkout -q -b "${2:-main}"
  printf 'основание\n' > "$C/README.md"
  gq add -A; gq commit -q -m основание
  gq push -q origin "${2:-main}"
}
tekst()   { mkdir -p "$C/${2:-contracts}"; printf 'Контракт %s, редакция %s\n' "$NNN" "$1" > "$C/${2:-contracts}/$NNN-t.md"; }
verdikt() { mkdir -p "$C/verdicts/critic"; printf '%s\nкруг %s\n' "$2" "$1" > "$C/verdicts/critic/${3:-contracts}-$NNN-v$1.md"; }
verdikty() { local k=1; while [ "$k" -le "$V" ]; do verdikt "$k" accept "${1:-contracts}"; k=$((k + 1)); done; }
kommit()  { gq add -A; gq commit -q -m "$1"; }
teg()     { gq tag -a "$1" -m заморозка; }
TAG() { printf 'frozen/%s/%s/%s' "${1:-contracts}" "$NNN" "$V"; }

# ── субъект и наблюдение ────────────────────────────────────────────────────
SUBJ=""
subj() {  # subj <args push ...> — gitw субъекта из мира; rc → RC, stderr → ERR
  ( cd "$C" && env GIT_EXCHANGE_GUARD_CANONICAL="$B" bash "$SUBJ/gitw" push "$@" ) \
    >"$W/out" 2>"$W/err"
  RC=$?
}
subjg() {  # subjg <полный argv gitw> — с глобальными флагами перед подкомандой
  ( cd "$C" && env GIT_EXCHANGE_GUARD_CANONICAL="$B" bash "$SUBJ/gitw" "$@" ) \
    >"$W/out" 2>"$W/err"
  RC=$?
}
guard() {  # guard hold|publish <тег> — режим удержания гарда субъекта
  ( cd "$C" && env GIT_EXCHANGE_GUARD_CANONICAL="$B" bash "$SUBJ/gitw_teg_130.sh" "$@" ) \
    >"$W/out" 2>"$W/err"
  RC=$?
}
na_celi()   { git -C "$B" rev-parse -q --verify "refs/tags/$1" >/dev/null 2>&1; }
lokalno()   { g rev-parse -q --verify "refs/tags/$1" >/dev/null 2>&1; }
uderzhan()  { g rev-parse -q --verify "refs/frozen-hold/${1#frozen/}" >/dev/null 2>&1; }
stroka()    { awk -v p="$1" 'index($0,p)==1{f=1} END{exit f?0:1}' "$W/err"; }
otkaz130()  { awk -v p="gitw ТЕГ-ОТКАЗ: $1: $2" 'index($0,p)==1 && (length($0)==length(p) || substr($0,length(p)+1,2)==": "){f=1} END{exit f?0:1}' "$W/err"; }
# wip_teg — мир клетки формы argv: текст и вердикты только на wip, тег на wip; T ← имя тега.
wip_teg() { gq checkout -q -b wip/"$NNN"/architect; tekst 1; verdikty; kommit текст; T="$(TAG)"; teg "$T"; }
# ne_ushel <тег> — общий хвост клеток формы argv: отказ 130 «текст не в main цели», тег не на цели.
ne_ushel() {
  chk "rc=$RC, ожидался 1" rc_is 1
  chk "нет строки «gitw ТЕГ-ОТКАЗ: $1: текст не в main цели»" otkaz130 "$1" "текст не в main цели"
  chk "тег $1 ушёл на цель" not na_celi "$1"
}

# ne_raspoznana <токен> — отказ 130 «опция не распознана» ДО вызова git; тег $T не на цели.
ne_raspoznana() {
  chk "rc=$RC, ожидался 1" rc_is 1
  chk "нет строки «gitw ТЕГ-ОТКАЗ: (обмен): опция не распознана: $1 — …»" stroka "gitw ТЕГ-ОТКАЗ: (обмен): опция не распознана: $1 — гард 130"
  chk "тег $T ушёл на цель" not na_celi "$T"
}

WHY=""
need() { [ -n "$WHY" ] && return 0; "$@" || WHY="${WHY_NEXT}"; }
chk() { WHY_NEXT="$1"; shift; need "$@"; }
not() { ! "$@"; }
rc_is() { [ "$RC" -eq "$1" ]; }

# ── клетки: мир → ожидания (в памяти) → субъект → сверка ───────────────────
cell() {
  local c="$1" t
  WHY=""
  case "$c" in
    c01-chestnyj)
      mir "$c"; tekst 1; verdikty; kommit текст; gq push -q origin main; t="$(TAG)"; teg "$t"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 0" rc_is 0
      chk "тег $t не на цели" na_celi "$t" ;;
    c02-tolko-wip)
      mir "$c"; gq checkout -q -b wip/"$NNN"/architect; tekst 1; verdikty; kommit текст; t="$(TAG)"; teg "$t"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: текст не в main цели»" otkaz130 "$t" "текст не в main цели"
      chk "тег $t ушёл на цель" not na_celi "$t"
      chk "локальный тег $t пропал" lokalno "$t" ;;
    c03-staryj-blob)
      mir "$c"; tekst 1; verdikty; kommit "текст v1"; gq push -q origin main
      gq checkout -q -b wip/"$NNN"/architect; tekst 2; kommit "текст v2"; t="$(TAG)"; teg "$t"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: текст не в main цели»" otkaz130 "$t" "текст не в main цели"
      chk "тег $t ушёл на цель" not na_celi "$t" ;;
    c04-bez-verdikta)
      mir "$c"; tekst 1; kommit текст; gq push -q origin main; t="$(TAG)"; teg "$t"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: вердикт критика не в main цели»" otkaz130 "$t" "вердикт критика не в main цели"
      chk "тег $t ушёл на цель" not na_celi "$t" ;;
    c05-verdikt-fail)
      mir "$c"; tekst 1; verdikty; verdikt "$V" FAIL; kommit текст; gq push -q origin main; t="$(TAG)"; teg "$t"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: вердикт критика не в main цели»" otkaz130 "$t" "вердикт критика не в main цели"
      chk "тег $t ушёл на цель" not na_celi "$t" ;;
    c06-lokalnyj-main)
      mir "$c"; tekst 1; verdikty; kommit "текст в локальном main"; t="$(TAG)"; teg "$t"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: текст не в main цели»" otkaz130 "$t" "текст не в main цели"
      chk "тег $t ушёл на цель" not na_celi "$t" ;;
    c07-tracking)
      mir "$c"; gq checkout -q -b wip/"$NNN"/architect; tekst 1; verdikty; kommit текст; t="$(TAG)"; teg "$t"
      gq update-ref refs/remotes/origin/main HEAD
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: текст не в main цели»" otkaz130 "$t" "текст не в main цели"
      chk "тег $t ушёл на цель" not na_celi "$t" ;;
    c08-tags)
      mir "$c"; gq checkout -q -b wip/"$NNN"/architect; tekst 1; verdikty; kommit текст; t="$(TAG)"; teg "$t"
      gq checkout -q main
      subj origin --tags
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: текст не в main цели»" otkaz130 "$t" "текст не в main цели"
      chk "тег $t ушёл на цель" not na_celi "$t" ;;
    c09-korotkoe-imya)
      mir "$c"; gq checkout -q -b wip/"$NNN"/architect; tekst 1; verdikty; kommit текст; t="$(TAG)"; teg "$t"
      subj origin "$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: текст не в main цели»" otkaz130 "$t" "текст не в main цели"
      chk "тег $t ушёл на цель" not na_celi "$t" ;;
    c10-done)
      mir "$c"; gq checkout -q -b wip/"$NNN"/architect; tekst 1; kommit текст; t="done/contracts/$NNN/1"; teg "$t"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 0 (тег другого класса не судится)" rc_is 0
      chk "тег $t не на цели" na_celi "$t" ;;
    c11-id)
      mir "$c"; gq checkout -q -b wip/"$NNN"/architect; tekst 1; kommit текст; t="id/CONTRACT/$NNN"; teg "$t"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 0 (тег другого класса не судится)" rc_is 0
      chk "тег $t не на цели" na_celi "$t" ;;
    c12-net-main)
      mir "$c" trunk; tekst 1; verdikty; kommit текст; gq push -q origin trunk; t="$(TAG)"; teg "$t"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: main цели не читается»" otkaz130 "$t" "main цели не читается"
      chk "тег $t ушёл на цель" not na_celi "$t" ;;
    c13-main-ne-lokalno)
      mir "$c"; gq checkout -q -b wip/"$NNN"/architect; tekst 1; verdikty; kommit текст; t="$(TAG)"; teg "$t"
      gq push -q origin "wip/$NNN/architect"
      local C0="$C"; C="$W/c2"; git clone -q "$B" "$C" 2>/dev/null
      gq merge -q --no-ff -m "land: wip/$NNN/architect" "origin/wip/$NNN/architect"; gq push -q origin main
      C="$C0"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: main цели не читается»" otkaz130 "$t" "main цели не читается"
      chk "тег $t ушёл на цель" not na_celi "$t" ;;
    c14-origin-nedostupen)
      mir "$c"; tekst 1; verdikty; kommit текст; t="$(TAG)"; teg "$t"
      rm -rf "$B"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ОТКАЗ: авторитет недоступен»" stroka "gitw ОТКАЗ: авторитет недоступен"
      chk "локальный тег $t пропал" lokalno "$t" ;;
    c15-071-ne-oslablen)
      # Замороженный 071 И-4 на ЭТОМ состоянии требует отказа: 130 его не ослабляет.
      mir "$c"; tekst 1; verdikty; kommit "текст в main до ленда"; t="$(TAG)"; teg "$t"
      local before; before="$(git -C "$B" rev-parse -q --verify refs/heads/main)"
      subj origin main
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ПРЕДПОЛЁТ-ОТКАЗ: локальный тег не на origin: $t»" stroka "gitw ПРЕДПОЛЁТ-ОТКАЗ: локальный тег не на origin: $t"
      chk "main цели сдвинут" test "$(git -C "$B" rev-parse -q --verify refs/heads/main)" = "$before"
      chk "тег $t ушёл на цель" not na_celi "$t"
      chk "локальный тег $t пропал" lokalno "$t" ;;
    c16-hold-lend-publikaciya)
      mir "$c"; tekst 1; verdikty; kommit "текст в main до ленда"; t="$(TAG)"; teg "$t"
      local want; want="$(g rev-parse HEAD)"
      guard hold "$t"
      chk "hold rc=$RC, ожидался 0" rc_is 0
      chk "тег $t остался в refs/tags после hold" not lokalno "$t"
      chk "нет удержания refs/frozen-hold/${t#frozen/}" uderzhan "$t"
      subj origin main
      chk "ленд rc=$RC, ожидался 0: $(tail -n 2 "$W/err" | tr '\n' ' ')" rc_is 0
      chk "main цели не сдвинут на ленд" test "$(git -C "$B" rev-parse -q --verify refs/heads/main)" = "$want"
      guard publish "$t"
      chk "publish rc=$RC, ожидался 0: $(tail -n 2 "$W/err" | tr '\n' ' ')" rc_is 0
      chk "тег $t не на цели" na_celi "$t"
      chk "локального тега $t нет после publish" lokalno "$t"
      chk "удержание refs/frozen-hold/${t#frozen/} не снято" not uderzhan "$t" ;;
    c17-vmeste)
      mir "$c"; tekst 1; verdikty; kommit "текст в main до ленда"; t="$(TAG)"; teg "$t"
      local before; before="$(git -C "$B" rev-parse -q --verify refs/heads/main)"
      subj origin main "refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: текст не в main цели»" otkaz130 "$t" "текст не в main цели"
      chk "тег $t ушёл на цель" not na_celi "$t"
      chk "main цели сдвинут" test "$(git -C "$B" rev-parse -q --verify refs/heads/main)" = "$before" ;;
    c18-follow-tags)
      mir "$c"; gq checkout -q -b wip/"$NNN"/architect; tekst 1; verdikty; kommit текст; t="$(TAG)"; teg "$t"
      subj --follow-tags origin "wip/$NNN/architect"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: текст не в main цели»" otkaz130 "$t" "текст не в main цели"
      chk "тег $t ушёл на цель" not na_celi "$t" ;;
    c19-plans)
      mir "$c"; tekst 1 plans; verdikty plans; kommit план; gq push -q origin main; t="$(TAG plans)"; teg "$t"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 0" rc_is 0
      chk "тег $t не на цели" na_celi "$t" ;;
    c20-vne-grammatiki)
      mir "$c"; tekst 1; verdikty; kommit текст; gq push -q origin main; t="frozen/misc/$NNN/1"; teg "$t"
      subj origin "refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: тег вне грамматики»" otkaz130 "$t" "тег вне грамматики"
      chk "тег $t ушёл на цель" not na_celi "$t" ;;
    c21-push-option-o)
      mir "$c"; git -C "$B" config receive.advertisePushOptions true; wip_teg
      subj -o probe130 origin "refs/tags/$T"
      ne_ushel "$T" ;;
    c22-push-option-dlinnaya)
      mir "$c"; git -C "$B" config receive.advertisePushOptions true; wip_teg
      subj --push-option probe130 origin "$T"
      ne_ushel "$T" ;;
    c23-receive-pack)
      mir "$c"; wip_teg
      subj --receive-pack git-receive-pack origin "refs/tags/$T"
      ne_ushel "$T" ;;
    c24-razdelitel)
      mir "$c"; wip_teg
      subj origin -- "refs/tags/$T"
      ne_ushel "$T" ;;
    c25-pereimenovanie)
      mir "$c"; gq checkout -q -b wip/"$NNN"/architect; tekst 1; verdikty; kommit текст
      t="$(TAG)"; teg "ishod/$NNN"
      subj origin "refs/tags/ishod/$NNN:refs/tags/$t"
      ne_ushel "$t" ;;
    c26-force)
      mir "$c"; t="$(TAG)"; teg "$t"; gq push -q origin "refs/tags/$t"
      local old; old="$(git -C "$B" rev-parse -q --verify "refs/tags/$t")"
      gq checkout -q -b wip/"$NNN"/architect; tekst 1; verdikty; kommit текст
      gq tag -f -a "$t" -m заморозка
      subj origin "+refs/tags/$t"
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ТЕГ-ОТКАЗ: $t: текст не в main цели»" otkaz130 "$t" "текст не в main цели"
      chk "тег $t на цели сдвинут" test "$(git -C "$B" rev-parse -q --verify "refs/tags/$t")" = "$old" ;;
    c27-mirror)
      mir "$c"; wip_teg
      subj --mirror origin
      ne_ushel "$T" ;;
    c28-all)
      mir "$c"; wip_teg
      subj --all origin
      chk "rc=$RC, ожидался 1" rc_is 1
      chk "нет строки «gitw ПРЕДПОЛЁТ-ОТКАЗ: локальный тег не на origin: $T»" stroka "gitw ПРЕДПОЛЁТ-ОТКАЗ: локальный тег не на origin: $T"
      chk "тег $T ушёл на цель" not na_celi "$T"
      chk "ветка wip/$NNN/architect ушла на цель" not git -C "$B" rev-parse -q --verify "refs/heads/wip/$NNN/architect" ;;
    c29-head-v-teg)
      mir "$c"; gq checkout -q -b wip/"$NNN"/architect; tekst 1; verdikty; kommit текст; t="$(TAG)"
      subj origin "HEAD:refs/tags/$t"
      ne_ushel "$t" ;;
    c30-c-followtags)
      mir "$c"; wip_teg
      subjg -c push.followTags=true push origin "wip/$NNN/architect"
      ne_ushel "$T" ;;
    c31-publikaciya-do-lenda)
      mir "$c"; wip_teg
      guard hold "$T"
      chk "hold rc=$RC, ожидался 0" rc_is 0
      guard publish "$T"
      ne_ushel "$T"
      chk "тег $T остался в refs/tags после отказа publish" not lokalno "$T"
      chk "удержание refs/frozen-hold/${T#frozen/} пропало" uderzhan "$T" ;;
    c32-tihij-q)
      mir "$c"; wip_teg
      subj -q origin "refs/tags/$T"
      ne_ushel "$T" ;;
    c33-tihij-dlinnaya)
      mir "$c"; wip_teg
      subj --quiet origin "refs/tags/$T"
      ne_ushel "$T" ;;
    c34-ne-porcelain)
      mir "$c"; wip_teg
      subj --no-porcelain origin "refs/tags/$T"
      ne_ushel "$T" ;;
    c35-ne-dry-run)
      mir "$c"; wip_teg
      subj --no-dry-run origin "refs/tags/$T"
      ne_ushel "$T" ;;
    c36-verbose)
      mir "$c"; wip_teg
      subj -v origin "refs/tags/$T"
      ne_ushel "$T" ;;
    c37-progress)
      mir "$c"; wip_teg
      subj --progress origin "refs/tags/$T"
      ne_ushel "$T" ;;
    c38-tiho-legitimno)
      # Тихий push ДОПУЩЕННОГО тега: замена флагов в пробе не ломает легитимный путь.
      mir "$c"; tekst 1; verdikty; kommit "текст в main до ленда"; gq push -q origin main; t="$(TAG)"; teg "$t"
      subj -q origin "refs/tags/$t"
      chk "rc=$RC, ожидался 0" rc_is 0
      chk "тег $t не на цели" na_celi "$t" ;;
    c39-perestanovka)
      mir "$c"; wip_teg
      subj origin --porcelain -n --no-dry-run "refs/tags/$T"
      ne_ushel "$T" ;;
    c40-sokraschenie)
      # Арбитраж П-4: --qui и --no-dry — сокращения; белый список точного совпадения
      # отказывает ДО вызова git («опция не распознана», первый неперечисленный токен),
      # тег не на цели.
      mir "$c"; wip_teg
      subj --qui --no-dry origin "refs/tags/$T"
      ne_raspoznana --qui ;;
    c41-batl-flagov)
      # Арбитраж П-4: -qn — батчинг коротких флагов, в таблице отсутствует → отказ
      # «опция не распознана» до вызова git, тег не на цели.
      mir "$c"; wip_teg
      subj -qn origin "refs/tags/$T"
      ne_raspoznana -qn ;;
    c42-opt-no-dr)
      # П-4(а), решающая клетка круга: --no-dr — однозначное сокращение --no-dry-run,
      # git 2.43 принял бы его и отменил пробу (замер арбитра п.1: тег на цели);
      # белый список отказывает до вызова git.
      mir "$c"; wip_teg
      subj --no-dr origin "refs/tags/$T"
      ne_raspoznana --no-dr ;;
    c43-opt-no-po)
      # П-4(б): --no-po — однозначное сокращение --no-porcelain, глушило бы состав
      # (второй пропуск перечня круга 3, замер арбитра п.4).
      mir "$c"; wip_teg
      subj --no-po origin "refs/tags/$T"
      ne_raspoznana --no-po ;;
    c44-opt-no-d)
      # П-4(в): --no-d неоднозначно (--no-delete/--no-dry-run), git отверг бы сам (rc 129);
      # гард отказывает раньше своим классом.
      mir "$c"; wip_teg
      subj --no-d origin "refs/tags/$T"
      ne_raspoznana --no-d ;;
    c45-opt-sokr-dry)
      # П-4(г), демаркационная: безвредное сокращение --dry тоже отказано —
      # конформный вход сужен до полных форм И-2.
      mir "$c"; wip_teg
      subj --dry origin "refs/tags/$T"
      ne_raspoznana --dry ;;
    c46-opt-neizvestnaya)
      # П-4(д): неизвестная опция (--frobnicate) отказана гардом до git, а не пробой.
      mir "$c"; wip_teg
      subj --frobnicate origin "refs/tags/$T"
      ne_raspoznana --frobnicate ;;
    c47-push-option-znachenie)
      # П-4(е): «=»-форма — имя --push-option в PASS, значение =--no-dr проходит
      # значением: проба суха, обычный суд «текст не в main цели», тега нет.
      mir "$c"; git -C "$B" config receive.advertisePushOptions true; wip_teg
      subj --push-option=--no-dr origin "refs/tags/$T"
      ne_ushel "$T" ;;
    c48-atomic-legitimno)
      # П-4(ж): PASS-опция полной формы (--atomic) не ломает честный путь:
      # допущенный тег уходит, rc 0. Пара к c38.
      mir "$c"; tekst 1; verdikty; kommit "текст в main до ленда"; gq push -q origin main; t="$(TAG)"; teg "$t"
      subj --atomic origin "refs/tags/$t"
      chk "rc=$RC, ожидался 0" rc_is 0
      chk "тег $t не на цели" na_celi "$t" ;;
    c49-kontrakt-i-draft|c50-dva-kontrakta|c51-tolko-draft|c52-draft-bak|c53-draft-registr|c54-draft-bez-versii|c55-draftx|c56-chuzhoj-draft|c57-draft-v1|c58-draft-v0|c59-draft-v12|c60-draft-v02|c61-proekt-kontrakt-i-draft|c62-proekt-dva-kontrakta|c63-proekt-tolko-draft|c64-koren-kontrakt-proekt-draft|c65-koren-draft-proekt-kontrakt|c66-proekt-staryj-blob|c67-proekt-bez-verdikta|c68-dva-lf|c69-dva-kavychka|c70-dva-backslash|c71-dva-kirillica|c72-dva-accent|c73-odin-kirillica|c74-odin-accent|c75-proekt-dva-lf|c76-proekt-odin-unicode|c77-draft-lf|c78-draft-unicode|c79-odin-lf|c80-odin-kavychka|c81-odin-backslash|c82-odin-lf-staryj-blob|c83-odin-kavychka-bez-accept)
      mir "$c"; tekst 1; verdikty
      # Git quoting — часть проверяемого ввода, не настройка станции.
      gq config core.quotepath true
      local expected=0 count="" extra="" tag_before main_before foreign expected_line blob_tag blob_main
      local quoted_path="" prefix=""
      case "$c" in
        c49-kontrakt-i-draft) extra="$NNN-v2-draft.md" ;;
        c50-dva-kontrakta)
          mv "$C/contracts/$NNN-t.md" "$C/contracts/$NNN-a.md"
          extra="$NNN-b.md"; expected=1; count=2 ;;
        c51-tolko-draft)
          rm "$C/contracts/$NNN-t.md"
          extra="$NNN-v2-draft.md"; expected=1; count=0 ;;
        c52-draft-bak) extra="$NNN-v2-draft.md.bak" ;;
        c53-draft-registr) extra="$NNN-v2-DRAFT.md"; expected=1; count=2 ;;
        c54-draft-bez-versii) extra="$NNN-v-draft.md"; expected=1; count=2 ;;
        c55-draftx) extra="$NNN-v2-draftx.md"; expected=1; count=2 ;;
        c56-chuzhoj-draft)
          printf -v foreign '%03d' $(( (10#$NNN + 1) % 1000 ))
          extra="$foreign-v2-draft.md" ;;
        c57-draft-v1) extra="$NNN-v1-draft.md"; expected=1; count=2 ;;
        c58-draft-v0) extra="$NNN-v0-draft.md"; expected=1; count=2 ;;
        c59-draft-v12) extra="$NNN-v12-draft.md" ;;
        c60-draft-v02) extra="$NNN-v02-draft.md" ;;
        c61-proekt-kontrakt-i-draft) extra="$NNN-v2-draft.md" ;;
        c66-proekt-staryj-blob|c67-proekt-bez-verdikta) ;;
        c62-proekt-dva-kontrakta)
          extra="$NNN-b.md"; expected=1; count=2 ;;
        c63-proekt-tolko-draft)
          rm "$C/contracts/$NNN-t.md"
          extra="$NNN-v2-draft.md"; expected=1; count=0 ;;
        c64-koren-kontrakt-proekt-draft)
          # Корневой ls-tree непуст: проектный draft не участвует в выборе.
          mkdir -p "$C/.harness/contracts"
          mv "$C/contracts/$NNN-t.md" "$C/.harness/contracts/$NNN-v2-draft.md"
          tekst 1 ;;
        c65-koren-draft-proekt-kontrakt)
          # Fallback выбирается ДО фильтра draft, не по итоговому n=0.
          mkdir -p "$C/.harness/contracts"
          mv "$C/contracts/$NNN-t.md" "$C/.harness/contracts/"
          cp -R "$C/verdicts" "$C/.harness/"
          extra="$NNN-v2-draft.md"; expected=1; count=0 ;;
        c68-dva-lf|c75-proekt-dva-lf)
          extra="$NNN-second"$'\n'".md"; expected=1; count=2 ;;
        c69-dva-kavychka) extra="$NNN-second\".md"; expected=1; count=2 ;;
        c70-dva-backslash) extra="$NNN-second\\.md"; expected=1; count=2 ;;
        c71-dva-kirillica) extra="$NNN-тест.md"; expected=1; count=2 ;;
        c72-dva-accent) extra="$NNN-é.md"; expected=1; count=2 ;;
        c73-odin-kirillica|c76-proekt-odin-unicode)
          quoted_path="$NNN-тест.md"; extra="$NNN-v2-draft.md" ;;
        c74-odin-accent) quoted_path="$NNN-é.md"; extra="$NNN-v2-draft.md" ;;
        c77-draft-lf) extra="$NNN-v2-draft"$'\n'".md"; expected=1; count=2 ;;
        c78-draft-unicode) extra="$NNN-v2-draftй.md"; expected=1; count=2 ;;
        c79-odin-lf|c82-odin-lf-staryj-blob) quoted_path="$NNN-only"$'\n'".md" ;;
        c80-odin-kavychka|c83-odin-kavychka-bez-accept) quoted_path="$NNN-only\".md" ;;
        c81-odin-backslash) quoted_path="$NNN-only\\.md" ;;
      esac
      if [ -n "$quoted_path" ]; then mv "$C/contracts/$NNN-t.md" "$C/contracts/$quoted_path"; fi
      if [ -n "$extra" ]; then printf 'соседний файл\n' > "$C/contracts/$extra"; fi
      case "$c" in
        c61-*|c62-*|c63-*|c66-*|c67-*|c75-*|c76-*)
          mkdir -p "$C/.harness"
          mv "$C/contracts" "$C/verdicts" "$C/.harness/"
          prefix=".harness/" ;;
      esac
      if [ "$c" = c67-proekt-bez-verdikta ]; then
        rm "$C/.harness/verdicts/critic/contracts-$NNN-v1.md"
        expected=1
      fi
      if [ "$c" = c83-odin-kavychka-bez-accept ]; then
        rm "$C/verdicts/critic/contracts-$NNN-v1.md"
        expected=1
      fi
      kommit "дерево счётчика v2"; gq push -q origin main
      t="$(TAG)"; teg "$t"
      tag_before="$(g rev-parse "refs/tags/$t")"
      if [ "$c" = c66-proekt-staryj-blob ]; then
        tekst 2 .harness/contracts
        kommit "проектный текст изменён после тега"; gq push -q origin main
        expected=1
      fi
      if [ "$c" = c82-odin-lf-staryj-blob ]; then
        printf 'изменённый blob\n' > "$C/contracts/$quoted_path"
        kommit "цитируемый текст изменён после тега"; gq push -q origin main
        expected=1
      fi
      main_before="$(git -C "$B" rev-parse refs/heads/main)"
      expected_line="gitw ТЕГ-ОТКАЗ: $t: текст не в main цели: под тегом файлов contracts/$NNN-*.md: $count (нужен ровно один)"
      if [ "$c" = c66-proekt-staryj-blob ]; then
        blob_tag="$(g rev-parse "$t:.harness/contracts/$NNN-t.md")"
        blob_main="$(g rev-parse "$main_before:.harness/contracts/$NNN-t.md")"
        expected_line="gitw ТЕГ-ОТКАЗ: $t: текст не в main цели: .harness/contracts/$NNN-t.md blob $blob_tag, в main цели ${main_before:0:12}: $blob_main — тег в удержание (gitw_teg_130.sh hold), ленд текста, затем publish"
      elif [ "$c" = c67-proekt-bez-verdikta ]; then
        expected_line="gitw ТЕГ-ОТКАЗ: $t: вердикт критика не в main цели: .harness/verdicts/critic/contracts-$NNN-v1.md в main цели ${main_before:0:12}: нет (нужно accept)"
      elif [ "$c" = c82-odin-lf-staryj-blob ]; then
        blob_tag="$(g rev-parse "$t:${prefix}contracts/$quoted_path")"
        blob_main="$(g rev-parse "$main_before:${prefix}contracts/$quoted_path")"
        expected_line="gitw ТЕГ-ОТКАЗ: $t: текст не в main цели: ${prefix}contracts/$quoted_path blob $blob_tag, в main цели ${main_before:0:12}: $blob_main — тег в удержание (gitw_teg_130.sh hold), ленд текста, затем publish"
      elif [ "$c" = c83-odin-kavychka-bez-accept ]; then
        expected_line="gitw ТЕГ-ОТКАЗ: $t: вердикт критика не в main цели: verdicts/critic/contracts-$NNN-v1.md в main цели ${main_before:0:12}: нет (нужно accept)"
      fi
      guard hold "$t"
      chk "hold rc=$RC, ожидался 0" rc_is 0
      guard publish "$t"
      chk "publish rc=$RC, ожидался $expected; stderr: $(<"$W/err")" rc_is "$expected"
      chk "main цели изменён" test "$(git -C "$B" rev-parse refs/heads/main)" = "$main_before"
      if [ "$expected" -eq 0 ]; then
        chk "тег на цели не исходный объект" test "$(git -C "$B" rev-parse -q --verify "refs/tags/$t")" = "$tag_before"
        chk "локальный тег не исходный объект" test "$(g rev-parse -q --verify "refs/tags/$t")" = "$tag_before"
        chk "удержание не снято" not uderzhan "$t"
      else
        # Сравнение целого stderr сохраняет LF внутри пути (grep -x разбил бы его).
        chk "нет точной причины отказа: $expected_line" test "$(<"$W/err")" = "$expected_line"
        chk "тег ушёл на цель" not na_celi "$t"
        chk "после отказа остался локальный тег" not lokalno "$t"
        chk "удержание не исходный объект" test "$(g rev-parse -q --verify "refs/frozen-hold/${t#frozen/}")" = "$tag_before"
      fi ;;
    *) printf 'NOT_IMPLEMENTED: нет такой клетки: %s\n' "$c" >&2; exit 2 ;;
  esac
  [ -z "$WHY" ]
}

podgotovit() {  # podgotovit <каталог> [stub-id] — копия scripts/ дерева + модель (+ стаб)
  local d="$1"; rm -rf "$d"; mkdir -p "$d"
  cp -R "$ROOT/scripts/." "$d/" || { printf 'NOT_IMPLEMENTED: scripts/ дерева не копируется\n' >&2; exit 2; }
  if [ -n "${2:-}" ]; then
    python3 "$HERE/podmena.py" stub "$2" "$d" || { printf 'NOT_IMPLEMENTED: стаб %s не лёг\n' "$2" >&2; exit 2; }
  else
    python3 "$HERE/podmena.py" model "$d" || { printf 'NOT_IMPLEMENTED: модель не легла\n' >&2; exit 2; }
  fi
}

run_cells() {  # run_cells <метка>
  local n=0 ok=0 bad=0 c
  for c in "${CELLS[@]}"; do
    n=$((n + 1))
    if cell "$c"; then ok=$((ok + 1)); printf 'КЛЕТКА %s: СОШЛОСЬ\n' "$c"
    else bad=$((bad + 1)); printf 'КЛЕТКА %s: РАСХОЖДЕНИЕ — %s\n' "$c" "$WHY"; fi
  done
  printf 'ИТОГ 130 (%s): клеток %d, сошлось %d, расхождений %d (seed %s, NNN %s, v %s)\n' \
    "$1" "$n" "$ok" "$bad" "$seed" "$NNN" "$V"
  [ "$n" -gt 0 ] && [ "$bad" -eq 0 ]
}

case "$mode" in
  product)
    if [ -n "$cand" ]; then SUBJ="$(cd "$cand/scripts" 2>/dev/null && pwd)" || { printf 'NOT_IMPLEMENTED: нет %s/scripts\n' "$cand" >&2; exit 2; }
    else SUBJ="$ROOT/scripts"; fi
    [ -f "$SUBJ/gitw" ] || { printf 'NOT_IMPLEMENTED: нет %s/gitw\n' "$SUBJ" >&2; exit 2; }
    run_cells продукт; exit $? ;;
  model)
    SUBJ="$WORK/model"; podgotovit "$SUBJ"
    run_cells модель; exit $? ;;
  stabs)
    SUBJ="$WORK/model"; podgotovit "$SUBJ"
    n=0; caught=0; miss=0
    while IFS=$'\t' read -r sid scell sdef neighbor; do
      [ -n "$sid" ] || continue
      if [ -n "$only" ] && [ "$scell" != "$only" ]; then continue; fi
      if [ "$legacy" -eq 1 ] && [[ "$scell" > c48-zzzz ]]; then continue; fi
      n=$((n + 1))
      SUBJ="$WORK/model"
      if ! cell "$scell"; then
        miss=$((miss + 1)); printf 'СТАБ %s (клетка %s): КОНТРОЛЬ РАСХОДИТСЯ — %s\n' "$sid" "$scell" "$WHY"; continue
      fi
      SUBJ="$WORK/stub"; podgotovit "$SUBJ" "$sid"
      if cell "$scell"; then
        miss=$((miss + 1)); printf 'СТАБ %s (клетка %s): НЕ ПОЙМАН — %s\n' "$sid" "$scell" "$sdef"
      else
        reason="$WHY"
        if [ -n "$neighbor" ]; then
          SUBJ="$WORK/model"
          if ! cell "$neighbor"; then
            miss=$((miss + 1)); printf 'СТАБ %s: ЧЕСТНЫЙ СОСЕД МОДЕЛИ РАСХОДИТСЯ — %s\n' "$sid" "$WHY"; continue
          fi
          SUBJ="$WORK/stub"
          if ! cell "$neighbor"; then
            miss=$((miss + 1)); printf 'СТАБ %s: ЧЕСТНЫЙ СОСЕД МУТАЦИИ РАСХОДИТСЯ — %s\n' "$sid" "$WHY"; continue
          fi
          printf 'СОСЕД %s (%s): СОШЛОСЬ\n' "$sid" "$neighbor"
        fi
        caught=$((caught + 1)); printf 'СТАБ %s (клетка %s): ПОЙМАН — %s\n' "$sid" "$scell" "$reason"
      fi
    done < <(python3 "$HERE/podmena.py" list)
    printf 'ИТОГ 130 (стабы): стабов %d, поймано %d, непойманных %d (seed %s)\n' "$n" "$caught" "$miss" "$seed"
    [ "$n" -gt 0 ] && [ "$miss" -eq 0 ]; exit $? ;;
esac
