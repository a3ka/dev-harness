accept
OBJECT=0f6bf5e1f1c3dee50ecbe408412f4d480e6626b9
СУД: repo=dev-harness; предмет=071; фаза=реализация frozen/contracts/071/3 (WT-071-234, путь А, слово владельца R-0701 п.5); роль=reviewer; вызов=2 (первый по новому OBJECT; нумерация сквозная по предмету); модель-план=anthropic/claude-opus-5-5; сессия=Rev071b; SHA=0f6bf5e1f1c3dee50ecbe408412f4d480e6626b9; предыдущий=wip/071/adversary-b (accept на OBJECT); исключение=нет

# 071 v3 — суд реализации WT-071-234 + CI-058-K11-DIAG, reviewer, вызов 2

Номер вызова: в дереве OBJECT и на origin/main есть `verdicts/review/contracts-071-impl-v3-vyzov1.md`; на `origin/wip/071/reviewer-c` — `contracts-071-impl-v3.md` (без суффикса = 1). Максимум 1, значит K = 2.

## Среда

- Копия: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev071b`. Получена `git clone ssh://git@github.com/a3ka/dev-harness.git`, затем `git checkout -b wip/071/reviewer 0f6bf5e1f…`. `git rev-parse HEAD` = OBJECT. WORKTREE задания — только адрес доставки, туда не писал.
- Одноразовые клоны лежали в `tmp/j/mut` (OBJECT и 6569b9ed7) и `tmp/j/k11` (08bba7af3). Временное — в `tmp/j`.
- Станция: load ≈16–20 на 16 ядрах. Диск `/` заполнен на 99–100 %, свободно 2.9–8.6 GiB во время прогонов 1–3 полного раннера 071, 24→58 GiB во время прогона 4. Его заполняют и освобождают чужие процессы станции.

## Находки

Блоков нет. Production честен на всех достижимых входах, какие я испытал. Полный раннер 071 упал трижды по среде (ENOSPC). Четвёртый прогон, после того как диск освободился, дал rc 0. Подробности в §2.

