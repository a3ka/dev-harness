accept
OBJECT=77f2266a9430956a9b9311097a38d83352b2357f
СУД: repo=dev-harness; предмет=238; фаза=реализация; роль=reviewer; вызов=1 (полный); модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5 (по среде судьи; сверка по трассе `models_actual --bind --session Rev238` — оркестратор); сессия=Rev238; SHA=77f2266a9430956a9b9311097a38d83352b2357f; предыдущий=verdicts/adversary/contracts-238-impl-v1-vyzov2.md (accept, Adv238b; прежний FAIL — verdicts/adversary/contracts-238-impl-v1.md, Adv238a); исключение=нет
Независимость: авторы — architect Sol (Architect238b/c/d/e), implementer MiniMax (Impl238d, Implementer238e), orchestrator (CI-шаг). Adversary — Terra. Судья — Opus, не автор и не adversary.
Находки: `.review/2026-12-03-2381.md` (status: ready). В нём С-1…С-3 и Р-1…Р-3, блоков нет.

# 238 LAND-GENERATED — суд реализации, reviewer, вызов 1 (полный)

Итог. Production `scripts/land_agent.sh` исполняет И1–И5 frozen 238/1 на каждом входе, который я проверил: 20 клетках батареи и 7 собственных контрпримерах. Generated-only конфликт садится merge-коммитом. Identity — оркестратора по всем четырём полям, родители `[main, tip]`. Тело: `land: …`, затем TRACE, затем санкции И-10 отдельным абзацем. ci.yml канонический, `--write`/`--check` прошли до коммита. Любой иной конфликт и любой отказ резолюции дают rc 1 с прежней причиной и `merge --abort`: HEAD, индекс и дерево прежние, MERGE_HEAD нет, ветка сохранена. Бесконфликтный ленд, санкции и legacy frozen идут прежним путём.

Блоков нет. Три живые контрольные мутации — остаток батареи с ловцом architect по testFinding=residual (Р-1, Р-2). Объявленная граница static-оболочки укусила на механизме — это вопрос владельцу С-1, не FAIL.

## Среда

- Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/taf10d50db/m`.
- `git switch -c wip/238/reviewer 77f2266a9…` → rc 0. `git rev-parse HEAD` = OBJECT, `git status --short | wc -l` → 0.
- `bash scripts/pre_judge.sh setup --repo <копия> --object 77f2266a9… --subject 238 --role adversary` (дословно из задания) → rc 1, `ОТКАЗ: JUDGE_BRANCH_MISMATCH: ветка wip/238/reviewer ≠ wip/238/adversary`. Это опечатка задания, см. С-3. Та же операция в той же копии с `--role reviewer` → rc 0: `OBJECT=77f2266a9…`, `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/238/reviewer`.
- Воспроизведения шли в одноразовом SSH-клоне `<копия>/.rev238-scratch/clone`. Сделан `git fetch origin main wip/238/reviewer-b wip/238/adversary-b wip/int-238/orchestrator-j wip/238/adversary-a --tags --force`, затем `git checkout --detach 77f2266a9…` → HEAD = OBJECT, дерево чистое. TMPDIR = `<копия>/.rev238-scratch/tmp`. Настоящий shellcheck v0.11.0 и `VALIDATE_STD_PYTHON=/usr/bin/python3`.
- Для двух соседних дверей с жёсткими шаблонами `/tmp/…` использована PATH-обёртка `mktemp`. Она переносит только шаблоны `/tmp/*` внутрь TMPDIR. Git, генератор и дверь настоящие. Scratch удалён после коммита вердикта.
- `contracts/238-land-generated.md` на OBJECT равен frozen 238/1: `git diff --quiet 'frozen/contracts/238/1^{commit}' 77f2266a9 -- contracts/238-land-generated.md` → rc 0. Батарея и production на базе 9189f2a0d совпадают с frozen-коммитом 3c3ac240e: `git diff --stat` пусто, rc 0. Frozen-коммит — предок базы, база — предок OBJECT, rc 0 и rc 0.

## 1. Реализация против предмета (каждое обязательство)

| Обязательство frozen 238/1 | Исполняющий код OBJECT | Красная клетка / свидетельство |
| --- | --- | --- |
| И1. Список — константа кода main, один элемент. CLI/ENV не расширяют | `LG_GENERATED_PATH='.github/workflows/ci.yml'`, литеральное сравнение `[ "$lg_path" = "$LG_GENERATED_PATH" ]`; переменная задаётся литералом после env | branch-list (стаб branch-list), env-path-generated / env-path-mixed (стаб env-list) |
| И2. Множество unmerged с NUL; только всё ⊂ И1; иное → прежняя причина rc 1; сбой без unmerged — не разрешение | `g diff --name-only --diff-filter=U -z` + `read -d ''`; `OUTSIDE_LIST`; `NO_UNMERGED_PATHS` | mixed-conflict, registry-conflict (стаб any-file). Сбой без unmerged — только мой ctr B (Р-1). LF-путь — ctr C (Р-3) |
| И3. Веточный ci.yml = генерация из веточных источников; `--write`, затем `--check` rc 0 до коммита; записи обеих сторон | `git archive tip` → веточный `gen_ci_steps.sh --check` (`BRANCH_GENERATED_DRIFT`); main-оболочка → `--write` / `--check` (`GENERATOR_*_FAILED`) → `g add` | manual-generated, write-fails, check-fails, check-before-commit (pre-commit hook видит `--write:merged:ok`, `--check:merged:ok`), equivalent-registry; стабы without-check, theirs, ours |
| И4. Identity оркестратора; родители `[main, tip]`; абзац 1 `land:`, абзац 2 TRACE; санкции дословно после следа; обычное сообщение не меняется; LANDED без push | exports `GIT_AUTHOR_*` / `GIT_COMMITTER_*`, `lg_check_identity` до merge, post-check по 4 полям с откатом; `LG_GENERATED_TRACE`; `$TMPF/msg_generated`; И-1-проверка родителей прежняя; `$TMPF/msg` не тронут | generated-only, generated-sanctions (точные байты cat-file), author-env, committer-env, env-trace-generated, future-refs; стабы without-paragraph, glued-sanctions, author-env, committer-only, env-trace |
| И5. Отказ резолюции → `merge --abort`, побайтно прежнее, MERGE_HEAD нет, ветка сохранена, нет коммитов | `lg_refuse_merge`: `g merge --abort` + прежний текст + `(LAND_GENERATED: <код>)` | все отказные клетки (head/index/tree/worktree-rollback, merge-aborted, branch-preserved); стаб without-abort |
| И6. Свои Git-миры, ожидания до субъекта, модель на pinned-base, `--repo` без fallback, rc 2 среды | probe.py: `World.__init__` фиксирует before/tree/index/files/expected до `execute`; `sources()` — `--repo` читает дерево, модель — BASE | `--model` 20/0, `--stabs` 12/0, `SUBJECT_UNAVAILABLE`/`MODEL_ANCHOR_CHANGED` → rc 2 |
| ПРОВОДКА guard=scripts/land_agent.sh | дверь существует, это барьер именно этого предмета | CI-step `check:land-generated-238-family-selftest` в registry/ci-steps.tsv:346 и в сгенерированном ci.yml (lane l2); на носителе PR #1614 l2 pass |
| ЗОНА | см. п.2 | — |
| КЛАСС РИСКА: не затирать чужой файл, ручной дрейф, identity, frozen | И2 / И3 / И4 выше; frozen-проверка И-3 после merge прежняя | клетка frozen (legacy rc 1 frozen-reason) зелёная; ctr C, D — rc 1 и И5 |

Собственные контрпримеры: `python3 -B .rev238-scratch/ctr-238.py` → rc 0, `python3 -B .rev238-scratch/ctr-hook.py` → rc 0. Миры — настоящий `probe.World`, production OBJECT. Сырой вывод:

```
A branch gen --check rc 0
--- A static-shell edit on branch + generated conflict
rc=0 landed=True head_moved=True merge_head=False status='' index_same=False branch_kept=False
  identity: orchestrator|orchestrator@dev-harness.local|orchestrator|orchestrator@dev-harness.local
  branch tip has edit: True | landed main has edit: False
--- A2 static-shell edit, clean land (control)
rc=0 landed=True ... landed main has edit: True
--- B production (merge refused by hook, no unmerged paths)
rc=1 landed=False head_moved=False merge_head=False status='' index_same=True branch_kept=True
  stderr: ОТКАЗ: merge --no-ff wip/238/implementer отказал — конфликт или иная ошибка git (LAND_GENERATED: NO_UNMERGED_PATHS)
--- B mutant no-unmerged (merge refused by hook, no unmerged paths)
rc=0 landed=True head_moved=True merge_head=False status='' index_same=False branch_kept=False
--- C conflict ci.yml + '.github/workflows/ci.yml\n'
rc=1 landed=False head_moved=False merge_head=False status='' index_same=True branch_kept=True
  stderr: ОТКАЗ: merge --no-ff wip/238/implementer отказал — конфликт или иная ошибка git (LAND_GENERATED: OUTSIDE_LIST)
  judge: []
--- D branch deletes ci.yml (modify/delete conflict)
rc=1 landed=False head_moved=False merge_head=False status='' index_same=True branch_kept=True
  stderr: ОТКАЗ: … (LAND_GENERATED: BRANCH_GENERATED_DRIFT)
  judge: []
--- E1 production (GIT_AUTHOR_DATE=not-a-date)
rc=1 … head_moved=False merge_head=False status='' index_same=True branch_kept=True
  stderr: ОТКАЗ: identity оркестратора не применилась: author= committer=orchestrator <…> …, ожидалось orchestrator <orchestrator@dev-harness.local> — merge не начат
--- E1 mutant no-precheck (GIT_AUTHOR_DATE=not-a-date)
rc=1 … head_moved=False merge_head=False status='' index_same=True branch_kept=True
  stderr: ОТКАЗ: … (LAND_GENERATED: RESOLUTION_COMMIT_FAILED)
--- E2 production   (post-merge hook: commit-tree с author intruder + update-ref main)
rc=1 landed=False head_moved=False merge_head=False status='' index_same=True branch_kept=True
  stderr: ОТКАЗ: merge-коммит подписан intruder|intruder@example.com|orchestrator|orchestrator@dev-harness.local (author|email|committer|email), ожидалось … — identity оркестратора не применилась
--- E2 committer-only (тот же hook)
rc=0 landed=True head_moved=True … identity: intruder|intruder@example.com|orchestrator|orchestrator@dev-harness.local
```

Первая версия E2 делала `git commit --amend` в post-merge. Внутри хука это даёт `fatal: You are in the middle of a merge -- cannot amend`, rc 128. Поэтому перешёл на commit-tree + update-ref.

## 2. Область

- `git log --format='%h %an <%ae> | %cn | %s' 9189f2a0d..77f2266a9` → 6 коммитов, у каждого author = committer: 0fc7c44a7 implementer, 95a2c2ca2 architect, 463d10146 orchestrator, 6e2f80b4a architect, 0cf4e4592 implementer, 77f2266a9 architect.
- `git diff --stat 9189f2a0d..77f2266a9` → 7 файлов, +321/−56: ci.yml 14, SDACHA.md 110, model_conflict.sh 1, probe.py 89, ci-steps.tsv 1, ci-zamery.tsv 1, land_agent.sh 161.
- Пофайловая сверка `git diff-tree --no-commit-id --name-only -r <c>`:
  - 0fc7c44a7 и 0cf4e4592 (implementer) → только `scripts/land_agent.sh` (ЗОНА implementer);
  - 95a2c2ca2, 6e2f80b4a, 77f2266a9 (architect) → только `fixtures/workshop_project/land_generated_238/{SDACHA.md, model_conflict.sh, probe.py}` (ЗОНА architect);
  - 463d10146 (orchestrator) → `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv` (ЗОНА orchestrator).
  Выхода за зону нет.
- ci.yml в дельте меняется только внутри `# BEGIN/END GENERATED CI JOBS (083)` (`git diff 9189f2a0d 77f2266a9 -- .github/workflows/ci.yml`).
- Нормативные документы (roles/, contracts/, AGENTS.md) дельтой не тронуты. Атомарность: каждый коммит — одна задача со ссылкой на 238.
- Носитель PR #1614: `gh pr view 1614` → OPEN, head `b6b65070e74b…`, base main. `git merge-base --is-ancestor 77f2266a9 origin/wip/int-238/orchestrator-j` → rc 0. `git diff --stat 77f2266a9 b6b65070e -- scripts/land_agent.sh fixtures/workshop_project/land_generated_238 scripts/gen_ci_steps.sh scripts/lib_zones.sh scripts/lib_registry.sh contracts/238-land-generated.md` → пусто, rc 0.
- `gh pr checks 1614 --repo a3ka/dev-harness` → rc 0: 16 pass (antiplacebo ap1–ap5, ci l1–l7, klass, legkij, obshchij, tyazhelyj-itog) и 1 skipping (vorota).

## 3. Сырой вывод дверей, подгонка, красное предъявлено

B = `bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh`. Всё запускалось в клоне на OBJECT, последовательно.

- `B --repo .` → rc 0, 8.17 с → `КЛЕТКИ 20 КРАСНЫХ 0` (author-env, committer-env, env-path-generated, env-trace-generated — subject_rc=0; env-path-mixed, frozen — subject_rc=1, ok).
- `B --model` → rc 0, 8.70 с → `КЛЕТКИ 20 КРАСНЫХ 0`.
- `B --stabs` → rc 0, 30.56 с → `МУТАЦИИ 12 ЖИВЫХ 0` (последняя: `STAB env-trace caught links=env-trace-generated controls=clean-merge,identity,sanctions,frozen,generated-only,env-path-generated`).
- `B --catalog` → rc 0 → `КЛЕТКИ 20 МУТАЦИИ 12 СВЯЗИ 16`.
- `B --sintaksis` → rc 0, без вывода.
- `python3 -B fixtures/workshop_project/land_generated_238/context.py` → rc 0 → `ИСТОЧНИКИ 128 ДЕКЛАРАЦИИ 73`.
- `bash fixtures/land_agent/red_knopka_github_069.sh` → rc 0 → `ИТОГ 069-кнопка: красных предъявлено 2 из 2, зелёных контролей 1 из 1`.
- `bash fixtures/land_agent/red_push_net_avtopusha.sh` → rc 0, без вывода.
- `bash scripts/verify_antiplacebo.sh . --scope land_agent` → rc 0 → `барьеров: 1 · фикстур: 9 · предъявлено красным повторным прогоном: 9`.
- `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400 bash scripts/check_sdacha.sh . contracts/238-land-generated.md --run` → rc 0, 120.95 с → `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)`.

Своя мера счёта: `python3 -B .rev238-scratch/ctr-count.py` → rc 0. Это regex по тексту probe.py и SDACHA.md, а не код `--catalog`:
```
cells 20 = named 11 + controls 4 + env 5
mutants 12 pairs 16
sheet doors 11
sheet karta 17
```
Совпадает с catalog 20/12/16 и с листом (двери=11, карта 17/17).

Красное предъявлено. Батарея OBJECT запущена на production других ревизий: `python3 -B .rev238-scratch/ctr-red.py` собирает деревья, затем `B --repo <дерево>`.
- База 9189f2a0d → rc 1, `КЛЕТКИ 20 КРАСНЫХ 16`. Зелёными остались ровно 4 контроля: clean-merge, identity, sanctions, frozen. generated-* краснеют по rc/LANDED/TRACE, отказные — по rollback/merge-aborted.
- До ремонта 0fc7c44a7 → rc 1, `КЛЕТКИ 20 КРАСНЫХ 3`: `generated-sanctions KRASNO subject_rc=0 resolution-paragraph`, `author-env KRASNO subject_rc=0 merge-identity`, `committer-env KRASNO subject_rc=1 head-rollback,index-tree-rollback,index-rollback,worktree-rollback`. Совпадает с двумя К-10 Adv238a и листом.

Проверки не подогнаны под код:
- Коммиты implementer трогают только land_agent.sh.
- Клетки 6e2f80b4a (architect) — предок ремонта 0cf4e4592: `git merge-base --is-ancestor` → rc 0; время 22:13Z против 22:43Z.
- `git diff 0fc7c44a7 6e2f80b4a -- probe.py model_conflict.sh` только усиливает проверку: тело читается точными байтами cat-file вместо первой строки абзаца, identity сверяется по четырём полям вместо committer. Добавлены 5 ENV-клеток, 5 мутантов, NEIGHBORS и контроль WEAK_ORACLE. Ни одна прежняя клетка или ожидание не ослаблены. Правка model_conflict.sh — пустая строка перед санкциями в честной модели, production она не касается.
- Исходные клетки заморожены в 238/1 (3c3ac240e, предок базы) до production 0fc7c44a7.
- Н-39: привязки LINKS/NEIGHBORS/ENV_CASES живут в коде probe.py:22-50, в прозе контракта их нет. Контракт несёт И1–И6 и rc-команды приёмки.

## 4. Остаток К-08 Adv238b — решение судьи

Решение: остаток батареи, не блок (Р-2). Обе мутации подтверждены своей мерой: деревья `.rev238-scratch/mut/{no-precheck,committer-only}`, `B --repo <дерево>` → `КЛЕТКИ 20 КРАСНЫХ 0`, rc 0 у каждого.

Достижимого входа без хука, где production дал бы неверное авторство, след или состояние, нет.
- Pre-check сравнивает `git var GIT_*_IDENT` под тем же env, под которым merge и commit пишут объект. Если pre-check прошёл, author и committer коммита равны оркестратору.
- Без pre-check плохая identity (E1) всё равно кончается атомарным отказом с прежним состоянием. Различие только в тексте причины.
- Author-часть post-check различима лишь на хуке, который переписывает коммит после merge (E2). Это НЕ ЗАЩИЩАЕТ «злонамеренного исполняемого генератора/хука», и production на нём отказывает с откатом.

НЕ ЗАЩИЩАЕТ (честная строка остатка): «Батарея 238 не различает удаление pre-check identity (различие на недопустимой дате только в тексте причины) и удаление author-части post-check (различимо только хуком, переписывающим merge-коммит); ловец — architect (клетки E1/E2), до них — reviewer».

## 5. Обычный ленд не сломан

Разбор `git diff 9189f2a0d 77f2266a9 -- scripts/land_agent.sh` по ханкам:
1. Шапка: два комментария (238 и identity 238/И4), список rc дополнен причиной «identity оркестратора не применилась». Поведение не меняется.
2. `export GIT_AUTHOR_NAME/EMAIL GIT_COMMITTER_NAME/EMAIL` = оркестратор. Основание — И4, ремонт К-10 author-env/committer-env. При чистом env результат равен прежнему `-c user.name/email`.
3. `lg_check_identity` до любых проверок ветки. Основание — И4 и И5 «никаких коммитов от неуспешной резолюции»: при плохой identity merge не начинается. На прежних входах rc прежний (1).
4. Константы `LG_GENERATED_PATH`/`LG_GENERATED_TRACE` (И1/И4), `lg_refuse_merge` (И5), `lg_resolve_generated` (И2/И3/И4). Вызываются только из ветви отказа merge.
5. Ветвь отказа merge: прежние `printf …; exit 1` заменены на `lg_resolve_generated`. Для любого не-generated отказа это та же причина `ОТКАЗ: merge --no-ff <ветка> отказал — конфликт или иная ошибка git` с суффиксом `(LAND_GENERATED: <код>)`, плюс `merge --abort` (И2/И5).
6. Post-check: четыре поля вместо `%cn`, а при отказе `update-ref` + `reset --hard` к main_head. Основание — И4. Это усиление прежнего identity-отказа: rc 1 сохранён, теперь он ещё и атомарен (С-3 вердикта ниже). Без хука ветвь недостижима (E2).

Сообщение бесконфликтного ленда (`$TMPF/msg`) и блок санкций не тронуты. Frozen-блок И-3 и снос ветки/worktree тоже не тронуты. Свидетельства: клетки clean-merge, sanctions, identity, frozen зелёные на OBJECT и на каждом мутанте `--stabs`; `red_knopka_github_069` 2/2 + 1/1; `red_push_net_avtopusha` rc 0; antiplacebo land_agent 9/9; ctr A2 — бесконфликтный ленд доносит правку ci.yml.

## 6. Открытые находки владельца

`git ls-tree -r --name-only 77f2266a9 .review/ | wc -l` → 272 файла. Со `status: ready|partial` — 193 файла, все про другие предметы. Поиск `contracts/238|предмет 238|238-land|LAND-GENERATED|land_generated_238` по `.review/` → совпадений нет. Открытых находок владельца по 238 на OBJECT нет. Этим вердиктом добавлен `.review/2026-12-03-2381.md` (status: ready): вопрос С-1 и остатки, без блоков.

## Блоки

Нет.

Задание говорит: «обязательство без исполняющего кода или без красной клетки — блок». Политика judges (config/judges-policy.json `testFinding: residual`, Г-5 roles/reviewer.md) и общий критерий того же задания («FAIL — только с воспроизводимым нарушением обещания контракта на достижимом состоянии») требуют иного. Замечание только к тесту при честном production — ОСТАТОК architect. Я применяю политику. Production различает все три входа Р-1/Р-2 честно, поэтому это остатки, не блоки. Если оркестратор читает задание строже политики — это вопрос арбитру.

## Советы и остатки (подробно — `.review/2026-12-03-2381.md`)

- С-1 (владелец/architect, вопрос). Static-правка оболочки ci.yml веткой молча теряется при generated-конфликте (ctr A). Граница объявлена в НЕ ЗАЩИЩАЕТ, поэтому не FAIL. Простая форма «прежний отказ» проходит все строки приёмки.
- Р-1 (architect). Нет клетки для «сбой merge без unmerged-путей» (И2). Мутант no-unmerged жив (20/0). Различающий вход — refusing pre-merge-commit hook, на нём production rc 1, мутант rc 0.
- Р-2 (architect). К-08 Adv238b: no-precheck и committer-only живы. Решение — п.4.
- Р-3 (architect, К-09). Modify/delete и LF-путь не в батарее, production честен.
- С-2 (implementer). `git diff --diff-filter=U -z` — porcelain, а текст И2 говорит «plumbing». Результат верен.
- С-3 (оркестратор). Опечатка `--role adversary` в задании reviewer.
- Наблюдение: откат post-check по identity (`update-ref` + `reset --hard`) меняет состояние после прежнего identity-отказа. rc 1 сохранён, предусловие «главное дерево чистое» проверено выше по коду. Это усиление, достижимое только хуком.

## Остатки контракта (НЕ ЗАЩИЩАЕТ с ловцом reviewer)

ОСТАТОК: К-16 — не укусил (НЗ-1: злонамеренный генератор/хук или полномочная правка main; ловцы PR-CI, зоны, critic/adversary/reviewer). Дельта не меняет gen_ci_steps.sh и хуки. Место экспозиции — land_agent.sh `lg_resolve_generated`: `bash "$TMPF/branch/scripts/gen_ci_steps.sh" --check` и `bash "$ROOT/scripts/gen_ci_steps.sh" --write/--check` исполняют веточный и слитый генератор. Это объявленная граница.
ОСТАТОК: К-09 — укусил (НЗ-2: «неполного покрытия произвольной static-правки оболочки workflow»; ловец — прежний отказ либо code-review/CI). Место: land_agent.sh `g show "$main_head:$LG_GENERATED_PATH" > "$ROOT/$LG_GENERATED_PATH"`. Ctr A: правка ветки вне блоков теряется при LANDED rc 0. Передано вопросом С-1, не FAIL. Часть НЗ-2 «новые конфликты вне списка» — не укусил: ctr C, D и клетки mixed/registry-conflict дают rc 1 и И5.
ОСТАТОК: К-03 — не укусил (НЗ-4: legacy отказы после бесконфликтного merge, frozen И-3/016; ловцы семейные проверки/ревьюер). Frozen-блок И-3 дельтой не тронут, клетка frozen — legacy rc 1 frozen-reason. Identity post-check усилен откатом (наблюдение выше).
НЗ-3 (хеш main / PR / CI после ленда; ловец gitw/PR-предполёт) и НЗ-5 (origin, kill -9, конкуренция; ловец эксплуатация/оркестратор) — ловец не reviewer. В дельте push нет: `red_push_net_avtopusha` rc 0.

## Паразитная сложность (050)

- `lg_resolve_generated` + `lg_refuse_merge`:
  - (1) свойство: И2/И3/И5;
  - (2) состояние: снимок `$TMPF/branch`, перезапись ci.yml и индекс видны в коде, исход — в stderr `(LAND_GENERATED: <код>)`;
  - (3) правка свойства меняет 1 файл, число не выросло;
  - (4) интерфейс прежний — ни флагов, ни env, работа скрыта, модуль глубокий;
  - (5) потребители — клетки `--repo` и CI-step; грамматики не повторяет, генератор настоящий.
  ESSENTIAL.
- Константы `LG_GENERATED_PATH`/`LG_GENERATED_TRACE`:
  - (1) свойство: И1/И4;
  - (2) состояния нет, литералы, env не читаются (клетки env-path/env-trace);
  - (3) правка байтов следа меняет 2 файла (production + TRACE батареи) — неизбежно, батарея по И4 держит примитив TRACE, production fixture не импортирует;
  - (4) интерфейса нет;
  - (5) потребители — generated-* клетки.
  ESSENTIAL.
- Exports identity + `lg_check_identity`/`lg_refuse_identity` + post-check по 4 полям с откатом:
  - (1) свойство: И4 (identity) и И5 «никаких коммитов от неуспешной резолюции» — pre-check не даёт создать коммит с чужой identity;
  - (2) состояние: env процесса, явно в коде;
  - (3) 1 файл;
  - (4) интерфейс не вырос;
  - (5) потребители — author-env/committer-env; различимость pre-check и author-части — остаток Р-2.
  ESSENTIAL. Форма «только post-check» проходит строки приёмки (no-precheck 20/0), но создаёт коммит неуспешной резолюции и откатывает его после. Это противоречит И5, значит более простой формы, держащей то же свойство, нет.
- CI-шаг (`registry/ci-steps.tsv` + `registry/ci-zamery.tsv` + генерат ci.yml):
  - (1) свойство: ПРОВОДКА-ЭНФОРСМЕНТ, потребитель CI-step;
  - (2) состояния нет;
  - (3) 3 файла по штатной конвенции 083/114, не выросло;
  - (4) н/п;
  - (5) потребитель — lane l2, pass на #1614.
  ESSENTIAL.
- Семья клеток (+5 ENV, +5 мутантов, NEIGHBORS, WEAK_ORACLE):
  - (1) свойство: И4/И6, К-10 Adv238a;
  - (2) состояние: `.a238d-scratch` создаётся и удаляется самим probe;
  - (3) 3 файла семьи, не выросло;
  - (4) интерфейс `--repo/--model/--stabs/--catalog/--sintaksis` прежний;
  - (5) потребители — CI-step и check_sdacha.
  ESSENTIAL.

ПРОВОДКА (038): канал guard=scripts/land_agent.sh существует и подключён через CI-step `check:land-generated-238-family-selftest`. Это барьер именно этого предмета: батарея исполняет настоящий CLI двери. ПРОВОДКА-ЭНФОРСМЕНТ честна: новых обязанностей роли нет, режим двери автоматический, 069 не меняется. Принимается.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документ архитектуры и стандарт кода — поиск `ARCHITECTURE\.md|CODING-STANDARDS` по AGENTS.md дал 0 совпадений. Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ: контракт 238 «АРХИТЕКТУРА: н/п». Размещение — существующая дверь `scripts/land_agent.sh`, второй двери ленда нет. Новых зависимостей нет: вызываются git, tar и существующий `gen_ci_steps.sh`. Писатель main прежний — сам land_agent. Операция — прежний ленд с ветвью резолюции. `bindings.json` в дельте нет. Долг не расширен. diff модели L0: продуктовой модели 188 нет, `tooling/checks/cli.js` в дереве отсутствует. Находок L1–L3 не заводил.
Режим проекта / sourceCanon: не объявлен (КОНТЕКСТ контракта).

Дверь карты: `bash scripts/check_verdict_karta.sh . verdicts/review/contracts-238-impl-v1-vyzov1.md` после коммита. Отказ двери по пути вне `verdicts/critic/` — ожидаемая граница И8 (путевая грамматика двери принимает только critic-каталог). Результат — в докладе оркестратору.

## Карта классов

К-01: чисто — check_sdacha --run rc 0 (двери=11, карта=17/17, дельта=0), лист сверен своей мерой ctr-count (11 дверей, 17 классов)
К-02: чисто — каждое И1–И6, ПРОВОДКА, ЗОНА и КЛАСС РИСКА frozen 238/1 сопоставлены с кодом OBJECT и клеткой (таблица п.1)
К-03: чисто — clean-merge, sanctions, identity, frozen зелёные на OBJECT и на всех 12 мутантах --stabs; red_knopka_069 2/2+1/1, red_push_net_avtopusha rc 0, frozen-блок И-3 не тронут
К-04: чисто — diff-tree по 6 коммитам: implementer → только scripts/land_agent.sh, architect → только fixtures/workshop_project/land_generated_238/, orchestrator → ci.yml/ci-steps.tsv/ci-zamery.tsv
К-05: чисто — B --repo/--model/--stabs/--catalog/--sintaksis, context.py, соседние двери, antiplacebo и check_sdacha — каждая rc 0 своим прогоном (п.3)
К-06: чисто — probe: SUBJECT_UNAVAILABLE/MODEL_ANCHOR_CHANGED/MISSING_SHELLCHECK → NOT_IMPLEMENTED rc 2; в прогонах rc 2 не было
К-07: чисто — --repo на OBJECT 20/0 с настоящими git, gen_ci_steps и lib_zones; CI #1614 l2 pass
К-08: чисто — production различает входы B/E1/E2; база 16 красных, до ремонта 3 красных; живые контрольные мутации no-unmerged/no-precheck/committer-only (20/0) — ОСТАТОК architect по testFinding=residual (Р-1, Р-2)
К-09: чисто — ctr C (LF-путь) и D (modify/delete) дают rc 1 и И5, judge []; отсутствие этих видов в батарее — остаток Р-3; static-оболочка — граница НЗ-2 (С-1)
К-10: чисто — judge читает cat-file тело точными байтами и identity по четырём полям; generated-sanctions/author-env/committer-env зелёные на OBJECT, красные на 0fc7c44a7
К-11: чисто — World фиксирует before/tree/index/files/expected_ci/expected_paragraphs до execute; свидетель порядка — pre-commit hook мира, а не субъект
К-12: чисто — git cat-file/show/ls-files, настоящий gen_ci_steps --check, ast.parse/bash -n/shellcheck; своего парсера формата нет
К-13: н/п — секретов и сетевого протокола дельта не вводит; миры без внешнего origin
К-14: чисто — equivalent-registry и future-refs зелёные; NEIGHBORS зелёные на своих мутантах; ctr A2 — честный бесконфликтный ленд доносит правку
К-15: чисто — 20/12/16 и 11/17 подтверждены своей regex-мерой ctr-count.py, а не повтором --catalog; context 128/73 своим прогоном
К-16: чисто — рисковый класс: чужой конфликт, ручной дрейф, identity и frozen держатся (п.1, ctr C/D/E2); static-оболочка — объявленная граница НЗ-2, укусила, передана владельцу (С-1)
К-17: н/п — АРХИТЕКТУРА н/п в контракте, модели 188 нет, tooling/checks/cli.js отсутствует

## Что НЕ запускал

- Полный `check_zones.sh .` и безфлаговую батарею 071 — по заданию. Вместо них пофайловая сверка diff-tree.
- `check_no_leak --snapshot` — по заданию.
- `pre_critic.sh` — в задании reviewer его нет. Лист Architect238e фиксирует его rc 0, а check_sdacha --run включает строку Precritic, rc 0.
