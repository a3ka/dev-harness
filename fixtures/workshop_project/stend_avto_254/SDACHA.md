# СДАЧА 254 v4 — отдельная конечная граница И10 (R-1000)

v4 согласует И10, приёмку и отдельный остаток К-16 seed со словом владельца R-1000; прежняя граница И3 не расширяется. Переиспользуются production-ремонт implementer на 1db31c7668e45ab44ed38233d0ea196e3ae49886 и существующие клетки/стабы, новых нет. Полное измерение кандидата — штатные evidence.txt/evidence-sdacha.txt; независимый канон — evidence-compose-canon.txt. Историческая краснота до ремонта сохранена в evidence-arbitration-red.txt; evidence-independent.txt сохраняет прежний независимый контроль. Это не accept/done/freeze/enable; live с config не выполняется.

## Двери

- Author-scoped-doors · fixtures/workshop_project/stend_avto_254/verify.py · 0 · 0
- И10 primary NeedsEnv и возврат provider · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-needs-env · 0 · 0
- И10 primary PhaseFailed и возврат provider · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-phase-failed · 0 · 0
- И10 произвольное исключение и cleanup · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-unexpected · 0 · 0
- И10 частично успешное переключение · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-partial-switch · 0 · 0
- И10 отказ restore после успешного seed без browser · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-success-restore-failed · 0 · 0
- И10 primary NeedsEnv и закрытый secondary · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-needs-env-restore-failed · 0 · 0
- И10 primary PhaseFailed и закрытый secondary · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-phase-restore-failed · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py проверяет rc scoped-команд, LiveWithoutEnv rc2 с точным stdout и пустое множество красных production-клеток; evidence.txt содержит сырой stdout/stderr/rc · - · -
- К-02 · чисто · вход: R-0973/И8, R-0979/И9–И12 и R-1000/отдельная конечная граница И10; F01 и именованный tunnel — внешние предпосылки; v4 требует нового суда/freeze, не наследует accept · - · -
- К-03 · чисто · вход: контракт §Существующее, 109/235/254, прежние runner/adapter/installation и COPY-канон; сохранена обязательная дверь LiveWithoutEnv v2 · - · -
- К-04 · чисто · вход: зоны прежние; три CI-пересечения с 235 сохранены; context.py судит контекст · - · -
- К-05 · чисто · вход: promotion_failure_test.cjs исполняет настоящий measure/main с синтетическим IO и различает HOME_FAILED/MEASURED/NEEDS_ENV; внешние эффекты только live с config · - · -
- К-06 · чисто · вход: LiveWithoutEnv без config немедленно даёт rc2 NEEDS_ENV:CANDIDATE_MEASUREMENT; смена build-канона даёт rc2; недоступный Node callback harness не считается красным origin · - · -
- К-07 · чисто · вход: HOME_FAILED передаётся только из точного rc1/stdout reconcile после сверки прежнего состояния и нуля событий; schema И7 и прежние state/attempt/release проверки сохранены · - · -
- К-08 · чисто · вход: runtime_auth_cases.MUTATIONS/selftest привязывает каждый стаб к различающему входу и честному соседу; environment/image/installation-контроли сохранены; границы доказательства перечислены ниже · - · -
- К-09 · чисто · вход: прежние Git-миры, свободные SHA/аккаунты; build-пути с пробелами и две пары; статика не утверждает инвариантность всех грамматик · - · -
- К-10 · чисто · вход: PyYAML/jsonschema/ast/Node vm; значения Compose заданы извне и отдельно сверены настоящим CLI; runtime-клетки исполняют adapter main/stage/seed_robot, перехватывая процесс/HTTP и операторскую загрузку · - · -
- К-11 · чисто · вход: ожидания rc/origin/монтирований держатся в памяти до субъекта; production не переписывается · - · -
- К-12 · чисто · вход: формат YAML/JSON/Python/JS судят стандартные инструменты; никаких самописных парсеров JSON/YAML/JS · - · -
- К-13 · чисто · вход: email-compose-private-capture проверяет отсутствие config-секрета в файлах кандидата/argv/выводе; ошибки CLI и восстановления не раскрывают закрытую диагностику; argv живого браузера остаётся границей доказательства · - · -
- К-14 · чисто · вход: quoted/commented/spaced/last provider и литеральный доллар; env_file mapping и явный эквивалентный project-directory зелены; реальный Compose отдельно проверяет cwd, цепочку env_file и приоритет environment · - · -
- К-15 · чисто · вход: --catalog считает клетки/мутации из кода; IMAGE_STABS/ENVIRONMENT_STABS отдельно, как live-оракул · - · -
- К-16 · чисто · вход: finally-область начинается до возможного synthetic-эффекта; первичная причина/тип/rc/traceback сохраняются при двойном отказе; отдельная граница К-16 seed принята R-1000, обязательны попытка возврата, закрытая вторичная диагностика, запрет browser/promote и операторское восстановление до повторного допуска · - · -
- К-17 · н/п · вход: host compose вне продуктовой модели; код бэка/моба не меняется · - · -

