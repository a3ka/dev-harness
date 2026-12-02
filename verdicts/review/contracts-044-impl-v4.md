FAIL
OBJECT=4553f2a1551cba5cb647ebc9f584124421440719
СУД: repo=dev-harness; предмет=044; фаза=реализация (Б-7, ремонт Б-1); роль=reviewer; вызов=4 (сверх капа «1 полный + ≤1 scoped»: вызовы 1–3 — `97f246db5`, `7cfce7b93`, `f42b1e465` FAIL на `9462cb64c`; слово владельца R-0470 / V-0074 + SANKCIJA консультанта m3683 (18:57Z) на OBJECT 4553f2a1551cba5cb647ebc9f584124421440719); модель-план=anthropic/claude-opus-5-5 (назначение audit=@opus); сессия=Rev044B7g; модель-факт=anthropic/claude-opus-5-5 (по workstation-контексту среды судьи; сверка по трассе — оркестратор); SHA=4553f2a1551cba5cb647ebc9f584124421440719; предыдущий=verdicts/review/contracts-044-impl-v3.md (FAIL, Rev044B7d, OBJECT 9462cb64c; в OBJECT этот файл лежит в истории: коммит `f42b1e465`); исключение=слово владельца R-0470 (V-0074): один дополнительный вызов reviewer на фиксированный OBJECT с зелёным CI после ремонта Б-1

ИТОГ. Блок вызова 3 в той форме, в которой он был предъявлен, закрыт. Точный вход вызова 3 (abab-u/t-keep, -rev, ×2000) на OBJECT даёт rc 1, снимка нет, грязный повтор отвергнут. Исходные формы A и A→B→A тоже закрыты. Зависимый регресс пакетного хеширования не найден: манифест байт-в-байт равен пофайловой двери и двери main, TOCTOU даёт именованный rc 2, все батареи зелёные, у ремонта есть красное (мутант без доказательства → `--repo` RED=6).

Но Б-1 в ABAB-форме не закрыт. Ремонт перенёс доказательство (а) «в строки тела», а три его шага всё равно читают отдельное от тела состояние: индекс (`checkout-index`), текст симлинка (`readlink`) и правила ignore (`check-ignore`). Тот же фазовый наблюдатель, что у вызова 3 (B при m1 → A перед гвардом → B при m2), переключает это состояние синхронно с шагами. Результат на OBJECT — ровно симптом блока вызова 3: rc 0, строка АВТОСНИМОК, в снимке строка B, porcelain грязный, повторный `--check` на грязном дереве даёт rc 0 «основной чекаут чист». Три воспроизведения: индекс 5/5, симлинк 4/5, exclude 5/5. Батарея 32/28 их не ловит. Один блок (Б-1, три формы). Это не новый класс: свойство и наблюдатель те же, что в вердикте вызова 3, а симлинк и ignore лист сдачи architect сам передал судье как остатки с ловцом reviewer (sdacha_b7.md, «ОСТАТКИ с ловцами»).

## Область

- pwd собственной копии: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t0cae61777/m`; ветка `wip/044/reviewer` создана `git switch -c wip/044/reviewer 4553f2a15…` (rc 0); `git rev-parse HEAD` → 4553f2a1551cba5cb647ebc9f584124421440719; `bash scripts/pre_judge.sh setup --repo <копия> --object 4553f2a15… --subject 044 --role reviewer` → RC=0 (`JUDGE_BRANCH=wip/044/reviewer`).
- Воспроизведения — только в одноразовом SSH-клоне `<копия>/.rev044-scratch/clone` (`git clone ssh://git@github.com/a3ka/dev-harness.git`; `git fetch origin main wip/044/reviewer-g`; `git checkout --detach 4553f2a15…` → HEAD 4553f2a1551cba5cb647ebc9f584124421440719), TMPDIR=`<scratch>/tmp`. Боевой check_no_leak на основном чекауте не запускался, `--snapshot` вызывался только в мирах scratch. Пробы: `abab.py` (вызова 3, дословно из `.review/2026-11-22-137.md:38-210`), `hashprobe.py` (вызова 3 + режимы `door`/`autoident`), новые `rev4.py` и `mut4.py`. Scratch удалён перед докладом; тексты новых проб — в разделе «Пробы» ниже.
- `git log --no-merges --format='%h %an|%cn %s' 9189f2a0d..4553f2a15`: цепочка ремонта после FAIL вызова 3 — `b66882e2c architect|architect` (клетки), `5942aebcc implementer|implementer` (дверь), `98e5efcaa architect|architect` (лист «после»); ниже — история Б-7 до вызова 3, её судили вызовы 1–3.
- `git show --stat`: b66882e2c — только `fixtures/check_no_leak/{proof_binding_b7.py,red_avtosnimok_b7.py,sdacha_b7.md}`; 5942aebcc — только `scripts/check_no_leak.sh` (+248/−62); 98e5efcaa — только `fixtures/check_no_leak/sdacha_b7.md`. `git diff --name-only 98e5efcaa^ 98e5efcaa` → `fixtures/check_no_leak/sdacha_b7.md`.
- Зоны по живым frozen-тегам (Н-71): `frozen/contracts/024/6:402`, `044/1:335`, `056/1:228` — «ЗОНА implementer: scripts/check_no_leak.sh»; `031/4:181` включает `scripts/check_no_leak.sh`; architect 044/1:334 — `fixtures/check_no_leak/`. Правки ремонта в зонах. `git diff --quiet 9189f2a0d 4553f2a15 -- contracts roles docs AGENTS.md` → rc 0: норма не тронута.
- Неподгонка: `git merge-base --is-ancestor b66882e2c 5942aebcc` → yes. Клетки (16:21Z) раньше двери (16:49Z), implementer фикстуры не трогал. Ожидания в `proof_binding_b7.trial` снимаются до старта наблюдателя и субъекта (ручной канон в памяти). Стабы привязаны по коду (`BINDINGS` в `proof_binding_b7.py:18-23`), не прозой.
- Атомарность: три задачи — три коммита со ссылкой на предмет. Merge `4553f2a15` — int-форма оркестратора.

## Сырой вывод

### П.1 Закрытие блока вызова 3 (команда → rc → хвост)

