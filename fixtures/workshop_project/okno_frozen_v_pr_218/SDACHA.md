# СДАЧА 218 impl-v2 — И3/И5, вариант Б (Architect218i)

OBJECT=32c6de8eac5689a710f6ed2a29c3901d0c54a10d.
Решение: консультант m3289, вариант Б; вход — Rev218b ESCALATE,
verdicts/review/contracts-218-impl-v2.md из origin/wip/218/reviewer.
Зона: только fixtures/workshop_project/okno_frozen_v_pr_218/.
Frozen-текст И3/И5, production, CI, registry и семья 228 не изменены.

## Обещание и существующее

И3 задаёт combined-дельту merge ко ВСЕМ родителям; И5 разрешает честную
пару «разрешённая собственная правка + обычный update-branch».
Б-1 сохраняется: собственный Y, меняющий registry/owner-overrides.tsv без
текстового разрешения ТОГО ЖЕ коммита, отвергается независимо от permit TSV.

Переиспользованы World/commit-tree, bare origin/ls-remote, публичные CLI,
Trace2, observe, штатная грамматика reference_razreshil и JSON-привязки.
Baseline и owner_baseline прежние; source.json дополнительно пинует b1_before.
Модель — reference, не правка scripts/* и не заявление о готовом production.

## Перевёрнутые и новые клетки

Исторический суффикс merge-denied означает отсутствие разрешения В MERGE,
а не нарушение в Y. X и Y разрешены; сообщение merge — обычное update-branch
без строки РАЗРЕШИЛ. Ожидание каждой клетки ниже теперь subject rc 0:

- frozen-history-registry-merge-denied-event
- frozen-history-registry-merge-denied-explicit
- charter-history-registry-merge-denied-event
- charter-history-registry-merge-denied-explicit
- charter-history-registry-merge-denied-cache
- charter-history-registry-merge-denied-explicit-cache

До субъекта настоящий Git удостоверяет двух родителей, второй = main,
пустую combined-дельту carrier, непустую main-relative дельту именно carrier
и отсутствие разрешения в merge. Non-PR на том же HEAD требует rc 0.
z38-registry-main-parent-merge-only возвращает main-relative суд и получает
rc 1 на честной паре; оба его адресных предъявления красные.

С-7 — новые frozen-carrier-ancestor-error и charter-carrier-ancestor-error.
Это отдельная разрешённая пара, включая разрешение В MERGE: intact rc 0
не зависит от ошибки Э-1. Только субъект получает git-обёртку: именно
merge-base --is-ancestor с main при поиске main-parent возвращает 128.
Маркер доказывает исполнение инъекции; отсутствие запроса — красное, не
пустое зелёное. Ожидание: subject rc 1 и самостоятельная строка
PR_WINDOW_HISTORY_UNREADABLE; прочий отказ не засчитывается. Без инъекции
тот же субъект на том же DAG обязан дать rc 0. Non-PR запускается без fault.

Reference сохраняет fail-closed чтение предковости родителей, но его результат
НЕ выбирает тип дельты: carrier всегда судится combined. z39 возвращает
прежнее поглощение rc 128; обе С-7 клетки ловят его по rc/именованной причине.
Ремонт production должен убрать main-relative ветвь, не превратить ошибку
чтения предковости в тихий combined-fallback или обход проверки С-7.

E1/E3/rename/transient denied по-прежнему требуют rc 1 с полной отдельной
FAIL-строкой carrier и SHA собственного неразрешённого коммита. Allowed/none
сохранены. z36/z37 больше не привязаны к честным merge-denied: вместо этих
связей предъявлены другие denied E1/E3 того же CLI. Обход main не расширен.

## Б-1 — красный на мутанте до и после

Исполняемый контроль: python3 fixtures/workshop_project/okno_frozen_v_pr_218/b1_control.py.
Он загружает ДО-клетки вместе с ДО-reference из отдельного клона точного
source.b1_before=OBJECT, а ПОСЛЕ — текущие клетки и reference. Это контроль
смены батареи/reference, НЕ заявление о починенном production на OBJECT.

В каждой фазе отдельно предъявлены E1-denied и E3-denied обоих CLI.
Честный reference обязан отказать именно по carrier (зелёная клетка).
Затем z36/z37 отключают только PR carrier-валидацию соответствующего CLI:
субъект ошибочно даёт rc 0, клетка краснеет по rc, причине и SHA carrier.
Синтаксис мутанта проверяется; любая зелёная мутантная клетка даёт отказ
контроля, а не теряется в агрегате.

```text
B1 phase=before honest_rc=0 mutant_rc=1 KLETKI=4 KRASNYE=4
B1 phase=after honest_rc=0 mutant_rc=1 KLETKI=4 KRASNYE=4
B1_CONTROL before_mutant_rc=1 after_mutant_rc=1
b1_control.py rc=0
```

Сырой вывод, включая обе трубы CLI и сохранённый non-PR: artifact://3305.
Существующие PR-only стабы валидации самого источника TSV также пойманы
на своих invalid-клетках; source-валидация не заменена carrier-контролем.

## Дельта

- Э-1 · канон/инструмент · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --model · 0 · 0
- С-7 · клетка · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --stabs · 0 · 0
- Б-1 · клетка · python3 fixtures/workshop_project/okno_frozen_v_pr_218/b1_control.py · 0 · 0

Э-1 закрыт каноном Git combined, без смены обязательства. С-7 требует
поведенческой клетки: статическая форма shell не доказывает эффект rc 128.
Б-1 требует живой мутации на denied-входе: один зелёный honest не различает
отключённую валидацию. Нового парсера формата, норм и предметов не добавлено.

## Двери

Команды выполнены последовательно с env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL
-u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL. TMPDIR/scratch — внутри копии.
Bash-валидатор: VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.

- production-красное · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo . · 1 · 1
- модель · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --model · 0 · 0
- стабы · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --stabs · 0 · 0
- каталог · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --catalog · 0 · 0
- синтаксис · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --sintaksis · 0 · 0
- контроль-Б1 · python3 fixtures/workshop_project/okno_frozen_v_pr_218/b1_control.py · 0 · 0

```text
--model rc=0: KLETKI=254 ZELENYE=254 KRASNYE=0
--stabs rc=0: STABY=43 SVJAZI=88 POIMANY=88 ZHIVYH=0
--catalog rc=0: CELLS=254 MUTATIONS=43 BINDINGS=88
--sintaksis rc=0: SYNTAX rc=0
--repo . rc=1: KLETKI=254 ZELENYE=228 KRASNYE=26
```

Финальный полный последовательный вывод всех пяти W-дверей: artifact://3306
(сводка выдачи фоновой команды — artifact://3316). Предыдущие промежуточные
прогоны не подменяют эти результаты. Non-PR push-клетки зелёные и в --repo,
и в --model (сверка rc/stdout/stderr с pinned production); контроль charter
на том же HEAD выполнен также перед каждой history-registry клеткой.

## Сверка базы и чисел

Было 252 клетки / 42 стаба / 86 связей; стало 254 / 43 / 88.
Каталог побайтно сверяет stabs.tsv с JSON и source.census с кодом.
Независимо: wc -l stabs.tsv = 89 (заголовок + 88 связей);
cut -f1 stabs.tsv | sort -u | wc -l = 44 (заголовок + 43 имени).

ВАЖНО ДЛЯ ПРИЁМКИ: назначенный OBJECT содержит production e60a0bf35,
а не исправление Б-1 9cf4677d3 (это следует и из прочитанного Rev218b).
Поэтому требование «на OBJECT красны ровно перевёрнутые/новые» не совпадает
с фактической базой. На точном OBJECT красны прежние 24 denied-клетки
E1/E3/rename/transient и две новые С-7; шесть перевёрнутых merge-denied
уже зелёные. Прежние 180 клеток зелёные. Ожидания denied не ослаблены ради
нужного числа красных; scripts/* из 9cf4677d3 в architect-ветку не внесены.
Обратный дефект main-relative доказан z38, обе его связи пойманы. Это
расхождение базы передано orchestrator, не объявлено выполненным условием.

git diff --exit-code OBJECT -- scripts contracts/218-okno-frozen-v-pr.md
дал rc 0 и пустой вывод. Изменения production и frozen-текста отсутствуют.

## Карта классов

- К-01 · чисто · вход: последовательные W-двери выше, production намеренно красен · - · -
- К-02 · чисто · вход: Rev218b, m3289 вариант Б, frozen И3/И5 · - · -
- К-03 · чисто · вход: прежние 180, non-PR byte-oracle, явная сверка OBJECT · - · -
- К-04 · чисто · вход: только назначенная семья, scripts/contract не меняются · - · -
- К-05 · чисто · вход: CLI rc и именованная причина С-7, список перевёрнутых клеток · - · -
- К-06 · чисто · вход: ошибки мира/якоря/синтаксиса остаются NOT_IMPLEMENTED · - · -
- К-07 · чисто · вход: --model, intact-контроль С-7, allowed/none · - · -
- К-08 · чисто · вход: --stabs и b1_control.py, honest перед каждым мутантом · - · -
- К-09 · чисто · вход: оба CLI; charter event/explicit/cache/explicit-cache · - · -
- К-10 · чисто · вход: самостоятельная строка причины С-7, FAIL carrier+SHA, состояние · - · -
- К-11 · чисто · вход: ожидания SHA/rc/причин в памяти до субъекта · - · -
- К-12 · чисто · вход: Git combined/plumbing, прежняя грамматика, JSON/TSV, shellcheck · - · -
- К-13 · н/п · вход: секретов нет, разрешения синтетические в одноразовых мирах · - · -
- К-14 · чисто · вход: merge-denied теперь honest rc 0; E1/E3 denied остались rc 1 · - · -
- К-15 · чисто · вход: --catalog и независимый пересчёт TSV согласованы · - · -
- К-16 · чисто · вход: прежняя доверенная среда, окно и источник TSV не расширены · - · -
- К-17 · н/п · вход: станционный guard, продуктовой модели 188 нет · - · -

## Граница и процесс

Полный зелёный production после implementer здесь не заявляется. Другие
семьи, pre_critic, precision/census/consumers/check_sdacha, CI и батарея 103
в этом вызове не запускались; новые судьи не вызывались. Orch-loop/peak/restart
не запускались. Push не выполнялся. С-1/С-5 остаются прежней границей combined,
ловец — first-parent main и предполёт 071; frozen-текст не расширен.

Процессное наблюдение: OBJECT fixtures и поздний production из соседней ветки
нельзя считать одной базой по имени предмета; иначе сдаточный лист обещает
ложный набор красных. Закрыто явной сверкой базы и неизменённых scripts;
общий А-NN журнал не меняется в контрактной ветке и вне назначенной зоны.
