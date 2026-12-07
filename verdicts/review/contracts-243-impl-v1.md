accept
OBJECT=8f0582143061d4512c40d5ff52710f08323677ee
СУД: репо=dev-harness; предмет=243; фаза=реализация v1 (после арбитража); роль=reviewer; вызов=1/2; модель-план=anthropic/claude-opus-5-5; сессия=Rev243; SHA=8f0582143061d4512c40d5ff52710f08323677ee; предыдущий=wip/243/adversary-b (FAIL, OBJECT e8417a247) → арбитраж wip/243/arbiter; исключение=нет
МОДЕЛЬ-ФАКТ: `bash scripts/models_actual.sh --tsv --bind --session Rev243` rc0, дословно две строки `reviewer	anthropic/claude-opus-5-5	allowed	Rev243	8f0582143061d4512c40d5ff52710f08323677ee`; fallback-строк нет; `bash scripts/check_sud_model.sh --verdict reviewer --trace <копия>/tmp/j/trace.tsv --object 8f0582143061d4512c40d5ff52710f08323677ee --session Rev243 --assigned-model anthropic/claude-opus-5-5` rc0 «СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт reviewer материализуется». Судья не автор OBJECT: авторы — implementer и architect (см. «Область»).

## Решение

БЛОКОВ нет. Решение арбитра исполнено полностью: проверка полноты проходит по КАЖДОЙ записи workflow_runs до отбора по sha/workflow (`scripts/check_ci_gate.sh:259–263`, отбор `mine` — следующая строка 264), противоречащий комментарий заменён (`:254–258`). Неполная запись чужого sha теперь даёт именованный rc1 `CI_REQUIRED_CHECKS_EVENT`; полная чужая запись и полный run другого workflow остаются безвредны. Пять адресных клеток `event-foreign-*` красны против production e8417a247 (сырой вывод ниже) и зелёны на OBJECT. Остатки К-08/К-09 вызова 1 закрыты клетками `gate-profile-*` и `event-latest-failure` (мутации M4–M6). Станционный путь (`station-*`, 087 Б1, 098, b13) и `legkij` 3→0 не сломаны. Accept относится к неизменному OBJECT; он не удостоверяет CI-шаг `check:ci-required-checks-243-family-selftest` (носитель — orchestrator) и живой GitHub.

Копия судьи: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev243` (собственный clone `ssh://git@github.com/a3ka/dev-harness.git`), ветка `wip/243/reviewer`, `git rev-parse HEAD` при начале = OBJECT. `bash scripts/pre_judge.sh setup --repo <копия> --object 8f0582143061d4512c40d5ff52710f08323677ee --subject 243 --role reviewer` rc0 (`JUDGE_SCRATCH=<копия>/tmp/j`). Политика (`python3 -B scripts/judges_policy.py resolve --repo .`, rc0): reviewerCalls=2, adversaryCalls=2, onExhaustion=arbiter, testFinding=residual. Эксперименты с production — только в одноразовых клонах `<копия>/tmp/j/mut` и `<копия>/tmp/j/reg` (собственный .git, HEAD=OBJECT), исходное содержимое восстановлено (`CLONE_CLEAN_AFTER True`, `git status --short` пуст).

## Остатки «НЕ ЗАЩИЩАЕТ» (проверены первыми)

