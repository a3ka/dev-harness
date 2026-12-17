accept
OBJECT=3e667fe34619fc0d111df89b553bf28cf5001fc3
СУД: repo=dev-harness; предмет=257; фаза=реализация v1 (дельта Ф-1); роль=adversary; вызов=2; сессия=Adversary257b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=3e667fe34619fc0d111df89b553bf28cf5001fc3; предыдущий=verdicts/adversary/contracts-257-impl-v1-vyzov1.md (accept, OBJECT 4d61e0b06784706f6a8dce8db8cbc8bac9fa351e)

# Вердикт адверсария: 257 STEND-AGENT, дельта исправления Ф-1, вызов 2 (адресный, норма 246)

Setup: `bash scripts/pre_judge.sh setup --repo "$PWD" --object 3e667fe34619fc0d111df89b553bf28cf5001fc3 --subject 257 --role adversary` → rc0 (OBJECT=, JUDGE_SCRATCH=, JUDGE_BRANCH=wip/257/adversary). HEAD копии выровнен fetch'ем: `wip/257/adversary` = `3e667fe34` (origin отсутствовал, добавлен по инструкции задания). Все записи — по абсолютным путям внутри копии; тяжёлые прогоны с системным `mktemp -d` TMPDIR, PYTHONDONTWRITEBYTECODE=1, VALIDATE_STD_SHELLCHECK=…/shellcheck. Полный проход вызова 1 НЕ повторялся (норма 246): атака адресная по дельте Ф-1. Строк `НЕ ЗАЩИЩАЕТ` с ловцом adversary в контракте 257 нет — атаковать «первыми» нечего.

## Сводка

| область | результат |
|---|---|
| дельта production (stend_agent.py +54/−8, README 1 строка) | чисто: все входы Ф-1 закрыты именованным отказом, честные пути зелёные, перехват в main НЕ расширен до BaseException |
| обходы формы (вложенные типы, длинные, пустые) | 29 собственных контрпримеров: stdout ровно одна строка алфавита И7, stderr 0 байт, rc 0/1 по каталогу |
| service.env (текстовые и байтовые состояния) | 14 состояний закрыто; 2 наблюдения-свойства (симлинк/BOM-ключ) без нарушения обязательств |
| мутации (8: (а)–(з), только в копии, откат) | 6 пойманы адресными клетками rc1 при зелёных соседях; (а) — эквивалентный мутант; (г) — остаток-покрытие Р-4 |
| регрессии (числа вызова 2) | все двери зелёные: 231/0, 226/0, 18/0, live rc2, verify --b4 rc0, 254 зелёный; `--before-i7` красен — ожидание автора, не регресс |
| зона | дельта ровно в ЗОНАХ frozen 257/1 (architect fixtures/, implementer stend_agent.py+README); контракт не менялся |
| NOT_RUN | живой --live/Docker/PG/OpenRouter/AGENT-HOST/установка/ledger/check_zones — честно перечислены |
| остатки вызова 1 (Р-1/Р-2/Р-3) | вне дельты, не пересматривались, ловцы прежние |
| блокирующие | нет: воспроизводимого нарушения обязательства замороженного контракта 257 на достижимом состоянии production не предъявлено |

## 1. Дельта Ф-1: атака формы собственными прогонами (не авторские клетки)

Прогон `cli_runner.py` (настоящий `runpy __main__` в отдельном процессе) против честного production, живые команды, сырые наблюдения (`rc`/`out`/`stderr_bytes=0` везде):

