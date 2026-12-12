FAIL
OBJECT=15823f627797d314406bc106e602d2d025afd7b4
СУД: repo=dev-harness; предмет=246; фаза=реализация; роль=reviewer; вызов=1; модель-план=audit (@opus, config/agent_models.json roles.reviewer); сессия=Reviewer246a; SHA=15823f627797d314406bc106e602d2d025afd7b4; предыдущий=нет

# Вердикт reviewer — 246 реализация (frozen/contracts/246/1), вызов 1

Кандидат: цепочка e97b66a26..15823f627 — fae8b3aa3 implementer (helper, учёт, дверь, freeze, нормы), b9e473e84 architect (фикстуры, пересадка Г-4 в 229), 15823f627 orchestrator (CI-шаг). Копия судьи: /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tc7cea6052/m, ветка wip/246/reviewer от OBJECT. Среда прогонов: `env -i PATH HOME=<копия>/tmp/h TMPDIR=<копия>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=<pinned 0.11.0>`, последовательно, соло.

Итог: два БЛОКа, оба воспроизведены: R246-1 — production-нарушение И2 (и И1 для adversary в рисковом маршруте) в порядке adversary→reviewer; R246-2 — красный CI-шаг check:gen на кандидате. Остальное зелёное собственной мерой; один выживший мутант — ОСТАТОК architect (testFinding=residual).

## Таблица проверок

