# Контракт 240 — TOKEN-API: токен GitHub вне argv curl

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый — контракт и красная батарея; production раздаётся implementer после critic/freeze.
КЛАСС РИСКА: рисковый — безопасность и авторизация: секрет GitHub читается из argv процесса, а переопределение API может передать его чужому хосту. После реализации обязательны adversary, затем reviewer.
АРХИТЕКТУРА: н/п — станционный транспорт GitHub, продуктовая модель 188 не объявлена.
СДАЧА: fixtures/workshop_project/token_api_240/SDACHA.md

КОНТЕКСТ: слово владельца R-0160 (26.11.2026) «да, давай отложим» — TOKEN-API после потоков Fable 227/228/229 и 231; очередь, строка 16: токен через stdin либо файл 600, хост только api.github.com. Затравка R-0538 передаёт эту рамку; отложенные предметы завершены по входному заданию. Нового разрешения на изменение frozen-обязательств нет.
КОНТЕКСТ: база конструкции 3b86400f232c57892f9be537f1aef5d93ff28566; HANDOFF называет более ранний main a84e8409e, дерево — истина. SourceCanon не объявлен. Швы заданы заданием: реальные CLI пяти скриптов и единый transport CLI; PATH-наблюдатель /proc исполняет настоящий curl, TLS-сервер отдельно видит Authorization.
КОНТЕКСТ: совместимость с frozen 087/2 И-3 и 071/3 И8 включает HTTP loopback с заданным токеном, не только tokenless-швы. Это явное уточнение буквального «только api.github.com»: граница: петля = не утечка; ловец adversary/reviewer; вопрос подтверждения — в батч владельца. Разрешение владельца на это уточнение здесь не заявлено; чужой сетевой хост по-прежнему запрещён.

## Существующее

Сверка до кода: contracts/, registry/plan.tsv, scripts/, fixtures/, git branch -a; gh pr list --limit 30 --json number,title,headRefName дал rc 1 «no git remotes found». Подмены origin не делалось; live-сверку PR перед интеграцией выполняет оркестратор. TOKEN-API transport среди найденного нет; существующие wip/071/087 — соседние механизмы, не решение утечки. Это новый номер по владельцу, не v+1 пяти разных предметов.

- В базе токен в argv образуют scripts/check_ci_gate.sh:111,189; ci_diag.sh:48,85; ci_klass.sh:178; done_contract.sh:728,990; gitw_preflight_071.sh:415. Это восемь мест в пяти скриптах; номера 571/825/392 из затравки устарели. В дереве нет lib/ и libs/; существующий стиль общих модулей — scripts/lib_*.sh, соседние CLI и Python-модули scripts/. Новый транспорт живёт там же, не создаёт второй каталог библиотек.
- check_ci_gate уже имеет обычный режим 4б/087 и писатель --check-row/098. ci_diag читает check-runs, шаги и лог (редирект -L), берёт GITHUB_TOKEN из ENV либо .env. ci_klass dokaz читает артефакты и пересчитывает хеш настоящим Git. done выполняет compare и arch check-runs; успешный эффект — done-тег. Предполёт 071 читает PR-CI перед отправкой; 087 vorota и остальные ноги остаются настоящими.
- Живой высший frozen/contracts/071/3^{commit}:contracts/071-predpolet-gitw-push-main.md, И8: «Ровно одна ручка тестов: GITW_PREFLIGHT_071_API» направляет запрос на локальный стаб. frozen/contracts/087/2^{commit}:contracts/087-ci-b-klassy-izmenenij-hesh-koda.md, И-3: CI_KLASS_API, затем GITHUB_REPOSITORY (+GITHUB_API_URL), затем origin; GITHUB_TOKEN при наличии — заголовком. Локальный шов с токеном сохраняет запрос с Authorization и успешный rc при подходящем JSON; снятие токена не считается сохранением. Оба frozen-блоба прочитаны, не изменяются; данные об их обязательствах закреплены в source.json.
- fixtures/workshop_project/done_dver_soderzhatelnaja_201/dver_probe.py:build переиспользуется на закреплённой базе для настоящих compare/arch миров, а не переписывается. Старые check_ci_gate, ci_b_087 и gitw_predpolet имеют полезные Git-миры, но curl-ответчики не различают «Authorization отключён» и «токен вне argv». TOKEN-API добавляет именно независимое наблюдение argv и wire, не заменяет соседние семьи.
- Механизмы proxy/metering с Bearer — не GitHub-token-in-curl-argv и в зону не входят. 070 ограничивает полномочия токена, 142 сканирует дерево; ни один не меняет exec argv. Контракт не повторяет их суждения.
- Н-39/А-118: адресная связь мутации с различающим входом и предметным диагнозом — в коде; ошибка инструмента не считается пойманным дефектом. Н-71: владение взято из высших ЖИВЫХ frozen-блобов; source.json хранит tag-object, blob и дословные ЗОНА-строки. Н-52: красное production и зелёная fixture-модель докладываются раздельно. 237: постоянная батарея использует закреплённый BASE и собственные Git/origin, не будущие refs установки.