- ОСТАТОК: К-16 — не укусил: «подмена доверенного API, curl/git/runtime или workflow участником с правом записи» (ловцы изоляция, GitHub permissions, reviewer). Дифф не меняет границу доверия: те же `curl -fsS -m 20` с прежними заголовками, токен прежним `GITHUB_TOKEN:-GH_TOKEN` (`check_ci_gate.sh:198–200` вне хунков; клетка `token-gh` зелёна); новый запрос `actions/runs?head_sha=` идёт тем же curl (`:237–241`). Имя проверки из профиля нигде не исполняется — передаётся python аргументом и сравнивается строкой (`:276`, `:334`).
- ОСТАТОК: К-16 — не укусил: «криптографическое происхождение общих check-runs… writer098 сохраняет свою отдельную проверку происхождения» (ловец reviewer). Хунки диффа gate: `@@ -18`, `@@ -191…` и ниже; писатель `--check-row` (`:89–158`) не тронут; `bash fixtures/_krasnye_098.sh` rc0 (`ИТОГ стаб-пак 098: rc=0`, `ИТОГ 098: rc=0`).
- ОСТАТОК: К-03 — не укусил: «остальные ходы Ш-5» (ловец orchestrator) — в диффе нет preDone/удаления скриптов/ci.workflow-warning/pack.maxBytes/мобильного UI; 12 файлов, перечень ниже.
- ОСТАТОК: К-04 — не укусил (ловец reviewer, передан adversary v1/v2 и арбитром): два мока вне §Совместимость — решение в Р1 ниже: приемлемый остаток, не БЛОК.

## Находки — пакет, статус ready

- [ ] **Р1 — ОСТАТОК, К-04 (миграция тестовых входов вне перечня §Совместимость), ловец reviewer; коммит architect 0b9c2f74b вне ЗОН frozen 243/1.** По Н-100 (зона автора — объединение зон всех замороженных контрактов) оба пути лежат в ЗОНАХ architect других контрактов: `contracts/098-…:99` `fixtures/dokazatelstva_098/`, `contracts/992-…:49` и `013`/`027` `fixtures/freeze_contract/` (`git grep '^ЗОНА …' HEAD -- contracts/`, rc0; блобы высших заморозок не сверял, машинный check_zones не завершился — см. таблицу). Пути `fixtures/dokazatelstva_098/_mir.sh:126` и `fixtures/freeze_contract/b13_token.py:178`. `git diff ddccf1280 8f0582143 -- <оба>`: в каждом ровно одна строка — к записи check-run добавлено `status: completed`; ни ожидаемый rc, ни conclusion, ни предикаты не тронуты; записи с `failure`/пустым conclusion остаются отказом (g087: `conclusion()` вне success → «без завершения»/«→ failure»; writer `status` не читает). Правка необходима, а не косметика: собственный замер в `<копия>/tmp/j/reg` — вернул оба мока к базе при production OBJECT: `red_b13_token.sh` → `cases=54 observations=54 failures=6`, rc1; `_krasnye_098.sh` → `КРАСНО: semantika-008: бесфлаговый гейт не зелёный на зелёном base (rc=1, … ci-a → без завершения …)`, `ИТОГ 098: rc=1`; с моками OBJECT оба rc0. Причина — И4 «Записи завершены», т.е. та же миграция, которую frozen §Совместимость прямо предписывает для `fixtures/check_ci_gate/_repo.sh` («положительный ответ дополняется status=completed (фактическая схема API)») и для fake API 087. Ни одна клетка 992/098 не ослаблена: полярность и число клеток прежние (54/54; 098 стаб-пак rc0). Решение: приемлемый остаток с ловцом reviewer; закрытие — строка перечня в следующей редакции контракта/реестре миграции входов (architect), не исправление production.
- [ ] **Р2 — СОВЕТ, 050 ACCIDENTAL (недостижимые ветви), очередь implementer.** `scripts/check_ci_gate.sh:267–268` (`if any(type(r.get("id")) is not int for r in mine): emit(… "id workflow_run не целое")`), `:264` (`type(r) is dict and` в отборе `mine`) и `:274` (`type(event) is not str or`) после цикла полноты `:259–263` недостижимы: каждая запись уже dict с целым id и строковыми head_sha/path/event. Свойства контракта, требующего их, нет; более простая форма проходит те же строки приёмки — мутация M12 (удалена ветвь `:267–268`) даёт `B --repo .` rc0 `CELLS 62 FAILURES 0`. Комментарий `:230–231` перечисляет только неполноту total_count, а не записей. Не блок: решение арбитра прямо велит «точный фильтр sha/path, max id и последующие правила события оставить по прежнему обязательству» — минимальная правка; удаление — отдельная несемантическая чистка.
- [ ] **Р3 — ОСТАТОК, К-10 (testFinding=residual), очередь architect.** `probe.execute` (`probe.py:295–298`) у негативных клеток требует rc, непустой stderr, отсутствие Traceback и имя отказа, но не пустой stdout; раздельность труб удостоверена байтово только у `station-*` (сравнение с legacy). Production честен: все отказы идут через `die` в stderr (`:79`); у новой семьи в моих прогонах это не проверено отдельной клеткой. Не блок по testFinding=residual.

