accept
OBJECT=d417e2a587ca3272dbf8455a8a0d200a33aff9e1
СУД: repo=dev-harness; предмет=267; фаза=реализация (замороженный 267/1); роль=reviewer; вызов=2; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; сессия=Rev267b; SHA=d417e2a587ca3272dbf8455a8a0d200a33aff9e1; предыдущий=wip/267/reviewer 4cb983539

КЛАСС РИСКА: рисковый. Вызов 2 — повтор исправления доказанных дефектов по §246, вне счёта. Это адресная дельта по закоммиченному блоку вызова 1 (`4cb983539:verdicts/review/contracts-267-impl-v1.md`, FAIL Rev267a на 99fe543df), а не новый полный поиск. Frozen-контракт я перечитал: `git show 'frozen/contracts/267/1^{commit}:contracts/267-incr-okno-merge-base.md'`.

Назначенный каталог `…/wt/t93c3e57d5/m` стоит на 7e87d25a5, не на OBJECT. Поэтому я сделал собственную копию `…/wt/t93c3e57d5/m/tmp/rev267-copy` (`git clone --local --no-hardlinks`) и поставил ветку `wip/267/reviewer` на OBJECT. Setup в копии → rc0: `OBJECT=d417e2a5…`, `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/267/reviewer`. Батареи гонялись в чистом клоне копии `<копия>/tmp/j/clean` на OBJECT, без setup-коммитов. sourceCanon не объявлен. Политика testFinding=residual. Push не делал.

Находки (reslop): `.review/2026-12-23-267.md`, status: ready. **Блоков нет.** Б-01 и Б-02 закрыты, О-1 и О-2 закрыты клетками, С-2 закрыт. Открыты: остаток architect О-3, советы С-1 и С-3 (с вызова 1), новые советы С-4, С-5, С-6.

## Карта классов

- Б-01 (production, сертификат Frontier): закрыт — К-02.
- Б-02 (production, ложный LEGKIJ_TIMEOUT): закрыт — К-03.
- О-1 / О-2 (батарея, residual): закрыты — К-04.
- О-3 (батарея, residual, новый): открыт — К-04, `.review`.
- С-1, С-3 (совет): открыты — К-06.
- С-2 (совет): закрыт — К-06.
- С-4, С-5, С-6 (совет, новые): открыты — К-06.

## К-01. Область правки, авторство, атомарность — соответствует

`git log --format='%h %an <%ae> %s' --name-only fd8200cfd..d417e2a58` (новое после 99fe543df):
- 08e349556 implementer — `scripts/check_charter.sh` (Б-01).
- f2da62dc9 implementer — `scripts/run_ci_lane.sh` (Б-02, LC_ALL=C).
- 956e34ccd architect — `fixtures/workshop_project/incr_merge_base_267/{SDACHA.md,cases.py,evidence.json,probe.py,reference.py}` (О-1/О-2).
- 70a521ed9 implementer — `scripts/check_charter.sh` (К-03 Adv267c: общий индекс 113).
- d417e2a58 architect — тот же каталог плюс новый `git_fault.py` (клетки К-03).

Каждый путь лежит в ЗОНЕ своего автора из frozen-блоба. `lib_incr.sh` дельтой не тронут. Пути orchestrator и 083 после 99fe543df не менялись. Коммиты атомарны по ролям и ссылаются на 267. contracts/, roles/ и AGENTS.md не тронуты, норма не менялась. Клетки не подогнаны под код: architect менял только свой каталог. Ожидания новых клеток проверяются против oracle и литеральной топологии ДО субъекта (`probe.py`: `LANDMERGE_ORACLE_CONTROL`, `FAULT_CONTROL`, `GIT_NEIGHBOR_CONTROL`).

## К-02 — Б-01 закрыт (сертификат Frontier = общий индекс 113)

