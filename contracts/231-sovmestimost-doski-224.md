# Контракт 231 — совместимость входов двери done: старые имена, точка ПРОДУКТ и вызов без vyzov

Версия: v3 (адресная замена И4 по слову владельца R-0934 в согласовании с контрактом 255; остальное — как 231/2)
СТАТУС: ЧЕРНОВИК v3 — адресный переход R-0934; прежние переходы R-0891 п.6 и R-0162 сохраняются.
КЛАСС ЗАДАЧИ: кодовый.
КЛАСС РИСКА: рисковый — авторизация приёмки: неверный выбор свежего суда даёт ложный done.
ПРОДУКТ: станция
АРХИТЕКТУРА: н/п — ремонт станционного писателя без продуктовой модели 188.
КОНТЕКСТ: база b0ef65a93eeb03b58946cb57356ff6afa113e3aa, задания task-architect231.md и task-architect231b.md; R-0162 через консультанта m2559. SourceCanon не объявлен.
СДАЧА: fixtures/workshop_project/done_round_compat_231/SDACHA.md

## Существующее

База 568f0ea63271e3461b574105cba8faec7563a8fd; затравка/slug сохранены. Сверены 224 и frozen/224/1 (69b88241882320d67c007830dfdc343cf5739d14), scripts/done_contract.sh, семья svezhest_verdikta_done_224, 201, contracts/213-posledniy-fail-fazy.md и scripts/lib_karta_sdachi.sh. 213 пока затравка, не выполненный ремонт: её предмет — последний FAIL фазы листа, не done. Реестр registry/plan.tsv на базе НЕ несёт 231; номер уже выдан (registry/contracts.tsv, id/CONTRACT/231). Строку плана добавляет владелец.

- Общий _select_round_verdict читает HEAD для review/adversary, возвращает файл/CID/первую строку. Дорабатывается он; второго селектора нет. F/CID/OBJECT, same-OBJECT, workflowPaths, ARCH_CI сохраняются.
- Миры 201 и установщик 224 переиспользуются. Дельта 224: ожидания review-conflict/adversary-conflict по R-0162 и install, устанавливающий scripts/, config/done_forms.json, config/done_forms.schema.json и ops/server/validators.tsv в самостоятельный Git с committed HEAD. Обе семьи вызывают этот же установщик без адаптера 231; ожидания 231 — собственные литералы. Reference копирует исходную дверь с адресной дельтой, не разрешает откатить последующую production.
- frozen/215/1:contracts/215-otkaz-po-soderzhaniyu-zapasnaya.md:5 несёт «ПРОДУКТ: станция.». Клетка переносит ВЕСЬ текст без изменений, настоящую guard/role-проводку и заканчивает annotated done.
- verdicts/review/contracts-227-impl-v1.md:1–3 на базе несёт accept, OBJECT, вызов=2 без поколения фазы. Клетка переносит полный blob, меняя только OBJECT на реальный; парный adversary меняет также поле роли.
- context.py этой семьи читает высшие frozen-блобы, печатает commit и реальные зоны. Сверены 038/2,094/2,168/1,184/1,187/3,201/1,223/1,224/1,226/1,992/2,996/2. Читатель scripts/check_spec_ready.sh вызывается ниже.
- Поиск wip: ветки 224 и собственная 231. Открытые PR по gh pr list --repo a3ka/dev-harness относятся к 223/218/226/044; готового ремонта 231 нет.
- Данные станции уже вынесены в config/agent_models.json, config/zashivki.json; registry/harness-project.json несёт профильные defaults/workflowPaths. В scripts/ и registry/ не найден существующий judges.policy: профиль не следует превращать в авторский override грамматики станционной двери. Новый config/done_forms.json продолжает каталог config/, а validate_std.sh json и validate_std_json.py — существующий стандарт JSON Schema, не второй валидатор.
- 247, fixtures/workshop_project/done_metki_247/, уже проверяет registered-hit, полный blob, несовпадение call и недоверенные источники реестра. Общий exception247.py семьи 224 переиспользует её конструктор/оракул/стабы из закреплённого снимка e85b8e4ad87f7e3fba0978fd9d47555604a60522, исправляет только допуск honest-модели (explicit/legacy), добавляет numbered/phase-входы с точными записями; исходный снимок — различимый мутант. Registered-миры здесь не дублируются. Старые установки 231 не публикуют origin/main реестра, поэтому их носители незарегистрированы. Отсутствие снимка — rc 2 NOT_IMPLEMENTED.

