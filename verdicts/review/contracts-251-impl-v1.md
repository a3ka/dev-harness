accept
OBJECT=7d9bcce8fe22443e466bfe503e88c0ee1708b5bb
СУД: repo=dev-harness; предмет=251; фаза=реализация; роль=reviewer; вызов=1; модель-план=audit → @opus (anthropic/claude-opus-5-5); сессия=Reviewer251a; SHA=7d9bcce8fe22443e466bfe503e88c0ee1708b5bb; предыдущий=нет
Класс риска обычный, adversary не требуется. Блокирующих находок нет, файла `.review/` не завожу. Совет С-1 и остаток Р-1 — ниже.

# 251 — проброс предупреждений карты потребителем ODIN-КЛАСС: суд реализации, reviewer, вызов 1

## Итог

`scripts/lib_klass_nahodki.py` на OBJECT реализует И1–И4 frozen/contracts/251/1 (`55239cea8`, предок main `ea1d6ecd8`). Это дельта на текущий main, файл не заменён старой версией stable/23. Hunk `check()` из `canonical.diff` перенесён построчно. Отличие одно: префикс вынесен в модульную константу `SKIP_PREFIX`.

Сверх канона добавлено сохранение warning-канала в том же кеше 239/245:
- rc0 с непустым stderr — под пространством `tool-warnings251:` над прежним ключом;
- negative 245 теперь хранит stderr, состоящий только из warning.

Ключ, `CACHE_SOSTAV`, `KARTA_TIMEOUT = 1500`, `NEGATIVE_PREFIKS` и целостность не тронуты. Этих строк нет среди `+`/`-` диффа.

Своей мерой сверил production с честной моделью: `build.model(BASE)` против OBJECT, AST-сравнение функций и присваиваний без docstring. Вышло 25/25 элементов. Расходятся `karta_cached` и `warning_record`, но только формой:
- production не читает rc1 из warning-пространства;
- production требует непустой stderr у rc0-записи;
- production пишет `ensure_ascii=False`.

На записях, которые пишет сам код, это эквивалентно. Батарея на OBJECT зелёная.

## Среда

- Копия (pwd): `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/ta0e7ed5c3/m`.
- `git switch -C wip/251/reviewer 7d9bcce8f…` → rc 0. `git rev-parse HEAD` = `7d9bcce8fe22443e466bfe503e88c0ee1708b5bb` = OBJECT.
- Каждый прогон шёл соло и последовательно. Окружение: `env -i PATH HOME=<pwd>/tmp/h TMPDIR=<pwd>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700`.
- Сырые логи лежат в `<pwd>/.git/scratch-rev251/*.log`. В каждом логе есть строка `RC=` и время.

## Таблица проверок 1–6

