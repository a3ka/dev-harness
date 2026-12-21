accept
OBJECT=8de8fcc89dce4bcbd601a1b501d0da5ca0023974
КЛАСС=рисковый

СУД: repo=dev-harness; предмет=263; фаза=реализация v1; роль=reviewer; вызов=1; сессия=Rev263a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=8de8fcc89dce4bcbd601a1b501d0da5ca0023974; предыдущий=нет; исключение=нет.

Копия: /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t4aff053f6/m, ветка wip/263/reviewer. Контракт сверялся по `frozen/contracts/263/1^{commit}` = 584267a3b. sourceCanon не объявлен. АРХИТЕКТУРА 188 н/п. Политика testFinding=residual. Push не делался. Найденное пишу только в этот вердикт: `.review/` — канал владельца, по заданию туда не пишу.

Итог: блокирующих находок нет. Остатков с ловцом reviewer три, ни один не укусил. Советов два (С-1, С-2), они не блокируют.

## 1. Область правки, identity, атомарность

```
$ git rev-parse HEAD
8de8fcc89dce4bcbd601a1b501d0da5ca0023974
$ git log --format='%h %an|%cn %s' 21b836d61..HEAD
8de8fcc89 implementer|implementer 263: исправление по FAIL Adv263a — К-09 сброс razl_pervykh на каждом вызове, К-10 … (rev-list --no-object-names, имена из log --raw -z)
40d3d6961 architect|architect 263: красные клетки и стабы по FAIL Adv263a (К-09 …, К-10 …) — клеток 43->83, стабов 14->23
a3108cf7d implementer|implementer 263: дверь 181 М1 — FAIL и accept одного файла (scripts/lib_karta_sdachi.sh) …
2a3a27cc8 orchestrator|orchestrator реестр: REPLACE строки 263 (replace_line, контракт 212)
584267a3b orchestrator|orchestrator носитель 263 v1: merge wip/263/critic (accept Crit263d) от main 21b836d61
ef96cc862 critic|critic …   48314c54e architect|architect …   8da5d210f architect|architect …   (фаза контракта, до freeze)
по коммитам реализации (git show --stat):
  a3108cf7d implementer  scripts/lib_karta_sdachi.sh | 59 +++-
  40d3d6961 architect    fixtures/workshop_project/dver_181_m1_263/{SDACHA.md,evidence-v2-f9k.txt,probe.py,reference.py,verify.py}
  8de8fcc89 implementer  scripts/lib_karta_sdachi.sh | 35 +++-
$ git diff --stat 2a3a27cc8 HEAD     → 6 файлов: 5 в fixtures/workshop_project/dver_181_m1_263/, scripts/lib_karta_sdachi.sh (+94/-18 суммарно)
$ git diff --stat 'frozen/contracts/263/1^{commit}' HEAD -- contracts/   → пусто (контракт не тронут после freeze)
$ git diff --stat 781fd8feb 2a3a27cc8 -- scripts/lib_karta_sdachi.sh scripts/check_sdacha.sh scripts/check_verdict_karta.sh scripts/karta_registry.py   → пусто (библиотека до реализации = pinned BASE)
носитель 98f3452e0 (orchestrator|orchestrator, родители 7ab7f1d9f 06eefe4bd):
$ git diff --stat 7ab7f1d9f 98f3452e0 -- .github registry
  .github/workflows/ci.yml | 14 +++++++-------   registry/ci-steps.tsv | 1 +   registry/ci-zamery.tsv | 1 +
```

- Каждый коммит реализации лежит в зоне своего автора. implementer менял только `scripts/lib_karta_sdachi.sh`. architect менял только `fixtures/workshop_project/dver_181_m1_263/`, это после freeze и по FAIL Adv263a. orchestrator в носителе менял ровно три пути своей зоны. Автор совпадает с коммиттером. Норма и контракт не тронуты (п. 6).
- Миграция старой клетки `remont_dverej_181/probe.py` (`map-other-first`: accept → reject) сделана коммитом architect 48314c54e. Это было до freeze, по §Существующее, с принятием critic. Строка CI-шага 181 в носителе не менялась: в `ci-steps.tsv` +1 строка, изменённых строк нет.
- Атомарность: в production два коммита implementer, оба со ссылкой на предмет. Второй адресно исправляет FAIL Adv263a. Это не связка нескольких задач.

