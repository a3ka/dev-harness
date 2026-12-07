accept
OBJECT=023eff3da73433d801b77cd767590b9ec00b7380
СУД: репо=dev-harness; предмет=085; фаза=реализация v3 (влита в main коммитом 234/E); роль=reviewer; вызов=1/2; модель-план=anthropic/claude-opus-5-5; сессия=Rev085; SHA=023eff3da73433d801b77cd767590b9ec00b7380; предыдущий=нет; исключение=нет
КЛАСС РИСКА: обычный (контракт 085 v3 — строка КЛАСС РИСКА; adversary не требуется)

# Вердикт reviewer — 085 v3 «единственное ENV-имя маркера ORCH_RESTART_MARKER в orch-loop/orch-peak», реализация

**accept.** Блокирующих находок нет. Вердикт привязан к OBJECT `023eff3d…` (tip main) и
к блобу контракта `f27d771f…` (= `frozen/contracts/085/3`, на HEAD тот же). На другой SHA
вердикт не переносится.

| Находка | Класс | Адресат | Суть |
|---|---|---|---|
| О-1 | ОСТАТОК (тест, production честен; judges.policy.testFinding=residual) | architect 234/085 | alias/fallback на `ORCH_MARK`, вставленный ПОСЛЕ канонической строки `MARK=`, не ловят ни батарея 085, ни клетка 234 `marker-loop`. Ловит только k5 074 до пересъёма пина (мутация M6) |
| С-1 | СОВЕТ | architect 085 | Режим `stancija` (А6) отказывает «нет живого цикла», хотя живой цикл на станции есть. Шаблон `bin/orch-loop` не совпадает с фактическим путём запуска, а с2 ждёт `run-*.scope`, тогда как цикл с 6799dc5b5 ставит `orch-session-*.scope`. Не дельта v3 |
| С-2 | СОВЕТ | консультант / оркестратор | Станция несёт прежние orch-loop `d998bf12…` и orch-peak `5f2a1f44…` с `ORCH_MARK`. `install.sh verify` даёт rc 1 по обоим. Это окно И-7/И-8 до установки консультантом (РАБОТА НЕ РАЗДАЁТСЯ) |
| С-3 | СОВЕТ (вне зоны 085) | implementer 080/234 | `fixtures/dver_bugfiks_080/red_dver_bugfiks_080.sh:86-88`: после замены в `unset` имя `ORCH_RESTART_MARKER` стоит дважды, а `ORCH_MARK` больше не снимается. Гигиены это не ломает, потому что субъект `ORCH_MARK` не читает. Косметика |
| Н-1 | наблюдение | — | `fixtures/workshop_project/oom_zamki_152/model/ops/server/user/orch-loop:17` и `oom_zamki_152/probe.py:409` по-прежнему несут `ORCH_MARK`. Это мир 152, вне зоны 085 и вне активных вызывающих 085 |

## 1. Область правки и предмет против frozen 085/3

Реализация v3 — это коммит `4049723533017e014730c82ee2ac57c15c884e8c`, автор `implementer`,
2026-11-30, «234/E: маркер перезапуска — единственное имя ORCH_RESTART_MARKER». Он предок
OBJECT (`git merge-base --is-ancestor 404972353 HEAD` → 0). Ветка 234 ответвилась раньше тега,
поэтому сам тег 085/3 предком 404972353 не является (rc 1). Однако блоб контракта на OBJECT
равен тегу: `git rev-parse frozen/contracts/085/3:contracts/085-cikl-perezapuska-repo.md
HEAD:…` → оба `f27d771f…`. `git diff --stat frozen/contracts/085/3 HEAD --
contracts/085-… fixtures/ops_server/cikl_085/` пуст.

Файлы 404972353 (16). Каждый из них есть в `ЗОНА implementer` frozen 234/2 (сверено
`tr ' ' '\n'` по строке зоны):
- предмет 085: `ops/server/user/orch-loop` (1 строка), `ops/server/root/orch-peak`
  (2 строки: присваивание и комментарий), `ops/server/README.md` (+4 строки). Все три лежат и в
  ЗОНА implementer 085. ПЕРЕСЕЧЕНИЕ 234/2 строк 140-152 разрешает их как «085 только перенос
  источника данных 234»;
