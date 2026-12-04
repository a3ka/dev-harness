# СДАЧА 240 — TOKEN-API, до реализации

База 3b86400f232c57892f9be537f1aef5d93ff28566. Швы — реальные CLI пяти потребителей и единственный transport CLI; production не изменён. Проверяемый transport пока отсутствует. Модель — только fixtures, pinned исходники; исполняются настоящие curl/Git/jq/done, не двойники. Ожидания token/header/rc/body/effect в памяти родителя до вызова. PATH observer снимает /proc argv самого себя и реального дочернего curl; отдельный TLS-сервер видит Authorization. Значения токенов случайные синтетические, ambient credentials удалены. Новые файлы source.json и context.py — снимок frozen владения; --live отдельно перед интеграцией, не постоянный движущийся оракул.

Собственный первый контроль --model дал rc 2 после шести зелёных CLI: в arch-мире ошибочно читался несуществующий compare-файл. Исправлена только подготовка мира: compare-file читается только для compare, arch — свой checkrun-file; повтор --model rc 0, КЛЕТКИ 26 КРАСНЫХ 0 (13.13 с). Это ремонт проверки, не дефект production.

Измеренное ДО: --repo . rc 1, КЛЕТКИ 26 КРАСНЫХ 22 (10.51 с): восемь независимых CLI-клеток ARGV_LEAK при правильном wire и предметном rc; четырнадцать клеток отсутствующего transport — TRANSPORT_MISSING; четыре прежних tokenless/будущих-ref контроля зелены. Честная модель не объявляет предмет реализованным. Полный сырой вывод доставляется оркестратору, а --repo остаётся красным до implementer.

Усиленный контроль после ремонта различения writer/HTTP: --model rc 0 (30 клеток), --stabs rc 0 (14 мутаций, 18 различающих связей, все соседи зелены), суммарно 27.51 с. Мутация legacy-writer сначала ошибочно мигрировалась вторым неякоренным поиском auth=(); якорь начала строки сделал обе миграции независимыми. HTTP origin, ошибочно разрешённый мутантом, мог умереть при TLS-handshake без wire-header: теперь отказ до запуска судится отдельно POLICY_EXEC по /proc, а не наличием header. Tokenless overrides реально исполняются на локальном HTTP, не только на TLS. Дополнительные честные контроли — .env-fallback, спецсимволы токена, same-origin tokenless redirect и HTTP-body без --fail; transport stdout/stderr сравниваются с замкнутым каноном, неизвестный вывод в отчёт не копируется.

Итоговый check_sdacha --run с VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1200 и SDACHA_BUDZHET_SEK=2400: rc 0, «СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=0)», 110.10 с. Исполнены все строки ниже: модель/мутации/четыре класса parsing-hygiene зелены, RepoRed — ожидаемый rc 1, check_ceilings/check_spec_ready/check_provodka/check_precision_gate/pre_critic/source gate — rc 0. Отдельный предыдущий пакет Context/Catalog/Syntax/Ceilings/Spec/Provodka также rc 0 (1.42 с); Context: 130 источников, 90 деклараций. Независимый AST-подсчёт дал SITES=8, DIRECT=17, SEAMS=5, cells=30, mutants=14, links=18, rc 0; это разбор структуры, не повтор вывода --catalog. Production, CI и frozen-соседи не изменены; шага done для 240 ещё нет.

## Двери

