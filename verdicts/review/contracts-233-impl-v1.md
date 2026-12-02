accept
OBJECT=28742c76a40687e968584fc205180ab945f9183e
СУД: репо=dev-harness; предмет=233; фаза=impl-v1; роль=reviewer; вызов=1 (полный); модель-план=audit → @opus (фолбэк @gpt-sol), config/agent_models.json .roles.reviewer/.tiers.audit; модель-факт=anthropic/claude-opus-5-5; сессия=Reviewer233
архивная строка трассы моделей — не назначение; факт сверяется с назначением реестра audit=@opus

# 233 — суд реализации, reviewer, вызов 1 (полный, последняя сеть после accept Adversary233c)

Кандидат: OBJECT 28742c76a40687e968584fc205180ab945f9183e, ветка `wip/int-233/orchestrator-b`, PR #1560. Это стек поверх C122 877c6c339 ← M1 27cfc28ae. Контракт: `contracts/233-zamok-verdikt-impl-v.md`. Его блоб и семья `fixtures/workshop_project/zamok_impl_names_233/` на OBJECT равны `frozen/contracts/233/1`: `git diff --quiet frozen/contracts/233/1 28742c76a -- contracts/233-zamok-verdikt-impl-v.md fixtures/workshop_project/zamok_impl_names_233` дал rc 0. Вердикт адверсария `origin/wip/233/adversary:verdicts/adversary/contracts-233-impl-v1.md` (accept на этом OBJECT) прочитан первым.

Среда: одноразовый SSH-клон `<копия>/.rv233-scratch/clone`:
- `git clone ssh://git@github.com/a3ka/dev-harness.git`;
- `git fetch origin wip/int-233/orchestrator-b main wip/233/adversary`;
- `git checkout --detach 28742c76a…` (origin/main = b2f1d380c).
База для красного — `git worktree add --detach <scratch>/base 877c6c339`.

Итог: блоков нет. Дельта предмета — одна альтернатива glob в `verdict_sessii` и производный шаг CI. Своя мера подтверждает:
- красное→зелёное: 80/21 → 80/0;
- `--model`, `--stabs` (16/34/0), `--catalog` и `--sintaksis` зелёные;
- регресс 167/208/211/140/172/185/229 и parsing_hygiene зелёный;
- проводка, CI и PR привязаны к этому SHA.
К-09 разобран и признан остатком, а не нарушением И1/И2 (п. C).

## Проверки

**A. Область и атомарность.** `git log --no-merges --format='%h %an <%ae>|%cn <%ce> %s' 877c6c339..28742c76a`:
```
28742c76a orchestrator <orchestrator@dev-harness.local>|orchestrator <orchestrator@dev-harness.local> 233: шаг CI семьи check:zamok-impl-names-233-family-selftest (вес 25, замер 23 с: W --repo ./--model/--stabs/--catalog), gen_ci_steps --write — поверх C122
1ababc84d implementer <implementer@dev-harness.local>|implementer <implementer@dev-harness.local> 233: замок узнаёт вердикт фазы реализации (contracts-NNN-impl-v<K>.md)
```
author==committer в обоих коммитах. По одному коммиту на роль, у каждого префикс «233:».
- `git show --name-only 1ababc84d` → только `scripts/zamok_predmeta.sh` (зона implementer).
- `git show --name-only 28742c76a` → `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv` (зона orchestrator).
- `git diff --numstat 877c6c339 28742c76a`: `7 7 ci.yml`, `1 0 ci-steps.tsv`, `1 0 ci-zamery.tsv`, `7 1 zamok_predmeta.sh`. Ровно четыре файла.

