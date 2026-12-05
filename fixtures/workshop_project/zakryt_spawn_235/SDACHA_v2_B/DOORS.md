# Четыре двери перед critic — 235/v2 (Б)

pwd: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t0b50e19cf/m`

Контракт: 925fcd1d3; лист: соседний `../SDACHA.md`. Двери запускались по одной, отдельными вызовами, после завершения предыдущей. Между вызовами нет параллельной проверки.

Каждая команда имела одинаковый env-префикс:

```text
env TMPDIR=/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t0b50e19cf/m/.n235-scratch/tmp VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck VALIDATE_STD_PYTHON=/usr/bin/python3 SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=3600
```

## 1. pre_critic

`bash scripts/pre_critic.sh --repo . contracts/235-zakryt-spawn.md` → rc 0; 2159.76 с. Полный сырой вывод:

```text
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=4
  ok   гейт трека: 
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
  ok   сдаточный лист красен
КРИТИК: дверь зелёная
```

## 2. precision

`bash scripts/check_precision_gate.sh . contracts/235-zakryt-spawn.md` → rc 0; 16.26 с. Полный сырой вывод:

```text
OK
```

## 3. provodka grammar

`bash scripts/check_provodka.sh --grammar . contracts/235-zakryt-spawn.md` → rc 0. stdout/stderr пусты.

## 4. sdacha

`bash scripts/check_sdacha.sh . contracts/235-zakryt-spawn.md --run` → rc 0; 2102.15 с. Полный сырой вывод:

```text
СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=2)
```

## Граница результата

Это двери текста/листа с текущими красными ожиданиями ДО production (Б), не приёмка реализации. Собственный последовательный замер ДО/ПОСЛЕ готового прототипа хранится в `logs/results.json` и полных stdout/stderr. Production, клетки, registry, CI, frozen и общий журнал не изменялись. Push, установка и live-сессии не выполнялись. Блокеров нет.

## Исправление Crit235f К-01 — 2026-12-02

Эта запись дополняет, а не заменяет исторический замер выше. Собственная копия:
`/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tafbeea9b6/m`.
База: `d1a86a5c12b8fcbeeedc22542b72e580ee63ae0a`, ветка `wip/235/n12/architect`.

Первый fetch через scripts/gitw в собственной копии дал rc 128:

```text
fatal: 'origin' does not appear to be a git repository
fatal: Could not read from remote repository.

Please make sure you have the correct access rights
and the repository exists.
```

По разрешённому fallback создан SSH-клон в `.a235o-scratch/clone` через `git clone --reference <своя-копия> ssh://git@github.com/a3ka/dev-harness.git <своя-копия>/.a235o-scratch/clone`, переключён detached на базу. Все дальнейшие fetch выполнены через `bash <своя-копия>/scripts/gitw -C <клон> fetch origin --tags --force`, rc 0. TMPDIR быстрых shell-дверей: `<своя-копия>/.a235o-scratch/tmp`. Во всех командах ниже `<клон>` — абсолютный путь к этому SSH-клону; context.py и проверяемые скрипты взяты из той же базы. Сгенерированные context.json/intersections.txt перенесены побайтно в свою ветку, код context.py не менялся.

### Сырой вывод census

Сохранённые ДО числа измерены независимо от проверяющего: `jq length <своя-копия>/fixtures/workshop_project/zakryt_spawn_235/context.json` → `133`; `wc -l <своя-копия>/fixtures/workshop_project/zakryt_spawn_235/intersections.txt` → `347`.

`python3 -B <клон>/fixtures/workshop_project/zakryt_spawn_235/context.py` ДО записи → rc 1; stdout пуст, stderr:

```text
Traceback (most recent call last):
  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tafbeea9b6/m/.a235o-scratch/clone/fixtures/workshop_project/zakryt_spawn_235/context.py", line 85, in <module>
    assert (HERE / 'context.json').read_text() == payload, 'frozen context drift'
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
AssertionError: frozen context drift
```

Та же команда с `--write` → rc 0:

```text
FROZEN_SOURCES=135 INTERSECTIONS=353
```

Непосредственный `git diff --stat` клона после --write:

```text
 .../workshop_project/zakryt_spawn_235/context.json | 118 +++++++++++++++------
 .../zakryt_spawn_235/intersections.txt             |   6 ++
 2 files changed, 90 insertions(+), 34 deletions(-)
```

### Новые/изменённые frozen и содержательная сверка

Сравнение обоих JSON по path выявило только перечисленные ниже изменения; источников стало на два больше, строк пересечений — на шесть. Все четыре frozen прочитаны из Git-объектов, не из текущих contracts/.

