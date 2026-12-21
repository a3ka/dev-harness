accept
OBJECT=bb12a519bd5ae3b7f0a918e111934c7e7e11975a
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=262; фаза=реализация v2; роль=reviewer; вызов=1; сессия=Rev262a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=bb12a519bd5ae3b7f0a918e111934c7e7e11975a.

Контракт: frozen/contracts/262/2 (5b1f24f14), `contracts/262-dver-perezapuska-proektov.md` на OBJECT равен тегу байт в байт. Копия: /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t6c0dfbf91/m, ветка wip/262/reviewer поверх OBJECT. sourceCanon не объявлен. Политика testFinding=residual. Живые рестарты не запускались, push не делался, `zamok_predmeta.sh --sudit` не запускался.

Находки (reslop): `.review/2026-12-21-262.md`, status: done. Блокирующих находок нет. Есть 1 остаток для architect и 3 совета.

`models_actual.sh --tsv --bind --session Rev262a` выдал `reviewer anthropic/claude-opus-5-5 allowed Rev262a bb12a519b…` дважды: в начале суда и после тяжёлых прогонов. Ухода с назначенной модели не было.

## 1. Область правки, авторство, атомарность

```
$ git merge-base main bb12a519b          → dca874da732b8ce8e3708c6d035e3ad481e1484f
$ git merge-base --is-ancestor 'frozen/contracts/262/2^{commit}' bb12a519b   → rc 0
$ git diff --quiet 'frozen/contracts/262/2^{commit}' bb12a519b -- contracts/262-dver-perezapuska-proektov.md → rc 0
$ git log --format='%h %an|%cn %s' main..bb12a519b
bb12a519b implementer|implementer implementer 262 v2: станционные чтения HANDOFF — как BASE (g_handoff) … (Adv262c К-09; 246)
539da156e architect|architect   architect 262 v2: станционные клетки сочетаний GIT_*_PATHSPECS … 3 стаба (Adv262c; 246)
4d74c2d19 implementer|implementer implementer 262 v2: изоляция чтений HANDOFF от GIT_*_PATHSPECS … (Adv262b К-09; 246)
827a5b3f7 architect|architect   architect 262 v2: клетки окружения GIT_GLOB/ICASE_PATHSPECS … 3 стаба (Adv262b К-09; 246)
ef9542ef5 implementer|implementer implementer 262 v2: буквальный путь HANDOFF — --literal-pathspecs … (Adv262a)
af74b6022 architect|architect   262 v2: клетки pathspec-магии в пути HANDOFF по находке Adv262a (89→130 клеток, 40→43 стабов …)
4e15bac8e implementer|implementer implementer 262 v2: проектный HANDOFF двери перезапуска (project_paths_resolve + ORCH_STATE_BRANCH, И7–И10) + норма-строка роли
$ git diff --stat main...bb12a519b   → 11 files changed, 3665 insertions(+), 75 deletions(-)
```

Пути по коммитам (`git diff-tree --name-status`):
- implementer (4e15bac8e, ef9542ef5, 4d74c2d19, bb12a519b): только `scripts/orch_restart.sh`, `roles/orchestrator.md`, `.omp/agents/orchestrator.md`.
- architect (af74b6022, 827a5b3f7, 539da156e): только `fixtures/workshop_project/restart_project_262/{SDACHA.md,context.json,context.py,evidence.json,evidence.txt,handoff_v2.py,probe.py,verify.py}`.

Сверка с frozen-блобом: `ЗОНА implementer: scripts/orch_restart.sh roles/orchestrator.md .omp/agents/orchestrator.md` и `ЗОНА architect: contracts/262-… fixtures/workshop_project/restart_project_262/`. В задании роль-файлы приписаны orchestrator, но frozen-контракт отдаёт их implementer. Судил по контракту. Выхода за зону нет. registry/.github/contracts в цепочке не менялись.

Авторство: author равен committer в каждом коммите. Реализатор не правил файлы проверки, а architect не правил production (п. 3 роли). Каждый коммит — одна задача со ссылкой на предмет и находку (п. 5). Правка `roles/orchestrator.md` — это требуемая ПРОВОДКА-строка, а не тихое изменение нормы (п. 6). numstat: `2 0` у обоих роль-файлов, прежние строки 072/262 v1 не тронуты.

## 2. Предмет: реализация против И1–И10 (чтение диффа и своя мера)