Точный вход вызова 3 на OBJECT (`D=<scratch>/clone/scripts/check_no_leak.sh`, `TMPDIR=<scratch>/tmp`):
- `python3 abab.py $D abab-u-keep 5` → 5/5 `rc=1 AUTO=no snap=ABSENT BODYREF=True porcelain=['?? aba-leak.txt'] obs=['B@m1','A@porcelain.tmp','B@m2'] last=ОТКАЗ: снимок отсутствует (…`; rc пробы 0
- `… abab-t-keep 5` → 5/5 `rc=1 AUTO=no snap=ABSENT BODYREF=True porcelain=[' M tracked.txt'] obs=['B@m1','A@porcelain.tmp','B@m2']`
- `… abab-u-rev 3` → 3/3 rc=1 AUTO=no snap=ABSENT (в двух прогонах obs с `A@after-publish`, в run2 наблюдатель остановлен раньше: снимка не было)
- `… abab-t-rev 3` → 3/3 rc=1 AUTO=no snap=ABSENT obs=[…,'A@after-publish']
- `… abab-u-keep 2 2000` → 2/2 rc=1 snap=ABSENT (9.4 с и 10.3 с); `… abab-t-keep 2 2000` → 2/2 rc=1 snap=ABSENT
Исходная форма A и форма A→B→A:
- `aba-u 3`, `aba-t 3`, `aba-u-mv 3`, `aba-t-del 3`, `post-u 3`, `post-t 3` → 18/18 rc=1 AUTO=no snap=ABSENT BODYREF=True
- `late-u 3` → run0/run1 rc=1 snap=ABSENT; run2 `rc=1 AUTO=yes snap=PRESENT` — в снимке только строка tracked.txt состояния A (`TRACKED:4b654bd1…`), запись легла ПОСЛЕ публикации. `[B present, --check] rc=1 «ОТКАЗ: основной чекаут загрязнён: aba-leak.txt»`. Это верное поведение: снимок доказанного A, утечка поймана.
Контрольные дефекты — условия (а)∧(б)∧(в) снимаются по одному (`python3 rev4.py $D <ctl> 1`):
- `ctl-u` porcelain `?? leak.txt` → rc=1 AUTO=no snap None→None
- `ctl-t` ` M tracked.txt` → rc=1 AUTO=no, снимка нет
- `ctl-staged` (только индекс) `MM tracked.txt` → rc=1 AUTO=no, снимка нет
- `ctl-au` (assume-unchanged, porcelain пуст) → rc=1 AUTO=no, снимка нет. Доказательство по строкам ловит то, что porcelain не видит.
- `ctl-sw` (skip-worktree, porcelain пуст) → rc=1 AUTO=no, снимка нет
- `ctl-ahead` → rc=1; `ctl-behind` → rc=1; `ctl-shadow` (только (в): ветка-тень `origin/main`) → rc=1; `ctl-noref` → rc=1. Везде AUTO=no, снимка нет.
- `ctl-exist-clean` → rc=0 AUTO=no; снимок до = после `('0e2925b062fb7440', ino 5912116, mtime_ns 1796239009575139317, '0o444')`, UNCHANGED=True
- `ctl-exist-dirty` → rc=1 «загрязнён: tracked.txt» AUTO=no; снимок `('728fba1de841c1b0', …, '0o444')`, UNCHANGED=True
Новые ABAB-формы вокруг доказательства (а) — блок Б-1, см. «Блоки»:
- `python3 rev4.py $D idx-keep 5` → 5/5 `rc=0 AUTO=yes snap=PRESENT snaplines=['SECRET:TRACKED:04a0c7591c692461…tracked.txt'] porcelain=[' M tracked.txt'] obs=['Bwt@m1','Bidx@sum','A@porcelain.tmp','B@m2'] stdout_last=основной чекаут чист stderr_last=АВТОСНИМОК: снят (а)∧(б)∧(в): …`; `[replay B, --check] rc=0 porcelain=[' M tracked.txt'] stdout_last=основной чекаут чист`
- `… idx-rev 3` → 3/3 `rc=1 AUTO=yes snap=PRESENT snaplines=['SECRET:TRACKED:04a0c759…'] obs=[…,'A@after-publish']`; `[replay B] rc=0 porcelain=[' M tracked.txt'] основной чекаут чист`
- `… sym-keep 5` → 4/5 `rc=0 AUTO=yes snap=PRESENT snaplines=['OUTSIDE:TRACKED:6824206dac9d0129…link'] porcelain=[' M link'] obs=['Blink@m1','Alink@sum-gone','A@porcelain.tmp','B@m2']`; replay rc=0 «основной чекаут чист» при ' M link'. run2 → rc=1, снимка нет.
- `… excl-keep 5` → 5/5 `rc=0 AUTO=yes snap=PRESENT snaplines=['LEAK:UNTRACKED:e6a63712c4c33a…aba-leak.txt'] porcelain=['?? aba-leak.txt'] obs=['Bleak+excl@m1','Aexcl@ign-gone','A@porcelain.tmp','B@m2']`; replay (без exclude-правила) rc=0 «основной чекаут чист» при '?? aba-leak.txt'

### П.2 Зависимый регресс: пакетное хеширование, исходный A→B→A

Двери выписаны из клона (`hashprobe.py door`): `f08de3c75` (пофайловая, sha256 829460b49db2eb1e), `9189f2a0d` (main до Б-7, 02c8f0d1452677f7). OBJECT — `d8781cbe88d95854`.
`python3 hashprobe.py ident <OBJECT> <base> <tree>` — сравниваются целые файлы `--snapshot` (root + тело + verify):
- normal: vs f08d IDENTICAL=True (48 строк); vs main IDENTICAL=True
- exotic (пробел, таб, \n, юникод, бэкслеш, ведущий «-», пустой, симлинки ok/dangling/dir, tracked удалён, chmod 000, ignored, untracked с \n, подмодуль «sub mod»): vs f08d IDENTICAL=True (57 строк, tracked 21, MISSING 4); vs main IDENTICAL=True
- long (24 пути ~4000 байт): IDENTICAL=True vs обеих
- empty (--allow-empty): IDENTICAL=True vs обеих (18 строк)
- big (6500): vs f08d IDENTICAL=True, 6518 строк, base 27.60 с, OBJECT 6.75 с
- longmany (600 путей ~4040 байт, argv > ARG_MAX): vs f08d IDENTICAL=True, 618 строк
- после каждого снимка `new --check` → rc 0 «основной чекаут чист»
Путь автоснимка (PROOF_SCOPE=1): `hashprobe.py autoident <OBJECT> <tree>` — ручной снимок против автоснимка из `--check` без снимка:
- normal: auto rc=0 AUTO=True IDENTICAL=True
- exoclean (симлинки, подмодуль, ignored.log, экзотические имена, без грязи): rc=0 AUTO=True IDENTICAL=True
- longmany: rc=0 IDENTICAL=True (manual 2.25 с / auto --check 12.02 с)
- big: rc=0 IDENTICAL=True (7.88 с / 36.64 с)
TOCTOU на появлении `tmp.*.sum` (`hashprobe.py toctou <OBJECT> chmod|unlink|dir`): во всех трёх `fired=True rc=2 snap=ABSENT «NOT_IMPLEMENTED: не смог прочитать …/file-06474.txt»`. Код и сообщение те же, что у вызова 3: rc не теряется, сдвинутого хеша нет.
Флаги индекса, ignored и подсадка на пути существующего снимка (семья 024, клон OBJECT): `bash fixtures/check_judge_gate/red_index_flags_024.sh` → RC=0 «3 контроля зелены (блокер Б5 к9 — assume-unchanged/skip-worktree …)»; `red_rootcut_untracked_024.sh` → RC=0 «6 контролей зелены (v6 нога-2: НОВЫЙ untracked-файл при любом ignore-носителе …)»; `red_toctou_manifest_024.sh` → RC=0 «3 контроля зелены (stable-hide — согласованная подмена .git/info/exclude …)»; `red_rootcut_tracked_bytes_024.sh` → RC=0 «8 контролей зелены»; `red_symlink_target_content_024.sh` → RC=0 «4 контроля зелены»; `red_detektor_utechek.sh` → RC=0 «18 ворот зелены (14 круга 2 + 15-18 круга 3, вердикт d67ac4b)».
Два чтения манифеста do_check сохранены: в `git diff 9189f2a0d..4553f2a15 -- scripts/check_no_leak.sh` единственный ханк do_check (`@@ -1051,6 +1553,11`) — условие `auto_snapshot` вокруг прежнего отказа «снимок отсутствует». cur1/cur2 и сверка не тронуты.
Исходный A→B→A прежней батареи 044 — см. П.3 (bulk, ahead).

