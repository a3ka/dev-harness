# Сдача 179 — конечный preservation-canon по R-0528

База: 7814f732a0f1a8d8eb67f2dae2ec44018ff1e36a; объект предыдущего суда: 095cf170bb492a9d110503434103e7f6e70d11f0. Арбитраж: origin/wip/179/arbiter:verdicts/arbitration/contracts-179-b1.md. Это v+1 текста незамороженного 179, не правка frozen055. Production, CI и роли не меняются. Отрицательные --baseline-ряды остаются на закреплённом снимке после реализации; модель не выдаётся за продуктовую приёмку.

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-179-v1-vyzov2.md

## Двери

- runner-before · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --baseline --runner · 1 · 1
- runner-model · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --model --runner · 0 · 0
- runner-pack-canon-stabs · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --stabs · 0 · 0
- arbitration-replays · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --preservation-replay · 0 · 0
- pack-before-clean · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --baseline --pack --world clean · 1 · 1
- pack-before-judge · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --baseline --pack --world judge · 1 · 1
- pack-model-clean · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --model --pack --world clean · 0 · 0
- pack-model-judge · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --model --pack --world judge · 0 · 0
- future-tags · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --history-selftest · 0 · 0
- спецификация · bash scripts/check_spec_ready.sh . contracts/179-chestnaya-batareya-055.md · 0 · 0
- грамматика-проводки · bash scripts/check_provodka.sh --grammar . contracts/179-chestnaya-batareya-055.md · 0 · 0
- precision · bash scripts/check_precision_gate.sh . contracts/179-chestnaya-batareya-055.md · 0 · 0
- потребители · bash scripts/check_consumers.sh . contracts/179-chestnaya-batareya-055.md · 0 · 0
- пре-критик-форма · bash scripts/pre_critic.sh --repo . contracts/179-chestnaya-batareya-055.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: Двери; настоящий check_sdacha --run проверяет форму и фактические rc; внешний pre_critic с живым --sostojanie остаётся отдельной обязательной дверью перед critic · - · -
- К-02 · чисто · вход: R-0445/V-0036 и R-0528; арбитраж contracts-179-b1 прочитан целиком; конечный канон плюс поведение, не новый продуктовый предмет · - · -
- К-03 · чисто · вход: frozen/contracts/055/1 и BASE; защищён весь остаток актуальных 13 check/13 diff/17 h, W3/P6/экспорты/входы/стабы; адресные мутации каждой операции и helpers в --stabs · - · -
- К-04 · чисто · вход: ЗОНА и ПЕРЕСЕЧЕНИЕ; только контракт и собственная семья architect; production и CI имеют прежних исполнителей · - · -
- К-05 · чисто · вход: команды приёмки --pack clean/judge теперь включают именованный preservation-отказ до исполнения; --preservation-replay проверяет все четыре исходных обхода, --stabs системный класс · - · -
- К-06 · чисто · вход: snapshot/load/require/terminal handler: отсутствующий инструмент/закреплённый объект/корень и таймаут дают rc 2 NOT_IMPLEMENTED, несовпадение защищённого кода даёт rc 1 PRESERVATION_MISMATCH · - · -
- К-07 · чисто · вход: честная модель BASE плюс конечные packaging-преобразования; настоящие Bash/git/jq/sha256sum; прежний полный цикл с 26 возвратами не заменён статикой · - · -
- К-08 · чисто · вход: canon_stabs.OPERATIONS/DEPENDENCIES/REPLAYS; по каждой существующей операции собственная мутация; неполный P6, неточный экспорт и ослабление rc из арбитража дают только preservation-отказ · - · -
- К-09 · чисто · вход: оба world, внутренний TMPDIR ниже dev-harness-sessions, две формы mktemp, отрицательная дев-зона ниже своего base; конечная позиционная грамматика вместо обещания произвольной эквивалентности Bash · - · -
- К-10 · чисто · вход: прежние --stabs foreign-parent/foreign-template исполняют живой descriptor-свидетель без статического short-circuit; оба честных TMPDIR-соседа остаются зелёными · - · -
- К-11 · чисто · вход: preservation.snapshot читает только закреплённый Git-объект доверенной копии проверяющего, не --repo кандидата; байтовый шаблон и ожидания в памяти до субъекта; SCM_RIGHTS и /proc/self/fd для настоящего WORK сохранены · - · -
- К-12 · чисто · вход: канон — стандартный re.fullmatch над escaped BASE и конечными литеральными альтернативами, не парсер Bash; shell исполняет Bash; stdout и rc сверяются структурно · - · -
- К-13 · н/п · живые секреты не читаются; тестовая среда явно собирается из toy-значений, PATH системный · - · -
- К-14 · чисто · вход: --stabs проверяет каждую разрешённую slot-альтернативу и форматный комментарий, обе формы mktemp и оба path-контроля; каждому запрещению соответствует исходный или разрешённый честный сосед · - · -
- К-15 · чисто · вход: вывод --stabs: OPERATIONS 26 DEPENDENCIES 14 HONEST 17 CAUGHT 57 GREEN_SLOTS 37 FORMAT 1 PATH 2; прежние STABS 3 и PACK STABS 2; --preservation-replay REPLAYS 4 CAUGHT 4 · - · -
- К-16 · чисто · вход: обычный класс риска прежний; намеренная подделка доверенного свидетеля/инструментов остаётся reviewer, но обычное ослабление предметных операций не остаток · - · -
- К-17 · н/п · станция без продуктовой модели 188; новых writers/isolationKeys не вводится · - · -

## Дельта