- И7. Ветка профиля открывается только при условии `[ -n "${ORCH_REPO_ROOT:-}" ] && [ "$REPO_ROOT" != "$ROOT" ] && [ -f "$REPO_ROOT/harness.project.json" ]` (`scripts/orch_restart.sh:409-410`, флаг `HANDOFF_PROFILE` :408). Сравниваются канонические корни, буквально. Резолвер — `. "$ROOT/scripts/next_id.sh"` установки с `NEXT_ID_LIB=1`, вызывается один раз через `project_paths_resolve "$REPO_ROOT"` (:419). Место вызова — после identity и sanity HEAD/origin/main (:385-390), до живых субагентов, HEAD и porcelain. pathspec получается как `${_handoff#"$REPO_ROOT"/}` (:424), снимается канонический, а не сырой ENV. Отказы — `NOT_IMPLEMENTED: project_paths_resolve: <R>/harness.project.json` и `… : handoff`. Профиль сам не разбирается: jq читает только `.handoff` из JSON резолвера, так же как make_task.sh:655. Подключённый next_id.sh в lib-режиме на верхнем уровне выполняет только `unset GIT_DIR…` и ранний `return`. Имена функций (`parse_artifact_basename`, `next_id_*`, `project_paths_resolve`) не пересекаются с `g`/`g_literal`/`g_handoff`/`current_session_dir`/`live_subagents_in`. `HARNESS_PROJECT_LAYER_ROOT` экспортируется внутри `$(…)`, то есть в подоболочке, и в дверь не утекает.
- И8. Пустое или отсутствующее объявление → `NOT_IMPLEMENTED: ORCH_STATE_BRANCH: не объявлена ветка состояния`. Ref строится как `refs/heads/<значение>` и проверяется дважды: `g check-ref-format` и `g rev-parse --verify "$HANDOFF_REF^{commit}"`. Отказ → `NOT_IMPLEMENTED: ORCH_STATE_BRANCH: нет refs/heads/<значение>` (:427-436).
- И9. Наличие проверяется на одном ref: `cat-file -t` = blob и ls-tree mode `100644 blob|100755 blob`. Отказ → `NOT_IMPLEMENTED: handoff: нет <ref>:<path>` (:453-465). Обе проверки читают тот же ref и pathspec: `la` через `g_handoff log -1 --format=%an "$HANDOFF_REF" -- "$HANDOFF_PATH"` (:543), `c_ep` через `--format=%ct` (:574). Тексты rc1 прежние.
- И4/И10. В станции и в корневом проекте без профиля `HANDOFF_PROFILE=0`, `HANDOFF_PATH=HANDOFF.md`, `HANDOFF_REF=HEAD`, остаётся прежний `[ -f "$REPO_ROOT/HANDOFF.md" ]` (:466-469). `g_handoff` в станции вызывает обычный `g` (:180-186): ни `--literal-pathspecs`, ни снятия GIT_*_PATHSPECS нет. Единственное отличие от BASE — явный `HEAD` перед `--`, а `git log` без ревизии и так читает HEAD. Байтовое равенство проверено своей мерой (`--compat` и станционные клетки, §4).
- Маршрут `g_handoff`/`g_literal` по флагу `HANDOFF_PROFILE` выбран не тестом. Эталон семьи (`handoff_v2.py` SELECT/overlay) решает маршрут инлайновым `PROFILE_GATE`, флага в нём нет. Ожидания клеток записаны литералами в `expected()`/`named_red()`, из production они не вычисляются. Батарея исполняет `scripts/orch_restart.sh` OBJECT в Git-мирах (`probe.py:519` читает файл и передаёт его в `suite`). Текстовых утверждений об исходнике production в probe.py нет: `grep 'in source|source.count|re.search(.*source'` ничего не нашёл.

## 3. ПРОВОДКА, производная, потолок

```
норма из frozen-блоба (regex «role=roles/orchestrator.md «(.*?)»\n»)
role exact lines: [335]        (roles/orchestrator.md:335 побайтно = норме; вхождений 1)
omp exact lines:  [338]        (.omp/agents/orchestrator.md:338 — та же строка)
раздел: roles/orchestrator.md:321 «## Автоперезапуск orch-loop и два слота …»; строка v1 «Проектный перезапуск (262): …» сохранена выше
$ node scripts/gen-harness.ts --check
харнес соответствует roles/ (13 ролей)
rc=0
$ bash scripts/check_provodka.sh . contracts/262-dver-perezapuska-proektov.md
provodka rc=0
$ wc -c roles/orchestrator.md   → 90912   (≤ 92160; на merge-base dca874da7 — 90004)
```

