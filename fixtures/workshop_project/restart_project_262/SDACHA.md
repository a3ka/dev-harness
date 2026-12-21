# СДАЧА 262 v2 — исправление Crit262v2

Шов: установленная scripts/orch_restart.sh --as с каноническим ORCH_REPO_ROOT PRIMARY и явным ORCH_STATE_BRANCH из живого пина caller. Корень установки, включая явный alias, остаётся станцией независимо от профиля. Путь проекта даёт настоящий project_paths_resolve установки. Reference-накладка только в семье, production не написан. Миры имеют отдельные .git, настоящие resolver/detector/GC; ожидаемые rc/строки/argv/байты/refs удерживаются в памяти до субъекта. Вызов resolver засвидетельствован записью argv перед неизменным телом его функции, не подменой результата. Проверяется сохранность неприземлённого state-WT, его файлов и refs.

## Двери

- Model · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --stabs · 0 · 0
- Repo-before-v2 · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --repo . · 1 · 1
- Catalog · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --sintaksis · 0 · 0
- Context · bash fixtures/workshop_project/restart_project_262/check_context.sh · 0 · 0
- Compatibility-model · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model --compat · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Full-provodka-before-v2 · bash scripts/check_provodka.sh . contracts/262-dver-perezapuska-proektov.md · 1 · 1
- Threat · bash scripts/check_threat_model.sh . contracts/262-dver-perezapuska-proektov.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh contracts/262-dver-perezapuska-proektov.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: раздел Двери; check_sdacha --run сверяет заявленные rc; verify.py сохраняет полные stdout/stderr/rc, HEAD и SHA256 незакоммиченных контракта/кода семьи в evidence.json/evidence.txt · - · -
- К-02 · чисто · вход: R-1215 и task-262-architect-fix.md; BASE/v1 обещание станции сохраняется, §Frontier различает три варианта границы установки; расширения production нет · - · -
- К-03 · чисто · вход: station-explicit-profile, station-explicit-invalid-profile и station-explicit-profile-alias; --compat сравнивает BASE и модель в одном фиксированном мире, включая исход/маркер/argv и проверенный эффект следа · - · -
- К-04 · чисто · вход: architect только contracts/262 и restart_project_262; implementer дверь/роль/производная; orchestrator собственный существующий CI-шаг, замер и генерация, пересечения из census 235 · - · -
- К-05 · чисто · вход: до реализации --repo rc1 только среди профильных клеток, прежние клетки v1 зелены; после реализации --repo/full-provodka обязаны стать rc0 с after-evidence · - · -
- К-06 · чисто · вход: BASE/инструменты проверяются до каталога; jq включён в предпосылки, отсутствие инструмента даёт rc2 NOT_IMPLEMENTED раннера; subject rc2 требует своей причины и неизменных маркера/следа · - · -
- К-07 · чисто · вход: неизменная реальная Bash-дверь исторического BASE с test-only маршрутизационной накладкой; профиль разрешает настоящий 996, detector/GC настоящие · - · -
- К-08 · чисто · вход: LINKS в handoff_v2.py; no-pathspec-author/date/both различаются коммитами другого файла после HANDOFF, не подменой ожидаемой строки; --stabs проверяет NAMED_RED, CONTROL и HONEST_NEIGHBOR · - · -
- К-09 · чисто · вход: профильные alias, trailing slash, метасимволы и Unicode, cwd установки; ORCH_STATE_BRANCH remote/SHA/HEAD/empty/Unicode; tree/symlink, проектный next_id.sh и раздельные author/committer-даты · - · -
- К-10 · чисто · вход: точные rc/stdout/stderr, маркер/след, argv detector/GC/resolver, fingerprints проекта/state-WT, прежние проверки эффектов v1 · - · -
- К-11 · чисто · вход: expected() и before fingerprints до execute, resolver witness пишет только аргумент до настоящего тела; типы Git и различные даты заданы входными коммитами · - · -
- К-12 · чисто · вход: настоящий project_paths_resolve/profile_resolver, Git check-ref-format/ls-tree/log, ast.parse, validate_std.sh с bash -n/pinned shellcheck; самописного разбора профиля нет · - · -
- К-13 · н/п · вход: новый канал вывода секретов не вводится, миры и значения синтетические; произвольный stderr same-uid кода не защищённый интерфейс · - · -
- К-14 · чисто · вход: честный сосед каждой кодовой мутации; свежий свой HANDOFF с последующим чужим/старым коммитом другого файла; корневой профиль с workflowPaths и без них; clean_env снимает HARNESS_* перед собственными швами мира · - · -
- К-15 · чисто · вход: --catalog считает оба каталога, verify.py независимо literal_eval AST присваиваний probe.py/handoff_v2.py и сверяет точные имена исполненных клеток и стабов; числа предъявления только из evidence · - · -
- К-16 · чисто · вход: lifecycle/GC рисковый; сохранность неприземлённого checkpoint не обещает сохранность слитого state-WT; граница названа в НЕ ЗАЩИЩАЕТ с reviewer/оператором · - · -
- К-17 · н/п · вход: станционный Bash CLI; продуктовая модель 188 не объявлена · - · -

