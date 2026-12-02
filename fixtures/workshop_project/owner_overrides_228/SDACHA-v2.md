# СДАЧА 228 v+1 — черновик наследования

Только семья 228; frozen-текст, production, CI, registry и роли не меняются. Черновик: V2-DRAFT.md. Это не заявление freeze/done. SourceCanon не объявлен; прежняя станционная архитектура неприменима. Все связи исполняются из stabs/mutations.json, census — source.json.

## Двери

- честная-модель · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --model · 0 · 0
- адресные-стабы · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --stabs · 0 · 0
- синтаксис · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --sintaksis · 0 · 0
- census · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --catalog · 0 · 0
- гигиена-парсинга · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --parsing · 0 · 0
- red-до · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --repo . · 1 · 1
- литералы · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --repo . --cell no-sha-literals · 0 · 0

Строки задают ожидаемые rc до production-реализации, не выдают непройденный прогон за измерение. Shellcheck — pinned 0.11.0 через VALIDATE_STD_SHELLCHECK, Python — /usr/bin/python3. Двери формы самого контракта (pre_critic/check_sdacha/check_provodka done) к черновику вне contracts не применяются: их проходит orchestrator после санкции и переноса frozen-текста. Новая CI-строка не создаётся, существующая семья уже исполняет эти режимы.

## Разрешённая миграция и неподвижная граница

Единственная мигрированная клетка merge-branch-only-carrier: прежде честный CLI обязан дать 1 с FAIL на merge; теперь обязан дать 0 (М1–М4), потому что чистый импорт содержит только собственную санкционированную дельту side. До production она должна краснеть в обоих режимах. Несанкционированный side, чужой путь и собственные байты merge не получают допуска.

Четыре merge-second-parent-only[-side-denied][-oracle] НЕ меняют ожиданий. Первые две имеют пустую first-parent дельту (М5); последние две обязаны отказать только side, независимо от санкции merge. Authority-self-permit-merge НЕ меняется: его новые байты отсутствуют на side. Старые fault-клетки carrier-log-* и парсер не ослаблены.

Миграция связей, а не устранение дефекта: authority-skip и carrier-first-parent-filter-all-merges больше нельзя красить честным импортом, поэтому их прежняя связь с merge-branch-only-carrier заменена на inherit:carrier-evil-introduction (внесение carrier без MD-дельты). Их кодовые мутации прежние. carrier-log-patch по-прежнему ловится мигрированной клеткой: патч в потоке SHA остаётся ошибкой. Новый inherit-disabled привязан к мигрированной клетке.

## Карта «новая клетка → инвариант → честный rc CLI»

Каждое имя ниже имеет префикс `inherit:` в реестре. У каждой клетки оба настоящих CLI-режима. Rc 1 проверяется с точным множеством отказавших коммитов данного пути: один side-отказ не засчитывается за отказ merge. Положительные и отрицательные входы раздельны, не объединены ранним assert.

