FAIL
OBJECT=9462cb64c40daeceb48ead7f89fe3a150b67f044
СУД: один узкий reviewer по Б-7, вызов 3 (сверх базового бюджета — слово владельца 22.11 ~10:53; класс 044 обычный); роль=reviewer; сессия=Rev044B7d; модель-факт=anthropic/claude-opus-5-5 (по workstation-контексту сессии); SHA=9462cb64c40daeceb48ead7f89fe3a150b67f044 (main 3d8fe3e4b4 + Arch044B7c 173a26203d + Impl044B7c f08de3c757 + Impl044B7c d651eb23bf; merge orchestrator 9462cb64c4; ветка wip/044/orch-b7v, PR #1227); прежние вердикты=verdicts/review/contracts-044-impl-v2.md @ archive/044/reviewer-b7c-fail-7cfce7b937 (FAIL по Б-1, OBJECT e6bc8b48e3) и verdicts/review/contracts-044-impl-v1.md @ archive/044/reviewer-b7-fail-97f246db5a (FAIL, OBJECT 0686311c57); класс задачи=кодовый; класс риска=обычный (повышать не стал: класс находки тот же, что у вызова 2)

ИТОГ. Исходная атака вызова 2 закрыта: одиночная гонка A→B→A во время сборки манифеста на OBJECT даёт rc 1, снимка нет. Пакетное хеширование TRACKED-ноги манифест не меняет: на всех проверенных деревьях он байт-в-байт совпадает с пофайловым, отказы именованы. Но Б-1 не закрыт. Новая сверка `body_bound_to_scope` сравнивает два чтения дерева, а доказательство (а) снято МЕЖДУ ними. Поэтому достаточно повторить запись ещё раз, во время пересборки: A→B (первая сборка), A (гвард), B (пересборка). Оба тела содержат B, гвард видел чистое дерево. В итоге снимок с B публикуется, печатается АВТОСНИМОК, и сам этот --check отдаёт rc 0 «основной чекаут чист» при грязном porcelain. Из этого — один блок.

ИДЕНТИФИКАЦИЯ. pwd=/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tef256ad1e/m. Подготовка: `git fetch ssh://git@github.com/a3ka/dev-harness.git refs/heads/wip/044/orch-b7v` → FETCH_HEAD; `git switch --detach 9462cb64c40daeceb48ead7f89fe3a150b67f044`; `git rev-parse HEAD` → 9462cb64c40daeceb48ead7f89fe3a150b67f044. Миры — только одноразовые bare origin + clone в `$PWD/.scratch-rev044b7d` (TMPDIR). Боевой scripts/check_no_leak.sh на основном чекауте не запускался. Тексты проб (abab.py, hashprobe.py, mut.py) вложены целиком в .review/2026-11-22-137.md, раздел «Пробы»: scratch удалён перед докладом.

══ БЛОКИ ══

Б-1 (вызова 1/2) не закрыт: гонка A→B→A→B вокруг доказательства. `body_bound_to_scope` сверяет тело с повторным чтением дерева, но не с доказанным состоянием.
  Место: scripts/check_no_leak.sh:1128 (первая сборка `m`), :1176 (`guard_scope` → `prove_scope`, porcelain :1237), :1188 (`body_bound_to_scope "$m"`), :1286 (пересборка `rebuilt`), :1295 (сравнение `rebuilt != published`), :1198 (публикация mv). Последовательность: m1 → P(гвард) → m2 → «m1 = m2» → mv. Сверка требует только m1 = m2. Состояние, которое видел porcelain гварда, с телом не сверяется. Если в момент P дерево A, а во время m1 и m2 дерево B, тела равны (оба B) и снимок с B публикуется. Комментарии :34-45, :1180-1187, :1267-1283 и :1320-1326 утверждают, что «доказанное (а)∧(б)∧(в) относится к тем же байтам, что в публикуемом снимке». Это не так. Пункт «заявлено = сделано» нарушен, и это часть блока.
  Команда (наблюдатель того же класса, что исходная атака вызова 2 и клетки aba-*: поллер $TMPDIR / SNAP_DIR): `TMPDIR=$PWD/.scratch-rev044b7d python3 abab.py scripts/check_no_leak.sh abab-u-keep 5` (текст abab.py — в .review). Наблюдатель:
    1) на первом `tmp.*` в $TMPDIR (начало m1) пишет B;
    2) на `.porcelain.tmp.*` в SNAP_DIR (m1 записан, гвард ещё не начался) откатывает в A;
    3) на первом НОВОМ `tmp.*` после этого (mktemp из emit_tracked_manifest пересборки, то есть после porcelain гварда) снова пишет B и оставляет.
  Результат untracked (`aba-leak.txt`), 5 из 5:
    [abab-u-keep runN] rc=0 AUTO=yes snap=PRESENT snaplines=[…'UNTRACKED:e6a63712c4c33acb…'] BODYREF=False porcelain=['?? aba-leak.txt'] obs=['B@m1','A@porcelain.tmp','B@m2'] stdout_last=основной чекаут чист last(stderr)=АВТОСНИМОК: снят (а)∧(б)∧(в): …
    [повторный --check] rc=0 porcelain=['?? aba-leak.txt']
  Результат tracked (`abab-t-keep 5`: в tracked.txt пишется «secret edit»), 5 из 5:
    rc=0 AUTO=yes snap=PRESENT snaplines=['SECRET:TRACKED:04a0c7591c69…'] (sha256 «secret edit\n») porcelain=[' M tracked.txt'] obs=['B@m1','A@porcelain.tmp','B@m2']; повторный --check rc=0 при ' M tracked.txt'.
  Тот же результат на дереве в 2000 tracked-файлов (`abab-u-keep 2 2000`, `abab-t-keep 2 2000`): 2 из 2 и 2 из 2, rc=0 AUTO=yes, porcelain грязный, около 6 с на прогон.
  Вариант с откатом после публикации (`abab-u-rev 3` и `abab-t-rev 3`): B снова откатывается, как только снимок появился.
    untracked, 3 из 3: rc=0 AUTO=yes, в снимке UNTRACKED-строка aba-leak.txt, porcelain чист; когда утечка появляется снова, --check даёт rc=0 при '?? aba-leak.txt'.
    tracked, 3 из 3: первый --check rc=1, но снимок с «secret edit» опубликован; когда байты появляются снова, --check даёт rc=0 при ' M tracked.txt'. Ровно этот симптом был у блока вызова 2.
  Контроль на том же стенде, OBJECT, всё — rc=1, AUTO=no, снимка нет:
    исходная атака (`aba-u 5`, `aba-t 5`) → 10 из 10, в stderr «тело манифеста разошлось» (BODYREF=True);
    запись только в окне пересборки (`post-u 3`, `post-t 3`) → 6 из 6, BODYREF=True;
    откат переименованием за пределы дерева (`aba-u-mv 3`) → 3 из 3;
    B = удаление tracked-файла (`aba-t-del 3`) → 3 из 3;
    запись после исчезновения tmp.* пересборки (`late-u 3`) → 3 из 3, BODYREF=True: запись ещё попала в хвост m2.
  Писать после сравнения :1295 бесполезно: тело `m` к этому моменту — готовая строка, чтения дерева больше нет, и запись ловит обычная сверка. Это подтверждает и замер вызова 2 с искусственным sleep. Значит, окно открывает только комбинация «тот же B в m1 и m2, A в момент P».
  Почему это блок: закрывающее свойство Б-1 нарушено дословно. Оно требует: «каждая строка опубликованного автоснимка происходит из состояния, где доказано (а)∧(б)∧(в), и доказательство привязано к самому телу `$m`; запись с откатом во время автоснимка → rc 1, снимка нет». Здесь строка B в снимке никогда не была в состоянии, где доказано (а): porcelain P видел A. Запись с откатом во время автоснимка даёт rc 0 и АВТОСНИМОК. Для класса «наблюдатель на внутренних tmp» вызов 2 засчитал достижимость, и клетки aba-* устроены так же. Строки НЕ ЗАЩИЩАЕТ (contracts/044-bulk-peresnjatie-bazlajna.md:281-296) этот случай не покрывают: утечка здесь — ДОБАВЛЕНИЕ, а не исчезнувший путь, и локальный git/PATH не подменён.
  Закрывающее свойство: доказательство (а) обязано относиться к тому же чтению дерева, из которого собраны байты публикуемого тела. Его нельзя заменить отдельной выборкой porcelain, если до неё и после неё идут отдельные чтения. Любое конечное чередование «чтение тела / выборка porcelain / повторное чтение тела» обходит наблюдатель, который переключает дерево синхронно с этими шагами. Для двух шагов это показано выше: m1 = m2 = B, P = A. Клетка-барьер: A→B (m1) → A (гвард) → B (пересборка), с откатом B после публикации и без него, untracked и tracked → --check rc 1, снимка нет, строки АВТОСНИМОК нет. [INFERENCE, не проект: форма, проходящая это свойство, выводит (а) из самих строк `$m`. Например, каждая TRACKED-строка сверяется с блобом HEAD, а UNTRACKED-строки допустимы только для ignored-путей. Ещё одна выборка porcelain в другой момент свойства не даёт.]
  Чинят: architect (клетка A→B→A→B, untracked и tracked, со стабом к ветви) и implementer (дверь).