Других блоков, советов и остатков нет. Продукт не исправлялся; в коммит судьи входит только этот файл.

## Обязательства frozen 243/1 против OBJECT

Источник: `git show 'frozen/contracts/243/1^{commit}:contracts/243-sh5a-ci-required-checks.md'` rc0, прочитан целиком (И1–И6, §Совместимость, §Приёмочный критерий, ЗОНЫ, ПРОВОДКА, НЕ ЗАЩИЩАЕТ). Слово владельца R-0656/V-0233 (усиление входа с отсутствующим итогом; словарь 227 без изменений) — по заданию и critic; живой журнал владельца отдельно не удостоверялся. Дифф не трогает `config/zashivki.json`; усиление видно клеткой `station-full-missing` (legacy rc0 → новый rc1).

- И1: грамматика только в resolver (`profile_resolver.sh` блок 243 + `repo:ci:requiredChecks:optional` в SCHEMA_LEVELS): закрытый алфавит событий, `\A[A-Za-z0-9][A-Za-z0-9_.:/() ,+-]*\z`, лист в `defaults.ci` → `CI_REQUIRED_CHECKS_LAYER` до scan_levels; авария jq (rc>1) — отказ. Клетки profile-* (13) зелёны.
- И2: gate зовёт полный resolver при существующем (в т.ч. битой ссылкой) `harness.project.json` (`:214–217`), отказ → `CI_REQUIRED_CHECKS_PROFILE` до любого API-запроса (клетки `gate-profile-*` требуют пустой API-журнал); `HARNESS_PROJECT_LAYER_ROOT` иначе корень. Собственная проверка станции: `HARNESS_PROJECT_LAYER_ROOT=$PWD bash scripts/profile_resolver.sh --repo .` rc0, `.ci` = `{"value":{"workflow":".github/workflows/ci.yml","requiredChecks":{"push":"legkij","pull_request":"legkij"}},"origin":"repo"}`.
- И3: `total_count` целое и равно числу записей (иначе отказ — неполная страница не принимается); полнота каждой записи до фильтра; max id среди точных head_sha/path независимо от conclusion; событие вне карты → `CI_REQUIRED_CHECKS_EVENT`; без ключа запроса нет; `GITHUB_EVENT_NAME` не читается.
- И4/И5: python-вердикт `:315–352`: `total_count` int (bool отвергнут `type() is int`), `status == completed`, conclusion ∈ {success, skipped}, активный итог литерально (имя либо имя + ` (`), иначе `CI_REQUIRED_CHECKS_REQUIRED: <имя>`; без ключа — минимум одна непропущенная, весь skipped → `CI_REQUIRED_CHECKS_EMPTY`; skipped вне явно неактивных → прежний `ci_klass.sh dokaz` (`:381–390` без изменения кодов).
- И6: `grep -c legkij scripts/check_ci_gate.sh` → `0` (rc1, нет совпадений); на базе `git show ddccf1280:scripts/check_ci_gate.sh | grep -n legkij` — 6 строк, из них исполняемые `:231`, `:250` и диагностика. `measure.py` → `EXECUTABLE_LEGKIJ BEFORE 3 AFTER_MODEL 0`. Писатель 098 и шаги 1–3 (sha, origin/main, repo, токен) не тронуты.

