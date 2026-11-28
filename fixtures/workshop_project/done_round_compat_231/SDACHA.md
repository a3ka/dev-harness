# СДАЧА 231 — формы done из закоммиченного конфига (R-0162)

ПРЕДМЕТ: три исторических представления done из config/done_forms.json; самостоятельная установка регресса 224 и усиления по FAIL Adv231/Adv231b (Unicode/CR/LF/не-UTF-8 имена носителей и повтор ключа policy). Production scripts/done_contract.sh в сдаваемой пачке не меняется. История до freeze и прежние исправительные круги сохранены ниже.

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-231-v1.md

## Усиление по FAIL Adv231b, вызов 2

База: 81be45ff8293a0045727d726b92bf6213e41fef3. Вердикт fcbf13aff:verdicts/adversary/contracts-231-impl-v2.md прочитан целиком. По task-architect231y.md добавлены ровно три клетки; frozen, production, прежние 102 клетки и их ожидания не меняются. Граница задания: LF, CR и не-UTF-8 имена непосредственных HEAD-кандидатов дают именованный отказ без тега; нормализации имён нет. Другие классы имён не добавлены.

| Новая клетка | Второй параллельный accept-носитель того же OBJECT, рядом с impl-v1.md | Ожидание | Production до ремонта |
| --- | --- | --- | --- |
| review-lf-name | impl-v١\<LF\>x.md, U+0661 и реальный LF | rc 1, VERDICT_ROUND_INVALID, тега нет | RAW_RC 0; RC,DIAGNOSIS,TAG_ON_REFUSAL |
| review-lf-ascii-name | impl-v1\<LF\>x.md, ASCII и реальный LF | rc 1, VERDICT_ROUND_INVALID, тега нет | RAW_RC 0; RC,DIAGNOSIS,TAG_ON_REFUSAL |
| review-nonutf8-name | impl-v\<FF\>.md, настоящий байт 0xFF | rc 1, VERDICT_ROUND_INVALID, тега нет | RAW_RC 0; RC,DIAGNOSIS,TAG_ON_REFUSAL |

Шов — прежний настоящий CLI. Path создаётся штатным Path с filesystem surrogateescape для FF; содержимое файла, Git-коммиты и параллельность носителей настоящие. Ожидание полного пути снимается в make_world до субъекта; для трёх новых клеток stderr сравнивается побайтово с целой именованной диагностикой, включая LF/FF в поле пути. Старый оракул остальных клеток сохранён; decode(surrogateescape) не теряет байты.

Н-39: новый stabs/line-carriers/done_contract.sh — точный production на line_carriers_base 81be45ff8293a0045727d726b92bf6213e41fef3 с построчным конвейером после NUL-чтения. build.py PRODUCTION_STABS связывает его с каждой новой клеткой отдельно; source.json и stabs.tsv генерируются из этого кода. Прежние стабы/связи сохранены.

Честный reference до построчного фильтра проверяет полные NUL-пути кандидатов: UTF-8 decoding и отсутствие LF/CR; отказ VERDICT_ROUND_INVALID печатает исходные байты пути без нормализации. Одинаковая проверка подключена к review/adversary. Одноразовый минимальный патч production доказан через probe.suite, затем отменён `git checkout -- scripts/done_contract.sh`: новые три клетки GREEN RAW_RC 1; review-v-no-call/review-bare/config-equivalent GREEN RAW_RC 0; прежние review-unicode-digit-second/review-cr-name GREEN RAW_RC 1. SCOPED after: 8 клеток, 0 красных; before: 3 клетки, 3 красных. Production-патч не сдаётся.

Генератор: NOSITELI 29 STABY 28 SVJAZI 75. Независимый AST/FS/TSV census: OLD_CASES 102 NEW_CASES 105 REMOVED []; прежние значения WORLDS/REVIEW_WORLDS/PRODUCTS/CONFIG_CASES/CONFIG_REFUSALS сохранены; файлов стабов 28, строк TSV 75. --catalog: rc 0, KLETKI 105 STABY 28 SVJAZI 75.
Один проход каждой команды B: --catalog rc 0 (105/28/75); --model rc 0 (KLETKI 105 KRASNYH 0); --stabs rc 0 (STABY 28 SVJAZI 75 ZHIVYH 0); --sintaksis rc 0 (SINTAKSIS 30 SHELLCHECK 2). Явно заданы PYTHONDONTWRITEBYTECODE=1 и VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck; TMPDIR="$PWD/tmp/scratch-arch231y". Сырые логи: tmp/results-arch231y/{catalog,model,stabs,sintaksis}.{stdout,stderr}, результаты — tmp/results-arch231y/results.json. Полный production --repo и дополнительные регрессы в этом узком круге не запускались.