| Источник | Commit / sha256 текста |
|---|---|
| 140/8 вместо 140/7 | c1235af79345d0536b8b029e2554914d433dbdf1 / 0de20f7126b9adaf33abc581f32ac38898f2cf74a061c5f5fdec9a1cf65496b0 |
| 178/1, новый | 715dd615ee768d28ab695095da22ab6318c31ba5 / 44d3d52b5f26cb2705690752d4f14f1adbc9f8352d43a00a640bcd90abf7486d |
| 234/2 вместо 234/1 | 75c9538a29ddd23e68e765f60cf90196e223bba6 / 55a36431321da2edadc1f8c52ec7abef3d34d74eb4f3d9e361602998b5e84a22 |
| 238/1, новый | 3c3ac240eab294896d12ffa9c64293983ca45807 / 3be8815667382c48830ed50f24a5ad526b1928dc6a04c0aecc610175f75b0de0 |

140/8: ЗОНА implementer пересекается по scripts/zamok_predmeta.sh, scripts/pre_judge.sh, .omp/extensions/spawn-guard.ts; ЗОНА orchestrator — по registry/ci-steps.tsv, registry/ci-zamery.tsv, .github/workflows/ci.yml. Добавленный в исходную implementer-зону process_ekrany_140.py не входит в зону 235, поэтому строки пересечений 140 не прибавились. Вводная прямо сохраняет «Оговорки closure-допуска 235 сохраняются»; §Совместимость: «Чтение реестра, причины и fail-closed определяет 235; открытые предметы сохраняют все прежние assertions, числа и rc 140». Оговорки И-1а и И-2 сохраняют closure до PROCESS-EKRANY и arbiter. Новая дельта выносит policy/модель и repo/cap в конфиг, не возвращает безусловный пропуск. С v2 235 (профиль до closure, затем замок/специальный проход) не противоречит; адресная оговорка 140/7 остаётся действующей внутри 140/8.

178/1: implementer-зона scripts/check_consumers.sh и своей семьи не пересекается с implementer 235; совпадает только ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml. §Предмет: «устранить SIGPIPE-инверсию двух census-предикатов ... без изменения разрешённых/запрещённых входов»; CI: «Чужие шаги не меняются». Closure/профиль/специальные проходы не меняются, противоречия нет. Добавлены три строки ПЕРЕСЕЧЕНИЕ orchestrator по 178.

234/2: implementer-пересечение — .omp/extensions/spawn-guard.ts, scripts/zamok_predmeta.sh, scripts/spawn_agent.sh, scripts/make_task.sh; orchestrator — те же три CI-пути. Дополненная зона миров 140/172/185 вне зоны 235 и не добавляет пересечений 234. §Совместимость: «OBJECT, прозрачный хвост, счёт судей/исходов/риска сохраняются. Пересекается файл, не предмет»; граница миров: «БЕЗ изменения клеток, ожиданий, проверок и набора CASES». Источники конфигурации, постоянное state и явный recovery не отменяют запрет начала закрытого номера, который 235 ставит до эффекта; они не требуют менять текст v2 235. Противоречия нет, общие файлы реализуются сериализованно оркестратором.

238/1: implementer scripts/land_agent.sh не входит в implementer-зону 235; совпадает только ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml. §Зоны: «Новых role-норм нет: режим двери автоматический по умолчанию, маршрут 069 не меняется»; §Проводка: «чужие строки не меняет». Предмет — разрешение generated-конфликта при ленде, не спавн; противоречия с v2 235 нет. Добавлены три строки ПЕРЕСЕЧЕНИЕ orchestrator по 238.

Контракт 235, включая исторический блок FROZEN CENSUS и раздел «Совместимость и frozen-граница», не изменён. Новые данные находятся только в живых свидетельствах; оснований для правки текста/нового слова владельца эта сверка не выявила.

### Быстрые двери этого исправления

Непосредственно перед последовательностью выполнен новый fetch --tags --force через gitw, rc 0. Двери запускались по одной:

| Команда | rc | Сырой stdout/stderr |
|---|---:|---|
| `python3 -B <клон>/fixtures/workshop_project/zakryt_spawn_235/context.py` | 0 | `FROZEN_SOURCES=135 INTERSECTIONS=353` + LF; stderr пуст |
| `env TMPDIR=<своя-копия>/.a235o-scratch/tmp bash <клон>/scripts/check_precision_gate.sh <клон> contracts/235-zakryt-spawn.md` | 0 | `OK` + LF; stderr пуст |
| `env TMPDIR=<своя-копия>/.a235o-scratch/tmp bash <клон>/scripts/check_provodka.sh --grammar <клон> contracts/235-zakryt-spawn.md` | 0 | stdout/stderr пусты |

Тяжёлые pre_critic и check_sdacha --run этого исправления НЕ запускались; новые полные rc не заявлены. Их независимо выполняет оркестратор на доставленном коммите. Строки листа context/precision/spec/ceilings используют живые frozen-теги; pre_critic и check_sdacha --run зависят от них транзитивно. В карте К-01/К-04 повторяют эти двери; входы К-03/К-15 ссылаются на census. Клетки, стабы, production, чужие батареи, CI/реестры, frozen-тексты, общий журнал и push вне этой пачки. Одноразовый SSH-мир не входит в коммит.