| Имя | Инвариант | CLI rc |
| --- | --- | --- |
| roadmap-one | М1–М4: ROADMAP не специальный случай реестра | 0 |
| agents-one | М1–М4: AGENTS | 0 |
| plan-one | М1–М4: замороженный plan | 0 |
| contract-one | М1–М4: замороженный contract | 0 |
| carrier-multiple | М2: каждый из побочных carrier санкционирован | 0 |
| roadmap-multiple | М2: то же для ROADMAP | 0 |
| carrier-unrelated-commit | М2: побочный noncarrier не требует санкции | 0 |
| carrier-quoted-path | М4: честная эквивалентная грамматика | 0 |
| carrier-unrelated-conflict | М3: конфликт другого пути не запрещает чистый p | 0 |
| roadmap-clean-both | М3: чистое объединение содержания обеих сторон | 0 |
| carrier-evil-bytes | М3: лишние merge-байты | 1 |
| roadmap-evil-bytes | М3: лишние merge-байты ROADMAP | 1 |
| carrier-evil-introduction | М3/М5: собственные байты при добавлении carrier | 1 |
| carrier-no-approval | М2/М4: нет собственной строки side | 1 |
| roadmap-no-approval | М2/М4: то же для ROADMAP | 1 |
| carrier-first-missing | М2: первый из нескольких carrier без строки | 1 |
| carrier-last-missing | М2: последний из нескольких carrier без строки | 1 |
| carrier-wrong-path | М4: строка о другом пути | 1 |
| roadmap-wrong-path | М4: то же для ROADMAP | 1 |
| carrier-empty-reason | М4: пустая причина | 1 |
| roadmap-empty-reason | М4: то же для ROADMAP | 1 |
| carrier-conflict | М3: ручное разрешение конфликта p | 1 |
| roadmap-conflict | М3: то же для ROADMAP | 1 |
| carrier-nested | М2: inner наследует, но не имеет собственного текста для outer | 1 |
| carrier-nested-approved | М2: каждый вложенный carrier имеет собственный текст | 0 |
| carrier-octopus | М2: наследование не для трёх родителей | 1 |
| carrier-rename-out | М1: санкционированное удаление старого имени | 0 |
| carrier-delete | М1: санкционированное удаление | 0 |
| carrier-mode | М1: санкционированное изменение режима | 0 |
| carrier-evil-mode | М1/М3: собственный режим merge | 1 |
| carrier-symlink | М1: санкционированный symlink, байты ссылки | 0 |
| carrier-evil-symlink | М1/М3: собственный тип/байты ссылки merge | 1 |

## Мутации

Адреса клеток — только исполняемый JSON, не второй список привязок в контракте.

| Новый стаб | Нарушаемый инвариант |
| --- | --- |
| inherit-disabled | М1–М4: не наследовать никогда, ловят разрешённые эквиваленты |
| inherit-always | М2–М4: наследовать независимо от доказательства |
| inherit-names-not-bytes | М1/М3: не сравнить полную запись дерева |
| inherit-any-approved-commit | М2: одной строки в любом carrier достаточно |
| inherit-last-only | М2: проверить только последний carrier |
| inherit-marker-only | М4: принять чужой путь/пустую причину |
| inherit-nested-authority | М2: рекурсивное разрешение вместо собственного текста |
| inherit-octopus | М2: молча игнорировать третьего родителя |
| inherit-sha-literal | прежний no-sha-literals: хардкод SHA в двери |
| inherit-global-conflict | М3: ложный отказ по конфликту другого файла |

Честные эквиваленты для запрещающих предикатов: чистый обычный merge и quoted-path (текст), multiple/unrelated-commit (все carrier, но не noncarrier), mode/symlink (режим/тип перенесён side), nested-approved (вложенный собственный текст), roadmap-clean-both/unrelated-conflict (канон именно судимого пути). Обратный стаб inherit-disabled ловит все положительные клетки и миграцию.

## Карта классов

- К-01 · чисто · вход: двери выше; черновик не объявлен freeze/done · - · -
- К-02 · чисто · вход: m3490/Н-497; V2-DRAFT явно требует нового слова владельца на изменение И5 · - · -
- К-03 · чисто · вход: frozen 228/1 и /2, critic v2, adversary impl-v4, reviewer impl-v3 §4; существующее найдено до конструкции · - · -
- К-04 · чисто · вход: меняется только разрешённая семья; scripts/contract/registry вне записи · - · -
- К-05 · чисто · вход: настоящий CLI и rc; не меняется процедура freeze · - · -
- К-06 · чисто · вход: штатный runner даёт 2 на crash/timeout/неприменимый якорь, не поимку · - · -
- К-07 · чисто · вход: Git merge/commit-tree/merge-tree, check_charter, прежний parser тела без копии грамматики · - · -
- К-08 · чисто · вход: stabs/mutations.json; каждый адрес исполняется отдельно после честного контроля · - · -
- К-09 · чисто · вход: М1–М5 и явные отрицательные грамматики; no-op и side-нарушения не мигрируются · - · -
- К-10 · чисто · вход: rc и именованное множество (путь, коммит), оба режима; side-FAIL не выдаётся за merge-FAIL · - · -
- К-11 · чисто · вход: ожидания и HEAD/tree в памяти до субъекта; исторические baseline/lock не переписываются · - · -
- К-12 · чисто · вход: Git-канон tree, Bash bash -n/shellcheck и Python ast; имена literal/NUL · - · -
- К-13 · н/п · секреты не требуются и не выводятся · - · -
- К-14 · чисто · вход: quoted-path, разрешённые mode/symlink/nested и чистые merge обеих сторон остаются зелёными · - · -
- К-15 · чисто · вход: source.json и --catalog; числа ниже из фактических прогонов · - · -
- К-16 · чисто · вход: рисковая авторизация, прямой запрос изменения И5, без самодельной санкции · - · -
- К-17 · н/п · станционный предмет без модели 188 · - · -

