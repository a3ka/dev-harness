accept
OBJECT=6bb48b426a756431fd85c905e1e0e24595fa42cb
СУД: repo=dev-harness; предмет=095; фаза=реализация (пакет механических правок 095 С-1/186 С-2/157 С-2); роль=reviewer; вызов=1/2 (полный; класс ОБЫЧНЫЙ — adversary не требуется; «1 полный + ≤1 scoped»); модель-план=anthropic/claude-opus-5-5 (назначение audit=@opus); модель-факт=anthropic/claude-opus-5-5 (среда судьи); сессия=RevCleanup3; SHA=6bb48b426a756431fd85c905e1e0e24595fa42cb; предыдущий=нет; исключение=нет — архивная строка трассы моделей — не назначение; факт сверяется с назначением реестра audit=@opus

# Суд реализации: пакет из трёх механических правок по `.review` (095 С-1, 186 С-2 первая часть, 157 С-2)

Судья: reviewer (Opus), сессия RevCleanup3. Авторы правок — implementer ImplCleanup3 (MiniMax); судья к ним не относится.
Копия судьи: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/ta178502c1/m`, ветка `wip/095/reviewer` от OBJECT.
`pre_judge.sh setup --repo <копия> --object 6bb48b42… --subject 095 --role reviewer` → rc 0 (`JUDGE_BRANCH=wip/095/reviewer`).
Воспроизведение шло в одноразовом SSH-клоне `<копия>/.rev095-scratch/clone`, detached на OBJECT, с `TMPDIR=<копия>/.rev095-scratch/tmp`. После суда scratch удалён.
Номер v3: на OBJECT в `verdicts/review/` есть только `contracts-095-impl-v2.md`. Но `contracts-095-impl-v1.md` уже занят в истории (`13b845d26` на archive/095/reviewer-b4-fail-…, `73d47d129`), и на него ссылается `.review/2026-11-22-136.md`. Повторное использование v1 дало бы два разных blob-а одного номера, поэтому взят первый номер, свободный во всей истории.

## Блоки

Нет.

## Область (пункт A)

```
$ git log --no-merges --format='%h %an <%ae>|%cn <%ce> %s' 25910004d..6bb48b426      → rc 0
6bb48b426 implementer <implementer@dev-harness.local>|implementer <implementer@dev-harness.local> 157 С-2 (.review/2026-11-23-153.md): spawn-guard.ts — снять строку-комментарий-носитель
1da87cd49 implementer <implementer@dev-harness.local>|implementer <implementer@dev-harness.local> 186 С-2 (.review/2026-11-16-99.md): merge_architecture_pr.sh — убрать перекрытый первый операнд условия
818fe9077 implementer <implementer@dev-harness.local>|implementer <implementer@dev-harness.local> 095 С-1 (.review/2026-11-22-136.md): комментарий profile_resolver.sh — «ниже» → «выше»
$ git log --format='%h %p' 25910004d..6bb48b426   → линейно: 818fe9077←25910004d, 1da87cd49←818fe9077, 6bb48b426←1da87cd49 (merge-коммитов нет)
$ git merge-base --is-ancestor 25910004d 6bb48b426 → rc 0
$ git diff --name-only 25910004d 6bb48b426
.omp/extensions/spawn-guard.ts
scripts/merge_architecture_pr.sh
scripts/profile_resolver.sh
```

Зоны сверены живьём по frozen-тегам (Н-71):
- `git show frozen/contracts/095/1^{commit}:contracts/095-profil-i-vhod-agenta-contextpack.md` :160 — `ЗОНА implementer: scripts/make_task.sh scripts/profile_resolver.sh …` ∋ `scripts/profile_resolver.sh`;
- `…/186/2^{commit}:contracts/186-hranitel-arhitektury.md` :66 — `ЗОНА implementer: … scripts/merge_architecture_pr.sh …` ∋;
- `…/157/1^{commit}:contracts/157-spawn-guard-proektnye-sessii.md` :42 — `ЗОНА implementer: .omp/extensions/spawn-guard.ts` ∋.

Все три коммита — author==committer==implementer, у каждого ссылка на предмет и `.review`. Атомарность соблюдена: одна находка — один коммит.

Нормы не тронуты: `git diff --quiet frozen/contracts/<N> 6bb48b426 -- contracts/<файл>` → rc 0 для 095/1, 186/2 и 157/1. Файлы `roles/`, клеток, фикстур, стабов и `.review` в дельте нет, так что проверки не переписаны под реализацию.

## Побочные правки (пункт D)

```
$ git diff --stat 25910004d 6bb48b426
 .omp/extensions/spawn-guard.ts   | 1 -
 scripts/merge_architecture_pr.sh | 2 +-
 scripts/profile_resolver.sh      | 2 +-
 3 files changed, 2 insertions(+), 3 deletions(-)
