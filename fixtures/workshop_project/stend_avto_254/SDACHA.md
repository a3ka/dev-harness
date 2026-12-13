# СДАЧА 254 v3 — образ и окружение кандидата, до реализации

И8 сохранён; добавлены И9–И12 по REPORT.md живого spike и R-0979. Production/README/юниты architect не меняет. Строки владельца, freeze, pre_critic, live с config и enable не исполняются этой пачкой. Б2 исправлен; прежние клетки, включая LiveWithoutEnv, обязаны оставаться зелёными. История Б1/Б2 — b6da59daf:fixtures/workshop_project/stend_avto_254/SDACHA.md. --live с config остаётся единственным доказательством внешнего эффекта, не разрешением включения.

## Двери

- Author-scoped-doors · fixtures/workshop_project/stend_avto_254/verify.py · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py проверяет rc scoped-команд, LiveWithoutEnv rc2 с точным stdout и точное множество красных production-клеток; evidence.txt содержит сырой stdout/stderr/rc · - · -
- К-02 · чисто · вход: только R-0973/И8 и R-0979/И9–И12; слова владельца/freeze не вставляются; F01 и именованный tunnel — внешние предпосылки · - · -
- К-03 · чисто · вход: контракт §Существующее, 109/235/254, прежние runner/adapter/installation и COPY-канон; сохранена обязательная дверь LiveWithoutEnv v2 · - · -
- К-04 · чисто · вход: зоны прежние; три CI-пересечения с 235 сохранены; context.py судит контекст · - · -
- К-05 · чисто · вход: promotion_failure_test.cjs исполняет настоящий measure/main с синтетическим IO и различает HOME_FAILED/MEASURED/NEEDS_ENV; внешние эффекты только live с config · - · -
- К-06 · чисто · вход: LiveWithoutEnv без config немедленно даёт rc2 NEEDS_ENV:CANDIDATE_MEASUREMENT; смена build-канона даёт rc2; недоступный Node callback harness не считается красным origin · - · -
- К-07 · чисто · вход: HOME_FAILED передаётся только из точного rc1/stdout reconcile после сверки прежнего состояния и нуля событий; schema И7 и прежние state/attempt/release проверки сохранены · - · -
- К-08 · чисто · вход: environment_cases.MUTATIONS/selftest: адресный мутант, свой вход и unaffected честный сосед; image_closure.MUTATIONS сохранены · - · -
- К-09 · чисто · вход: прежние Git-миры, свободные SHA/аккаунты; build-пути с пробелами и две пары; статика не утверждает инвариантность всех грамматик · - · -
- К-10 · чисто · вход: PyYAML, jsonschema, ast и Node vm исполняют реальные части adapter/probe; build внешние команды перехватываются до исполнения · - · -
- К-11 · чисто · вход: ожидания rc/origin/монтирований держатся в памяти до субъекта; production не переписывается · - · -
- К-12 · чисто · вход: формат YAML/JSON/Python/JS судят стандартные инструменты; никаких самописных парсеров JSON/YAML/JS · - · -
- К-13 · чисто · вход: только fixture credentials; живые секреты не читаются; прежние secret-канарейки сохранены · - · -
- К-14 · чисто · вход: long ro mount, env_file mapping, другое имя seed helper и двойные кавычки остаются зелёными · - · -
- К-15 · чисто · вход: --catalog считает клетки/мутации из кода; IMAGE_STABS/ENVIRONMENT_STABS отдельно, как live-оракул · - · -
- К-16 · чисто · вход: F01 честно HOME_FAILED; Brevo/tunnel/idempotency/seed restoration не объявлены доказанными; старый F0/enable не исполняются · - · -
- К-17 · н/п · вход: host compose вне продуктовой модели; код бэка/моба не меняется · - · -

## Дельта

- К-01 · канон/инструмент · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --live · 2 · 2
- К-03 · канон/инструмент · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --live · 2 · 2
- К-05 · клетка · fixtures/workshop_project/stend_avto_254/promotion_test.cjs · 0 · 0
- К-06 · канон/инструмент · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --live · 2 · 2
- К-07 · клетка · fixtures/workshop_project/stend_avto_254/promotion_test.cjs · 0 · 0
- К-08 · клетка · fixtures/workshop_project/stend_avto_254/environment_cases.py --selftest · 0 · 0

