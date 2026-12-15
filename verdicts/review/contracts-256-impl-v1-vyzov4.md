accept
OBJECT=2f02e02e1f672279808964367c163d1ef8e8c681
СУД: repo=dev-harness; предмет=256; фаза=реализация v1; роль=reviewer; вызов=4 (повтор исправления по 246); сессия=Reviewer256q; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=2f02e02e1f672279808964367c163d1ef8e8c681; предыдущий=verdicts/review/contracts-256-impl-v1-vyzov3.md

## Решение

accept. Б1 вызова 3 закрыт по существу. Значение корня ровно `-` больше не трактуется как OLDPWD. Это верно для ENV, `lock.clone`, legacy-pin и `--repo`, с заданным `OLDPWD` и без него. Исходы совпадают с формами `./-` и абсолютной. Регресс legacy-pin rc0→rc2 снят. Production-дельта состоит из одной строки `case` и комментария. Новых shell-ловушек в ней нет, отказ остаётся закрытым, shellcheck выдаёт те же 3 замечания. Все регрессии на OBJECT зелёные. Повтор по норме 246 ограничен Б1 и последствиями дельты; неизменённое заново не исследовалось. Один совет вне дельты (С7) записан в `.review/2026-12-15-2564.md` (status: ready); он не блокирует.

ЗАКРЫТИЕ Б1 (для оркестратора, норма 050): находка Б1 в `.review/2026-12-15-2563.md` (ветка `wip/256/reviewer-vyzov3`) закрыта по существу на OBJECT 2f02e02e1. Пометку `done` после ленда ставит оркестратор. С6 и В5 из того же файла остаются открытыми: это совет и остаток, их состояние не изменилось.

Модель-план: `config/agent_models.json` → anthropic/claude-opus-5-5. Модель-факт: `bash scripts/models_actual.sh --tsv --bind --session Reviewer256q` rc 0 напечатал строку `reviewer	anthropic/claude-opus-5-5	allowed	Reviewer256q	2f02e02e1f672279808964367c163d1ef8e8c681` (дважды). Перед коммитом команда повторена с тем же выводом.

Окружение. Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t5aec8b01c/m`, ветка `wip/256/reviewer`, `git rev-parse HEAD` = OBJECT. Перед каждым тяжёлым прогоном — свежий системный `TMPDIR=$(mktemp -d)`, а также `PYTHONDONTWRITEBYTECODE=1` и `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Прогоны шли последовательно, по одному.

## Таблица