- батареи: `fixtures/ops_server/red_cikl_perezapuska_085.sh` (ПЕРЕСЕЧЕНИЕ 234/2:123-125:
  074/085/997), `fixtures/ops_server/red_server_obvjazka_074.sh` (:126-127: 074/085),
  `fixtures/dver_bugfiks_080/` (:117), `fixtures/ops_server/orch_loop_997/` (:121-122),
  `fixtures/ops_granica/` (:119-120), `fixtures/fix_090_orch_peak_home/` (:118).

Расхождение с буквой 085 И-7: пины 074 переснял implementer 234, а не architect 085. Санкция
есть: ЗОНА implementer 234/2 содержит `fixtures/ops_server/red_server_obvjazka_074.sh`,
ПЕРЕСЕЧЕНИЕ :127 — 085, а 085 v3 И-2 разрешает «перепины 074 — только PIN['user/orch-loop'] и
PIN['root/orch-peak']». Поэтому это не нарушение.

Позднейшие правки тех же файлов до OBJECT (`git log 404972353..HEAD`): `023e58f40` от owner
(ROLE_CEILING 81920→90112, 237) и `440f8fcd0`/`3480e90f7`/`da40a7f8b` (README, табло 175/234).
К маркеру они не относятся: `git diff 404972353 HEAD -- red_server_obvjazka_074.sh` меняет
только `ROLE_CEILING`.

Остатки прежнего имени:
```
$ grep -n 'ORCH_MARK' ops/server/user/orch-loop ops/server/root/orch-peak ops/server/README.md | grep -v ORCH_RESTART_MARKER
ops/server/README.md:464:  имя `ORCH_MARK` в production не читается и на выбор пути не влияет.
$ grep -n 'ORCH_RESTART_MARKER\|orch-restart' ops/server/user/orch-loop ops/server/root/orch-peak
ops/server/user/orch-loop:17:MARK="${ORCH_RESTART_MARKER:-/tmp/dev-harness-verify/orch-restart}"
ops/server/root/orch-peak:44:MARK="${ORCH_RESTART_MARKER:-/tmp/dev-harness-verify/orch-restart}"
$ git grep -nw ORCH_MARK -- scripts/ ops/ .omp/ | grep -v ORCH_RESTART  → только README:464 (утверждение, что имя не читается)
scripts/orch_restart.sh:56: MARKER="${ORCH_RESTART_MARKER:-/tmp/dev-harness-verify/orch-restart}"
```
Одно имя у двери, цикла и сторожа. В orch-loop и orch-peak `ORCH_MARK` нет ни в одном виде.
README:464 только описывает, что прежнее имя не читается.

- **И-2 (default путь не менялся):** `/tmp/dev-harness-verify/orch-restart` в обоих файлах
  совпадает со строками 12/22 снимков `stancija.orch-loop`/`slijanie.orch-peak` с точностью до
  ENV-имени. Мутация M2 (сменить default) делает р2 красной.
- **Снимки и их пины неизменны:** sha256 пяти файлов `cikl_085/` (`5fabbf95…`, `b3e354cd…`,
  `74c3b631…`, `fad71b15…`, `8380d01f…`) == `PIN` батареи :244-248. Снимки по-прежнему несут
  `ORCH_MARK` дословно (`grep` → 7 вхождений в 5 снимках), как требуют И-1/И-2 v3.
- **И-7 (перепин):** `PIN['user/orch-loop']=b0654be2…` и `PIN['root/orch-peak']=c68d2a62…`
  (`red_server_obvjazka_074.sh:178-179`) == `sha256sum` текущих файлов (сверено отдельно:
  `b0654be2151e…ef47`, `c68d2a62cd39…94d2`). Остальные 9 пинов == sha256 юнитов. `SNAP` (снимок
  станции) не тронут.
- **FD-свидетель, singleton lock, GRACE/таймауты** не тронуты: дифф orch-loop занимает одну
  строку `MARK=`. Probe 997 даёт `mismatches=0` по 34 случаям × 2 identity и 85 наблюдениям мутантов.

