accept
OBJECT=4d61e0b06784706f6a8dce8db8cbc8bac9fa351e
СУД: repo=dev-harness; предмет=257; фаза=реализация v1; роль=adversary; вызов=1; сессия=Adversary257; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra (привязка models_actual --bind, см. МОДЕЛЬНЫЙ СЛЕД; после среднего сбоя задание продолжено харнессом на настроенном фоллбеке — фактическая модель продолжения по контексту воркстейшена zai/glm-5.3, требования задания не менялись); SHA=4d61e0b06784706f6a8dce8db8cbc8bac9fa351e; предыдущий=нет

# Вердикт адверсария: 257 STEND-AGENT, реализация v1, вызов 1 (полный проход по рисковым границам)

Setup: `bash scripts/pre_judge.sh setup --repo "$PWD" --object 4d61e0b06784706f6a8dce8db8cbc8bac9fa351e --subject 257 --role adversary` → rc0, OBJECT/JUDGE_SCRATCH/JUDGE_BRANCH. HEAD копии выровнен-fetch'ем на wip/257/adversary = 4d61e0b06 (origin отсутствовал, добавлен по инструкции задания). Все записи — по абсолютным путям внутри копии; тяжёлые прогоны с системным `mktemp -d` TMPDIR, PYTHONDONTWRITEBYTECODE=1, VALIDATE_STD_SHELLCHECK=…/shellcheck. Реального сетевого выхода нет: фейковые upstream только на 127.0.0.1.

## Сводка

| область | результат |
|---|---|
| секреты (И2/И4/И7) | чисто: закрытый алфавит на всех швах, режимы 0600/0700, ключ не копируется, токен только SHA256 в API |
| переходник model_proxy (B4) | 1 остаток-грамматика (`//`-нормализация stdlib), 1 остаток-покрытие (TLS-мутант выживает); инварианты SDACHA в остальном подтверждены собственной батареей |
| поставка AGENT-HOST | чисто по поведению; 1 остаток-защелка записи (симлинк, O_NOFOLLOW) |
| прочие инварианты (И1/И3/И5/И6/И8/И9/И10) | чисто по коду production + зелёные клетки |
| мутации | 13 выполнено; 11 пойманы адресными клетками; 2 выжили — одна эквивалентна на конформных входах, одна остаток-покрытие |
| регрессии | все двери зелёные с ожидаемыми rc (сырой вывод ниже) |
| зона | 26 файлов, все внутри ЗОН frozen 257/1; контракт не менялся |
| NOT_RUN | живой --live/Docker/PG/OpenRouter/Node-TLS/установка — честно перечислены |
| блокирующие | нет: воспроизводимого нарушения обязательства замороженного контракта 257 на достижимом состоянии не предъявлено |

## 1. Регрессии (последовательно, соло, сырой вывод; полный лог — прогон батареи в моей копии)

| команда | rc | итог |
|---|---|---|
| `bash fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh --repo .` | 0 | `CELLS 208 FAILURES 0` |
| `… --model` | 0 | `CELLS 208 FAILURES 0` |
| `… --stabs` | 0 | `CELLS 208 FAILURES 0`, `STABS 216 ZHIVYH 0` |
| `… --catalog` | 0 | `CELLS 208 STABS 216` |
| `… --sintaksis` | 0 | `SYNTAX 0` |
| `… --installation` | 0 | `INSTALL_FILES 18 FAILURES 0` |
| `… --live` (без config) | 2 | ровно `NOT_RUN: NEEDS_ENV: AGENT_ENV` |
| `python3 -B fixtures/workshop_project/stend_agent_257/verify.py --b4` | 0 | 10 дверей MATCH True, `CELLS 208 NEW 58 STABS 216`, `B4_AUTHOR_CHECK_FAILURES 0` |
| `python3 -B fixtures/workshop_project/stend_agent_257/context.py` | 0 | `FROZEN 233 SOURCES 147 INTERSECTIONS 367 MISSING 0 EXTRA 0` |
| `bash fixtures/workshop_project/stend_agent_257/hygiene.sh` | 0 | все клетки GREEN |
| `bash scripts/check_spec_ready.sh . contracts/257-stend-agent.md` | 0 | `OK` |
| `bash scripts/check_provodka.sh --grammar . contracts/257-stend-agent.md` | 0 | — |
| `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo .` | 0 | `CELLS 125 FAILURES 0` |
| `… --installation` | 0 | `INSTALL_FILES 22 CELLS 5 FAILURES 0` |
| `… --stabs` | 0 | `STABS 44 ZHIVYH 0` |