## Боль

Замер консультанта m2534: /8 отказывает VERDICT_ROUND_MISSING на backend impl-1/2/5, где /7 проходил. Замеры m2538/m2541: frozen 215 не проходит ПРОДУКТ с точкой; review 227 вызов=2 в impl-v1 получает VERDICT_ROUND_CONFLICT. Пользовательские отказы приняты как факт и не перепроверяются на живых продуктах. Красные клетки воспроизводят класс в автономных Git-мирах, не изменяя судебных артефактов проектов задним числом.

## Предмет

Один наблюдаемый результат: тот же публичный CLI `bash scripts/done_contract.sh <контракт> <причина> [корень]` принимает три исторических представления без переименований и без ослабления позднего FAIL/дублей/F/OBJECT. Наблюдение: rc, раздельные трубы, annotated done-тег на исходном HEAD; при отказе тега нет и HEAD неизменен. Тип доказательства — поведенческий; context доказывает только происхождение зон.

Порядок: адресные v+1 224/201 с оформлением слова владельца оркестратором → freeze 224/201 → critic и freeze 231 → implementer читатель конфига в прежней двери → собственный CI-шаг/замер orchestrator → рисковый суд реализации и reviewer → land → done. Production и судебные артефакты проектов этой architect-пачкой не меняются.

## Переход (R-0162)

Слово владельца 26.11 через консультанта m2559, R-0162, дословно: «да, но это опять проблема хардкода переменных, вместо вынесения их в конфиги... множество раз говорил что так делать не надо». Условие поручения: допустимые формы имён, ПРОДУКТ и правило вызова задаются конфигом, новая допустимая форма не требует правки кода.

Адресные v+1-черновики: contracts/224-svezhest-verdikta-done.md:45–48 делегирует формы/согласование конфигу 231; contracts/201-done-dver-soderzhatelnaja-sverka.md:54 делегирует литералы ПРОДУКТ тому же источнику. Порядок перехода — v+1 224/201 (+freeze) ПЕРЕД freeze 231. Строку слова владельца оформляет orchestrator; architect её не пишет.

Дельта батареи 224 — ровно три изменения: review-conflict/adversary-conflict меняют ожидаемый VERDICT_ROUND_CONFLICT → VERDICT_ROUND_DUPLICATE (impl-v3 и impl-v4 объявляют один вызов=3, ключ 3000000000); общий install устанавливает scripts/, config/done_forms.json, config/done_forms.schema.json и ops/server/validators.tsv в собственный Git-репозиторий с коммитом HEAD. Дверь читает данные из HEAD СВОЕЙ установки; прежнее копирование только scripts/ случайно читало родительский HEAD и не поддерживается. Явный -vyzovN с несовпадающим СУД по-прежнему даёт CONFLICT, кроме адресного числового исключения И4 (255 И1–И4); неканоничная строка по-прежнему даёт CONFLICT. Остальные клетки 224 и все клетки 201 не меняются. Тексты/клетки 215, 227, backend 181/179 и mobile 218 остаются как есть.

Адресный переход R-0891 п.6: только 224/2 И4 → 224 v3 и 231/1 И4 → 231 v2 согласуют 247. Только форма explicit/legacy конфига 231, объявляющая вызов в имени, с нечисловой меткой, чей ПОЛНЫЙ blob точно зарегистрирован в опубликованном реестре 232 и call равен номеру вызова в имени, получает номер из реестра (247); numbered/plain и все иные нечисловые метки — CONFLICT без тега, также при поколении фазы. Адресный переход R-0934: 231/2 И4 → 231 v3 дополнительно допускает числовую метку, противоречащую имени, только по записи реестра kind=numeric-conflict по 255 И1–И4 (полный blob, буквальные carrier/role, call=номеру explicit/legacy имени). Прочие обязательства и 181/1 Д1 сохраняются; слово владельца при freeze оформляет orchestrator, не architect.

