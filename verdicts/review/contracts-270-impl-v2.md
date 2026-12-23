accept
OBJECT=5e39406d8efa2ec2da55ced7a8861e9d4ed32327
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=270; фаза=реализация (замороженный 270/1); роль=reviewer; вызов=2; сессия=Rev270b; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=5e39406d8efa2ec2da55ced7a8861e9d4ed32327; предыдущий=Rev270a FAIL Б-1; исключение=246
НАХОДКИ: `.review/2026-12-23-270.md` (status: done). Блоков 0. Закрыты Б-1, Р-1 и Р-2 вызова 1. С-1..С-3 — остатки, принятые триажем, не пересуждались.
КЛАСС РИСКА: рисковый (безопасность двери публикации frozen-тегов), FAST-TRACK не применяется.

Итог. Это повтор исправления доказанного дефекта по §246: scoped, вне счёта кругов, новый полный
поиск не открывал. База суда — блок Б-1 из `verdicts/review/contracts-270-impl-v1.md` (Rev270a,
OBJECT1 `b686c783c`), его воспроизведение и адресная дельта orchestrator.

- Б-1 закрыт. В CI-шаге `check:gitw-teg-sibling-dir-270-family-selftest` нога 270 `check_context.sh`
  стоит на месте чужого `fast_sudja_slitaya_268/context.py`. Против испорченного снимка 270 эта нога краснеет.
- Р-1 закрыт. Полный `check_provodka` даёт rc 0; на main — rc 1.
- Р-2 закрыт. Шаг исполнен и зелёный в CI на точном HEAD.
- Production `scripts/gitw_teg_130.sh` побайтно равен OBJECT1. Приёмка 270 и семья 130 зелёные.

СВЕРКА-СТАНДАРТОВ: н/п. `AGENTS.md` не объявляет документов архитектуры и стандарта кода:
`grep -c 'ARCHITECTURE.md\|CODING-STANDARDS' AGENTS.md` → `0`, файлов `docs/ARCHITECTURE.md` и
`docs/CODING-STANDARDS.md` нет. Дельта вызова 2 — строка реестра CI и генерат. Форма ноги
`bash -n scripts/<guard>.sh` в дереве уже есть: шаги 166, 167, 182, 190.
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт: `АРХИТЕКТУРА: н/п — существующий станционный Git-гард`.
- Размещение не изменилось: гард по-прежнему вызывается из `scripts/gitw`.
- Новых зависимостей, писателей и операций нет: дельта — только реестр CI.
- `bindings.json` в дереве нет. Долг не расширен, diff модели нет, L2/L3 не возникают.
РЕЖИМ ПРОЕКТА (996): sourceCanon не объявлен, н/п. Мобильного экрана нет, н/п.

## Остаток контракта (192): проверен первым, по дельте

- ОСТАТОК: НЗ-1 (подмена Git/PATH тем же uid) — не укусил.
  Дельта `c5372a272..OBJECT` вне гарда — только `registry/ci-steps.tsv:388`, `registry/ci-zamery.tsv`
  и генерат `ci.yml`. Разрешение `REALGIT`/PATH она не трогает.
- ОСТАТОК: НЗ-2 (сырой push мимо gitw, новая грамматика) — не укусил.
  `scripts/gitw` в дельте нет. `git diff b686c783c OBJECT -- scripts/gitw_teg_130.sh` пуст (0 строк).
- ОСТАТОК: НЗ-3 (расширение смысла 130 без полномочия) — не укусил.
  Гард равен OBJECT1, а его Rev270a принял по маршруту `intersections.txt:5`. Семья 130 `--seed 7`
  даёт 83/83.

## К-01 — область правки, атомарность, норма

- `git diff --name-only c5372a272 OBJECT` → 4 файла: `.github/workflows/ci.yml`, `registry/ci-steps.tsv`,
  `registry/ci-zamery.tsv`, `scripts/gitw_teg_130.sh`. Все в разрешённом множестве.
- Коммиты `c5372a272..OBJECT`:
  - `2bd860da4`: `implementer <implementer@dev-harness.local>`, автор равен коммитеру, только гард.
  - `5e39406d8`: `orchestrator <orchestrator@dev-harness.local>`, автор равен коммитеру, реестры и генерат.
- Поэлементно, своим скриптом `tmp/cidiff.py` (Counter строк, множества ключей):
  - `ci-steps.tsv`: добавлена одна строка `step check:gitw-teg-sibling-dir-270-family-selftest`, удалено 0.
  - `ci-zamery.tsv`: добавлена одна строка `check:gitw-teg-sibling-dir-270-family-selftest 150 150 0`, удалено 0.
  - `ci.yml`: множество `keys:` выросло с 223 до 224 ключей, добавлен ровно ключ 270, удалённых нет,
    дублей 0. Все строки кроме `keys:` идентичны (`True`), то есть изменилась только перераскладка шардов генератором.
