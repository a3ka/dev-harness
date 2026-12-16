# Контракт 258 — FAST-TRACK «Две скорости»

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красный канон; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — безопасность дверей закрытия и изменение уставных норм.
АРХИТЕКТУРА: н/п — станционный маршрут, не продуктовая операция.
СДАЧА: fixtures/workshop_project/fast_track_258/SDACHA.md
КОНТЕКСТ: слово владельца R-1012 (kontrol 693c5cc7, 14.12.2026); BASE=e81b6b4dae200c523fa4c60571b9b7cb324a8b20. HANDOFF старее дерева; истина — дерево и очередь kontrol. Сам 258 проходит действующий рисковый регламент, не вводимый им shortcut.

## Существующее

- done_contract.sh:646 проверяет committed HEAD/blob; :657 выбирает файловый accept; :898 sourceCanon/CITATIONS; :908 ПРОВОДКА; :924 consumers; :943 frozen; :1155 класс риска из frozen_text (поиск даже внутри прозы), затем risk-legacy.tsv либо рисковый; :1299 версии и :1322 аннотированный тег. Новая ранняя ветка идёт ПОСЛЕ committed/blob и ДО файлового review, не меняет старую ветку. config/done_forms.json — формы исторических носителей, не формат PR-review; менять его не нужно.
- check_ci_gate.sh R H уже проверяет origin/main, полный CI/check-runs и профильную ci.requiredChecks; переиспользуется без ослабления. profile_resolver.sh неизвестные ключи предупреждает/отбрасывает; profile_get на ошибке возвращает default и НЕ годится для fail-closed scope. project_workflow.sh/next_id.sh уже разрешают workflowPaths. Scope читает committed raw harness.project.json, без второго resolver/default-наследования.
- pre_critic/freeze/check_contract_frozen/check_zones/judge_gate/check_sud_model обслуживают полный маршрут; их код не меняется. Для быстрого НЕ вызываются critic/freeze/adversary/zone-census, sourceCanon/CITATIONS, отдельные PR-носители и проверки их frozen-связи, ПРОВОДКА/consumers полного контракта, архитектурный файловый review. Быстрый CI сохраняет обычные code/test/charter проверки; профильный arch check, если уже обязателен в CI, не отключается. check_charter и аудит Git/API, независимость reviewer, отсутствие локальных непроверенных правок, CI на точном HEAD и аннотированный done-тег сохраняются.
- contracts/, scripts/, fixtures/, registry/plan.tsv и wip/PR просмотрены: fast-track/protectedPaths не реализованы; строка 258 уже зарезервирована, новая plan-строка запрашивается ниже. Открытые PR #1786 (254) и #1528 (168) не дают быстрый маршрут. Переиспользуются семьи 254/256, validate_std, канон census 235 и CI 087/243, не второй механизм суда.
- Прочитаны harness.project.json трёх продуктов: schemaVersion=1, projectLayer.version/profilePath, workflowPaths=.harness/{contracts,verdicts,registry,fixtures,state}, commands, git.canonicalRemote, ci.workflow, sourceCanon; protectedPaths отсутствует во всех. Бэк и агент language=javascript, моб typescript; build/typecheck у агента отсутствуют. Конкретные пути внешней политики ниже подтверждены деревьями продуктов (только чтение).
- Живой read-only GitHub commits/f59d29f3362ec23a56d54998494fabfa3defb1dc/pulls (#1791) подтвердил: list несёт merged_at, но НЕ merged; boolean merged берётся только из detail. Модель/клетки используют эту настоящую форму, не выдуманный API.
- make_task.sh:185–215 различает --kind task|brief, --contract/--task-file и семейную роль; :923–946 выбирает frozen либо draft, :938 отказывает implementer без frozen. TASKFILE — текст задания, не источник класса; MAN_BODY (:1297) и запись TSV (:1310–1342) уже обеспечивают штатный пак/манифест. lib_agent_state.sh и project_workflow.sh оставляются общими читателями, второй state/профиль не заводится.
- spawn_agent.sh:i15_gate (:436–462) требует непустой манифест до mint/dual-control (:507–600); :679 задаёт wip/<NNN>/<автор>, :692–780 создаёт внешний worktree транзакцией. Сегодня i15_gate проверяет наличие, но не происхождение карточки. Номер по-прежнему должен быть выдан авторитетом; карточка не обходит mint, закрытие, изоляцию или занятость ветки.
- zamok_predmeta.sh:782–842 klass_riska принимает только обычный/рисковый; :1469 возвращает rc2 NOT_IMPLEMENTED при отсутствующем пине. spawn-guard.ts:104–108, :494–522 превращает rc2/поломку двери в fail-closed ZAMOK_BROKEN. :1753–1790 frozen нужен классификации reviewer, неизвестный класс считается рисковым, reviewer без adversary отказан. Важная граница факта: рабочая ветка замка (:1471–1487) сама frozen НЕ требует; это не уже существующий отказ «контракт не заморожен». И9 закрывает вход карточки в целом, не выдаёт эту дыру за сохранённый гард. Лимит — config/subject-groups.json (3/3/3), учёт — внешний SOST/uchet.jsonl и SOST/zamki, не новый registry-файл; :1808–1811 превышение даёт предупреждение LIMIT_GRUPPY с записью, НЕ жёсткий отказ. :1947–2027 освобождает держателя штатно. .omp/extensions/spawn-guard.ts и данные лимитов менять не требуется.

- Дельта R-1018: прежняя карточка ТЕСТ — команда без механической связи с изменённым файлом; workflow берётся из committed ci.workflow, registry/ci-steps.tsv объявляет step/key/weight/command. И10 переиспользует check_ci_gate без ослабления и дополнительно связывает committed команду с положительным Actions-свидетельством workflow/job/check-run/шага на H; синтаксис workflow и чужой check-run исполнения не доказывают. Смысл сценария остаётся предмет-сверкой reviewer. Нормы и census генерирует прежний context.py из norms.json и исторических tags.

Обещание: лёгкая поставка закрывается по scope + CI + reviewer одного PR/HEAD без frozen; защищённая или неопределённая область не открывает shortcut. Наблюдение: rc/именованная причина, реальные Git-дельты и тег, API-запросы/ответы; происхождение — committed B/H и reviews PR, не слова карточки. Frozen-обязательства полного пути не меняются; пересечения фиксируются до субъекта.

## Инварианты

И1. Три класса и порядок вводятся дословными нормами раздела «ТЕКСТ НОРМ». Классификация быстрый распознаётся только единственной самостоятельной строкой `КЛАСС РИСКА: быстрый` в преамбуле committed карточки до первого `## `, вне fenced-блоков/цитат; CRLF эквивалентен LF. Дубликат/конфликт/неизвестное значение поля → rc1 FAST_TRACK_CLASS. Отсутствие такой декларации, слово в прозе/цитате/fence → старый полный путь, не fast-тег.

И2. `bash scripts/check_fast_track_scope.sh --repo R --base B --head H`: read-only, rc0 FAST_TRACK_SCOPE только при определённой безопасной области; пересечение → rc1 PROTECTED_PATH с JSON-строкой относительного пути; неопределённость → rc2 NOT_DETERMINED с символическим местом (refs.base/refs.head/profile.base/profile.head/protectedPaths/diff либо JSON-путём внутри репозитория). B/H разрешаются в commits, B предок H. Профиль — regular Git blob на ОБОИХ commits, один JSON-объект без duplicate keys, protectedPaths — непустой массив уникальных шаблонов; оба списка объединяются, рабочая копия/ENV не политика. Изменение harness.project.json само защищено. Имена Git читаются NUL, rename судится как delete+add ОБОИХ концов, удаления тоже судятся; содержимое/цель symlink не разыменовывается: защищённое имя rc1, иначе изменение symlink/gitlink на любой стороне rc2. Пустая дельта rc0 при валидных refs/политике.

И3. Грамматика protectedPaths — top-level ключ массива строк. Пути относительные POSIX, case-sensitive, без ведущего `/`, пустых/`.`/`..` сегментов, завершающего `/`, control-байтов, backslash, `!`, `?`, `[`/`]`, `:`. Литеральные сегменты: Unicode буквы/цифры, ASCII пробел и `._@+-`; `*` внутри сегмента и отдельный `**` — единственные glob-операторы, Git `:(top,glob)` wildmatch (включая ноль каталогов для `**/`). Negation НЕ поддержана: `!` → rc2, не исключение из защиты. CRLF в JSON whitespace допустим, CR/LF внутри значения не допустимы. Сравнение двух данных литеральное; только явно объявленный шаблон участвует в Git glob. Changed Git-имена вне этой path-грамматики (без glob) → rc2, не молчаливый пропуск. AGENTS.md, ROADMAP.md, roles/** и harness.project.json защищены дополнительно независимо от продукта.

И4. `bash scripts/done_contract.sh CARD REASON R` сохраняет CLI. Fast-карточка 15–30 физических строк (последний LF не добавляет строку), поля преамбулы ровно по одному: ЦЕЛЬ, КОД, ТЕСТ, SCOPE, каждое непустое; ТЕСТ начинается `integration ` или `e2e `, это команда реального теста, не unit/mock-свидетельство; форма нарушена → rc1 FAST_TRACK_CARD. Поля не исполняются дверью; реальность результата проверяет reviewer/CI. Scope-строка информационна и никогда не заменяет повтор scope.

И5. Done fast фиксирует HEAD H один раз, читает authoritative GitHub PR этого canonicalRemote: поиск `commits/H/pulls`, ровно один merged PR (непустой merged_at) с head.sha=H и base.repo.full_name=head.repo.full_name=canonical repo, base.ref=main; затем `pulls/N` подтверждает тот же H/B/номер/репозиторий и merged=true. H находится на origin/main; B предок H. Четыре факта: scope(B,H) rc0; check_ci_gate.sh R H rc0 и head_sha каждого check-run=H (успешный CI на H); в `pulls/N/reviews?per_page=100` полный результат с уникальными id, последнее решающее состояние КАЖДОГО reviewer по id (COMMENTED/PENDING не меняет approval), хотя бы один APPROVED commit_id=H не от PR-автора и ни одного актуального CHANGES_REQUESTED; и атомарно созданный аннотированный `done/contracts/NNN/1` на H с причиной. Старый accept до последующего DISMISSED/CHANGES_REQUESTED не годится. Пустой/неполный/битый/двойной JSON, curl failure, HTTP failure, неоднозначный PR, чужой B/H/repo/PR, отсутствие факта → rc1 FAST_TRACK_PR|FAST_TRACK_SCOPE|FAST_TRACK_CI|FAST_TRACK_REVIEW; никаких новых тегов/изменения HEAD. Scope rc2 → done rc2 NOT_DETERMINED. Существующий done/1 → rc1 FAST_TRACK_TAG_EXISTS, не v2. Список reviews менее 100, иначе rc2 NOT_DETERMINED (неполнота без нового pagination-движка). Смысл accept — штатный независимый reviewer с APPROVED на этом PR; отдельный verdict-PR/файл не требуется. Никакого доверия fixture-файлам/ENV.

И6. Изменённые пути ∩ protectedPaths → быстрый запрещён независимо от карточки, reviewer пишет `FAIL: КЛАСС-ЗАНИЖЕН`. check_charter не ослабляется: уставная дельта требует действующую строку владельца в изменяющем коммите; быстрый scope уставные пути не допускает даже с такой строкой. Полный путь обычный/рисковый, legacy-risk и done 250–256 сохраняет прежний смысл.

И7. Батарея строит собственный .git/origin; expected rc/путь/тег и before-снимок в памяти ДО субъекта; будущие собственные и чужие frozen-теги результата не меняют. Невозможность загрузить исторический BASE → rc2 NOT_IMPLEMENTED. Конформный контрпример: реальная Git-история B≤H, документированные профиль/карточка/API, инвариантность к значениям имён/SHA при сохранении отношений и расхождение на таком входе. Негативы грамматики судятся отдельно. Мутации/различающие клетки связаны только кодом; сбой инструмента не поимка.

И8. Scope не пишет репозиторий, index/refs/рабочее дерево или внешние файлы; scratch только TMPDIR. Наружу только whitelist исхода/относительное JSON-имя: никакого stderr Git/curl, абсолютных приватных путей или токенов. Done пишет только штатный тег после всех фактов; никаких промежуточных вердиктов/реестров. Проверка не sandbox для злонамеренного исполняемого субъекта.

И9. Быстрый предмет можно НАЧАТЬ без frozen-контракта через все три штатные двери, по committed карточке формата И1/И4 в своей ветке и профиле предмета; номер, происхождение Git и прежние внешние предпосылки сохраняются.

- (а) `bash scripts/make_task.sh --repo R --role implementer --kind task --contract NNN` → rc0, пак и штатный TSV-манифест вместо отказа при отсутствии frozen. Авторитет — regular committed blob карточки на HEAD данной ветки, не --task-file, ENV, незакоммиченный текст или чужая ветка. Проверяются самостоятельная декларация и форма И1/И4, scope(base,head) rc0 (base=origin/main, head=однократно фиксированный HEAD, оба commit, base≤head), обязательная рисковая область И6 исключает быстрый. Манифест несёт путь и точный Git blob SHA карточки, B/H и исходную ветку; строка TSV `card<TAB><путь><TAB>mandatory<TAB>fast-track:<blob>:<B>:<H>:<ветка>` использует существующий четырёхколоночный носитель. Путь — относительный POSIX в workflowPaths.contracts, basename NNN-*.md; ветка — main либо wip/NNN/<роль>, роль из прежнего алфавита; SHA — полный hex Git object id; TAB/CR/LF внутри поля запрещены, двоеточие — только разделитель provenance, не байт значения. Не-быстрый, отсутствие декларации, слово в прозе/fence/цитате, конфликт, scope rc≠0, заведомо рисковый смысл, чужой или изменённый blob → rc1 «контракт не заморожен», без пака/манифеста. `--kind brief` остаётся обзором только orchestrator, не разрешением запуска. Команда клетки: `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --model --case make-fast` → rc0; `--case make-risky` → rc0 проверенной негативной клетки.
- (б) `bash scripts/spawn_agent.sh --root R --author implementer --nnn NNN` по этому манифесту → rc0 и реальный внешний WORKTREE/BRANCH=wip/NNN/implementer того же Git-проекта, закреплённый на H карточки, в том числе когда make_task шёл из авторского worktree, а spawn — из main. Манифест обязателен: отсутствие → rc1 «нет манифеста make_task»; путь/sha/B/H/ветка повторно сверяются с committed tip исходной ветки, подмена/устаревший sha/не-быстрый без frozen → rc1 «контракт не заморожен», без ветки/worktree/пина. Старые frozen-манифесты остаются совместимы; наличие любого старого TSV само не открывает fast. Команды: `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --model --case spawn-fast`, `--case spawn-no-manifest` и `--case flow-fast` → каждая rc0; последняя проводит одну карточку через make → spawn → --sudit → --osvobodit.
- (в) `bash scripts/zamok_predmeta.sh --sudit --repo R --sostojanie D --zhurnaly J EVENT` → rc0 для честного быстрого пина, START до раздачи; быстрый известен klass_riska и не превращается в «нет frozen/неизвестный рисковый». Слот участвует в общем 3/3/3 учёте и прежнем LIMIT_GRUPPY-предупреждении; `--osvobodit --repo R --sostojanie D --zhurnaly J NNN HOLDER` → rc0 RELEASE только своего сданного/брошенного держателя, живой/чужой держатель отказан как прежде. Страж расширения получает нормальный rc0/именованный rc1, не сломанный rc2. Не-быстрый без frozen не получает карточного допуска ни в одной из трёх дверей (rc1 «контракт не заморожен»); неизвестный класс остаётся рисковым полного пути, не четвёртым shortcut. Отказ карточного допуска рабочего замка без frozen вводится этой ногой явно (см. Существующее), а не объявляется историческим. Команды: `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --model --case lock-limit`, `--case lock-reviewer`, `--case lock-release`, `--case lock-ordinary` и `--case lock-risky` → каждая rc0. Подлинность намерения и скрытая рисковая семантика вне политики — содержательная проверка reviewer, не обещание парсера.

И10. R-1018 вводит две обязательные ноги только быстрого маршрута; обычный/рисковый не меняются.

- (а) В §Порядок судей и класс риска roles/orchestrator.md норма-строка R-1018 и следующая за ней каноническая таблица из «ТЕКСТ НОРМ» содержат ровно пять шагов в данном порядке. Architect/critic/freeze упомянуты только как исключённые в шаге 1, не как исполнители; дополнительных шагов с ними или adversary нет. Таблица вне этой нормы/секции не засчитывается. `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --model --case route-five-steps` → rc0; после проводки `--repo . --case route-five-steps` → rc0, иначе rc1 NORM_MISSING.
- (б) До fast-тега done_contract.sh требует в diff(B,H) добавленный/изменённый regular blob теста из committed поля ТЕСТ; отсутствие, удаление, неизменённый файл и чистое переименование R100 → rc1 FAST_TRACK_TEST_DIFF. Для операционной сверки ТЕСТ имеет вид `integration|e2e <runner> <относительный путь>` (runner=node|python3|bash, shell-кавычки эквивалентны; путь по И3 без glob). Команда без префикса integration/e2e побайтно по argv совпадает с целым одиночным run активного шага committed ci.workflow: job/step if отсутствует либо true, shell bash/sh, working-directory отсутствует либо «.». До тега обязательно ПОЛОЖИТЕЛЬНОЕ API-свидетельство исполнения именно этого шага на том же H: workflow path/name → завершённый успешный Actions run с head_sha=H и event=pull_request|push, разрешённым committed триггером → соответствующий именованный job → его check_run_url/id и одноимённый успешный completed check-run с head_sha=H → completed/success данного шага job. workflow_dispatch/schedule-only, отсутствующее/неполное свидетельство, другой workflow/job, старый head, pending/failure/neutral/skipped job/check/шаг → rc1 FAST_TRACK_TEST_CI, без тега/изменения refs. Registry step, текст workflow, комментарий/name/env/echo или посторонний успешный check-run не заменяют эту связь; динамический/обёрнутый вызов без прямого свидетельства отказан. Рабочая копия не источник. Механика доказывает наличие изменённого blob и исполненного шага, не его внутренний сценарий/утверждения: пустой файл/нет утверждений различает reviewer с FAIL: FAST_TRACK_TEST. `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --model --case done-test-dispatch-unrelated`, `--case done-test-ci-pull-request`, `--case done-test-ci-push`, `--case done-test-check-stale-head`, `--case done-test-code-only`, `--case reviewer-real-test`, `--case done-test-ordinary`, `--case done-test-risky` → каждый rc0 (ожидаемые отказы и честные соседи); те же `--repo .` после реализации/норм → rc0.

## ТЕКСТ НОРМ

Адрес правок — orchestrator после freeze, отдельным уставным коммитом по R-1012/R-1018; architect не пишет строку разрешения и сами роли. Следующие три нормы — дословный текст, единый источник fixtures/workshop_project/fast_track_258/norms.json.

<!-- BEGIN NORMS -->
### AGENTS.md §5 Порядок работы

Две скорости (R-1012). КЛАСС РИСКА: быстрый|обычный|рисковый. Рисковый ОБЯЗАТЕЛЕН для прав/ролей БД и RLS, авторизации/безопасности, денег/платежей, ПД/health и согласий, GDPR-удаления и боевой отправки юридически значимых действий (NAFI § 34d, Kfz-Zulassung, физические письма): контракт → критик → freeze → код/CI → адверсарий → ревьюер → main/done. Быстрый допустим для UI/экранов моба, стыковочных задач AGENT-HOST/8 каналов bindings/STEND-AGENT, адаптеров API и багфиксов только вне рисковой области: карточка 15–30 строк → код и реальный интеграционный/E2E-тест → быстрый CI и один независимый ревьюер того же PR/HEAD → merge main и done/contracts/NNN/1. Для быстрого нет критика, freeze, адверсария, zone-census, CITATIONS и отдельных PR-носителей вердиктов; это не отменяет check_charter, аудит, CI и accept на HEAD. До релиза FAST-TRACK код/тесты по карточке писать можно, merge/done быстрым маршрутом нельзя; уставные разрешения не обходятся.

### roles/orchestrator.md §Порядок судей и класс риска

FAST-TRACK R-1012: явный класс быстрый закрывается по scope, CI и независимому reviewer одного PR/HEAD; полный путь обычный/рисковый сохраняется. Класс берётся из самостоятельной декларации committed карточки, не прозы; обязательные рисковые области перечислены в AGENTS.md §5. Карточка 15–30 строк содержит ЦЕЛЬ, КОД, ТЕСТ integration|e2e и SCOPE. Для быстрого предмета make_task строит манифест с путём и sha committed карточки вместо frozen-контракта, spawn_agent строит по нему пин-worktree, zamok_predmeta учитывает предмет и сохраняет штатные лимиты, --sudit и --osvobodit. check_fast_track_scope.sh --repo R --base B --head H сверяет protectedPaths; rc1 запрещает быстрый, rc2 NOT_DETERMINED останавливает закрытие с названным местом. После зелёного CI и APPROVED независимого reviewer на HEAD того же PR merge/done допускается только установленным FAST-TRACK из harness-stable; отдельный PR вердикта не нужен. При отсутствии явного быстрого класса действует прежний порядок, отсутствие legacy-записи означает рисковый.

FAST-TRACK R-1018: маршрут КЛАСС РИСКА: быстрый выполняется строго по следующей таблице из пяти шагов.

| Шаг | Маршрут «быстрый» |
| --- | --- |
| 1 | короткая карточка оркестратора без architect/critic/freeze |
| 2 | implementer: код + тест |
| 3 | быстрый CI |
| 4 | 1 reviewer в тот же PR |
| 5 | merge + done_contract.sh |

### roles/reviewer.md §Предмет-сверка

FAST-TRACK R-1012: при занижении класса отказываю FAIL: КЛАСС-ЗАНИЖЕН; accept даю на точный HEAD того же PR после реального integration/E2E. Проверяю не только protectedPaths, но смысл изменений против обязательного рискового перечня AGENTS.md §5; пересечение защищённых путей или рисковая семантика исключают быстрый класс независимо от карточки. APPROVED на GitHub PR — accept быстрого маршрута; при новой голове требуется новый accept. Уставные правки без действующего РАЗРЕШИЛ-ВЛАДЕЛЕЦ не принимаю; CI, аудит и тег done не отменяются.

FAST-TRACK R-1018: в PR обязателен добавленный/изменённый тест, исполняемый CI; проверяю, что он реально исполняет сценарий карточки, а не является пустышкой; при отсутствии теста или пустышке отказываю FAIL: FAST_TRACK_TEST. До done требуется положительное свидетельство исполнения соответствующего CI-шага на точном HEAD этого PR; текст workflow и успешный check-run другого workflow/job его не заменяют.
<!-- END NORMS -->

## Приёмочный критерий

B = `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh`. Команды последовательны, TMPDIR — новый системный mktemp вне /home/harness, PYTHONDONTWRITEBYTECODE=1; shellcheck задан VALIDATE_STD_SHELLCHECK. Synthetic API — только транспорт границы; Git/production CLI настоящие; это не живое свидетельство GitHub approval/CI.

- Дано модель и адресные мутации; когда B --model и B --stabs; тогда rc0 FAILURES 0 и rc0 ZHIVYH 0, каждое NAMED_RED True HONEST_NEIGHBOR True. Нулевая выборка и авария субъекта не зелень.
- Дано BASE без production; когда B --repo .; тогда rc1 RED SUBJECT_MISSING на scope-клетках и честные красные fast-done; после реализации та же команда → rc0 FAILURES 0. Полный точный список исходных красных клеток генерирует verify.py в evidence.json, не ручная сводка.
- `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --repo . --case scope-safe` → красная: SUBJECT_MISSING
- Правило: B --catalog; B --sintaksis; python3 -B fixtures/workshop_project/fast_track_258/context.py; bash scripts/check_spec_ready.sh . contracts/258-fast-track.md; bash scripts/check_provodka.sh --grammar . contracts/258-fast-track.md; bash scripts/check_threat_model.sh . contracts/258-fast-track.md; bash scripts/check_precision_gate.sh . contracts/258-fast-track.md; bash scripts/check_sdacha.sh . contracts/258-fast-track.md --run — каждый rc0.
- Правило сохранения после реализации: B --compat --repo . → rc0: побайтно неизменные fixtures 250–256 и scoped `verify_antiplacebo.sh --scope done_contract`, `--scope check_charter`, `--scope check_contract_frozen`, `--scope check_zones`; это не повторная постановка исторических done-тегов. Исторический BASE и собственный мир исключают будущие refs из оракула.
- Дано проводка CI orchestrator; когда step check:fast-track-258-family-selftest запускает B --repo ., --model, --stabs, --catalog, --sintaksis и context.py; тогда каждый rc0, gen_ci_steps.sh --check rc0. До реализации --repo . карантинится по прецеденту 256, снимается до done. Полный check_provodka и pre_critic выполняет orchestrator на финальном кандидате с внесёнными нормами. Эта станционная пачка НЕ fast.

## Внешний интерфейс и предпосылки

ПРЕДПОСЫЛКИ:
- setting Станция: существующие bash/git/python3/jq/curl/jsonschema и pinned shellcheck. GitHub API/read PR reviews и отдельная от автора PR учётная запись reviewer с правом APPROVED — обязательная предпосылка orchestrator; доступность аккаунта здесь не измерена, отсутствие останавливает fast, не допускает self-approval. Новых секретов в дерево не вносится; недоступность API — отказ, не локальный fallback.
- setting Продукты: сессии Complior-back/Complior-mob/Complior-agent вносят top-level protectedPaths как JSON array<string> по спискам product_paths.json этой семьи и ревьюируют полноту с обязательным рисковым перечнем; станция их harness.project.json не редактирует. Отсутствие/пустота → rc2, fast merge/done до этого невозможен. Хозяева — соответствующие продуктовые orchestrator/reviewer.
- setting Релиз harness-stable с этой реализованной дверью выпускает consultant; до релиза продукт пишет код/реальный тест по карточке сразу, но merge/done fast НЕ разрешён. Хозяин — consultant.

<!-- BEGIN PRODUCT PATHS -->
- Complior-back harness.project.json protectedPaths: `["migrations/**", "server/infrastructure/migrations/**", "server/infrastructure/deployment/**", "server/src/auth/**", "app/api/account-sessions/**", "app/api/session/**", "app/application/session/**", "server/infrastructure/billing/**", "app/api/data-rights/**", "app/application/data-rights/**", "app/application/profile/**", "app/application/disclosures/**", "app/api/profile/**", "app/api/disclosures/**", "app/application/post/**", "server/infrastructure/providers/**", "server/src/handlers/submit-deadline-intent.js"]`.
- Complior-mob harness.project.json protectedPaths: `["mobile/src/auth/**", "mobile/src/features/auth/**", "mobile/src/features/recovery/**", "mobile/src/features/onboarding/**", "mobile/src/features/profile/f0-personal-data-screen.tsx", "mobile/src/features/profile/f0-bank-connections-screen.tsx"]`.
- Complior-agent harness.project.json protectedPaths: `["worker/app-ports/client/http-transport.js", "worker/run-context/factory.js"]`.
<!-- END PRODUCT PATHS -->

## Модель угроз

ЗАЩИЩАЕТ:
- От занижения класса через слова карточки или вычитание защищённого имени: committed политика обеих сторон, NUL Git diff и fail-closed неопределённость.
- От закрытия без CI либо независимого accept именно своего PR/HEAD: Git/API факты до единственного тега, негативы каждой ноги отдельно.
- От утраты полного маршрута и уставного разрешения: ранняя ветка только явного класса, прежний код и адресные регрессионные прогоны.

НЕ ЗАЩИЩАЕТ:
- От неполноты product protectedPaths и новой рискованной семантики в ранее безопасном файле: список сопровождают продуктовые сессии, содержательное занижение ловит reviewer.
- От скомпрометированных Git/PATH/харнесса/GitHub/учётной записи reviewer и same-uid TOCTOU: доверенная среда и независимый reviewer, не песочница конечных фикстур.
- От отсутствия релиза harness-stable и реального интеграционного/E2E окружения продукта: consultant выпускает релиз, продуктовый reviewer проверяет настоящий эффект теста.
- От подлинности карточки как намерения владельца и скрытого рискового смысла за безопасными словами/путями: Git доказывает версию и принадлежность, намерение и смысл проверяет независимый reviewer; явное рисковое содержание карточки не даёт fast-допуска.
- От пустышки, отсутствия утверждений, недостижимого сценария внутри теста и качества его проверок: diff и положительная связь workflow/job/check-run/шага на H не доказывают, что именно выполнил шаг внутри теста; независимый reviewer сверяет реальное исполнение сценария карточки и отказывает FAIL. Непрямые/динамические команды не угадываются, а отказываются FAST_TRACK_TEST_CI.
ПОТРЕБИТЕЛЬ scripts/check_spec_ready.sh: bash scripts/check_spec_ready.sh . contracts/258-fast-track.md
замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv

## Зоны и исполнение

ЗОНА architect: contracts/258-fast-track.md fixtures/workshop_project/fast_track_258/
ЗОНА implementer: scripts/check_fast_track_scope.sh scripts/lib_fast_track.py scripts/fast_track.schema.json scripts/done_contract.sh scripts/make_task.sh scripts/spawn_agent.sh scripts/zamok_predmeta.sh
ЗОНА orchestrator: AGENTS.md roles/orchestrator.md roles/reviewer.md registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок самого 258: architect → один critic → freeze → implementer → нормы/CI orchestrator → adversary (действующий рисковый маршрут) → reviewer → main/done → consultant harness-stable. Продуктовые файлы, ROADMAP, registry/plan.tsv, чужие frozen/fixtures не правятся. lib/schema прямо обслуживают только scope/card/PR и карточный допуск трёх дверей; общие lib_agent_state/project_workflow/lib_closed_subject и config/subject-groups.json переиспользуются без правок, новых общих API/реестров нет.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/258-fast-track.md — 993 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/ — 054 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/ — 055 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/ — 105 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 038 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 094 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 168 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 181 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 184 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 187 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 201 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 223 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 224 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 226 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 231 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 236 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 247 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 248 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 255 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 992 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 996 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 095 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 103 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 136 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 161 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 166 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 168 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 169 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 170 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 184 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 187 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 203 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 226 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 229 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 234 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 235 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 996 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 016 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 019 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 023 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 086 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 095 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 103 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 161 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 184 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 199 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 234 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/spawn_agent.sh — 235 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 140 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 154 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 167 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 171 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 180 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 199 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 208 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 211 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 229 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 233 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 234 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 235 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 239 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 246 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: AGENTS.md — 002 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: AGENTS.md — 010 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: AGENTS.md — 011 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: AGENTS.md — 027 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: AGENTS.md — 028 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: AGENTS.md — 074 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: AGENTS.md — 115 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: AGENTS.md — 166 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: AGENTS.md — 998 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 005 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 008 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 010 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 011 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 012 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 015 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 026 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 027 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 028 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 029 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 031 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 037 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 038 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 050 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 061 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 068 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 069 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 072 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 074 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 094 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 095 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 099 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 100 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 104 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 124 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 166 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 167 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 169 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 171 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 172 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 182 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 186 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 188 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 192 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 199 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 215 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 222 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 229 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 237 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 244 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 246 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 252 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 998 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 005 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 008 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 011 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 015 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 027 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 038 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 050 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 166 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 188 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 192 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 206 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 229 только 258; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: roles/reviewer.md — 246 только 258; остальное неизменно
<!-- END FROZEN CENSUS -->

## Проводка

ПРОВОДКА:
- guard=scripts/check_fast_track_scope.sh
- guard=scripts/done_contract.sh
- guard=scripts/make_task.sh
- guard=scripts/spawn_agent.sh
- guard=scripts/zamok_predmeta.sh
- role=roles/orchestrator.md «FAST-TRACK R-1012: явный класс быстрый закрывается по scope, CI и независимому reviewer одного PR/HEAD; полный путь обычный/рисковый сохраняется.»
- role=roles/reviewer.md «FAST-TRACK R-1012: при занижении класса отказываю FAIL: КЛАСС-ЗАНИЖЕН; accept даю на точный HEAD того же PR после реального integration/E2E.»
- role=roles/orchestrator.md «FAST-TRACK R-1018: маршрут КЛАСС РИСКА: быстрый выполняется строго по следующей таблице из пяти шагов.»
- role=roles/reviewer.md «FAST-TRACK R-1018: в PR обязателен добавленный/изменённый тест, исполняемый CI; проверяю, что он реально исполняет сценарий карточки, а не является пустышкой; при отсутствии теста или пустышке отказываю FAIL: FAST_TRACK_TEST. До done требуется положительное свидетельство исполнения соответствующего CI-шага на точном HEAD этого PR; текст workflow и успешный check-run другого workflow/job его не заменяют.»

## Запрос строки плана

Owner-каналу: добавить строку 258 «FAST-TRACK — Две скорости: быстрый класс, scope protectedPaths, done по CI/reviewer одного PR/HEAD»; зависимости — слово R-1012, реализация станции до релиза harness-stable, продуктовые protectedPaths до fast merge/done; исполнитель станция, внешняя проводка продуктовые сессии/consultant. registry/plan.tsv этой пачкой не меняется.

## Незаполненные требования:
нет