Своя мера исполняемой дельты: `git diff -U0 877c6c339 28742c76a -- scripts/zamok_predmeta.sh | grep -E '^[-+][^-+]' | grep -vE '^[-+][[:space:]]*#'` → ровно одна пара −/+ строки 1882 (`case "$path" in …-v[0-9]*.md|…-impl-v[0-9]*.md)`) и один hunk `@@ -1876 +1876,7 @@ verdict_sessii()`. Остальные шесть + — комментарий. Вне этой строки `verdict_sessii` и дверь не изменены: мьютексы, TTL, START, D11/D9, санкции и ветвь БЛОК-СРЕДЫ (:1885, :1896-1901) нетронуты (И5). Строка совпадает байт в байт с `PATH_LINE` reference (`probe.py:21-23`).

Своя мера дельты CI: множество matrix-ключей между BEGIN/END GENERATED CI JOBS (083), до и после (`comm -3`): 139 → 140. Единственное отличие — `check:zamok-impl-names-233-family-selftest`, дублей нет. Остальная правка ci.yml — перераскладка лент генератором.

**B. Красное→зелёное (своя мера, батарея W = `fixtures/workshop_project/zamok_impl_names_233/red_zamok_impl_names_233.sh`).**
- ДО, база 877c6c339: `bash $B --repo .` → `CELLS=80 KRASNYE=21`, BASE_RC=1. Красные клетки:
  - 16 положительных `*-impl-{accept,FAIL}-{1,12}` × critic/critic-sol/adversary/reviewer;
  - `remote-only-impl`;
  - `alternate-subject-148/149/225`;
  - `normal-exit-impl`.
  В каждой `RELEASE_OUTPUT rc=0 … prichina=obryv_bez_verdikta`, ожидалось `verdikt_zakommiten`. Legacy-клетки и все 40 отрицательных — `ok`. Пересчёт по списку: 16+1+3+1 = 21; 32 положительных + 40 отрицательных + 8 особых = 80.
- ПОСЛЕ, OBJECT: `--repo .` → 80 строк `ok`, `CELLS=80 KRASNYE=0`, OBJ_REPO_RC=0.
- `--model` → `CELLS=80 KRASNYE=0`, MODEL_RC=0.
- `--catalog | cut -d' ' -f1 | sort | uniq -c` → `1 CATALOG`, `80 CELL`, `34 LINK`, CATALOG_RC=0.
- `--stabs` → `MUTANTS=16 LINKS=34 ZHIVYH=0`, STABS_RC=0, все LINK `caught`.
  - Пересчёт по выводу: 16 различных мутантов (legacy-only, impl-only, any-name, no-author, no-role, no-session, regex-session, no-object, substring-object, any-first, prefix-first, worktree-blob, always-verdict, always-abort, no-fetch, reviewer-wrong-directory).
  - Связей 2·13 + 3·2 + 2 = 34.
- `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash $B --sintaksis` → SINT_RC=0.

**Проверка не переписана под реализацию.** Семья и контракт между 877c6c339 и OBJECT не менялись (`git diff --quiet … -- fixtures/workshop_project/zamok_impl_names_233 contracts/233-…` rc 0). Implementer трогал только `scripts/zamok_predmeta.sh`. Последний коммит семьи — 975fc99bf (architect), до freeze.

