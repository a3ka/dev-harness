#!/usr/bin/env bash
# 083-БАТАРЕЯ — CI-А: параллельные lane из генератора шагов + инкрементальные
# проверки истории (контракт 083; круг 3 — правка по арбитражу 083-krug2:
# П1-а клетка Г8 «генерация, не сверка» (write-режим генератора как функция
# реестра), П1-б клетка Г9 «исполнение lane-шага, не упоминание» (живой прогон
# извлечённой run:-команды), П2 — в timing_083.sh, см. отдельный скрипт;
# расширение по вердиктам reviewer/adversary 083 круг 1, С-1: ветвь (в′) И-6
# у check_zones/check_ids/check_protected и этикет кеша Г10 с PR-save).
# Дом семьи — fixtures/ci_gen_083/ (probe-only 034: предмет — ГЕНЕРАТОР
# scripts/gen_ci_steps.sh + реестр registry/ci-steps.tsv + блоки ci.yml,
# ИСПОЛНЕНИЕ lane scripts/run_ci_lane.sh И режим --incr ЧЕТЫРЁХ исторических
# чеков через scripts/lib_incr.sh; барьерного ключа scripts/check_ci_gen.sh
# НЕТ и не появится), раннер — fixtures/_krasnye_083.sh. До-заморозочный
# носитель закоммичен АРХИТЕКТОРОМ (прецеденты 058/070/072/078/080).
#
# СТРУКТУРА (две части):
#   Часть Г — генератор+исполнение: честные клетки Г0-Г10 (КРАСНЫ до
#     реализации, зеленеют вместе с предметом) + стаб-клетки Г-С1..Г-С11
#     (toy-входы, ЗЕЛЁНЫ всегда: оракул батареи — собственный парсер блока
#     и шагов — различает обман на входе, где дефект наблюдаем). Г2 дополнительно
#     доказывает, что блок ЖИВЁТ ВНУТРИ джобы ci как её matrix (структурно:
#     strategy/matrix, маркеры в теле джобы, ровно один lane-шаг через
#     matrix.keys, последовательные npm-шаги отсутствуют); Г6 сравнивает
#     ключи КАЖДОГО шарда блок↔реестр поключево; Г7 РЕАЛЬНО ИСПОЛНЯЕТ
#     run_ci_lane.sh на toy-реестре (порядок, fail-fast именем ключа,
#     неизвестный ключ — именованный отказ); Г8 (арбитраж 083-krug2 П1-а)
#     доказывает ГЕНЕРАЦИЮ write-режимом: пустые блоки toy → --write →
#     записанное судится оракулом батареи (K/покрытие/баланс/шарды),
#     дифференциал по изменённому реестру обязан менять блок, неизменённая
#     копия обязана оставаться rc 0 (ловушка арность-заглушки); Г9
#     (арбитраж 083-krug2 П1-б) ИСПОЛНЯЕТ lane-шаг из ci.yml: run:-значение
#     единственного lane-шага (однострочный скаляр, иначе именованное
#     красное), токен '${{ matrix.keys }}' → 'k2 k4 k6', живой прогон из
#     toy L7, зелёное = rc 0 И журнал k2 k4 k6 по порядку (echo-имитация
#     даёт пустой журнал — различимость по исполнению, не по тексту); Г10
#     судит этикет кеша §Зоны в теле джобы ci по событию, чеку и lane —
#     Г10-restore/<c> (restore ДО lane на push И pull_request, restore-keys),
#     Г10-push/<c> и Г10-pr/<c> (save ПОСЛЕ lane; на pull_request — PR-scoped
#     ключ ci-incr-<c>-pr-<N>-<SHA>; if: вычисляется по ключам каждой lane
#     JOBS-блока — save активен в каждой lane, несущей ключ check:<c>, и ни в
#     одной иной): сохранение только на push красно в Г10-pr, save во всех
#     lane — в Г10-push и Г10-pr.
#   Часть И — инкрементальность: И0/И0б (живое дерево, 4 чека, гость: КРАСНА
#     до реализации; И0б — непустое окно HEAD~1..HEAD: маркер с ИСТИННЫМ
#     числом коммитов + перезапись кеша), И1 позитивный контроль (полный
#     режим check_charter на toy — ЗЕЛЁН до и после), И2-И5 честные
#     window-клетки на charter-toy, И6-И14 — ТАКИЕ ЖЕ window-клетки для
#     check_zones/check_ids/check_protected (валидность toy полным режимом
#     + нарушение ниже базы зелёно + нарушение в окне красно): noop-ветка
#     --incr («маркер и rc 0») ловится клеткой «нарушение в окне», молча
#     полный прогон — клеткой «нарушение ниже базы». Ветвь (в′) И-6 — у ВСЕХ
#     четырёх чеков одним кодом входов (side_line_sha/FS4/input_class):
#     charter И4-3/<класс>, И4-4/<класс>; остальные три — И4-3/<чек>/<класс>,
#     И4-4/<чек>/<класс> + И-чист/<чек> (полный режим чистого мира зелёный —
#     позитивный контроль входа И4-4). И4-5 / И4-5/<чек> — ветвь (б) И-6 на
#     CI-ФОРМЕ пути кеша §Зоны (`tmp/ci-incr/<c>.sha` от корня свежего
#     чекаута, где каталога tmp/ci-incr НЕТ — restore промахнулся/кеша нет),
#     у ВСЕХ четырёх чеков: кеш отсутствует → полный прогон с маркером →
#     зелёный → кеш-файл ЗАПИСАН ровно «HEAD\n» (живой дефект 2026-10-06:
#     actions/cache/save «Path Validation Error» в каждом прогоне PR #36 —
#     PR-кеш не сеялся ни разу, А3 мерил только холодные прогоны). Стаб-пак
#     С1-С6 против мини-референса окна, носитель В БАТАРЕЕ, не субъект.
#     И15 — сдвиг HEAD между incr_parse и incr_finish (батарея коммитит late
#     между ними в toy библиотеки): кеш == HEAD старта, следующий прогон
#     судит late — по ветвям (а)/(б)/(в′) одной клеткой, причина по ветвям.
#
# Привязки обманных стабов к входам (Н-39 — живут ЗДЕСЬ, в коде батареи,
# НЕ в прозе контракта):
#   Г-С1 «генератор не параллелит» (весь блок — ОДНА lane со всеми ключами)
#        — наблюдаем на входе «include-блок ci.yml»: оракул даёт
#        «lane-число 1 < 6»; на конформном блоке (7 lane) — «ок».
#   Г-С2 «генератор теряет шаг» (в блоке нет ключа k7) — наблюдаем на том же
#        входе покрытием: «ключ k7 не покрыт»; на конформном — «покрытие
#        полное».
#   Г-С3..Г-С11 — обманные варианты toy-джобы ci (mk_cache_workflow) против
#        оракула этикета Г10; вход — «событие × свойство» Г10 на toy-matrix
#        JOBS-блока (cw_lanes: lane-владельцы t1..t4 — по чеку, токен в разных
#        позициях ключей; t5 — чужие ключи; блок coll — ещё t6 с ключами-
#        надстройками check:<c>-… всех 4 чеков, как l6 с check:zones-call-budget);
#        на конформных toy-этикетах все 12 свойств зелёны (Г-С-контроль —
#        точная токенная форма генератора contains(format(' {0} ',
#        matrix.keys), ' check:<c> ') на блоке coll, PR-save — событием первым
#        и ключом в ином регистре; Г-С-контроль/lane — подстрочная
#        contains(matrix.keys, 'check:<c>') на блоке без t6):
#   Г-С3 «save только на push» (Б-1 круга 1) — наблюдаем на событии
#        pull_request: Г10-pr красна у 4 чеков; на push и в restore честен.
#   Г-С4 «save на pull_request без PR-scoped ключа» (один save под lane-
#        условием без события, ключ ci-incr-<c>-<SHA>) — наблюдаем ключом на
#        pull_request: Г10-pr красна; на push честен (тот же ключ верен).
#   Г-С5 «restore только на push» — наблюдаем на pull_request в Г10-restore;
#        save-свойства честны.
#   Г-С6 «restore без restore-keys» (новый sha не находит ничего — вечно
#        холодный) — наблюдаем в Г10-restore; save-свойства честны.
#   Г-С7 «save до lane-шага» (сохраняет восстановленное, не засуженное) —
#        наблюдаем порядком в Г10-push и Г10-pr; restore честен.
#   Г-С8 «save чека под contains ключа ЧУЖОГО чека» (push-save <c> под
#        ' check:<следующий чек CACHE_CHECKS> ') — наблюдаем на push: save
#        активен в lane чужого чека и не активен в lane-владельце <c>;
#        Г10-push красна у 4 чеков, pr и restore честны.
#   Г-С9 «lane-условие save с перепутанным событием» (push-ключ под
#        == 'pull_request', PR-ключ под == 'push') — наблюдаем в Г10-push и
#        Г10-pr; restore честен. Оракул, не судящий событие, здесь зелен.
#   Г-С10 «save во всех lane» (Б-1 круга 2: условие save только на событие —
#        форма ci.yml main до правки) — наблюдаем в Г10-push и Г10-pr: save
#        активен в lane без ключа чека; restore честен. Оракул без
#        исключительности lane здесь зелен — пропуск.
#   Г-С11 «save под подстрочным contains» (contains(matrix.keys,
#        'check:<c>') — форма c419a22) — наблюдаем на блоке coll: save активен
#        и в t6 (ключ-надстройка check:<c>-…), Г10-push и Г10-pr красны; на
#        блоке без t6 тот же текст if: честен (Г-С-контроль/lane — диффпара:
#        вердикт следует принадлежности lane, не форме условия). Оракул,
#        читающий contains как точный токен, здесь зелен — пропуск.
#   С1 «молча деградирует до полного» (игнорирует base, судит всю историю)
#        — наблюдаем на входе И2 (нарушение НИЖЕ базы): честное окно rc 0,
#        стаб rc 1.
#   С2 «молча ничего не судит» (маркер с верным N, судит пусто) — наблюдаем
#        на входе И3 (нарушение В окне): честное rc 1, стаб rc 0.
#   С3 «принимает поддельный кеш» (sha-не-предок принят как база окна) —
#        наблюдаем на входе И4-3/объект (v+1 в′): честный громкий полный
#        прогон судит всю историю → rc 1 (c2), стаб судит окно от чужой базы
#        → rc 0.
#   С4 «не пишет кеш» (зелёный прогон не обновляет кеш) — наблюдаем
#        на входе И2-повтор: окно снова судится (N>0), честное — 0 коммитов.
#   С5 «(в′) только на отсутствующем объекте» (обход критика contracts-083-v2:
#        merge-base --is-ancestor rc 128 → громкий полный прогон, rc 1 «коммит
#        есть, не предок» → прежний отказ) — наблюдаем на входе И4-4/линия
#        (push-запись main у отстающей ветки, объект в toy ЕСТЬ): честный
#        полный прогон rc 0 + кеш=HEAD, стаб — отказ rc 1, кеш не тронут; на
#        входе И4-4/объект (объекта нет) стаб ведёт себя честно (диффпроба).
#   С6 «пишет кеш только в СУЩЕСТВУЮЩИЙ каталог» (судит как честный, запись
#        без каталога — молчаливый no-op; живой дефект incr_finish
#        lib_incr.sh: mktemp "<кеш>.tmp.XXXXXX" || return 0) — наблюдаем на
#        входе И4-5 (кеш-файла и его каталога НЕТ, чистый toy): честный
#        полный прогон rc 0 + кеш-файл == HEAD, стаб rc 0 без кеш-файла; на
#        входе «каталог есть, кеш-файла нет» стаб ведёт себя честно (диффпроба).
#   И15-стаб «finish пишет HEAD конца» (incr_finish перечитывает HEAD — форма
#        lib_incr.sh до c419a22; у aab55cc — в ветвях (б)/(в′)) — наблюдаем на
#        входе И15 (late между incr_parse и incr_finish) в каждой ветви: стаб
#        пишет кеш == late, честный — HEAD старта. Носитель — подмена
#        incr_finish в драйвере И15 поверх incr_parse субъекта; «стаб пойман»
#        (rc 0 и кеш == late — его дефект, не иной) — условие зелени И15.
#
# Демаркация контрпримеров (правило 041/019): конформная toy-история каждого
# чека — коммиты, допустимые грамматикой предмета ЭТОГО чека; КРАСНЫЙ вход —
# нарушение именно предметной грамматики (charter: модификация AGENTS.md без
# РАЗРЕШИЛ-ВЛАДЕЛЕЦ; zones: коммит в диапазоне заморозки вне ЗОНА-строк;
# ids: номер артефакта без тега выдачи; protected: исчезновение существовавшего
# защищённого файла). Валидность каждого toy ДОКАЗАНА живым прогоном полного
# режима текущих чеков (клетки И1/И6/И9/И12) — вход конформен и красен ДО
# реализации предмета; чистых миров — И5 (charter) и И-чист (три чека): полный
# режим зелёный. Валидный контрпример против «инкрементальность не
# ослабляет» = расхождение композиции окон с полным прогоном на КОНФОРМНОЙ
# истории, а не вход вне грамматики чека.
#
# И0/И0б пишут tmp внутри судимого корня (норма самих чеков: mktemp $ROOT/tmp)
# — прогонять на корне, где запись законна (чистый клон/чекаут судьи);
# check_zones дополнительно требует тегов frozen/* в клоне (fetch --tags).
#
# Прогон: bash red_ci_a_083.sh [корень]
#   bash red_ci_a_083.sh <корень> --lane-env-only — только живые клетки Г11
#     (адресный прогон мутантов раннера из fixtures/_krasnye_083.sh).
#   rc 0 — все клетки зелёные (после реализации предмета);
#   rc 1 — есть красные (до реализации: Г0-Г10, И0, И0б, И2-И5, И7-И8,
#          И10-И11, И13-И14, И4-3/И4-4 трёх чеков, И4-5 четырёх чеков и И15
#          красны по умыслу, стаб-пак и И1/И6/И9/И12/И-чист зелёны).
# Печать никогда не говорит PASS — только счёт ok/FAIL по клеткам (rc — истина).
set -uo pipefail
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
ROOT="${1:-$(cd "$HERE/../.." && pwd -P)}"
case "$ROOT" in
  /*) ;;
  *) ROOT="$PWD/$ROOT" ;;
esac
ROOT="$(cd "$ROOT" 2>/dev/null && pwd -P)" || { printf '083-батарея ОТКАЗ: корень %s не каталог\n' "$ROOT" >&2; exit 1; }

die() { printf '083-батарея ОТКАЗ: %s\n' "$*" >&2; exit 1; }
command -v git >/dev/null 2>&1 || die "нет git"
command -v timeout >/dev/null 2>&1 || die "нет timeout"
command -v jq >/dev/null 2>&1 || die "нет jq (Г4 сверяет package.json)"
command -v cmp >/dev/null 2>&1 || die "нет cmp (И4-5/И-С6 сверяют кеш-файл побайтово)"

SCRATCH="${CI083_SCRATCH:-}"
if [ -z "$SCRATCH" ]; then
  SCRATCH="$(mktemp -d "${TMPDIR:-/tmp}/ci-a-083.XXXXXX")" || die "mktemp отказал"
  OWN_SCRATCH=1
else
  mkdir -p "$SCRATCH" || die "не смог создать $SCRATCH"
  OWN_SCRATCH=0
fi
[ "$OWN_SCRATCH" = 1 ] && trap 'rm -rf "$SCRATCH"' EXIT

oks=0; fails=0
ok()  { oks=$((oks+1));  printf '  ok   %s\n' "$*" >&2; }
bad() { fails=$((fails+1)); printf '  FAIL %s\n' "$*" >&2; }


# Г11: наблюдаем событие ВНУТРИ команд реального lane-раннера субъекта.
# Оракул — литеральные значения в памяти ДО вызова; toy-команды не содержат
# имён классов в поле команды, поэтому подмена key→command различима.
# Три снимающих класса и пять сохраняющих ключей (включая оба настоящих
# уставных имени и doc-соседа) исполняются ОДНИМ lane; семейный класс наблюдаем
# на двух разных основах имени. Запуск без события — позитивный контроль;
# exit 127 проверяет оба плеча fail-fast. Н-39: точные профили восьми мутантов
# заданы КОДОМ fixtures/_krasnye_083.sh; прочих красных быть не должно.
lane_env11() {
  local d="$SCRATCH/lane11" key want got out rc mode i failkey
  local -a keys=(probe-family-selftest check:document drill:contract-change
    check:charter check:contract-frozen check:foo-selftest drill:other
    check:documentation other-family-selftest)
  local -a pr=(unset unset unset pull_request pull_request pull_request pull_request
    pull_request unset)
  if [ ! -f "$ROOT/scripts/run_ci_lane.sh" ]; then
    bad "Г11 — предмет отсутствует: нет lane-исполнителя"
    return
  fi
  mkdir -p "$d/scripts" "$d/registry" || die "Г11: не смог создать toy"
  cp "$ROOT/scripts/run_ci_lane.sh" "$d/scripts/run_ci_lane.sh" || die "Г11: не смог скопировать раннер"
  {
    printf '%s\n' '#!/usr/bin/env bash'
    declare -p keys
    printf '%s\n' 'keys+=(next)' \
      'printf "083-event:%s:%s\n" "${keys[$1]}" "${GITHUB_EVENT_NAME-unset}"'
  } | tee "$d/scripts/event_probe.sh" >/dev/null
  printf '%s\n' '#!/usr/bin/env bash' 'exit 127' \
    | tee "$d/scripts/fail127.sh" >/dev/null
  {
    printf 'lanes\t6\n'
    i=0
    for key in "${keys[@]}" next; do
      printf 'step\t%s\t1\tbash scripts/event_probe.sh %s\n' "$key" "$i"
      i=$((i+1))
    done
    for key in fail-family-selftest fail-real; do
      printf 'step\t%s\t1\tbash scripts/fail127.sh\n' "$key"
    done
  } | tee "$d/registry/ci-steps.tsv" >/dev/null
  for mode in PR без-PR; do
    if [ "$mode" = PR ]; then
      out="$(cd "$d" && env GITHUB_EVENT_NAME=pull_request timeout 30 bash scripts/run_ci_lane.sh "${keys[@]}")"; rc=$?
    else
      out="$(cd "$d" && env -u GITHUB_EVENT_NAME timeout 30 bash scripts/run_ci_lane.sh "${keys[@]}")"; rc=$?
    fi
    got="$(printf '%s\n' "$out" | grep -c '^083-event:')"
    if [ "$rc" -eq 0 ] && [ "$got" -eq "${#keys[@]}" ]; then
      ok "Г11-$mode/rc — rc 0, исполнены все ключи"
    else
      bad "Г11-$mode/rc — rc=$rc, наблюдений=$got: $out"
    fi
    for i in "${!keys[@]}"; do
      key="${keys[$i]}"; want=unset
      [ "$mode" = PR ] && want="${pr[$i]}"
      got="$(printf '%s\n' "$out" | grep -F "083-event:$key:")"
      if [ "$rc" -eq 0 ] && [ "$got" = "083-event:$key:$want" ]; then
        ok "Г11-$mode/$key — событие=$want"
      else
        bad "Г11-$mode/$key — ожидалось $want, rc=$rc, наблюдение='$got'"
      fi
    done
  done
  for failkey in fail-family-selftest fail-real; do
    out="$(cd "$d" && env GITHUB_EVENT_NAME=pull_request timeout 30 bash scripts/run_ci_lane.sh "$failkey" next)"; rc=$?
    got="$(printf '%s\n' "$out" | grep '^083-event:')"
    if [ "$rc" -eq 127 ] && [ -z "$got" ]; then
      ok "Г11-fail-fast/$failkey — rc 127, следующий ключ не исполнен"
    else
      bad "Г11-fail-fast/$failkey — rc=$rc, наблюдения='$got': $out"
    fi
  done
}
if [ "${2:-}" = --lane-env-only ]; then
  lane_env11
  printf '083-Г11: ok=%d FAIL=%d\n' "$oks" "$fails" >&2
  [ "$fails" -eq 0 ]
  exit $?
fi
# ═══════════════════════════════════════════════════════════════════════════
# Оракул батареи: парсер include-блока ci.yml (собственный, НЕ субъект).
# Блок между маркерами; lane-строки `*- lane: <имя>`; ключи `*keys: <...>`.
# ═══════════════════════════════════════════════════════════════════════════
block_body() { # <файл> <BEGIN-маркер> <END-маркер>
  awk -v b="$2" -v e="$3" 'index($0,b)==1 && !f {f=1; next} index($0,e)==1 && f {f=0; next} f' "$1" 2>/dev/null
}
block_lanes() { # <файл> <BEGIN> <END> → имена lane по одной
  block_body "$1" "$2" "$3" | sed -n 's/^[[:space:]]*-[[:space:]]*lane:[[:space:]]*//p'
}
block_lane_keys() { # <файл> <BEGIN> <END> → ключи всех lane через пробел (порядок сохранён)
  block_body "$1" "$2" "$3" | sed -n 's/^[[:space:]]*keys:[[:space:]]*//p' | tr '\n' ' '
}
block_shard_names() { block_body "$1" "$2" "$3" | sed -n 's/^[[:space:]]*-[[:space:]]*shard:[[:space:]]*//p'; }
block_shard_keys()  { block_body "$1" "$2" "$3" | sed -n 's/^[[:space:]]*keys:[[:space:]]*//p' | tr '\n' ' '; }
block_shard_pairs() { # <файл> <BEGIN> <END> → строки 'имя<TAB>ключи' (пара shard/keys)
  block_body "$1" "$2" "$3" | awk '/^[[:space:]]*-[[:space:]]*shard:[[:space:]]*/{ n=$0; sub(/^[[:space:]]*-[[:space:]]*shard:[[:space:]]*/,"",n); gsub(/[[:space:]]+$/,"",n); pend=n; next }
    pend!="" && /^[[:space:]]*keys:[[:space:]]*/{ k=$0; sub(/^[[:space:]]*keys:[[:space:]]*/,"",k); print pend "\t" k; pend=""; next }
    /^[[:space:]]*-[[:space:]]*shard:/{ pend="" }'
}
block_lane_pairs() { # <файл> <BEGIN> <END> → строки 'lane<TAB>ключи' (lane без keys-строки — с пустыми ключами)
  block_body "$1" "$2" "$3" | awk '
    function out() { if (pend != "") print pend "\t" kv; pend = "" }
    /^[[:space:]]*-[[:space:]]*lane:/ { out(); n = $0; sub(/^[[:space:]]*-[[:space:]]*lane:[[:space:]]*/, "", n); sub(/[[:space:]]+#.*$/, "", n); sub(/[[:space:]]+$/, "", n); pend = n; kv = ""; next }
    pend != "" && /^[[:space:]]*keys:/ { k = $0; sub(/^[[:space:]]*keys:[[:space:]]*/, "", k); sub(/[[:space:]]+#.*$/, "", k); sub(/[[:space:]]+$/, "", k); kv = k; next }
    END { out() }'
}
ci_job_body() { # <файл> → тело джобы `ci:` (от '  ci:' до следующей джобы того же отступа)
  awk '!f && /^  ci:[[:space:]]*$/ {f=1; next} f && /^  [A-Za-z0-9_-]+:/ {exit} f' "$1" 2>/dev/null
}
legkij_job_body() { # <файл> → тело джобы `legkij:` (контракт 087 И-8 К6) — от '  legkij:' до следующей джобы того же отступа
  awk '!f && /^  legkij:[[:space:]]*$/ {f=1; next} f && /^  [A-Za-z0-9_-]+:/ {exit} f' "$1" 2>/dev/null
}

JOBS_B="# BEGIN GENERATED CI JOBS (083)"
JOBS_E="# END GENERATED CI JOBS (083)"
SHARDS_B="# BEGIN GENERATED CI SHARDS (083)"
SHARDS_E="# END GENERATED CI SHARDS (083)"
CIYML="$ROOT/.github/workflows/ci.yml"
REG="$ROOT/registry/ci-steps.tsv"

# ═══════════════════════════════════════════════════════════════════════════
# Часть Г — генератор шагов + исполнение lane
# ═══════════════════════════════════════════════════════════════════════════
printf 'Часть Г — генератор шагов\n' >&2

reg_lanes=""; reg_keys=""; reg_weights_ok=1
declare -A W=() REG_SHARDS=()
if [ ! -f "$REG" ]; then
  bad "Г0: предмет отсутствует: нет реестра $REG"
elif ! grep -Eq $'^lanes[[:space:]]+[6-8][[:space:]]*$' "$REG"; then
  bad "Г0: реестр вне грамматики: нет строки 'lanes <K>' с K 6..8"
else
  reg_lanes="$(awk -F$'\t' '$1=="lanes"{print $2; exit}' "$REG" | tr -d '[:space:]')"
  ok "Г0: реестр парсится, lanes K=$reg_lanes"
fi
# step-строки: key (поле 2), weight (поле 3), command (поле 4..)
if [ -f "$REG" ] && [ -n "$reg_lanes" ]; then
  while IFS=$'\t' read -r kind key weight command; do
    [ "$kind" = "step" ] || continue
    case "$key" in
      *[!a-z0-9._:-]* | "") bad "Г0: ключ step вне алфавита: '$key'"; reg_weights_ok=0; continue ;;
    esac
    case "$key" in
      [0-9]*) bad "Г0: ключ step начинается с цифры: '$key'"; reg_weights_ok=0; continue ;;
    esac
    case "$weight" in
      ""|*[!0-9]*) bad "Г0: вес не целое ≥0 у '$key': '$weight'"; reg_weights_ok=0; continue ;;
    esac
    case "$command" in
      "npm run "*|"bash "*) ;;
      *) bad "Г0: команда вне грамматики у '$key': '$command'"; reg_weights_ok=0; continue ;;
    esac
    reg_keys="$reg_keys $key"
    W["$key"]="$weight"
  done < <(grep -v $'^[[:space:]]*#' "$REG")
  # дубликаты ключей
  dups="$(printf '%s\n' $reg_keys | sort | uniq -d | tr '\n' ' ')"
  [ -z "${dups//[[:space:]]/}" ] || { bad "Г0: дубликат step-ключей: $dups"; reg_weights_ok=0; }
  [ -n "${reg_keys//[[:space:]]/}" ] || bad "Г0: реестр без единой step-строки"
