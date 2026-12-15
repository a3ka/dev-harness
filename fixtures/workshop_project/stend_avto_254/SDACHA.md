# СДАЧА 254 v4 — production после Б1: приватный токен туннеля

Пачка после production-ремонта Б1 30a8121d6 обновляет свидетельства маски 0077 для токена туннеля; прежний ремонт 32015b6c3 закрытой диагностики Adversary254z/1 сохраняется. Frozen 254/4 и production не меняются. evidence.txt и evidence-sdacha.txt генерируются штатным verify.py на нынешнем production; исторические красные измерения отделены ниже. Это не accept/done/enable; live с config не выполняется.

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
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . · 0 · 0
- К-16 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --model · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --stabs · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-restore-stderr-closed · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-restore-argv-closed · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-restore-timeout-closed · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-restore-oserror-closed · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-restore-exception-closed · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-reload-stderr-closed · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-reload-timeout-closed · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-reload-oserror-closed · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-reload-exception-closed · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case robot-cleanup-ready-exception-closed · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case tunnel-token-other-read · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case tunnel-token-other-write · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case tunnel-token-mode-matrix · 0 · 0
- К-13 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . --case tunnel-token-mode-parity · 0 · 0

## Закрытая диагностика восстановления — Adversary254z/1

Существующее: restore_provider вызывает provider-ветку seed_channel → wait_ready → reload_candidate; seed_robot содержит единственный finally и main переводит NeedsEnv/PhaseFailed в rc2/rc1. Прежние seed_cleanup_cases заменяли весь run и потому не наблюдали его note(argv + stderr). Новая restore_privacy_cases сохраняет настоящие main/seed_robot/restore_provider/seed_channel/reload_candidate/run; заменены только subprocess.run, wait_ready, HTTP/browser и операторские load_deploy/load_config/stdin. Модель отдельно задаёт закрытый результат внешнего вызова, не печатает вторичный stdout/stderr/argv и подавляет приватную цепочку причин на выходе.

| Исполняемый канал раскрытия | Адресные клетки (префикс robot-cleanup-) |
|---|---|
| provider up → run → note(stderr), произвольный stdout внешней команды | restore-stderr-closed; stdout-стаб различим на том же входе |
| provider up → run → note(argv), приватный compose-план/project | restore-argv-closed (stderr пуст) |
| provider up → TimeoutExpired, argv в cause/traceback | restore-timeout-closed |
| provider up → OSError / FileNotFoundError с argv и приватным текстом | restore-oserror-closed / restore-exception-closed |
| provider reload → run → stderr/argv или исключение/cause/traceback | reload-stderr-closed / reload-timeout-closed / reload-oserror-closed / reload-exception-closed |
| provider wait_ready → исключение с приватной диагностикой; main может вывести str(error) | ready-exception-closed |

Каждая клетка пересекает primary NeedsEnv, PhaseFailed LOGIN_FAILED, ValueError и успешный seed с отказом/успехом restore, напрямую и через main. Ожидания заданы до субъекта: один synthetic и один provider; после отказа browser отсутствует; primary сохраняет объект/traceback либо rc/reason; отметка SEED_PROVIDER_RESTORE_FAILED — ровно одна самостоятельная строка в stderr только при отказе restore. На успехе restore отметки нет, ready/reload достигнуты, browser допускается только при отсутствии primary. Перехвачены stdout/stderr и формат escaping exception с cause/context: случайный маркер и приватный world/project не разрешены. Все фактические argv-элементы снимаются до эффекта subprocess и литерально, через re.escape и границы токена, сверяются с выводом/сообщением escaping exception; исходные строки кода traceback не считаются выводом argv. Значения не публикуются, наружу идут только закрытые диагнозы. Внешний процесс всегда capture_output; stdout также нагружен приватным маркером.

Демаркация: валидные синтетические deploy/config/target, произвольные приватные пути/project и значения вывода; fault — ненулевой процессный rc, TimeoutExpired, OSError, FileNotFoundError либо NeedsEnv на разрешённом ready-шве. Это политика внешних эффектов/приоритета исключений, не успешное восстановление Docker и не проверка внутренней HTTP-петли wait_ready. Вызовы настоящего reload не подменены. Текст исключения от вторичного процесса не становится разрешённым из-за наличия закрытой отметки; cause/context тоже наружная диагностика. Стабы и различающие входы — только кодовый MUTATIONS/EDITS, включая repr и traceback отдельно.

