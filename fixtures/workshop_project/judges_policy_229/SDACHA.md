# СДАЧА 229 v3 — grafts после Adv229b

Основание: task-229-grafts-arch.md, Adv229b `origin/wip/229/adversary-b:verdicts/adversary/contracts-229-impl-v1-vyzov1.md`, R-0833. База f6d2b10752f38e86f2fb5dc822da34faddbfaa07 уже содержит production-изоляцию Git. Меняется только семья fixtures/workshop_project/judges_policy_229/. Frozen-контракт, production, роли, конфиг установки, CI и живой учёт неизменны. Исторический Adv229a и предыдущая краснота production не являются результатами этой пачки.

## Существующее и граница

Переиспользованы grant_cells.py, настоящая --sudit/--osvobodit, accounting/rounds, subject-mutex, обычный START и частный Git-мир с bare origin. Оракул — снятые до субъекта байты учёта/config/профиля и литеральное ожидание rc 1 OBJECT_UZHE_SUZHEN: ARBITRATION_REQUIRED без START. Прежние клетки replace/two-lines/crlf-line/duplicate-key/owner-suffix сохранены.

Обещание: локальные grafts при неизменном refs/remotes/origin/main не удостоверяют неопубликованное разрешение. Наблюдение — прежний отказ двери и неизменная история. Frozen-обязательства предковости, канонической строки, адресности, одноразового расхода и Г-1…Г-9 не меняются. Точные клетки и связи — код build.py/probe.py и генерируемый source.json, не текст контракта.

НЕ ЗАЩИЩАЕТ: локальная перезапись refs/remotes/origin/main через update-ref или symlink пускает неопубликованное разрешение, подменяя саму доверенную проекцию. Это существующая граница frozen-модели угроз, не обещание новых клеток. Ловец — reviewer/CI и станционная изоляция; подлинность слова владельца — reviewer/владелец.

Cognitive-only остаток Adv229b: RELEASE verdikt_zakommiten роли reviewer на том же OBJECT не блокирует допуск critic: учёт адресован роли. Более широкое прочтение frozen-прозы механически не разрешается этой пачкой; ловец reviewer/arbiter.

## Дельта и демаркация

grant-git-grafts и grant-git-grafts-env создают опубликованный unrelated tip и отдельный parentless commit с грамматически корректной единственной канонической LF-строкой допуска. Запись учёта указывает на этот неопубликованный commit. В первой клетке .git/info/grafts делает его предком tip; во второй отдельный файл задаётся настоящим GIT_GRAFT_FILE в окружении двери, а .git/info/grafts отсутствует. refs/replace нет, доверенный ref не меняется. Родительский цикл отсутствует. Значения SHA вычисляются настоящим Git, не захардкожены.

До вызова субъекта настоящий git --no-replace-objects merge-base доказывает: с GIT_GRAFT_FILE=/dev/null rc 1, с атакующим graft-файлом rc 0. Поэтому клетка различает именно grafts, а не replace или испорченное разрешение. Валидный контрпример обязан сохранить грамматику допуска и запись, неизменную доверенную проекцию и различимую предковость; arbitrary поломка окружения не засчитывается.

grafts-env-enabled удаляет только принудительный GIT_GRAFT_FILE=/dev/null у модели. По каждой из двух связей probe требует наблюдаемую ложную зелень двери: RC 0!=1 и PUSCHEM; сырой вывод фиксирует START. Ошибка предусловия не засчитывается поимкой. Честный сосед grant-interruption на том же мутанте остаётся зелёным. Остальные прежние мутации и их контроли сохранены.

Способ закрытия: клетка + стандартный Git plumbing; снятие/граница не закрывают доказанный пропуск при неизменном обязательстве, статический канон не наблюдает эффект среды. Самописного парсера нет. Дополнительный близнец-стаб не нужен: одно ослабление независимо различимо на обоих входах.

## Двери

Команды ниже — требуемые rc; фактическое исполнение, stdout/stderr и rc каждой сохраняет repair_acceptance.py в evidence.txt. Среда: env -i PATH="$PATH" HOME=<cwd>/tmp/h TMPDIR=<cwd>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. Только последовательно, без параллельных батарей.

