accept
OBJECT=18c435b65d4c1a08b63639a8ac416712998aeb95
СУД: репо=dev-harness; предмет=087; фаза=реализация; роль=reviewer; вызов=scoped-повтор на тождественном дереве (И-9: перенос от architect-b); модель-план=config/agent_models.json roles.reviewer=audit → tiers.audit model=@opus, fallback=@gpt-sol; сессия=Rev087c; предыдущий=Rev087b accept на 615c0697ce9fcc9105a60303b48a32784d2175a0 (коммит вердикта 365aa0477, ветка wip/087/orchestrator-i1); адверсарий=Adv087c accept на этом OBJECT (коммит вердикта 084db6024, verdicts/adversary/contracts-087-v5.md).

БЛОКИРУЕТ: нет.
СОВЕТ: С-1 (ненаблюдаемые альтернативы зеркала), С-2 (остаток Adv087c: удаление ключа из общей `K10_KEYS`), С-3 (устаревшая ссылка `run_ci_lane.sh:89` в комментарии) — `.review/2026-11-27-0871.md`, status: ready.

## Граница суда

Судится только перенос итогового ремонта К10-исп из 615c0697c (identity architect-b, вне реестра ЗОНА) на OBJECT под identity architect и непосредственно зависимый регресс. Критерий, контракт, фикстуры и стабы судьёй не менялись. Порядок adversary → reviewer соблюдён: Adv087c accept на этом же OBJECT получен до вызова.

Расхождение во входе, отмечено: полное задание `/tmp/dev-harness-verify/zadanie-087-rev.md` называет OBJECT `3fc7b19c554bcb1f52c1dbeab72cbb3e7732f00b`, задание вызова — `18c435b65…`. Суд ведётся на 18c435b65 (HEAD `origin/wip/087/architect`). Оба коммита — architect|architect, родитель 165c27df3, одинаковое сообщение, дерево одно: `git rev-parse 3fc7b19c5^{tree} 18c435b65^{tree}` → дважды `842ad7d9332209ea9e418cc8ff54a65e7d1a89a0`; `git diff --stat 3fc7b19c5 18c435b65` пуст. Разнятся только даты коммиттера (12:10:21 против 12:11:11). Вердикт привязан к 18c435b65.

## Проверки

**1. База и HEAD.** `git remote add origin ssh://git@github.com/a3ka/dev-harness.git && git fetch origin wip/087/architect main wip/087/orchestrator-i1` → rc 0. `git switch -C wip/087/reviewer origin/wip/087/architect`; `git rev-parse HEAD origin/main` → `18c435b65d4c1a08b63639a8ac416712998aeb95`, `165c27df3d6b5faa9b5f3bc614ee4d12ff16d390`. `git log origin/main..HEAD` — один коммит:
```text
18c435b65d4c1a08b63639a8ac416712998aeb95 architect|architect 087: ремонт К10-исп (зеркало lane по классу ключа) — тот же итог, что 615c0697c (architect-b) + e5a6dbca6, под identity architect (И-9)
```

**2. Тождество файла.** `git rev-parse 18c435b65:fixtures/ci_b_087/red_ci_b_087.sh 615c0697c:fixtures/ci_b_087/red_ci_b_087.sh` → дважды `317edc9d687ad899fba04bc15ad40a7e401243c4`. `git diff --quiet 615c0697c 18c435b65 -- fixtures/ci_b_087/red_ci_b_087.sh` → rc 0 (пусто). Полнота переноса: `git rev-parse origin/main:fixtures/ci_b_087/red_ci_b_087.sh 006b258df:fixtures/ci_b_087/red_ci_b_087.sh` → дважды `40cc3d523669f637ed333722e57b1d5bbafeb268`, т. е. исходный файл на новой и старой базе один; `git diff --name-only 006b258df 615c0697c` → только этот файл. Ничего из цепочки e5a6dbca6+615c0697c не потеряно и не добавлено. `git merge-base --is-ancestor e5a6dbca6 origin/main` → rc 1: e5a6dbca6 в main не входил, поэтому дельта от main — сумма обоих коммитов: `git diff --stat origin/main 18c435b65` → `fixtures/ci_b_087/red_ci_b_087.sh | 10 +++++++++-`, 9+/1−, один hunk `@@ -560,7 +560,15 @@ K10I()`. Совпадает с прежней мерой Rev087b «от merge-base 006b258df до OBJECT: +9/−1».