## Дельта

- К-08 · клетка · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model --case profile-tip-date · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model --case profile-foreign-cwd · 0 · 0
- К-03 · канон/инструмент · bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --model --case station-explicit-profile · 0 · 0

## Свидетельства исправления

Вердикт: закоммиченный refs/tmp/critic262:verdicts/critic/contracts-262-v2.md; OBJECT=90751a97c78eea3b27bdf578328c50e0c60ce163. В HEAD он не переносится: verdicts/critic вне зоны architect. Сдаточная дельта покрывает его К-08/К-09/К-03; находки принимаются по существу независимо от отдельного модельного гейта судьи.

К-08: снимать/сужать pathspec-инвариант нельзя; готовый форматный валидатор не доказывает выбор последнего коммита файла. Поэтому клетки на реальном Git: чужой HANDOFF + свой поздний ROADMAP, старый HANDOFF + свежий ROADMAP, свой свежий HANDOFF + чужой либо старый ROADMAP. Адресные мутации no-pathspec-author/date/both привязаны к различающим входам кодом LINKS; main — честный сосед каждой.

К-09: грамматики уже судят Git/resolver, но наличие этих инструментов не доказывает использование канонического корня вместо ENV/cwd или полного локального ref. Поэтому конформные клетки профильной ноги и адресные strip-glob, strip-raw-root, resolver-cwd, gate-cwd, raw-resolve. Соседи используют тот же реальный resolver с обычным каноническим корнем/локальным main. Symlink/tree судит канонический Git mode/type, не самописный парсер; честный обычный blob остаётся зелёным.

К-03: канон — BASE. Из трёх вариантов выбран буквальный канонический корень установки: сохранены И4 и R-1215 без новой нормы-исключения. explicit-profile возвращает прежний ошибочный профильный режим и краснеет на station-explicit-profile, но не на station-unset. Сосед profile-root остаётся настоящим проектом с явным ref; отключать профиль при state='.' нельзя.

Советы 1–9: И7 называет один resolver-вызов и его позицию до ног; И9 и модель требуют mode 100644/100755 (tree/symlink адресно красны); проектные next_id.sh/profile_resolver.sh — ловушки; %at/%ct разведены двумя противоположными мирами; граница GC слитого state-tip названа; внешний HARNESS_PROJECT_LAYER_ROOT не просачивается в мир, model-команда verify.py предъявляет /nonexistent; jq назван и проверяется; устаревшие утверждения предыдущей сдачи удалены; empty branch, no-workflow и Unicode branch предъявлены. Census 235 не переписывается ради чужого 261/1; собственный 262-контекст закрепляет исторические источники.

## Воспроизведение

verify.sh последовательно сохраняет реальные stdout/stderr/rc. Записи revision=critic-fix-1 различаются от прежних v1/v2, которые не переписываются. Команды запускаются с nice -n 10, TMPDIR=$PWD/tmp/j, PYTHONDONTWRITEBYTECODE=1, SDACHA_TIMEOUT_SEK=1200 и pinned VALIDATE_STD_SHELLCHECK. Перед тяжёлой командой (модель/стабы/production/compat/лист/pre_critic) verify.py требует load1 <24; отказ не заменяет прогон и возвращает rc2 NOT_IMPLEMENTED. check_sdacha --run не включён в собственные двери; SDACHA_OKRUG разрывает рекурсию pre_critic.

