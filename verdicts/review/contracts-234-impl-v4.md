accept
OBJECT=3a44101a31d99d712a0462337f95cf0ec666293b
СУД: репо=dev-harness; предмет=234; фаза=impl-v4; роль=reviewer; вызов=повтор по m3352 (a) (дельта короткого имени); модель-план=anthropic/claude-opus-5-5 (config/agent_models.json: roles.reviewer=audit → tiers.audit.model=@opus → models.opus; фолбек @gpt-sol); сессия=Reviewer234h; предыдущий=scoped accept 3229c1bb4 (verdicts/review/contracts-234-impl-v3.md, OBJECT 05723f926); класс риска=рисковый

# Вердикт reviewer 234, impl-v4, повтор по m3352 (a), OBJECT 3a44101a3

Итог: **accept** в области дельты короткого профильного имени.

- Строка-факт печатает короткое имя repo: часть после последнего `/`.
- Имя берётся из профиля, литерала в коде нет.
- Frozen 175/2 п.4 выполняется дословно на живой станции.
- Клетка architect'а и три ловушки красны каждая при своей мутации. Я перепрогнал их по одной и добавил три своих мутации.
- Регрессы зелёные.
- Б-1..Б-3 дельтой не тронуты.
- Батарея 175 красна только из-за развилки Б-4: оракул BACK_LINE и `back.sessions: []` в профиле мира. Это вне области, записано фактом.

Блокирующих находок нет. Советы — в конце.

## Среда суда

Копия судьи: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/tcd051d69f/m`. Ветка — `wip/234/reviewer`.

```
git remote -v → пусто; git remote add origin ssh://git@github.com/a3ka/dev-harness.git
git fetch origin wip/234/reviewer wip/234/implementer wip/234/adversary archive/234/reviewer-v2-fail main --tags --force   rc 0
origin/wip/234/reviewer = origin/wip/234/implementer = 3a44101a31d99d712a0462337f95cf0ec666293b
origin/wip/234/adversary = 7138c20ea04f… (parent 3a44101a3)   origin/archive/234/reviewer-v2-fail = bbd3b5a884ce…   origin/main = 14c6d1d82287…
git switch -C wip/234/reviewer 3a44101a3… → HEAD 3a44101a31d99d712a0462337f95cf0ec666293b
3a44101a3 parents 50f3707909c2… 2f0a2fa09f96…  a=c=orchestrator <orchestrator@dev-harness.local>
50f370790 parent 05723f926  a=c=implementer <implementer@dev-harness.local>  «234 impl-v4: строка-факт табло — короткое профильное имя репозитория»
2f0a2fa09 parent 05723f926  a=c=architect <architect@dev-harness.local>  «234 impl-v4: клетка короткого профильного имени и адресные ловушки»
git merge-tree --write-tree 50f370790 2f0a2fa09 → e08c24084633…;  git rev-parse 3a44101a3^{tree} → e08c24084633…  (merge без собственных правок)
```

Scratch — `tmp/rv234h/` (`.gitignore:20: tmp/`). Одноразовые клоны сделаны `git clone --no-local <копия>` с `origin/main` 14c6d1d82, взятым из копии:

- `obj` — на 3a44101a3;
- `par` — на 05723f926;
- `mut` — на 3a44101a3, для мутаций и диагностики; после каждой мутации восстанавливается, `dirty=0`.

Все батареи запускались через `tmp/rv234h/run.sh`: одна ревизия батареи и субъекта. Окружение запуска:

- `env -u GIT_AUTHOR_* -u GIT_COMMITTER_* -u ORCH_TABLO_CONFIG`;
- `TMPDIR=tmp/rv234h/tmpdir`;
- `ORCH_RESTART_MARKER=tmp/rv234h/mark/orch-restart`;
- `ORCH_MARK=tmp/rv234h/mark/orch-mark`.

В оболочке унаследован `ORCH_RESTART_MARKER=/tmp/dev-harness-verify/orch-restart-s2`. Он переопределён, файл не создан: `ls` → «No such file or directory». `ls -A tmp/rv234h/mark | wc -l` → 0. Каждая строка `run.sh` печатает `dirty=0`.

Логи: `tmp/rv234h/logs/`.

## 1. Область дельты, зоны, атомарность

```
git diff --stat 05723f926 50f370790 → ops/server/README.md | 2 +-; ops/server/user/orch-tablo | 16 ++++++++++++++--   (2 files, 15+/3-)
git diff --stat 05723f926 2f0a2fa09 → fixtures/workshop_project/vynos_znachenij_234/{SDACHA.md,build.py,corrections.py,probe.py,results-v4.json,source.json,stabs.tsv,verify.py}   (8 files, 354+/2-)
git diff --name-only 05723f926 3a44101a3 | grep -vE '^(ops/server/user/orch-tablo|ops/server/README.md|fixtures/workshop_project/vynos_znachenij_234/)' | wc -l → 0
git diff --stat 05723f926 3a44101a3 -- contracts/ registry/ roles/ AGENTS.md .github/ config/ scripts/ fixtures/workshop_project/tablo_demo_175/ → пусто, rc 0
frozen/contracts/234/1 (e770ea845):contracts/234-…md:97  ЗОНА architect: contracts/234-… fixtures/workshop_project/vynos_znachenij_234/
                                                    :98  ЗОНА implementer: … harness.project.json ops/server/user/orch-tablo … ops/server/README.md …