**Код OBJECT.** Индекс 113 строится один раз: `scripts/check_charter.sh:1347-1352`, тот же `git log -z … --diff-merges=first-parent HEAD` без pathspec. Строится он до сертификата, и его читают оба потребителя. События документа берутся из индекса (`:1399-1419`). Окно S..B определяется так: событие достижимо из B и НЕ достижимо из S (`merge-base --is-ancestor` к B `:1455-1468` и к S `:1476-1477`). rc>1 трактуется fail-closed как «событие есть» (`:1464,1469-1472,1477`). Если индекс не прочитан, полными остаются все документы (`:1380-1382,1420-1426`). Математика совпадает с полным судом: при S≤B и пустом E_f∩(S..B) верно (S..H)∩E_f = (B..H)∩E_f. Значит, суд f по B..H даёт те же FAIL, что по S..H.

**Воспроизведение Rev267a, toy-мир на OBJECT** (`bash /tmp/dev-harness-verify/orch/rev267-repro/repro_merge_cert.sh "$PWD" "$PWD/tmp/j/w_merge"`, cwd копии):
```
M=7a47ee18 B=80e10c58 C=3c712aba H=d501dbec; M^1 ancestor of S: yes
diff M^1 M: M plans/001-p.md
pathspec certificate log S..B (production form) — lines:
=== FULL oracle:
  ok   AGENTS.md — уставной с ustav/1, коммитов в диапазоне 5, изменений без разрешения нет
  ok   ROADMAP.md — уставной с ustav/1, коммитов в диапазоне 5, изменений без разрешения нет
  FAIL уставной документ изменён без разрешения владельца: plans/001-p.md в 7a47ee18 — тело коммита обязано нести строку «РАЗРЕШИЛ-ВЛАДЕЛЕЦ: plans/001-p.md <причина>» в первой колонке
rc=1
=== FULL fast (no cache):
  FAIL уставной документ изменён без разрешения владельца: plans/001-p.md в 7a47ee18 — …
  ok   AGENTS.md — уставной с ustav/1, коммитов в диапазоне 5, изменений без разрешения нет
  ok   ROADMAP.md — уставной с ustav/1, коммитов в диапазоне 5, изменений без разрешения нет
rc=1
=== FOREIGN cache C (not ancestor of H; merge-base B):
incr: check_charter судит 80e10c58..d501dbec (1 коммит)
  FAIL уставной документ изменён без разрешения владельца: plans/001-p.md в 7a47ee18 — …
  ok   AGENTS.md — уставной с 80e10c586b56fba643a1a576a506134752c893e9, коммитов в диапазоне 1, изменений без разрешения нет
  ok   ROADMAP.md — уставной с 80e10c586b56fba643a1a576a506134752c893e9, коммитов в диапазоне 1, изменений без разрешения нет
rc=1
cache after foreign run: 3c712aba (C=3c712aba H=d501dbec)
```
С чужим кешем результат rc1, и множество FAIL совпадает с `--oracle`: один FAIL на M. Чужой кеш не амнистирует, кеш не продвинут (=C). Документы без событий в S..B сужены до B: AGENTS и ROADMAP, «коммитов в диапазоне 1». На 99fe543df тот же вход давал rc0 и кеш=H.

**Один обход, trace** (`bash /tmp/dev-harness-verify/orch/probes267/probe_trace_toy.sh "$PWD" "$PWD/tmp/j/w_merge" "$PWD/tmp/j/w_merge.cache"`):
```
rc=1
всего вызовов git: 31
обходов log --name-only: 1
built-in: git log '--format=%H' -s --no-renames --diff-merges=first-parent ustav/1..HEAD -- registry/owner-overrides.tsv
built-in: git log -z '--format=%x00%H' --name-only --no-renames --diff-filter=MD --diff-merges=first-parent HEAD
built-in: git log -1 '--format=%B' 7a47ee18e1ac370809b8bb5beb69e5e7006b4f4c
```
Первый log — носитель полномочия 228, прежний и не сертификат. Третий — тело коммита для `razreshil`.

