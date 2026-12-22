FAIL
OBJECT=99fe543df1bbd7c6a038acfcdc6ab3df4a02bd32
СУД: repo=dev-harness; предмет=267; фаза=реализация (замороженный 267/1); роль=reviewer; вызов=1; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; сессия=Rev267a; SHA=99fe543df1bbd7c6a038acfcdc6ab3df4a02bd32; предыдущий=-

КЛАСС РИСКА: рисковый. Контракт: frozen/contracts/267/1, читал целиком: `git show 'frozen/contracts/267/1^{commit}:contracts/267-incr-okno-merge-base.md'`. Назначенный каталог `…/wt/t5b18587c4/m` стоит на aa2b55de0, поэтому `pre_judge.sh setup` в нём → rc1 `JUDGE_OBJECT_MISMATCH`. Я сделал собственную копию `…/wt/t5b18587c4/m/tmp/rev267-copy` (`git clone --local --no-hardlinks`, ветка `wip/267/reviewer` на OBJECT). Setup в ней → rc0 (`OBJECT=99fe543d…`, `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/267/reviewer`). sourceCanon не объявлен. Политика testFinding=residual. Push не делал. Предмет не правил: пробы — toy-миры и одноразовый клон main `tmp/j/main-fd8200cfd` внутри копии.

Находки (reslop): `.review/2026-12-22-267.md`, status: ready. **Два блока production — Б-01 и Б-02**, 2 остатка architect, 3 совета.

## К-01. Область правки, авторство, атомарность — соответствует

`git log --format='%h %an %s' fd8200cfd..99fe543df --name-only`:
- 4d749cc20 implementer — `scripts/lib_incr.sh`, `scripts/check_charter.sh`, `scripts/run_ci_lane.sh`. Всё в ЗОНЕ implementer.
- a02805b61 orchestrator — `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`, `.github/workflows/ci.yml`. Всё в ЗОНЕ orchestrator, добавлено по одной строке, прежние строки не правлены. `ci.yml` сгенерирован, `gen_ci_steps.sh --check` → rc0.
- 83391d826 implementer — `scripts/run_ci_lane.sh`.
- 99fe543df architect — `fixtures/ci_gen_083/red_ci_a_083.sh` и `fixtures/workshop_project/incr_merge_base_267/{SDACHA.md,cases.py,evidence.json,probe.py,reference.py}`. Всё в ЗОНЕ architect.

Посторонних путей нет. contracts/, roles/ и AGENTS.md не тронуты (`git diff --stat fd8200cfd 99fe543df -- contracts roles AGENTS.md` пуст), норма не менялась. Коммиты атомарны по ролям и ссылаются на 267. Изменение поведения 083 идёт на основании R-1224 по контракту.

## К-02 — Б-01 (БЛОК, implementer): сертификат Frontier теряет судимые M/D, и чужой кеш амнистирует нарушение

**Место на OBJECT:** `scripts/check_charter.sh:1342-1353`.
```bash
if [ "${INCR_FOREIGN:-0}" = "1" ]; then
  while IFS= read -r -d '' cert_f && IFS= read -r -d '' cert_since; do
    if g merge-base --is-ancestor "$cert_since" "$INCR_BASE" 2>/dev/null; then
      cert_rc=0
      cert_commits="$(g log --format=%H -s --no-renames --diff-filter=MD --diff-merges=first-parent "${cert_since}..${INCR_BASE}" -- ":(literal)$cert_f")" || cert_rc=$?
```
Сертификат — это новый `git log` с pathspec на каждую пару. При pathspec Git упрощает историю (TREESAME-simplification), и merge, чьё дерево по пути равно неинтересному родителю, в вывод не попадает. Полный суд (индекс 113 `:1509-1511` — `git log … HEAD` без pathspec, и `--oracle`) перечисляет все коммиты S..H и судит каждый против первого родителя. Типичный land-merge `--no-ff` заморозки (M^1 — предок S, M^2 = S, дерево M по пути = S) полный суд судит как `M` к первому родителю, а сертификат его не видит. Документ сужается до B, нарушение в S..B выпадает.