| Пункт | Итог | Доказательство (команда → rc, сырой вывод) |
|---|---|---|
| Кандидат | OBJECT = ef56bf2d5 + 4 | `git log --format='%h %an %s' ef56bf2d5..2f02e02e1`: 4dde544f7 architect (клетки exact-minus и OLDPWD-мутации), 2fab8bf80 architect (только SDACHA.md, 1 строка), f18630ff3 implementer (только `scripts/check_architecture_contract.sh`), 2f02e02e1 architect (SDACHA.md, evidence.json, evidence.txt). В задании названы три коммита; фактически architect-коммитов два, плюс 2fab8bf80 с одной строкой листа. На область правки это не влияет |
| Б1: воспроизведение `minus2.py` | закрыт, 19/19 | `python3 -B /tmp/dev-harness-verify/rev256n/minus2.py "$PWD"` rc 0 (11,6 с). Все 19 строк `RC 0 CHECK 1 SAME True TMP_LEFT [] … ARCH_187A_OK`, `STDERR ''`. Входы: `legacy-dash-root`, `legacy-dash-root-deps`, `legacy-dash-lock-clone` с `root='-'`, `'./-'` и абсолютной формой — `TRUST_FLAG False`. На main 3d764e652 legacy `-` тоже давал rc0, так что регресс rc0→rc2 снят. `dash-root` и `dash-lock-clone` в тех же трёх формах — `TRUST_FLAG True`. `product repo='-' OLDPWD=True` → `RC 0 CHECK 1 TRUST_FLAG True … ARCH_187A_OK`: check выполняется, SKIP больше нет. `OLDPWD=False` и форма `./-` дают тот же исход. На ef56bf2d5 (вызов 3) эти входы давали rc2 `ARCH_PIN … : -` и rc0 `ARCH_187A_SKIP` |
| Б1: прочие формы `minus.py` | без регресса | `python3 -B /tmp/dev-harness-verify/rev256n/minus.py "$PWD"` rc 0. `dash-root` и `dash-lock-clone` в формах абсолютной, `./-` и `-`, с `OLDPWD` и без: 12 строк `RC 0 CHECK 1 OK True`. `product repo=` абсолютная, `./-` и `-` → `RC 0 CHECK 1 OK True`. `product repo=missing` → `RC 2 CHECK 0 … 'NOT_IMPLEMENTED: корень проекта не найден:'` (С6, старое поведение). `dash-root-deps-mismatch` и `-no-modules` в формах абсолютной, `-donor` и `./-donor`, а также `deps-mismatch-absolute` (`donor model`, с пробелом) → `RC 2 CHECK 0`, `ROOT_IN_STDERR=True`, root напечатан так, как задан |
| Функция `arch187_abs_dir` (ловушки) | корректна | Проба `ARCH187_LIB=1 source scripts/check_architecture_contract.sh`, cwd — системный `mktemp -d`, `OLDPWD=<W>/old`. Ответ `rc=0`, путь `<W>/<имя>` у: `-`, `-donor`, `--`, `a b`, `~` (литерал, без тильда-раскрытия), `-P`, `-L`, `-e`, `+`, `./-`, `$'nl\nz'` (перевод строки внутри имени сохранён). Дальше: `.`→`<W>`, `..`→родитель, `child//sub`→`<W>/child/sub`, `child//..`→`<W>`, `lnk`→`<W>/real` (физический путь). Абсолютные `<W>/-`, `//<W>/-`, `<W>//real` → канонический путь. `''`, `missing`, `afile` (файл), `noperm/x` (chmod 000) → `rc=1 out=''`. Без `OLDPWD`: `-` → `<W>/-`. При `CDPATH=<W>/child` вход `sub` → rc1, то есть CDPATH не используется. Единственная аномалия — хвостовой `\n` в имени (С7). Её источник — подстановка `$(…)`, а не дельта |
| Production-дельта: качество | соответствует | `git diff ef56bf2d5 2f02e02e1 -- scripts/check_architecture_contract.sh`: +4 строки — 3 строки комментария и `case $dir in /*) ;; *) dir="./$dir" ;; esac` перед `(CDPATH="" cd -- "$dir" 2>/dev/null && pwd -P)`. Слово `case` не делится на слова и не раскрывается по glob, поэтому отсутствие кавычек безопасно. Паттерн `/*` ловит только абсолютный путь, включая `//`. Пустое значение отсекается раньше (`[ -n "$dir" ] \|\| return 1`). Отказ закрытый: rc `cd` по-прежнему решает исход, fail-open нет. Новых переменных, флагов и env нет |
| shellcheck 0.11.0 | те же 3, новых нет | OBJECT: `:203 SC2034`, `:1010 SC2020`, `:1577 SC2317` (rc1). ef56bf2d5 (`git show ef56bf2d5:… \| shellcheck -f gcc -`): `:203`, `:1006`, `:1573`, те же коды (rc1). Сдвиг на +4 строки объясняется вставкой |
| Красные на ef56bf2d5 (своя мера) | 5 exact-minus RED, 5 dotted GREEN | В копии `git checkout ef56bf2d5 -- scripts/check_architecture_contract.sh` (sha256 fa8654634e3b…), затем `B --repo . --case <c>` по каждой клетке. `minus-root`, `minus-lock-clone`, `legacy-minus-root`, `legacy-minus-lock-clone` → `RED RC,RESULT,CHECK_NOT_CALLED_ONCE,RELATIVE_PATH_EQUIVALENCE SUBJECT_RC 2`, rc1. `minus-product` → тот же набор ошибок, `SUBJECT_RC 0` (SKIP при decoy OLDPWD), rc1. Пять `*-dotted` → `GREEN`, rc0. Откат: `git checkout HEAD -- …`, `git diff --quiet HEAD` → CLEAN, sha256 c826bf28540a… (= OBJECT) |
| Собственный мутант | пойман | Строка заменена на `case $dir in /*\|-*) ;; *) dir="./$dir" ;; esac` (значения с ведущим дефисом без префикса). `--case minus-root` и `legacy-minus-lock-clone` → RED `SUBJECT_RC 2`, rc1. `minus-product` → RED `SUBJECT_RC 0`, rc1. Соседи `dash-root` и `dash-product` → GREEN, rc0. Это отличается от мутантов adversary (снятие строки, `${dir#-}`). Откат → CLEAN, sha256 c826bf28540a… |
| Подгонка проверок | нет | 4dde544f7 (клетки и стабы, architect) идёт раньше f18630ff3 (production, implementer). Evidence добавлен после (2f02e02e1). Ожидания закреплены в `probe.CELLS` (`(0, '')`) и в `evaluate_minus` до вызова субъекта: decoy `skip` задан до первого прогона, эквивалентность сравнивает полные rc/stdout/stderr. Три стаба `minus-*-oldpwd` мутируют reference-модель (`build.model`), а не production. Модель закрывает `-` своей формой — суффиксом `/.`, а не префиксом `./` production, так что модель не скопирована с кода. Мутанты привязаны к коду (`"$root/." && pwd -P` → `"$root"`; legacy — вставка `cd -- "$root"` при отсутствии `approval-channel.js`; `repo/.` → `repo`). Условие — ABI, не имя клетки |
| `B --repo .` | rc0 | `CELLS 51 FAILURES 0`. 51 строка `CELL … GREEN`: прежние 41 и новые `minus-root`, `minus-root-dotted`, `minus-lock-clone(-dotted)`, `legacy-minus-root(-dotted)`, `legacy-minus-lock-clone(-dotted)`, `minus-product(-dotted)`. Строк `TMP_LEFT` с непустым списком нет |
| `B --model` | rc0 | `grep -c '^CELL .* GREEN'` = 51; `CELLS 51 FAILURES 0` |
| `B --stabs` | rc0 | 19 строк `STAB … NAMED_RED True HONEST_NEIGHBOR True`. Новые: `minus-donor-oldpwd CASE minus-root`, `minus-legacy-oldpwd CASE legacy-minus-root`, `minus-repo-oldpwd CASE minus-product`. Итог `STABS 19 ZHIVYH 0` |
| `B --catalog` / `--sintaksis` | rc0 / rc0 | `CELLS 51 STABS 19` / вывод пустой |
| `context.py` | rc0 | `FROZEN 231 SOURCES 142 INTERSECTIONS 338 MISSING 0 EXTRA 0` |
| `verify.py` | rc0 | 14 строк `RC 0 EXPECTED 0`: context, catalog, sintaksis, model, stabs, production-after-implementation, spec, grammar, threat, precision, provodka-done, ceilings, chk235-local, sdacha. Итог `AUTHOR_FAILURES []`, 1527 с. Строка `verify rc=` из обёртки в захвате фона потерялась. Код возврата выведен из исходника: `return int(bool(failed))` → 0 при `[]`, `sys.exit(main())`. Evidence перезаписан и отличался только путями копии (`wt/t20faa51e2` → `wt/t5aec8b01c`) и stdout батарей. Откат: `git checkout -- fixtures/`, `git status` чист |
| `check_sdacha --run` | rc0 | `SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 bash scripts/check_sdacha.sh . contracts/256-door-187a-approval-trust.md --run` → `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=21)`, `sdacha rc=0` (529 с) |
| Сохранение 187 | rc0 | `red_architecture_process_187.sh --repo .` → `CELLS=161 STABS=0 FAILURES=0` (344 с) |
| Сохранение 226 | rc0 | `red_arch_door_profile_key_226.sh --repo .` → `KLETKI 954 STABY 61 SVJAZI 79`, затем `KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0` |
| `gen_ci_steps.sh --check` | rc0 | вывод пустой, `genci rc=0` |
| Контракт | не тронут | `git rev-parse 'frozen/contracts/256/1^{commit}'` = cd681ed6f55328ba573a8e61d8413c2235b458c7, предок OBJECT. `git diff --stat cd681ed6f 2f02e02e1 -- contracts/256-door-187a-approval-trust.md` пуст |
| Область правки | соблюдена | `git diff --name-only 3d764e652 2f02e02e1`: `scripts/check_architecture_contract.sh` и 6 файлов `fixtures/workshop_project/approval_trust_256/` (SDACHA.md, build.py, evidence.json, evidence.txt, probe.py, source.json). 3d764e652 — предок OBJECT. Зоны из живого `git show frozen/contracts/256/1^{commit}:contracts/256-…` (строки 72–73): `ЗОНА architect: contracts/256-… fixtures/workshop_project/approval_trust_256/`, `ЗОНА implementer: scripts/check_architecture_contract.sh`. В дельте production менял только implementer (f18630ff3), fixtures — только architect |
| `.review/` по 256 на OBJECT | открытых нет | `ls .review \| grep 256` → `2026-12-14-2561.md`, `2026-12-14-2562.md` (оба done, вызов 3). `2026-12-15-2563.md` в дереве OBJECT нет, он только на ветке вызова 3; Б1 в нём закрыт по существу (см. выше). Новый файл `.review/2026-12-15-2564.md` — status: ready, совет С7 |

