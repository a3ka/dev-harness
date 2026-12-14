# СДАЧА 254 v3 — целевая приёмка после исправления И12/И10

Контракт frozen/contracts/254/3 и production этой пачкой не меняются. Адресная дельта — adversary bb111b9439a4dee1a6a25164f6646282572e19e3 на OBJECT 15267fbaff45acc55757e3420490723488849240: проверка значения канала и повтор посева после cooldown/recreate. Production исправлен implementer в c0f30cd81e3e649f3d73f2043d67f107c63be464; evidence*.txt перегенерированы штатными командами на этом состоянии. Дверь verify.py требует все production-клетки зелёными. Live с config и enable этой пачкой не исполняются.

## Двери

- Author-scoped-doors · fixtures/workshop_project/stend_avto_254/verify.py · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py проверяет rc scoped-команд, LiveWithoutEnv rc2 с точным stdout и пустое множество красных production-клеток; evidence.txt содержит сырой stdout/stderr/rc · - · -
- К-02 · чисто · вход: только R-0973/И8 и R-0979/И9–И12; слова владельца/freeze не вставляются; F01 и именованный tunnel — внешние предпосылки · - · -
- К-03 · чисто · вход: контракт §Существующее, 109/235/254, прежние runner/adapter/installation и COPY-канон; сохранена обязательная дверь LiveWithoutEnv v2 · - · -
- К-04 · чисто · вход: зоны прежние; три CI-пересечения с 235 сохранены; context.py судит контекст · - · -
- К-05 · чисто · вход: promotion_failure_test.cjs исполняет настоящий measure/main с синтетическим IO и различает HOME_FAILED/MEASURED/NEEDS_ENV; внешние эффекты только live с config · - · -
- К-06 · чисто · вход: LiveWithoutEnv без config немедленно даёт rc2 NEEDS_ENV:CANDIDATE_MEASUREMENT; смена build-канона даёт rc2; недоступный Node callback harness не считается красным origin · - · -
- К-07 · чисто · вход: HOME_FAILED передаётся только из точного rc1/stdout reconcile после сверки прежнего состояния и нуля событий; schema И7 и прежние state/attempt/release проверки сохранены · - · -
- К-08 · чисто · вход: environment_cases.MUTATIONS и runtime_auth_cases.MUTATIONS/selftest: адресный мутант, свой вход и unaffected честный сосед; image_closure.MUTATIONS сохранены; принятые остатки перечислены ниже · - · -
- К-09 · чисто · вход: прежние Git-миры, свободные SHA/аккаунты; build-пути с пробелами и две пары; статика не утверждает инвариантность всех грамматик · - · -
- К-10 · чисто · вход: PyYAML/jsonschema/ast/Node vm и util.parseEnv; runtime-клетки вызывают настоящий adapter main/stage/seed_robot, перехватывая только внешние команды/HTTP и операторскую загрузку · - · -
- К-11 · чисто · вход: ожидания rc/origin/монтирований держатся в памяти до субъекта; production не переписывается · - · -
- К-12 · чисто · вход: формат YAML/JSON/Python/JS судят стандартные инструменты; никаких самописных парсеров JSON/YAML/JS · - · -
- К-13 · чисто · вход: только fixture credentials, живые секреты не читаются; argv браузера — принятый остаток с live-ловцом ниже · - · -
- К-14 · чисто · вход: long ro mount, env_file mapping, другое имя seed helper и двойные кавычки; quoted/commented provider, внешние пробелы и последний provider остаются зелёными · - · -
- К-15 · чисто · вход: --catalog считает клетки/мутации из кода; IMAGE_STABS/ENVIRONMENT_STABS отдельно, как live-оракул · - · -
- К-16 · чисто · вход: F01 честно HOME_FAILED; синтетический повтор seed не доказывает live-идемпотентность, доставку Brevo или туннель; двойной отказ — принятый остаток ниже · - · -
- К-17 · н/п · вход: host compose вне продуктовой модели; код бэка/моба не меняется · - · -

## Дельта

- К-01 · канон/инструмент · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --live · 2 · 2
- К-03 · канон/инструмент · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --live · 2 · 2
- К-05 · клетка · fixtures/workshop_project/stend_avto_254/promotion_test.cjs · 0 · 0
- К-06 · канон/инструмент · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --live · 2 · 2
- К-07 · клетка · fixtures/workshop_project/stend_avto_254/promotion_test.cjs · 0 · 0
- К-08 · клетка · fixtures/workshop_project/stend_avto_254/environment_cases.py --selftest · 0 · 0