**3. Identity и ЗОНА.** `git log -1 --format='%an <%ae>|%cn <%ce>' 18c435b65` → `architect <architect@dev-harness.local>|architect <architect@dev-harness.local>`. `git diff --name-only origin/main 18c435b65` → `fixtures/ci_b_087/red_ci_b_087.sh`. Живая заморозка: `git fetch origin 'refs/tags/frozen/contracts/087/*:refs/tags/frozen/contracts/087/*' --force` → rc 0; `git show 'frozen/contracts/087/1^{commit}:contracts/087-ci-b-klassy-izmenenij-hesh-koda.md' | grep -n '^ЗОНА'` →
```text
226:ЗОНА architect: contracts/087-ci-b-klassy-izmenenij-hesh-koda.md fixtures/_krasnye_087.sh fixtures/ci_b_087/ fixtures/parsing_hygiene_battery/profiles/ci_klass.sh NABLIUDENIA_ARCHITECT.md
228:ЗОНА implementer: scripts/ci_klass.sh … scripts/run_ci_lane.sh …
```
Правка ⊂ `fixtures/ci_b_087/` ЗОНЫ architect. Атомарность: один коммит, один предмет, ссылка на 087 в сообщении. Норма и контракт не тронуты.

**4. ОСТАТОК (контракт 192), проверен первым.** В frozen 087/1 строка `НЕ ЗАЩИЩАЕТ` с ловцом reviewer: «чтение учётного содержимого тяжёлым шагом через объекты git (`git show HEAD:<учётный путь>`) в обход strip — ловец ревьюер». К-ID у строки нет. ОСТАТОК: (без К-ID) — не укусил: дельта `red_ci_b_087.sh:564–571` только выбирает окружение запуска команды по классу ключа (`env -u GITHUB_EVENT_NAME` или прямой `bash -c`); чтения git-объектов и учётного содержимого не добавляет; `k10_tree`, `k10_cmd`, `K10_KEYS` не изменены (hunk один).

**5. Зеркало lane на новой базе.** На новой базе `scripts/run_ci_lane.sh` изменён (`git diff 006b258df origin/main -- scripts/run_ci_lane.sh`: только вставка блока 231 `ci_sreda_jsonschema.sh` до индекса); предикат классов не тронут. Своя мера (Python: регэксп + fnmatch по тексту файлов, не вывод батареи), cwd копии:
```text
K10_KEYS cardinality= 3
check:pokrytie-079-family-selftest => unset-event
check:ops-server-family-selftest => unset-event
check:runner-hygiene => preserve-event
unreachable literal alternatives= ['check:document', 'drill:contract-change']
declared stab calls= 31
lane alternatives: *-family-selftest|check:document|drill:contract-change
K10I alternatives: *-family-selftest|check:document|drill:contract-change
[exit=0]
```
Совпадает с мерой Rev087b (3 / 2 снимают / 1 сохраняет / 2 недостижимые / 31 стаб). Блок `ci_sreda_jsonschema.sh` — подготовка среды lane до ключей, не предикат события по ключу; К10-исп его не зеркалит и по 087 не обязан (И-7/И-8 говорят об учёт-независимости команд, не о среде jsonschema) — не находка.

**6. Приёмка: синтаксис.** cwd копии: `bash -n fixtures/ci_b_087/red_ci_b_087.sh` → `RC[bash-n]=0`.

**7. Приёмка: батарея на OBJECT.** cwd копии (HEAD=OBJECT, чистое дерево): `env TMPDIR=/tmp/dev-harness-verify VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck GITHUB_EVENT_NAME=pull_request GITHUB_ACTIONS=true CI=true bash fixtures/ci_b_087/red_ci_b_087.sh` → `RC[battery]=0`, wall 75.85 s. Существенные строки сырого вывода:
```text
батарея 087: субъект /home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/t696a43b15/m (subject)
  ok   К10 три ключа — step, не legkij
  ok   К10-исп три ключа без учётных путей
  ok   стаб legkij-tri-klyucha: пойман на K10 (… перенос в legkij пробивает бюджет 120 с (Р2-1)); диффпроба K11 subject зелена
  ok   стаб chitaet-uchet: пойман на K10I (на дереве без учётных путей (strip И-7) отказ — чтение учётного пути: check:pokrytie-079-family-selftest check:ops-server-family-selftest check:runner-hygiene); диффпроба K10 зелена
ИТОГ 087: клеток ok=110 КРАСНО=0; стаб-пак: поймано 31/31 (subject)
RC[battery]=0
```
Тот же итог, что у Rev087b на 615c0697c (clean218/cleanmain: ok=110 КРАСНО=0, 31/31).

