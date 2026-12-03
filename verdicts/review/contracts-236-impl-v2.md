accept
OBJECT=82404404162851f715226023ec977ae65066c86e
СУД: repo=dev-harness; предмет=236; фаза=реализация; роль=reviewer; вызов=2/2 (scoped: дельта носителя на новом main и ремонт фикстур 178; «1 полный + ≤1 scoped»); модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5 (среда судьи; сверка по трассе — оркестратор); сессия=Rev236c; SHA=82404404162851f715226023ec977ae65066c86e; предыдущий=verdicts/review/contracts-236-impl-v1.md (accept, Rev236b, OBJECT 51a9cd639; остаток К-06′ принят владельцем R-0457); исключение=нет

# 236 OKNA-ISTORII — суд реализации, reviewer, вызов 2/2 (scoped)

Кандидат — OBJECT 824044041, голова PR #1617 (`wip/int-236/orchestrator-n`). Это merge-коммит с родителями `62e43a0e5` (origin/main) и `15961180d` (ремонт фикстур 178, architect). Ниже 15961180d лежат `2edf931db` = merge(29b78af99, db6f6fef3) и носитель db6f6fef3 = принятый 51a9cd639 + вердикт df0d744a7 + CI-шаг orchestrator.

Итог: блоков нет.
- Production зоны implementer 236 на OBJECT побайтно равен чистому трёхстороннему слиянию принятого 51a9cd639 и main 62e43a0e5. Отличия от 51a9cd639 по патч-идентификаторам совпадают с принятыми коммитами 228 (33c6b5768), 178 (f021b3375) и 238 (0fc7c44a7 + 0cf4e4592).
- Ремонт 178 не тронул ни одного ожидания клеток.
- Без ремонта батарея 178 на этом составе ложно красная: 10 из 11, своя мера.
- После ремонта она различает SIGPIPE-дефект: исторический production — 3 красных, моя собственная мутация — 2 красных.
- Батареи 236: 70/0, мутации 30/0. Лист 236 зелёный. Регресс 224 — 100/0, 062 — 8/8, 238 — 20/0.
- Перенос не дал нового достижимого нарушения по К-06′.

## Среда

- pwd копии: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t687f7560f/m`.
- `git switch -c wip/236/reviewer 82404404162851f715226023ec977ae65066c86e` → rc 0, `Switched to a new branch 'wip/236/reviewer'`. `git rev-parse HEAD` → `82404404162851f715226023ec977ae65066c86e`.
- `bash scripts/pre_judge.sh setup --repo <копия> --object 8240440… --subject 236 --role adversary` → rc 1, `ОТКАЗ: JUDGE_BRANCH_MISMATCH: ветка wip/236/reviewer ≠ wip/236/adversary`. В шаблоне задания опечатка роли (С-3). Повтор с `--role reviewer` → rc 0: `OBJECT=82404404…`, `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/236/reviewer`.
- Воспроизведения шли в одноразовом SSH-клоне `<копия>/.rev236-scratch/clone`. Команды: `git clone --no-checkout ssh://git@github.com/a3ka/dev-harness.git`, `git fetch origin main wip/236/reviewer-c wip/int-236/orchestrator-n wip/236/reviewer-b --tags --force`, `git checkout --detach 8240440…` → HEAD = OBJECT. `git ls-remote origin` дал `wip/int-236/orchestrator-n` = OBJECT и `main` = 62e43a0e5.
- TMPDIR = `<копия>/.rev236-scratch/tmp`, VALIDATE_STD_SHELLCHECK = pinned v0.11.0, VALIDATE_STD_PYTHON = /usr/bin/python3, GIT_AUTHOR/COMMITTER_* сняты. Тяжёлые прогоны шли строго последовательно. Для контроля 195 в клоне временно были worktree на 62e43a0e5 и 51a9cd639.
- Production, батареи и контракты не правились. Коммит содержит только этот вердикт и `.review/2026-12-03-2361.md`.
- `gh pr view 1617 --json headRefOid,state,baseRefName` → `headRefOid=82404404…`, `OPEN`, `main`. `gh pr checks 1617` → pass: antiplacebo ap1–ap5, ci l1–l7 (l5 несёт `check:okna-istorii-236-family-selftest` и `check:potreb-census-sigpipe-178-family-selftest`), klass, legkij, obshchij, tyazhelyj-itog. vorota — skipping. Fail и pending нет.