| # | Проверка | Команда / мера | rc | Сырой результат |
| --- | --- | --- | --- | --- |
| 1 | Область по коммитам | `git diff-tree --no-commit-id --name-only -r <c>` для fae8b3aa3, b9e473e84, 15823f627; `git show -s --format='%an <%ae> / %cn'` | 0 | implementer: 12 файлов = ровно ЗОНА implementer 246 (scripts/judges_policy.py, judges_repair.py, zamok_predmeta.sh, freeze_contract.sh; config/judges-policy.json, judges-repair.schema.json; roles/{critic,orchestrator,reviewer,adversary,arbiter,architect}.md). architect: 13 файлов — 3 в fixtures/workshop_project/bjudzhet_krugov_246/ и 10 в fixtures/workshop_project/judges_policy_229/ (ЗОНА architect frozen/contracts/229/1..3, объединение зон 033). orchestrator: 3 файла = ЗОНА orchestrator. author = committer = имя класса во всех трёх |
| 1 | Неприкасаемые пути | `git diff e97b66a26 15823f627 -- scripts/judge_gate.sh scripts/pre_critic.sh scripts/pre_judge.sh scripts/done_contract.sh scripts/lib_klass_nahodki.py AGENTS.md ROADMAP.md plans` с подсчётом строк `wc -l` | 0 | `0`; `git diff --quiet 'frozen/contracts/246/1^{commit}' 15823f627 -- contracts/246-…md` rc 0 (frozen-текст не тронут); `git merge-base --is-ancestor e97b66a26 15823f627` rc 0 |
| 1 | check_zones.sh | `bash scripts/check_zones.sh . contracts/246-…md` | — | НЕ ЗАВЕРШЁН: убит таймаутом 300 с (суд всей истории). До обрыва FAIL только по чужим коммитам orchestrator `registry/contracts.tsv` «тег … не аннотированный» (теги этой копии) — к 246 не относится. Заменён собственной мерой выше |
| 2 | NORM дословно в 6 ролях | собственный ast-скрипт `.git/scratch-rev246/norm_check.py`: литерал build.py:NORM против строк roles/*.md и строк ПРОВОДКА контракта | 0 | critic, orchestrator, reviewer, adversary, arbiter, architect: `NORM_line_exact= True PROVODKA_eq_NORM= True count= 1` |
| 2 | Г-4 только расширением | `python3 -B -c` с импортом build.py | 0 | `G4_OLD==main old True`, `cfg==G4_NEW True`, `orch has G4_NEW line 1`, `orch has bare G4_OLD line 0`; три прежних предложения Г-4 побайтно в config и roles/orchestrator.md (`all in cfg: True all in orch: True`); добавлено одно предложение 246 |
| 2 | Charter-канал | `grep -c` charter-строки ПРОВОДКА в AGENTS.md | 0 | `1`; внесена owner-коммитом 85fcc6616 «устав — правило 246» (уже в main) |
| 3 | Подгонка: 6 мутаций production | `.git/scratch-rev246/mutate.py <m>` (ast / `bash -n` / json до исполнения), затем `B --repo .`, затем `git checkout -- .` | см. | m1-link (снят UNADDRESSED_DIFF, ремонт без доказанной связи): rc 1, RED proof-unaddressed, freeze-invalid-receipt. m2-g4cfg (удалено прежнее предложение Г-4 в config): rc 1, RED norm-g4-config. m3-class (автор verdictCommit — любой класс судьи вместо своего): rc 0, **CELLS 48 FAILURES 0 — ВЫЖИЛ**. m4-invalid (учёт принимает неудостоверенную строку как repair): rc 1, 15 RED (lock-invalid, все proof-* INVALID, proof-stale-addressed). m5-zamok (дверь считает repair исчерпанием): rc 1, RED lock-repair. m6-freeze (freeze забывает исключение текста контракта): rc 1, RED freeze-text-repair. После каждой `git status --short` пусто |
| 4 | B --repo . | `bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --repo .` | 0 | `CELLS 48 FAILURES 0`; 48 строк `ok` пересчитаны: account 8, lock 3, helper 2, proof 17, freeze 9, future 1, norm 8; 101 с |
| 4 | B --model | то же, `--model` | 0 | `CELLS 48 FAILURES 0` |
| 4 | B --stabs | то же, `--stabs` | 0 | 23 строки `STAB … NAMED_RED True HONEST_NEIGHBOR True`; `STABS 23 ЖИВЫХ 0`; 68 с |
| 4 | B --catalog | то же, `--catalog` | 0 | `CELLS 48 STABS 23 PRODUCTION_RED 35` |
| 4 | B --sintaksis | то же, `--sintaksis` | 0 | `SYNTAX 0` |
| 4 | context.py | `python3 -B fixtures/workshop_project/bjudzhet_krugov_246/context.py` | 0 | `FROZEN 223 INTERSECTIONS 449 MISSING 0` |
| 4 | Регресс 229 --repo . | `bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --repo .` | 0 | `KLETKI 169 KRASNYH 0`; 590 с |
| 4 | Регресс 229 --model | то же, `--model` | 0 | `KLETKI 169 KRASNYH 0` |
| 4 | Регресс 229 --stabs | то же, `--stabs` | 0 | `STABY 62 SVJAZI 84 ZHIVYH 0`; пересаженные стабы norm-Г-4/Г-7/Г-9-orchestrator — `RED NORM_DELIVERY_MISSING roles/orchestrator.md` |
| 4 | Регресс 171 | `bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --repo .` | 0 | `KLETKI=71 ZELENYE=71 KRASNYE=0` |
| 4 | Регресс 245 | `bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --repo .` | 0 | `CELLS 37 FAILURES 0` |
| 4 | Регресс 239 | `bash fixtures/workshop_project/kesh_karty_239/red_kesh_karty_239.sh --repo .` | 0 | `КЛЕТКИ 16 КРАСНЫХ 0` |
| 4 | check_spec_ready | `bash scripts/check_spec_ready.sh . contracts/246-…md` | 0 | `OK` |
| 4 | check_provodka --grammar | `bash scripts/check_provodka.sh --grammar . contracts/246-…md` | 0 | вывод пуст |
| 4 | check_provodka полный | `bash scripts/check_provodka.sh . contracts/246-…md` | 0 | вывод пуст; role-каналы — 6 норм найдены моей мерой выше, charter — owner 85fcc6616 |
| 4 | check_threat_model | `bash scripts/check_threat_model.sh . contracts/246-…md` | 0 | `модель угроз: секция валидна (ЗАЩИЩАЕТ 3 буллет(ов), НЕ ЗАЩИЩАЕТ 3 буллет(ов))` |
| 4 | check_sdacha --run | `bash scripts/check_sdacha.sh . contracts/246-…md --run` | 0 | `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=2)`; 518 с |
| 4 | gen_ci_steps --check | `bash scripts/gen_ci_steps.sh --check` | 0 | вывод пуст |
| 4 | check_ci_weights | `bash scripts/check_ci_weights.sh` | 0 | `ok: веса по замеру: 168 ключей` |
| 4 | **gen:harness --check** | `npm run gen:harness -- --check` | **1** | `FAIL расходится с roles/adversary.md: adversary.md` … то же для arbiter, architect, critic, orchestrator, reviewer; `Перегенерируйте: node scripts/gen-harness.ts`. На main e97b66a26 (временный worktree, удалён): `харнес соответствует roles/ (13 ролей)`, rc 0. См. R246-2 |
| 5 | CI-шаг | строка `check:bjudzhet-krugov-246-family-selftest` в registry/ci-steps.tsv, разбита по `&&` | 0 | `gen_ci_steps --check`; pinned shellcheck v0.11.0; B `--repo .`, `--stabs`, `--catalog`, `--sintaksis`; `python3 -B …/context.py` — ровно «Правило done» контракта; вес 330 ≥ замер 229 (`registry/ci-zamery.tsv`: `330 229 0`); ci.yml — один hunk `@@ -267,19 +267,19` внутри `# BEGIN/END GENERATED CI JOBS (083)`, ключ в lane l4 |

## Воспроизведение Б-1

Тот же Git-мир и те же настоящие CLI, что у клеток батареи (`probe.world(role='adversary', variant='valid')`, `probe.accounting`, `jp.old.sudit` с `scripts/zamok_predmeta.sh`), код python подан через stdin, установка — OBJECT 15823f627:

```
ACCOUNTING adversary on repair OBJECT: 0 'repair\n' ''
ACCOUNTING reviewer on SAME OBJECT: 0 'JUDGES_REPAIR_INVALID ADDRESS\n' ''
HELPER reviewer on SAME OBJECT: 1 '' 'ОТКАЗ: JUDGES_REPAIR_INVALID ADDRESS\n'
DOOR reviewer on SAME OBJECT: rc 1 START rows 0 ledger unchanged True
DOOR stderr tail: ОТКАЗ: OBJECT_UZHE_SUZHEN: JUDGES_REPAIR_INVALID ADDRESS repo=dev-harness subject=141 role=reviewer object=862925379c04e62b104cd4fd48b097f0ec679fa2
```

## БЛОК R246-1

JUDGES_DEFECT {"evidence":"reproduce: probe.world(role=adversary,variant=valid) then scripts/judges_policy.py accounting --role reviewer --object <adversary-repair OBJECT> -> rc0 stdout \"JUDGES_REPAIR_INVALID ADDRESS\"; scripts/zamok_predmeta.sh reviewer on same OBJECT -> rc1 \"ОТКАЗ: OBJECT_UZHE_SUZHEN: JUDGES_REPAIR_INVALID ADDRESS\", START 0 (verdicts/review/contracts-246-impl-v1.md §Воспроизведение Б-1)","id":"R246-1","paths":["scripts/judges_repair.py","scripts/judges_policy.py","fixtures/workshop_project/bjudzhet_krugov_246/probe.py","fixtures/workshop_project/bjudzhet_krugov_246/repair_model.py","fixtures/workshop_project/bjudzhet_krugov_246/build.py","fixtures/workshop_project/bjudzhet_krugov_246/source.json","fixtures/workshop_project/bjudzhet_krugov_246/SDACHA.md","fixtures/workshop_project/bjudzhet_krugov_246/evidence.txt"]}

Класс: БЛОК, production-нарушение И2 («… порядок adversary→reviewer неизменны») и, в рисковом маршруте, И1 для adversary. Исполнитель ремонта — implementer (production), регресс-клетка — architect.

Где: `scripts/judges_repair.py` `classify` — `row['role'] != role` даёт `raise ValueError('ADDRESS')`; `scripts/judges_policy.py` `accounting` печатает `JUDGES_REPAIR_INVALID ADDRESS`; `scripts/zamok_predmeta.sh` ветвь `JUDGES_REPAIR_INVALID*` даёт `otp OBJECT_UZHE_SUZHEN`.

Наблюдение: конформная строка допуска adversary на новом OBJECT делает этот OBJECT недоступным reviewer (симметрично: ремонт reviewer запирает adversary). У рискового предмета reviewer идёт после adversary на ТОМ ЖЕ OBJECT, а scripts/done_contract.sh требует accept обоих на одном OBJECT. Значит удостоверенный ремонт adversary либо запирает reviewer, либо требует нового OBJECT без строки допуска, где adversary судит заново обычным счётным кругом — ровно счётная остановка доказанного ремонта, которую R-0833 снимает. До 246 (main) reviewer на новом OBJECT такого отказа не получал. Контракт защищает «от переноса исключения на чужой класс» — чужой класс не должен получать ИСКЛЮЧЕНИЯ, но и ОТКАЗА получать не должен.

Более простая форма, проходящая те же клетки: строка допуска, адресованная другому классу судьи и конформная для СВОЕГО класса, даёт текущему классу `ordinary`; неконформная — прежний INVALID. Клетка proof-foreign-role при этом остаётся зелёной: её строка с role=adversary указывает verdicts/critic/… и автора critic, то есть неконформна и для adversary. Нужна регресс-клетка «reviewer после удостоверенного ремонта adversary на том же OBJECT допускается обычным путём, ровно один START».

## БЛОК R246-2

JUDGES_DEFECT {"evidence":"reproduce: npm run gen:harness -- --check on OBJECT -> rc1 \"FAIL расходится с roles/{adversary,arbiter,architect,critic,orchestrator,reviewer}.md\"; same command on main e97b66a26 -> rc0; CI step check:gen (lane l1)","id":"R246-2","paths":[".omp/agents/adversary.md",".omp/agents/arbiter.md",".omp/agents/architect.md",".omp/agents/critic.md",".omp/agents/orchestrator.md",".omp/agents/reviewer.md"]}

Класс: БЛОК, красный обязательный шаг CI кандидата. Исполнитель ремонта — implementer.

Изменены шесть roles/*.md, производные `.omp/agents/*.md` (отслеживаются git) не перегенерированы: `npm run gen:harness -- --check` rc 1 на OBJECT, rc 0 на main e97b66a26. Шаг `check:gen` (`registry/ci-steps.tsv:220`, `npm run check:gen`) стоит в lane l1 `.github/workflows/ci.yml` — после слияния main краснеет. Ремонт механический: `node scripts/gen-harness.ts` (в моей копии: «обновлено файлов: 6», +25/−1 — только раздел 246 и строка Г-4; откат `git checkout -- .`). `.omp/agents/{critic,adversary,reviewer,architect,orchestrator}.md` — в ЗОНЕ implementer frozen/contracts/229; `.omp/agents/arbiter.md` — в зонах implementer других замороженных контрактов (объединение 033).

## СОВЕТ

- С-1 (orchestrator): helper требует, чтобы весь diff verdictCommit..OBJECT лежал в путях ОДНОГО блока. Оба блока этого вердикта одним OBJECT со строкой допуска не удостоверить (UNADDRESSED_DIFF — именованный отказ двери). Рабочий порядок: ремонт по одному блоку на OBJECT со своей строкой допуска; recheck reviewer на первом ремонте повторяет оставшийся блок своим `## БЛОК` со строкой JUDGES_DEFECT, и следующий ремонт ссылается на него (иначе STALE_VERDICT). Либо общий ремонт без строки допуска — обычный вызов 2 (в пределах бюджета).
- С-2 (architect): `fixtures/workshop_project/judges_policy_229/source.json` в b9e473e84 переснял и соседний пин 224 (frozen/contracts/224/2 на /3 и строку ПЕРЕСЕЧЕНИЕ 247) — побочный эффект штатного build.py при пересадке; в границах зоны architect 229, к 246 не относится; отметить в листе сдачи явно.
- С-3: пересадка на main не потеряла дельту main: e97b66a26 — предок OBJECT, `git diff e97b66a26 15823f627` — 28 путей, все в трёх зонах выше; удалений вне Г-4/пинов нет.

## ОСТАТОК

- ОСТАТОК-A (architect, testFinding=residual): мутант m3-class (в проверке автора verdictCommit `!= role` заменено на `not in JUDGE_ROLES`) батареей не пойман — `CELLS 48 FAILURES 0`. Клетка proof-wrong-author берёт автора `architect` (не судья), поэтому подмена «FAIL другого класса судьи удостоверяет ремонт этого класса» не различается. Production честен: `scripts/judges_repair.py` сверяет `%an` с буквальным `role` и даёт `VERDICT_AUTHOR`. Нужна клетка с автором другого класса судьи.
- ОСТАТОК: К-01 (НЕ ЗАЩИЩАЕТ п.1, cognitive-only: истинность «доказанности» и семантическая адресность diff) — не укусил: helper проверяет только форму и происхождение, evidence не оценивает (`scripts/judges_repair.py`, docstring и `classify`).
- ОСТАТОК: К-02 (НЕ ЗАЩИЩАЕТ п.2, подмена installation/ledger/авторства тем же uid) — не укусил: автор verdictCommit — `user.name` в кооперативной модели 140/229; дифф её не меняет.

## ПРОВОДКА (контракт 038)

guard=scripts/zamok_predmeta.sh — барьер именно этого предмета: дверь вызывает `judges_policy.py accounting`, который классифицирует ремонт до START (клетки lock-repair, lock-invalid, lock-same-object; мутант m5 краснит lock-repair). role-каналы: шесть ролей несут NORM дословно (мера выше). charter-канал: AGENTS.md, owner-коммит 85fcc6616. Поведенческая норма идёт role-каналом — соответствует.

## Паразитная сложность (контракт 050)

- scripts/judges_repair.py (новый): (1) «Общий helper проверяет профиль … адрес, автора …», И1–И3; (2) состояния не вводит — чтение Git и профиля, вывод `repair` / `ordinary` либо `ОТКАЗ: JUDGES_REPAIR_INVALID причина`; (3) свойство меняется в одном файле плюс схема, число не выросло; (4) 6 флагов, 2 rc против ~15 проверок происхождения — модуль глубокий; (5) потребители judges_policy.py, freeze_contract.sh, клетки helper-*; JSON не разбирает сам (jsonschema). ESSENTIAL.
- config/judges-repair.schema.json: (1) «Schema стандартным JSON Schema»; (2) нет; (3) 1 файл (эталон фикстуры побайтно равен, `cmp` rc 0); (4) —; (5) `record()`. ESSENTIAL.
- judges_policy.py, запасной `classify` при отсутствии модуля: (1) «Прежние случаи без repair receipt сохраняют прежние результаты» — фикстуры 140/229 копируют judges_policy.py без helper (odin_agent_140/closure_235.py, judges_policy_229/probe.py); (2) нет; (3) 1; (4) интерфейс не растёт; (5) эти батареи. ESSENTIAL. Новые статусы `repair` и `JUDGES_REPAIR_INVALID …` названы контрактом — ESSENTIAL.
- freeze_contract.sh, ветвь 246: (1) И3; (2) нет; (3) 1; (4) вызов helper с `--freeze-contract`; (5) клетки freeze-*. ESSENTIAL.
- zamok_predmeta.sh, ветвь case: (1) «дверь даёт именованный отказ до START без записи»; (2)–(5) без нового состояния/интерфейса, клетки lock-*. ESSENTIAL.
- CI-шаг check:bjudzhet-krugov-246-family-selftest: (1) «Правило done»; потребитель — CI. ESSENTIAL.

СВЕРКА-АРХИТЕКТУРЫ: не применимо — контракт 246 «АРХИТЕКТУРА: не применимо — инструмент станции, не продуктовая операция 188»; модель и bindings 188 диффом не затронуты.

СВЕРКА-СТАНДАРТОВ: не применимо — AGENTS.md dev-harness не объявляет docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md (в docs/ их нет).

## НЕ проверено

- `scripts/check_zones.sh` штатно (таймаут 300 с на суде всей истории; заменён собственной мерой по трём коммитам).
- Живой путь prepare→START на станции и CI на GitHub — не запускал, только локальные прогоны выше.
- `B --repo .` на исходном production (историческое Production-before rc 1, FAILURES 35) — только по evidence.txt, не мной.
- Мобильных экранов в предмете нет.

## ОКРУЖЕНИЕ

Charter-норма уже в main (owner 85fcc6616) — не блок. Вердикт адресован OBJECT 15823f627; пересборка ветки на новый main меняет OBJECT, и accept предыдущего OBJECT не наследуется.