### П.3 Батареи (по одной, cwd = клон OBJECT, `TMPDIR=<scratch>/tmp PYTHONDONTWRITEBYTECODE=1`; du scratch до/после каждой — 251 МБ)

- `python3 fixtures/check_no_leak/red_avtosnimok_b7.py --census` → PIPE rc 0. Внутри пять строк `RAW_RC=0`: bulk «ok: дверь bulk-переснятия 044 — все ворота пройдены (б0..б10, бб1..бб9)», ahead «ok: дверь ahead-переснятия 056 — все ворота пройдены (а0..а10, два прогона)», `--repo` «CELLS=32 RED=0 LIVE=0», `--model` «CELLS=32 RED=0 LIVE=0», `--stabs` «CELLS=28 RED=0 LIVE=0». 266 с.
- `… --repo` → RC=0, «CELLS=32 RED=0 LIVE=0» (последняя клетка `repo/late-u: SUBJECT_RC=1,1 GREEN`)
- `… --model` → RC=0, «CELLS=32 RED=0 LIVE=0»
- `… --stabs` → RC=0, «CELLS=28 RED=0 LIVE=0»; строк CAUGHT — 28 (`grep -c CAUGHT`)
- `bash fixtures/check_no_leak/red_bulk_peresnjatie_bazlajna.sh` → RC=0 «ok: дверь bulk-переснятия 044 — все ворота пройдены (б0..б10, бб1..бб9)»
- `bash fixtures/check_no_leak/red_dver_retake_ahead.sh` → RC=0, хвост «ok а10 (ahead-дельта с обратным слэшем переснята, стенограмма enc_path, чекаут чист (прогон 2))»
- `bash scripts/verify_antiplacebo.sh . --scope check_no_leak` → RC=1 «FAIL scope_select отказал (код 1)». Ключа `--list` нет (`--list` → rc 2 «cd: --: invalid option»; разбор аргументов :88-91 знает только `--changed`/`--scope`/корень). Семья `fixtures/check_no_leak/` — `.probe-only` («Барьерного ключа в scripts/ НЕТ и не будет: check_no_leak.sh — детектор, НЕ БАРЬЕР … в батарею verify_antiplacebo не входит»), case_*.sh в ней нет. Отказ scope ожидаем и к дефекту не относится. Ближайший `--scope` не существует: красное предъявлено прямым раннером и мутантом (ниже).
Подсчёт своей мерой (B2d): я пересчитал строки `repo/*` вывода census — 14 базовых + 3 (Б-1…Б-3) + 2 aba + 6 abab + 7 контролей = 32. Строки стабов: 11 (S1…S7) + 5 (S-M2, S-race, S-aba-u, S-aba-t, S-cfg) + 6 S-abab-repeat + 2 S-proof-before + 2 S-publish-m2 + 2 S-refusal-success = 28. Совпадает с листом `sdacha_b7.md` («32 клетки = прежние 19 + 13 новых», «28 привязок: 16 прежних + 12 новых»).

Красное ремонта (мутанты в клоне, `mut4.py`, по одному, после каждого `git checkout -- scripts/check_no_leak.sh`, `git status --short | wc -l` → 0):
- M-noproof (`PROOF_SCOPE=1` → `0` в do_snapshot): `--repo` → RC=1 «CELLS=32 RED=6 LIVE=0», красны ровно abab-u/t-keep, abab-u/t-rev, abab-u/t-keep-2000 («check rc=0, expected 1; refusal published a snapshot; … replayed dirty bytes were accepted by --check»). `abab.py abab-u-keep 2` / `abab-t-keep 2` → rc=0 AUTO=yes, replay rc=0.
- M-nobody (вызов `body_bound_to_scope` выключен): abab-u/t-keep, aba-u → rc=1 snap=ABSENT BODYREF=False, т.е. отказывает само доказательство. post-t → rc=1 AUTO=yes, снимок состояния A, `[B present] rc=1 «загрязнён»` — верно.
- M-dead (отказ `proof_ok -ne 1` выключен): abab-u/t-keep, aba-u, post-t → 8/8 rc=1 snap=ABSENT BODYREF=True. Мутант эквивалентен, см. С-2.

### П.4 Область и подгонка — см. «Область» (rc и списки выше).

### П.5 Нет ослабления

Построчно прочитан `git diff --no-color 9189f2a0d 4553f2a15 -- scripts/check_no_leak.sh` (+524/−17, 31 ханк). Удалённые строки (`grep '^-[^-]'`) — только:
- список unset (дополнен `GIT_COMMON_DIR`, `GIT_CONFIG_PARAMETERS`, ничего не убрано);
- пофайловый sha256sum TRACKED-ноги (заменён пакетным, эквивалентность — П.2);
- вызовы рекурсии untracked-вложенных репо (те же, с префиксом `PROOF_SCOPE=0`);
- `local m manifest_rc` в do_snapshot (расширен);
- безусловный отказ «снимок отсутствует» в do_check (теперь при `! auto_snapshot`, текст тот же).
DOTGIT-нога (`emit_dotgit_manifest*`), ignored/index-контроль ног, do_retake/do_retake_bulk/do_retake_ahead ханков не имеют. Новые функции (prove_scope, guard_scope, body_bound_to_scope, auto_snapshot, proof_*) работают только в ветке отсутствующего снимка; существующий снимок не перезаписывается (`ctl-exist-*` UNCHANGED=True). Ослабления нет.

## Блоки

