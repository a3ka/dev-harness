accept
OBJECT=ac9e52e324982e75232c3beb1297fea4df6367b7
СУД: repo=dev-harness; предмет=252; фаза=реализация; роль=reviewer; вызов=1; модель-план=anthropic/claude-opus-5-5; сессия=Reviewer252a; модель-факт=anthropic/claude-opus-5-5; SHA=ac9e52e324982e75232c3beb1297fea4df6367b7; предыдущий=нет
Независимость: production писал implementer (10dcb1b1a, 72203c399), батарею — architect, CI-шаг — orchestrator. Судья — отдельная сессия Reviewer252a, не автор. Адверсарий: Adversary252a FAIL (OBJECT a21f46bef), затем Adversary252b accept (вердикт e1895a991 на этом OBJECT).
Находки: блокирующих нет. Файл `.review/` не завожу: задание требует один вердикт в коммите. Остатки Р-1…Р-2 и советы С-1…С-4 перечислены ниже.

# 252 — дверь L1: закоммиченный critic и независимые акторы. Суд реализации, reviewer, вызов 1

## Итог

Production `scripts/merge_architecture_pr.sh` на OBJECT делает ровно две адресные замены frozen 252/1:

1. Сравнение логина `gh api user` с автором PR заменено попарным неравенством трёх session-id. Каждая сессия сверяется по настоящей трассе `models_actual --tsv --bind`.
2. GitHub-review APPROVED заменён закоммиченным critic accept. Его blob 100644 читается `git show SHA40:PATH` из `--evidence-ref`, который обязан быть предком HEAD и `refs/remotes/origin/main` харнесса самой двери. Затем вызывается настоящий `check_sud_model`.

Шаги 1 и 4–7 по тексту совпадают с main f1dab5d22. Единственная правка там — `call()`: отсутствующий инструмент теперь даёт rc 2 вместо traceback. Это усиление, не ослабление.

Старый маршрут удалён целиком: `ARCH_CRITIC_LOGINS`, `gh api user`, `pulls/…/reviews`, `AUTHOR_IS_MERGER`. Потребители мигрированы.

Мутации production по всем четырём адресам задания краснят клетки `B --repo`. Регресс 186 зелёный. CI-шаг соответствует «Правилу подключения».

## Среда