**Реальная история, независимый счётчик.** Обёртка `git` в PATH пишет argv в журнал и делает exec настоящего git. Скрипт — `tmp/j/measure.sh` в чистом клоне OBJECT. Чужой кеш aa2b55de0: не предок OBJECT, merge-base = fd8200cfd. Кеш-предок — fd8200cfd.
```
full1 rc=1 seconds=25.95 fails=20 marker= cache_after=- git_calls=4528 log_name_only=1
foreign1 rc=1 seconds=33.71 fails=20 marker=incr: check_charter судит fd8200cf..d417e2a5 (9 коммитов) cache_after=aa2b55de0 git_calls=5455 log_name_only=1
ancestor1 rc=0 seconds=19.29 fails=0 marker=incr: check_charter судит fd8200cf..d417e2a5 (9 коммитов) cache_after=d417e2a58 git_calls=2819 log_name_only=1
full2 rc=1 seconds=25.84 fails=20 marker= cache_after=- git_calls=4528 log_name_only=1
foreign2 rc=1 seconds=33.24 fails=20 marker=incr: check_charter судит fd8200cf..d417e2a5 (9 коммитов) cache_after=aa2b55de0 git_calls=5455 log_name_only=1
ancestor2 rc=0 seconds=19.32 fails=0 marker=incr: check_charter судит fd8200cf..d417e2a5 (9 коммитов) cache_after=d417e2a58 git_calls=2819 log_name_only=1
diff FAIL full1 vs foreign1:
  (нет)
diff FAIL full2 vs foreign2:
  (нет)
merge-base calls foreign1: 2636 full1: 1610
narrowed ok-lines foreign1 (since=B): 102
```
В вызове 1 сторонний проход терял три FAIL из 20 (merge bce67961/1df7351b/2d4ea8d4). Теперь full и foreign дают одно множество из 20 FAIL, `diff` пуст. `log --name-only` — 1 обход во всех режимах. Кеш на красном не продвинут. Почему вход красен: в клоне нет живого origin для освобождения 210. Это предсуществующее свойство среды, то же, что у красной клетки 113 «В: холодный клон». Сравнение full↔foreign идёт в одном клоне и от этого не зависит. Цена — С-6.

**Мутации PRODUCTION** (не эталонной модели). `tmp/j/mk_mut.py` вносит ровно одну правку в копию SUBJECTS, `tmp/j/run_mut.sh` запускает `B --repo <мутант> --case <клетка>`:
```
cert-pathspec-99fe543df foreign-cache-landmerge-in-S-B rc=1 :: RED ["CACHE", "VERDICT"]
cert-pathspec-99fe543df cert-single-enumeration rc=1 :: RED ["CACHE", "VERDICT"]
cert-second-traversal cert-single-enumeration rc=1 :: RED ["CERT_ENUMERATION"]
cert-second-traversal foreign-clean rc=0 :: GREEN []
cert-B-failopen cert-ancestry-failclosed-B rc=1 :: RED ["CERT_RANGE"]
cert-B-failopen cert-ancestry-failclosed-any rc=1 :: RED ["CERT_RANGE"]
cert-B-failopen cert-ancestry-failclosed-S rc=0 :: GREEN []
cert-S-failopen cert-ancestry-failclosed-S rc=1 :: RED ["CACHE", "CERT_RANGE", "VERDICT"]
cert-S-failopen cert-ancestry-failclosed-B rc=0 :: GREEN []
cert-index-failopen cert-index-unreadable rc=1 :: RED ["CERT_RANGE"]
cert-index-failopen foreign-clean rc=0 :: GREEN []
cert-no-B-bound foreign-clean rc=0 :: GREEN []
cert-no-B-bound foreign-legal-after-base rc=0 :: GREEN []
cert-no-B-bound ahead-violation rc=0 :: GREEN []
cert-no-B-bound foreign-legal-prefix rc=0 :: GREEN []
cert-no-B-bound d9-per-document rc=0 :: GREEN []
```
Мутации, ведущие к амнистии или fail-open, красятся своей клеткой при зелёном соседе: pathspec-форма, второй обход, rc>1 к B, rc>1 к S, непрочитанный индекс. Мутант `cert-no-B-bound` (снята строка `:1468`) не красит ни одну клетку — это О-3, К-04.

## К-03 — Б-02 закрыт (LEGKIJ_TIMEOUT только при доказанном истечении)

**Код OBJECT.** `scripts/run_ci_lane.sh:161,177-181,191`. Флаг `lane_timer_expired` ставится только по строке таймера о TERM или KILL из файла диагностики, куда пишет один таймер (stderr ключа уведён в fd 3). Строка `LEGKIJ_TIMEOUT` требует rc124, kind=legkij и этот флаг.