## 2. Реализация против обязательств (чтение диффа `git diff 2a3a27cc8 HEAD -- scripts/lib_karta_sdachi.sh`)

- И1. Ключ (предмет, фаза, номер вызова) не изменён. Отказ при более чем двух blob, проверки %an, ровно одной самостоятельной OBJECT, `ka = kb` и `merge-base --is-ancestor` стоят на прежних местах. Новая ветка выполняется только после них (`lib_karta_sdachi.sh:430`) и может лишь отказать. Ослабить прежние проверки она не может.
- И2. Неравные первые строки разрешаются ровно `case 'FAIL|accept'|'accept|FAIL'`. Остальное, включая пустую строку, CR и `reject`, даёт прежний отказ `неоднозначный вызов N`. Нормализации нет. При равных первых строках `razl_pervykh=0`, и прежний путь М1 не меняется.
- И3. Пути — `blob_put[...]`, путь introducing-коммита. Если пути равны буквально, связь есть. Иначе запускается `git -c diff.renameLimit=0 diff --name-status -z --find-renames=50% <ранний> <поздний> --` без pathspec. Поля читаются NUL-разделёнными `read -d ''`, сравнение `[ = ]` литеральное. Совпасть должна запись `R*` с ровно этими источником и целью. Запись `C*` поглощается и связи не даёт. При сбое `git diff` (его rc не проверяется) `svyaz` остаётся 0, поэтому сбой даёт отказ (fail-closed). Adv263b это проверил (`diff_attack.py`, rc1/1). Обходов истории по-прежнему два: `log --raw -z` и `rev-list --objects --no-object-names`. Diff сравнивает два дерева.
- И4. Выбор позднего blob, К193_TEKST/К193_POSLED_FAIL и обе публичные двери не изменены. Клетки later-fail-*/prior-fail-* требуют полного вывода долга (см. §4).
- К-09 (Adv263a). `razl_pervykh=0` сбрасывается в начале каждой итерации `for nom` (:386). К-10: второй обход больше не печатает имена. Путь blob берётся из первого NUL-обхода: `blob_put`, при его отсутствии `blob_lyuboy` (:352). Коммиты и деревья без записи в этих картах отсекаются условием `[ -n "$f" ] || continue`.

## 3. Проверки не подогнаны под код

- Ожидания клеток — константы `probe.expected()`: rc, полный stdout, полный stderr. Сверх того сравниваются bytes, HEAD, show-ref и `.git/index` до и после (`probe.state`). Ничто не вычисляется прогоном эталона или production. `reference.py` — накладка architect на pinned BASE. Она старше production: 8da5d210f (2026-12-20) и 40d3d6961 появились раньше a3108cf7d и 8de8fcc89. Это production повторяет форму накладки, а не накладка копирует production. Накладка и production расходятся в одном месте: в накладке нет запасного `blob_lyuboy`, см. С-1.
- Клеток, зелёных на любом коде, нет. По моему счёту на OBJECT ожидаемых rc0 — 47, rc1 — 35. Библиотека BASE (`git show 2a3a27cc8:scripts/lib_karta_sdachi.sh` в клоне) даёт полный прогон `rc 1 CELLS 83 FAILURES 35`. Красные: same/rename/email/merged-copy обеими дверями, later-/prior-fail-*, все multi-call со сменой решения, все history-honest-* и hostile-ref-*. Код, отказывающий всегда, валит 47 зелёных ожиданий. Код, всегда пропускающий, валит 35 отказных.
- Стабы architect (23) мутируют накладку и связаны в коде `reference.LINKS` с именованным неверным результатом и честным соседом (Н-39). Свой прогон `--stabs` (§4): 23 строки `STAB … CONTROL True NAMED_RED True HONEST_NEIGHBOR True`, `ZHIVYH 0`.
- Собственные мутации production (не стабы architect), скрипт `tmp/mut263.py` и `tmp/mut263b.py`. Каждая мутация вносится в `scripts/lib_karta_sdachi.sh` OBJECT в клоне `git clone --local --no-hardlinks`, клетки запускаются штатно через `B --repo <клон> --case <клетка>`:

```
any-unequal-first-line ('FAIL|accept'|'accept|FAIL' → *)   unknown-karta RED rc0≠1; empty-sdacha RED; cr-karta RED; сосед same-karta GREEN   → KILLED
допускать только bloby-порядок 'FAIL|accept' (= временное accept→FAIL)   same-sdacha RED «неоднозначный вызов 1» вместо зелёного; later-fail-* GREEN   → KILLED (same-sdacha)
допускать только 'accept|FAIL' (= временное FAIL→accept)                later-fail-empty-sdacha RED, later-fail-closed-sdacha RED; same-sdacha GREEN   → KILLED
no-path-continuity (svyaz=1 перед проверкой)                            copy-karta RED rc0, copy-sdacha RED rc0; сосед rename-karta GREEN   → KILLED
copy-as-rename (R*|C* как rename)                                       copy-karta GREEN   → ЭКВИВАЛЕНТНЫЙ: без --find-copies Git записей C* не выдаёт
path-from-lyuboy (сравнивать blob_lyuboy вместо blob_put)               rename/copy/same GREEN   → ЭКВИВАЛЕНТНЫЙ на линейных мирах (первый путь blob = путь введения)
```

  Обе живые мутации эквивалентны поведению. Обе стоят на защитных ветвях, недостижимых конформным Git-миром: см. С-1 и С-2. Пропуском проверки это не является. Adv263b отдельно показал, что барьер ловит три мутации: `threshold`, `carry` и `lf`.

## 4. Сырой вывод контрольных прогонов (по одному, `nice -n 10`, TMPDIR=$PWD/tmp/j, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck; скрипт `tmp/run_controls.sh`)

```
8de8fcc89dce4bcbd601a1b501d0da5ca0023974        (HEAD до; porcelain пуст)
### repo rc=0 t=109s :: bash fixtures/workshop_project/dver_181_m1_263/red_dver_181_m1_263.sh --repo .
GREEN history-hostile-ref-lf-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, …}
CELLS 83 FAILURES 0
### model rc=0 t=106s :: … --model
CELLS 83 FAILURES 0
### stabs rc=0 t=140s :: … --stabs
STAB lf-object-lines-hostile-sdacha CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STABS 23 ZHIVYH 0
### catalog rc=0 t=0s :: … --catalog            (первая строка: CELLS 83 STABS 23)
### sintaksis rc=0 t=1s :: … --sintaksis
SYNTAX
### remont rc=0 t=51s :: bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --repo .
KLETKI 56 KRASNYH 0
### check_context rc=127 t=0s :: bash scripts/check_context.sh
bash: scripts/check_context.sh: No such file or directory
### fam_context rc=0 t=2s :: bash fixtures/workshop_project/dver_181_m1_263/check_context.sh
FROZEN_SOURCES 150 INTERSECTIONS 366
### legacy rc=0 t=52s :: … --model --case legacy-ci-181
GREEN legacy-ci-181 KLETKI 56 KRASNYH 0
CELLS 1 FAILURES 0
8de8fcc89dce4bcbd601a1b501d0da5ca0023974        (HEAD после; porcelain пуст)
```

`bash scripts/check_context.sh` из задания вернул rc127: такого файла в дереве нет. Контракт этой команды не называет. Его приёмка — `bash fixtures/workshop_project/dver_181_m1_263/check_context.sh`, и она даёт rc0 (fam_context). Это опечатка задания, а не дефект OBJECT.