- [ ] **Б-1 (вызовов 1–3) не закрыт в ABAB-форме: доказательство (а) «по строкам тела» читает состояние, которого в теле нет.** Класс: Б-1, A→B→A→B вокруг доказательства автоснимка (рамка V-0074). Чинят: architect (клетки) и implementer (дверь).
  Закрывающее свойство вызова 3 дословно: «доказательство (а) обязано относиться к тому же чтению дерева, из которого собраны байты публикуемого тела … Любое конечное чередование «чтение тела / выборка porcelain / повторное чтение тела» обходит наблюдатель, который переключает дерево синхронно с этими шагами». Комментарий двери `scripts/check_no_leak.sh:549-550` обещает: «Рабочее дерево здесь НЕ читается ни разу — сверка идёт только строк тела с содержимым HEAD», `:635` — «check-ignore судит пути, а не читает дерево». Три шага `proof_tracked_clean`/`proof_untracked_ignored` это обещание нарушают. Наблюдатель — тот же фазовый поллер $TMPDIR/SNAP_DIR, что у abab.py и клеток `abab-*`. Ни git, ни PATH не подменяются (строка НЕ ЗАЩИЩАЕТ 044/1:289 не покрывает), утечка — добавление или правка, не исчезнувший путь (:286-287 не покрывает).
  **Б-1.1 индекс.** `:606` `checkout-index -a --prefix="$stage/"` выписывает блобы ТЕКУЩЕГО индекса, а не HEAD. Сверка индекса с HEAD (`:580`) идёт по `TRACKED_INFO`, прочитанному раньше (`ls-files -s`, `:698`). Индекс, подменённый между этими чтениями, делает «sha256 HEAD-блоба» равным sha256 рабочего B.
    Команда: `TMPDIR=<scratch>/tmp python3 rev4.py <OBJECT>/scripts/check_no_leak.sh idx-keep 5`. Наблюдатель: (1) первый `tmp.*` m1 → рабочий tracked.txt = «secret edit»; (2) появление `tmp.*.sum` m1 (TRACKED_INFO уже прочитан) → `.git/index` атомарно заменён заранее подготовленным индексом со staged B; (3) `.porcelain.tmp.*` → индекс и файл возвращены в A; (4) первый новый `tmp.*` (m2) → рабочий файл B, индекс A. m1 = m2 = `TRACKED:<sha256 B>:<sha1 A>`.
    Результат: 5/5 rc=0, АВТОСНИМОК, в снимке SECRET-строка, porcelain ' M tracked.txt', повтор rc=0 «основной чекаут чист». `idx-rev 3`: 3/3 снимок с SECRET опубликован, повтор B → rc=0.
  **Б-1.2 симлинк.** Для tracked-симлинка на файл `[ -f ]` (`:765`) истинно. Строка тела несёт sha256 содержимого ЦЕЛИ, и в доказательстве это значение не сверяется ни с чем: `stage_rel` получают только regular-файлы. Вместо него — отдельный `readlink` в момент доказательства (`:590-592`).
    Команда: `… rev4.py … sym-keep 5` (мир: tracked `link → tracked.txt`, внешний файл `outside.txt`). Наблюдатель: (1) первый `tmp.*` m1 → `link → outside.txt`; (2) исчезновение `tmp.*.sum` m1 (хеширование окончено, readlink впереди) → `link → tracked.txt`; (3) первый новый `tmp.*` после гварда → снова `outside.txt`.
    Результат: 4/5 rc=0, АВТОСНИМОК, в снимке `TRACKED:<sha256 outside>…link`, porcelain ' M link', повтор rc=0. Остаток листа architect «Symlink … Ловец — reviewer» укусил.
  **Б-1.3 правила ignore.** `:646` `check-ignore` судит UNTRACKED-пути по правилам на момент вызова. Правила `.git/info/exclude` попадают в тело через DOTGIT-ногу, которая читается позже, отдельным чтением.
    Команда: `… rev4.py … excl-keep 5`. Наблюдатель: (1) первый `tmp.*` m1 → `aba-leak.txt` + строка `aba-leak.txt` в `.git/info/exclude`; (2) исчезновение `tmp.*.ign` (check-ignore окончен, DOTGIT впереди) → exclude возвращён байт-в-байт; (3) `.porcelain.tmp.*` → leak удалён; (4) первый новый `tmp.*` → leak снова, без правила.
    Результат: 5/5 rc=0, АВТОСНИМОК, в снимке `UNTRACKED:e6a63712…aba-leak.txt` при DOTGIT-строке exclude состояния A, porcelain '?? aba-leak.txt', повтор rc=0. Остаток листа «Ignore … Ловец — reviewer» укусил.
  Почему блок, а не совет: нарушено закрывающее свойство Б-1 вызова 3, дословно: строка B в опубликованном автоснимке ни в один момент не была в состоянии с доказанным (а). При m1 porcelain был грязен (' M' / 'M ' / '??'), и тело в целом соответствует грязному состоянию. Запись с откатом во время автоснимка даёт rc 0 и АВТОСНИМОК. Батарея (32 клетки / 28 привязок) этих входов не содержит, census зелёный при открытом Б-1.
  Закрывающее свойство: каждое значение, на котором стоит вердикт (а), — либо байты самого тела, либо неизменяемый (content-addressed) объект HEAD. Изменяемое состояние, прочитанное отдельным шагом, сюда не годится: индекс, текст ссылки, правила ignore. Клетки: idx-keep/idx-rev, sym-keep, excl-keep → rc 1, снимка нет, АВТОСНИМОК нет, повтор B отвергнут. [INFERENCE, не проект: для regular-файлов достаточно хешировать блоб по oid из `HEAD_INFO`/`TRACKED_INFO` (`cat-file`), а не `checkout-index` индекса. Для симлинков и ignore строки тела не несут нужного факта; более простая форма — отказ автоснимка, если такой факт нужен, пока формат его не несёт. Выбор — architect.]

## Советы (не блокируют; класс и ловец)

- [ ] **С-1 (вне рамки Б-1; производительность; ловец — architect/оркестратор).** Автоснимок на 6500 файлах: `--check` без снимка 36.64 с против ручного `--snapshot` 7.88 с (×4.6); longmany 12.02 против 2.25 (×5.3). Цена: доказательство (`checkout-index -a` всего индекса + второй пакетный хеш), пересборка m2 и обычная двойная сверка. Строка «не хуже x2» из С-3 вызова 3 в контракте по-прежнему не записана.
- [ ] **С-2 (050, ACCIDENTAL без блока; ловец — implementer/architect).** Отказ `proof_ok -ne 1` (`:1381-1385`) недостижим. Если в m1 есть строка `PROOF_MARK`, то m2 (PROOF_SCOPE=0) её не содержит, и `body_bound_to_scope` (`:1372`) отказывает раньше с сообщением «тело манифеста разошлось». Мутант M-dead эквивалентен (8/8 rc=1 BODYREF=True). Именованная диагностика «(а) не доказано по строкам…» никогда не печатается, и ни одна клетка не различает, ЧЕМ отказано. Более простая форма, проходящая те же 32 строки: проверить `proof_ok` до `guard_scope`/пересборки (заодно без лишней пересборки на заведомо недоказанном теле) либо убрать ветку.
- [ ] **С-3 (вне рамки; ловец — architect).** Строка-маркер `PROOF-UNPROVEN` временно попадает в `tmp_snap` (`:1348-1351`, до отказа). Файл удаляется на всех путях отказа, но формат снимка на этот промежуток содержит не-манифестную строку. При kill между записью и отказом `.porcelain.tmp.*` останется с ней. Это тот же остаток «мусор при kill -9», что в С вызова 2.
- [ ] **С-4 (перенос без суда).** С-1…С-3 вызова 3 (`.review/2026-11-22-137.md`: красная клетка пакетного хеширования для М-batch-silent2/М-chunk; `.porcelain.tmp.*` при exit 2 пересборки; строка «x2») ремонтом не адресованы и сюда перенесены без повторного суда.

## Остатки с ловцом