- Копия (pwd): `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t54fbf3acf/m`.
- `git switch -C wip/252/reviewer ac9e52e324982e75232c3beb1297fea4df6367b7` → rc 0. `git rev-parse HEAD` = OBJECT.
- Все прогоны шли соло, последовательно, в `env -i PATH="$PATH" HOME=<pwd>/tmp/h TMPDIR=<pwd>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.
- Мутанты и одноразовые скрипты лежат в `<pwd>/.git/scratch-rev252/` (mutate.py, stabs186_removed.py, nogit.py). Отслеживаемое дерево не трогалось: `git status --short | wc -l` → 0 после всех прогонов.

## Таблица проверок 1–6

| № | Проверка | Команда / мера | rc | Сырой вывод (ключевое) |
|---|---|---|---|---|
| 1 | Область | `git diff --name-only f1dab5d22 ac9e52e32` | 0 | 16 путей: `.github/workflows/ci.yml`, `.omp/agents/orchestrator.md`, `fixtures/workshop_project/architecture_actors_252/{SDACHA.md,build.py,evidence.json,evidence.txt,evidence_model.py,probe.py,red_actors_252_context.py,source.json,verify.py}`, `fixtures/workshop_project/architecture_steward_186/door_probe.py`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`, `roles/orchestrator.md`, `scripts/merge_architecture_pr.sh`. Все ⊆ ЗОНА frozen 252/1 |
| 1 | Автор ↔ зона | `git log --format='%h %an\|%cn %s' --name-only f1dab5d22..ac9e52e32` | 0 | 10dcb1b1a implementer: door, door_probe, roles/orchestrator, .omp/orchestrator. 2231fc3e6 architect: SDACHA. a21f46bef orchestrator: ci.yml, ci-steps, ci-zamery. a1793e5fe architect: 9 файлов батареи 252. 72203c399 implementer: door, door_probe. ac9e52e32 architect: SDACHA. Чужих путей нет |
| 1 | Frozen-тексты | `git diff --quiet 'frozen/contracts/252/1^{commit}' ac9e52e32 -- contracts/252-architecture-actors.md forks/252-frozen186-actors.md` | 0 | `contracts/`, `plans/`, `contracts/186-*` в диффе отсутствуют |
| 2 | Дверь против main | `git show f1dab5d22:scripts/merge_architecture_pr.sh \| diff -u - scripts/merge_architecture_pr.sh` | 1 (есть дифф) | Ханки только в шапке, usage/арности, `git_env`, `call()`, перенос `assigned_critic_model` (байт в байт), блоке шагов 2–3. Ханк :291 — одно слово в комментарии. Код шагов 1, 4–7 (`runs…gh pr merge`) идентичен |
| 2 | Старый маршрут | grep `api', 'user'\|pulls/.*reviews\|APPROVED\|CRITIC_LOGINS\|AUTHOR_IS_MERGER` по scripts/roles/.omp/agents/door_probe | — | В двери 0. В door_probe — только fake-gh, который на `api user`/`reviews` выходит с кодом 43 («регресс к старой двери») |
| 2 | Потребители | grep `merge_architecture_pr\|ARCH_CRITIC_LOGINS` вне contracts/verdicts/frozen/plans | — | Новая грамматика: roles/orchestrator.md:457 и .omp/agents/orchestrator.md:460. Без арности: architecture-steward.md:54/57 и строка :465/468. Исторические pinned-копии фикстур чужих семей (192/234/245/181/241/242/244) и HANDOFF — история, не потребители. `config/agent_models.json:64` (поле why) упоминает дверь прозой, вне зоны implementer; см. С-4 |
| 3 | Мутации production | `B --repo .git/scratch-rev252/mut/<m>`; каждый мутант до запуска прошёл `ast.parse` встроенного Python и `bash -n` (печать `AST_OK BASH_N_OK`) | см. ниже | см. §3 |
| 4 | Сырой вывод | см. §4 | все 0 | см. §4 |
| 5 | CI-шаг | `registry/ci-steps.tsv:312`; `registry/ci-zamery.tsv:113`; `bash scripts/gen_ci_steps.sh --check`; `bash scripts/check_ci_weights.sh` | 0 / 0 | Шаг: `gen_ci_steps --check && … B --repo . && B --model && B --stabs && B --catalog && B --sintaksis && python3 -B …/red_actors_252_context.py`. Это ровно список «Правила подключения». Замер `check:architecture-actors-252-family-selftest 120 82 0`. `ok: веса по замеру: 166 ключей`. Загрузка shellcheck curl'ом — та же конвенция, что у шагов 248/249/250 (ci-steps:307–309). Ручных правок ci.yml нет: `--check` rc 0 |
| 6 | Main-дельта | `git diff --stat f1dab5d22 ea1d6ecd8`; `git diff --name-only f1dab5d22 ea1d6ecd8 -- <16 путей ветки + models_actual.sh check_sud_model.sh roles.ts config/agent_models.json contracts/252 forks/252>` | 0 | Дельта: `ROADMAP.md`, `registry/plan.tsv` (+2). Пересечение с ветвью и зависимостями двери пусто. f1dab5d22 — предок ea1d6ecd8. Код-файлы от дельты не зависят |

## 3. Подгонка проверок под код — мутации production

Мутанты строит `.git/scratch-rev252/mutate.py`. Каждый — одна замена с проверкой уникальности якоря, затем `ast.parse` heredoc-Python и `bash -n`. Субъект кладётся в `mut/<m>/scripts/merge_architecture_pr.sh`, после чего запускается `B --repo mut/<m>`.

