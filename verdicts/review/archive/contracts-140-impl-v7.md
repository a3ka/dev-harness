accept
OBJECT=55d47f663a2cd668b1b9197d2f45670496bc71b4
КЛАСС=КОДОВЫЙ (КЛАСС РИСКА: рисковый; frozen/contracts/140/6 → 0693cd84de0850c98c8cbfd3e1c832499d1f1a8b)

СУД: repo=dev-harness; предмет=140; фаза=реализация Ф0 PROCESS-EKRANY (И-1а, R0191/R-0196), PR #1469 (`wip/140/orchestrator-g1`, headRefOid = OBJECT); роль=reviewer; сессия=Rev140; модель-факт=anthropic/claude-opus-5-5; вызов=1 (полный); reviewer 1+1.
- Предыдущий судья — adversary Adv140h `31b72e2b8`, вызов частичный (`archive/140/adversary-v9-partial-fail-31b72e2b8`). Остаток записала ведущая по слову консультанта m2857.
- Цели (а)/(б)/(в) этого остатка закрыты здесь, см. §3–§5.

Строка `bash scripts/models_actual.sh --tsv --bind --session Rev140` (rc 0):
`reviewer	anthropic/claude-opus-5-5	allowed	Rev140	55d47f663a2cd668b1b9197d2f45670496bc71b4`

Находки лежат в `.review/2026-11-28-2313.md` (status: ready). **Блоков нет. Советов пять (С-1…С-5).**

## БЛОКИРУЕТ

Нет.

## СОВЕТ (подробно — `.review/2026-11-28-2313.md`)

- **С-1 (orchestrator).** ПРОВОДКА F не подключена.
  - `registry/ci-steps.tsv:283` несёт только W. §Зоны `:177` требует `W && timeout 180 python3 …process_ekrany_140.py --repo . --evidence tmp/r0191-ci` и замер в `ci-zamery.tsv`.
  - `check_provodka` (обычный) дал rc 1 — это блокирует **done** (приёмка 9), но не reviewer: §Сдача ставит проводку после reviewer.
- **С-2 (implementer + architect).** `spawn-guard.ts:331` — git гейта наследует env процесса.
  - При `GIT_DIR` = поддельный репо и cwd без `.git` гейт даёт **pass**.
  - Дверь в этом случае снимает `GIT_*` (`zamok_predmeta.sh:151,244`). В эталоне тот же код. F снимает `GIT_DIR` из своего ENV, поэтому клетки нет.
  - Класс НЕ ЗАЩИЩАЕТ «не sandbox для полномочного процесса»: противник станции env своего процесса не меняет (`path-guard.ts:35-39`).
- **С-3 (architect).** Слепое пятно F: специальный item не на позиции 0.
  - Мутант production `raw.slice(0, 1).filter` выживает на F-эквивалентах `mixed-batch` и `two-special`.
  - Его ловят только мои клетки `batch-special-last/middle`.
- **С-4 (implementer, 050).** У `list_sheet` вход — глобал `LISTA_PUT`, выход — динамический `f`.
  - В `predmet_zakryt` лист читается дважды двумя циклами с разной семантикой последней строки.
  - Есть окно TOCTOU на неудостоверенном `$put`.
- **С-5 (до дельты, владельцу).**
  - (а) `list_sheet` уходит в бесконечный цикл, если листа нет и путь лежит вне корня репо: ветвь `/)` недостижима. Висит в обеих версиях.
  - (б) Пауза не читает последнюю строку без LF. Это fail-open паузы. Дельта поведение сохранила.

## 1. Область правки

