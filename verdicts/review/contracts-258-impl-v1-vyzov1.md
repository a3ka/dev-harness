FAIL
OBJECT=2b13066291e7f77cb7940d0f9e5966d249690555
СУД: repo=dev-harness; предмет=258; фаза=реализация v1; роль=reviewer; вызов=1; сессия=Reviewer258a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=2b13066291e7f77cb7940d0f9e5966d249690555; предыдущий=нет

## Решение

FAIL. Два блока в production, оба воспроизведены настоящими дверями на синтетических Git-мирах штатной батареи. Находки с чекбоксами — в `.review/2026-12-16-2581.md` (status: ready). Там же место, наблюдение и закрывающее свойство по каждой.

- **Б1 (И1, И9(а))**: объявление `КЛАСС РИСКА: быстрый` внутри fenced-блока по CommonMark, внутри прозаической строки или внутри цитаты классифицируется как `fast`. `done_contract.sh` ставит аннотированный `done/contracts/777/1` на H, `make_task.sh` выдаёт карточный допуск с манифестом `fast-track`. Модель имеет тот же дефект, поэтому зелёная батарея 188/188 этих входов не различает. Класс тот же, что у блока adversary вызова 1 (смешанные fence): исправление 8d6852345 закрыло один вектор этого класса, но не сам класс.
- **Б2 (И2, И5, И6)**: при `GIT_LITERAL_PATHSPECS=1` в окружении шов области отвечает rc0 на изменение защищённого пути, а `done_contract.sh` ставит fast-тег. Это доказано на `scope-protected` и `done-protected`.

Модель-план: `config/agent_models.json` → reviewer → тир `audit` → `@opus` → anthropic/claude-opus-5-5. Модель-факт: `bash scripts/models_actual.sh --tsv --bind --session Reviewer258a` rc0, две строки `reviewer	anthropic/claude-opus-5-5	allowed	Reviewer258a	2b13066291e7f77cb7940d0f9e5966d249690555`.

Окружение. Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/td193ad72e/m`, ветка `wip/258/reviewer`, `git rev-parse HEAD` = OBJECT. Все прогоны шли последовательно. Переменные: `TMPDIR=/tmp/tmp.DuxVqFUy8x` (системный `mktemp -d`, вне /home/harness), `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`, `SDACHA_TIMEOUT_SEK=1800`, `SDACHA_BUDZHET_SEK=3500`. Перед каждым блоком прогонов `git status --short` был пуст. После `verify.py --after` изменённые `evidence.json` и `evidence.txt` восстановлены через `git checkout --`, затем `git status --short` снова пуст.

## Область правки

`git log --format='%h %an|%cn %s' origin/main..OBJECT`: 15 коммитов, у каждого автор равен коммитеру. `git diff --stat origin/main..OBJECT`: 26 файлов, +2395/−633. Пофайловое соответствие зонам из `git log --name-only` сверено вручную с ЗОНА-строками frozen 258/1:

| Автор | Коммиты | Пути | Зона |
|---|---|---|---|
| implementer | 4db35cd14, 55242cc74, 8818810fb, b3332de5d, dcf04d1cf, 03ffba54c, d83c17a75, 496f6b790, 8d6852345 | `scripts/{lib_fast_track.py, check_fast_track_scope.sh, fast_track.schema.json (добавлен в 4db35cd14, удалён в 8818810fb — в итоговом diff отсутствует), done_contract.sh, make_task.sh, spawn_agent.sh, zamok_predmeta.sh}` | соблюдена; fixtures не трогал |
| architect | 8deb060db, e6b98c54a, 2b1306629 | только `fixtures/workshop_project/fast_track_258/` (12 файлов) | соблюдена; scripts/ не трогал |
| orchestrator | e2ea37095 | `AGENTS.md`, `roles/orchestrator.md`, `roles/reviewer.md`; в теле три строки `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:` (по одной на файл) | соблюдена |
| orchestrator | f5ca88e74 | `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv` | соблюдена |
| orchestrator | 135798746 | `.omp/agents/orchestrator.md`, `.omp/agents/reviewer.md` | производный артефакт норм: `node scripts/gen-harness.ts --check` rc0 «харнес соответствует roles/ (13 ролей)»; дельта .omp — те же абзацы норм плюс штатная «Норма-строка (ПРОВОДКА …)» |

Контракт не тронут: `git diff --stat 'frozen/contracts/258/1^{commit}' HEAD -- contracts/ registry/ config/` показывает только `contracts/257-stend-agent.md`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv` и `registry/contracts.tsv` из main (257). `contracts/258-fast-track.md` не меняется. Реестр id, `config/`, frozen-теги и `registry/plan.tsv` в 258-диффе отсутствуют.