```

- Implementer тронул только `orch-tablo` и README — оба файла в его ЗОНЕ.
- Architect тронул только каталог клетки 234 — это его ЗОНА.
- Перекрёстных правок нет: implementer не трогал проверку, architect не трогал production. Проверка под реализацию не подогнана.
- Каждая ветка merge — один коммит со ссылкой «234 impl-v4», author==committer.
- Норма не тронута.

Дельта production: helper `short_repo(repo) = repo.rsplit('/', 1)[-1]` (orch-tablo:45-52) и одна точка вызова в строке-факте (orch-tablo:335). Литералов нет:

```
grep -nE "Complior|a3ka" ops/server/user/orch-tablo → 49, 334 (комментарии), 272 (комментарий pre-234); в коде — 0
```

README:701 дополнен описанием «короткое имя репозитория — часть после последнего `/` … (`a3ka/Complior-mob` → ровно `Complior-mob`, как в frozen 175/2 п.4)». Правило документации 175/2 (`grep -cF "ведёт сессия проекта Complior-mob" ops/server/README.md`) → 1.

## 2. Правило m3352 (a) и frozen 175/2 п.4 — живой прогон

Свидетель — `tmp/rv234h/tablo_h.py <клон> LIVE|RENAMED`. Он запускает настоящий `orch-tablo` клона на живой станции; gh заменён пустым stub `tmp/rv234h/bin/gh`, PR вне области.

- LIVE — станционный профиль клона без подмены.
- RENAMED — копия `opsDashboard` клона через `ORCH_TABLO_CONFIG`, в которой меняются только `projects.mob.repo` = `other-owner/Renamed-mob` и `projects.back.repo` = `third/owner/Renamed-back`.

Запуск: `bash tmp/rv234h/live.sh`, 14:13 UTC.

```
== tablo-par-LIVE rc=0 HEAD=05723f926 dirty=0
  mob: ведёт сессия проекта a3ka/Complior-mob (журнал 0 мин назад) — станция поток не требует
== tablo-par-RENAMED rc=0 HEAD=05723f926 dirty=0
  mob: ведёт сессия проекта other-owner/Renamed-mob (журнал 0 мин назад) — станция поток не требует
== tablo-obj-LIVE rc=0 HEAD=3a44101a3 dirty=0
ТАБЛО 14:13 UTC (окно 360 мин)
  РАБОТАЕТ 232 [frozen]: Impl232v (2 мин)
  РАБОТАЕТ 235 [frozen]: Impl235v (0 мин)
  РАБОТАЕТ 236 [frozen]: Impl236u (0 мин)
  СТОИТ 6 мин 237 [frozen]: последнее — агент Impl237 сдал результат
