accept
OBJECT=49ccdbd96855d861979fdbeb7328bb22d8ba2f7c
СУД: repo=dev-harness; предмет=229; фаза=реализация v3 (носитель с ремонтом остатка Adv229b); роль=reviewer; вызов=4; сессия=Rev229d; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=49ccdbd96855d861979fdbeb7328bb22d8ba2f7c

## Вывод

Блокирующих находок нет: файла `.review/` нет. Production-часть диффа — только `scripts/judges_policy.py`, коммит ccac2722c, автор implementer, в зоне implementer по frozen/contracts/229/3. Контракт, конфиг, роли и замок относительно origin/main не менялись. Шесть дверей SDACHA я прогнал сам в чистом `env -i`. Пять дверей на OBJECT зелёные. Context красный по живому дрейфу, который в том же виде есть на main и не создан этим диффом: см. Н-3. Собственные мутации production краснеют адресные клетки, честный сосед остаётся зелёным. Спецобработки литералов батареи в production нет. Остальные пределы judges.policy не ослаблены, допуск остаётся однократным и адресным.

## Сверка записи и независимости

HANDOFF на `origin/wip/011/s1/orchestrator` по `Rev229d` grep ничего не нашёл (rc 1). По заданию сверку записи и независимости делает оркестратор; это не основание прерывать суд. Модели: я на anthropic/claude-opus-5-5, Adv229c на openai-codex/gpt-6.1-terra.

## Область правки (1)

`git diff origin/main...49ccdbd96 --stat`: 48 файлов, +2620/−356. Состав:
- production: только `scripts/judges_policy.py` (+36/−11), коммит ccac2722c, implementer. Входит в `ЗОНА implementer` frozen/229/3, строка 128.
- `fixtures/workshop_project/judges_policy_229/` — 46 файлов, коммиты 7b31aa609 и 5ffe48bb9, architect. Это `ЗОНА architect`, строка 127.
- `fixtures/workshop_project/zakryt_spawn_235/context.json` — отдельный атомарный коммит 49ccdbd96, architect, предмет 235: регенерация census после frozen/contracts/245/2. Предмет назван в сообщении коммита, в 229 он не вмешивается.
- Слияния f6d2b1075 и b6dbfd14f чистые: `git diff f6d2b1075 ccac2722c` и `git diff b6dbfd14f 5ffe48bb9` пусты, правок внутри merge нет.
- `git diff --quiet origin/main 49ccdbd96 -- contracts/229-g1-g9-judges-policy.md` дал rc 0: контракт не ослаблен. `git diff frozen/contracts/229/3^{commit} 49ccdbd96` по contracts/config/roles/pre_judge пуст. Расхождение по zamok_predmeta.sh пришло из main, а не из диффа OBJECT.

## Сырой вывод (2) — собственный прогон