| № | Проверка | Команда / мера | rc | Сырой вывод (ключевая строка) |
|---|---|---|---:|---|
| 1 | Область | `git diff --name-only ea1d6ecd8 7d9bcce8f` | 0 | 5 файлов: `scripts/lib_klass_nahodki.py`, `fixtures/…/karta_preduprezhdenija_251/SDACHA.md`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`, `.github/workflows/ci.yml` — все ⊆ ЗОН 251 |
| 1 | Автор ↔ зона | `git diff-tree` по каждому из 3 коммитов | 0 | `3f8f7c27d implementer` → только lib_klass_nahodki.py; `63920dc62 architect` → только SDACHA.md; `7d9bcce8f orchestrator` → только ci.yml/ci-steps.tsv/ci-zamery.tsv. Каждый коммит — одна роль; frozen-тексты (`contracts/`, `verdicts/`, `roles/`, AGENTS.md) не тронуты |
| 2 | Дельта на main, не stable/23 | `git diff --stat 1304c788 ea1d6ecd8 -- scripts/lib_klass_nahodki.py` (пусто: BASE батареи = main) + сверка hunk check() с canonical.diff + AST-сверка с `build.model(BASE)` | 0 | check() побайтно равен канону, кроме константы; 25/25 элементов; 2 функции расходятся формой (выше) |
| 2 | 171/245/239 не сломаны | `KARTA_TIMEOUT = 1500` (стр. 112), `CACHE_SOSTAV` (стр. 117), запись в кеш только в 3 ветвях (стр. 398/401/403): rc0+stdout+stderr, rc0+stdout, rc1+stdout+warning_only; timeout — `raise` в `karta()` (стр. 241) | — | нет новых ролей/таймаутов/retry/телеметрии/реестра/парсера; новые артефакты — см. §050 |
| 3 | Подгонка | 8 мутаций production в копии (ast.parse+compile до исполнения), каждая → `B --repo .`, откат `git checkout --` | см. §Мутации | 6 мутаций красят; 2 (rc2/rc≥2) — остаток Р-1 |
| 4 | `B --repo .` | 01-repo.log | 0 | `CELLS 17 FAILURES 0` |
| 4 | `B --repo . --case warning-invalid` | 02-case.log | 0 | `CELLS 1 FAILURES 0` |
| 4 | `B --model` | 03-model.log | 0 | `CELLS 17 FAILURES 0` |
| 4 | `B --stabs` | 04-stabs.log | 0 | `STABS 8 ЖИВЫХ 0`; 8× `NAMED_RED True HONEST_NEIGHBOR True` |
| 4 | `B --catalog` | 05-catalog.log | 0 | `CELLS 17 STABS 8` + 8 `STAB_BIND` |
| 4 | `B --sintaksis` | 06-sintaksis.log | 0 | `SYNTAX 0` |
| 4 | `context.py` | 07-context.log | 0 | `FROZEN 227 SOURCES 138 INTERSECTIONS 326 MISSING 0 EXTRA 0` |
| 4 | регресс 171 | 08-r171.log | 0 | `KLETKI=71 ZELENYE=71 KRASNYE=0` |
| 4 | регресс 245 | 09-r245.log | 0 | `CELLS 37 FAILURES 0` |
| 4 | `check_spec_ready.sh . contracts/251-…` | 10-spec.log | 0 | `OK` |
| 4 | `check_provodka.sh --grammar . contracts/251-…` | 11-provgr.log | 0 | пустые каналы |
| 4 | `check_provodka.sh . contracts/251-…` (полный) | 12-prov.log | 0 | пустые каналы (guard подключён шагом CI) |
| 4 | `check_threat_model.sh . contracts/251-…` | 13-threat.log | 0 | `модель угроз: секция валидна (ЗАЩИЩАЕТ 1 буллет(ов), НЕ ЗАЩИЩАЕТ 1 буллет(ов))` |
| 4 | `check_sdacha.sh . contracts/251-… --run` | 14-sdacha.log | 0 | `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=2)` (510 с) |
| 4 | `gen_ci_steps.sh --check` | 15-gencheck.log | 0 | пусто |
| 4 | `check_ci_weights.sh` | 16-weights.log | 0 | `ok: веса по замеру: 166 ключей` |
| 5 | CI-шаг | `registry/ci-steps.tsv:369` | — | `check:karta-preduprezhdenija-251-family-selftest 300`: `B --repo .`, `--model`, `--stabs`, `--catalog`, `--sintaksis`, `context.py` через `&&` с pinned shellcheck v0.11.0 и TMPDIR — шесть ног «Правила CI после реализации». Префикс `gen_ci_steps.sh --check` — прежний образец шагов 248–250. Замер: `ci-zamery.tsv` `300 209 0`; мой суммарный прогон шести ног — 135 с ≤ 209 ≤ 300. Дифф ci.yml — только внутри `# BEGIN/END GENERATED CI JOBS (083)` (перебалансировка lane), `--check` rc 0 — ручных правок нет |
| 6 | Окружение | — | — | не блок: cherry-pick на свежий main перед лендом; шаг 235 красный до 247/254 — вне предмета |

## Мутации production (пункт 3) — каждая отдельно, откат после каждой

