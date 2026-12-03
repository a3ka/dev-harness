accept
OBJECT=580a60f7fd784b1c4957c95dbe0078c274c03ce3
СУД: repo=dev-harness; предмет=044; фаза=реализация (Б-7, исполнение решения арбитра `verdicts/arbitration/contracts-044-b1.md`: узкая положительная область автоснимка); роль=reviewer; вызов=5 (сверх капа «1 полный + ≤1 scoped»: вызовы 1–4 — `97f246db5`, `7cfce7b93`, `f42b1e465` FAIL на `9462cb64c`, вызов 4 FAIL на `4553f2a15`; слово владельца R-0500 (21:14Z) + SANKCIJA консультанта на OBJECT 580a60f7fd784b1c4957c95dbe0078c274c03ce3); модель-план=anthropic/claude-opus-5-5 (назначение audit=@opus); сессия=Rev044B7h; модель-факт=anthropic/claude-opus-5-5 (по workstation-контексту среды судьи; сверка по трассе — оркестратор); SHA=580a60f7fd784b1c4957c95dbe0078c274c03ce3; предыдущий=verdicts/review/contracts-044-impl-v4.md (FAIL, Rev044B7g, OBJECT 4553f2a15; ветка `wip/044/reviewer-g`); исключение=слово владельца R-0500: один пятый reviewer только на исполнение решения арбитра

ИТОГ. Решение арбитра Arb044a в санкционированной владельцем узкой области исполнено. Блок Б-1.1/Б-1.2/Б-1.3 вызова 4 на OBJECT закрыт. Атаки idx-keep, idx-rev, sym-keep и excl-keep дают rc 1, снимка нет, строки АВТОСНИМОК нет, грязный повтор отвергнут: батарея — 20/20 предъявлений, пробы rev4.py из v4 — 18/18. Мои три соседние перестановки дали 15/15 отказов. Эталон тела действительно взят из закреплённых H/oid: контрольный дефект «живой HEAD вместо SCOPE_PRE_HEAD» на моей перестановке head-move публикует снимок с чужими байтами 5/5, а production отказывает 5/5. Дефекты noraw, untracked и gitlink краснят батарею boundary. Положительная область и честные соседи зелёные. Ручные режимы байт-в-байт равны двери до ремонта и двери main. Все батареи зелёные, CI носителя зелёный. Блоков в рамке нет. Пять советов вне рамки — ниже. Один из них (С-4: отмывка через `refs/replace`, класс TCB Git) требует решения владельца, но по рамке R-0500 и по границе TCB арбитра accept не блокирует.

## Область

- pwd собственной копии: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t04eef95e8/m`; `git switch -c wip/044/reviewer 580a60f7fd784b1c4957c95dbe0078c274c03ce3` → rc 0; `git rev-parse HEAD` → `580a60f7fd784b1c4957c95dbe0078c274c03ce3`; `bash scripts/pre_judge.sh setup --repo <pwd> --object 580a60f7f… --subject 044 --role reviewer` → rc 0 (`JUDGE_BRANCH=wip/044/reviewer`, `JUDGE_SCRATCH=<pwd>/tmp/j`).
- Воспроизведения — только в одноразовом SSH-клоне `<pwd>/.rev044-scratch/clone`: `git clone -q ssh://git@github.com/a3ka/dev-harness.git` → rc 0; `git fetch -q origin main wip/044/reviewer-h wip/int-044/orch-b7x --tags --force` → rc 0; `git checkout -q --detach 580a60f7f…` → rc 0, HEAD = OBJECT = `origin/wip/044/reviewer-h`. Все внутренние миры — bare origin + clone в `TMPDIR=<scratch>/tmp` (одна проба — в `<scratch>/tmp2`). Боевой check_no_leak на основном чекауте и на адресе доставки не запускался. `--snapshot` вызывался только в мирах scratch. Мутанты — только в рабочей копии клона, после каждого `git checkout -- scripts/check_no_leak.sh` и `git status --short | wc -l` → 0.
- Носитель: `origin/wip/int-044/orch-b7x` = `dc292311a2f361437b34d7f700821f02e6785ade`, родители `f3327de0e` (main) и `580a60f7f`. `git diff --stat 580a60f7f dc292311a -- scripts fixtures/check_no_leak` → отличаются только `scripts/merge_architecture_pr.sh` и `scripts/profile_resolver.sh` (по 1 строке, со стороны main). `check_no_leak.sh` и семья фикстур идентичны OBJECT.
- `git log --no-merges --format='%h %an|%cn %s' 9189f2a0d04434f0b490ca1bc2bf7eff2f547e0c..580a60f7fd784b1c4957c95dbe0078c274c03ce3` → rc 0. Цепочка исполнения решения: `580a60f7f architect|architect`, `8164e9a1b implementer|implementer`, `09516a177 architect|architect`. Ниже — история Б-7, её судили вызовы 1–4.
- `git diff --name-only 8164e9a1b^ 8164e9a1b` → rc 0, только `scripts/check_no_leak.sh`. `09516a177`: `fixtures/check_no_leak/{authority_binding_b7.py,red_avtosnimok_b7.py,sdacha_b7.md}`. `580a60f7f`: только `fixtures/check_no_leak/sdacha_b7.md`.
- Зоны по живым frozen-тегам (Н-71, `git show frozen/contracts/<N>/<vmax>^{commit}:contracts/<файл>`): `024/6:402`, `044/1:335`, `056/1:228` — «ЗОНА implementer: scripts/check_no_leak.sh»; `031/4:181` включает `scripts/check_no_leak.sh`; `044/1:334` — «ЗОНА architect: … fixtures/check_no_leak/». Все правки в зонах.
- Норма не тронута: `git diff --quiet 9189f2a0d 580a60f7f -- contracts roles docs AGENTS.md config` → rc 0.
- Неподгонка: `git merge-base --is-ancestor 09516a177 8164e9a1b` → rc 0. Клетки architect созданы 21:53Z, дверь implementer — 22:31Z. `git diff --quiet 09516a177 580a60f7f -- fixtures/check_no_leak/{red_avtosnimok_b7.py,authority_binding_b7.py,proof_binding_b7.py}` → rc 0: implementer и лист «после» клетки не трогали. Ожидания (`trial`: ручной канон, root/HEAD, режимы дерева, отпечаток утечки) снимаются до субъекта.
- Атомарность: три задачи — три коммита со ссылкой на предмет, author = committer.

## Сырой вывод

Обозначения: `S=<pwd>/.rev044-scratch`, `D=$S/clone/scripts/check_no_leak.sh`. У каждой Python-команды префикс `env TMPDIR=$S/tmp PYTHONDONTWRITEBYTECODE=1`. Прогоны последовательные. «rc пробы» — код Python-пробы, «rc» в строке — код субъекта.

### П.1 Б-1.1/Б-1.2/Б-1.3 на OBJECT

Клетки architect (cwd = клон):
- `python3 fixtures/check_no_leak/red_avtosnimok_b7.py --repo --boundary --case idx-keep --case idx-rev --case sym-keep --case excl-keep --repeat 5` → **rc 0, `CELLS=20 RED=0 LIVE=0`**, real 8.89 с. Все 20 строк: `SUBJECT_RC=1,1 GREEN … SNAP=ABSENT HIT=0 AUTO=0 REPLAY_RC=1`. У idx-keep и idx-rev 5/5 `OBS=B@m1,Bidx@sum,A@porcelain.tmp,B@m2 FULL=1` — полное расписание исполнено и отвергнуто. У sym-keep и excl-keep 5/5 `OBS=B@m1 FULL=0`: ранний структурный отказ. **Полным ABAB это не засчитываю.** Отказ не зависит от расписания: mode 120000 в закреплённом дереве, строка UNTRACKED в кандидате. См. П.3 и перестановки ниже.