- **ОСТАТОК Р-1 (ловец architect; test-only, judges.policy testFinding=residual).** Остаток adversary (1): «hash от cwd». Production берёт `git rev-parse --show-toplevel` (`scripts/gitw_preflight_071.sh:232`), и это верно. Adversary показал: честный код при вызове из `<repo>/scripts` даёт rc 0. Мутант `$PWD` батарея не различает, потому что `World.push` всегда идёт с `cwd=self.repo` (`provenance_071.py:459`). Нарушения обязательства на достижимом состоянии нет. Пробел только в батарее: нужна клетка вызова из подкаталога.
- **ОСТАТОК Р-2 (ловец architect; test-only).** Остаток adversary (2): `state-substring-outside` при отсутствующей базе не доходит до мутированного предиката. Production сравнивает `dirname` целиком (`:250`), подстрочного сравнения нет. Мой независимый мутант «без якоря» (`*/dev-harness-worktrees/*`) поймала соседняя клетка `state-foreign-hash` (таблица ниже). Защиту несут другие клетки, адресная клетка слаба. Нужно, чтобы адресная клетка существовала с заранее созданной базой.
- **ОСТАТОК Р-3 (ловец architect; test-only, мой).** Сравнение ветки и каталога без учёта регистра батарея не различает: мутант case-fold дал 47/47 зелёных. На моём входе честный код отказывает: ветка `wip/071/Author9d53bf` в каталоге `wip-071-author9d53bf` → rc 1, получатель не тронут. Мутант на том же входе даёт rc 0 и сдвигает получатель. Это расхождение честного кода и стаба на поддерживаемом входе: такой WT строит настоящий `git worktree add`. Клетки «регистр ветки ≠ регистр каталога» нет. Production верен.
- **ОСТАТОК Р-4 (ловец architect/reviewer; test-only, эквивалентен на поддерживаемых входах).** Если снять `[ "$top" = "$cand" ]` (`:260`), батарея остаётся 47/47. Расхождение появляется только тогда, когда база state лежит ВНУТРИ checkout push-репозитория, а у зарегистрированного WT удалён `.git`. На этом входе честный код даёт rc 1 «toplevel не совпадает», мутант — rc 0 и сдвигает получатель. `spawn_agent.sh` такую базу отказывает (`TMPDIR_INSIDE_MAIN`, :372, :378). Предполёт её не проверяет, а выбор базы через env — это «подмена env-ручек» из НЕ ЗАЩИЩАЕТ. Блоком не считаю. Клетку с базой внутри checkout стоит добавить.
- **СОВЕТ С-1 (оркестратору; задание ≠ дерево).** В задании названы «8 файлов» и production-коммит `bae856458`. Своя мера: `git diff --name-only d7ee3db27 OBJECT | wc -l` = 7; `git diff --name-status` даёт 2 A + 5 M = 7. `git cat-file -t bae856458` → `fatal: Not a valid object name`. Фактический production — `0f6bf5e1f` (сам OBJECT). Расхождение то же, что у adversary (его СОВЕТ). На предмет не влияет.
- **СОВЕТ С-2 (implementer; поведение строже прежнего).** Новая нога требует точного hash8 текущего toplevel (`:232–240`; функция `state_wtroot` с :223). Прежняя TMPDIR-нога принимает любой `[0-9a-f]{8}`. В двух случаях новая нога откажет (fail-closed), хотя WT штатный: push из linked-WT того же репо; spawn, запущенный из подкаталога, потому что `spawn_agent.sh:174` берёт `ROOT=pwd -P`. [INFERENCE: по коду, не прогонялось.] Лишнего допуска это не даёт, контракту не противоречит. Если такие пути пуша появятся, оператор получит именованный отказ.
- **СОВЕТ С-3 (implementer GC; только печать).** `WORKTREE_BASE` в GC не канонизирован (`${TMPDIR:-/tmp}`), а `STATE_WT_BASE` канонизирован (`pwd -P`). При совпадении баз через симлинк в TMPDIR сравнение «совпадение баз — один проход» (`gc_agent_branches.sh:459`) не сработает, и census напечатает остатки дважды. [INFERENCE: по коду, не прогонялось.] На удаление не влияет: удалений нет.
- **СОВЕТ С-4 (K11DIAG).** `tail -c 8192` может разрезать многобайтный UTF-8 символ в начале блока. Это косметика диагностики. Критерий и rc не затронуты.
- **СОВЕТ С-5 (журнал).** Первоисточник слова владельца R-0701 п.5 в дереве не найден. `git grep -n R-0701` даёт только цитаты оркестратора (HANDOFF.md:5,7; NABLIUDENIA.md:8510) и комментарии кода предмета. ADR `docs/owner/adr/2026-11-21-plan-fable.md` п.2–3 определяет «путь А» как процедуру: дверь в одном PR с клетками, без новой версии контракта, один reviewer сверяет, что дверь изменена ровно в объявленной части. Слово принято по заданию. Суд вёл по этой процедуре: третья нога чека (4) сверх «только две ветви» frozen 071/3 :180 — санкционированное словом расширение, а не самовольное ослабление.

## Остатки контракта (192)

- ОСТАТОК: К-16 — укусил. Новая нога (`state_lane_admit`, `scripts/gitw_preflight_071.sh:247–265`) допускает WT по месту под базой и Git-идентичности, без внешнего факта происхождения. Любой процесс с тем же uid, выполнивший `git worktree add <база>/dev-harness-worktrees/<hash8>/wip-NNN-x -b wip/NNN/x`, будет допущен. По силе это равно прежнему TMPDIR-допуску, который слово «путь А» велит повторить. Пример — мой casefold_probe, вход same-case: rc 0, получатель сдвинут. Ловцы по контракту — страж записи, adversary/reviewer и CI. Это не sandbox.
- ОСТАТОК: К-08 — не укусил. Порядок (4)→(2)→(3)→(1)→exec не менялся: новая нога встроена в `wt_flush` до резолвера. Окно между сканом и exec — прежнее.
- (НЕ ЗАЩИЩАЕТ «подмена env-ручек», ловец check_zones/CI, не reviewer.) Теперь базу допуска выбирают `HARNESS_AGENT_STATE_HOME` / `XDG_STATE_HOME` / `HOME`. Это прямое следствие слова «база lib_agent_state.sh». Ручкой тестов это не является: стаб-сервер и API не затронуты.

## 1. Предмет и воля