## 2. Приёмка на OBJECT — сырой вывод (своя копия `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev085` @ 023eff3da)

```
$ bash fixtures/ops_server/red_cikl_perezapuska_085.sh fast
085: orch-loop b0654be2, orch-peak c68d2a62; режим fast
  зелено: р0 … л1 … п1 … м1 …
итог 085 fast: красных=0                                   RC=0 (9.3 с)
$ bash fixtures/ops_server/red_cikl_perezapuska_085.sh
итог 085: красных=0, стабы=46/46, диффпроба=33/33          RC=0 (58.8 с)
  зелено: м5 — живая сессия 63432 в run-rff5d8ebe….scope, memory.max 67108864; 256 МиБ → OOM, строка И-5б, вторая сессия, rc 0
  зелено: т1 — MSG: 5/5 обязательных ссылок, «Следующая сессия»/$/` нет, 527 байт, == MSG снимка станции
$ FIXSIM=1 bash fixtures/ops_server/red_cikl_perezapuska_085.sh
085: orch-loop 77db96b1, orch-peak 807c9151 (честная симуляция из снимков)
итог 085: красных=0, стабы=46/46, диффпроба=33/33          RC=0 (40.9 с)
$ bash fixtures/_krasnye_074.sh
  станция: 9/9 побайтно совпали (живая сверка)
итог 074: красных клеток=0 стабы=8/8                       RC=0 (6.8 с)
$ bash fixtures/ops_server/orch_loop_997/probe.sh
997 observed=34 mismatches=0 … 997 observed=85 mismatches=0 RC=0 (87.6 с)
$ env GIT_CONFIG_GLOBAL=<копия>/tmp/j/empty.gitconfig bash fixtures/_krasnye_080.sh
итог 080-батареи: предъявлений стабы 9/9 + дифф 9/9 + честные 31/31   RC=0 (22.0 с)
$ bash fixtures/ops_server/red_cikl_perezapuska_085.sh stancija
ОТКАЗ: нет живого цикла: bin/orch-loop пользователя harness с прямым потомком «omp --profile» не найден
RC=2
```

Тот же счёт другой мерой, по сохранённым логам (artifact полного прогона и FIXSIM), без
доверия строке «итог»: `grep -cE '^  (зелено|КРАСНО|пропуск с пометкой):'` → 35 клеток,
`^  КРАСНО` → 0, `^  стаб s[0-9]+ пойман` → 46, уникальных id стабов → 46, различных
«(вход X)» → 33. Совпадает с 46/46 и 33/33.

**А4, пара (своим одноразовым клоном).** Клон `ssh://…/dev-harness.git` @ 023eff3da, где
`ops/server/root/orch-peak` = `cikl_085/stancija.orch-peak` с канонической заменой
`ORCH_MARK→ORCH_RESTART_MARKER` (единственная разрешённая v3 замена для исполняемых копий;
без неё снимок читал бы живой путь маркера станции). sha256 копии `b268bdcf…`.
```
$ env GIT_CONFIG_GLOBAL=… bash fixtures/_krasnye_080.sh <клон>
клетка в3 … клетка г6 … клетка г7 … клетка г8 … клетка г9-первый … клетка г9-второй … клетка в1 … клетка г1 … клетка г2 …
честная часть: 23/31 зелёная                                RC=1
```
Красны РОВНО в1, в3, г1, г2, г6, г7, г8, г9 (г9 печатается двумя подстроками одной клетки),
«честные=23/31». Это совпадает с А4.

**А6 / режим `stancija` — правдив ли отказ (правило 7 AGENTS.md).** Живьём, только чтением
(`/bin/ps`, `/proc`):
- цикл есть: pid 6599 `bash /home/harness/dev-harness/ops/server/user/orch-loop` (запущен
  2026-12-05 11:13:49 из tmux root → `su -P - harness`), его прямой потомок — omp 7344
  `omp --profile dev …`, cgroup `…/user@1004.service/app.slice/orch-session-6599-1.scope`,
  `memory.max` 34359738368;
