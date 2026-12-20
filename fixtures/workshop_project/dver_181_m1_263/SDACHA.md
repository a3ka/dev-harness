# СДАЧА 263 — редакция решения двери 181 М1

Швы: настоящие check_sdacha.sh ROOT CONTRACT --run и check_verdict_karta.sh ROOT VERDICT; Git DAG с собственным .git, независимая installation из pinned BASE. Накладка reference.py меняет только библиотеку disposable installation, production не написан. Ожидания rc/полных stdout/stderr и HEAD/refs/index/байтов находятся в памяти до субъекта. Ссылки действительно запускают индекс; поздний FAIL проверяется листом, а не только валидностью карты.

## Двери

- Model · bash fixtures/workshop_project/dver_181_m1_263/red_dver_181_m1_263.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/dver_181_m1_263/red_dver_181_m1_263.sh --stabs · 0 · 0
- Catalog · bash fixtures/workshop_project/dver_181_m1_263/red_dver_181_m1_263.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/dver_181_m1_263/red_dver_181_m1_263.sh --sintaksis · 0 · 0
- Context · bash fixtures/workshop_project/dver_181_m1_263/check_context.sh · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/263-dver-181-m1-pereimenovannyj-fail.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/263-dver-181-m1-pereimenovannyj-fail.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/263-dver-181-m1-pereimenovannyj-fail.md · 0 · 0
- Threat · bash scripts/check_threat_model.sh . contracts/263-dver-181-m1-pereimenovannyj-fail.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0

## Карта классов

- К-01 · чисто · вход: раздел Двери и evidence.json, check_sdacha --run; pre_critic запускает orchestrator · - · -
- К-02 · чисто · вход: R-1198/R-1204, В-0680, m5563/m5574 и task-h263-architect.md; предмет не включает обход 274 или новые решения done · - · -
- К-03 · чисто · вход: context.json с live git show frozen highest для объявленных путей; 181 М1 расширен только точной парой решений и same-file/rename, М2/М3 и 193/204/232/239/249 сохранены · - · -
- К-04 · чисто · вход: архитектор только новый контракт/семья, implementer только существующая библиотека, CI orchestrator; канон пересечений из census 235 · - · -
- К-05 · чисто · вход: приёмка с rc-командами и после-строками ниже, production до реализации обязан краснеть, не маскируется моделью · - · -
- К-06 · чисто · вход: tool/BASE/timeout/якорь/пустой каталог возвращают rc2 NOT_IMPLEMENTED; --stabs требует точный неправильный вывод, не crash · - · -
- К-07 · чисто · вход: --model запускает настоящие обе двери и Git, только узкая накладка на pinned библиотеку; не новый Python-двойник индекса · - · -
- К-08 · чисто · вход: reference.LINKS исполняется после полного честного контроля; каждая адресная мутация различена точными rc/каналами и собственным соседним зелёным · - · -
- К-09 · чисто · вход: same/rename/copy, автор/OBJECT/ancestry/same commit/merge, пустая/CR/иная первая строка, одинаковые первые строки, другая фаза, более двух blob, оба направления решения и старый FAIL другого вызова · - · -
- К-10 · чисто · вход: probe.cell сверяет полный stdout/stderr/rc и неизменность файлов/HEAD/refs/index; выбранный поздний источник наблюдается долгом дельты · - · -
- К-11 · чисто · вход: expected и state создаются до run; после субъекта bytes читаются только для сравнения с памятью, не как новая истина · - · -
- К-12 · чисто · вход: ast.parse, validate_std bash с bash -n/shellcheck, существующий census 235, настоящий Git -z rename detection; самописного оракула формата карты нет · - · -
- К-13 · н/п · вход: новый канал секретов не вводится, synthetic Git-миры и прежние фиксированные сообщения; вывод production не расширяется · - · -
- К-14 · чисто · вход: честный сосед каждой LINKS-связи, %an при другом email, равные CR-первые строки как прежде, rename и same-path зелены · - · -
- К-15 · чисто · вход: --catalog считает CELLS/LINKS; verify.py независимо сравнивает множество фактически исполненных имён с каталогом и считает RED/GREEN по строкам · - · -
- К-16 · чисто · вход: рисковый допуск судебного свидетельства, строгие provenance/OBJECT/ancestry и границы same-uid/содержательной честности/rename threshold · - · -
- К-17 · н/п · вход: станционная Git-библиотека, продуктовая модель 188 не объявлена · - · -

## После-строки и воспроизведение

ДО/ПОСЛЕ не смешиваются в машинной строке листа: --repo . до реализации ожидаемо rc1, после реализации тем же каталогом обязательно rc0 FAILURES 0. Эта меняющаяся команда хранится в evidence, а не как постоянное требование красного production. То же для полного check_provodka: ДО rc1 «guard не подключён», ПОСЛЕ CI-проводки rc0. Батарея --model/--stabs и формы остаются rc-стабильными.

after-repo: bash fixtures/workshop_project/dver_181_m1_263/red_dver_181_m1_263.sh --repo . → rc0, FAILURES 0.
after-provodka: bash scripts/check_provodka.sh . contracts/263-dver-181-m1-pereimenovannyj-fail.md → rc0 после CI-строки orchestrator.
after-sdacha: bash scripts/check_sdacha.sh . contracts/263-dver-181-m1-pereimenovannyj-fail.md --run → rc0 на production после переноса.
after-ci: новый check:dver-181-m1-263-family-selftest запускает --repo ., --stabs, --sintaksis и check_context.sh, каждый rc0; gen_ci_steps.sh --check rc0. Старые frozen-тексты/батареи не переписываются; изменённое старое ожидание map-other-first явно названо в контракте.