**Нарушено:**
- И1: «S подменяется B только при S≤B и сертификате Frontier».
- Frontier: «при S≤B и отсутствии судимых first-parent M/D f в S..B … иначе только этот документ сохраняет S..H». M — судимый first-parent M f в S..B.
- И3: «новая сторонняя ветвь равна полному суду: rc и множество FAIL».
- И4: красный не продвигает кеш. Здесь субъект ложно зелёный и пишет H, так что амнистия закрепляется.
- Frontier дословно: «Production переиспользует индекс 113, не делает новый log на каждую пару». Production делает ровно новый log на каждую пару.

**Воспроизведение 1 — toy-мир** (`tmp/j/repro_merge_cert.sh <tools> <scratch>`, настоящий Git и настоящий `check_charter.sh`). c0 (AGENTS/ROADMAP, тег ustav/1) → c1 (черновик plans/001-p.md) → ветка side: S (правка плана, тег frozen/plans/001/1). На main: `git merge --no-ff side` без строки разрешения (M) → B (other.txt). От B — кеш-линия C и HEAD-линия H.

OBJECT (`bash tmp/j/repro_merge_cert.sh "$PWD" "$PWD/tmp/j/w_merge"`):
```
M=43e314ab B=9b6846ca C=04958740 H=597b9a34; M^1 ancestor of S: yes
diff M^1 M: M plans/001-p.md
pathspec certificate log S..B (production form) — lines:
=== FULL oracle:
  FAIL уставной документ изменён без разрешения владельца: plans/001-p.md в 43e314ab — тело коммита обязано нести строку «РАЗРЕШИЛ-ВЛАДЕЛЕЦ: plans/001-p.md <причина>» в первой колонке
rc=1
=== FULL fast (no cache):
  FAIL уставной документ изменён без разрешения владельца: plans/001-p.md в 43e314ab — …
rc=1
=== FOREIGN cache C (not ancestor of H; merge-base B):
incr: check_charter судит 9b6846ca..597b9a34 (1 коммит)
  ok   AGENTS.md — уставной с 9b6846ca95fcdc00bfe5a721eaca410c72daeabe, коммитов в диапазоне 1, изменений без разрешения нет
  ok   ROADMAP.md — уставной с 9b6846ca95fcdc00bfe5a721eaca410c72daeabe, коммитов в диапазоне 1, изменений без разрешения нет
  ok   plans/001-p.md — уставной с 9b6846ca95fcdc00bfe5a721eaca410c72daeabe, коммитов в диапазоне 1, изменений без разрешения нет
rc=0
cache after foreign run: 597b9a34 (C=04958740 H=597b9a34)
```
Тот же скрипт против main fd8200cfd (`tmp/j/main-fd8200cfd`):
```
=== FULL oracle:  FAIL … plans/001-p.md в 8168e83a …  rc=1
=== FOREIGN cache C (not ancestor of H; merge-base B):
incr: check_charter полный прогон (база 95803bf5 не предок HEAD 10f442d9 — кеш сторонней линии)
  FAIL уставной документ изменён без разрешения владельца: plans/001-p.md в 8168e83a — …
rc=1
cache after foreign run: 95803bf5 (C=95803bf5 H=10f442d9)
```
Вход один и тот же. До 267 он давал rc1 и неизменный кеш, на OBJECT даёт rc0 и кеш=H. Это регресс защиты, а не только недоделанное сужение.