**C. К-09 — главный смысловой вопрос.** Своя мера — `.rv233-scratch/k09.py` (scratch, не коммичу). Он импортирует `probe.py` и гоняет через настоящий `exercise()`: настоящий CLI `--osvobodit`, Git-мир, bare-origin. Вход — reviewer/FAIL/v1 с полным доказательством, шесть форм имени. Каждую форму проверял в обеих фазах на дверях OBJECT и базы. Сокращённая выдержка (опущены префикс `K09` и `verdicts/review/`):
```
== OBJECT door (rc=0)
legacy- canon      contracts-233-v1.md             -> verdikt_zakommiten
legacy- suffix     contracts-233-v1suffix.md       -> verdikt_zakommiten
legacy- double-ext contracts-233-v1.md.md          -> verdikt_zakommiten
legacy- nested     contracts-233-v1/nested.md      -> verdikt_zakommiten
legacy- no-digit   contracts-233-vX.md             -> obryv_bez_verdikta
legacy- impl-typo  contracts-233-implv1.md         -> obryv_bez_verdikta
impl-   canon      contracts-233-impl-v1.md        -> verdikt_zakommiten
impl-   suffix     contracts-233-impl-v1suffix.md  -> verdikt_zakommiten
impl-   double-ext contracts-233-impl-v1.md.md     -> verdikt_zakommiten
impl-   nested     contracts-233-impl-v1/nested.md -> verdikt_zakommiten
impl-   no-digit   contracts-233-impl-vX.md        -> obryv_bez_verdikta
impl-   impl-typo  contracts-233-implv1.md         -> obryv_bez_verdikta
== BASE 877c6c339 door (rc=0): legacy — те же 4×verdikt_zakommiten / 2×obryv_bez_verdikta; все шесть impl- -> obryv_bez_verdikta
```
Решение: нарушения обязательства нет.
- И1 требует именно Bash-шаблон `…-impl-v[0-9]*.md` «рядом с» прежним и прямо говорит: «весь прежний язык первого шаблона сохраняется». Целые версии названы только для «входов положительного канона».
- Замер показывает: язык impl-шаблона — точное зеркало языка legacy-шаблона, а тот принимал suffix/double-ext/nested уже на базе. Нового класса имён 233 не ввёл.
- Отвергнуть эти формы только у impl значило бы ввести асимметрию. Отвергнуть их в обоих шаблонах значило бы ужесточить прежний glob, а контракт это прямо запрещает («без ужесточения прежнего glob»).
- «Неизвестное имя» в И2 — имя вне двух шаблонов: no-digit и impl-typo отвергнуты.
- Доказательство И2 (автор-роль :1874, blob :1883, первая строка :1885, OBJECT :1886, роль :1889, сессия=holder :1890) для таких имён не ослаблено: ветвь общая для обеих форм. Отрицательные клетки обеих фаз зелёные, их стабы пойманы.
Остаток с ловцом записан: С-1 в `.review/2026-12-01-2331.md`.

**D. Регресс (scratch-клон на OBJECT, последовательно, по одной).**
- `bash fixtures/workshop_project/obryv_167/red_obryv_167.sh --repo .` → `MERGE overlap/registry_drop/partial/other_ref ok`, RC=0.
- 167 `--stabs` → `STAB allow_all overlap/registry_drop/partial caught`, `STAB no_ref other_ref caught`, RC=0.
- `bash fixtures/workshop_project/zamok_object_predok_208/red_zamok_object_predok_208.sh --repo .` → `SUBJEKT 208: KLETKI 35 KRASNYH 0`, RC=0.
- 208 `--model` → `MODEL 208: KLETKI 35 KRASNYH 0`, RC=0.
- 208 `--stabs` → `MODEL 208: KLETKI 35 KRASNYH 0` / `STABY 208: SVJAZI 73 ZHIVYH 0`, RC=0.
- `bash fixtures/workshop_project/d52_bootstrap_sudej_211/red_d52_bootstrap_sudej_211.sh --repo .` → `SUBJEKT 211: KLETKI 91 KRASNYH 0`, RC=0.
- `bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --repo .` → `… station-policy ok`, `KLETKI 139 KRASNYH 0`, RC=0.
- 229 `--stabs` → `STABY 41 SVJAZI 55 ZHIVYH 0`, RC=0.
- `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh` → `SUBJEKT: <клон>/scripts/zamok_predmeta.sh`, `STANCIONNYE: 45 клеток …`, `KLETKI 245 KRASNYH 0`, RC=0.
- 140 `--stabs` → `… SUBJEKT STAB x01-vsegda-puschem w26-rabochij-bez-isolated KRASEN`, `SUBJEKT_SVJAZI 212`, RC=0.
- `bash fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.sh` → `STAB allow_archive_worktree caught on archive_attached`, `STAB prefer_local caught …`, `STAB ignore_leak_rc caught …`, RC=0.
- `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo` (флаг без значения) → `185 local_fake ZELENO rc=1 …`, `185 missing_harness ZELENO rc=2 …`, `185 missing_harness_local_fake ZELENO rc=2 …`, RC=0.
- 185 `--stabs` → `185 mutant_fallback_to_local KRASNO rc=0 …`, `185 STAB fallback_to_local caught`, RC=0.
- Из строки регресса контракта: `bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta` → `БАТАРЕЯ zamok_predmeta: итог 4/4 классов закрыто`, PH_RC=0.
- `python3 fixtures/workshop_project/odin_agent_140/process_ekrany_140.py …` судьёй не выполнен: среда (UNSAFE_SESSION_ROOT). Защиту не обходил, TMPDIR не переопределял. Это НЕ БЛОК-СРЕДЫ. Опираюсь на свидетельство оркестратора `/tmp/dev-harness-verify/evidence-233/ekrany.log`:
  - строка 2: `HEAD=28742c76a40687e968584fc205180ab945f9183e origin/main=b2f1d380c`;
  - `F0_RESULTS CHECKS=33 BAD=0`, `process_ekrany_140 rc=0`, `185 --repo rc=0`, `172 rc=0`.
  Это свидетельство оркестратора, не мой прогон.