## Frontier

Транспорт: восемь независимых stdin-правок отклонены — измеренная утечка уже размножена по пяти потребителям, а политика origin/redirect снова разойдётся. Выбран единый соседний Python CLI с настоящим curl и stdin заголовков (--header @-): Python уже требуется воротами, секретного файла нет, JSON/Git/CI-решения остаются потребителям. Полный переход на gh/urllib отклонён — меняет сетевой клиент и API-отказы без нужды для названной боли.

Совместимость по FAIL К-03:
1. Требовать owner/v+1 087 (и сверку 071) с исключением credentialed-шва. Отклонено: ломает уже документированный локальный вход, не исправляет наблюдённую утечку argv и требует отсутствующего разрешения на смену frozen.
2. Сохранить credentialed loopback, запретить остальные не-api.github.com хосты и любые редиректы credentialed-петли (выбрано). Локальный HTTP остаётся настоящим frozen-швом; токен идёт stdin, ни один redirect не выносит его с петли. Цена — явная граница буквального слова владельца в КОНТЕКСТЕ и НЕ ЗАЩИЩАЕТ, а не молчаливое расширение допуска.

## Предмет и инварианты

Один наблюдаемый результат: все GitHub Bearer-запросы названных потребителей доставляют исходный токен разрешённому API, но секрет отсутствует в argv curl и процессов-обёрток. Обещание проверяется отдельно по /proc и wire; успешный CI/доказательство/done-эффект не заменяется отсутствием запросов.

И1. Все места из §Существующее переходят на scripts/github_api_240.py. Публичный CLI: python3 scripts/github_api_240.py [--timeout N] [--fail] [--logs] URL; N — положительное целое, умолчание 20 секунд. URL — один аргумент; произвольные curl-флаги не принимаются. stdout — байты тела; rc curl при сетевом/HTTP/запрещённом последующем протоколе сохраняется, локальный отказ политики — rc 2 с TOKEN_API_HOST, TOKEN_API_TOKEN либо TOKEN_API_REDIRECT; неполадки среды — rc 2 NOT_IMPLEMENTED. Потребители сохраняют свои rc-классы, JSON-проверки, отсутствие эффектов при отказе и прежние таймауты 20/25/30/40. --fail сохраняет прежний curl -f; без --fail HTTP-body остаётся доступен done для предметного разбора.

И2. Токен берётся из окружения (GITHUB_TOKEN с приоритетом, иначе GH_TOKEN), никогда из аргумента CLI; ci_diag сохраняет .env-fallback, передавая его тем же не-argv каналом. Значения — непустые ASCII-байты 0x21..0x7e; CR/LF/прочие управляющие/пробелы отклоняются до сети без печати значения. Токен доставляется ровно одним Authorization: Bearer <исходные байты> через stdin curl, в том числе на разрешённый локальный API-шов; токен не появляется в командной строке ни curl, ни промежуточного процесса. Нельзя заменить задачу удалением Authorization. stdout/stderr не содержат токен; диагностические сообщения транспорта — фиксированные имена причин, без эха запросных credentials. curl запускается без пользовательского curlrc (-q первым флагом); нового секретного файла нет.