## Демаркация и измерение

Runner подключает image_closure.CASES и environment_cases.CASES без дублирования старых клеток. Конфигурационные наблюдения И9–И12: migrations read-only из checkout; migration/role env; PG18 root; узкая роль/API NODE_ENV и поля схемы; mobileRoot/частный TMPDIR двух кандидатных сборок; пример отдельных stend-src клонов; наличие TRUSTED_PROXIES; достижимые публичные seed route literals и лексический порядок вызова; same-origin build; внешний origin; provider/env_file/schema/delivery path; response callback настоящей probe на preview/API/foreign origin.

Связи stub→case→непоражённый neighbour — только environment_cases.MUTATIONS, выводу --catalog можно доверять вместо ручного счёта. Мутанты меняют YAML/исходник субъекта/пример/Node-предикат, не оракул или его наблюдения. environment_model.py — синтетический контроль командной границы; seed-часть только AST specimen, не исполняемая реализация провижининга. probe_origins.cjs исполняет полный настоящий login_home.cjs под Node с управляемыми page events, не изображает настоящий Chromium/HTTP. Ожидания origin и rc заданы до вызова. Исходники/файлы production не правятся.

Конформная статика: compose env как mapping, short либо long bind mount, env_file строкой либо mapping с path; абсолютные deploy paths; существующие функции adapter build/compose_values/candidate_environment на общем прежнем шве. Seed — Python функции, достижимые прямыми именованными вызовами из ветвей main operation=stage/ready/login; проверяются строки публичных маршрутов, secretFile, synthetic/provider/SINK и лексический вызов helper до browser. Клетка не делает control-flow/dataflow доказательства, не обещает исполнение этих строк, finally/идемпотентность/0600. Не описанный здесь рефакторинг требует адаптации клетки без ослабления И10, а не угадывания auth-эффекта по тексту.

И8: Dockerfile/.dockerignore должны побайтно совпасть с image_context/ — снимком Complior-back f7bd0cc8f17da8575f76fd929dc9cda433986d02. COPY/WORKDIR/CMD извлекаются после сравнения. Конформный compose: Node exec/строковая команда с entry-файлом без shell/Node flags/entrypoint override, short/long bind. Неизвестная грамматика/смена канона — NOT_IMPLEMENTED rc2. И8 не доказывает транзитивные зависимости; И9 добавляет известный внешний migrations input.

Снятие/граница ослабили бы И9–И12. Канон/инструмент закрывает формат (PyYAML/jsonschema/ast/Node), но не отношения mount/env/build/origin; поэтому нужны адресные клетки. Их честные эквивалентные формы остаются зелёными. Наличие TRUSTED_PROXIES не доказывает, что доверенный адрес принадлежит Caddy. Писаемость/обособленность реальных checkout — предпосылка оператора; статическая клетка судит пример, не ACL станции.

## Команды автора

Штатный прогон v3e поверх `0f7f81d800009f35b2680958fc40aebaa17d1a25`, без изменения логики:

```bash
export TMPDIR=/tmp/dev-harness-verify/arch254v3e/t
export PYTHONDONTWRITEBYTECODE=1
export VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck
export SDACHA_TIMEOUT_SEK=1500 SDACHA_BUDZHET_SEK=3000
python3 -B "$PWD/fixtures/workshop_project/stend_avto_254/verify.py"
python3 -B "$PWD/fixtures/workshop_project/stend_avto_254/verify.py" --sdacha
python3 -B "$PWD/fixtures/workshop_project/stend_avto_254/verify.py" --red-cases
```

Факт: все три команды rc0; scoped-прогон и адресный повтор — `AUTHOR_CHECK_FAILURES 0`; `check_sdacha --run` — `СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=6)`. HOME не переопределялся. `--sdacha` вызывает настоящий check_sdacha --run, который последовательно исполняет scoped verify.py; stdout/stderr/rc дверей сохранены в evidence.txt, сводка gate — evidence-sdacha.txt. Внешний timeout --sdacha — 3600 секунд.

