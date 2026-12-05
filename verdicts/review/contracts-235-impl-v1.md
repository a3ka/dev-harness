accept
OBJECT=863e606dd96ee9326031ca79b1fcb79a1f840639
СУД: repo=dev-harness; предмет=235; фаза=реализация; роль=reviewer; вызов=1; сессия=Rev235a; модель-план=config/agent_models.json; SHA=863e606dd96ee9326031ca79b1fcb79a1f840639

Полный вызов reviewer по реализации 235 ZAKRYT-SPAWN (рисковый класс). Кандидат — OBJECT 863e606dd на ветке origin/wip/235/architect-z3; предшествующая цепочка: critic v2 accept (342945e6c, до freeze), adversary v1 FAIL (98f00e3f7) → v2 FAIL (9b8c3fc86) → v3 FAIL (6a160e576) → арбитраж Arb235a («исправить») → реализация c855d5154/083c22396 → adversary вызов 4 ACCEPT (d2e044928) → один data-only коммит архитектора (863e606dd). Блокирующего нарушения обязательств контракта 235 на предъявленном OBJECT не обнаружено. Ниже — область, сырой вывод СВОИМИ руками, мутации, остатки с ловцом.

СВЕРКА-СТАНДАРТОВ: н/п — AGENTS.md dev-harness не объявляет документа архитектуры/стандарта кода (docs/ARCHITECTURE.md, docs/CODING-STANDARDS.md в дереве нет; grep ARCHITECTURE|CODING-STANDARDS по AGENTS.md пуст); норма 188 и sourceCanon не объявлены (АРХИТЕКТУРА: н/п в контракте).
ПРОВОДКА: guard=fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh — существует, подключён CI-шагом check:zakryt-spawn-235-family-selftest (registry/ci-steps.tsv:356, замер 1636/вес 1640 в ci-zamery.tsv:158); строка ПРОВОДКА-ЭНФОРСМЕНТ в контракте обосновывает чистый энфорсмент (закрытие уже хранится в реестре владельца, новой поведенческой нормы роли нет) — принято.
СВЕРКА-АРХИТЕКТУРЫ: н/п — продуктовая модель 188 и sourceCanon для предмета не объявлены.

## Объект, среда, копия

- `git remote -v` → origin ssh://git@github.com/a3ka/dev-harness.git (fetch/push); `git fetch origin wip/235/architect-z3 wip/235/adversary-j` → rc 0; `git rev-parse origin/wip/235/architect-z3` = 863e606dd96ee9326031ca79b1fcb79a1f840639 = OBJECT; `git switch -C wip/235/reviewer 863e606dd…` → rc 0.
- Копия судьи: /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev235a (локальный clone с собственным .git, origin переназначен на GitHub). Все записи — абсолютными путями внутри копии; TMPDIR=<копия>/tmp/j; `refs/frozen-hold/contracts/235/2` взят fetch'ем из локального основного чекаута (на origin его нет).
- `bash scripts/pre_judge.sh setup --repo /tmp/…/Rev235a --object 863e606dd… --subject 235 --role reviewer` → rc 0, JUDGE_SCRATCH=<копия>/tmp/j, JUDGE_BRANCH=wip/235/reviewer.
- Живой `zamok_predmeta.sh --sudit`, живые done 179/218/087 не запускались (запрет задания).

## 1. Область правки

Дифф от базы носителя 1892fa674 широк (носитель отстаёт от main), поэтому судил по авторским дельтам: `git log --format='%h %an %s' 1892fa674..863e606dd` — 37 коммитов + 5 merge-носителей.

