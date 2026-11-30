# СДАЧА 218 — реальный источник полномочия в PR (Architect218e)

OBJECT=e60a0bf35753399fee6b21b2e21ca5ea6709f4de
Вход: Adv218c, FAIL /tmp/dev-harness-verify/s2-adv218c-v3-fail.md, Б-1 К-08/К-03.
Зона — только fixtures/workshop_project/okno_frozen_v_pr_218/.
Frozen 218/1, production, CI, registry и фикстуры 228 не изменяются.
Предыдущая сдача Architect218d сохранена в родительском коммите OBJECT.

## Обещание и существующее

218 И1/И5/И7 сохраняют в PR обязательство 228 И1/И3/И7: весь настоящий
registry/owner-overrides.tsv проверяется до признания пустого окна. Наблюдаем
rc, самостоятельную диагностику OWNER_OVERRIDES_INVALID и отсутствие чистого
PR-окна при invalid LF; пустой и непустой валидный источник допускаются.
Оба CLI production вызывают owner_override_validate до PR-ветвления.

Переиспользованы World, observe, реальный bare origin/Git/Trace2, pinned legacy
оракул, JSON-привязки и production_mutants.py. sources() теперь доставляет
lib_owner.sh из кандидата, а reference — ту же настоящую библиотеку из
owner_baseline=OBJECT (до-228 baseline её не содержит). Reference сохраняет
прежнюю модель окна и подключает API 228; валидатор не заменяется стабом.
Библиотечный импорт charter сохраняет razreshil для frozen-потребителя.

Новые миры: оба CLI × event/явный --pr × empty/valid/invalid; отдельно
charter grandfather/permit × точный путь/сосед. Матчевые строки разрешения
содержат настоящий SHA собственного carrier; реестр импортируется из main,
не разрешает свой собственный carrier. Ожидания — литеральные rc/причины
в памяти до субъекта; прежние наблюдения состояния/кеша/истории сохранены.

## Дельта

- К-08 · клетка · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --stabs · 0 · 0
- К-03 · канон/инструмент · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo . · 0 · 0