ПОТОКИ:
  бэкенд: в работе предметов — 1
  харнесс: в работе предметов — 2
  mob: ведёт сессия проекта Complior-mob (журнал 0 мин назад) — станция поток не требует
итог: стоит без хода — 1  → сделай следующий шаг по каждой строке СТОИТ до wait
--- stderr ''
== tablo-obj-RENAMED rc=0 HEAD=3a44101a3 dirty=0
  mob: ведёт сессия проекта Renamed-mob (журнал 0 мин назад) — станция поток не требует
```

Своя мера — fullmatch против шаблона, извлечённого из `frozen/contracts/175/2:contracts/175-tablo-bez-demo.md:26`. Шаблон: «ровно строка `  mob: ведёт сессия проекта Complior-mob (журнал N мин назад) — станция поток не требует`», N → `\d+`.

```
par LIVE    mob-rows 1 fullmatch-175/2p4 False
par RENAMED mob-rows 1 fullmatch-175/2p4 False
obj LIVE    mob-rows 1 fullmatch-175/2p4 True
obj RENAMED mob-rows 1 fullmatch-175/2p4 False   (ожидаемо: другое профильное имя → другая строка)
```

Что показывает прогон:

- Красное на родителе (префикс владельца `a3ka/`), зелёное на OBJECT — п.4 дословно.
- Переименование repo только в профиле меняет строку без правки кода (`Renamed-mob`), то есть данные профильные.
- Префикс владельца отбрасывается и при двух `/` в значении (`third/owner/…`). Здесь бэкенд в работе, поэтому его строка-факт не печатается. Симметрию back проверяет клетка в §3.

## 3. Клетка и ловушки architect'а (клон obj)

W = `bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh`.

```
== W-repo      rc=0 HEAD=3a44101a3 dirty=0   KLETKI 40 KRASNYH 0
   SHORT_PROFILE initial mob OK name='Renamed-mob'
   SHORT_PROFILE initial back OK name='Renamed-back'
   SHORT_PROFILE renamed mob OK name='Retitled-mob'
   SHORT_PROFILE renamed back OK name='Retitled-back'
   SHORT_PROFILE repo-only-rename OK
   OK short-profile-name
== W-model     rc=0 HEAD=3a44101a3 dirty=0   KLETKI 40 KRASNYH 0
== W-stabs     rc=0 HEAD=3a44101a3 dirty=0   STABY 22 SVJAZI 27 ZHIVYH 0
   LINK full-profile-name short-profile-name RED
   LINK owner-profile-name short-profile-name RED
   LINK literal-profile-name short-profile-name RED
