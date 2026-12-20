# СДАЧА 262 — проектный корень двери

Швы: установленная scripts/orch_restart.sh --as с явным ORCH_REPO_ROOT; собственные реальные Git-репозитории, detector, GC, lib_session; журналы/маркер/след в мире. Reference-накладка живёт только в probe.py и не реализует production. Полные ожидания и fingerprints удерживаются в памяти до субъекта. --compat сравнивает существующие клетки побайтно до/после; L1 живой станции исключена из sandbox-прогона явно, не названа зелёной.

## Двери

- Model · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --stabs · 0 · 0
- Repo-before · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo . · 1 · 1
- Catalog · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --sintaksis · 0 · 0
- Context · bash fixtures/workshop_project/restart_project_262/check_context.sh · 0 · 0
- Compatibility-model · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model --compat · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Full-provodka-before · bash scripts/check_provodka.sh . contracts/262-dver-perezapuska-proektov.md · 1 · 1
- Threat · bash scripts/check_threat_model.sh . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh contracts/262-dver-perezapuska-proektov.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: раздел Двери; verify.sh фиксирует каждый фактический rc и сырой вывод, check_sdacha --run проверяет заявленные rc · - · -
- К-02 · чисто · вход: R-1195/Н-456, полный файл task-262-architect.md, §Существующее и BASE; gh pr view 1822 дал MERGED, строка плана не выдумана в старой базе · - · -
- К-03 · чисто · вход: context.json с точными frozen-ЗОНА/ПЕРЕСЕЧЕНИЕ; --model --compat сравнивает старые rc/stdout/stderr, старые клетки не редактируются · - · -
- К-04 · чисто · вход: architect только контракт и новая семья; implementer дверь, role-источник и его производная, существующий census 235; live installation вне записи · - · -
- К-05 · чисто · вход: --repo до реализации rc1, --model rc0; после реализации тот же --repo и full-provodka обязаны стать rc0, не перезапись ожиданий дефекта · - · -
- К-06 · чисто · вход: tool/BASE/timeout -> rc2 NOT_IMPLEMENTED; авария субъекта не считается поимкой, предметный rc2 отдельно требует именованную причину и отсутствие эффекта · - · -
- К-07 · чисто · вход: полная реальная Bash-дверь и реальные detector/GC; --model не отдельный двойник CLI, а адресная маршрутизационная накладка на исторический текст · - · -
- К-08 · чисто · вход: LINKS в probe.py: каждый мутант исполняется на различающем входе и честном соседе, весь честный каталог перед ним обязателен · - · -
- К-09 · чисто · вход: явный/unset/empty корень, symlink/trailing slash/cwd/Unicode/metachar, HEAD ahead/behind, грязь/автор/дата/HANDOFF/origin, сессия/env/argv, detector/GC и невалидные корни · - · -
- К-10 · чисто · вход: полные rc/stdout/stderr, маркер и время следа, точные argv зависимостей, удалённый проектный мусор и сохранённый чужой worktree/неслитый wip · - · -
- К-11 · чисто · вход: expected() и before fingerprints до execute, snapshot() до изменения ignored-файла, журнал wrappers — свидетель зависимости от настоящего инструмента · - · -
- К-12 · чисто · вход: настоящий Git plumbing и старый census 235, ast.parse, validate_std.sh bash с bash -n/shellcheck; новый парсер профиля отсутствует · - · -
- К-13 · н/п · вход: новый канал вывода секретов не вводится, synthetic значения и прежние отказные сообщения; небезопасный произвольный stderr не объявлен новым защищённым интерфейсом · - · -
- К-14 · чисто · вход: каждая LINKS-связь несёт HONEST_NEIGHBOR, эквивалентные корни alias/trailing slash и безфайловые identity-env остаются зелёными · - · -
- К-15 · чисто · вход: --catalog считает CELLS/LINKS; verify.py независимо literal_eval AST присваиваний и сравнивает точное множество исполненных строк · - · -
- К-16 · чисто · вход: рисковый lifecycle/GC, явные caller-session/marker предпосылки, Н-222 и окно 120 с не объявлены исправленными · - · -
- К-17 · н/п · вход: станционный Bash CLI; продуктовая модель операций/writers/isolationKeys не объявлена · - · -

