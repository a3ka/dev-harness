# СДАЧА 187/4 — ремонт v4 после FAIL Crit187a (R-0833)

Основание: task-187-repair-arch.md; FAIL Crit187a (вызов 1/2, три блока К-01/К-03+К-05/
К-08+К-09); R-0830/V-0391 от 09.12.2026. Production не меняется: implementer реализует
контракт после critic/freeze. Существующее: workflow_probe строит собственные
продукт/модель/bare origin; make_task и freeze вызываются настоящими скриптами, Git не
подменяется. Данные и различающие привязки owner-семьи — owner_decision.py; прежние семьи
ARCH_CI, pin, Б-5 и сигнальные контроли сохранены. Ремонт: клетки owner-{task,freeze}-
{merge-record,no-refs} и стабы owner-firstparent-blind/owner-norefs-green (привязка по коду
authorized/setup, не проза); восстановлены ДОСЛОВНО пункты критерия frozen/187/3 о зелёности
батареи 170 и готовности черновика; бюджет листа вынесен в штатные швы 193.

ПРЕДЫДУНИЙ ВЕРДИКТ: verdicts/critic/contracts-187-v4.md

## Двери

- context · fixtures/workshop_project/architecture_process_187/context.py · 0 · 0
- syntax · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --sintaksis · 0 · 0
- catalog · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --catalog · 0 · 0
- model · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --model · 0 · 0
- stabs · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --stabs · 0 · 0
- repo-before-v4 · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo . · 1 · 1
- spec · bash scripts/check_spec_ready.sh . contracts/187-arhitektura-v-processe.md · 0 · 0
- grammar · bash scripts/check_provodka.sh --grammar . contracts/187-arhitektura-v-processe.md · 0 · 0
- wiring · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --wiring . · 0 · 0
- gen-ci · bash scripts/gen_ci_steps.sh --check · 0 · 0
- provodka · bash scripts/check_provodka.sh . contracts/187-arhitektura-v-processe.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: одиннадцать дверей этого листа плюс дельта; швы листа объявлены (SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=2700), дверь repo-before-v4 укладывается в шов · - · -
- К-02 · чисто · вход: R-0830/V-0391, адресный v+1 после frozen/contracts/187/3; R-0833 — ремонт дефектов судьи вне лимита кругов; прочие обязанности сохранены · - · -
- К-03 · чисто · вход: пункт критерия о зелёности батареи 170 восстановлен ДОСЛОВНО (обе команды); дельта К-03 прогоняет red_arch_component_170.sh --model · - · -
- К-04 · чисто · вход: только контракт 187 и его fixtures; context.json называет фактические frozen-зоны и роли с дефисом · - · -
- К-05 · чисто · вход: восстановленный пункт несёт команду готовности; дельта К-05 прогоняет red_arch_component_170.sh --repo . · - · -
- К-06 · чисто · вход: отсутствие origin/main/refs не является разрешением и не является исключением читателя; приватные Git-миры, CLI-таймаут 45 секунд · - · -
- К-07 · чисто · вход: SPECS фиксирует rc и причины до вызова; честный результат и pin-оракул сняты до субъекта · - · -
- К-08 · чисто · вход: evidence.txt: STABS=151, FAILURES=0; стабы owner-firstparent-blind/owner-norefs-green пойманы кодовыми привязками merge/no-refs клеток · - · -
- К-09 · чисто · вход: опубликованные first-parent записи и записи только на merge-ветке, недоступные refs, exact repo/subject/contract/model/snapshot/components, allow/revoke · - · -
- К-10 · чисто · вход: owner_decision.STABS: unconditional, substring, subject/edition/publication/firstparent/norefs blind и честные соседи valid/merge-record/no-refs · - · -
- К-11 · чисто · вход: expected/reason — неизменяемые данные SPECS в памяти проверяющего, не журнал субъекта после вызова · - · -
- К-12 · чисто · вход: семь полей закрытого алфавита, literal equality, полный строковый якорь; Git — plumbing, Python — ast, bash — bash -n/shellcheck · - · -
- К-13 · н/п · секреты не добавляются, Git-сеть батареи — только собственные локальные bare origin · - · -
- К-14 · чисто · вход: valid/reused/equivalent-body/future-tags и merge-record/no-refs отказы зелены на модели; L1/L2 и duplicate/unmapped/foreign-zone — отдельные регрессионные соседи · - · -
- К-15 · чисто · вход: catalog 161/151, модель 161/0/0, стабы 161/151/0, production 161/0/12; точное множество RED сверено recorder до записи evidence · - · -
- К-16 · чисто · вход: НЕ ЗАЩИЩАЕТ называет доверие издателю/origin/main; client send и runtime admission не разрешаются · - · -
- К-17 · н/п · архитектурная модель продукта, sourceCanon и реальный pin не меняются; снимок №21 — пример формата, не встроенное разрешение · - · -

## Дельта

- К-01 · канон/инструмент · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo . · 1 · 1
- К-03 · канон/инструмент · bash fixtures/workshop_project/arch_component_170/red_arch_component_170.sh --model · 0 · 0
- К-05 · канон/инструмент · bash fixtures/workshop_project/arch_component_170/red_arch_component_170.sh --repo . · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --stabs · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --model · 0 · 0

## Измерение

Все команды в evidence.txt исполнены ПОСЛЕДОВАТЕЛЬНО в env -i с отдельными
HOME/TMPDIR вне checkout, PATH из станции, LANG=C.UTF-8,
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.
Воспроизведение и запись сырого stdout/stderr/rc: запуск acceptance.py в том же env.
Он дополнительно сравнивает множество RED с явно ожидаемым новым множеством.

Швы листа (193 И3, closure К-01 Crit187a): дверь repo-before-v4 занимает больше
умолчания 300 с (соло-замер Crit187a: 8m22s; acceptance выше — фактическое время в
evidence.txt), поэтому лист заявляет и исполняется под
SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700:
`SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh . contracts/187-arhitektura-v-processe.md --run` → rc 0, 1416.27 с, «лист зелёный (двери=11 карта=17/17 дельта=5)».
Та же среда для восстановленной двери черновика:
`SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/pre_critic.sh contracts/187-arhitektura-v-processe.md` → rc 0, 2714.65 с, «КРИТИК: дверь зелёная» (нога сдаточного листа исполняет этот лист целиком).
Красны valid/reused/future-tags/equivalent-body/unmapped/foreign-zone в
ОБЕИХ публичных дверях task/freeze (прежние двенадцать; добавленные
merge-record/no-refs клетки ожидают тот же отказ ARCH_OWNER, который дверь
v3 уже честно даёт, — на production зелены). Все старые клетки зелены.
После implementer строка repo-before-v4 переводится в 0/0 по живому прогону,
а recorder остаётся историческим preimplementation-предъявлением.

Census: 222 последних frozen-блоба, 366 пересечений, MISSING=0.
source.json фиксирует их commit, а context.json — роли и пути обоих владельцев;
default context.py использует закреплённые commit, не будущие теги.
--write — явная актуализация census при проектировании следующей редакции.
Поведенческая батарея вообще не читает refs установки.

## Рефлексия процесса

Общий журнал А-* не меняется в wip (норма main-only и зона задания).
Ремонтный круг не расширял предмет: три блока закрыты клетками/дословным
восстановлением/швом, совет — graceful-веткой модели и клетками no-refs.
