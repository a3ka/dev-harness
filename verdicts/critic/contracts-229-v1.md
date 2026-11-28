accept
OBJECT=4df68f2fddccb181f2071555d9dc58cf5ad63bfa
СУД: repo=dev-harness; предмет=229; фаза=контракт; роль=critic; вызов=4 (узкая дельта, санкция владельца R-0184, SANKCIJA консультанта m2832); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit229d; модель-факт=openai-codex/gpt-6.1-terra; автор Architect229e — openai-codex/gpt-6.1-sol; предыдущий=archive/229/critic-v3-fail-8bfb1ff6b5; исключение=адресная санкция вызова 4.

Фактические модели и разные сессии: `bash scripts/models_actual.sh --bind --session Crit229d` и `--session Architect229e`, обе rc 0, allowed. Суд ограничен снятием 154 по R-0152, собственными START/RELEASE Г-3, предупреждением и арбитром Г-4 и непосредственно зависимым регрессом; неизменённые поверхности повторно не исследовались. Pre_critic по этому OBJECT уже выполнен ведущей, по заданию не повторялся.

Блок вызова 3 К-03 закрыт не совместимостью двух моделей, а полномочным снятием обязательства 154: задание прямо указывает R-0152; contracts/229-g1-g9-judges-policy.md:36-37 и SDACHA.md фиксируют замену 154 на собственный счёт 229. Frozen 154 не переписывается. `fixtures/workshop_project/judges_policy_229/context.py`, rc 0: `FROZEN 204 BLOBS 204 OVERLAPS 150 MISSING 0`. Это census, не доказательство совместимости с отменённой нормой.

Новый Г-4 — именно предупреждение, запись и обращение к арбитру, а не замаскированный отказ; прежние ограничения OBJECT/SANKCIJA остаются независимыми. Само исполнение вызова арбитра заявлено cognitive-only и отдельно предусмотрено живой rollout-приёмкой; отсутствие модельного вызова в CLI не выдаётся за его выполнение. Проверка freeze здесь — accounting-шов, не полный freeze/accept. Н-39: связи стабов определяет код architect, контракт несёт инварианты и rc-команды.

## Карта классов

К-01: без изменений с вызова 3
К-02: без изменений с вызова 3
К-03: чисто — R-0152 в задании, contracts/229-g1-g9-judges-policy.md:36-37; context.py rc 0
К-04: без изменений с вызова 3
К-05: без изменений с вызова 3
К-06: без изменений с вызова 3
К-07: чисто — own229-retries-interruption, own229-retries-environment, own229-warning-journal rc 0
К-08: чисто — независимая мутация записи freeze поймана own229-warning-journal
К-09: без изменений с вызова 3
К-10: чисто — own229-warning-journal проверяет точные диагностику и запись, START и неизменность истории
К-11: чисто — own_cells.py снимает исходные байты до вызова, ожидаемая запись задаётся отдельно
К-12: без изменений с вызова 3
К-13: без изменений с вызова 3
К-14: чисто — phase-critic-stop-below различает отсутствие предупреждения ниже предела
К-15: чисто — каталог испытания вывел 136 клеток, 39 стабов, 52 связи
К-16: без изменений с вызова 3
К-17: без изменений с вызова 3

## Прогоны дельты

При TMPDIR внутри собственной копии, `W=bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh`:
```
W --model --case own229-retries-interruption  # rc 0
KLETKI 136 STABY 39 SVJAZI 52
OWN229 obryv_bez_verdikta third START rc 0; next rc 1; unchanged journal
own229-retries-interruption ok
KLETKI 1 KRASNYH 0
W --model --case own229-retries-environment  # rc 0
KLETKI 136 STABY 39 SVJAZI 52
OWN229 blok_sredy third START rc 0; next rc 1; unchanged journal
own229-retries-environment ok
KLETKI 1 KRASNYH 0
W --model --case own229-warning-journal  # rc 0
KLETKI 136 STABY 39 SVJAZI 52
OWN229 G4 spawn rc 0 warning + own START
OWN229 G4 freeze rc 0 same journal warning; no START
own229-warning-journal ok
KLETKI 1 KRASNYH 0
```
`W --stabs`, rc 0: честный контроль `KLETKI 136 KRASNYH 0`; результат `STABY 39 SVJAZI 52 ZHIVYH 0`. В частности `retry-without-start` красен на обоих retry-кейсах, `g4-no-account` и `g4-no-arbiter` — на own229-warning-journal, `g4-freeze-skips-open` — на own229-warning-journal. `bash scripts/check_verdict_karta.sh "$PWD" verdicts/critic/contracts-229-v1.md`, rc 0: `КАРТА: 17/17 зелёный`.

## Независимая мутация

В одноразовой подкопии изменена существующая операция записи предупреждения: запись выполняется только на spawn, не на freeze. Честный вход — поддерживаемый собственный журнал после содержательного вызова и последующего accounting freeze. `W --repo <подкопия>/target/fixtures/workshop_project/judges_policy_229/model --case own229-warning-journal` rc 1; сырой вывод:
```
KLETKI 136 STABY 39 SVJAZI 52
OWN229 G4 spawn rc 0 warning + own START
own229-warning-journal KRASNO G4_WARNING_RECORD []
KLETKI 1 KRASNYH 1
```
Первая проба `--model` и затем `--repo` при изменении самого носителя дали rc 2 `NOT_IMPLEMENTED: CARRIER_CHANGED model/scripts/judges_policy.py`; это отказ целостности, не поимка. Поэтому мутант перемещён в отдельный target, а носитель восстановлен. Дополнительно изменение `>` на `>=` поймано phase-critic-stop-below с `PHASE_SPURIOUS_WARNING`, rc 1; эта же мутация уже заявлена как стаб `phase-off-by-one`. Одноразовая подкопия удалена.