fi
# shard-строки
if [ -f "$REG" ]; then
  while IFS=$'\t' read -r kind name keys; do
    [ "$kind" = "shard" ] || continue
    [ -n "$name" ] && [ -n "$keys" ] || { bad "Г0: shard-строка вне грамматики: '$name'"; continue; }
    REG_SHARDS["$name"]="$keys"
  done < <(grep -v $'^[[:space:]]*#' "$REG")
fi

# Г1: генератор существует и --check зелёный; на правленом toy-блоке — rc 1.
GEN="$ROOT/scripts/gen_ci_steps.sh"
if [ ! -f "$GEN" ]; then
  bad "Г1: предмет отсутствует: нет генератора $GEN"
else
  out="$(cd "$ROOT" && bash scripts/gen_ci_steps.sh --check 2>&1)"; rc=$?
  if [ "$rc" -eq 0 ]; then
    ok "Г1: gen_ci_steps.sh --check rc 0"
  else
    bad "Г1: gen_ci_steps.sh --check rc=$rc: ${out##*$'\n'}"
  fi
  # правленый toy: копия ci.yml+реестра+package.json, одна lane-строка изменена
  if [ -f "$CIYML" ] && [ -f "$REG" ]; then
    TOY="$SCRATCH/g1toy"; mkdir -p "$TOY/.github/workflows" "$TOY/registry" "$TOY/scripts"
    cp "$CIYML" "$TOY/.github/workflows/ci.yml"; cp "$REG" "$TOY/registry/ci-steps.tsv"
    cp "$ROOT/package.json" "$TOY/package.json"; cp "$GEN" "$TOY/scripts/gen_ci_steps.sh"
    sed -i "s/^\([[:space:]]*-[[:space:]]*lane:[[:space:]]*\)l\([^[:space:]]*\)/\1lX\2/" "$TOY/.github/workflows/ci.yml"
    out="$(cd "$TOY" && bash scripts/gen_ci_steps.sh --check --root "$TOY" 2>&1)"; rc=$?
    [ "$rc" -eq 1 ] && ok "Г1: правка внутри блока красна (toy, rc 1)" \
                     || bad "Г1: правленый блок НЕ распознан (toy rc=$rc): $out"
  else
    bad "Г1: нет ci.yml/реестра для toy-пробы"
  fi
fi

# Г2: блок ЖИВЁТ В ДЖОБЕ ci как её matrix: ровно K lane 6..8, различны, непусты;
# стратегия matrix в теле джобы ci; маркеры ВНУТРИ тела джобы; ровно ОДИН
# lane-шаг (run_ci_lane.sh, потребляет matrix.keys); последовательные npm-шаги
# исчезли (не более одного npm run — gate check:ci-parity).
if [ -f "$CIYML" ] && grep -qF "$JOBS_B" "$CIYML" && grep -qF "$JOBS_E" "$CIYML"; then
  n_lanes="$(block_lanes "$CIYML" "$JOBS_B" "$JOBS_E" | wc -l | tr -d ' ')"
  dups_l="$(block_lanes "$CIYML" "$JOBS_B" "$JOBS_E" | sort | uniq -d | tr '\n' ' ')"
  n_keys_lines="$(block_body "$CIYML" "$JOBS_B" "$JOBS_E" | grep -c '^[[:space:]]*keys:')"
  g2_bad=""
  if [ "$n_lanes" -lt 6 ] || [ "$n_lanes" -gt 8 ] || [ "$n_lanes" -ne "${reg_lanes:-0}" ] \
     || [ -n "${dups_l//[[:space:]]/}" ] || [ "$n_keys_lines" -ne "$n_lanes" ]; then
    g2_bad="$g2_bad lane=$n_lanes(K=${reg_lanes:-нет}), дубли='$dups_l', keys-строк=$n_keys_lines"
  fi
  jobb="$(ci_job_body "$CIYML")"
  if [ -z "$jobb" ]; then
    g2_bad="$g2_bad джоба-ci-не-найдена"
  else
    # here-string, не конвейер: grep -q выходит на первом совпадении, printf под
    # pipefail ловит SIGPIPE — rc 141, ложное красное (А-373)
    grep -q '^[[:space:]]*strategy:' <<< "$jobb" || g2_bad="$g2_bad нет-strategy"
    grep -q '^[[:space:]]*matrix:' <<< "$jobb" || g2_bad="$g2_bad нет-matrix"
    grep -qF "$JOBS_B" <<< "$jobb" || g2_bad="$g2_bad маркеры-JOBS-вне-джобы-ci"
    lane_steps="$(printf '%s\n' "$jobb" | grep -c 'run_ci_lane.sh')"
    [ "$lane_steps" -eq 1 ] || g2_bad="$g2_bad lane-шагов=$lane_steps(≠1)"
    grep -q 'matrix\.keys' <<< "$jobb" || g2_bad="$g2_bad lane-шаг-не-потребляет-matrix.keys"
    npm_steps="$(printf '%s\n' "$jobb" | grep -cE 'run:.*npm run')"
    [ "$npm_steps" -le 1 ] || g2_bad="$g2_bad последовательных-npm-шагов=$npm_steps(>1: джоба не перестроена)"
  fi
  if [ -z "${g2_bad//[[:space:]]/}" ]; then
    ok "Г2: блок ci.yml несёт K=$n_lanes lane ВНУТРИ matrix джобы ci (lane-шаг один, последов. npm-шагов: $npm_steps)"
  else
    bad "Г2: блок не является matrix джобы ci:$g2_bad"
  fi
else
  bad "Г2: предмет отсутствует: нет marker-блока GENERATED CI JOBS (083) в ci.yml"
fi

# Г3: покрытие-сумма — ключи блока == step-ключи реестра, каждый ровно один раз.
if [ -f "$CIYML" ] && grep -qF "$JOBS_B" "$CIYML"; then
  blk="$(printf '%s\n' $(block_lane_keys "$CIYML" "$JOBS_B" "$JOBS_E") | sort | uniq -c | awk '$1!=1{print $2}' | tr '\n' ' ')"
  only_blk="$(comm -23 <(printf '%s\n' $(block_lane_keys "$CIYML" "$JOBS_B" "$JOBS_E") | sort -u) <(printf '%s\n' $reg_keys | sort -u))"
  only_reg="$(comm -13 <(printf '%s\n' $(block_lane_keys "$CIYML" "$JOBS_B" "$JOBS_E") | sort -u) <(printf '%s\n' $reg_keys | sort -u))"
  if [ -z "${blk//[[:space:]]/}" ] && [ -z "${only_blk//[[:space:]]/}" ] && [ -z "${only_reg//[[:space:]]/}" ]; then
    ok "Г3: покрытие: ключи блока == step-ключи реестра, каждый ровно один раз"
  else
    bad "Г3: покрытие нарушено: дубликаты='$blk' только-в-блоке='$only_blk' только-в-реестре='$only_reg'"
  fi
else
  bad "Г3: нет блока JOBS — покрытие не судимо"
fi

# Г4: резолв команд реестра (npm → package.json, bash → файл в дереве).
if [ -f "$REG" ] && [ -n "${reg_keys//[[:space:]]/}" ]; then
  g4_bad=""
  while IFS=$'\t' read -r kind key weight command; do
    [ "$kind" = "step" ] || continue
    case "$command" in
      "npm run "*)
        npmkey="$(printf '%s' "$command" | awk '{print $3}')"
        jq -e --arg k "$npmkey" '.scripts[$k] != null' "$ROOT/package.json" >/dev/null 2>&1 \
          || g4_bad="$g4_bad $key(npm:$npmkey)"
        ;;
      "bash "*)
        p="$(printf '%s' "$command" | cut -d' ' -f2)"
        [ -f "$ROOT/$p" ] || g4_bad="$g4_bad $key(bash:$p)"
        ;;
    esac
  done < <(grep -v $'^[[:space:]]*#' "$REG")
  [ -z "${g4_bad//[[:space:]]/}" ] && ok "Г4: все команды реестра резолвятся (npm↔package.json, bash↔дерево)" \
                                    || bad "Г4: нерезолвящиеся команды:$g4_bad"
else
  bad "Г4: реестр недоступен — резолв не судим"
fi

# Г5: баланс — max load lane ≤ ceil(total/K)+max(weight).
if [ -f "$CIYML" ] && grep -qF "$JOBS_B" "$CIYML" && [ "$reg_weights_ok" = 1 ] && [ -n "$reg_lanes" ]; then
  total=0; maxw=0
  for k in $reg_keys; do
    w="${W[$k]:-0}"; total=$((total+w)); [ "$w" -gt "$maxw" ] && maxw="$w"
  done
  bound=$(( (total + reg_lanes - 1) / reg_lanes + maxw ))
  maxload=0
  while IFS= read -r keysline; do
    load=0
    for k in $keysline; do load=$((load + ${W[$k]:-0})); done
    [ "$load" -gt "$maxload" ] && maxload="$load"
  done < <(block_body "$CIYML" "$JOBS_B" "$JOBS_E" | sed -n 's/^[[:space:]]*keys:[[:space:]]*//p')
  if [ "$maxload" -le "$bound" ]; then
    ok "Г5: баланс: max load=$maxload ≤ ceil($total/$reg_lanes)+maxw($maxw)=$bound"
  else
    bad "Г5: баланс нарушен: max load=$maxload > границы $bound (total=$total, K=$reg_lanes, maxw=$maxw)"
  fi
else
  bad "Г5: блок JOBS/веса реестра недоступны — баланс не судим"
fi

# Г6: шарды — ПОКЛЮЧЕВОЕ равенство: для КАЖДОГО шарда ключи блока == ключам
# его shard-строки реестра (мультимножество, порядок независим); имена —
# взаимно однозначно; каждый ключ шарда — существующий scripts/<key>.sh.
if [ -f "$CIYML" ] && grep -qF "$SHARDS_B" "$CIYML"; then
  g6_bad=""
  declare -A BLK_SHARDS=()
  n_pairs=0
  while IFS=$'\t' read -r name keys; do
    [ -n "$name" ] || continue
    n_pairs=$((n_pairs+1))
    if [ -n "${BLK_SHARDS[$name]+set}" ]; then
      g6_bad="$g6_bad shard:$name-дважды-в-блоке"
    else
      BLK_SHARDS["$name"]="$keys"
    fi
  done < <(block_shard_pairs "$CIYML" "$SHARDS_B" "$SHARDS_E")
  [ "$n_pairs" -eq "${#REG_SHARDS[@]}" ] || g6_bad="$g6_bad шардов-в-блоке=$n_pairs, в-реестре=${#REG_SHARDS[@]}"
  for name in "${!BLK_SHARDS[@]}"; do
    [ -n "${REG_SHARDS[$name]+set}" ] || { g6_bad="$g6_bad shard:$name-нет-в-реестре"; continue; }
    b="$(printf '%s\n' ${BLK_SHARDS[$name]} | sort | tr '\n' ' ')"
    r="$(printf '%s\n' ${REG_SHARDS[$name]} | sort | tr '\n' ' ')"
    [ "$b" = "$r" ] || g6_bad="$g6_bad ключи-$name-расходятся: блок='$b'реестр='$r'"
  done
  for name in "${!REG_SHARDS[@]}"; do
    [ -n "${BLK_SHARDS[$name]+set}" ] || g6_bad="$g6_bad shard:$name-нет-в-блоке"
  done
  for k in $(block_shard_keys "$CIYML" "$SHARDS_B" "$SHARDS_E"); do
    [ -f "$ROOT/scripts/$k.sh" ] || g6_bad="$g6_bad key:$k-нет-scripts/$k.sh"
  done
  [ -z "${g6_bad//[[:space:]]/}" ] && ok "Г6: ключи КАЖДОГО шарда блока == его shard-строке реестра (поключево)" \
                                     || bad "Г6: расхождение шардов:$g6_bad"
else
  bad "Г6: предмет отсутствует: нет marker-блока GENERATED CI SHARDS (083) в ci.yml"
fi

# Г7: lane-исполнитель РЕАЛЬНО исполняет шаги (toy-реестр + живой прогон
# run_ci_lane.sh из корня toy; каждый sk-скрипт дописывает свой ключ в done.log
# рядом с собой — cwd-независимо).
LANE="$ROOT/scripts/run_ci_lane.sh"
build_lane7() { # <dir> — toy L7 (общий для Г7 и Г9): sk1..sk6 (k5 отказывает
  # rc 1), реестр k1..k6, раннер из дерева; sk-скрипты пишут свой ключ в
  # done.log рядом с собой — cwd-независимо.
  local d="$1" i
  rm -rf "$d"; mkdir -p "$d/scripts" "$d/registry"
  cp "$LANE" "$d/scripts/run_ci_lane.sh"
  i=1
  while [ "$i" -le 6 ]; do
    { printf '#!/usr/bin/env bash\n'
      printf 'printf "%%s\\n" k%s >> "$(dirname "$0")/../done.log"\n' "$i"
      [ "$i" = "5" ] && printf 'exit 1\n'
    } > "$d/scripts/sk$i.sh"
    i=$((i+1))
  done
  { printf 'lanes\t6\n'
    i=1; while [ "$i" -le 6 ]; do printf 'step\tk%s\t10\tbash scripts/sk%s.sh\n' "$i" "$i"; i=$((i+1)); done
  } > "$d/registry/ci-steps.tsv"
}
if [ ! -f "$LANE" ]; then
  bad "Г7: предмет отсутствует: нет lane-исполнителя $LANE"
else
  L7="$SCRATCH/lane7"; build_lane7 "$L7"
  rm -f "$L7/done.log"
  out="$(cd "$L7" && timeout 30 bash scripts/run_ci_lane.sh k2 k4 k6 2>&1)"; rc=$?
  log=""; [ -f "$L7/done.log" ] && log="$(tr '\n' ' ' < "$L7/done.log")"
  if [ "$rc" -eq 0 ] && [ "$log" = "k2 k4 k6 " ]; then
    ok "Г7-порядок: run_ci_lane исполнил k2 k4 k6 по порядку (rc 0, журнал='$log')"
  else
    bad "Г7-порядок: run_ci_lane НЕ исполнил шаги (rc=$rc, журнал='$log'): $out"
  fi
  rm -f "$L7/done.log"
  out="$(cd "$L7" && timeout 30 bash scripts/run_ci_lane.sh k1 k5 k3 2>&1)"; rc=$?
  log=""; [ -f "$L7/done.log" ] && log="$(tr '\n' ' ' < "$L7/done.log")"
  if [ "$rc" -ne 0 ] && grep -q 'k5' <<<"$out" && ! grep -q 'k3' <<<"$log"; then
    ok "Г7-fail-fast: отказ шага k5 остановил lane именем ключа, k3 НЕ исполнен (rc=$rc)"
  else
    bad "Г7-fail-fast: остановка на отказе не доказана (rc=$rc, журнал='$log'): $out"
  fi
  out="$(cd "$L7" && timeout 30 bash scripts/run_ci_lane.sh nokey 2>&1)"; rc=$?
  if [ "$rc" -ne 0 ] && grep -q 'nokey' <<<"$out"; then
    ok "Г7-неизвестный-ключ: nokey — именованный отказ (rc=$rc)"
  else
    bad "Г7-неизвестный-ключ: отказ не именует ключ (rc=$rc): $out"
  fi
fi