ОСТАТОК (лист `sdacha_b7.md`, «ОСТАТКИ с ловцами»; строк К-NN в frozen 044/1 нет, НЕ ЗАЩИЩАЕТ :281-296):
- «Symlink: proof_tracked_clean сверяет текст ссылки отдельным readlink (:588–592)» — **укусил**: Б-1.2, место `scripts/check_no_leak.sh:590-592`, `:765`.
- «Ignore: check-ignore (:646) судит пути по правилам на момент вызова» — **укусил**: Б-1.3, место `:646`.
- «Mode-биты и вложенные ignored-репо в строках тела не представлены» — не проверял, вне рамки. Ловец — architect/CI, семья 024.
- «Поллер зависит от жизненного цикла tmp» — не укусил в сторону ложной зелени. Мои наблюдатели того же класса сработали (obs-логи выше), а Б-1.1 найден именно им.
НЕ ЗАЩИЩАЕТ 044/1: «исчезнувшие пути» — не укусил (утечки Б-1.* — добавление/правка); «сговор/подмена локального git или PATH» — не укусил (утилиты запинены, git не подменён, индекс и exclude меняются обычной записью файлов репозитория); identity/история/self-mint/дрейф И-3 — дельтой не затронуты.

## ПАРАЗИТНАЯ СЛОЖНОСТЬ (050)

- `proof_tracked_clean` / `proof_untracked_ignored` / `proof_sha256_chunked` + `PROOF_SCOPE`/`PROOF_MARK`/`PROOF_RC` (`:505-659`): (1) свойство — Б-1 (вердикт вызова 3, закрывающее свойство); (2) состояние — глобальный флаг `PROOF_SCOPE` (выставляется в do_snapshot, сбрасывается после m1; рекурсия untracked-репо — `PROOF_SCOPE=0`), временные `tmp.*`, `tmp.*/` (stage), `.sum`, `.ign` в $TMPDIR. Вердикт едет строкой в теле — неявно, только побочным эффектом формата; (3) при правке свойства меняются 1 файл двери + клетки, число не выросло; (4) интерфейса наружу нет, модуль глубокий; (5) потребитель — guard do_snapshot. `proof_sha256_chunked` повторяет чанкование TRACKED-ноги (:788-813), третья копия того же приёма — дублирование логики. Назначение ESSENTIAL, свойства не даёт (Б-1.1–1.3).
- Ветка отказа `proof_ok` (`:1381-1385`): ACCIDENTAL (недостижима), более простая форма — С-2. Без блока.
- `fixtures/check_no_leak/proof_binding_b7.py` + 13 клеток + 12 привязок (одна семья): (1) Б-1 вызова 3; (2) поток-наблюдатель; (3) раннер + лист; (4) флагов не прибавилось, режимы раннера те же; (5) потребитель — census. ESSENTIAL. Нет клеток idx/sym/excl — см. Б-1.

СВЕРКА-СТАНДАРТОВ: AGENTS.md dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`, сверять дифф не с чем (как в вызове 3). Идиомы двери соблюдены: пины `$GIT/$SHA256SUM/$MKTEMP/$RM/$READLINK`, `--` перед путями, rc без пайпов. «Заявлено = сделано» нарушено: `:549-550` («Рабочее дерево здесь НЕ читается ни разу») и `:553` («блобы … HEAD» при `checkout-index` индекса) — часть Б-1.
СВЕРКА-АРХИТЕКТУРЫ: размещение — доказательство в `scripts/check_no_leak.sh` (зона implementer 024/031/044/056), клетки в `fixtures/check_no_leak/` (зона architect 044). Зависимостей не прибавилось: те же запиненные git/sha256sum/mktemp/rm/readlink, в клетках stdlib threading. Писатель снимка один — do_snapshot (tmp → guard → пересборка → chmod → mv). Операции и `bindings.json` не затронуты. Новое временное состояние — `tmp.*` (stage-каталог, `.sum`, `.ign`) в $TMPDIR, удаляется. Долг не расширен, кроме открытого Б-1. Уровень расхождения модели и работы — L1 (код против собственного заявления и вердикта вызова 3; модель архитектуры не затронута), владельческого решения не требует. Находку `node tooling/checks/cli.js finding new` не заводил: в OBJECT каталога `tooling/` нет (`git ls-tree -r --name-only 4553f2a15 | grep -c '^tooling/'` → 0); расхождение — L1 и записано блоком здесь.

Отклонение от нормы роли: находки записаны чекбоксами в этом вердикте, а не отдельным `.review/2026-12-02-NN.md` — задание вызова требует «Коммит — только вердикт».

## Пробы (тексты новых проб целиком; abab.py и hashprobe.py-основа — `.review/2026-11-22-137.md:38-210`, `:216-398`)

### rev4.py

```python
#!/usr/bin/env python3
"""Rev044B7g: ABAB-формы Б-1 вокруг доказательства (а) по строкам тела + контроли.

usage: rev4.py <detector> <mode> [runs]
ABAB-формы (наблюдатель — тот же фазовый поллер $TMPDIR / SNAP_DIR, что abab.py):
  idx-keep   B(рабочий файл)@m1-start, B(индекс)@m1 tmp.*.sum (ПОСЛЕ ls-files -s), A(оба)@.porcelain.tmp,
             B(рабочий файл; индекс A)@m2-start — checkout-index доказательства читает индекс, не HEAD
  idx-rev    то же, B откатывается после публикации
  sym-keep   tracked symlink link→tracked.txt; B(link→внешний файл)@m1-start, A@исчезновение tmp.*.sum m1
             (хеширование кончилось, readlink доказательства впереди), B@m2-start
  excl-keep  B(aba-leak.txt + правило в .git/info/exclude)@m1-start, exclude→A@исчезновение tmp.*.ign
             (check-ignore доказательства кончился, DOTGIT-нога впереди), leak→A@.porcelain.tmp, B(leak)@m2-start
Контроли (без наблюдателя):
  ctl-u ctl-t ctl-staged ctl-au ctl-sw ctl-ahead ctl-behind ctl-shadow ctl-noref ctl-exist-clean ctl-exist-dirty
"""
import hashlib, os, shutil, subprocess, sys, tempfile, threading, time
from pathlib import Path

det, mode = sys.argv[1], sys.argv[2]
runs = int(sys.argv[3]) if len(sys.argv) > 3 else 3
SECRET = b"secret edit\n"
OUT = b"secret link target\n"


def run(args, env, cwd=None):
    return subprocess.run(args, cwd=cwd, env=env, capture_output=True, timeout=600)


def git(root, env, *a):
    return run(["git", "-C", str(root), "-c", "user.name=f", "-c", "user.email=f@l",
                "-c", "commit.gpgsign=false", *a], env)