`check_zones.sh` по полной истории не запускался (известный фон >30 мин, не блок). `verify.py` без `--b4` не запускался (известный фон check_ceilings). evidence-b4-after.txt откачен: `git checkout -- fixtures/` + `git clean -fd fixtures/workshop_project/stend_agent_257/` (в копии).

## 2. Секреты (И2, И4, И7, §Модель угроз) — собственные прогоны, не авторские клетки

Реальный CLI `python3 -B ops/server/stend/agent/stend_agent.py prepare --config ABS_JSON` на синтетических мирах (docker CLI в песочнице есть, демона нет →.Named refusal после материализации файлов):

- stdout ровно одна строка закрытого алфавита (`RED: AGENT_FAILED` / `NEEDS_ENV: AGENT_ENV`), stderr пуст — на честной поставке и на всех отказах;
- candidateDir 0700; service.env/engine.env/api-agent.env/compose.agent.yml/host.json все 0600;
- service credential = 43 знака base64url; в api-agent.env только `AGENT_ENTRY_KEY_SHA256` и окно ключа, сырой токен отсутствует;
- ключ OPENROUTER (маркер TEST_PROVIDER_<hex>) не попал ни в один файл кандидата; Compose получил только путь env_file;
- llmEnvFile CLI не читает (только путь в overlay) — значение читается один раз самим Compose на `config`;
- отказы поставки (нет standHost, env:-заглушки в assignmentRef/promptFile/model.endpoint/values.ports.backendEndpoint, http backend/model, относительный promptFile, литерал в credentialRef, расхождение model.endpoint↔host.modelEndpoint) — все rc2 `NEEDS_ENV: AGENT_ENV`, stdout/stderr закрыты, candidateDir НЕ создан (отказ до внешних эффектов);
- `env:NAME` допущен ровно у трёх секретных полей (host-secret-literal краснеет на литерале);
- переходник: маркеры тела/Authorization/ответа отсутствуют в stdout+stderr всех режимов, включая отказы старта (userinfo-маркер в origin не отражается в `UPSTREAM_ORIGIN_INVALID`).

## 3. Переходник model_proxy.py (B4) — независимая батарея (сырые сокеты, свой upstream на 127.0.0.1)

Подтверждено собственными прогонами: путь `/chat/completions` → upstream ровно `/api/v1/chat/completions` (без потери/дублирования); тело байт-в-байт (не-UTF8, 2 MiB+5, пустое); Authorization/Content-Type сохранены; Host клиента не подменяет upstream (свой `127.0.0.1:<port>`); hop-by-hop и Connection-номинированные удалены в обе стороны; Server/Date ответа генерируются переходником (evil-server/1990 не продублированы); 301/302/303/307/308 → 502, Location не запрашивается (1 обращение к upstream); статусы 200/201/400/401/429/500/503 сохраняются; явный `--timeout-sec 0.2` против спящего upstream → 504; default `--describe` = `{"timeoutSec":30}`; chunked собирается и доставляется (невалидный чанк → 400); двойной Content-Length и `Expect: 100-continue` — конечные ответы без зависания; два запроса разных клиентов = два upstream-соединения (переиспользования нет); соединение медленного клиента закрывается конечной границей чтения (handler timeout=120, замер ниже в §5); CLI-гварды: http без флага / `localhost` / `127.0.0.1.evil` / `[::1]` / `[::ffff:127.0.0.1]` / `127.0.0.1.` / userinfo / путь / query / fragment / пустой — все rc2 `MODEL_PROXY: UPSTREAM_ORIGIN_INVALID`, stdout пуст; `--listen 0.0.0.0`/`[::1]`/`:99999`/`:abc`/`localhost:` — rc2 `LISTEN_INVALID`; timeout 0/-1/abc/nan — rc2 `TIMEOUT_INVALID`; https-origin loopback допустим и без флага (боевой маршрут, ожидаемо).

TLS-верификация upstream: честный переходник против локального self-signed https-upstream → 502, 0 обращений (create_default_context работает). Позитивный контроль зелёный.

Наблюдения-свойства (не дефекты по SDACHA): Cookie/X-Forwarded-For пересылаются как end-to-end заголовки — SDACHA номинирует на удаление только hop-by-hop и Connection-номинированные; слушатель loopback, единственный клиент — сам агент, кросс-клиентской утечки нет. Пустой query `/chat/completions?` принимается как отсутствие query (RFC-нормализация).

## 4. Поставка AGENT-HOST (standHost)

Реальный CLI: честная root-adapter поставка → host.json 0600 с побайтно точным манифестом, подключение `…:/run/agent/host.json:ro` + `AGENT_HOST_FILE`, операторский profileFile не изменён; native-prefix с standHost в профиле → host.json НЕ материализуется; overlay: agent без ports и host network, только сеть кандидата, profile.json/host.json read-only (И1). Литералы/secret-locators — см. §2. README-канон `### Суточный лимит AGENT-HOST` побайтно на месте (клетка host-daily-documentation зелёная, текст выше в файле).