- К-03 · канон/инструмент · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --stabs · 0 · 0
- К-05 · канон/инструмент · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --preservation-replay · 0 · 0
- К-08 · канон/инструмент · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --stabs · 0 · 0
- К-10 · клетка · bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --stabs · 0 · 0

## Способ и конечная граница

К-08/К-03/К-05 закрываются одним каноном, не серией новых P6-входов. Шаблон строится из BASE до субъекта; только конечные позиции имеют литеральные альтернативы. Остаток каждого check/diff, helpers, входов, heredoc-стабов, shell-режима, цикла и честной части остаётся точным. Ни счёт записей, ни declare -f кандидата не используются как свидетель неизменности. Это не checksum неизменяемого файла: разрешены нужные lifecycle/path-преобразования и две прежние WORK-формы. Арбитражные четыре replay входят в адресные мутации 26 тел; рядом проверяются helper/expectation/input/stub/loop/shell-изменения и запрещённые байты рядом с разрешённым фрагментом. Отдельно проверены ранние успехи в h1…h17; предметная приёмка этих h остаётся implementer/reviewer, а не моделью автора.

К-10 не закрывается новой статикой вместо старого эффекта. Внутренний origin_only вызывается только адресными witness-контролями --stabs и не открыт CLI; он намеренно исполняет неканонические foreign-WORK варианты, удостоверяя прежнее независимое наблюдение фактического каталога. Обычный --pack всегда сначала проверяет канон.

ОСТАТОК: универсальная эквивалентность произвольных переписей Bash вне конечного канона; К-09; reviewer/CI и отдельное согласование новых разрешённых преобразований.
ОСТАТОК: злонамеренная подделка доверенного свидетеля, эталона или исполнения инструментов; К-11; reviewer сверяет diff/историю и независимость свидетельства.
ОСТАТОК: живые дефекты workshop/резолвера за пределами обвязки; К-07; обязательная продуктовая приёмка implementer/reviewer.

## Собственные измерения этой пачки

Команда R = bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh. Секунды — /usr/bin/time -p; код возврата доставлен инструментом.

| предъявление | rc | секунды | наблюдение |
|---|---:|---:|---|
| R --preservation-replay ДО подключения канона | 1 | 126.98 | REPLAYS 4 CAUGHT 0; каждый pack rc 0, records=26, полная сводка; diff_c8 31.332, diff_c9 31.781, diff_c6 32.048, check_c8 31.785 |
| R --stabs ПОСЛЕ подключения | 0 | 0.94 | STABS 3; PACK STABS 2 EQUIVALENTS 2; CANON CAUGHT 57, GREEN_SLOTS 37 FORMAT 1 PATH 2 |
| R --preservation-replay ПОСЛЕ подключения | 0 | 0.09 | REPLAYS 4 CAUGHT 4; каждый только pack-judge-preservation / PRESERVATION_MISMATCH |

## Не проверено этой авторской пачкой

Production-ремонт implementer, живая честная часть h1…h17, _verify_055_r3 после ремонта, CI-подключение, обычный done-гейт проводки, платный critic №3 и freeze/done. Автор не вызывает судей, не меняет frozen055, не создаёт owner identity и не выполняет push.

## Наблюдение процесса для main

Исходный main 17cb73b2a и восстановление только architect-зоны не доставили оба critic-вердикта, хотя check_sdacha требует предыдущий вердикт как HEAD:<путь>. Цена — блокер обязательной двери до предметных прогонов; источник — подготовка этой копии и scripts/check_sdacha.sh:293; класс — доставка объекта суда. Сообщено main, общий А-журнал в wip не редактировался и номер вручную не выдавался. Ловец следующей пачки: доставлять уже закоммиченные вердикты вместе с объектом суда, не поручать architect создавать чужой вердикт.

## Честные и исторические контроли — собственное исполнение

| команда | rc | секунды | существенный результат |
|---|---:|---:|---|
| R --model --pack --world clean | 0 | 31.40 | preservation ok; WORK origin ok; все 26 возвратов, полная сводка |
| R --model --pack --world judge | 0 | 31.38 | тот же полный результат в судейском окружении |
| R --history-selftest | 0 | 63.06 | own-future=179/9999 foreign-future=055/9999; stdout=equal stderr=equal cleanup=equal |
| bash -n wrapper и pinned shellcheck 0.11.0 wrapper | 0 | не снимались | shell-форма принята настоящими инструментами |

Независимый census AST: REPLAYS=4, OPERATIONS=26, DEPENDENCIES=14; машинный census Markdown: Двери=14, Карта классов=17, Дельта=4. Это отдельная мера от вывода исполняемых стабов: 57 канон-мутаций + 3 раннерных + 2 WORK, арбитражные 4 уже входят в 26 операций и повторно в общий счёт не прибавляются.

## Финальная формальная дверь — блокер доставки

`VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh <корень-копии> contracts/179-chestnaya-batareya-055.md --run` исполнена один раз в конце: rc 1, 0.71 с. Дословный отказ: `ОТКАЗ: предыдущий вердикт не закоммичен (AGENTS п.9): verdicts/critic/contracts-179-v1-vyzov2.md`. До исполнения машинных рядов дверь не дошла. Передача уже существующих вердиктов в HEAD — задача интеграции orchestrator; architect не меняет чужую verdict-зону и не обходит эту проверку.

Живой путь --sostojanie не предоставлен и не найден в копии; два адресных запроса main не получили ответа в этом вызове. Поэтому обязательный живой pre_critic не запускался; неполный вызов без состояния не выдаётся за разрешение критика. Main должен доставить оба прежних critic-вердикта, выполнить check_sdacha --run и затем pre_critic с настоящим состоянием. Формальной зелени и готовности к critic эта пачка пока не заявляет.
