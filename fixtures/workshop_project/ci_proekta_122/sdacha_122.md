# СДАЧА 122 v7 — command-witness, не GHA success

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-122-v6.md

Исправительный круг v7 по FAIL Crit122v7, OBJECT 6b7a8e82a4d5a6a7706de7ad35c2a0b0c6945f60. Вход: /tmp/dev-harness-verify/s2-crit122-v7.md, sha256 00d0660749e597f1b679a4854e9aa224a240cd86c6afc17576641672959399e3 (внешняя копия, не коммитится). Машинная ссылка выше сохраняет последний доступный HEAD-вердикт v6; дельта ниже также закрывает классы нового внешнего FAIL. Production, контракт, реестры и CI не меняются. Пакет m2713/m2721 d50882a7d5f881ac20171b51130c2dcaa10bc4e7b187e8796189d7098b754056 и обязательства frozen122/6 сохраняются.

После реализации 8d2b3c4a6cf579dd6e07bcc2c03aadc4cc75dc83 машинные строки дверей описывают реализованное дерево: `--repo .` и `--repo . --cell w7` дали rc 0.

Текущий каталог: прежние 74 клетки; ROOTS122 CASES=43 STABS=36 (без правок); WITNESS122 CASES=56 STABS=19 (добавлены output-stdout/output-stderr/output-both и четыре адресных digest-мутации); AGGREGATE122 CASES=11 STABS=1 (декартово произведение rc 0/1/2 на --stabs и оба порядка 1/2 на полном --model). Источник чисел — --catalog; полная --model проверяет прежние 74/ROOTS122 и все WITNESS122, --stabs также потребляет агрегаторную матрицу. Повтор полного truth table через оба CLI был избыточным: прежние 74 клетки исполнялись заново на каждом входе, и сдаточная дверь завершилась таймаутом 300 с; полный truth table сохранён на дешёвом --stabs, второй call site проверяется обоими порядками rc2/rc1 без повышения таймаута.

## Двери

- pre_critic · bash scripts/pre_critic.sh --repo . contracts/122-ci-proekta.md · 0 · 0
- spec_ready · bash scripts/check_spec_ready.sh . contracts/122-ci-proekta.md · 0 · 0
- precision-gate · bash scripts/check_precision_gate.sh . contracts/122-ci-proekta.md · 0 · 0
- provodka-grammar · bash scripts/check_provodka.sh --grammar . contracts/122-ci-proekta.md · 0 · 0
- threat-model · bash scripts/check_threat_model.sh . contracts/122-ci-proekta.md · 0 · 0
- батарея model · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model · 0 · 0
- батарея stabs · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --stabs · 0 · 0
- батарея repo production · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . · 0 · 0
- witness model · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell w7 · 0 · 0
- witness repo production · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . --cell w7 · 0 · 0
- корни repo production · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . --cell r12 · 0 · 0
- каталог · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --catalog · 0 · 0
- синтаксис · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --sintaksis · 0 · 0

## Карта классов

- К-01 · чисто · вход: исправляется только fixture-семья; контракт остаётся HEAD-блобом OBJECT; синтаксис и каталог — двери выше · - · -
- К-02 · чисто · вход: критерии 1–8 пакета, таблица CASES witness_probe.py; sourceHead не выдан за GHA execution checkout; полный real workflow прочитан gh api на c5f6a522 · - · -
- К-03 · чисто · вход: прежние 74/ROOTS122 и поздние origin/repeated-context когорты не изменены; 083/124/195/196/197/207 не правятся; Frontier Ж сохранён · - · -
- К-04 · чисто · вход: только contracts/122-ci-proekta.md и fixtures/workshop_project/ci_proekta_122/; канон/схема потребляются моделью и публичной батареей; production только ci_preflight.sh · - · -
- К-05 · чисто · вход: Приёмка v7, CLI w7/model/stabs/repo/pre_critic/check_sdacha с ожидаемыми rc · - · -
- К-06 · чисто · вход: aggregate_probe.py — публичные --stabs/полный --model с экспортированной функцией python3; ошибка дочернего контроля rc2 доминирует над rc1 в обоих порядках; булевое сведение — адресный стаб · - · -
- К-07 · чисто · вход: w7 --model реально исполняет bash/python/git в собственном checkout, production вызывается без достройки моделью; schema/canon — данные формата, не код-оракул · - · -
- К-08 · чисто · вход: STABS в witness_probe.py, удаление/замена существующих операций модели; control и мутация исполняются отдельно для каждого входа · - · -
- К-09 · чисто · вход: CASES покрывает strict JSON/typed sources/coverage/drift/isolation/checkout/local failure/whole-source declarations; station допускается точным каноном, не именем job · - · -
- К-10 · чисто · вход: stdout/stderr fixture-команд заданы байтами до вызова; независимые ожидания в памяти не читаются из модели/RESULT/checkout субъекта; сверяется каждый executed evidence по паре job/index · - · -
- К-11 · чисто · вход: expected_steps/source bytes/refs/obligation pointers/rc снимаются до subprocess, код модели не импортируется как ожидание · - · -
- К-12 · чисто · вход: стандартные PyYAML/jsonschema и побайтовый канон run; формат не судится набором самописных предикатов; profile_resolver настоящий · - · -
- К-13 · чисто · вход: полный stdout/stderr допускает только самостоятельную строку маркера/причины; PLAN запрещает inline values; auth/PG credentials не argv, evidence — только digest · - · -
- К-14 · чисто · вход: прежние honest/relocated/explicit-head/publisher-require/arch-context/variable/read-auth/pg18 и пустой вывод сохранены; добавлены честные непустые stdout, stderr и оба потока с UTF-8/NUL/CRLF/не-UTF8 · - · -
- К-15 · чисто · вход: --census и независимый AST-подсчёт CASES/STABS; исторические числа v6 не присваиваются v7 · - · -
- К-16 · чисто · вход: обычный механизм CI как frozen122/6, не механизм авторизации; доверие поставщику среды и реальные required/PR checkout вынесены в НЕ ЗАЩИЩАЕТ v7 · - · -
- К-17 · н/п · инфраструктурный 122, продуктовая модель 188 не меняется · - · -