== W-catalog   rc=0 HEAD=3a44101a3 dirty=0   (JSON-каталог, json.load → dict)
== W-sintaksis rc=0 HEAD=3a44101a3 dirty=0   FORMAT 0 CATALOG 0 CELLS 40 STABS 22 LINKS 27
== corr-eq (corrections.py --sessions-equivalent) rc=0 HEAD=3a44101a3 dirty=0   EQUIVALENT_CONTROLS 4 KRASNYH 0
```

Своя мера по логам — другой командой, не итоговой строкой:

- `grep -cE '^(OK|RED) ' W-repo.out` → 40; уникальных имён → 40; `^RED` → 0;
- W-model: 40 строк / 0 RED;
- `grep -c '^LINK' W-stabs.out` → 27; не-RED среди LINK → 0; уникальных стабов → 22;
- `grep -c . stabs.tsv` → 27;
- stderr всех W-логов пуст.

Против 05723f926 (39/19/24) дельта даёт +1 клетку, +3 стаба, +3 связи — как в SDACHA.md:13.

Мутации по одной: `tmp/rv234h/mut.py` в клоне mut. Каждая мутация — `git checkout -- .`, замена ровно одного вхождения (assert), затем `W --repo .`.

- «A» — мутации architect'а.
- «R» — мои: тело helper'а и байты родителя.

```
### MUT A full-profile-name       diff[1 1 orch-tablo] rc=1  SHORT_PROFILE … RED name='some-owner/Renamed-mob' …  RED short-profile-name  KLETKI 40 KRASNYH 1
### MUT A owner-profile-name      diff[1 1 orch-tablo] rc=1  SHORT_PROFILE … RED name='some-owner' …  RED back-sessions-absent, RED short-profile-name  KLETKI 40 KRASNYH 2
### MUT A literal-profile-name    diff[1 1 orch-tablo] rc=1  SHORT_PROFILE … RED name='Complior-mob' (mob и back) …  repo-only-rename RED  RED back-sessions-absent, RED short-profile-name  KLETKI 40 KRASNYH 2
### MUT R body-identity           diff[1 1 orch-tablo] rc=1  (short_repo: return repo)   RED short-profile-name  KLETKI 40 KRASNYH 1
### MUT R body-fixed-owner-strip  diff[1 1 orch-tablo] rc=1  (return repo[len('a3ka/'):]) name='owner/Renamed-mob', 'er-owner/Retitled-mob'  RED short-profile-name  KLETKI 40 KRASNYH 1
### MUT R parent-bytes            diff[2 14 orch-tablo] rc=1  (orch-tablo 05723f926)  RED short-profile-name  KLETKI 40 KRASNYH 1
restored dirty=0
```

Каждая ловушка красна при своей мутации, а клетка ловит и мутации, которых в наборе architect'а нет:

- тело helper'а;
- срез префикса владельца, зашитый под станционное `a3ka/`. На живом профиле он дал бы верное `Complior-mob`, так что живой свидетель его не отличил бы — ловит только клетка.

Красное на родителе (parent-bytes) совпадает с `Repo-before rc 1 … KLETKI 40 KRASNYH 1` в results-v4.json.

Симметрия mob/back подтверждена: клетка проверяет обе строки-факта, а мутация literal красна и на back (`name='Complior-mob'`).

## 4. Регресс (клон obj, одна ревизия, маркеры в scratch) — `bash tmp/rv234h/reg.sh`

```
== r104 rc=0 HEAD=3a44101a3 dirty=0   ИТОГ 104: rc=0   (stderr 17 строк — t104-m1…m17 пойман)
== r140 rc=0 HEAD=3a44101a3 dirty=0   KLETKI 245 KRASNYH 0
== r161 rc=0 HEAD=3a44101a3 dirty=0   (stdout/stderr пусты)
== r997 rc=0 HEAD=3a44101a3 dirty=0   997 observed=34 mismatches=0 / 997 observed=85 mismatches=0
== r080 rc=0 HEAD=3a44101a3 dirty=0   итог 080-батареи: предъявлений стабы 9/9 + дифф 9/9 + честные 31/31
== r074 rc=0 HEAD=3a44101a3 dirty=0   итог 074: красных клеток=0 стабы=8/8
== r085 rc=0 HEAD=3a44101a3 dirty=0   итог 085: красных=0, стабы=46/46, диффпроба=33/33   (полная)
mark-files=0 inherited-marker=ls: cannot access '/tmp/dev-harness-verify/orch-restart-s2': No such file or directory
```

Команды:

- r104 — `bash fixtures/_krasnye_104.sh`;
- r140 — `red_odin_agent_140.sh`;
- r161 — `red_proektnaja_raskladka_161.sh`;
- r997 — `fixtures/ops_server/orch_loop_997/probe.sh`;
- r080 — `fixtures/_krasnye_080.sh`;
- r074 — `fixtures/_krasnye_074.sh`;
- r085 — `fixtures/ops_server/red_cikl_perezapuska_085.sh`.

Батарея 103 недоступна и не запускалась.

## 5. Б-1..Б-3 не ослаблены дельтой; батарея 175

```
git diff 05723f926 3a44101a3 -- harness.project.json | wc -l → 0   (Б-2 путь mob, Б-3 признаки back — байты 05723f926)
grep -c 'нет журналов сессий оркестратора' ops/server/user/orch-tablo → 0   (Б-1: ветвь отказа не вернулась)
git diff -U0 05723f926 3a44101a3 -- ops/server/user/orch-tablo | строки ± с sys.exit|tokens|sessions|stationSessions → 0
```

LIVE OBJECT (§2) показывает, что всё на месте:

- rc 0 при живом журнале mob 0 мин — «mob: ведёт сессия» (Б-2);
- «харнесс: в работе предметов — 2» — признак `back` не перехватывает харнесс (Б-3).

Батарея 175 в клоне obj:

```
== r175-repo  rc=1 HEAD=3a44101a3 dirty=0   32 клетки, KRASNO 32/32, субъект rc=0 в 32/32 (grep -c ' rc=0$' → 32, остальных → 0)
== r175-model rc=0 HEAD=3a44101a3 dirty=0   175 CONTROL ctl-walk 32/32 ok
== r175-stabs rc=0 HEAD=3a44101a3 dirty=0
```

Причины красного разобраны диагностикой `tmp/rv234h/diag175.py`. Скрипт правит только 175/probe.py в scratch-клоне и восстанавливает его после прогона; production не трогается.

- step0 печатает только условия.
- step1 снимает оракул `and BACK_LINE in lines`.
- step2 дополнительно добавляет к ожидаемому итогу +1 за строку «СТОИТ ПОТОК бэкенд», которую даёт профиль мира `back.sessions: []`.

```
OBJ 3a44101a3: step0 KRASNO=32 | step1-no-BACK_LINE KRASNO=32 | step2-no-BACK_LINE+back-stoit-counted rc=0 KRASNO=0
  step2: 10 x mob_facts=['  mob: ведёт сессия проекта Complior-mob (журнал N мин назад) — станция поток не требует'] summary_ok=True
         во всех 32: back_rows=['  СТОИТ ПОТОК бэкенд: ни один предмет не в работе — больше 20 мин; возьми следующую задачу потока']