## Область (п. 5)

`git log --no-merges --format='%h %an %s' 62e43a0e5..824044041` → 17 коммитов (`git rev-list --count` → 20, из них `--merges` → 3). Все 20 коммитов диапазона, включая merge, имеют author == committer по имени и email: своя проверка по `%an <%ae> | %cn <%ce>` расхождений не нашла.

Новые относительно принятого в v1 (`git diff-tree --no-commit-id --name-status -r`):

| Коммит | Автор | Пути | Зона (живьём: frozen/contracts/236/1 стр. 78–80, frozen/contracts/178/1 стр. 80–84) |
| --- | --- | --- | --- |
| 15961180d | architect | M fixtures/workshop_project/potreb_census_sigpipe_178/{SDACHA.md,probe.py} | ⊆ ЗОНА architect 178 (`fixtures/workshop_project/potreb_census_sigpipe_178/`); ПЕРЕСЕЧЕНИЕ architect 054/055 на этом каталоге объявлено |
| db6f6fef3 | orchestrator | M .github/workflows/ci.yml, registry/ci-steps.tsv, registry/ci-zamery.tsv | ⊆ ЗОНА orchestrator 236 |
| df0d744a7 | reviewer | A verdicts/review/contracts-236-impl-v1.md | свой каталог |

Остальные 14 коммитов — принятый носитель v1, тот же список, что в v1 §A: b47fa0274 … 51a9cd639, 5d7872496/130cf12a6 (062 к1), f78920c50, ffa9b03d9. Выхода за зону нет.

Merge-коммиты сверены с `git merge-tree --write-tree p1 p2`:
- 43a285348 — дерево совпало, `diff --stat` пуст.
- 2edf931db — отличия только в registry/ci-steps.tsv, registry/ci-zamery.tsv и .github/workflows/ci.yml, то есть снятые маркеры append/append-конфликта.
- 824044041 — отличия только в .github/workflows/ci.yml, это регенерация генератором. Подтверждение: `bash scripts/gen_ci_steps.sh --check` → rc 0.

Против main у OBJECT по реестрам ровно +1 строка в каждом:
- `step check:okna-istorii-236-family-selftest 490 …` в ci-steps.tsv;
- `check:okna-istorii-236-family-selftest 490 486 0` в ci-zamery.tsv.

Чужие шаги не изменены. В ci.yml изменились только списки ключей lanes между маркерами GENERATED.

Атомарность соблюдена: ремонт 178 — отдельный коммит со ссылкой «178:», CI-шаг — отдельный коммит «236:».

## П. 1 — production 236 не изменён переносом

`git diff --stat 51a9cd639 824044041 -- scripts/ .githooks/` → 12 файлов. Из зоны implementer 236 в списке три: check_charter.sh (12), check_consumers.sh (12), land_agent.sh (161). Остальные девять — чужие предметы: check_no_leak, ci_preflight, karta_registry, pre_judge, lib_karta_sdachi, check_verdict_karta, merge_architecture_pr, profile_resolver, zamok_predmeta. Это 044, 232, 233, 122, 186, 095 по `git log 7cb74f15f..62e43a0e5`.

Своя мера — три стороны. T = `git merge-tree --write-tree 62e43a0e5 51a9cd639` → rc 0, конфликтов нет. Для семи файлов зоны сравнён блоб T с блобом OBJECT:

```text
.githooks/pre-push         merge3=4d2b565f obj=4d2b565f SAME
scripts/land_agent.sh      merge3=c1162816 obj=c1162816 SAME
scripts/check_consumers.sh merge3=14bb9079 obj=14bb9079 SAME
scripts/check_charter.sh   merge3=019f2c84 obj=019f2c84 SAME
scripts/lib_zones.sh       merge3=73dede69 obj=73dede69 SAME
scripts/check_zones.sh     merge3=233a2cb0 obj=233a2cb0 SAME
scripts/done_contract.sh   merge3=e8e33348 obj=e8e33348 SAME
```

`git diff --stat T 824044041` по всему дереву даёт только ci.yml, оба TSV, две фикстуры 178 и вердикт v1. Других отличий нет.

Построчное объяснение через `git patch-id --stable`. Дельта носителя `51a9cd639..824044041` по каждому файлу совпала с дельтой main `7cb74f15f..62e43a0e5`:

| Файл | patch-id дельты носителя | = дельта main | Источник |
| --- | --- | --- | --- |
| check_charter.sh | 56067491bba7 | 56067491bba7 | ровно коммит 33c6b5768 (owner 228, К-09, R-0445): в `chistyj_merge_nositelja` добавлены пункт (5) комментария, `nositeli=0`, проверка `g diff --quiet "$p1" "$m" -- "$n"` (rc обязан быть 1) и `[ "$nositeli" -gt 0 ]` вместо `return 0` |
| check_consumers.sh | 472c34f84d28 | 472c34f84d28 | ровно коммит f021b3375 (implementer 178): `ls-tree … \| grep -q .` → `\| grep . >/dev/null`, `printf … \| grep -Eq` → `grep -Eq … <<< "$body"`, комментарий R-0207. Третьих изменений нет |
| land_agent.sh | 3566699899bb | 3566699899bb | коммиты 0fc7c44a7 (238 LAND-GENERATED: `lg_resolve_generated`) и 0cf4e4592 (238 identity по четырём полям). Окна 236 (`delivery_identity_exempt_sha`, `. lib_zones.sh`) на месте, `land_agent.sh:60,199–202` |

Ни одна изменённая строка дельты не трогает ROOT, cd, pushd/popd или `delivery_*`: `git diff 51a9cd639 824044041 -- <7 файлов> | grep -E '^[+-].*(ROOT=|\bcd |pushd|popd|delivery_)'` → пусто, rc 1. Непринятых правок production нет.

## П. 2 — ремонт фикстур 178

`git show 15961180d --stat`: `--numstat`: SDACHA.md +71/−1 (−1 — замена строки двери), probe.py +15/−2. Author и committer — architect.

`git diff 2edf931db 15961180d -- probe.py` прочитан целиком. Изменено ровно четыре места:
1. Константа `COMPAT_BASE = '2edf931db5bb3986c554e03aa6da735042485b75'`.
2. `model()` возвращает `git show COMPAT_BASE:scripts/check_consumers.sh`.
3. `install()` берёт lib_registry.sh и lib_zones.sh из COMPAT_BASE, а не из B.
4. В `world()` добавлен отдельный bare-origin с объектами мира, `refs/heads/main` = базовый коммит до окна и `git remote add origin`.

CASES (9), правило registrar/window-unavailable, LINKS (4), `wanted_calls`, причины отказа, `stabs()`, `first_line()`, `exercise()` не изменены. Ожидания 11 клеток прежние. В SDACHA.md единственная правка исполняемой таблицы — `Red-before … --repo . · 1 · 1` → `Repo … --repo . · 0 · 0`. Это строка после реализации по frozen 178: «Дано C; W --repo . → rc0, 11 клеток, 0 красных».

Снимок закреплён. `git merge-base --is-ancestor f021b3375 2edf931db` → 0: реализация 178 входит в снимок. Блобы check_consumers.sh, lib_zones.sh и lib_registry.sh на 2edf931db и на OBJECT совпадают: 14bb9079…, 73dede69…, 467274f2….

Независимые прогоны, W = `bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh`:

| Команда | rc | Хвост | сек |
| --- | --- | --- | --- |
| W --repo . | 0 | `КЛЕТКИ 11 КРАСНЫХ 0` | 57 |
| W --model | 0 | `КЛЕТКИ 11 КРАСНЫХ 0` | 57 |
| W --stabs | 0 | `STAB body-early-close target=large-middle control=short-middle red=['large-middle']` / `STAB tree-early-close … red=['tree-required']` / `STAB remove-census … red=['missing']` / `STAB end-only … red=['short-middle']` / `EXISTING_C5 rc=0` / `EXISTING_C5 rc=1` / `КЛЕТКИ 7 КРАСНЫХ 0` ×2 / `СТАБЫ 4 ЖИВЫХ 0` | 148 |
| W --catalog | 0 | `"cells": [` (11 клеток, links 4) | 0 |
| W --sintaksis | 0 | (пусто) | 0 |
| КОНТРОЛЬ: W --repo <scratch>/ctr-old (check_consumers.sh из `f021b3375~1`) | 1 | красны `large-start` (20×rc1, calls_delta 20), `large-middle` (20×rc1), `tree-required` (rc0 вместо 1); `КЛЕТКИ 11 КРАСНЫХ 3` | 57 |
| КОНТРОЛЬ: W --repo <scratch>/ctr-mut — собственная мутация OBJECT: `if ! grep -Eq "$census_pattern" <<< "$body"; then` → `if ! echo "$body" \| grep -qE "$census_pattern"; then` (ранний читатель под `set -uo pipefail`, иная форма, чем стаб body-early-close) | 1 | красны `large-start` и `large-middle` (по 20×rc1, calls_delta 20); `КЛЕТКИ 11 КРАСНЫХ 2` | 57 |
| Своя мера «до ремонта»: probe.py из 2edf931db, положенный рядом, `--repo .` на OBJECT | 1 | красны 10 из 11, все с calls_delta 0; зелёна только window-unavailable; `КЛЕТКИ 11 КРАСНЫХ 10` | 3 |

Вывод:
- Ремонт нужен: без него CI-шаг 178 на этом составе ложно красен. Это подтверждает счёт листа «ДО ремонта 10 красных».
- Ремонт не делает батарею зелёной на любом коде. Исторический production даёт ровно 3 красных по frozen «Дано B», моя мутация — 2.
- Bare-origin не маскирует дефект. Origin объявляет только базу до окна, поэтому коммит «draft window» остаётся в окне 236 и судится: `missing`/`malformed`/`tree-required` дают дословную причину «замер маппинга отсутствует», а на мутантах краснеют large-*.
- Своя мера счёта по исходнику probe.py: CASES 9 + registrar + window-unavailable = 11 клеток, LINKS = 4.

## П. 3 — батареи 236 на новом составе (по одной)

`git diff --stat 51a9cd639 824044041 -- fixtures/workshop_project/okna_istorii_236/ contracts/236-okna-istorii.md` → пусто: батарея и контракт с v1 не менялись. `git diff --quiet frozen/contracts/236/1^{commit} 824044041 -- contracts/236-okna-istorii.md` → 0, то же для 178 → 0.

B = `bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh`:

| Команда | rc | Хвост | сек |
| --- | --- | --- | --- |
| B --repo . | 0 | `КЛЕТКИ 70 КРАСНЫХ 0` | 16 |
| B --model | 0 | `КЛЕТКИ 70 КРАСНЫХ 0` | 21 |
| B --stabs | 0 | у каждой мутации: контроль `КРАСНЫХ 0`, цель `КРАСНЫХ N=N` (например `charter/seam-fast КРАСНЫЙ СЫРОЙ_RC 0` / `charter/seam-oracle КРАСНЫЙ СЫРОЙ_RC 0` / `КЛЕТКИ 2 КРАСНЫХ 2`) / `МУТАЦИИ 30 ЖИВЫХ 0` | 52 |
| B --catalog | 0 | `АСТ_КЛЕТКИ 70 АСТ_МУТАЦИИ 30 АСТ_СВЯЗИ 59` / `КЛЕТКИ 70 МУТАЦИИ 30 СВЯЗИ 59` | 0 |
| B --sintaksis | 0 | (пусто) | 0 |
| `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400 bash scripts/check_sdacha.sh . contracts/236-okna-istorii.md --run` | 0 | `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=4)` | 535 |