- `pgrep -u harness -f 'bin/orch-loop'` → rc 1: установленного `~/.local/bin/orch-loop` в
  процессах нет. Цикл исполняется прямо из чекаута (sha256 файла чекаута `b0654be2…` == репо);
- orch-memcap: трёх путей нет, `orch-memcap.timer`/`.service` — LoadState=not-found,
  ActiveState=inactive (то есть с1 была бы зелёной).

Итог такой. Хвост диагноза («bin/orch-loop … не найден») правдив. Заголовок «нет живого
цикла» неточен: живой цикл с прямым потомком omp есть, он запущен не по установленному
пути. Будь он найден, с2 всё равно была бы красной по имени scope (`orch-session-*.scope`
против ожидаемого `run-*.scope`, `red_cikl_perezapuska_085.sh:215`), хотя memory.max верен.
Обе неточности появились до дельты v3. Режим `stancija` в 404972353 не правлен, его
наблюдаемость по контракту — «прогон консультанта после установки» (§Остаточный риск). Это
С-1 (совет architect), не БЛОК реализации v3. А6 целиком сейчас недостижима ещё и потому,
что станция не переустановлена:
```
$ OPS_SERVER_BIN_DST=/home/harness/.local/bin bash ops/server/install.sh verify   (только чтение)
ОТКАЗ: расхождение /home/harness/.local/bin/orch-loop
ОТКАЗ: расхождение /usr/local/sbin/orch-peak
RC=1
$ sha256sum /home/harness/.local/bin/orch-loop /usr/local/sbin/orch-peak → d998bf12… 5f2a1f44… (оба с ORCH_MARK, строка 17/44)
```
Это С-2 (окно до установки консультантом). k5b 074 зелёная, потому что судит станцию по
`SNAP` (`d998bf12…`/`5f2a1f44…`), а не по пинам репо. Так задумано 074.

## 3. Не подогнаны ли проверки под код

`git diff frozen/contracts/085/3 HEAD -- fixtures/ops_server fixtures/dver_bugfiks_080 fixtures/_krasnye_074.sh`
затрагивает 6 файлов. Ни одно ожидание не ослаблено:
- `red_cikl_perezapuska_085.sh` (+7/−3, автор implementer 234 в 404972353). (а) Окружение вызова:
  `ORCH_MARK=` → `ORCH_RESTART_MARKER=` в loop_run/м5/peak_run (:725, :987, :1062). (б) Две
  строки :267-268 переписывают ОЖИДАЕМЫЕ строки `SNAP_LOOP`/`SNAP_MERGE` заменой
  `ORCH_MARK→ORCH_RESTART_MARKER`. (в) `rd()` :297 делает ту же замену в исполняемых копиях
  (FIXSIM, стабы `snap:`). Клетки, стабы (46), диффпроба (33), пины снимков и литералы не
  менялись. Это ровно форма, которую v3 И-1/И-2 разрешают: «каноническая замена ENV-имени в
  ожидаемых строках и исполняемых копиях, исходные снимки и пины неизменны».
- Оракул производный: ожидаемая строка берётся из снимка в памяти батареи после сверки пина.
  Литерала `ORCH_RESTART_MARKER` в оракуле р1/р2 нет, он появляется только как имя ENV в
  окружении вызова. Мутация M5 (снять замену :267-268) на честном субъекте даёт красные р1, р2 и
  диффпробу 31/33. Значит, замена несущая, а не холостая. Мутация M2 показывает, что сверка
  построчная и точная.
- `red_server_obvjazka_074.sh` (2 значения PIN + `ROLE_CEILING` от owner 237): и клетки, и
  стабы те же, 8/8.
- `red_dver_bugfiks_080.sh`, `orch_loop_997/{probe.py,backend.py,model.sh}`: тут только
  переименование ENV в окружении миров. Счёт 080 (31 честная, 9 стабов, 9 дифф) и 997 (34
  случая, мутанты caught=1) прежний. Пара А4 краснеет как прежде.

Вердикт на правку батарей: это та же пачка 234/E (ПЕРЕСЕЧЕНИЯ 234/2:117-127), судимая
судьями 234 (`verdicts/review/` merge `ea9f1e712` «234: merge вердикт судьи
(wip/234/reviewer-c)»). Ослабления я не нашёл.

