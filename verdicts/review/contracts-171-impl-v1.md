accept
OBJECT=a53c8c9602327be636bc099239fc8eb6a725754c
СУД: репо=dev-harness; предмет=171; фаза=impl-v1; роль=reviewer; вызов=1 (полный); модель-план=audit → @opus (фолбэк @gpt-sol), config/agent_models.json .roles.reviewer/.tiers.audit; модель-факт=anthropic/claude-opus-5-5; сессия=Reviewer171
архивная строка трассы моделей — не назначение; факт сверяется с назначением реестра audit=@opus
Находки: `.review/2026-12-02-02.md` (status: ready)

# 171 ODIN-KLASS — суд реализации, reviewer, вызов 1 (полный)

Кандидат: OBJECT a53c8c960, ветка `wip/int-171/orchestrator-n`, PR #1576. Стек int-формой поверх main. Дельта предмета — `git diff 0fb6e5d43 a53c8c960` (BASE = `a53c8c960~2` по first-parent).

Контракт и семья на OBJECT равны frozen:
- `git diff --quiet frozen/contracts/171/1 a53c8c960 -- contracts/171-odin-klass-povtor-klassa-nahodki.md fixtures/workshop_project/klass_nahodki_171` → rc 0;
- то же между BASE и OBJECT → rc 0.

Предыдущий суд — accept критика (`verdicts/critic/contracts-171-v1.md`, Crit171f, OBJECT 32a5f33d7).

Среда: одноразовый SSH-клон `<копия>/.rv171-scratch/clone`:
- `git clone ssh://git@github.com/a3ka/dev-harness.git`;
- `git fetch origin wip/int-171/orchestrator-n main`;
- `git checkout --detach a53c8c960…`.

origin/main = 90d0db7ef. Он не предок OBJECT (`merge-base --is-ancestor` rc 1): main ушёл вперёд после сборки стека. База для красного: `git worktree add --detach <scratch>/base 0fb6e5d43`. Батареи и двери шли строго по одной. Живой state станции не читался на запись: ledger `32bcfd57/zamok/uchet.jsonl` только скопирован (`cp`) в scratch.

**Итог.** Блоков к реализации нет. Своя мера подтверждает:
- И1–И6 — на настоящем Git, собственными пробами, не только батареей;
- красное→зелёное 43/43 → 43/0;
- `--model`/`--stabs`/`--catalog`/`--sintaksis` зелёные;
- регресс 054/175/193/208/226/229 зелёный, 055 совпадает с базой;
- проводка, gen_ci, CI и PR привязаны к этому SHA.

Главная находка — **Н-1, предусловие rollout, а не дефект реализации**. На настоящей истории и копии живого ledger helper отдаёт rc 2 всем новым судьям. Причина — committed FAIL `a2e3f4ea7` с картой вне грамматики. Литерально это И4, но запись арбитра этот отказ не снимает. Решение владельца/architect нужно до установки ядра в живой state (п. G).

## Проверки

**A. Область и атомарность.** `git log --no-merges --format='%h %an <%ae>|%cn <%ce> %s' 0fb6e5d43..a53c8c960`:
```
933c39dcc implementer|implementer 171: ops/server/user/orch-tablo — профиль спрашивается только при непустых фактах отставания (гермeтичность батареи 175)
c807b809f implementer|implementer 171: scripts/profile_resolver.sh - behindWarningCommits одной стадией в единственном jq слияния (шов батареи 226)
b46d70113 implementer|implementer 171: scripts/profile_resolver.sh — merged.git.behindWarningCommits без правки якорного git/ci-блока (054 m7)
d2ca270fa implementer|implementer 171: scripts/lib_klass_nahodki.py — шапка НЕ БАРЬЕР (классификатор антиплацебо)
e5cd8bab5 orchestrator|orchestrator 171: шаг CI семьи check:klass-nahodki-171-family-selftest (вес 110, …)
c845a3698 implementer|implementer 171: табло — показ отставания по веткам предметов в работе, остальные счётчиком
e8003eb33 implementer|implementer 171: ODIN-KLASS — общий class-check дверей (pre_critic/pre_judge/--sudit) и сигнал отставания ветки
```
- Везде author==committer (`…@dev-harness.local`), префикс «171:».
- Пути по `git show --stat`:
  - implementer — только файлы своей ЗОНЫ: lib_klass_nahodki.py, pre_critic.sh, pre_judge.sh, zamok_predmeta.sh, profile_resolver.sh, orch-tablo, harness-project.json, roles/orchestrator.md, .omp/agents/orchestrator.md;
  - orchestrator — только ci.yml, ci-steps.tsv, ci-zamery.tsv.