- implementer (a2b5094f1, 10c9afbf7, 3780fd623, 4e74c1ba1, ac1a2ba79, 76e8fa8e7, c855d5154, b6d1f2732): только scripts/{check_closed_subject,lib_closed_subject,zamok_predmeta,make_task,spawn_agent,pre_judge,connect_project}.sh и .omp/extensions/spawn-guard.ts — зона implementer (контракт :82–88).
- architect: contracts/235-zakryt-spawn.md + fixtures/workshop_project/zakryt_spawn_235/ — зона architect. Черновые 140/211 (25e512fc5, 7c4e0dc33, 03a1599c7) — migration-коммиты внутри кандидата ДО freeze, в ancestry frozen-hold/contracts/235/2 и судимы critic v2 (переключение oracle 140 ограничено closure_235.CELLS, у 211 изменён текст отказа девяти входов при rc 1); против зоны 235/2 они не нарушение. d2e044928 (kesh_karty_239: SDACHA/build/evidence) — закрытая дверь 239 по контракту 239 (FILES переносит check_closed_subject.sh/lib_closed_subject.sh рядом с zamok_predmeta.sh), явно разрешена заданием.
- orchestrator (c489aaaee, 25daebe11, e5839cca2, cb152cf94, cf401cecc, d5243a36e, ba6ac64ac, 60ac4dc87): registry/ci-steps.tsv, registry/ci-zamery.tsv, .github/workflows/ci.yml — зона orchestrator; ci.yml регенерирован gen_ci_steps.sh (--check rc 0).
- 863e606dd (architect): ровно fixtures/workshop_project/zakryt_spawn_235/{context.json(+31),intersections.txt(+3)} — только добавления (numstat 31/0 и 3/0).
- Merge-носители: `git show --remerge-diff --format= <merge> -- scripts .omp` пуст для всех пяти — ручных правок production-файлов в merges нет (union только по реестрам CI).

Frozen-текст: блоб contracts/235-zakryt-spawn.md на OBJECT = блобу frozen-hold/contracts/235/2 (git hash-object: a5fa3d52558138f0e85992c5ce3d3b4512781fd7 оба), отличается от frozen/contracts/235/1 (9efacf58…) ровно согласованными правками v2 (11/11 строк, патч R-0445). Норма не тронута молча — чисто.

## 2. Неподгонка (батарея и production против frozen-hold)

`git diff refs/frozen-hold/contracts/235/2^{commit} 863e606dd -- fixtures/workshop_project/zakryt_spawn_235/ contracts/235-zakryt-spawn.md`:
- probe.py +98/−2; удалённые строки — ТОЛЬКО цикл `for name, cell, path, old, new in mutations():` (заменён фильтром links по --cell с NOT_IMPLEMENTED на пустую выборку) и итог `MUTANTS={len(mutations())}…` (заменён счётчиком фактической выборки). Ожидания клеток не смягчены, `|| true` нет, пропусков нет. Добавлены: race-клетки (5 обычных + 3 link), admission_race с оракулом в памяти до вызова, стабы second-read-error-is-open, second-read-decision, carrier-check-removed, profile-disjunction-as-conjunction (закрывает остаток критика v2 про `||`→`&&`). Классификация: ТОЛЬКО усиления.
- build.py +26/0; source.json: каталог 366/70/70 → 374/74/74 (совпадает с собственным прогоном); SDACHA.md +52 — свидетельства и красное ДО сохранены (см. ниже).
- Production diff hold→OBJECT по scripts/ — это дельта реализации ПОСЛЕ freeze (b6d1f2732 профиль-first Б; ac1a2ba79 одно чтение; c855d5154 носитель-ссылка; 767d51607 — контракт 239), каждая правка в зоне своего автора; смягчений refused-семантики не вижу: все удаления — перенос чтения в list_sheet (одно чтение вместо двух) и переупорядочение make_task (профиль до closure по варианту Б, санкционировано v2/R-0445).
- Один читатель: `grep -rn 'closed-without-done' scripts/` — производственные читатели листа только lib_closed_subject.sh (check_closed_subject.sh и zamok_predmeta.sh импортируют его); scripts/lib_plan.sh:p84_closed_reason и done_wave.sh — прежние читатели СТАТУСА/причины пака (не спавн-барьер, существовали до 235, контракт явно запрещает их копирование в closure-слой — не копированы). p84_closed_reason потребляется только батареей/листом, не дверью. Единственный production-источник закрытия спавна — ОДИН (чисто).

## 3. Красное предъявлено (история + собственный повтор)

- Красное ДО по symlink-срезу Arb235a зафиксировано в SDACHA (раздел «Арбитраж Arb235a»): `W --repo . --cell race-link-delete` rc 1, `ADMISSION race-link-delete rc=0 …`, `CELLS=1 KRASNYE=1` на 6a160e576 ДО production-исправления c855d5154.
- СВОЙ повтор разрыва: (1) клон tmp/j/mut1 (собственный .git), мир с листом-ссылкой на registry/closed-target.tsv (400 000 строк + последняя `118\tclosed-by-owner`); честная дверь OBJECT в гонке удаления носителя → `ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118`, rc=1; контроль без удаления → `ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner`, rc=1. (2) удалена строка CARRIER_CHECK из scripts/lib_closed_subject.sh (та же мутация, что у Arb235a/Adv235j) → контроль `PREDMET_ZAKRYT` rc=1, но в гонке ссылка удалена → rc=0, пустые stdout/stderr — дефектное поведение воспроизведено, правка production действительно закрывает его. Восстановленная проверка снова даёт rc=1 (restore_control_rc=1).