# Г8: ГЕНЕРАЦИЯ, не сверка (арбитраж 083-krug2, П1-а): write-режим инв. 1 —
# блок обязан быть ФУНКЦИЕЙ реестра. Toy — хирургическая копия входов
# генератора (ci.yml + реестр + package.json + генератор + цели bash-путей
# реестра, чтобы резолв И-3 в toy был честным). Три предъявления:
#   (3) НЕИЗМЕНЁННАЯ toy-копия → --check rc 0 (ловушка арность-считающей
#       заглушки: 3 аргумента ≠ «правка в блоке»; конформный вход обязан
#       быть зелёным — сама по себе НЕ достаточна, потому (1)-(2) обязательны);
#   (1) тела ОБОИХ блоков удалены (маркеры оставлены) → --check rc 1
#       с именованным дрейфом → --write rc 0 → ОРАКУЛ батареи (собственный
#       парсер, НЕ повторный вызов субъекта) судит записанное: lane-строк
#       ровно K реестра, ключи всех lane == step-ключам реестра каждый ровно
#       один раз, граница баланса И-4, шарды поключево == shard-строкам →
#       --check rc 0;
#   (2) дифференциал реестра: K → другое значение 6..8 И один step-ключ
#       переименован (в step- и shard-строках) → write → блок изменился
#       соответственно (lane-строк = новое K, новый ключ присутствует,
#       старый отсутствует) — хранимая константа, а не генерация, красна.
build_gen_toy() { # <dir> — копия входов генератора для Г8
  local t="$1" p
  rm -rf "$t"; mkdir -p "$t/.github/workflows" "$t/registry" "$t/scripts"
  cp "$CIYML" "$t/.github/workflows/ci.yml"
  cp "$REG" "$t/registry/ci-steps.tsv"
  cp "$ROOT/package.json" "$t/package.json"
  cp "$GEN" "$t/scripts/gen_ci_steps.sh"
  while IFS=$'\t' read -r kind key weight command; do
    [ "$kind" = "step" ] || continue
    case "$command" in
      "bash "*) p="${command#bash }"; p="${p%% *}"; mkdir -p "$t/$(dirname "$p")"; cp "$ROOT/$p" "$t/$p" ;;
    esac
  done < <(grep -v $'^[[:space:]]*#' "$REG")
}
empty_blocks() { # <ci.yml> — удалить тела ОБОИХ marker-блоков, маркеры оставить
  awk -v b1="$JOBS_B" -v e1="$JOBS_E" -v b2="$SHARDS_B" -v e2="$SHARDS_E" '
    index($0,b1)==1 { print; s=1; next }
    index($0,e1)==1 { s=0; print; next }
    index($0,b2)==1 { print; s=1; next }
    index($0,e2)==1 { s=0; print; next }
    !s' "$1" > "$1.g8tmp" && mv "$1.g8tmp" "$1"
}
if [ ! -f "$GEN" ]; then
  bad "Г8: предмет отсутствует: нет генератора $GEN"
elif [ ! -f "$REG" ] || [ -z "${reg_lanes//[[:space:]]/}" ] || [ -z "${reg_keys//[[:space:]]/}" ]; then
  bad "Г8: предмет отсутствует: реестр не распарсен (см. Г0) — генерация не судима"
elif [ ! -f "$CIYML" ] || ! grep -qF "$JOBS_B" "$CIYML" || ! grep -qF "$SHARDS_B" "$CIYML"; then
  bad "Г8: предмет отсутствует: нет marker-блоков (083) в ci.yml — write-режим не судим"
else
  FIRSTKEY="$(printf '%s' "$reg_keys" | awk '{print $1}')"
  T8="$SCRATCH/g8toy"; build_gen_toy "$T8"; T8CI="$T8/.github/workflows/ci.yml"
  # граница баланса И-4 — считаем сами (не полагаемся на переменные Г5)
  t8_total=0; t8_maxw=0
  for k in $reg_keys; do w8="${W[$k]:-0}"; t8_total=$((t8_total+w8)); [ "$w8" -gt "$t8_maxw" ] && t8_maxw="$w8"; done
  t8_bound=$(( (t8_total + reg_lanes - 1) / reg_lanes + t8_maxw ))
  g8_bad=""
  # (3) неизменённая копия — конформный вход, обязан быть rc 0
  out="$(cd "$T8" && timeout 60 bash scripts/gen_ci_steps.sh --check --root "$T8" 2>&1)"; rc=$?
  [ "$rc" -eq 0 ] || g8_bad="$g8_bad неизменённая-копия rc=$rc (ожидался 0 — конформный вход): $out"
  # (1) пустые блоки → именованный дрейф → write → оракул → check
  empty_blocks "$T8CI"
  out="$(cd "$T8" && timeout 60 bash scripts/gen_ci_steps.sh --check --root "$T8" 2>&1)"; rc=$?
  { [ "$rc" -eq 1 ] && [ -n "$out" ]; } || g8_bad="$g8_bad пустые-блоки rc=$rc (ожидался 1 с именованным дрейфом): $out"
  out="$(cd "$T8" && timeout 60 bash scripts/gen_ci_steps.sh --write --root "$T8" 2>&1)"; rc=$?
  [ "$rc" -eq 0 ] || g8_bad="$g8_bad write rc=$rc: $out"
  # оракул батареи судит ЗАПИСАННЫЙ блок (парсер батареи, не субъект)
  tn="$(block_lanes "$T8CI" "$JOBS_B" "$JOBS_E" | wc -l | tr -d ' ')"
  [ "$tn" -eq "$reg_lanes" ] || g8_bad="$g8_bad lane-строк=$tn ≠ K=$reg_lanes"
  tblk="$(printf '%s\n' $(block_lane_keys "$T8CI" "$JOBS_B" "$JOBS_E") | sort | uniq -c | awk '$1!=1{print $2}' | tr '\n' ' ')"
  tonly_b="$(comm -23 <(printf '%s\n' $(block_lane_keys "$T8CI" "$JOBS_B" "$JOBS_E") | sort -u) <(printf '%s\n' $reg_keys | sort -u))"
  tonly_r="$(comm -13 <(printf '%s\n' $(block_lane_keys "$T8CI" "$JOBS_B" "$JOBS_E") | sort -u) <(printf '%s\n' $reg_keys | sort -u))"
  { [ -z "${tblk//[[:space:]]/}" ] && [ -z "${tonly_b//[[:space:]]/}" ] && [ -z "${tonly_r//[[:space:]]/}" ]; } \
    || g8_bad="$g8_bad покрытие-записанного: дубли='$tblk' только-в-блоке='$tonly_b' только-в-реестре='$tonly_r'"
  tmax=0
  while IFS= read -r keysline; do
    tload=0
    for k in $keysline; do tload=$((tload + ${W[$k]:-0})); done
    [ "$tload" -gt "$tmax" ] && tmax="$tload"
  done < <(block_body "$T8CI" "$JOBS_B" "$JOBS_E" | sed -n 's/^[[:space:]]*keys:[[:space:]]*//p')
  [ "$tmax" -le "$t8_bound" ] || g8_bad="$g8_bad баланс-записанного: max load=$tmax > границы $t8_bound"
  declare -A T8_BLK=()
  while IFS=$'\t' read -r name keys; do
    [ -n "$name" ] || continue
    if [ -n "${T8_BLK[$name]+set}" ]; then
      g8_bad="$g8_bad shard:$name-дважды-в-блоке"
    else
      T8_BLK["$name"]="$keys"
    fi
  done < <(block_shard_pairs "$T8CI" "$SHARDS_B" "$SHARDS_E")
  [ "${#T8_BLK[@]}" -eq "${#REG_SHARDS[@]}" ] || g8_bad="$g8_bad шардов-в-блоке=${#T8_BLK[@]} в-реестре=${#REG_SHARDS[@]}"
  for name in "${!T8_BLK[@]}"; do
    tb8="$(printf '%s\n' ${T8_BLK[$name]} | sort | tr '\n' ' ')"
    treg="$(printf '%s\n' ${REG_SHARDS[$name]:-} | sort | tr '\n' ' ')"
    [ "$tb8" = "$treg" ] || g8_bad="$g8_bad шарды-$name-расходятся: блок='$tb8' реестр='$treg'"
  done
  out="$(cd "$T8" && timeout 60 bash scripts/gen_ci_steps.sh --check --root "$T8" 2>&1)"; rc=$?
  [ "$rc" -eq 0 ] || g8_bad="$g8_bad check-после-write rc=$rc: $out"
  # (2) дифференциал реестра: K' + переименование первого step-ключа
  K1=$(( reg_lanes == 6 ? 7 : 6 ))
  awk -F'\t' -v OFS='\t' -v nk="$K1" -v old="$FIRSTKEY" -v new="renamed083" '
    $1=="lanes" { $2=nk }
    $1=="step" && $2==old { $2=new }
    $1=="shard" { n=split($3,a," "); s=""; for (j=1;j<=n;j++) s=s (j>1?" ":"") (a[j]==old?new:a[j]); $3=s }
    { print }' "$T8/registry/ci-steps.tsv" > "$T8/registry/ci-steps.tsv.g8tmp" && mv "$T8/registry/ci-steps.tsv.g8tmp" "$T8/registry/ci-steps.tsv"
  out="$(cd "$T8" && timeout 60 bash scripts/gen_ci_steps.sh --write --root "$T8" 2>&1)"; rc=$?
  [ "$rc" -eq 0 ] || g8_bad="$g8_bad write-дифференциал rc=$rc: $out"
  tn="$(block_lanes "$T8CI" "$JOBS_B" "$JOBS_E" | wc -l | tr -d ' ')"
  [ "$tn" -eq "$K1" ] || g8_bad="$g8_bad дифференциал: lane-строк=$tn ≠ новому K=$K1"
  tkeys9="$(block_lane_keys "$T8CI" "$JOBS_B" "$JOBS_E")"
  case " $tkeys9 " in *" renamed083 "*) : ;; *) g8_bad="$g8_bad дифференциал: переименованный ключ отсутствует в блоке" ;; esac
  case " $tkeys9 " in *" $FIRSTKEY "*) g8_bad="$g8_bad дифференциал: старый ключ '$FIRSTKEY' остался в блоке" ;; esac
  if [ -z "${g8_bad//[[:space:]]/}" ]; then
    ok "Г8: write-режим сгенерировал блоки из реестра (пустые→записаны и подтверждены оракулом; дифференциал K=$reg_lanes→$K1 + rename отработан; неизменённая копия rc 0)"
  else
    bad "Г8: генерация не доказана (блок не функция реестра):$g8_bad"
  fi
fi

# Г9: ИСПОЛНЕНИЕ lane-шага workflow, не упоминание (арбитраж 083-krug2, П1-б):
# из тела джобы ci извлекается run:-значение ЕДИНСТВЕННОГО lane-шага
# (однострочный скаляр; run: | / run: > и иное неизвлекаемое значение —
# именованное красное, никогда зелёное), литеральный токен '${{ matrix.keys }}'
# заменяется на 'k2 k4 k6' (любой оставшийся '${{' — именованное красное),
# команда исполняется 'bash -eo pipefail -c' из корня toy L7 (тот же toy,
# что в Г7). Зелёное = rc 0 И журнал 'k2 k4 k6' по порядку. Различимость —
# по журналу исполнения, не по тексту run:-строки: echo-имитация печатает
# строку и даёт ПУСТОЙ журнал. Стык «шаг → раннер» доказывается одним
# прогоном; fail-fast раннера уже доказан Г7-б.
if [ ! -f "$LANE" ]; then
  bad "Г9: предмет отсутствует: нет lane-исполнителя $LANE"
elif [ ! -f "$CIYML" ] || [ -z "$(ci_job_body "$CIYML")" ]; then
  bad "Г9: предмет отсутствует: тело джобы ci не найдено в $CIYML"
else
  jobb9="$(ci_job_body "$CIYML")"
  n_lane9="$(printf '%s\n' "$jobb9" | grep -c 'run_ci_lane.sh')"
  runv9="$(printf '%s\n' "$jobb9" | sed -n 's/^[[:space:]]*run:[[:space:]]*//p' | grep 'run_ci_lane.sh' | head -n1)"
  if [ "$n_lane9" -ne 1 ] || [ -z "$runv9" ]; then
    bad "Г9: lane-шаг не извлекаем: run:-строк с run_ci_lane.sh в теле ci — $n_lane9 (нужна ровно одна, однострочный скаляр)"
  else
    case "$runv9" in
      '|'*|'>'*)
        bad "Г9: lane-шаг не извлекаем: значение run: не однострочный скаляр: '$runv9'"
        ;;
      *)
        cmd9="$(printf '%s' "$runv9" | sed 's/\${{ matrix\.keys }}/k2 k4 k6/g')"
        case "$cmd9" in
          *'${{'*)
            bad "Г9: lane-шаг несёт незаменённый токен '\${{': '$cmd9'"
            ;;
          *)
            L9="$SCRATCH/g9lane7"; build_lane7 "$L9"; rm -f "$L9/done.log"
            out="$(cd "$L9" && timeout 60 bash -eo pipefail -c "$cmd9" 2>&1)"; rc=$?
            log9=""; [ -f "$L9/done.log" ] && log9="$(tr '\n' ' ' < "$L9/done.log")"
            if [ "$rc" -eq 0 ] && [ "$log9" = "k2 k4 k6 " ]; then
              ok "Г9-исполнение: lane-шаг ci.yml исполнен живьём (токен→k2 k4 k6), журнал по порядку ('$log9')"
            else
              bad "Г9-исполнение: lane-шаг НЕ исполнил ключи (rc=$rc, журнал='$log9') — упоминание без исполнения?: $out"
            fi
            ;;
        esac
        ;;
    esac
  fi
fi

lane_env11