Историческое «до» на d027c6438: полный --repo давал CELLS 121 FAILURES 10, прежние клетки GREEN; новые RED только RESTORE_*_DISCLOSED. Нынешний полный verify.py проверяет ROOT и перезаписывает evidence.txt зелёным результатом, а не воспроизводит эту красноту. Рецепт повтора: `BEFORE=$(mktemp -d)` вне /home/harness; `git archive d027c643851fead5c0f021d94215a95753eec83d | tar -x -C "$BEFORE"`; из нынешней копии `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo "$BEFORE"` → ожидается rc1/CELLS 121 FAILURES 10. Для каждого CASE из RESTORE CATALOG тот же вызов с `--case NAME` → ожидается rc1/CELL NAME RED по RESTORE_*_DISCLOSED; честный сосед `--case robot-seed-fresh` → ожидается rc0/CELL robot-seed-fresh GREEN. Это рецепт повтора прежнего измерения, не новый исторический evidence; --arbitration-red относится к более раннему Compose/cleanup-ремонту и не является генератором этой исторической проверки.

Последовательные соло-прогоны: перед каждым тяжёлым запуском отдельный системный TMPDIR=$(mktemp -d), PYTHONDONTWRITEBYTECODE=1; для синтаксиса VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. B — red_stend_avto_254.sh этой семьи.

| Команда | Наблюдавшийся rc / итог |
|---|---|
| B --repo . | 0; CELLS 125 FAILURES 0 |
| B --repo . --case NAME для каждой новой клетки каталога | 0 каждая; CELL NAME GREEN, также внутри полного verify.py и дельты листа |
| B --model | 0; CELLS 125 FAILURES 0 |
| B --stabs | 0; STABS 44 ZHIVYH 0; AUTH_STABS 25 ZHIVYH 0; TUNNEL_STABS 4 ZHIVYH 0 |
| B --catalog | 0; CELLS 125 STABS 44; AUTH_STABS 25; TUNNEL_STABS 4 |
| B --installation | 0; INSTALL_FILES 18 CELLS 5 FAILURES 0 |
| B --sintaksis | 0; SYNTAX 0 |
| python3 -B fixtures/workshop_project/stend_avto_254/context.py | 0; MISSING 0 EXTRA 0 |
| python3 -B fixtures/workshop_project/stend_avto_254/environment_cases.py --repo . | 0; прежние клетки GREEN |
| python3 -B fixtures/workshop_project/stend_avto_254/environment_cases.py --selftest | 0; ENVIRONMENT_FAILURES 0 |
| python3 -B fixtures/workshop_project/stend_avto_254/verify.py | 0; AUTHOR_CHECK_FAILURES 0 |
| python3 -B fixtures/workshop_project/stend_avto_254/verify.py --independent | 0; AUTHOR_CHECK_FAILURES 0 |
| python3 -B fixtures/workshop_project/stend_avto_254/verify.py --compose-canon | 0; COMPOSE_CANON_CELLS 30 FAILURES 0 |
| python3 -B fixtures/workshop_project/stend_avto_254/verify.py --sdacha | 0; evidence-sdacha.txt из штатной двери |
| bash scripts/check_sdacha.sh . contracts/254-stend-avto.md --run | 0; каждая строка дельты исполняется на production |
| bash scripts/gen_ci_steps.sh --check | 0 |

NOT_RUN: live с config, реальные Docker up/PG/Chromium/Brevo/tunnel, установка или enable на станции. Закрыто синтетическое предъявление production-ремонта; независимый repair-суд и обязательная live-приёмка остаются у orchestrator/оператора.


Исторический RESTORE-каталог ниже генерируется context.py --refresh-catalog из кода; context.py отвергает устаревшую копию. Его CELLS 121 — сохранённый срез до отдельной tunnel-семьи, не нынешний итог CELLS 125; текущую семью целиком перечисляет B --catalog.

