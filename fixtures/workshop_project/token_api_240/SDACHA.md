# СДАЧА 240 — исправление по FAIL Crit240b, до реализации

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-240-v1.md

База исправления 317304f6cc79b7e798a5403ecabc6482e0e4e1b8; BASE исполняемых миров остаётся 3b86400f232c57892f9be537f1aef5d93ff28566. Production и frozen-тексты не изменены. Швы — реальные CLI пяти потребителей и единый transport CLI. Ожидания token/header/rc/body/effect в памяти родителя до вызова; /proc observer и отдельный HTTP/TLS-сервер наблюдают настоящий curl. IPv6 loopback URL проходит стандартный разбор curl, observer направляет соединение на локальный IPv4 witness, поэтому поддержка IPv6 на станции не предпосылка. source.json сохраняет pinned census и добавляет точные ссылки на обязательства 071/3 и 087/2, не переснимает будущие refs.

ДО правки модели: новые проверки дали rc 1, КЛЕТКИ 39 КРАСНЫХ 7; старый запрет петли ломает credentialed direct/087/071. Сырой вывод в evidence.txt. ПОСЛЕ: --model rc 0, КЛЕТКИ 41 КРАСНЫХ 0; итоговые --stabs rc 0, МУТАЦИИ 18 КРАСНЫХ 0; --catalog: КЛЕТКИ 41 МУТАЦИИ 18 СВЯЗИ 30. Дополнительные проверки той же дельты — HTTPS-петля и redirect петли без --logs; мутация результата dokaz отдельно красит проверку полного stdout при успешном rc и правильном header. Независимый AST-подсчёт: SITES=8, DIRECT=25, SEAMS=8, cells=41, distinct=41; mutants=18, links=30. Первый прогон model/stabs/catalog занял 29.07 с; итоговый stabs/catalog с мутацией вывода — 16.12 с.

Текущий production остаётся ожидаемо красным: --repo . rc 1, КЛЕТКИ 41 КРАСНЫХ 37 (10.62 с). Восемь прежних callsite и .env/три credentialed loopback CLI различены ARGV_LEAK; прямой helper отсутствует (TRANSPORT_MISSING); прежние tokenless overrides и future-refs зелены. Честная fixture-модель не объявляет предмет реализованным.

Объявленная дельта: К-03 — разрешён credentialed loopback с сохранением исходного Authorization и dokaz/предполёт-эффекта; запрет остальных чужих хостов не снят. И1–И5, контекст, Frontier, граница угроз и приёмка согласованы с этим. Совет К-08 — добавлена настоящая цепь HTTPS→HTTPS→HTTP и честный HTTPS-сосед. Других обязательств, дверей и production-файлов нет.

Новые предикаты двусторонни: допуск петли имеет адресную регрессию прежнего отказа и честные формы 127.0.0.1/localhost/::1/HTTPS; запрет redirect петли проверяется с --logs и без него, разрешённый 200 и успешный настоящий предполёт остаются зелёными; --proto-redir судится конечным HTTP-запросом и rc curl, а HTTPS-цепь сохраняет тело без Authorization; доказательство 087 сравнивается с ожидаемым полным stdout. Привязка каждой мутации и требуемого диагноза — LINKS/NEIGHBORS и цикл --stabs в probe.py.

Причина выбора «клетка»: снять frozen-обещание нельзя, а одной границы угроз или стандартного URL-парсера недостаточно для доказательства отправки заголовка настоящим curl и эффекта существующих CLI. Повторно самописный парсер не вводится. Формат URL/HTTP остаётся urllib.parse/email/curl; петля — замкнутый алфавит hostname. Мутация критика удаления --proto-redir стала адресным стабом, не новым production-механизмом.