- `git diff frozen/contracts/071/3 OBJECT -- contracts/071-predpolet-gitw-push-main.md | wc -l` → 0 (rc 0).
- Источник базы — `source` из `lib_agent_state.sh`, формула не повторена. Preflight `:229`: `bash -uc 'source "$1"; agent_state_base' _ "$selector"`. GC `:450` — так же. Мутант «формула-копия» (игнорирует `HARNESS_AGENT_STATE_HOME`) пойман в обоих местах (таблица).
- Fail-closed при ошибке селектора: `|| return 0` оставляет `STATE_WTROOT` пустым, и новая нога не допускает. Относительный вывод → `return 0`. Клетки `state-missing-home` и `state-relative-base` зелёные. Мой мутант «откат на TMPDIR при отказе селектора» эквивалентен: TMPDIR-база уже покрыта прежней, более широкой ногой. Новых допусков он не создаёт, поэтому не краснеет.
- GC: удалений не введено. В диффе GC только `print`. `gc_sweep_base` выделен из прежнего тела без изменения веток печати. Клетка `census-preserves-all` зелёная.
- Прежний допуск без регресса: 28 прежних адресных клеток зелёные в `provenance_071.py --repo .` (ниже). `_krasnye_045.sh scripts/gitw` rc 0.

## 2. Приёмка на OBJECT (сырые rc)

- `python3 -B fixtures/gitw_predpolet/provenance_071.py --repo .` → rc 0, wall 28.69 с, `CELLS=47 GREEN=47 RED=0`. Своя мера: в выводе ровно 47 строк `^ok: `, а `len(CASES)` = 28 + 19 (STATE_GREEN 4 + 15 отрицательных), прочитано в коде.
- `bash fixtures/gitw_predpolet/red_predpolet_071.sh --model` → rc 0, 33.12 с, `CELLS=47 GREEN=47 RED=0`.
- `bash fixtures/gitw_predpolet/red_predpolet_071.sh --stabs` → rc 0, 45.33 с, `STABS=20 CAUGHT=20 RED=0`, все 20 строк `neighbour=True`. Задание называет 20/20, и это совпадает с 16 прежними + 4 `state-*` в `MUTANTS`.
- `bash fixtures/_krasnye_071.sh`. Прогоны 1–3 (22:07, 22:15, 22:29 UTC) → rc 1 каждый, это БЛОК-СРЕДЫ, а не предмет. stderr: «fatal: unable to write loose object file: No space left on device», затем die в стаб-паке старой shell-части: `ОТКАЗ: sv-zero: санкционированный worktree не построился`, `ОТКАЗ: sv-teg-sha: базовый пуш в bare не прошёл`, `ОТКАЗ: sv-podstr: базовый пуш в bare не прошёл`. Диск `/` при этом был заполнен на 99–100 %, свободно 2.9–8.6 GiB. Батарея держит все toy-миры (архив дерева ≈168 МБ, `git archive HEAD | wc -c` = 168314880) в `$WORK` до выхода. Слой provenance внутри каждого из трёх прогонов: `CELLS=47 GREEN=47 RED=0`. Политика environmentRetries=2 этими тремя прогонами исчерпана. Четвёртый прогон я сделал только после того, как причина среды ушла (`df`: свободно 24 GiB; освобождено не мной, я удалял только свои клоны). Это не слепой повтор, а первая проверка на исправной среде. Результат (22:37:38→23:12:27, wall 2089.11 с) → **rc 0**: `CELLS=47 GREEN=47 RED=0`, `честные клетки: 41/41 зелёные; стаб-пак 21/21 + дифф 21/21`. Своя мера по логу `tmp/j/full-071-4.log`: 42 строки `^ok: п` (п0 + 41; раннер считает `CELLS=$((OKN - 1))`, `red_predpolet_071.sh:1287`) и 21 строка `^ok: стаб-s`.
- `bash fixtures/_krasnye_045.sh scripts/gitw` → rc 0 (`k045 rc=0`), `gitw/red_gitw_obmen.sh rc=0`, `итог: 1 файлов, провалов 0`, 66 с.
- `python3 -B fixtures/gc_agent_branches/_state_census_071.py --repo .` → rc 0, `CELLS=18 GREEN=18 RED=0`.
- `bash scripts/verify_antiplacebo.sh --scope gc_agent_branches` → rc 0, «барьеров: 1 · фикстур: 9 · предъявлено красным повторным прогоном: 9». Запускал без параллельных записей в дерево. Своя мера: `ls fixtures/gc_agent_branches/case_*.sh | wc -l` = 9.
- Канарейка 016 И-5, дословно из `frozen/contracts/016/5^{commit}` (строка 181 блоба) → rc 0, вывод пуст.
- `bash scripts/check_ceilings.sh .` → rc 0, «потолки в порядке».
- `bash -n scripts/gitw_preflight_071.sh scripts/gc_agent_branches.sh` → rc 0.
- shellcheck 0.11.0 (пин) на обоих файлах. OBJECT: rc 1, SC2181 (preflight :288) и SC2329 (:597). База d7ee3db27 (выгрузка `git archive` в `tmp/j/base`): rc 1, те же SC2181 (:225) и SC2329 (:534) со сдвигом +63 строки. Новых замечаний нет. В `gc_agent_branches.sh` замечаний нет ни на базе, ни на OBJECT.