ПРОВОДКА: `guard=scripts/check_ci_gate.sh` существует, его вызывают `scripts/judge_gate.sh` (форма 008 «sha первым», сохранена `:164–169`) и `check_judge_gate.sh`; это барьер именно этого предмета. ПРОВОДКА-ЭНФОРСМЕНТ обоснован честно: перенос источника политики существующей двери, не новая норма роли. sourceCanon в `harness.project.json` не объявлен (`grep -c sourceCanon harness.project.json` → 0) — норма 996/1 неприменима.

СВЕРКА-СТАНДАРТОВ: AGENTS.md станции не объявляет документ архитектуры/стандарт кода (`grep -n -i -E 'ARCHITECTURE|CODING-STANDARDS|СТАНДАРТ' AGENTS.md` — совпадений нет) — сверка неприменима; дифф держит прежние конвенции двери (`die`/`skip`, именованные отказы, раздельные трубы, `set -euo pipefail`).

СВЕРКА-АРХИТЕКТУРЫ: frozen «АРХИТЕКТУРА: не применимо — конфигурация станции, без продуктовой операции модели 188». Размещение: грамматика в единственном resolver, потребитель — gate (второго парсера профиля нет); зависимости — прежние git/curl/jq/python3; новых писателей нет (gate и resolver только читают; писатель 098 не тронут); новых операций модели нет; `bindings.json` не затронут; долг не расширен (`legkij` из исполняемой части убран); diff модели — нет (L-уровень не возникает).

## Судейская цепочка (первоисточники)

`git fetch origin` rc0. Прочитаны: critic `verdicts/critic/contracts-243-v1.md` (accept контракта, OBJECT 38558a844); `git show origin/wip/243/adversary:verdicts/adversary/contracts-243-impl-v1.md` (FAIL, OBJECT 0b9c2f74b: неполная запись без path; остатки К-08/К-09, К-04); `git show origin/wip/243/adversary-b:verdicts/adversary/contracts-243-impl-v2.md` (FAIL, OBJECT e8417a247: неполная запись ЧУЖОГО sha); `git show origin/wip/243/arbiter:verdicts/arbitration/predmet-243-kap-adversary.md` (adversary прав; полнота всех записей до отбора; исполнение — reviewer, третий adversary не нужен).

Исполнение решения арбитра проверено независимо:
1. Production: `git diff e8417a247 8f0582143 -- scripts/check_ci_gate.sh` — снят ранний `continue` по чужому строковому head_sha, проверка dict/int id/str head_sha/path/event идёт по всем записям; фильтр sha/path, max id и правила события не менялись (как велит арбитр).
2. Красное→зелёное на настоящих production-дельтах (клон reg, батарея OBJECT): production e8417a247 → `B --repo .` rc1 `CELLS 62 FAILURES 5`, RED ровно `event-foreign-incomplete`, `event-foreign-no-id`, `event-foreign-no-event`, `event-foreign-path-nonstring`, `event-foreign-id-bool` (каждый `expected=1 rc=0 EFFECT=True stdout=b''`, stderr «ok CI зелёный…»); production OBJECT → rc0 `CELLS 62 FAILURES 0`. Соседи `event-foreign-sha` (полная запись чужого sha) и `event-foreign-workflow` (полный run другого workflow рядом со своим) зелёны на обоих.
3. Стаб `skip-foreign-validation` воспроизводит именно существовавший пропуск: его вставка в модель (`model.py`, «skip foreign string SHAs only during validation») ≡ ранний continue e8417a247; моя мутация M1 (тот же continue в production OBJECT) даёт тот же набор из 5 RED, что и настоящий e8417a247. Связи — только `model.LINKS` (Н-39); `--stabs`: у стаба `NAMED_RED True HONEST_NEIGHBOR True`, сосед `event-foreign-sha`.
4. К-08/К-09 вызова 1: «битый профиль → exit 0» — M4 и вариант «отказ → ключа нет» M5 ловятся `gate-profile-broken`, `gate-profile-incomplete`; «фильтр success до max id» — M6 ловится `event-latest-failure`.

