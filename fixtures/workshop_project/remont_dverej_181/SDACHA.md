# СДАЧА 181 — один носитель ремонта трёх дверей

ПРЕДМЕТ: R-0532; production не входит в пачку architect. Ожидания до вызова, публичные CLI, настоящий Git; зафиксированная база контрольных байтов — probe.BASE. Реальные live check_sdacha 179 и done 218/087 выполняются orchestrator после ремонта на их собственных носителях; R-0543 про PR #1646 не заменён новым исключением.
ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-181-v1.md

## Двери

- Catalog · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --stabs · 0 · 0
- Context · fixtures/workshop_project/remont_dverej_181/context.py · 0 · 0
- Wiring · bash scripts/check_provodka.sh . contracts/181-remont-dverej-sdachi-done.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/181-remont-dverej-sdachi-done.md · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/181-remont-dverej-sdachi-done.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0

## Карта классов

- К-01 · чисто · вход: Syntax, Catalog, настоящий validate_std bash, генерация контекстного канона · - · -
- К-02 · чисто · вход: R-0532 дословно и R-0543; только три переданных отказа · - · -
- К-03 · чисто · вход: М3, source.json[204].compatibility_181; log --raw и rev-list --objects — два обхода, без ls-tree по коммитам · - · -
- К-04 · чисто · вход: source.json и context.py читают LIVE vmax, ПЕРЕСЕЧЕНИЕ из их байтов · - · -
- К-05 · чисто · вход: --repo три двери, --model; полный CLI done с annotated tag на исходном HEAD · - · -
- К-06 · чисто · вход: отсутствующий BASE/якорь/runtime, timeout и пустой каталог дают NOT_IMPLEMENTED rc2, не зачёт стаба · - · -
- К-07 · чисто · вход: --model; первая строка сравнивается байтами до LF, CR сохраняется; pinned installation настоящих CLI · - · -
- К-08 · чисто · вход: --stabs, model.LINKS; named red с точным наблюдением плюс зелёный сосед, не arbitrary rc · - · -
- К-09 · чисто · вход: обе публичные двери различают CRLF/LF; побайтно равный CRLF-сосед принимается; поздний FAIL с пустой/ранней дельтой отказывает · - · -
- К-10 · чисто · вход: ожидаемые rc/трубы/refs/index/HEAD/файлы в памяти; origin consumers — отдельный bare Git · - · -
- К-11 · чисто · вход: BASE контрольных носителей и source.json хешируют прочитанные frozen-объекты; snapshot не команда CI · - · -
- К-12 · чисто · вход: --sintaksis и стандартный валидатор, compile Python без pycache; собственный parser форм не вводится · - · -
- К-13 · чисто · вход: буквальные identity и пути, замкнутый алфавит суффикса; owner identity не используется · - · -
- К-14 · чисто · вход: один blob, чужая фаза, N и N/M, точное имя роли, собственная живая проба · - · -
- К-15 · чисто · вход: --catalog считает данные кода; context.py пересчитывает декларации из source.json · - · -
- К-16 · чисто · вход: Модель угроз; живое закрытие не обещает готовности чужого суда, новый отказ только отчётом · - · -
- К-17 · н/п · продуктовая модель 188 не объявлена; операция продукта не вводится · - · -

## Дельта

- К-02 · клетка · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --model --door map · 0 · 0
- К-03 · канон/инструмент · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --model --door map · 0 · 0
- К-07 · клетка · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --model --door map · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --stabs · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --model --door map · 0 · 0

К-03: канон/инструмент — сохранён двухпроходный алгоритм 204 И5; raw-записи первого log несут происхождение, второй rev-list ограничен именами выбранной фазы. Соседи: линейная редакция и её неизменённое копирование merge-коммитом.

К-08: клетка — снятие/граница ослабили бы М2, стандартного валидатора семантики долга нет. Входы: незакрытый поздний К-03 с пустой дельтой и с закрытым лишь ранним К-02; сосед — закрытый поздний К-03. Адресная мутация судьи включена в исполняемые связи model.LINKS.

К-07/К-09: клетка — М1 сохраняется, граница не сужается, стандартного валидатора выбора судебного blob нет. Мутация нормализации первых строк принимает CRLF/LF; сосед CRLF/CRLF остаётся зелёным. Проверены оба направления различия через разные публичные двери.

## Наблюдение процесса

Кандидат main-журнала без самовольной нумерации: копирование scripts/config/registry в disposable установку недостаточно для настоящего читателя исторических карт 232 — требуется ops/server/validators.tsv. Первый honest control обнаружил KARTA_REGISTRY_INVALID до предмета, при этом done/consumers были зелёными; карта после добавления установочных пинов зелена. Цена — один исправленный локальный контроль; класс конструкции installation, родственник 231 scripts-only. Закрыто копированием действительного pinned файла. Общий журнал из wip не редактируется; передать orchestrator для main.