<!-- BEGIN RESTORE CATALOG -->
```
CELLS 121 STABS 44
AUTH_STABS 25
RESTORE_PRIVACY_CELLS 10 STABS 6
CASE robot-cleanup-restore-stderr-closed
CASE robot-cleanup-restore-argv-closed
CASE robot-cleanup-restore-timeout-closed
CASE robot-cleanup-restore-oserror-closed
CASE robot-cleanup-restore-exception-closed
CASE robot-cleanup-reload-stderr-closed
CASE robot-cleanup-reload-timeout-closed
CASE robot-cleanup-reload-oserror-closed
CASE robot-cleanup-reload-exception-closed
CASE robot-cleanup-ready-exception-closed
AUTH_STAB restore-common-run-diagnostic CASE robot-cleanup-restore-stderr-closed NEIGHBOUR robot-seed-fresh
AUTH_STAB restore-stderr-despite-marker CASE robot-cleanup-restore-stderr-closed NEIGHBOUR robot-seed-fresh
AUTH_STAB restore-argv-despite-marker CASE robot-cleanup-restore-argv-closed NEIGHBOUR robot-seed-fresh
AUTH_STAB restore-exception-repr CASE robot-cleanup-restore-timeout-closed NEIGHBOUR robot-seed-fresh
AUTH_STAB restore-exception-traceback CASE robot-cleanup-restore-timeout-closed NEIGHBOUR robot-seed-fresh
AUTH_STAB restore-stdout-despite-marker CASE robot-cleanup-restore-stderr-closed NEIGHBOUR robot-seed-fresh
```
<!-- END RESTORE CATALOG -->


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

Штатный генератор `python3 -B fixtures/workshop_project/stend_avto_254/verify.py --independent` → rc0: --model `CELLS 125 FAILURES 0`; --stabs `STABS 44 ZHIVYH 0`, `AUTH_STABS 25 ZHIVYH 0`, `TUNNEL_STABS 4 ZHIVYH 0`; --catalog `CELLS 125 STABS 44`, `AUTH_STABS 25`, `TUNNEL_STABS 4`; --sintaksis `SYNTAX 0`; context.py `MISSING 0 EXTRA 0`. Сырые stdout/stderr/rc — evidence-independent.txt. Каждый AUTH_STAB имеет NAMED_RED True и HONEST_NEIGHBOR True; env_file mapping и эквивалентный project-directory — AUTH_EQUIVALENT GREEN True.

На неизменном production 99bb3dacb `verify.py --arbitration-red` → rc0 генератора: все новые --repo . --case дают именно rc1/CELL … RED; honest-neighbor robot-seed-fresh и robot-seed-repeat-cooldown — rc0/CELL … GREEN. Для unset обоих видов: PROVIDER_NEEDS_ENV_REQUIRED/COMPOSE_CONFIG_NOT_OBSERVED/EMAIL_REFUSAL_AFTER_STAGE_EFFECT. Для NeedsEnv и partial-switch: SEED_CLEANUP_NOT_ATTEMPTED; для переобёрнутого PhaseFailed и маскировки primary: SEED_PRIMARY_EXCEPTION_REPLACED; двойной отказ также требует SEED_SECONDARY_DIAGNOSTIC_MISSING. Точные имена, rc и RED каждого входа — evidence-arbitration-red.txt, без ручного редактирования. Положительные Compose-входы до ремонта тоже RED по отсутствию канонического config, а BOM — ещё и по отказу Node; это не объявление их запрещёнными.

`verify.py --compose-canon` → rc0 генератора, настоящий Docker Compose v2.39.1: `COMPOSE_CANON_CELLS 30 FAILURES 0`; evidence-compose-canon.txt содержит отдельный результат каждой канонической записи, включая env_file chain и environment-priority. Синтетический --model/--stabs не требует Docker. Реальные up, Docker daemon, PG, Chromium, Brevo и --live с config не запускались.

На production 30a8121d6 `B --repo .` → rc0 `CELLS 125 FAILURES 0`; полный `verify.py` → rc0 `AUTHOR_CHECK_FAILURES 0`, `EXACT_RED [] EXPECTED []`, `MISSING_GREEN []`. Сырые stdout/stderr/rc каждой двери перегенерированы в evidence.txt, а `verify.py --sdacha` штатно генерирует evidence-sdacha.txt. Обязательная LiveWithoutEnv внутри полного прогона сохраняет rc2 с точным NEEDS_ENV:CANDIDATE_MEASUREMENT. Отдельно выполнены B --installation/--model/--stabs/--catalog/--sintaksis, context.py и environment_cases.py --repo . — каждый rc0; числа CELLS 125 / STABS 44 / AUTH_STABS 25 / TUNNEL_STABS 4 согласованы с каталогом и исполнением.