```

Построчно в дельте ровно три хунка: `@@ -1116,7 +1116,7 @@` profile_resolver.sh (одна строка, меняется только слово), `@@ -124,7 +124,7 @@` merge_architecture_pr.sh (одна строка условия) и `@@ -485,4 +485,3 @@` spawn-guard.ts (одна удалённая последняя строка). Других изменений в этих файлах нет.

## Эквивалентность поведения (пункт B)

**П1 (095 С-1).** `-    # (maxBytes) — with_entries, как defaults.contextPack ниже: неизвестный` → `+    # … как defaults.contextPack выше: неизвестный`. Строка — комментарий jq внутри `MERGED=$(jq -n …)` (`#` в jq-программе). По `scripts/profile_resolver.sh` на OBJECT ветвь `defaults.contextPack` с `with_entries(select(.key == "rows" or …))` стоит выше, в блоке `contextPack:` (`elif $p.defaults and $p.defaults.contextPack != null`). Комментарий относится к блоку `pack:`, который идёт сразу за ним, на :1122. Соседний комментарий `:1109 «(with_entries, как pack ниже)»` (226, hooks) не тронут: `git grep -n 'как pack ниже\|contextPack ниже\|contextPack выше' 6bb48b426 -- scripts/profile_resolver.sh` → :1109 «как pack ниже», :1119 «contextPack выше». Поведение не меняется.

**П2 (186 С-2, первая часть).** `-    if model.startswith('@') or model.strip().startswith('@'):` → `+    if model.strip().startswith('@'):`. Выше по коду стоит `if not isinstance(model, str) or not model.strip(): return None`, так что на этой строке `model` — непустая `str`. Если `model` начинается с `@`, `strip()` снимает только пробельные символы, а `@` к ним не относится. Отсюда A ⇒ B, и `A or B ≡ B`. Своя мера — перебор:
```
$ python3 -c "old=lambda m: m.startswith('@') or m.strip().startswith('@'); new=lambda m: m.strip().startswith('@'); …"
cases 1112103 diff 0                                                                   → rc 0
```
Кандидаты перебора: каждый кодпоинт Unicode как первый символ, каждый `isspace()`-символ перед `@`, а также `\u00a0@x`, `\u200b@x`, `'\t@x\n'`, `''`. Расхождений 0.
Часть 186 С-2 про `:83` (`pwd -P` после `readlink -f`) не тронута: `SCRIPT_ROOT="$(cd -- "$(dirname -- "$SCRIPT_PATH")" && pwd -P)"` на OBJECT на месте.
Правленая строка покрыта батареей. Мутант «снять охрану алиаса» (строки 127–128 удалены в одноразовом клоне, затем `git checkout --`, `git status --porcelain` → 0 строк):
```
$ GIT_CEILING_DIRECTORIES=<scratch>/tmp TMPDIR=<scratch>/tmp bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo .
186 door alias_cycle_honest_fact KRASNO: rc=1 output=NO_CRITIC_ACCEPT_ON_HEAD
186 door alias_cycle_fact_alias KRASNO: rc=0 output=СЛИТО: a3ka/CompliorOS-architecture PR 42 head 0722c2c1…
186 door alias_other_family_control ok: rc=0 …
RC_MUT=1
```

