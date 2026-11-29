# Сдаточный лист 235

Кандидат: база 6c154ff6e2e3d26417a1911195afd04daa4070f9 плюс контракт 235 и своя семья. Production, чужие frozen, CI и основной checkout не редактируются. Команды исполняются из корня своей копии; TMPDIR внутри неё. Среда: VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, VALIDATE_STD_PYTHON=/usr/bin/python3. Колонки rc сверяет исполнением check_sdacha --run; рекурсию pre_critic разрывает штатный SDACHA_OKRUG.

## Двери

- pre_critic · bash scripts/pre_critic.sh --repo . contracts/235-zakryt-spawn.md · 0 · 0
- precision · bash scripts/check_precision_gate.sh . contracts/235-zakryt-spawn.md · 0 · 0
- spec · bash scripts/check_spec_ready.sh . contracts/235-zakryt-spawn.md · 0 · 0
- threats · bash scripts/check_threat_model.sh . contracts/235-zakryt-spawn.md · 0 · 0
- ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- provodka_grammar · bash scripts/check_provodka.sh --grammar . contracts/235-zakryt-spawn.md · 0 · 0
- model · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --model · 0 · 0
- stabs · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --stabs · 0 · 0
- catalog · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --catalog · 0 · 0
- syntax · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --sintaksis · 0 · 0
- context · fixtures/workshop_project/zakryt_spawn_235/context.py · 0 · 0
- parsing_selfapplication · bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta · 0 · 0

## Карта классов

- К-01 · чисто · bash scripts/pre_critic.sh --repo . contracts/235-zakryt-spawn.md · 0 · 0
- К-02 · чисто · вход: R-0248/R-0250 и все пункты bootstrap заменены контрактом; ядро, четыре сессии, свой реестр, отсутствие/неудостоверенность и срок после утверждения снимка 11 сохранены; live не выдан за модель · - · -
- К-03 · чисто · вход: context.py получает наибольшие frozen через git show tag^{commit}:path; context.json с commit/sha256/исходными зонами/выдержками; требуется полномочный v+1 140, чужой frozen не правился · - · -
- К-04 · чисто · bash scripts/check_precision_gate.sh . contracts/235-zakryt-spawn.md · 0 · 0
- К-05 · чисто · вход: каждая приёмка несёт команду/код; живые пробы адресованы оператору четырёх сессий и докладу done, не объявлены выполненными до реализации · - · -
- К-06 · чисто · вход: ошибка setup/runtime, timeout, пустая выборка, нерабочий якорь, синтаксис мутации и битый JSON дают rc 2; недоступность предметного реестра отдельно ожидается как rc 1 именованного отказа · - · -
- К-07 · чисто · вход: build.py строит исполняемый reference поверх настоящих pinned CLI/TS; --stabs сперва выполняет честный контроль; flow использует существующий World161, настоящий make_task/dual-control/spawn и реальный worktree · - · -
- К-08 · чисто · вход: mutations() содержит исполняемые адресные изменения, --stabs судит каждую LINK отдельно; удаление резервного пути привязано к отдельным закрытым клеткам обоих миров с проверкой кратности якоря build.replace; числа каталога и новые клетки — source.json · - · -
- К-09 · чисто · вход: cells() дополнен отсутствующим профилем в обоих мирах: резервный лист с закрытым/открытым номером, отсутствие обоих файлов, существующий стандартный открытый/пустой лист над закрытым резервным; остальные клетки сохранены · - · -
- К-10 · чисто · вход: сравниваются полный отказ и before/after файлов с .git, refs/worktree, state/pin/runtime; hook — настоящий tool_call с JSON-ответом; open реально допускается, pack→spawn материализует worktree · - · -
- К-11 · чисто · вход: immutable Cell/причина и before-снимки живут в памяти родителя до вызова; subject не производит ожидание на своём диске, замок/refs после вызова не становятся оракулом · - · -
- К-12 · чисто · вход: ast.parse/json.loads, настоящий Git, bash -n и pinned validate_std/shellcheck shell-entry; TSV/path читает существующий predmet_zakryt, не новая грамматика · - · -
- К-13 · н/п · предмет не читает секреты/живые ops.env; только искусственные Git/профили и общедоступный policy-blob · - · -
- К-14 · чисто · вход: closed/open/absent/empty, prefix/other-field, dangling/внутренняя допустимая ссылка, no-LF, custom path; reviewer-open несёт реальную сдачу adversary; PROCESS-EKRANY open удостоверен настоящим policy Git-blob · - · -
- К-15 · чисто · вход: --catalog считает непустые CELL/LINK и проверяет концы; контракт не дублирует counts; context.py проверяет побайтный generated census, цифры берутся из вывода · - · -
- К-16 · чисто · вход: рисковый по авторизации спавна; граница различает установленное ядро/свой реестр, owner-права и внешний запуск вне launcher; adversary до reviewer · - · -
- К-17 · н/п · станционный предмет без продуктовой модели 188; АРХИТЕКТУРА и sourceCanon-граница заданы в контракте · - · -