| Мутант (адрес) | Замена | `B --repo` | Красные клетки |
|---|---|---|---|
| m1 акторы ослаблены | `len({a,c,m}) != 3` → `a == c == m` | rc 1, FAILURES 3 | critic-is-author, merger-is-author, merger-is-critic (дают `ACTOR_TRACE_MISMATCH` вместо `ACTORS_NOT_INDEPENDENT`) |
| m1b акторы сняты | → `if False:` | rc 1, FAILURES 3 | те же 3 |
| m2 нет предка origin/main | `('HEAD', 'refs/remotes/origin/main')` → `('HEAD',)` | rc 1, FAILURES 1 | unreachable-ref (rc 0, СЛИТО) |
| m2b нет предка HEAD | → `('refs/remotes/origin/main',)` | rc 1, FAILURES 1 | not-in-head (rc 0, СЛИТО) |
| m3 нет сверки OBJECT | `if evidence_object != sha:` → `if False:` | rc 1, FAILURES 1 | other-head (rc 0, СЛИТО) |
| m3b object трассы критика | `sha if critic else row[4]` → `row[4]` | rc 1, FAILURES 1 | trace-other-head (`CRITIC_TRACE_REJECTED` вместо `ACTOR_TRACE_MISMATCH`) |
| m4 нет проверки 100644 | `if not entry or entry[0] != '100644':` → `if False:` | rc 1, FAILURES 2 | verdict-symlink, verdict-executable (rc 0, СЛИТО) |
| m5 strip модели | `!= critic_model` → `.strip() != critic_model` | rc 1, FAILURES 1 | model-padding (rc 0) |
| m6 нет привязки REPOSITORY/PR/AUTHOR | → `if False:` | rc 1, FAILURES 2 | wrong-author-binding, wrong-pr-binding (rc 0) |
| m7 отказ check_sud_model снят | `if gate.returncode: refuse(...)` → `if False:` | **rc 0, FAILURES 0** | — (живой, см. Р-2) |
| m8 вердикт из рабочего дерева | `git_evidence('show', …)` → `(harness / verdict).read_text()` | rc 1, FAILURES 5 | worktree-shadow, verdict-invalid-utf8, verdict-symlink, no-verdict, worktree-repair |
| m9 нет `--paginate` | `['api', '--paginate',` → `['api',` | rc 1, FAILURES 1 | ci-page-two-red (rc 0); 186 `--repo`: `paginated_red_run KRASNO rc=0` |
| m10 нет app.slug | `if any(app_slug(run) != …)` → `if False:` | rc 1, FAILURES 1 | architecture-foreign-app (rc 0); 186 `--repo`: `foreign_architecture_app KRASNO rc=0` |
| m11 тихий fallback на zai/glm-5.3 | `refuse('CRITIC_MODEL_UNRESOLVED')` → `critic_model = 'zai/glm-5.3'` | rc 1, FAILURES 1 | registry-unresolved (`CRITIC_MODEL_MISMATCH`). 186 `--repo`: 6× `registry_* KRASNO rc=2`, 2× `alias_cycle_* KRASNO rc=1` |

Все четыре мутации из задания краснят ≥ 1 клетку. Это ослабление неравенства акторов (m1/m1b), снятие предка origin/main (m2), снятие сверки OBJECT (m3) и снятие 100644 (m4). Клетки не подогнаны под production: каждая привязанная ветвь production наблюдаема на своём входе.

Красноту при m1/m1b производит сам оракул клетки. Он ждёт буквально `ACTORS_NOT_INDEPENDENT`, а `ACTOR_TRACE_MISMATCH` «по соседству» поимкой не засчитывает.

