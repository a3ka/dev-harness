accept
OBJECT=31fb4815c35e46b1c93a6f9404f4f31980515aaa
СУД: repo=dev-harness; предмет=128; фаза=реализация v2; роль=reviewer; вызов=1/2; сессия=Rev128a; модель-план=config/agent_models.json .roles.reviewer=audit → @opus (фолбэк @gpt-sol); модель-факт=anthropic/claude-opus-5-5 (models_actual.sh --tsv --bind --session Rev128a: `reviewer anthropic/claude-opus-5-5 allowed Rev128a 31fb4815c…`); SHA=31fb4815c35e46b1c93a6f9404f4f31980515aaa; предыдущий=нет; исключение=нет
Находки: `.review/2026-12-08-1281.md` (status: ready). Блоков нет. Остаток теста О-1/О-1a уходит в очередь architect. Советы С-1…С-4.

# 128 WAIT-GUARD-SVOJ-REPO — суд реализации v2, reviewer, вызов 1 (полный)

**Итог — accept.**

Production честен по И1–И7 и §Грамматика. Проверено так:
- батарея семьи на кандидате, три seed — 29/29;
- продуктовый режим в чистом окружении — 29/29;
- стабы — 38/38;
- `--load` — «загружен»;
- независимый зонд ревьюера — настоящий субъект, git-обёртка с записью argv и счётчик запусков табло.

Пробел у батареи: мутант «читать origin всегда, и при отказе табло» проходит её зелёным (О-1). Это замечание только к тесту. Production это обязательство исполняет, зонд показывает 0 чтений Git на отказе табло. По testFinding=residual это ОСТАТОК, не FAIL.

Независимость: автор реализации — Implementer128g, роль implementer-glm. `models_actual.sh --tsv --bind --session Implementer128g` → `implementer-glm zai/glm-5.3 allowed` (rc 0). Судья — reviewer, Opus. Строку СУД reviewer 128 в HANDOFF сверить не удалось: указанный файл `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/state-s1/HANDOFF.md` отсутствует (`grep` → «No such file or directory», rc 2). `find` каталога state-s1 под `/tmp/dev-harness-verify` и `~/.local/state/dev-harness-sessions/c907157c` (глубина 4) ничего не дал. Учёт за оркестратором.

## Среда