Канал (038): норма поведенческая, адресована caller-роли и идёт role-каналом. Производную пишет генератор, второй нормы нет.

## 4. Контроли своими руками (`nice -n 10`, по одному, TMPDIR=<копия>/tmp/j, pinned shellcheck 0.11.0)

```
B --model                        → CELLS 148 FAILURES 0                       rc=0  (105 s)
B --catalog                      → CELLS 148 STABS 49                         rc=0
B --sintaksis                    → SYNTAX                                     rc=0
check_context.sh                 → (хвост ПЕРЕСЕЧЕНИЕ … 234 …)                rc=0
check_provodka.sh . contracts/262-…                                           rc=0
B --stabs (полный, один раз)     → CELLS 148 FAILURES 0 … STABS 49 ZHIVYH 0   rc=0  (242 s)
B --repo . --compat              → rc=0 (128 s):
  COMPAT red_dver_perezapuska_072.sh BEFORE_RC 0 AFTER_RC 0 BYTE_EQUAL True
  COMPAT red_dver_bugfiks_080.sh     BEFORE_RC 0 AFTER_RC 0 BYTE_EQUAL True
  COMPAT red_dver_088.sh D0…D11      BEFORE_RC 0 AFTER_RC 0 BYTE_EQUAL True
  COMPAT verify_antiplacebo.sh --scope orch_restart BEFORE_RC 0 AFTER_RC 0 BYTE_EQUAL True
  COMPAT station-explicit-profile         BYTE_EQUAL True CONTROL True CANDIDATE True
  COMPAT station-explicit-invalid-profile BYTE_EQUAL True CONTROL True CANDIDATE True
  COMPAT station-explicit-profile-alias   BYTE_EQUAL True CONTROL True CANDIDATE True
B --repo . (один раз)            → CELLS 148 FAILURES 0                       rc=0  (129 s)
red_vynos_znachenij_234.sh --repo . → KLETKI 48 KRASNYH 0                     rc=0  (51 s)
```

Счёт я делал своей мерой, другой командой по сырому выводу, а не по итоговой строке батареи:
```
--repo .:  awk '/^GREEN /{g++} /^RED /{r++}'                       → GREEN=148 RED=0
--stabs:   awk '/^STAB /{n++; если «NAMED_RED True CONTROL True HONEST_NEIGHBOR True» t++}' artifact
           → STAB_LINES=49 ALL_TRUE=49; уникальных имён STAB 49
```

Красное предъявлено (п. 4): `--case profile-main` на production v1. Клон `tmp/v1prod` на merge-base dca874da7, где `scripts/orch_restart.sh` равен файлу во frozen-теге (`git diff --quiet` rc 0):
```
RED profile-main {… "errors": ["RESULT","MARKER","DELEGATION_ROOT","SOURCE_RESOLVER"], "rc": 2, "stdout": "", "stderr": "NOT_IMPLEMENTED: нет HANDOFF.md\n", "calls": []}
CELLS 1 FAILURES 1   rc=1
(OBJECT) GREEN profile-main {… "rc": 0, "stdout": "ПЕРЕЗАПУСК: маркер поставлен\n", "stderr": "" …}   CELLS 1 FAILURES 0   rc=0
```
Это совпадает с первой строкой §Приёмочный критерий: RED profile-main, rc2 «нет HANDOFF.md» вместо rc0.

Синтаксис production (своя мера):
```
$ bash -n scripts/orch_restart.sh   → rc 0
$ validate_std.sh bash scripts/orch_restart.sh → rc 1: SC2034 gc_rc (:591), SC2034 wt_head (:596)
$ git show dca874da7:scripts/orch_restart.sh | shellcheck -s bash - → rc 1: SC2034 gc_rc (:438), SC2034 wt_head (:443)
```
Оба SC2034 были и на базе, номера строк сдвинуты на дельту. Новых замечаний дифф не добавил.

## 5. Собственные мутации production (одноразовые клоны tmp/mut → tmp/mut-{a,b,c}, полная `B --repo tmp/mut-X`)