**К-08 в `door_probe.py` (72203c399): честное различение, не подгонка.**
- Мутант компилируется до исполнения: door_probe.py:1124 `compile(original, 'control.py', 'exec')`, иначе `BROKEN`.
- Поимкой считается только предметный исход, отличный от честного контроля, при rc ≠ 2 (:1129–1138).
- `stub_silent_glm_fallback` с `zai/glm-4.6`: `caught: rc=1 output=CRITIC_MODEL_MISMATCH` против честного `CRITIC_MODEL_UNRESOLVED`.
- Свой контрпример — тот же стаб с исходной строкой `zai/glm-5.3` (`.git/scratch-rev252/stabs186_removed.py`): `ZHIV: rc=2 DOOR_INFRA_ERROR: check_sud_model unavailable`. В мире `registry_missing` реестра нет, и настоящий гейт отказывает инфраструктурно. По правилу «rc 2 — не поимка» этот вариант стаба не различим.
- Однако тот же дефект в production (m11) клетки ловят. 186 `--repo` даёт `registry_* KRASNO rc=2` (ожидание rc 1 `CRITIC_MODEL_UNRESOLVED`), 252 — `registry-unresolved RED`.
- Вывод: выбор 4.6 меняет только мутант контроля, чтобы его исход был предметным. Оракул клетки (`registry_missing → (1, CRITIC_MODEL_UNRESOLVED)`) не тронут. Реалистичный вариант дефекта в субъекте пойман.
- `stub_nfkc`: компилируется, `caught: rc=0` на `accept_fact_fullwidth` (fullwidth-факт слит мутантом, честный отказ `CRITIC_MODEL_MISMATCH`). Предметно.

## 4. Сырой вывод (каждая команда один раз; B = `bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh`)

| Команда | rc | Вывод |
|---|---|---|
| `B --repo .` | 0 | `CELLS 70 STABS 0 FAILURES 0`; 14 позитивов `СЛИТО`, отказы — каждый своей причиной; `gh-missing` rc 2 `DOOR_INFRA_ERROR: executable unavailable: gh`; 37 с |
| `B --repo . --case one-account` | 0 | `CELL one-account OK rc=0 … СЛИТО`, `CELLS 1 STABS 0 FAILURES 0` |
| `B --model` | 0 | `CELLS 70 STABS 0 FAILURES 0` |
| `B --stabs` | 0 | 14× `STAB … NAMED_RED True HONEST_NEIGHBOR True`, `ЖИВЫХ 0`, `CELLS 70 STABS 14 FAILURES 0` |
| `B --legacy` | 0 | `LEGACY EXPECTED_REFUSAL rc=1 AUTHOR_IS_MERGER` |
| `B --catalog` | 0 | 70 строк CELL, 14 LINK, `CELLS 70 STABS 14` |
| `B --sintaksis` | 0 | `SYNTAX 0` |
| `python3 -B fixtures/workshop_project/architecture_actors_252/red_actors_252_context.py` | 0 | `FROZEN 227 SOURCES 154 INTERSECTIONS 397 MISSING 0 EXTRA 0`, `FROZEN186_DOOR_LINE 77` |
| `bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo .` | 0 | Все `186 … ok` (роль, реестр, 81 door-клетка, 5 pin) |
| `… red_architecture_186.sh --model` | 0 | Все `ok` |
| `… red_architecture_186.sh --stabs` | 0 | 34 `186 STAB … caught`, 52 `186 door … caught`, 4 `186 pin … caught`; `ZHIV`/`BROKEN` — 0 |
| `bash scripts/check_ceilings.sh` | 0 | `потолки в порядке` |
| `npm run gen:harness -- --check` | 0 | `харнес соответствует roles/ (13 ролей)` |
| `bash scripts/check_provodka.sh --grammar . contracts/252-architecture-actors.md` | 0 | — |
| `bash scripts/check_provodka.sh . contracts/252-architecture-actors.md` (полный) | 0 | — |
| `bash scripts/check_threat_model.sh . contracts/252-architecture-actors.md` | 0 | `ЗАЩИЩАЕТ 3, НЕ ЗАЩИЩАЕТ 3` |
| `bash scripts/check_spec_ready.sh . contracts/252-architecture-actors.md` | 0 | `OK` |
| `bash scripts/check_sdacha.sh . contracts/252-architecture-actors.md --run` | 0 | `СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=0)` |
| `bash scripts/gen_ci_steps.sh --check` | 0 | — |
| `bash scripts/check_ci_weights.sh` | 0 | `ok: веса по замеру: 166 ключей` |