## Находки этого вызова

| ID | Класс | Место | Суть |
|---|---|---|---|
| С7 | совет, production, вне дельты | `scripts/check_architecture_contract.sh:304` (результат `$(arch187_abs_dir …)` в `:347`, `:788`, `:1606`) | Каталог `$'trail\n'` канонизируется в `<W>/trail`: подстановка `$(…)` срезает хвостовой `\n`. Отказ дальше закрытый, если `trail` не существует. Все формы ведут себя одинаково, И1 не нарушен. Для `--repo` на main то же поведение. Простая форма — маркер после `pwd -P`. Не блок |

Б1 вызова 3 — закрыт. С6 и В5 вызова 3 — без изменений, остаются открытыми (совет и ОСТАТОК теста).

## Остатки с ловцами (192)

- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.1 (компрометация Git/Node/PATH/кода pin, доверенный lock) — не укусил. Дельта меняет только разбор относительного значения корня (`./`-префикс).
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.2 (ложь издателя, семантика модели) — не укусил: канал доверия дельта не трогает.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.3 (вредоносный субъект, знающий fixture; same-uid TOCTOU) — не укусил. Префикс `./` разрешается от cwd двери так же, как раньше разрешался относительный путь, и новых окон гонки нет.
- ОСТАТОК: С4 (CDPATH отдельной клеткой не закреплён; ловец reviewer) — не укусил. Своя проба: при `CDPATH=<W>/child` вход `sub` → rc1. С `./`-префиксом CDPATH к относительному операнду не применяется в принципе.
- ОСТАТОК: С6 (`--repo` теряет путь в тексте отказа; ловец reviewer) — не укусил новым образом. `minus.py`: `repo=missing` → rc2, причина своя, путь пустой. Старое поведение.
- ОСТАТОК: В5/С5 (нет предиката «stderr содержит root»; очередь architect) — не укусил. `minus.py` `ROOT_IN_STDERR=True` во всех 7 dependency-отказах.
- ОСТАТОК: К-10 (cleanup до check на source-hash; ловец architect) — дельта cleanup не трогает.