**Воспроизведение 2 — реальная история** (`tmp/j/measure.sh`; клон OBJECT; чужой кеш aa2b55de0 — tip main, не предок OBJECT, B=merge-base=fd8200cfd; предок-кеш fd8200cfd):
```
full1 rc=1 seconds=18.53 fails=20 marker=
ancestor1 rc=0 seconds=14.15 fails=0 marker=incr: check_charter судит fd8200cf..99fe543d (4 коммита)
foreign1 rc=1 seconds=29.02 fails=17 marker=incr: check_charter судит fd8200cf..99fe543d (4 коммита)
full2 rc=1 seconds=16.80 fails=20 marker=
ancestor2 rc=0 seconds=12.64 fails=0 marker=incr: check_charter судит fd8200cf..99fe543d (4 коммита)
foreign2 rc=1 seconds=28.04 fails=17 marker=incr: check_charter судит fd8200cf..99fe543d (4 коммита)
cert_git_log_calls=237 total_git_log_calls=916
< FAIL уставной документ изменён без разрешения владельца: contracts/180-verdict-sessii-profil.md в bce67961 — …
< FAIL уставной документ изменён без разрешения владельца: contracts/223-arch-ci-review.md в 1df7351b — …
< FAIL уставной документ изменён без разрешения владельца: contracts/237-krasnyj-main.md в 2d4ea8d4 — …
```
Все три — merge на first-parent линии B. Пример для 180:
```
bce67961 parents: bce67961… 7296ada60… ac7bedcfd…   (M^2 = S = frozen/contracts/180/1^{commit}; M^1 — предок S)
diff c^1 c: M contracts/180-verdict-sessii-profil.md
default log S..B (production form): <пусто>;  --full-history: <пусто>;  --first-parent: bce67961f
```
`cert_git_log_calls=237` включает 1 вызов носителя полномочия `:1297` (тот же шаблон), значит, сертификат сделал 236 вызовов. В режиме предок-кеша вызовов 0. Почему в клоне эти три merge красны и в полном проходе: публикационное освобождение 210 требует живого origin, поэтому здесь им не освобождены (rc1, «без разрешения»). Это делает вход красным, но расхождение full↔foreign от окружения не зависит: оба прохода идут в одном клоне. Toy-мир выше обходится без origin.

**Класс:** доказанный дефект production на конформном входе: полная история, ustav/frozen, кеш грамматики 083. Строки НЕ ЗАЩИЩАЕТ его не покрывают: кеш не предок, никакой компрометации нет, Git работает штатно. Это блок. Цена сделанного иной формой — сторонний проход медленнее прежнего полного (28–29 с против 17–18.5 с), то есть обещание «ограничить повторный суд» на реальной истории не выполнено. В батарее такой клетки нет — О-1.

## К-03 — Б-02 (БЛОК, implementer): собственный rc124 legkij-ключа выдаётся за истечение лимита

**Место на OBJECT:** `scripts/run_ci_lane.sh:172-173`.
```bash
  if [ "$rc" -eq 124 ] && [ "${LANE_KIND[$k]}" = "legkij" ]; then
    printf 'lane: LEGKIJ_TIMEOUT %s (%ss)\n' "$k" "$limit" >&2
```
Правка К-01 Adv267a (83391d826) развела канал таймера (`:119-120`) и связала с ним только нормализацию 137 (`:165`). Для 124 источник факта не проверяется. Любой собственный rc124 ключа под непросроченным лимитом, в том числе от вложенного GNU timeout, чей обычный исход — 124 по TERM, получает самостоятельную строку `LEGKIJ_TIMEOUT` с лимитом, который не истекал.

**Нарушено:** И5 — «Обычный ненулевой rc проксируется с прежним именем»; именованный таймаут — это строка истечения лимита. Тот же класс обязательства adversary назвал в К-01 («Сообщение LEGKIJ_TIMEOUT и rc124 означают истечение лимита именно данного ключа»), и процесс принял его блоком.