## Дельта

- К-01 · канон/инструмент · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --live · 2 · 2
- К-03 · канон/инструмент · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --live · 2 · 2
- К-05 · клетка · fixtures/workshop_project/stend_avto_254/promotion_test.cjs · 0 · 0
- К-06 · канон/инструмент · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --live · 2 · 2
- К-07 · клетка · fixtures/workshop_project/stend_avto_254/promotion_test.cjs · 0 · 0
- К-08 · клетка · fixtures/workshop_project/stend_avto_254/environment_cases.py --selftest · 0 · 0
- К-10 · канон/инструмент · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --model · 0 · 0
- К-16 · граница · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --stabs · 0 · 0

## Демаркация и измерение

Существующие probe.py/environment_cases.py/image_closure.py/verify.py переиспользуются; build.py в семье отсутствует. Каталог — probe.CASES, связи стаб→вход→сосед — только MUTATIONS/EDITS в коде. Ожидания rc/JSON/значений/эффектов фиксируются в памяти до субъекта. Модель runtime_auth_model.py — синтетический честный контроль, не production-fallback.

И12: публичный adapter.main получает stage-запрос, настоящий deploy/config заменяется только операторским синтетическим входом. check_email_env/stage/run и запись плана остаются настоящими; перехватывается subprocess.run. ComposeBoundary отдаёт заранее заданный JSON services.api.environment, не разбирая dotenv и не вычисляя ожидание парсером кандидата. ${NOT_SET_254} и $NOT_SET_254 при отсутствующей process-переменной дают пустой API key: ожидаются rc2/NEEDS_ENV и отсутствие внешнего stage/up. Каждый обязательный ключ отдельно проверяется на пустоту и нестроковое значение; отсутствующий ключ, отсутствующий CLI, ненулевой rc, битый JSON и неправильная структура также закрыто отказывают. Config/stdout/stderr — только в памяти; закрытая причина не содержит диагностический вывод CLI. Приватный operator-файл остаётся неизменным, значение из него не появляется в остальных fixture-файлах, argv или выводе.

Канонический интерфейс этих клеток: `docker compose --project-name PROJECT --file ABS_CANDIDATE_PLAN [--project-directory ABS_PROJECT_DIR] config --format json`, до первого внешнего up; тот же план и контекст используются при `up --detach`. План содержит два API env_file: кандидатный первым, приватный emailEnvFile вторым; приоритет API environment сохраняется. Клетка снимает пути, эффективный project-directory, окружение процесса, порядок env_file, содержимое первого файла и mapping environment в память на config и сравнивает с up. Отдельный упрощённый manifest потребовал бы отдельного доказательства эквивалентности; текущий канон использует один общий полный план.