**Своя проба** (`tmp/j/r124.sh "$PWD" "$PWD/tmp/j/w_r124"`; мир `tmp/j/mk_r124.py`; после каждого ключа идёт `later`):
```
=== nested124 (limit 5)
+ timeout --verbose 0.2s sleep 4
timeout: sending signal TERM to command 'sleep'
замер: nested124 0
lane: отказ ключа nested124 (rc=124)
rc=124 elapsed=.215405026
=== own124 (limit 5)
+ exit 124
замер: own124 0
lane: отказ ключа own124 (rc=124)
rc=124 elapsed=.014403900
=== forge124 (limit 5)
+ echo "timeout: sending signal TERM to command 'x'" >&2; exit 124
timeout: sending signal TERM to command 'x'
замер: forge124 0
lane: отказ ключа forge124 (rc=124)
rc=124 elapsed=.014588249
=== nestedkill137 (limit 5)
+ timeout --verbose -k 0.1s 0.2s bash -c 'trap "" TERM; sleep 3'
timeout: sending signal TERM to command 'bash'
timeout: sending signal KILL to command 'bash'
…/scripts/run_ci_lane.sh: line 151: 2893623 Killed                  LC_ALL=C "${timer[@]}" bash -c "exec 2>&3; $cmd"
замер: nestedkill137 0
lane: отказ ключа nestedkill137 (rc=137)
rc=137 elapsed=.315238118
=== own137 (limit 5)
+ exit 137
замер: own137 0
lane: отказ ключа own137 (rc=137)
rc=137 elapsed=.014505439
=== real (limit 1)
+ sleep 8
timeout: sending signal TERM to command 'bash'
lane: LEGKIJ_TIMEOUT real (1s)
замер: real 1
lane: отказ ключа real (rc=124)
rc=124 elapsed=1.012152449
=== realkill (limit 1)
+ trap '' TERM; sleep 10
timeout: sending signal TERM to command 'bash'
timeout: sending signal KILL to command 'bash'
…/scripts/run_ci_lane.sh: line 151: 2895174 Killed                  LC_ALL=C "${timer[@]}" bash -c "exec 2>&3; $cmd"
lane: LEGKIJ_TIMEOUT realkill (1s)
замер: realkill 3
lane: отказ ключа realkill (rc=124)
rc=124 elapsed=3.013697621
=== procforge (limit 5)
+ echo "timeout: sending signal TERM to command 'x'" >/proc/$PPID/fd/2; exit 124
timeout: sending signal TERM to command 'x'
lane: LEGKIJ_TIMEOUT procforge (5s)
замер: procforge 0
lane: отказ ключа procforge (rc=124)
rc=124 elapsed=.013595663
=== fds (limit 5)
+ ls -l /proc/$$/fd | grep -E ' [0-9]+ -> ' | sed 's/.* \([0-9]*\) -> /fd \1 -> /'
fd 0 -> /dev/null
fd 1 -> pipe:[2553117656]
fd 2 -> pipe:[2553117656]
fd 3 -> pipe:[2553117656]
замер: fds 0
+ echo LATER
LATER
замер: later 0
rc=0 elapsed=.024662799
```
Под непросроченным лимитом собственный, вложенный и поддельный через stderr rc124 даёт rc124 без строки `LEGKIJ_TIMEOUT`, и поздний ключ не исполнен. Это ровно вход Б-02 вызова 1, теперь без ложной строки. При истёкшем лимите (`real`) и при эскалации KILL (`realkill`) — rc124, строка `LEGKIJ_TIMEOUT <key> (1s)`, `later` не исполнен. Собственный и вложенный 137 остаются 137. `procforge` пишет в канал таймера через `/proc/$PPID/fd/2`, и это ложное срабатывание. Это принятый остаток К-02 (same-uid), см. ниже. `fds` — С-1.