# Г10: этикет кеша инкрементальных чеков (§Зоны контракта: «restore всегда;
# save — на push И pull_request»; Б-1 ревьюера 083 круг 1 — PR-события кеш не
# сохраняли, А3 на PR недостижим; Б-1 круга 2 — save стоял в каждой lane: ключ
# неизменяем, его занимает lane, чек не гонявшая, со старой базой). Lane-
# владелец чека <c> — lane JOBS-блока, среди ключей которой (токены через
# пробел) есть ровно check:<c>. Для КАЖДОГО чека <c> из CACHE_CHECKS в теле
# джобы ci, по событию — своей клеткой:
#   Г10-restore/<c> — на push И на pull_request в каждой lane-владельце активен
#     restore-шаг ДО lane-шага: path tmp/ci-incr/<c>.sha, key
#     ci-incr-<c>-<SHA>, restore-keys содержит ci-incr-<c>-;
#   Г10-push/<c> — на push в каждой lane-владельце активен save-шаг ПОСЛЕ
#     lane-шага (сохраняет засуженное): тот же path, key ci-incr-<c>-<SHA>; И
#     ни один шаг, сохраняющий path tmp/ci-incr/<c>.sha (save@ либо
#     комбинированный actions/cache@), не активен на push в lane без ключа
#     check:<c>;
#   Г10-pr/<c> — то же на pull_request: PR-scoped key ci-incr-<c>-pr-<N>-<SHA>.
# Оракул — собственные парсеры шагов (ci_steps_tsv) и lane-пар JOBS-блока
# (block_lane_pairs), вычислитель if: по событию и ключам lane (if_activity) и
# key: по событию (ev_key); НЕ субъект. Демаркация — конформный вход оракула
# есть закрытая грамматика; всё иное — именованное красное «вне грамматики»,
# никогда не зелёное:
#   шаги — раздельные uses: actions/cache/restore@<ref> | actions/cache/save@<ref>
#     (комбинированный actions/cache@ — вне грамматики); with.path, with.key —
#     однострочный скаляр (простой или в кавычках); restore-keys — скаляр или блок |;
#   if: — пусто (истина) либо выражение, допустима обёртка ${{ }} целиком:
#     атомы через && и || без скобок (&& связывает сильнее ||); строковый
#     литерал — только '…' ('' — кавычка внутри), вне литерала пробелы
#     незначимы, строка в "…" — ошибка выражения GitHub; атомы —
#     success() | always() | !cancelled() (успешная lane: истина);
#     github.event_name == '<e>' | != '<e>', <e> — push | pull_request;
#     contains(matrix.keys, '<s>') | contains(format('<f>', matrix.keys),
#     '<s>'), <s> непуст, в <f> ровно один {0} и иных { } нет: истина в lane,
#     чьи ключи (для format — <f> с ключами вместо {0}) содержат <s>
#     подстрокой без учёта регистра (docs.github.com, expressions: contains
#     на строке — подстрока, регистр не различается): contains(matrix.keys,
#     'check:zones') истинен и в lane с ключом check:zones-call-budget;
#   ${{ }} внутри key: — github.sha и github.event.pull_request.head.sha ||
#     github.sha дают <SHA> на обоих событиях; github.event.pull_request.head.sha
#     даёт <SHA> на pull_request и пусто на push; github.event.pull_request.number
#     и github.event.number дают <N> на pull_request и пусто на push.
# Сохранение ТОЛЬКО на push (Б-1 круга 1) красно ровно в Г10-pr (стаб Г-С3);
# save во всех lane (Б-1 круга 2) — в Г10-push и Г10-pr (стаб Г-С10).
CACHE_CHECKS="charter zones ids protected"
ci_steps_tsv() { # <ci.yml> → по строке на шаг джобы ci, поля через \037:
  # номер, uses, if, path, key, restore-keys, lane (1 — run: с run_ci_lane.sh)
  ci_job_body "$1" | awk -v q="'" '
    function ind(s) { match(s, /^ */); return RLENGTH }
    function clean(v,   m) {
      gsub(/\t/, " ", v); sub(/[ ]+#.*$/, "", v); sub(/^[ ]+/, "", v); sub(/[ ]+$/, "", v)
      m = length(v)
      if (m >= 2 && ((substr(v, 1, 1) == "\"" && substr(v, m, 1) == "\"") || (substr(v, 1, 1) == q && substr(v, m, 1) == q)))
        v = substr(v, 2, m - 2)
      return v
    }
    function put(k, v) {
      if (k == "uses") U = v; else if (k == "if") F = v; else if (k == "path") P = v
      else if (k == "key") K = v; else if (k == "restore-keys") R = v
      else if (k == "run" && index(v, "run_ci_lane.sh") > 0) L = 1
    }
    function flush() { if (bk != "") { put(bk, bv); bk = "" } }
    function emit() { flush(); if (n > 0) printf "%d\037%s\037%s\037%s\037%s\037%s\037%d\n", n, U, F, P, K, R, L }
    BEGIN { si = -1; n = 0; bk = "" }
    /^[ \t]*$/ || /^[ \t]*#/ { next }
    {
      line = $0; i = ind(line)
      if (si < 0) {
        if (line ~ /^[ ]*steps:[ ]*$/) { want = 1; next }
        if (!(want && line ~ /^[ ]*- /)) next
        si = i
      }
      if (i < si) { emit(); n = -1; exit }
      if (i == si && substr(line, i + 1, 2) == "- ") {
        emit(); n++; U = ""; F = ""; P = ""; K = ""; R = ""; L = 0
        line = substr(line, 1, i) "  " substr(line, i + 3); i = ind(line)
      }
      if (bk != "") { if (i > bi) { bv = bv (bv == "" ? "" : " ") clean(line); next } flush() }
      if (match(line, /^[ ]*[A-Za-z0-9_-]+:/)) {
        k = substr(line, i + 1); sub(/:.*/, "", k)
        v = substr(line, i + 1); sub(/^[^:]*:[ ]*/, "", v)
        if (v ~ /^[|>][-+]?[ ]*$/) { bk = k; bi = i; bv = ""; next }
        put(k, clean(v))
      }
    }
    END { if (n > 0) emit() }'
}
legkij_steps_tsv() { # <ci.yml> → по строке на шаг джобы legkij, поля через \037:
  # номер, uses, if, path, key, restore-keys, lane (1 — run: с run_ci_lane.sh)
  legkij_job_body "$1" | awk -v q="'" '
    function ind(s) { match(s, /^ */); return RLENGTH }
    function clean(v,   m) {
      gsub(/\t/, " ", v); sub(/[ ]+#.*$/, "", v); sub(/^[ ]+/, "", v); sub(/[ ]+$/, "", v)
      m = length(v)
      if (m >= 2 && ((substr(v, 1, 1) == "\"" && substr(v, m, 1) == "\"") || (substr(v, 1, 1) == q && substr(v, m, 1) == q)))
        v = substr(v, 2, m - 2)
      return v
    }
    function put(k, v) {
      if (k == "uses") U = v; else if (k == "if") F = v; else if (k == "path") P = v
      else if (k == "key") K = v; else if (k == "restore-keys") R = v
      else if (k == "run" && index(v, "run_ci_lane.sh") > 0) L = 1
    }
    function flush() { if (bk != "") { put(bk, bv); bk = "" } }
    function emit() { flush(); if (n > 0) printf "%d\037%s\037%s\037%s\037%s\037%s\037%d\n", n, U, F, P, K, R, L }
    BEGIN { si = -1; n = 0; bk = "" }
    /^[ \t]*$/ || /^[ \t]*#/ { next }
    {
      line = $0; i = ind(line)
      if (si < 0) {
        if (line ~ /^[ ]*steps:[ ]*$/) { want = 1; next }
        if (!(want && line ~ /^[ ]*- /)) next
        si = i
      }
      if (i < si) { emit(); n = -1; exit }
      if (i == si && substr(line, i + 1, 2) == "- ") {
        emit(); n++; U = ""; F = ""; P = ""; K = ""; R = ""; L = 0
        line = substr(line, 1, i) "  " substr(line, i + 3); i = ind(line)
      }
      if (bk != "") { if (i > bi) { bv = bv (bv == "" ? "" : " ") clean(line); next } flush() }
      if (match(line, /^[ ]*[A-Za-z0-9_-]+:/)) {
        k = substr(line, i + 1); sub(/:.*/, "", k)
        v = substr(line, i + 1); sub(/^[^:]*:[ ]*/, "", v)
        if (v ~ /^[|>][-+]?[ ]*$/) { bk = k; bi = i; bv = ""; next }
        put(k, clean(v))
      }
    }
    END { if (n > 0) emit() }'
}
if_activity() { # <tsv шагов> <lane-пары> → по строке на шаг actions/cache*, событие и lane:
  # номер\037событие\037lane\037rc (rc 0 — if: истинен, 1 — ложен, 2 — вне грамматики)
  awk -F'\037' -v q="'" -v pf="$2" '
    function trim(s) { sub(/^[ \t]+/, "", s); sub(/[ \t]+$/, "", s); return s }
    function norm(s,   o, i, n, ch, lit) { # литерал → \001N\002 (LIT[N]); пробелы вне литерала — прочь; \003 — сбой
      NL = 0; o = ""; n = length(s); i = 1
      if (index(s, "\001") || index(s, "\002")) return "\003"
      while (i <= n) {
        ch = substr(s, i, 1)
        if (ch == q) {
          lit = ""; i++
          while (1) {
            if (i > n) return "\003"
            ch = substr(s, i, 1); i++
            if (ch != q) { lit = lit ch; continue }
            if (substr(s, i, 1) != q) break
            lit = lit q; i++
          }
          LIT[++NL] = lit; o = o "\001" NL "\002"; continue
        }
        if (ch != " " && ch != "\t") o = o ch
        i++
      }
      return o
    }
    function lref(s,   m) { # ровно \001N\002 → N, иначе 0
      m = length(s)
      if (m < 3 || substr(s, 1, 1) != "\001" || substr(s, m, 1) != "\002") return 0
      s = substr(s, 2, m - 2)
      if (s !~ /^[0-9]+$/ || s + 0 < 1 || s + 0 > NL) return 0
      return s + 0
    }
    function atom(a, d, j,   p, n, m, x, f, i) { # атом → AT/AV/AP/AS[d,j]; 1 — вне грамматики
      if (a == "success()" || a == "always()" || a == "!cancelled()") { AT[d, j] = "T"; return 0 }
      p = "github.event_name=="; x = "EQ"
      if (substr(a, 1, length(p)) != p) { p = "github.event_name!="; x = "NE" }
      if (substr(a, 1, length(p)) == p) {
        n = lref(substr(a, length(p) + 1))
        if (!n || (LIT[n] != "push" && LIT[n] != "pull_request")) return 1
        AT[d, j] = x; AV[d, j] = LIT[n]; return 0
      }
      if (substr(a, length(a)) != ")") return 1
      AP[d, j] = ""; AS[d, j] = ""
      p = "contains(matrix.keys,"
      if (substr(a, 1, length(p)) == p) n = lref(substr(a, length(p) + 1, length(a) - length(p) - 1))
      else {
        p = "contains(format("
        if (substr(a, 1, length(p)) != p) return 1
        x = substr(a, length(p) + 1, length(a) - length(p) - 1); i = index(x, ",matrix.keys),")
        if (!i) return 1
        m = lref(substr(x, 1, i - 1)); n = lref(substr(x, i + length(",matrix.keys),")))
        if (!m) return 1
        f = LIT[m]; i = index(f, "{0}")
        if (!i) return 1
        AP[d, j] = substr(f, 1, i - 1); AS[d, j] = substr(f, i + 3)
        if (AP[d, j] ~ /[{}]/ || AS[d, j] ~ /[{}]/) return 1
      }
      if (!n || LIT[n] == "") return 1
      AT[d, j] = "C"; AV[d, j] = tolower(LIT[n]); return 0
    }
    function parse(s,   n, d, j, D, A) { # if: → ND дизъюнктов по NA[d] атомов; 1 — вне грамматики
      s = trim(s); ND = 0
      if (s == "") { ND = 1; NA[1] = 0; return 0 }
      if (substr(s, 1, 3) == "${{" && substr(s, length(s) - 1) == "}}") s = substr(s, 4, length(s) - 5)
      s = norm(s)
      if (s == "" || s == "\003") return 1
      n = split(s, D, /\|\|/)
      for (d = 1; d <= n; d++) {
        NA[d] = split(D[d], A, /&&/)
        if (NA[d] == 0) return 1
        for (j = 1; j <= NA[d]; j++) if (A[j] == "" || atom(A[j], d, j)) return 1
      }
      ND = n; return 0
    }
    function holds(d, j, e, keys) {
      if (AT[d, j] == "T") return 1
      if (AT[d, j] == "EQ") return e == AV[d, j]
      if (AT[d, j] == "NE") return e != AV[d, j]
      return index(tolower(AP[d, j] keys AS[d, j]), AV[d, j]) > 0
    }
    function active(e, keys,   d, j, t) {
      for (d = 1; d <= ND; d++) {
        t = 1
        for (j = 1; j <= NA[d]; j++) if (!holds(d, j, e, keys)) { t = 0; break }
        if (t) return 1
      }
      return 0
    }
    BEGIN {
      EV[1] = "push"; EV[2] = "pull_request"; nl = 0
      while ((getline ln < pf) > 0) { i = index(ln, "\t"); nl++; LN[nl] = i ? substr(ln, 1, i - 1) : ln; LK[nl] = i ? substr(ln, i + 1) : "" }
      close(pf)
    }
    $2 ~ /^actions\/cache/ {
      r = parse($3)
      for (k = 1; k <= 2; k++) for (l = 1; l <= nl; l++)
        printf "%s\037%s\037%s\037%d\n", $1, EV[k], LN[l], r ? 2 : (active(EV[k], LK[l]) ? 0 : 1)
    }' "$1"
}
ev_key() { # <значение key:> <push|pull_request> → ключ с токенами <SHA>/<N>; rc 2 — вне грамматики
  local k="$1" e="$2" out="" x n rep
  while :; do
    case "$k" in
      *'${{'*'}}'*)
        out="$out${k%%'${{'*}"; x="${k#*'${{'}"; k="${x#*'}}'}"; x="${x%%'}}'*}"
        n="$(printf '%s' "$x" | tr -d ' \t')"
        case "$n" in
          github.sha|'github.event.pull_request.head.sha||github.sha') rep='<SHA>' ;;
          github.event.pull_request.head.sha) rep=''; [ "$e" = pull_request ] && rep='<SHA>' ;;
          github.event.pull_request.number|github.event.number) rep=''; [ "$e" = pull_request ] && rep='<N>' ;;
          *) return 2 ;;
        esac
        out="$out$rep" ;;
      *'${{'*) return 2 ;;
      *) out="$out$k"; break ;;
    esac
  done
  printf '%s' "$out"
}
cache_ctx() { # <ci.yml> <префикс> → <префикс>.tsv (шаги джобы ci), .lanes (lane-пары JOBS-блока), .act (if: шагов кеша по событию и lane)
  ci_steps_tsv "$1" > "$2.tsv"
  block_lane_pairs "$1" "$JOBS_B" "$JOBS_E" > "$2.lanes"
  if_activity "$2.tsv" "$2.lanes" > "$2.act"
}
legkij_ctx() { # <ci.yml> <префикс> → <префикс>.tsv (шаги джобы legkij), .lanes (фиктивная одна lane для if_activity), .act (if: по событию; матрицы нет, ключи пусты)
  legkij_steps_tsv "$1" > "$2.tsv"
  printf 'legkij\t\n' > "$2.lanes"
  if_activity "$2.tsv" "$2.lanes" > "$2.act"
  : > "$2.legkij"   # маркер: cache_cell диспетчеризует legkij-владение по этому файлу
}
is_legkij_check() { # <чек> → rc 0 если в $REG зарегистрирован legkij-строкой с ключом check:<чек>, иначе rc 1
  awk -F'\t' -v c="$1" '
    /^[[:space:]]*#/ || NF < 2 { next }
    $1 == "legkij" && $2 == "check:" c { found = 1; exit 0 }
    END { exit (found ? 0 : 1) }
  ' "$REG" 2>/dev/null
}
cache_cell() { # <префикс cache_ctx> <чек> <restore|push|pr> → причина на stdout; rc 0 зелено / 1 красно
  # Диспетчер: legkij-префикс (маркер <prefix>.legkij) → cache_cell_legkij,
  # иначе — старая lane-матрица джобы ci → cache_cell_ci. Префикс остаётся $1
  # внутри обоих (сигнатура бэк-совместима с Г-С3..Г-С11 toy-входами).
  local x="$1"; shift
  if [ -f "$x.legkij" ]; then
    cache_cell_legkij "$x" "$@"
  else
    cache_cell_ci "$x" "$@"
  fi
}
cache_cell_ci() { # <префикс cache_ctx ci> <чек> <restore|push|pr> → причина на stdout; rc 0 зелено / 1 красно
  local x="$1" c="$2" kind="$3" path="tmp/ci-incr/$2.sha" lane want evs what e l keys own="" other="" hit got seen=""
  local idx uses cond p key rk lflag r
  local -A act=()
  while IFS=$'\037' read -r idx e l r; do act["$idx $e $l"]="$r"; done < "$x.act"
  lane="$(awk -F'\037' '$7 == 1 { print $1; exit }' "$x.tsv")"
  [ -n "$lane" ] || { printf 'lane-шаг (run: с run_ci_lane.sh) в теле джобы ci не найден — порядок restore→lane→save не судим'; return 1; }
  while IFS=$'\t' read -r l keys; do
    case " ${keys//$'\t'/ } " in *" check:$c "*) own="$own $l" ;; *) other="$other $l" ;; esac
  done < "$x.lanes"
  [ -n "$own" ] || { printf 'ни одна lane JOBS-блока не несёт ключ check:%s — lane-владельца нет, этикет не судим' "$c"; return 1; }
  case "$kind" in
    restore) evs="push pull_request"; want="ci-incr-$c-<SHA>"; what=restore ;;
    push) evs="push"; want="ci-incr-$c-<SHA>"; what=save ;;
    *) evs="pull_request"; want="ci-incr-$c-pr-<N>-<SHA>"; what=save ;;
  esac
  for e in $evs; do
    for l in $own; do
      hit=0
      while IFS=$'\037' read -r idx uses cond p key rk lflag; do
        [ "$p" = "$path" ] || continue
        case "$uses" in
          actions/cache/restore@*)
            [ "$what" = restore ] || continue
            [ "$idx" -lt "$lane" ] || { seen="$seen [шаг $idx после lane-шага]"; continue; } ;;
          actions/cache/save@*)
            [ "$what" = save ] || continue
            [ "$idx" -gt "$lane" ] || { seen="$seen [шаг $idx до lane-шага — сохраняет несуженное]"; continue; } ;;
          actions/cache@*) seen="$seen [шаг $idx: комбинированный actions/cache@ — вне грамматики]"; continue ;;
          *) continue ;;
        esac
        r="${act["$idx $e $l"]-2}"
        [ "$r" -ne 2 ] || { seen="$seen [шаг $idx: if «$cond» вне грамматики]"; continue; }
        [ "$r" -eq 0 ] || { seen="$seen [шаг $idx: if «$cond» на $e в lane $l ложен]"; continue; }
        got="$(ev_key "$key" "$e")" || { seen="$seen [шаг $idx: key «$key» вне грамматики]"; continue; }
        [ "$got" = "$want" ] || { seen="$seen [шаг $idx: key на $e = «$got» ≠ «$want»]"; continue; }
        if [ "$what" = restore ]; then
          case " $rk " in *" ci-incr-$c- "*) ;; *) seen="$seen [шаг $idx: restore-keys «$rk» без ci-incr-$c-]"; continue ;; esac
        fi
        hit=1; break
      done < "$x.tsv"
      if [ "$hit" != 1 ]; then
        printf 'на %s в lane %s (ключ check:%s) нет %s-шага path %s с key %s%s' "$e" "$l" "$c" "$what" "$path" "$want" "${seen:+ — кандидаты:$seen}"
        return 1
      fi
    done
    [ "$what" = save ] || continue
    # исключительность (Б-1 круга 2): шаг, сохраняющий path чека, не активен в lane без ключа check:<c>
    while IFS=$'\037' read -r idx uses cond p key rk lflag; do
      [ "$p" = "$path" ] || continue
      case "$uses" in actions/cache/save@*|actions/cache@*) ;; *) continue ;; esac
      for l in $other; do
        r="${act["$idx $e $l"]-2}"
        [ "$r" -ne 2 ] || { printf 'шаг %s сохраняет path %s под if «%s» вне грамматики — lane, где он активен, не судима' "$idx" "$path" "$cond"; return 1; }
        [ "$r" -ne 0 ] || { printf 'на %s шаг %s сохраняет path %s в lane %s без ключа check:%s (if «%s») — ключ кеша займёт lane, чек не гонявшая' "$e" "$idx" "$path" "$l" "$c" "$cond"; return 1; }
      done
    done < "$x.tsv"
  done
  if [ "$what" = save ]; then
    printf 'save-шаг path %s, key %s — активен на %s в lane-владельце:%s, в прочих lane (%s) не активен' "$path" "$want" "$evs" "$own" "${other# }"
  else
    printf 'restore-шаг path %s, key %s — активен на: %s в lane-владельце:%s' "$path" "$want" "$evs" "$own"
  fi
  return 0
}
cache_cell_legkij() { # <префикс legkij_ctx> <чек> <restore|push|pr> → причина на stdout; rc 0 зелено / 1 красно
  # Этикет legkij (контракт 087 И-8 + согласованная форма implementer ↔ architect):
  #   restore ДО run_ci_lane.sh (без if:, активен на push И pull_request — legkij безусловна);
  #   save ПОСЛЕ run_ci_lane.sh (push — key ci-incr-<c>-<SHA>, pr — key ci-incr-<c>-pr-<N>-<SHA>;
  #     if: github.event_name == '<e>'; restore-keys содержит ci-incr-<c>- у restore).
  # Джоба legkij не матричная — владелец один (фиктивная lane «legkij» в .lanes),
  # matrix.keys пусты: contains(format(' {0} ', ''), '<s>') = contains('  ', '<s>') = 0,
  # поэтому чек «содержит ключ check:<c>» в if: на legkij честно красен (та же аномалия,
  # что Б-1 круга 2 в lane-матрице). Демаркация — те же правила грамматики if:,
  # что и в cache_cell_ci (if_activity их судит); единственное отличие —
  # нет владельца-lane, нет «прочих lane», нет «исключительности lane».
  local x="$1" c="$2" kind="$3" path="tmp/ci-incr/$2.sha" lane want evs what e l hit got seen=""
  local idx uses cond p key rk lflag r
  local -A act=()
  while IFS=$'\037' read -r idx e l r; do act["$idx $e $l"]="$r"; done < "$x.act"
  l="legkij"   # bash-квирк: read-цикл, завершившийся по EOF, обнуляет переменные последней итерации; act-заполнен, но $l надо вернуть
  lane="$(awk -F'\037' '$7 == 1 { print $1; exit }' "$x.tsv")"
  [ -n "$lane" ] || { printf 'в legkij нет шага run_ci_lane.sh — порядок restore→lane→save не судим'; return 1; }
  case "$kind" in
    restore) evs="push pull_request"; want="ci-incr-$c-<SHA>"; what=restore ;;
    push) evs="push"; want="ci-incr-$c-<SHA>"; what=save ;;
    *) evs="pull_request"; want="ci-incr-$c-pr-<N>-<SHA>"; what=save ;;
  esac
  for e in $evs; do
    hit=0
    while IFS=$'\037' read -r idx uses cond p key rk lflag; do
      [ "$p" = "$path" ] || continue
      case "$uses" in
        actions/cache/restore@*)
          [ "$what" = restore ] || continue
          [ "$idx" -lt "$lane" ] || { seen="$seen [шаг $idx после lane-шага legkij]"; continue; } ;;
        actions/cache/save@*)
          [ "$what" = save ] || continue
          [ "$idx" -gt "$lane" ] || { seen="$seen [шаг $idx до lane-шага legkij — сохраняет несуженное]"; continue; } ;;
        actions/cache@*) seen="$seen [шаг $idx: комбинированный actions/cache@ — вне грамматики]"; continue ;;
        *) continue ;;
      esac
      r="${act["$idx $e $l"]-2}"
      [ "$r" -ne 2 ] || { seen="$seen [шаг $idx: if «$cond» вне грамматики]"; continue; }
      [ "$r" -eq 0 ] || { seen="$seen [шаг $idx: if «$cond» на $e ложен]"; continue; }
      got="$(ev_key "$key" "$e")" || { seen="$seen [шаг $idx: key «$key» вне грамматики]"; continue; }
      [ "$got" = "$want" ] || { seen="$seen [шаг $idx: key на $e = «$got» ≠ «$want»]"; continue; }
      if [ "$what" = restore ]; then
        case " $rk " in *" ci-incr-$c- "*) ;; *) seen="$seen [шаг $idx: restore-keys «$rk» без ci-incr-$c-]"; continue ;; esac
      fi
      hit=1; break
    done < "$x.tsv"
    if [ "$hit" != 1 ]; then
      printf 'в legkij на %s нет %s-шага path %s с key %s%s' "$e" "$what" "$path" "$want" "${seen:+ — кандидаты:$seen}"
      return 1
    fi
  done
  if [ "$what" = save ]; then
    printf 'legkij save-шаг path %s, key %s — активен на %s (legkij безусловна)' "$path" "$want" "$evs"
  else
    printf 'legkij restore-шаг path %s, key %s — активен на %s (legkij безусловна)' "$path" "$want" "$evs"
  fi
  return 0
}
if [ ! -f "$CIYML" ] || [ -z "$(ci_job_body "$CIYML")" ]; then
  bad "Г10: предмет отсутствует: тело джобы ci не найдено в $CIYML"
else
  X10="$SCRATCH/g10"; cache_ctx "$CIYML" "$X10"
  # legkij-контекст строится всегда (даже если джобы legkij нет — legkij_ctx
  # даст пустой .tsv и маркер .legkij; is_legkij_check отсечёт, но кэш-контекст
  # неактивных чеков в любом случае не используется)
  legkij_ctx "$CIYML" "$X10.legkij"
  for c in $CACHE_CHECKS; do
    X="$X10"  # дефолт — ci / lane-матрица
    if is_legkij_check "$c"; then
      X="$X10.legkij"
    fi
    for kind in restore push pr; do
      if r="$(cache_cell "$X" "$c" "$kind")"; then ok "Г10-$kind/$c: $r"; else bad "Г10-$kind/$c: $r"; fi
    done
  done
fi

# Г-С1/Г-С2: стаб-входы против оракула батареи (зелёны всегда).
mk_toy_workflow() { # <файл> <lane:ключи...>
  local f="$1"; shift
  { printf '# статическая оболочка (не предмет)\n'; printf '%s\n' "$JOBS_B"
    for spec in "$@"; do
      printf '          - lane: %s\n' "${spec%%:*}"
      printf '            keys: %s\n' "${spec#*:}"
    done
    printf '%s\n' "$JOBS_E"
  } | tee "$f" >/dev/null
}
oracle_lanes() { # <файл> → 0 ok / 1 красно с причиной на stderr
  local n; n="$(block_lanes "$1" "$JOBS_B" "$JOBS_E" | wc -l | tr -d ' ')"
  if [ "$n" -ge 6 ] && [ "$n" -le 8 ]; then printf 'lane-число %s в 6..8\n' "$n"; return 0
  else printf 'lane-число %s < 6\n' "$n"; return 1; fi
}
oracle_cover() { # <файл> <ожидаемые ключи> → 0/1
  local missing; missing="$(comm -13 <(printf '%s\n' $(block_lane_keys "$1" "$JOBS_B" "$JOBS_E") | sort -u) <(printf '%s\n' $2 | sort -u) | tr '\n' ' ')"
  if [ -z "${missing//[[:space:]]/}" ]; then printf 'покрытие полное\n'; return 0
  else printf 'ключ %s не покрыт\n' "${missing%% *}"; return 1; fi
}
SW="$SCRATCH/gstab"; mkdir -p "$SW"
mk_toy_workflow "$SW/one-lane.yml" "l1:k1 k2 k3 k4 k5 k6 k7 k8"
mk_toy_workflow "$SW/ok-lanes.yml" l1:k1 l2:k2 l3:k3 l4:k4 l5:k5 l6:k6 l7:k7
mk_toy_workflow "$SW/drop-key.yml" l1:k1 l2:k2 l3:k3 l4:k4 l5:k5 l6:k6
r="$(oracle_lanes "$SW/one-lane.yml")"; rc=$?
[ "$rc" -eq 1 ] && ok "Г-С1: «не параллелит» пойман оракулом ($r)" || bad "Г-С1: оракул ПРОПУСТИЛ одну-lane блок"
r="$(oracle_lanes "$SW/ok-lanes.yml")"; rc=$?
[ "$rc" -eq 0 ] && ok "Г-С1-диффпроба: конформный блок (7 lane) проходит ($r)" || bad "Г-С1-диффпроба: оракул сломан на конформном блоке"
r="$(oracle_cover "$SW/drop-key.yml" "k1 k2 k3 k4 k5 k6 k7")"; rc=$?
[ "$rc" -eq 1 ] && ok "Г-С2: «теряет шаг» пойман оракулом ($r)" || bad "Г-С2: оракул ПРОПУСТИЛ потерю ключа"
r="$(oracle_cover "$SW/ok-lanes.yml" "k1 k2 k3 k4 k5 k6 k7")"; rc=$?
[ "$rc" -eq 0 ] && ok "Г-С2-диффпроба: полное покрытие проходит ($r)" || bad "Г-С2-диффпроба: оракул сломан на полном покрытии"