- `git diff --numstat` — ровно 12 файлов, +501/−13: ci.yml 7/7, .omp 8/0, orch-tablo 112/0, ci-steps 1/0, ci-zamery 1/0, harness-project.json 1/1, roles 8/0, lib 258/0, pre_critic 26/2, pre_judge 22/3, profile_resolver 34/0, zamok 23/0.
- Своя мера «прежние ветви не изменены» (`git diff -U0 … -- scripts/ ops/ roles/ .omp/ | grep '^-[^-]'`) — ровно 5 удалённых строк:
  - две строки usage pre_critic (+`[--sostojanie S]`);
  - шапка и usage prepare (+`[--role ROLE]`);
  - строка `MODE=…` (+`ROLE171='critic'`).
- profile_resolver, zamok, orch-tablo, roles — только добавления. Исполняемых добавленных строк без комментариев: pre_critic 12, pre_judge 12, zamok 11, profile_resolver 14.
- ПЕРЕСЕЧЕНИЯ всех 12 файлов названы в контракте. Дрейф реестра — Н-5.

**B. Красное→зелёное (W = `fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh`).**
- ДО, `git checkout --detach 0fb6e5d43`, `bash $W --repo .` → rc 1, `KLETKI=43 ZELENYE=0 KRASNYE=43`:
  - 37 клеток `CAPABILITY_ABSENT` (lib/`orch-tablo --behind`/`использование:`);
  - prepare `RESULT_DIAG 'ОТКАЗ: VETKA_NET_LOKALNO…' != 'ОТКАЗ: ODIN_KLASS К-06'`;
  - precritic `RESULT_DIAG 'использование: pre_critic.sh [--repo R] …'`;
  - spawn-wiring `RESULT_RC 0!=1; stdout='PUSCHEM Judge363 …'`.
- ПОСЛЕ, OBJECT:
  - `--repo .` → rc 0, `KLETKI=43 ZELENYE=43 KRASNYE=0` (28 с);
  - `--model` → rc 0, 43/43/0 (24 с);
  - `--stabs` → rc 0, `STABS=20 BINDINGS=28 ZHIVYH=0` (39 с), каждая связь `POIMAN <мутант> <клетка> RESULT_RC|RESULT_DIAG|RESULT_STDOUT`;
  - `--catalog` → rc 0, `CELLS=43 STABS=20 BINDINGS=28`;
  - `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck $W --sintaksis` → rc 0, `SYNTAX rc=0`.
- `python3 fixtures/workshop_project/klass_nahodki_171/context.py` → **rc 1**, `FROZEN_ZONE_ROWS=2533 OVERLAPS=173 MISSING=8` (233/234/235/237). На базе 0fb6e5d43 то же, rc 1, значит дельта ни при чём. У критика при freeze было `2433/165/0`. Это дрейф frozen-реестра, остаток architect — Н-5.
- Проверка не переписана под реализацию: семья и контракт после freeze не менялись (см. шапку), implementer фикстур не трогал. `lib_klass_nahodki.py` против reference (`diff`):
  - та же логика `check()`;
  - отличия: шапка НЕ БАРЬЕР и докстринг; `history()` одним `git log --name-only`; `blob_stream()` одним `cat-file --batch` (удалённый путь пропускается, reference падал бы rc 2); таймаут 60; HARNESS_PROJECT_LAYER_ROOT по умолчанию — repo;
  - короткое замыкание «нет `harness.project.json` → rc 0» — Н-3.