## 3. Неподгонка и красное

- Порядок: `6569b9ed7` architect (author/committer architect, 08:59:45/09:02:50) — родитель `0f6bf5e1f` implementer (09:40:29/09:41:30). В `6569b9ed7` только fixtures (5 файлов), в `0f6bf5e1f` только scripts (2 файла). Production-коммит фикстур не трогает. `origin/wip/071/architect-x` = `6569b9ed7`.
- Красное предъявлено моей мерой в клоне на `6569b9ed7` (production до реализации). `provenance_071.py --repo .` → rc 1, `CELLS=47 GREEN=43 RED=4`, красны ровно `state-override-live`, `state-xdg-live`, `state-home-live`, `state-base-alias-live`. `_state_census_071.py --repo .` → rc 1, `CELLS=18 GREEN=15 RED=3`, красны `gc-{override,xdg,home}-new-census`. Совпадает с SDACHA.md.
- Production не знает клеток. Grep `^+` диффа scripts по `state-|STATE_CASES|override|xdg-live|fixture|provenance|census_071|alias|missing-home|substring` → rc 1, совпадений нет. Ветвлений под имена клеток, случайные авторы или литералы нет.
- Правка раннера `red_predpolet_071.sh`: раньше красный provenance обрывал прогон, теперь прежний shell-пакет дорабатывает, а раннер выходит с rc provenance; rc 2 по-прежнему прерывает сразу. Ослабления нет: ненулевой rc сохраняется. Плюс копия `lib_agent_state.sh` в toy. Обе правки в ЗОНА architect 071/3.

## 4. Область

- 071: `git diff --name-status d7ee3db27 OBJECT` → A `fixtures/gc_agent_branches/_state_census_071.py`, A `fixtures/gc_agent_branches/case_state_census_071.sh`, M `fixtures/gitw_predpolet/{SDACHA.md,provenance_071.py,red_predpolet_071.sh}`, M `scripts/gc_agent_branches.sh`, M `scripts/gitw_preflight_071.sh` — 7 файлов (см. С-1).
- Зоны, сверены по блобам. `scripts/gitw_preflight_071.sh` — «ЗОНА implementer: scripts/gitw scripts/gitw_preflight_071.sh …» frozen 071/3. `scripts/gc_agent_branches.sh` — «ЗОНА implementer: scripts/spawn_agent.sh scripts/land_agent.sh scripts/gc_agent_branches.sh …» frozen 016/5 :230; frozen 071/3 «РАБОТА НЕ РАЗДАЁТСЯ … gc_agent_branches.sh (072)» означает, что раздачи нет от 071, а владение 016/5. `fixtures/gitw_predpolet/{provenance_071.py,SDACHA.md,red_predpolet_071.sh}` — ЗОНА architect 071/3. `fixtures/gc_agent_branches/` — «ЗОНА architect: … fixtures/gc_agent_branches/ …» frozen 016/5 :229.
- ПЕРЕСЕЧЕНИЕ 087 («gitw_preflight_071.sh — меняется только WT-допуск; ci_klass, порядок и отказы кодового хеша сохраняются»): оба хунка preflight лежат внутри блока чека (4): комментарий и функции `:210–265`, вызов в `wt_flush` `:267–301`. ci_klass и кодовый хеш не тронуты.
- author==committer в обоих коммитах (architect/architect, implementer/implementer). Атомарность: одна задача у architect (клетки), одна у implementer (production), обе со ссылкой на 071.
- `check_zones.sh` полностью не гонял (исторический timeout 300 с). Зоны сверены своей мерой по блобам.
- K11DIAG: `git diff --name-only d7ee3db27 08bba7af3` → `fixtures/workshop_project/red_sharing_agentdb.sh` (+15/−2), один коммит `08bba7af3` architect/architect, родитель `d7ee3db27`. Файл входит в семью 058; ЗОНА architect frozen 058 — по заданию, блоб 058 отдельно не читал.