## Источник допустимых форм

Единственный источник — config/done_forms.json версии 1; схема config/done_forms.schema.json, Draft 2020-12. Дверь читает ОБА blob из HEAD репозитория установленного скрипта (git -C SELF_DIR rev-parse --show-toplevel), не из корня авторского продукта, индекса, рабочей копии или переменной окружения. Репозиторий установки и авторский репозиторий различены настоящими Git-мирами. JSON Schema проверяется существующим validate_std json с пинами установки. Отсутствие/нечитаемость/синтаксическая ошибка/несоответствие схеме — rc 1, самостоятельная строка `done: DONE_FORMS_CONFIG`, без тега. Пустой конфиг не включает прежнюю грамматику и не разрешает всё.

verdicts — упорядоченные ERE-правила имени: version_group/number_group (0 означает default_version/0), default_version, mode из {explicit,plain,legacy,numbered}. numbered сохраняет прежний impl-aN: поколение фазы может заменить номер; legacy сверяет свой N до поколения с учётом исключения И4. reject_on_miss резервирует префикс перед следующим правилом; reserved отказывает после списка; побеждает первое совпадение. station_lines — целые литералы, external_pattern — вся строка с захватом буквального owner/repo. plain_call_from_record — boolean: true берёт вызов из СУД для plain без требования в имени, false сверяет с номером имени. Явный vyzov сверяется всегда с учётом исключения И4. Схема исключает ASCII control/DEL, включая завершающий newline: TSV-разделитель не бывает данными. Литералы сопоставляются буквально; regex — доверенные шаблоны конфига, не значения автора. Точечные терминаторы .md/строки ПРОДУКТ заданы данными.

Текущий набор форм зафиксирован данными конфига; следующие инварианты описывают его семантику, не второй исполняемый словарь. В production/reference нет дубля грамматики имён, допустимых строк ПРОДУКТ или литерального true вместо настройки вызова. Новая форма и удаление формы — только изменение конфига. Канон-схема не перечисляет допустимые строки/имена; расширение данных не требует её правки.

## Инварианты

1. HEAD-кандидаты workflowPaths.verdicts/{review,adversary}/contracts-NNN-*.md прежние. Формы и извлечение — только конфиг: impl-N/impl-krugN → N, impl.md → 1, также среди нескольких. Legacy-вызов при наличии буквально равен N/1; иначе rc 1 VERDICT_ROUND_CONFLICT с ролью/путём, кроме адресного числового исключения И4 (255 И1–И4). Числа — ASCII [1-9][0-9]{0,8}; ноль/ведущий ноль/пустое число/переполнение → VERDICT_ROUND_INVALID. Неизвестный suffix среди нескольких → VERDICT_ROUND_MISSING; прежний неизвестный singleton → (1,0).
2. При plain_call_from_record=true общая -vN[-S].md без поколения фазы с вызов=K даёт (K,0), без вызова (N,0); имя не объявляет вызов. При false сверяется K=N. Legacy этим правилом не обходится. Номера не извлекаются из прозы/OBJECT.
3. Явная impl-vV-vyzovK разбирается первой: (V,K), объявленный вызов всегда совпадает с K с учётом исключения И4; несовпадающая версия фазы → CONFLICT. Прежние impl-aN и поколения СУД сохраняются: «фаза=реализация vV»/«реализация…круг V» с вызов=K → (V,K); поколение без вызова → CONFLICT. Legacy проверяет свой N до поколения с учётом исключения И4; общая v-форма не сверяет вызов с номером имени при поколении.
4. Все поля каждой самостоятельной СУД-строки проверяются по грамматике 224 И4–5: вызов=N либо N/M, поколение, Gregorian дата. Повтор даже равного поля, неканоничный вызов/дата → CONFLICT. Противоречие явному vyzov → CONFLICT, кроме адресного числового исключения ниже. Единственное исключение для нечисловой метки: только форма explicit/legacy конфига 231, объявляющая вызов в имени, чей ПОЛНЫЙ blob точно зарегистрирован в опубликованном реестре 232 и call равен номеру вызова в имени (247), получает номер из реестра; numbered, plain и все иные нечисловые метки — CONFLICT без тега, также при объявленном поколении фазы. Числовая метка, противоречащая имени, допускается только по записи реестра kind=numeric-conflict по 255 И1–И4 (полный blob, буквальные carrier/role, call=номеру explicit/legacy имени); подмена меняет только call конфликтного токена, прочие проверки сохраняются. Совпадающие числовые метки идут прежним путём без реестра. Прочие проверки и 181/1 Д1 неизменны. Неизвестные поля, пояснения, фаза без поколения и filename-only остаются допустимыми. Дата не заменяет номер.
5. Единственный максимальный числовой ключ отдельно каждой роли выбирается независимо от ancestry/лексики/mtime/полярности; равные ключи → VERDICT_ROUND_DUPLICATE, также два accept и разные формы. date-order, первая строка trim+fold accept, поздний FAIL/ESCALATE, читаемость blob/истории и прежние F/CID/OBJECT/same-OBJECT сохраняются.
6. station_lines сопоставляется буквально всей строке: текущие данные допускают станция и станция. с одной точкой; хвост/пробелы/регистр/двойная точка → прежний отказ «done: строка ПРОДУКТ: вне грамматики: <строка>». owner/repo. НЕ нормализуется: точка уже допустима в буквальном ASCII имени репозитория, её удаление меняет адрес. Сохраняется прежняя внешняя проверка и отказ на локальный OBJECT внешнего продукта. Номера/идентификаторы проектов не зашиваются в production.