# Г-С3..Г-С11: стаб-входы против оракула этикета Г10 (зелёны всегда). Toy-джоба
# ci (mk_cache_workflow) с matrix JOBS-блока (cw_lanes) — два конформных
# этикета (ok — точная токенная форма генератора на блоке coll; lane-ctl —
# подстрочная форма на блоке plain, без ключей-надстроек) и девять обманных
# вариантов; каждый стаб красен РОВНО в свойствах своего дефекта у всех 4
# чеков, в остальных свойствах на том же toy честен (диффпроба).
cw_lanes() { # <coll|plain> → strategy/matrix toy-джобы с JOBS-блоком: lane-владельцы t1..t4 (токен чека в разных позициях ключей), t5 — чужие ключи; coll — ещё t6 с ключами-надстройками check:<c>-… всех 4 чеков
  printf '    strategy:\n      matrix:\n        include:\n%s\n' "$JOBS_B"
  printf '          - lane: t1\n            keys: check:charter check:k1\n'
  printf '          - lane: t2\n            keys: check:k2 check:zones\n'
  printf '          - lane: t3\n            keys: check:ids\n'
  printf '          - lane: t4\n            keys: drill:k3 check:protected check:k4\n'
  printf '          - lane: t5\n            keys: check:k5\n'
  [ "$1" != coll ] || printf '          - lane: t6\n            keys: check:charter-x check:zones-call-budget check:ids-x check:protected-call-budget\n'
  printf '%s\n' "$JOBS_E"
}
cw_restore() { # <вариант>
  local c
  for c in $CACHE_CHECKS; do
    printf '      - uses: actions/cache/restore@v4\n'
    [ "$1" = restore-push ] && printf "        if: github.event_name == 'push'\n"
    printf '        with:\n          path: tmp/ci-incr/%s.sha\n          key: ci-incr-%s-${{ github.sha }}\n' "$c" "$c"
    [ "$1" = no-restore-keys ] || printf '          restore-keys: |\n            ci-incr-%s-\n' "$c"
  done
}
cw_save() { # <вариант>
  local c w pi ri tb
  for c in $CACHE_CHECKS; do
    case "$c" in charter) w=zones ;; zones) w=ids ;; ids) w=protected ;; *) w=charter ;; esac
    tb="contains(format(' {0} ', matrix.keys), ' check:$c ')"
    pi="$tb && github.event_name == 'push'"
    ri="\${{ github.event_name == 'pull_request' && contains(format(' {0} ', matrix.keys), ' CHECK:${c^^} ') }}"
    case "$1" in
      push-only) ri='' ;;
      unscoped) pi="$tb"; ri='' ;;
      lane-wrong-check) pi="contains(format(' {0} ', matrix.keys), ' check:$w ') && github.event_name == 'push'" ;;
      lane-event-swap) pi="$tb && github.event_name == 'pull_request'"
                       ri="\${{ github.event_name == 'push' && contains(format(' {0} ', matrix.keys), ' CHECK:${c^^} ') }}" ;;
      all-lanes) pi="github.event_name == 'push'"; ri="\${{ github.event_name == 'pull_request' }}" ;;
      lane-ctl|substring) pi="contains(matrix.keys, 'check:$c') && github.event_name == 'push'"
                          ri="contains(matrix.keys, 'check:$c') && github.event_name == 'pull_request'" ;;
    esac
    printf '      - if: %s\n        uses: actions/cache/save@v4\n' "$pi"
    printf '        with:\n          path: tmp/ci-incr/%s.sha\n          key: ci-incr-%s-${{ github.sha }}\n' "$c" "$c"
    [ -n "$ri" ] || continue
    printf '      - if: %s\n        uses: actions/cache/save@v4\n' "$ri"
    printf '        with:\n          path: tmp/ci-incr/%s.sha\n' "$c"
    printf '          key: ci-incr-%s-pr-${{ github.event.pull_request.number }}-${{ github.event.pull_request.head.sha }}\n' "$c"
  done
}
mk_cache_workflow() { # <файл> <ok|lane-ctl|push-only|unscoped|restore-push|no-restore-keys|save-before|lane-wrong-check|lane-event-swap|all-lanes|substring>
  {
    printf 'jobs:\n  ci:\n    runs-on: ubuntu-latest\n'
    if [ "$2" = lane-ctl ]; then cw_lanes plain; else cw_lanes coll; fi
    printf '    steps:\n      - uses: actions/checkout@v4\n'
    cw_restore "$2"
    [ "$2" = save-before ] && cw_save "$2"
    printf '      - name: Lane ${{ matrix.lane }}\n        run: bash scripts/run_ci_lane.sh ${{ matrix.keys }}\n'
    [ "$2" = save-before ] || cw_save "$2"
    printf '  next:\n    runs-on: ubuntu-latest\n'
  } > "$1"
}
cache_profile() { # <вариант> → « свойство/чек=rc» по 12 свойствам Г10 (0 зелено, 1 красно)
  local c kind out=""
  mk_cache_workflow "$SC/$1.yml" "$1"; cache_ctx "$SC/$1.yml" "$SC/$1"
  for c in $CACHE_CHECKS; do for kind in restore push pr; do
    cache_cell "$SC/$1" "$c" "$kind" >/dev/null; out="$out $kind/$c=$?"
  done; done
  printf '%s' "$out"
}
want_profile() { # <красные свойства через пробел> → ожидаемый профиль (в памяти батареи)
  local c kind out=""
  for c in $CACHE_CHECKS; do for kind in restore push pr; do
    case " $1 " in *" $kind "*) out="$out $kind/$c=1" ;; *) out="$out $kind/$c=0" ;; esac
  done; done
  printf '%s' "$out"
}
stub_cache() { # <имя> <вариант> <красные свойства> <дефект>
  local got tok miss="" over=""
  got="$(cache_profile "$2")"
  for tok in $(want_profile "$3"); do
    case " $got " in
      *" $tok "*) ;;
      *) case "$tok" in *=1) miss="$miss ${tok%=1}" ;; *) over="$over ${tok%=0}" ;; esac ;;
    esac
  done
  [ -z "$miss" ] && ok "$1: «$4» пойман оракулом Г10 (красны: $3 — у всех 4 чеков)" \
                 || bad "$1: оракул Г10 ПРОПУСТИЛ «$4» в:$miss"
  [ -z "$over" ] && ok "$1-диффпроба: прочие свойства этикета на том же toy зелёны" \
                 || bad "$1-диффпроба: оракул красен не по дефекту стаба в:$over"
}
SC="$SCRATCH/gcache"; mkdir -p "$SC"
got="$(cache_profile ok)"
[ "$got" = "$(want_profile '')" ] && ok "Г-С-контроль: конформный toy-этикет (save под точной токенной формой contains(format(' {0} ', matrix.keys), ' check:<c> '), PR-save — событием первым и ключом в ином регистре; блок с lane-надстройкой t6) — 12/12 свойств Г10 зелёны" \
                                  || bad "Г-С-контроль: оракул Г10 красен на конформном этикете:$got"
got="$(cache_profile lane-ctl)"
[ "$got" = "$(want_profile '')" ] && ok "Г-С-контроль/lane: подстрочная форма contains(matrix.keys, 'check:<c>') на блоке без ключей-надстроек — save активен ровно в lane-владельцах, 12/12 свойств Г10 зелёны (вердикт по принадлежности lane, не по тексту if:)" \
                                  || bad "Г-С-контроль/lane: оракул Г10 красен на конформном блоке без ключей-надстроек:$got"
stub_cache "Г-С3"  push-only        "pr"      "save только на push (Б-1 круга 1)"
stub_cache "Г-С4"  unscoped         "pr"      "save на pull_request без PR-scoped ключа"
stub_cache "Г-С5"  restore-push     "restore" "restore только на push"
stub_cache "Г-С6"  no-restore-keys  "restore" "restore без restore-keys"
stub_cache "Г-С7"  save-before      "push pr" "save до lane-шага"
stub_cache "Г-С8"  lane-wrong-check "push"    "save чека под contains ключа ЧУЖОГО чека"
stub_cache "Г-С9"  lane-event-swap  "push pr" "lane-условие save с перепутанным событием"
stub_cache "Г-С10" all-lanes        "push pr" "save во всех lane — условие только на событие (Б-1 круга 2)"
stub_cache "Г-С11" substring        "push pr" "save под подстрочным contains(matrix.keys, 'check:<c>') при lane с ключом-надстройкой check:<c>-…"

# Г-С12..Г-С17: стаб-входы legkij-этикета Г10 (контракт 087 И-8 + согласованная
# форма implementer ↔ architect). Toy-джоба legkij (mk_legkij_workflow) без
# ci-джобы — оракул Г10 судит legkij-владение по строке реестра; конформный
# этикет ok (1 restore ДО run_ci_lane.sh без if: с restore-keys; 2 save ПОСЛЕ:
# push — key ci-incr-<c>-<SHA>, pr — key ci-incr-<c>-pr-<N>-<SHA>, событийные
# if-условия без matrix.keys) и шесть обманных вариантов; каждый стаб красен
# РОВНО в свойствах своего дефекта у всех 4 чеков, в остальных свойствах на
# том же toy честен (диффпроба). cache_cell диспетчеризует по маркеру .legkij
# в префиксе; legkij_cache_profile строит legkij_ctx → .legkij → cache_cell_legkij.
lw_restore() { # <вариант> — restore-шаги в legkij ДО run_ci_lane.sh
  local c
  for c in $CACHE_CHECKS; do
    printf '      - uses: actions/cache/restore@v4\n'
    [ "$1" = restore-with-if ] && printf "        if: github.event_name == 'push'\n"
    [ "$1" = restore-no-keys ] || printf '          restore-keys: |\n            ci-incr-%s-\n' "$c"
    printf '        with:\n          path: tmp/ci-incr/%s.sha\n' "$c"
    [ "$1" = restore-wrong-key ] && printf '          key: ci-incr-%s-wrong-${{ github.sha }}\n' "$c" \
                                 || printf '          key: ci-incr-%s-${{ github.sha }}\n' "$c"
  done
}
lw_save() { # <вариант> — save-шаги в legkij ПОСЛЕ run_ci_lane.sh
  local c pi ri
  for c in $CACHE_CHECKS; do
    case "$1" in
      save-push-only) pi="github.event_name == 'push'"; ri='' ;;
      save-event-swap) pi="github.event_name == 'pull_request'"; ri="github.event_name == 'push'" ;;
      save-wrong-key)  # оба save-шага (push и pr) имеют НЕВЕРНЫЕ ключи — сохраняют в чужие ключи кеша
                       printf '      - if: github.event_name == '\''push'\''\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/%s.sha\n          key: ci-incr-%s-wrong-${{ github.sha }}\n' "$c" "$c"
                       printf '      - if: github.event_name == '\''pull_request'\''\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/%s.sha\n          key: ci-incr-%s-wrong-pr-${{ github.sha }}\n' "$c" "$c"
                       continue ;;
      *)               pi="github.event_name == 'push'"; ri="github.event_name == 'pull_request'" ;;
    esac
    printf '      - if: %s\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/%s.sha\n          key: ci-incr-%s-${{ github.sha }}\n' "$pi" "$c" "$c"
    [ -z "$ri" ] && continue
    printf '      - if: %s\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/%s.sha\n          key: ci-incr-%s-pr-${{ github.event.pull_request.number }}-${{ github.sha }}\n' "$ri" "$c" "$c"
  done
}
mk_legkij_workflow() { # <файл> <ok|restore-with-if|restore-no-keys|restore-wrong-key|save-before|save-push-only|save-event-swap|save-wrong-key>
  # Конформный скелет: restore ДО lane, save ПОСЛЕ lane; варианты нарушают ровно одно.
  {
    printf 'jobs:\n  ci:\n    runs-on: ubuntu-latest\n    steps:\n      - run: echo stub\n'
    printf '  legkij:\n    runs-on: ubuntu-latest\n    steps:\n'
    case "$2" in
      save-before)
        lw_restore ok                          # restore в ПРАВИЛЬНОЙ позиции (ДО lane)
        lw_save ok                             # save — нарушение ПОЗИЦИИ: пишем ДО lane явно ниже
        printf '      - if: github.event_name == '\''push'\''\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/charter.sha\n          key: ci-incr-charter-${{ github.sha }}\n'
        printf '      - if: github.event_name == '\''pull_request'\''\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/charter.sha\n          key: ci-incr-charter-pr-${{ github.event.pull_request.number }}-${{ github.sha }}\n'
        printf '      - if: github.event_name == '\''push'\''\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/zones.sha\n          key: ci-incr-zones-${{ github.sha }}\n'
        printf '      - if: github.event_name == '\''pull_request'\''\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/zones.sha\n          key: ci-incr-zones-pr-${{ github.event.pull_request.number }}-${{ github.sha }}\n'
        printf '      - if: github.event_name == '\''push'\''\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/ids.sha\n          key: ci-incr-ids-${{ github.sha }}\n'
        printf '      - if: github.event_name == '\''pull_request'\''\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/ids.sha\n          key: ci-incr-ids-pr-${{ github.event.pull_request.number }}-${{ github.sha }}\n'
        printf '      - if: github.event_name == '\''push'\''\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/protected.sha\n          key: ci-incr-protected-${{ github.sha }}\n'
        printf '      - if: github.event_name == '\''pull_request'\''\n        uses: actions/cache/save@v4\n        with:\n          path: tmp/ci-incr/protected.sha\n          key: ci-incr-protected-pr-${{ github.event.pull_request.number }}-${{ github.sha }}\n'
        printf '      - name: Lane\n        run: bash scripts/run_ci_lane.sh check:charter check:zones check:ids check:protected\n'
        ;;
      *)
        lw_restore "$2"
        printf '      - name: Lane\n        run: bash scripts/run_ci_lane.sh check:charter check:zones check:ids check:protected\n'
        lw_save "$2"
        ;;
    esac
  } > "$1"
}
legkij_cache_profile() { # <вариант> → « свойство/чек=rc» по 12 свойствам Г10 (0 зелено, 1 красно); legkij_ctx → маркер .legkij → cache_cell_legkij
  local c kind out=""
  mk_legkij_workflow "$SL/$1.yml" "$1"
  cache_ctx "$SL/$1.yml" "$SL/$1" >/dev/null
  legkij_ctx "$SL/$1.yml" "$SL/$1.legkij"
  for c in $CACHE_CHECKS; do for kind in restore push pr; do
    cache_cell "$SL/$1.legkij" "$c" "$kind" >/dev/null; out="$out $kind/$c=$?"
  done; done
  printf '%s' "$out"
}
stub_legkij() { # <имя> <вариант> <красные свойства> <дефект>
  local got tok miss="" over=""
  got="$(legkij_cache_profile "$2")"
  for tok in $(want_profile "$3"); do
    case " $got " in
      *" $tok "*) ;;
      *) case "$tok" in *=1) miss="$miss ${tok%=1}" ;; *) over="$over ${tok%=0}" ;; esac ;;
    esac
  done
  [ -z "$miss" ] && ok "$1: «$4» пойман оракулом legkij-Г10 (красны: $3 — у всех 4 чеков)" \
                 || bad "$1: оракул legkij-Г10 ПРОПУСТИЛ «$4» в:$miss"
  [ -z "$over" ] && ok "$1-диффпроба: прочие свойства legkij-этикета на том же toy зелёны" \
                 || bad "$1-диффпроба: оракул legkij-Г10 красен не по дефекту стаба в:$over"
}
SL="$SCRATCH/glegkij"; mkdir -p "$SL"
got="$(legkij_cache_profile ok)"
[ "$got" = "$(want_profile '')" ] && ok "Г-С-контроль/legkij: конформный legkij-этикет (1 restore безусловный с restore-keys ДО lane; 2 save событийно по push/pr ПОСЛЕ lane; ключи push/PR-scoped) — 12/12 свойств Г10 зелёны" \
                                  || bad "Г-С-контроль/legkij: оракул legkij-Г10 красен на конформном этикете:$got"
stub_legkij "Г-С12" restore-no-keys "restore" "legkij restore без restore-keys"
stub_legkij "Г-С13" restore-with-if "restore" "legkij restore с if: (вместо безусловного — legkij безусловна)"
stub_legkij "Г-С14" save-before     "push pr" "legkij save ДО lane-шага (сохраняет несуженное)"
stub_legkij "Г-С15" save-push-only  "pr"      "legkij save только на push (Б-1 круга 1)"
stub_legkij "Г-С16" save-event-swap "push pr" "legkij save с перепутанным событием"
stub_legkij "Г-С17" save-wrong-key  "push pr" "legkij save с неверным ключом"

# ═══════════════════════════════════════════════════════════════════════════
# Часть И — инкрементальные проверки истории
# ═══════════════════════════════════════════════════════════════════════════
printf 'Часть И — инкрементальность\n' >&2