## Проводка, сложность, сверки

ПРОВОДКА: guard — `scripts/check_architecture_contract.sh`, барьер самого предмета. Каналы прежние, дельта их не меняет.

Паразитная сложность (050):
- Строка `case` в `arch187_abs_dir` (production). (1) И1 и И2: значение `-` — не специальный случай, исторический pin сохраняет исход. (2) Состояния нет: локальная `dir`, отказ — rc `cd`. (3) 1 файл, число файлов на правку не выросло. (4) Интерфейс не изменился, функция стала глубже без новых аргументов. (5) Потребители — три вызова функции. Логику самой строки в дереве нигде не повторяет: в модели семьи стоит своя, отличная форма `/.`. ESSENTIAL.
- Клетки `minus-*` (5 exact + 5 dotted, одна семья) и `evaluate_minus`. (1) Закрывающее свойство Б1: значение ровно `-` в ENV, lock, legacy и `--repo`, с OLDPWD-decoy и без. (2) Временный мир под TMPDIR, decoy задан явно, `OLDPWD_CONTROL` печатается. (3) probe/build/source.json, как у прежних клеток. (4) Каталог 41→51, стабы 16→19 — по классу Б1. (5) Потребители — `B --repo/--model/--stabs` и CI-шаг семьи. ESSENTIAL.
- 3 стаба `minus-*-oldpwd` в `build.LINKS`/`build.model`. (1) Красная мутация к каждой новой клетке. (2) Мутация reference-модели, видна в аргументах `--stabs`. (3) build.py. (4) Отдельный набор `mutation not in {…}` вместо общей ветки. Немного неровно, но мелко, совет не нужен. (5) Потребитель — `B --stabs`. ESSENTIAL.

СВЕРКА-СТАНДАРТОВ: н/п — AGENTS.md станции не объявляет docs/ARCHITECTURE.md / docs/CODING-STANDARDS.md (как в vyzov2 и vyzov3).
СВЕРКА-АРХИТЕКТУРЫ: в контракте `АРХИТЕКТУРА: н/п` (станционная дверь). Размещение — одна строка в одном production-файле зоны implementer. Новых зависимостей нет. Писатели, операции и `bindings.json` н/п. Долг не расширен. Diff модели нет, L2/L3 не затронуты.
sourceCanon не объявлен (996 н/п).

## NOT_RUN

- Сеть: CI, PR и origin не проверял, push не делал.
- Продуктовые репозитории и живой `merge_architecture_pr.sh` не запускал: в дельте они не менялись.
- `B --pinned <kit24>` на настоящей модели не запускал. Закрытие Б1 доказано на синтетических мирах, а real-pin прогон в этот повтор не входил. Adversary вызов 5 сообщает rc0 `REAL_PIN … ARCH_187A_OK` — это его мера, не моя.
- Строка `verify rc=` из обёртки не попала в захват фонового вывода. Rc 0 выведен из `AUTHOR_FAILURES []` и кода `verify.py:125,129`, а не наблюдён напрямую.