И3. При непустом токене замкнутый допуск: HTTPS api.github.com без порта либо с :443; также HTTP/HTTPS loopback с hostname ровно 127.0.0.1, ::1 либо localhost и любым допустимым URL-портом для локальных API-швов 071/087. Scheme/hostname сравниваются после стандартного URL-разбора с каноном; регистр hostname и явный :443 не меняют допуска. Userinfo, fragment, управляющие/пробельные байты URL, иной hostname/суффикс, HTTP api.github.com и нестандартный порт api.github.com дают TOKEN_API_HOST до запуска curl; значения URL не превращаются в regex/glob. Остальные части URL — данные стандартного URL, не дополнительные curl-опции. Непетлевой CI_KLASS_API/GITHUB_API_URL/GITW_PREFLIGHT_071_API не получает токена.

И4. API-швы 071/087 сохраняются и с токеном на петле: подходящий ответ CI_KLASS_API либо GITHUB_API_URL даёт исходное dokaz <head_sha>, rc 0 с Authorization; GITW_PREFLIGHT_071_API — исходный успешный предполёт с Authorization. При пустых GITHUB_TOKEN/GH_TOKEN прежние tokenless API-швы сохраняются без добавления Authorization. Непустой токен плюс иной чужой API даёт отказ, а не автоматическое снятие Authorization. Прежняя возможность подложить зелёный tokenless-сервер остаётся существующим остаточным риском 071, не новым секретным каналом.

И5. Credentialed loopback не следует ни одному редиректу: любой первичный 3xx даёт rc 2 TOKEN_API_REDIRECT, в том числе с --logs; вне петли запросов нет. Для api.github.com --logs сохраняет получение логов GitHub: первоначальный API-запрос не следует редиректу с credentials. При HTTPS Location логи скачиваются отдельным tokenless curl, включая цепи редиректов только HTTPS; HTTP/userinfo первоначального назначения даёт TOKEN_API_REDIRECT, переход HTTPS→HTTPS→HTTP блокируется настоящим curl с сохранением его rc. Authorization не переносится даже при редиректе на тот же hostname. Не-log запросы не получают автоматического -L. Первичный API Bearer и последующий tokenless запрос наблюдаются раздельно; отключение всех credentials не удовлетворяет И2.

И6. Батарея строит собственные настоящие Git-миры и origin, снимает ожидания до субъекта в память. --repo использует настоящий production заданного дерева и не подставляет модель при отсутствии helper. --model/--stabs — fixture-only на BASE, не production. PATH observer только направляет DNS/TLS на локальный сервер, снимает /proc cmdline и запускает НАСТОЯЩИЙ curl; ответы и Authorization приходят по настоящему HTTP/TLS. Проверка не извлекает тела функций и не имитирует пять CLI. Факт пути/число запросов и успешный предметный эффект проверяются наряду с header и argv.

## Модель угроз

ЗАЩИЩАЕТ:
- От раскрытия GitHub Bearer через Linux /proc/<pid>/cmdline и обычный ps в названных curl-потребителях — secret-free argv при сохранённой wire-авторизации.
- От передачи credentials чужому API через существующий ENV-шов и от credentialed redirect на storage/HTTP — замкнутый credentialed origin и отдельный tokenless log-запрос.
- От плацебо «перестали авторизовываться» — wire/header, достижимость каждого CLI-пути и предметные эффекты судятся независимо от argv.

НЕ ЗАЩИЩАЕТ:
- От чтения окружения/памяти/pipe тем же uid, root, ptrace или злонамеренного PATH/curl/CA/proxy; это не sandbox. Ловцы — эксплуатация станции, штатный write-guard, adversary/reviewer. /proc/environ и xtrace не объявляются закрытыми этим предметом.
- От намеренной подмены tokenless API зелёным сервером — прежний остаток 071, ловец владелец/ревьюер; шов сохраняется по frozen.
- От недоверенного локального слушателя/резолвера localhost — разрешённая петля не считается чужим сетевым хостом, но не удостоверяет процесс получателя; ловцы adversary/reviewer и подтверждение границы в батче владельца. Это явное уточнение «только api.github.com», не утверждение о полученном разрешении.
- От утечек секретов в других процессах/метеринге, сохранённых .env и произвольных API-body с секретами — существующие 070/142 и ревьюер; новая глобальная DLP не вводится.
- От недоступности GitHub, rate limit, DNS/TLS/proxy ошибок и kill -9 — прежние fail-closed rc потребителей, эксплуатация; доступность сети не обещана.