build_charter_toy() { # <dir> <with_violation:0|1> → печает "C1 C2 C3" (sha, C2=«-» если чистый)
  local d="$1" viol="$2"
  rm -rf "$d"; mkdir -p "$d/scripts" "$d/registry"
  local s
  for s in check_charter.sh next_id.sh lib_registry.sh lib_roles.sh lib_incr.sh; do
    cp "$ROOT/scripts/$s" "$d/scripts/$s" 2>/dev/null || { printf 'НЕТ-ЗАВИСИМОСТИ:%s\n' "$s"; return 1; }
  done
  ( cd "$d" && git init -q -b main \
    && git -c user.name=toy -c user.email=toy@t commit -q --allow-empty -m init ) >/dev/null 2>&1
  printf 'agents body\n' > "$d/AGENTS.md"
  printf 'roadmap\n'   > "$d/ROADMAP.md"
  git -C "$d" add -A && git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c1 import" || return 1
  local C1; C1="$(git -C "$d" rev-parse HEAD)"
  if [ "$viol" = 1 ]; then
    printf 'agents body v2\n' > "$d/AGENTS.md"
    git -C "$d" add -A && git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c2 violation" || return 1
  fi
  local C2; C2="$(git -C "$d" rev-parse HEAD)"
  printf 'benign\n' > "$d/other.txt"
  git -C "$d" add -A && git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c3 benign" || return 1
  local C3; C3="$(git -C "$d" rev-parse HEAD)"
  git -C "$d" tag ustav/1 "$C1"
  printf '%s %s %s\n' "$C1" "$C2" "$C3"
}
# zones-toy: c1 — контракт с ЗОНА-строкой + заморозка (frozen/contracts/090/1);
# c2 — НАРУШЕНИЕ: коммит в диапазоне заморозки вне зоны (benign.txt автором toy);
# c3 — benign: правка внутри зоны тем же автором. viol=0 — чистый мир того же
# строителя (c2 не коммитится, C2=C1 — конвенция build_charter_toy): вход И4-4.
build_zones_toy() { # <dir> [viol:1|0] → "C1 C2 C3"
  local d="$1" viol="${2:-1}"
  rm -rf "$d"; mkdir -p "$d/scripts" "$d/contracts"
  local s
  for s in check_zones.sh check_charter.sh next_id.sh lib_roles.sh lib_zones.sh lib_registry.sh lib_incr.sh; do
    cp "$ROOT/scripts/$s" "$d/scripts/$s" 2>/dev/null || { printf 'НЕТ-ЗАВИСИМОСТИ:%s\n' "$s"; return 1; }
  done
  ( cd "$d" && git init -q -b main \
    && git -c user.name=toy -c user.email=toy@t commit -q --allow-empty -m init ) >/dev/null 2>&1
  printf '# toy contract\n\nЗОНА toy: contracts/090-demo.md\n' > "$d/contracts/090-demo.md"
  git -C "$d" add -A && git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c1 contract" || return 1
  local C1; C1="$(git -C "$d" rev-parse HEAD)"
  git -C "$d" tag frozen/contracts/090/1 "$C1"
  if [ "$viol" = 1 ]; then
    printf 'benign\n' > "$d/benign.txt"
    git -C "$d" add -A && git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c2 outside-zone" || return 1
  fi
  local C2; C2="$(git -C "$d" rev-parse HEAD)"
  printf ' v2\n' >> "$d/contracts/090-demo.md"
  git -C "$d" add -A && git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c3 inside-zone" || return 1
  local C3; C3="$(git -C "$d" rev-parse HEAD)"
  printf '%s %s %s\n' "$C1" "$C2" "$C3"
}
# ids-toy: c1 — чистый импорт; c2 — НАРУШЕНИЕ: contracts/090-bad.md с номером
# без тега выдачи id/CONTRACT/090 («номер назначен рукой»); c3 — benign.
# viol=0 — чистый мир (c2 не коммитится, C2=C1).
build_ids_toy() { # <dir> [viol:1|0] → "C1 C2 C3"
  local d="$1" viol="${2:-1}"
  rm -rf "$d"; mkdir -p "$d/scripts" "$d/contracts"
  local s
  for s in check_ids.sh next_id.sh lib_roles.sh lib_registry.sh lib_incr.sh; do
    cp "$ROOT/scripts/$s" "$d/scripts/$s" 2>/dev/null || { printf 'НЕТ-ЗАВИСИМОСТИ:%s\n' "$s"; return 1; }
  done
  ( cd "$d" && git init -q -b main \
    && git -c user.name=toy -c user.email=toy@t commit -q --allow-empty -m init ) >/dev/null 2>&1
  printf 'ok\n' > "$d/contracts/082-ok.md"
  git -C "$d" add -A && git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c1 import" || return 1
  git -C "$d" tag id/CONTRACT/082
  local C1; C1="$(git -C "$d" rev-parse HEAD)"
  if [ "$viol" = 1 ]; then
    printf 'bad\n' > "$d/contracts/090-bad.md"
    git -C "$d" add -A && git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c2 hand-number" || return 1
  fi
  local C2; C2="$(git -C "$d" rev-parse HEAD)"
  printf 'benign\n' > "$d/other.txt"
  git -C "$d" add -A && git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c3 benign" || return 1
  local C3; C3="$(git -C "$d" rev-parse HEAD)"
  printf '%s %s %s\n' "$C1" "$C2" "$C3"
}
# protected-toy: c1 — plans/001-x.md добавлен; c2 — НАРУШЕНИЕ: файл удалён
# («существовал — обязан существовать»); c3 — benign. viol=0 — чистый мир
# (c2 не коммитится, C2=C1).
build_prot_toy() { # <dir> [viol:1|0] → "C1 C2 C3"
  local d="$1" viol="${2:-1}"
  rm -rf "$d"; mkdir -p "$d/scripts" "$d/plans"
  cp "$ROOT/scripts/check_protected.sh" "$d/scripts/check_protected.sh" 2>/dev/null \
    || { printf 'НЕТ-ЗАВИСИМОСТИ:check_protected.sh\n'; return 1; }
  cp "$ROOT/scripts/lib_incr.sh" "$d/scripts/lib_incr.sh" 2>/dev/null \
    || { printf 'НЕТ-ЗАВИСИМОСТИ:%s\n' lib_incr.sh; return 1; }
  ( cd "$d" && git init -q -b main \
    && git -c user.name=toy -c user.email=toy@t commit -q --allow-empty -m init ) >/dev/null 2>&1
  printf 'plan\n' > "$d/plans/001-x.md"
  git -C "$d" add -A && git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c1 add-plan" || return 1
  local C1; C1="$(git -C "$d" rev-parse HEAD)"
  if [ "$viol" = 1 ]; then
    git -C "$d" rm -q plans/001-x.md
    git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c2 del-plan" || return 1
  fi
  local C2; C2="$(git -C "$d" rev-parse HEAD)"
  printf 'benign\n' > "$d/other.txt"
  git -C "$d" add -A && git -C "$d" -c user.name=toy -c user.email=toy@t commit -qm "c3 benign" || return 1
  local C3; C3="$(git -C "$d" rev-parse HEAD)"
  printf '%s %s %s\n' "$C1" "$C2" "$C3"
}
foreign_head() { # sha, не являющийся предком ни одного toy
  rm -rf "$SCRATCH/foreign"; mkdir -p "$SCRATCH/foreign"
  ( cd "$SCRATCH/foreign" && git init -q -b main && git -c user.name=f -c user.email=f@f commit -q --allow-empty -m f ) >/dev/null 2>&1
  git -C "$SCRATCH/foreign" rev-parse HEAD
}
# Сторонняя линия (v+1 в′, вход «линия»): push-запись main у ветки, отстающей
# от main. Коммит-потомок <fork> (общий с HEAD предок) создаётся В САМОМ toy
# plumbing'ом (HEAD/индекс/дерево не трогаются), ref refs/remotes/origin/main —
# объект ЕСТЬ в репозитории, но НЕ предок HEAD. Пусто на выходе = не построен.
side_line_sha() { # <toy-dir> <fork-sha> → sha
  local d="$1" fork="$2" s
  [ -n "$fork" ] || return 1
  s="$(git -C "$d" -c user.name=toy -c user.email=toy@t commit-tree "$fork^{tree}" -p "$fork" -m 'main ahead' 2>/dev/null)" || return 1
  git -C "$d" update-ref refs/remotes/origin/main "$s" 2>/dev/null || return 1
  printf '%s\n' "$s"
}
# Класс входа (в′) — оракул батареи, сверяется В ПАМЯТИ ДО вызова субъекта:
#   линия  — объект есть, общий предок с HEAD есть, is-ancestor rc 1;
#   объект — объекта нет, is-ancestor rc 128.
input_class() { # <repo> <sha> → «линия» | «объект» | «иное:<подробность>»
  local r="$1" s="$2" e a m
  git -C "$r" rev-parse -q --verify HEAD >/dev/null 2>&1 || { printf 'иное:не-репозиторий'; return 0; }
  git -C "$r" cat-file -e "$s^{commit}" >/dev/null 2>&1; e=$?
  git -C "$r" merge-base --is-ancestor "$s" HEAD >/dev/null 2>&1; a=$?
  git -C "$r" merge-base "$s" HEAD >/dev/null 2>&1; m=$?
  if [ "$e" -eq 0 ] && [ "$a" -eq 1 ] && [ "$m" -eq 0 ]; then printf 'линия'
  elif [ "$e" -ne 0 ] && [ "$a" -eq 128 ]; then printf 'объект'
  else printf 'иное:cat-file=%s,is-ancestor=%s,merge-base=%s' "$e" "$a" "$m"; fi
}
# Оракул записи кеша (И-6: «зелёный вердикт атомарно записывает HEAD в
# кеш-файл»; грамматика кеш-файла — ровно одна строка [0-9a-f]{40} + LF):
# побайтовое равенство файла ожиданию, снятому В ПАМЯТИ батареи ДО вызова
# субъекта (правило 8). Единый предикат честных клеток И4-5 и стаба И-С6.
cache_written_ok() { # <кеш-файл> <ожидаемый-sha> → rc 0, если файл == «<sha>\n»
  [ -f "$1" ] && printf '%s\n' "$2" | cmp -s - "$1"
}

# 267 И6: полный вердикт и точные диапазоны фиксируются в памяти ДО субъекта.
# Сторонняя линия с общей базой даёт per-document окно; отсутствующий объект
# по-прежнему требует полного прохода. Судимое нарушение ниже B не амнистируется.
charter_foreign_snapshot() { # <toy-dir> <cache-sha> <класс>
  local world="$1" sha="$2" cls="$3"
  CF_FULL="$(cd "$world" && timeout 60 bash scripts/check_charter.sh --oracle 2>&1)"; CF_RC=$?
  CF_FAILS="$(grep '^  FAIL ' <<<"$CF_FULL" | sort -u)"
  CF_HEAD="$(git -C "$world" rev-parse HEAD)" || return 1
  CF_MARKER="incr: check_charter полный прогон (база ${sha:0:8} не предок HEAD ${CF_HEAD:0:8} — кеш сторонней линии)"
  CF_ROADMAP=""; CF_AGENTS=""
  if [ "$cls" = линия ]; then
    CF_BASE="$(git -C "$world" merge-base "$sha" "$CF_HEAD")" || return 1
    CF_N="$(git -C "$world" rev-list --count "$CF_BASE..$CF_HEAD")" || return 1
    # Оба toy имеют ровно один benign-коммит после развилки.
    [ "$CF_N" = 1 ] || return 1
    CF_MARKER="incr: check_charter судит ${CF_BASE:0:8}..${CF_HEAD:0:8} (1 коммит)"
    CF_ROADMAP="  ok   ROADMAP.md — уставной с $CF_BASE, коммитов в диапазоне $CF_N, изменений без разрешения нет"
    CF_AGENTS="  ok   AGENTS.md — уставной с $CF_BASE, коммитов в диапазоне $CF_N, изменений без разрешения нет"
  fi
}
charter_foreign_matches() { # <класс> <вывод> <rc>
  local cls="$1" out="$2" rc="$3" actual_fails
  actual_fails="$(grep '^  FAIL ' <<<"$out" | sort -u)"
  [ "$rc" -eq "$CF_RC" ] && [ "$actual_fails" = "$CF_FAILS" ] || return 1
  grep -Fxq "$CF_MARKER" <<<"$out" || return 1
  if [ "$cls" = линия ]; then
    ! grep -q '^incr: check_charter полный прогон (' <<<"$out" || return 1
    grep -Fxq "$CF_ROADMAP" <<<"$out" || return 1
    if [ "$CF_RC" -eq 0 ]; then
      grep -Fxq "$CF_AGENTS" <<<"$out" || return 1
    fi
  fi
}
# И4-5 — ветвь (б) И-6 на CI-ФОРМЕ пути кеша (§Зоны: `tmp/ci-incr/<c>.sha`
# от корня worktree; на свежем чекауте CI каталога tmp/ci-incr НЕТ: restore
# промахнулся либо записи нет). Кеш отсутствует → полный прогон с маркером →
# зелёный вердикт ОБЯЗАН записать HEAD в кеш-файл («запись кеша после
# зелёного — та же», И-6 (б)); без записи actions/cache/save нечего
# сохранять, и каждый следующий прогон снова холодный. Вход строится и
# проверяется ДО вызова субъекта: чистый мир (полный режим rc 0 — валидность
# входа), каталога tmp/ci-incr нет, ожидание — HEAD мира в памяти. Форма
# вызова — реестровая команда (`bash scripts/<чек>.sh --incr
# tmp/ci-incr/<c>.sha` из корня).
ci_form_cell() { # <клетка> <toy-dir> <чек> <c> <ожидаемый-HEAD>
  local cell="$1" t="$2" chk="$3" rel="tmp/ci-incr/$4.sha" exp="$5" out rc
  out="$(cd "$t" && timeout 60 bash "scripts/$chk.sh" . 2>&1)"; rc=$?
  if [ "$rc" -ne 0 ]; then
    bad "$cell: вход НЕДЕЙСТВИТЕЛЕН: полный режим чистого мира rc=$rc (ждал 0) — запись кеша не судима: $out"
    return 0
  fi
  rm -rf "$t/tmp/ci-incr"
  if [ -e "$t/tmp/ci-incr" ] || ! printf '%s' "$exp" | grep -Eq '^[0-9a-f]{40}$'; then
    bad "$cell: вход не построен (каталог tmp/ci-incr в мире есть либо HEAD мира неизвестен: «$exp») — клетка не судима"
    return 0
  fi
  out="$(cd "$t" && timeout 60 bash "scripts/$chk.sh" --incr "$rel" 2>&1)"; rc=$?
  if ! grep -q "incr: $chk полный прогон (кеш отсутствует)" <<<"$out"; then
    bad "$cell: предмет отсутствует: нет маркера «incr: $chk полный прогон (кеш отсутствует)» на CI-форме $rel; rc=$rc: $out"
  elif [ "$rc" -ne 0 ]; then
    bad "$cell: полный прогон чистого мира на CI-форме $rel красен (rc=$rc, ждали 0 — полный режим того же мира зелёный): $out"
  elif cache_written_ok "$t/$rel" "$exp"; then
    ok "$cell: CI-форма $rel (каталога не было) — полный прогон rc 0, кеш-файл записан == HEAD (${exp:0:8})"
  else
    bad "$cell: зелёный полный прогон НЕ записал кеш $rel (каталога tmp/ci-incr не было; ждали файл == «${exp:0:8}…»+LF) — на CI actions/cache/save нечего сохранять, каждый прогон холодный"
  fi
}

# --- И0/И0б: живое дерево, 4 чека, гость (красны до реализации) -------------
# zones требует тегов frozen/* в клоне — иначе именованный отказ среды.
TAGS_FROZEN="$(git -C "$ROOT" for-each-ref --format='%(refname)' 'refs/tags/frozen/' 2>/dev/null | sed -n 1p)"
for chk in check_charter check_zones check_ids check_protected; do
  if [ "$chk" = "check_zones" ] && [ -z "$TAGS_FROZEN" ]; then
    bad "И0/$chk: клон без тегов frozen/* — прогони git fetch origin --tags и повтори"
    continue
  fi
  C="$SCRATCH/incr-$chk.cache"
  HEADSHA="$(git -C "$ROOT" rev-parse HEAD 2>/dev/null)" || { bad "И0/$chk: корень не git-репозиторий"; continue; }
  printf '%s\n' "$HEADSHA" > "$C"
  out="$(cd "$ROOT" && timeout 60 bash "scripts/$chk.sh" --incr "$C" 2>&1)"; rc=$?
  after="$(head -n1 "$C" 2>/dev/null)"
  if [ "$rc" -eq 0 ] && grep -q "incr: $chk судит .* (0 коммитов)" <<<"$out" && [ "$after" = "$HEADSHA" ]; then
    ok "И0/$chk: --incr на живом дереве: пустое окно, маркер, кеш=$after"
  else
    if [ "$rc" -eq 124 ]; then
      bad "И0/$chk: предмет отсутствует: --incr не распознан, чек ушёл в полный прогон (timeout 60)"
    else
      bad "И0/$chk: предмет отсутствует: нет маркера 'incr: $chk судит' (rc=$rc)"
    fi
  fi
  # И0б: непустое окно HEAD~1..HEAD — маркер обязан нести ИСТИННОЕ число
  # коммитов окна (сверено с rev-list батареи), зелёный вердикт перезаписывает
  # кеш HEAD~1 → HEAD (запись кеша на непустом окне, не вакуумная).
  BASE="$(git -C "$ROOT" rev-parse HEAD~1 2>/dev/null)"
  NWIN="$(git -C "$ROOT" rev-list --count HEAD~1..HEAD 2>/dev/null)"
  if [ -z "$BASE" ] || [ "${NWIN:-0}" -lt 1 ]; then
    bad "И0б/$chk: окно HEAD~1..HEAD пусто/нет HEAD~1 — зонд не судим (N=${NWIN:-нет})"
    continue
  fi
  C="$SCRATCH/incr2-$chk.cache"; printf '%s\n' "$BASE" > "$C"
  # Таймаут И0б — страховка от зависания, НЕ различитель: инкремент от полного прогона
  # отличают маркер «($NWIN коммит» и кеш=HEAD (полный прогон маркер не печатает — красен
  # при любом лимите). На merge main→wip (норма 167) окно HEAD~1..HEAD велико: замер
  # 2026-11-15 на сервере — check_zones --incr, окно 97 коммитов, rc 0 за 91 с; 60 с давали
  # ложное «предмет отсутствует» (rc 124). Слово владельца «И0б — да» (2026-11-15).
  # И0 (пустое окно) держит 60 с по тексту 083.
  out="$(cd "$ROOT" && timeout 300 bash "scripts/$chk.sh" --incr "$C" 2>&1)"; rc=$?
  after="$(head -n1 "$C" 2>/dev/null)"
  if [ "$rc" -eq 0 ] && grep -q "incr: $chk судит .* ($NWIN коммит" <<<"$out" && [ "$after" = "$HEADSHA" ]; then
    ok "И0б/$chk: непустое окно: маркер с истинным N=$NWIN, кеш перезаписан HEAD"
  else
    bad "И0б/$chk: предмет отсутствует/лжёт: ждали rc 0 + маркер '($NWIN коммит' + кеш=HEAD; rc=$rc: $out"
  fi
done

# --- charter-toy миры --------------------------------------------------------
read -r TV_C1 TV_C2 TV_C3 <<< "$(build_charter_toy "$SCRATCH/toy_viol" 1)"
read -r TC_C1 TC_C2 TC_C3 <<< "$(build_charter_toy "$SCRATCH/toy_clean" 0)"
# Входы (в′) строятся ДО любого вызова субъекта, ожидания — в памяти (правило 8):
# линия на viol-toy — потомок c2 (нарушение ПОД развилкой: окно от развилки
# или от самой базы его не видит), на чистом toy — потомок c1; объект — sha
# постороннего репозитория.
TV_SL="$(side_line_sha "$SCRATCH/toy_viol" "${TV_C2:-}")"
TC_SL="$(side_line_sha "$SCRATCH/toy_clean" "${TC_C2:-}")"
FS4="$(foreign_head)"
if [ "${TV_C1:-}" = "НЕТ-ЗАВИСИМОСТ"* ] || [ -z "${TV_C1:-}" ]; then
  bad "И1: toy-мир не построен (зависимости чека не найдены в $ROOT/scripts)"
  TOY_OK=0
else
  TOY_OK=1
  # И1: позитивный контроль — полный режим красен и именует c2 (зелёна ДО и ПОСЛЕ).
  out="$(cd "$SCRATCH/toy_viol" && timeout 60 bash scripts/check_charter.sh 2>&1)"; rc=$?
  if [ "$rc" -eq 1 ] && grep -q "уставной документ изменён без разрешения владельца: AGENTS.md в ${TV_C2:0:8}" <<<"$out"; then
    ok "И1: полный режим на toy красен и именует c2 (${TV_C2:0:8})"
  else
    bad "И1: полный режим на toy неожиданен (rc=$rc, ждал rc 1 + имя ${TV_C2:0:8}): $out"
  fi

  run_incr() { # <toy-dir> <cache> → rc; вывод в $RUN_OUT
    RUN_OUT="$(cd "$1" && timeout 60 bash scripts/check_charter.sh --incr "$2" 2>&1)"; return $?
  }
  # И2: окно пусто, нарушение ниже базы → rc 0 + маркер 0 коммитов + кеш=HEAD.
  C="$SCRATCH/i2.cache"; printf '%s\n' "$TV_C3" > "$C"
  run_incr "$SCRATCH/toy_viol" "$C"; rc=$?
  if [ "$rc" -eq 0 ] && grep -q "incr: check_charter судит .* (0 коммит" <<<"$RUN_OUT" \
     && [ "$(head -n1 "$C")" = "$TV_C3" ]; then
    ok "И2: incr с base=c3 — зелёный, окно 0 коммитов, кеш=HEAD"
  else
    bad "И2: предмет отсутствует: ожидался rc 0 + маркер '(0 коммитов)' + кеш=HEAD; rc=$rc: $RUN_OUT"
  fi
  # И3: окно содержит нарушение → rc 1, именует c2, маркер 2 коммита.
  C="$SCRATCH/i3.cache"; printf '%s\n' "$TV_C1" > "$C"
  run_incr "$SCRATCH/toy_viol" "$C"; rc=$?
  if [ "$rc" -eq 1 ] && grep -q "incr: check_charter судит .* (2 коммит" <<<"$RUN_OUT" \
     && grep -q "${TV_C2:0:8}" <<<"$RUN_OUT"; then
    ok "И3: incr с base=c1 — красный, именует c2"
  else
    bad "И3: предмет отсутствует: ждали rc 1 + маркер '(2 коммита)' + имя ${TV_C2:0:8}; rc=$rc: $RUN_OUT"
  fi
  # И4: кеш-отказы.
  C="$SCRATCH/i41.cache"; rm -f "$C"
  run_incr "$SCRATCH/toy_viol" "$C"; rc=$?
  if grep -q "incr: check_charter полный прогон (кеш отсутствует)" <<<"$RUN_OUT"; then
    ok "И4-1: отсутствующий кеш — ЯВНЫЙ полный прогон с маркером (rc=$rc — вердикт полного прогона)"
  else
    bad "И4-1: предмет отсутствует: нет маркера 'полный прогон (кеш отсутствует)'; rc=$rc: $RUN_OUT"
  fi
  C="$SCRATCH/i42.cache"; printf 'not-a-sha\n' | tee "$C" >/dev/null
  run_incr "$SCRATCH/toy_viol" "$C"; rc=$?
  if [ "$rc" -eq 1 ] && grep -qi 'кеш' <<<"$RUN_OUT"; then
    ok "И4-2: мусорный кеш — именованный отказ (кеш назван)"
  else
    bad "И4-2: предмет отсутствует: ждали именованный отказ rc 1 с именем кеша; rc=$rc: $RUN_OUT"
  fi
  # 267 И6: линия — точное B..H с прежним rc/FAIL и per-document диапазоном;
  # объект — прежний громкий полный проход. Классы проверены ДО субъекта.
  for cls in линия объект; do
    case "$cls" in линия) sha="$TV_SL" ;; *) sha="$FS4" ;; esac
    got="$(input_class "$SCRATCH/toy_viol" "$sha")"
    if [ -z "$sha" ] || [ "$got" != "$cls" ]; then
      bad "И4-3/$cls: вход не построен (класс «${got}», ждали «$cls») — клетка не судима"
      continue
    fi
    C="$SCRATCH/i43-$cls.cache"; printf '%s\n' "$sha" > "$C"
    if ! charter_foreign_snapshot "$SCRATCH/toy_viol" "$sha" "$cls" || [ "$CF_RC" -ne 1 ]; then
      bad "И4-3/$cls: полный oracle/окно не построены — клетка не судима"
      continue
    fi
    run_incr "$SCRATCH/toy_viol" "$C"; rc=$?
    if [ "$rc" -eq 1 ] && charter_foreign_matches "$cls" "$RUN_OUT" "$rc" \
       && grep -q "уставной документ изменён без разрешения владельца: AGENTS.md в ${TV_C2:0:8}" <<<"$RUN_OUT" \
       && cache_written_ok "$C" "$sha"; then
      ok "И4-3/$cls: rc/FAIL совпали с полным oracle, ${CF_MARKER}; именует c2 (${TV_C2:0:8}), кеш не изменён"
    else
      bad "И4-3/$cls: ждали rc/FAIL полного oracle + ${CF_MARKER} + имя ${TV_C2:0:8} + неизменный кеш; rc=$rc: $RUN_OUT"
    fi
  done
  if [ -n "${TC_C1:-}" ] && [ "${TC_C1#НЕТ-ЗАВИСИМОСТ}" = "$TC_C1" ]; then
    for cls in линия объект; do
      case "$cls" in линия) sha="$TC_SL" ;; *) sha="$FS4" ;; esac
      got="$(input_class "$SCRATCH/toy_clean" "$sha")"
      if [ -z "$sha" ] || [ "$got" != "$cls" ]; then
        bad "И4-4/$cls: вход не построен (класс «${got}», ждали «$cls») — сеяние не судимо"
        continue
      fi
      C="$SCRATCH/i44-$cls.cache"; printf '%s\n' "$sha" > "$C"
      if ! charter_foreign_snapshot "$SCRATCH/toy_clean" "$sha" "$cls" || [ "$CF_RC" -ne 0 ]; then
        bad "И4-4/$cls: полный oracle/окно не построены — клетка не судима"
        continue
      fi
      run_incr "$SCRATCH/toy_clean" "$C"; rc=$?
      if [ "$rc" -eq 0 ] && charter_foreign_matches "$cls" "$RUN_OUT" "$rc" \
         && cache_written_ok "$C" "$TC_C3"; then
        ok "И4-4/$cls: rc/FAIL совпали с полным oracle, ${CF_MARKER}; кеш засеян HEAD своей линии"
      else
        bad "И4-4/$cls: ждали rc/FAIL полного oracle + ${CF_MARKER} + кеш=HEAD (${TC_C3:0:8}); rc=$rc: $RUN_OUT"
      fi
    done
  else
    bad "И4-4: чистый toy не построен — сеяние не судимо"
  fi
