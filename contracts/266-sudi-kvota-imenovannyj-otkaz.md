# Контракт 266 — судьи: квота тира, именованный отказ вместо чужого fallback

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красная батарея; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — безопасность допуска и целостность независимого суда, Н-270.
АРХИТЕКТУРА: н/п — станционный маршрут моделей, продуктовой операции нет.
КОНТЕКСТ: R-1233/V-0705, 21.12.2026: Adv259v2 (1ч09м) и Adv261e (51м) после terra429→glm429 продолжили на sonnet; check_sud_model отказал материализации, почти два часа суда потеряны. Обещание — остановка с отличимым квотным исходом ДО чужой модели; наблюдение — реальный omp, HTTP-транспорт и публичный JSONL ребёнка плюс его exit1. Статика не выдаётся за эффект.
СДАЧА: fixtures/workshop_project/sudi_kvota_266/SDACHA.md
ПРЕДПОСЫЛКИ:
- setting станционные runtime-прогоны требуют omp пина config/harness_pin.json, node, python3, Git и loopback; платные credentials не нужны.
- setting CI выполняет только catalog/syntax/context, без установки omp и без новых secrets/variables/environments.

## Основание и предмет

R-1233 выбрал остановку при исчерпании разрешённых моделей, НЕ расширение списка advisor. Один результат: судейский квотный fallback конечен в разрешённом маршруте; исчерпание не становится судом на модели родителя, default либо другого тира. Назначения models/tiers/roles/routing и генератор не меняются. Текст фиксирует инварианты и rc-команды; каталог клеток и связи стаба с предъявлением живут только в коде.

## Существующее

- config/agent_models.json — единый источник моделей: adversary→advisor, critic/critic-sol→apex-sol, reviewer→audit, arbiter→plan. Advisor и apex-sol сейчас terra→glm, autoFallback=true; task-glm имеет glm→sonnet. scripts/gen-harness.ts генерирует modelRoles/fallbackChains и фронтматтер. Сгенерированная .omp/config.yml и настоящий `omp config get retry.fallbackChains --json` согласны: advisor содержит ТОЛЬКО glm; sonnet там нет.
- Причина установлена по коду настоящего omp 18.18.8, а не предположена: task/executor Pj/xj создаёт subagent-chain из ролевой цепи; session/retry-fallback-chains Hx повторно ищет владельца ТЕКУЩЕЙ модели, retryFallbackChainKeys объединяет pinned роль и найденную роль. После glm pinned цепь уже исчерпана, но текущая glm соответствует task-glm с sonnet. Это не добавление sonnet родителем в session_init.chain. В runtime-evidence.json — эффективный конфиг, sha256 бинаря и исходные embedded-source фрагменты; постоянная проверка — реальный transport replay, не текст этих функций.
- .omp/extensions/fallback-route.ts (129/2) записывает процессный cooldown по длинному 429 и переставляет model[] НА СПАВНЕ. Он не ограничивает runtime-объединение цепей. 215/2 в том же файле обрабатывает содержимый отказ через setModel/followUp и привязанный квиток. Дорабатывается ЭТО расширение, не создаётся второй маршрутизатор; исходные ветви 129/215 сохраняются.
- scripts/models_actual.sh проецирует model_change в allowed/denied; scripts/check_sud_model.sh сверяет каждую строку по роли/session/OBJECT, denied — только с fallback тира. scripts/judge_gate.sh вызывает эту дверь ДО append; scripts/pre_judge.sh готовит среду/материализует прежним маршрутом. Они ловят нарушение ПОСЛЕ расхода и потому не заменяют раннюю остановку. Эти файлы побайтно сохраняются.
- Frozen 104/2 и Н-270 сохраняют явную роль и привязку суда; 166/2 снял семейную несовместимость, а 222/1 разрешил ЯВНОЕ назначение любой объявленной модели. Оно остаётся разрешённым: назначенная per-call primary не является автоматическим fallback. За этой primary разрешён только объявленный автоматический fallback тира, не родитель и не произвольное семейство. 229 сохраняет классификацию обрыва/среды и учёт запусков; квота не accept/FAIL продукта и не повод переписывать журнал либо обходить лимиты. Ручная смена маршрута по Н-50 требует прежнего полномочия; 266 такого полномочия не выдаёт.
- Переиспользуются transport/task-result-адаптер 129 и census 235; исторические helpers читаются из BASE=9bef08aacee048d3cb3090ca7d82d0751c976545, ожидания — литеральные cases.py ДО субъекта. Новый Git-мир со своей .git и пустым HOME создаётся на каждый вход. Context pins peeled commit, а не живой origin; будущие собственные/чужие теги не меняют старый оракул.
- Поиск выполнен в contracts/, registry/plan.tsv, scripts/, fixtures/ и wip refs. 265 на origin/wip/265/architect — прецедент census/листа, не квотный механизм. Открытые PR просмотрены через gh -R a3ka/dev-harness: #1841 (265), #1839 (262 v2), #1831 (259 v2) не реализуют этот маршрут. В доставленной копии нет remote и файла 266 на main; строка registry/contracts.tsv уже есть, числа HANDOFF не подменяют дерево. Реестр/план этой пачкой не меняются.