## Дельта

- К-02 · канон/инструмент · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell r13 · 0 · 0
- К-07 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell w7 · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --stabs · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell r13 · 0 · 0
- К-10 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell w7 · 0 · 0
- К-11 · канон/инструмент · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell r13 · 0 · 0
- К-16 · канон/инструмент · bash scripts/check_threat_model.sh . contracts/122-ci-proekta.md · 0 · 0
- К-06 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --stabs · 0 · 0
- К-14 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell w7 · 0 · 0

## Граница доказательства

Батарея не моделирует содержательную верность ci_scope.py или run_backend_ci.py: toy-команды проверяют происхождение локального исполнения и env, provider недоступен/усечён — полный набор остаётся обязательным. Настоящий продукт, PostgreSQL/Docker, GitHub required, action execution и публикация НЕ прогоняются. gh/psql в мирах — явные fixture-провайдеры. Дескриптор disposable-среды не доказывает право собственности сам на себя: поставщик уполномочен, psql проверяет actual version. Точное совпадение station-run — намеренно узкий канон увиденного workflow, не обещание вычислять произвольные GHA/runner команды. Канон arch precheck — NOT_RUN; сам lane arch не разрешено пропустить.

Новые числа и сырой вывод прогонов — в докладе архитектора. До реализации полная repo-дверь намеренно rc1 только по w7; после реализации implementer обязан перевести repo honest-red строки в production rc0 и предъявить весь регресс. Маркер не даёт freeze/merge/done, consumer124 не правится. Общий NABLIUDENIA_ARCHITECT.md вне зоны и не дописывается в wip; процессные наблюдения передаются Main для отдельной записи в main.

## Дельта к FAIL v7

Блок 1 (К-08/К-10/К-14) — клетка: ожидание digest пустого вывода заменено ожиданиями известных фактических байтов fixture-команд, снятыми до subprocess. Канон предмета и честная модель не меняются: модель уже вычисляла sha256(proc.stdout/proc.stderr). Причина выбора клетки: канон формата не доказывает происхождение digest; снять/сузить обещание контракта нельзя. Адресные стабы fixed-output-digests, empty-stdout-digest, empty-stderr-digest, swapped-output-digests различаются на output-both/output-stdout/output-stderr/output-both соответственно (STABS в коде). Честные эквиваленты — непустой только stdout, только stderr, разные бинарные потоки и прежний пустой honest; stderr не означает отказ шага.

Блок 2 (К-06) — клетка: один aggregate_rc используется --stabs и полным запуском. aggregate_probe.py подставляет только rc дочерних probe в настоящем shell CLI; полный запуск оставляет прежние клетки реальными. Мутация rc-collapse убирает приоритет rc2 и краснит оба порядка rc2/rc1 и соседние rc2/rc0; честные 0/0, 0/1, 1/0, 1/1 остаются зелёными. Это клетка, потому что стандартный синтаксический валидатор не доказывает семантику exit status; снятие/граница меняли бы обязательство контракта.

До правки повтор критика дал fixed-output-digests 53/53 зелёных; добавленный actual-output краснил честный digest и оставлял мутанта зелёным; экспортированный python3 с rc2 давал aggregate_rc=1. После правки непустой честный stdout принимается, та же подмена пустым digest даёт execution-evidence с job/index, а агрегатор возвращает 2. --sintaksis проверяет bash -n всех shell-носителей и ast.parse всех Python-носителей; это не заявление о shellcheck старых носителей.