**C. Свои пробы инвариантов (настоящий Git, production-двери OBJECT).** Пробы: `.rv171-scratch/probe_rv.py` и `.rv171-scratch/probe_profile.py`. Миры строит `world()/verdict()` из probe.py семьи, только конструкция; судят production-двери. Сокращённый вывод:
```
PROBE repeat: rc=1 stderr=['ОТКАЗ: ODIN_KLASS К-06']                      | repeat-arbiter: rc=0
PROBE critic+reviewer-two-subjects (--role adversary): rc=1 ОТКАЗ: ODIN_KLASS К-06
PROBE receipt-reversed-order: rc=0 | receipt-then-third-subject: rc=0 | receipt-then-new-fail-same-subject: rc=0
PROBE receipt-same-subject-shas: rc=1 ОТКАЗ                               | fail-file-deleted-later: rc=1 ОТКАЗ
PROBE arbiter-record-malformed: rc=2 NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE Expecting property name…
PROBE profile-broken: rc=2 …UNAVAILABLE TOOL_UNAVAILABLE … файл не JSON   | state-missing: rc=2 STATE_UNAVAILABLE
PROBE ledger-absent: rc=0                                                  | profile-absent: rc=0  (Н-3)
PROBE ledger-nonobject: rc=1 Traceback … AttributeError: 'list' object has no attribute 'get'  (Н-2)
PROBE evidence-on-branch: rc=1 → evidence-branch-deleted: rc=0  (Н-4)
PROBE prepare-reviewer: rc=1 stderr='ОТКАЗ: ODIN_KLASS К-06\n' stdout='' head_same=True ledger_same=True
PROBE prepare-role-outside (--role implementer): rc=2 'использование:'
PROBE precritic-sostojanie: rc=1 stderr='ОТКАЗ: ODIN_KLASS К-06\n'
PROBE precritic-no-state: rc=1 'ОТКАЗ: precision-gate красен: …' (форма, не ODIN_KLASS)
PROF repo-true/repo-string/repo-neg/repo-frac/repo-null/layer-true: rc=1 'profile ОТКАЗ: значение вне алфавита: behindWarningCommits'
PROF repo-zero: rc=0 merged=0 | repo10-layer50: merged=10 | layer-only7: merged=7 | both-absent: KEY_ABSENT | repo-float-int 50.0: rc=0 (Н-9)
PROF unknown-repo-git-key / unknown-layer-git-key: rc=0 'профиль ПРЕДУПРЕЖДЕНИЕ: неизвестный ключ …' (М-0 прежний)
TABLO no-origin-main: rc=2 'NOT_IMPLEMENTED: BEHIND_UNAVAILABLE REF_UNAVAILABLE' refs_same=True
TABLO ahead-only (5 впереди, 0 позади, порог 2): rc=0 out='' | missing-branch: rc=2 REF_UNAVAILABLE
```
Сверка по пунктам:
- **И1.**
  - Повтор считается по двум разным subjectId. Это видно по `repeat` и по роли critic+reviewer.
  - Один предмет повтора не даёт: `receipt-same-subject-shas` и battery same-subject.
  - Совпадение автора с START holder/rol/subjectId/OBJECT — `lib_klass_nahodki.py:205-208`.
  - Путь вердиктов берётся из резолвера (`project-paths` в W).
  - Удаление файла не стирает доказательство.
- **И2.**
  - Отказывают все три двери; arbiter проходит.
  - prepare отказывает до публикации ветки; HEAD и ledger неизменны.
  - В `--sudit` проверка стоит в проходе 1 — до мьютексов (`zamok_predmeta.sh:1472-1476` против первого `mutex_zajavit` на `:1555`), D11 и START.
  - pre_critic без state не выполняет class-check.
- **И3.**
  - Порядок SHA неважен.
  - Новый FAIL того же предмета и третий предмет после записи остаются сняты: «до конца scope».
  - Чужие автор/scope/класс/путь, незакоммиченная запись и чужие доказательства не снимают отказ — 24 клетки W `--stabs` пойманы.
- **И4.** Битый профиль, state, запись и JSON ledger дают rc 2. Исключения: ledger с не-объектом (Н-2) и отсутствующий профиль (Н-3).
- **И5.**
  - Алфавит соблюдён: boolean/строка/отрицательное/дробное/null отказываются.
  - Поле репо перекрывает слой; если нет ни того, ни другого, ключа нет.
  - Стартовые 50 стоят в `registry/harness-project.json`. В коде табло числа нет: `grep -n '50' ops/server/user/orch-tablo` даёт только комментарий «579 refs».
  - Табло считает отставание, а не опережение. Недоступность — rc 2, не ноль. refs не меняются.