Красное предъявлено и для исходного предмета: production базы ddccf1280 (gate+resolver+профиль) с батареей OBJECT → `B --repo .` rc1 `CELLS 62 FAILURES 45`, в т.ч. RED `mobile-push`, `mobile-pr`, `default-skipped` (отказ «лёгкое задание legkij … нет») и `station-full-missing` (legacy rc0).

## Область и неподгонка

База ветки — `git merge-base origin/main 8f0582143` = `ddccf1280063193feae3cd2741f3c77164f0ef86`. Названная заданием `023eff3da` — более поздний main, не предок OBJECT (`git merge-base --is-ancestor 023eff3da HEAD` rc1): `git diff --stat 023eff3da 8f0582143` даёт 74 файла чужих предметов (обратная дельта main), поэтому область судится от ddccf1280. `git diff --stat ddccf1280 8f0582143` rc0 — 12 файлов:

```
fixtures/check_ci_gate/_repo.sh                    (implementer 4814d0420)
fixtures/ci_b_087/_toy.sh                          (implementer 4814d0420)
fixtures/dokazatelstva_098/_mir.sh                 (architect 0b9c2f74b) — Р1
fixtures/freeze_contract/b13_token.py              (architect 0b9c2f74b) — Р1
fixtures/workshop_project/ci_required_checks_243/{SDACHA.md,acceptance.py,evidence.txt,model.py,probe.py}  (architect cad478b82, f61702427)
harness.project.json                               (implementer 4814d0420)
scripts/check_ci_gate.sh                           (implementer 4814d0420, e8417a247, 8f0582143)
scripts/profile_resolver.sh                        (implementer 4814d0420)
```

Production ⊆ ЗОНА implementer frozen 243/1; батарея ⊆ ЗОНА architect; `_orakul.py` не тронут. Вне зон — только два мока Р1. Каждая задача — свой коммит со ссылкой на 243; авторы соответствуют ролям. Нормативные документы (roles/, AGENTS.md, frozen-текст контракта) не правились.

Неподгонка: implementer не трогал файлы батареи; architect не трогал production. Дельта батареи `ddccf1280..OBJECT` аддитивна: новые CASES/NEGATIVE/REASONS/LINKS и условия `valid = valid and …`; ни одно прежнее ожидание не снято; изменённые строки `probe.py` — только расширение списков (`event-latest-failure` в ветви pull_request, `gate-profile-broken` в порче профиля), `acceptance.py` — добавлен режим `--corrections` дозаписи свидетельства. Модель PROFILE не переписана под production: добавлены только asserts полноты всех записей.

## Собственные прогоны — команды, сырой итог, rc

TMPDIR=`<копия>/tmp/j` (для клонов — `<копия>/tmp/j/treg`, `tmut`, `t087`, вне дерева клона). B = `bash fixtures/workshop_project/ci_required_checks_243/red_ci_required_checks_243.sh`. Последовательно на OBJECT:

| Команда | rc | Сырой итог |
|---|---|---|
| `B --repo .` | 0 | `CELLS 62 FAILURES 0`; своя мера `… --repo . \| grep -c '^ok '` → `62` |
| `B --model` | 0 | `CELLS 62 FAILURES 0` |
| `B --stabs` | 0 | `STABS 32 FAILURES 0`; 32 строки `STAB <имя> NAMED_RED True HONEST_NEIGHBOR True` (20 исходных + 12 новых: discard-run-×6, swallow-×2, success-before-max, skip-foreign-validation, validate-run-path-only, validate-run-id-only) |
| `B --catalog` | 0 | `CELLS 62 STABS 32`; своя мера `grep -c '^STAB '` → `32` |
| `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck B --sintaksis` | 0 | вывод пуст |
| `python3 -B …/context.py` | 0 | `FROZEN_SOURCES 135 INTERSECTIONS 327 LEGKIJ_FILES 65` |
| `python3 -B …/measure.py` | 0 | `EXECUTABLE_LEGKIJ BEFORE 3 AFTER_MODEL 0`; `REPORT_LINES BEFORE 87 AFTER_MODEL 87` |
| `grep -c legkij scripts/check_ci_gate.sh` | 1 | `0` |
| `bash scripts/verify_antiplacebo.sh --scope check_ci_gate` (клон reg) | 0 | `барьеров: 1 · фикстур: 8 · предъявлено красным повторным прогоном: 8` |
| `bash fixtures/freeze_contract/red_b13_token.sh` (клон reg) | 0 | `cases=54 observations=54 failures=0` |
| `bash fixtures/_krasnye_098.sh` (клон reg) | 0 | `ИТОГ стаб-пак 098: rc=0`; `ИТОГ 098: rc=0` |
| `env TMPDIR=<копия>/tmp/j/t087 bash fixtures/_krasnye_087.sh` (клон reg) | 0 | `ИТОГ 087: клеток ok=110 КРАСНО=0; стаб-пак: поймано 31/31 (subject)` |
| `bash scripts/check_zones.sh .` (полный) | — | БЛОК-СРЕДЫ: обрыв по timeout 600 с на истории (последняя строка «контракт 045 … СПАСЕНО»), итога нет |
| `bash scripts/check_zones.sh --incr <копия>/tmp/j/zones.cache .` (кеш = ddccf1280) | — | БЛОК-СРЕДЫ: `incr: check_zones судит ddccf128..8f058214 (6 коммитов)`, затем перечень ok-контрактов и «процессных вне суда:», процесс снят дедлайном ~1160–1200 с до итоговой строки/rc; FAIL-строк в выводе нет |

## Мутации (клон mut, по одной замене в `scripts/check_ci_gate.sh`, `B --repo .` каждая)

Драйвер `python3 -B <копия>/tmp/j/mutations.py` rc0; честный OBJECT в том же клоне до мутаций — rc0 `CELLS 62 FAILURES 0`; после — `CLONE_CLEAN_AFTER True`.

| Мутация | B rc; итог | Краснеет | Не краснеет (и почему) |
|---|---|---|---|
| M1 вернуть ранний `continue` по чужому строковому sha (код e8417a247) | 1; 62/5 | event-foreign-incomplete, -no-id, -no-event, -path-nonstring, -id-bool | event-run-null (None не проходит `type(r) is dict` и до continue) |
| M2 полнота: только path | 1; 62/4 | event-no-sha, event-foreign-no-id, event-foreign-no-event, event-foreign-id-bool | event-no-id/no-event/id-noninteger своего sha — отказ той же причиной `CI_REQUIRED_CHECKS_EVENT` поздней ветвью |
| M3 полнота: только id | 1; 62/6 | event-no-path, event-no-sha, event-path-nonstring, event-foreign-incomplete, event-foreign-no-event, event-foreign-path-nonstring | event-no-event — та же поздняя причина |
| M4 отказ resolver → `exit 0` | 1; 62/2 | gate-profile-broken, gate-profile-incomplete | — |
| M5 отказ resolver → «ключа нет» (`merged='{}'`) | 1; 62/2 | gate-profile-broken, gate-profile-incomplete | — |
| M6 фильтр `conclusion == success` до max id | 1; 62/1 | event-latest-failure | — |
| M7 подмена обязательного итога: `sorted(checks.values())[0]` вместо `checks[event]` | 1; 62/4 | mobile-pr, event-latest, event-foreign-sha, event-latest-failure | mobile-push (первое имя совпадает с итогом push) |
| M8 min id вместо max | 1; 62/2 | event-latest, event-latest-failure | — |
| M9 цикл полноты удалён целиком | 1; 62/9 | event-no-path, event-no-sha, event-path-nonstring, все 5 event-foreign-*, event-run-null | — |
| M10 отбор без sha (только path) | 1; 62/1 | event-foreign-sha | — |
| M11 любой skipped без доказательства | 1; 62/4 | station-reuse, station-no-proof, station-api-proof, station-matrix | — |
| M12 удалена ветвь `:267–268` «id workflow_run не целое» | 0; 62/0 | — | недостижима после цикла полноты (Р2) |

