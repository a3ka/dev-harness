FAIL
OBJECT=cd386e37743adb46ecfa1da5e747bf6facfd5baf
СУД: repo=dev-harness; предмет=256; фаза=реализация v1; роль=reviewer; вызов=1; сессия=Reviewer256a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=cd386e37743adb46ecfa1da5e747bf6facfd5baf; предыдущий=нет

## Решение

FAIL по одной блокирующей находке **Б1** (production, И1): относительный `ARCHITECTURE_ROOT` / `.clone` lock в новом `git fetch` канала доверия разрешается от каталога выгрузки модели, а не от cwd двери; тот же клон в абсолютной форме — rc0, в относительной — rc2 `ARCH_NOT_EVALUATED` до check. Воспроизведено собственной пробой, причина подтверждена однострочной временной правкой (откатана). Две находки-совета С1, С2 — не блок. Полные находки в reslop-форме: `.review/2026-12-14-2561.md` (status: ready, тот же коммит).

Модель-план: `config/agent_models.json` roles.reviewer = tier audit → `@opus` → anthropic/claude-opus-5-5. Модель-факт: `bash scripts/models_actual.sh --tsv --bind --session Reviewer256a` rc0 → `reviewer	anthropic/claude-opus-5-5	allowed	Reviewer256a	cd386e37743adb46ecfa1da5e747bf6facfd5baf`.

## Находки

| ID | Класс | Место | Суть |
|---|---|---|---|
| Б1 | БЛОК, production, И1 + Обещание | `scripts/check_architecture_contract.sh:712-722` | `git -C "$ARCH187_MODEL_DIR" fetch … "$root" "$pin"`: `-C` меняет каталог до разбора URL, относительный root резолвится от `mktemp -d`; в `arch187_model_prepare` (`:284-299`) та же переменная резолвится от cwd. Одно значение пути — два разных клона в одной двери. Отказ закрытый (зелени нет), происхождение не подменяется (объекты по SHA) — дефект смысла пути/доступности. |
| С1 | совет, production | `:726-736` | Нет проверки, что prepareApprovalTrust записал файл; no-op модуль (наблюдение adversary) ведёт к вызову check с несуществующим `--approval-trust`, итог всё равно rc2. Изменённый код pin — за моделью угроз. |
| С2 | совет, production | `:720-722` | Первая запись двери в Git наследует GIT_DIR окружения: собственная проба `GIT_DIR=A/.git git -C B update-ref refs/remotes/origin/main <sha>` → ref создан в A. Достижимость вызова двери с экспортированным GIT_DIR не установлена. |

Б1 — сырой вывод собственной пробы `/tmp/dev-harness-verify/rev256a/relroot.py` (строит `probe.world` семьи, зовёт дверь OBJECT с cwd=продукт, TMPDIR двери `<base>/door-tmp/deep`), `env TMPDIR=/tmp/tmp.4DR73HitDZ PYTHONDONTWRITEBYTECODE=1 python3 -B /tmp/dev-harness-verify/rev256a/relroot.py . pinned source-hash legacy` rc0:

```text
CASE pinned ROOT abs '/tmp/tmp.4DR73HitDZ/relroot-256-ivzyg5mg/donor model' RC 0 CHECK_CALLS 1 TMP_LEFT []
CASE pinned ROOT rel '../donor model' RC 2 CHECK_CALLS 0 TMP_LEFT []
  STDERR ARCH_NOT_EVALUATED: канал доверия закреплённой модели не подготовлен
CASE source-hash ROOT abs '…/donor model' RC 2 CHECK_CALLS 0 TMP_LEFT []
CASE source-hash ROOT rel '../donor model' RC 2 CHECK_CALLS 0 TMP_LEFT []
CASE legacy ROOT abs '…/donor model' RC 0 CHECK_CALLS 1 TMP_LEFT []
CASE legacy ROOT rel '../donor model' RC 0 CHECK_CALLS 1 TMP_LEFT []
```

Контроль причины: временно в копии строка fetch заменена на `"$(cd "$root" && pwd -P)"` → `CASE pinned ROOT rel '../donor model' RC 0 CHECK_CALLS 1 TMP_LEFT []`; откат `git checkout HEAD -- scripts/check_architecture_contract.sh`, `git diff --quiet HEAD` → CLEAN. Первая проба с TMPDIR двери = base (та же глубина, что cwd) давала rel rc0 — ровно поэтому батарея (все клетки с абсолютным root, `probe.py:216,230`) дефект не видит. Закрытие: architect — красная клетка относительного корня при иной глубине TMPDIR; implementer — один смысл пути во всех шагах двери. Дизайн исправления не предписываю.