Кандидат main-журнала исправительного круга: существующая положительная линейная клетка закрывала поздний блок, но не запрещала полностью удалить учёт последнего FAIL. Синтаксически зелёная карта не доказывает покрытие долга. Цена — блок К-08 первого суда; источник — verdicts/critic/contracts-181-v1.md и два новых отказных входа. Класс конструкции, закрыто адресной мутацией и отрицательными дельтами. Нумерацию общего журнала из wip не выдавать.

## Свидетельства

Сырой вывод исправительного круга — evidence.txt рядом с листом; полный отдельный stdout/stderr каждой команды — tmp/evidence181. До исправления модели новые байтовые клетки дали RAW_RC 0 вместо отказа; это красное проверки, не дефект среды. Результаты первичной пачки ниже относятся к её прежнему кандидату; итог исправительного круга дописывается отдельно после прогона acceptance.py.

## Фактический замер авторской пачки

База 3b86400f232c57892f9be537f1aef5d93ff28566; production не изменён. Catalog: KLETKI 45 STABY 13. Собственная карта frozen: FROZEN_SOURCES 128 INTERSECTIONS 312 (живые vmax при генерации).

| Команда | raw rc | Наблюдение |
| --- | --- | --- |
| B --repo . --door map | 1 | KLETKI 11 KRASNYH 3; обе CLI-ветви линейной правки и тот же author при другом email |
| B --repo . --door done | 1 | KLETKI 20 KRASNYH 6; SANKCIJA/общая v-форма/диагноз позднего FAIL, отдельно review и adversary |
| B --repo . --door consumer | 1 | KLETKI 14 KRASNYH 1; implementer-b ошибочно получает долг чужой зоны |
| B --stabs | 0 | весь честный контроль зелён; STABY 13 ZHIVYH 0, каждый NAMED_RED True и HONEST_NEIGHBOR True |
| B --sintaksis | 0 | настоящий pinned shellcheck и bash -n; Python compile |
| B --catalog | 0 | 45 клеток, 13 обманок из данных кода |
| check_ceilings.sh . | 0 | потолки в порядке |
| check_spec_ready.sh . CONTRACT | 0 | OK; три предметных red предъявления исполнены |
| check_provodka.sh . CONTRACT | 0 | существующие role-входы сдачи/done; guard-призрак не оставлен |
| check_precision_gate.sh . CONTRACT | 0 | OK на текущем live union |
| check_sdacha.sh . CONTRACT --run | 0 | СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0) |
| pre_critic.sh CONTRACT | 0 | КРИТИК: дверь зелёная |
| check_project_sources.sh --repo . --contract CONTRACT --stage done | 0 | sourceCanon не объявлен; не выдаётся за содержательную сверку канона |

Здесь B — команда из контракта, CONTRACT — contracts/181-remont-dverej-sdachi-done.md. Пин VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.

Полные импортированные носители done содержат старые диагностические классы SC2034/SC2295/SC1010; для их lint-контроля используется прежнее исключение модели 231, только в syntax-scratch. В consumers точечно отмечены существующий межбиблиотечный LIB_ZONES_ROOT (SC2034) и буквальная shell-грамматика census (SC2016). Проверки нового предиката/runner и product-скрипты не отключены; production не правился ради линтера.

Первый локальный wiring-прогон выявил отсутствие границы секции, затем отсутствие прямого hook/CI-вызова выбранных guard-имён. Исправление — штатные существующие role-каналы; pre_critic дополнительно потребовал отдельное поле КОНТЕКСТ: вместо одного markdown-заголовка. Это исправления формы до суда, не новые обязательства продукта.

## Исправительный круг — результаты

Прогон acceptance.py завершён; данные tmp/evidence181/results.json и полный сырой evidence.txt относятся к исправленному кандидату поверх 7fb564fe818338d6fbb136372b0084ac8838c435. Только документирование результатов добавлено после этого прогона.

| Команда | raw rc | Наблюдение |
| --- | --- | --- |
| B --catalog | 0 | KLETKI 51 STABY 15; независимая мера wc -l catalog.stdout = 52 (заголовок + имена) |
| B --sintaksis | 0 | compile Python, bash -n и настоящий pinned shellcheck |
| B --repo . --door map | 1 | KLETKI 17 KRASNYH 7, штатная неоднозначность старой production |
| B --repo . --door done | 1 | KLETKI 20 KRASNYH 6, SANKCIJA/номер/свежий FAIL обеих ролей |
| B --repo . --door consumer | 1 | KLETKI 14 KRASNYH 1, чужая suffix-роль |
| B --model | 0 | KLETKI 51 KRASNYH 0; в том числе пустая/ранняя дельта rc1 с К-03, CRLF/LF rc1, CRLF/CRLF и merge-копия rc0 |
| B --stabs | 0 | STABY 15 ZHIVYH 0; именованные строки STAB независимо сверены, все NAMED_RED True и HONEST_NEIGHBOR True |
| check_ceilings.sh . | 0 | потолки в порядке |
| check_spec_ready.sh . CONTRACT | 0 | OK |
| check_provodka.sh . CONTRACT | 0 | stderr пуст |
| check_precision_gate.sh . CONTRACT | 0 | OK |
| context.py | 0 | FROZEN_SOURCES 128 INTERSECTIONS 312; frozen-объекты не заменены live-оракулом |
| check_sdacha.sh . CONTRACT --run | 0 | СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=4) |
| pre_critic.sh CONTRACT | 0 | КРИТИК: дверь зелёная |
| check_project_sources.sh --repo . --contract CONTRACT --stage done | 0 | sourceCanon не объявлен |