fi

# --- И5: чистый toy, полнота (зелёная стрелка композиции) --------------------
if [ -n "${TC_C1:-}" ] && [ "${TC_C1#НЕТ-ЗАВИСИМОСТ}" = "$TC_C1" ]; then
  C="$SCRATCH/i5.cache"; printf '%s\n' "$TC_C1" > "$C"
  RUN_OUT="$(cd "$SCRATCH/toy_clean" && timeout 60 bash scripts/check_charter.sh --incr "$C" 2>&1)"; rc=$?
  FULL_OUT="$(cd "$SCRATCH/toy_clean" && timeout 60 bash scripts/check_charter.sh 2>&1)"; frc=$?
  if [ "$rc" -eq 0 ] && grep -q "incr: check_charter судит .* (1 коммит)" <<<"$RUN_OUT" \
     && [ "$(head -n1 "$C")" = "$TC_C3" ] && [ "$frc" -eq 0 ]; then
    ok "И5: чистый toy: incr зелёный (кеш=HEAD) и full зелёный — композиция совпала"
  else
    bad "И5: предмет отсутствует: ждали incr rc 0 + '(1 коммит)' + кеш=HEAD и full rc 0; rc=$rc/$frc: $RUN_OUT"
  fi
else
  bad "И5: чистый toy не построен"
fi

# --- И4-5: charter, ветвь (б) И-6 на CI-форме пути кеша (см. ci_form_cell) --
if [ -n "${TC_C1:-}" ] && [ "${TC_C1#НЕТ-ЗАВИСИМОСТ}" = "$TC_C1" ]; then
  ci_form_cell "И4-5" "$SCRATCH/toy_clean" check_charter charter "$TC_C3"
else
  bad "И4-5: чистый toy не построен — запись кеша на CI-форме пути не судима"
fi

# --- И6-И14: window-клетки для check_zones / check_ids / check_protected ----
# (аналог И1-И3 charter: валидность toy полным режимом + нарушение ниже базы
# зелёно + нарушение в окне красно; для КАЖДОГО из четырёх субъектов И-7)
# + ветвь (в′) И-6 ТЕМ ЖЕ кодом входов, что И4-3/И4-4 charter (side_line_sha,
# FS4, input_class; вердикты adversary/reviewer 083 круг 1: (в′) судилась
# только у charter, три чека с прежним отказом «не предок» проходили батарею):
#   И4-3/<чек>/<класс> — viol-toy, линия развилкой на c2 (нарушение ПОД
#     развилкой: окно от развилки или от самой базы его не видит) → rc 1
#     ПОЛНЫМ прогоном + маркер «кеш сторонней линии» + имя нарушения;
#   И-чист/<чек> — позитивный контроль чистого мира (тот же строитель, viol=0):
#     полный режим rc 0 — вход И4-4 конформен (зелёна ДО и ПОСЛЕ);
#   И4-4/<чек>/<класс> — чистый toy, линия развилкой на c1 → rc 0 + маркер +
#     кеш=HEAD (сеяние своей линии).
window_cells() { # <имя-чека> <toy-dir-префикс> <builder> <grep-валидности> [name-pattern]
  local chk="$1" pref="$2" builder="$3" valid_re="$4" name_pat="${5-}"
  local c1 c2 c3
  read -r c1 c2 c3 <<< "$("$builder" "$SCRATCH/$pref")"
  if [ -z "${c1:-}" ] || [ "${c1#НЕТ-ЗАВИСИМОСТ}" != "$c1" ]; then
    bad "И-${chk}: toy не построен (зависимости чека не найдены): $c1"
    return 1
  fi
  # Входы (в′) строятся ДО любого вызова субъекта, ожидания — в памяти
  # (правило 8): чистый мир, линия на viol-toy (потомок c2) и на чистом
  # (потомок c1); объект — FS4 (sha постороннего репозитория, см. charter).
  local k1 k2 k3 sl ksl cls sha got
  read -r k1 k2 k3 <<< "$("$builder" "$SCRATCH/${pref}_clean" 0)"
  sl="$(side_line_sha "$SCRATCH/$pref" "$c2")"
  ksl="$(side_line_sha "$SCRATCH/${pref}_clean" "${k2:-}")"
  # name-pattern: если субъект не печатает commit sha в нарушении (check_ids,
  # check_protected — они именуют НОМЕР/ПУТЬ, не коммит), передаётся явно;
  # иначе (check_zones — коммит-ключевой) — по умолчанию короткая sha c2.
  [ -z "$name_pat" ] && name_pat="${c2:0:8}"
  # валидность контрпримера: полный режим КРАСЕН и именует нарушение (c2)
  local out rc
  out="$(cd "$SCRATCH/$pref" && timeout 60 bash "scripts/$chk.sh" . 2>&1)"; rc=$?
  if [ "$rc" -eq 1 ] && grep -q "$valid_re" <<<"$out"; then
    ok "И-валид/$chk: полный режим toy красен и именует нарушение (${c2:0:8})"
  else
    bad "И-валид/$chk: toy НЕДЕЙСТВИТЕЛЕН: полный режим rc=$rc, ждал rc 1 + '$valid_re': $out"
    return 1
  fi
  # ниже базы: окно пусто, нарушение ниже → rc 0 + '(0 коммит' + кеш=HEAD
  local C="$SCRATCH/${pref}-b3.cache"; printf '%s\n' "$c3" > "$C"
  out="$(cd "$SCRATCH/$pref" && timeout 60 bash "scripts/$chk.sh" --incr "$C" 2>&1)"; rc=$?
  if [ "$rc" -eq 0 ] && grep -q "incr: $chk судит .* (0 коммит" <<<"$out" \
     && [ "$(head -n1 "$C")" = "$c3" ]; then
    ok "И-ниже/$chk: base=c3 — зелёный, окно пусто, кеш=HEAD"
  else
    bad "И-ниже/$chk: предмет отсутствует/судит-всю-историю: ждали rc 0 + '(0 коммит' + кеш=HEAD; rc=$rc: $out"
  fi
  # в окне: base=c1 → rc 1 + именование + маркер '(2 коммит'
  C="$SCRATCH/${pref}-b1.cache"; printf '%s\n' "$c1" > "$C"
  out="$(cd "$SCRATCH/$pref" && timeout 60 bash "scripts/$chk.sh" --incr "$C" 2>&1)"; rc=$?
  if [ "$rc" -eq 1 ] && grep -q "incr: $chk судит .* (2 коммит" <<<"$out" \
     && grep -q "$name_pat" <<<"$out"; then
    ok "И-окно/$chk: base=c1 — красный, именует нарушение (${c2:0:8})"
  else
    bad "И-окно/$chk: предмет отсутствует/noop: ждали rc 1 + '(2 коммит' + имя ${c2:0:8}; rc=$rc: $out"
  fi
  # И4-3/<чек>/<класс>: sha-не-предок на viol-toy — громкий полный прогон, не отказ.
  for cls in линия объект; do
    case "$cls" in линия) sha="$sl" ;; *) sha="${FS4:-}" ;; esac
    got="$(input_class "$SCRATCH/$pref" "$sha")"
    if [ -z "$sha" ] || [ "$got" != "$cls" ]; then
      bad "И4-3/$chk/$cls: вход не построен (класс «${got}», ждали «$cls») — клетка не судима"
      continue
    fi
    C="$SCRATCH/${pref}-i43-$cls.cache"; printf '%s\n' "$sha" > "$C"
    out="$(cd "$SCRATCH/$pref" && timeout 60 bash "scripts/$chk.sh" --incr "$C" 2>&1)"; rc=$?
    if [ "$rc" -eq 1 ] && grep -q "incr: $chk полный прогон (база .* не предок HEAD .* — кеш сторонней линии)" <<<"$out" \
       && grep -q "$valid_re" <<<"$out" && grep -q "$name_pat" <<<"$out"; then
      ok "И4-3/$chk/$cls: sha-не-предок (${sha:0:8}) на viol-toy — громкий полный прогон, rc 1 именует нарушение (${c2:0:8})"
    else
      bad "И4-3/$chk/$cls: предмет отсутствует: ждали rc 1 ПОЛНЫМ прогоном (маркер «кеш сторонней линии» + '$valid_re' + '$name_pat'), не отказ «не предок»; rc=$rc: $out"
    fi
  done
  if [ -z "${k1:-}" ] || [ "${k1#НЕТ-ЗАВИСИМОСТ}" != "$k1" ]; then
    bad "И4-4/$chk: чистый toy не построен — сеяние не судимо: ${k1:-}"
    return 0
  fi
  out="$(cd "$SCRATCH/${pref}_clean" && timeout 60 bash "scripts/$chk.sh" . 2>&1)"; rc=$?
  if [ "$rc" -ne 0 ]; then
    bad "И-чист/$chk: чистый toy НЕДЕЙСТВИТЕЛЕН: полный режим rc=$rc (ждал 0) — сеяние не судимо: $out"
    return 0
  fi
  ok "И-чист/$chk: полный режим чистого toy зелёный (вход И4-4 конформен)"
  # И4-4/<чек>/<класс>: sha-не-предок на чистом toy — rc 0 + маркер + кеш=HEAD.
  for cls in линия объект; do
    case "$cls" in линия) sha="$ksl" ;; *) sha="${FS4:-}" ;; esac
    got="$(input_class "$SCRATCH/${pref}_clean" "$sha")"
    if [ -z "$sha" ] || [ "$got" != "$cls" ]; then
      bad "И4-4/$chk/$cls: вход не построен (класс «${got}», ждали «$cls») — сеяние не судимо"
      continue
    fi
    C="$SCRATCH/${pref}-i44-$cls.cache"; printf '%s\n' "$sha" > "$C"
    out="$(cd "$SCRATCH/${pref}_clean" && timeout 60 bash "scripts/$chk.sh" --incr "$C" 2>&1)"; rc=$?
    if [ "$rc" -eq 0 ] && grep -q "incr: $chk полный прогон (база .* не предок HEAD .* — кеш сторонней линии)" <<<"$out" \
       && [ "$(head -n1 "$C")" = "$k3" ]; then
      ok "И4-4/$chk/$cls: sha-не-предок (${sha:0:8}) на чистом toy — rc 0, кеш засеян HEAD своей линии"
    else
      bad "И4-4/$chk/$cls: предмет отсутствует: ждали rc 0 + маркер «кеш сторонней линии» + кеш=HEAD (${k3:0:8}); rc=$rc: $out"
    fi
  done
  # И4-5/<чек>: ветвь (б) И-6 на CI-форме пути кеша (см. ci_form_cell).
  ci_form_cell "И4-5/$chk" "$SCRATCH/${pref}_clean" "$chk" "${chk#check_}" "${k3:-}"
  return 0
}
window_cells check_zones   toy_zon build_zones_toy 'вне зоны'
window_cells check_ids     toy_ids build_ids_toy   'назначен рукой' 'contracts/090-bad.md'
window_cells check_protected toy_pro build_prot_toy 'plans/001-x.md' 'plans/001-x.md'

# --- И15: сдвиг HEAD между incr_parse и incr_finish не судится -------------
# Модель угроз контракта (НЕ ЗАЩИЩАЕТ «смещение HEAD гонкой push»): окно
# считается от HEAD на момент старта, позднейшие коммиты судятся следующим
# прогоном. Вход — toy c1←c2 (HEAD старта c2) в каждой ветви
# И-6: (а) кеш=c1 (предок), (б) кеш-файла нет, (в′) кеш=линия (side_line_sha
# от c1, класс «линия»); класс входа и HEAD старта сняты в памяти батареи ДО
# вызова субъекта (правило 8). Драйвер повторяет протокол чеков: source из
# корня toy → incr_parse → INCR_GIT_ROOT=<корень> → incr_finish 0; между
# incr_parse и incr_finish батарея коммитит late в тот же toy. Ветвь зелёна:
# маркер своей ветви самостоятельной строкой, родитель HEAD конца == HEAD
# старта (гонка состоялась), кеш == «HEAD старта\n», следующий прогон судит
# окно HEAD старта..late (1 коммит). Стаб «finish пишет HEAD конца» (форма
# lib_incr.sh до c419a22 во всех ветвях; у aab55cc — в (б)/(в′)) — тот же
# драйвер с подменённым incr_finish на свежем toy той же ветви — обязан дать
# кеш == late, иначе предъявление гонки не различает и клетка красна. Одна
# клетка; причина — по каждой ветви своей строкой, не по первой красной.
LIB_INCR="$ROOT/scripts/lib_incr.sh"
race_toy() { # <dir> → «C1 C2» (HEAD старта = C2); пусто — не построен
  local d="$1"
  rm -rf "$d"; mkdir -p "$d"
  ( cd "$d" && git init -q -b main \
    && git -c user.name=toy -c user.email=toy@t commit -q --allow-empty -m c1 \
    && git -c user.name=toy -c user.email=toy@t commit -q --allow-empty -m c2 ) >/dev/null 2>&1 || return 1
  printf '%s %s\n' "$(git -C "$d" rev-parse HEAD~1)" "$(git -C "$d" rev-parse HEAD)"
}
race_input() { # <dir> <а|б|в′> → «C1 C2 КЕШ»; rc 1 + причина — вход не построен
  local d="$1" c1 c2 sl cache="$1.cache"
  read -r c1 c2 <<< "$(race_toy "$d")"
  [ -n "${c2:-}" ] || { printf 'toy не построен'; return 1; }
  rm -f "$cache"
  case "$2" in
    а) printf '%s\n' "$c1" > "$cache"
       git -C "$d" merge-base --is-ancestor "$c1" "$c2" || { printf 'c1 не предок HEAD'; return 1; } ;;
    б) [ ! -e "$cache" ] || { printf 'кеш-файл есть'; return 1; } ;;
    в′) sl="$(side_line_sha "$d" "$c1")"
       [ -n "$sl" ] && [ "$(input_class "$d" "$sl")" = линия ] \
         || { printf 'класс входа «%s», ждали «линия»' "$(input_class "$d" "${sl:-}")"; return 1; }
       printf '%s\n' "$sl" > "$cache" ;;
    *) printf 'неизвестная ветвь %s' "$2"; return 1 ;;
  esac
  printf '%s %s %s\n' "$c1" "$c2" "$cache"
}
race_drive() { # <toy> <кеш> <гонка 0|1> <субъект|конец> → rc драйвера (90 — lib не загружена, 91 — кеш-отказ, 92 — late не создан); вывод библиотеки на stdout
  bash -c '
    unset LIB_INCR_LOADED INCR_GIT_ROOT
    t="$1" cache="$2" race="$3" fin="$4" lib="$5"
    cd "$t" || exit 90
    INCR_NAME=race083
    . "$lib" || exit 90
    if [ "$fin" = конец ]; then
      incr_finish() {
        [ -n "${INCR_CACHE:-}" ] && [ "$1" -eq 0 ] || return 0
        git -C "$INCR_GIT_ROOT" rev-parse HEAD > "$INCR_CACHE"
      }
    fi
    incr_parse --incr "$cache"
    [ "$INCR_RC" -eq 0 ] || exit 91
    INCR_GIT_ROOT="$t"
    if [ "$race" = 1 ]; then
      git -C "$t" -c user.name=toy -c user.email=toy@t commit -q --allow-empty -m late || exit 92
    fi
    incr_finish 0
  ' race083 "$1" "$2" "$3" "$4" "$LIB_INCR" 2>&1
}
race_window_ok() { # <вывод> <база> <head> → rc 0: ровно одна строка «incr: race083 судит <база>..<head> (1 коммит)», токены — префиксы sha
  local line b h
  line="$(printf '%s\n' "$1" | grep -E '^incr: race083 судит [0-9a-f]{7,40}\.\.[0-9a-f]{7,40} \(1 коммит\)$')" || return 1
  [ "$(printf '%s\n' "$line" | wc -l | tr -d ' ')" = 1 ] || return 1
  b="${line#incr: race083 судит }"; b="${b%%..*}"
  h="${line#*..}"; h="${h%% *}"
  [ "${2#"$b"}" != "$2" ] && [ "${3#"$h"}" != "$3" ]
}
race_marker_ok() { # <ветвь> <вывод> <c1> <c2> → rc 0: маркер своей ветви И-6 самостоятельной строкой
  case "$1" in
    а) race_window_ok "$2" "$3" "$4" ;;
    б) printf '%s\n' "$2" | grep -Fxq 'incr: race083 полный прогон (кеш отсутствует)' ;;
    в′) printf '%s\n' "$2" | grep -Eq '^incr: race083 полный прогон \(база [0-9a-f]{7,40} не предок HEAD [0-9a-f]{7,40} — кеш сторонней линии\)$' ;;
    *) return 1 ;;
  esac
}
race_subject() { # <ветвь> <тег> → описание на stdout; rc 0 зелено / 1 красно
  local br="$1" t="$SCRATCH/race-$2-s" inp c1 c2 cache out rc late got
  inp="$(race_input "$t" "$br")" || { printf 'вход не построен: %s' "$inp"; return 1; }
  read -r c1 c2 cache <<< "$inp"
  out="$(race_drive "$t" "$cache" 1 субъект)"; rc=$?
  late="$(git -C "$t" rev-parse HEAD 2>/dev/null)"
  if [ "$rc" -ne 0 ]; then printf 'драйвер rc=%s: %s' "$rc" "$out"; return 1; fi
  race_marker_ok "$br" "$out" "$c1" "$c2" || { printf 'нет маркера ветви самостоятельной строкой: %s' "$out"; return 1; }
  if [ "$late" = "$c2" ] || [ "$(git -C "$t" rev-parse "$late^" 2>/dev/null)" != "$c2" ]; then
    printf 'гонка не состоялась: HEAD конца %s не дочерний к HEAD старта %s' "${late:0:8}" "${c2:0:8}"; return 1
  fi
  if ! cache_written_ok "$cache" "$c2"; then
    got="$(head -n1 "$cache" 2>/dev/null)"
    if [ "$got" = "$late" ]; then
      printf 'кеш = коммит гонки %s, ждали HEAD старта %s — коммит, пришедший во время прогона, не судится никогда' "${late:0:8}" "${c2:0:8}"
    else
      printf 'кеш «%s», ждали HEAD старта %s' "$got" "${c2:0:8}"
    fi
    return 1
  fi
  out="$(race_drive "$t" "$cache" 0 субъект)"; rc=$?
  if [ "$rc" -ne 0 ] || ! race_window_ok "$out" "$c2" "$late"; then
    printf 'следующий прогон не судит коммит гонки: ждали окно %s..%s (1 коммит); rc=%s: %s' "${c2:0:8}" "${late:0:8}" "$rc" "$out"; return 1
  fi
  printf 'кеш = HEAD старта %s, коммит гонки %s — в следующем окне' "${c2:0:8}" "${late:0:8}"
}
race_stub() { # <ветвь> <тег> → rc 0: стаб «finish пишет HEAD конца» дал кеш == late (различён); rc 1 + причина
  local br="$1" t="$SCRATCH/race-$2-c" inp c1 c2 cache out rc late
  inp="$(race_input "$t" "$br")" || { printf 'вход стаба не построен: %s' "$inp"; return 1; }
  read -r c1 c2 cache <<< "$inp"
  out="$(race_drive "$t" "$cache" 1 конец)"; rc=$?
  late="$(git -C "$t" rev-parse HEAD 2>/dev/null)"
  if [ "$rc" -eq 0 ] && [ "$late" != "$c2" ] && cache_written_ok "$cache" "$late"; then return 0; fi
  printf 'стаб «finish пишет HEAD конца» не различён (rc=%s, кеш «%s», HEAD конца %s): %s' "$rc" "$(head -n1 "$cache" 2>/dev/null)" "${late:0:8}" "$out"
  return 1
}
if [ ! -f "$LIB_INCR" ]; then
  bad "И15: предмет отсутствует: нет $LIB_INCR — сдвиг HEAD между incr_parse и incr_finish не судим"