## 1. Область правки

`git diff --stat e3dcd163d..OBJECT` (merge-base с origin/main = e3dcd163d; origin/main = 6112f8391 ушёл вперёд на носитель 255 — дельта main отделена, в diff не входит): 8 файлов, +146/−80.

| Коммит | Автор | Пути | ЗОНА |
|---|---|---|---|
| 5f5e37af1 | implementer | scripts/check_architecture_contract.sh | implementer ✔ |
| 04644c17e | architect | fixtures/workshop_project/approval_trust_256/{SDACHA.md,evidence.json,evidence.txt,verify.py} | architect ✔ |
| 0374af35f | orchestrator (merge) | те же 5 путей, что два коммита выше | — |
| cd386e377 | orchestrator | .github/workflows/ci.yml, registry/ci-steps.tsv, registry/ci-zamery.tsv | orchestrator ✔ |

Контракт, frozen-теги, реестр id не тронуты (`git diff --name-only e3dcd163d HEAD -- contracts/` пусто). `git diff --stat frozen/contracts/256/1^{commit} e3dcd163d -- fixtures/workshop_project/approval_trust_256/ contracts/256-…` пусто: probe.py/build.py/runner/context семьи после freeze не менялись. ci.yml: каждый прежний ключ встречается в −/+ ровно по разу (перебалансировка шардов), новый — только `check:approval-trust-256-family-selftest`; чужие шаги не изменены. merge_architecture_pr.sh (252) не тронут. Превышения зоны нет.

## 2. Сырой вывод (собственные прогоны, последовательно; TMPDIR=/tmp/tmp.4DR73HitDZ от `mktemp -d`, PYTHONDONTWRITEBYTECODE=1, VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck)

B = `bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh`

- `B --repo .` rc0: 16 строк `CELL … GREEN` (SUBJECT_RC: pinned/renamed-values/candidate-channel/head-differs/future-refs/clone-lock/legacy 0; empty-channel 1; source-hash/source-unmerged/source-malformed 2; digest-mismatch 1; check-fail 1; check-unavailable/gate-not-pass/tool-input 2), `CELLS 16 FAILURES 0`.
- `B --model` rc0: `CELLS 16 FAILURES 0`.
- `B --stabs` rc0: честный контроль 16 GREEN; 10 строк `STAB … NAMED_RED True HONEST_NEIGHBOR True` (omit-trust, candidate-trust, donor-head, empty-trust, ignore-channel-failure, self-digest, skip-check, collapse-rc2, gate-ignored, always-trust); `STABS 10 ZHIVYH 0`.
- `B --catalog` rc0: `CELLS 16 STABS 10`. `B --sintaksis` rc0 (пустой вывод). `B --repo . --case pinned` rc0: `CELL pinned GREEN  SUBJECT_RC 0`, `CELLS 1 FAILURES 0`.
- `python3 -B fixtures/workshop_project/approval_trust_256/context.py` rc0: `FROZEN 231 SOURCES 142 INTERSECTIONS 338 MISSING 0 EXTRA 0`.
- `B --pinned /tmp/dev-harness-verify/kit24` rc0: `ok   check --base: rc 0, requiredModelGate PASS; …`, `ARCH_187A_OK: архитектура сходится с закреплённой моделью`, `REAL_PIN 0609cecf3417a7b66cdc3d4597e5ab56271a40ca RC 0`. kit24 до/после: `git status --porcelain | wc -l` 0/0, md5 `for-each-ref` 0f9a1df3…/0f9a1df3… — донор не изменён.
- Сохранение: `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo .` rc0 `CELLS=161 STABS=0 FAILURES=0` (410 c); `bash fixtures/workshop_project/arch_door_profile_key_226/red_arch_door_profile_key_226.sh --repo .` rc0 `KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0` (140 c).
- `bash scripts/gen_ci_steps.sh --check` rc0; `bash scripts/check_provodka.sh . contracts/256-door-187a-approval-trust.md` (полный) rc0; `--grammar` rc0; `bash scripts/check_spec_ready.sh . …` rc0 `OK`; `bash scripts/check_threat_model.sh . …` rc0 `секция валидна (ЗАЩИЩАЕТ 3, НЕ ЗАЩИЩАЕТ 3)`; `bash scripts/check_precision_gate.sh . …` rc0 `OK`; `bash scripts/check_ceilings.sh .` rc0 `потолки в порядке`.
- shellcheck 0.11.0 напрямую: HEAD — SC2034:194, SC2020:935, SC2317:1502; pristine e3dcd163d — SC2034:175, SC2020:844, SC2317:1411 (сдвиг +19 шапки и +91 вставки). Новых находок от дельты нет. `bash scripts/validate_std.sh bash scripts/check_architecture_contract.sh` rc1 — те же три.