- **И6.**
  - Правило одно: `behind_limit` → `behind_line`. `--behind` и показ различаются только источником факта.
  - Своя мера равенства: все 645 refs `origin/wip/*` клона дают одинаковые `%(ahead-behind:origin/main)` и `rev-list --count ref..origin/main` (`REFS=645 DIFF=0`). За порогом 50 из них 588. См. Н-8.
  - Прежний `git fetch --tags` табло (`orch-tablo:170`) — не дельта; сам расчёт fetch не делает.

**D. Регресс (scratch-клон на OBJECT, по одной).**
- 054, первый прогон: `bash fixtures/_krasnye_054.sh` → rc 1, `054-батарея ОТКАЗ: ЧЕСТНАЯ ЧАСТЬ: клетка b11m красная`. Это гонка RACE_N=128: под нагрузкой не было ни одной утечки.
- 054, повторы: на OBJECT → `b11m: ok=30 refused=93 leak=5`, `итог 054: rc=0`; на базе → `leak=6`, rc 0. Флак среды, а не 171 (Н-7). Якорь m7 цел: в `profile_resolver.sh` дельта только добавляет строки.
- 055: `bash fixtures/_krasnye_055.sh` печатает `итог 055: rc=1` (обёртка выходит с rc 0). Набор красных c4…c12 на OBJECT и на базе 0fb6e5d43 одинаков — известный остаток п. F, не ключ CI.
- CI-ключ резолвера `npm run -s check:antiplacebo -- --scope profile_resolver` → rc 0 (19 с).
- 175: `$B --repo . && --model && --stabs` → rc 0 (1 с). Строки `175 … KRASNO` — это поимки стабов в `--stabs`.
- 193: `--repo . && --model && --stabs` → `ИТОГ 193: rc=0 OBMANOK=59 POIMANY=59 ZHIVYH=0` (279 с).
- 208: → `SUBJEKT 208: KLETKI 35 KRASNYH 0`, `MODEL 208: KLETKI 35 KRASNYH 0`, `STABY 208: SVJAZI 73 ZHIVYH 0`, rc 0 (43 с).
- 226 (`--repo . && --model && --stabs && --catalog && --sintaksis`) → `KLETKI 954 KRASNYH 0 SVJAZI 79 ZHIVYH 0`, `KLETKI 954 STABY 61 SVJAZI 79`, `REPAIR_STABY 2 SVJAZI 2 ZHIVYH 0`, rc 0 (393 с). Шов 226 цел.
- 229 (`--repo . && --stabs && --sintaksis`) → `STABY 41 SVJAZI 55 ZHIVYH 0`, `KLETKI 139 STABY 41 SVJAZI 55`, rc 0 (765 с):
  - D11/OBJECT_UZHE_SUZHEN и ARBITRATION_REQUIRED/BUDGET_EXHAUSTED ловят свои стабы — предупреждающий бюджет сохранён;
  - чужие клетки не переписаны: fixtures вне 171 дельтой не тронуты.
- Шаг 171 `check:klass-nahodki-171-family-selftest` прогнан теми же пятью командами (п. B), но с pinned shellcheck вместо curl.
- `process_ekrany_140.py` не выполнялся: 140 этой дельтой не затронут, задание его к прогону не требовало.