| Мутация | Правка | `B --repo .` rc | Красные клетки (сырой RED) |
|---|---|---:|---|
| any-warning | `SKIP_PREFIX = 'ПРЕДУПРЕЖДЕНИЕ:'` (любое «ПРЕДУПРЕЖДЕНИЕ:») | 1 | `near-prefix RESULT_RC,TOOL_REFUSAL,FALSE_WARNING` |
| print-twice | второй `print(err_line, file=sys.stderr)` | 1 | 12 клеток: warning-valid/invalid, blank-lines, other-blob-blocks, cache-valid/mixed-rc0/invalid, future-tags `CHANNEL_BYTES`; mixed-invalid, warning-rc2-empty/stdout `WARNING_FORWARD`; real-reference `REAL_REFERENCE` |
| cache-drop-rc0 | rc0+stderr пишется прежней записью stdout без stderr | 1 | `cache-valid`, `cache-mixed-rc0`, `future-tags` — `CHANNEL_BYTES` |
| cache-drop-rc1 | negative пишет `'stderr': ''` | 1 | `cache-invalid CHANNEL_BYTES` |
| amnesty-rc1 | флаг amnesty при historical-skip; `if blocked and not amnesty` | 1 | `other-blob-blocks RESULT_RC,CHANNEL_BYTES` |
| cache-tool-error | negative принимает rc1+любой stderr (запись и чтение) | 1 | `cache-error ERROR_CACHED` |
| cache-rc2 | `elif result.returncode == 2:` запись в `tool-warnings251:`, чтение rc∈{0,2} | **0** | нет; повтор на 245 `--repo .` — rc 0, `CELLS 37 FAILURES 0` |
| cache-nonzero | то же для rc∉{0,1} | **0** на 251 | 251 — нет; 245 `--repo .` → rc 1 `RED cache-error TOOL_FAILURE_CACHED` |

После каждой мутации `git status --short` пуст. Скрипт мутаций — `<pwd>/.git/scratch-rev251/mutate.py`.

Вывод по подгонке. Барьеры 251 красят все мутации предмета 251: точный префикс, однократность, warning в обоих кешах, амнистия, кеш настоящего отказа rc1. Клетки не подогнаны под код. Кеш отказа rc≥2 ловит соседняя семья 245 (`cache-error`). Буквальный rc==2 не ловит ни одна батарея — это Р-1.

## Находки

БЛОК — нет. Выхода за зону нет, И1–И4 не нарушены, регресс 171/245 зелёный, проводка CI верна.

С-1 (СОВЕТ; ловец — implementer при следующей правке файла). В модульном docstring `scripts/lib_klass_nahodki.py:63-65` осталось «Кешируются ровно два вида … historical-invalid (rc 1, непустой stdout, пустой stderr …)». Ниже, в новом абзаце 66–71, и в docstring `karta_cached` (стр. 364–375) после 251 сказано «три вида» и «без настоящих ошибок». Текст противоречит сам себе. На поведение это не влияет.

Р-1 (ОСТАТОК; правило judges.policy.testFinding=residual, Г-5; очередь architect, ловец reviewer). Буквальный rc 2 отказа инструмента не охвачен клетками.
- Обязательство: И3 «Настоящий отказ/timeout не кешируется» и 245 И5.
- Охват клеток: тёплый путь отказа есть только в двух клетках — 251 `cache-error` (rc1 + настоящий stderr) и 245 `cache-error` (rc≠2). Мутация cache-rc2 зелёная на обеих батареях.
- Production честен по чтению кода: на OBJECT `karta_cached` пишет только в ветвях `returncode == 0` и `returncode == 1 and … warning_only` (стр. 397–406). rc 2 до записи не доходит.
- Недостающая клетка: OBJECT-кеш, процесс карты rc 2 со stdout, два запуска, ожидание parser_exec≥1 на втором.

## ОСТАТОК контракта (192)

- ОСТАТОК: К-16 — не укусил. Подделка доверенным инструментом строки с разрешённым префиксом. Потребитель проверяет только `startswith(SKIP_PREFIX)` (стр. 538–540) и содержимое не валидирует, как в каноне stable/23. Сам 251 строк с этим префиксом не порождает, кроме прежних адресных warning `check()`.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ «потерянные исторические классы» — не укусил. Пропуск целиком сохранён: `continue # historical-skip-whole`, клетка other-blob-blocks зелёная.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ «авария ядра/подмена установки» — не укусил. Дифф не трогает установку и ядро.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ «глобальная полнота при смене refs» — не укусил. Ключ и выборка 245 не тронуты.
- Записи без warning, сделанные кешем до 251, не потеряют warning на тёплом пути после ленда 249. Причина: 249 меняет `scripts/karta_registry.py` и `scripts/lib_karta_sdachi.sh` (`fixtures/…/karta_utf8_249/build.py:37,57`), оба входят в `CACHE_SOSTAV`, значит ключ будет новым и пройдёт холодный расчёт.