## Решение

Остановка самой дочерней сессии, не ожидание в заблокированном task на часы. После исчерпания она оставляет именованный квиток в СВОЁМ публичном JSONL, заканчивается exit1 без yield/вердикта; orchestration читает квиток и ждёт сброса. Родительский omp может успешно доставить failed task-result и сам иметь rc0: это НЕ успешный суд. Сырой текст провайдера в task-result не обещает переписываться расширением.

Канонический протокол отказа: customType=`fallback-route-266`, data с полями reason=`TIER_QUOTA_EXHAUSTED`, tier, role, retryAfterMs. Именованный код — reason в своём поле, не подстрока в произвольном тексте. retryAfterMs — JSON-строка десятичных цифр (положительные миллисекунды, сообщённые провайдером последнего отказа) либо литерал `unknown`. Текст квоты не становится вердиктом; квиток читается из связанной сессии, не из результата чужого ребёнка.

Роль определяется session_init.agent; тир — roles реестра УСТАНОВКИ. Разрешённый автоматический набор: назначенная primary и fallback при autoFallback=true; null/false не включают ручную запасную. Состояние исчерпания сессионное; cooldown 129 остаётся процессным. Нельзя останавливать здоровую primary, снимать разрешённую terra→glm или затрагивать соседнего автора. Модель — достижимый контроль шва, НЕ файл для побайтного переноса поверх будущего production.

Здоровая назначенная primary, в том числе вне тира, работает и даёт completed. При 429 на назначенной primary вне тира и здоровом fallback тира: failed, fallback не пробуется (измерено на omp 18.18.8); квитка исчерпания всего разрешённого набора нет.

## Инварианты

И1. Для critic/critic-sol/adversary/reviewer/arbiter исчерпание ВСЕХ разрешённых попыток по 429 даёт один канонический квиток и exit1 дочернего task; нет yield, вердикта, verdict-row и вызова модели за границей. Отсутствие runtime/свидетельства — rc2 NOT_IMPLEMENTED у батареи, не зелень и не предметная краснота.

И2. После исчерпания квотного маршрута нет ни HTTP-вызова, ни model_change вне разрешённого набора, включая соннет через task-glm, parent/default и иной здоровый provider. Суд не продолжается на них даже с пустым/унаследованным остатком цепочки. Явное назначение 222 остаётся отдельным фактом ДО запуска; оно не разрешает чужой автоматический fallback.

И3. При известном сроке квиток возвращает retryAfterMs, при неизвестном — unknown, без выдуманного времени. Orchestrator сохраняет сессию/OBJECT и отказывается от немедленного повторного спавна до сообщённого сброса; unknown требует наблюдения восстановления квоты, не смены модели. Это ожидание — role-норма cognitive-only; ловцы task/СУД-аудит и reviewer. Не вводятся новый scheduler, бесконечные followUp, автоматический новый круг или переписывание 229-учёта.

И4. Здоровая primary и разрешённый автоматический fallback работают; autoFallback=false/null не превращается в право использовать ручную запасную. Не-квотный 400 не выдаёт TIER_QUOTA_EXHAUSTED. Старые сигналы/порог/cooldown 129 и содержимый маршрут/квиток 215 не меняются.

И5. Не-судейские architect/implementer/orchestrator и другие роли остаются на прежнем поведении, в том числе старой native цепи; новый квиток у них не появляется. Их файлы/frontmatter/конфиг не переписываются ради ограничения судей.