Кандидат наблюдения для main-журнала, без номера и записи из wip: NUL-чтение Git теряет гарантию сохранности имён при последующем переходе к LF-разделителям и локалезависимому grep. Цена — FAIL Adv231b после первого ремонта; источник — verdicts/adversary/contracts-231-impl-v2.md; класс — конструкция представления входа. Закрыто тремя адресными клетками, production-стабом и честным контролем до фильтра. Основной ремонт остаётся implementer.

## Усиление по FAIL Adv231

База: bf342bc1776db1ca0fbb376c990897f1ace4fda7. Вердикт прочитан целиком из 2c79ce40072503edfa93f138610b838e44d91b36:verdicts/adversary/contracts-231-impl-v1.md. Frozen-контракт, production, прежние 99 клеток и их ожидания не меняются. По заданию добавлены три клетки для двух классов отказа; допустимость усиления дублей policy задана task-architect231x.md, не выведена из JSON Schema.

| Новая клетка | Ожидание: rc 1, тега нет | Production до ремонта: RAW_RC / ошибка оракула |
| --- | --- | --- |
| review-unicode-digit-second | VERDICT_ROUND_MISSING; второй независимый носитель impl-v١.md с U+0661, тот же OBJECT | 0 / RC,DIAGNOSIS,TAG_ON_REFUSAL |
| review-cr-name | VERDICT_ROUND_INVALID; имя impl-v1\<CR\>.md, где \<CR\> обозначает настоящий U+000D перед расширением | 1 / DIAGNOSIS: вместо INVALID дверь сообщает «вердикт ревьюера не найден» |
| config-duplicate-key | done: DONE_FORMS_CONFIG; version=2 перед штатным version=1 в одном объекте | 0 / RC,DIAGNOSIS,TAG_ON_REFUSAL |

Н-39: привязка исполняется в build.py PRODUCTION_STABS → source.json/stabs.tsv. Новый stabs/quoted-carriers/done_contract.sh — production с сохранённым прежним чтением имён и исправленным только разбором дублей; оба адресных входа красны отдельно (RAW_RC 0 и 1 соответственно). Новый stabs/config-duplicate-accepted/done_contract.sh — production с исправленным только чтением имён, принимающий дубль (RAW_RC 0). Мутанты получены из закреплённого production_base, не из имитации CLI; прочие адресные связи сохранены.

Reference получает NUL-чтение Git-имён до существующего селектора и json object_pairs_hook до прежнего настоящего JSON Schema-валидатора. Минимальный одноразовый патч production применён только для доказательства: новые три клетки GREEN RAW_RC 1, честные review-v-no-call/review-bare/config-equivalent GREEN RAW_RC 0; scoped rc 0, 6 клеток, 0 красных. Затем `git checkout -- scripts/done_contract.sh`: production-патч не сдаётся. До патча scoped rc 1, 3 клетки, 3 красных. Полный `--repo .` повторно не запускался; до реализации новые отказы ожидаемо красные, обещание CI не ослаблено.

Один проход каждой команды B: --catalog rc 0 (KLETKI 102 STABY 27 SVJAZI 72); --model rc 0 (102/0); --stabs rc 0 (27/72/ZHIVYH 0); --sintaksis rc 0 (SINTAKSIS 29 SHELLCHECK 2). Явно заданы PYTHONDONTWRITEBYTECODE=1 и VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck; TMPDIR внутри копии. Сырые логи: tmp/results-arch231x/{catalog,model,stabs,sintaksis}.{stdout,stderr}.

Независимый census: старые CASES с базы через exec сохранены все (99→102, REMOVED []); WORLDS и PRODUCTS структурно равны прежним Python-литералам; файлов стабов 27, строк TSV 72. Перегенерированы reference, прежние адресные мутанты и хеши носителей: это общий честный контроль, не смена старых ожиданий.

Кандидат наблюдения для main-журнала (без номера и без записи из wip): Git quotePath меняет представление пути раньше грамматического селектора и может скрывать независимый носитель; Schema после last-key-wins разбора не видит повторов ключа. Цена — FAIL Adv231; класс — конструкция входного контроля. Закрыто тремя адресными клетками, двумя production-мутантами и честным эквивалентным JSON/ASCII-контролем. Основной ремонт остаётся implementer.

## Обещание и наблюдение

Полный CLI, настоящий Git, rc и раздельные трубы, annotated done на исходном HEAD; отказ без тега и изменения HEAD. Ожидания и HEAD снимаются до субъекта; конфиг/схема — из installation HEAD, отдельно от author HEAD/index/worktree/env. Новые формы задаются только конфигом, JSON Schema проверяет настоящий validate_std json. Оракул старых клеток 224 не меняется.