## Демаркация и self-application

Конформные входы: настоящие Git-миры по git(1), старые API JSON по соседним контрактам; transport URL по стандартному urllib.parse, credentialed часть замкнута И3; токен по И2; API override без токена — прежняя грамматика 071/087. Валидный контрпример = расхождение на таком входе и инвариантность к значениям токена, SHA, имени репо, порта mock и порядка JSON. Намеренно недопустимые origin/header — негативные входы отказа, не причина объявлять честный API неконформным. Значения и rc ожидаются до вызова, не перечитываются из мира субъекта. Полная --model включает self-application собственных честных URL, явный :443, credentialed-петлю и tokenless-соседа; parsing_hygiene профиль вызывает те же различающие клетки, не второй оракул.

## Приёмка

B = bash fixtures/workshop_project/token_api_240/red_token_api_240.sh. Н-39: связи стаба и различающего входа живут только в коде батареи; контракт замораживает инварианты и rc-команды, не каталог клеток/мутаций (229).

- Дано production базы; когда B --repo .; тогда до реализации rc 1: ARGV_LEAK на достигнутых старых путях и TRANSPORT_MISSING на новом CLI. Это красное ДО, не блок среды и не реализованный предмет. После миграции та же команда обязана дать rc 0 с исходной wire-авторизацией, CI/dokaz/check-row/done эффектами и сохранёнными отказами.
- Дано pinned честный fixture-контроль; когда B --model; тогда rc 0: каждый реальный CLI достиг своего маршрута, секрет вне argv, токен на wire без изменения байтов. Негативные пары той же команды: чужой credentialed origin, HTTP api.github.com, userinfo, чужой порт и header-control дают локальный rc 2 и отсутствие запроса, HTTP 500 при --fail сохраняет rc 22 без secret-echo.
- Дано адресные мутации и честные соседи; когда B --stabs; тогда rc 0 только при собственном предметном отказе каждой связи и зелёном соседе на том же мутанте. Пустая выборка/недостижимый инструмент не считаются поимкой; ошибка среды — rc 2 NOT_IMPLEMENTED.
- Дано API-швы 071/087; когда B --repo . после реализации; тогда rc 0 батареи при прежнем успешном ответе петли с исходным Authorization и без токена без Authorization; credentialed-чужой адрес не получает запроса. Дано log redirect; та же команда наблюдает исходный Bearer только на API и успешные логи по HTTPS-цепи без него; HTTP Location/последующий HTTP-переход и redirect credentialed-петли отказывают.
- Правило стабильности 237: B --model и B --repo . используют неизменный BASE/свои origin; поздние собственный/чужой frozen-теги в toy-мире не меняют успешный tokenless-предполёт. Живая информационная census не становится постоянным оракулом.
- Self-application 041: до freeze B --parsing-model даёт rc 0 четырёх классов профиля; после реализации bash fixtures/parsing_hygiene_battery/run_battery.sh token_api_240 без модельного флага даёт rc 0 на настоящем transport. Профиль — потребитель тех же клеток, не отдельный URL-парсер.
- Правило формы: B --catalog; B --sintaksis; python3 -B fixtures/workshop_project/token_api_240/context.py; bash scripts/check_ceilings.sh .; bash scripts/check_spec_ready.sh . contracts/240-token-api-vne-argv.md; bash scripts/check_precision_gate.sh . contracts/240-token-api-vne-argv.md; bash scripts/check_provodka.sh . contracts/240-token-api-vne-argv.md; bash scripts/pre_critic.sh --repo . contracts/240-token-api-vne-argv.md; bash scripts/check_sdacha.sh . contracts/240-token-api-vne-argv.md --run — каждая rc 0 до передачи critic. context.py --live — отдельная сверка живых пересечений перед интеграцией, не потребитель будущих refs в постоянной батарее.
- После реализации: прежние scoped семьи check_ci_gate, ci_b_087 и gitw_predpolet/071, плюс done_dver_soderzhatelnaja_201 сохраняют результаты на tokenless mock и настоящие rc-отказы; их запускают main/CI, не заменяют новым transport-тестом. Строка CI check:token-api-240-family-selftest вызывает B --repo ., затем --model и --stabs; stdout не печатает секретных значений. Новая строка/замер — orchestrator.