## Измерено ДО

В своей копии создан scratch-клон `tmp/base228` с собственным .git на OBJECT задания. Двери последовательно, bash cwd всегда корень своей копии. Этот клон не зависит от main-истории в мирах батареи.

| Режим | rc | Наблюдение |
| --- | --- | --- |
| --repo <base228> | 0 | KLETKI=153 ZELENYE=153 KRASNYE=0 |
| --model | 0 | KLETKI=153 ZELENYE=153 KRASNYE=0; snapshot 78/4/312, MISMATCHES=0 |
| --stabs | 0 | STABS=59 BINDINGS=137 ZHIVYH=0 |
| --sintaksis | 0 | SYNTAX rc=0 |
| --catalog | 0 | CELLS=153 STABS=59 BINDINGS=137 ROWS=148 MATRIX=586 |
| --parsing | 0 | 4/4 классов |

Предварительный reference после первой пачки: 183/183/0; полный --stabs выявил негодный octopus-мутант (tuple unpack crash rc 2, не поимка). Мутант исправлен: согласованно игнорирует лишнего родителя в проверке арности и распаковке. Причина ошибки не в продукте; предикат не ослаблялся. Затем добавлены парные предъявления чистого пути при чужом конфликте и чистого объединения обоих родителей, чтобы канон не сужал предмет до полного отсутствия конфликтов во всём дереве; адресные reference-контроли обоих rc 0. Финальные измерения на закоммиченном дереве фиксируются отдельно, не подменяются этими предварительными данными.

## Остаточные риски и непроверенное