**Воспроизведение** (cwd `tmp/j/r124`, `registry/ci-steps.tsv` с TAB-полями `legkij nested124 1 timeout --verbose 0.2s sleep 4`, `legkij own124 1 exit 124`, `legkij real 1 sleep 8`, `legkij own137 1 exit 137`, `legkij later 1 echo LATER`; запуск `CI_LEGKIJ_TIMEOUT_SECONDS=<L> bash <копия>/scripts/run_ci_lane.sh <key> later`):
```
=== nested124 (limit 5)
+ timeout --verbose 0.2s sleep 4
timeout: sending signal TERM to command ‘sleep’
lane: LEGKIJ_TIMEOUT nested124 (5s)
замер: nested124 0
lane: отказ ключа nested124 (rc=124)
rc=124 elapsed=.217499646
=== own124 (limit 5)
+ exit 124
lane: LEGKIJ_TIMEOUT own124 (5s)
замер: own124 0
lane: отказ ключа own124 (rc=124)
rc=124 elapsed=.012277817
=== own137 (limit 5)
+ exit 137
замер: own137 0
lane: отказ ключа own137 (rc=137)
rc=137 elapsed=.012647276
=== real (limit 1)
+ sleep 8
timeout: sending signal TERM to command ‘bash’
lane: LEGKIJ_TIMEOUT real (1s)
замер: real 1
lane: отказ ключа real (rc=124)
rc=124
```
За 0.01–0.22 с объявлено истечение лимита 5 с. Поздний ключ не исполнен, и это верно: rc≠0. Ложна только строка LEGKIJ_TIMEOUT. В настоящем истечении есть строка таймера `timeout: sending signal TERM to command`, и пишет её только таймер в собственный канал. Значит, у факта уже есть источник, и более простая форма проходит те же строки приёмки. Достижимость — та же, что принята для К-01: legkij-запись реестра допускает команду с вложенным timeout. Сейчас в реестре legkij-ключей с вложенным timeout нет (`grep '\btimeout '` по check_charter/zones/ids/protected/contract_frozen пуст). Поэтому вред сегодня — ложная диагностика при будущем ключе и искажённый сигнал «по именованному rc124», которым НЕ ЗАЩИЩАЕТ поручает orchestrator проверять default 120. Клетки нет — О-2.

## К-04. Реализация против §Предмет и И1–И6 (прочее) — соответствует, кроме Б-01/Б-02

- **lib_incr (`:175-199`).** Направленность сохранена: сначала `--is-ancestor кеш HEAD`, затем `merge-base кеш HEAD`. Окно получает только `INCR_NAME=check_charter`. Нет общего предка (rc1) или объекта (rc128), а также zones/ids/protected → прежний маркер «полный прогон (… кеш сторонней линии)», INCR_MODE=full, сеяние на rc0. Повреждённый кеш → прежний rc1 (клетка corrupt-cache). Предок-кеш (ветвь (а)) не тронут. INCR_HEAD фиксируется до чтения истории, `incr_finish` пишет только его и только на rc0 (клетка cache-start-head). PR_ACTIVE=1: cache-ветвь не исполняется (`check_charter.sh:1155`, клетка pr-cache-independent).
- **check_charter.** Ранний выход 217 при INCR_FOREIGN=1 снят, B=H судится per-document (ahead-violation/ahead-clean). Сужение видно в ok-строке документа с настоящим since и счётчиком. В маркере окна настоящие B/H/N.
- **run_ci_lane.** Область R-1257: `^0*[1-9][0-9]*$`, снятие нулей строкой, >9 значащих → CONFIG. Пустая строка → CONFIG, нет переменной → 120. CONFIG проверяется до запуска ключа и с rc1. Лимит получает только kind=legkij. Оба пути (selftest без GITHUB_EVENT_NAME и обычный) под таймером. Эскалация 137 нормализуется только по строке из канала таймера (К-01 закрыт; мои пробы nested137 и fake-stderr совпали с Adv267b). CI_LEGKIJ_TIMEOUT_SECONDS в CI не задаётся: grep по `.github registry scripts package.json` вне runner пуст.
- **И6 (083).** Сравнил `git diff fd8200cfd 99fe543df -- fixtures/ci_gen_083/red_ci_a_083.sh`. И4-3/И4-4 для класса «линия» теперь требуют rc и множество FAIL как у полного `--oracle`, снятого до субъекта. Маркер B..H с настоящими SHA и N, per-document ROADMAP (на чистом мире и AGENTS). Сохранено имя нарушения c2. Новое требование — неизменный кеш на красном. Ветвь «объект» (нет общего предка или объекта) по-прежнему требует громкий полный прогон. Ожидания усилены, не ослаблены. d7/d8/d9 и s7 не тронуты: файлы 113 в диффе отсутствуют.
- **К-01 клетки и Н-39.** `lane-nested-timeout-137` и `lane-fake-escalation-stderr` наблюдают публичные rc и строки, ключи и лимиты разные (5/7), литералов реализации нет. Стабы — мутации эталонной модели architect (`reference.mutant`), связи заданы исполняемой LINKS (`normalize-by-command-stderr`: красные обе К-01 клетки, соседи timeout-kill/lane-status-137; `never-normalize-137`). Связь установлена по коду, не по прозе контракта.