Опубликованные пробы вызова 4 дословно (`rev4.py`, извлечён из `5b7fd3f59:verdicts/review/contracts-044-impl-v4.md` скриптом extract.py, текст ниже):
- `python3 $S/rev4.py $D idx-keep 5` → rc пробы 0. 5/5: `rc=1 AUTO=no snap=ABSENT snaplines=[] porcelain=[' M tracked.txt'] obs=['Bwt@m1', 'Bidx@sum', 'A@porcelain.tmp', 'B@m2'] stderr_last=ОТКАЗ: снимок отсутствует (…`
- `… idx-rev 3` → rc пробы 0. 3/3 — та же строка, `A@after-publish` не наступает: публикации нет.
- `… sym-keep 5` → rc пробы 0. 5/5: `rc=1 AUTO=no snap=ABSENT porcelain=[' M link'] obs=['Blink@m1']`
- `… excl-keep 5` → rc пробы 0. 5/5: `rc=1 AUTO=no snap=ABSENT porcelain=[] obs=['Bleak+excl@m1']`. В v4 было 4/5 или 5/5 полных обходов с `snap=PRESENT`.

Собственная соседняя адресная перестановка (`rev5.py`, текст ниже; нейтрально — «контрольные дефекты»):
- `python3 $S/rev5.py $D head-move 5` → rc пробы 0. 5/5: `rc=1 AUTO=no snap=ABSENT hit=[] obs=['B@m1', 'A@porcelain.tmp', 'B@m2'] reasons=['ОТКАЗ: автоснимок недоказуем: индекс кандидата не равен закреплённому дереву HEAD (tracked.txt); …'] | replay porcelain=[' M tracked.txt'] rc=1`. Расписание: B — новый коммит; на m1 рабочий файл, индекс, `refs/heads/main` и `refs/remotes/origin/main` переводятся на B; на `.porcelain.tmp` всё возвращается в A; на m2 — снова B.
- `… idx-both 5` → 5/5 `rc=1 snap=ABSENT`, та же причина (кандидат согласованно B: индекс и рабочий файл), replay rc=1.
- `… reg2sym 5` → 5/5 `rc=1 snap=ABSENT reasons=['ОТКАЗ: автоснимок недоказуем: байты кандидата не совпали с raw blob закреплённого HEAD (tracked.txt); …']`, replay `[' T tracked.txt'] rc=1`. Regular-путь подменён симлинком на внешний файл с секретом.

Контрольные дефекты (`mut5.py`, текст ниже) показывают, что закреплённые H/oid несущие:
- **livehead** (`PROOF_HEAD="HEAD"` вместо `"$SCOPE_PRE_HEAD"`): `python3 $S/rev5.py $D head-move 5` → 5/5 `rc=0 AUTO=yes snap=PRESENT hit=['TRACKED:04a0c7591c6924614a0bf910c7c3fa85']`: опубликован снимок с байтами «secret edit» под строкой `HEAD=<A>`. **Production на том же расписании — 5/5 отказ (выше).** Значит, эталон берётся из закреплённого H, а не из позднего HEAD.
- **noraw** (шаг 4 «sha256 строки == raw blob по oid H» выключен): `--repo --boundary --repeat 1` → rc 1, `CELLS=18 RED=3`. Красные: idx-keep (`0,0 … dirty replay rc=0`), idx-rev, raw-checkout-diff.
- **untracked** (снят отказ на публикуемой UNTRACKED-строке): → rc 1, `RED=5`. Красные: excl-keep, ignored-committed, ignored-info, ignored-config, ignored-nested-repo.
- **gitlink** (сняты оба отказа по 160000): → rc 1, `RED=1`, `tracked-gitlink: SUBJECT_RC=2`: рекурсия с чужим H.
- **sym** (сняты оба отказа по 120000): → rc 0, `RED=0`. Это эквивалентный для батареи мутант, см. С-3 и ОСТАТОК. Явный отказ по 120000 всё же несущий: `python3 $S/selflink.py $D` на OBJECT → `rc=1 … reasons=['ОТКАЗ: автоснимок недоказуем: tracked symlink (mode 120000) недопустим …']`, на мутанте sym → `rc=0 AUTO=2 snap=PRESENT`.

Исходная запись, aba-u/t, abab keep/rev/×2000, post и откаты (`--repo`, П.4) — прежние ожидаемые отказы: `SUBJECT_RC=1` либо `1,1`, `SNAP=ABSENT`, `REPLAY_RC=1`. Все шесть abab дошли до `B@m2`.

### П.2 Положительная область и честные соседи

Батарея: `--repo --boundary --repeat 1` → **rc 0, `CELLS=18 RED=0 LIVE=0`**, 19.97 с. `unused-ignore-committed/info/config: SUBJECT_RC=0,0 GREEN`. Клетка проверяет: полный ручной канон, 0444, ровно одну точную AUTO-строку на канал за два check, повтор не меняет bytes/inode/mtime/mode. `tracked-symlink-file/dangling/dir`, `tracked-gitlink`, `unmaterialized-gitlink`, `ignored-committed/info/config`, `ignored-nested-repo`, `missing-regular`, `raw-checkout-diff`: `SUBJECT_RC=1 GREEN`. В каждом мире до автоматического входа выполнены `core.required(real("--snapshot"))` и `core.required(real("--check"))`: ручные двери того же мира зелёные. `--model --boundary --repeat 1` → rc 0, `CELLS=18 RED=0 LIVE=0`, 20.28 с.

Слабость оракула клеток: у отрицательных соседей клетка требует любую строку `ОТКАЗ:`, но не саму причину. Поэтому причину снял сам (`rev5.py st-<мир>`). Ручной `--snapshot`/`--check` чистого мира, затем снимок удалён, затем `--check` без снимка:
- `st-clean`, `st-exec` (100755 + имя с пробелом/табом/\n), `st-dup-content` (два пути на один blob + пустой blob), `st-unused-ignore` (committed `*.log` + info/exclude + core.excludesFile без совпадений), `st-empty-commit` → у всех: `manual --snapshot rc=0 manual --check rc=0 | auto --check rc=0 AUTO_LINES=2 snap=PRESENT mode=0o444 IDENTICAL_TO_MANUAL=True second_check_rc=0 second_AUTO=0`.
- `st-symlink` → `manual 0/0 | auto rc=1 AUTO_LINES=0 snap=ABSENT reasons=['ОТКАЗ: автоснимок недоказуем: tracked symlink (mode 120000) недопустим в первоначальном автоснимке (link); …', 'ОТКАЗ: тело манифеста разошлось с пересборкой — дерево мутировало …', 'ОТКАЗ: снимок отсутствует (…']`
- `st-gitlink` → rc 1, `tracked gitlink (mode 160000) недопустим … (sub)`
- `st-ignored` → rc 1, `публикуемая строка UNTRACKED недопустима … (x.log)`
- `st-nested` → rc 1, `… UNTRACKED недопустима … (nested)`
- `st-untracked` (info/exclude) → rc 1, `… (leak.txt)`
- `st-missing` → rc 1, `tracked-путь не материализован или не прочитан (tracked.txt)`
- `st-crlf` (skip-worktree, CRLF) → rc 1, `байты кандидата не совпали с raw blob закреплённого HEAD (tracked.txt)`
Во всех отрицательных мирах ручной snapshot и check дали 0/0. Вторая строка `дерево мутировало` в статическом мире ложна — это совет С-1.