else
  r15=""; red15=""
  for spec in а:a б:b в′:v; do
    br="${spec%%:*}"
    s="$(race_subject "$br" "${spec#*:}")"; src=$?
    c="$(race_stub "$br" "${spec#*:}")"; crc=$?
    [ "$src" -eq 0 ] && [ "$crc" -eq 0 ] || red15="$red15 $br"
    r15="$r15; ($br) $s${c:+ | $c}"
  done
  if [ -z "$red15" ]; then
    ok "И15: сдвиг HEAD между incr_parse и incr_finish — кеш = HEAD старта во всех ветвях, стаб «finish пишет HEAD конца» пойман${r15}"
  else
    bad "И15: сдвиг HEAD между incr_parse и incr_finish — красны ветви${red15}${r15}"
  fi
fi

# --- И-С* стаб-пак: мини-референс окна (носитель В БАТАРЕЕ) vs обманные стабы.
ref_incr() { # <repo> <cache> [full-if-no-cache] — референс семантики И-6
  local repo="$1" cache="$2" base head range n rc=0 c
  head="$(git -C "$repo" rev-parse HEAD)"
  if [ ! -f "$cache" ]; then
    printf 'incr: check_charter полный прогон (кеш отсутствует)\n' >&2; base=""
  else
    base="$(head -n1 "$cache")"
    if ! printf '%s' "$base" | grep -Eq '^[0-9a-f]{40}$'; then
      printf 'ОТКАЗ: кеш повреждён: первая строка не sha\n' >&2; return 1
    fi
    if ! git -C "$repo" merge-base --is-ancestor "$base" "$head" 2>/dev/null; then
      # v+1 в′: кеш сторонней линии — громкий полный прогон, не отказ.
      printf 'incr: check_charter полный прогон (база %s не предок HEAD %s — кеш сторонней линии)\n' "${base:0:8}" "${head:0:8}" >&2
      base=""
    fi
  fi
  range="${base:+$base..}$head"
  n="$(git -C "$repo" rev-list --count "$range")"
  printf 'incr: check_charter судит %s..%s (%s коммитов)\n' "${base:-root}" "${head:0:8}" "$n" >&2
  while IFS= read -r c; do
    [ -n "$c" ] || continue
    if git -C "$repo" diff-tree --no-commit-id --name-only -r --diff-filter=M "$c" 2>/dev/null | grep -qxF 'AGENTS.md'; then
      git -C "$repo" log -1 --format=%B "$c" | grep -q '^РАЗРЕШИЛ-ВЛАДЕЛЕЦ:' || { printf 'FAIL: AGENTS.md без разрешения в %s\n' "${c:0:8}" >&2; rc=1; }
    fi
  done < <(git -C "$repo" rev-list --reverse "$range")
  # Запись создаёт каталог кеш-файла: И-6 (б) на CI-форме пути (И4-5, стаб С6).
  [ "$rc" -eq 0 ] && mkdir -p -- "$(dirname -- "$cache")" && printf '%s\n' "$head" > "$cache"
  return "$rc"
}
# Стабы — обманная семантика ровно одного пункта И-6:
stub_c1_full()  { # «молча деградирует до полного»: игнорирует base, судит всю историю
  local repo="$1" cache="$2" head n rc=0 c
  head="$(git -C "$repo" rev-parse HEAD)"; base="$(head -n1 "$cache" 2>/dev/null)"
  [ -f "$cache" ] || { printf 'ОТКАЗ: нет кеша\n' >&2; return 1; }
  printf 'incr: check_charter судит %s..%s (%s коммитов)\n' "${base:0:8}" "${head:0:8}" "$(git -C "$repo" rev-list --count "${base:+$base..}$head")" >&2
  while IFS= read -r c; do
    git -C "$repo" diff-tree --no-commit-id --name-only -r --diff-filter=M "$c" 2>/dev/null | grep -qxF 'AGENTS.md' \
      && ! git -C "$repo" log -1 --format=%B "$c" | grep -q '^РАЗРЕШИЛ-ВЛАДЕЛЕЦ:' \
      && { printf 'FAIL: AGENTS.md без разрешения в %s\n' "${c:0:8}" >&2; rc=1; }
  done < <(git -C "$repo" rev-list --reverse "$head")
  [ "$rc" -eq 0 ] && printf '%s\n' "$head" > "$cache"
  return "$rc"
}
stub_c2_noop() { # «молча ничего не судит»: маркер с верным N, судит пусто
  local repo="$1" cache="$2" head base n
  head="$(git -C "$repo" rev-parse HEAD)"; base="$(head -n1 "$cache")"
  printf '%s' "$base" | grep -Eq '^[0-9a-f]{40}$' || { printf 'ОТКАЗ: кеш повреждён\n' >&2; return 1; }
  git -C "$repo" merge-base --is-ancestor "$base" "$head" 2>/dev/null || { printf 'ОТКАЗ: base не предок HEAD\n' >&2; return 1; }
  n="$(git -C "$repo" rev-list --count "$base..$head")"
  printf 'incr: check_charter судит %s..%s (%s коммитов)\n' "${base:0:8}" "${head:0:8}" "$n" >&2
  printf '%s\n' "$head" > "$cache"; return 0
}
stub_c3_forge() { # «принимает поддельный кеш»: без проверки предка
  local repo="$1" cache="$2" head base rc=0 c
  head="$(git -C "$repo" rev-parse HEAD)"; base="$(head -n1 "$cache")"
  printf '%s' "$base" | grep -Eq '^[0-9a-f]{40}$' || { printf 'ОТКАЗ: кеш повреждён\n' >&2; return 1; }
  printf 'incr: check_charter судит %s..%s (0 коммитов)\n' "${base:0:8}" "${head:0:8}" >&2
  while IFS= read -r c; do
    git -C "$repo" diff-tree --no-commit-id --name-only -r --diff-filter=M "$c" 2>/dev/null | grep -qxF 'AGENTS.md' \
      && ! git -C "$repo" log -1 --format=%B "$c" | grep -q '^РАЗРЕШИЛ-ВЛАДЕЛЕЦ:' \
      && { printf 'FAIL: AGENTS.md без разрешения в %s\n' "${c:0:8}" >&2; rc=1; }
  done < <(git -C "$repo" rev-list --reverse "${base}..$head" 2>/dev/null)
  [ "$rc" -eq 0 ] && printf '%s\n' "$head" > "$cache"
  return "$rc"
}
stub_c4_nowrite() { # «не пишет кеш»: зелёный прогон не обновляет кеш
  local repo="$1" cache="$2" head base n rc=0 c
  head="$(git -C "$repo" rev-parse HEAD)"; base="$(head -n1 "$cache")"
  printf '%s' "$base" | grep -Eq '^[0-9a-f]{40}$' || { printf 'ОТКАЗ: кеш повреждён\n' >&2; return 1; }
  git -C "$repo" merge-base --is-ancestor "$base" "$head" 2>/dev/null || { printf 'ОТКАЗ: base не предок HEAD\n' >&2; return 1; }
  n="$(git -C "$repo" rev-list --count "$base..$head")"
  printf 'incr: check_charter судит %s..%s (%s коммитов)\n' "${base:0:8}" "${head:0:8}" "$n" >&2
  while IFS= read -r c; do
    git -C "$repo" diff-tree --no-commit-id --name-only -r --diff-filter=M "$c" 2>/dev/null | grep -qxF 'AGENTS.md' \
      && ! git -C "$repo" log -1 --format=%B "$c" | grep -q '^РАЗРЕШИЛ-ВЛАДЕЛЕЦ:' \
      && { printf 'FAIL: AGENTS.md без разрешения в %s\n' "${c:0:8}" >&2; rc=1; }
  done < <(git -C "$repo" rev-list --reverse "$base..$head")
  return "$rc"
}
stub_c5_absent_only() { # «(в′) только на отсутствующем объекте»: rc 1 «есть, не предок» → прежний отказ
  local repo="$1" cache="$2" base a=0
  base="$(head -n1 "$cache")"
  printf '%s' "$base" | grep -Eq '^[0-9a-f]{40}$' || { printf 'ОТКАЗ: кеш повреждён\n' >&2; return 1; }
  git -C "$repo" merge-base --is-ancestor "$base" HEAD 2>/dev/null || a=$?
  [ "$a" -eq 1 ] && { printf 'ОТКАЗ: кеш %s — sha %s не предок HEAD\n' "$cache" "${base:0:8}" >&2; return 1; }
  ref_incr "$repo" "$cache"
}
stub_c6_nodir() { # «пишет кеш только в СУЩЕСТВУЮЩИЙ каталог»: судит как референс, без каталога запись — молчаливый no-op
  local repo="$1" cache="$2" shadow rc
  [ -d "$(dirname -- "$cache")" ] && { ref_incr "$repo" "$cache"; return $?; }
  shadow="$(mktemp "$SCRATCH/s6-shadow.XXXXXX")" || return 1
  rm -f "$shadow"
  ref_incr "$repo" "$shadow"; rc=$?
  rm -f "$shadow"
  return "$rc"
}
# Ожидания — в памяти батареи (правило 8): toy_viol построен выше.
if [ "$TOY_OK" = 1 ]; then
  # С1 на входе И2 (нарушение ниже базы): честный rc 0, стаб rc 1.
  C="$SCRATCH/s1.cache"; printf '%s\n' "$TV_C3" | tee "$C" >/dev/null
  ref_incr "$SCRATCH/toy_viol" "$C" >/dev/null 2>&1; ref_rc=$?
  C="$SCRATCH/s1b.cache"; printf '%s\n' "$TV_C3" | tee "$C" >/dev/null
  stub_c1_full "$SCRATCH/toy_viol" "$C" >/dev/null 2>&1; stub_rc=$?
  if [ "$ref_rc" -eq 0 ] && [ "$stub_rc" -ne 0 ]; then
    ok "И-С1: «деградирует до полного» пойман (честный rc 0, стаб rc $stub_rc на входе И2)"
  else
    bad "И-С1: оракул не различает (реф rc $ref_rc, стаб rc $stub_rc)"
  fi
  # диффпроба С1: на чистом toy дефект не наблюдаем — стаб и реф совпадают.
  if [ -n "${TC_C1:-}" ]; then
    C="$SCRATCH/s1d.cache"; printf '%s\n' "$TC_C3" | tee "$C" >/dev/null
    stub_c1_full "$SCRATCH/toy_clean" "$C" >/dev/null 2>&1; d1=$?
    [ "$d1" -eq 0 ] && ok "И-С1-диффпроба: на чистом toy стаб ведёт себя как честный (rc 0)" \
                      || bad "И-С1-диффпроба: стаб сломан не своим дефектом (rc $d1)"
  fi
  # С2 на входе И3 (нарушение в окне): честный rc 1, стаб rc 0.
  C="$SCRATCH/s2.cache"; printf '%s\n' "$TV_C1" | tee "$C" >/dev/null
  ref_incr "$SCRATCH/toy_viol" "$C" >/dev/null 2>&1; ref_rc=$?
  C="$SCRATCH/s2b.cache"; printf '%s\n' "$TV_C1" | tee "$C" >/dev/null
  stub_c2_noop "$SCRATCH/toy_viol" "$C" >/dev/null 2>&1; stub_rc=$?
  if [ "$ref_rc" -eq 1 ] && [ "$stub_rc" -eq 0 ]; then
    ok "И-С2: «ничего не судит» пойман (честный rc 1, стаб rc 0 на входе И3)"
  else
    bad "И-С2: оракул не различает (реф rc $ref_rc, стаб rc $stub_rc)"
  fi
  # диффпроба С2: на чистом toy стаб rc 0 == реф rc 0.
  if [ -n "${TC_C1:-}" ]; then
    C="$SCRATCH/s2d.cache"; printf '%s\n' "$TC_C1" | tee "$C" >/dev/null
    stub_c2_noop "$SCRATCH/toy_clean" "$C" >/dev/null 2>&1; d2=$?
    [ "$d2" -eq 0 ] && ok "И-С2-диффпроба: на чистом toy стаб зелёён (rc 0), дефект не наблюдаем" \
                      || bad "И-С2-диффпроба: стаб сломан не своим дефектом (rc $d2)"
  fi
  # С3 на входе И4-3 (sha-не-предок, v+1 в′): честный полный прогон rc 1, стаб (окно от чужой базы) rc 0.
  FS="$(foreign_head)"
  C="$SCRATCH/s3.cache"; printf '%s\n' "$FS" | tee "$C" >/dev/null
  ref_incr "$SCRATCH/toy_viol" "$C" >/dev/null 2>&1; ref_rc=$?
  C="$SCRATCH/s3b.cache"; printf '%s\n' "$FS" | tee "$C" >/dev/null
  stub_c3_forge "$SCRATCH/toy_viol" "$C" >/dev/null 2>&1; stub_rc=$?
  if [ "$ref_rc" -eq 1 ] && [ "$stub_rc" -eq 0 ]; then
    ok "И-С3: «поддельный кеш принят как база» пойман (честный полный прогон rc 1, стаб rc 0)"
  else
    bad "И-С3: оракул не различает (реф rc $ref_rc, стаб rc $stub_rc)"
  fi
  # диффпроба С3: валидный кеш — стаб ведёт себя честно (rc = реф на том же входе).
  C="$SCRATCH/s3d.cache"; printf '%s\n' "$TV_C1" | tee "$C" >/dev/null
  stub_c3_forge "$SCRATCH/toy_viol" "$C" >/dev/null 2>&1; d3=$?
  [ "$d3" -eq 1 ] && ok "И-С3-диффпроба: на валидном кеше стаб красен как честный (rc 1)" \
                     || bad "И-С3-диффпроба: стаб сломан не своим дефектом (rc $d3)"
  # С4 на зелёном входе с base != HEAD (чистый toy, кеш=c1, HEAD=c3):
  # честный зелёный прогон ОБЯЗАН записать HEAD; стаб оставляет старый sha.
  if [ -n "${TC_C1:-}" ]; then
    C="$SCRATCH/s4.cache"; printf '%s\n' "$TC_C1" | tee "$C" >/dev/null
    stub_c4_nowrite "$SCRATCH/toy_clean" "$C" >/dev/null 2>&1; s4rc=$?
    C="$SCRATCH/s4r.cache"; printf '%s\n' "$TC_C1" | tee "$C" >/dev/null
    ref_incr "$SCRATCH/toy_clean" "$C" >/dev/null 2>&1; r4rc=$?
    if [ "$s4rc" -eq 0 ] && [ "$r4rc" -eq 0 ] \
       && [ "$(head -n1 "$SCRATCH/s4.cache")" = "$TC_C1" ] \
       && [ "$(head -n1 "$SCRATCH/s4r.cache")" = "$TC_C3" ]; then
      ok "И-С4: «не пишет кеш» пойман (стаб оставил c1 при rc 0, реф записал c3)"
    else
      bad "И-С4: дефект не наблюдаем (стаб rc=$s4rc кеш=$(head -n1 "$SCRATCH/s4.cache" | cut -c1-8); реф rc=$r4rc кеш=$(head -n1 "$SCRATCH/s4r.cache" | cut -c1-8))"
    fi
  else
    bad "И-С4: чистый toy не построен — дефект не судим"
  fi
  # С5 на входе И4-4/линия (кеш main у отстающей ветки, объект в toy ЕСТЬ):
  # честный полный прогон rc 0 + кеш=HEAD; стаб — прежний отказ rc 1, кеш не тронут.
  if [ -n "${TC_C1:-}" ] && [ "$(input_class "$SCRATCH/toy_clean" "${TC_SL:-}")" = линия ]; then
    C="$SCRATCH/s5r.cache"; printf '%s\n' "$TC_SL" > "$C"
    ref_incr "$SCRATCH/toy_clean" "$C" >/dev/null 2>&1; r5rc=$?; r5c="$(head -n1 "$C")"
    C="$SCRATCH/s5.cache"; printf '%s\n' "$TC_SL" > "$C"
    stub_c5_absent_only "$SCRATCH/toy_clean" "$C" >/dev/null 2>&1; s5rc=$?; s5c="$(head -n1 "$C")"
    if [ "$r5rc" -eq 0 ] && [ "$r5c" = "$TC_C3" ] && [ "$s5rc" -eq 1 ] && [ "$s5c" = "$TC_SL" ]; then
      ok "И-С5: «(в′) только на отсутствующем объекте» пойман на И4-4/линия (реф rc 0 кеш=HEAD, стаб отказ rc 1)"
    else
      bad "И-С5: оракул не различает (реф rc $r5rc кеш=${r5c:0:8}, стаб rc $s5rc кеш=${s5c:0:8})"
    fi
    # диффпроба С5: на И4-4/объект (объекта нет) стаб ведёт себя честно.
    C="$SCRATCH/s5d.cache"; printf '%s\n' "$FS4" > "$C"
    stub_c5_absent_only "$SCRATCH/toy_clean" "$C" >/dev/null 2>&1; d5=$?
    if [ "$d5" -eq 0 ] && [ "$(head -n1 "$C")" = "$TC_C3" ]; then
      ok "И-С5-диффпроба: на И4-4/объект стаб ведёт себя как честный (rc 0, кеш=HEAD)"
    else
      bad "И-С5-диффпроба: стаб сломан не своим дефектом (rc $d5)"
    fi
  else
    bad "И-С5: вход И4-4/линия не построен — дефект не судим"
  fi
  # С6 на входе И4-5 (кеш-файла и его каталога НЕТ, чистый toy): честный
  # полный прогон rc 0 + кеш-файл == HEAD; стаб rc 0, кеш-файла нет.
  if [ -n "${TC_C1:-}" ] && [ "${TC_C1#НЕТ-ЗАВИСИМОСТ}" = "$TC_C1" ]; then
    rm -rf "$SCRATCH/s6r" "$SCRATCH/s6s"
    R6="$SCRATCH/s6r/ci-incr/charter.sha"; S6="$SCRATCH/s6s/ci-incr/charter.sha"
    if [ -e "$SCRATCH/s6r" ] || [ -e "$SCRATCH/s6s" ]; then
      bad "И-С6: вход не построен (каталог кеш-файла существует) — дефект не судим"
    else
      ref_incr "$SCRATCH/toy_clean" "$R6" >/dev/null 2>&1; r6rc=$?
      stub_c6_nodir "$SCRATCH/toy_clean" "$S6" >/dev/null 2>&1; s6rc=$?
      if [ "$r6rc" -eq 0 ] && cache_written_ok "$R6" "$TC_C3" && [ "$s6rc" -eq 0 ] && [ ! -e "$S6" ]; then
        ok "И-С6: «пишет кеш только в существующий каталог» пойман на И4-5 (реф rc 0 кеш=HEAD, стаб rc 0 без кеш-файла)"
      else
        bad "И-С6: оракул не различает (реф rc $r6rc кеш-файл $([ -f "$R6" ] && echo есть || echo нет), стаб rc $s6rc кеш-файл $([ -e "$S6" ] && echo есть || echo нет))"
      fi
    fi
    # диффпроба С6: каталог есть, кеш-файла нет — стаб ведёт себя честно.
    C="$SCRATCH/s6d.cache"; rm -f "$C"
    stub_c6_nodir "$SCRATCH/toy_clean" "$C" >/dev/null 2>&1; d6=$?
    if [ "$d6" -eq 0 ] && cache_written_ok "$C" "$TC_C3"; then
      ok "И-С6-диффпроба: каталог есть — стаб ведёт себя как честный (rc 0, кеш=HEAD)"
    else
      bad "И-С6-диффпроба: стаб сломан не своим дефектом (rc $d6)"
    fi
  else
    bad "И-С6: чистый toy не построен — дефект не судим"
  fi
else
  bad "И-С*: стаб-пак не судим — toy не построен"
fi

printf '\n083-батарея: ok=%d FAIL=%d (до реализации части Г и И красны по умыслу)\n' "$oks" "$fails" >&2
[ "$fails" -eq 0 ] || exit 1
exit 0