**8. Своя мера счёта (B2d).** Скрипт `tmp/rev087c/probe.sh` (scratch в игнорируемом `tmp/` копии, не коммитится) — второй прогон той же батареи с тем же env, вывод подан в независимый Python-счётчик строк, не читающий счётчики ИТОГ: строки `  ok   стаб ` → пойманные стабы, прочие `  ok   ` → зелёные клетки, `КРАСНО` → красные.
```text
== clean OBJECT ==
RAW: ИТОГ 087: клеток ok=110 КРАСНО=0; стаб-пак: поймано 31/31 (subject)
independent_line_count green_cells=110 red_cells=0 caught_stabs=31 red_stabs=0
RC[clean]=0
```
Счётное утверждение «110 / 31» подтверждено другой мерой: строки наблюдений (110/0/31) и объявления стабов в исходнике (31, п. 5).

**9. Красное предъявлено на текущем OBJECT (sentinel, способ Rev087b).** Тот же скрипт: `git clone -q --no-hardlinks <копия> tmp/rev087c/sentinel-subject`, `checkout --detach 18c435b65…` (вывод `18c435b65d4c1a08b63639a8ac416712998aeb95`), после shebang `scripts/check_runner_hygiene.sh` вставлены точные байты sentinel из вердикта Rev087b:
```bash
if [ "${GITHUB_EVENT_NAME:-}" = pull_request ]; then cat ROADMAP.md >/dev/null || exit 1; fi
```
`git diff --stat` → `scripts/check_runner_hygiene.sh | 1 +`. Батарея OBJECT на этом субъекте, тот же env:
```text
RAW: КРАСНО: К10-исп три ключа без учётных путей: на дереве без учётных путей (strip И-7) отказ — чтение учётного пути: check:runner-hygiene
RAW: ИТОГ 087: клеток ok=109 КРАСНО=1; стаб-пак: поймано 31/31 (subject)
independent_line_count green_cells=109 red_cells=1 caught_stabs=31 red_stabs=0
RC[sentinel]=1
```
Красно ровно К10-исп, ровно с ключом `check:runner-hygiene`: PR-событие для runner-hygiene сохраняется, семейные ключи на sentinel не реагируют. Совпадает с sentinel218 Rev087b (109/1, 31/31, rc 1).

**10. Реальная lane на stripped-клоне OBJECT (lane-clean / lane-sentinel).** Первая попытка в `probe.sh` применила sentinel ДО strip: `ci_klass.sh strip` отказал `ОТКАЗ: рабочее дерево не равно HEAD (грязное): b' M scripts/check_runner_hygiene.sh\x00'`, `RC[strip]=1 test-ROADMAP=present`, после чего lane на нестрипнутом дереве зелена (`RC[lane-sentinel]=0`) — это ошибка порядка моей пробы, не свидетельство о кандидате; засчитан не она, а исправленный `tmp/rev087c/lane.sh` (свежий клон, strip на чистом HEAD, затем sentinel):
```text
18c435b65d4c1a08b63639a8ac416712998aeb95
HASH=1057f246e26837c74d334e78ee5c934efdd57208341709626f14b107ff130c02
strip: удалено учётных путей 2685, кодовое дерево H=1057f246e26837c74d334e78ee5c934efdd57208341709626f14b107ff130c02
RC[strip]=0 ROADMAP=absent
== lane clean stripped ==
check_runner_hygiene: ветви «all» зелены
замер: check:runner-hygiene 35
RC[lane-clean]=0
if [ "${GITHUB_EVENT_NAME:-}" = pull_request ]; then cat ROADMAP.md >/dev/null || exit 1; fi
== lane sentinel stripped ==
cat: ROADMAP.md: No such file or directory
lane: отказ ключа check:runner-hygiene (rc=1)
замер: check:runner-hygiene 0
RC[lane-sentinel]=1
```
Клетка (п. 9) и настоящая lane расходятся одинаково: на sentinel обе красны по `check:runner-hygiene`, на чистом stripped обе зелены. Совпадает с lane-clean218/lane-sentinel218 Rev087b. Строки `Killed setsid sleep 30` в stderr — штатные пробы runner-hygiene, как у Rev087b.

**11. Зависимый регресс.** cwd копии: `bash scripts/gen_ci_steps.sh --check` → вывод пуст, `RC[gen-check]=0`. `bash scripts/verify_ci_parity.sh` → `RC[parity]=0`, итоговая строка:
```text
workflow-команд: 19 · скриптов в приёмке: 86 · объявленных исключений: 28 · matrix-ключей: 47 · анти-плацебо-запусков: 2 · расхождений: 0
```
Числа равны строке Rev087b на 615c0697c (19/86/28/47/2/0).