## Демаркация и измерение

Существующие probe.py/environment_cases.py/image_closure.py/verify.py переиспользуются; build.py в семье отсутствует. Единственный исполняемый каталог — probe.CASES и словари MUTATIONS модулей, связи стаб→вход→честный сосед живут в коде. --catalog выводит реальные количества; verify.py берёт итоговое количество клеток из того же каталога.

И12: runtime_auth_cases вызывает настоящий adapter.main для stage, подставляя синтетический deploy/config и успешный tunnel-check; check_email_env, stage, запись env/Compose исполняются настоящими. Docker-команды только регистрируются. Приватный emailEnvFile0600 несёт пять непустых ключей, кроме отдельных негативных контролей пустого канала/отсутствующих ключей. Неподходящий эффективный канал обязан дать rc2, JSON reason=NEEDS_ENV и отсутствие stage-эффектов. При допуске стандартный Node util.parseEnv читает env_file в порядке Compose, затем применяется environment; результат обязан быть ровно provider. Ожидания rc/JSON/provider заданы в памяти до субъекта.

Конформный dotenv-срез: ASCII-имена ключей, LF, литеральные значения без интерполяции/escape, одиночные/двойные кавычки, комментарии с пробелом, повтор ключа с последним побеждающим значением. `Provider` и значение `" provider"` не равны provider; некавыченные внешние пробелы в `= provider ` не часть значения и остаются честным эквивалентом. Quoted/commented provider и synthetic→provider допустимы; provider→synthetic отказывает. Самописного парсера dotenv нет; dotenv.cjs — мост к стандартному util.parseEnv. Остальная грамматика Compose — вне этого среза, ловец live/reviewer.

И10 прямо требует: «Повтор на той же БД идемпотентен». Поэтому добавлены runtime-клетки повтора: signup200/send429, sink исчез после --force-recreate, публичный signin200 подтверждённой учётки → успех и восстановленный provider; signin403 → LOGIN_FAILED и восстановленный provider. Честный сосед fresh signup/send/verify200 остаётся зелёным, send500 отказывает. Настоящие seed_robot/seed_channel/sink_code/read_secret исполняются с синтетическими HTTP-ответами и командной границей; старый sink стирается именно при recreate. Проверка не требует чтения отсутствующего sink, но требует достижения публичной проверки входа. Модель runtime_auth_model.py — только честный синтетический контроль этих входов, не production-fallback.

Прежняя статическая демаркация сохранена: YAML mapping environment, short/long read-only mount и env_file mapping; build/compose_values/candidate_environment на командном шве, seed AST показывает только достижимые литералы/лексический порядок, probe под Node vm не настоящий браузер. И8 сверяет Dockerfile/.dockerignore побайтно с image_context снимка Complior-back f7bd0cc8f17da8575f76fd929dc9cda433986d02; неизвестный COPY/Compose-формат даёт NOT_IMPLEMENTED rc2. TRUSTED_PROXIES — наличие, не принадлежность адресу Caddy; checkout ACL, живой seed/браузер/письмо/туннель требуют live.

Снятие/граница ослабили бы И12 и явную идемпотентность И10; канон/инструмент решает формат env/YAML, не достижение sign-in при потере sink. Поэтому адресная клетка дополняет прежнюю статику, не меняет frozen-обязательства и не расширяет live-обещание.

## Команды автора

Из корня копии с пустым окружением: PATH системных инструментов, HOME и TMPDIR из системного mktemp -d вне /home/harness, PYTHONDONTWRITEBYTECODE=1, LANG=C.UTF-8, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=2700. Прогоны последовательные.

Штатный генератор сырого evidence.txt: `python3 -B fixtures/workshop_project/stend_avto_254/verify.py`; gate/evidence-sdacha.txt: та же команда с `--sdacha`. Оба требуют целевое состояние ПОСЛЕ production-исправления: B --repo . rc0, все клетки GREEN, FAILURES 0; --stabs ZHIVYH 0; --model/--catalog/--sintaksis/context.py и остальные scoped-двери rc0; LiveWithoutEnv rc2 с точным NEEDS_ENV:CANDIDATE_MEASUREMENT. verify.py проверяет точный итог и пустое множество RED.

