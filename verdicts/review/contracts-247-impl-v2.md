accept
OBJECT=9b4812ca404276c1ac22f715af781e8c03982ae6
СУД: repo=dev-harness; предмет=247; фаза=реализация v2; роль=reviewer; вызов=2 (узкий, v2); сессия=Reviewer247b; модель-план=audit→@opus (anthropic/claude-opus-5-5); модель-факт=anthropic/claude-opus-5-5; SHA=9b4812ca404276c1ac22f715af781e8c03982ae6; предыдущий=verdicts/review/contracts-247-impl-v1.md

## Итог

Блокирующих находок нет. После заморозки v2 production предмета не менялся. Строки v2 —
ровно ПОТРЕБИТЕЛЬ `scripts/check_spec_ready.sh` и census-замер. Оба правдивы и проверены моей
мерой. Все шесть команд батареи и четыре гейта на OBJECT дают rc 0. Остаток К-08 адверсария — это
пробел теста при честном production: ОСТАТОК architect (Р-1), а не FAIL. Находки — в
`.review/2026-12-12-2472.md` (status: ready).

Это узкий повтор по `roles/critic.md §Быстрый-процесс`: неизменяемый кандидат OBJECT, новый риск —
только дельта контракта v2. Полный исследовательский повтор (мутанты v1) не требуется и не
выполнялся.

Среда: собственная копия `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/td86e76937/m`,
ветка `wip/247/reviewer` от OBJECT. `TMPDIR=/tmp/dev-harness-verify/rev247b/t`,
`PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.
Прогоны шли последовательно, соло. Локальные теги `frozen/contracts/247/{1,2}` были lightweight;
я выровнял их с origin (`git fetch --force` в своей копии). Теперь это annotated
`d5a55790b → 43ec934b8`, как в `registry/contracts.tsv`.

## 1. Область правки

- `git diff --stat 7bfe434d4c616de20d68341f86036cb377cd9921 9b4812ca404276c1ac22f715af781e8c03982ae6 -- scripts/done_contract.sh scripts/check_spec_ready.sh scripts/check_consumers.sh fixtures/workshop_project/done_metki_247 contracts/247-done-nechislovye-metki-vyzova.md registry/karta-exceptions.json`
  → rc 0, `contracts/247-done-nechislovye-metki-vyzova.md | 3 +++`. Это единственный файл.
- `git diff 7bfe434d4 9b4812ca4 -- contracts/247-…md` → rc 0. Добавлены ровно строки
  `ПОТРЕБИТЕЛЬ scripts/check_spec_ready.sh: bash scripts/check_spec_ready.sh . contracts/247-done-nechislovye-metki-vyzova.md`,
  ``замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv`` и пустая
  строка (+3/−0). Инварианты, ЗАЩИЩАЕТ/НЕ ЗАЩИЩАЕТ, критерии, зоны и ПРОВОДКА не тронуты. Форма
  совпадает с 248 v2 (`contracts/248-…md:59-60`).
- Census правдив, это моя мера: `cat scripts/consumers.d/*.tsv | wc -l` → `6`; `ls scripts/consumers.d/`
  → 6 файлов, среди них `done_contract.sh__check_spec_ready_sh.tsv` = `scripts/done_contract.sh<TAB>scripts/check_spec_ready.sh`.
- Коммит v2: `git log --format='%H %an <%ae>%n%B' -1 6360acb9c` → автор
  `architect <architect@dev-harness.local>`. Тело несёт строку `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: contracts/247-… v2:
  добавить строки ПОТРЕБИТЕЛЬ … и census-замер …; смысл и критерии контракта не меняются`.
  `git show --stat 6360acb9c` — 1 файл, +3. Аннотация тега `frozen/contracts/247/2` (tagger
  orchestrator) несёт ту же строку РАЗРЕШИЛ-ВЛАДЕЛЕЦ.
- Прочая дельта `7bfe434d4..9b4812ca4` (29 файлов): носители 251/252/248, их вердикты,
  CI-генерация и `registry/contracts.tsv` (REPLACE строки 247 → `d5a55790b`). Всё это вне файлов
  247. Зависимостей двери на изменённые `scripts/lib_klass_nahodki.py` и
  `scripts/merge_architecture_pr.sh` нет: grep по `done_contract.sh`, `check_spec_ready.sh`,
  `check_consumers.sh` и семье `done_metki_247` → 0 совпадений.

## 2. Сырой вывод (моя мера, дословно итоговые строки; клетки — все GREEN)

`B` = `bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh`.

| Команда | rc | Вывод |
|---|---|---|
| `B --repo .` | 0 | 24 строки `REPO <клетка> GREEN RAW_RC …`; hit-review/hit-adversary/numeric-*/hotfix-kept-adversary RAW_RC 0, остальные RAW_RC 1; `KLETKI 24 KRASNYH 0` |
| `B --model` | 0 | 24× `MODEL … GREEN`; `KLETKI 24 KRASNYH 0` |
| `B --stabs` | 0 | 24× `CONTROL … GREEN`; 10 связей RED (`no-registry-lookup` на hit-review и hit-adversary RAW_RC 1 `done: VERDICT_ROUND_CONFLICT: …`; `prefix-match`, `case-insensitive`, `worktree-registry`, `subject-registry`, `call-mismatch-allowed`, `plain-covered`, `duplicate-allowed`, `duplicate-key-allowed` — RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0); `STABY 9 SVJAZI 10 ZHIVYH 0` |
| `B --catalog` | 0 | `KLETKI 24 STABY 9 SVJAZI 10` + перечень 24 клеток |
| `B --sintaksis` | 0 | `SINTAKSIS 12 SHELLCHECK 2` |
| `python3 -B fixtures/workshop_project/done_metki_247/context.py --snapshot` | 0 | `SNAPSHOT_OWNERS 135 BLOBS 135 OVERLAPS 328 DECLARED 328 MISSING 0 EXTRA 0` |
| `bash scripts/check_consumers.sh . contracts/247-done-nechislovye-metki-vyzova.md` | 0 | (пусто) |
| `bash scripts/check_spec_ready.sh . contracts/247-done-nechislovye-metki-vyzova.md` | 0 | `OK` |
| `bash scripts/check_provodka.sh --grammar . contracts/247-…md` | 0 | (пусто) |
| `bash scripts/check_provodka.sh . contracts/247-…md` (как зовёт дверь) | 0 | (пусто) |
| `bash scripts/check_threat_model.sh . contracts/247-…md` | 0 | `модель угроз: секция валидна (ЗАЩИЩАЕТ 5 буллет(ов), НЕ ЗАЩИЩАЕТ 7 буллет(ов))` |
| `bash scripts/gen_ci_steps.sh --check` | 0 | (пусто) |
| `bash scripts/pre_judge.sh setup --repo "$PWD" --object 9b4812ca4… --subject 247 --role reviewer` | 0 | `OBJECT=9b4812ca4…`, `JUDGE_BRANCH=wip/247/reviewer` |