Счёт перепроверен своей мерой: импорт модулей (`.rev236-scratch/ctr-count236.py`), а не `--catalog`. Результат: `CASES 41 WINDOWS 14 PUSHES 10 IMPORTS 5 ИТОГО_КЛЕТОК 70`, `MUTATIONS 30 CONTROLS 30 БЕЗ_КОНТРОЛЯ []`, пар связи 59.

Регресс и соседние двери:

| Команда | rc | Хвост | сек |
| --- | --- | --- | --- |
| bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo . | 0 | `KLETKI 100 KRASNYH 0` | 182 |
| bash fixtures/check_consumers/krasnye_062.sh | 0 | `062: честных клеток 8, зелёных 8` / `стабов 6, поймано 6` / `диффпроб стабов без ручки 6, зелёных 6` / `итог 062: rc=0` | 5 |
| bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --repo . | 0 | `КЛЕТКИ 20 КРАСНЫХ 0` | 9 |
| bash fixtures/workshop_project/potrebiteli_116_195/red_potrebiteli_116_195.sh --repo . | 1 | `kj: живая клетка rc 1 (до реализации — измеренная боль): потребители 116: писатель scripts/done_contract.sh изменён, потребитель scripts/check_spec_ready.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы` | 63 |
| то же в worktree на main 62e43a0e5 | 1 | та же строка дословно | 95 (оба worktree вместе) |
| то же в worktree на принятом 51a9cd639 | 1 | та же строка дословно | (в тех же 95) |

Причина rc 1 у 195 `--repo` существовала до переноса: живая клетка окна contracts/158 на настоящей истории одинаково красна на main и на принятом OBJECT. В CI-шагах этой формы нет (`grep potrebiteli_116_195 registry/ci-steps.tsv` → rc 1). Это не следствие 236 (С-2).

## П. 4 — остаток К-06′ (R-0457)

Перенос не принёс нового достижимого нарушения. Дельта production на трёх файлах зоны — это принятые 228, 178 и 238. Ни одна строка не меняет присваивания ROOT, не вводит cd в процессе-потребителе шва и не трогает `delivery_*`/DELIVERY_COMMIT_OK (grep в п. 1 → rc 1). `scripts/lib_zones.sh` побайтно равен принятому (73dede69…).

Новое, что дал перенос:
- 238-путь `lg_resolve_generated` в land_agent.sh. Он работает в `git -C "$ROOT"` того же процесса, cd не делает, швы окна не вызывает.
- Census 178 в check_consumers. Он работает после окна (`:211/:227`) и ROOT не меняет.

## П. 6 — открытые находки владельца

`git ls-tree -r --name-only 824044041 .review/` → 275 файлов. Связь с 236/178 искал так:
- `git grep -lE 'contracts/(236|178)|contracts-(236|178)|okna_istorii|okna-istorii|potreb_census|sigpipe-check' 824044041 -- .review/` → пусто;
- поиск по `Rev236|Adv236|Arch236|Impl236|Crit236|Rev178|Crit178|Arch178|Impl178|предмет 236|предмет 178` → пусто.

Открытых находок со `status: ready|partial`, относящихся к 236 или 178, нет. Мои советы этого вызова — в `.review/2026-12-03-2361.md` (status: ready); merge они не блокируют.

## Блоки

Нет.

## Советы (не блоки), с классом

**С-1. Независимость модели 178 — совет architect 178.** После ремонта `model()` = production C на COMPAT_BASE. Блоб 14bb9079… побайтно равен `scripts/check_consumers.sh` OBJECT, так что на этом дереве `--model` и `--repo` судят один текст. Независимо различают `--stabs` 4/0 и исторический контроль 3/11. Цель угрозы frozen 178 «от дрейфа модели после реализации» соблюдена: модель читается по полному SHA. Блоком это не является: обещание контракта не нарушено, различимость предъявлена. Более независимая форма — B + две адресные замены при библиотеках из COMPAT_BASE [INFERENCE, не прогонял]. Подробности — `.review/2026-12-03-2361.md`.