Текущая приёмка на c0f30cd81: --repo . rc0 `CELLS 78 FAILURES 0`; --model/--stabs/--catalog/--sintaksis/--installation/context.py, verify.py и check_sdacha --run — rc0. Все email-channel-* и robot-seed-repeat-* GREEN, включая честных соседей и negative-контроли. Фактические stdout/stderr/rc — в регенерированных evidence*.txt; отсутствие настоящего --live с config не означает измеренный успех.

Историческое свидетельство различимости ДО исправления, а не текущий результат: на production 15267fbaff45acc55757e3420490723488849240 прежний доклад architect (пачка 5f1b415e8) фиксирует --model rc0 `CELLS 78 FAILURES 0`; --stabs rc0 `STABS 44 ZHIVYH 0`, `AUTH_STABS 5 ZHIVYH 0`; --catalog/--sintaksis/context.py rc0. Общий --repo . rc1 `CELLS 78 FAILURES 7`. Адресные --repo . --case с rc1: email-channel-synthetic, email-channel-case, email-channel-space, email-channel-duplicate, email-channel-comment, email-channel-quoted-synthetic, robot-seed-repeat-cooldown. Остальные новые клетки rc0, включая честных соседей и negative-контроли. Исходный вердикт: `refs/remotes/origin/wip/254/adversary:verdicts/adversary/contracts-254-impl-v3-vyzov1.md`; прежний лист с измерениями: `5f1b415e8:fixtures/workshop_project/stend_avto_254/SDACHA.md`.

Исторические формы RED на 15267fbaf: для перечисленных email-клеток `PROVIDER_NEEDS_ENV_REQUIRED,CANDIDATE_CHANNEL_NOT_PROVIDER,EMAIL_REFUSAL_AFTER_STAGE_EFFECT`; для повтора `SEED_CONFIRMED_REPEAT_FAILED,SEED_REPEAT_SIGNIN_NOT_REACHED`. Тогда verify.py rc1 (`AUTHOR_CHECK_FAILURES 11`: общий rc/множество/сводка/нехватка GREEN плюс адресные rc); check_sdacha --run rc1 именно по verify.py, не по формату листа. Нынешние evidence*.txt заменяют те дореализационные свидетельства результатом после исправления и получены штатным генератором, не отредактированы вручную.

Исправление implementer c0f30cd81: check_email_env проверяет последние эффективные значения dotenv, непустоту всех пяти ключей и точное значение канала provider; отсутствующее/пустое/иное значение — NeedsEnv, через main rc2 NEEDS_ENV до stage. Кавычки/комментарии и внешние пробелы разбираются без изменения внутренних пробелов/регистра; env_file затем environment дают provider, а повтор подтверждённой учётки с send429 без sink достигает публичного sign-in и восстанавливает provider; неподтверждённая учётка остаётся LOGIN_FAILED.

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

## Принятые остатки adversary

Триаж задания: мутация не доказывает дефект честного OBJECT; эти классы не добавлены в адресную дельту.

ОСТАТОК: 254; К-08; architect отдельного предмета/live-оператор — read_secret mode0600 не различается старой статикой.

ОСТАТОК: 254; К-13; architect/live до enable — пароль в argv настоящего браузера не наблюдается текущим барьером.

ОСТАТОК: 254; К-08; architect отдельного предмета — не-opt-in install не различается двумя адресными installation-клетками.

ОСТАТОК: 254; К-08; architect отдельного предмета/reviewer — image_closure следует host-symlink для COPY и не доказывает наличие target внутри image.

ОСТАТОК: 254; К-16; live/консультант — двойной отказ publication+компенсация исключён frozen v3, требуется ручное восстановление.

## Рефлексия процесса

Для общего NABLIUDENIA_ARCHITECT.md на main (без А-номера/записи журнала в wip): прежняя зелёная статика provider/env_file проверяла наличие проводки, но не эффективное значение последнего env_file; AST seed не различал потерю sink при recreate/cooldown. Источник — adversary bb111b9439a4dee1a6a25164f6646282572e19e3, цена — исправительный круг 254. Класс — конструкция приёмки. Закрыто адресным исполнением настоящих main/stage/seed_robot с литеральными ожиданиями и стандартным dotenv-каноном; внешний эффект остаётся live-обязательством.

Среда: TMPDIR внутри /home/harness по входному пакету ломает relocate installation_cases из-за повторной подстановки /home/harness. Эта пачка использует системный mktemp вне дерева; исходный дефект — отдельный предмет Main. Унаследованная ветка отличалась от базы c254i: сохранена переименованием, новая ветка создана от точной базы без destructive reset.