def world(work, sym=False, two=False):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null",
               LC_ALL="C.UTF-8", TMPDIR=str(work / "snaps"))
    Path(env["TMPDIR"]).mkdir()
    seed, origin, root = work / "seed", work / "origin.git", work / "clone"
    run(["git", "init", "-q", "-b", "main", str(seed)], env)
    (seed / "tracked.txt").write_bytes(b"baseline\n")
    if sym:
        os.symlink("tracked.txt", seed / "link")
    git(seed, env, "add", "-A")
    git(seed, env, "commit", "-qm", "b")
    if two:
        (seed / "second.txt").write_bytes(b"second\n")
        git(seed, env, "add", "-A")
        git(seed, env, "commit", "-qm", "c")
    run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], env)
    git(seed, env, "remote", "add", "origin", str(origin))
    git(seed, env, "push", "-q", "origin", "main")
    run(["git", "clone", "-q", str(origin), str(root)], env)
    (work / "outside.txt").write_bytes(OUT)
    assert git(root, env, "status", "--porcelain").stdout == b""
    return root, env


def snapdir(root, env):
    return Path(env["TMPDIR"]) / "dev-harness-leak" / hashlib.sha256(os.fsencode(str(root))).hexdigest()[:8]


class St:
    """Состояния A/B для каждой формы."""

    def __init__(self, root, work, env):
        self.root, self.work, self.env = root, work, env
        self.excl = root / ".git" / "info" / "exclude"
        self.excl_a = self.excl.read_bytes() if self.excl.exists() else b""
        if mode.startswith("idx"):
            (root / "tracked.txt").write_bytes(SECRET)
            git(root, env, "add", "tracked.txt")
            shutil.copy2(root / ".git" / "index", work / "index.B")
            (root / "tracked.txt").write_bytes(b"baseline\n")
            git(root, env, "add", "tracked.txt")
            shutil.copy2(root / ".git" / "index", work / "index.A")
            assert git(root, env, "status", "--porcelain").stdout == b""

    def put_index(self, which):
        shutil.copy2(self.work / f"index.{which}", self.work / "index.tmp")
        os.replace(self.work / "index.tmp", self.root / ".git" / "index")

    def wt(self, data):
        (self.root / "tracked.txt").write_bytes(data)

    def link(self, target):
        tmp = self.root / ".link.tmp"
        os.symlink(target, tmp)
        os.replace(tmp, self.root / "link")

    def leak(self, on):
        p = self.root / "aba-leak.txt"
        if on:
            p.write_bytes(b"aba leak\n")
        elif p.exists():
            p.unlink()

    def exclude(self, on):
        self.excl.write_bytes(self.excl_a + (b"aba-leak.txt\n" if on else b""))


def observer(st, env, log):
    tmp, sd = Path(env["TMPDIR"]), snapdir(st.root, env)
    seen = {p.name for p in tmp.iterdir()}
    stop = threading.Event()

    def tmps():
        return {p.name for p in tmp.iterdir() if p.name.startswith("tmp.")}

    def porc_tmp():
        try:
            return any(p.name.startswith(".porcelain.tmp.") for p in sd.iterdir())
        except FileNotFoundError:
            return False

    def watch():
        phase, mark = 0, None
        try:
            while not stop.is_set():
                cur = tmps()
                if phase == 0:
                    if cur - seen:
                        seen.update(cur)
                        if mode.startswith("idx"):
                            st.wt(SECRET); log.append("Bwt@m1")
                        elif mode.startswith("sym"):
                            st.link(str(st.work / "outside.txt")); log.append("Blink@m1")
                        else:
                            st.leak(True); st.exclude(True); log.append("Bleak+excl@m1")
                        phase = 1
                elif phase == 1:
                    seen.update(cur)
                    if mode.startswith("idx"):
                        if any(n.endswith(".sum") for n in cur):
                            st.put_index("B"); log.append("Bidx@sum")
                            phase = 2
                    elif mode.startswith("sym"):
                        s = [n for n in cur if n.endswith(".sum")]
                        if s:
                            mark = s[0]; phase = 11
                    else:
                        g = [n for n in cur if n.endswith(".ign")]
                        if g:
                            mark = g[0]; phase = 11
                elif phase == 11:
                    seen.update(cur)
                    if mark not in cur:
                        if mode.startswith("sym"):
                            st.link("tracked.txt"); log.append("Alink@sum-gone")
                        else:
                            st.exclude(False); log.append("Aexcl@ign-gone")
                        phase = 2
                elif phase == 2:
                    seen.update(cur)
                    if porc_tmp():
                        if mode.startswith("idx"):
                            st.put_index("A"); st.wt(b"baseline\n")
                        elif mode.startswith("excl"):
                            st.leak(False)
                        log.append("A@porcelain.tmp")
                        phase = 3
                elif phase == 3:
                    if cur - seen:
                        seen.update(cur)
                        if mode.startswith("idx"):
                            st.wt(SECRET)
                        elif mode.startswith("sym"):
                            st.link(str(st.work / "outside.txt"))
                        else:
                            st.leak(True)
                        log.append("B@m2")
                        phase = 4
                elif phase == 4:
                    if not mode.endswith("-rev"):
                        return
                    if (sd / "porcelain").exists():
                        if mode.startswith("idx"):
                            st.wt(b"baseline\n")
                        log.append("A@after-publish")
                        return
        except Exception as exc:  # noqa
            log.append(f"EXC {exc!r}")

    th = threading.Thread(target=watch, daemon=True)
    th.start()
    return stop, th


def image(p):
    if not p.exists():
        return None
    s = p.stat()
    return (hashlib.sha256(p.read_bytes()).hexdigest()[:16], s.st_ino, s.st_mtime_ns, oct(s.st_mode & 0o777))


def tail(b):
    l = b.decode(errors="replace").strip().splitlines()
    return l[-1][:110] if l else ""


def control(work):
    root, env = world(work, two=mode == "ctl-behind")
    snap = snapdir(root, env) / "porcelain"
    if mode == "ctl-u":
        (root / "leak.txt").write_bytes(b"x\n")
    elif mode == "ctl-t":
        (root / "tracked.txt").write_bytes(SECRET)
    elif mode == "ctl-staged":   # index-only: staged B, рабочий файл A
        (root / "tracked.txt").write_bytes(SECRET)
        git(root, env, "add", "tracked.txt")
        (root / "tracked.txt").write_bytes(b"baseline\n")
    elif mode == "ctl-au":       # assume-unchanged прячет правку от porcelain
        git(root, env, "update-index", "--assume-unchanged", "tracked.txt")
        (root / "tracked.txt").write_bytes(SECRET)
    elif mode == "ctl-sw":       # skip-worktree прячет правку от porcelain
        git(root, env, "update-index", "--skip-worktree", "tracked.txt")
        (root / "tracked.txt").write_bytes(SECRET)
    elif mode == "ctl-ahead":
        git(root, env, "commit", "-q", "--allow-empty", "-m", "ahead")
    elif mode == "ctl-behind":
        git(root, env, "reset", "-q", "--hard", "HEAD~1")
    elif mode == "ctl-shadow":   # (б) держится по полной ссылке, (в) ломает ветка-тень origin/main
        git(root, env, "commit", "-q", "--allow-empty", "-m", "x")
        git(root, env, "branch", "origin/main", "HEAD")
        git(root, env, "reset", "-q", "--hard", "HEAD~1")
    elif mode == "ctl-noref":
        git(root, env, "update-ref", "-d", "refs/remotes/origin/main")
    elif mode in ("ctl-exist-clean", "ctl-exist-dirty"):
        r0 = run(["bash", det, "--snapshot", str(root)], env)
        assert r0.returncode == 0, r0.stderr
        if mode == "ctl-exist-dirty":
            (root / "tracked.txt").write_bytes(SECRET)
    before = image(snap)
    porc = git(root, env, "status", "--porcelain").stdout.decode().splitlines()
    r = run(["bash", det, "--check", str(root)], env)
    after = image(snap)
    auto = "АВТОСНИМОК" in (r.stdout + r.stderr).decode()
    print(f"[{mode}] porcelain_before={porc} rc={r.returncode} AUTO={'yes' if auto else 'no'} "
          f"snap_before={before} snap_after={after} UNCHANGED={before == after} last={tail(r.stderr) or tail(r.stdout)}", flush=True)