Факт scoped-дверей: --model — `CELLS 62 FAILURES 0`; --stabs — `STABS 44 ZHIVYH 0`; --catalog — `CELLS 62 STABS 44`, `IMAGE_STABS 2`, `ENVIRONMENT_STABS 14`; --installation — `INSTALL_FILES 15 CELLS 5 FAILURES 0`; LiveWithoutEnv — rc2 и точный `UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT`. Общий production --repo — ожидаемый rc1, `CELLS 62 FAILURES 14`; verify.py подтвердил равенство фактического и ожидаемого множества красных.

check_spec_ready, check_provodka --grammar, check_threat_model и check_precision_gate — rc0; последний печатает `OK`. Запрошенный `python3 -B /tmp/dev-harness-verify/orch/chk235.py "v3=HEAD::contracts/254-stend-avto.md"` — rc0, `v3 OK []` (сам скрипт читает HEAD установки /home/harness/dev-harness; контекст этой копии отдельно проверен context.py: `FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0`). Дополнительные сырые результаты сохранены в evidence.txt. Docker и --live с config не запускались.

До исправления общий --repo обязан дать rc1 с ТОЧНЫМ множеством красных {image-closure, image-back-checkout} ∪ environment_cases.CASES; все прежние клетки и COPY-сосед зелёные. После реализации implementer меняет ожидание production-door на rc0 и множество красных на пустое, а не выдаёт ожидаемую красноту за accept продукта. Структурный seed-контроль не доказывает публичный посев. Получение письма, подтверждение email, повтор на той же БД, восстановление provider и secretFile0600 требуют настоящего контура и операторского свидетельства.

## Живой шов

`B --live --config ABS_JSON` принимает отдельный приватный операторский JSON (не production schema И7):

```json
{
  "candidate": true, "disposable": true,
  "reconcile": "/absolute/repo/ops/server/user/stend-avto",
  "redConfig": "/private/red.json", "greenConfig": "/private/green.json",
  "redReason": "HOME_FAILED",
  "back": "<green back SHA40>", "mob": "<green mob SHA40>",
  "previewUrl": "https://candidate-web.example.test",
  "apiUrl": "https://candidate-api.example.test",
  "oldPreviewUrl": "https://disposable-active.example.test",
  "oldApiUrl": "https://disposable-active-api.example.test",
  "upstreamFile": "/private/caddy/upstream.caddy",
  "oldContainers": ["disposable-old-api", "disposable-old-pg"],
  "greenContainers": ["disposable-new-api", "disposable-new-pg"],
  "oldDbContainer": "disposable-old-pg", "greenDbContainer": "disposable-new-pg",
  "oldDbUser": "synthetic", "oldDbName": "synthetic",
  "email": "synthetic@example.test", "secretFile": "/private/password",
  "mobileRoot": "/absolute/mobile", "chromium": "/absolute/chromium",
  "evidenceDir": "/private/measurement"
}
```

Оператор готовит оба main/origin и checkpoint вне живого F0; redConfig/greenConfig отличаются checkout/adapter выбранных реальных целей, не фиктивным failure-switch. Общие со старым F0 volume/network/порт и его юниты запрещены. Старый и новый PG имеют одинаковые имя БД/роль в отдельных контейнерах. Контур quiescent: pg_dump с фиксированным --restrict-key даёт сравнимые логические байты. PostgreSQL/health/version/Docker недоступны — измерение невозможно, не успех.

upstreamFile — окончательный upstream проверяемого disposable Caddy. Promotion публикует его атомарным rename; preview.json — также атомарно. Это граница публикации, а не число CLI reload без эффекта. inotifywait наблюдает окончательные пути до reconcile. MOVED_TO разных rename несут разные kernel cookies; прямые записи отвергаются: CLOSE_WRITE может схлопываться. Ошибка/overflow watcher или недостижимый flush-fence → rc2. Порядок: независимый browser → gate → один upstream rename → один preview rename; прочие операции над этими путями не принимаются.

Настоящий adapter прозрачно вызывается временным executable-wrapper. На RED wrapper ничего не подменяет: требуется реальный фазовый отказ. На GREEN после успешного home реального adapter wrapper запускает live.cjs против candidate URL, проверяет version.json/anonymous/wrong-password/login→f0-w01, затем разрешает продолжение. Пропущенный home не даёт gate и отвергается счётчиком. Version export несёт /__stend/version.json с выбранной парой. Затем проверяются версия опубликованного URL из greenConfig, checkpoint и preview. Browser storage свежий; пароль не передаётся argv. Evidence: screenshots, measurement.json и promotion.json с rc, точной парой, вызовами, порядком событий, deployment metadata и DB/preview/upstream fingerprints.