База исправления 4ad679feda7bd00e8884ee77a6d74a62d6db4285. Source-базис двери 568f0ea63271e3461b574105cba8faec7563a8fd сохранён. Scratch, TMPDIR и origin-клон — только внутри своей копии. Независимый TMPDIR — вложенный пустой Git-репозиторий без HEAD: Git не может подняться к HEAD родителя, записи вне копии не нужны.

## Адресная дельта frozen

v+1 224 делегирует формы/сверку вызова конфигу 231; v+1 201 делегирует литералы ПРОДУКТ тому же источнику (уже в базе). В этом исправлении 201 не меняется: его установщик не задействован, production-регресс отдельно запускается прежней командой.

review-conflict: было rc 1 VERDICT_ROUND_CONFLICT → стало rc 1 VERDICT_ROUND_DUPLICATE (ключ 3000000000).

adversary-conflict: было rc 1 VERDICT_ROUND_CONFLICT → стало rc 1 VERDICT_ROUND_DUPLICATE (ключ 3000000000).

Третья дельта 224: общий install после прежнего копирования scripts/ и bash -n создаёт свой Git, копирует config/done_forms.json, config/done_forms.schema.json, ops/server/validators.tsv и коммитит HEAD. Остальные scripts/ и все старые клетки/ожидания неизменны. Черновик 224 дополнен отдельным коммитом; строку слова владельца оформляет orchestrator, не architect.

## Дельта

Единственный блок К-04/К-07 закрыт способом канон/инструмент: обе батареи используют общий настоящий install 224 и прежний suite 224 без адаптера install_policy. Конфиг читается из HEAD собственной установки. Снятие/граница не применены: обещание сохраняется полностью. Новый оракул не написан — install224.py вызывает прежний suite на честных historic186 и соседнем historic129, сохраняя его проверки rc/труб/тега/HEAD.

Мутация критика — точный прежний scripts-only installer, генерируемый в stabs/scripts-only/install.py. Адресная связь задана install224.LINKS, включена build.py в прежние source.json/stabs.tsv и выполняется независимо. Она предъявляется только независимому TMPDIR, где дефект наблюдаем; checkout-клетка — честный эквивалентный режим. Прежние 97 клеток/24 стаба/68 связей сохранены; добавлены две клетки среды и один стаб/одна связь. Каждый режим отдельно вызывает оба исторических входа. Значения SHA/идентификаторов не становятся оракулом.

- К-04 · канон/инструмент · fixtures/workshop_project/done_round_compat_231/install224.py --case install224-checkout · 0 · 0
- К-07 · канон/инструмент · fixtures/workshop_project/done_round_compat_231/install224.py --case install224-independent · 0 · 0
- К-07 · канон/инструмент · fixtures/workshop_project/done_round_compat_231/install224.py --case install224-independent --scripts-only · 1 · 1

## Измерения исправления

До правки install: install224-independent rc 1, historic186 и historic129 RAW 1 b'' b'done: DONE_FORMS_CONFIG\n', RED RC,TAG_TARGET,STDERR. Внутри checkout оба входа RAW 0, rc 0 — случайная родительская установка.

После правки install: оба режима rc 0, historic186 и historic129 RAW 0 b'' b'', GREEN. Прежний scripts-only installer в независимом TMPDIR rc 1, оба входа RAW 1 b'' b'done: DONE_FORMS_CONFIG\n'. Команды — строки дельты; результаты получены до полного origin-прогона.

Генератор: NOSITELI 26 STABY 25 SVJAZI 69. Census 97→99 клеток, 24→25 стабов, 68→69 связей; независимая мера — прежний AST-каталог плюс install224.CASES, файлы стабов и строки TSV. Полные прогоны выполняет acceptance.py по одной, включая reference и production 224 в ОБОИХ TMPDIR, регрессы 201/187/193, pre_critic, check_sdacha --run, precision и spec. Сырые stdout/stderr/results.json сохраняются в tmp/acceptance231 внутри origin-клона.

B = bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh. До реализации B --repo . намеренно красен: прежние 56 клеток совместимости (старые имена, независимый вызов, конфиг/точка). Две новые клетки установщика проверяют честную установку и не добавляют production-отказов. Регресс production 224 до реализации красен ровно review-conflict/adversary-conflict; reference должен быть зелён независимо от TMPDIR.

Полный origin-прогон кандидата 371542d792cc32e0ebb32d208ba13495599e095f, `tmp/verify231-origin`: B --model rc 0 (99/0); --stabs rc 0 (25/69/ЖИВЫХ 0); --sintaksis rc 0; --catalog rc 0 (99/25/69); --repo . rc 1 (99/56). Оба install-контроля rc 0, scripts-only rc 1. B --regression224: checkout rc 0 и independent rc 0, каждый 100/0. Production 224: checkout rc 1 и independent rc 1, каждый 100/2, ровно review-conflict/adversary-conflict. 201 rc 0 (62/0); 187 rc 0 (111/0); 193 rc 0 (152/0). Context rc 0 (84 декларации), schema/precision/spec rc 0. pre_critic/check_sdacha первично rc 1: машинная грамматика листа не допускает python3 как первый токен команды. Исправлена только запись трёх команд дельты на прямой исполняемый .py; смысл и код проверок не меняются, дорогие поведенческие прогоны не повторяются.