══ ЗАКРЫТО ══

Б-1 вызова 2 в исходной форме (один A→B→A в окне m1) — закрыт.
  На двери вызова 2 (`git cat-file blob e6bc8b48e3:scripts/check_no_leak.sh`, копия в scratch), моим наблюдателем:
    `aba-u 3` → 3 из 3: rc=0 AUTO=yes, в снимке UNTRACKED aba-leak.txt; повторный --check rc=0 при '?? aba-leak.txt';
    `aba-t 3` → 3 из 3: rc=1 AUTO=yes, снимок с «secret edit» (SECRET:TRACKED:04a0c759…); повторный --check rc=0.
  На OBJECT те же команды: 3 из 3 и 3 из 3 rc=1 AUTO=no snap=ABSENT BODYREF=True. Ещё 5 и 5 прогонов дали rc=1 snap=ABSENT. Варианты отката (mv, удаление) и «запись только в окне пересборки» — см. контроль блока. Все rc=1, снимка нет.
  Красное ремонта предъявлено: мутант М-aba (вызов `body_bound_to_scope` :1188-1191 удалён) → `--repo` CELLS=19 RED=2 (aba-untracked-during-snapshot SUBJECT_RC=0, aba-tracked-during-snapshot SUBJECT_RC=1 «refusal created/replaced/changed snapshot»), rc=1. Мой `abab.py aba-u 2` на М-aba → rc=0 AUTO=yes, снимок с UNTRACKED aba-leak.txt.