**E. Проводка и CI.**
- `bash scripts/gen_ci_steps.sh --check` → GEN_RC=0.
- `npm run -s check:ci-parity` → `… matrix-ключей: 47 … расхождений: 0`, PARITY_RC=0.
- `npm run -s check:ceilings` → `потолки в порядке`, CEIL_RC=0.
- `bash scripts/check_provodka.sh . contracts/233-zamok-verdikt-impl-v.md` → PROVODKA_RC=0 (stdout пуст).
- Шаг в `registry/ci-steps.tsv`: `check:zamok-impl-names-233-family-selftest 25 bash $B --repo . && bash $B --model && bash $B --stabs && bash $B --catalog`. Ровно четыре режима через `&&`, как требует «Правило доставки». Замер в `ci-zamery.tsv`: `25 23 0`.
- `gh pr view 1560` → `headRefOid=28742c76a40687e968584fc205180ab945f9183e`, `headRefName=wip/int-233/orchestrator-b`, OPEN, проверки `SUCCESS 16`, `SKIPPED 1`.
- `gh run view 46738360769` → `headSha=28742c76a…`, `conclusion=success`, `event=pull_request`, workflow `ci`.
- `bash scripts/ci_klass.sh dokaz 28742c76a40687e968584fc205180ab945f9183e` → `dokaz 28742c76a…`, DOKAZ_RC=0.

**F. Приёмка по смыслу.**
- `-impl-v<K>` распознаётся для critic/critic-sol/adversary/reviewer × accept/FAIL × v1/v12: 32 положительные клетки `--repo .` и `--model` зелёные.
- В этих клетках `exercise()` сверяет:
  - rc 0;
  - stdout — одна строка `OSVOBOZHDEN … prichina=verdikt_zakommiten`;
  - stderr пуст;
  - ledger append-only, ровно один RELEASE с полным адресом;
  - holder и mutex сняты.
  Это И3.
- remote-only (до двери объекта локально нет) и normal_exit — зелёные (И3/И4).
- `remote-unavailable`: rc 2 `NOT_IMPLEMENTED: judge refs недоступны`, ledger и holder без изменений.
- `living-holder`: rc 1 `ZAMOK_ZHIV`, состояние неизменно (И4).
- БЛОК-СРЕДЫ: ветвь :1896-1901 общая для обеих форм, и имя проверяется до неё (:1882). Матрицу валидного БЛОК-СРЕДЫ с impl-v1 при включённой политике 229 по четырём ролям выполнил Adversary233c (`envmatrix233.py` rc 0, `prichina=blok_sredy`). Сам этот прогон не повторял, сверил код: ветвь дельтой не изменена.
- Мьютексы, TTL, START и санкции не изменены (п. A).

## Блоки

Нет.

## Советы и остатки (не блоки) — `.review/2026-12-01-2331.md`