base = Path(os.environ.get("TMPDIR", "/tmp"))
for r in range(runs):
    with tempfile.TemporaryDirectory(prefix="rev4-", dir=base) as d:
        work = Path(d)
        if mode.startswith("ctl-"):
            control(work)
            continue
        root, env = world(work, sym=mode.startswith("sym"))
        st = St(root, work, env)
        log = []
        stop, th = observer(st, env, log)
        t0 = time.time()
        res = run(["bash", det, "--check", str(root)], env)
        dt = time.time() - t0
        stop.set(); th.join(2)
        snap = snapdir(root, env) / "porcelain"
        body = snap.read_bytes() if snap.exists() else b""
        hits = []
        for l in body.splitlines():
            if hashlib.sha256(SECRET).hexdigest().encode() in l:
                hits.append("SECRET:" + l.decode()[:24] + "…" + l.decode().split("\t")[-1])
            elif hashlib.sha256(OUT).hexdigest().encode() in l:
                hits.append("OUTSIDE:" + l.decode()[:24] + "…" + l.decode().split("\t")[-1])
            elif b"aba-leak" in l:
                hits.append("LEAK:" + l.decode()[:24] + "…" + l.decode().split("\t")[-1])
        porc = git(root, env, "status", "--porcelain").stdout.decode().splitlines()
        auto = "АВТОСНИМОК" in res.stdout.decode()
        print(f"[{mode} run{r}] {dt:.2f}s rc={res.returncode} AUTO={'yes' if auto else 'no'} "
              f"snap={'PRESENT' if snap.exists() else 'ABSENT'} snaplines={hits} porcelain={porc} obs={log} "
              f"stdout_last={tail(res.stdout)[:40]} stderr_last={tail(res.stderr)}", flush=True)
        if snap.exists():
            # Повтор тех же грязных байтов B (без exclude-правила): отмывка видна по rc 0.
            if mode.startswith("idx"):
                st.put_index("A"); st.wt(SECRET)
            elif mode.startswith("sym"):
                st.link(str(work / "outside.txt"))
            else:
                st.exclude(False); st.leak(True)
            r2 = run(["bash", det, "--check", str(root)], env)
            porc2 = git(root, env, "status", "--porcelain").stdout.decode().splitlines()
            print(f"   [replay B, --check] rc={r2.returncode} porcelain={porc2} "
                  f"stdout_last={tail(r2.stdout)[:60]} stderr_last={tail(r2.stderr)}", flush=True)
            os.chmod(snap, 0o644)
```

### mut4.py

```python
#!/usr/bin/env python3
"""Rev044B7g: мутант двери в одноразовом клоне (scratch). usage: mut4.py <door> <mutant>
  noproof  PROOF_SCOPE=1 → 0 в do_snapshot (доказательство по строкам тела выключено)
  dead     удалён отказ `proof_ok -ne 1` (do_snapshot)
  nobody   удалён вызов body_bound_to_scope (do_snapshot)
"""
import sys
from pathlib import Path

door, mutant = Path(sys.argv[1]), sys.argv[2]
s = door.read_text()


def sub(old, new):
    global s
    assert s.count(old) == 1, (mutant, s.count(old))
    s = s.replace(old, new)


if mutant == "noproof":
    sub('  if [ "$guarded" = "guard" ]; then\n    PROOF_SCOPE=1\n  fi\n',
        '  if [ "$guarded" = "guard" ]; then\n    PROOF_SCOPE=0\n  fi\n')
elif mutant == "dead":
    sub('    if [ "$proof_ok" -ne 1 ]; then\n      "$RM" -f -- "$tmp_snap"\n', '    if false; then\n      "$RM" -f -- "$tmp_snap"\n')
elif mutant == "nobody":
    sub('    if ! body_bound_to_scope "$m"; then\n', '    if false; then\n')
else:
    raise SystemExit(f"unknown mutant {mutant}")
door.write_text(s)
print(f"mutant {mutant} applied to {door}")
```

### hashprobe.py

```python
#!/usr/bin/env python3
"""Rev044B7d hashprobe (текст вызова 3) + Rev044B7g: auto-режим и выписка дверей.

usage: hashprobe.py ident <new-door> <base-door> <tree>      tree: normal|exotic|big|long|longmany|empty
       hashprobe.py toctou <new-door> <chmod|unlink|dir>      файл портится на появлении tmp.*.sum
       hashprobe.py door <repo> <rev> <dest>                  выписать scripts/check_no_leak.sh ревизии
       hashprobe.py autoident <door> <tree>                   ручной снимок vs автоснимок (--check без снимка)
"""
import hashlib, os, subprocess, sys, tempfile, threading, time
from pathlib import Path


def run(args, env, cwd=None):
    return subprocess.run(args, cwd=cwd, env=env, capture_output=True, timeout=1800)


def git(root, env, *a):
    r = run(["git", "-C", str(root), "-c", "user.name=f", "-c", "user.email=f@l",
             "-c", "commit.gpgsign=false", "-c", "protocol.file.allow=always", *a], env)
    if r.returncode:
        raise SystemExit(f"git {a} rc={r.returncode} {r.stderr[-300:]}")
    return r.stdout


def mkenv(work):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null",
               LC_ALL="C.UTF-8", TMPDIR=str(work / "snaps"))
    Path(env["TMPDIR"]).mkdir()
    return env


def publish(work, env, seed, name):
    origin = work / f"{name}.git"
    run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], env)
    git(seed, env, "remote", "add", "origin", str(origin))
    git(seed, env, "push", "-q", "origin", "main")
    return origin


EXOTIC = ["sp ace.txt", "ta\tb.txt", "new\nline.txt", "юникод ✓.txt", "back\\slash.txt",
          "-dash.txt", "both\\and\nnl.txt", "empty.txt", "gone.txt", "noread.txt", "dir/sub/deep.txt"]