**Мутация production.** Снял `&& [ "$lane_timer_expired" = "1" ]` (`:191`):
```
lane-no-expiry-proof lane-own-rc124-not-escalation rc=1 :: RED ["LANE_NESTED124", "LANE_EXIT124"] CELLS 1 FAILURES 1
lane-no-expiry-proof timeout rc=0 :: GREEN [] CELLS 1 FAILURES 0
```
Клетка О-2 краснеет на обоих входах, а сосед «настоящее истечение» остаётся зелёным.

## К-04. Клетки О-1/О-2 и новый остаток О-3

- О-1 → `foreign-cache-landmerge-in-S-B` (`cases.py:10`, `probe.py:build_landmerge`). До субъекта проверяются литеральная топология (M^2=S, M^1≤S, дерево M=S по пути, M-дельта к M^1, B=H^, C⊄H) и единственный oracle-FAIL на M. Стаб `certificate-pathspec-log`. Различающая красная клетка — мутация production `cert-pathspec-99fe543df` → RED CACHE, VERDICT (К-02). **Закрыт.**
- О-2 → `lane-own-rc124-not-escalation`, вложенный timeout и `exit 124` раздельно (`probe.py:lane_own_124`). Стаб `lane-any-124-is-timeout`. Различающая красная — мутация `lane-no-expiry-proof` (К-03). **Закрыт.**
- К-03 Adv267c → `cert-single-enumeration` (журнал настоящих вызовов git, ровно одно перечисление), `cert-ancestry-failclosed-{any,S,B}` (rc128), `cert-index-unreadable` (rc127). Инъекции контролируются до субъекта. Стабы `certificate-second-log`, `ancestry-rc-failopen`, `index-failopen`. Мои production-мутации красят каждую при зелёном соседе (К-02).
- Н-39. Стабы — мутации эталонной модели architect (`reference.mutant`), связи заданы исполняемой LINKS. По коду я сверил, что каждая мутация модели правит ту ветвь, которую красит её клетка. Вдобавок я дал мутации самого production (К-02, К-03): они красят те же клетки.
- **О-3 (новый остаток, architect, testFinding=residual).** Граница окна по B в сертификате (`check_charter.sh:1468`) клеткой не охраняется: мутант без неё зелёный на всех пяти соседних клетках окна. Отличающий мир — `tmp/j/after_b.sh`: S≤B, единственная судимая правка ROADMAP законна и лежит в B..H, кеш чужой.
```
B=333454fa C=ef06ce70 H=060d407b
=== tools=
incr: check_charter судит 333454fa..060d407b (1 коммит)
  ok   уставной документ изменён с разрешения владельца: ROADMAP.md в 060d407b
  ok   AGENTS.md — уставной с 333454faefc47d239a4bcce8851eeebd6156a52a, коммитов в диапазоне 1, изменений без разрешения нет
  ok   ROADMAP.md — уставной с 333454faefc47d239a4bcce8851eeebd6156a52a, коммитов в диапазоне 1, изменений без разрешения нет
rc=0 cache_after=060d407b
=== tools=/tmp/j/mut/cert-no-B-bound-full
incr: check_charter судит 333454fa..060d407b (1 коммит)
  ok   уставной документ изменён с разрешения владельца: ROADMAP.md в 060d407b
  ok   AGENTS.md — уставной с 333454faefc47d239a4bcce8851eeebd6156a52a, коммитов в диапазоне 1, изменений без разрешения нет
  ok   ROADMAP.md — уставной с ustav/1, коммитов в диапазоне 2, изменений без разрешения нет
rc=0 cache_after=060d407b
```
OBJECT сужает ROADMAP до B, как требует Frontier («ОБЯЗАТЕЛЬНО B..H»), то есть production честен. Ошибка мутанта безопасна по вердикту: лишний полный диапазон FAIL не теряет. Это не FAIL, а остаток в очередь architect.

## К-05. Регресс — своя мера

