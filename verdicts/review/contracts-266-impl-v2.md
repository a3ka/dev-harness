accept
OBJECT=a217d00c1d8e21c1f401b150d7691a5c17dd151a
СУД: repo=dev-harness; предмет=266; фаза=реализация (замороженный 266/1); роль=reviewer; вызов=2; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; сессия=Rev266b; SHA=a217d00c1d8e21c1f401b150d7691a5c17dd151a; предыдущий=verdicts/review/contracts-266-impl-v1.md
НАХОДКИ: `.review/2026-12-22-266.md` (status: done). Б-1 закрыт `[x]`. Открыты, не блок: советы С-1, С-2,
С-3 (новый, вне Конформности) и остаток architect Р-1.
КЛАСС РИСКА: рисковый. Adversary Adv266c на этом OBJECT дал accept: `15be88f58`,
`verdicts/adversary/contracts-266-impl-v3.md` (ветка `wip/266/adversary`).
РЕЖИМ: повтор исправления доказанного дефекта (§246) по закоммиченному блоку Б-1 вызова 1
(`wip/266/reviewer-v1`, `0126b8b9c`). Это воспроизведение и адресная дельта, не новый полный поиск.
Н-39: стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды.

Итог: Б-1 закрыт. Грамматика запасной модели тира и разбор `retry-after-ms` в файле теперь по
одному разу. Поведение на реальном реестре прежнее, приёмка 266 и регрессы 129/215 зелёные моей
командой. Нового доказанного блока на достижимом состоянии production нет.

СВЕРКА-СТАНДАРТОВ: н/п. `AGENTS.md` dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`
(как в вызове 1). Дельта следует идиоме файла: одна грамматика тира (`fallbackSelector`), один
regex срока (`WAIT_MS_IN_ERROR`), проверка формы на месте использования.
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт несёт `АРХИТЕКТУРА: н/п`. Дельта — один путь в существующем
расширении. Новых зависимостей, писателей и операций нет; `bindings.json` нет; долг не расширен
(минус одна константа и одна копия грамматики); diff модели нет, L2/L3 не возникают.
РЕЖИМ ПРОЕКТА (996): sourceCanon не объявлен — н/п. Мобильного экрана нет — н/п.

## Остаток контракта (192) — проверен первым, по дельте

- ОСТАТОК: НЗ-1 (компрометация omp/PATH/установки) — не укусил. Дельта не трогает пин, PATH,
  `config/`, `scripts/`, К-01.
- ОСТАТОК: НЗ-4 (cognitive-only ожидание orchestrator) — не укусил. Норма-строка роли и её
  производная дельтой не тронуты (К-01); доставка — `check_provodka` rc 0 и `gen:harness --check` rc 0 (К-02).
- ОСТАТОК: НЗ-5 (остановка на первом коротком 429) — не укусил. Порог и ветвь `refuseOnTierExhaustion`
  дельта не трогает, кроме имени regex. Сам regex побайтно тот же: `/retry-after-ms=(\d+)/`, без
  флагов, `exec` без состояния. Поглощение короткого и среднего 429 omp измерено в вызове 1 (К-06 v1).
- ОСТАТОК: НЗ-6 (fail-open при неопределимой роли/config) — по коду класс прежний, СОВЕТ С-1.
  `openJudgeSession:382-387` без изменений. Новое повторное чтение реестра в `fallbackSelector`
  способно только сузить набор до `[primary]`.

## К-01 — дельта и область правки

`git diff --stat ab96a8477 a217d00c1` → rc 0:
```
 .omp/extensions/fallback-route.ts | 19 +++++++++----------
 1 file changed, 9 insertions(+), 10 deletions(-)