**П3 (157 С-2).** Удалена ровно одна последняя строка `// 157: носитель узкого adversary на финальном OBJECT main (слово владельца 21.11) — строка-шапка, поведение не меняет`. Подтверждения:
- `git show <rev>:.omp/extensions/spawn-guard.ts | wc -l`: 488 → 487;
- хвост OBJECT по `od -c` — `}  \n`, файл кончается переводом строки, как и до правки;
- скриптом `seams157.py` из scratch: `base == obj + line: True`;
- `git grep -n 'носитель узкого adversary' 6bb48b426 -- .` → только `verdicts/review/contracts-157-impl-v2.md:28` (цитата в старом вердикте), в `.omp/extensions/spawn-guard.ts` совпадений нет;
- `node --check .omp/extensions/spawn-guard.ts` → rc 0;
- якоря батареи 157 на месте: `[ZAMOK140]` в хуке — 2 вхождения; `BATCH_SEAM`/`ISOLATED_TYPE`/`ISOLATED_SEAM` — `probe.py:74-76`;
- коммутация всех швов мутантов, своя мера: для каждого имени `probe.mutation` (32 имени из цепочки `name == '…'`, `batch-skip-<роль>` и `BATCH_DROPS`) проверено `mutation(base) == mutation(OBJECT) + удалённая строка`:
```
$ python3 <scratch>/seams157.py
base == obj + line: True
SEAMS names=32 commute_ok=32 other=0                                                   → rc 0
```

## Батареи по формам `registry/ci-steps.tsv` (пункт C)

**095** (`registry/ci-steps.tsv:241`, `bash fixtures/_krasnye_095.sh`), на OBJECT в клоне:
```
$ TMPDIR=<scratch>/tmp VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck VALIDATE_STD_PYTHON=/usr/bin/python3 bash fixtures/_krasnye_095.sh
…
STABS 095: CAUGHT=40 LIVE=0
ИТОГ стаб-пак 095: rc=0
— battery_stubs.sh: rc=0
… (25 строк «— red_*.sh: rc=0»)
ИТОГ 095: rc=0
RC_095=0                                                       (wall 258 с)
```
Число клеток проверено своей мерой: `git ls-tree --name-only HEAD fixtures/context_pack_095/ | grep -c '/red_.*\.sh$'` → 25, столько же строк `— red_*.sh: rc=0` в выводе. Формулировка задания «ИТОГ 095: rc=0, CAUGHT=40 LIVE=0, 25 клеток» в одну строку раннер не печатает: это три отдельных факта, и все они совпали.

**186** (`registry/ci-steps.tsv:308`, полная строка: `--repo . && --model && --stabs && { merge_architecture_pr.sh; [ $? -eq 2 ]; } && { check_architecture_pin.sh; [ $? -eq 2 ]; }`):
- прогон 1 с `TMPDIR=<scratch>/tmp` → `RC_186=1`, единственная красная — `186 door no_git KRASNO: rc=1 output=CHECKOUT_NOT_AT_PR_HEAD`; из-за `&&` части `--model` и `--stabs` не запускались. Причина в среде, не в коде: клетка `no_git` делает `shutil.rmtree(root / '.git')` (`door_probe.py:422-423`), а scratch по заданию лежит внутри git-копии судьи. Поиск git поднимается до `.git` копии:
```
$ git -C <scratch>/tmp/nogit-probe rev-parse --show-toplevel
/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/ta178502c1/m      rc_discovery=0
$ GIT_CEILING_DIRECTORIES=<scratch>/tmp git -C <scratch>/tmp/nogit-probe rev-parse --show-toplevel
fatal: not a git repository (or any of the parent directories): .git                                       rc_ceiling=128
```
- прогон 2: та же полная строка с `GIT_CEILING_DIRECTORIES=<scratch>/tmp` (GIT_DIR/GIT_WORK_TREE не задавались) → `RC_186=0`. В выводе: все `ok`, все `186 STAB … caught` (33 role-стаба), все `186 door … caught` и `186 pin … caught`, обе строки `использование: …` (rc 2 по форме). Шаг CI на чистом раннере в такую ловушку не попадает.