**Своя мера счёта** (другой командой, не повтором вывода автора):
- Python-импорт `probe`/`build` → `CELLS_KEYS 70 LINKS 14 POS 14`.
- Подсчёт строк вывода: CELL каталога 70, STAB 14.
- 186 door-стабы: `len(MUTATIONS)` = 52, строк `caught` 52.

Сверка door_probe с main (exec обоих модулей в памяти):
- CASES 75 → 81. Удалённых клеток 0. Добавлены plan_foreign, steward_author, trace_author_denied, unreachable_ref, worktree_only, worktree_repair.
- У 26 клеток сменилась ожидаемая причина. Все — перенос review/identity на новые причины: `NO_CRITIC_ACCEPT_ON_HEAD` → `CRITIC_MODEL_MISMATCH`/`CRITIC_VERDICT_INVALID`/`VERDICT_OBJECT_MISMATCH`, `AUTHOR_IS_MERGER` → `ACTORS_NOT_INDEPENDENT`, `author_casefold` (1) → (0).
- MUTATIONS 58 → 52. Удалено 10, добавлено 4. См. Р-1.

## Находки

### БЛОК
Нет. Выхода за зону нет. Ослабления шагов 1, 4–7 нет. Остатка старого маршрута нет. Красного регресса 186 нет. Проводка CI верна. Каждая мутация production по адресам задания краснит клетку.

### ОСТАТОК (testFinding=residual: замечание только к тесту при честном production — не FAIL)

- **Р-1** (implementer-зона door_probe.py; в очередь architect). Коммит 10dcb1b1a удалил из `MUTATIONS` два стаба шага 4, которые 252 не заменяет: `skip_ci_app` (→ `foreign_architecture_app`) и `skip_ci_pages` (→ `paginated_red_run`). Их якоря в новом контроле остались (count 1 каждый).
  - Воспроизведение: `.git/scratch-rev252/stabs186_removed.py` вернул оба определения байт в байт из f1dab5d22 и прогнал `--stabs` на новом контроле → `186 door skip_ci_app caught: rc=0`, `186 door skip_ci_pages caught: rc=0`.
  - Различение не потеряно. Обе клетки остались в CASES и ловят production-мутанты m9/m10 в обеих батареях (§3).
  - Удалено только красное предъявление. Это противоречит строке SDACHA 252 «Ни замена transport, ни арность нового CLI не разрешают удалить старые сценарии без переноса их исходного различения». Остальные 8 удалённых стабов (skip_login_*, skip_accept_case/first/space, skip_review_state) относятся к заменённой семантике identity/review.
  - Предложение: вернуть два стаба дословно. Оба сейчас пойманы.
- **Р-2** (architect, батарея 252). У И3 «отказ реального model gate → CRITIC_TRACE_REJECTED» нет клетки. Мутант m7 (снят отказ по rc `check_sud_model`) живёт: `B --repo` rc 0, 70/0.
  - Причина: построчная сверка трассы в двери (role/model литерально/allowed/session/object) срабатывает раньше. Она перекрывает каждое rc 1-основание `check_sud_model` в verdict-режиме: чужая сессия, чужой объект, модель ≠ назначения (check_sud_model:401–433).
  - На входах батареи мутант эквивалентен. Различающий вход потребовал бы расхождения резолвера назначения двери и резолвера `check_sud_model` при общем реестре. [INFERENCE] такой вход я не строил.
  - Production честен: гейт вызывается (`scripts/merge_architecture_pr.sh:387–398`), а m3b показывает его достижимость (`CRITIC_TRACE_REJECTED`).

### СОВЕТ

- **С-1** (implementer). Отсутствие `git` при живом gh даёт traceback rc 1 без причины в stdout, а не `DOOR_INFRA_ERROR` rc 2. `merge-base`/`show`/`ls-tree` вызываются через `subprocess.run` без перехвата OSError (:286–288, :303–305).
  - Воспроизведение: `.git/scratch-rev252/nogit.py` — честный мир `one-account`, PATH = {bash, python3, readlink, dirname, fake gh, fake npm} → `rc 1 stdout '' … FileNotFoundError: … 'git'`, merges 0.
  - Это нарушает шапку двери («1 — именованный отказ (причина в stdout); 2 — нечем проверить»). Fail-closed сохранён, merge нет.
  - git — обязательная ПРЕДПОСЫЛКА контракта, на станции состояние недостижимо. Поэтому это не блок. Тот же класс, что БЛОК 3 Adv252a (там был gh).