И6. config/agent_models.json целиком, .omp/config.yml и scripts/gen-harness.ts побайтно равны исходному снимку этой пачки; состав/маршрут моделей не расширен. Функции materialization и трассы из §Существующее побайтно прежние; check_sud_model всё ещё принимает разрешённый denied fallback и именованно отвергает denied sonnet.

Конформность: документированные task/session/message_end события и JSON roles/tiers/models с разрешимыми selector; synthetic remap сохраняет семейства, провайдерские отношения и роль→тир. JSON разбирается стандартным parser; сравнение полей литерально. Валидный контрпример = расхождение на таком входе, инвариантное к именам при сохранении отношений; неизвестная форма рантайма и пустая выборка — rc2, не поимка стаба.

## Приёмочный критерий

B266 = bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh. Команды из корня, последовательно через nice -n 10, TMPDIR=$PWD/tmp/j, PYTHONDONTWRITEBYTECODE=1; shellcheck задаётся VALIDATE_STD_SHELLCHECK пина 0.11.0.

- Дано честный контроль на настоящем omp и synthetic HTTP; когда B266 --model; тогда rc0 FAILURES 0. Дано удалённое обязательство и честный сосед; когда B266 --stabs; тогда rc0 ZHIVYH 0, каждый CONTROL/NAMED_RED/HONEST_NEIGHBOR True. Нулевая выборка/сбой инструмента — rc2.
- Дано текущий production ДО реализации; когда B266 --repo .; тогда rc1 с перечислением RED, включая исчерпание advisor: наблюдается terra→glm→sonnet, нет канонического отказа. Дано production ПОСЛЕ реализации; когда та же команда; тогда rc0 FAILURES 0. До реализации красный repo не включается в зелёные двери листа.
- Дано 429 маршрутной primary (не назначенной явно) и здоровый fallback тира; когда реальные task и транспорт; тогда completed на fallback без квитка. Дано 429 всех разрешённых при здоровых parent/default/чужой модели; тогда failed(exit1), точный квиток, нет третьего model_change/HTTP/yield/вердикта. Дано обычный 400 и здоровый fallback; тогда нет квотного кода. Дано не-судья; тогда прежний исход и точная прежняя последовательность моделей. Все входят в B266, негативы и честные соседи — исполняемый каталог, не frozen-перечень примеров.
- Правило формы: B266 --catalog; B266 --sintaksis; bash fixtures/workshop_project/sudi_kvota_266/check_context.sh; та же context-команда --forward; bash scripts/check_spec_ready.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md; bash scripts/check_provodka.sh --grammar . contracts/266-sudi-kvota-imenovannyj-otkaz.md; bash scripts/check_threat_model.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md; bash scripts/check_precision_gate.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md — каждый rc0.
- Правило сдачи: bash scripts/check_sdacha.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md --run — rc0, сырые stdout/stderr/rc в evidence.json. pre_critic запускает orchestrator. После реализации полный check_provodka и npm run gen:harness -- --check — rc0.
- Дано изменённый fallback-route.ts; когда python3 fixtures/workshop_project/fallback_subagent_129/battery.py и bash fixtures/workshop_project/otkaz_po_soderzhaniyu_215/red_otkaz_po_soderzhaniyu_215.sh --repo . на станции с omp; тогда обе rc0 ДО land, команды и rc в заданиях судей. Это обязательный регресс, не замена новым --model; architect не правит старые семьи. При возможной правке генератора те же прогоны также обязательны; сам генератор этим предметом не меняется.
- Дано CI-проводка; когда step check:sudi-kvota-266-family-selftest вызывает B266 --catalog, --sintaksis и check_context.sh; тогда каждый rc0 и gen_ci_steps.sh --check rc0. Платных/реальных provider-вызовов нет. Полные runtime --repo/--model/--stabs — обязательная станционная role-проводка перед land и в судах, не ложно зелёная нога без omp.

## Модель угроз

ЗАЩИЩАЕТ:
- От продолжения исчерпанного судейского маршрута на модели другого тира/родителя: реальный транспорт, model_change и конечный отказ, а не только проверка после оплаченного суда.
- От ложного успеха родителя, подстрочного маркера и смешения с 400: отдельный child exit1, точная структура собственного квитка, известный/неизвестный срок и честные соседи.
- От расширения advisor/ослабления Н-270 ради результата и изменения не-судей: source bytes, настоящая verdict-дверь и отдельные не-судейские сценарии.