## ПРОВОДКА (038)

`guard=fixtures/workshop_project/karta_preduprezhdenija_251/red_karta_preduprezhdenija_251.sh` существует (`exec python3 -B probe.py`). Он подключён шагом `check:karta-preduprezhdenija-251-family-selftest`; полный `check_provodka.sh` rc 0. Это барьер именно предмета 251: probe.py исполняет настоящий CLI `lib_klass_nahodki.py`. Обоснование ПРОВОДКА-ЭНФОРСМЕНТ честное: меняется обработка канала существующим consumer, поведенческой нормы роли нет.

## Паразитная сложность (050)

- `SKIP_PREFIX` (константа). (1) И1 — точный префикс. (2) Состояния нет. (3) Меняется 1 файл; до диффа префикс был только литералом в двух print. (4) Глубина: одно значение на всех потребителей. (5) Потребитель — клетки substring/near/embedded-prefix; грамматику не повторяет: канон тот же литерал. ESSENTIAL.
- `WARNING_PREFIKS = 'tool-warnings251:'` (пространство ключей). (1) И3 — rc0 с warning восстанавливается с полным stderr. (2) Состояние — новые записи в той же таблице внешнего S. Оно явное: префикс ключа, как у `NEGATIVE_PREFIKS`. (3) Меняется 1 файл. (4) Интерфейс не вырос: CLI, флаги и env не изменились. (5) Потребитель — клетки cache-valid/cache-mixed-rc0/future-tags. Это повтор образца 245, а не второй сервис. Более простая форма — хранить JSON под прежним ключом — сломала бы чтение старых положительных записей (И3). ESSENTIAL.
- `warning_only()`. (1) И2/И3 — «без настоящих ошибок». (2) Состояния нет. (3) 1 файл. (4) Одна функция, 2 вызова. (5) Потребитель — cache-invalid/mixed-invalid. Классификация повторяет цикл `tool_err` в `check()` — это две реализации одного предиката. Объединение не обязательно: канон оставил цикл в check(). Совет не выношу, он ниже порога. ESSENTIAL.
- `warning_record()`. (1) И3 — проверка целостности записи. (2) Состояния нет. (3) 1 файл. (4) Форма как у `negative_razbor`. (5) Потребитель — cache-mixed-rc0. ESSENTIAL.
- Строка CI `check:karta-preduprezhdenija-251-family-selftest`. (1) «Правило CI после реализации». (2) Состояния нет. (3) 3 файла orchestrator (steps, zamery, сгенерированный ci.yml), как у всех шагов. (4) — (5) Потребитель — required CI. ESSENTIAL.

Находок ACCIDENTAL нет.

## Сверки

СВЕРКА-СТАНДАРТОВ: н/п — AGENTS.md dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (grep пуст). Стиль файла сохранён: транслит-идентификаторы, docstring-контракты, комментарии-якоря `# tool-skip-warning`.
СВЕРКА-АРХИТЕКТУРЫ: н/п — в контракте «АРХИТЕКТУРА: н/п», продуктовая операция 188 и sourceCanon не объявлены. Размещение в единственном файле зоны implementer; новых зависимостей, писателей и операций нет; `bindings.json` не тронут; долг не расширен; diff модели — нет.
Режим проекта (996): sourceCanon не объявлен — н/п.

## Не проверено

- Сквозной путь с production 249: его нет в main, клетка real-reference использует frozen-модель 249. Это предусмотрено контрактом, ленд 249 — зависимость.
- Прогон шага на GitHub CI (curl shellcheck, lane l4): исполнял ноги локально с pinned shellcheck установки.
- `pre_critic` и `pre_judge.sh setup` не запускал. Перед коммитом вызван `pre_judge.sh verdict`.
- Батарея 239 отдельно не прогонялась. Её свойства — ключ, состав и целостность — проверены по диффу (строк нет) и через 245 `cache-*` (37/37).