Всё прогнано в чистом клоне OBJECT `<копия>/tmp/j/clean` по одной команде через `tmp/j/run_reg.sh`. Окружение: `nice -n 10`, `TMPDIR=<клон>/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`. `RED_113_FULL` не задан.
```
B-repo rc=0 seconds=47 last=CELLS 71 FAILURES 0
B-model rc=0 seconds=49 last=CELLS 71 FAILURES 0
B-stabs rc=0 seconds=97 last=STABS 35 ZHIVYH 0
B-catalog rc=0 seconds=0 last=pr-cache-independent
B-sintaksis rc=0 seconds=0 last=SYNTAX
B-design rc=0 seconds=11 last={… "documents_examined": 208, "narrowable": 95, "retained_full": 113, "all_since_full_counts": 1302392, "selected_range_counts": 810762, …}
check_context rc=0 seconds=2
provodka rc=0 seconds=0
gen_ci rc=0 seconds=1
parity rc=0 seconds=1 last=… matrix-ключей: 47 · анти-плацебо-запусков: 2 · расхождений: 0
weights rc=0 seconds=0 last=ok: веса по замеру: 182 ключей
ceilings rc=0 seconds=1 last=потолки в порядке
krasnye_083 rc=0 seconds=97 last=083-Г11-стабы: поймано=8 пропущено=0
red_113 rc=1 seconds=30 last=клеток: 28 · красных: 1
krasnye_087 rc=1 seconds=27 last=ИТОГ 087: клеток ok=109 КРАСНО=1; стаб-пак: поймано 31/31 (subject)
```
Пересчитал другой командой по сырым логам. `--repo .`: `^GREEN ` 71, `^RED ` 0, уникальных имён 71. `--model`: GREEN 71, RED 0. `--stabs`: строк `^STAB ` 35, все 35 с «CONTROL True NAMED_RED True HONEST_NEIGHBOR True». `--catalog`: `CELLS 71 STABS 35` и 71 имя. `_krasnye_083`: строка `083-батарея: ok=142 FAIL=0` и Г11-стабы «поймано=8 пропущено=0». 16 строк `  FAIL Г11-PR/…` — это подклетки поимки стабов, каждая под строкой «Г11-стаб/… пойман поимённо».

Предсуществующие красные, не вина 267:
- 113: «FAIL_КЛЕТКА: В: холодный клон: rc=1 (ожидался 0 — HEAD зелёный по CI)». Полный charter клона без живого origin красен (20 FAIL, см. К-02). Оркестратор замерил, что в чистом клоне вне станции клетка зелёная.
- 087: «КРАСНО: К10-исп три ключа без учётных путей: дерево без учётных путей не построено» (TMPDIR внутри дерева).

Обе красные совпадают с вызовом 1 и с main fd8200cfd (эталон Rev267a). Клетку В2 (`RED_113_FULL=1`) по заданию не запускал.

shellcheck 0.11.0 на изменённых скриптах (`tmp/j/sc_diff.sh`, `uniq -c` по тексту замечаний без строк). Против 99fe543df: check_charter.sh, run_ci_lane.sh, lib_incr.sh — «без изменений». Против main fd8200cfd новое только прежнее `SC2034 INCR_FOREIGN` в lib_incr.sh (вызов 1). Дельта новых замечаний не вносит.

## К-06. Советы

- С-1 (с вызова 1, **открыт**): fd 3 наследуется ключом (`run_ci_lane.sh:153,156`), замер `fds` выше.
- С-2 (с вызова 1, **закрыт**): таймер под `LC_ALL=C` (`:153,156`).
- С-3 (с вызова 1, **открыт**): литерал `check_charter` в `lib_incr.sh:191`.
- С-4 (**новый**): `LC_ALL=C` ставится всей команде ключа, а не только таймеру, в том числе тяжёлым `step` без таймера (ветвь `*)`, `timer=()`). Все шаги lane (`ci.yml:129,295`) теперь идут под C вместо унаследованной C.UTF-8. A/B вердикта (`tmp/j/locale_ab.sh`, rc и отсортированный вывод, LC_ALL=C.UTF-8 против C):
```
decisions SAME (rc 0/0)   nabludenia SAME (rc 0/0)   archdoor(187) SAME (rc 0/0)
ids SAME (rc 0/0)         protected SAME (rc 0/0, 168 строк)
charter (полный) SAME (rc 1/1, 929 строк)   charter --incr <предок fd8200cfd> SAME (rc 0/0, 260 строк)
zones --incr <предок fd8200cfd> SAME (rc 0/0, 68 строк)   contract_frozen SAME (rc 1/1, 722 строки; rc1 — клон без origin)
```
Расхождения на проверенных ключах нет, так что доказанного нарушения нет, это совет. Полный (без --incr) `check_zones.sh` под C.UTF-8 молчал больше 12 минут, и я его остановил (rc143). Вместо него zones взят в CI-форме `--incr`. Остальные ~170 шагов не прогонялись (NOT_RUN).
- С-5 (**новый**, 050): протокол индекса разбирают два парсера одного файла (`:1399-1419` и `:1660-1690`), и парсер сертификата мягче (LF снимается у любой записи пути). На конформном входе расхождения нет.
- С-6 (**новый**): на реальной истории проход с чужим кешем медленнее полного: 33.2–33.7 с против 25.8–26.0 с, `merge-base` 2636 против 1610. Скорость контракт не наблюдает.