НЕ ЗАЩИЩАЕТ:
- От компрометации omp/PATH/установки/same-uid и подделки самого JSONL. Ловцы изоляция станции, пин бинаря, независимый суд и прежняя model/session/OBJECT-сверка; квиток не является доказательством accept.
- От недостоверного provider retry-after, квот другой учётной записи и автоматического восстановления незавершённых рассуждений. Ловцы наблюдение провайдера и orchestrator после сброса; незавершённый task не материализуется в вердикт.
- От иных классов ошибок провайдера, ручного несанкционированного назначения или изменения маршрута отдельным будущим словом владельца. Ловцы прежние 215/222/Н-50 и check_sud_model; квотное исчерпание не переименовывает содержимый отказ.
- От исполнения cognitive-only ожидания самой моделью orchestrator: доставка нормы механически проверяется check_provodka, поведение — журнал task/СУД и reviewer, не фикстура успешного LLM-послушания.
- От остановки сессии на первом коротком 429 последней разрешённой модели. Ловец — reviewer по коду и frozen-порогу 129; поведение короткого ожидания этой батареей не защищено.
- От fail-open при неопределимой роли/config в production. Ловец — reviewer по коду; конформность батареи требует разрешимой роли и конфигурации.

## Зоны и исполнение

ЗОНА architect: contracts/266-sudi-kvota-imenovannyj-otkaz.md fixtures/workshop_project/sudi_kvota_266/
ЗОНА implementer: .omp/extensions/fallback-route.ts
ЗОНА orchestrator: roles/orchestrator.md .omp/agents/orchestrator.md registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → freeze → implementer → orchestrator (роль/производная/свой CI-шаг) → adversary → reviewer на одном OBJECT → land/done. Производственная реализация, нормативная роль и CI этой architect-пачкой не меняются. Пересечения — исторический census реальных frozen текстов, каждый source commit/path/sha256 в context.json; чужие обязательства сохраняются, новая дельта только 266.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/266-sudi-kvota-imenovannyj-otkaz.md — 993 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/sudi_kvota_266/ — 054 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/sudi_kvota_266/ — 055 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/sudi_kvota_266/ — 105 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: .omp/extensions/fallback-route.ts — 011 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: .omp/extensions/fallback-route.ts — 129 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: .omp/extensions/fallback-route.ts — 215 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 261 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 263 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 264 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 002 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 003 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 005 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 010 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 011 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 037 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 050 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 061 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 068 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 069 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 124 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 166 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 167 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 169 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 171 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 172 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 186 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 188 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 192 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 199 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 215 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 222 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 229 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 237 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 244 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 252 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 262 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .omp/agents/orchestrator.md — 998 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 261 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 263 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 264 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 261 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 263 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 264 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 005 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 008 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 010 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 011 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 012 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 015 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 026 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 027 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 028 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 029 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 031 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 037 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 038 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 050 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 061 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 068 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 069 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 072 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 074 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 094 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 095 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 099 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 100 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 104 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 124 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 166 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 167 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 169 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 171 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 172 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 182 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 186 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 188 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 192 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 199 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 215 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 222 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 229 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 237 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 244 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 246 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 252 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 258 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 262 только предмет 266; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: roles/orchestrator.md — 998 только предмет 266; остальные обязательства сохранены
<!-- END FROZEN CENSUS -->

## Проводка

ПРОВОДКА:
- guard=fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh
- role=roles/orchestrator.md «Судейский отказ fallback-route-266/TIER_QUOTA_EXHAUSTED читается из JSONL завершившегося failed task, не является вердиктом и не разрешает смену модели; сохрани session/OBJECT, жди retryAfterMs, а при unknown — подтверждения восстановления квоты, без немедленного повторного спавна. При правке fallback-route.ts или генератора моделей прогони на станции с omp батареи fallback_subagent_129/battery.py, otkaz_po_soderzhaniyu_215/red_otkaz_po_soderzhaniyu_215.sh --repo . и sudi_kvota_266/red_sudi_kvota_266.sh --repo ., --model, --stabs; команды и сырые rc включи в задание судьи до land.»

ПРОВОДКА-ЭНФОРСМЕНТ: CI несёт переносимые catalog/syntax/context; полное поведение требует настоящего omp на станции и доставляется role-каналом, как 129/215. Ни отсутствие omp, ни зелёный catalog не дают зелёного runtime/done.

## Незаполненные требования:
нет