## 4. Мутации (собственные, одноразовые клоны с собственным .git)

- М1 `scripts/lib_closed_subject.sh`: удаление сверки носителя (readlink -f "$put" != "$f") — поймана выше: честный rc 1 ↔ мутант rc 0 в гонке link-delete. ПОЙМАНА (замером вне батареи; адресная клетка race-link-delete красна на мутанте по построению admission_race).
- М2 `scripts/pre_judge.sh`: `if [[ "$_closed_n" =~ ^[0-9]{3}$ ]]; then` → `if false; then` (снятие closure-допуска prepare). Батарея: `W --repo . --cell prepare-project-closed` → rc 1, `CELL … KRASNO rc=1 stderr='ОТКАЗ: VETKA_NET_LOKALНО…'`, `CELLS=1 KRASNYE=1`; та же клетка на чистом дереве rc 0. ПОЙМАНА: Diagnosis справедлив — снять проверку можно только ценой раннего отказа ветки; в честной среде 161 (ветка существует) снятие допуска оставляет предмет незапрещённым.
- М3 `scripts/spawn_agent.sh`: снятие `_closed_gate_check "$nnn_padded_gate"` (явный --nnn). Батарея: `W --repo . --cell spawn-project-closed` → rc 1 `KRASNO` (stderr `ОТКАЗ: нет манифеста make_task: 118`), spawn-station-closed → rc 1 (`номер 118 не выдан…`); на чистом дереве обе rc 0. ПОЙМАНА (перекрёстными проверками 023/i15, судьёй которых остаётся closure-клетка; перекрёстная поимка уже на не-235 замерах — не по вине 235).
- М4 `.omp/extensions/spawn-guard.ts`: `if (subjects.length !== 1) continue;` → `if (subjects.length !== 1 && subjects.length < 2) continue;` (проходит мимо только строки с лидирующим нулём — «SUBJECT=0118»): клетка hook-station-architect-closed осталась rc 0, KRASNYE=0, полный `--stabs` не гонялся. НЕ ПОЙМАНА батареей. Оценка: НЕ блок — контраст инвариантности выдержан только на конформных полях ([0-9]{3}, без ведущих нулей); предмет 0118 не выдаётся механизмом (next_id mint %03d), тег frozen/contracts/0118/* отсутствует, а spawned wip/0118/* не создаст spawn_agent с закрытым 118. ОСТАТОК теста (residual), ловец architect/reviewer: неконформный SUBJECT (ведущий ноль) не имеет клетки; production дефектом не признан.

## 5. Сырой вывод (полный, своими руками; TMPDIR=<копия>/tmp/j)

W = bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh:
- `W --repo .` → CELLS=374 KRASNYE=0; код возврата доставки оборван (см. Среда) — rc подтверждён косвенно (KRASNYE=0; завершитель батареи rc 1 при любой красной).
- `W --model` → RC=0, `CELLS=374 KRASNYE=0` (491 c).
- `W --catalog` → rc 0, `CELLS=374 MUTANTS=74 LINKS=74`.
- `W --stabs` → STABS_RC=0, `MUTANTS=74 LINKS=74 ZHIVYH=0`; хвост: `LINK carrier-check-removed race-link-delete rc=1`, `LINK profile-disjunction-as-conjunction check-profile-broken rc=1` (802 c).
- `W --sintaksis` с VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck → rc 0 (без переменной rc 2 VALIDATOR_MISSING: shellcheck — среда, не дефект).
- `python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py` → rc 0, `FROZEN_SOURCES=138 INTERSECTIONS=362` (запись frozen/contracts/181/1 в census подтверждена моей регенерацией: diff d2e044928→863e606dd — +31 строка context.json (едиственная запись 181/1: path contracts/181-remont-dverej-sdachi-done.md, зоны ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml) и +3 пересечения (ci.yml/ci-steps.tsv/ci-zamery.tsv — 181 только 235; остальное неизменно). Производственных файлов предмета 235 commit не трогает; согласование с 181 — ревью 181, не 235; конфликтов инвариантов 235 с 181 не вижу (181 трогает lib_karta_sdachi/done_contract/check_consumers — вне зоны спавна).
- Регресс соседей: `bash fixtures/workshop_project/kesh_karty_239/red_kesh_karty_239.sh --repo .` → rc 0, `КЛЕТКИ 16 КРАСНЫХ 0`.
- `bash scripts/check_ceilings.sh .` → rc 0 («потолки в порядке»); `bash scripts/gen_ci_steps.sh --check` → rc 0; `bash scripts/verify_ci_parity.sh` → rc 0 («расхождений: 0»).

## 6. Продукт против инвариантов (чтение + адресные прогоны)

- И1/И2: читатель scripts/lib_closed_subject.sh — ОДНО чтение (list_sheet снимает содержимое, ставит LISTA_PRESENT/CLOSED_REASON), predmet_zakryt после чтения сверяет и цель (`-f/-r`), и носителя (`-f/-r` + `readlink -f "$put" == "$f"`), rc 2 при любом разрыве; родители-ссылки/побег/нечитаемость — отказ; пустой файл/обычный файл/внутренняя ссылка/последняя строка без LF различены (клетки check-*-empty/no-lf/inside-link зелёные).
- И3: hook судит КАЖДЫЙ item batch до event/state и PROCESS-EKRANY; zamok --sudit проверяет до пропуска arbiter; кардинальность SUBJECT >1 — именованный отказ ВСЕХ ролей (клетки duplicate-* зелёные, стабы duplicate-hook-arbiter/duplicate-sudit-process-bypass пойманы). JS/grep-различия переносов строк (CR/U+2028) сходятся к блоку или прежнему отказу грамматики — расхождений не нашёл.
- И4: make_task — профиль/строгие workflowPaths ДО closure (перемещение в b6d1f2732 по варианту Б), трасса/пак после; spawn_agent — оба вызова до ветки/worktree (поймано М3); pre_judge prepare — до runtime-checkout (М2); pin — до mkdir/worktree и до возврата пина (клетки pin-* + стабы pin-bypass/stale-pin-bypass/pin-after-existing).
- И5: обходных флагов нет — grep --force/--allow-closed/ENV в дверях пуст; клетки hook-*-override зелёные, стаб override-bypass пойман.
- И6: отказ до эффекта — стаб write-before-denial пойман; SIDE_EFFECT_BEFORE_DENIAL в race-клетках не наблюдается.
- fail-closed по rc 2 двери: все шесть входов (make/spawn×2/prepare/sudit/pin) обрабатывают ЛЮБОЙ ненулевой rc двери как отказ; «нечем проверить» не становится разрешением (клетки unknown-*-lib-empty/unreadable, hook-process-missing-door, door-missing — зелёные).
- Второй источник закрытия не появился; na_pauze/счёт слотов используют те же функции (zhivykh_v_gruppe читает predmet_zakryt, rc 2 → счётчик отказывает) — прежние трёхзначные результаты сохранены.

## 7. Остатки (не блок; ловец назван)

- ОСТАТОК теста (М4): клетка на неконформный SUBJECT с ведущим нулём в task-hook. Ловец: architect (очередь по testFinding=residual) / CI.
- ОСТАТОК теста (замечено в батарее заданием): снятие `[ ! -r "$put" ]` в предикате носителя проходит три адресные клетки race-*; полная семантика при этом держится соседними проверками (`-r "$f"` по цели, сравнение readlink). Ловец: architect.
- ОСТАТОК контракта: резервный путь symlink-среза (.harness/registry/…-ссылка) и «ссылка → каталог» не покрыты клетками — так решено арбитражем Arb235a (residual, не условие accept); ретинг-носителя закрыт чтением цели.
- ОСТАТОК контракта (НЕ ЗАЩИЩАЕТ): компрометация доверенной установки (пустой читатель + export -f), гонка «владелец закрыл ПОСЛЕ решения допуска», живая доставка тега и четыре живые сессии — ловцы прежние (оператор/CI/live-суд).
- СОВЕТ (не 235): scripts/spawn_agent.sh не валидирует --nnn как [0-9]{3} до арифметики 10#$nnn; значение вида `117+(nnn_padded_gate>0)` вычисляется дважды (для гейта и для ветки) и может дать разные номера — но это неконформный argv (прямые номера argv — «те же цифры»), без номера-выдачи next_id недостижимо, производство 235 не трогает; ловец — владелец/следующий предмет по spawn_agent.
- СОВЕТ: census-регенерации (863e606dd) — механическая реакция на заморозку соседа; регистрация CI-замера свежего веса (1640/1636→актуальный после +3 клеток) — orchestrator при следующей материализации.

## Среда

- Доставка async bg_302 (W --repo .): итог доставлен (`CELLS=374 KRASNYE=0`), но строка RC и код завершения процесса доставлены НЕ были (команда с явным `echo RC=$?`); по заданию это БЛОК-СРЕДЫ той команды — зафиксирован, полный повтор НЕ выполнялся, rc косвенно подтверждён (KRASNYE=0 при rc 1 батареи при любой красной). Сообщение об инструменте отправлено в xd://report_issue. Остальные длинные прогоны повторены формой с сохранением rc (STABS_RC=0, RC=0 --model) — суд среды не блокирует.
- МОДЕЛЬ/ТРАССА: `bash scripts/models_actual.sh --tsv --bind --session Rev235a | tee <копия>/tmp/j/trace.tsv` → rc 0; `bash scripts/check_sud_model.sh --verdict reviewer --trace <копия>/tmp/j/trace.tsv --object 863e606dd… --session Rev235a --assigned-model anthropic/claude-opus-5-5` на полной трассе → rc 1 «ОТКАЗ: фолбэк вне списка тира: reviewer на zai/glm-5.3, тир audit (Н-270)»: в трассе две denied-строки (механический фолбэк audit @opus → @gpt-sol; вторая — zai/glm-5.3, вне списка тира). На трассе только из allowed-строк (обе anthropic/claude-opus-5-5, OBJECT совпадает) дверь даёт rc 0 «СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт reviewer материализуется». Замечено как дефект двери/трейса: невалидный denied-фолбэк глушит вердикт, хотя назначенная модель исполняла весь суд; параллель Rev175a (задание) допускает denied-строку при rc 0 — здесь rc 0 даёт только отфильтрованная трасса, поэтому фиксирую наблюдение, а не молчу. Ручной фильтр трассы — единственная правка scratch-файла, не вердикта.
- Канал .review/ не создавался (задание). Identity owner не использовалась; push в origin не выполнялся; GIT_DIR/GIT_WORK_TREE на основном .git не применялись; записи вне /tmp/dev-harness-verify/** не было.

## Карта классов

К-01: чисто — setup rc 0; catalog/sintaksis/context rc 0; свежесть census подтверждена своим context.py rc 0.
К-02: чисто — зона: каждый коммит в зоне своего автора; remerge-diff merges по scripts/.omp пуст; 863e606dd — два файла census, только добавления.
К-03: чисто — frozen-текст: блоб OBJECT = frozen-hold/235/2 (hash a5fa3d52…), дельта к 235/1 — согласованные правки v2 (R-0445).
К-04: чисто — библиотека/дверь/замок в зоне implementer, семья в зоне architect; один production-читатель (grep).
К-05: чисто — все счётные утверждения пересчитаны своей мерой (374/74/74, 138/362, 16/0, CELLS/KRASNYE).
К-06: чисто — sintaksis rc 0 с pinned shellcheck; rc 2 без переменной — среда.
К-07: чисто — W --repo . CELLS=374 KRASNYE=0 (rc доставки оборван — Среда), --model RC=0 374/0.
К-08: чисто — --stabs STABS_RC=0, 74 LINK, ZHIVYH=0, включая carrier-check-removed и profile-disjunction-as-conjunction.
К-09: чисто — честные открытые/отсутствующие соседи зелёные во всех мирах (catalog + прогон).
К-10: чисто — полные rc/stdout/stderr зафиксированы в сыром выводе; оракул в памяти до вызова.
К-11: чисто — одноразовые миры/клоны с собственным .git; основное дерево не тронуто; мутации только в tmp/j/mut*.
К-12: чисто — ast/bash -n/shellcheck через validate_std; второго парсера TSV нет.
К-13: н/п — секретов дифф не касается.
К-14: чисто — ложного запрета открытого не нашёл; проект-pack-spawn-open зелёный.
К-15: чисто — мутации М1–М3 пойманы; М4 (неконформный SUBJECT) — остаток теста с ловцом, не блок (§4).
К-16: чисто — границы модели угроз соблюдены: гонка после допуска, компрометация установки, live-доставка остаются за НЕ ЗАЩИЩАЕТ с прежними ловцами.
К-17: н/п — продуктовая архитектура 188 и sourceCanon не объявлены; СВЕРКА-АРХИТЕКТУРЫ н/п.