Мои счёты совпали с заявленными: 24/0, 9 стабов, 10 связей, ZHIVYH 0, 12/2, census 6. Это
совпадает с адверсарием v2 и reviewer v1.

### Красное для строк v2 (своя мера, другой командой)

На текущем HEAD `check_consumers.sh` зелёный при обоих текстах контракта. Причина: окно
`frozen/contracts/247/2`..HEAD не трогает писателя `scripts/done_contract.sh`. Поэтому нужность строк
я доказал в одноразовом клоне `/tmp/dev-harness-verify/rev247b/cons` на 48c40b1f3 (до v2; тег 247/2
и origin сняты, окно — от 247/1):
- текст v1 → rc 1: `потребители 116: писатель scripts/done_contract.sh изменён, потребитель scripts/check_spec_ready.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы`;
- текст v2 (OBJECT) → rc 0.

Строки v2 — ровно то, чего требовал гейт 116, и ничего больше.

## 3. Неподгонка проверок

- `git log 7bfe434d4..9b4812ca4 -- fixtures/workshop_project/done_metki_247 scripts/done_contract.sh scripts/check_consumers.sh scripts/check_spec_ready.sh registry/karta-exceptions{,.schema}.json scripts/karta_registry.py scripts/consumers.d`
  → 0 коммитов. Ни батарея, ни production, ни census после accept v1 не менялись.