**С-2. Живая клетка 195 `--repo` красна на станционной истории — наблюдение.** Состояние существовало до переноса: одинаково на main 62e43a0e5 и на 51a9cd639. Форма вне CI. Ловец — architect 195 / orchestrator.

**С-3. Учёт: опечатка роли в задании.** `pre_judge setup --role adversary` на ветке reviewer дал JUDGE_BRANCH_MISMATCH rc 1. С `--role reviewer` → rc 0. Это не блок среды.

## Остатки

Строк `НЕ ЗАЩИЩАЕТ` с номером К-NN и ловцом reviewer во frozen 236 нет.

ОСТАТОК: К-06′ — не укусил. Дельта носителя против принятого 51a9cd639 не трогает ROOT, cd или `delivery_*` (п. 1, п. 4). lib_zones.sh, pre-push, check_zones.sh и done_contract.sh побайтно равны принятым.
НЕ ЗАЩИЩАЕТ: К-06′ — относительный ROOT при смене cwd внутри одного процесса в кеше DELIVERY_COMMIT_OK (scripts/lib_zones.sh, ключ "$root|$c"); принято словом владельца R-0457; ловец — reviewer при изменении присваиваний ROOT в потребителях шва или появлении cd в процессе-потребителе.
ОСТАТОК: НЗ-1 «компрометация origin/Git/PATH/CI и общего uid, подделка обоих имён» — не укусил. 20 коммитов диапазона author == committer, CI PR #1617 зелёный на OBJECT.
ОСТАТОК: НЗ-2 «семантически ошибочное действительное owner-решение/accept» — не укусил. Новой owner-поставки в дельте нет. 33c6b5768 (owner 228) — принятый коммит main, а не часть носителя.
ОСТАТОК: НЗ-3 «восстановление потерянного OBJECT, изменение кодового хеша, исчерпанный бюджет суда» — не укусил. Вызов 2/2 в пределах «1 полный + ≤1 scoped». done_contract.sh не тронут.
ОСТАТОК 178 НЗ «новые ошибки за пределами двух census-предикатов; ловец — 038/062/195 и reviewer» — не укусил. 062 даёт 8/8, 6/6, 6/6. Красное 195 `--repo` пре-существует (С-2).

## Паразитная сложность (050)

| Артефакт | (1) свойство | (2) состояние | (3) файлов на правку | (4) глубина | (5) потребитель / повтор | Класс |
| --- | --- | --- | --- | --- | --- | --- |
| probe.py 178: COMPAT_BASE + model()/install() из снимка | frozen 178 «от дрейфа модели: чтение по полному SHA»; без снимка библиотек `--repo` ложно красен 10/11 (своя мера) | константа SHA, явно в исходнике | 1 (probe.py); при следующем шве lib_zones — та же константа | интерфейс прежний (режимы W), меняется только источник | W --repo/--model/--stabs в CI l5 | ESSENTIAL (независимость модели — совет С-1) |
| probe.py 178: bare-origin в world() | работа окна 236 в мире 178 с удостоверенным origin/main вместо деградации | одноразовый каталог `<мир>-origin.git` рядом с миром в tmp | 1 | нет нового интерфейса | все 11 клеток | ESSENTIAL |
| SDACHA.md 178: раздел совместимости + строка двери Repo | лист сдачи: исполняемая таблица после реализации | нет | 1 | — | check_sdacha 178 | ESSENTIAL |
| CI-шаг `check:okna-istorii-236-family-selftest` (+ci-zamery, ci.yml) | лист 236 «Заявка CI», совет v1 С-4 | строка реестра + замер 490/486 | 3 (как у любого шага; генератор) | — | ci l5, gen_ci_steps --check rc 0 | ESSENTIAL |

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документ архитектуры и стандарт кода: `grep -nE 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` → пусто, rc 1. Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ: контракт 236 — «АРХИТЕКТУРА: не применимо — станционные Git-двери». Размещение: дельта переноса не вносит новых файлов production. Зависимости: lib_zones прежний. Писателей, операций и `bindings.json` нет. Долг не расширен. Diff модели 188 — L0: `ls tooling/checks/cli.js` → No such file, rc 2. Находок L1–L3 нет.
ПРОВОДКА: guard-каналы 236 (land_agent, check_consumers, check_charter, check_zones, done_contract) и guard 178 (check_consumers) существуют и подключены. Перенос их не отключил: CI-шаги 236 и 178 стоят в l5 и зелёные на PR. Дверь Provodka входит в `check_sdacha --run` 236 → rc 0.