- Копия (pwd): `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev128a` — `git clone` с собственным .git.
  - `git remote -v` → origin `ssh://git@github.com/a3ka/dev-harness.git`.
  - `git fetch origin wip/128/implementer-a` → rc 0; `git rev-parse origin/wip/128/implementer-a` = `31fb4815c…` = OBJECT.
  - `git switch -C wip/128/reviewer 31fb4815c…` → rc 0.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 31fb4815c… --subject 128 --role reviewer` → rc 0: `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/128/reviewer`.
- TMPDIR всех прогонов батареи — вне копии: `/tmp/dev-harness-verify/Rev128a/tmp/<прогон>`.
- Мутации — шесть одноразовых `git clone --no-hardlinks` в `<копия>/tmp/j/{base,m1-always,m2-never,m3-cache,m4-substr,m5-noclosed}`, у каждого свой `.git`. tmp/ в .gitignore.
- Контракт и семья на OBJECT равны frozen: `git diff --quiet frozen/contracts/128/2 31fb4815c -- contracts/128-wait-guard.md fixtures/workshop_project/wait_guard_128` → rc 0. Тег `frozen/contracts/128/2` = 1935fb5c0.

## 1. Область правки

- `git diff --name-only 85e8364cd 31fb4815c` → rc 0, ровно `.omp/extensions/wait-guard.ts`. Это ЗОНА implementer контракта §Зоны и раздача.
- `git diff --stat 85e8364cd 31fb4815c -- fixtures contracts frozen registry .github` → пусто, rc 0: батарея, контракт и CI не тронуты.
- `git diff --check 85e8364cd 31fb4815c` → rc 0.
- Атомарность:
  - `git log 85e8364cd..31fb4815c` — один коммит, автор `implementer <implementer@dev-harness.local>`;
  - `31fb4815c^` = `85e8364cd`;
  - `git diff --stat 6805db44c 31fb4815c` пусто, то есть 6805db44c и 31fb4815c — одно дерево на одной базе.
- Норма не тронута.

## 2. Сырой вывод — мой (той же командой, что и строки приёмки, но мой прогон)

B = `bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh`.

| команда | rc | итог |
|---|---|---|
| `B --candidate . --seed 42` | 0 | `ИТОГ 128 (кандидат): клеток 29, сошлось 29, расхождений 0 (seed 42)` — все строки `ok` c01…c31 |
| `B --candidate . --seed 7` | 0 | `клеток 29, сошлось 29, расхождений 0 (seed 7)` |
| `B --candidate . --seed 20261208` | 0 | `клеток 29, сошлось 29, расхождений 0 (seed 20261208)` |
| `B --model --seed 42` | 0 | `ИТОГ 128 (модель): клеток 29, сошлось 29, расхождений 0 (seed 42)` |
| `B --stabs --seed 42` | 0 | `ИТОГ 128 (стабы): стабов 38, поймано 38, непойманных 0 (seed 42)`; новые связи `NAMED_RED True HONEST_NEIGHBOR True` |
| `B --catalog` | 0 | `CELLS 29 STABS 38`, SHA256 model/driver/runner |
| `B --load .` | 0 | `загружен: кадр ready, отказа загрузки нет; канарейка той же командой отвергнута` / `ИТОГ 128 (загрузка, кандидат): загружен` (omp=/home/harness/.local/bin/omp) |
| `B --sintaksis` | 2 | `VALIDATOR_MISSING: shellcheck` — среда судьи без shellcheck, не дефект предмета (С-4) |
| база: клон `tmp/j/base`, `git checkout 85e8364cd -- .omp/extensions/wait-guard.ts`, `B --candidate . --seed 42` | 1 | `клеток 29, сошлось 23, расхождений 6`; красны ровно c21-pr-chuzhoj, c23-pr-smes, c24-pr-nerazobran, c25-origin-neizvesten, c27-pr-podstroka, c30-origin-svezhij |

Дубль своей мерой:
- `source.json`, подсчёт python → `cells 29 stubs 38 neighbors 8`. Совпадает с `CELLS 29 STABS 38`.
- Строк `ok` в прогоне кандидата — 29.
- Старые клетки v1: c01–c06, c08–c15, c17–c20 = 18. Новые: c21–c31 = 11. Всего 29.
- Регрессия v1: все 18 v1-клеток в прогоне кандидата зелёные.

## 3. Не подогнано ли под код

- Реализация не знает о тестах. `grep 'dev-harness|a3ka|process\.cwd|cwd|c[0-9]{2}-'` по `.omp/extensions/wait-guard.ts` даёт только три строки комментариев:
  - «не cwd сессии»;
  - `клетка c20-ustanovka` (было в v1);
  - `клетка c29-origin-ustanovki`.

  Литералов в коде нет, ветвей по именам клеток нет. Ссылки комментариев на клетки — С-2.
- Это не копия model/wait-guard.ts. Структура v1 сохранена: `callerOf`/`readTablo`/`warn()`/`judgeWait`, текст предупреждения сессии с причиной, `MAX_BUFFER` 8 МиБ. С моделью совпадают только три вещи из грамматики контракта: регулярное выражение origin, список Git routing env и порядок проверок И5.
- Своей мерой — зонд `tmp/j/probe/probe.mjs`: toy-установка с настоящим Git, git-обёртка в PATH пишет argv, табло пишет каждый запуск, cwd — проект с другим origin. RC_PROBE=0:
  - (а) Origin читается на каждом судимом wait с пригодным табло.
    - S1, S2: `git_calls=1`, argv ровно `-C|<inst>|remote|get-url|origin`.
    - Смена origin между S1 и S2 видна сразу: блок на PR#1 меняется на блок на PR#3, кэша нет.
    - Отказ табло — `tablo_runs=1 git_calls=0`: rc 1 (S3) и вывод без итога (S3b) дают `ПРЕДУПРЕЖДЕНИЕ wait-guard: табло недоступно — …; wait не судим`.
    - Порядок в коде: `readTablo` → `if (!t.usable) return warn(...)` → `readOwnRepo()`.
  - (б) Буквальное равенство, стр. 156.
    - При own=`dev-harness` чужие `Dev-Harness#2`, `dev-harness-x#3`, `dev-harnes#4` исключены из перечня и из счёта: «— 3», это PR#1 + предметная 9 мин + `PRX` 14 мин.
    - `PRX …` — не маркер PR, строка предметная (И5).
  - (в) Fail-closed с именованной причиной.
    - Не-GitHub хост (S4): «; причины: REPO_UNKNOWN», включены все 4 устаревших PR.
    - Неразобранные начала `#0`, оборванное `PR`, `#7(b)` без пробела, repo `..` (S8): «— 4; причины: PR_REPO_UNPARSEABLE».
    - Нет origin (S9): «; причины: PR_REPO_UNPARSEABLE, REPO_UNKNOWN» — по алфавиту, только от включённых PR.
    - Молодой неразобранный PR (`СТОИТ 3 мин PR ???`) не судится.
  - (г) Пин и env.
    - INSTALL/TABLO вычисляются из `import.meta.url`. Origin читается из установки и при `GIT_DIR`/`GIT_WORK_TREE`, указывающих на проект (S7/S7b: install origin=`other` → PR#1 чужой).
    - Порог: `WAIT_GUARD_MIN=12` → «≥ 12 мин — 1» (S10); `012` → 8 (S10b).
    - Субагент (S11): `undefined`, табло 0, git 0.
    - Пустой ctx (S12): `сессия не опознана`, табло 0, git 0.
    - Иной инструмент (S13): `undefined`.
    - `export default function register` и общий catch → `WARN_BROKEN` без изменений относительно v1 (`git diff 85e8364cd 31fb4815c`).
  - Транспорт: `  git@github.com:o/dev-harness.git.git  ` → own=`dev-harness.git` (S6). Пробелы сняты, суффикс снят один раз.

## 4. Мутации (одноразовые клоны, `B --candidate . --seed 42` в каждом)

| мутант | правка | rc | краснеет | пойман |
|---|---|---|---|---|
| m1 «читать origin ВСЕГДА» | `readOwnRepo()` перенесён до `readTablo()` | 0 | — (29/29) | **НЕТ** → О-1 |
| m2 «не читать origin при пригодном табло» | `const own: string \| null = null` | 1 | 18/29: c01 c04 c08 c09 c21 c22 c23 c27 c28 c29 c30 | да |
| m3 «кэш origin» | модульный `cachedOwn` | 1 | 28/29: c30-origin-svezhij:1 PASS→BLOCK | да |
| m4 «подстрока вместо равенства» | `own.includes(r) \|\| r.includes(own)` | 1 | 28/29: c27-pr-podstroka:0,1 | да |
| m5 «исключить fail-closed» | `if (scope !== 'own') continue` | 1 | 27/29: c24-pr-nerazobran:0..3, c25-origin-neizvesten:0..2 | да |

m1 не пойман: драйвер не считает вызовы Git. SDACHA при этом заявляет Git-свидетель на c10–c13 (О-1a). Production это обязательство исполняет — зонд S3/S3b, `git_calls=0`. Ловец до закрытия — reviewer.

## 5. SDACHA / закрытие

- `git show 99868263c:registry/ci-steps.tsv` стр. 154: `check:wait-guard-128-family-selftest … bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh`, то есть продуктовый режим. Зона orchestrator.
- На OBJECT строка ещё старая (`--model && --stabs && --catalog`).
- `env -i PATH=$PATH HOME=/tmp/dev-harness-verify/Rev128a/home TMPDIR=/tmp/dev-harness-verify/Rev128a/tmp/p B` → rc 0, `ИТОГ 128 (продукт): клеток 29, сошлось 29, расхождений 0 (seed 176389025)`.
- `--live` не запускал: это станция и orchestrator, по контракту.

## Находки

- Блоков нет.
- О-1, О-1a — остаток теста, в очередь architect.
- С-1 (architect: двусмысленность `.git`-repo в И4, недостижимо на станции).
- С-2, С-3 (implementer: имена клеток в комментариях; лишний export judgeTablo).
- С-4 (среда: shellcheck).

Подробности — `.review/2026-12-08-1281.md`.

## Остаток контракта (НЕ ЗАЩИЩАЕТ, ловец reviewer)

- ОСТАТОК: К-16 (одноимённый repo другого owner) — не укусил. Owner в имя не входит (`ORIGIN_FORM`, стр. 63, группа только repo); строка считается своей, как объявлено.
- ОСТАТОК: недоверенный runtime/Git/табло, подмена конфигурации origin — не укусил. Сняты ровно пять переменных И4 (стр. 65). `GIT_CONFIG_PARAMETERS` (`git -c`) не снимается и может подменить url — это подмена конфигурации, контракт её не защищает.
- ОСТАТОК: внутренняя ошибка / синтетический ctx — не укусил. Общий catch сохранён (стр. 195–197). Синхронный отказ `execFile` origin → `null` → именованный REPO_UNKNOWN (стр. 132–143), как требует И7.

## СВЕРКА-СТАНДАРТОВ

AGENTS.md установки не объявляет `docs/ARCHITECTURE.md` / `docs/CODING-STANDARDS.md`: grep → пусто. Не применимо.

## СВЕРКА-АРХИТЕКТУРЫ

Контракт: «АРХИТЕКТУРА: не применимо — локальный tool_call».
- Размещение — единственный файл зоны.
- Зависимостей нет, только node:child_process/path/url, как в v1.
- Писателей и операций модели 188 нет; `bindings.json` не тронут.
- Долг не расширен, diff модели — нет. L2/L3 нет.

## Паразитная сложность (050)

Новые артефакты: `repoOfOrigin`, `readOwnRepo`, `scopeOf`, константы `ORIGIN_FORM`/`PR_MARK`/`PR_HEAD`/`GIT_ROUTING_ENV`/`ORIGIN_TIMEOUT_MS`/`ORIGIN_MAX_BUFFER`, третий аргумент `judgeTablo`.
1. Требуются свойствами И4 (источник «своего», формы, env, таймаут) и И5 (маркер/начало PR, причины).
2. Состояние — только вход вызова. Модульного состояния нет, origin не кэшируется, так что состояние явно.
3. Правка того же свойства затрагивает один файл; число не выросло.
4. Интерфейс — фабрика без флагов и env, кроме прежнего `WAIT_GUARD_MIN`. Работа скрыта, модуль не стал мельче.
5. Потребитель — клетки c21–c31 и CI-шаг. Грамматику origin повторяет модель, но это семья architect, не production.

Итог: ESSENTIAL. Исключение — `export judgeTablo` без потребителя (С-3, совет).

## Не проверено

- `--live` — станция/orchestrator.
- `B --model --load`, `B --load --stabs` — не запускал.
- `acceptance.py` — предреализационная дверь, переписывает evidence.txt; не запускал.
- `B --sintaksis` — rc 2 в среде без shellcheck.
- Строка HANDOFF — файл отсутствует.