| шов | вход | наблюдение |
|---|---|---|
| sign-in | `{"token": ""}` / `{"token": 17}` / `{"token": True}` / `{"token": "x"×10000}` | rc1 `RED: FORMAT_CHANGED` (длинный — конформная строка, rc0 `MEASURED: AI_REPLY`, бэк решил бы) |
| create | `{"id": 17}` / `{"id": ""}` / `{"generation": True\|1.5\|"1"\|None}` | rc1 `RED: FORMAT_CHANGED`; `{"id":"x"×10000}` → rc1 `RED: CHAT_FAILED` (закрыто); `generation: -1` (int) → rc1 `RED: LLM_FAILED` (CAS не сошёлся, закрыто) |
| submit | `{"id": 17}` / `{"id": ""}` | rc1 `RED: FORMAT_CHANGED` |
| listTurns | `{"items": []}` / `[{}×1000]` | rc1 `RED: LLM_FAILED` (своего turn нет — закрыто) |
| listTurns | `{"items": {}}` / `{"items": True}` / `{"items": 1.5}` / `{"items": null}` / `{"items": 5}` | rc1 `RED: FORMAT_CHANGED` |
| service.env | 42 и 44 знака, `X=` (пустое значение), `BROKEN`, `X=…43…=` (лишний `=`), пустой файл, не-UTF8 байты, chmod 000, 16 MiB | rc1 `RED: FORMAT_CHANGED`, stderr 0 (UnicodeDecodeError/PermissionError закрыты перехватом main) |
| service.env | CRLF `X=…43…\r\n` | rc0 `AGENT: PREPARED` (strip — свойство, не дефект) |
| service.env | симлинк на валидный файл | rc0 `AGENT: PREPARED` (наблюдение: чтение следует симлинку; утечки нет, значение валидно; класс чтения — см. Р-2 вызова 1) |
| service.env | BOM `\ufeffX=…43…` | rc0 `AGENT: PREPARED` (наблюдение: ИМЯ ключа не сверяется с serviceEnvName — probe на таком файле падает закрыто `AUTH_FAILED`; утечки нет, обязательство не нарушено) |
| честные пути | i7-live-honest / i7-prepare-honest / i7-service-honest | rc0 `MEASURED: AI_REPLY` / `AGENT: PREPARED` (дважды) — регрессии честных путей нет |
| сигналы | SystemExit(73)/KeyboardInterrupt на live и prepare | rc 73/130, stdout пуст, не проглочены (клетки зелёные, stderr 0 у оболочки) |

Утечек нет ни в одном прогоне: stdout ровно одна строка закрытого алфавита, stderr 0 байт, секрет/тело ответа бэка наружу не выходят (мутация (ж) ниже подтверждает, что барьер это ловит). Перехват в `main()` остался `except (OSError, ValueError, KeyError, TypeError, jsonschema.ValidationError)` — BaseException не глотается (клетки сигналов зелёные, мутация (д) ловится).

## 2. Мутации (8 из (а)–(з), ТОЛЬКО в копии, откат `git checkout -- .` до коммита вердикта)

Каждая — живой прогон адресной клетки батареи (`red_stend_agent_257.sh --repo . --case <клетка>`) и зелёного соседа:

| # | мутация | адресная клетка | сосед | итог |
|---|---|---|---|---|
| (а) | убрать проверку `items` как массива (`name != 'items'`) | i7-turns-string-items rc0 GREEN | i7-live-honest rc0 | выжила: ЭКВИВАЛЕНТНА (см. Р-5) |
| (б) | убрать проверку элементов `items` (`continue` вместо Refusal) | i7-turns-null-item rc1 RED `CLI_CLOSED_OUTPUT,CLI_FAULT_NOT_REACHED` | i7-live-honest rc0 | поймана |
| (в) | вернуть `split('=',1)[1]` (IndexError) | i7-service-empty rc1 RED `CLI_CLOSED_OUTPUT,CLI_INDEXERROR,CLI_STDERR_NOT_EMPTY` | i7-service-honest rc0 | поймана |
| (г) | принимать `token`/`id` любого типа | i7-signin-array rc0 GREEN | i7-live-honest rc0 | выжила: Р-4 |
| (д) | расширить перехват main до BaseException | i7-live-systemexit rc1 RED `CLI_CLOSED_OUTPUT,CLI_RC,CLI_SIGNAL_SWALLOWED` | i7-live-honest rc0 | поймана |
| (е) | молча возвращать «успех» при невалидной форме (`return {'items': []}`) | i7-turns-array rc1 RED `CLI_CLOSED_OUTPUT,CLI_FAULT_NOT_REACHED` | i7-live-honest rc0 | поймана |
| (ж) | печатать значение поля ответа в stdout при отказе | i7-turns-array rc1 RED `CLI_CLOSED_OUTPUT` | i7-live-honest rc0 | поймана |
| (з) | снять проверку длины service credential (`len != 43` → `if False`) | i7-service-empty-value rc1 RED `CLI_CLOSED_OUTPUT,CLI_RC` | i7-service-honest rc0 | поймана |