Итоговый gate на кандидате: SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh . contracts/240-token-api-vne-argv.md --run — rc 0, «СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=2)», 232.45 с. Все двери ниже и обе дельты исполнены с заявленными rc; отдельный пакет ceilings/spec/provodka/precision/context также rc 0. Production — ожидаемый rc 1, не выполненная реализация.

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
- К-03 · чисто · вход: source.json и frozen 071/3 И8, 087/2 И-3; HTTP loopback с токеном сохраняет исходный header, полный stdout dokaz и успешный предполёт; tokenless швы также зелены · - · -
- К-04 · чисто · вход: ЗОНА architect только новый контракт/фикстуры/профиль; production implementer; CI-реестры и генерация orchestrator · - · -
- К-05 · чисто · вход: B --repo/--model/--stabs и двери формы с кодами, И1–И6 и негативные пары · - · -
- К-06 · чисто · вход: MISSING_TOOL/MODEL_ANCHOR_CHANGED/ошибка subprocess возвращают NOT_IMPLEMENTED rc 2, не поимку мутации; отсутствие production helper отдельно TRANSPORT_MISSING · - · -
- К-07 · чисто · вход: честная модель вызывает все реальные CLI, включая build201 compare/arch; реальный curl исполняет TLS, --repo не имеет модельного fallback · - · -
- К-08 · чисто · вход: LINKS/NEIGHBORS probe.py и --stabs; прежний запрет петли, утечка redirect петли и удалённый --proto-redir различаются адресными предметными отказами; честные соседи зелены · - · -
- К-09 · чисто · вход: обычный и writer gate, diag API/log, klass, done compare/arch, preflight; токен primary/fallback, tokenless и credentialed loopback overrides, redirect-цепи и HTTP отказ · - · -
- К-10 · чисто · вход: отдельные /proc и wire свидетели; writer check-row/done tag/rc и достигнутый URL, Authorization нельзя просто отключить · - · -
- К-11 · чисто · вход: случайный token, expected_auth/rc/reason и Git-эффекты заданы в памяти до run; actual wire/argv принимаются внешним родителем, не из модели субъекта · - · -
- К-12 · чисто · вход: ast.parse/bash -n/shellcheck, стандартный urllib.parse и email parser, Git plumbing; новый самописный парсер URL/JSON отсутствует · - · -
- К-13 · чисто · вход: transport stdout — известные байты ответа, stderr — фиксированные причины; синтетические токены не выводятся в отчёт, реальных credentials в мире нет · - · -
- К-14 · чисто · вход: origin-equivalent с uppercase/:443, loopback формы 127.0.0.1/localhost/::1/HTTPS, HTTPS-цепь и tokenless соседи; NEIGHBORS зелены на мутантах; parser self-application использует те же клетки · - · -
- К-15 · чисто · вход: --catalog: 41 клетка, 18 мутаций, 30 связей; независимый AST-подсчёт SITES=8, DIRECT=25, SEAMS=8, distinct=41, mutants=18, links=30; полный сырой вывод evidence.txt · - · -
- К-16 · чисто · вход: рисковый security/authorization; adversary затем reviewer; environ/ptrace/xtrace/произвольная DLP вне угрозы с ловцами · - · -
- К-17 · н/п · станционный транспорт без модели 188; продуктовые writers/scope_id не вводятся · - · -

## Дельта

- К-03 · клетка · bash fixtures/workshop_project/token_api_240/red_token_api_240.sh --model · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/token_api_240/red_token_api_240.sh --stabs · 0 · 0

## Рефлексия

Для main-журнала оркестратором, без номера/правки общего файла в wip: первый контракт декларировал сохранение frozen 087, но проверял лишь tokenless-шов и тем скрывал смену credentialed-поведения. Цена — FAIL критика и исправительный круг; закрыто настоящими credentialed CLI-контролями с отдельными wire/argv/эффект-свидетелями. Замечание по редиректам показало, что одиночный HTTP Location не различает снятие ограничения со второго curl; закрыто цепью с честным HTTPS-соседом. Вопрос подтверждения трактовки петли — явно в батч владельца, разрешение не выдумано. Нового незакрытого процессного отказа вне этих находок не установлено.