Конформный срез включает прежние кавычки/комментарии/дубли/пробелы, интерполяцию отсутствующей и заданной process-переменной, зависимость второго env_file от первого, литеральный доллар в одинарных кавычках/через $$/$!, доллар в sender name и UTF-8 BOM. Общий запрет $ отвергается честными соседями. dotenv.cjs теперь используется ТОЛЬКО намеренно неверными legacy-parser стабами. Самописного интерполятора Compose нет. Отдельная необязательная для синтетического CI команда compose_email_cases.py вызывает настоящий `docker compose config --format json` без daemon/сети и сверяет литеральные ожидания на cwd вне project и с явным project-directory, включая приоритет environment. Отсутствие CLI в этой пробе — rc2 NOT_IMPLEMENTED, не зелень.

И10: сохранены fresh и repeat-cooldown/unconfirmed/send-failed контроли. Новые клетки исполняют настоящий seed_robot сначала напрямую (идентичность объекта исключения и сохранение исходного traceback), затем через main (rc/reason и отсутствие browser при отказе). Внешний Docker-шов наблюдает synthetic→provider, ready/reload восстановленного provider и отсутствие продолжения при ошибке. Вводятся NeedsEnv после synthetic/reload, обычный PhaseFailed('LOGIN_FAILED'), произвольный ValueError, успех seed с отказом restore, primary NeedsEnv/PhaseFailed с отказом restore и исключение после частичного эффекта первого synthetic up. Область cleanup должна охватывать и этот последний путь.

Приоритет результата: успех+успех → успех; primary+успешный cleanup → тот же primary; успех+cleanup failure → исключение восстановления; primary+cleanup failure → тот же primary и закрытая вторичная диагностика без секретных деталей. NeedsEnv остаётся rc2 NEEDS_ENV, PhaseFailed('LOGIN_FAILED') — rc1 LOGIN_FAILED. Наличие попытки восстановления не выдаётся за реально восстановленный контейнер при отказавшем внешнем механизме.

Прежняя статическая демаркация сохранена: YAML mapping environment, short/long read-only mount и env_file mapping; build/compose_values/candidate_environment на командном шве, seed AST показывает только достижимые литералы/лексический порядок, probe под Node vm не настоящий браузер. И8 сверяет Dockerfile/.dockerignore побайтно с image_context снимка Complior-back f7bd0cc8f17da8575f76fd929dc9cda433986d02; неизвестный COPY/Compose-формат даёт NOT_IMPLEMENTED rc2. TRUSTED_PROXIES — наличие, не принадлежность адресу Caddy; checkout ACL, живой seed/браузер/письмо/туннель требуют live.

Способы закрытия: И12 — канон/инструмент вместо второго dotenv-интерпретатора; И10 — снятие узкого catch и маскировки primary через cleanup, отдельная конечная граница отказа самого restore — R-1000/v4. Карта «обязательство → клетка → rc» задана исполняемыми строками И10 в разделе «Двери»: попытка возврата после каждого исключения/частичного эффекта, первичный тип/rc/traceback, закрытый secondary и отсутствие browser. Запрет promote после отказа также сохраняется в прежних фазовых клетках полной --repo батареи. Клетки не доказывают операторское восстановление: его свидетельство до повторного допуска требует reviewer/оператор live.

## Команды автора

Из корня копии с пустым окружением: PATH=/usr/local/bin:/usr/bin:/bin, HOME и TMPDIR — отдельные системные mktemp -d вне /home/harness, PYTHONDONTWRITEBYTECODE=1, LANG=C.UTF-8, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=2700. Прогоны последовательные.

Штатный генератор `python3 -B fixtures/workshop_project/stend_avto_254/verify.py --independent` → rc0: --model `CELLS 111 FAILURES 0`; --stabs `STABS 44 ZHIVYH 0`, `AUTH_STABS 19 ZHIVYH 0`; --catalog `CELLS 111 STABS 44`, `AUTH_STABS 19`; --sintaksis `SYNTAX 0`; context.py `FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0`. Сырые stdout/stderr/rc — evidence-independent.txt. Каждый AUTH_STAB имеет NAMED_RED True и HONEST_NEIGHBOR True; env_file mapping и эквивалентный project-directory — AUTH_EQUIVALENT GREEN True.

