# СДАЧА 229 v3 — ремонт батареи после Adv229a

Основание: задание task-229-fix-arch.md; находки Н-1/Н-2 и остаток ownerDecision из verdicts/adversary/contracts-229-impl-v1-vyzov1.md. Контракт, production, роли, конфиг установки, CI и живой учёт не меняются. Перечень предъявлений и связей живёт в коде батареи, не в frozen-контракте. База: b337578df7105b96bb24ebe539009f980b24dc2e.

## Существующее и граница

Переиспользованы grant_cells.py, настоящая дверь --sudit, собственные Git-репозиторий и bare origin, accounting/rounds, subject-mutex и обычный START. Проверка сравнивает снятые до субъекта байты учёта/config/профиля. Честный сосед grant-interruption: единственная каноническая LF-строка, ownerDecision R-0780/V-0339, уникальные поля, без refs/replace. После одного START и RELEASE повтор отказан без изменения префикса.

Ровно восемь структурных полей означает отсутствие повторных JSON-членов, в том числе равнозначного повторного t. Стандартный object_pairs_hook проверяет уникальность до превращения в dict; сам json.loads без этого теряет свидетельство дубля. Это трактовка существующей грамматики, не новое обязательство.

## Дельта по находкам

| Находка | Способ | Предъявление / различимый мутант |
| --- | --- | --- |
| Н-1 | клетка + Git plumbing | grant-git-replace: опубликованное unrelated-сообщение, локальный replace на непубликованный канон; grant-read-replaced-objects удаляет --no-replace-objects |
| Н-2а | клетка + побайтовое сравнение | grant-two-lines: одна каноническая строка плюс самостоятельная JUDGES_TECHNICAL_GRANT {}; grant-first-of-many принимает канон среди нескольких |
| Н-2б | клетка + Git plumbing | grant-crlf-line: сырой commit-объект с CR LF через hash-object; grant-normalize-crlf стирает CR |
| Н-2в | клетка + стандартный JSON hook | grant-duplicate-key: повтор t только в сырой записи учёта; grant-collapse-duplicate-key отключает проверку уникальности членов |
| Остаток ownerDecision | клетка | grant-owner-suffix: опубликован R-0780/V-0339suffix; grant-owner-type-only оставляет только проверку str |

Самописный проверяющий код — адресные клетки необходимы: статическая форма и прежние клетки не наблюдали START при этих входах. Предикаты модели не являются оракулом батареи: ожидание — прежний отказ OBJECT_UZHE_SUZHEN: ARBITRATION_REQUIRED без START и неизменный учёт. Новые мутанты каждый отдельно обязаны сохранить grant-interruption зелёным; связи и положительные контроли генерируются build.py в source.json. Все проверки используют настоящий Git/resolver/дверь.

## Двери

Команды — ожидаемые rc; фактические rc и полный сырой вывод сохраняет evidence.txt. Среда каждого запуска: env -i PATH="$PATH" HOME=<внешний scratch> TMPDIR=<внешний scratch> LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. Тяжёлые команды только последовательно.

- Model · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --stabs · 0 · 0
- Production-red-repair · fixtures/workshop_project/judges_policy_229/production_red_v3.py · 0 · 0
- Catalog · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --sintaksis · 0 · 0
- Context · fixtures/workshop_project/judges_policy_229/context.py · 0 · 0

repair_acceptance.py — потребитель всех шести дверей, сохраняет stdout/stderr и rc каждой в evidence.txt и останавливается на ненулевом rc. Production-red-repair исполняет полный W --repo . ровно один раз, требует rc 1 и точное множество grant-git-replace/grant-two-lines/grant-crlf-line/grant-duplicate-key. grant-owner-suffix на честном production зелёная: это адресный остаток теста, не дополнительная production-находка. После production-ремонта потребитель — напрямую W --repo . с rc 0; предремонтный адаптер не rollout-гейт.

## Фактический результат этой пачки

