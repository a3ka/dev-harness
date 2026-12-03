# Контракт 124 — push продукта: единственный открытый PR реализации (v3)

КЛАСС ЗАДАЧИ: смешанный — контракт и красная приёмка architect; production после слова владельца, критика и freeze — implementer по routing.
КЛАСС РИСКА: обычный — меняется публикация/замена PR в прежнем доверенном контуре; авторизация пользователей, credential, безопасность продукта, деньги, ПД/health и юридически значимые действия не меняются. Идентификатор публикации — не новый способ авторизации. Merge-допуск не меняется.
ПРОДУКТ: станция
АРХИТЕКТУРА: н/п — дверь ядра, продуктовая модель/sourceCanon не объявлены.
СДАЧА: fixtures/workshop_project/push_produkta_124/V3-SDACHA.md
ПРЕДПОСЫЛКИ:
- setting Python 3 и jsonschema (Draft 2020-12), git/jq/gh, доступ gh к каноническому продукту.
- setting Единый HOME и локальная ФС с flock для всех штатных публикаций станции.
- setting Каноническая schema поставляется вместе с дверью. Новых GitHub secrets/variables/environments/settings не требуется.

КОНТЕКСТ: продолжение существующей publication-линии по слову владельца в плане 225: «Это определённое решение, но ещё не внедрённый запрет — надо дойти до разработки такого запрета». Обещание v3 — отказ ДО второго create, наблюдение — rc/причина, весь набор Git refs, таблица PR, история замены и число create настоящей двери. Это поведенческая приёмка, не вывод из названия ветки или строки роли.
КОНТЕКСТ: R-0455 и frozen/contracts/124/2 сохраняются по смыслу: merge продуктового PR — ведущая сессия сама по §Автономия. Дверь merge не делает. Этот файл — проект следующего полного текста, НЕ разрешение редактировать frozen и НЕ утверждение, что механизм уже установлен.

## Существующее

Срез кода — main 820199cbeaab2446718a6da36ba9c7ed67f9f231; источники проверены непосредственно.

| Источник | Уже решает | Не решает / повторно не строим |
|---|---|---|
| scripts/push_product.sh:40–78 | Замкнутая грамматика argv, ветки, sha, title, body-file | Не знает subject/frozen/phase |
| scripts/push_product.sh:87–121 | Канон через profile_resolver.sh с HARNESS_PROJECT_LAYER_ROOT клона; харнесс запрещён; HEAD == sha | origin/title не являются идентичностью реализации |
| scripts/push_product.sh:123–167 | Только sha:refs/heads/branch, no-force/no-tags/no-submodules, запрет URL/remote перенаправлений | Не PR-lock |
| scripts/push_product.sh:169–190 | OPEN head→main reuse, иначе create | Другая head-ветка создаёт второй PR; list→create не заперт |
| scripts/gitw:1–11,175–183 | Цель git-обмена, тот же эффективный канон | Не refspec/PR-дверь; не менять 045/996 |
| scripts/zamok_predmeta.sh:929–1042,1687–1771 | START/OBJECT, pinned frozen владельца, annotated tag, предковость и версия; различает объект работы и вердиктный хвост | Не взаимное исключение публикаций в GitHub; START не становится PR-reservation |
| scripts/pre_judge.sh:282–338,341–355 | Опубликованный носитель, общий OBJECT resolver, отдельный точный runtime-checkout | Не доказательство единственности OPEN PR |
| scripts/done_contract.sh:817–835,1119–1143 | Последний frozen отдельно, done-k = max(done)+1 | k НЕ frozen-v; нельзя строить ключ по k |
| registry/closed-without-done.tsv | NNN + TAB + текст причины; доставлен/ненужен/заменён/не-начат различимы текстом | Не schema реестра PR и не identity фазы |
| contracts/235-zakryt-spawn.md:22–42 | Закрытый номер не стартует, отдельный closure-допуск | Не запрет второго открытого носителя; 235 не расширяем |
| red_124.sh, model/push_product.sh, dvoyniki/ | Существующая bash-семья, реальный Git, PATH-double gh, снимок в памяти | В базе НЕТ probe.py/build.py/reference.py; новые файлы — добавление, не переписывание прежних клеток |
| roles/orchestrator.md; scripts/gen-harness.ts | §Автономия, генерация .omp/agents/orchestrator.md | Не переносить accept между OBJECT |
| registry/contracts.tsv; scripts/replace_line.sh:202–228; scripts/done_contract.sh:817–835 | Реестр NNN → annotated tag-object; путь реестра по workflowPaths.registry; численный максимум живых frozen-v, не первая строка и не done-k | Эти источники уже задают действующую редакцию; второй способ выбора версии не вводится |