Числа adversary (16/16, 10 стабов 0 живых, 161, 954, 231/142/338, REAL_PIN rc0) совпали с моими собственными прогонами.

## 3. Подгонка проверок под код

- Семья (probe.py, build.py, runner, context, source) не менялась после freeze; ожидания клеток (`probe.CELLS`) сверены с текстом: И1 — pinned/renamed/candidate/head-differs/future-refs/clone-lock rc0 и точная пара `--approval-trust` (7 аргументов), legacy — ровно 5 аргументов; И2 — source-* rc2 без check, empty-channel rc1 ARCH_CHECK; И3 — digest-mismatch rc1 с digest lock в argv, check-fail rc1, check-unavailable/gate-not-pass/tool-input rc2; И4 — before-снимки донора/продукта, исчезновение temp. Ожидания следуют контракту, не коду.
- Красное на BASE предъявлено мной: `git checkout e3dcd163d -- scripts/check_architecture_contract.sh` в копии → `B --repo . --case pinned` rc1 `CELL pinned RED RC,RESULT,TRUST_ARGV,PINNED_TRUST_BYTES SUBJECT_RC 1`, `SUBJECT_STDERR ARCH_CHECK: check --base модели красный (rc=1)`; `--case legacy` rc0 GREEN; откат `git checkout HEAD -- …`, CLEAN.
- Правка architect 04644c17e после реализации: Repo-before (rc1) → Repo-after (rc0) и verify.py `production-after-implementation` требует rc0 + пустой RED + полный GREEN + `CELLS 16 FAILURES 0` — переход, прямо записанный приёмкой («После implementer та же команда → rc0 FAILURES 0»), предикат ужесточён, не ослаблен. Историческая краснота сохранена: `git show e3dcd163d:…/evidence.json` → `repo-before rc=1 CELLS 16 FAILURES 15`, `real-pin rc=0 REAL_PIN 0609cecf… RC 0`; независимо — verdicts/critic/contracts-256-v1.md:36 (`--repo .` rc1, 15 RED, legacy GREEN). Текущий evidence.json: все 14 рядов rc = expected, `production-after-implementation` `CELLS 16 FAILURES 0` — совпадает с моим `--repo .`. Лист «Repo-after · 0 · 0» честен.
- Пробел батареи (не подгонка): относительный корень не покрыт ни одной клеткой — источник Б1.

## 4. Корректность production (чтение `git diff e3dcd163d..OBJECT -- scripts/check_architecture_contract.sh` + пробы)

- Приватный контекст: `git init --bare "$ARCH187_MODEL_DIR/.git"`, `fetch -q --no-tags <root> <pin>`, `update-ref refs/remotes/origin/main <pin>` — внутри выгрузки; донор только читается (kit24 до/после неизменен; клетки future-refs/head-differs GREEN). Б1 — разрешение `<root>`.
- Штатный модуль: `node -` с `require(<выгрузка>/tooling/checks/approval-channel.js).prepareApprovalTrust(out, <выгрузка>)`; у №24 функция синхронная, бросает при ошибке (`approval-channel.js:18-23,103`), node rc≠0 → rc2. Модуль и CLI из одной выгрузки. CLI №24 предпочитает флаг ENV (`approvals.js:211 options.trust ||`), cli.js:46 знает `approval-trust`.
- Порядок/rc: digest из lock словом (`arch187_snapshot_digest`) до доверия; trust rc2 → `return 2` до check; rc1 (нет модуля) → прежний вызов без опции; rc0 → ровно одна пара `${trust_args[@]+…}` (безопасно под `set -u`); rc-карта check после — прежняя (ARCH_CHECK/ARCH_NOT_EVALUATED), подтверждена клетками И3.
- Cleanup: `.git` и `.approval-trust.json` внутри `ARCH187_MODEL_TMP`; `trap 'arch187_cleanup' EXIT` (`:1567`) снимает на всех выходах основной двери; `arch187_model_check` зовётся только там (`:1585`; lib-потребители его не зовут). Моя проба: `TMP_LEFT []` и на успехе, и на отказе source-hash.
- Quoting: пути с пробелом («donor model», «candidate project») — клетки зелёные. Значения доверия в argv/вывод не утекают (stdout/stderr channel → /dev/null; argv — только пути).
- С1, С2 — см. «Находки».