PAR 05723f926: step2 KRASNO=10 — ровно 10 клеток с ведущим mob: mob_facts=['  mob: ведёт сессия проекта a3ka/Complior-mob (журнал N мин назад) …'] ≠ vedet_line
```

Вывод: на OBJECT батарея 175 красна только на оракуле BACK_LINE и на счёте строки бэкенда из профиля мира. Это миграция m3352 (b), вне области, не чинится. Независимый оракул 175 `vedet_line` (probe.py:224-226) на OBJECT зелёный во всех 10 клетках с ведущим, а на родителе красный в тех же 10. Это вторая, чужая проверка п.4 175/2.

## 6. Воспроизводимость свидетелей

Числа architect'а (`results-v4.json`, SDACHA.md:13-17) воспроизведены моей мерой на свежем клоне:

- `Repo-before rc 1 KLETKI 40 KRASNYH 1` — это мой parent-bytes;
- Model 40/0;
- Stabs 22/27/0 и три LINK RED;
- Format 40/22/27;
- Equivalent-controls 4/0;
- Repo-combined 40/0 — мой W-repo.

Числа adversary (7138c20ea) тоже воспроизведены:

- W 40/40;
- стабы 22/27, живых 0;
- full/owner/literal: KRASNYH 1/2/2 — у меня тот же счёт и те же `RED back-sessions-absent` в owner/literal.

Свидетель adversary «станционный repo → `Complior-mob`» совпадает с моим живым OBJECT LIVE.

ОСТАТОК: К-1 (НЕ ЗАЩИЩАЕТ п.1 «от злонамеренной правки доверенной установки полномочным писателем: ловцы PR/review/деплой») — не укусил. `harness.project.json` в дельте не тронут (diff 0 строк). Правка `orch-tablo` — одна функция-срез и одна точка вызова, ветвей и источников данных не добавлено.

СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` станции не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (`grep -cE` → 0; файлов нет).