Снятие/граница ослабили бы действующие frozen-обязательства; канон для
парсинга уже есть — настоящий lib_owner.sh. Нового парсера нет. Клетки
необходимы для наблюдения результата публичных CLI и различения PR-only
мутаций. Адреса исполнения задают stabs/*.json, не замороженный контракт.

Предикаты наблюдения: точный адрес ошибки строкой OWNER_OVERRIDES_INVALID:
registry/owner-overrides.tsv:1: и отсутствие pr:/чистого окна. Их красит
PR-only bypass валидации; честные event/explicit invalid отказывают до окна,
а empty/valid остаются зелёными. Путь/режим/состояние — независимые клетки.
Соседние PR-only мутации отключают grandfather и permit только в PR;
матчевые честные клетки зелены, соседние пути честно отвергаются.

## Двери

- production · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo . · 0 · 0
- модель · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --model · 0 · 0
- стабы · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --stabs · 0 · 0
- каталог · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --catalog · 0 · 0
- синтаксис · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --sintaksis · 0 · 0
- регресс-228 · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --repo . · 0 · 0
- pre-critic · bash scripts/pre_critic.sh --repo . contracts/218-okno-frozen-v-pr.md · 0 · 0

Каждая дверь запускалась отдельно с env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL
-u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL. TMPDIR — tmp внутри своей копии;
probe дополнительно использует собственный tmp/scratch-arch218.
Для синтаксиса: VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.
Pre-critic запускался с SDACHA_OKRUG=1; сырой итог: «КРИТИК: дверь зелёная».

## Измерения и производственные мутации

Было CELLS=164 MUTATIONS=35 BINDINGS=68.
Стало CELLS=180 MUTATIONS=39 BINDINGS=74.
Независимые меры: partitions клеток OLD_CELLS=164 SOURCE_CELLS=12
DECISION_CELLS=4 TOTAL=180; JSON_FILES=39 JSON_BINDINGS=74;
TSV_ROWS=74 TSV_NAMES=39. Первое широкое startswith(owner-) ошибочно
включало прежние owner-update миры (157/12/11); исправленный селектор
называет owner-source-/owner-grandfather-/owner-permit- и даёт 164/12/4.

```text
--repo .: KLETKI=180 ZELENYE=180 KRASNYE=0 (rc 0)
--model: KLETKI=180 ZELENYE=180 KRASNYE=0 (rc 0)
--stabs: STABY=39 SVJAZI=74 POIMANY=74 ZHIVYH=0 (rc 0)
--sintaksis: SYNTAX rc=0 (rc 0)
228 --repo .: KLETKI=153 ZELENYE=153 KRASNYE=0 (rc 0)
```

Команда производственного доказательства (с очищенным GIT_* окружением):
`python3 fixtures/workshop_project/okno_frozen_v_pr_218/production_mutants.py --candidate e60a0bf35753399fee6b21b2e21ca5ea6709f4de --adv218c-owner`
Драйвер rc 0, PRODUCTION_MUTANTS=4; каждый мутант — отдельный --no-hardlinks
клон внутри scratch, после честного контроля; полный --repo мутанта rc 1.

```text
frozen-owner-source-invalid-event GREEN rc=1
frozen-owner-source-invalid-event RED rc=0 DIAGNOSIS,OWNER_SOURCE_CLEAN_WINDOW,OWNER_SOURCE_DIAGNOSIS,RC
KLETKI=180 ZELENYE=178 KRASNYE=2
charter-owner-grandfather-match GREEN rc=0
charter-owner-grandfather-match RED rc=1 RC
KLETKI=180 ZELENYE=179 KRASNYE=1
charter-owner-source-invalid-event GREEN rc=1
charter-owner-source-invalid-event RED rc=0 DIAGNOSIS,OWNER_SOURCE_CLEAN_WINDOW,OWNER_SOURCE_DIAGNOSIS,RC
KLETKI=180 ZELENYE=178 KRASNYE=2
charter-owner-permit-match GREEN rc=0
charter-owner-permit-match RED rc=1 RC
KLETKI=180 ZELENYE=179 KRASNYE=1
PRODUCTION_MUTANTS=4
```

Оба validate-off меняют ровно `owner_override_validate || exit 1` на
`if [ "$PR_ACTIVE" = 1 ]; then :; else owner_override_validate || exit 1; fi`.
Честный invalid: stdout пуст, stderr начинается самостоятельной строкой
OWNER_OVERRIDES_INVALID: registry/owner-overrides.tsv:1: нужно ровно шесть TAB-полей.
Мутант charter: stdout пуст, rc 0, stderr несёт pr: check_charter и
«уставных документов в окне PR: 0 · изменений в них: 0 · с разрешения: 0».
Мутант frozen: rc 0, pr: check_contract_frozen и нулевой итог реестра.
Честные empty/valid клетки обоих режимов остаются зелёными на всех мутантах;
grandfather/permit соседние пути отвергаются и на честном кандидате.
Полные RAW bytes обеих труб печатает драйвер до и после каждой мутации.

Первый --model дал 178/180: hooks razreshil оказались после library-return,
из-за чего frozen потерял импорт функции. Hooks перенесены перед возвратом;
повторный полный --model 180/180. Это ремонт инструмента, не поимка продукта.

## Карта классов

- К-01 · чисто · вход: исправительный Б-1 Adv218c, предмет/контракт не расширены · - · -
- К-02 · чисто · вход: frozen 218/1 и контракт 228, вердикт с драйвером прочитаны · - · -
- К-03 · чисто · вход: оба настоящих CLI и реальный lib_owner.sh, не fallback · - · -
- К-04 · чисто · вход: только семья 218; мутации production в одноразовых клонах · - · -
- К-05 · чисто · вход: назначенные двери и rc перечислены выше · - · -
- К-06 · чисто · вход: настоящий Git; ошибки инструмента не считаются поимкой · - · -
- К-07 · чисто · вход: полные --model/--stabs зелены · - · -
- К-08 · чисто · вход: четыре производственные PR-only мутации пойманы полным --repo · - · -
- К-09 · чисто · вход: invalid/empty/valid, event/explicit, оба CLI, match/neighbor · - · -
- К-10 · чисто · вход: отдельные Cell и литеральные rc/причины до субъекта · - · -
- К-11 · чисто · вход: ожидания в памяти; TSV субъекта не перечитывается как оракул · - · -
- К-12 · чисто · вход: штатный валидатор 228, JSON, Git, bash -n/pinned shellcheck · - · -
- К-13 · н/п · вход: нет секретов/owner-identity, только синтетические полномочия · - · -
- К-14 · чисто · вход: empty/valid/match зелены, neighbor/invalid честно отказывают · - · -
- К-15 · чисто · вход: catalog и независимые JSON/TSV/partition подсчёты согласованы · - · -
- К-16 · чисто · вход: доверенная среда/PATH/event не расширяются · - · -
- К-17 · н/п · вход: станционный guard, продуктовой модели 188 нет · - · -

## Граница и процесс

Полный CI, новые судьи, done-гейты, соседние 200/207/210/217 и повтор прежних
production_mutants не запускались: назначен Б-1 и регресс 228. Публикационный
предикат отдельно не мутировался: соседями выбраны grandfather и permit.
Новых находок продукта вне задания нет. Журнал А-NN только main — здесь не
меняется. Процессное наблюдение: библиотечный early-return необходимо
сохранять при усилении reference; потерю импорта обнаружили прежние парные
frozen-клетки, без ослабления ожиданий. Push не выполнялся.