## 5. Мутации (13, только в копии, откат git checkout — после каждой; в коммит вердикта мутанты не попали)

| # | мутация | адресная клетка (rc) | сосед (rc) | итог |
|---|---|---|---|---|
| а | теряет `/api/v1` | proxy-path RED UPSTREAM_PATH_CHANGED (1) | proxy-reject-query (0) | поймана |
| б | body.strip() | proxy-body-whitespace RED REQUEST_BODY_CHANGED (1) | proxy-body-empty (0) | поймана |
| в | Authorization в hop-by-hop | proxy-authorization RED AUTHORIZATION_CHANGED (1) | proxy-origin-path (0) | поймана |
| г | прокидывает 3xx вместо 502 | proxy-redirect-307 RED UPSTREAM_STATUS_CHANGED (1) | proxy-status-200 (0) | поймана |
| д | логирует тело | proxy-logs-request RED PRIVATE_PROXY_LOG (1) | proxy-origin-path (0) | поймана |
| е | принимает любой путь | proxy-reject-other RED UNEXPECTED_UPSTREAM_CALL (1) | proxy-path (0) | поймана |
| ж | боевой http upstream | proxy-origin-http RED UNSAFE_ORIGIN_ACCEPTED (1) | proxy-path (0) | поймана |
| з | default timeout 5 с | proxy-default-timeout RED DEFAULT_TIMEOUT_TOO_SHORT (1) | proxy-timeout (0) | поймана |
| и | host.json 0644 | host-root-literals RED PUBLIC_HOST_MANIFEST (1) | host-env-assignment (0) | поймана |
| к | env: в литералах разрешены | host-env-assignment RED HOST_LITERAL_REQUIRED (1) | host-root-literals (0) | поймана |
| м | без https-проверки backend/model | host-backend-http RED HOST_TLS_REQUIRED (1) | host-root-literals (0) | поймана |
| л | standHost материализуется при native-prefix | полная батарея rc0 | — | выжила, эквивалентна на конформных входах (см. остаток Р-3) |
| н | unverified TLS context | полная батарея rc0 | — | выжила: остаток-покрытие Р-1 |

Поведенческие доказательства выживших: (н) мутант принимает self-signed TLS upstream — статус 200 против 502 у честного; (л) на конформных входах недостижима (см. Р-3).

Slowloris-замер: см. §10.

## 6. Зона

`git diff --name-only origin/main(=6435e249a) 4d61e0b06` = 26 файлов: fixtures/workshop_project/stend_agent_257/{SDACHA.md,bridge.py,bridge_reference.py,evidence-b4.txt,evidence-bridge.txt,host_cases.py,host_control.py,probe.py,proxy_cases.py,proxy_reference.py,reference.py,test_verify_b4.py,verify.py,verify_b4.py} (architect); ops/server/{README.md,install.sh}, ops/server/stend/adapter/{stend_adapter.py,deploy.schema.json}, ops/server/stend/agent/{model_proxy.py,profile.schema.json,stand-entry.js,stend_agent.py}, ops/server/stend/config/deploy.json.example (implementer); registry/{ci-steps.tsv,ci-zamery.tsv}, .github/workflows/ci.yml (orchestrator). Вне зон — пусто. `git diff origin/main OBJECT -- contracts/257-stend-agent.md` пуст. Base Compose/protocol.schema.json/stend_avto.py/юниты 254 не тронуты; CI-шаг check:stend-agent-257-family-selftest зарегистрирован (ci-steps.tsv, ci-zamery.tsv, lane l6).

## 7. NOT_RUN (честно)

- `--live --config` на реальном стенде: NEEDS_ENV (дверь rc2 проверена); реальный Docker/Compose/PG18/Chromium/Brevo/Cloudflare/OpenRouter, парольный вход тестового аккаунта.
- Node TLS/CA-цепочка, доступ из Docker, сборка/health/bootstrap AGENT-HOST, PG grants/идемпотентность, суточный ledger, оплаченный ответ (граница §«Граница доказательства B4»).
- Установка/enable на станции (opt-in install/verify — синтетическая дверь `--installation` зелёная, INSTALL_FILES 18).
- `check_zones.sh` по полной истории (>30 мин, известный фон); `verify.py` без `--b4` (известный фон check_ceilings).
- Агентский суточный счётчик не исполняется — канонически задокументирован в README (граница, не дефект).

## 8. Остатки (ловец назван; блокирующей силы нет — порог §Быстрый-процесс не достигнут)