Все предметные мутации M1–M11 пойманы адресно; M12 подтверждает Р2, а не пробел батареи.

## Паразитная сложность (050) — по артефакту диффа

- Блок 243 resolver (две jq-проверки + строка SCHEMA_LEVELS + юнит merged): (1) И1/И2; (2) состояния нет, отказ явный rc1 с P-именем в stderr; (3) свойство грамматики меняется в одном файле (gate не парсит профиль) — число не выросло; (4) интерфейс `--repo` и env прежние, флагов нет — модуль не мелеет; (5) потребители — profile-* и gate; грамматику дерева не повторяет. ESSENTIAL.
- Шаг 3а gate (вызов resolver): (1) И2; (2) читает прежний binding `HARNESS_PROJECT_LAYER_ROOT`, fallback явен в строке `:215`; (3) 1 файл; (4) интерфейс двери `[корень] [sha]` прежний; (5) gate-profile-*, mobile-*. ESSENTIAL.
- Шаг 3б gate (запрос workflow_runs + python-выбор): (1) И3; (2) состояния нет, вывод две строки явно; (3) 1 файл; (4) аргументы python — sha/ci.workflow/карта; (5) event-*. ESSENTIAL; недостижимые ветви внутри — Р2 (совет).
- Python-вердикт И4/И5 (замена legkij-ветви): (1) И4/И5/И6; (2) нет; (3) 1 файл; (4) аргументы карта/имя; (5) required-*, default-*, station-*. ESSENTIAL — прежняя ветвь заменена, а не продублирована.
- Ключ `ci.requiredChecks` в `harness.project.json`: (1) И5 «карта станции»; (2) данные профиля; (3) 1; (4) —; (5) station-*, 087 Б1. ESSENTIAL.
- `_toy.sh` (`t87_station_profile`, ветвь fake curl по `event=`, `unset HARNESS_PROJECT_LAYER_ROOT`): (1) §Совместимость «станционные входы ЯВНО получают карту… fake API дополняется event/head_sha/path/id и status»; (2) файлы профиля в клоне не отслеживаются git — оракул/хеш не меняются; (3) 1; (4) —; (5) 087 Б1 (`ok=110`). ESSENTIAL.
- `_repo.sh` `status=completed` у ci_green и моки Р1: (1) И4; (2) данные; (3) 3 фикстурных файла одного класса — Р1; (4) —; (5) antiplacebo 8/8, b13 54/0, 098 rc0. ESSENTIAL.
- Семья клеток/стабов 243 (16 новых клеток: 46→62, + 12 стабов: 20→32, одним артефактом): (1) И2/И3 и решение арбитра; (2) scratch вне дерева, явный TMPDIR; (3) CASES+NEGATIVE/REASONS+LINKS одного каталога; (4) интерфейс B прежний; (5) CI-шаг selftest (носитель orchestrator). ESSENTIAL.

## Не проверено

Живой GitHub, его права и реальная частота неполных ответов (вне предмета); CI-шаг/вес `check:ci-required-checks-243-family-selftest` (носитель orchestrator); правила формы `check_ceilings/check_spec_ready/check_provodka/check_precision_gate/check_sdacha --run` на OBJECT мной не запускались (их rc приведены critic на контрактном OBJECT); `parsing_hygiene profile_resolver` и штатные контроли 071 из §Приёмочный критерий «после реализации» мной не прогонялись; внешние профили проектов, которым нужна прежняя политика, не сверялись (вне репозитория). Машинный итог `check_zones.sh` на окне ddccf1280..OBJECT не получен (БЛОК-СРЕДЫ по времени, см. таблицу) — зоны судились вручную по авторам и путям. Живой журнал владельца R-0656/V-0233 и фактические trace авторов не удостоверены.