```
(а) mut-a: g_handoff станции `g "$@"` → `g_literal "$@"` (станционные log снова изолированы)
    CELLS 148 FAILURES 6 rc=1 — RED ровно station-env-icase-literal, station-env-glob-noglob, station-env-all,
    station-explicit-env-icase-literal, station-explicit-env-glob-noglob, station-explicit-env-all:
    rc 0 «ПЕРЕЗАПУСК» вместо rc 2 «нет HANDOFF.md», errors RESULT/MARKER/TRACE_ON_DENIAL/DELEGATION_ON_DENIAL. Поймана.
(б) mut-b: `project_paths_resolve "$REPO_ROOT"` → `project_paths_resolve "$ROOT"` (корень проекта подменён станционным)
    CELLS 148 FAILURES 80 rc=1 — красны все профильные клетки, в том числе profile-main
    (rc 2 «handoff: git не прочитал refs/heads/main:<installation>/HANDOFF.md», SOURCE_RESOLVER). Поймана.
(в) mut-c (своя, вне задания): `c_ep` через голый `g log` вместо `g_handoff log` (профильная дата без литерала и изоляции)
    CELLS 148 FAILURES 10 rc=1 — красны profile-literal-{top-fresh,top-old,glob-old,exclude-old,exclude-caret-old,
    star-old,question-old,bracket-old,colon-old,colon-slash-old}; у *-old rc 0 с маркером вместо rc 1 «до стартового следа». Поймана.
```
Живых мутаций нет.

## 6. Остатки контракта (НЕ ЗАЩИЩАЕТ, где ловец — reviewer)

- ОСТАТОК: НЗ-1 (caller ошибочно передал корень, сессию или маркер; «роль и reviewer проверяют живой вызов») — не укусил. Дифф не выводит корень или ветку из cwd, профиля или имени. Норма роли (roles/orchestrator.md:335) требует ORCH_STATE_BRANCH из BRANCH живой пин-пары. Живого проектного вызова в дельте нет (NOT_RUN ниже).
- ОСТАТОК: НЗ-3 (невидимость субагента >120 с; гонки Git/FS между проверками; ловец оператор/reviewer) — не укусил. lib_session и порог не тронуты. Новые чтения ref идут подряд (rev-parse → ls-tree → cat-file → log → log), закрепления SHA нет. Это та самая гонка смены ref, которую контракт явно оставляет границей (НЗ-5).
- ОСТАТОК: НЗ-5 (произвольная state-ветка вне пары main или wip/NNN/автор; гонка смены ref; ловцы orchestrator/reviewer) — не укусил. Дверь принимает любую существующую `refs/heads/*`, в том числе `feature`. Контракт такое явно допускает: И8 требует check-ref-format и настоящий ref, а сужение до 136-пары возложено на caller. Источник значения в норме роли — живая пин-пара, и дифф эту норму вносит. Удалённые ref, SHA и выражение HEAD отклоняются, это видно по клеткам profile-remote-ref, profile-sha-ref и profile-head-ref в зелёном `--repo`.
- ОСТАТОК: НЗ-6 (GC удаляет приземлённую state-ветку; ловец reviewer/оператор) — не укусил. GC и его аргументы не менялись (`--root "$REPO_ROOT"`). Чтения HANDOFF (ноги в1/в2) идут раньше ноги GC (д), так что после GC дверь этот ref не читает.
- Остаток для architect (не FAIL): `.review` О-1. В SDACHA.md строка «Repo-before-fix · … --repo . · 1 · 1» описывает production до исправления. На OBJECT `--repo .` даёт rc 0. [INFERENCE] `check_sdacha.sh … --run` на OBJECT разойдётся с листом так же, как на v1 (Rev262 О-1: «строка 9: фактический rc=0 ≠ заявленного 1»). Здесь `check_sdacha --run` не запускал: приёмка scoped.

## 7. Строки норм

СВЕРКА-СТАНДАРТОВ: н/п. `grep -nE 'ARCHITECTURE.md|CODING-STANDARDS' AGENTS.md` ничего не нашёл, каталога docs/ARCHITECTURE.md|CODING-STANDARDS.md нет. Механические проверки (bash -n, shellcheck, gen --check) — в §3–§4.
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт объявляет «АРХИТЕКТУРА: н/п — станционный Bash CLI, не продуктовая операция 188». `tooling/checks/cli.js` в дереве нет. bindings.json и модель в дельте не тронуты. Новых писателей и операций нет. Долг не расширен: новые входы — только ORCH_STATE_BRANCH и профиль проекта, их требует И7/И8.
Мобильный экран: н/п. FAST-TRACK: н/п (класс рисковый). Предмет-сверка 996: sourceCanon не объявлен.