## Сырой вывод (собственные прогоны на OBJECT)

B = `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh`.

| Команда | rc | Вывод (существенное) |
|---|---|---|
| `B --repo .` | 0 | `CELLS 188 FAILURES 0` (224 с) |
| `B --model` | 0 | `CELLS 188 FAILURES 0` (61 с) |
| `B --stabs` | 0 | последние строки `STAB fence-boolean-make-crlf/… NAMED_RED True HONEST_NEIGHBOR True CONTROL True`, `STAB scope-stderr … REASON SCOPE_OUTPUT`, итог `ZHIVYH 0` (115 с) |
| `B --catalog` | 0 | `CELLS 188 STABS 48` |
| `B --sintaksis` | 0 | вывод пуст |
| `B --compat --repo .` | 0 | `COMPAT_FILES 125`; scoped antiplacebo: done_contract `фикстур: 1 · предъявлено красным: 1` (`case_verdikt_fail.sh`), затем `13/13`, `10/10`, check_zones `42/42` (95 с) |
| `python3 -B …/context.py` | 0 | `FROZEN 444 INTERSECTIONS 464 CELLS 188 STABS 48` |
| `python3 -B …/before_fences.py` | 0 | исторический субъект 135798746 `BEFORE_SUBJECT_RC 1`, `CELLS 188 FAILURES 12`, `BEFORE_RED 12 BEFORE_GREEN 176`; EXPECTED_RED = done/make × {mixed, mixed-crlf, short-close, text-close, tilde-mixed, unclosed-mixed} |
| `python3 -B …/verify.py --after` | 0 | ceilings, context, catalog, sintaksis, model, stabs, production-after, fences-before, hygiene, spec, grammar, threat, precision, sdacha — все `RC 0 EXPECTED 0`; `AST_CELLS 188 RUN_GREEN 188 AST_STABS 48 RUN_CAUGHT 48`; `AUTHOR_FAILURES []` (1070 с) |
| `bash …/hygiene.sh` | 0 | `итог 4/4 классов закрыто` |
| `bash scripts/gen_ci_steps.sh --check` | 0 | вывод пуст |
| `node scripts/gen-harness.ts --check` | 0 | `харнес соответствует roles/ (13 ролей)` |
| `bash scripts/check_provodka.sh . contracts/258-fast-track.md` (полный) | 0 | вывод пуст |
| `bash scripts/check_provodka.sh --grammar . contracts/258-fast-track.md` | 0 | вывод пуст |
| `bash scripts/check_spec_ready.sh . contracts/258-fast-track.md` | 0 | `OK` |
| `bash scripts/check_threat_model.sh . contracts/258-fast-track.md` | 0 | `секция валидна (ЗАЩИЩАЕТ 3 буллет(ов), НЕ ЗАЩИЩАЕТ 5 буллет(ов))` |
| `bash scripts/check_precision_gate.sh . contracts/258-fast-track.md` | 0 | `OK` |
| `bash scripts/check_ceilings.sh .` | 0 | `правила: … AGENTS.md — 33280`, `потолки в порядке` |
| `python3 -B scripts/lib_fast_track.py classify --repo . --card contracts/258-fast-track.md` | 0 | `not-fast`: сам 258 идёт полным путём |

Дубль своей мерой (B2d), отдельной командой, а не повтором прогона: импорт `probe`/`stabs` даёт `len(probe.CELLS)=188`, `len(stabs.LINKS)=48`, fence-клеток 24. Это совпадает с 188/48/24 у adversary и architect. `git diff --name-only | wc` даёт 26 файлов.

## Подгонка проверок под код

