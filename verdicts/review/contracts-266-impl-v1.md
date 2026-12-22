FAIL
OBJECT=ab96a847723562cf71a38f01e14b6f3365a97e8f
СУД: repo=dev-harness; предмет=266; фаза=реализация (замороженный 266/1); роль=reviewer; вызов=1; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; сессия=Rev266a; SHA=ab96a847723562cf71a38f01e14b6f3365a97e8f; предыдущий=-
НАХОДКИ: `.review/2026-12-22-266.md` (status: ready). Блок 1 (Б-1, ACCIDENTAL по норме 050), советов 2 (С-1, С-2), остаток architect 1 (Р-1).
КЛАСС РИСКА: рисковый. Accept adversary на этом OBJECT есть: `3719d72a3`, `verdicts/adversary/contracts-266-impl-v2.md`.

Итог: квотный маршрут production честен. На достижимом состоянии production нарушения И1–И6 не доказано,
приёмка и регрессы 129/215 зелёные моей командой. FAIL — только за Б-1: паразитная сложность в
266-ветке, где повторена грамматика 129, живущая в том же файле. Более простая форма проходит те же
строки приёмки (см. К-08). Повторная проверка — адресной дельтой по §246.

СВЕРКА-СТАНДАРТОВ: н/п. `AGENTS.md` dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`
(grep `ARCHITECTURE\.md|CODING-STANDARDS|bindings\.json` по AGENTS.md — 0 совпадений). Идиомы файла
соблюдены: проверка формы на месте использования, `Symbol.for`-состояние процесса как у реестра 129.
Расхождение с идиомой «одна грамматика тира в файле» вынесено в Б-1.
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт несёт `АРХИТЕКТУРА: н/п`; `tooling/checks/cli.js`, `bindings.json`,
`architecture/` в дереве нет (`ls` → No such file). Размещение — в существующем расширении
(§Существующее: «Дорабатывается ЭТО расширение»). Новых зависимостей нет (те же `node:fs/path/url`).
Писателей вне собственного JSONL сессии нет (`api.appendEntry`). Новых операций и `bindings.json` нет,
долг не расширен, diff модели нет — L2/L3 не возникают.
РЕЖИМ ПРОЕКТА (996): sourceCanon не объявлен — н/п. Мобильного экрана нет — н/п.

## Остаток контракта (192) — проверен первым

ОСТАТОК: НЗ-1 (компрометация omp/PATH/установки; ловцы в том числе «независимый суд») — не укусил.
Дифф не трогает пин omp, PATH, `config/`, `scripts/`, `.omp/config.yml`:
`git diff --stat c02152200 OBJECT -- config/ scripts/ fixtures/ .omp/config.yml contracts/` → пусто, rc 0.
Квиток accept не подменяет: CELL `gate/denied-sonnet` rc 1 «фолбэк вне списка тира».

ОСТАТОК: НЗ-4 (cognitive-only ожидание orchestrator; ловцы — журнал task/СУД и reviewer) — не укусил
в диффе. Норма-строка доставлена дословно в обе формы: `python3 tmp/j/norm_check.py` → rc 0,
`roles/orchestrator.md EXACT_LINE_COUNT 1`, `.omp/agents/orchestrator.md EXACT_LINE_COUNT 1`
(сравнение с `- role=roles/orchestrator.md «…»` из `frozen/contracts/266/1^{commit}`, 587 символов).
Исполнение моделью orchestrator этим OBJECT не наблюдается — его нет в предмете.

ОСТАТОК: НЗ-5 (остановка на первом коротком 429 последней разрешённой модели; ловец reviewer по коду и порогу 129) — не укусил.
По коду `refuseOnTierExhaustion` (`:405`) засчитывает любой 429 без порога, поэтому проверено
исполнением на настоящем omp 18.18.8 (см. К-06). 429 c `retry-after-ms` 2000 и 60000 на glm после
исчерпания terra до `message_end` не доходит. omp сам ждёт и повторяет glm, child `completed`,
trace `gpt-terra→glm`, квитка нет, sonnet нет. Так и на OBJECT, и на базе `c02152200`, при оверлее
батареи и при production-блоке `retry`. 429 выше этого поглощения omp при `retry.fallbackOn` по
умолчанию `any` (схема настроек бинаря: `id: "retry.fallbackOn" … default: "any"`) уводит по цепи
task-glm на sonnet. Тогда останов — единственная форма, совместимая с И2.

ОСТАТОК: НЗ-6 (fail-open при неопределимой роли/config; ловец reviewer по коду) — укусил по коду, класс СОВЕТ (С-1).
`openJudgeSession:386-391` молча выходит, и судья идёт по native-цепи. Достижимо только при
повреждённой установке или неизвестной форме рантайма (НЗ-1, Конформность). Нарушения И1–И6 на
конформном входе нет. Подробно — `.review/2026-12-22-266.md` С-1.

## К-01 — область правки

`git diff --stat c02152200 ab96a847723562cf71a38f01e14b6f3365a97e8f` → rc 0, 6 файлов, +180/−15:
`.github/workflows/ci.yml` 14, `.omp/agents/orchestrator.md` 6, `.omp/extensions/fallback-route.ts` 167,
`registry/ci-steps.tsv` 1, `registry/ci-zamery.tsv` 1, `roles/orchestrator.md` 6.
По коммитам (`git diff-tree --name-only -r` и `%an <%ae>`):
- `5cb201799`, implementer: только `.omp/extensions/fallback-route.ts` — ЗОНА implementer;
- `374de29bb`, orchestrator: `roles/orchestrator.md`, `.omp/agents/orchestrator.md` — ЗОНА orchestrator;
- `ab96a8477`, orchestrator: `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv` —
  ЗОНА orchestrator.

Фикстуры, конфиг моделей, генератор, двери, контракт не тронуты (пустой diff выше); CELL
`protected-sources` GREEN `differences: []`. Норма в задаче о механизме не ослаблена: правка
`roles/orchestrator.md` — ровно норма-строка ПРОВОДКИ этого предмета. Атомарность: три коммита,
у каждого своя задача и ссылка на предмет 266.

## К-02 — сырой вывод (своя копия, HEAD = OBJECT, последовательно)

`bash tmp/j/run_all.sh`: `nice -n 10`, `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`,
`VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`. Старт 2026-12-22T07:34:04Z, логи в `tmp/j/out/*.log`.

| команда | rc | итог |
|---|---|---|
| `B266 --repo .` | 0 | `CELLS 38 FAILURES 0` |
| `B266 --model` | 0 | `CELLS 38 FAILURES 0` |
| `B266 --catalog` | 0 | `CELLS 38 STABS 11` |
| `B266 --sintaksis` | 0 | `SYNTAX` |
| `B266 --stabs` | 0 | `STABS 11 ZHIVYH 0` |
| `check_context.sh` | 0 | `FROZEN_SOURCES 170 INTERSECTIONS 438 PINNED_TAGS 457` |
| `check_context.sh --forward` | 0 | `HISTORICAL_CONTROL True OWN_FUTURE_TAG True FOREIGN_FUTURE_TAG True` |
| `python3 fixtures/workshop_project/fallback_subagent_129/battery.py` | 0 | `cells=6 red=0` (c1…c6 ok) |
| `red_otkaz_po_soderzhaniyu_215.sh --repo .` | 0 | `KLETKI=15 KRASNYH=0` |
| `check_provodka.sh . contracts/266-…md` | 0 | без вывода |
| `check_provodka.sh --grammar . contracts/266-…md` | 0 | без вывода |
| `gen_ci_steps.sh --check` | 0 | без вывода |
| `verify_ci_parity.sh` | 0 | `… matrix-ключей: 47 · анти-плацебо-запусков: 2 · расхождений: 0` |
| `check_ci_weights.sh` | 0 | `ok: веса по замеру: 181 ключей` |
| `npm run gen:harness -- --check` | 0 | `харнес соответствует roles/ (13 ролей)` |
| `check_ceilings.sh` | 0 | `потолки в порядке` |

Счёт своей мерой, другой командой:
- `grep '^CELL '` по логам: repo — 38 строк, 38 уникальных имён, GREEN 38, RED 0; model — 38/38/38/0.
- `python3 -c 'import cases; len(CASES), len(STABS)'` → `cases 38 stabs 11`.
- В `--stabs` 11 строк `STAB`; строк без `CONTROL True NAMED_RED True HONEST_NEIGHBOR True` — 0.

Совпадает с заявленным (38/38, ЖИВЫХ 0). Преддверие (check_no_leak, pre_judge prepare, dry-door rc 0)
— данные задания, не мой прогон. Мой — `pre_judge.sh setup --repo $PWD --object OBJECT --subject 266
--role reviewer` → rc 0, `JUDGE_BRANCH=wip/266/reviewer`.

## К-03 — смысл кода против §Предмет и инвариантов

Прочитан весь `.omp/extensions/fallback-route.ts` на OBJECT (463 строки).

(а) Квиток только при исчерпании всего набора. `:405` — фильтр `role=assistant`, `stopReason=error`,
`errorStatus===429`. `:410-411` — `failed.add`, затем `every(allowed ∈ failed)`. 400/401 и
содержимый отказ квитка не дают: CELL `*/not-quota` completed без квитка, `validation-then-quota`
completed без квитка. Короткий 429 — НЗ-5 выше и К-06.

(б) `retryAfterMs` (`:413-414`) берётся из `errorMessage` последнего отказа, при отсутствии или нуле
— `'unknown'`. Строку `retry-after-ms=` в сообщение кладёт сам omp из заголовков провайдера: функция
`QC` в бинаре сводит `retry-after-ms`, `retry-after`, `x-ratelimit-reset-ms`, `x-ratelimit-reset`, а
`JEt` дописывает `retry-after-ms=N`. Константы нет. CELL `reset-unknown` даёт `retryAfterMs:
"unknown"`, `exhausted` — `"31561000"`.

(в) Состояние по сессии: ключ `sessionManager.getSessionId()` (`:363-367`). В бинаре omp 18.18.8
`getSessionId() { return this.#d; }` — свой id у каждой сессии. `session_start` сбрасывает запись
своего id (`:376`), `refused` даёт ровно один квиток. Утечки между ролями на достижимом состоянии
не нашёл. К-03 adversary — Р-1, вытеснения нет — С-2.

(г) Не-судья. Маршрут открывается только при `JUDGE_ROLES[session_init.agent]` (`:385`); набор
равен И1. CELL architect/healthy, within-tier, legacy-cascade (`gpt-sol→glm→sonnet` без квитка),
`implementer-glm/legacy-cascade`, `orchestrator/healthy` — GREEN. Ручное назначение 222:
`assigned-other` completed на opus, `assigned-outside-quota` failed без квитка, `assigned-exhausted`
даёт квиток. Мутация M2 (К-05) это ловит.

(д) Порог 129: `EXHAUSTION_WAIT_MS = 300_000` (`:49`) не изменён. Hunk 129/215 в диффе — только
вынос `readRoster()` из `fallbackSelector` с тем же поведением (`catch → undefined`). Регрессы
129 (6/0) и 215 (15/0) — rc 0.

(е) Подгонки под фикстуры нет: grep `gpt-terra|stub129|M129|Child266|quota266|31561|stand266|Run the stand|sudi_kvota|glm-5|terra|sonnet`
по расширению — одно совпадение, комментарий `:311` («sonnet через task-glm»). Литералов клеток
и веток по имени клетки нет.

Реестр отсутствует или повреждён → маршрут открывается: это НЗ-6, С-1. Противоречия
инвариантам на конформном входе нет. Конформность frozen 266/1 требует разрешимой роли и
конфигурации.

## К-04 — роль

Норма-строка в `roles/orchestrator.md` дословно равна строке ПРОВОДКИ frozen 266/1 (К-НЗ-4,
`norm_check.py` rc 0). Производная `.omp/agents/orchestrator.md` соответствует генератору:
`npm run gen:harness -- --check` rc 0. `check_ceilings.sh` rc 0.

ПРОВОДКА (038): guard `fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh` существует и
подключён шагом `check:sudi-kvota-266-family-selftest` (`registry/ci-steps.tsv`). Шаг — `&&`-цепь:
`gen_ci_steps.sh --check`, shellcheck 0.11.0, `B266 --catalog`, `--sintaksis`, `check_context.sh`,
`check_context.sh --forward`. Замер `registry/ci-zamery.tsv` `150 150 0`; ci.yml — генерат
(`gen_ci_steps.sh --check` rc 0). Guard — барьер именно этого предмета. Поведенческая норма идёт
role-каналом. ПРОВОДКА-ЭНФОРСМЕНТ (runtime только на станции с omp) обоснован честно: CI без omp
дал бы NOT_IMPLEMENTED. Положительное свидетельство CI-шага на точном HEAD в моей копии недоступно
(remote нет), это не FAST-TRACK.

## К-05 — свои мутации ключевых ветвей (одноразовые клоны)

`git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mutN"` на OBJECT, патч `tmp/j/mk_mutations.py`;
батарея — из OBJECT, `--repo tmp/mutN --case …`.
- M1, `tmp/mut2`: `const aborted = context.abort();` → `const aborted: unknown = undefined;`
  (останов удалён, квиток остаётся).
  - `adversary/exhausted` → rc 1, RED `CHILD_RC,TRANSPORT_TRACE,MODEL_CHANGE_TRACE,YIELD_AFTER_REFUSAL`,
    trace `gpt-terra→glm→sonnet`, child completed.
  - `reviewer/exhausted` → rc 1, RED те же четыре, trace `opus→gpt-sol→glm`.
- M2, `tmp/mut3`: `JUDGE_ROLES[role] !== true` снят (квотный маршрут у всех ролей).
  - `architect/legacy-cascade` → rc 1, RED `CHILD_RC,TRANSPORT_TRACE,MODEL_CHANGE_TRACE,NAMED_REFUSAL`,
    квиток `role: architect`.
  - `implementer-glm/legacy-cascade` → rc 0, GREEN: у tier task-glm `autoFallback`/fallback sonnet,
    исчерпания всего набора нет. Это честный сосед, не непойманная мутация.

Обе ключевые ветви батарея ловит.

## К-06 — короткий и средний 429 на настоящем omp 18.18.8

Копии `tmp/mut` (OBJECT) и `tmp/mutbase` (OBJECT, но `fallback-route.ts` из `c02152200`). В копиях
probe/stub (`tmp/j/mk_short_probe*.py`) — режим `short`: первый turn-запрос модели получает 429 с
`retry-after-ms=$REV266_SHORT_MS`, следующий — ok. Наружу выведены сырой транспорт и ошибки JSONL
ребёнка. `REV266_OVERLAY=prod` оставляет production-блок `retry` без `maxRetries/fallbackOn` оверлея.

| short_ms | overlay | subject | case | rc | child | trace | receipts | child_errors |
|---|---|---|---|---|---|---|---|---|
| 2000 | battery/prod | mut, mutbase | short-last (terra quota, glm short) | 0 | completed | terra→glm | [] | только terra 429 |
| 2000 | battery/prod | mut, mutbase | short-primary | 0 | completed | terra | [] | [] |
| 2000 | battery/prod | mut, mutbase | short-assigned (glm) | 0 | completed | glm | [] | [] |
| 60000 | prod | mutbase, mut | short-last | 0 | completed | terra→glm | [] | только terra 429 |

В сыром транспорте два turn-запроса glm подряд (`glm short` ×2). sonnet в turn-трафике нет.
Короткий и средний 429 omp поглощает до `message_end`, расширение их не видит.

## К-07 — остатки adversary

- К-02 (константа вместо срока провайдера) — ОСТАТОК architect (Р-1). Production (б) честен.
- К-03 (`judgeSessions.delete`) — ОСТАТОК architect. Вред недостижим: id на сессию (в).
- К-04 (порог 129) — ОСТАТОК architect. Порог на OBJECT 300000.
- К-05 (`--sintaksis` из CI-команды) — ОСТАТОК architect. CI-шаг на OBJECT полный.

Ни один не показывает нарушения инварианта production на достижимом состоянии, поэтому не блок.

## К-08 — паразитная сложность (норма 050), по каждому новому артефакту

Пять ответов: (1) свойство контракта, (2) состояние и его явность, (3) сколько мест меняются вместе,
(4) глубина, (5) потребитель и повтор логики.
- `readRoster()`: (1) §Решение «тир — roles реестра УСТАНОВКИ»; (2) нет, возврат явный;
  (3) разбор JSON был в одном месте и остался в одном, вынесен; (4) 0 аргументов против чтения и
  разбора; (5) потребители `fallbackSelector` и `openJudgeSession`, повтора нет — ESSENTIAL.
- `JUDGE_ROLES`: (1) И1, ровно пять ролей; (2) константа; (3) списки в `pre_judge.sh:146` (без
  critic-sol, 172) и `zamok_predmeta.sh:269` (без arbiter) — другие замороженные определения, общий
  не подошёл бы; (4) —; (5) `openJudgeSession` — ESSENTIAL.
- `judgeSessions`/`JudgeSession`/`sessionKey`: (1) §Решение «Состояние исчерпания сессионное»,
  копии расширения у изолированного ребёнка; (2) процессная карта по id сессии — неявная, но в той
  же форме, что реестр 129; (3) один файл; (4) ключ — один id; (5) `refuseOnTierExhaustion` —
  ESSENTIAL (вытеснение — С-2).
- `openJudgeSession`, `refuseOnTierExhaustion`, два `api.on` (`:457-462`): (1) И1–И3; (2) явная запись
  в JSONL и `abort`; (3) один файл; (4) ctx/event против всей логики; (5) приёмка B266 — ESSENTIAL.
- `tierOfJudge` `:355-359` и `RETRY_AFTER_MS`: (1) свойство — роль→тир→fallback; (5) повторяет
  грамматику `fallbackSelector` `:113-120` и литерал `WAIT_MS_IN_ERROR` `:50`; (3) мест правки
  грамматики тира стало 2 вместо 1 — **ACCIDENTAL, БЛОК Б-1**.
- CI-строка, замер, ci.yml: (1) приёмочная строка «step check:sudi-kvota-266-family-selftest»;
  (2) нет; (3) ci.yml — генерат; (5) потребитель CI — ESSENTIAL.
- Норма-строка роли (две формы): (1) ПРОВОДКА role; (3) вторая форма — генерат — ESSENTIAL.

Б-1 — сырой вывод. Более простая форма в `tmp/mut4`: `tierOfJudge` через `fallbackSelector(tier)`
(`tmp/j/mk_simpler.py`) и `WAIT_MS_IN_ERROR` вместо `RETRY_AFTER_MS` (`tmp/j/mk_simpler2.py`).
Итог `git -C tmp/mut4 diff --stat` → `1 file changed, 4 insertions(+), 7 deletions(-)`.
- Шаг 1 (`tmp/j/run_simpler.sh`):
  - `B266 --repo tmp/mut4` → rc 0, `CELLS 38 FAILURES 0`;
  - `python3 …/fallback_subagent_129/battery.py --subject tmp/mut4` → rc 0, `cells=6 red=0`;
  - `red_otkaz_po_soderzhaniyu_215.sh --repo tmp/mut4` → rc 0, `KLETKI=15 KRASNYH=0`.
- Шаг 2 (`tmp/j/run_simpler2.sh`, обе правки): `B266 --repo tmp/mut4` → rc 0, `CELLS 38 FAILURES 0`;
  все пять `*/exhausted` GREEN с `retryAfterMs "31561000"`, `reset-unknown` GREEN с `"unknown"`.

`--model/--stabs/--catalog/--sintaksis` subject не читают (`reference.extension` — из pinned BASE +
`quota_guard.ts`), поэтому от формы production не зависят. Все три части нормы 050 (фрагмент,
отсутствующее свойство, более простая форма, проходящая те же строки) названы — блок.

## Наблюдение (вопрос владельцу, не находка)

Замороженная клетка `adversary/validation-then-quota` ожидает судью, который завершился `completed`
на sonnet: 400 на terra, затем 429 на glm. Код честно следует И4: 400 — не квота, и набор не
исчерпан по 429. Сама дорога суда на sonnet ловится только check_sud_model после расхода. Это
сценарий вне 266/1, не FAIL.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev266a` → rc 0, полный вывод:

```
reviewer	anthropic/claude-opus-5-5	allowed	Rev266a	ab96a847723562cf71a38f01e14b6f3365a97e8f
reviewer	anthropic/claude-opus-5-5	allowed	Rev266a	ab96a847723562cf71a38f01e14b6f3365a97e8f
```

Модель назначенная (claude-opus-5-5), ухода нет.

## Остаточные риски и предел результата

- 429 между поглощением omp (измерено до 60000 мс) и порогом 300000 не измерен. По коду omp при
  `fallbackOn=any` они уходят по цепи, тогда останов верен И2. Если в будущем omp начнёт ждать
  ту же модель на `message_end`-уровне, останов станет преждевременным; ловец — Р-1.
- Поведение orchestrator по норме (ожидание `retryAfterMs`/`unknown`) — cognitive-only, этим судом
  не исполнялось.
- CI-исполнение шага на точном HEAD не наблюдал: в копии нет remote и `gh`-доступа к прогону.
- Свои скрипты и логи — в `tmp/j/` (gitignored) этой копии: `run_all.sh`, `run_probes*.sh`,
  `run_simpler*.sh`, `mk_*.py`, `norm_check.py`, `omp_src.py`, `out/*.log`.