Последствия пакетного хеширования TRACKED-ноги (d651eb23bf) — нарушений нет.
  База — дверь f08de3c757 (родитель d651eb23bf, пофайловый sha256sum), копия `door_f08d.sh`. Сравнивались целые файлы снимка `--snapshot` (root + тело + verify) в одном мире: `hashprobe.py ident scripts/check_no_leak.sh door_f08d.sh <дерево>`.
  (а) Байт-в-байт:
    normal (30 файлов) → IDENTICAL=True, 48 строк;
    exotic → IDENTICAL=True, 57 строк, 21 TRACKED, MISSING 4. Состав exotic: пробел, таб, перевод строки, юникод, бэкслеш, бэкслеш+перевод строки, ведущий «-», пустой файл; симлинки на файл, dangling и на каталог; tracked-файл удалён в дереве; tracked chmod 000; ignored `*.log`; untracked с переводом строки в имени; подмодуль «sub mod» с пробелом, табом, переводом строки и бэкслешем в именах — префикс рекурсии;
    big (6500) → IDENTICAL=True, 6518 строк;
    long (24 пути, до 4042 байт в строке TRACKED) → IDENTICAL=True;
    longmany (600 путей по ~4040 байт, argv ≈ 2,4 МБ > ARG_MAX 2097152) → IDENTICAL=True;
    empty → IDENTICAL=True.
    После снимка `--check` на каждом дереве → rc 0 «основной чекаут чист».
    Замечу: у имён с «\» или «\n» поле sha256 TRACKED-строки начинается с «\» — это экранирование coreutils, `fp="${line%% *}"`. На базе так же, это не регрессия, область не расширяю.
  (б) TOCTOU. Наблюдатель на появлении `tmp.*.sum` (начало прохода 2) портит последний по порядку файл big-дерева:
    chmod 000 / unlink / замена каталогом → 3 из 3: rc=2 «NOT_IMPLEMENTED: не смог прочитать …/dir36/file-06474.txt», снимка нет.
    Пустого или сдвинутого хеша нет. Код rc 2 тот же, что в базе: заголовок двери, «2 — … sha256sum не смог прочесть tracked-файл». Задание пишет rc 1, но отказ именованный и fail-closed.
  (в) Чанки (strace -f -e execve, только argv /usr/bin/sha256sum с «--»):
    big → 16×402 + 68 = 6500 аргументов (402 пути × ~163 байта ≤ 65536);
    long → 16 + 8 = 24;
    longmany проходит rc 0 при argv > ARG_MAX.
    Мутант М-chunk (лимит 999999999) на longmany → rc=2 «хешей меньше, чем путей», снимка нет: exec отказывает целиком.
  (г) Пустой tracked-набор (commit --allow-empty) → IDENTICAL=True, `--check` rc 0.
  (д) Спаривание при падении отдельного файла. Тест — среда, не мутант логики: `mut.py … FLAKY` подменяет $SHA256SUM обёрткой ПОСЛЕ sanity-хэша. На первом пакетном вызове обёртка теряет третью строку и отдаёт rc 1, пофайловый проход проходит. Результат: rc=2 «NOT_IMPLEMENTED: хешей меньше, чем путей», снимка нет, сдвинутого снимка нет. Ветка «sha256sum_first_failure не нашёл виновника» уходит в счётную сверку :665-669. Хешей больше, чем аргументов, sha256sum не выдаёт.