## Остатки с ловцами (192)

- ОСТАТОК: К-16 (НЕ ЗАЩИЩАЕТ — доверенный lock/инструменты/издатель; ловцы model gate/reviewer) — не укусил: дифф не выдаёт полномочий, только переносит канал pin; место — `:712-737`.
- ОСТАТОК: К-10 adversary (батарея не видит потерю cleanup до check; ловец architect) — не укусил: production чистит на отказе (`TMP_LEFT []` для source-hash, abs и rel), backstop — EXIT-ловушка `:1567`. Ущерба на честном OBJECT нет; остаётся остатком теста (judges.policy.testFinding=residual), не блок.
- НЕ ЗАЩИЩАЕТ п.1 (компрометация Git/Node/PATH/кода pin) — не укусил; близкое С1, С2 — советы. П.2, п.3 — не укусили.

## Проводка, сложность, сверки

ПРОВОДКА: `guard=scripts/check_architecture_contract.sh` существует и есть барьер именно этого предмета (сама дверь); ПРОВОДКА-ЭНФОРСМЕНТ честна — ремонт транспорта в существующем страже, не поведенческая норма роли.

Паразитная сложность (050):
- `arch187_trust_prepare` (новая функция): (1) И1/И2 — канал из pin штатным модулем в приватном контексте; (2) состояние — `ARCH187_TRUST`, `.git`/JSON в выгрузке; явно через rc 0/1/2 и `ARCH187_REFUSAL`, уборка существующим cleanup; (3) вместе меняются эта функция, `arch187_model_check` и эталон `build.py` семьи — число не выросло; (4) интерфейс 1 аргумент/3 rc, за ним init/fetch/update-ref/node — модуль глубокий; (5) потребитель — `arch187_model_check`, приёмка B. ESSENTIAL. Повтор вывода `root` из `arch187_model_prepare` (3 строки) — место Б1; более простая форма — один раз разрешённый клон на всю дверь (совет в составе Б1).
- `trust_rc`/`trust_args` в `arch187_model_check`: И1 (ровно одна пара) + старый ABI — ESSENTIAL.
- CI-шаг `check:approval-trust-256-family-selftest` + строка ci-zamery: строка приёмки «Дано CI orchestrator» — ESSENTIAL; состояния нет.
- verify.py `production-after-implementation`, SDACHA/evidence: замена ряда «до» рядом «после» по строке приёмки, без нового артефакта — ESSENTIAL.

СВЕРКА-СТАНДАРТОВ: н/п — AGENTS.md станции не объявляет docs/ARCHITECTURE.md / CODING-STANDARDS (grep пуст).
СВЕРКА-АРХИТЕКТУРЫ: контракт `АРХИТЕКТУРА: н/п` — станционная дверь; размещение — один production-файл в зоне; зависимости — только закреплённый модуль модели; писатели/операции/bindings.json н/п; долг не расширен; diff модели нет, L2/L3 не затронуты.
sourceCanon не объявлен (996 н/п). `.review/` копии OBJECT: файлов `status: ready/partial` по 256 нет (5 совпадений «256» — чужие предметы 094/098/104/124/1098, подстрока SHA/Н-256).

## NOT_RUN

- `bash scripts/check_sdacha.sh . contracts/256-… --run` — не запускал (повторяет измеренные мной ряды; adversary rc0 `двери=13 карта=17/17`).
- Живой `merge_architecture_pr.sh` (252 не менялся), продуктовые репозитории, сеть, CI run 49217548181 (сеть) — не проверялись.
- Относительный `.clone` lock отдельно не прогонялся: та же переменная `root` и тот же fetch, что у ARCHITECTURE_ROOT (`:712-715`) — вывод по чтению кода.
- Достижимость вызова двери с экспортированным GIT_DIR (С2) — не установлена.