Новые внешние обязательства И10–И12 требуют дополнительно свидетельства оператора на настоящем candidate: свежая БД/повтор той же БД, публичное подтверждение одной robot email, возврат provider, письмо на собственную почту владельца и внешний доступ через постоянное DNS. Нынешний promotion.cjs не является отдельным оракулом этих эффектов; одна его зелень недостаточна. Без исправления F01 в мобе --live остаётся честно HOME_FAILED. Именованный tunnel/token/DNS и Brevo env — предпосылки, не выполненные этой пачкой.

ОСТАТОК: 254; К-10; reviewer + оператор до enable — отдельные свидетельства повторного seed на той же БД, публичного подтверждения email и восстановления provider.

Исправление Crit254y: выбран вариант (а), без изменения И4/v2 и rc-критерия F01. Измеритель раньше схлопывал предметный отказ в общий PROMOTION_MEASUREMENT_FAILED; теперь при отказе второго reconcile снимает прежний snapshot и дренирует inotify. Только буквальный `RED: HOME_FAILED\n` при rc1, неизменном прежнем состоянии и нуле событий даёт внешний rc1 `RED: HOME_FAILED`. Шум/иной фазовый отказ/изменение состояния/событие публикации не получают этот диагноз. MEASURED требует прежней полной успешной проверки; NEEDS_ENV остаётся rc2. Это реализуемо внутри fixture, поэтому снятие обещания не требуется.

promotion_failure_test.cjs выполняет настоящий measure/main под Node vm, подменяя только IO (exec/snapshot/watch/fs); Docker, браузер и живые адреса не вызываются. Ожидания rc/строк фиксируются до субъекта. Адресные мутации кода включают прежнее схлопывание причины и соседние дефекты угадывания причины/пропуска сверки/публикаций/substring. Связи мутант→вход→честный сосед живут только в коде и --catalog. Это регресс измерителя, не свидетельство реального отсутствия публикаций: живой inotify-счёт 0 остаётся обязательной операторской приёмкой.

## Рефлексия процесса

Для общего main-журнала, без А-номера/записи в wip: первая image-closure статическая зелень закрыла Node entry, но не известные внешние inputs и окружение (migrations/PG18/миграционный URL/Metro origin). Источник — таблица 01–13 REPORT.md spike, итоговый browser HOME_FAILED остаётся продуктовым F01. Цена — повторный v3 до freeze. Класс — конструкция приёмки. Закрыто отдельными конфигурационными клетками и явно ограниченным типом доказательства; реальные seed/provider/tunnel и продуктовый storage остаются live/оператору, не подменяются статикой. Запись в общий NABLIUDENIA_ARCHITECT.md на main передаётся orchestrator: wip не имеет права нумеровать общий журнал.

Процессный инцидент предыдущей пачки: запрет настоящего --live с config был ошибочно распространён на безопасную no-config ветвь, и обязательная дверь v2 удалена. По Crit254y LiveWithoutEnv возвращена в verify.py с rc2 и точным stdout NEEDS_ENV:CANDIDATE_MEASUREMENT; no-config вызов не достигает promotion.cjs и не запускает контур. Класс — регресс конструкции сдачи; цена — блок критика и исправительный круг; закрытие — исполняемая дверь и сохранённый сырой вывод evidence*.txt.

Процессный инцидент среды предыдущей пачки (по входному дельта-пакету): TMPDIR внутри /home/harness ломает relocate из-за повторной глобальной подстановки /home/harness — дефект fixture installation_cases, вне 254. Цена — нештатная краснота INSTALLED_SAMPLE_ADAPTER_MISSING и повтор сдачи. В этой пачке TMPDIR задан вне /home/harness, scoped verify и check_sdacha --run дали rc0 без правки логики. Класс — средозависимость конструкции фикстуры; сам дефект ОТКРЫТ, отдельный предмет/запись общего журнала — Main, без А-номера в wip.