repair_acceptance.py в указанном env -i завершился rc 0; полный сырой вывод — evidence.txt. Model: `KLETKI 167 KRASNYH 0`, rc 0. Stabs: `STABY 61 SVJAZI 82 ZHIVYH 0`, rc 0; каждый новый мутант пойман своей клеткой, все пять положительных контролей зелёные. Catalog: `KLETKI 167 STABY 61 SVJAZI 82`, rc 0. Syntax: `SINTAKSIS 0`, rc 0. Context: `FROZEN 223 BLOBS 222 OVERLAPS 549 MISSING 0`, rc 0; менять context.py или frozen-декларации не потребовалось.

Полный production-прогон исполнен один раз: `KLETKI 167 KRASNYH 4`, rc 1; красны ровно grant-git-replace, grant-two-lines, grant-crlf-line, grant-duplicate-key. Для каждой в сыром выводе дверь дала rc 0 и новый обычный START. Остальные клетки, включая grant-owner-suffix и честные grant-соседи, зелёные. Адаптер точного множества: `PRODUCTION_RC 1 NEW_RED 4`, rc 0. build.py: `CARRIERS 76 STABS 61 LINKS 82`. Это результаты до ремонта production, а не утверждение её честности.

## Карта классов К-01…К-17

- К-01 · чисто · вход: шесть дверей выше; repair_acceptance.py без рекурсии · - · -
- К-02 · чисто · вход: неизменный frozen-контракт v3, ремонт fixtures по Г-6 · - · -
- К-03 · чисто · вход: context.py и полный прежний набор клеток · - · -
- К-04 · чисто · команда: context.py, MISSING 0; собственные context-клетки сохранены · - · -
- К-05 · чисто · вход: инварианты/rc-команды остаются в контракте, связи только в build.py/source.json · - · -
- К-06 · чисто · вход: rc/диагноз/отсутствие START; сбой инструмента не поимка мутанта · - · -
- К-07 · чисто · вход: --model, настоящий Git/resolver/--sudit/--osvobodit · - · -
- К-08 · чисто · вход: --stabs, отдельно каждая адресная связь; положительный контроль каждого нового мутанта · - · -
- К-09 · чисто · вход: две строки, CR LF, сырой повтор JSON-ключа, suffix ownerDecision · - · -
- К-10 · чисто · вход: прежний отказ без START; неизменные учёт/config/профиль · - · -
- К-11 · чисто · вход: private Git-world/bare origin, replace не меняет опубликованный объект; ожидания в памяти · - · -
- К-12 · чисто · вход: bytes LF split, стандартный JSON hook и канон; ast/bash -n/pinned shellcheck · - · -
- К-13 · чисто · вход: origin/main удостоверяет публикацию, не Git-author; слово владельца остаётся cognitive-only · - · -
- К-14 · чисто · вход: grant-interruption остаётся зелёной на каждом новом мутанте · - · -
- К-15 · чисто · вход: --catalog и вывод build.py; source.json генерируется · - · -
- К-16 · чисто · вход: безопасность допуска не ослабляется, production-находки остаются красными · - · -
- К-17 · н/п · станционные двери без продуктовой модели/writers/isolationKeys · - · -

## До ремонта — отдельно

Исторические результаты первоначальной v3 и круга К-04 находятся в EVIDENCE-v3.md и истории evidence.txt до этой пачки; они не доказательство текущей дельты. Adv229a сообщил зелёную прежнюю батарею при достижимых несанкционированных START; этот ремонт не повторяет её старую достаточность как аргумент честности production.

## Процессное наблюдение

Без А-номера: общий журнал разрешён только в main, вне зоны этой ветки. Стандартные библиотеки способны нормализовать именно то свидетельство, которое требуется судить: splitlines съедает CR, dict/json.loads теряет повтор ключа, Git без no-replace читает локальную проекцию вместо опубликованного объекта. Источник — Adv229a Н-1/Н-2; класс — конструкция оракула. Цена — отдельная ремонтная пачка после зелёной батареи. Закрыто адресными сырыми входами и различимыми мутантами плюс честным соседом; ловец полноты иных нормализаций — adversary/reviewer.