Паразитная сложность (050), по артефактам дельты:
- `g_literal` (:174). (1) И9 «по одному разрешённому pathspec» и И6 «конформные пути переименуемы»: путь из резолвера может содержать pathspec-магию (Adv262a), а окружение caller может её навязать (Adv262b). (2) Состояния нет: подоболочка с unset, всё видно в argv. (3) Меняется 1 файл. (4) Интерфейс — `"$@"`, работа за ним — изоляция плюс литерал. (5) Потребители — клетки profile-literal-* и profile-env-*. Чужую грамматику не повторяет. ESSENTIAL.
- `g_handoff` + флаг `HANDOFF_PROFILE` (:180, :408). (1) И4/И10: станция побайтно как BASE, включая отказ Git (Adv262c), при профильной изоляции И9. (2) Состояние — один флаг, явно инициализирован 0 и выставляется только в воротах профиля. (3) 1 файл. (4) Интерфейс не вырос. (5) Потребители — station-env-* и station-explicit-env-*. ESSENTIAL.
- `HANDOFF_PATH`/`HANDOFF_REF` и блок выбора (:392-469). Требуются И7–И9. ESSENTIAL.
- Ветвь «handoff: git не прочитал … (rc N)» (:454-460). (1) И6: отказ инструмента — rc2 NOT_IMPLEMENTED, и его нельзя выдавать за «нет blob». (5) В зелёном `--repo` ни одна клетка этот текст не закрепляет. Достижима мутантом mut-b. Совет С-2, не блок: свойство названо, rc2 fail-closed соблюдён.
- `export NEXT_ID_LIB=1` (:416). ACCIDENTAL, совет С-1. Фрагмент: экспорт, хотя подключаемому файлу хватает неэкспортированной переменной, а пояснение в комментарии неверно. Отсутствующее свойство: на поведение экспорт не влияет. В check_no_leak.sh и gc_agent_branches.sh `grep next_id` пусто, check_no_leak и так получает NEXT_ID_LIB=1 через lib_zones.sh. Более простая форма есть: `NEXT_ID_LIB=1 . "$ROOT/scripts/next_id.sh"`, как в эталоне семьи. Без экспорта shellcheck даёт SC2034 (проверил), с префиксной формой — нет. Без названного отсутствующего свойства это совет.
- Комментарии. Описание изоляции и маршрута повторено четыре раза (шапка :24-50, :156-172, :437-452, :531-542). При следующей правке свойства меняются 4 места в одном файле. Совет С-3.
- Норма-строка роли и производная. ESSENTIAL: ПРОВОДКА требует её дословно, производную пишет генератор.
- Семья architect (ENV_CASES, STATION_ENV_DENIALS, named_red, PATHSPEC_STATES, 9 новых LINKS) — один артефакт. (1) И4/И9/И10. (5) Потребители — `--repo`, `--stabs`, `--compat` в строках приёмки. Ожидания литеральные, отдельного парсера нет. ESSENTIAL.

## NOT_RUN (честно)

Настоящий перезапуск живой сессии omp, проектные сессии (back-2, agent wip/136/demo), станционные таймеры и `check_sdacha.sh --run`. Формы контракта (spec_ready, precision, threat, ceilings, provodka --grammar) не перегонял: контракт равен frozen-тегу байт в байт. `verify.py --only station-base` (BASE CELLS 13) не перегонял: это доказательство architect и Adv262d, а станционные ожидания я проверил литералами и мутантом mut-a.

## Вывод

accept. OBJECT bb12a519b выполняет И7–И10 и сохраняет И1–И6 для конформных входов. Проверено своей мерой: полная батарея 148/0, стабы 49/49 «True ×3», compat 4+3 BYTE_EQUAL, сосед 234 48/0, profile-main красный на v1 и зелёный на OBJECT, три собственных мутанта production (6, 80 и 10 красных клеток, живых нет), ПРОВОДКА дословно, генератор согласован, персона 90912 ≤ 92160. Блокирующих находок нет. О-1 передан architect. Советы С-1…С-3 — в `.review/2026-12-21-262.md`.