**E. Двери формы (по одной).**
- `bash scripts/check_spec_ready.sh . contracts/171-…` → `OK`, rc 0 (2 с).
- `bash scripts/check_provodka.sh --grammar . contracts/171-…` → rc 0; без `--grammar` → rc 0.
- `SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/171-…` → `КРИТИК: дверь зелёная`, rc 0 (29 с).
- `bash scripts/check_precision_gate.sh . contracts/171-…` → `OK`, rc 0 (22 с).
- `bash scripts/gen_ci_steps.sh --check` → rc 0.
- `bash scripts/check_sdacha.sh . contracts/171-… --run` → **rc 1**, `ОТКАЗ: строка 16: фактический rc=1 ≠ заявленного 0: fixtures/workshop_project/klass_nahodki_171/context.py`. Два прогона: 72 с и 91 с (load ≈ 11–13/16).
  - Своя мера — поштучный прогон рядов «## Двери» тем же способом (`.rv171-scratch/sdacha_doors.sh`: argv без оболочки, `SDACHA_OKRUG=1`, потоки в /dev/null):
    - ряд 15 Red-before (`--repo .`, заявлено 1) → fact=0: ожидаемый переворот после реализации;
    - ряд 16 → fact=1;
    - остальные — как заявлено (Sintaksis без `VALIDATE_STD_SHELLCHECK` → 2, это среда моего прогона).
  - Почему сама дверь прошла ряд 15 и встала на 16, своей мерой не объяснил (`TMPDIR`/`SDACHA_OKRUG`/`GIT_CONFIG_*` повторены — rc 0).
  - Лист — до-реализационный артефакт architect. На OBJECT он красен по рядам 15/16, а не из-за production. Остаток с ловцом architect (Н-5), не блок (testFinding=residual).

**F. Проводка и CI.**
- guard `fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh` существует и подключён шагом `check:klass-nahodki-171-family-selftest` (вес 110). Шаг — ровно `--repo . && --model && --stabs && --catalog && --sintaksis`, как требует «Батарея и приёмка». Замер `ci-zamery.tsv`: `110 107 0`.
- role-норма — дословная строка ПРОВОДКА: `grep -c` даёт 1 в `roles/orchestrator.md`, в `.omp/agents/orchestrator.md` и в контракте.
- ПРОВОДКА-ЭНФОРСМЕНТ честен: class-check и табло — механика, role-канал — созыв арбитра и обновление после done. Это поведенческая норма, и она идёт role-каналом (038 соблюдён).
- `gh pr view 1576` → `headRefOid=a53c8c9602327be636bc099239fc8eb6a725754c`, `headRefName=wip/int-171/orchestrator-n`, OPEN.
- `gh api …/actions/runs/46885451177` → `run_attempt=2`, `conclusion=success`, `head_sha=a53c8c960…`, `event=pull_request`.
  - **Attempt 1 этого run — failure** (job 143475434418: `083-Г11: ok=21 FAIL=1`, `lane: отказ ключа check:ci-family-selftest (rc=1)`).
  - Предыдущий run 46883275900 на том же SHA тоже failure: тот же ключ и `legkij` → `check:contract-frozen` → `PR_WINDOW_BASE_UNTRUSTED`.
  - Слова задания «attempt 1, success» неверны (Н-6). Флак 083-Г11 вне зоны 171.
- `bash scripts/ci_klass.sh dokaz a53c8c960…` → `dokaz a53c8c9602327be636bc099239fc8eb6a725754c`, rc 0.
- Правки CI 171c/d проверки не ослабили:
  - d2ca270fa — шапка «НЕ БАРЬЕР» по устоявшейся конвенции субъекта семейной батареи (≈60 файлов `scripts/` с той же шапкой; приёмка — W);
  - b46d70113/c807b809f — отдельная стадия jq после якорного блока `git:/ci:`, 054 m7 и 226 зелёные;
  - 933c39dcc — табло спрашивает профиль только при непустых фактах; 175 зелёный.
  Зону implementer ни одна из них не покидает.

**G. Rollout (оценка по п. F задания) — Н-1.** Своя мера на реальных данных:
- `cp /home/harness/.local/state/dev-harness-sessions/32bcfd57/zamok/uchet.jsonl <scratch>/livestate/` (321 строка, 75 судейских START `dev-harness`);
- `python3 scripts/lib_klass_nahodki.py --repo . --sostojanie <scratch>/livestate --role critic|reviewer|arbiter`:
```
NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE KARTA_INVALID статус вне алфавита (чисто|блок|н/п|ссылка) или нет « — »: К-05: чисто по дельте — вход: критерии приёмки frozen не менялись, …
role=critic rc=2 ms=1179 | role=reviewer rc=2 ms=1181 | role=arbiter rc=0 ms=87
```
- Источник: `a2e3f4ea7` (critic|critic, 2026-11-29 21:52Z, на main) `verdicts/critic/contracts-090-v2.md`. Первая строка FAIL, `сессия=Crit090v2`, OBJECT e273cd799… — совпадает со START живого ledger. Строка карты 29 вне грамматики `karta_proverit`, хотя grammar 193/3 заморожена 2026-11-20.
- Если эту карту пропустить (обёртка над `karta`, только в scratch), тот же scope даёт `ОТКАЗ: ODIN_KLASS К-03,К-04,К-07,К-08,К-09,К-10`. Задействованы 9 карт FAIL: 016-v5, 122-v7, 140-v8, 178-v1 и 178-v1-vyzov1-fail, 218-impl-v4, 234-v1, adversary 234-impl-v1, reviewer 234-impl-v2.