**157** (`registry/ci-steps.tsv:288`, `npm run check:spawn-guard-157-family-selftest && python3 fixtures/workshop_project/spawn_guard_157/probe.py --stabs`). СРЕДА: зелёный прогон локально невозможен. Это не FAIL, доказательство ниже.
- `TMPDIR=<scratch>/tmp` → `KLETKI subject 59 KRASNYH 56`, `RC_157=1`. Хук берёт станционный корень по первому `'/zones/'` в пути сессии (`sessionFile.indexOf('/zones/')`, якорь мутанта `project-only`, `probe.py:165`). Любой путь, куда судье разрешено писать, содержит `/zones/` (`…/c907157c/zones/dev/…`). В выводе `--sostojanie` указывает на `/home/harness/.local/state/dev-harness-sessions/c907157c/zamok`, а не во временный каталог. Это ровно остаточная форма контракта 157/1 `НЕ ЗАЩИЩАЕТ: project-zones-in-p / station-zones-in-s`. Событий `.zamok140-event-*` в живом каталоге сессии не появилось: `ls … | grep -c zamok140-event` → 0.
- Пробовал обойти: (а) TMPDIR через `/proc/<pid>/cwd/…` (запись физически внутри копии, в написании нет `/zones/`) → `KLETKI subject 59 KRASNYH 55`. Корень теперь верный, но `--repo` приходит realpath-ом и расходится с ожидаемым. (б) Приватный mount namespace: `unshare -rm …` → `write failed /proc/self/uid_map: Operation not permitted`, rc 1.
- Вместо зелёного прогона доказательство цепочкой независимых мер:
  1. Дифференциал база↔OBJECT в одной среде (`<scratch>/diff157.py`: выход нормализуется по случайным именам temp/event):
```
selftest HEAD=25910004d… rc=1 lines=60 summary=['KLETKI subject 59 KRASNYH 56']
selftest HEAD=6bb48b426… rc=1 lines=60 summary=['KLETKI subject 59 KRASNYH 56']
selftest IDENTICAL_NORMALIZED=True
stabs HEAD=25910004d… rc=2 lines=61 summary=['KLETKI model 59 KRASNYH 56', 'NOT_IMPLEMENTED: reference model failed']
stabs HEAD=6bb48b426… rc=2 lines=61 summary=['KLETKI model 59 KRASNYH 56', 'NOT_IMPLEMENTED: reference model failed']
stabs IDENTICAL_NORMALIZED=True
```
  2. Коммутация швов 32/32 (раздел B): ни один мутант `--stabs` не теряет и не меняет свой шов.
  3. CI базы зелёный по той же форме. Run `46907001795` (`head_sha=25910004dd432aa3bb3c15dbd382cb438add2a9c`, `conclusion=success`), job `143552215268` (lane l6): `KLETKI subject 59 KRASNYH 0`, `STABY 47 NEPOIMANNYH 0`, `замер: check:spawn-guard-157-family-selftest 244`. В том же run'е job `143552215248`: `ИТОГ 095: rc=0`, job `143552215170`: `186 STAB no_timer caught …` и `замер: check:hranitel-arhitektury-186-family-selftest 46`. [INFERENCE: run типа pull_request проверяет merge-ref; 25910004d затем стал main fast-forward-ом (push-run `46920361553` на том же SHA), значит дерево merge-ref равно дереву 25910004d.]
  4. Дельта П3 — комментарий после закрывающей `}` модуля; `node --check` → rc 0.
  
  Из (1)+(3): база проходит батарею на чистом раннере, и OBJECT в одной среде ведёт себя байт-в-байт как база. Значит, OBJECT проходит `59/0` и `47/0`. CI на самом OBJECT ещё не запускался: `gh api …/commits/6bb48b42…/check-runs` → `total_count 0`.

## Закрытие `.review` (пункт E)

Закрыты этими коммитами:
- `.review/2026-11-22-136.md` С-1 (095, комментарий «ниже»→«выше») — `818fe9077`;
- `.review/2026-11-16-99.md` С-2, первая часть (`:127`, перекрытый операнд) — `1da87cd49`;
- `.review/2026-11-23-153.md` С-2 (157, строка-носитель) — `6bb48b426`.

Не закрыты:
- `.review/2026-11-16-99.md` С-2, вторая часть: `:83` `pwd -P` после `readlink -f` оставлен по заданию;
- остальные пункты тех же файлов в пакет не входили: 136 — С-2…С-5 и перенесённые советы вызова 1; 99 — С-1, Н-1…Н-3; 153 — С-1, С-3, С-4 и поправка ссылок.

Чекбоксы закрытых пунктов в `.review` стоят `[ ]`. Задание автору прямо запретило трогать `.review/*`, а судья вне вердикта не пишет. См. С-1.