## 5. K11DIAG по существу

- Условие успеха `[ "$r1" -eq 0 ] && [ "$r2" -eq 0 ]` не изменилось. Не изменились `env -u …` (пять переменных), порядок 054 → 055 и число запусков (по одному). Добавлены только перенаправление в `$WORK/k11-05{4,5}.log` (`$WORK` — mktemp -d батареи с trap `rm -rf`, :68–69) и блок печати при `r1≠0 || r2≠0`, в stderr.
- Честно: `bash fixtures/_krasnye_058.sh` на `08bba7af3` → rc 0 (`итог 058: rc=0`), 186.04 с, «честная часть: 16/16 зелёная; предъявлений: стабы 9/9 + дифф 9/9 + честные 16/16». Строк `к11:` в выводе нет, зелёный путь молчит.
- Красный вход (одноразовый клон на `08bba7af3`): в копию `fixtures/_krasnye_054.sh` второй строкой вставлен вывод 100 строк по 198 байт и `exit 3`. `bash fixtures/_krasnye_058.sh` → rc 1 (`итог 058: rc=1`), 61.24 с. В stderr шапка `к11: _krasnye_054 rc=3, _krasnye_055 rc=0`, затем `--- _krasnye_054: хвост ---`. Хвост — строки 060…100 (41 полная строка × 198 Б = 8118 Б) плюс обрезанный фрагмент 74 Б: ровно 8192 Б и 42 строки, то есть ≤60 строк и ≤8192 байт. Блока 055 нет: печатается только упавшая батарея. Дальше `058-батарея: честная клетка к11 красная`, `честная часть: 15 из 16`, стаб-пак 9/9 + дифф 9/9. Клон восстановлен (`git checkout`, porcelain пуст) и удалён. Флейк к11 при честном прогоне не воспроизвёлся: повтор не понадобился.

## Мутации (мои; одноразовый клон `tmp/j/mut` на OBJECT, одна замена, восстановление `git checkout`, клон чист после всех: `True`)

Драйвер `tmp/j/mutate.py`, вывод — `tmp/j/mutations.log`. Для preflight использовался `provenance_071.py --repo .` (47 клеток), для GC — `_state_census_071.py --repo .` (18).

| Мутация (файл: замена) | Результат | Клетки |
|---|---|---|
| preflight: hash8 от `basename` toplevel вместо полного canonical пути | краснеет: rc 1, 43/47 | state-override-live, state-xdg-live, state-home-live, state-base-alias-live |
| preflight: допуск без якоря — `case "$cand" in */dev-harness-worktrees/*` вместо `dirname = STATE_WTROOT` | краснеет: rc 1, 46/47 | state-foreign-hash |
| preflight: ветка↔каталог без учёта регистра (`tr upper lower`) | НЕ краснеет: rc 0, 47/47 | — (Р-3; на моём входе честный rc 1, мутант rc 0, получатель сдвинут) |
| preflight: снята проверка `top = cand` | НЕ краснеет: rc 0, 47/47 | — (Р-4; различим только при базе внутри checkout: честный rc 1, мутант rc 0) |
| preflight: формула базы вместо `source lib_agent_state.sh` | краснеет: rc 1, 45/47 | state-override-live, state-base-alias-live |
| preflight: отказ селектора → откат на `${TMPDIR:-/tmp}` | НЕ краснеет: rc 0, 47/47 | эквивалентен: TMPDIR-база уже допущена прежней ногой, новых допусков нет |
| GC: census печатает и пустые каталоги | краснеет: rc 1, 15/18 | gc-{override,xdg,home}-directories-not-census |
| GC: формула базы вместо `source` | краснеет: rc 1, 17/18 | gc-override-new-census |

Пробы на честном и мутанте: `tmp/j/casefold_probe.py` (честный: same-case rc 0 advanced=True; case-differs rc 1 advanced=False, «посторонний worktree … путь не runtime и не isolated»; мутант case-fold: оба rc 0 advanced=True) и `tmp/j/toplevel_probe.py` (честный: обе rc 1; мутант no-toplevel: base-inside-checkout rc 0 advanced=True).

## Паразитная сложность (050)