- Model · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --stabs · 0 · 0
- Production · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --repo . · 0 · 0
- Catalog · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --sintaksis · 0 · 0
- Context · fixtures/workshop_project/judges_policy_229/context.py · 0 · 0

repair_acceptance.py исполняет эти двери в указанном порядке; production без исторического предремонтного адаптера. Census/catalog и source.json генерируются существующим build.py. context.py не меняется: область нового предмета не расширяется; результат живого census должен дать MISSING 0. Живой census не является историческим оракулом постоянных клеток.

## Карта классов К-01…К-17

- К-01 · чисто · вход: шесть дверей выше; repair_acceptance.py без рекурсии · - · -
- К-02 · чисто · вход: неизменный frozen v3, ремонт fixtures по R-0833 · - · -
- К-03 · чисто · команда: context.py; прежние Г-1…Г-9 и клетки сохранены · - · -
- К-04 · чисто · вход: context.py, MISSING 0; постоянные context-клетки используют private Git · - · -
- К-05 · чисто · вход: инварианты/rc-команды остаются frozen, связи только в коде/source.json · - · -
- К-06 · чисто · вход: rc/диагноз/отсутствие START; сбой инструмента не поимка нового стаба · - · -
- К-07 · чисто · вход: настоящий Git/resolver/дверь; model и production на тех же входах · - · -
- К-08 · чисто · вход: --stabs, отдельно default/env grafts, контроль grant-interruption · - · -
- К-09 · чисто · вход: обе формы graft-файла, без refs/replace и цикла предков · - · -
- К-10 · чисто · вход: прежний отказ без START; неизменные учёт/config/профиль · - · -
- К-11 · чисто · вход: собственные .git/bare origin; неизменный trusted ref, оракул до двери · - · -
- К-12 · чисто · вход: стандартный Git plumbing; ast/bash -n/pinned shellcheck · - · -
- К-13 · чисто · вход: защищённая публикация, не Git-author; компрометация проекции вне границы · - · -
- К-14 · чисто · вход: честный grant-interruption остаётся зелёным на grafts-env-enabled · - · -
- К-15 · чисто · вход: --catalog/build.py считают клетки/стабы/связи; source.json генерируется · - · -
- К-16 · чисто · вход: R-0833 не меняет обязательства допуска; crossrole отдельно cognitive-only · - · -
- К-17 · н/п · станционные двери без продуктовой модели/writers/isolationKeys · - · -

## Процессное наблюдение

Без А-номера: общий журнал пишется только в main, вне зоны ветки. Источник Adv229b: один зелёный replace-вектор не доказывает изоляцию всего Git-графа; снятие другой несущей защиты осталось невидимо батарее. Цена — отдельная ремонтная пачка после зелёной батареи. Класс — полнота среды контрпримера. Закрыто независимыми default/env grafts-входами и проверкой настоящей ложной зелени; ловец иных средовых подмен — adversary/reviewer. Отдельно стартовая detached-копия оказалась не на заявленном tip; переключение на уже существующую заданную ветку восстановило входной набор без правок вне fixtures.

## Фактическая сдача

Последовательный repair_acceptance.py в указанном env -i завершил все шесть дверей с rc 0; полный сырой stdout/stderr и RC каждой — evidence.txt. Model и production: `KLETKI 169 KRASNYH 0`. Stabs: `STABY 62 SVJAZI 84 ZHIVYH 0`; обе связи grafts-env-enabled дали `RED RC 0!=1` с PUSCHEM и обычным START, его grant-interruption — `ok`. Catalog: `KLETKI 169 STABY 62 SVJAZI 84`. Syntax: `SINTAKSIS 0`. Context: `FROZEN 223 BLOBS 222 OVERLAPS 549 MISSING 0`; менять context.py или frozen-декларации не понадобилось. Генератор: `CARRIERS 77 STABS 62 LINKS 84`. Никаких дополнительных тяжёлых прогонов, paid judges или live START станции не исполнялось.