## 4. Мутации (одноразовый клон `<копия>/tmp/j/mut-rev085-a` из ssh://git@github.com/a3ka/dev-harness.git @ 023eff3da; после каждой — `git checkout -- .`, клон чист)

Мутанты, читающие не то ENV-имя, получают default в скратче копии
(`<копия>/tmp/j/safe-mark/…`). Иначе мир батареи читал бы живой маркер станции
`/tmp/dev-harness-verify/orch-restart`: живой цикл 6599 подхватил бы его и перезапустил бы
ведущую сессию. После прогонов `ls /tmp/dev-harness-verify/orch-restart*` → нет файла.

| Мутация | Краснеет | НЕ краснеет |
|---|---|---|
| M1 orch-loop: `${ORCH_RESTART_MARKER:-…}` → `${ORCH_MARK:-<скратч>}` | 085 rc 1, красных=9: **р2** («пропала строка снимка 12: MARK="${ORCH_RESTART_MARKER:-/tmp/dev-harness-verify/orch-restart}"»), л1, л2, л3, л7, л8, л9, л10, м5 | р0, р1, л4, л5, л6, п1-п12, м1-м4, м6, т1; стабы 46/46, диффпроба 33/33 |
| M2 orch-loop: default → `/tmp/dev-harness-verify/orch-restart-m2` (имя каноническое) | 085 rc 1, красных=1: **р2** (та же строка 12) | все поведенческие клетки: миры задают путь явно, default в них не используется |
| M3 orch-peak: имя разошлось с циклом, `${ORCH_PEAK_MARKER:-<скратч>}` | 085 rc 1, красных=4: **р1** («пропала строка снимка 22»), п2, п6, п9 | р2, л*, м*, т1, п1/п3/п4/п5/п7/п8/п10/п11/п12 (маркер не ставят) |
| M4 orch-loop: + строка-комментарий (дрейф байтов) | 074 rc 1: «k5: ops/server/user/orch-loop разошёлся с фиксированным пином репо», красных клеток=7 (k1, k5, диффпробы, s8) | 085 на M4 не гонял: вставки допустимы по построению р2, см. M6 |
| M5 батарея: снять замену :267-268 (субъект честный) | 085 rc 1: р1, р2, диффпроба р1/р2 → 31/33 | остальные клетки, стабы 46/46 |
| M6 orch-loop: + `[ -n "${ORCH_MARK:-}" ] && MARK="$ORCH_MARK"` после канонической строки (alias, запрещён 234 И-5) | 074 rc 1 (k5, дрейф пина) | **085 rc 0** (красных=0, 46/46, 33/33); **клетка 234 `marker-loop` rc 0** («OK marker-loop») → О-1 |

## 5. Судейская цепочка (выборочно)

`verdicts/review/contracts-085-impl-v1.md` (v2, Rev085, OBJECT b6a3e877, accept). Я выборочно
перепроверил его утверждения своими прогонами на текущем OBJECT:
- «стабы 46/46, диффпроба 33/33» — подтверждено, счёт другой мерой выше;
- С-2 того вердикта («станция несёт MSG v1, остаток — install.sh user»): сейчас станция несёт
  `d998bf12…` == `SNAP['user/orch-loop']` == пин tip 186. Консультант, значит, установил
  версию после v2, и окно повторяется для v3 (С-2 здесь);
- «080 без GIT_CONFIG_GLOBAL — 8/9 (s1)». Я гонял только честную форму с пустым
  GIT_CONFIG_GLOBAL, получил 9/9. Ложное 8/9 не перепроверял (известная среда, Н-899).

