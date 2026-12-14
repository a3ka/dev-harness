# СДАЧА 256 — передача approval trust в дверь 187а

Шов: настоящий scripts/check_architecture_contract.sh --repo PRODUCT --model-only CONTRACT. Проверяется пропущенная передача trust, а не весь pre_critic чужого проекта. Субъект и resolver исторического BASE; минимальный CLI модели наблюдает argv/путь/JSON/rc, Git настоящий. Канон approval-channel.js побайтно из №24, собственный manifest/оригиналы/журнал/refs. approvals.js fixture — только JSON-loader, НЕ проверка полномочий. Семантика настоящих approvals/anchor/CLI отдельно измеряется --pinned на реальном №24; это не объявляется доказанным синтетикой.

## Двери

- Model · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --stabs · 0 · 0
- Repo-after · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . · 0 · 0
- Catalog · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --sintaksis · 0 · 0
- Census · fixtures/workshop_project/approval_trust_256/context.py · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/256-door-187a-approval-trust.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/256-door-187a-approval-trust.md · 0 · 0
- Threat · bash scripts/check_threat_model.sh . contracts/256-door-187a-approval-trust.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/256-door-187a-approval-trust.md · 0 · 0
- Provodka-done · bash scripts/check_provodka.sh . contracts/256-door-187a-approval-trust.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Chk235-local · fixtures/workshop_project/approval_trust_256/verify.py --check-235 · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py — последовательные двери, canonical syntax, precision, лист; pre_critic на commit проводит orchestrator · - · -
- К-02 · чисто · вход: task-256-architect.md, R-0990; §Существующее и pin source.json; настоящая станционная проба --pinned записывается evidence real-pin · - · -
- К-03 · чисто · вход: frozen 187/4 и 226 сохраняют смысл; 252 не меняется. Старый pin без channel остаётся с прежним ABI; новый с ошибкой channel не откатывается к нему · - · -
- К-04 · чисто · вход: context.json/py — закреплённый census зон, production только implementer, CI только orchestrator; chk235-local использует канон 235 на нашем дереве · - · -
- К-05 · чисто · вход: rc-команды контракта, этот лист и verify.py; Repo-after=0 соответствует этапу после реализации, историческая краснота приведена в §Воспроизведение · - · -
- К-06 · чисто · вход: tool-input/check-unavailable и source-* требуют rc2 ARCH_NOT_EVALUATED; GIT_WORLD/синтаксический сбой не поимка стаба; нет источника BASE → NOT_IMPLEMENTED · - · -
- К-07 · чисто · вход: полный --model на реальной двери/реальном channel, --pinned на реальном CLI №24, не подставная выдача PASS родителем · - · -
- К-08 · чисто · вход: build.LINKS, --stabs NAMED_RED/HONEST_NEIGHBOR; все пары выполняются раздельно, повтор честного контроля обязателен · - · -
- К-09 · чисто · вход: источник pin/HEAD/dirty worktree/ENV/clone-lock, legacy/channel-present, невалидные manifest/hash/ancestry и пустой канал; значения переименованы без смены отношений · - · -
- К-10 · чисто · вход: rc/первая именованная причина, реальный check argv/cwd/trust, отсутствие check после channel failure, полные before-снимки и исчезновение временных путей · - · -
- К-11 · чисто · вход: world строит expected trust/digest и fingerprint в памяти до субъекта; события — только результат, не перечитанный expected-файл субъекта · - · -
- К-12 · чисто · вход: настоящий побайтный approval-channel.js, git plumbing, JSON сравнение структурно; нового station-парсера trust нет; parsing_hygiene новый guard н/п · - · -
- К-13 · н/п · вход: offline синтетические данные, живых секретов/токенов нет; 10-МБ канал консультанта не копируется и не печатается · - · -
- К-14 · чисто · вход: честный сосед каждой мутации, renamed-values/legacy и exact pin при чужом HEAD остаются зелёными; empty-channel новый отказ только при требующем утверждения check · - · -
- К-15 · чисто · вход: --catalog считает живой каталог, verify.py --counts независимо разбирает AST и сопоставляет evidence; source.json генерируется из тех же CELLS/LINKS · - · -
- К-16 · чисто · вход: рисковый источник полномочий, доверенный lock/инструменты и человеческое решение явно вне свойства transport; model gate/reviewer названы ловцами · - · -
- К-17 · н/п · вход: станционный механизм, продуктовые операции/writers/isolationKeys не меняются; sourceCanon не объявлен · - · -

## Воспроизведение

`python3 -B fixtures/workshop_project/approval_trust_256/verify.py` в заданном окружении TMPDIR=/tmp/dev-harness-verify/arch256post/t, PYTHONDONTWRITEBYTECODE=1, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck последовательно исполняет все двери и check_sdacha --run, сохраняет полные stdout/stderr/rc в evidence.json/evidence.txt. Ряд production-after-implementation требует rc0, пустое множество RED, GREEN для каждой клетки каталога и точную итоговую строку CELLS 16 FAILURES 0. Цифры таблицы — ожидаемые и заявленные rc; источником фактического результата является evidence, не сама таблица. SDACHA_TIMEOUT_SEK=1500 SDACHA_BUDZHET_SEK=3000.

До реализации implementer измерил ту же команду B --repo .: rc1 CELLS 16 FAILURES 15; это исторический факт из задания task-256-architect-post.md, не ожидаемый результат текущего дерева. Красный набор — каталог CELLS минус legacy; pinned красен из-за отсутствия trust. Независимая запись этого состояния: verdicts/critic/contracts-256-v1.md, §Проверено (OBJECT b8c798398d5df504ac16b81e0d06a0005b3e6a66). Исторические авторские evidence, включая настоящую пробу --pinned №24, сохранены в Git на этом OBJECT. Для повторного измерения настоящего pin к генератору добавляется --pinned /tmp/dev-harness-verify/kit24-git при наличии модели и зависимостей; обычный постреализационный прогон внешнего checkout не требует.

Проверка внешнего `/tmp/dev-harness-verify/orch/chk235.py` жёстко читает Git основного /home/harness/dev-harness. В изолированной копии выполнен тот же канон zone_rows/overlaps 235 через --check-235; точная внешняя команда с HEAD::contracts/256-door-187a-approval-trust.md запускается orchestrator ПОСЛЕ доставки коммита, не посредством записи в основной checkout.

## Наблюдение процесса

Кандидат в общий main-журнал без А-номера: задание правильно требует источник по pin, но штатный approval-channel читает protected origin/main, а approvals.js исторический anchor делает git show относительно архивного корня. Прямая команда channel в git archive не имеет Git-контекста, а вызов на donor выбирает более позднюю публикацию. Класс конструкции — смешение pinned-кода с mutable ref его данных. Закрыто одним приватным Git-контекстом для channel И check; красная клетка head-differs и реальная --pinned. Общий NABLIUDENIA_ARCHITECT.md в wip не меняется по правилу журнала, запись на main — за ведущей сессией.

Кандидат в общий main-журнал без А-номера: лист и генератор evidence сохраняли ожидание Repo-before=1 после реализации, хотя контракт уже задавал переход той же команды к rc0. Класс процедуры — ожидание этапа «до» осталось действующей дверью этапа «после». Закрыто Repo-after=0 и проверкой полного GREEN-набора/пустого RED-набора/итога в production-after-implementation; историческая краснота остаётся отдельным измеренным свидетельством, не ложным ожиданием текущего дерева.