## Воспроизведение

bash fixtures/workshop_project/restart_project_262/verify.sh запускает все двери последовательно и сохраняет фактические stdout/stderr/rc в evidence.json/evidence.txt. Сам check_sdacha не включён в собственный раздел Двери, чтобы не создавать рекурсию; verify.sh запускает его после остальных форм. Бюджет одной команды листа 300 с; ambient Git/ORCH в тест-миры не попадают. Проверки станции идут только внутри собственных .git и швов, не меняют установку/живой marker. Для --sintaksis задан существующий pinned VALIDATE_STD_SHELLCHECK. Репозиторный scratch — уникальные каталоги под pwd/tmp; после прогона удаляются.

Full-provodka-before=1 фиксирует ещё не внесённую норму: это не зелёная проводка. До done implementer вносит норму, генератор и production, затем --repo/full-provodka/--compat должны быть rc0; лист дополняется after-evidence, историческое before сохраняется. CI чужих семейств не отключается и не редактируется этой пачкой.

## Остатки с ловцами

Конечные тесты не удостоверяют злонамеренный same-uid код. Принадлежность caller-сессии/маркера/следа — роль и reviewer живого вызова, не ORCH_REPO_ROOT. Непиннованный старт Н-222 и root-ветка сторожа — отдельные предметы. Корневой HANDOFF.md сохраняется как у 072, профильная раскладка state здесь не мигрируется. Новая семья не заменяет исторический CI 072/080/088/234.

## Наблюдение процесса для main-журнала

Без номера А, только для переноса в main: первое красное предъявление попыталось прочитать отсутствующий маркер ожидаемого успеха и превратило предметный HEAD-отказ в rc2 раннера. Цена — один адресный прогон; источник — --repo --case project-install-ahead; класс конструкции — оракул должен сохранять диагностику при нарушении предпосылок успеха. Закрыто независимой проверкой наличия перед чтением, тот же прогон теперь даёт rc1 и точный HEAD-отказ. Общий NABLIUDENIA_ARCHITECT.md в wip не правится.

## Фактическая сдача 20.12.2026

Каталог: CELLS 50 STABS 16; независимый AST-счёт verify.py совпал с именами исполненных строк. --model: rc0, CELLS 50 FAILURES 0. --stabs: rc0, STABS 16 ZHIVYH 0, все CONTROL/NAMED_RED/HONEST_NEIGHBOR True. --repo .: rc1, CELLS 50 FAILURES 33; красная project-install-ahead вернула исходный ОТКАЗ: HEAD расходится с origin/main. Полные исходные строки — evidence.json/evidence.txt, запись repo-before.

Финальная verify.sh --forms: spec=0, precision=0, grammar=0, full-provodka-before=1 (норма-строка ещё не реализована), threat=0, ceilings=0, check_sdacha --run=0 (303.239 с), pre_critic=0 (304.451 с). Сырые итоги: СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=0); КРИТИК: дверь зелёная. Оба исполнения листа включили исправленную --model --compat с ожидаемым rc0; новые проверки не подменяют дальнейшую реализацию.

История неудачных проб сохранена в evidence, а не переписана в зелень. Исправлены причины: (1) четыре provenance-мутации меняют адрес и на project-green, их честный сосед перенесён на станционный режим, ожидания клеток не ослаблялись; (2) ambient GIT_AUTHOR/COMMITTER ошибочно менял авторство миров старых батарей — снят из конструктора; (3) 072 печатает случайный путь своего мира в диагностике ожидаемого стаба, поэтому только её верхнеуровневый mktemp -d получает фиксированный эксклюзивный каталог. BASH_ENV-allocator определяется исключительно в процессе самой батареи 072, в субъекты не экспортируется; detector/GC используют настоящие инструменты. Все остальные bytes сравниваются без нормализации/фильтрации. Ненулевой исход честной старой батареи теперь даёт rc2 COMPAT_HONEST_CONTROL, не зелень по совпадению отказов. (4) Поле ПРОВОДКА закрыто отдельным заголовком до ЗОНА-строк.