`contracts-085-postdone-fix-v3.md` (PR#98, ACCEPT) к v3 не относится, его не повторял.

## ОСТАТОК (контракт 192; НЕ ЗАЩИЩАЕТ с ловцом reviewer)

- ОСТАТОК: «полноту README сверх чек-строк k6 — ловец ревьюер» (И-9/А7) — не укусил. Дельта v3
  в README (`ops/server/README.md:461-465`) называет единственное имя `ORCH_RESTART_MARKER`
  у двери, цикла и сторожа, неизменный путь `/tmp/dev-harness-verify/orch-restart` и то, что
  `ORCH_MARK` не читается. Других мест README, перечисляющих ENV цикла с прежним именем, нет
  (`grep ORCH_MARK` → только :464). k6 зелёная (074 rc 0).
- О-1 (testFinding=residual, в очередь architect 234/085): свойство 234 И-5 «параллельно
  заданный ORCH_MARK не влияет на выбранный путь» механически держится только на строке
  `MARK=`. Клетка 234 `marker-loop` (`vynos_znachenij_234/probe.py:400-401`) исполняет префикс
  файла ДО строки `MARK=` включительно, а р2 085 допускает вставки. Alias после строки (M6)
  проходит обе батареи. Production честен: alias в файлах нет (§1).

## ПРОВОДКА (038)

guard = `fixtures/ops_server/red_cikl_perezapuska_085.sh`. Это барьер именно 085 (р0-р2, л, п,
м, т1). В CI он подключён ключом `check:cikl-perezapuska-085-family-selftest`
(registry/ci-steps.tsv по контракту). 404972353 провода не менял. Живой CI не предмет этого суда.

## Паразитная сложность (050)

Новые/раздутые артефакты диффа 404972353 в зоне 085:
- **Замена имени в оракуле батареи (:264-268, :295-297).** (1) Свойство — v3 И-1/И-2: «каноническая
  замена в ожидаемых строках и исполняемых копиях при неизменных снимках». (2) Состояния нет,
  это чистое преобразование в памяти, видно в коде. (3) При следующей смене имени меняются 2
  места в одном файле, число не выросло. (4) Интерфейс (аргументы, rc, env) не менялся. (5)
  Потребитель — клетки р1/р2/стабы и шаг CI. Повтора чужой логики нет (234 build.py делает свою
  замену в своём мире). Простая форма «переписать снимки» запрещена контрактом (пины
  неизменны). ESSENTIAL.
- **README +4 строки.** (1) И-9 (описание поведения). (2)-(4) неприменимы, документ. (5)
  Потребитель — k6/ревьюер. ESSENTIAL.
- **Комментарий к перепину 074 (:175-177).** (1) И-7, явный коммит пересъёма. Состояния нет.
  ESSENTIAL.
ACCIDENTAL-находок нет.

СВЕРКА-СТАНДАРТОВ: `AGENTS.md` dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (`grep -n 'ARCHITECTURE\|CODING-STANDARDS' AGENTS.md` → пусто) — неприменимо.

СВЕРКА-АРХИТЕКТУРЫ: размещение — правка внутри существующих файлов `ops/server/` и батарей, новых файлов нет; зависимостей не добавлено; писатели маркера прежние (дверь `scripts/orch_restart.sh`, сторож `orch-peak ctx`/простой), читатель — цикл; операций не добавлено; `bindings.json` в дереве нет (только toy-мир 315), не затронут; долг не расширен (alias/fallback не введён); уровень diff модели — L1 (имя ENV, контракт v3 со словом владельца R-0281), L2/L3 нет.

## НЕпроверено

- Живой GitHub/CI на OBJECT (не предмет задания).
- `install.sh user|root` на станции и А6 «после установки» (работа консультанта). Режим
  `stancija` даёт rc 2, оценка в §2.
- 085 на мутанте M4 (вставка комментария). Вывод «085 зелёная» опирается на построение р2 и
  на M6, а не на отдельный прогон.
- Полный прогон батареи 234 (`red_vynos_znachenij_234.sh` без `--cell`) и `--stabs`. Гонял
  только `--cell marker-loop` на M6.
- Ложное 8/9 батареи 080 без пустого GIT_CONFIG_GLOBAL (среда, Н-899).
- `fixtures/_krasnye_090.sh` (Н-219, не предмет).
- [INFERENCE] Живой orch-peak станции (`LOOP_PAT` по умолчанию `bin/orch-loop`, в
  `/etc/dev-harness/ops.env` его нет) не видит цикл, запущенный из чекаута, через `loop_pids`.
  Не измерялось. Это 090/консультант, не 085 v3.