Своя мера счёта (другой командой, по сырому логу, а не по итоговой строке):
```
grep -cE '^(GREEN|RED) ' repo.log            → 83;  GREEN 83, RED 0;  уникальных имён 83
grep -oE '"rc": [01]' repo.log | uniq -c       → 47 rc0, 35 rc1 (+1 legacy-ci-181 без JSON-поля)
grep -c '"unchanged": false' repo.log          → 0
grep -c '^STAB ' stabs.log                     → 23, все три поля True
catalog: строк имён 83
```
Числа совпадают с заявленными у architect (`CELLS 83`, `STABS 23`), у Adv263b и в CI.

Формы контракта на OBJECT:
```
check_spec_ready rc=0 :: OK
check_precision_gate rc=0 :: OK
check_threat_model rc=0 :: модель угроз: секция валидна (ЗАЩИЩАЕТ 3 буллет(ов), НЕ ЗАЩИЩАЕТ 4 буллет(ов))
check_ceilings rc=0 :: … потолки в порядке
```
`check_sdacha.sh . <контракт> --run`: NOT_RUN. Набор его дверей (Model, Stabs, Catalog, Syntax, Context, Spec, Precision, Grammar, Threat, Ceilings) я исполнил по отдельности выше, у всех rc0. Сам лист-раннер я не запускал.

## 5. ПРОВОДКА и CI носителя (PR #1838, head 98f3452e0)

```
$ (клон носителя на 98f3452e0) bash scripts/verify_ci_parity.sh
workflow-команд: 18 · скриптов в приёмке: 86 · объявленных исключений: 28 · matrix-ключей: 47 · анти-плацебо-запусков: 2 · расхождений: 0
verify_ci_parity rc=0
$ bash scripts/gen_ci_steps.sh --check           → rc=0
$ bash scripts/check_provodka.sh . contracts/263-… → rc=0 (полный, после подключения CI-строки)
$ bash scripts/check_provodka.sh --grammar . contracts/263-… → rc=0
$ gh pr view 1838 → headRefOid 98f3452e0163462dd9859a3316f0376739663182, OPEN
$ gh run list --branch wip/int-263/ci/orchestrator
completed success CI-проводка 263: шаг check:dver-181-m1-263-family-selftest ci … pull_request 50726341696 1h5m12s 2026-12-21T04:12:03Z
$ gh run view 50726341696 --json headSha,conclusion → 98f3452e0163462dd9859a3316f0376739663182 success
лог джобы ci (l5 …) 156530039818 (gh api …/actions/jobs/156530039818/logs):
3291: HEAD is now at 98f3452e0 CI-проводка 263: …
3315: ##[group]Run bash scripts/run_ci_lane.sh … check:dver-181-m1-263-family-selftest …
4849: CELLS 83 FAILURES 0
5058: STABS 23 ZHIVYH 0
5059: SYNTAX
5060: FROZEN_SOURCES 150 INTERSECTIONS 366
5080: замер: check:dver-181-m1-263-family-selftest 233
```
На точном head носителя есть положительное свидетельство исполнения шага: в логе джобы l5 идут клетки 263 и строка замера шага. Все 17 джоб run 50726341696 success, кроме `vorota` — skipped. Шаг 181 `check:remont-dverej-181-family-selftest` остаётся в lane l6. Джоба зелёная, команда шага не менялась.

Канал ПРОВОДКИ (038): guard = `fixtures/workshop_project/dver_181_m1_263/red_dver_181_m1_263.sh`. Это барьер именно этого предмета, он подключён шагом CI. ПРОВОДКА-ЭНФОРСМЕНТ обоснована честно: чинится энфорсмент М1 в библиотеке, поведенческой нормы роли нет. README и доки об М1 не пишут; поиск «неоднозначный вызов|первые строки» в docs/, roles/ и AGENTS.md устаревших описаний не нашёл.

## 6. Регресс на реальном каталоге critic (индекс до/после)

Скрипт `tmp/catalog_regress.sh`. Каталог, история и ROOT — копия на OBJECT. Одна дверь — `check_verdict_karta.sh` из клона на 2a3a27cc8 (библиотека BASE), другая — из OBJECT. Выборка — все живые в HEAD вердикты `verdicts/critic/*.md`, у пути которых больше одной редакции: на них и действует М1/263.