СВЕРКА-АРХИТЕКТУРЫ: н/п — frozen 234/1:6 «АРХИТЕКТУРА: н/п — станция не объявляет продуктовую модель 188»; `bindings.json`/finding-дверь 188 неприменимы.

## ПАРАЗИТНАЯ СЛОЖНОСТЬ (050)

- `orch-tablo: short_repo()`.
  (1) m3352 (a) и 175/2 п.4 — короткое имя из профиля.
  (2) Новое состояние не вводится, функция чистая.
  (3) Число совместно меняемых файлов не выросло: один файл, плюс README-описание.
  (4) Интерфейс — 1 аргумент, работа — 1 выражение; helper вызывается один раз, но несёт docstring правила.
  (5) Потребитель — строка-факт и клетка short-profile-name.
  Вывод: ESSENTIAL.
- `build.py short_repo` (модель).
  (1) Модель W обязана печатать ту же форму, иначе --model красна.
  (2) Новое состояние не вводится.
  (3) Копия правила в модели — тот же механизм, что у прежних replace модели.
  (4) Интерфейс не растёт.
  (5) Потребитель — `W --model`.
  Вывод: ESSENTIAL.
- Клетка `dashboard_short_profile` вместе с семьёй 3 MUTANTS, stabs.tsv, source.json и control в corrections.py.
  (1) Красное и зелёное для правила m3352 (a).
  (2) Мир в scratch виден в выводе `SHORT_PROFILE …`.
  (3) Файлы те же, что у прежних клеток; общее число не выросло.
  (4) Нового интерфейса нет.
  (5) Потребитель — W --repo/--stabs, CI-шаг семьи 234.
  Вывод: ESSENTIAL.
- `verify.py --scoped-v4` + `results-v4.json` — совет С-3.

## Советы (не блок)

- С-Б4 (остаток Б-4, вне области, миграция m3352 (b)): батарея 175 `--repo .` rc 1, KRASNO 32/32 при субъекте rc 0 в 32/32. Причины ровно две, они доказаны step2=0 в §5:
  - оракул `probe.py:221 BACK_LINE`;
  - строка «СТОИТ ПОТОК бэкенд» в счёте итога из профиля мира `back.sessions: []`.

  Мобильная часть 175 (`vedet_line`) на OBJECT зелёная. Пока CI-шаг 175 красен, дословную форму п.4 в CI не держит ни одна зелёная проверка. Клетка 234 сверяет короткое имя на синтетических именах. Миграция m3352 (b) вернёт этот барьер.
- С-2 (orchestrator): merge 3a44101a3 в сообщении ссылается на «(559a3d86c)», а фактический родитель — 2f0a2fa09. `git diff --stat 559a3d86c 2f0a2fa09` → пусто, деревья тождественны, сообщение того же автора. Это косметика истории.
- С-3 (architect, 050): `verify.py --scoped-v4` — одноразовый скрипт-предъявление с зашитыми SHA base/production. Он пишет `results-v4.json` в каталог фикстуры, и потребитель у него — только SDACHA, не CI. Форма повторяет прежний `--scoped-v2`/`results.json`. Более простую форму, которая проходит те же строки приёмки, я не называю, поэтому это не блок. Рост числа одноразовых флагов в verify.py стоит свернуть при следующей версии 234.
- С-4 (adversary/orchestrator): scoped-вердикт adversary фазы impl-v4 лежит в `verdicts/adversary/contracts-234-impl-v3.md`, а фаза по 204 выводится из имени файла. Стоит сверить имя при сводке.
- Б-5 вызова 1 (условие ленда v+1 016/085/090/140) в области этого повтора не перепроверялся.