Блок → способ → команда: К-03 → канон/инструмент → --model --door map; К-08 → клетка → --stabs; К-07/К-09 → клетка → --model --door map. Все строки дельты исполнила штатная дверь check_sdacha с rc0; новые адресные мутации наблюдаемы, соседи зелены. Для К-03 --raw обогащает первый log автором/родителями/blob без третьего обхода; структурная совместимость не выводится из одной лишь поведенческой зелени.

Не исполнялись: живые 179/218/087, необязательные атаки на refs/origin внутри миров и равную creatordate. Это не новые обязательства исправительного круга. Production scripts/ и чужие frozen-тексты не правились.

## Исправление Б-1 reviewer реализации — 181

Основание: verdicts/review/contracts-181-impl-v1.md из origin/wip/181/reviewer, OBJECT=137667d4b68f3105955e99658d4eb073e8e4daa6. Frozen 181/1 и production 3e24c2668 не менялись. Изменены только файлы этой семьи; старые замеры выше остаются историческими, не результатом нынешнего кандидата.

Б-1 → клетка: собственный Git-мир вводит два разных blob одного вызова одним коммитом critic-a; первая строка и OBJECT равны. Обе публичные двери проверены при обоих порядках содержимого путей a/b. Ожидание — полный прежний отказ «неоднозначный вызов 1», а не произвольный ненулевой rc. Модель теперь требует ca != cb перед сравнением предков. Линейный потомок принимается; боковая ветка продолжает отказывать.

С-4 → клетка: чужая зона implementer-b не покрывает автора implementer-b-c. Точная identity implementer-b остаётся допустимой. Дополнительного ослабления А1 и расширения зоны правки нет.

Связи Н-39 и адресные мутации находятся только в исполняемом model.LINKS/model.mutant; --stabs сверил полные наблюдения и честных соседей. Снятие или граница ослабили бы М1/А1, стандартного валидатора семантики выбора blob/атрибуции нет, поэтому добавлены клетки.

Выполнено одной командой python3 -B fixtures/workshop_project/remont_dverej_181/acceptance.py; полный raw stdout/stderr каждой двери добавлен в evidence.txt, раздельные трубы и results.json — tmp/evidence181-reviewer. Долгий --stabs шёл последним, асинхронно; pre_critic и check_sdacha --run для самого контракта не запускались.

| Команда | raw rc | Наблюдение |
| --- | --- | --- |
| B --model | 0 | KLETKI 56 KRASNYH 0; все новые отказные входы дают rc1 со штатным диагнозом |
| B --catalog | 0 | KLETKI 56 STABY 17; независимая мера wc -l catalog.stdout = 57 (заголовок + имена) |
| B --sintaksis | 0 | stdout/stderr пусты; тот же pinned shellcheck 0.11.0 |
| B --repo . | 1 | KLETKI 56 KRASNYH 4; красны только четыре новых same-commit входа; остальные зелены |
| python3 -B context.py | 0 | FROZEN_SOURCES 128 INTERSECTIONS 312; source.json не менялся |
| bash scripts/check_ceilings.sh . | 0 | потолки в порядке |
| B --stabs | 0 | STABY 17 ZHIVYH 0; новые и прежние NAMED_RED True, HONEST_NEIGHBOR True |

ДО: production принимает обе карты (RAW_RC 0); sdacha-ab также зелёный (RAW_RC 0), sdacha-ba отказывает по К-02, а не по неоднозначности. Названия ab/ba описывают размещение раннего/позднего содержимого в лексических путях, не обещают внутренний порядок rev-list. ПОСЛЕ: честная модель на всех четырёх входах даёт RAW_RC 1, stderr «неоднозначный вызов 1», stdout пуст, UNCHANGED True. Стаб нестрогого предка возвращает зелёную карту на своём адресном входе; стаб произвольной зоны возвращает rc0 вместо долга потребителя — оба пойманы со своими зелёными соседями.

Остаток: исправление production — зона implementer, здесь намеренно не выполнено. Советы С-1, С-2, С-3 и батареи 193/204 не затрагивались. Проверка готовности production после ремонта остаётся за orchestrator, не выводится из зелёной модели.

Наблюдение процесса для main-журнала (без номера в wip): честная модель наследовала нестрогий merge-base и потому повторяла обход production; зелёная линейная редакция плюс несравнимая боковая ветка не различают границу равного introducing-коммита. Цена — один блок Б-1 reviewer; источник — этот вердикт и четыре адресных RAW_RC выше; класс конструкции контроля. Закрыто отдельным миром равных introducing-коммитов, строгим условием модели и мутацией снятия именно этого условия. Общий NABLIUDENIA_ARCHITECT.md не правился согласно запрету записей журнала из wip.