## Карта классов

К-01: чисто — check_sdacha 236 --run rc 0 (двери=11 карта=17/17 дельта=4); B --repo 70/0, --model 70/0, --stabs 30/0, --catalog, --sintaksis rc 0; W178 --repo 11/0, --model 11/0, --stabs 4/0, --catalog, --sintaksis rc 0
К-02: чисто — контракты 236 и 178 на OBJECT побайтно равны frozen/contracts/236/1 и 178/1; ожидания клеток 178 не изменены (diff 2edf931db..15961180d)
К-03: чисто — регресс 224 --repo 100/0; 062 krasnye 8/8, 6/6, 6/6; 238 --repo 20/0; 195 --repo rc 1 пре-существует на main 62e43a0e5 и 51a9cd639 дословно
К-04: чисто — 15961180d ⊆ ЗОНА architect 178; db6f6fef3 ⊆ ЗОНА orchestrator 236; df0d744a7 — verdicts/review; 20 коммитов author==committer; merge сверены с merge-tree
К-05: чисто — пункты 1–6 задания исполнены командами с rc в разделах выше
К-06: чисто — production зоны = чистое 3-стороннее слияние принятого 51a9cd639 и main 62e43a0e5 (7/7 блобов SAME); дельты = принятые 228/178/238 по patch-id
К-07: чисто — B --model 70/0; W178 --model 11/0 (модель — снимок по SHA, совет С-1)
К-08: чисто — W178 контроль f021b3375~1 → 3 красных (large-start, large-middle, tree-required); своя echo-мутация → 2 красных (large-*); stabs 236 30/0
К-09: чисто — bare-origin мира 178 объявляет только базу до окна; draft-коммит судится, причины дословны; window-unavailable сохраняет причину
К-10: чисто — rc, хвосты и calls_delta приведены по каждой клетке-контролю; до ремонта своя мера 10/11 красных с calls_delta 0
К-11: чисто — SHA снимка и блобы сняты git до прогона; ожидания батарей в исходниках, не в выводе
К-12: чисто — настоящие git/bare-origin/CLI check_consumers, pinned shellcheck 0.11.0; двойников нет
К-13: н/п — новых credentials и секретов в дельте нет; ls-remote только к origin клона и локальным bare-origin миров
К-14: чисто — положительные клетки 178 (large-*, short-middle, large-end, tree-valid, empty-window, registrar) зелёные на OBJECT
К-15: чисто — 236: 70 клеток, 30 мутаций, 59 связей своей мерой (импорт модулей); 178: 11 клеток, 4 связи по исходнику probe.py
К-16: чисто — рисковый класс: scoped-вызов 2/2 после полного accept v1; остаток К-06′ проверен ловцом; советы в .review/2026-12-03-2361.md
К-17: н/п — продуктовая модель 188 не объявлена, tooling/checks/cli.js отсутствует

## Что НЕ запускал

- `check_no_leak --snapshot` и полный `check_zones.sh .` — запрещены заданием.
- `W178 --regression`, `--first-line`, `--diagnose` и `check_sdacha` 178 — вне списка п. 2. Лист 178 сообщает `--run` rc 0; своей мерой я его не повторял.
- `bash scripts/check_verdict_karta.sh . verdicts/review/contracts-236-impl-v2.md` запускается после коммита (см. доклад). Отказ двери по пути вердикта вне `verdicts/critic/` — ожидаемая граница И8.