Поведенческая проверка выживших против честного кода (те же команды, живой прогон):

- **(г)**: единственный различающий вход — `{"token": ""}`. Честный production: rc1 `RED: FORMAT_CHANGED`, stderr 0 (проверено мной, §1). Мутант: rc0 `MEASURED: AI_REPLY` — **ложный MEASURED на дефектном ответе бэка**. Остальные входы (`token: 17/True` → TypeError, закрытый main) эквивалентны. Батарея клеток `{"token": ""}` не содержит (signin-клетки — только целые `null/[]/"x"`). Это пробел батареи, не продукта.
- **(а)**: на ВСЕХ JSON-достижимых значениях `items` мутант неотличим от честного: строка/dict → итерация до не-dict элемента → `RED: FORMAT_CHANGED`; int/float/bool/None → TypeError из итерации/конкатенации → закрытый перехват main → `RED: FORMAT_CHANGED`. Проверено живыми прогонами `{"items": null}` и `{"items": 5}` на мутанте: rc1, stderr 0, вывод неотличим. Различия нет — батарея права, что не различает.

## 3. Регрессии (ПОСЛЕДОВАТЕЛЬНО, СОЛО, сырой вывод; полный лог — артефакт прогона в моей копии)

| команда | rc | итог |
|---|---|---|
| `bash fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh --repo .` | 0 | `CELLS 231 FAILURES 0` |
| `… --model` | 0 | `CELLS 231 FAILURES 0` |
| `… --stabs` | 0 | `CELLS 231 FAILURES 0`, `STABS 226 ZHIVYH 0` (все `NAMED_RED True HONEST_NEIGHBOR True`) |
| `… --catalog` | 0 | `CELLS 231 STABS 226` |
| `… --sintaksis` | 0 | `SYNTAX 0` |
| `… --installation` | 0 | `INSTALL_FILES 18 FAILURES 0` |
| `… --live` без config | 2 | ровно `NOT_RUN: NEEDS_ENV: AGENT_ENV` |
| `python3 -B fixtures/workshop_project/stend_agent_257/verify.py --b4` | 0 | 10 дверей `MATCH True`, `CELLS 231 NEW 58 STABS 226`, `B4_AUTHOR_CHECK_FAILURES 0` |
| `python3 -B …/verify.py --b4 --before-i7` | 1 | ожидаемо: авторский режим «до исправления» на 3e667fe34 ДОЛЖЕН краснеть (`DOOR repo-i7-red RC 0 EXPECTED 1 MATCH False`) — не регресс |
| `python3 -B …/context.py` | 0 | `FROZEN 233 SOURCES 147 INTERSECTIONS 367 MISSING 0 EXTRA 0` |
| `bash …/hygiene.sh` | 0 | 4/4 классов закрыто |
| `bash scripts/check_spec_ready.sh . contracts/257-stend-agent.md` | 0 | `OK` |
| `bash scripts/check_provodka.sh --grammar . contracts/257-stend-agent.md` | 0 | — |
| `python3 -B …/test_verify_b4.py` | 0 | 7 tests OK |
| `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo .` | 0 | `CELLS 125 FAILURES 0` |
| `… 254 --installation` | 0 | `INSTALL_FILES 22 CELLS 5 FAILURES 0` |
| `… 254 --stabs` | 0 | `STABS 44 ZHIVYH 0`, `TUNNEL_STABS 4 ZHIVYH 0` |

evidence-b4-after.txt откачен после прогона: `git checkout -- fixtures/` + `git clean -fd fixtures/workshop_project/stend_agent_257/` (в копии). `check_zones.sh` по полной истории не запускался (известный фон >30 мин, не блок); `verify.py` без `--b4` не запускался (известный фон check_ceilings).

## 4. Зона дельты