Полный verify.py проверяет нынешний ROOT и перезаписывает evidence.txt; историческое «до» он автоматически не воспроизводит. evidence-arbitration-red.txt оставлен побайтно прежним. Для воспроизведения новых красных клеток на прежнем production: выгрузить `git archive 99bb3dacb87362f148b6b279e7dd627c952611da | tar -x -C "$BEFORE"` в отдельный пустой системный mktemp-каталог, затем из нынешней копии выполнить `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo "$BEFORE" --case email-compose-unset-braced` (аналогично email-compose-unset-bare и robot-cleanup-needs-env) → ожидается rc1/CELL … RED; robot-seed-fresh и robot-seed-repeat-cooldown на том же снимке → ожидается rc0/CELL … GREEN. Это рецепт повтора сохранённого доремонтного evidence, не новый прогон этой пачки; текущее зелёное измерение его не заменяет. Исходный BASE=c73fb069 без механизма по-прежнему воспроизводится тем же --repo на его git archive → ожидается rc1 RED: SUBJECT_MISSING.

## Б1 — режим приватного токена туннеля

Существующие tunnel_mode_cases.py и четыре стаба из b2dd7032d сохранены без изменения. Клетки tunnel-token-other-read, tunnel-token-other-write, tunnel-token-mode-matrix и tunnel-token-mode-parity на production 30a8121d6 GREEN: запускается настоящий tunnel entrypoint с подменой только cloudflared; паритет сверяется с настоящим adapter.check_tunnel. Маска 0077 запрещает любой group/other-бит; приватные 0400/0600/0700 остаются честным зелёным соседом. Это не запуск Cloudflare/DNS и не доказательство внешней доступности.

Историческое «до» Б1 привязано к 3e6772bcf, не к нынешнему ROOT. Рецепт повтора: `BEFORE=$(mktemp -d)` вне /home/harness; `git archive 3e6772bcf | tar -x -C "$BEFORE"`; из нынешней копии `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo "$BEFORE" --case NAME` для каждого из четырёх tunnel-token-* выше → ожидается rc1/CELL NAME RED. На исправленном ROOT те же адресные строки дельты → rc0/CELL NAME GREEN. Полный verify.py штатно перезаписывает evidence.txt текущим зелёным результатом; историческую красноту он не воспроизводит и не сохраняет автоматически. Рецепт — не утверждение о новом историческом прогоне этой пачки; сохранённые evidence-arbitration-red.txt и RESTORE-каталог относятся к прежнему предмету восстановления provider.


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
Рефлексия исправительного вызова для общего журнала main: замена целого run дала ложное свидетельство приватности — закрытая отметка в finally не отменяет уже напечатанный stderr внутри настоящей обёртки. Источник=Adversary254z/1, цена=отдельный красный канон перед production-ремонтом, класс=конструкция процессного шва. Закрыто перехватом только subprocess.run, проверкой stdout/stderr и escaping exception с cause/context; реальная среда остаётся у live. Общий журнал в wip не менялся.
Рефлексия post4 для orchestrator/main: после отдельного production-ремонта лист обязан сменить rc красного полного --repo и адресных клеток, иначе check_sdacha честно красен при исправленном продукте; исторический evidence и нынешняя зелень не взаимозаменяемы. Источник=разделение красного канона f39a947e2 и ремонта 32015b6c3; класс=процедура сдачи. Закрыто штатной перегенерацией evidence и исполнением адресной дельты, без изменения frozen-обязательств и production; общий журнал из wip не менялся.
Рефлексия post5 для orchestrator/main: исторический RESTORE-каталог намеренно фиксирует прежний срез, а текущие итоги должны браться из полного --catalog; механическая замена всех CELLS 121 сломала бы context.py. Источник=context.py и отдельная tunnel-семья b2dd7032d, класс=процедура свидетельств. Закрыто явным разделением исторического каталога и текущих чисел, штатной перегенерацией evidence; общий журнал из wip не менялся.