## Карта классов
К-01: н/п — контракт не менялся: git diff --stat 05723f926 3a44101a3 -- contracts/ пусто; суд реализации
К-02: н/п — sourceCanon не объявлен (frozen 234/1:7); corr-eq rc 0 EQUIVALENT_CONTROLS 4 KRASNYH 0, W --catalog rc 0
К-03: чисто — tablo_h.py LIVE par «a3ka/Complior-mob» fullmatch False → obj «Complior-mob» fullmatch-175/2p4 True; RENAMED obj «Renamed-mob»; Б-4 вне области (С-Б4)
К-04: чисто — git diff --name-only 05723f926 3a44101a3 вне {orch-tablo, README, vynos_znachenij_234/} → 0; ЗОНЫ frozen 234/1:97-98; author==committer обе ветки; merge-tree == tree 3a44101a3
К-05: чисто — сырой вывод выше: W 5 режимов rc 0, corr-eq rc 0, 104/140/161/997/080/074/085 rc 0 в клоне obj, dirty=0
К-06: чисто — implementer не трогал fixtures (diff 05723f926 50f370790 — 2 файла production); architect не трогал production; 175 фикстуры diff пусто
К-07: н/п — CI-шаг 175 rc 1 только по BACK_LINE + back.sessions профиля мира (diag175 step2 KRASNO=0) — развилка Б-4/m3352 (b), вне области
К-08: чисто — mut.py: full/owner/literal KRASNYH 1/2/2, body-identity/body-fixed-owner-strip/parent-bytes KRASNYH 1; W --stabs LINK 27 не-RED 0
К-09: чисто — W --repo SHORT_PROFILE initial/renamed mob/back OK, repo-only-rename OK
К-10: чисто — tablo_h.py LIVE obj итог 1, «mob: ведёт сессия проекта Complior-mob (журнал 0 мин назад)»; harness 2 в работе
К-11: чисто — gh stub пустой, частные журналы не печатаются (только строки табло), RENAMED через ORCH_TABLO_CONFIG в scratch
К-12: чисто — W --sintaksis rc 0 FORMAT 0 CATALOG 0 CELLS 40 STABS 22 LINKS 27
К-13: н/п — секреты не читаются, дельта вывод не расширяет
К-14: чисто — corrections.py --sessions-equivalent rc 0 EQUIVALENT_CONTROLS 4 KRASNYH 0
К-15: чисто — своя мера grep по логам: 40 клеток/0 RED, 27 LINK/0 живых, 22 стаба, stabs.tsv 27; fullmatch по шаблону frozen 175/2:26
К-16: чисто — рисковый класс; ОСТАТОК К-1 не укусил; маркеры в scratch, mark-files=0, унаследованный маркер не создан
К-17: н/п — станция не объявляет модель 188


## Проверка карты и доставка

```
bash -c 'source scripts/lib_karta_sdachi.sh; karta_stroki "$(cat verdicts/review/contracts-234-impl-v4.md)"'   rc=0
К-01 н/п|К-02 н/п|К-03 чисто|К-04 чисто|К-05 чисто|К-06 чисто|К-07 н/п|К-08 чисто|К-09 чисто|К-10 чисто|К-11 чисто|К-12 чисто|К-13 н/п|К-14 чисто|К-15 чисто|К-16 чисто|К-17 н/п
bash scripts/check_verdict_karta.sh . verdicts/review/contracts-234-impl-v4.md
ОТКАЗ: путь вердикта вне грамматики verdicts/critic/…: verdicts/review/contracts-234-impl-v4.md   rc=1
bash scripts/pre_judge.sh verdict --repo <копия> --file <копия>/verdicts/review/contracts-234-impl-v4.md
VERDICT_BRANCH=wip/234/reviewer   rc=0
```

Отказ check_verdict_karta — замер: дверь знает только путь critic; путь не правился (как в 3229c1bb4), грамматика карты проверена той же библиотекой напрямую (rc 0, 17 строк).

Модель-факт дописывает оркестратор.