`git diff --name-only 4d61e0b06 3e667fe34` = 11 файлов: architect — только `fixtures/workshop_project/stend_agent_257/` (SDACHA.md, cli_cases.py, cli_runner.py, evidence-i7-checks.txt, evidence-i7.txt, probe.py, reference.py, test_verify_b4.py, verify_b4.py); implementer — только `ops/server/stend/agent/stend_agent.py` и `ops/server/README.md` (1 строка secretFile→passwordFile, сверено). 4 коммита: 1f3566605, 4054caf40 (architect); 515791067, 3e667fe34 (implementer) — распределение совпадает с заявленным. `git diff origin/main 3e667fe34 -- contracts/257-stend-agent.md` пусто — контракт не менялся. Швы prepare/probe/live вне дельты не изменены: 231 клетка зелёная, включая все 208 прежних; 254 и F0-границы зелёные.

## 5. NOT_RUN (честно)

- Живой `--live --config` (дверь без config rc2 проверена); реальный Docker/Compose/PG18/Chromium/Brevo/Cloudflare/OpenRouter, парольный вход.
- Node TLS/CA-цепочка, AGENT-HOST реальная поставка, установка/enable на станции, суточный ledger (агентом не исполняется — граница).
- `check_zones.sh` по полной истории (>30 мин, известный фон); `verify.py` без `--b4` (фон check_ceilings).
- Остатки вызова 1: Р-1 (TLS selfsigned), Р-2 (`//chat/completions`, O_NOFOLLOW), Р-3 (эквивалентный мутант standHost) — дельта их не затрагивает, не пересматривались, ловцы прежние (architect, architect+implementer).

## 6. Остатки (ловец назван; блокирующей силы нет — порог не достигнут, production честен)

- **Р-4 ОСТАТОК: 257; К-09 (нет клетки пустого строкового поля); ловец architect.** Мутация (г) «принимать token/id любого типа» проходит ПОЛНУЮ батарею (rc0), а на входе sign-in `{"token": ""}` даёт ложный `MEASURED: AI_REPLY` rc0 — ложное «измерено» на дефектном ответе бэка. Честный production этот вход закрывает: rc1 `RED: FORMAT_CHANGED`, stderr 0 (проверено мной напрямую, §1). Закрывающее свойство: клетка i7-signin-empty-token (`{"token": ""}` → ожидание rc1 `RED: FORMAT_CHANGED`, stderr 0) — различает мутацию (г) и её же вариант для `id`/`generation`. Вход достижим тем же аргументом, что и сам Ф-1: валидный JSON иной формы от бэка.
- **Р-5 ОСТАТОК: 257; К-09/К-14 (эквивалентный мутант); ловец architect (по желанию).** Мутация (а) «убрать проверку items как массива» выживает, но на всех JSON-достижимых значениях `items` поведение неотличимо от честного (живые прогоны: `{"items": null}`/`{"items": 5}` на мутанте — rc1, stderr 0, тот же закрытый отказ; TypeError закрыт перехватом main). Различия нет по построению; клетка-невозможность может быть зафиксирована комментарием в cli_cases.py.
- Наблюдения-свойства (без нарушения, ловца не требуют): service.env-чтение следует симлинку и не сверяет ИМЯ ключа с serviceEnvName (BOM) — значение валидно, утечки нет, probe на таком файле падает закрыто `AUTH_FAILED`; класс чтения смежен Р-2 вызова 1 (ловец architect+implementer, уже в очереди).

## 7. МОДЕЛЬНЫЙ СЛЕД

`bash scripts/models_actual.sh --tsv --bind --session Adversary257b` (перед коммитом вердикта), ПОЛНОСТЬЮ:

```
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary257b	3e667fe34619fc0d111df89b553bf28cf5001fc3
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary257b	3e667fe34619fc0d111df89b553bf28cf5001fc3
adversary	zai/glm-5.3	denied	Adversary257b	3e667fe34619fc0d111df89b553bf28cf5001fc3
```