- `git log -- fixtures/workshop_project/done_metki_247` → все 6 коммитов от `architect`. Реализация
  (`2a83a2a4e`) — `implementer`. Автор реализации проверки не правил.
- Остаток К-08 честен: это не производственный дефект, а «зелёная мутация». Production
  `scripts/done_contract.sh:163` вызывает schema-проверку до выборки (`:164`), неудача ведёт к
  `return 0` без строк реестра (fail-closed). Моя мера — прямой прогон production-схемы через
  `validate_std.sh json` (команда и сырой вывод — в `.review/2026-12-12-2472.md`, Р-1):
  `alien` rc 1, `call-slash` (`call="3/9"`) rc 1, `no-owner` rc 1, live/control rc 0.
  Для `call="3/9"` схема — единственный барьер: регулярное выражение двери `^([1-9][0-9]*)(/…)?$`
  принимает `3/9`. Пробел — у батареи (ни одна из 24 клеток не адресует схемное свойство), а
  production честен. По `judges.policy.testFinding=residual` это ОСТАТОК architect, не блок.

## 4. Done-гейт после этого accept (сверено с `scripts/done_contract.sh`)

- Выбор свежего (`_select_round_verdict`, `:182-405`). Имя `contracts-247-impl-v2.md` подпадает
  под правило `-v([1-9][0-9]*)…\.md$` (plain) `config/done_forms.json`. СУД `фаза=реализация v2` →
  поколение 2, `вызов=2 (…)` → call 2. Ключ 2·10⁹+2 больше, чем у v1 (1·10⁹+1), и свежим
  выбирается этот файл. Первая строка `accept`.
- (а) `:906-959`. vmax = 2, F = `43ec934b8`. Коммит этого вердикта — потомок OBJECT, а OBJECT —
  потомок F (`git log 7bfe434d4..9b4812ca4` содержит `43ec934b8`). F ≠ CID, значит проверяется F ⊆
  OBJECT, и она выполняется. Accept v1 эту проверку не проходил: adversary v2 записал
  `merge-base --is-ancestor F <CID v1>` rc 1.
- (в) `:1140-1206`. Класс риска в замороженном тексте — `рисковый`. Свежий вердикт адверсария —
  `verdicts/adversary/contracts-247-impl-v2.md` (accept, OBJECT тот же `9b4812ca4…`). Объекты
  равны, перенос 248 не нужен.
- Критика дверь не читает. 187а ARCH_REVIEW/ARCH_CI: `harness.project.json` несёт `hooks: null`
  `[INFERENCE: arch187_scope вне режима → шаг не вооружён]`. Строку СВЕРКА-АРХИТЕКТУРЫ ниже
  я всё равно поставил.
- Итог: после доставки этого accept и accept адверсария v2 в main судейское у двери закрыто.
  Остальные условия не судейские — см. «Чего недостаёт для done».

## ОСТАТОК контракта (192; НЕ ЗАЩИЩАЕТ, ловец reviewer)

Дельта этого вызова — только две строки контракта. Ни одна строка НЕ ЗАЩИЩАЕТ ею не задета.
- ОСТАТОК: НЗ-2 (согласованная ложь суда / удаление позднего вердикта) — не укусил. Дельта
  `pre_judge`/замок/`_select_round_verdict` пуста.
- ОСТАТОК: НЗ-4 (компрометация Git/PATH/установки) — не укусил. Новых env-входов и команд нет.
- ОСТАТОК: НЗ-6 (миграция записей 231 / историческая ложность call) — не укусил. Дельта
  `registry/karta-exceptions.json` пуста. `jq '.exceptions | length'` → 8, как на 7bfe434d4.
  Историческую истинность меток я не проверял (вне досягаемости, см. v1).
- ОСТАТОК: НЗ-7 (раздельная ref-политика done_forms/HEAD против реестра/origin/main) — не укусил.
  Источники и обновление установки в дельте не менялись. `origin/main` этой копии = OBJECT.

## ПРОВОДКА (038)

`guard=fixtures/workshop_project/done_metki_247/red_done_metki_247.sh` существует и подключён шагом
`check:done-metki-247-family-selftest` (`registry/ci-steps.tsv`, lane l4 генерируемого блока;
`gen_ci_steps.sh --check` rc 0). Это барьер именно предмета 247: 24 клетки и 10 связей стабов.
ПРОВОДКА-ЭНФОРСМЕНТ не менялась. Обоснование чистого энфорсмента в v1 принято и остаётся в силе.