══ НЕПОДГОНКА: МУТАНТЫ (mut.py — одноразовая копия scripts/ + fixtures/check_no_leak/ в scratch, по одному) ══
  М-aba: вызов body_bound_to_scope удалён → `--repo` RED=2 (aba-untracked, aba-tracked).
  М-batch-idx: путь/sha1 спарен с hash_rel[(i+1)%n] → `--repo` 19/0, ВЫЖИЛ. В мирах батареи один tracked-файл, при n=1 мутант эквивалентен. Краснеют семья 024 (red_rootcut_tracked_bytes_024 RC=1 «контроль-5 … имя … не названо», red_detektor_utechek RC=1 «ворота 1 … не названа») и мой ident на normal.
  М-batch-silent: rc батча проглочен (`|| :`) → `--repo` 19/0, rootcut/detektor/toctou_024 RC=0, ВЫЖИЛ. На TOCTOU chmod → rc=2 «хешей меньше, чем путей»: страхует счётная сверка, поведенчески почти эквивалентен.
  М-batch-silent2: rc проглочен и счётная сверка «хешей меньше» удалена → `--repo` 19/0, rootcut/detektor/toctou_024 RC=0, ВЫЖИЛ. На TOCTOU chmod → rc=0, снимок PRESENT, строки жертвы в снимке НЕТ: молчаливый пропуск. Клетки этого не ловят → С-1.
  М-chunk: лимит снят → `--repo` 19/0, rootcut/detektor/toctou_024 RC=0, ВЫЖИЛ. На longmany → rc=2, детектор неработоспособен на законном дереве. → С-1.
  Мутанты М-batch-* закрывающего свойства Б-1 не касаются. На OBJECT ветки, которые они ломают, ведут себя верно: (б), (в), (д) выше. Нет красной клетки → совет С-1, не блок.

