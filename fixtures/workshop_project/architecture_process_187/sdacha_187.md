# СДАЧА 187/4 — опубликованное решение владельца для L3

Основание: task-187-v4-arch.md, R-0830/V-0391 от 09.12.2026.
Production не меняется: implementer реализует контракт после critic/freeze.
Существующее: workflow_probe строит собственные продукт/модель/bare origin;
make_task и freeze вызываются настоящими скриптами, Git не подменяется.
Новые данные и различающие привязки — owner_decision.py; прежние семьи
ARCH_CI, pin, Б-5 и сигнальные контроли сохранены.

## Двери

- context · fixtures/workshop_project/architecture_process_187/context.py · 0 · 0
- syntax · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --sintaksis · 0 · 0
- catalog · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --catalog · 0 · 0
- model · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --model · 0 · 0
- stabs · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --stabs · 0 · 0
- repo-before-v4 · bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo . · 1 · 1
- spec · bash scripts/check_spec_ready.sh . contracts/187-arhitektura-v-processe.md · 0 · 0
- grammar · bash scripts/check_provodka.sh --grammar . contracts/187-arhitektura-v-processe.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: восемь дверей этого листа, evidence.txt; предмет закоммичен перед передачей critic · - · -
- К-02 · чисто · вход: R-0830/V-0391, адресный v+1 после frozen/contracts/187/3; прочие обязанности сохранены · - · -
- К-03 · чисто · вход: check_charter commit-body канал переиспользован; закрытый реестр 228 и его читатель не расширяются · - · -
- К-04 · чисто · вход: только контракт 187 и его fixtures; context.json называет фактические frozen-зоны и роли с дефисом · - · -
- К-05 · чисто · вход: evidence.txt: ровно двенадцать RED новой семьи до реализации; все прежние клетки GREEN · - · -
- К-06 · чисто · вход: отсутствие origin/main/записи не является разрешением; приватные Git-миры, CLI-таймаут 45 секунд · - · -
- К-07 · чисто · вход: SPECS фиксирует rc и причины до вызова; честный результат и pin-оракул сняты до субъекта · - · -
- К-08 · чисто · вход: evidence.txt: STABS=147, FAILURES=0; все адресные стабы пойманы кодовыми привязками · - · -
- К-09 · чисто · вход: опубликованные и локальные commit-body записи, exact repo/subject/contract/model/snapshot/components, allow/revoke · - · -
- К-10 · чисто · вход: owner_decision.STABS: unconditional, substring, subject/edition/publication blind и честный сосед valid · - · -
- К-11 · чисто · вход: expected/reason — неизменяемые данные SPECS в памяти проверяющего, не журнал субъекта после вызова · - · -
- К-12 · чисто · вход: семь полей закрытого алфавита, literal equality, полный строковый якорь; Git — plumbing, Python — ast, bash — bash -n/shellcheck · - · -
- К-13 · н/п · секреты не добавляются, Git-сеть батареи — только собственные локальные bare origin · - · -
- К-14 · чисто · вход: valid/reused/equivalent-body/future-tags остаются зелёными на модели; L1/L2 и duplicate/unmapped/foreign-zone — отдельные регрессионные соседи · - · -
- К-15 · чисто · вход: catalog 157/147, модель 157/0/0, стабы 157/147/0, production 157/0/12; точное множество RED сверено recorder до записи evidence · - · -
- К-16 · чисто · вход: НЕ ЗАЩИЩАЕТ называет доверие издателю/origin/main; client send и runtime admission не разрешаются · - · -
- К-17 · н/п · архитектурная модель продукта, sourceCanon и реальный pin не меняются; снимок №21 — пример формата, не встроенное разрешение · - · -

## Дельта

Новый адресный v+1 по слову владельца, не исправительный круг critic.
Новых обязательств сверх L3 evidence нет. Привязки стабов — только код.

## Измерение

Все команды в evidence.txt исполнены ПОСЛЕДОВАТЕЛЬНО в env -i с отдельными
HOME/TMPDIR вне checkout, PATH=/usr/local/bin:/usr/bin:/bin, LANG=C.UTF-8,
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.
Воспроизведение и запись сырого stdout/stderr/rc: запуск acceptance.py в том же env.
Он дополнительно сравнивает множество RED с явно ожидаемым новым множеством.
Общий измеренный rc recorder — 0; ACCEPTANCE_FAILURES=[]; время 536.91 с.

Catalog: CELLS=157 STABS=147 DANGLING=[]. Модель: 157/0/0;
стабы: 157/147/0, живых 0; production до v4: 157/0/12.
Красны valid/reused/future-tags/equivalent-body/unmapped/foreign-zone в
ОБЕИХ публичных дверях task/freeze. Все старые клетки зелены; отрицательные
owner-случаи зелены уже до реализации (дверь честно отказывает ARCH_OWNER).
После implementer строка repo-before-v4 переводится в 0/0 по живому прогону,
а recorder остаётся историческим preimplementation-предъявлением.

Census: 222 последних frozen-блоба, 366 пересечений, MISSING=0.
source.json фиксирует их commit, а context.json — роли и пути обоих владельцев;
default context.py использует закреплённые commit, не будущие теги.
--write — явная актуализация census при проектировании следующей редакции.
Поведенческая батарея вообще не читает refs установки.

## Рефлексия процесса

Общий журнал А-* не меняется в wip (норма main-only и зона задания).
Замеченный процессный дефект: буквальное исполнение правила роли «после
команды дольше минуты — только wait» оставляет уже готовые независимые
документы без работы до окончания последовательной приёмки (536.91 с).
Источник — этот вызов; класс процедуры; остаток cognitive-only, передан
оркестратору этим листом для решения нормы, нумерация А-* не присваивалась.