- `state_wtroot()` + `STATE_WTROOT`/`_TRIED` (preflight). (1) Слово R-0701 п.5: допуск под базой lib_agent_state. (2) Ленивый кеш в глобалах; наблюдаем только через допуск или отказ. (3) Свойство «где живут WT агентов» теперь меняется вместе в трёх файлах: lib (база), spawn_agent (hash8 ROOT), preflight + GC (повтор hash8-конвенции). Раньше preflight hash не сверял, так что связность выросла на один файл. (4) Новых флагов и аргументов нет; читаемые env — через lib. (5) Потребитель — 19 клеток `state-*`. ESSENTIAL: без точного hash8 клетка `state-foreign-hash` не проходит.
- `state_lane_admit()` (preflight). (1) Ветка wip/NNN/автор под базой и та же Git-идентичность. (2) Состояния нет, rc 0/1. (3) 1. (4) Глубокий: два аргумента скрывают канонизацию, разбор ветки, toplevel и common-dir. (5) Клетки `state-*`. ESSENTIAL.
- `REPO_COMMON_DIR` (preflight). Вычисляется всегда, даже без новой ноги: лишний `git rev-parse`. Свойство — common-dir из 6-го инварианта. ESSENTIAL по свойству, лишняя работа копеечная. Не находка.
- `gc_sweep_base()` + нога `STATE_WT_BASE` (GC). (1) R-0701 п.5: census в том же PR. (2) Только stderr. (3) 1. (4) Один аргумент. (5) `case_state_census_071.sh` в verify_antiplacebo (CI ap1). ESSENTIAL.
- `fixtures/gc_agent_branches/_state_census_071.py` + `case_state_census_071.sh` — одна семья. (1) Census обеих баз без удаления. (2) Собственный `.git` на каждый мир. (3) Модель повторяет строки печати SWEEP (`:56–64`): при правке формата печати GC меняются два файла. Так устроен режим `--model` у всех семей 071. (5) CI ap1. ESSENTIAL.
- `provenance_071.py` STATE_CASES + 4 MUTANTS — одна семья. ESSENTIAL, потребитель — раннер `_krasnye_071.sh` (CI).
- `red_predpolet_071.sh` `provenance_rc`. ESSENTIAL: прежний пакет больше не маскируется. Потребитель — раннер.
- K11DIAG: два лога в `$WORK` + блок печати. (1) R-0701 п.5 / CI-058-K11-DIAG. (2) Временные файлы внутри существующего `$WORK`. (3) 1. (5) CI-шаг 058. ESSENTIAL.

## СВЕРКА-СТАНДАРТОВ

н/п: `grep -c 'ARCHITECTURE\|CODING-STANDARDS' AGENTS.md` = 0, документа архитектуры и стандарта кода в дереве нет (`ls docs/ARCHITECTURE.md docs/CODING-STANDARDS.md` → нет файлов).

## СВЕРКА-АРХИТЕКТУРЫ

н/п: модели 188 в дереве нет (`tooling/checks/cli.js`, `bindings.json` отсутствуют). Размещение: production в scripts/ рядом с прежним крюком, источник базы — единый lib (без второй формулы). Писатели: preflight и GC только читают (GC печатает в stderr). Новых операций записи нет. Долг не расширен: shellcheck не вырос.

## Не проверено

- Первоисточник R-0701 п.5 (С-5); принят по заданию и цитатам оркестратора.
- Блоб frozen 058 для ЗОНА K11DIAG не читал, принято по заданию.
- `check_zones.sh` целиком, `check_sdacha --run`, живой GitHub/CI — не запускались.
- С-2 и С-3 выведены из кода, не прогонялись.
- Гонка «подмена каталога между сканом и exec» в новой ноге не моделировалась (К-08).
- Старый shell-пакет 071 исполнен один раз (прогон 4). Повтор на флейк не делал.

## Трасса модели

- `bash scripts/models_actual.sh --tsv --bind --session Rev071b | tee tmp/j/trace.tsv` → rc 0. Две строки `reviewer	anthropic/claude-opus-5-5	allowed	Rev071b	0f6bf5e1f1c3dee50ecbe408412f4d480e6626b9`.
- `bash scripts/check_sud_model.sh --verdict reviewer --trace …/tmp/j/trace.tsv --object 0f6bf5e1f1c3dee50ecbe408412f4d480e6626b9 --session Rev071b --assigned-model anthropic/claude-opus-5-5` → rc 0, «СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт reviewer материализуется».