Caller-сверка базы: scripts/ не содержит другого исполняющего caller push_product; адресная норма находится в roles/orchestrator.md:368 и производной .omp/agents/orchestrator.md:371. В ЭТОМ снимке оба хвоста ещё «консультант или владелец», несмотря на смысл frozen 124/2. Поэтому реализация должна доставить уже утверждённый v2-хвост вместе с новой identity-частью; v3 не пересматривает исполнителя merge. CI-носитель — registry/ci-steps.tsv:123, check:push-produkta-124-family-selftest; его v3 subject-маршрут — legacy.py, не отключение прежних утверждений.

Дословная граница frozen 124/2 §Рассмотренные варианты: «Расширить gitw push-ом продукта и PR — отклонено: gitw судит цель обмена argv-разбором (045, заморожен), refspec/PR не его предмет; расширение меняет замороженные 045/996 ради другого класса.»

Проверенный blob frozen/contracts/124/2:contracts/124-push-produkta.md — 8039a80c377ffb7f9d5b31c41e03c1210e3645a7; сокращение df61cab2f во входном задании с ним не совпало. Текст читается по тегу, не подгоняется под сокращение. harness-stable/12^{commit} = 3b8b871660af50e2396ea784d99c65557e904929, это НЕ main указанного среза; наличия нового guard в установленном ядре не заявляем.

Общий статусный словарь: done (с отдельным frozen-v), ЗАКРЫТ-ДОСТАВЛЕН без done по слову владельца, ЗАКРЫТ-НЕНУЖЕН, ЗАКРЫТ-ЗАМЕНЁН/ЗАКРЫТ-НЕ-НАЧАТ — разные основания. ПАУЗА не закрытие. Закрытие #1168 как носителя не закрывает backend225. Ни одна из этих записей не заменяет точные repo/subject/frozen/phase в публикации; новый status-reader здесь не заводится.

## Предмет и граница v+1

Меняется ровно один результат: у реализации один действующий OPEN-носитель на ключ K = (канонический repo, subject, ДЕЙСТВУЮЩИЙ frozen tag-object, phase), независимо от имени head-ветки. Для одного repo/subject/phase действующий frozen единственный, а не произвольно объявленный в PR. Не новый номер и не часть 235. В v2 были неизменны дверь и грамматика, менялся только исполнитель merge; добавлять этот guard под видом реализации v2 нельзя.

Место проверки — scripts/push_product.sh после прежних г1–г6 и ДО г7 push/г8 create. Там уже известны canonical repo и проверенный sha, а побочные эффекты ещё не начались. Взаимное исключение охватывает повторное чтение GitHub, решение, явную замену, push и create; проверка лишь перед create без общей критической секции недостаточна. Дополнительная публичная дверь и новый reader START/done не нужны.

Интерфейс сохраняет пять имён флагов:

    bash scripts/push_product.sh --repo <клон> --branch <ветка> --sha <sha40> --title <текст> --body-file <файл>

Изменение грамматики v3 ЯВНОЕ: файл тела теперь обязателен для публикации адресованного предмета; отсутствующая identity не уходит через legacy create. Никакого allow-legacy/ENV-bypass. Первая строка файла — ровно `<!-- publication-124: <JSON object> -->`, дальше свободное человеческое тело. Терминатор привязан к концу первой строки; маркер в цитате/другом разделе не считается. Второй identity-маркер и duplicate JSON keys отвергаются. JSON-ключи и алфавиты — единственный schema-канон fixtures/workshop_project/push_produkta_124/publication.schema.json, Draft 2020-12; порядок ключей и допустимые JSON-пробелы не значимы.