```
$ git log --format= --name-only --no-renames -- verdicts/critic | grep '\.md$' | sort | uniq -c | awk '$1>1' (живые в HEAD)
→ 223 вердикта в выборке
$ bash tmp/catalog_regress.sh   (для каждого: BASE-дверь и OBJECT-дверь; при неравенстве rc или полного вывода печатается «DIFF <путь>»)
… прогон снят мной (SIGTERM) через 1507 с, когда шёл вердикт 202 из 223 (contracts-234-v1.md);
  отдельные вызовы на длинных историях занимали 50–100 с
rc=143
строк «DIFF» за 201 полностью сравнённый вердикт: 0
$ git rev-parse HEAD → 8de8fcc89dce4bcbd601a1b501d0da5ca0023974 (до и после); git status --porcelain --untracked-files=no → пусто
```

У 201 вердикта реального каталога, на путях которых больше одной редакции, BASE и OBJECT дают одинаковые rc и побайтно одинаковый вывод. Регресса нет. Оставшиеся 22 вердикта (contracts-234-v1 и далее по сортировке) — NOT_RUN по времени, не по отказу инструмента. HEAD и индекс копии не изменились.

## 7. Остатки

- ОСТАТОК: НЕ ЗАЩИЩАЕТ «Git-нераспознаваемый rename и более двух редакций одного вызова — fail-closed, ловцы оператор/reviewer» — не укусил. Для этих входов в production нет обходного допуска. При `svyaz=0` и при трёх и более blob остаётся прежний отказ: клетки copy-*, three-* GREEN как отказ; мутация `no-path-continuity` убита copy-*. Порог 50% и renameLimit=0 стоят так, как задал контракт (`lib_karta_sdachi.sh:458-459`). Эвристического fallback нет.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ «содержательно ложное решение судьи / достаточность пробы» (ловцы critic/adversary/reviewer) — не укусил. Дельта не трогает смысла вердиктов, только допуск пары FAIL/accept при прежних provenance/OBJECT/ancestry.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ «подделка Git identity/истории same-uid» (изоляция/origin/review) — не укусил. Дельта не расширяет доверия к %an: точное равенство %an сохранено, мутация any-author в стабах убита.
- Остаток вне зоны implementer: `scripts/karta_registry.py:137-140` читает `git ls-tree -r HEAD` без `-z`. Не укусил. Своя проба `tmp/lstree_lf.py` на мире с LF/TAB-именами critic-файлов: git кавычит такие имена (`"…bad\\nname.md"`), строка остаётся одной физической строкой, а sha берётся из поля до TAB. Результат: `FOUND True` для LF, TAB и ASCII. Предикат «blob ещё в текущем дереве» верен, обязательств 263 этот код не касается.
- От Adv263b перешли NOT_RUN: сочетания нескольких introducing-путей одного blob, полный перебор фаз и предметов, пустой вызов. Я их не исполнял, это не повторный полный поиск. Остаются за adversary/оператором.

## 8. Советы (не блок)

- С-1 (050, ACCIDENTAL-кандидат без блока). `blob_lyuboy` (`lib_karta_sdachi.sh:216-220, 310-315, 352`) — запасное имя blob на случай, когда introducing-коммита нет. В конформном полном DAG при `log --root --full-history -m` каждый blob фазового пути имеет introducing-коммит на фазовом пути, поэтому ветвь недостижима. В эталоне её нет, клетки её не различают: мутация path-from-lyuboy эквивалентна. Более простая форма — эталонная `f="${blob_put[$blob]:-}"`, и она проходит те же строки приёмки (`--model` rc0). Отсутствующего свойства я не нашёл: запасная ветвь скорее сохраняет прежнее поведение 181 «blob индексируется», чем ослабляет его. Поэтому это совет: убрать или покрыть клеткой в следующем касании.
- С-2. Ветка `C[0-9]*) read cel` в разборе diff недостижима без `--find-copies`: мутация copy-as-rename эквивалентна. Она безвредна, разбор NUL-полей не ломается. Можно оставить как защиту формата.