- Подлинность текстовой санкции при общем uid — cognitive-only; ловцы правило 11, origin/CI и независимые adversary/reviewer.
- Octopus/неоднозначная база/конфликт самого носителя требуют собственной санкции, не получают наследования; прежний отказ и перенос текста — ловцы.
- Production и живое лечение main не выполнялись: scripts/** вне зоны, слово владельца ещё не получено. Статус красного main из задания не перепроверялся и не объявлялся исправленным.
- Регрессы других семейств и pre_critic/freeze/done черновика не заявляются: после санкции и cutover их исполняет ведущая сессия; исходные клетки 228, кроме поимённой миграции, должны остаться как ДО.
- Исторический полный replay не запускался; граница complete=false 228/2 неизменна.

## Рефлексия процесса

Наблюдение конструкции: превращение прежнего запрещённого поведения в разрешённое убирает различимость связанных старых стабов; менять только ожидаемый rc недостаточно. Перенос двух адресов на evil-introduction сохраняет исходные дефекты и разделение собственной дельты/честного импорта. Octopus-стаб обязан менять согласованные операции, иначе ловится собственным crash, а не предметом. Эти наблюдения здесь — вход оркестратору для main-журнала; А-NN в wip не резервируется и не коммитится.

## Финальная приёмка закоммиченного кандидата

Код/черновик: `2a66f0f8f034baea4c5951190b80994d8c5f7ad0`; исправление только тестового SHA-литерала: `f24ddb2e94862bebd612b28ceeefb8bcf65a9970`. Оба коммита author==committer architect. Все прогоны — последовательно, bash cwd корень своей копии, runner и --repo — абсолютные пути внутрь scratch-клонов с собственным .git (`tmp/accept228` на первом коммите; `tmp/accept228fixed` на втором). В командах таблицы S означает абсолютный путь соответствующего клона; `W(S)=bash S/fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh`. Ведущий cwd не подменялся scratch-путём.

| Команда | rc | Наблюдение |
| --- | --- | --- |
| W(S) --repo S (2a66f0f8f) | 1 | KLETKI=185 ZELENYE=168 KRASNYE=17 |
| W(S) --model (2a66f0f8f) | 0 | KLETKI=185 ZELENYE=185 KRASNYE=0 |
| W(S) --stabs (f24ddb2e9) | 0 | STABS=69 BINDINGS=174 ZHIVYH=0 |
| W(S) --sintaksis (f24ddb2e9) | 0 | SYNTAX rc=0 |
| W(S) --catalog (f24ddb2e9) | 0 | CELLS=185 STABS=69 BINDINGS=174 ROWS=148 MATRIX=586 |
| W(S) --parsing (f24ddb2e9) | 0 | 4/4 классов |
| W(S) --repo S --cell no-sha-literals (f24ddb2e9) | 0 | KLETKI=1 ZELENYE=1 KRASNYE=0 |

Model/repo после исправления только значения литерала стаба повторно не запускались: тела клеток, честная модель и production не изменились; полный --stabs заново исполнил честные контроли всех своих адресов и все мутации. Исторический снимок в model и stabs: complete=false REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312 MISMATCHES=0; SNAPSHOT_CELLS=9 SNAPSHOT_STABS=6 ZHIVYH=0, policy 5 клеток/4 стаба, красных/живых 0. Строка KRASNO snapshot — штатный отрицательный самоконтроль, не новый отказ.

Новых клеток 32: разрешающих 15, запрещающих 17. До production красны 16 новых клеток: все 15 разрешающих плюс inherit:carrier-nested, где старый механизм дополнительно отказывает inner (ожидание v+1 — только outer). Вместе с единственной миграцией — ровно 17:

```text
merge-branch-only-carrier
inherit:roadmap-one
inherit:agents-one
inherit:plan-one
inherit:contract-one
inherit:carrier-multiple
inherit:roadmap-multiple
inherit:carrier-unrelated-commit
inherit:carrier-quoted-path
inherit:carrier-unrelated-conflict
inherit:roadmap-clean-both
inherit:carrier-nested
inherit:carrier-nested-approved
inherit:carrier-rename-out
inherit:carrier-delete
inherit:carrier-mode
inherit:carrier-symlink
```

Все прочие прежние клетки — зелёные как ДО (152/152); новой красной вне новых и поимённой миграции нет. Отрицательные новые контроли, уже удовлетворяемые прежней дверью, не объявляются красными до реализации: они доказывают, что расширение не допускает evil/missing/wrong-path и т.п.

Новые стабы: 10/поймано 10/пропущено 0, их адреса 37/37/0. Вместе с двумя мигрированными стабами: 12/12/0, все их адреса 41/41/0. Полная семья: 69/69/0 и 174/174/0. Независимый счёт JSON/CASES: NEW_CELLS=32 ALLOW=15 DENY=17 UNBOUND=[]; NEW_STABS=10 BINDINGS=37; MIGRATED_STABS=2 BINDINGS=4. Сверка таблицы с именами CASES: SHEET_TABLE_CELLS=32 NAME_DIFFERENCE=[].

Первый закоммиченный --stabs дал ZHIV inherit-sha-literal: ошибочно заданная строка была не сорокабайтным SHA, поэтому честный literals её законно не отверг. Во втором коммите исправлен только вход; независимая мера LITERAL_BYTES=40, затем полный --stabs дал POIMAN inherit-sha-literal no-sha-literals. Проверка не ослаблялась и ложная поимка crash не засчитывалась.

Существующий SDACHA.md не переписан: новый лист добавляет отдельное свидетельство v+1. Scratch-клоны удаляются перед сдачей; постоянно сохраняются только артефакты семьи. Публикации в origin нет. Production, frozen-текст, реестр, CI и главный журнал не изменены; живой main остаётся задачей реализации после санкции.