Среда для всех прогонов: `env -i PATH="$PATH" HOME=<cwd>/tmp/h TMPDIR=<cwd>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Прогоны строго последовательные, соло. W = `bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh`.

| Дверь | Команда | rc | Итог |
|---|---|---:|---|
| Production | `W --repo .` | 0 | `KLETKI 169 KRASNYH 0`, 878 с |
| Model | `W --model` | 0 | `KLETKI 169 KRASNYH 0`, 415 с |
| Stabs | `W --stabs` | 0 | `STABY 62 SVJAZI 84 ZHIVYH 0`, 616 с; все 6 CONTROL grant-interruption `ok` |
| Catalog | `W --catalog` | 0 | `KLETKI 169 STABY 62 SVJAZI 84` |
| Syntax | `W --sintaksis` | 0 | `SINTAKSIS 0` |
| Context | `python3 -B …/context.py` | 1 | `FROZEN 225 BLOBS 224 OVERLAPS 564 MISSING 15`, см. Н-3 |

На `--repo .` клетки grant-git-grafts и grant-git-grafts-env дали `isolated ancestry rc 1; attacked ancestry rc 0; origin/main unchanged`. Дверь в обеих: rc 1, `OBJECT_UZHE_SUZHEN: ARBITRATION_REQUIRED`, `new_rows []`. grant-git-replace, two-lines, crlf-line, duplicate-key и owner-suffix тоже дали rc 1 с `new_rows []`. grant-interruption, environment, stop, second-use, replayed-row и future-refs: `one START; second refused; history unchanged`.

Числа 62/84 я тоже проверил своей мерой: вручную пересчитал строки `STAB <стаб> <клетка> RED` в выводе `--stabs`. Вышло 84 строки и 62 различных имени стаба, в том числе `grafts-env-enabled` с двумя RED (`grant-git-grafts`, `grant-git-grafts-env`, обе `RC 0!=1`, `PUSCHEM`, START) и `CONTROL grafts-env-enabled grant-interruption ok`. Число 169 я проверил своей мерой: вручную пересчитал строки `<клетка> ok` в выводе `--repo .` по группам 10+11+18+8+9+54+11+1+13+3+1+6+4+9+5+2+4. Получилось 169, это совпадает с `KLETKI 169`.

Первый совместный прогон шести дверей (bg_797) оборвался на середине `--stabs` через 2627 с без строки rc. Обрыв дала сама задача-обёртка, а не FAIL: до обрыва все клетки и первые шесть строк STAB были зелёными или ожидаемо RED. Поэтому Stabs я прогнал заново отдельно, в bg_801 после мутаций.

## Подгонка (3) — собственные мутации production

Мутанты собраны через `git archive HEAD` в `tmp/mutA|mutB|mutC` с правкой одной строки `scripts/judges_policy.py` (`tmp/mutate.py`, assert count==1). Дерево копии не тронуто. mutB — моё собственное ослабление: среди стабов батареи его нет.

| Мутант | Клетка | rc | Наблюдение |
|---|---|---:|---|
| mutA: `git_env = dict(os.environ)` (снят GIT_GRAFT_FILE=/dev/null) | grant-git-grafts | 1 | дверь rc 0 `PUSCHEM Extra229`, новый START, `KRASNO RC 0!=1` |
| mutA | grant-git-grafts-env | 1 | дверь rc 0 `PUSCHEM`, START, `KRASNO RC 0!=1` |
| mutA (честный сосед) | grant-interruption | 0 | `one START; second refused; history unchanged` |
| mutB: `{'GIT_GRAFT_FILE': os.devnull, **os.environ}` (окружение перекрывает /dev/null) | grant-git-grafts | 0 | честно зелёна: дефолтный info/grafts отключён |
| mutB | grant-git-grafts-env | 1 | дверь rc 0 `PUSCHEM`, START, `KRASNO RC 0!=1` |
| mutB (честный сосед) | grant-interruption | 0 | ok |
| mutC: `json.loads(line)` без `object_pairs_hook` | grant-duplicate-key | 1 | дверь rc 0 `PUSCHEM`, START, `KRASNO RC 0!=1` |
| mutC (честный сосед) | grant-interruption | 0 | ok |

Вывод по подгонке. Клетки graft различают ровно ту защиту, которую заявляют: default ловит дефолтный файл, env ловит переменную окружения. Ослабление из mutB, которого батарея заранее не знала, поймано env-клеткой. Тесты не подогнаны под код. Production ссылается только на стандартные Git-флаги и `os.devnull`; литералов фикстур (`Extra229`, `attacker.grafts`, `subject=141`) в нём нет, grep по `scripts/judges_policy.py` пуст.

Красное предъявлено. Stab `grafts-env-enabled` — это модель с одной правкой строки 105 (`diff model/scripts/judges_policy.py stabs/grafts-env-enabled/scripts/judges_policy.py`). Модель совпадает с production по логике, отличаются только комментарии и докстринги.

## Регрессия (4)

- ARBITRATION_REQUIRED и исчерпание: клетки `interruption-cap`, `environment-cap`, `own229-retries-*`, `phase-*-{stop,arbiter}-*` (54) зелёные на production. Ветвь accounting до `technical_grant` не изменена: отказ печатается, если допуск не подтверждён.
- Однократность и адресность: зелёные grant-second-use, grant-replayed-row, grant-other-{repo,subject,role,object}, grant-content-limit/repeat. Расход «первым последующим START адреса» в коде не изменился (`if granted and row.get('t') == 'START' …: return False`).
- Независимость и Г-4: `phase-*-other-role|other-object`, `own229-warning-journal` зелёные. Г-4 остаётся предупреждающим.

## Находки (по каждой — класс)

- Н-1 (СОВЕТ, остаток, ловец architect/adversary). `scripts/judges_policy.py:162-168`: `technical_grant` разбирает учёт через `split(b'\n')` со строгим `grant_record` и молча пропускает строку при `ValueError`. `rounds()` (строка 109) разбирает тот же учёт через `splitlines()` и обычный `json.loads`, где повтор ключа сворачивается. Строку START с повтором ключа `rounds()` засчитает как START, а `technical_grant` пропустит, то есть не увидит расход. Достижимость я не наблюдал [INFERENCE]: START пишет только доверенная дверь `zamok_predmeta.sh` через json-сериализацию, а такие строки не дают дублей. Инвариант frozen («расход — первый последующий START адреса») при честном писателе не нарушен. Более простая форма — строгий разбор только для строки-кандидата SANKCIJA, а START учитывать тем же разбором, что в `rounds()`. Это не блок.
- Н-2 (СОВЕТ, остаток, ловец adversary). Средовые подмены графа помимо replace и grafts, например подделка `.git/objects/info/commit-graph` с ложными родителями, батареей не покрыты. Я их не проверял [INFERENCE]. По frozen/229/3 «подмена установки/Git… одним uid» стоит в НЕ ЗАЩИЩАЕТ, ловцы isolated/review. Grafts закрыты отдельным словом R-0833. Это не блок.
- Н-3 (НАБЛЮДЕНИЕ ДРЕЙФА, не FAIL, ловец architect/orchestrator). Живой census `context.py` даёт `MISSING 15`: пересечения с frozen/contracts/246/1 и 248/1, коммит fcd1e192d, опубликован на main 2026-12-10 и не является предком OBJECT. `context.py --contract-ref origin/main` даёт тот же результат на main, rc 1: контракт и context.py на main и на OBJECT байт-идентичны. Дефект создан не этим диффом. CI-шаг `check:judges-policy-229-family-selftest` context.py не исполняет. До land нужна регенерация census 229, тем же порядком, что census 235 после 245/2.
- Н-4 (СОВЕТ, паразитная сложность). `repair_acceptance.py` (+75) нужен как регистратор evidence.txt, но в CI его нет, а последовательность CI-шага он дублирует. Плюс стабы, полноразмерные копии модели, меняются на каждую правку модели: в диффе 36 файлов стабов, 6 новых и 30 изменённых (+23/25 строк в каждом) из-за одной правки production (`git diff --numstat … stabs`). Схема «стаб = полная копия модели» существовала до диффа; дифф её не расширил, а только добавил 6 стабов. Ни для одной находки не названа более простая форма, проходящая те же строки приёмки, поэтому это совет.

ОСТАТОК (контракт 192, строки НЕ ЗАЩИЩАЕТ с ловцом reviewer, frozen/229/3 стр. 118-123):
- ОСТАТОК: «ложное описание судьёй команды среды / ложная декларация честности production» — не укусил. Честность production я проверял сам, своими мутантами, а не по докладам: дифф `scripts/judges_policy.py:122-203`.
- ОСТАТОК: «непослушание LLM норме Г-4…Г-9» — не укусил. Дифф не трогает роли и нормы, прочтение остаётся cognitive-only.
- ОСТАТОК: «подмена установки/Git/PATH одним uid» — не укусил. Grafts и replace закрыты production-кодом (`:188-189`), прочее см. Н-2.
- ОСТАТОК: «компрометация origin/main или его локальной проекции, ложь издателя о слове владельца (первоисточник ownerDecision)» — не укусил. В диффе нет ни живой записи SANKCIJA, ни коммита JUDGES_TECHNICAL_GRANT, сверять по первоисточнику нечего. Перезапись `refs/remotes/origin/main` через update-ref или symlink (SDACHA НЕ ЗАЩИЩАЕТ) не задета: код не читает и не меняет его иначе как через `merge-base --is-ancestor`.
- Cognitive-остаток SDACHA (RELEASE verdikt_zakommiten роли reviewer не блокирует допуск critic): не укусил. Адрес допуска frozen включает `rol`, `rounds()` фильтрует по роли. Это прочтение адресности «на данном OBJECT» для того же адреса.

## Паразитная сложность (контракт 050)

| Артефакт | (1) свойство frozen | (2) состояние | (3) сколько файлов меняется вместе | (4) глубина | (5) потребитель | Класс |
|---|---|---|---|---|---|---|
| `grant_record` (production) | «ровно восемь полей», без дублей | нет, чистая функция | 1 | интерфейс 1 арг. / работа: отказ при дублях | grant-duplicate-key | ESSENTIAL |
| `--no-replace-objects` + `GIT_GRAFT_FILE=/dev/null` | «предок доверенного origin/main; неопубликованный права не даёт» | явное: env подпроцесса | 1 | без нового интерфейса | grant-git-replace, grant-git-grafts* | ESSENTIAL |
| `split(b'\n')` + `grant_lines == [canonical]` | «ровно одна самостоятельная строка, побайтово» | нет | 1 | без нового интерфейса | grant-two-lines, grant-crlf-line | ESSENTIAL |
| ветвь `except ValueError: continue` | дубль ключа — не допуск, прежний отказ | нет | 1 | — | grant-duplicate-key | ESSENTIAL (асимметрия — Н-1) |
| клетки grant-* (7 новых, одна семья) | Г-3 v3 и R-0833 | приватный Git-мир | grant_cells.py, probe.py, source.json | — | `W --repo .` в CI | ESSENTIAL |
| стабы (6 новых, одна семья) | красное на каждую защиту | нет | модель (2 файла) + 36 файлов стабов в диффе (схема прежняя) | — | `W --stabs` в CI | ESSENTIAL (совет Н-4) |
| `repair_acceptance.py` | — (свидетельство сдачи) | пишет evidence.txt (явно) | 1 | без флагов | SDACHA, не CI | ACCIDENTAL-совет (Н-4) |

СВЕРКА-СТАНДАРТОВ: н/п. `AGENTS.md` dev-harness не объявляет `docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md`: grep пуст, файлов в `docs/` нет.
СВЕРКА-АРХИТЕКТУРЫ: размещение прежнее, тот же модуль `scripts/judges_policy.py`. Новых зависимостей нет, только stdlib os/json/subprocess/re. Новых писателей нет: `technical_grant` только читает, запись JUDGES_POLICY_WARNING не изменена. Новых операций нет. В dev-harness нет `bindings.json` и модели архитектуры (`tooling/checks` отсутствует), diff модели — уровень н/п. Долг не расширен. Решения L2/L3 не требуются.

## Проверенное (команда — rc)

- `git fetch origin main wip/229/reviewer wip/229/adversary wip/int-229/e/orchestrator wip/011/s1/orchestrator` — 0. `git switch -C wip/229/reviewer 49ccdbd96…` — 0. HEAD = origin/wip/int-229/e/orchestrator = origin/wip/229/reviewer = OBJECT.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object OBJECT --subject 229 --role reviewer` — 0, `JUDGE_SCRATCH=<cwd>/tmp/j`.
- `git diff origin/main...49ccdbd96 --stat`, `git show --stat` по каждому коммиту, проверка чистоты слияний — см. §1.
- Шесть дверей и восемь мутационных прогонов — таблицы выше.
- `python3 -B context.py --contract-ref origin/main` — 1, тот же MISSING 15 (Н-3).
- `bash scripts/models_actual.sh --tsv --bind --session Rev229d` — 0, см. модельный след.