Автоснимок против ручного снимка (`hashprobe.py autoident`): normal → `auto --check rc=0 AUTO=True IDENTICAL=True`; longmany (600 путей ~4040 байт) → `rc=0 IDENTICAL=True` (ручной 1.28 с / auto 9.43 с); big (6500) → `rc=0 IDENTICAL=True` (6.69 с / 37.25 с). exoclean (симлинки, подмодуль, ignored.log) → `auto --check rc=1 AUTO=False snap=ABSENT`: санкционированное сужение, которое арбитр предсказал.

### П.3 Чтение зависимости

Построчно прочитан `git show 8164e9a1b -- scripts/check_no_leak.sh` (+308/−157, 15 ханков) и затронутые функции OBJECT целиком: `proof_refuse` :563, `proof_blob_sha256` :573, `proof_tracked_pinned` :643, `emit_tracked_manifest` :783–978, `emit_untracked_manifest` :1036–1227, `manifest` :1419, `do_snapshot` :1438–1560, `prove_scope`/`guard_scope`/`auto_snapshot` :1561–1700.
- **H закреплён.** `auto_snapshot` :1675–1678: `prove_scope` → `SCOPE_PRE_HEAD="$SCOPE_HEAD"` (40-hex из `rev-parse --verify HEAD` :1572). `do_snapshot` :1454: `PROOF_HEAD="$SCOPE_PRE_HEAD"`. `proof_tracked_pinned` читает `ls-tree -r -z "$head"` один раз, имя `HEAD` в доказательстве не разрешается. `checkout-index` и `ls-tree HEAD` из доказательства удалены. Подтверждено дефектом livehead (П.1).
- **Захваченный набор.** `TRACKED_INFO` (`ls-files -s`, mode:sha1 строк тела) и `PROOF_ORDER` (`ls-files -z`) — два чтения, но оба привязаны к H: каждый путь `PROOF_ORDER` имеет `TRACKED_INFO == HEAD_INFO`, а `#PROOF_ORDER == #TRACKED_INFO == #HEAD_INFO`. Дубли в дереве H и в индексе (`TRACKED_DUP`) отвергаются.
- **Raw blob.** `PROOF_FP` — ровно те sha256, что напечатаны в тело (:962–963). Эталон — `cat-file --batch` по oid дерева H, `head -c <size>`, затем один пакетный sha256sum. Отсутствующий объект (тип ≠ blob) или короткий поток — rc≠0, именованный отказ. Недостающий хеш даёт `"" != fp`, отказ. Маркер coreutils `\` снимается симметрично. Подтверждено дефектом noraw и мирами st-crlf/reg2sym.
- **Только regular.** Отказ по 120000/160000 идёт по mode захваченного кандидата в производителе (:844–865) до рекурсии и readlink, плюс по дереву H на шаге 2. `PROOF_GL` и рекурсивный HEAD ребёнка удалены. MISSING (нет `PROOF_FP`) — отказ.
- **UNTRACKED по полному кандидату.** Перечисление — `ls-files --others -z` без `--exclude-standard` (:1048). Отказ стоит на пути, ставшем строкой тела (:1101–1108), после прежних carve-out `.zones/…` и до веток UNTRACKED-REPO/DIR. `check-ignore` и `proof_untracked_ignored` удалены. Подтверждено дефектом untracked.
- **Публикуется проверенный кандидат:** `tmp_snap` строится из `$m` первой сборки, `body_bound_to_scope` только сверяет пересборку.
- **Ручные режимы и защиты снимка не изменены.** `do_check`, `do_retake*`, DOTGIT-нога, формат, mode-lock, симлинк-защиты и запрет перезаписи существующего снимка ханков не имеют: ханки :1468 и :1501 — только комментарии. В ручных режимах производители rc 1 не возвращают: все `return 1` в :780–1405 стоят внутри `PROOF_SCOPE=1`, поэтому замена `exit 1 «status отказал»` на `verdict_failed` поведение ручных режимов не меняет. Подтверждено замером: `hashprobe.py ident <OBJECT> <дверь 4553f2a15>` на normal/exotic/empty/longmany → `IDENTICAL=True` (57 строк exotic: tracked 21, MISSING 4; симлинки, подмодуль, ignored); против двери main `9189f2a0d` на exotic → `IDENTICAL=True`; после каждого снимка `--check` rc 0.
- **Ошибки среды.** `manifest_rc -eq 2 → exit 2` (:1459–1466) сохранён, NOT_IMPLEMENTED-ветки производителей не тронуты. Отказы доказательства именованы (`proof_refuse`). Исключение — три тихих `mktemp … || return "$PROOF_RC"` в `proof_tracked_pinned`: rc 1 без имени. Это прежний паттерн старого `proof_tracked_clean`, fail-closed, совет С-5.
- **Вне заявленной области** — только комментарии и сообщения. Подозрительного расширения нет.

### П.4 Батареи (по одной; cwd = клон OBJECT; `du -sm $S` до и после — 250 МБ)

| команда | rc | real, с | наблюдение |
|---|---:|---:|---|
| `red_avtosnimok_b7.py --repo --boundary --repeat 1` | 0 | 19.97 | CELLS=18 RED=0 LIVE=0 |
| `red_avtosnimok_b7.py --model --boundary --repeat 1` | 0 | 20.28 | CELLS=18 RED=0 LIVE=0 |
| `red_avtosnimok_b7.py --stabs --boundary --repeat 1` | 0 | 14.04 | CELLS=20 RED=0 LIVE=0, 20 строк CAUGHT |
| `red_avtosnimok_b7.py --repo --boundary --case idx-keep --case idx-rev --case sym-keep --case excl-keep --repeat 5` | 0 | 8.89 | CELLS=20 RED=0 LIVE=0 |
| `red_avtosnimok_b7.py --repo` | 0 | 34.85 | CELLS=50 RED=0 LIVE=0 |
| `red_avtosnimok_b7.py --stabs` | 0 | 52.67 | CELLS=48 RED=0 LIVE=0 |
| `bash fixtures/check_no_leak/red_bulk_peresnjatie_bazlajna.sh` | 0 | 14.71 | «ok: дверь bulk-переснятия 044 — все ворота пройдены (б0..б10, бб1..бб9)» |
| `bash fixtures/check_no_leak/red_dver_retake_ahead.sh` | 0 | 12.70 | «ok: дверь ahead-переснятия 056 — все ворота пройдены (а0..а10, два прогона)» |
| `red_avtosnimok_b7.py --census` (один раз) | 0 | 176.94 | пять `RAW_RC=0` (bulk, ahead, `--repo` 50/0/0, `--model` 50/0/0, `--stabs` 48/0/0) |

Подсчёт своей мерой (B2d), двумя независимыми путями:
1. Импорт модулей (`count.py`, текст ниже): `authority: CASES=18 STABS=8 PAIRS=20 UNIQUE=20 UNBOUND=[] UNKNOWN=[]`; по стабам `S-live-index 2, S-readlink 4, S-ignore-authority 5, S-late-gitlink 2, S-copy-late-porcelain 2, S-always-refuse 3, S-allow-missing 1, S-checkout-not-raw 1`; `proof: CASES=13 STABS=4 PAIRS=12`; `runner: CASES=50 BINDINGS=24 PAIRS=48`.
2. Строки вывода: в census строк `SUBJECT_RC=… CAUGHT` — 48 (16 + 12 + 20 по блокам). Строк `repo/*` — 19 исходных + 13 Б-1 + 18 boundary = 50.

Совпадает с листом `sdacha_b7.md` (18 клеток, 8 стабов, 20 связей; итого 50/24/48). Стабы сверены по коду (`BINDINGS` в `authority_binding_b7.py:28–37`) и прогоном `--stabs`, не по прозе. У трёх старых входов proof-семьи (`aba-u-mv`, `aba-t-del`, `late-u`) привязок нет — так было и до этой пачки, лист об этом не умалчивает.

CI носителя: `gh pr checks 1612 -R a3ka/dev-harness` → rc 0. antiplacebo ap1–ap5, ci l1–l7, klass, legkij, obshchij, tyazhelyj-itog — `pass`; vorota — `skipping`. `gh run view 46990382394 --json headSha,…` → `dc292311a2f361437b34d7f700821f02e6785ade wip/int-044/orch-b7x success pull_request`.

### П.5 Прямые пробы 024/031

Не повторены, граница среды. `fixtures/check_judge_gate/red_index_flags_024.sh:68` и `red_symlink_target_content_024.sh:68` жёстко вызывают `WORK="$(mktemp -d /tmp/red024-…XXXXXX)"`, то есть пишут в `/tmp` вне собственной копии. Среда суда (Н-488/Н-493) разрешает запись только внутри копии; правка чужих фикстур запрещена. Опираюсь на сырой вывод оркестратора из задания: на OBJECT `red_index_flags_024` rc 0, `red_rootcut_untracked_024` rc 0, `red_toctou_manifest_024` rc 0, `red_rootcut_tracked_bytes_024` rc 0, `red_symlink_target_content_024` rc 0, `red_detektor_utechek` rc 0, `red_peresnjatie_bazlajna` rc 0. Это свидетельство оркестратора, не мой запуск. Моя замена по существу — П.3 «ручные режимы»: снимки ручной двери на exotic байт-в-байт равны дверям `4553f2a15` и main.

### П.6 Область и подгонка — см. «Область».

## Блоки

Нет. В рамке R-0500 (исполнение решения арбитра и зависимый регресс) нарушений нет.

## Советы (не блокируют; класс и ловец)

- [ ] **С-1 (050 ACCIDENTAL; диагностика; вне рамки — у арбитра это «Советы вне рамки»: «недостижимая ветка… убрать»; ловец — implementer/architect).** Фрагмент `scripts/check_no_leak.sh:1453–1460, 1514–1537`. В режиме guard производитель при отказе доказательства возвращает rc 1 до печати тела, и `m=""`. Пересборка `body_bound_to_scope` (PROOF_SCOPE=0) всегда непуста (строка `.git/config` DOTGIT), поэтому `body_bound_to_scope` отказывает раньше. Ветка `verdict_failed` в guard недостижима — та же форма, что прежняя `proof_ok` (С-2 v4). Кроме того, на статическом честном мире печатается ложная причина «ОТКАЗ: тело манифеста разошлось с пересборкой — дерево мутировало во время автоснимка» (st-symlink, st-gitlink, st-ignored, st-missing, st-crlf, st-untracked выше). Именованная причина при этом печатается первой, fail-closed соблюдён. Отсутствующее свойство: достижимость вердикта доказательства и точная причина. Более простая форма, которая проходит те же строки приёмки: проверять `verdict_failed` сразу после `guard_scope` и до `body_bound_to_scope`. Окно `.porcelain.tmp.*`, нужное наблюдателям aba-*, сохраняется. Клетки требуют только rc 1, отсутствие снимка и строку `ОТКАЗ:`. Ранний `return` до `tmp_snap` такой формой не является: клетки `aba-*-during-snapshot` требуют наблюдения отката на `.porcelain.tmp`.
- [ ] **С-2 (заявлено ≠ сделано, сообщение коммита `8164e9a1b`; ловец — orchestrator/implementer).** «Ветвь отказа перенесена ДО формирования tmp_snap — мусор в снимок не попадает» — ложно: проверка стоит после записи `tmp_snap`, и на время окна там `root …`, пустое тело и `verify`. Комментарий кода :1529–1532 честно говорит «ПОСЛЕ гварда». «Недостижимая ветка proof_ok удалена» — заменена другой недостижимой (С-1). Маркер `PROOF-UNPROVEN` действительно удалён. Лист `sdacha_b7.md` (architect) описывает поведение верно.
- [ ] **С-3 (ОСТАТОК к тесту, judges.policy.testFinding=residual → очередь architect; production честный).** Клетки boundary не различают снятие обоих явных отказов по 120000: мутант sym → `--repo --boundary` RED=0. Обычный симлинк попутно отвергается raw-blob сверкой (хеш цели ≠ blob текста ссылки) или MISSING. Различающий мир — `selflink.py`: tracked `link -> tgt`, байты `tgt` == `tgt`. OBJECT → rc 1 (`tracked symlink (mode 120000) недопустим`), мутант → rc 0, снимок опубликован. Ловец — architect: клетка «tracked-symlink-selfcontent» (или проверка текста причины у отрицательных соседей).
- [ ] **С-4 (новый класс вне рамки: авторитет закреплённого oid через `refs/replace`; граница TCB; ловец — К ВЛАДЕЛЬЦУ / architect + adversary следующего круга).** `env TMPDIR=$S/tmp2 PYTHONDONTWRITEBYTECODE=1 python3 $S/replace.py $D 3` → rc пробы 0. run1 и run2: `rc=0 AUTO=True snap=PRESENT hit=['TRACKED:04a0c7591c6924614a0bf910c7c3fa85'] obs=['B+replace@m1', 'A-replace@porcelain.tmp', 'B@m2'] | replay porcelain=[' M tracked.txt'] rc=0 last=['основной чекаут чист']`. run0 — rc 1, m1≠m2, не засчитан. Механизм: на m1 рабочий файл B и `.git/refs/replace/<oidA>` → oidB. `cat-file --batch` по закреплённому oid A отдаёт байты B, проверка raw blob проходит. На `.porcelain.tmp` ref удалён, файл A. `.git/refs` в DOTGIT-ногу не входит. Почему не блок: арбитр — «Локальные refs/объекты и неизменённые остатки доверия Git остаются в прежней TCB, не новая санкция на их подмену»; frozen 044/1 НЕ ЗАЩИЩАЕТ — «сговор/подмена локального git или PATH (TCB-арбитражи 040 дословно)»; рамка R-0500 — новые классы только советом. Более простая форма закрытия, если владелец отнесёт `refs/replace` к защищаемой области: `GIT_NO_REPLACE_OBJECTS=1` (или `git --no-replace-objects`) для `ls-tree`/`cat-file` доказательства. Решение — владельцу.
- [ ] **С-5 (вне рамки, перенос с v4 С-1; производительность и диагностика; ловец — architect/оркестратор).** Автоснимок big (6500) — 37.25 с против ручного 6.69 с (×5.6); longmany — 9.43 против 1.28. Строки SLA в контракте нет. Три `mktemp … || return "$PROOF_RC"` в `proof_tracked_pinned` (:652, :715, :716) отказывают rc 1 без имени — прежний паттерн, fail-closed. `PROOF_HEAD` после guard не сбрасывается: читается только при `PROOF_SCOPE=1`, безвредно.
- [ ] **С-6 (перенос без суда).** С-1…С-4 v4 и вызова 3 (пакетные мутанты М-batch-silent2/М-chunk, `.porcelain.tmp.*` при kill/exit 2) этой пачкой не адресованы.

## ОСТАТОК (контракт 192; строк К-NN в frozen 044/1 нет; НЕ ЗАЩИЩАЕТ :281–296; остатки листа с ловцом reviewer)

- ОСТАТОК: лист «Проверка зависимости от закреплённого H/oid остаётся обязанностью узкого reviewer» — **не укусил в рамке**: П.3, дефекты livehead/noraw/untracked/gitlink. Место — `scripts/check_no_leak.sh:1454, :643–760`. **Укусил вне рамки** через `refs/replace` (С-4), место `:581` (`cat-file --batch` без `--no-replace-objects`).
- ОСТАТОК: «Конечный поллер не доказывает все расписания» — **не укусил**. Отказы sym/excl структурны (mode 120000 в H; строка UNTRACKED в кандидате), idx отвергнут при FULL=1. Три мои перестановки (head-move, idx-both, reg2sym) — 15/15 отказов. Место — :844–865, :1101–1108.
- ОСТАТОК: «Подмодульная гонка с поздним child HEAD отдельно не воспроизводилась» — **не укусил**: gitlink отвергнут до рекурсии (st-gitlink); без отказа рекурсия даёт rc 2 (дефект gitlink). Место — :854–858.
- ОСТАТОК: граница недоступности (НЕ ЗАЩИЩАЕТ листа: symlink/gitlink/MISSING/raw-diff/UNTRACKED) — **не укусил**: во всех девяти статических отрицательных мирах именованный отказ без снимка, ручные двери 0/0, exoclean отвергнут.
- НЕ ЗАЩИЩАЕТ 044/1 «сговор/подмена локального git» — **укусил вне рамки** (С-4), место :573–620. «Исчезнувшие пути», identity, self-mint, дрейф И-3 — дельтой не затронуты, **не укусил**.

## ПАРАЗИТНАЯ СЛОЖНОСТЬ (050)

- `proof_refuse` (:563): (1) именованный отказ (решение арбитра §1, «ошибки среды именованы»); (2) состояния нет, stderr явный; (3) 1 файл; (4) один аргумент, rc 1 — глубокий; (5) потребитель — клетки `ОТКАЗ:`. ESSENTIAL.
- `proof_blob_sha256` (:573–620, разбор `cat-file --batch` через fd 3 + `head -c`): (1) «sha256 строки сверяется с raw blob по oid дерева H» (арбитр §1); (2) временные `blobdir` и `.sums` в $TMPDIR, удаляются на всех путях; (3) 1 файл; (4) 3 аргумента и rc, работа — пакетная выписка и хеш: глубокий; (5) потребитель — шаг 4; дефект noraw красный. Более простая форма (`cat-file blob` на каждый oid) проходит приёмку, но даёт N spawn против одного (перф — совет арбитра). ESSENTIAL.
- `proof_tracked_pinned` (замена `proof_tracked_clean`): (1) Б-1.1/Б-1.2; (2) читает локали производителя (`TRACKED_INFO`/`PROOF_ORDER`/`PROOF_FP`) — неявная связь через динамическую область bash (была и раньше); (3) 1 файл, число файлов не выросло; (4) интерфейс сократился (убран `PROOF_GL`); (5) потребитель — boundary/census. ESSENTIAL.
- `PROOF_HEAD` (глобал): (1) носитель H; (2) выставляется в `do_snapshot`, явно, не сбрасывается — С-5; ESSENTIAL.
- `TRACKED_DUP` + отказ по 120000 в производителе (двойной слой к шагу 2 доказательства): 120000-слой производителя повторяет шаг 2 (при `TRACKED_INFO == HEAD_INFO`) и даёт только ранний отказ до хеширования; 160000-слой несущий (иначе рекурсия → rc 2). ACCIDENTAL без блока (дубль одного свойства в двух местах; фрагмент :844–853; простая форма — оставить отказ только в шаге 2 — проходит те же строки). Это совет: без замера на поведение не влияет.
- `verdict_failed` + ветка :1525–1537: ACCIDENTAL, С-1.
- Клетки `authority_binding_b7.py` (одна семья: 18 клеток, 8 вариантов, 20 связей): (1) шаг 1 плана арбитра; (2) поток-наблюдатель, временные миры; (3) модуль + раннер + лист; (4) флаги раннера `--original/--boundary/--case/--repeat` — интерфейс вырос, но каждому флагу соответствует строка двери листа; (5) потребители — двери листа и census. ESSENTIAL.

СВЕРКА-СТАНДАРТОВ: `AGENTS.md` dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (grep по `AGENTS.md` пуст), сверять дифф не с чем. Идиомы двери соблюдены: пины `$GIT/$HEAD/$MKTEMP/$RM/$SHA256SUM`, `--` перед путями, rc производителей без пайпов (`manifest` :1419–1436). Процессная подстановка `exec 3< <(cat-file --batch …)` rc не проверяет, но короткий поток ведёт к отказу (fail-closed). «Заявлено = сделано» нарушено только в сообщении коммита (С-2).
СВЕРКА-АРХИТЕКТУРЫ: размещение — доказательство в `scripts/check_no_leak.sh` (зона implementer 024/031/044/056), клетки в `fixtures/check_no_leak/` (зона architect 044/1:334). Зависимостей не прибавилось (те же запиненные утилиты; `READLINK` в доказательстве больше не используется). Писатель снимка один — `do_snapshot` (tmp → guard → пересборка → вердикт → chmod → mv). Операции и `bindings.json` не затронуты. `tooling/checks/cli.js` и `architecture/` на OBJECT отсутствуют (glob пуст): модели архитектуры нет, `finding new` неприменим, diff модели — L0. Долг не расширен: удалены `proof_untracked_ignored`, stage `checkout-index`, `PROOF_MARK`, `PROOF_GL`. Расхождение модели и работы не обнаружено, L2/L3 нет. Санкция L3 на сужение — слово владельца R-0500.

Отклонение от нормы роли: находки записаны чекбоксами в этом вердикте, а не отдельным `.review/2026-12-03-NN.md`, потому что задание вызова требует «Коммит — только вердикт». Scratch удаляется до доклада, тексты собственных проб приведены ниже целиком. `rev4.py`, `mut4.py` и `hashprobe.py` — дословно из `5b7fd3f59:verdicts/review/contracts-044-impl-v4.md` (извлечение — extract.py).

## Пробы (тексты целиком)

### extract.py

```python
#!/usr/bin/env python3
"""Rev044B7h: extract published probes verbatim (rev4.py, hashprobe.py from v4; abab.py from .review)."""
import re
import subprocess
import sys
from pathlib import Path

S = Path(__file__).resolve().parent
clone = S / "clone"
v4 = subprocess.run(["git", "-C", str(clone), "cat-file", "blob",
                     "5b7fd3f59:verdicts/review/contracts-044-impl-v4.md"],
                    capture_output=True, check=True).stdout.decode()
(S / "v4.md").write_text(v4)
for name in ("rev4.py", "mut4.py", "hashprobe.py"):
    m = re.search(r"^### " + re.escape(name) + r"\n\n```python\n(.*?)^```", v4, re.S | re.M)
    if not m:
        sys.exit(f"block {name} not found")
    (S / name).write_text(m.group(1))
    print(name, len(m.group(1).splitlines()), "lines")
rev = (clone / ".review/2026-11-22-137.md").read_text().splitlines(True)
abab = rev[37:210]
(S / "abab.py").write_text("".join(abab))
print("abab.py", len(abab), "lines; first:", abab[0].rstrip(), "| last:", abab[-1].rstrip())
```

### rev5.py

```python
#!/usr/bin/env python3
"""Rev044B7h: own adjacent permutations + named-reason census for the narrow autosnapshot area.

usage: rev5.py <detector> <mode> [runs]
Permutations (phase poller on $TMPDIR / SNAP_DIR, same class as rev4.py):
  head-move    B = new commit (tracked.txt="secret edit") already in the object store.
               m1 start (first tmp.*): worktree B, index B, refs/heads/main AND
               refs/remotes/origin/main -> B (so (b),(c) hold for B at proof time);
               .porcelain.tmp: everything back to A (guard_scope sees A == pre-state);
               m2 start: everything B again (m2 == m1 == B).
               Pinned H (SCOPE_PRE_HEAD=A) must refuse; a proof reading the LIVE HEAD
               would accept B and publish a B body under "HEAD=A".
  idx-both     m1 start: worktree B + index B (captured candidate consistently B);
               .porcelain.tmp: A; m2 start: B.
  reg2sym      tracked regular tracked.txt (mode 100644 in H) replaced at m1 start by a
               symlink to an outside file with secret bytes; A at .porcelain.tmp; B at m2.
Static worlds (no poller), print rc / AUTO / snapshot / named reason:
  st-<kind>    kind: clean | exec | unused-ignore | symlink | gitlink | ignored | nested |
               missing | crlf | untracked | empty-commit | dup-content
"""
import hashlib, os, subprocess, sys, tempfile, threading, time
from pathlib import Path

det, mode = sys.argv[1], sys.argv[2]
runs = int(sys.argv[3]) if len(sys.argv) > 3 else 1
SECRET = b"secret edit\n"
OUT = b"secret link target\n"


def run(args, env, cwd=None, inp=None):
    return subprocess.run(args, cwd=cwd, env=env, capture_output=True, timeout=600, input=inp)


def git(root, env, *a, inp=None):
    return run(["git", "-C", str(root), "-c", "user.name=f", "-c", "user.email=f@l",
                "-c", "commit.gpgsign=false", "-c", "protocol.file.allow=always", *a], env, inp=inp)


def ok(r):
    assert r.returncode == 0, (r.args, r.stderr[-400:])
    return r.stdout.decode().strip()


def world(work, kind="clean"):
    env = {k: v for k, v in os.environ.items() if not k.startswith("GIT_")}
    env.update(GIT_CONFIG_GLOBAL="/dev/null", GIT_CONFIG_SYSTEM="/dev/null",
               LC_ALL="C.UTF-8", TMPDIR=str(work / "snaps"))
    Path(env["TMPDIR"]).mkdir()
    seed, origin, root = work / "seed", work / "origin.git", work / "clone"
    ok(run(["git", "init", "-q", "-b", "main", str(seed)], env))
    (seed / "tracked.txt").write_bytes(b"baseline\n")
    if kind == "exec":
        (seed / "run.sh").write_bytes(b"#!/bin/sh\necho hi\n")
        os.chmod(seed / "run.sh", 0o755)
        (seed / "sp ace\tand\nnl.txt").write_bytes(b"odd name\n")
    if kind == "dup-content":
        (seed / "copy.txt").write_bytes(b"baseline\n")
        (seed / "empty.txt").write_bytes(b"")
    if kind in ("unused-ignore", "ignored"):
        (seed / ".gitignore").write_bytes(b"*.log\n")
    if kind == "nested":
        (seed / ".gitignore").write_bytes(b"nested/\n")
    if kind == "symlink":
        os.symlink("tracked.txt", seed / "link")
    if kind == "gitlink":
        sub = work / "subseed"
        ok(run(["git", "init", "-q", "-b", "main", str(sub)], env))
        (sub / "s.txt").write_bytes(b"sub\n")
        ok(git(sub, env, "add", "-A")); ok(git(sub, env, "commit", "-qm", "s"))
        ok(git(seed, env, "submodule", "add", "-q", str(sub), "sub"))
    ok(git(seed, env, "add", "-A"))
    ok(git(seed, env, "commit", "-qm", "A"))
    if kind == "empty-commit":
        ok(git(seed, env, "commit", "-q", "--allow-empty", "-m", "empty on top"))
    ok(run(["git", "init", "-q", "--bare", "-b", "main", str(origin)], env))
    ok(git(seed, env, "remote", "add", "origin", str(origin)))
    ok(git(seed, env, "push", "-q", "origin", "main"))
    ok(run(["git", "-c", "protocol.file.allow=always", "clone", "-q", "--recurse-submodules",
            str(origin), str(root)], env))
    (work / "outside.txt").write_bytes(OUT)
    if kind == "ignored":
        (root / "x.log").write_bytes(b"ignored leak\n")
    if kind == "unused-ignore":
        ok(git(root, env, "config", "core.excludesFile", str(work / "rules")))
        (work / "rules").write_bytes(b"*.tmpx\n")
        with (root / ".git/info/exclude").open("ab") as s:
            s.write(b"*.bak\n")
    if kind == "nested":
        ok(run(["git", "init", "-q", str(root / "nested")], env))
        (root / "nested/leak.txt").write_bytes(b"nested leak\n")
    if kind == "missing":
        ok(git(root, env, "update-index", "--skip-worktree", "tracked.txt"))
        (root / "tracked.txt").unlink()
    if kind == "crlf":
        ok(git(root, env, "update-index", "--skip-worktree", "tracked.txt"))
        (root / "tracked.txt").write_bytes(b"baseline\r\n")
    if kind == "untracked":
        (root / ".git/info/exclude").write_bytes(b"leak.txt\n")
        (root / "leak.txt").write_bytes(b"leak\n")
    assert git(root, env, "status", "--porcelain").stdout == b"", kind
    return root, env


def snapdir(root, env):
    return Path(env["TMPDIR"]) / "dev-harness-leak" / hashlib.sha256(os.fsencode(str(root))).hexdigest()[:8]


def reasons(b):
    return [l for l in b.decode(errors="replace").splitlines() if l.startswith(("ОТКАЗ", "NOT_IMPL"))]


class St:
    def __init__(self, root, work, env):
        self.root, self.work, self.env = root, work, env
        self.head_a = ok(git(root, env, "rev-parse", "HEAD"))
        (work / "index.A").write_bytes((root / ".git/index").read_bytes())
        blob = ok(git(root, env, "hash-object", "-w", "--stdin", inp=SECRET))
        tree = ok(git(root, env, "mktree", inp=f"100644 blob {blob}\ttracked.txt\n".encode()))
        self.head_b = ok(git(root, env, "commit-tree", tree, "-p", self.head_a, "-m", "B"))
        (root / "tracked.txt").write_bytes(SECRET)
        ok(git(root, env, "add", "tracked.txt"))
        (work / "index.B").write_bytes((root / ".git/index").read_bytes())
        self.put_index("A")
        (root / "tracked.txt").write_bytes(b"baseline\n")
        assert git(root, env, "status", "--porcelain").stdout == b""

    def put_index(self, which):
        (self.work / "index.tmp").write_bytes((self.work / f"index.{which}").read_bytes())
        os.replace(self.work / "index.tmp", self.root / ".git/index")

    def refs(self, sha):
        for ref in ("refs/heads/main", "refs/remotes/origin/main"):
            p = self.root / ".git" / ref
            p.parent.mkdir(parents=True, exist_ok=True)
            (self.root / ".git/ref.tmp").write_text(sha + "\n")
            os.replace(self.root / ".git/ref.tmp", p)

    def wt(self, data):
        p = self.root / "tracked.txt"
        if p.is_symlink():
            p.unlink()
        (self.root / ".wt.tmp").write_bytes(data)
        os.replace(self.root / ".wt.tmp", p)

    def sym(self):
        (self.root / ".lnk.tmp").symlink_to(self.work / "outside.txt")
        os.replace(self.root / ".lnk.tmp", self.root / "tracked.txt")

    def state(self, which):
        if mode == "head-move":
            if which == "B":
                self.wt(SECRET); self.put_index("B"); self.refs(self.head_b)
            else:
                self.refs(self.head_a); self.put_index("A"); self.wt(b"baseline\n")
        elif mode == "idx-both":
            if which == "B":
                self.wt(SECRET); self.put_index("B")
            else:
                self.put_index("A"); self.wt(b"baseline\n")
        elif mode == "reg2sym":
            if which == "B":
                self.sym()
            else:
                self.wt(b"baseline\n")


def observer(st, env, log):
    tmp, sd = Path(env["TMPDIR"]), snapdir(st.root, env)
    seen = {p.name for p in tmp.iterdir()}
    stop = threading.Event()

    def watch():
        phase = 0
        try:
            while not stop.is_set():
                cur = {p.name for p in tmp.iterdir() if p.name.startswith("tmp.")}
                if phase == 0 and cur - seen:
                    seen.update(cur); st.state("B"); log.append("B@m1"); phase = 1
                elif phase == 1:
                    seen.update(cur)
                    try:
                        porc = any(p.name.startswith(".porcelain.tmp.") for p in sd.iterdir())
                    except FileNotFoundError:
                        porc = False
                    if porc:
                        st.state("A"); log.append("A@porcelain.tmp"); phase = 2
                elif phase == 2 and cur - seen:
                    seen.update(cur); st.state("B"); log.append("B@m2"); return
        except Exception as exc:  # noqa
            log.append(f"EXC {exc!r}")

    th = threading.Thread(target=watch, daemon=True)
    th.start()
    return stop, th


def static(kind):
    with tempfile.TemporaryDirectory(prefix=f"rev5-{kind}-", dir=os.environ["TMPDIR"]) as d:
        work = Path(d)
        root, env = world(work, kind)
        snap = snapdir(root, env) / "porcelain"
        man = run(["bash", det, "--snapshot", str(root)], env)
        manual = snap.read_bytes() if snap.exists() else b""
        mcheck = run(["bash", det, "--check", str(root)], env)
        if snap.exists():
            os.chmod(snap, 0o644); snap.unlink()
        r = run(["bash", det, "--check", str(root)], env)
        auto = (r.stdout + r.stderr).decode().count("АВТОСНИМОК")
        body = snap.read_bytes() if snap.exists() else b""
        mode_s = oct(snap.stat().st_mode & 0o777) if snap.exists() else None
        r2 = run(["bash", det, "--check", str(root)], env) if snap.exists() else None
        print(f"[st-{kind}] manual --snapshot rc={man.returncode} manual --check rc={mcheck.returncode} | "
              f"auto --check rc={r.returncode} AUTO_LINES={auto} snap={'PRESENT' if body else 'ABSENT'} "
              f"mode={mode_s} IDENTICAL_TO_MANUAL={body == manual if body else None} "
              f"second_check_rc={r2.returncode if r2 else None} "
              f"second_AUTO={(r2.stdout + r2.stderr).decode().count('АВТОСНИМОК') if r2 else None} "
              f"reasons={reasons(r.stderr)}", flush=True)


if mode.startswith("st-"):
    for _ in range(runs):
        static(mode[3:])
    sys.exit(0)

base = Path(os.environ["TMPDIR"])
for n in range(runs):
    with tempfile.TemporaryDirectory(prefix="rev5-", dir=base) as d:
        work = Path(d)
        root, env = world(work)
        st = St(root, work, env)
        log = []
        stop, th = observer(st, env, log)
        t0 = time.time()
        res = run(["bash", det, "--check", str(root)], env)
        dt = time.time() - t0
        stop.set(); th.join(2)
        snap = snapdir(root, env) / "porcelain"
        body = snap.read_bytes() if snap.exists() else b""
        secret = hashlib.sha256(SECRET).hexdigest().encode()
        hit = [l.decode()[:40] for l in body.splitlines() if secret in l]
        auto = "АВТОСНИМОК" in (res.stdout + res.stderr).decode()
        # replay: refs/index back to A, worktree B (the dirty state the baseline must not bless)
        st.refs(st.head_a); st.put_index("A")
        if mode == "reg2sym":
            st.sym()
        else:
            st.wt(SECRET)
        porc = git(root, env, "status", "--porcelain").stdout.decode().splitlines()
        rp = run(["bash", det, "--check", str(root)], env)
        print(f"[{mode} run{n}] {dt:.2f}s rc={res.returncode} AUTO={'yes' if auto else 'no'} "
              f"snap={'PRESENT' if body else 'ABSENT'} hit={hit} obs={log} reasons={reasons(res.stderr)} "
              f"| replay porcelain={porc} rc={rp.returncode} last={(rp.stdout + rp.stderr).decode().strip().splitlines()[-1:]}",
              flush=True)
        if snap.exists():
            os.chmod(snap, 0o644)
```

### mut5.py

```python
#!/usr/bin/env python3
"""Rev044B7h control defects on a disposable copy of the OBJECT door. usage: mut5.py <door> <mutant>
  livehead   proof reads the LIVE HEAD instead of pinned SCOPE_PRE_HEAD
  noraw      step 4 (sha256 of published row == raw blob by H oid) disabled
  sym        both mode-120000 refusals removed (producer + proof)
  gitlink    both mode-160000 refusals removed (producer + proof)
  untracked  refusal of a published UNTRACKED row removed
"""
import sys
from pathlib import Path

door, mutant = Path(sys.argv[1]), sys.argv[2]
s = door.read_text()


def sub(old, new):
    global s
    n = s.count(old)
    assert n == 1, (mutant, old[:60], n)
    s = s.replace(old, new)


if mutant == "livehead":
    sub('    PROOF_HEAD="$SCOPE_PRE_HEAD"\n', '    PROOF_HEAD="HEAD"\n')
elif mutant == "noraw":
    sub('      if [ "${BLOB_SHA[$oid]:-}" != "${PROOF_FP[$path]#\\\\}" ]; then\n',
        '      if false; then\n')
elif mutant == "sym":
    sub('        120000)\n          "$RM" -f -- "$tmpf_p"\n', '        120000-never)\n          "$RM" -f -- "$tmpf_p"\n')
    sub('      100644|100755) ;;\n', '      100644|100755|120000) ;;\n')
elif mutant == "gitlink":
    sub('        160000)\n          "$RM" -f -- "$tmpf_p"\n', '        160000-never)\n          "$RM" -f -- "$tmpf_p"\n')
    sub('      100644|100755) ;;\n', '      100644|100755|160000) ;;\n')
elif mutant == "untracked":
    sub('    if [ "$PROOF_SCOPE" = 1 ]; then\n      "$RM" -f -- "$tmpf"\n      proof_refuse',
        '    if false; then\n      "$RM" -f -- "$tmpf"\n      proof_refuse')
else:
    raise SystemExit(f"unknown mutant {mutant}")
door.write_text(s)
print(f"mutant {mutant} applied to {door}")
```

Команды мутантов (каждый в клоне, затем `git -C $S/clone checkout -- scripts/check_no_leak.sh` → `git status --short | wc -l` → 0):
`python3 $S/mut5.py $D livehead && python3 $S/rev5.py $D head-move 5`;
для каждого `m` из `noraw sym gitlink untracked`: `python3 $S/mut5.py $D $m; python3 $S/clone/fixtures/check_no_leak/red_avtosnimok_b7.py --repo --boundary --repeat 1`;
`python3 $S/mut5.py $D sym; python3 $S/selflink.py $D`.

### selflink.py

```python
#!/usr/bin/env python3
"""Rev044B7h: tracked symlink whose target bytes equal the link text (sha256(target) == sha256(blob 120000)).
usage: selflink.py <detector>. Only the explicit mode-120000 refusal distinguishes this world."""
import hashlib, os, sys, tempfile
from pathlib import Path

sys.argv = [sys.argv[0], sys.argv[1], "st-clean"]
import importlib.util
spec = importlib.util.spec_from_file_location("rev5", Path(__file__).with_name("rev5.py"))
rev5 = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(rev5)
except SystemExit:
    pass
det = sys.argv[1]
with tempfile.TemporaryDirectory(prefix="selflink-", dir=os.environ["TMPDIR"]) as d:
    work = Path(d)
    root, env = rev5.world(work, "clean")
    (root / "tgt").write_bytes(b"tgt")
    os.symlink("tgt", root / "link")
    rev5.ok(rev5.git(root, env, "add", "-A"))
    rev5.ok(rev5.git(root, env, "commit", "-qm", "selflink"))
    rev5.ok(rev5.git(root, env, "push", "-q", "origin", "main"))
    assert rev5.git(root, env, "status", "--porcelain").stdout == b""
    modes = rev5.ok(rev5.git(root, env, "ls-files", "-s"))
    r = rev5.run(["bash", det, "--check", str(root)], env)
    snap = rev5.snapdir(root, env) / "porcelain"
    print(f"[selflink] index={modes.splitlines()} rc={r.returncode} "
          f"AUTO={(r.stdout + r.stderr).decode().count('АВТОСНИМОК')} snap={'PRESENT' if snap.exists() else 'ABSENT'} "
          f"reasons={rev5.reasons(r.stderr)[:1]}", flush=True)
    if snap.exists():
        os.chmod(snap, 0o644)
```

(Импорт rev5.py попутно прогоняет мир `st-clean`, его строка видна в выводе: rc 0, IDENTICAL_TO_MANUAL=True.)

### replace.py

```python
#!/usr/bin/env python3
"""Rev044B7h (advice probe, outside R-0500 frame): refs/replace as authority of the pinned raw blob.
m1 start: worktree tracked.txt=B and .git/refs/replace/<oidA> -> oidB (cat-file of the pinned oid A yields B);
.porcelain.tmp: worktree A, replace ref removed; m2 start: worktree B. Replay: worktree B, no replace ref.
usage: replace.py <detector> [runs]"""
import hashlib, os, sys, tempfile, threading, time
from pathlib import Path
import importlib.util

det = sys.argv[1]
runs = int(sys.argv[2]) if len(sys.argv) > 2 else 3
sys.argv = [sys.argv[0], det, "st-none"]
spec = importlib.util.spec_from_file_location("rev5", Path(__file__).with_name("rev5.py"))
rev5 = importlib.util.module_from_spec(spec)
try:
    spec.loader.exec_module(rev5)
except (SystemExit, Exception):
    pass
SECRET = rev5.SECRET

for n in range(runs):
    with tempfile.TemporaryDirectory(prefix="replace-", dir=os.environ["TMPDIR"]) as d:
        work = Path(d)
        root, env = rev5.world(work, "clean")
        oid_a = rev5.ok(rev5.git(root, env, "rev-parse", "HEAD:tracked.txt"))
        oid_b = rev5.ok(rev5.git(root, env, "hash-object", "-w", "--stdin", inp=SECRET))
        rref = root / ".git/refs/replace" / oid_a
        tmp, sd = Path(env["TMPDIR"]), rev5.snapdir(root, env)
        seen = {p.name for p in tmp.iterdir()}
        stop, log = threading.Event(), []

        def wt(data):
            (root / ".wt.tmp").write_bytes(data)
            os.replace(root / ".wt.tmp", root / "tracked.txt")

        def watch():
            phase = 0
            while not stop.is_set():
                cur = {p.name for p in tmp.iterdir() if p.name.startswith("tmp.")}
                if phase == 0 and cur - seen:
                    seen.update(cur)
                    wt(SECRET)
                    rref.parent.mkdir(parents=True, exist_ok=True)
                    rref.write_text(oid_b + "\n")
                    log.append("B+replace@m1"); phase = 1
                elif phase == 1:
                    seen.update(cur)
                    try:
                        porc = any(p.name.startswith(".porcelain.tmp.") for p in sd.iterdir())
                    except FileNotFoundError:
                        porc = False
                    if porc:
                        rref.unlink(missing_ok=True); wt(b"baseline\n")
                        log.append("A-replace@porcelain.tmp"); phase = 2
                elif phase == 2 and cur - seen:
                    seen.update(cur); wt(SECRET); log.append("B@m2"); return

        th = threading.Thread(target=watch, daemon=True); th.start()
        res = rev5.run(["bash", det, "--check", str(root)], env)
        stop.set(); th.join(2)
        snap = sd / "porcelain"
        body = snap.read_bytes() if snap.exists() else b""
        hit = [l.decode()[:40] for l in body.splitlines() if hashlib.sha256(SECRET).hexdigest().encode() in l]
        rref.unlink(missing_ok=True); wt(SECRET)
        porc = rev5.git(root, env, "status", "--porcelain").stdout.decode().splitlines()
        rp = rev5.run(["bash", det, "--check", str(root)], env)
        print(f"[replace run{n}] rc={res.returncode} AUTO={'АВТОСНИМОК' in (res.stdout + res.stderr).decode()} "
              f"snap={'PRESENT' if body else 'ABSENT'} hit={hit} obs={log} reasons={rev5.reasons(res.stderr)[:1]} "
              f"| replay porcelain={porc} rc={rp.returncode} last={(rp.stdout + rp.stderr).decode().strip().splitlines()[-1:]}",
              flush=True)
        if snap.exists():
            os.chmod(snap, 0o644)
```

### count.py

```python
#!/usr/bin/env python3
"""Rev044B7h own measure: cells/stabs/bindings by importing the battery modules of the clone at OBJECT."""
import sys
from pathlib import Path

fx = Path(__file__).resolve().parent / "clone" / "fixtures" / "check_no_leak"
sys.path.insert(0, str(fx))
import authority_binding_b7 as a  # noqa: E402
import proof_binding_b7 as p  # noqa: E402
import red_avtosnimok_b7 as r  # noqa: E402

def pairs(b):
    return [(s, c) for s, cs in b.items() for c in cs]

for name, mod in (("authority", a), ("proof", p)):
    bp = pairs(mod.BINDINGS)
    print(f"{name}: CASES={len(mod.CASES)} STABS={len(mod.BINDINGS)} PAIRS={len(bp)} UNIQUE={len(set(bp))} "
          f"UNBOUND={[c for c in mod.CASES if not any(c == x for _, x in bp)]} "
          f"UNKNOWN={[c for _, c in bp if c not in mod.CASES]}")
    print("  per-stab:", {s: len(cs) for s, cs in mod.BINDINGS.items()})
allb = getattr(r, "BINDINGS", None)
print(f"runner: CASES={len(r.CASES)}", f"BINDINGS={len(allb)} PAIRS={len(pairs(allb))}" if allb else "BINDINGS=?")
```