- **С-2** (implementer). Несуществующий PROJECT (`/nonexistent-rev252`, конформные флаги) → rc 2 `DOOR_INFRA_ERROR: executable unavailable: gh`. Код верный (rc 2, merge нет), но имя вводит в заблуждение: это OSError от `cwd`, а не отсутствие gh.
- **С-3** (architect). В SDACHA.md после исправления осталась устаревшая проза:
  - абзац 2: «Временное ожидание --repo rc1 действует до исправления implementer-ом»;
  - §Усиление: «К-08 вне зоны: … Файл не изменён».

  Таблица дверей верна (`Repo-after-implementation … 0 · 0`, check_sdacha зелёный).
- **С-4** (владелец реестра, вне зон 252). `config/agent_models.json:64` (поле `why`) описывает дверь в прошлом состоянии («по умолчанию требует модель-факт … ARCH_CRITIC_MODEL»). Это проза, исполнения не касается.

Наблюдения (не находки):
- Нулевой вызов возвращает usage rc 2, двухаргументный — `EVIDENCE_ARGUMENT_INVALID` rc 1 (свой прогон: `RC0=2`, `RC2ARGS=1`). Нулевая форма сохранена ради существующего шага CI 186 `{ bash scripts/merge_architecture_pr.sh; [ $? -eq 2 ]; }` (ci-steps:311).
- Логин автора PR по-прежнему читается, но только для `author_empty` → rc 2. Это клетка 186, допуска не даёт.

## Остатки контракта (НЕ ЗАЩИЩАЕТ с ловцом reviewer)

- ОСТАТОК: К-16 (подлинность трасс/аттестация AUTHOR_SESSION/принадлежность вызова merger-session — доверенная граница станции) — не укусил.
  - Место: `scripts/merge_architecture_pr.sh:327–328` — AUTHOR_SESSION blob'а сверяется буквально с `--author-session` (`VERDICT_BINDING_MISMATCH`, клетка wrong-author-binding).
  - Место: `:365–398` — трасса каждой сессии берётся только настоящим `models_actual`, роль/allowed/session литерально.
  - Дверь не выводит из OBJECT подлинность процесса и не обещает её в шапке. Подделку JSONL/origin полномочным писателем не испытывал: это вне границы, ловец — аудит START.
- ОСТАТОК: К-16 (нормализаторы/враждебный рантайм) — не укусил по literal-сравнениям.
  - Место: `:354–357` — модель сравнивается `!=` без strip/casefold/NFKC. Мутант m5 (`.strip()`) красен на model-padding.
  - Место: `:286–296, :315–316` — BOM/NUL/невалидный UTF-8 → `CRITIC_VERDICT_INVALID`.
  - Укусил частично: отсутствие `git` даёт traceback rc 1 (С-1), не rc 2.
- ОСТАТОК: К-16 (семантически ошибочный accept, реальные права GitHub) — вне ловца reviewer (независимый суд/ruleset). Не испытывалось.

## Паразитная сложность (050)

- `git_env()`:
  - (1) И2 — доверенный origin/main читается из дерева самой двери, а не из перенаправленного env;
  - (2) состояния нет;
  - (3) 1 файл;
  - (4) интерфейса нет;
  - (5) потребители — каждый git-вызов харнесса. Повторяет приём `check_sud_model.sh` (так и названо в docstring).

  ESSENTIAL.
- Блок грамматики аргументов:
  - (1) §Интерфейс — `EVIDENCE_ARGUMENT_INVALID` до GitHub;
  - (2) состояния нет;
  - (3) арность проверяется дважды: bash `[ "$#" -eq 12 ]` (:86) и Python `len(options) != 10` (:256). Число мест правки того же свойства — 2;
  - (4) интерфейс равен функциональности.

  Bash-проверка ставит отказ арности раньше разрешения реестра. Ни одна строка приёмки этого порядка не требует. Более простая форма — одна проверка в Python. ACCIDENTAL, совет (блок не обоснован: нет строки приёмки, которую простая форма провалит).