## Дельта

Вход исправительного круга: git show bf57d6879:verdicts/critic/contracts-235-v1.md, FAIL вызова 1, К-08/К-09. Вердикт хранится в предоставленном Git-объекте, не в HEAD базы 0d64363ca; чужой verdict в свою зону не переносится.

- К-08 · клетка · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --stabs · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --model · 0 · 0

Снятие или граница ослабили бы уже обещанный fallback; форматный канон не доказывает фактическое чтение, поэтому выбран способ клетка. Предикаты оракула отказа/прохода не изменены: новые входы используют те же полные сравнения stdout/stderr/rc и before/after. Мутация критика предъявлена в станционном мире, соседний вход того же класса — проектный мир без профиля; честные эквивалентные открытый номер, отсутствие обоих листов и приоритет открытого/пустого стандартного листа проходят. Связи и проверка однозначности якоря исполняются кодом, перечень и числа — source.json и --catalog.

## Состояние доставки

--repo . до реализации намеренно красен: общая дверь отсутствует, реальные старые двери не дают closure-отказа; reference не подставляется вместо product. CI/production и full check_provodka до подключения не объявляются зелёными. Внешняя предпосылка до freeze — v+1 140 по несовместимым безусловным проходам; его не оформляет архитектор 235. Живые четыре сессии/тег — последующая обязательная приёмка владельца установки.

## Рефлексия процесса

Обнаружен дефект построения тестового мира: абсолютный путь изолированной копии сам содержит /zones/, а существующий stateRoots берёт первый маркер. Первый reference-прогон создал тестовый START Agent235 для repo/118 вне мира; сразу передан safety-доклад оркестратору с точным внешним адресом, внешняя уборка здесь не выполнялась. Конструкция исправлена фиксированным /proc/<pid родителя>/cwd-алиасом и проверкой физической принадлежности вычисленных state/journal/event путей миру ДО вызова hook. Это не изменение stateRoots и не расширение production-предмета 235. Цена — диагностический цикл и адресная уборка состояния оркестратором. Общий А-журнал не пишется из wip: его зона/нумерация принадлежат main, здесь оставлено ненумерованное свидетельство для переноса.

Исправительный круг: профильный проектный мир не покрывал поддерживаемое отсутствие профиля с резервным листом; декларация сохранения fallback не имела различающего входа (К-08/К-09). Цена — один FAIL критика. Источник — bf57d6879 и его мутация zapasnoj. Класс — конструкция батареи, пропущенная ветвь прежнего читателя. Закрыто клетками без профиля в обоих мирах и адресными мутациями; дополнительных workflow/production-обязательств не введено. Общий А-журнал не изменён: запись только в main вне зоны этого исправления.

## Путь вердикта critic

Вердикт critic: `verdicts/critic/contracts-<N>-v<K>.md`, где K — версия замораживаемого контракта: 235/1 → `verdicts/critic/contracts-235-v1.md`.
Вызовы одной фазы пишутся в один путь; ссылка «без изменений с вызова N.» раскрывается по закоммиченной истории этого пути (`scripts/lib_karta_sdachi.sh`, `scripts/check_verdict_karta.sh`).
Причина записи: Crit235b/Crit235c ошибочно попали в `contracts-235-v2.md`, тогда как FAIL вызова 1 остался в `contracts-235-v1.md`; freeze 235 отказал.