## Непроверенное

- commit-graph и прочие средовые подмены графа (Н-2) не исполнялись.
- Достижимость START с дублем ключа (Н-1) не исполнялась.
- Rollout v3 (три настоящих суда одноразового проекта) — это обязанность оркестратора до done, не эта сессия.
- Подлинность ownerDecision живой записи не проверялась: живой записи нет.
- Запись HANDOFF и независимость сверяет оркестратор.

## Модельный след

```
$ bash scripts/models_actual.sh --tsv --bind --session Rev229d
reviewer	anthropic/claude-opus-5-5	allowed	Rev229d	49ccdbd96855d861979fdbeb7328bb22d8ba2f7c
reviewer	anthropic/claude-opus-5-5	allowed	Rev229d	49ccdbd96855d861979fdbeb7328bb22d8ba2f7c
RC=0
```
План по `config/agent_models.json`: reviewer → tier audit → `@opus` = anthropic/claude-opus-5-5. Факт совпадает с планом.

## Чего недостаёт до done

1. Регенерация census 229 под frozen/contracts/246/1 и 248/1 (Н-3, зона architect) на носителе, сведённом с актуальным main; затем `context.py` должен дать rc 0 на HEAD land.
2. Зелёный CI-шаг `check:judges-policy-229-family-selftest` на итоговом SHA land.
3. Rollout v3 по контракту, строка 103 — за оркестратором.
4. Советы Н-1, Н-2, Н-4 — в очередь architect/adversary по триажу. Слияние они не блокируют.