Нет. Ожидания клеток — литеральные пары `(rc, причина)` в `probe.CELLS`, `lifecycle.CELLS` и `test_requirement.CELLS`, зафиксированные до вызова субъекта. Выборочно сверены с текстом И1–И10: done-* → FAST_TRACK_PR/SCOPE/CI/REVIEW/CARD/CLASS/TAG_EXISTS, `done-reviews-truncated` → rc2, make-* → «контракт не заморожен», scope-* → rc 0/1/2 с закрытым алфавитом вывода. Клетки fence добавил architect (2b1306629) после фикса implementer (8d6852345). Их краснота на прежнем production показана своим прогоном `before_fences.py` (12 RED ровно ожидаемого набора, 176 GREEN). Оракул модели `FENCE_ORACLE` сверяет модель с литеральным ожиданием до субъекта.

Слабость, которая и дала Б1: модель `card_class` повторяет line-based разбор production (`splitlines`, fence без правила backtick в информационной строке, без lazy continuation цитаты). Поэтому независимой меры CommonMark у батареи нет. Это не подгонка, а общий пробел модели и кода. Клетки по Б1 обязан поставить architect.

Остаток adversary вызова 2 (мутант `{0,3}` → `*`) оценён как О1. Production `{0,3}` верен по CommonMark. Ложный `fast` даёт только регрессия закрывающего разделителя: строка с 4+ пробелами закрыла бы fence (вход adversary: «```», «    ```», класс, «```»). Сейчас ущерба нет, это недостаточность теста. По judges.policy.testFinding=residual это ОСТАТОК в очередь architect, не блок. Ловец — architect и reviewer при правке fence-разбора; клетку стоит добавить в ту же правку, что и Б1.

## Корректность production (чтение `git diff origin/main..OBJECT -- scripts/`)

- `fast_done`: H фиксируется один раз (`resolve HEAD`), карточка читается на H, рабочий блоб сверяется с committed. Порядок дальше такой. Класс, форма И4 и номер, затем `done/1` (если тег есть — `FAST_TRACK_TAG_EXISTS`). Поиск PR (`commits/H/pulls`, ровно один merged, head.sha=H, base.ref=main, обе стороны — canonical repo), затем detail `pulls/N` с `merged is True` и тем же base.sha. Scope(B,H): rc2 даёт rc2, rc1 даёт `FAST_TRACK_SCOPE`. Затем H ⊂ `refs/remotes/origin/main`, нога R-1018 (`required_test`), `check_ci_gate.sh R H`, повторный опрос check-runs (каждый head_sha=H). Затем reviews: меньше 100 записей, уникальные id, последнее решающее состояние по логину, APPROVED на H не от автора, ни одного CHANGES_REQUESTED. Тег `git tag -a` на sha H ставится только после всех фактов, промежуточных записей нет. Требования И5 соблюдены — при честной классификации (см. Б1).
- `check_fast_track_scope.sh` и `scope()`: только чтение (`snapshot` батареи с `.git` это подтверждает), rc-карта 0/1/2, NUL-имена, `--no-renames` (rename = delete+add), профиль — regular blob на обоих коммитах со строгим JSON и без повторов ключей, BUILTIN AGENTS.md/ROADMAP.md/roles/**/harness.project.json. Symlink и gitlink: защищённое имя даёт rc1, иначе rc2. Дыра — Б2 (окружение pathspec).
- Ранняя ветка `make_task.sh`: открывается только для `implementer` без frozen. HEAD фиксируется один раз, ветка — main или `wip/NNN/<роль из прежнего алфавита>`, base=origin/main, ровно одна карточка, `admit` (класс, форма, рисковый смысл, scope), committed блоб равен рабочему. Манифест — строка `card<TAB>…<TAB>mandatory<TAB>fast-track:<blob>:<B>:<H>:<ветка>`. Прочие роли и frozen-ветка не изменены.
- `spawn_agent.sh`: `_ft_spawn_admit` вызывается внутри `i15_gate` напрямую, не в subshell, поэтому `_ft_spawn_head` сохраняется. Манифест без строки card даёт прежний путь от main. Строка card сверяется заново: tip исходной ветки равен H, блоб равен sha, повторный `admit`. Ветка ставится на H.
- `zamok_predmeta.sh`: `subject-admit` идёт для каждого item. Если подходящих по виду карточек нет — `NOT_FAST`, прежний путь. При `FAST` предмет получает `kr=bystryj` и участвует в общем 3/3/3 учёте. Сбой даёт именованный отказ `FAST_TRACK_CARD`.
- Quoting и пути с пробелами: переменные в кавычках, вывод наружу — whitelist (`emit` по коду причины). Неперехваченное исключение даёт `NOT_DETERMINED: input` без трассировки. Советы С2–С6 — в `.review`.

## Предмет-сверка (норма roles/reviewer.md §Предмет-сверка, внесена этим предметом)

- Текст норм дословный. Каждое значение `norms.json` входит ровно 1 раз в целевой файл и ровно 1 раз в блок «ТЕКСТ НОРМ» контракта (собственная проба: `in_contract True, in_file True, count 1` для всех трёх). Предшествующие заголовки: `## Порядок судей и класс риска …` (orchestrator) и `## Предмет-сверка (FAST-TRACK, контракт 258)` (reviewer). AGENTS.md — норма стоит сразу после п.5 «Суд реализации» раздела «Воркфлоу майлстоуна» (раскладка — С5).
- Маршрут R-1018 в roles/orchestrator.md — таблица ровно из пяти шагов, architect/critic/freeze упомянуты только в шаге 1 как исключённые. Клетка `route-five-steps` в `B --repo .` зелёная.
- Реализация против §Предмет («лёгкая поставка закрывается по scope + CI + reviewer одного PR/HEAD без frozen; защищённая или неопределённая область не открывает shortcut»). Б2 нарушает вторую половину обещания: защищённая область открывает shortcut. Б1 нарушает «класс из самостоятельной декларации, не прозы»: слово в fence, прозе или цитате открывает shortcut. Зелёная батарея предмет здесь не заменяет: оба дефекта лежат вне её входов.
- Модель угроз, ЗАЩИЩАЕТ. п.1 «от занижения класса через слова карточки … fail-closed» — нарушен (Б1, Б2), красных клеток на эти векторы нет. п.2 «от закрытия без CI либо независимого accept своего PR/HEAD» — клетки есть по каждой ноге отдельно, зелёные. п.3 «от утраты полного маршрута» — `--compat` rc0, 125 файлов, scoped antiplacebo по done_contract/charter/frozen/zones; совет С6.
- НЕ ЗАЩИЩАЕТ — ловцы не выросли: adversary и CI новых обязанностей не получили, reviewer остаётся содержательным ловцом п.1, п.4 и п.5.

## Остатки с ловцами (192)

- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.1 (неполнота product protectedPaths, новая рисковая семантика в безопасном файле; ловец reviewer) — не укусил. Продуктовых файлов в дельте нет.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.2 (скомпрометированные Git/PATH/харнесс/GitHub, same-uid TOCTOU) — не укусил. PATH-интерпретатор — совет С2. Б2 к этому пункту не относится: штатная переменная Git не является компрометацией.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.3 (релиз harness-stable, реальное E2E-окружение; ловец consultant/продуктовый reviewer) — не укусил, вне дельты.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.4 (подлинность карточки, скрытый рисковый смысл; ловец reviewer) — укусил на краю: HTML-блок прячет объявление (С1, совет). Явная декларация в fence, прозе или цитате обязана отказываться по И1 — это Б1, а не остаток.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.5 (пустышка-тест; ловец reviewer) — не укусил, продуктового теста в дельте нет.
- ОСТАТОК adversary вызов 1 (stderr-мутант `resolve`) — закрыт клеткой `scope-absolute-ref` с закрытым алфавитом: стаб `scope-stderr` в `--stabs` NAMED_RED True.
- ОСТАТОК adversary вызов 2 (3 пробела fence) — О1, очередь architect.

## Проводка, сложность, сверки

ПРОВОДКА: пять guard-строк (`check_fast_track_scope.sh`, `done_contract.sh`, `make_task.sh`, `spawn_agent.sh`, `zamok_predmeta.sh`). Все — двери самого предмета, каждая вызывает `lib_fast_track.py` в своей ветке. Четыре role-строки дословно стоят в roles/orchestrator.md и roles/reviewer.md. Поведенческие нормы идут role-каналом. Полный `check_provodka.sh` rc0. CI-шаг `check:fast-track-258-family-selftest` зовёт B (--repo, --model, --stabs, --catalog, --sintaksis), context.py и guard шва с ожиданием rc2. Сверка: `( bash scripts/check_fast_track_scope.sh --repo . --base HEAD --head HEAD; [ $? -eq 2 ] )` — профиль станции без protectedPaths даёт rc2, это ожидаемо и честно.

Паразитная сложность (050):
- `scripts/lib_fast_track.py` (новый, 905 строк). (1) И1–И5, И9, И10б. (2) Состояния нет, всё видно в аргументах и rc. Единственная запись — тег. (3) Один файл на четыре двери и шов, число файлов на правку свойства уменьшилось. (4) Семь подкоманд с общей rc-картой 0/1/2 против большой работы за ними — модуль глубокий. (5) Потребители — пять guard-дверей. ESSENTIAL. Исключение — `PROTECTED_PATHS_SCHEMA` с самописным `schema_error`: это ACCIDENTAL-совет С7 (фрагмент `:53-195`; отсутствующее свойство — нет; более простая форма — прямые проверки или jsonschema из ПРЕДПОСЫЛОК), не блок.
- `scripts/check_fast_track_scope.sh` (новый, 62 строки). (1) CLI И2. (2) Состояния нет. (3) 1 файл. (4) Тонкая обёртка — это интерфейс, обещанный контрактом. (5) Потребитель — CI-шаг. ESSENTIAL.
- Ранние ветки done/make/spawn/zamok. (1) И5 и И9(а–в). (2) Явное состояние: строка манифеста и `kr=bystryj`. (3) По одному блоку на дверь. (4) CLI дверей не изменён. (5) Клетки make-*, spawn-*, lock-*, flow-fast и done-*. ESSENTIAL.
- Семья fixtures (fences.py, before_fences.py, source.json и другие) — одним артефактом. (1) И7 и красное до правки. (2) Миры только в TMPDIR. (3) Только каталог семьи. (5) B и CI-шаг. ESSENTIAL.
- CI-шаг и строка ci-zamery. (1) Приёмочный критерий «проводка CI orchestrator». ESSENTIAL.

СВЕРКА-СТАНДАРТОВ: н/п. AGENTS.md станции не объявляет `docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` (`grep -n 'CODING-STANDARDS\|ARCHITECTURE.md' AGENTS.md` пуст).
СВЕРКА-АРХИТЕКТУРЫ: в контракте `АРХИТЕКТУРА: н/п` (станционный маршрут). Размещение: production только в scripts/ зоны implementer. Новых зависимостей нет: PyYAML уже используется в `scripts/check_canon_fragment.py` и `scripts/ci_preflight.sh`. Писатели — единственный writer тега `fast_done`. Операции, `bindings.json` — н/п. Долг не расширен. Diff модели архитектуры нет, L2/L3 не затронуты, `finding new` не требуется.
sourceCanon не объявлен (996 н/п).

## NOT_RUN

- Живой GitHub API (PR #1803, reviews, check-runs, Actions runs/jobs) не опрашивал. CI run 49699186192 — со слов задания, мной не наблюдался. Форма полей `path` и `name` у workflow run в живом API (`execution_witness`) не сверена; при расхождении отказ закрытый.
- Продуктовые репозитории (Complior-back/mob/agent) и их harness.project.json не открывал. Релиз harness-stable — вне суда.
- `zamok_predmeta.sh --sudit` на живом состоянии не запускал, только в батарейных мирах через `B --repo .` (lock-*, flow-fast).
- `check_zones.sh` на всей истории не запускал по заданию: область сверена вручную по `git log --name-only`.
- `check_charter.sh` не запускал. Для e2ea37095 строки `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:` по трём файлам прочитаны в теле коммита.
- Мутанты production для Б1/Б2 не нужны: дефект показан честным production на достижимом входе.