## 9. Строки норм

СВЕРКА-СТАНДАРТОВ: н/п. AGENTS.md станции не объявляет документа архитектуры и стандарта кода: поиск `ARCHITECTURE.md|CODING-STANDARDS|стандарт кода` пуст. Bash-синтаксис и shellcheck проверены `--sintaksis` (validate_std) для накладки и раннера.
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт объявляет `АРХИТЕКТУРА: н/п — станционные Git-двери, продуктовая модель 188 не объявлена`. Ни bindings.json, ни модель в дельте не тронуты. Новых писателей и операций нет: библиотека осталась единственным местом решения, CLI и реестр не менялись. Долг не расширен.
Мобильный экран: н/п. FAST-TRACK: н/п (класс рисковый, быстрый маршрут не заявлен). sourceCanon: не объявлен.

Паразитная сложность (050), по артефактам дельты:
- Ветка И3 (`lib_karta_sdachi.sh:430-462`) с переменными `razl_pervykh`, `ranniy_*`, `pozdniy_*`, `zapis`, `istok`, `cel`, `svyaz`. (1) Свойство: И2/И3, допуск ровно пары FAIL/accept при непрерывности файла. (2) Состояние локально для одной итерации ключа, сброс явный (:386). Видимого побочного состояния нет. (3) Меняется вместе 1 файл. (4) Новых аргументов, env и кодов возврата нет, интерфейс библиотеки прежний. (5) Потребители — клетки same/rename/copy/cr/empty/unknown/later-fail/multi-call и стабы. Грамматика rename не повторяется: ищет сам Git. ESSENTIAL.
- `blob_put`. (1) И3: путь введения. (2) Локальная карта. (3)–(5) как выше. ESSENTIAL.
- `blob_lyuboy` — С-1 (ACCIDENTAL-кандидат без отсутствующего свойства, совет).
- `--no-object-names` и путь из первого обхода. (1) И1/И5, LF в имени. (2) Нового состояния нет. Число обходов то же. ESSENTIAL (К-10).
- Фикстуры 40d3d6961 (семья клеток multi-call/history, одним артефактом): (1) К-09/К-10 Adv263a; (5) потребитель — шаг CI `check:dver-181-m1-263-family-selftest`. ESSENTIAL. Отдельный этап `verify.py f9k` и `evidence-v2-f9k.txt` — запись доказательства architect. В CI его потребителя нет, это артефакт сдачи, а не барьер. Совет не ставлю: он лежит в зоне architect и в контрактных доказательствах.

## МОДЕЛЬНЫЙ СЛЕД

`bash scripts/models_actual.sh --tsv --bind --session Rev263a`, rc0:
```
reviewer	anthropic/claude-opus-5-5	allowed	Rev263a	8de8fcc89dce4bcbd601a1b501d0da5ca0023974
reviewer	anthropic/claude-opus-5-5	allowed	Rev263a	8de8fcc89dce4bcbd601a1b501d0da5ca0023974
```

## Вывод

accept на OBJECT 8de8fcc89dce4bcbd601a1b501d0da5ca0023974. Область правки чистая, у каждого коммита свой автор и своя зона. Production выполняет И1–И5: неравенство первых строк разрешено только для точной пары FAIL/accept, вторым барьером для него служит same-path либо Git-rename, остальные запреты прежние, К-09 и К-10 исправлены. Батарея различает поведение. BASE красная (35 из 83), OBJECT зелёная (0 из 83), stabs 23/23 убиты, мои мутации production убиты, эквивалентные разобраны. Шаг CI исполнен и зелёный на точном head носителя 98f3452e0. Старая семья 181 зелёная (56/56). На реальном каталоге critic BASE и OBJECT совпали у 201 вердикта из 223, расхождений 0, остальные 22 NOT_RUN. Своей мерой не исполнены сам check_sdacha --run и эти 22 вердикта.