## Остаточные риски adversary и НЕ ЗАЩИЩАЕТ

Прочитал `aee9d907c:verdicts/adversary/contracts-267-impl-v4.md` (Adv267e, accept на этом OBJECT).

ОСТАТОК: К-01 (НЕ ЗАЩИЩАЕТ п.1 «злонамеренный валидный кеш-предок, ловец reviewer») — не укусил. Ветвь кеша-предка дельтой не тронута, `lib_incr.sh` не менялся после 4d749cc20. Режим ancestor на реальной истории даёт rc0 и кеш=H (К-02).
ОСТАТОК: К-02 (НЕ ЗАЩИЩАЕТ п.2 «компрометация same-uid, Git/PATH/установки…, ловец reviewer») — укусил в пределах остатка, двумя путями.
- (а) `run_ci_lane.sh:153,156`: ключ пишет строку TERM в канал таймера через `/proc/$PPID/fd/2` и получает ложный `LEGKIJ_TIMEOUT` (проба `procforge`, К-03).
- (б) Adv267c/Adv267e: подменённый в PATH `git` с rc0 и усечённым потоком индекса даёт ложное сужение (`check_charter.sh:1347-1351,1399`).

Оба пути требуют входа того же uid или подмены установки. Модель угроз их явно исключает и называет ловцом reviewer. Защиты от них контракт не обещает, поэтому они не блокируют. Ловец назван и сработал: эта строка.
ОСТАТОК: К-05 (НЕ ЗАЩИЩАЕТ п.5 «неразумно большой допустимый операторский лимит; ловец reviewer») — не укусил. CI шов не задаёт: grep `CI_LEGKIJ_TIMEOUT_SECONDS` по ci.yml/registry пуст, действует default 120.

Строки НЕ ЗАЩИЩАЕТ 3, 4 и 6 адресованы следующему прогону, CI и orchestrator. Сюда же относится цена чужого кеша (С-6): реальная задержка джобы — живая мера 087.

## Строки норм

СВЕРКА-СТАНДАРТОВ: н/п. В AGENTS.md нет `ARCHITECTURE.md|CODING-STANDARDS`, docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md отсутствуют. Внутреннее соглашение дерева (Frontier и шапка 113: «одно перечисление — индекс 113») теперь соблюдено: `check_charter.sh:1347-1352`, второго перечисления нет. Совет С-5 касается дубля парсера, а не перечисления.
СВЕРКА-АРХИТЕКТУРЫ: н/п. В контракте «АРХИТЕКТУРА: н/п — станционные проверки истории». `tooling/checks/cli.js` в дереве нет, bindings.json и модель не тронуты. Писатели прежние: кеш incr пишет `incr_finish`, файл диагностики таймера — `mktemp`, удаляется на месте. Новых писателей и операций нет, долг не расширен.
ПРОВОДКА (038): guard=fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh. Это барьер именно этого предмета, подключён CI-шагом `check:incr-merge-base-267-family-selftest`. `check_provodka.sh . contracts/267-incr-okno-merge-base.md` → rc0. ПРОВОДКА-ЭНФОРСМЕНТ честна: меняются cache-ветвь и runner, норм ролей нет.
FAST-TRACK R-1012/R-1018: н/п (рисковый класс). Мобильный экран: н/п. Предмет-сверка 996: sourceCanon не объявлен.