На неизменном production 99bb3dacb `verify.py --arbitration-red` → rc0 генератора: все новые --repo . --case дают именно rc1/CELL … RED; honest-neighbor robot-seed-fresh и robot-seed-repeat-cooldown — rc0/CELL … GREEN. Для unset обоих видов: PROVIDER_NEEDS_ENV_REQUIRED/COMPOSE_CONFIG_NOT_OBSERVED/EMAIL_REFUSAL_AFTER_STAGE_EFFECT. Для NeedsEnv и partial-switch: SEED_CLEANUP_NOT_ATTEMPTED; для переобёрнутого PhaseFailed и маскировки primary: SEED_PRIMARY_EXCEPTION_REPLACED; двойной отказ также требует SEED_SECONDARY_DIAGNOSTIC_MISSING. Точные имена, rc и RED каждого входа — evidence-arbitration-red.txt, без ручного редактирования. Положительные Compose-входы до ремонта тоже RED по отсутствию канонического config, а BOM — ещё и по отказу Node; это не объявление их запрещёнными.

`verify.py --compose-canon` → rc0 генератора, настоящий Docker Compose v2.39.1: `COMPOSE_CANON_CELLS 30 FAILURES 0`; evidence-compose-canon.txt содержит отдельный результат каждой канонической записи, включая env_file chain и environment-priority. Синтетический --model/--stabs не требует Docker. Реальные up, Docker daemon, PG, Chromium, Brevo и --live с config не запускались.

На production 1db31c766 `B --repo .` → rc0 `CELLS 111 FAILURES 0`; полный `verify.py` → rc0 `AUTHOR_CHECK_FAILURES 0`, `EXACT_RED [] EXPECTED []`, `MISSING_GREEN []`. Сырые stdout/stderr/rc каждой двери перегенерированы в evidence.txt, а `verify.py --sdacha` штатно генерирует evidence-sdacha.txt. Обязательная LiveWithoutEnv внутри полного прогона сохраняет rc2 с точным NEEDS_ENV:CANDIDATE_MEASUREMENT. Отдельно выполнены B --installation/--model/--stabs/--catalog/--sintaksis, context.py и environment_cases.py --repo . — каждый rc0; числа 111/44/19 согласованы с каталогом и исполнением.

Полный verify.py проверяет нынешний ROOT и перезаписывает evidence.txt; историческое «до» он автоматически не воспроизводит. evidence-arbitration-red.txt оставлен побайтно прежним. Для воспроизведения новых красных клеток на прежнем production: выгрузить `git archive 99bb3dacb87362f148b6b279e7dd627c952611da | tar -x -C "$BEFORE"` в отдельный пустой системный mktemp-каталог, затем из нынешней копии выполнить `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo "$BEFORE" --case email-compose-unset-braced` (аналогично email-compose-unset-bare и robot-cleanup-needs-env) → ожидается rc1/CELL … RED; robot-seed-fresh и robot-seed-repeat-cooldown на том же снимке → ожидается rc0/CELL … GREEN. Это рецепт повтора сохранённого доремонтного evidence, не новый прогон этой пачки; текущее зелёное измерение его не заменяет. Исходный BASE=c73fb069 без механизма по-прежнему воспроизводится тем же --repo на его git archive → ожидается rc1 RED: SUBJECT_MISSING.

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

## Остатки доказательства — Arbiter254c §3

Эти строки учитывают границы проверки; исключение И3 остаётся прежним. Отдельная конечная граница И10 принята R-1000 и отражена в v4, а не выведена из прежнего К-16 публикации.

UTF-8 BOM: устаревший остаток Node-предполёта снят после перехода production на Compose; email-compose-bom GREEN в полном --repo измерении и каноническом Compose-контроле.