Именованные 56 красных B --repo .: для КАЖДОЙ роли review/adversary — back181, back179, mobile218, krug, bare-duplicate, old-conflict-low, old-conflict-high, numeric-fail, numeric-accept, three-digits, ten-digits, old-zero, old-leading-zero, old-empty, krug-zero, krug-leading-zero, plain-call-high, plain-call-low, plain-v, plain-order, same-call, live227, config-name-added, config-name-removed; дополнительно product-live215, product-config-added, config-broken, config-empty, config-missing, config-schema, config-version, config-control.

После исправления только грамматики листа, кандидат 60c5571f4 в том же origin-клоне: `bash scripts/pre_critic.sh contracts/231-sovmestimost-doski-224.md` → RAW_RC 0, «КРИТИК: дверь зелёная»; `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400 bash scripts/check_sdacha.sh . contracts/231-sovmestimost-doski-224.md --run` → RAW_RC 0, «СДАЧА: лист зелёный (двери=7 карта=17/17 дельта=3)». Каждый адресный вход дельты выполнен; отказы config на прежнем установщике не подменены зеленью.

## Двери

- Sintaksis · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --sintaksis · 0 · 0
- Catalog · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --catalog · 0 · 0
- Schema · bash scripts/validate_std.sh json config/done_forms.schema.json config/done_forms.json · 0 · 0
- Context · fixtures/workshop_project/done_round_compat_231/context.py · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/231-sovmestimost-doski-224.md · 0 · 0
- Consumer · bash scripts/check_spec_ready.sh . contracts/231-sovmestimost-doski-224.md · 0 · 0
- Precritic · bash scripts/pre_critic.sh contracts/231-sovmestimost-doski-224.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери формы, pinned shellcheck и validate_std json · - · -
- К-02 · чисто · вход: task-architect231c.md и предшествующие задания, R-0162, отдельный коммит frozen 224 · - · -
- К-03 · чисто · вход: переход v+1 224/201 до freeze 231, слово владельца оформляет orchestrator · - · -
- К-04 · чисто · вход: контракт 231 разрешает ровно установщик и две клетки 224, context.py высшие frozen · - · -
- К-05 · чисто · вход: B --model/--repo, rc/трубы/tag/HEAD; legacy/215/227 без переименований · - · -
- К-06 · чисто · вход: ошибка среды/таймаут/синтаксис rc 2 NOT_IMPLEMENTED, не предметная поимка · - · -
- К-07 · чисто · вход: install224.py оба TMPDIR, общий install и настоящий suite 224, historic186/historic129 · - · -
- К-08 · чисто · вход: B --stabs, scripts-only только на independent-клетке, прежние адресные связи сохранены · - · -
- К-09 · чисто · вход: review/adversary, оба направления конфликта, numeric 2/10/100, два режима TMPDIR · - · -
- К-10 · чисто · вход: committed installation HEAD против index/worktree/author/env, ожидания до субъекта · - · -
- К-11 · чисто · вход: source.json хеширует носители, TSV из кода, прежний suite хранит ожидания до двери · - · -
- К-12 · чисто · вход: bash -n, pinned shellcheck, compile Python, JSON Schema через validate_std · - · -
- К-13 · н/п · новых credentials и внешней сети в оракуле нет · - · -
- К-14 · чисто · вход: station без/с точкой, owner/repo., filename-only, equal-call, JSON-equivalent, checkout TMPDIR · - · -
- К-15 · чисто · вход: --catalog, AST/FS/TSV census, прежние 97/24/68 сохранены · - · -
- К-16 · чисто · вход: границы и ловцы сохранены, обещание регресса не сужено · - · -
- К-17 · н/п · продуктовая модель 188 не объявлена, новых операций/writer/scope_id нет · - · -

## Наблюдение процесса

Кандидат записи main-журнала без самовольного номера: при новом installation HEAD старый установщик scripts-only случайно зеленеет внутри checkout, читая чужой HEAD; явная изоляция TMPDIR пустым Git-контейнером делает дефект наблюдаемым без записи вне копии. Цена — один исправительный круг Crit231; источник — verdicts/critic/contracts-231-v1.md; класс — конструкция регрессионной установки. Закрыто общим install и адресной scripts-only мутацией на historic186/historic129 в независимом TMPDIR. NABLIUDENIA_ARCHITECT.md в wip не меняется; запись в main — orchestrator.