## Паразитная сложность (050)

Единственный новый артефакт — две строки контракта (ПОТРЕБИТЕЛЬ + замер):
(1) свойство — гейт потребителей 116 (`check_consumers.sh`, п3/п1-b) для писателя
`scripts/done_contract.sh` с зарегистрированным потребителем `check_spec_ready.sh`;
(2) состояния не вводят, видны в тексте контракта и исполняются гейтом;
(3) при следующей правке того же свойства меняется 1 файл (контракт), число не выросло;
(4) интерфейса нет, это данные для существующего гейта;
(5) потребители — `check_consumers.sh` в двери done (`:887-902`). Грамматика та же, что у 248 v2,
не дублирует логику дерева.
Более простой формы, проходящей гейт, нет: без строк гейт красный (см. §2). ESSENTIAL.

СВЕРКА-СТАНДАРТОВ: н/п — станционный `AGENTS.md` не объявляет `docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` (glob: обоих файлов нет); дельта production пуста.
СВЕРКА-АРХИТЕКТУРЫ: н/п — контракт: «АРХИТЕКТУРА: н/п — станционная дверь, продуктовая модель 188 не объявлена»; размещение, зависимости, писатели, операции не менялись (дельта production пуста); `bindings.json` не затронут; долг не расширен; уровень diff модели — н/п.
Режим проекта (996): `harness.project.json` → `repoId: dev-harness`, `sourceCanon: null` — gate сверки с источниками н/п.
Мобильный экран: н/п.

## Находки

БЛОК: нет. Полный список с чекбоксами — `.review/2026-12-12-2472.md`:
- Р-1 (= К-08), ОСТАТОК, ловец architect: батарея не краснит снятие JSON Schema. Production честен,
  моя мера — выше.
- Р-2, Р-3 (ОСТАТОК, architect) и С-1, С-2 (СОВЕТ) из v1 перенесены без изменений: код тот же. В
  этом вызове не перемерялись.
- Наблюдение без класса: на текущем HEAD гейт потребителей 247 зелёный вакуумно (окно v2 не
  трогает писателя). Это штатная семантика 116/195.

## НЕпроверено (NOT_RUN)

- Живой `scripts/done_contract.sh` на предмет 247. Dry-run у двери нет, успех ставит тег done.
  Выполнение условий сверено чтением кода и историей (§4).
- Мутанты v1 (Р-2 prefix, Р-3 karta-mapless, no-schema через полную дверь) не перезапускались.
  Production тот же. Схемное свойство я перемерил прямым прогоном `validate_std.sh`.
- CI-прогон шага 247 на GitHub для OBJECT.
- Регрессы соседних семей (224/231/236/248/232 и др.): дельта по их файлам вне 247, здесь не судится.
- Живой done 231 проекта Complior-back (вне копии).

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Reviewer247b` → rc 0, полный вывод:

```text
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer247b	9b4812ca404276c1ac22f715af781e8c03982ae6
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer247b	9b4812ca404276c1ac22f715af781e8c03982ae6
```

План по `config/agent_models.json`: `roles.reviewer = audit`, `tiers.audit.model = @opus` →
`models.opus = anthropic/claude-opus-5-5`. Факт совпадает.

## Чего недостаёт для done

1. Доставить в main этот вердикт (`wip/247/reviewer`) и вердикт адверсария v2
   (`origin/wip/247/adversary` `13aa244e1`). Без файла адверсария v2 на HEAD свежим будет accept v1
   на другом OBJECT. Дверь откажет по (в): объект адверсария ≠ объект ревьюера.
2. Не судейские условия двери на HEAD линии поставки: контракт закоммичен; ПРОВОДКА rc 0 и
   потребители 116 rc 0 (на OBJECT оба 0); ПРОДУКТ: станция → OBJECT локален; тегов
   `done/contracts/247/*` нет (`git ls-remote` пуст) → v = 1, строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в причине
   не нужна.
3. Остаток Р-1 (К-08), а также Р-2 и Р-3 — в очередь architect. Done они не блокируют.