Поля: subject — три цифры; version — положительная десятичная строка; frozen/object — полные lowercase sha40; phase ∈ {contract, implementation, judgement}; obligations — непустой уникальный список идентификаторов критериев из замкнутого алфавита schema; необязательный replaces — положительный номер старого PR в ТОМ ЖЕ canonical repo. Дополнительных полей нет. repo берётся только из эффективного профиля, а не из тела. Непроверенные title/branch не выводят phase/subject/version.

В клоне по точному refs/tags/frozen/contracts/subject/version должен находиться annotated tag-object == frozen; его commit — предок --sha, object == --sha == проверенный HEAD. Нужные теги и реестр доставляют штатным git-обменом; дверь их не fetch-ит. Действующая редакция определяется совместно строкой NNN → tag-object реестра и vmax = численным максимумом живых refs/tags/frozen/contracts/NNN/*, как в done_contract/replace_line; сравнивается tag-object, НЕ peeled commit. Единственная каноническая строка имеет вид `NNN → sha40`; отсутствующая/неразбираемая/повторная строка не становится пустым реестром. Путь — `<repo>/<эффективный workflowPaths.registry>/contracts.tsv` из того же profile_resolver: на станции `registry/contracts.tsv`, у продукта по его профилю, например Complior-mob `.harness/registry/contracts.tsv`. Источник — клон публикации, не реестр установки харнесса, не origin и не тело PR. Путь вне клона запрещён. Межрепозиторная модель–продукт не сливается в один ключ: repo — репозиторий ПУБЛИКАЦИИ.

Сверка происходит под тем же repo-lock ДО чтения OPEN/любых push/comment/close/create. Нет/не читается реестр или строка subject — rc 2 `PUBLICATION_REGISTRY_UNAVAILABLE`. Реестр не равен annotated tag-object на vmax, перечень тегов не читается или максимум недоступен — rc 2 `PUBLICATION_REVISION_DIVERGED`, без угадывания. При согласованных источниках заявленные frozen/version обязаны равняться действующим, иначе rc 1 `PUBLICATION_REVISION_STALE`, до create. Отсутствующий собственно pinned tag по-прежнему даёт identity-отказ И7.

## Инварианты

И1. Все прежние транспортные ограничения сохраняются: канон только через профиль/резолвер (не origin/константу), запрет харнесса, protected main/master/HEAD, refspec-инъекций и управляющих title-байтов, буквальные сравнения, sha40 == HEAD; только sha:refs/heads/branch, no-force/no-tags/no-submodules, запрет URL/remote перенаправлений. Проверяются все refs всех remotes, не одна ветка. Токен не читается дверью и не попадает в её вывод/argv/файлы. Нет gh/входа gh — прежний rc 2 до push. Ошибки г1–г6 побеждают новую ступень.

И2. В заявленном ниже периметре |OPEN(repo, subject, phase)| ≤ 1: один допустимый K использует только действующий frozen. Устаревший OPEN того же repo/subject/phase также занимает место и не игнорируется как «другой K». Список OPEN PR канонического repo читается полностью, со всеми страницами, через gh api --paginate --slurp repos/<repo>/pulls?state=open&per_page=100. Сопоставление структурное по своей metadata, не поиск подстроки. Ошибка сети/разбора/неполные данные не становятся пустым списком. Неидентифицированный старый OPEN PR — именованный identity-отказ, не автоматический обход и не ложное объявление дубликатом.

И3. Повтор того же carrier (тот же действующий K, head-ветка и OBJECT) возвращает существующий PR и rc 0 с прежней формой «существует», не вызывает create и не меняет историю. Тот же title/sha при другой ветке не означает тот же carrier. Смена OBJECT или frozen у той же ветки не наследует accept и требует явной замены. contract/implementation/judgement, другой subject и другой repo не ложные дубли; произвольная старая frozen не разрешённый независимый K.

И4. Другой carrier при занятом K без replaces == номер действующего PR: rc 1, stderr ровно `push_product ОТКАЗ: PUBLICATION_DUPLICATE` + LF, stdout пуст. До этого отказа нет create/push/close, все refs и PR неизменны. Уже существующая множественность не выбирает произвольного победителя — тот же отказ.

И5. Явная замена: тот же repo/subject/phase, новый frozen только действующий, replaces указывает единственный OPEN PR (включая устаревшую редакцию), его obligations — подмножество новых; иначе rc 1 `PUBLICATION_REPLACEMENT_OBLIGATIONS`. Дверь сохраняет старые body, frozen, OBJECT и reviews; дописывает старому PR историю с previousObject, новым OBJECT, веткой и obligations; затем закрывает старый PR и ТОЛЬКО после успешного close публикует новый. На новом нет перенесённых accept; судьи/CI и §Автономия заново судят новый OBJECT. Новый PR сам хранит replaces. Чужой repo/subject/phase, merged PR или произвольный closed PR не являются заменой.

И6. После сбоя create уже закрытый старый PR не открывается автоматически: повтор разрешён только при совпадающем сохранённом переходе (ветка, OBJECT, obligations, previousObject), том же repo/subject/phase и действующей новой редакции; иначе rc 1 `PUBLICATION_REPLACEMENT_INVALID`. Ошибка comment — нет close/create; ошибка close — разрешена только дописанная история, старый PR остаётся OPEN, create отсутствует. Ошибки GitHub дают rc 2 `PUBLICATION_GITHUB_UNAVAILABLE`; неуспех create/push сохраняет прежнюю именованную транспортную ошибку, никогда rc 0.

И7. Недоступные/неконформные identity, отсутствующий schema/runtime/пин, неразбираемый ответ identity — rc 2, stdout пуст, stderr ровно `push_product NEEDS_ENV: PUBLICATION_IDENTITY_UNAVAILABLE` + LF. Нет попытки create «наугад»; нет legacy fallback. Имена ошибок И5/И6 и PUBLICATION_REVISION_STALE печатаются с `push_product ОТКАЗ: ` и LF; ошибки GitHub/реестра/сверки vmax — с `push_product NEEDS_ENV: ` и LF. Все отказы текущей редакции сохраняют refs и PR, stdout пуст.

И8. Периметр единственности: штатные вызовы двери ОДНОЙ станции, ОДНОГО uid/HOME, на одной локальной ФС с общим lock inode для canonical repo (ASCII lowercase). Каталог $HOME/.local/state/dev-harness/publication-124, имя lock = sha256(lowercase repo) + .lock; clone/branch/TMPDIR не входят в имя. flock удерживается до завершения list/замены/push/create; файл lock не удаляется между вызовами. Два независимых клона в этом периметре получают один create и один PUBLICATION_DUPLICATE. Это НЕ межмашинная транзакция GitHub.

Успех: rc 0, stdout ровно `push_product ОК: <repo> <ветка> <sha> PR <url> создан|существует` + LF; URL той же канонической пары repo. Merge дверь не выполняет.

## Совместимость и демаркация

Конформная публикация — прежние г1–г6 плюс schema-identity, удостоверенный pinned tag ДЕЙСТВУЮЩЕЙ редакции, согласованные реестр/vmax и предметный body. Контрпример валиден, если реализация инвариантна к значениям и расходится на конформном входе; неизвестный runtime/битый тест не считается пойманным дефектом. Отсутствующая identity, старая редакция и недоступный/расходящийся реестр — отдельные отрицательные входы, не разрешённые режимы.

Замороженные обязательства 045/996 не меняются: gitw, профили, auth и цели обменов прежние. 235 не меняется; 140/208/211/229 не меняют START, OBJECT, бюджет/очерёдность суда. Дверь не объявляет phase по роли автора. Новый carrier не переписывает старые вердикты.

Новая обязательность identity несовместима с прежними положительными примерами без body-file. Нельзя одновременно обещать fail-closed на отсутствующую identity и прежний положительный no-body create. Это ЯВНО входит в санкционируемую v3-границу: production-вызовы и норма роли переходят на body-file. legacy.py мигрирует только входы неизменённой red_124.sh: даёт конформный pinned tag/body и реестр, явно классифицирует прежний unrelated PR другой фазой и подключает новый API-double с прежним TSV-представлением. Даже прямой clean-env вход получает body-file в argv, без ENV-маркера/обхода guard. Прежние ожидаемые rc, причины, ref/PR/token-сверки, мутации и их связи исполняются без изменений; raw историческая семья тоже сохранена. Это не legacy-допуск в production.

## Батарея и приёмка

W = `python3 -B fixtures/workshop_project/push_produkta_124/probe.py`.

Настоящий Git с отдельными .git и управляемыми bare каждого мира; прежний dvoyniki/git переиспользован, gh_publication.py предоставляет публичные API/PR-операции через PATH и НЕ запрещает дубли вместо субъекта. Ожидания rc/refs/PR фиксируются в памяти до субъекта. Старые reviews привязаны к старому OBJECT; после проверяется отсутствие accept на новом. Набор кейсов и все адресные связи живут в коде/--catalog, не замораживаются перечнем в контракте. --model собирает честную fixture-only модель поверх явно закреплённого Git-коммита транспорта, не production-патч. Модель не читает fixture knobs/таблицу ожиданий. Недоступный снимок — rc 2 NOT_IMPLEMENTED. Чужие frozen-теги не меняют результат; более поздний собственный frozen требует согласованного обновления реестра и новой pinned публикации, иначе отказ, а не историческая зелень. --baseline-model предъявляет только прежнюю reference.py из d47de4221 на новых входах для воспроизводимой красной стороны.

Н-39 дословно: стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды.

- Дано база main 820199cbe; когда W --repo .; тогда rc 1, duplicate-branch показывает PR_BEFORE=1 PR_AFTER=2 CREATE=1 при ожидаемом PUBLICATION_DUPLICATE. Парный мир first — rc 0; после реализации полный тот же прогон rc 0, KRASNYE=0, все отказы до второго create.
- Дано честная модель; когда W --model; тогда rc 0, KRASNYE=0: идемпотентность, раздельные фазы/репо/subject, действующий frozen, отказы старому frozen и расхождению/недоступности реестра, явная замена в том числе устаревшего OPEN с историей, её отказы/восстановление, identity/сеть и два клона. Негативные пары и структурные эффекты судятся тем же оракулом, не только rc.
- Дано ошибка прежней ступени г1–г6 одновременно с отсутствующей identity; когда W --model (после реализации также W --repo .); тогда батарея rc 0 на этом свойстве: субъект возвращает прежние rc/причину, stdout пуст, push/create отсутствуют, refs/PR неизменны. Парный вход с пройденными г1–г6 и отсутствующей identity даёт субъекту rc 2 PUBLICATION_IDENTITY_UNAVAILABLE без эффектов. Конкретные входы и адресные мутации задаёт код каталога.
- Дано согласованные реестр/vmax и OPEN действующей редакции; когда публикация того же subject/phase пинит старый frozen; тогда W --repo . после реализации rc 0 как батарея, наблюдаемый субъект rc 1 PUBLICATION_REVISION_STALE без второго create. При действующем frozen в пустом scope субъект rc 0; устаревший OPEN требует явного replaces. Реестр/vmax расходятся — субъект rc 2 PUBLICATION_REVISION_DIVERGED; реестр отсутствует/нечитаем — rc 2 PUBLICATION_REGISTRY_UNAVAILABLE; тот же прогон батареи rc 0. На d47de4221 W --baseline-model --cell revision-stale и W --repo . --cell revision-stale → каждый rc 1 с фактическим CREATE=1. Собственные замеры перечислены в листе, не объявляются реализацией production.
- Дано адресные мутации; когда W --stabs; тогда rc 0, ZHIVYH=0 после обязательного честного контроля; каждая LINK исполнена отдельно. Живой стаб — rc 1; runtime/неприменимый якорь — rc 2, не поимка.
- Правило каталога/формата; W --catalog и W --sintaksis — каждый rc 0, непустые CELL/LINK, Python ast.parse и настоящий JSON Schema validator. После реализации bash -n scripts/push_product.sh и pinned shellcheck scripts/push_product.sh — каждый rc 0.
- Дано историческая семья; когда bash fixtures/workshop_project/push_produkta_124/red_124.sh --model; тогда rc 0; на базе 820199cbe raw production также rc 0. Когда python3 -B fixtures/workshop_project/push_produkta_124/legacy.py --repo .; тогда rc 0 на базе и после реализации v3: прежние транспортные критерии зелёные на конформных новых входах без legacy bypass. Саму семью и её старые стабы не менять.
- До critic после санкции и подстановки этого проекта: bash scripts/check_sdacha.sh . contracts/124-push-produkta.md --run; bash scripts/check_provodka.sh --grammar . contracts/124-push-produkta.md; bash scripts/pre_critic.sh --repo . contracts/124-push-produkta.md — каждый rc 0. До done: bash scripts/check_provodka.sh . contracts/124-push-produkta.md; npm run check:gen — каждый rc 0. Проект в fixtures не выдаётся за уже прошедший эти двери контракт.
- CI: orchestrator добавляет отдельный check:push-produkta-124-uniqueness, фактический вес/замер, gen_ci_steps.sh --write/--check rc 0; после реализации шаг исполняет W --repo . && W --model && W --stabs && W --catalog && W --sintaksis. Историческая строка остаётся; её subject-маршрут мигрируется на v3-вход, не отключается. До реализации selftest не выдаётся за зелёный product.
- Живая приёмка после установки ядра: оркестратор публикует одну конформную продуктовую ветку, повторяет её (тот же URL/rc 0), затем пытается другую ветку того же K (rc 1 PUBLICATION_DUPLICATE; нового PR нет); две фазы и модель–продукт не конфликтуют. Проверяет явную замену, сохранённый старый OBJECT/историю и новые суды/CI для нового OBJECT. Ошибка identity и gh недоступен — соответствующий rc 2 без create. Записывает установленный tag@commit и реальные URL/rc, не выводит факт установки из зелени fixture-only модели. Merge — прежний §Автономия.

## Модель угроз

ЗАЩИЩАЕТ:
- От второго OPEN-носителя K через новую ветку или новый title в заявленном локальном периметре, включая параллельные клоны и позднюю страницу API.
- От ложного дубля раздельных фаз, репозиториев и subject; от обхода сменой frozen на не-действующий; от молчаливого переноса accept при замене OBJECT/редакции.
- От create при недоступной identity/GitHub; от закрытия старого без истории либо нового OPEN до закрытия старого.
- От прежних транспортных обходов в И1; новая identity не отменяет канон, sha, protected branches и отсутствие утечки credential.

НЕ ЗАЩИЩАЕТ:
- От независимого другого HOME/uid/хоста или ручного внешнего gh pr create: flock не глобален; ловец — табло orch-tablo и ведущая сессия перед merge по §Автономия, сверяющие OPEN носители K. Для глобальной гарантии нужен отдельный полномочный распределённый механизм; локальную блокировку так не называем.
- От подмены профиля/metadata тем же доверенным uid и от маскировки существующего carrier заведомо ложной phase: не криптографическое удостоверение бизнес-смысла; ловцы — авторский diff, независимые судьи и сверка истории/OBJECT оркестратором. Непроверяемые данные дают отказ, но правдивость заявленной фазы не выводится из title.
- От обрыва/таймаута после серверного эффекта с неопределённым исходом: автоматического rollback/нового create вслепую нет; ловец — повторное чтение PR и проверяемый durable переход замены. При неоднозначности — именованный отказ и разбор оркестратором.
- От переноса нового механизма в установленное ядро одной только моделью/синтетикой: ловец — обязательная живая приёмка tag@commit и штатная установка. Отсутствующий pinned tag не заменяется guessed frozen.
- От ручного `gh pr create` по ops/server/README.md:486–488 и HANDOFF.md:3016: эти маршруты не вызывают guard; ловец — сверка OPEN носителей ведущей сессией перед merge, не обещание блокировки create.
- От L1-PR CompliorOS-architecture (roles/architecture-steward.md:50), и от одной только нормы roles/orchestrator.md:368 без исполняющего caller: ловцы — architecture-steward/reviewer и leading-session приёмка доставки; данная батарея судит продуктовую дверь, не все публикации GitHub.
- От легаси-PR без маркера: автоматической классификации нет; дверь именованно блокирует публикацию, ловец — ручной разбор metadata/истории оркестратором, не угадывание.
- От согласованно устаревших локальных реестра и тегов относительно удалённого мира: дверь не синхронизирует refs; ловец — штатная доставка актуального снимка оркестратором до публикации.

## Исполнители, зоны, пересечения

ЗОНА architect: contracts/124-push-produkta.md fixtures/workshop_project/push_produkta_124/
ЗОНА implementer: scripts/push_product.sh roles/orchestrator.md
ЗОНА implementer: .omp/agents/orchestrator.md
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА reviewer: verdicts/review/
ЗОНА adversary: verdicts/adversary/
ЗОНА arbiter: verdicts/arbitration/

ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только производная материализация генератором.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только собственная строка шага 124; чужие шаги не меняются.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только замер собственного шага 124; чужие веса не меняются.
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/push_produkta_124/ — 054 только schema/новая семья 124; resolver не меняется
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/push_produkta_124/ — 055 только schema/новая семья 124; чужие клетки неизменны
ПЕРЕСЕЧЕНИЕ implementer: scripts/push_product.sh — 124 прежние ограничения v1 и merge-норма v2 сохраняются, добавляется только guard v3
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 010 только одна норма-строка ПРОВОДКИ 124; топология ролей прежняя
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 012 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 026 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 027 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 028 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 029 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 031 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 037 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 038 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 050 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 061 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 068 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 069 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 072 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 074 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 094 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 095 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 099 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 100 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 104 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 998 только одна норма-строка 124; routing прежний
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 005 только одна норма-строка 124; §Автономия прежний
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 008 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 011 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 015 только одна норма-строка 124
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 215 только одна норма-строка 124; запасной маршрут прежний
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 002 только производная нормы 124 через gen:harness
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 003 только производная нормы 124 через gen:harness
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 005 только производная нормы 124 через gen:harness
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 010 только производная нормы 124 через gen:harness
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 011 только производная нормы 124 через gen:harness
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 050 только производная нормы 124 через gen:harness
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 061 только производная нормы 124 через gen:harness
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 068 только производная нормы 124 через gen:harness
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 069 только производная нормы 124 через gen:harness
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 215 только производная нормы 124 через gen:harness
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 171 только производная нормы 124; профиль/нахождения 171 не меняются

Пересечения с той же identity implementer в 037/166/167/169/171/172/186/188/192/199/222/229/237/998 не передают авторство другой роли. CI-пересечение с любым живым контрактом — только собственная новая строка check:push-produkta-124-uniqueness и её замер/материализация; чужие step/веса не меняются, зонный census обновляет orchestrator перед freeze. 045/996/235 НЕ зона правки. Architect в текущей пачке frozen-текст, production, роли/производные и CI не меняет.

Порядок: адресное слово владельца на v3-дельту frozen → подстановка проекта и формальные двери → critic/freeze → implementer (дверь, норма, gen:harness) → CI/суд по классу риска → штатная установка и живая приёмка → done. Уставный diff роли авторизуется отдельно штатным маршрутом, не самоподписанием агента.

ПРОВОДКА:
- guard=fixtures/workshop_project/push_produkta_124/probe.py
- role=roles/orchestrator.md «Продуктовую ветку пушит и открывает её PR только оркестратор и только дверью bash scripts/push_product.sh --repo <клон> --branch <ветка> --sha <проверенный sha> --title <заголовок> --body-file <файл с pinned subject/frozen/phase/OBJECT и obligations>; ручной git push или gh pr create в продуктовые репозитории, force и push в main запрещены, субагентам дверь не поручается; frozen публикации обязан совпасть с действующей редакцией по профильному реестру и vmax, их расхождение или недоступность — отказ до create; для одного repo/subject/phase разрешён один открытый носитель, замена в том числе устаревшего — только явным replaces с сохранением истории и без переноса accept на новый OBJECT; merge продуктового PR — ведущая сессия сама по §Автономия.»

ПРОВОДКА-ЭНФОРСМЕНТ: один guard в продуктовой двери, schema из единого источника, battery в CI; кто вызывает дверь и соблюдение §Автономия — role-канал и прежние независимые судьи, не новый auth-механизм.