python3 -B fixtures/workshop_project/dver_181_m1_263/verify.py battery|forms|forward|final|staged сохраняет stdout/stderr/rc каждого исполнения в evidence.json/evidence.txt. Тяжёлый прогон при load1 >=24 получает NOT_RUN, не выдуманный rc0. forms включает check_sdacha с бюджетом 1800/3600 и pinned shellcheck. pre_critic намеренно не запускается автором — это действие orchestrator по заданию. forward строит одноразовый SSH-клон с собственным .git/настоящими тегами, добавляет будущие теги только там, проверяет новую обязанность 263 настоящим verify из census 235 и неизменность адресного результата. Полный live census прогоняется отдельно ДО/ПОСЛЕ и его чужой красный не скрывается. Ни GIT_DIR/GIT_WORK_TREE на основной чекаут, ни выбор SSH-identity не используются.

## Остатки

Более двух blob и нераспознанный Git rename остаются отказом; содержательную истинность решения судит независимый reviewer/critic. Подделка %an при общем uid остаётся прежней внешней границей изоляции. Ремонт не снимает прочие причины отказа 274 и не выдаёт новый судебный бюджет. Нового номера наблюдения А в wip нет: общий журнал пишется только в main.

## Рефлексия процесса для main-журнала

Без номера А, для переноса orchestrator в main: первая попытка хирургической правки probe.py использовала неверно посчитанные номера строк и попала в другой участок до любого прогона. Цена — одно исправление; источник — ответ edit; класс — нарушение автором обязательного read-before-edit. Закрыто немедленным чтением точного участка и правкой по свежему snapshot. Локальные user.* implementer сняты по заданию; branch/identity выставлены явно. Пара уже существовала на BASE, поэтому вместо создания использовано переключение на неё, без изменения адреса доставки.
Forward-мир сначала создал второй contracts/991-*.md рядом с существующим и получил именованный FROZEN_CONTRACT_AMBIGUOUS. Цена — один неверный контрольный мир; класс конструкции — случайная коллизия номера чужой фикстуры. Исправлен сам мир: поздняя чужая версия занимает единственный уже существующий путь 991 в disposable клоне. Ожидание/порог census не менялись.

## Фактическая сдача 20.12.2026

Каталог --catalog: CELLS 42 STABS 14. Независимый счёт исполненных строк verify.py: 42 входа, 12 RED и 30 GREEN на BASE. RED: same-karta/sdacha, rename-karta/sdacha, email-karta/sdacha, merged-copy-karta/sdacha, later-fail-empty/closed-sdacha, prior-fail-empty/closed-sdacha. Это точные ложные отказы неоднозначности; прочие отрицательные пары уже сохраняют прежний отказ. Честный --model: rc0 CELLS 42 FAILURES 0. --stabs: rc0 STABS 14 ZHIVYH 0, каждое CONTROL/NAMED_RED/HONEST_NEIGHBOR True.

Формы spec/precision/grammar/threat/ceilings: rc0. check_sdacha --run: rc0, 166.013 с, stdout ровно «СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=0)» и LF, stderr пуст. Полная проводка до CI: штатный rc1 «guard не подключён», не объявлена зелёной. context: FROZEN_SOURCES 150 INTERSECTIONS 362, включая найденного владельца 249. До первого полного замера при load1=26.55 тяжёлые repo/stabs честно NOT_RUN; при следующем исполнении load1=23.34/22.52 они выполнены. Первое lint-предъявление нашло неиспользуемый local changes; переменная удалена, синтаксис/пин shellcheck зелёные.

SSH-клон с настоящими тегами: scoped вызов НЕИЗМЕНЁННОГО verify из 235 на его историческом snapshot плюс новой 263/999 и чужой 991/999 → rc0, SCOPED_FORWARD235 263_GREEN FOREIGN_GREEN. Результат same-sdacha до/после будущих тегов побайтно одинаков; FUTURE_TAG_INVARIANCE True. Полный live context235 ДО добавления 263 и ПОСЛЕ даёт один и тот же rc1: NEW_INTERSECTION_MISSING frozen/contracts/261/1 registry/ci-steps.tsv. Это чужой исходный дефект, не исправлен вне зоны и не назван общей зеленью; ловец — orchestrator/владелец 261. Весь сырой вывод и история ошибочных проб сохранены в evidence.

Финальные --sintaksis/check_context: rc0 после добавления forward_probe.py. check_staged: rc0 с GIT_AUTHOR_NAME/EMAIL и GIT_COMMITTER_NAME/EMAIL=architect. Первый запуск обнаружил реальную предпосылку копии: origin отсутствует, поэтому dual-control нового контракта не мог выполнить ls-remote id/CONTRACT/263 (rc128). В локальную конфигурацию только своей копии добавлен настоящий ssh://git@github.com/a3ka/dev-harness.git; повторный check_staged rc0. Локальный/self-referential origin, SSH-identity overrides, отключение проверки и push не использованы. Цена — один отказ двери; процессное наблюдение для main: задание «origin нет — норма» не снимает сетевую предпосылку dual-control check_staged.