- С-1 (architect/owner, остаток К-09). Формы suffix/double-ext/nested принимаются обоими шаблонами; для legacy это было и до 233. Адресных клеток нет. Сужение шаблонов — отдельный предмет.
- С-2 (implementer, совет). Комментарий :1876-1881 перечисляет «первая строка accept|FAIL», а код :1885 принимает и БЛОК-СРЕДЫ. Расходится только описание, поведение верно.

ОСТАТОК: НЗ-1 «подделка Git-author/refs/PATH при общем uid» — не укусил. Дельта не трогает чтение автора (:1874) и обход refs (:1903-1904). Ловцы по контракту — изоляция, origin/CI, adversary/reviewer. Компрометацию общего uid покрытой не считаю.
ОСТАТОК: НЗ-2 «иные существующие дефекты поиска (история merge), содержание суда, политика БЛОК-СРЕДЫ» — не укусил в дельте. Обход `git log --all` / `diff-tree` прежний (:1903-1904), регресс 167/208/229 зелёный (п. D). Как ловец reviewer: новых дефектов поиска дельта не вводит. К-09 (язык имени) — С-1.
ОСТАТОК: НЗ-3 «недоступность трёх исходных продуктовых вердиктов (Adversary148C2/Reviewer149/Reviewer225d)» — мной не проверялся, ловец — сверка оркестратора с продуктовой историей. Синтетические `alternate-subject-148/149/225` за живые осечки не выдаю.
ОСТАТОК адверсария:
- К-08 — не укусил: 16 мутантов / 34 связи / 0 живых пойманы моим прогоном; две собственные мутации адверсария — его свидетельство.
- К-11 — не укусил в периметре: оракул — неизменяемый `Case` (`probe.py:60-70`) в памяти родителя до вызова, `exercise()` захватывает before ledger/holder заранее (`probe.py:128-203`).
- К-03 — регресс 167/208/229 зелёный своей мерой.
- К-09 — С-1.

Стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды.

## Паразитная сложность (050) по артефактам дельты

- Альтернатива glob в `verdict_sessii` (:1882):
  - (1) И1;
  - (2) нового состояния нет, исход виден в stdout/ledger;
  - (3) 1 файл;
  - (4) интерфейс двери не изменился;
  - (5) потребитель — W `--repo .` в шаге CI.
  ESSENTIAL. Комментарий +6 строк — см. С-2.
- Строка `registry/ci-steps.tsv`:
  - (1) «Правило доставки»;
  - (2) нет;
  - (3) ci-steps + производный ci.yml, как у всех семей;
  - (4) —;
  - (5) CI-шаг, gen/parity rc 0.
  ESSENTIAL.
- Строка `registry/ci-zamery.tsv`: (1) замер шага (ПЕРЕСЕЧЕНИЕ 114); (2) нет; (3) 1; (4) —; (5) gen_ci_steps. ESSENTIAL.
- Перераскладка `.github/workflows/ci.yml`: производный вывод генератора, не ручной артефакт; `gen_ci_steps --check` rc 0.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документа архитектуры и стандарта кода: `grep -nE 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` → пусто, rc 1. Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ:
- размещение: правка внутри существующей функции двери `scripts/zamok_predmeta.sh`;
- зависимости: новых нет;
- писатели ledger: не менялись, запись RELEASE прежняя;
- операции: одна альтернатива распознавания имени;
- `bindings.json`: в дереве нет;
- долг не расширен;
- diff модели L0: продуктовой модели 188 и `tooling/checks/cli.js` в дереве нет (`ls` rc 2), находок L1–L3 не заводил.

## Что НЕ запускал

- `process_ekrany_140.py` — среда, см. п. D; есть свидетельство оркестратора.
- `scripts/pre_critic.sh` и `check_sdacha.sh --run` — гейты формы до критика, дельта их входы не трогает.
- Матрица валидного БЛОК-СРЕДЫ при включённой политике 229 — свидетельство Adversary233c, см. п. F.
- Батарея 103 — запрещена заданием.