**12. Остаток Adv087c и С-1.** С-1 — совет, не блок: альтернативы `check:document`/`drill:contract-change` в текущем составе не исполняются (п. 5), но точно повторяют lane; нарушения обязательства исполнения трёх назначенных ключей нет (пп. 7–10). Остаток Adv087c (удаление ключа из общей `K10_KEYS` обеими адресными клетками не обнаруживается) — мутация самой батареи вне дельты; на OBJECT константа содержит все три ключа (п. 5, cardinality=3) — нарушения обязательства не доказано, совет С-2. С-3 — косметика: комментарий `:564` ссылается на `run_ci_lane.sh:89`, на новой базе предикат на `:94–96` (на 006b258df case был на `:87`). Все три — `.review/2026-11-27-0871.md`.

## 050 — паразитная сложность

Артефакт: расширенная ветвь К10-исп (case по классу ключа), не новый скрипт/флаг/env/состояние. (1) И-7/И-8 frozen 087: команды тяжёлых ключей исполняются честно на дереве без учётных путей в той же среде, что lane; без зеркала события sentinel runner-hygiene не различается (п. 9). (2) Нового состояния нет; снятие `GITHUB_EVENT_NAME` локально для дочерней команды, отказ виден в выводе с именем ключа. (3) При правке предиката lane вместе меняются 2 файла (`run_ci_lane.sh` и батарея) — как и до диффа: клетка обязана зеркалить lane; дифф число не увеличил. (4) Интерфейс функции `K10I <S>` не вырос. (5) Потребитель — клетка К10-исп батареи 087, шаг `bash fixtures/_krasnye_087.sh` джобы obshchij. ESSENTIAL.

## ПРОВОДКА (038)

Guard `fixtures/_krasnye_087.sh` — барьер именно предмета 087, вызывает батарею 087; ПРОВОДКА-ЭНФОРСМЕНТ frozen обосновывает guard-only чистым энфорсментом механизма CI/ворот. Дельта ПРОВОДКУ не меняет. sourceCanon в 087 не объявлен — gate сверки неприменим.

СВЕРКА-АРХИТЕКТУРЫ: размещение — существующая probe-only семья `fixtures/ci_b_087/`; зависимости — существующие bash/env и команды реестра, новых нет; писатели — выбор env не пишет production/state; операции — прежнее построение stripped-копии и исполнение команд, изменён только выбор окружения по ключу; `bindings.json` на OBJECT нет и не вводится, `tooling/checks/cli.js` на OBJECT отсутствует; расширения долга нет; diff модели архитектуры отсутствует (L0), решения владельца не требуется.

СВЕРКА-СТАНДАРТОВ: `docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` на OBJECT отсутствуют (glob пуст). AGENTS.md §«Воркфлоу майлстоуна» (порядок adversary → reviewer, неизменность нормы) — соответствует; AGENTS.md §«Правила, каждое из которых уже стоило времени» п. 2 (результат — rc) — соответствует (`if !` → `bad`, rc 1); п. 3 (красное) — соответствует (п. 9–10); п. 4 (другая мера) — соответствует (пп. 5, 8); п. 9 (вердикт закоммичен) — этот файл.

## Что НЕ запускал

- CI на OBJECT: `gh pr list --repo a3ka/dev-harness --head wip/087/architect --state all` → единственный PR #110 MERGED с headRefOid 56644c8e5…, PR с head 18c435b65 нет — статус CI этого OBJECT не наблюдался; CI PR 1452 относится к 615c0697c и на этот OBJECT не переносится.
- Батарею на дереве 218 и историческом main 006b258df (clean218/cleanmain Rev087b): заменены пробами на самом OBJECT (пп. 7–10), дающими те же результаты.
- Полные батареи на мутантах `K10_KEYS` (остаток Adv087c) — результат функций взят из вердикта Adv087c, не воспроизводился.
- Repo-wide регресс, `--model`-режим батареи, CI соседних контрактов, живую приёмку А7 — вне scoped-повтора.

## Итог

Перенос тождественен (blob 317edc9d6, пустой дифф, полная сумма e5a6dbca6+615c0697c на той же исходной версии файла), identity architect, правка ⊂ ЗОНА architect 087. Приёмка на OBJECT зелёная (110/0, 31/31, gen-check rc 0, parity 0 расхождений), красное sentinel предъявлено на самом OBJECT одновременно в клетке и lane. Блокирующих находок нет; советы С-1..С-3 — в `.review/2026-11-27-0871.md`. Accept относится только к OBJECT 18c435b65; изменение поведения, критерия или границы риска делает его неприменимым.