```
- `git log --format='%h %an <%ae> %s' ab96a8477..a217d00c1` → один коммит
  `a217d00c1 implementer <implementer@dev-harness.local>` со ссылкой на предмет 266 и Б-1.
- Атомарность соблюдена; путь ⊆ frozen `ЗОНА implementer: .omp/extensions/fallback-route.ts`.
- `git diff --name-only 374de29bb a217d00c1 -- roles .omp/agents` → пусто: норма-строка роли
  и её производная не тронуты.
- Фикстуры и проверки автором не менялись: в дельте только production-путь.

## К-02 — сырой вывод (своя копия, HEAD = OBJECT, последовательно)

`bash tmp/j/run_all.sh` → rc 0, wall 464 s. Окружение: `nice -n 10`, `TMPDIR=$PWD/tmp/j`,
`PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`.
Логи с `CMD:`/`RC=` — `tmp/j/logs/NN-*.log`. B266 = `bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh`.

| команда | rc | итог (строка лога) |
|---|---|---|
| `B266 --repo .` | 0 | `CELLS 38 FAILURES 0` |
| `B266 --model` | 0 | `CELLS 38 FAILURES 0` |
| `B266 --catalog` | 0 | `CELLS 38 STABS 11` |
| `B266 --sintaksis` | 0 | `SYNTAX` |
| `B266 --stabs` | 0 | `STABS 11 ZHIVYH 0` |
| `check_context.sh` | 0 | `FROZEN_SOURCES 170 INTERSECTIONS 438 PINNED_TAGS 457` |
| `check_context.sh --forward` | 0 | `HISTORICAL_CONTROL True OWN_FUTURE_TAG True FOREIGN_FUTURE_TAG True` |
| `python3 fixtures/workshop_project/fallback_subagent_129/battery.py` | 0 | `cells=6 red=0` |
| `red_otkaz_po_soderzhaniyu_215.sh --repo .` | 0 | `KLETKI=15 KRASNYH=0` |
| `check_provodka.sh . contracts/266-…md` | 0 | без вывода |
| `gen_ci_steps.sh --check` | 0 | без вывода |
| `verify_ci_parity.sh` | 0 | `workflow-команд: 18 · скриптов в приёмке: 86 · объявленных исключений: 28 · matrix-ключей: 47 · анти-плацебо-запусков: 2 · расхождений: 0` |
| `check_ci_weights.sh` | 0 | `ok: веса по замеру: 181 ключей` |
| `npm run gen:harness -- --check` | 0 | `харнес соответствует roles/ (13 ролей)` |
| `check_ceilings.sh` | 0 | `потолки в порядке` |

Счёт своей мерой, другой командой: `python3 tmp/j/cmp/cells.py` → rc 0.
```
01-b266-repo.log: lines=38 unique=38 GREEN=38 other=0
02-b266-model.log: lines=38 unique=38 GREEN=38 other=0
stabs: lines=11 not-all-true=0
cases.CASES=38 cases.STABS=11
```
С заявленным (38/38, 11/11, ЖИВЫХ 0) совпадает. Строки `CELL … RED` в логе `--stabs` — это
ожидаемые NAMED_RED против самих стабов, не краснота production. Все 11 строк `STAB` несут
`CONTROL True NAMED_RED True HONEST_NEIGHBOR True`.
Setup: `bash scripts/pre_judge.sh setup --repo $PWD --object OBJECT --subject 266 --role reviewer` → rc 0,
`JUDGE_BRANCH=wip/266/reviewer`. Преддверие (check_no_leak, prepare, dry-door) — данные задания, не мой прогон.

## К-03 — воспроизведение Б-1 и эквивалентность поведения

(а) Фрагменты исчезли. `bash tmp/j/cmp/count.sh` → rc 0:

| признак | ab96a8477 | OBJECT |
|---|---|---|
| литерал `/retry-after-ms=` | 2 | 1 |
| `autoFallback !== true` | 2 | 1 |
| `fallback.startsWith('@')` | 2 | 1 |
| `roster.models?.[` | 2 | 1 |
| `RETRY_AFTER_MS` | 2 | 0 |
| `WAIT_MS_IN_ERROR` | 2 | 4 |
| строк | 463 | 462 |

Форма проще, чем на obj2: +9/−10. Константа удалена, второе правило тира заменено вызовом
существующего. После дельты грамматику запасной модели тира правят в 1 месте, а не в 2.

(б) Поведение: `node tmp/j/cmp/driver.mjs` → rc 0. Код обеих версий взят `git show` из
`ab96a8477` и OBJECT; к копии дописан только `export { tierOfJudge }`. Каждая копия читает свой
`config/agent_models.json`, его содержимое совпадает с переданным `roster`, как в production
(`openJudgeSession:382-384`). Получено `CASES=124 COMPARISONS=631 MISMATCH=3`.
- Реальный реестр, все пять судейских ролей, old = new:
  - critic, critic-sol → `apex-sol`/`zai/glm-5.3`;
  - adversary → `advisor`/`zai/glm-5.3`;
  - reviewer → `audit`/`openai-codex/gpt-6.1-sol`;
  - arbiter → `plan`/`anthropic/claude-fable-5-2`.
- Синтетика 6×6×3 по `autoFallback`/`fallback`/`models[fam]` (true/false/null/нет/"true"/1;
  `@fam`/`fam`/`@nofam`/нет/7/`@`; строка/нет/число), а также формы реестра: тира нет, null, `{}`,
  false, 0, строка; роль — число или `@t`; без models/tiers/roles; `models: null`; роли
  `toString`/`__proto__`. Совпадает всё, кроме трёх строк ниже.
- `tier-null`: old `THROW:TypeError`, new `{"tier":"t"}`. Implementer об этом заявил. Достижимость:
  `scripts/roles.ts:466-467` `agentModels()` бросает `RoleParseError`, когда роль ссылается на
  тир со значением null (`if (!am.tiers[t]) throw`). Значит, такой реестр рушит `gen:harness`
  (CI), и в конформной установке его нет. Ущерба нет: новая форма сужает набор до `[primary]`,
  то есть fail-closed. Старая бросала исключение в обработчике `session_start` и оставляла судью
  без маршрута.
- `tierkey-at`: old `{"tier":"@t","fallback":"prov2/f"}`, new `{"tier":"@t"}`.
- `both-keys`: old `{"tier":"@t"}`, new `{"tier":"@t","fallback":"prov2/f"}`.

  Implementer эти два не заявлял (его «74 сравнения MISMATCH 0» на них не распространяются). Оба
  возникают только при `@` в КЛЮЧЕ тира, где `fallbackSelector` применяет правило 129 «`@slow` ≡
  `slow`». Контрпример зависит от имени, отношения те же. Конформность frozen 266/1 требует
  «расхождение … инвариантное к именам при сохранении отношений», поэтому валидным
  контрпримером это не является. В реальном реестре таких ключей нет:
  `python3 tmp/j/cmp/shape.py` → `at-tier-keys []`, `at-role-vals []`, `null-tiers []`.
  Записано как СОВЕТ С-3, не блок.
- `retryAfterMs`: удалённый `RETRY_AFTER_MS` и `WAIT_MS_IN_ERROR` — один и тот же литерал
  `/retry-after-ms=(\d+)/` без флагов: в count.sh на ab96a8477 две строки с ним, на OBJECT одна.
  Логика `wait !== null && Number(wait[1]) > 0 ? wait[1] : 'unknown'` (`:413`) не изменилась.
  B266 `--repo .` зелёный: в `*/exhausted` срок `"31561000"`, в `reset-unknown` — `"unknown"`.
  Мутации Adv266c (К-03 v3) показывают, что батарея ловит подмену regex (11 RED) и подмену
  fallback (15 RED).

## К-04 — паразитная сложность (норма 050), изменённые артефакты дельты

- `tierOfJudge` (`:350-356`):
  1. Свойство: §Решение «тир — roles реестра УСТАНОВКИ; набор — primary + fallback при autoFallback=true».
  2. Состояние: нет, возврат явный.
  3. Мест правки грамматики запасной модели тира было 2, стало 1.
  4. Интерфейс тот же (roster, role); работа делегирована существующему `fallbackSelector`.
  5. Потребитель — `openJudgeSession`, повтора грамматики нет.

  Итог — ESSENTIAL. Оставшаяся проверка `roster.tiers?.[tier] === undefined` несёт своё свойство
  «тира нет — суда нет», в `fallbackSelector` оно не выражается: там undefined означает «запасной нет».
- Удалённый `RETRY_AFTER_MS`: артефакта больше нет, regex один.

Новых артефактов дельта не вводит.

## К-05 — советы и остаток (по заданию, п. 5)

Новых классов не искал.

- С-1 (fail-open при неопределимой config/роли/модели): остаётся СОВЕТОМ. Достижимо только вне
  Конформности или при повреждённой установке (НЗ-1/НЗ-6). Нарушения критерия frozen на
  достижимом состоянии production не доказано. Адрес — architect/orchestrator.
- С-2 (`judgeSessions` не вытесняются): остаётся СОВЕТОМ, вред не измерен, ни один критерий frozen
  его не требует. Адрес — architect.
- Р-1 (К-02…К-05 adversary и клетка короткого 429): остаётся ОСТАТКОМ architect
  (`testFinding=residual`), production честен. К-02 Adv266c повторно подтвердил на этом OBJECT
  мутацией-константой: батарея rc 0.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev266b` → rc 0, полный вывод:

```
reviewer	anthropic/claude-opus-5-5	allowed	Rev266b	a217d00c1d8e21c1f401b150d7691a5c17dd151a
reviewer	anthropic/claude-opus-5-5	allowed	Rev266b	a217d00c1d8e21c1f401b150d7691a5c17dd151a
```

Модель назначенная (claude-opus-5-5), ухода нет.

## Остаточные риски и предел результата

- 429 в промежутке между поглощением omp (измерено до 60000 мс, вызов 1) и порогом 300000 не
  измерен; ловец — Р-1.
- Ожидание `retryAfterMs`/`unknown` нормой orchestrator — cognitive-only, этим судом не исполнялось.
- Исполнение CI-шага `check:sudi-kvota-266-family-selftest` на точном HEAD не наблюдал: в копии
  нет remote и доступа к прогонам. Это не FAST-TRACK, свидетельство CI — у orchestrator до done.
- `fallbackSelector` читает `config/agent_models.json` второй раз за `openJudgeSession`. Если файл
  меняется между двумя чтениями, набор может только сузиться до `[primary]`. Наблюдение, не находка.
- Свои скрипты и логи лежат в `tmp/j/` этой копии (gitignored): `run_all.sh`, `logs/*.log`,
  `cmp/driver.mjs`, `cmp/count.sh`, `cmp/cells.py`, `cmp/shape.py`.