## Приёмочный критерий

B = `bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh`. Шов подтверждён заданием: полный настоящий CLI. Git-миры имеют настоящий F/OBJECT, независимые носители с merge-base в обе стороны до субъекта, профильные и станционные пути. Ожидания/HEAD/хеши carrier сняты в память ДО запуска. Диагноз проверяется целой строкой со структурой роли/пути, не произвольной подстрокой. Ожидания не перечитываются с диска субъекта.

Н-39 дословно: стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды. Единый реестр связей — MUTATIONS/build.py → source.json/stabs.tsv; каждая связь исполняется самостоятельно. Syntax/среда/непостроенный мир — rc 2 NOT_IMPLEMENTED, не поимка дефекта.

- Дано production до 247; когда B --repo .; тогда rc 1, прежние клетки зелёные, красны registered-hit legacy и explicit (точные имена/сырой вывод в листе). B --repo . --exception247-only → rc 1 до реализации, rc 0 после. После реализации B --repo . — rc 0, KRASNYH 0, положительные формы ставят annotated done, отрицательные не ставят тег.
- Правило честного контроля и различимости: B --model и B --stabs — каждый rc 0, непустой каталог, ZHIVYH 0. Честные legacy с совпадающим вызовом/без него и v-формы с независимым вызовом проходят; конфликтные/нечисловые с незарегистрированным blob/дубли/свежий FAIL отказывают своими причинами. `B --model --exception247-only` и `B --stabs --exception247-only` — каждый rc 0: зарегистрированные explicit/legacy с совпадающим call допускаются с annotated done, numbered с точной записью (также с поколением фазы и иным call) и legacy с несовпадающим call — CONFLICT без тега; числовые numbered-соседи сохраняют допуск. Конструктор/оракул/связи переиспользует общий exception247.py. Census — B --catalog, не ручной словарь в контракте.
- Правило формы: B --sintaksis и B --catalog — каждый rc 0; bash -n, пинованный shellcheck через validate_std, compile Python без pycache. Унаследованные SC2034/SC2295/SC1010 reference явно помечены, production не правится ради них.
- Правило регресса: B --regression224 на reference с двумя правленными клетками и самостоятельным установщиком 224 — rc 0; `bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .` после реализации — rc 0 (до 247 красны registered-hit legacy и explicit). Обе команды выполняются в режимах TMPDIR внутри checkout и независимого пустого Git-контейнера без родительского HEAD; `python3 -B fixtures/workshop_project/done_round_compat_231/acceptance.py` исполняет оба режима. `python3 -B fixtures/workshop_project/done_round_compat_231/install224.py --case install224-independent` и та же команда с `--case install224-checkout` — rc 0 на reference; `--case install224-independent --scripts-only` — rc 1 на прежнем установщике. Эти клетки включены в B --model/--stabs; привязка стаба — в коде. Семья 201 --repo . — rc 0 до/после. Полные живые blob 215/227 и формы backend 181/179, mobile 218 проходят B --model и после реализации B --repo . без переименований. При регрессе исторической reference 231 режим --legacy-only исключает только новые делегированные предъявления 247, не прежние клетки 224; исключение И4 независимо проверяется обеими батареями через закреплённые клетки 247.
- Правило данных: B --model и B --stabs проверяют добавление новой формы имён и ПРОДУКТ только конфигом, удаление формы и переключение plain_call_from_record; отсутствие/пустой/битый конфиг; отделение committed installation HEAD от dirty/index/author/environment. Зашитые в код имена, ПРОДУКТ и правило вызова краснеют адресными стабами. Честная эквивалентная JSON-запись с иным форматированием остаётся зелёной.
- Правило схемы: `bash scripts/validate_std.sh json config/done_forms.schema.json config/done_forms.json` — rc 0; пустой/битый документ и несовпадающая версия — rc≠0 через ту же дверь в B --model.
- Правило допуска: `python3 -B fixtures/workshop_project/done_round_compat_231/context.py`, `bash scripts/pre_critic.sh contracts/231-sovmestimost-doski-224.md`, `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400 bash scripts/check_sdacha.sh . contracts/231-sovmestimost-doski-224.md --run`, `bash scripts/check_precision_gate.sh . contracts/231-sovmestimost-doski-224.md` — каждый rc 0 формы; никакой из них не является словом владельца о frozen.
- Правило потребителя: `bash scripts/check_spec_ready.sh . contracts/231-sovmestimost-doski-224.md` — rc 0. До done orchestrator подключает B --repo . / --model / --stabs / --sintaksis своим шагом и замером; `bash scripts/check_provodka.sh . contracts/231-sovmestimost-doski-224.md` и `bash scripts/gen_ci_steps.sh --check` — rc 0 после проводки, не объявляются зелёными до неё.