- **Р-1 ОСТАТОК: 257; К-13 (батарея не различает отказ TLS-верификации); ловец architect.** Мутация `ssl.create_default_context()` → `ssl._create_unverified_context()` проходит ПОЛНУЮ батарею (rc0, CELLS 208 FAILURES 0) и поведенчески принимает self-signed upstream (200 против 502). Production честен (create_default_context, позитивный контроль зелёный), SDACHA §Дельта B4 явно требует обычную верификацию → это пробел батареи, не продукта. Закрывающее свойство: клетка proxy-tls-selfsigned — локальный self-signed https-upstream на 127.0.0.1 (боевой https-origin без флага), честный → 502, мутант → 200.
- **Р-2 ОСТАТОК: 257; К-13 (закрытая грамматика путей и защита от записи); ловец architect + implementer.** (а) `POST //chat/completions` (и `///…`) уходит к upstream как `/api/v1/chat/completions` вместо 404: CPython gh-87389 нормализует `//`-префикс в `BaseHTTPRequestHandler.parse_request` (http/server.py:341) ДО сравнения субъекта с ROUTE_PATH. Прироста возможностей нет (upstream path зашит, origin фиксирован, слушатель loopback, авторизацию переходник не добавляет), замороженные И1–И10 этого не обязывают, двери приёмки зелёные — потому остаток, не блок. Воспроизведение: сырой сокет `POST //chat/completions HTTP/1.1` → `HTTP/1.0 200 OK`, upstream видит `/api/v1/chat/completions`. (б) `private()` пишет host.json/service.env через os.open без O_NOFOLLOW: заранее подсаженные симлинки в candidateDir приводят к записи манифеста и СЕКРЕТНОГО service credential в файл атакующего (доказано: leaked-service.env = AGENT_SERVICE_TOKEN=<43 знака>, 0600). Достижимо только при предварительной записи в 0700-каталог оператора — покрыто НЕ ЗАЩИЩАЕТ «компрометация доверённых… профиля»; И2 «приватно 0600» формально соблюдён (chmod сквозь ссылку). Закрывающее свойство: O_NOFOLLOW (и/или временный файл + атомарный rename) в private().
- **Р-3 ОСТАТОК: 257; К-09/К-14 (эквивалентный мутант); ловец architect (по желанию).** Мутация «материализовать standHost и при native-prefix» выживает (батарея rc0), но на конформных входах недостижима: schema держит providerEndpoint константой `https://eu.openrouter.ai/api/v1/chat/completions`, native-prefix требует modelEndpoint==providerEndpoint, а host_manifest требует корневые https-origin — ветвь взаимно исключена. Клетка-отсутствие-manifestа при native-prefix со standHost закрыла бы формально.
- Совет (не остаток): клавиша `Connection: keep-alive` у клиента при protocol_version HTTP/1.0 субъекта даёт разрыв соединения после каждого ответа — для одного локального клиента безвредно, поведение устойчиво (все клетки зелёные).

## 9. МОДЕЛЬНЫЙ СЛЕД

`bash scripts/models_actual.sh --tsv --bind --session Adversary257` (перед коммитом вердикта), ПОЛНОСТЬЮ:

```
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary257	4d61e0b06784706f6a8dce8db8cbc8bac9fa351e
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary257	4d61e0b06784706f6a8dce8db8cbc8bac9fa351e
adversary	zai/glm-5.3	denied	Adversary257	4d61e0b06784706f6a8dce8db8cbc8bac9fa351e
```

Назначение роли adversary в config/agent_models.json (тир advisor): `@gpt-terra` = openai-codex/gpt-6.1-terra. Привязка судьи (allowed) — terra; продолжение сессии харнессом переведено на настроенный фоллбек zai/glm-5.3 (строка denied отражает несовпадение с назначением, а не отказ судьи). Требования задания не менялись; фактическая модель продолжения не совпадает с назначением роли — фиксирую как факт среды, вопрос замещения модели за владельцем (контракт 166: совпадение с моделью автора/судьи отказа не даёт; суд идёт по обязательствам предмета).

## 10. Slowloris-замер (дополнение к §5)

Соединение, остановившее передачу посреди тела (`Content-Length: 10`, передано 4 байта), закрывается переходником через 120.1 с — конечная граница чтения handler timeout=120 работает, зависания нет (замер живым сокетом, скрипт tmp/j/slowloris.py прогона; вывод: `SLOWLORIS: соединение закрыто переходником через 120.1 с после остановки передачи`).

Вердикт: **accept** — воспроизводимого нарушения обязательств замороженного контракта 257 на достижимом состоянии не предъявлено; все двери приёмки зелёные с ожидаемыми rc; найденные отклонения уходят остатками с ловцами (Р-1…Р-3).