ПРЕДПОСЫЛКИ:
- setting Linux /proc, bash, Git, Python 3 (ssl/tarfile), jq, curl с --header @-, OpenSSL, npm и штатный JSON Schema validator станции/CI; сетевой доступ к GitHub для production, но не для батареи.
- setting новых secrets/variables/environments/настроек GitHub нет; используются прежние GITHUB_TOKEN/GH_TOKEN и права чтения Actions/checks. Батарея удаляет ambient credentials и использует случайные синтетические токены, локальные TLS/HTTP и собственные Git-origin.
- setting shellcheck 0.11.0 через VALIDATE_STD_SHELLCHECK для формы; существующие CI-проводка и source-профили не меняются.

## Зоны и порядок

ЗОНА architect: contracts/240-token-api-vne-argv.md fixtures/workshop_project/token_api_240/ fixtures/parsing_hygiene_battery/profiles/token_api_240.sh
ЗОНА implementer: scripts/github_api_240.py scripts/check_ci_gate.sh scripts/ci_diag.sh scripts/ci_klass.sh scripts/done_contract.sh scripts/gitw_preflight_071.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml

Architect → critic → freeze оркестратором → implementer (helper + все потребители одним cutover без старых auth-argv/shims) → CI-проводка оркестратора → adversary → reviewer → штатный done/land. Чужие frozen-тексты, общие журналы, роли, proxy и реестровый mint вне пачки. Изменение frozen смысла требует owner/v+1, не молчаливого расширения 240.

## Пересечения

Адресный снимок высших живых frozen-тегов в source.json; каждое чтение произведено git show <ref>^{commit}:<path>. Список ниже — только транспортный cutover, не смена API/CI/done суждений. В 071/087 сохранены tokenless-швы и credentialed loopback с успешным предметным эффектом; иной foreign-host токен не разрешён. Граница уточнения слова владельца названа в КОНТЕКСТЕ. Общая CI-зона меняется только своей строкой/замером и регенерацией gen_ci_steps --write/--check, не чужими батареями.

ПЕРЕСЕЧЕНИЕ architect: contracts/240-token-api-vne-argv.md — 993 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/token_api_240/ — 054 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/token_api_240/ — 055 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_ci_gate.sh — 087 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_ci_gate.sh — 094 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_ci_gate.sh — 098 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_ci_gate.sh — 992 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/ci_klass.sh — 087 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/ci_klass.sh — 094 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 038 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 094 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 168 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 184 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 187 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 201 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 223 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 224 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 226 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 231 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 236 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 992 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 996 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/gitw_preflight_071.sh — 071 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/gitw_preflight_071.sh — 087 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/gitw_preflight_071.sh — 094 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/gitw_preflight_071.sh — 099 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/gitw_preflight_071.sh — 100 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ implementer: scripts/gitw_preflight_071.sh — 992 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только транспорт 240, остальное сохранено
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только транспорт 240, остальное сохранено

## ПРОВОДКА

ПРОВОДКА:
- guard=scripts/check_ci_gate.sh

ПРОВОДКА-ЭНФОРСМЕНТ: безопасность передачи выполняется общим транспортом внутри существующих CLI, а не поведенческой нормой роли. check_ci_gate уже используется штатным judge-gate; пять потребителей вызывают helper автоматически. Батарея потребляется rc-командами приёмки до CI-проводки; orchestrator подключает check:token-api-240-family-selftest и его замер, генерирует CI. Нового обходного ENV-флага для credentialed-транспорта нет.

## Незаполненные требования:
- Production сознательно не входит в пачку архитектора; предмет ещё красен и раздаётся после freeze. Технических неизвестных для конструкции нет. Credentialed loopback сохраняет frozen 071/087, иной чужой API не разрешён; вопрос подтверждения названной границы — в батч владельца.