Паразитная сложность (050), новые и раздутые артефакты дельты:
- Сертификат на общем индексе (`check_charter.sh:1347-1486`). (1) Свойство — Frontier: сертификат и «переиспользует индекс 113». (2) Состояние — ассоциативные массивы процесса (`__cert_doc_commits`, `__cert_in_b`, `__incr_base_ok`), снимаются `unset`. Наружу состояние видно через since в ok-строках. (3) Затрагивает 1 файл. (4) Интерфейс не вырос, работа — один обход плюс проверки достижимости. (5) Потребители — клетки foreign-*/cert-*. ESSENTIAL. Повтор грамматики протокола — С-5, совет без доказанного отсутствующего свойства.
- `__incr_since_le_base` (`:1491`). (1) Признак S≤B спрашивается один раз. (2) Читает `__incr_base_ok`. (3) Используется в двух местах вызова. ESSENTIAL как общий предикат oracle- и fast-ветвей.
- `lane_timer_expired` (`run_ci_lane.sh:161,180,191`). (1) Свойство И5 — истечение только по каналу таймера. (2) Флаг явный, локальный для итерации. ESSENTIAL.
- `LC_ALL=C` (`:153,156`). (1) Свидетельство таймера не должно зависеть от локали. Область шире свойства: локаль получает и ключ, и step без таймера. Это совет С-4.
- `git_fault.py` и `certificate_environment` (architect). (1) Инъекция rc127/128 в fail-closed ветви сертификата. (2) Журнал вызовов, контроль инъекции и соседа до субъекта. (5) Потребители — клетки cert-*. Логику production не повторяют. ESSENTIAL.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev267b` → rc0, полный вывод перед коммитом:
```text
reviewer	anthropic/claude-opus-5-5	allowed	Rev267b	d417e2a587ca3272dbf8455a8a0d200a33aff9e1
reviewer	anthropic/claude-opus-5-5	allowed	Rev267b	d417e2a587ca3272dbf8455a8a0d200a33aff9e1
```
С назначенной модели anthropic/claude-opus-5-5 не уходил.

## NOT_RUN

- `RED_113_FULL=1` (клетка В2) — запрещено заданием. Замер оркестратора: oracle 3600 с, rc124.
- `check_sdacha.sh --run`, check_spec_ready, `check_provodka --grammar`, check_threat_model, check_precision_gate — контракт frozen и дельтой не меняется.
- `--before-implementation` — историческая дверь автора.
- `fixtures/_krasnye_113.sh` отдельно — исполнена его батарея `fixtures/charter_fast_113/red_113.sh`.
- Живой GitHub CI и живой `pull_request` не проверял.
- Полный oracle на реальной истории не запускал: дольше 3600 с. Равенство на реальной истории дано против полного быстрого прохода (индекс 113), равенство с `--oracle` — на toy-мире.
- Locale A/B для остальных ~170 CI-шагов (С-4) не прогонял.

## Вывод

accept: доказанного нарушения frozen 267/1 на достижимом состоянии нет.

- **Б-01 закрыт.** Сертификат читает общий индекс 113, обход один. Land-merge M/D в S..B судится: на toy-мире foreign rc1, FAIL как у `--oracle`, кеш не продвинут. На реальной истории 20/20 FAIL, как у полного прохода.
- **Б-02 закрыт.** Собственный, вложенный и поддельный через stderr rc124 под непросроченным лимитом проходит без `LEGKIJ_TIMEOUT`. Истечение и эскалация дают строку. Мутация разграничения красит клетку О-2.

Регресс: 71/0, стабов 35 и ЖИВЫХ 0, catalog, sintaksis, design, context, provodka, gen_ci, parity, weights, ceilings, 083 — всё rc0. Красные 113 («В: холодный клон») и 087 (К10-исп) — предсуществующие. Открытые пункты `.review/2026-12-23-267.md` (status: ready) раздаёт оркестратор по норме 050: О-3 у architect, С-1, С-3, С-4, С-5, С-6 у implementer. Слияние они не блокируют как FAIL.