- Syntax · bash fixtures/workshop_project/token_api_240/red_token_api_240.sh --sintaksis · 0 · 0
- Catalog · bash fixtures/workshop_project/token_api_240/red_token_api_240.sh --catalog · 0 · 0
- ParsingModel · bash fixtures/workshop_project/token_api_240/red_token_api_240.sh --parsing-model · 0 · 0
- Model · bash fixtures/workshop_project/token_api_240/red_token_api_240.sh --model · 0 · 0
- Mutations · bash fixtures/workshop_project/token_api_240/red_token_api_240.sh --stabs · 0 · 0
- RepoRed · bash fixtures/workshop_project/token_api_240/red_token_api_240.sh --repo . · 1 · 1
- Context · fixtures/workshop_project/token_api_240/context.py · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/240-token-api-vne-argv.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/240-token-api-vne-argv.md · 0 · 0
- Provodka · bash scripts/check_provodka.sh . contracts/240-token-api-vne-argv.md · 0 · 0
- Sources · bash scripts/check_project_sources.sh --repo . --contract contracts/240-token-api-vne-argv.md --stage done · 0 · 0
- Precritic · bash scripts/pre_critic.sh --repo . contracts/240-token-api-vne-argv.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: исполняемые двери этого листа, ПРОВОДКА guard действующего check_ci_gate, полный frozen-census и parsing-hygiene профиль · - · -
- К-02 · чисто · вход: R-0160/R-0538 и строка очереди 16 из затравки; секрет вне argv при сохранённой API-авторизации, все пять CLI; нет правки proxy · - · -
- К-03 · чисто · вход: source.json из высших frozen; 071 API и 087 оба override сохранены без токена; credentialed foreign-host отказ, не молчаливое удаление шва · - · -
- К-04 · чисто · вход: ЗОНА architect только новый контракт/фикстуры/профиль; production implementer; CI-реестры и генерация orchestrator · - · -
- К-05 · чисто · вход: B --repo/--model/--stabs и двери формы с кодами, И1–И6 и негативные пары · - · -
- К-06 · чисто · вход: MISSING_TOOL/MODEL_ANCHOR_CHANGED/ошибка subprocess возвращают NOT_IMPLEMENTED rc 2, не поимку мутации; отсутствие production helper отдельно TRANSPORT_MISSING · - · -
- К-07 · чисто · вход: честная модель вызывает все реальные CLI, включая build201 compare/arch; реальный curl исполняет TLS, --repo не имеет модельного fallback · - · -
- К-08 · чисто · вход: LINKS/NEIGHBORS probe.py; каждая миграция отдельно, ARGV_LEAK различён от WIRE_AUTH и произвольного отказа · - · -
- К-09 · чисто · вход: обычный и writer gate, diag API/log, klass, done compare/arch, preflight; токен primary/fallback, tokenless overrides, redirect и HTTP отказ · - · -
- К-10 · чисто · вход: отдельные /proc и wire свидетели; writer check-row/done tag/rc и достигнутый URL, Authorization нельзя просто отключить · - · -
- К-11 · чисто · вход: случайный token, expected_auth/rc/reason и Git-эффекты заданы в памяти до run; actual wire/argv принимаются внешним родителем, не из модели субъекта · - · -
- К-12 · чисто · вход: ast.parse/bash -n/shellcheck, стандартный urllib.parse и email parser, Git plumbing; новый самописный парсер URL/JSON отсутствует · - · -
- К-13 · чисто · вход: transport stdout — известные байты ответа, stderr — фиксированные причины; синтетические токены не выводятся в отчёт, реальных credentials в мире нет · - · -
- К-14 · чисто · вход: origin-equivalent с uppercase/:443 и tokenless соседи; NEIGHBORS зелены на мутантах; parser self-application использует те же клетки · - · -
- К-15 · чисто · вход: B --catalog и независимый подсчёт AST словарей; восемь мест отдельно подтверждены grep Authorization по пяти исходным скриптам · - · -
- К-16 · чисто · вход: рисковый security/authorization; adversary затем reviewer; environ/ptrace/xtrace/произвольная DLP вне угрозы с ловцами · - · -
- К-17 · н/п · станционный транспорт без модели 188; продуктовые writers/scope_id не вводятся · - · -

## Рефлексия

Для main-журнала оркестратором, без номера/правки общего файла в wip: reusable builder201 возвращает путь compare-file и для arch, но самого файла там закономерно нет. Безусловное чтение возвратного пути ломает соседний честный контроль, хотя нужное свидетельство arch уже есть в checkrun-file. Цена — один rc 2 честной модели и один адресный ремонт подготовки; закрыто выбором файла по виду API. Другая наблюдаемая процессная цена — в старой затравке номера строк уже расходятся с деревом: задание правильно требует проверять реальное расположение до конструкции. Нового незакрытого процессного отказа не установлено.