- `git diff b686c783c OBJECT -- scripts/gitw_teg_130.sh` → 0 строк: production равен OBJECT1.
- Норма не тронута. `git diff --name-only c5372a272 OBJECT -- contracts fixtures roles AGENTS.md` → 0 файлов.

## К-02 — сырой вывод (чистый клон `tmp/clean` = OBJECT, последовательно, `nice -n 10`)

Окружение: `TMPDIR=<копия>/tmp/tmpdir`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`.
Оболочка — `tmp/run270.sh`. `B` = `fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh`,
`C` = `contracts/270-gitw-teg-130-sibling-dir.md`.

| команда | дерево | rc | итог |
|---|---|---|---|
| `gen_ci_steps.sh --check` | OBJECT | 0 | без вывода |
| `verify_ci_parity.sh` | OBJECT | 0 | `… matrix-ключей: 47 · анти-плацебо-запусков: 2 · расхождений: 0` |
| `check_ci_weights.sh` | OBJECT | 0 | `ok: веса по замеру: 183 ключей` |
| `check_provodka.sh --grammar . C` | OBJECT | 0 | без вывода |
| `check_provodka.sh . C` (полный) | OBJECT | 0 | без вывода |
| `check_provodka.sh . C` (полный) | main `c5372a272` (`tmp/base`) | 1 | `проводка: guard не подключён: scripts/gitw_teg_130.sh не вызывается в .githooks/ или .github/workflows/` |
| `gitw_teg_sibling_dir_270/check_context.sh` | OBJECT | 0 | `FROZEN_SOURCES 158 INTERSECTIONS 378 PINNED_TAGS 463`, `ЗОНА implementer: scripts/gitw_teg_130.sh scripts/gitw` |
| `bash -n scripts/gitw_teg_130.sh` | OBJECT | 0 | без вывода |
| `B --repo .` | OBJECT | 0 | `CELLS 52 FAILURES 0` |
| `B --catalog` | OBJECT | 0 | 10 строк `LINK`, последние `swallow-second-read …`, `hotfix-selector-only …` |
| `B --sintaksis` | OBJECT | 0 | `SYNTAX_VALIDATED` |
| `B --stabs` (один раз) | OBJECT | 0 | `ZHIVYH 0 LIVE []` |
| `B --model` (один раз) | OBJECT | 0 | `CELLS 52 FAILURES 0` |
| `red_teg_posle_teksta_130.sh --repo . --seed 7` | OBJECT | 0 | `ИТОГ 130 (продукт): клеток 83, сошлось 83, расхождений 0 (seed 7, NNN 244, v 1)` |

## К-03 — Б-1: ноги шага и красное

- `grep -c 'gitw_teg_sibling_dir_270/check_context.sh' registry/ci-steps.tsv` → `1`.
- `grep -n 'gitw-teg-sibling-dir-270' registry/ci-steps.tsv | grep -c fast_sudja_slitaya_268` → `0`.
- Ноги строки 388 (`cut -f4 | sed 's/ && /\n&& /g'`), по порядку:
  - `bash scripts/gen_ci_steps.sh --check`
  - загрузка shellcheck 0.11.0
  - `… red_gitw_teg_sibling_dir_270.sh --repo .`
  - `… --model`
  - `… --stabs`
  - `… --catalog`
  - `… --sintaksis`
  - `bash fixtures/workshop_project/gitw_teg_sibling_dir_270/check_context.sh`
  - `bash -n scripts/gitw_teg_130.sh`

  Все шесть ног «Правила CI» есть, и каждая вызывает раннер предмета 270.
- Мутации снимка в одноразовом клоне `tmp/mut` (= OBJECT). Ногу выписал из строки шага и запускал через `bash -c "$LEG"`:
  - `records[0].sha256` `abcb1d74…` → `bbcb1d74…`: rc 2, `NOT_IMPLEMENTED: FROZEN_CONTEXT_DRIFT`. Это тот же hex,
    что у Rev270a (`FLIPPED abcb1d74f037`), но теперь краснеет нога самого CI-шага.
  - `base` `b52e7cb4…` → `c52e7cb4…`: rc 2, `NOT_IMPLEMENTED: NOT_IMPLEMENTED: CENSUS_BASE_DRIFT`.
  - `records[0].commit` → несуществующий SHA: rc 2, `NOT_IMPLEMENTED: Command '[… rev-parse …^{commit}]' returned non-zero exit status 128`.
  - После `git checkout -- .` нога → rc 0.

## К-04 — Р-1: проводка подключена честно (норма 038)

- `guard_is_wired` (`scripts/check_provodka.sh:396-`) теперь находит слово `gitw_teg_130` в строке
  шага: оно есть в ноге `bash -n scripts/gitw_teg_130.sh`. Полный `check_provodka` → rc 0, на main → rc 1 (К-02).
- Шаг — барьер именно этого гарда, а не любого скрипта дерева. В `tmp/mut` вернул гард к версии main
  (`git checkout c5372a272 -- scripts/gitw_teg_130.sh`) и запустил `B --repo . --case sibling-product-dir`:
  rc 1, `CELLS 2 FAILURES 2`. Строки RED `sibling-product-dir/{contracts,plans}` с
  `gitw ТЕГ-ОТКАЗ … текст не в main цели …`. После отката `git status --short` пуст.
  Нога `B --repo .` того же шага исполняет гард OBJECT, `bash -n` лишь именует его для барьера проводки.
- `ПРОВОДКА-ЭНФОРСМЕНТ` контракта (поправка существующего гарда, CI-шаг до done) обоснован честно:
  поведенческой нормы нет, role-канал не требуется.

## К-05 — Р-2: CI на точном HEAD

Источник — `gh`, только чтение.
- `gh pr view 1869 --json headRefOid` → `5e39406d8efa2ec2da55ced7a8861e9d4ed32327`. Lanes l1–l7 →
  `COMPLETED SUCCESS`.
- Ключ 270 стоит в `keys:` шарда l7 (`.github/workflows/ci.yml:282`).
- Run `51428977205`: `headSha 5e39406d8efa…`, `event pull_request`, `conclusion success`. Job
  `158916793918` (l7) → success, шаг `Lane l7` success, завершён `2026-12-23T20:59:11Z`.
- Лог job (`gh api …/actions/jobs/158916793918/logs`, grep):
  - `20:19:07 HEAD is now at 5e39406d8 270: CI-шаг …`
  - `20:33:42 + bash scripts/gen_ci_steps.sh --check && … shellcheck …`
  - `20:33:47 CELLS 52 FAILURES 0`
  - `20:33:52 CELLS 52 FAILURES 0`
  - `20:34:00 ZHIVYH 0 LIVE []`
  - `20:34:00 SYNTAX_VALIDATED`
  - `20:34:02 ЗОНА implementer: scripts/gitw_teg_130.sh scripts/gitw` — это вывод `check_context.sh` 270
  - `20:34:02 замер: check:gitw-teg-sibling-dir-270-family-selftest 20`

## К-06 — паразитная сложность (норма 050), по артефактам дельты

На каждый артефакт пять ответов: (1) свойство, (2) состояние, (3) сколько мест меняется вместе, (4) глубина, (5) потребитель.
- Нога `bash fixtures/workshop_project/gitw_teg_sibling_dir_270/check_context.sh`: ESSENTIAL.
  (1) «Правило CI», обязательная нога. (2) Состояния нет, rc явный. (3) Одна строка реестра
  и генерат. (4) Без аргументов. (5) Строка приёмки «Правило формы: … check_context.sh → rc0».
- Нога `bash -n scripts/gitw_teg_130.sh`: ESSENTIAL.
  (1) «полный check_provodka до done → rc0». (2) Состояния нет. (3) Одна строка.
  (4) Без аргументов. (5) Барьер `guard_is_wired`; форма уже есть в 4 шагах дерева.
  Более простой формы, которую видит `guard_is_wired` без правки нормы или барьера, нет.
- Строка замера `150 150 0` и генерат `ci.yml`: ESSENTIAL — вес шага, генерат реестра.

## Карта классов

- Б-1 — закрыт. Класс «нарушение критерия контракта (Правило CI)», зона orchestrator, ловец reviewer.
- Р-1 — закрыт. Done-предусловие `check_provodka` rc 0, orchestrator.
- Р-2 — закрыт. CI-свидетельство на точном HEAD, orchestrator.
- С-1 — ОСТАТОК по триажу, implementer: устаревшая шапка «ровно семь».
- С-2 — ОСТАТОК по триажу, architect: клетка пустой основы и стаб `selector-dotstar`.
- С-3 — ОСТАТОК по триажу, architect: подкаталог точной формы как кандидат (fail-closed).

## NOT_RUN

- Полный `RED_113_FULL=1` — запрещён заданием.
- Живой GitHub merge — не выполнял, сливает только land_agent. CI-прогон на точном HEAD прочитан через `gh`, см. К-05.
- `check_sdacha.sh . C --run` — не запускал, это нога orchestrator (pre_critic).
- `zamok_predmeta.sh --sudit` — запрещён заданием.
- Полный повтор мутаций production M1–M4, живая дверь, `--before-implementation` — вне scoped-повтора
  §246. Production равен OBJECT1, его суд — К-03..К-05 вердикта v1.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev270b` → rc 0, полный вывод:

```
reviewer	anthropic/claude-opus-5-5	allowed	Rev270b	5e39406d8efa2ec2da55ced7a8861e9d4ed32327
reviewer	anthropic/claude-opus-5-5	allowed	Rev270b	5e39406d8efa2ec2da55ced7a8861e9d4ed32327
```

## Предел результата

- Скрипты лежат в `tmp/` этой копии (gitignored): `run270.sh`, `ctxmut.py`, `cidiff.py`. Клоны там же: `clean`, `base`, `mut`.
- Срок CI-прогона в задании назван как 21:50Z. Наблюдаемые времена: run создан `20:18:28Z`, l7 завершён `20:59:11Z`.
  На SHA расхождение не влияет: `headSha` совпадает с OBJECT.