## К-05. Сырой вывод — своя мера (`nice -n 10`, TMPDIR=<копия>/tmp/j, PYTHONDONTWRITEBYTECODE=1, VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck, по одной команде)

OBJECT, семья 267 (`B=fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh`):
```
bash $B --repo .        rc=0  CELLS 64 FAILURES 0   (43 с)
bash $B --model         rc=0  CELLS 64 FAILURES 0
bash $B --stabs         rc=0  STABS 30 ZHIVYH 0
bash $B --catalog       rc=0  CELLS 64 STABS 30
bash $B --sintaksis     rc=0  SYNTAX
bash $B --design        rc=0  documents_examined 208, narrowable 95, retained_full 113, 1302392 → 810762
bash fixtures/workshop_project/incr_merge_base_267/check_context.sh   rc=0
bash scripts/check_provodka.sh . contracts/267-incr-okno-merge-base.md rc=0
bash scripts/gen_ci_steps.sh --check   rc=0
bash scripts/verify_ci_parity.sh       rc=0  … расхождений: 0
bash scripts/check_ci_weights.sh       rc=0  ok: веса по замеру: 182 ключей
bash scripts/check_ceilings.sh         rc=0  потолки в порядке
```
Свой подсчёт, другой командой. `grep -c '^GREEN '` по сырому выводу `--repo .` = 64, прочих строк клеток 0, дублей имён 0. `--catalog` без строки CELLS даёт 64 имени. `python3 -c 'len(cases.CELLS), len(reference.LINKS)'` = 64, 30. Строки STAB `--stabs` пересчитаны отдельным прогоном: `tmp/j/stabs.sh` → rc=0, строк `^STAB ` 30, из них «CONTROL True NAMED_RED True HONEST_NEIGHBOR True» 30, `STABS 30 ZHIVYH 0`; `normalize-by-command-stderr … REDS ('lane-nested-timeout-137', 'lane-fake-escalation-stderr') GREENS ('timeout-kill', 'lane-status-137')`, `never-normalize-137 … REDS ('timeout-kill',) GREENS ('lane-status-137',)`.

Старые батареи — OBJECT против одноразового клона main fd8200cfd (`tmp/j/regress.sh`):
```
OBJECT fixtures/ci_gen_083/red_ci_a_083.sh rc=0 seconds=95 last=083-батарея: ok=142 FAIL=0 (до реализации части Г и И красны по умыслу)
OBJECT fixtures/_krasnye_113.sh rc=1 seconds=33 last=клеток: 28 · красных: 1
OBJECT fixtures/_krasnye_087.sh rc=1 seconds=29 last=ИТОГ 087: клеток ok=109 КРАСНО=1; стаб-пак: поймано 31/31 (subject)
MAIN fixtures/ci_gen_083/red_ci_a_083.sh rc=0 seconds=93 last=083-батарея: ok=142 FAIL=0 (до реализации части Г и И красны по умыслу)
MAIN fixtures/_krasnye_113.sh rc=1 seconds=31 last=клеток: 28 · красных: 1
MAIN fixtures/_krasnye_087.sh rc=1 seconds=29 last=ИТОГ 087: клеток ok=109 КРАСНО=1; стаб-пак: поймано 31/31 (subject)
```
Свой счёт: `grep -c '^  ok '` / `'^  FAIL '` по логам 083 даёт 142/0 на обоих деревьях. Множество имён ok-клеток OBJECT = main (`diff` пуст). Красные 113 и 087 совпадают с main: 113 «FAIL_КЛЕТКА: В: холодный клон: rc=1» (настоящий полный charter клона красен, 20 FAIL, см. К-02), 087 «КРАСНО: К10-исп три ключа без учётных путей» (TMPDIR внутри дерева). Это не вина 267.

shellcheck 0.11.0 на изменённых скриптах, OBJECT против main: единственное новое замечание — `SC2034 INCR_FOREIGN appears unused` в lib_incr.sh, того же класса, что предсуществующие INCR_BASE/INCR_MODE/INCR_RC. В check_charter.sh и run_ci_lane.sh наборы совпадают (SC2317/SC2295/SC2034, LANE_WEIGHT). Это не блок.