Назначение роли adversary в config/agent_models.json (тир advisor): `@gpt-terra` = openai-codex/gpt-6.1-terra. Привязка судьи (allowed) — terra, совпадает с назначением; с моделью автора и других судей совпадения нет (контракт 166: совпадение отказа не даёт, выбор — по назначению владельца). Стока `zai/glm-5.3 denied` отражает фактическую модель ПРОДОЛЖЕНИЯ сессии харнессом (fallback по workstation-контексту) — не отказ судьи и не смену цели; вопрос замещения модели продолжения за владельцем, требования задания не менялись (тот же факт среды зафиксирован вердиктом вызова 1).

## Карта классов

К-01: чисто — `bash scripts/pre_judge.sh setup --repo "$PWD" --object 3e667fe34… --subject 257 --role adversary` rc0; все 10 дверей verify.py --b4 `MATCH True` rc0
К-02: чисто — дельта-лист задания сверен с `git diff --name-only 4d61e0b06 3e667fe34` (11 файлов, все в зонах); обязательные evidence-i7.txt/evidence-i7-checks.txt в дельте на месте
К-03: чисто — `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo .` rc0 `CELLS 125 FAILURES 0`
К-04: чисто — `git diff --name-only 4d61e0b06 3e667fe34`: architect только fixtures/workshop_project/stend_agent_257/, implementer только ops/server/stend/agent/stend_agent.py + ops/server/README.md; `git diff origin/main 3e667fe34 -- contracts/257-stend-agent.md` пусто
К-05: чисто — каждый пункт сдаточного листа Ф-1 прогнан живой командой: 23 i7-клетки зелёные в `--repo .` rc0, 8 BEFORE_RED красные в `--before-i7` rc1
К-06: чисто — `red_stend_agent_257.sh --live` без config rc2 ровно `NOT_RUN: NEEDS_ENV: AGENT_ENV`
К-07: чисто — честный мир зелёный: i7-live-honest/i7-prepare-honest/i7-service-honest rc0; `--repo .` rc0 CELLS 231 FAILURES 0
К-08: чисто — 6 мутаций ((б),(в),(д),(е),(ж),(з)) краснят адресные клетки rc1 при зелёных соседях rc0
К-09: н/п — клетка пустого строкового token (`{"token": ""}`) отсутствует; честный production проверен напрямую (rc1 `RED: FORMAT_CHANGED`, stderr 0) — остаток Р-4
К-10: чисто — батарея сверяет байты stdout/stderr/rc (CLI_CLOSED_OUTPUT, CLI_STDERR_NOT_EMPTY), не маркеры; мутация (ж) поймана именно полным выходом
К-11: чисто — cli_runner.py: отдельный процесс runpy __main__, ожидания в памяти родителя до запуска, наблюдатель вне субъекта
К-12: чисто — закрытый алфавит И7 сверен с контрактом: grep RESULTS/Refusal по stend_agent.py, все 29 моих прогонов внутри алфавита
К-13: чисто — белый список наружных строк: 29 контрпримеров §1 — stdout ровно одна строка алфавита, stderr 0 байт, секрет/тело ответа наружу не выходят
К-14: чисто — честная эквивалентная запись зелёная: мутация (а) доказано эквивалентна (TypeError закрыт main), ложного красного i7-turns-string-items не даёт
К-15: чисто — числа вызова 2 из сырого вывода: CELLS 231, STABS 226, INSTALL_FILES 18, 254 CELLS 125/STABS 44 — сверены
К-16: чисто — класс риска 257 (секрет LLM, служебная авторизация агента) атакован адресно по секретным швам дельты Ф-1 (sign-in/create/submit/listTurns/service.env)
К-17: чисто — архитектура не менялась: контракт 257 не изменён, дельта — реализация И7 на швах, изменений consumes/writers/модели нет

Вердикт: **accept** — исправление Ф-1 на OBJECT 3e667fe34 закрывает все восемь воспроизведений ревьюера закрытым алфавитом И7 (проверено 29 собственными контрпримерами и 8 мутациями); воспроизводимого нарушения обязательства замороженного контракта 257 на достижимом состоянии не предъявлено; выжившие мутации — остатки Р-4 (ловец architect) и Р-5 (эквивалентный мутант), батарея и production в остальном зелёные с числами вызова 2.