- `git_evidence()`:
  - (1) И2 и БЛОК 2 Adv252a — blob из коммита, строгий UTF-8;
  - (2) состояния нет;
  - (3) 1;
  - (5) клетки verdict-*/no-verdict/worktree-*.

  ESSENTIAL.
- Цикл акторов `models_actual` + `check_sud_model`:
  - (1) И1/И3;
  - (2) временный trace.tsv в `TMPDIR`, явный и удаляемый `TemporaryDirectory`;
  - (3) 1 файл;
  - (5) клетки trace-*/ACTORS.

  ESSENTIAL. Избыточность гейта на входах батареи — Р-2.
- `door_probe.py` (+835/−…):
  - (1) правило регресса — перенос мира 186 на новый транспорт;
  - (2) новое состояние — install-копия харнесса с закоммиченным вердиктом и трассами в tmp, явное;
  - (3) правка грамматики двери теперь требует согласованно менять дверь, контроль door_probe и `evidence_model.py` 252 — 3 места вместо 2. Рост задан контрактом (две батареи);
  - (5) шаг CI 186.

  ESSENTIAL. Минус два стаба — Р-1.
- CI-шаг 252:
  - (1) Правило подключения;
  - (3) 3 файла по конвенции 083/114;
  - (5) приёмка.

  ESSENTIAL.

ПРОВОДКА (038): `guard=scripts/merge_architecture_pr.sh` существует. Он подключён двумя шагами CI: 186 (ci-steps:311) и 252 (ci-steps:312). Барьер именно этого предмета — батарея 252 исполняет настоящий CLI двери. ПРОВОДКА-ЭНФОРСМЕНТ честна: роль получила только миграцию синтаксиса существующего вызова 186 (diff roles/orchestrator.md — одна строка :457), новой нормы роли нет.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документ архитектуры и стандарт кода (grep `ARCHITECTURE\.md|CODING-STANDARDS|sourceCanon` → 0 совпадений). Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ:
- Контракт «АРХИТЕКТУРА: н/п».
- Размещение: существующая дверь `scripts/merge_architecture_pr.sh`, второй двери нет.
- Зависимости: существующие `models_actual.sh`/`check_sud_model.sh` (BASE-идентичны: `diff -q` с 1304c788 → SAME), новых библиотек нет.
- Писатели: дверь пишет только временный trace.tsv; в архитектурный checkout до merge — ничего (fingerprint-проверка клеток).
- Операций 188 нет, `bindings.json` нет. Долг не расширен.
- diff модели L0: `tooling/checks/cli.js` в дереве отсутствует, находок L1–L3 не заводил.

Режим проекта / sourceCanon: не объявлены.
Открытые находки владельца: `git grep -l -E 'contracts/252|предмет 252|architecture_actors_252' -- .review` → rc 1 (0 из 286 файлов).

## Не проверено

- Реальный внешний merge и живой PR #32/#1763. Прогон CI-шага на live-раннере GitHub не смотрел.
- Зависание gh (СОВЕТ Adv252b): не повторял.
- Подделка доверенных JSONL/origin/реестра полномочным писателем (вне границы К-16).
- Различающий вход для Р-2: реестр, где резолверы двери и `check_sud_model` расходятся. Не строился.
- Пересборка ветки cherry-pick'ом на актуальный main: судил OBJECT, не будущий носитель. Независимость код-файлов от main-дельты проверена (п.6).
- `pre_critic`/`pre_judge setup` по OBJECT не запускал: задание этого не требует.

## Модельный след

```
$ bash scripts/models_actual.sh --tsv --bind --session Reviewer252a   (rc=0)
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer252a	ac9e52e324982e75232c3beb1297fea4df6367b7
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer252a	ac9e52e324982e75232c3beb1297fea4df6367b7
```