Вывод:
- Реализация верна И4 буквально, reference ведёт себя так же. Обещание rollout в свежем SOST выполнимо: модель W и мои пробы это показывают.
- В живом SOST после установки любой новый содержательный суд получит rc 2. Запись арбитра это не снимет: KARTA_INVALID поднимается раньше учёта записей.
- Нарушения обязательства реализацией нет, поэтому accept, а не FAIL. Решение (ротация SOST при установке либо v+1 о картах вне грамматики) — владелец/architect до rollout. Ловец — orchestrator.
- Время helper на полной истории — ≈1,2 с.

## Блоки

Нет.

## Находки (не блоки) — `.review/2026-12-02-02.md`

- Н-1 (orchestrator → владелец/architect, предусловие rollout): rc 2 в живом scope из-за карты `a2e3f4ea7`; арбитр снять не может (п. G).
- Н-2 (implementer, совет): строка ledger — не объект, или `object: null` у совпавшего START → traceback, rc 1 вместо rc 2 (И4). Писателей таких строк в харнессе нет.
- Н-3 (orchestrator/architect, остаток): нет `harness.project.json` → rc 0 (reference: rc 2). Согласовано с прежним режимом замка; repoId профиля == basename origin проверять при rollout в mob/back/agent.
- Н-4 (orchestrator, остаток): доказательство живёт на refs; удаление ветки снимает повтор.
- Н-5 (architect, остаток теста): context.py rc 1 (MISSING=8) на OBJECT и базе; лист СДАЧА красен рядами 15/16; `check_sdacha --run` rc 1.
- Н-6 (orchestrator, поправка счёта): run 46885451177 success на attempt 2; attempt 1 и run 46883275900 красны флаком 083-Г11 (+ PR_WINDOW_BASE_UNTRUSTED).
- Н-7 (orchestrator, остаток среды): флак b11m у 054; 055 rc 1 совпадает с базой.
- Н-8 (implementer, совет 050): у табло два источника факта при одном правиле; равенство 645/645.
- Н-9 (architect/владелец, вопрос): `50.0` принимается как целое.

ОСТАТОК: НЗ-1 «неверная классификация судьёй / необязательная отсутствующая карта (cognitive-only; ловцы 192/193, reviewer/arbiter)» — **укусил на данных станции**: committed FAIL `a2e3f4ea7` с картой вне грамматики делает class-check недоступным (rc 2) в живом scope (Н-1). Место в диффе: `lib_klass_nahodki.py:136-142` (KARTA_INVALID), вызов `:214`. В дельте отсутствующая карта пропускается (`:212-213`), догадки нет.
ОСТАТОК: НЗ-2 «внешний запуск LLM мимо ядра / подмена Git/PATH/state/авторства одним uid» — не укусил в периметре дельты. Но автор записи арбитра проверяется только по `%an` (`:90`, `:191`): `user.name=arbiter` под общим uid подделывается так же, как авторство судей в 208/233 — прежняя граница. Ловцы — стражи/изоляция/reviewer.
ОСТАТОК: НЗ-3 «два уже начавшихся суда до второго committed FAIL» — не укусил: отказ только для новых спавнов (проход 1 `--sudit`), запущенные не отменяются. Ловцы — замок/оркестратор.
ОСТАТОК: НЗ-4 «непослушание роли обновлению/решению арбитра (cognitive-only)» — не укусил: норма доставлена дословно в `roles/orchestrator.md:485-489` и `.omp/agents/orchestrator.md:488-492`. Поведение LLM механикой не доказывается — ловец журнал обменов/reviewer rollout.

Стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды.

## Паразитная сложность (050) по артефактам дельты

- `scripts/lib_klass_nahodki.py` (258 строк):
  - (1) «Frontier»: общий helper, И1–И4;
  - (2) состояния не вводит, только читает ledger/Git; исход — rc и одна строка stderr;
  - (3) правило в одном файле, двери держат только вызов;
  - (4) интерфейс — три аргумента и rc 0/1/2, за ним история Git, карта и схема записи: модуль глубокий;
  - (5) потребители — три двери и W.
  `history()/blob_stream()` против поштучного plumbing reference дают ≈1,2 с на полной истории. ESSENTIAL.
- Обёртка `klass171()` ×3 (pre_critic/pre_judge/zamok по 4–5 строк, шов «нет файла → rc 0»):
  - (1) И2;
  - (2) нет;
  - (3) при смене CLI helper менять 3 файла;
  - (4) мелкая, но это вызов, не правило;
  - (5) клетки prepare/precritic/spawn-wiring.
  Тихий rc 0 без helper — совместимость pinned-копий дверей в чужих батареях, иначе их регресс краснеет. ESSENTIAL; совет — не расширять.
- `pre_critic --sostojanie`, `pre_judge prepare --role`: (1) И2 дословно; (2) аргумент виден в argv; (5) клетки precritic/prepare-arbiter. ESSENTIAL.
- `profile_resolver.sh` (две строки схемы, валидатор, стадия слияния):
  - (1) И5;
  - (2) нет;
  - (3) схема, валидатор и слияние в одном файле — это 3 места против 2 у `canonicalRemote`; третье вынуждено якорем 054 m7;
  - (5) клетки behind-*.
  ESSENTIAL.
- `registry/harness-project.json` `behindWarningCommits: 50`: (1) И5 «стартовое 50 в registry»; (5) показ табло. ESSENTIAL.
- `orch-tablo` (`behind_limit/behind_fact/behind_facts/behind_line`, режим `--behind`, блок показа): (1) И5/И6; (5) клетки behind-*, 175. `behind_facts` — второй источник факта, см. Н-8. Совет, не блок: недостающего свойства нет, равенство 645/645.
- Норма `roles/orchestrator.md` и `.omp/agents/orchestrator.md`: (1) ПРОВОДКА role; (3) производная пара, как у всех норм. ESSENTIAL.
- Строки `registry/ci-steps.tsv`/`ci-zamery.tsv` и перераскладка `ci.yml`: (1) «Orchestrator подключает CI selftest»; (5) CI. `ci.yml` — вывод генератора, `gen_ci_steps --check` rc 0. ESSENTIAL.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документа архитектуры и стандарта кода: `grep -nE 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` → пусто, rc 1. Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ:
- размещение: новый helper `scripts/lib_klass_nahodki.py` назван контрактом, вызовы — в существующих дверях;
- зависимости: Git, jsonschema (предпосылка контракта), штатные `profile_resolver.sh` и `lib_karta_sdachi.sh`; новых нет;
- писатели: helper и табло ничего не пишут — ledger/HEAD неизменны (проба prepare-reviewer, проверка STATE_CHANGED в W);
- операции: чтение и расчёт;
- `bindings.json` в дереве нет;
- долг не расширен;
- diff модели L0: `АРХИТЕКТУРА: н/п`, `tooling/checks/cli.js` в дереве нет (`ls` rc 2), находок L1–L3 не заводил.
Режим проекта (996) и мобильный экран (2026-10-20) — н/п: sourceCanon не объявлен, экранов нет.

## Что НЕ запускал

- `process_ekrany_140.py` — вне дельты, заданием не требовался.
- Батарея 103 — запрещена заданием.
- Rollout в станцию/mob/back/agent — обязанность оркестратора после ленда (п. G — только оценка).
- Шаг CI 171 через `curl` shellcheck — заменён pinned 0.11.0 станции.

Проверки для main/оркестратора: `bash scripts/pre_judge.sh verdict --repo <копия> --file <вердикт>` (выполнен мной перед коммитом); перед rollout — решение по Н-1.