Конформный вход — настоящий доступный Git с F/OBJECT/HEAD-блобами и прежним профилем 996, плюс описанные положительные/явно отказные грамматики. Валидный контрпример инвариантен к конкретному номеру предмета, SHA и пути корня, расходится на конформном входе. Отсутствие инструмента/объекта или timeout не подменяет предметный отказ. Живые blob 215/227 пинованы базой/тегом, не синтетическими перепечатками. Продуктовые формы 181/179/218 — перенос топологии и имён из измерения, не утверждение прогона настоящего backend/mobile.

ПОТРЕБИТЕЛЬ scripts/check_spec_ready.sh: bash scripts/check_spec_ready.sh . contracts/231-sovmestimost-doski-224.md
замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv

## Модель угроз

ЗАЩИЩАЕТ:
- От отказа на документированных исторических представлениях одной двери: новые имена и точка проходят без миграции судебных артефактов, целые живые blob используются в контроле.
- От ложного done на позднем FAIL или конфликтующем явном вызове: числовой выбор, уникальность ключа, канонические поля и прежние F/CID/OBJECT не снимаются; нечисловые метки допускаются только для explicit/legacy по точному полному blob опубликованного реестра 232 с call=номеру вызова имени (247), остальные — CONFLICT без тега. Числовая метка, противоречащая имени, допускается только по записи реестра kind=numeric-conflict по 255 И1–И4 (полный blob, буквальные carrier/role, call=номеру explicit/legacy имени).
- От проектных зашивок при ремонте совместимости: грамматика общая для обеих ролей и workflowPaths, значения проектов остаются данными фикстуры.