══ СЫРОЙ ВЫВОД (OBJECT, TMPDIR=$PWD/.scratch-rev044b7d, по одной команде) ══
  python3 fixtures/check_no_leak/red_avtosnimok_b7.py --repo → 19 строк GREEN (aba-untracked-during-snapshot SUBJECT_RC=1, aba-tracked-during-snapshot SUBJECT_RC=1, race-write-during-snapshot SUBJECT_RC=1, git-config-parameters SUBJECT_RC=1,1, double-check 0,0); CELLS=19 RED=0 LIVE=0; RC=0
  … --model → 19 GREEN; CELLS=19 RED=0 LIVE=0; RC=0
  … --stabs → 16 строк CAUGHT (S1×2, S2×2, S3×2, S4, S5, S6, S7×2, S-M2, S-race, S-aba-u, S-aba-t, S-cfg); CELLS=16 RED=0 LIVE=0; RC=0. Пересчитал по выводу сам: 2+2+2+1+1+1+2+1+1+1+1+1 = 16; CASES 19 = 17 + 2 aba.
  … --census → RAW_RC=0 ×5 (red_bulk_peresnjatie_bazlajna.sh «ok: дверь bulk-переснятия 044 — все ворота пройдены (б0..б10, бб1..бб9)», red_dver_retake_ahead.sh «ok: … (а0..а10, два прогона)», --repo, --model, --stabs); RC=0. Census гоняет bulk и ahead теми же командами, что в задании, отдельно их не повторял.
  bash -n scripts/check_no_leak.sh → RC=0
  Семья 024/031, fixtures/check_judge_gate/ (по ls 24 раннера, выбраны раннеры детектора):
    red_detektor_utechek.sh RC=0 «18 ворот зелены»
    red_peresnjatie_bazlajna.sh RC=0 (хвост «ok р10 …»)
    red_path_fake_utilit_024.sh RC=0 «все ветви держат инвариант»
    probe_slabyh_detektora.sh RC=0 «пойманы по имени ворота и причине …»
    red_rootcut_tracked_bytes_024.sh RC=0 «8 контролей зелены»
    red_toctou_manifest_024.sh RC=0 «3 контроля зелены»
    red_symlink_target_content_024.sh RC=0 «4 контроля зелены»
    red_index_flags_024.sh RC=0 «3 контроля зелены»
    red_rootcut_untracked_024.sh RC=0 «6 контролей зелены»