Батарея зелёная 64/64 при обоих блоках. Красное к Б-01/Б-02 предъявлено моими воспроизведениями (К-02, К-03), а не клетками семьи — см. О-1/О-2.

## К-06. Остатки и советы (`.review/2026-12-22-267.md`)

- О-1 (architect, residual): нет клетки land-merge в S..B, TREESAME к S, с чужим кешем. Форма мира — `tmp/j/repro_merge_cert.sh`.
- О-2 (architect, residual): нет клетки собственного/вложенного rc124 под непросроченным лимитом.
- С-1 (implementer): fd 3 (копия stderr раннера) не закрыт в ключе, `run_ci_lane.sh:149,152`. Замер `ls -l /proc/$$/fd` в ключе: `fd 3 -> pipe:[2476775392]`. Модель architect его закрывает.
- С-2 (implementer): нормализация эскалации зависит от английского текста `timeout --verbose` без `LC_ALL=C` (`:103,165`). Модель запускает timeout под `LC_ALL=C`. На станции переводов coreutils нет, поэтому сейчас недостижимо.
- С-3 (implementer): список потребителей окна зашит литералом `check_charter` в библиотеке (`lib_incr.sh:191`).

## Остаточные риски adversary и НЕ ЗАЩИЩАЕТ

Прочитал оба вердикта adversary. `verdicts/adversary/contracts-267-impl-v1.md` на origin/wip/267/adversary-v1 (dcec6ff76): FAIL К-01 на a02805b61. `verdicts/adversary/contracts-267-impl-v2.md` на origin/wip/267/adversary (79632ab9a): accept на OBJECT, остаток — подделка канала таймера через `/proc/$PPID/fd/2`. Этот остаток покрыт строкой НЕ ЗАЩИЩАЕТ «компрометация same-uid … ловец reviewer», и контракт защиты от него не обещает. Б-02 к этому остатку не относится: ни /proc, ни доступа к каналу таймера там нет, только собственный rc ключа. Б-01 тоже: Git штатный, кеш не предок.

ОСТАТОК: К-01 (НЕ ЗАЩИЩАЕТ п.1 «злонамеренный валидный кеш-предок, ловец reviewer») — не укусил: ветвь (а) lib_incr (предок-кеш) диффом не тронута.
ОСТАТОК: К-02 (НЕ ЗАЩИЩАЕТ п.2 «компрометация same-uid … ловец reviewer») — укусил в пределах остатка: `run_ci_lane.sh:120,149,152` — ключ может писать в канал таймера через `/proc/$PPID/fd/2` (Adv267b). Это принятый остаток, не блок.
ОСТАТОК: К-05 (НЕ ЗАЩИЩАЕТ п.5 «неразумно большой допустимый операторский лимит; ловец reviewer») — не укусил: CI шов не задаёт, действует default 120.
(Нумерация К-NN — позиция строки в списке НЕ ЗАЩИЩАЕТ. Строки 3, 4 и 6 адресованы следующему прогону/CI/orchestrator, а не reviewer.)

## Строки норм

СВЕРКА-СТАНДАРТОВ: н/п. В AGENTS.md нет `ARCHITECTURE.md|CODING-STANDARDS` (grep пуст), docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md отсутствуют. Расхождение с внутренним соглашением дерева есть: Frontier и шапка 113 предписывают одно перечисление (индекс 113), а `check_charter.sh:1347` вводит второе, pathspec-перечисление. Это и есть Б-01.
СВЕРКА-АРХИТЕКТУРЫ: н/п. В контракте «АРХИТЕКТУРА: н/п — станционные проверки истории». `tooling/checks/cli.js` в дереве нет, bindings.json и модель не тронуты. Новые писатели: временный файл диагностики таймера (`mktemp`, удаляется на месте) и кеш incr прежним писателем `incr_finish`. Долг не расширен, кроме Б-01.
ПРОВОДКА (038): guard=fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh — барьер именно этого предмета, подключён CI-шагом `check:incr-merge-base-267-family-selftest`. Шаг исполняет `--repo .`, `--model`, `--stabs`, `--catalog`, `--sintaksis`, `--design` и `check_context.sh`, как требует приёмка. `check_provodka.sh` полный → rc0. ПРОВОДКА-ЭНФОРСМЕНТ обоснована: изменение cache-ветви и runner, норм ролей нет.
FAST-TRACK R-1012/R-1018: н/п (рисковый класс). Мобильный экран: н/п. Предмет-сверка 996: sourceCanon не объявлен.