НЕ ЗАЩИЩАЕТ:
- От согласованной лжи суда или удаления позднего вердикта из истории; ловцы — существующие pre_judge/замок предмета, origin и независимый reviewer.
- От компрометации Git/PATH/установки или субъекта, распознающего стенд; ловцы — изоляция, CI и независимый adversary/reviewer, конечная батарея не доказывает любые программы.
- От незаконного пересмотра frozen: ловец — порядок перехода R-0162, отдельные коммиты 224/201 и оформление слова владельца оркестратором до freeze; новая конфигурация не отменяет запрет DUPLICATE и запрет явного CONFLICT вне адресного числового исключения И4 (255 И1–И4).
- От независимых дефектов архитектурного API/профиля/sourceCanon/карты листа; ловцы — прежние семьи 187/201/213/992/996 и полный production-diff reviewer.

## Зоны и проводка

ЗОНА architect: contracts/231-sovmestimost-doski-224.md fixtures/workshop_project/done_round_compat_231/ contracts/224-svezhest-verdikta-done.md contracts/201-done-dver-soderzhatelnaja-sverka.md fixtures/workshop_project/svezhest_verdikta_done_224/probe.py config/done_forms.json config/done_forms.schema.json
ЗОНА implementer: scripts/done_contract.sh config/done_forms.json config/done_forms.schema.json
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ПЕРЕСЕЧЕНИЕ architect: config/done_forms.json — 002 только данные грамматики 231
ПЕРЕСЕЧЕНИЕ architect: config/done_forms.json — 003 только данные грамматики 231
ПЕРЕСЕЧЕНИЕ architect: config/done_forms.schema.json — 002 только схема грамматики 231
ПЕРЕСЕЧЕНИЕ architect: config/done_forms.schema.json — 003 только схема грамматики 231
ПЕРЕСЕЧЕНИЕ architect: contracts/201-done-dver-soderzhatelnaja-sverka.md — 993 только адресный v+1 R-0162
ПЕРЕСЕЧЕНИЕ architect: contracts/224-svezhest-verdikta-done.md — 993 только адресный v+1 R-0162
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/svezhest_verdikta_done_224/probe.py — 054 только установщик и review-conflict/adversary-conflict
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/svezhest_verdikta_done_224/probe.py — 055 только установщик и review-conflict/adversary-conflict

ПЕРЕСЕЧЕНИЕ architect: contracts/231-sovmestimost-doski-224.md — 993 только 231; прежние семьи сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/done_round_compat_231/ — 054 только 231; прежние семьи сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/done_round_compat_231/ — 055 только 231; прежние семьи сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 038 только совместимость 231; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 094 только совместимость 231; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 168 только совместимость 231; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 184 только совместимость 231; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 187 только совместимость 231; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 201 только совместимость 231; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 223 только совместимость 231; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 224 только переход R-0162 после v+1 224; остальные запреты сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 226 только совместимость 231; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 992 только совместимость 231; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 996 только совместимость 231; прочие двери сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 247 только адресное исключение И4 R-0891 п.6; зарегистрированные клетки переиспользуются, прочие обязательства и 181/1 Д1 сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только свой шаг 231
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только свой шаг 231

ПРЕДПОСЫЛКИ:
- setting Git/bash/python3/jq/date/stat, jsonschema по ops/server/validators.tsv и pinned shellcheck 0.11.0; новых secrets/variables/environments/settings не требуется.
- setting Установка двери является доступным Git-репозиторием с config/done_forms.json и config/done_forms.schema.json на HEAD и ops/server/validators.tsv для validate_std; копирование одного скрипта без данных не поддерживается. Установщик батареи 224 создаёт эту предпосылку сам независимо от TMPDIR; набор остальных scripts/ сохраняется. Свою CI-проводку подключает orchestrator после перехода R-0162; чужие шаги не меняются.

ПРОВОДКА:
- guard=fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh

ПРОВОДКА-ЭНФОРСМЕНТ: чистая механика существующего писателя done; новых поведенческих норм роли нет. Потребители батареи — исполнимый сдаточный лист и собственный CI-шаг orchestrator после реализации. Отсутствие подключения до этого не объявляется зелёным done.

## Незаполненные требования:
нет