══ ДЕЛЬТА И ОБЛАСТЬ ══
  `git diff --name-status 3d8fe3e4b48d9 9462cb64c40da` → M fixtures/check_no_leak/.probe-only, A …/red_avtosnimok_b7.py, M …/red_bulk_peresnjatie_bazlajna.sh, M …/red_dver_retake_ahead.sh, A …/sdacha_b7.md, M scripts/check_no_leak.sh. Это ровно scripts/check_no_leak.sh и fixtures/check_no_leak/**. `git diff --quiet 3d8fe3e4b48d9 9462cb64c40da -- contracts roles docs AGENTS.md` → rc 0.
  Авторство и атомарность по `git show --stat`:
    173a26203d architect: только red_avtosnimok_b7.py и sdacha_b7.md (+121);
    f08de3c757 implementer: только scripts/check_no_leak.sh (+67);
    d651eb23bf implementer: только scripts/check_no_leak.sh (+85/−8);
    merge 9462cb64c4 — orchestrator.
  Фикстуры implementer не трогал, проверка под реализацию не переписана. Три задачи — три коммита.

══ НОРМА И ОСТАТОК ══
ОСТАТОК: строк К-NN с ловцом reviewer в contracts/044-bulk-peresnjatie-bazlajna.md нет. По строкам НЕ ЗАЩИЩАЕТ (:281-296):
  «исчезнувшие пути (deletions невидимы)» — не укусил: утечка блока — ДОБАВЛЕНИЕ строки, видна сверкой. Вариант aba-t-del с удалением как B → rc 1.
  «сговор/подмена локального git или PATH» — не укусил: блок воспроизведён на запиненных утилитах. Обёртка FLAKY — моя подмена среды для (д), находкой не засчитана.
  Остальные строки (identity, история, self-mint, дрейф И-3) дельтой не затронуты.
ПАРАЗИТНАЯ СЛОЖНОСТЬ (050):
  body_bound_to_scope() (:1284-1300):
    (1) свойство — Б-1, привязка тела к доказательству;
    (2) нового состояния нет, вход — `$m` аргументом, выход — rc 0/1 или exit 2;
    (3) при правке свойства меняются эта функция, do_snapshot :1188 и клетки aba-*: 2 файла, число не выросло;
    (4) интерфейс — один аргумент, за ним вся сборка манифеста, модуль глубокий;
    (5) потребитель — do_snapshot guard. Повторяет приём двойного чтения из do_check/do_retake*, но не грамматику.
    Назначение ESSENTIAL, свойства не даёт (блок).
  Проход 2 пакетного хеширования (:610-671: hash_full/hash_rel, чанк ≤ 65536, tmpf_sum `$tmpf_p.sum`, сверки «хешей больше/меньше») и sha256sum_first_failure() (:675-688):
    (1) в замороженном контракте свойства нет. Коммит ссылается на строку приёмки «не хуже x2» для фазы автоснимка, которую пересборка с пофайловым хешированием нарушала: 2,1x. [INFERENCE: строка из задания implementer, в contracts/044 её нет — grep «x2|×2|вдвое|не хуже» → только «×2 прогона»];
    (2) новое состояние — временный файл `tmp.*.sum` в $TMPDIR, удаляется на всех путях выхода;
    (3) 1 файл;
    (4) интерфейс не изменился, модуль глубокий;
    (5) потребителя-клетки нет: ни одна клетка не краснеет на М-batch-silent2 и М-chunk (С-1). Приём чанков повторяет UNTRACKED-ногу — дублирование логики, а не грамматики.
    По собственному замеру: --snapshot на 6500 файлах — база 15,03 с, OBJECT 5,19 с (с strace 12,69 с). ESSENTIAL при условии строки «x2», иначе ACCIDENTAL без блока: более простая форма — пофайловая, но блок Б-1 всё равно потребует переделки пересборки.
  Клетки aba-untracked/aba-tracked-during-snapshot и стабы S-aba-u/S-aba-t (одна семья):
    (1) Б-1 вызова 2;
    (2) поток-наблюдатель на $TMPDIR/SNAP_DIR;
    (3) раннер и лист sdacha_b7.md;
    (4) флагов не прибавилось;
    (5) потребитель — census.
    ESSENTIAL, но покрывает только одиночный A→B→A. Нужна клетка A→B→A→B (блок).
СВЕРКА-СТАНДАРТОВ: AGENTS.md dev-harness не объявляет docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md (grep -c → 0, файлов в дереве нет), сверять дифф не с чем. Идиомы двери соблюдены: пин $SHA256SUM/$RM/$MKTEMP, `--` перед путями, rc без пайпов, прежний именованный отказ «не смог прочитать». «Заявлено = сделано» нарушено в комментариях :34-45, :1180-1187, :1267-1283, :1320-1326 — это часть Б-1.
СВЕРКА-АРХИТЕКТУРЫ: размещение — body_bound_to_scope и пакетный проход в scripts/check_no_leak.sh (зона implementer 044), клетки в fixtures/check_no_leak/ (зона architect). Новых внешних зависимостей нет: те же запиненные sha256sum/rm/mktemp/git, в клетках stdlib threading. Писатель снимка один: do_snapshot (tmp → гвард → пересборка → chmod → mv). Новое временное состояние — `tmp.*.sum` в $TMPDIR, удаляется. Новых каталогов состояния нет. bindings.json и операции не затронуты. Долг: Б-1 остаётся (блок). tooling/checks/cli.js и architecture/ в дереве нет (ls → No such file or directory), находку модели архитектуры заводить нечем. diff модели нет, L-уровень не применим.
СОВЕТЫ: .review/2026-11-22-137.md:
  С-1 — нет красной клетки на ветки отказа пакетного хеширования: М-batch-silent2 и М-chunk выживают при 19 клетках и семье 024;
  С-2 — при exit 2 пересборки :1290 временный `.porcelain.tmp.*` остаётся в SNAP_DIR;
  С-3 — строка приёмки «не хуже x2» не в контракте.
Остаточные советы вызова 2 (С-1…С-4) перенесены без суда.