Паразитная сложность (050):
- Цикл сертификата и `__incr_full_doc` (`check_charter.sh:1342-1353`). (1) Свойство — сертификат Frontier. (2) Состояние — ассоциативный массив процесса, наружу видно через since в ok-строках. (3) Затрагивает 1 файл, но перечисление судимых M/D теперь живёт в двух местах (индекс 113 и pathspec-log). (4) Интерфейс не вырос, работа за ним — 236 `git log` на реальной истории. (5) Потребитель — клетки foreign-*. Свойство ESSENTIAL, форма ACCIDENTAL: фрагмент `:1347`, отсутствующее свойство — равенство полному суду (Б-01), более простая форма — индекс 113, который контракт и предписывает. Поглощено блоком Б-01.
- `INCR_FOREIGN` (lib_incr). (1) И1 — сигнал потребителю. (2) Явная переменная интерфейса, задокументирована в шапке. (3) 2 файла. (5) Потребитель — check_charter. ESSENTIAL. Литерал имени потребителя — С-3.
- `LANE_KIND` (run_ci_lane). (1) И5 «тяжёлый step не получает этот лимит». (2) Индекс в памяти. ESSENTIAL.
- Файл диагностики таймера и fd 3 (run_ci_lane). (1) И5: нормализация эскалации без подделки (К-01). (2) Временный файл, удаляется в том же шаге. (4) Один fd и один файл. ESSENTIAL. Незакрытый fd 3 в ключе — С-1.
- CI-шаг и строка замера (orchestrator). Строка приёмки «Дано CI». ESSENTIAL.
- `charter_foreign_snapshot`/`charter_foreign_matches` (083) и `link_cases` (probe.py). (1) И6 и многоклеточные связи стабов. Логику production не повторяют. ESSENTIAL.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev267a` → rc0, полный вывод перед коммитом:
```text
reviewer	anthropic/claude-opus-5-5	allowed	Rev267a	99fe543df1bbd7c6a038acfcdc6ab3df4a02bd32
reviewer	anthropic/claude-opus-5-5	allowed	Rev267a	99fe543df1bbd7c6a038acfcdc6ab3df4a02bd32
```
С назначенной модели anthropic/claude-opus-5-5 не уходил.

## NOT_RUN

Не запускал: `check_sdacha.sh --run`, check_spec_ready, `check_provodka --grammar`, check_threat_model, check_precision_gate — контракт frozen и в диффе не меняется. `--before-implementation` — историческая дверь автора. `_krasnye_083.sh` — не запускал отдельно, исполнена его батарея `fixtures/ci_gen_083/red_ci_a_083.sh`, как указано в задании. Живой GitHub CI и живой `pull_request` не проверял.

## Вывод

FAIL по двум блокам production.

- **Б-01.** Сертификат Frontier перечисляет судимые M/D новым pathspec-`git log` на пару, а не по индексу 113, как предписывает Frontier. Упрощение истории Git скрывает land-merge заморозки, судимый полным судом. С чужим кешем OBJECT даёт rc0 и пишет кеш=H там, где полный суд и прежний main дают rc1 (toy-мир). На реальной истории теряются 3 из 20 FAIL, а сторонний проход медленнее полного (28–29 с против 17–18.5 с). Нарушены И1/И3/И4.
- **Б-02.** Собственный или вложенный rc124 legkij-ключа под непросроченным лимитом получает ложную строку `lane: LEGKIJ_TIMEOUT`. Нарушен И5, обязательство того же класса, что К-01.

Остальное соответствует: область и авторство, 64/0, стабы 30/ZHIVYH 0, 083 142/0 с усиленными ожиданиями, 113/087 — предсуществующие красные, равные main, CI-шаг и parity. Повтор после исправления идёт по §246: адресная дельта плюс воспроизведения К-02 и К-03. Клетки О-1 и О-2 — у architect.