## Фактическое предъявление

Базовое воспроизведение: /tmp/dev-harness-verify/arch262f/baseline.json, восемь мутаций исходного каталога каждая CELLS 67 RED 0, rc0 раннера. Каталог после исправления: CELLS 89 STABS 40 (rc0); честная модель: CELLS 89 FAILURES 0 (rc0), включая внешний HARNESS_PROJECT_LAYER_ROOT=/nonexistent. Остальные фактические команды и их полные результаты — evidence.json/evidence.txt, запись revision=critic-fix-1; заявленные в разделе Двери rc проверяются общим листом.

Точный станционный вход с валидным профилем state=".": /tmp/dev-harness-verify/arch262f/baseline-station-valid.json. Модель исходного OBJECT даёт rc2 «ORCH_STATE_BRANCH: не объявлена ветка состояния», BASE — rc0 «ПЕРЕЗАПУСК: маркер поставлен»; rc0 раннера означает воспроизведённое расхождение, не принятие модели.

Итоговые scoped-прогоны: --stabs rc0, STABS 40 ZHIVYH 0, все NAMED_RED/CONTROL/HONEST_NEIGHBOR True; --repo . rc1, CELLS 89 FAILURES 34, красные ровно профильные, прежние 50 клеток v1 и новые 5 станционных зелены. Spec/precision/grammar/threat/ceilings/--sintaksis/check_context rc0; full-provodka до реализации ожидаемо rc1. Контекст заново закреплён по доступным frozen-источникам, включая 261/2 вместо 261/1: FROZEN_SOURCES 169 INTERSECTIONS 436. context.json обновлён; intersections.txt и census-блок контракта неизменны, расширения зон нет. Глобальный snapshot семьи 235 не правился.

--model --compat: rc0, BYTE_EQUAL True для четырёх исторических команд и трёх новых станционных миров (валидный/битый профиль и alias установки), CONTROL/CANDIDATE True. Промежуточный общий verify --probes был остановлен до --repo из-за load1>=24, общий --forms — до sdacha по той же причине; отказы не засчитаны прогонами. После окна load1=15.98 production и compat запущены отдельно с сохранением сырых результатов.

Общий check_sdacha --run: rc0, 443.028 с, stdout «СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=3)». Все команды раздела Двери и три дельта-команды исполнены с заявленными rc; pre_critic rc0 внутри этого листа, отдельно не заявляется. Сырые stdout/stderr/rc общего прогона сохранены записью sdacha revision=critic-fix-1 в evidence.

## Остатки и зависимости

Same-uid субъект не удостоверяется конечной батареей; caller переносит BRANCH из своей живой пин-пары в ORCH_STATE_BRANCH, принадлежность сессии проверяют роль/reviewer. Resolver ветку не объявляет. Произвольные state-ветки вне main/wip/NNN/автор, гонки и GC уже слитого state-WT остаются явно названными границами. Прямой вызов проектного profile_resolver.sh отдельно от next_id.sh ловят adversary/reviewer на реализации; отдельной мутации этого импорта в модели нет. Остатки v1 (compat не включает отдельную батарею 234; submodule-мутация) этой пачкой не расширены и не объявлены закрытыми. Сверка глобального census 235 по чужому 261/1 и обновление контекста после интеграции в свежий main — orchestrator, не скрытое исправление чужого контракта.

Изменения намеренно не коммитятся по текущему заданию; строку владельца в commit пишет только orchestrator. check_staged и обход хуков не запускались. Полный historical check_zones не заявляется. Бэкап дельты и семьи — /tmp/dev-harness-verify/arch262f/.

## Наблюдение процесса для main-журнала

Без номера А, для записи только в main: fetch нескольких ref без destination оставляет FETCH_HEAD на первом, а не последнем ref (наблюдён fatal: path verdicts/critic/contracts-262-v2.md does not exist in FETCH_HEAD, rc128). У задания уже был штатный fallback: fetch critic в refs/tmp/critic262 с явным именем, rc0. Цена — один неудачный Git-вызов; класс — неоднозначный указатель вердикта в задании. Закрыто локальным именованным ref; рекомендация следующему заданию — сразу именовать destination. Общий NABLIUDENIA_ARCHITECT.md в wip не правится.