## Советы (не блок)

- [ ] **С-1 (оркестратор; учёт 050).** Отметить `[x]` у трёх закрытых пунктов (136 С-1, 99 С-2 с пометкой «часть :127; :83 открыт», 153 С-2) по норме 050 «partial → done». Сейчас по `.review` не видно, что они закрыты.
- [ ] **С-2 (оркестратор; шаблон среды суда).** Предписанная среда (`TMPDIR=<копия>/.rev095-scratch/tmp`: путь внутри git-копии и с `/zones/`) несовместима с двумя батареями пакета. Клетка 186 `no_git` краснеет от поиска git вверх; лечится `GIT_CEILING_DIRECTORIES=<scratch>/tmp`, его стоит вписать в шаблон. Батарея 157 при любом пути с `/zones/` попадает в собственную остаточную форму 157/1 и краснеет 56/59. Для предметов с батареей 157 нужен либо разрешённый судье scratch без `/zones/`, либо зелёный CI на OBJECT в составе предъявления.
- [ ] **С-3 (оркестратор; подтверждение).** До слияния `wip/095/reviewer-b` убедиться, что шаг `check:spawn-guard-157-family-selftest` на PR с OBJECT зелёный (`STABY 47 NEPOIMANNYH 0`). Это не условие accept, accept держится на цепочке раздела C; это прямое наблюдение того, что судья вывел.
- [ ] **С-4 (к сведению).** Снимки `scripts/profile_resolver.sh` в фикстурах `fixtures/workshop_project/arch_door_profile_key_226/{model,stabs/*}/` и `judges_policy_229/model/` (строки :1079/:1069) по-прежнему говорят «contextPack ниже». Это замороженные снимки старых ревизий с другой нумерацией, не зеркала живого файла, и к правке они не относятся. Менять их не нужно.

## Остатки с ловцом

ОСТАТОК: строк `К-NN` с ловцом reviewer в `НЕ ЗАЩИЩАЕТ` контрактов 095/1, 186/2 и 157/1 нет. Разделы прочитаны по frozen-тегам: 095/1 :133, 186/2 :165, 157/1 :132.
Остаточные формы 157/1 (`project-zones-in-p`, `station-zones-in-s` и др.) дельта не задевает: удалён комментарий вне кода разбора путей. Укусила одна из них саму среду суда — это описано в разделе C и в С-2, к production-коду отношения не имеет.
Политика 229 `testFinding=residual`: замечаний только к тестам нет.

## Паразитная сложность (050)

Новых и раздутых артефактов в дельте нет: ни скриптов, ни функций, ни флагов, ни env, ни файлов состояния, ни ветвей барьера. Дельта сложность снимает: −1 перекрытый операнд и −1 строка-комментарий без потребителя (157 С-2 был классифицирован как ACCIDENTAL). Пять вопросов неприменимы, потому что ни для одного артефакта нет нового интерфейса или состояния.

## Сверки

СВЕРКА-СТАНДАРТОВ: н/п. `AGENTS.md` на OBJECT (271 строка) не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`: `git grep -n -E 'ARCHITECTURE\.md|CODING-STANDARDS' 6bb48b426 -- AGENTS.md` → пусто, и таких файлов в `docs/` нет. Форма модулей не меняется: правки — комментарий, булево упрощение и удаление комментария.
СВЕРКА-АРХИТЕКТУРЫ: модели архитектуры 188 в дереве нет (`tooling/checks/cli.js` и `bindings.json` харнесса отсутствуют; `git ls-tree -r … | grep -c '^tooling/'` → 0), так что diff модели — н/п. Размещение, зависимости, писатели и операции не меняются; `bindings.json` н/п; долг не расширен (сокращён); находок L1/L2/L3 нет.
sourceCanon (996): не объявлен (`git grep -c sourceCanon` по `harness.project.json`/`registry/harness-project.json` → rc 1), gate сверки не требуется.
Карта классов: у предмета 095 листа с картой нет (`git grep -l '^## Карта классов' 6bb48b426 -- verdicts | grep 095` → пусто), строгая форма `lib_karta_sdachi.sh` н/п.
Мобильный экран: н/п.