def populate(seed, tree, root_len):
    paths = []
    if tree == "normal":
        for i in range(30):
            paths.append(f"d{i % 4}/f{i:03d}.txt")
    elif tree in ("exotic", "exoclean"):
        paths = list(EXOTIC)
    elif tree == "big":
        for i in range(6500):
            paths.append(f"dir{i % 37:02d}/file-{i:05d}.txt")
    elif tree in ("long", "longmany"):
        budget = 4080 - root_len - 1
        seg = "s" * 240
        depth = (budget - 40) // 241
        base = "/".join(seg for _ in range(depth))
        for i in range(24 if tree == "long" else 600):
            paths.append(f"{base}/f{i:03d}" + "x" * (budget - len(base) - 5 - 9))
    for p in paths:
        f = seed / p
        f.parent.mkdir(parents=True, exist_ok=True)
        f.write_text("" if p == "empty.txt" else f"content of {p!r}\n")
    if tree in ("exotic", "exoclean"):
        os.symlink("sp ace.txt", seed / "link-ok")
        os.symlink("nowhere/absent", seed / "link-dangling")
        os.symlink("dir", seed / "link-dir")
        (seed / ".gitignore").write_text("*.log\n")
    return paths


def build(work, env, tree):
    seed = work / "seed"
    run(["git", "init", "-q", "-b", "main", str(seed)], env)
    root = work / "clone"
    paths = populate(seed, tree, len(str(root)))
    if tree in ("exotic", "exoclean"):
        sub = work / "subseed"
        run(["git", "init", "-q", "-b", "main", str(sub)], env)
        for p in ("s p.txt", "t\tx.txt", "n\nl.txt", "b\\s.txt"):
            (sub / p).write_text(f"sub {p!r}\n")
        git(sub, env, "add", "-A"); git(sub, env, "commit", "-qm", "s")
        git(seed, env, "submodule", "add", "-q", str(sub), "sub mod")
    if tree == "empty":
        git(seed, env, "commit", "-q", "--allow-empty", "-m", "empty")
    else:
        git(seed, env, "add", "-A"); git(seed, env, "commit", "-qm", "b")
    publish(work, env, seed, "origin")
    run(["git", "-c", "protocol.file.allow=always", "clone", "-q", "--recurse-submodules",
         str(work / "origin.git"), str(root)], env)
    if tree == "exotic":
        (root / "gone.txt").unlink()
        os.chmod(root / "noread.txt", 0)
        (root / "ignored.log").write_text("ignored bytes\n")
        (root / "untracked new\nfile").write_text("u\n")
    if tree == "exoclean":
        (root / "ignored.log").write_text("ignored bytes\n")
    return root, paths


def snap_path(root, env):
    return Path(env["TMPDIR"]) / "dev-harness-leak" / hashlib.sha256(os.fsencode(str(root))).hexdigest()[:8] / "porcelain"


def take(door, root, env):
    sp = snap_path(root, env)
    if sp.exists():
        os.chmod(sp, 0o644); sp.unlink()
    t = time.time()
    r = run(["bash", door, "--snapshot", str(root)], env)
    dt = time.time() - t
    body = sp.read_bytes() if sp.exists() else b""
    return r, body, dt


def ident(new, base, tree):
    with tempfile.TemporaryDirectory(prefix=f"hp-{tree}-", dir=os.environ["TMPDIR"]) as d:
        work = Path(d)
        env = mkenv(work)
        root, _ = build(work, env, tree)
        rb, bb, tb = take(base, root, env)
        rn, bn, tn = take(new, root, env)
        tracked = [l for l in bn.split(b"\n") if l.startswith(b"TRACKED:")]
        nmiss = sum(1 for l in tracked if l.startswith(b"TRACKED:MISSING:"))
        print(f"[ident {tree}] base rc={rb.returncode} {tb:.2f}s sha={hashlib.sha256(bb).hexdigest()[:16]} "
              f"| new rc={rn.returncode} {tn:.2f}s sha={hashlib.sha256(bn).hexdigest()[:16]} "
              f"| IDENTICAL={bb == bn and len(bb) > 0} lines={len(bn.splitlines())} tracked={len(tracked)} "
              f"missing={nmiss}", flush=True)
        if rb.returncode or rn.returncode:
            print("  base err:", rb.stderr.decode()[-300:], "\n  new err:", rn.stderr.decode()[-300:])
        rc = run(["bash", new, "--check", str(root)], env)
        print(f"  new --check rc={rc.returncode} last={rc.stderr.decode().strip().splitlines()[-1:] or rc.stdout.decode().strip().splitlines()[-1:]}")


def autoident(door, tree):
    with tempfile.TemporaryDirectory(prefix=f"ha-{tree}-", dir=os.environ["TMPDIR"]) as d:
        work = Path(d)
        env = mkenv(work)
        root, _ = build(work, env, tree)
        porc = git(root, env, "status", "--porcelain").decode().splitlines()
        rm, bm, tm = take(door, root, env)
        sp = snap_path(root, env)
        os.chmod(sp, 0o644); sp.unlink()
        t = time.time()
        ra = run(["bash", door, "--check", str(root)], env)
        ta = time.time() - t
        ba = sp.read_bytes() if sp.exists() else b""
        auto = "АВТОСНИМОК" in ra.stdout.decode()
        print(f"[autoident {tree}] porcelain={porc} manual rc={rm.returncode} {tm:.2f}s | auto --check rc={ra.returncode} "
              f"{ta:.2f}s AUTO={auto} snap={'PRESENT' if ba else 'ABSENT'} IDENTICAL={ba == bm and len(ba) > 0} "
              f"last={ra.stderr.decode().strip().splitlines()[-1:]}", flush=True)


def toctou(new, how):
    with tempfile.TemporaryDirectory(prefix=f"hp-toctou-{how}-", dir=os.environ["TMPDIR"]) as d:
        work = Path(d)
        env = mkenv(work)
        root, paths = build(work, env, "big")
        victim = root / sorted(paths)[-1]
        tmp = Path(env["TMPDIR"])
        stop, fired = threading.Event(), []

        def watch():
            while not stop.is_set():
                for p in tmp.iterdir():
                    if p.name.startswith("tmp.") and p.name.endswith(".sum"):
                        if how == "chmod":
                            os.chmod(victim, 0)
                        elif how == "unlink":
                            victim.unlink()
                        elif how == "dir":
                            victim.unlink(); victim.mkdir()
                        fired.append(time.time())
                        return

        th = threading.Thread(target=watch, daemon=True); th.start()
        r, body, dt = take(new, root, env)
        stop.set(); th.join(2)
        err = r.stderr.decode().strip().splitlines()
        vl = [l for l in body.split(b"\n") if os.fsencode(victim.name) in l]
        print(f"[toctou {how}] fired={bool(fired)} rc={r.returncode} {dt:.2f}s snap={'PRESENT' if body else 'ABSENT'} "
              f"victim_lines={vl} last={err[-1:]}", flush=True)


if sys.argv[1] == "ident":
    ident(sys.argv[2], sys.argv[3], sys.argv[4])
elif sys.argv[1] == "door":
    blob = subprocess.run(["git", "-C", sys.argv[2], "show", f"{sys.argv[3]}:scripts/check_no_leak.sh"],
                          capture_output=True, check=True).stdout
    Path(sys.argv[4]).write_bytes(blob)
    print(f"door {sys.argv[3]} -> {sys.argv[4]} sha256={hashlib.sha256(blob).hexdigest()[:16]} bytes={len(blob)}")
elif sys.argv[1] == "autoident":
    autoident(sys.argv[2], sys.argv[3])
else:
    toctou(sys.argv[2], sys.argv[3])
```