НЕ ЗАЩИЩАЕТ: прежняя статическая robot-seed-structure не различает удаление mode-проверки secretFile; И5/И10 о приватности сохраняются. К-08; ловец=reviewer, architect/CI — адресное усиление отдельной клетки.

НЕ ЗАЩИЩАЕТ: две прежние installed-клетки не различают самовольную установку вне opt-in; это предел клеток, не разрешение менять installer-режимы. К-08; ловец=reviewer, architect/CI — адресный регресс.

НЕ ЗАЩИЩАЕТ: статический image_closure следует host-symlink и может принять путь, не замкнутый в реальном образе; реальный такой checkout не измерен. К-08; ловец=reviewer и обязательная live-приёмка, architect — адресное усиление.

НЕ ЗАЩИЩАЕТ: статическая seed-клетка не измеряет argv настоящего браузера и не обнаружила секретный мутант; фактическая утечка честного OBJECT не доказана, запрет И5 сохраняется. К-13; ловец=reviewer/оператор обязательной live-приёмки, architect — инструментальное измерение argv.

НЕ ЗАЩИЩАЕТ: прежние preflight-клетки и проверка только mode при verify-install имеют неразличающие мутации прежних вердиктов; это остаток доказательства, не новый отказ production. К-08; ловец=reviewer, architect/CI — адресное усиление без нового полного суда.

НЕ ЗАЩИЩАЕТ: сохранение прежних active/upstream и доступности после успешного promote при последующем отказе записи публикации и отказе компенсационного promote прежней пары; preview/checkpoint могут оставаться прежними при новом active/upstream, возможен discard опубликованного кандидата; восстановление следующим tick не гарантируется, требуется операторское восстановление до возобновления публикаций. К-16, только И3, уже принятая R-0924 граница; ловец=reviewer и live/консультант/оператор восстановления.

НЕ ЗАЩИЩАЕТ: К-12 приватных deploy URL в прежней границе арбитража, не новый обход публичного И7; ловец=reviewer/live; здесь не переиспытывался.

НЕ ЗАЩИЩАЕТ: автоматический возврат рабочего provider-канала после отказа seed, если исполняемая попытка восстановления сама отказала; кандидат не допускается к browser/promote, сохраняется первичный отказ и закрыто отмечается отказ восстановления, требуется операторское восстановление до повторного допуска; К-16 (seed); ловец=reviewer и оператор обязательной live-приёмки.

## Рефлексия процесса

Для общего NABLIUDENIA_ARCHITECT.md на main (без А-номера/коммита журнала в wip): стандартный парсер не является каноном чужой семантики — Node util.parseEnv дал ложную зелень для Compose ${VAR}/$VAR; finally без проверки приоритета исключений способен заменить первичную причину. Источник=Adversary254y/2 и Arbiter254c на 99bb3dacb, цена=исправительная пачка 254, класс=конструкция приёмки. Закрыто внешними литеральными ожиданиями, адресным сравнением с настоящим Compose и наблюдением identity/traceback/rc primary при cleanup; production-ремонт измерен на 1db31c766. Независимый repair-суд остаётся обязанностью orchestrator.

Системный TMPDIR вне /home/harness сохраняет изоляцию installation-прогонов. Production-after evidence получен полным прогоном настоящего production, не искусственной зеленью модели; доремонтный evidence хранится отдельно и не перезаписывается зелёным запуском --arbitration-red. Остаток процесса: генератор полного evidence не снимает историческое «до» автоматически — повтор привязан к commit-снимку выше. Общий журнал здесь не меняется: его запись возможна только на main.

Рефлексия v4 для переноса orchestrator в общий журнал main: новая граница отказа внешней компенсации должна быть согласована одновременно в инварианте, rc-критерии и остатке; одной пометки листа недостаточно. Источник=Arbiter254c §2/§5 и R-1000, класс=конструкция контракта, цена=отдельная v4. Закрыто узкой согласованной правкой И10 с переиспользованием существующих клеток; журнал main из wip не менялся.