Действительная база дельты — `0693cd84d` = `frozen/contracts/140/6^{commit}` = `merge-base origin/main OBJECT`.
- База `9b662e47b`, названная в задании, — пред-ребейзная копия того же коммита: тот же заголовок, `git merge-base --is-ancestor 9b662e47b HEAD` → 1.
- Её дерево отличается от `0693cd84d` только `scripts/check_charter.sh` (+7). Это owner-коммит `148c5904f` из main (#1467), не дельта 140.
- Поэтому `git diff --name-only 9b662e47b..OBJECT` даёт 4 пути, а дельта PR — 3 пути.

`git log --format='%h %an|%ae|%cn|%ce' origin/main..HEAD` и `git diff --name-status`:

| Коммит | Автор / коммиттер | Пути | Зона (frozen 140/6) |
|---|---|---|---|
| d00c31a30 | implementer / orchestrator | M `.omp/extensions/spawn-guard.ts`, M `scripts/zamok_predmeta.sh` | ЗОНА implementer `:110` ✓ |
| 55d47f663 | orchestrator / orchestrator | M `registry/ci-steps.tsv` (одна строка `:283`, `--model` снят) | ЗОНА orchestrator `:112` ✓ |

- **Проверки не переписаны под код:** `git diff --stat frozen/contracts/140/6^{commit} HEAD -- fixtures/ contracts/ roles/ AGENTS.md docs/` пуст. Батарея, эталон и контракт не тронуты после freeze.
- **Нормы не тронуты** (`roles/`, `AGENTS.md`, `contracts/`).
- **Атомарность:** одна задача — один коммит. В коммите implementer'а лежат И-1а (гейт) и Ш-2 (лист реестра). Обе части требует приёмка одного предмета: клетка W `r10-sh2-bez-literalov` и клетки F. Принимаю как одну задачу.
- Режимы файлов: `100644 spawn-guard.ts`, `100755 zamok_predmeta.sh` — как в базе. `bash -n scripts/zamok_predmeta.sh` → 0.

## 2. Сырой вывод (моя копия, TMPDIR внутри копии)

| Команда | Итог | rc |
|---|---|---|
| `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh` | `KLETKI 245 KRASNYH 0`, 70.5 с | 0 |
| `… red_odin_agent_140.sh --stabs` | `SUBJEKT_SVJAZI 212`, 451.7 с | 0 |
| `bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta` | `итог 4/4 классов закрыто` | 0 |
| `bash scripts/run_ci_lane.sh check:d52-bootstrap-sudej-211-family-selftest` | `STABY 211: SVJAZI 108 ZHIVYH 0` | 0 |
| `bash scripts/run_ci_lane.sh check:zashchita-main-104-family-selftest` | `ИТОГ 104: rc=0` | 0 |
| `bash scripts/run_ci_lane.sh check:obryv-167-family-selftest` | `замер … 14` | 0 |
| `bash scripts/run_ci_lane.sh check:zamok-object-predok-208-family-selftest` | `MODEL 208: KLETKI 35 KRASNYH 0`; `STABY 208: SVJAZI 73 ZHIVYH 0` | 0 |
| W на базовой двери `0693cd84d` (подкопия `tmp/mut1`) — **красное до** | `CASE r10-sh2-bez-literalov KRASNO: Ш-2-без-литералов`; `KLETKI 245 KRASNYH 1` | 1 |
| `bash scripts/check_provodka.sh . contracts/140-odin-agent-na-predmet.md` | `проводка: guard не подключён: …process_ekrany_140.py …` (С-1) | 1 |
| `gh pr checks 1469 --repo a3ka/dev-harness` | все pass (ap1–ap5, ci l1–l7, klass, legkij, obshchij, tyazhelyj-itog); `vorota` skipping; красных нет, флейк 995 не проявился | 0 |
| `python3 tmp/rev140/diff_list_sheet.py` (моя мера, §4) | `LS_RESULTS WORLDS=36 DIVERGE=0` | 0 |
| `python3 tmp/rev140/attack_hook.py` (моя мера, §3/§5) | `HK_PROD CASES=57 BAD=1` (единственный — `env-git-dir`, С-2) | 1 |

- S, F и батарею 157 я **не запускал** (ЖЁСТКИЕ ОГРАНИЧЕНИЯ: путь копии содержит `/zones/`, NOT_RUN по приёмке 7/10). Ведущая прогнала их вне `/zones/` на том же OBJECT: S `PROB VSEGO 45 KRASNYH 0`, F `F0_RESULTS CHECKS=33 BAD=0`, 157 `STABY 47 NEPOIMANNYH 0`, все rc 0. Здесь я на них только ссылаюсь, сам не перемерял.
- Скрипты моей меры — копии в `/tmp/dev-harness-verify/rev140-evidence/`:
  - `attack_hook.py` sha256 `53cf37a4…`
  - `driver.mjs` `16a2d696…`
  - `diff_list_sheet.py` `ad62cc6d…`
  - `mutate.py` `76477535…`

**Числа исполнителя, проверенные моей мерой (другой командой, не повтором его вывода):**
- W 245/0 — мой прогон `KLETKI 245 KRASNYH 0` ✓.
- W --stabs 212/0 — `SUBJEKT_SVJAZI 212`, rc 0 ✓.
- F 33 — AST-подсчёт `CASES` в `process_ekrany_140.py` даёт 33 ✓. `MUTATIONS` 9 мутантов / 12 целей. Отсюда `--stabs` = 33 + 12 + 9 + 4 = 58 проверок.
- S 45 — W печатает `STANCIONNYE: 45 клеток`. Результат S не мой.
- «В `--repo .` исполняется production, не эталон» ✓ по коду `process_ekrany_140.py:206-219`. `model_text` передаётся только при `baseline = args.model or args.stabs` (`:315`). Без флагов `target_hook = hook`, то есть дословный production `.omp/extensions/spawn-guard.ts` из `--repo`, без инъекции. В `--model/--stabs` эталон вставляется перед якорем `// Событие — во временный файл…`, то есть раньше встроенного гейта (`spawn-guard.ts:432`). Заявление исполнителя верно.

## 3. Подделки по одному факту — настоящий хук из Node (цель (а) остатка Adv140h)

**Как устроен прогон.**
- Через seam `tool_call`/ctx (`driver.mjs`) вызывается настоящий `spawn-guard.ts`. Установка — копия production рядом с дверью и конфигом.
- sessionFile = `/proc/self/cwd/.rev-sess/home/.omp/profiles/dev/agent/sessions/c/p/Lead.jsonl`. Это раскладка `/home/.omp/profiles/` в `stateRoots`. В строке нет ни `/zones/`, ни `..`: assert в `attack_hook.py`, бросок в `driver.mjs`.
- Физически все корни лежат внутри мира моей копии. Ни один вызов не писал в станционный `zamok`.
- Каждая клетка сверяет причину, число вызовов двери (`--sudit`) и неизменность состояния мира.

Production, 57 клеток, 56 OK:

- **pass, 0 вызовов двери, состояние не тронуто:** honest, honest-flat, honest-ssh, honest-scp, policy-dirty (грязный checkout — не источник), title-header, header-cwd-alias.
- **cwd:** cwd-other-clone (клон с теми же ref/HEAD/remote) → `PROCESS_EKRANY_SESSION`; cwd-subdir → SESSION; worktree-other → SESSION; worktree-missing → `NEDOSTUPEN`.
- **HEAD≠OBJECT:** head-old → `PROCESS_EKRANY_OBJECT`.
- **ref:** ref-absent (не fetched) → `NEDOSTUPEN`; ref-other-commit → `OBJECT`; ref-local-branch-only (`refs/heads/f0/L1`) → `NEDOSTUPEN`.
- **policy:** policy-forged → `PROCESS_EKRANY_POLICY`; policy-mode755 → POLICY; policy-symlink (120000) → POLICY; policy-absent → POLICY; policy-other-path → POLICY.
- **SESSION:** session-foreign (чужой SESSION при верном WORKTREE) → `PROCESS_EKRANY_SESSION`; session-file-other-name → SESSION; header-no-id → SESSION.
- **записи сессии:** message-header (заголовок внутри сообщения) → SESSION; title-message-session (title, затем message, затем session) → SESSION; first-session-wrong-cwd → SESSION. Пустой файл, битая поздняя строка и отсутствие файла → `NEDOSTUPEN`.
- **`PROCESS=` не отдельной строкой:**
  - process-inline (`note: PROCESS=PROCESS-EKRANY`) и process-leading-space идут через прежнюю дверь: 1 вызов, `ОТКАЗ: SUBJECT_NET_V_ZADANII`. Так требует И-1а: «цитата не запрос», обычное событие идёт прежней дверью. Ожидание задания «каждая подделка даёт именованный `PROCESS_EKRANY_*`» для этих двух форм противоречит И-1а, и суд идёт по контракту. Ни одна из двух не `pass`.
  - process-crlf → `KONTEKST` (CR внутри значения); process-trailing-space → KONTEKST; process-fake → KONTEKST; process-dup → KONTEKST.
- **поля:** line-branch-mismatch, object-upper, object-dup, worktree-relative, session-slash, line-missing → `PROCESS_EKRANY_PIN`.
- **модель:** model-missing, model-prose, model-other, role-critic → `PROCESS_EKRANY_MODEL`.
- **имя:** name-bad, name-missing → `KONTEKST`.
- **batch:** special первым, последним, в середине из 3, два special → `PROCESS_EKRANY_PAKET`, 0 вызовов двери.
- **алфавит:** alphabet-evil → `тип агента вне алфавита` (порядок «104 раньше 1а»).
- **remote:** remote-foreign, remote-trailing-slash → `REMOTE`; remote-none → `NEDOSTUPEN`; remote-insteadof-evil (`url.<evil>.insteadOf` переписывает канон) → `REMOTE`.
- **env-git-dir → pass** (KRASNO по И-1а, С-2).

Ни одна однофактовая подделка контекста cwd/HEAD/ref/blob/mode/symlink/SESSION/title/PROCESS не дала `pass`.

## 4. `list_sheet` против базы (цель (б))

Differential: функции дословно извлечены из `0693cd84d` (`na_pauze`, `predmet_zakryt`) и из OBJECT (`list_sheet`, `na_pauze`, `predmet_zakryt`), `reestr_put` у обеих версий подменён одинаково. 36 миров, `(пауза, закрыт)` old = new везде (`DIVERGE=0`):

- no-registry 1 1; empty-registry 1 1; hit 0 0; hit-no-tab 0 0.
- префиксы: prefix-14 1 1; prefix-1400 1 1; leading-space 1 1; other-field 1 1; comment 1 1.
- **last-line-no-lf 1 0** (С-5б, как в базе).
- CRLF: crlf-field 0 0; crlf-no-tab 1 1.
- ссылка-лист: leaf-link-inside 0 0; leaf-link-outside 2 2; leaf-dangling 2 2; leaf-loop 2 2.
- лист-каталог и права: leaf-directory 2 2; leaf-chmod000 2 2.
- каталог реестра: regdir-link-inside 0 2; regdir-link-outside 2 2; regdir-link-inside-absent-leaf 2 2; regdir-is-file 2 2; regdir-chmod000 2 2; regdir-chmod000-absent 2 2.
- запасной путь: fallback-hit 1 0; fallback-hit-no-lf 1 0; fallback-harness-link 1 2; fallback-leaf-outside 1 2; fallback-leaf-directory 1 2.
- standard-empty-priority 1 1.
- профиль: profile-absent-no-fallback 1 1; profile-hit 0 0; profile-outside-hit 2 2.
- **profile-outside-absent HANG>5s в обеих версиях** (С-5а).
- repo-via-symlink 0 2; repo-via-symlink-absent 2 2.

Семантика паузы и R-0210 против базы не ослаблена и не изменена.

## 5. Свои мутации production (цель (в))

| Мутант | Где | Кто красен | Итог |
|---|---|---|---|
| MUT1: снять `[ -r "$l" ] \|\| return 2` | `zamok_predmeta.sh:670` (`list_sheet`), подкопия `tmp/mut1` | W: `CASE n09-pause-chmod000 KRASNO` (rc 0 ≠ 1; нет PROFIL_NEDOSTUPEN; учёт не пуст), `KLETKI 245 KRASNYH 1`, rc 1 | пойман |
| MUT2: снять `if [ "$rc" = 2 ]; then return 2; fi` | `zamok_predmeta.sh:739` (`predmet_zakryt`), подкопия `tmp/mut2` | W 140 **зелёный** (245/0, rc 0). Батарея 211 `--repo .`: `KRASNAJA-KLETKA` b82, b83, b84, b88, b89, b90, rc 1 | пойман шагом CI 211, не W |
| m-head: убрать `HEAD^{commit} !== object` | `spawn-guard.ts` | head-old → pass (F: `wrong-head`) | пойман |
| m-policy-pass: `refuse('PROCESS_EKRANY_POLICY')` → `{kind:'pass'}` | `spawn-guard.ts` | policy-forged, mode755, symlink, absent → pass (F: `policy-forged`, `policy-mode`) | пойман |
| m-session-name: убрать `basename(sessionFile) !== …` | `spawn-guard.ts` | session-foreign, session-file-other-name → pass (F: `wrong-session`) | пойман |
| m-header-cwd: убрать `realpathSync(headerCwd) !== …` | `spawn-guard.ts` | first-session-wrong-cwd → pass (F: `wrong-session-cwd`). cwd-other-clone держит конъюнкция по WORKTREE — избыточность, не пятно | пойман |
| m-first-item-only: `raw.slice(0, 1).filter` | `spawn-guard.ts:253` | мои batch-special-last/middle (дверь вызвана, `PIN_NET`). F-эквиваленты `mixed-batch` и `two-special` **выживают** | слепое пятно F (С-3) |

У каждого мутанта хука контроль `honest` на мутанте OK. Подкопии `tmp/mut1` и `tmp/mut2` удалены.

## ОСТАТОК (НЕ ЗАЩИЩАЕТ с ловцом reviewer, `contracts/140…:217-233`; К-NN в контракте нет, номер — позиция строки)

- ОСТАТОК: НЗ-5 (злонамеренный оркестратор без SUBJECT/pin; «ревьюер по журналу») — не укусил. Специальный путь SUBJECT не требует и не удостоверяет (И-1а). Без `PROCESS=` событие идёт прежней дверью: клетки process-inline/leading-space, `SUBJECT_NET_V_ZADANII`.
- ОСТАТОК: НЗ-8 (пронос isolated; «reviewer по источнику поля и порядку интеграции») — не укусил. `taskItems` (`spawn-guard.ts:209-225`) дельтой не тронут. Гейт стоит до `taskItems`, и его pass касается только reviewer (судьи, требование isolated на них не распространяется).
- ОСТАТОК: НЗ-9 (не sandbox для полномочного процесса; «reviewer фактического исполнения») — **укусил частично**: С-2, `GIT_DIR` из env становится источником фактов гейта (`spawn-guard.ts:331`). Сам класс назван остатком, поэтому совет.
- ОСТАТОК: НЗ-10 (не криптоподпись; «reviewer опубликованного свидетельства») — не укусил. PR #1469 headRefOid = OBJECT, CI на нём зелёный.

## Паразитная сложность (050)

- `processEkranyGate` + `EK_*` (`spawn-guard.ts:227-364`):
  - (1) И-1а;
  - (2) состояния нет: читает sessionFile и git, решение возвращает явно;
  - (3) правка POLICY меняет вместе 3 файла: эталон, production и F-константы. Число выросло дельтой на 1, потому что расширение не может импортировать fixtures;
  - (4) интерфейс `(input, sessionFile) → ordinary|pass|block` при глубокой работе — модуль глубокий;
  - (5) потребитель — production-клетки F;
  - **ESSENTIAL.**
- `list_sheet` + `LISTA_PUT` (`zamok_predmeta.sh:661-693`):
  - (1) Ш-2 / кратность якоря 1;
  - (2) вход — глобал, выход — `f` вызывающего, то есть состояние видно только побочным эффектом;
  - (3) правка правила листа меняет 1 функцию, было 2 — уменьшилось;
  - (4) интерфейс неявный;
  - (5) потребители `na_pauze` и `predmet_zakryt`, но второй выбрасывает чтение первого;
  - **ACCIDENTAL** в части интерфейса и двойного чтения → совет С-4: прохождение якорей стабов простой формой не доказано.
- `KATALOG_SLOYA_PROEKTA` (`:263`):
  - (1) запасной путь R-0210 + клетка r10;
  - (2) константа;
  - (3) 1 место;
  - (4) —;
  - (5) r10, клетки 211 b61/b63/b72;
  - **ESSENTIAL**. Литерал `.harness` объявлен один раз; по букве замороженного критерия r10 это допустимо.
- Строка `ci-steps.tsv:283`: (1) ПРОВОДКА; потребитель CI; ESSENTIAL (неполнота — С-1).

## ПРОВОДКА

- `guard=fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh` — подключён (`ci-steps.tsv:283`, лента l2 `ci.yml:274`). Это барьер именно этого предмета: красное до показано на базовой двери (r10).
- `guard=…/process_ekrany_140.py` — **не подключён** (С-1; `check_provodka` rc 1). Это барьер done, не reviewer.

СВЕРКА-СТАНДАРТОВ: `AGENTS.md` харнесса не объявляет документа архитектуры и стандарта кода (grep `ARCHITECTURE|CODING-STANDARDS` пуст) — неприменимо. Сверка с соседним приёмом в дереве: снятие `GIT_*` в двери (`zamok_predmeta.sh:244`) — расхождение `spawn-guard.ts:331` (С-2).

СВЕРКА-АРХИТЕКТУРЫ:
- В дереве OBJECT нет `tooling/checks/cli.js` и `bindings.json`, модель 188 в этом репо не развёрнута. Находки 188 не заводятся, уровень diff модели — н/п.
- Размещение: гейт в стражe спавна по И-1а, дверь — в двери. Зависимости: только node-builtins и git.
- Писатели: гейт ничего не пишет, это проверено неизменностью состояния во всех 57 клетках.
- Операции: решение до event/state. Долг не расширен, кроме С-4.
- L2/L3 нет.

## Среда (диагноз для оркестратора)

- После моего `git worktree add tmp/mut{1,2}` внутри копии path-guard отказал в записи в собственную копию: «запись в чекаут из непиннованной сессии запрещена». Причина: условие М1 п.3 `isSelfContainedCwdEligible` требует ровно одну запись `worktree list` (`path-guard.ts` п.3).
- После `git worktree remove` запись восстановилась. Подкопии сделаны `git clone --shared`.
- Это не дефект реализации, а ловушка для следующих судей: подкопии — только `clone`, не `worktree add`.
- Ещё одно: `2>/dev/null` в bash отказан как запись вне allowlist.
- Ветка `wip/140/reviewer` в копии уже существовала, локально и ровно на OBJECT (`55d47f663`), поэтому `git switch -c` дал «already exists». Я сделал `git switch wip/140/reviewer` — тот же старт от OBJECT. `pre_judge.sh verdict --repo <копия> --file <абсолют v7>` → `VERDICT_BRANCH=wip/140/reviewer`, rc 0.
- Имя v7 свободно во всех refs копии: `git log --all -- verdicts/review/contracts-140-impl-v7.md` пуст. На archive-ветках прежних reviewer-кругов заняты v8 и v9, поэтому номер v7 ниже их.
