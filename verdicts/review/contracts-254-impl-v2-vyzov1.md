FAIL
OBJECT=7498c3e5ae44008e331c659dc99f6818ef83dc53
СУД: repo=dev-harness; предмет=254; фаза=реализация v2; роль=reviewer; вызов=1; сессия=Reviewer254b; модель-план=audit→@opus (anthropic/claude-opus-5-5); модель-факт=anthropic/claude-opus-5-5; SHA=7498c3e5ae44008e331c659dc99f6818ef83dc53; предыдущий=нет

---
status: ready
subject: "254 STEND-AVTO — реализация v2, reviewer вызов 1; OBJECT=7498c3e5ae44008e331c659dc99f6818ef83dc53 (= origin/main); контракт frozen/contracts/254/2 (commit 9e4c3705f, файл контракта на OBJECT побайтно равен frozen/2)"
---

## Вердикт кратко

В синтетике реализация честная. Фазовые отказы, запрет ранней публикации, приватный
`attempt.json`, `RED: PROMOTE_FAILED` и возврат прежней пары при одиночном отказе записи
работают так, как записано. Батарея зелёная, и я перепроверил её своей мерой.
Своих production-мутантов я поставил 11. Девять из них батарея ловит адресно. Ещё один,
`adapter-no-reload`, краснит и проверяемую клетку, и соседа; это не выживший мутант.
Блок один: **Б1**. Автоматический путь предмета нельзя пройти через поставленную установку
и README. Таймер, включённый по README, на каждом тике честно отвечает `UNMEASURABLE: NEEDS_ENV`
и ничего не собирает. Батарея и `--installation` этого не видят. `--live` увидит это
только в одном случае: если оператор возьмёт установленный adapter.

## Находки

- [ ] **Б1 (БЛОК; implementer; production + README).** Документированное включение
  (`install.sh stend-avto` → config по образцу → `systemctl --user enable --now stend-avto.timer`)
  не доходит до сборки. Обязательства:
  - Предмет и решение: «автоматически собранная последняя пара SHA доступна»;
  - И7: «adapter — доверенный executable»;
  - И6: «README: …вкл/выкл…».

  Две независимые причины, обе воспроизведены (`tmp/j/inst.py` и `tmp/j/seam.py`, rc0, вывод ниже):
  1. `install.sh` (`install_stend_avto`, `stend_copy … 644` для всех файлов `ops/server/stend/**`)
     ставит `adapter/stend_adapter.py` с правами 0644. У источника права 0775. Образец
     `ops/server/stend/config/stend.json.example` ведёт `adapter` ровно на установленный путь
     `…/stend/adapter/stend_adapter.py`. В итоге `call_adapter` получает
     `PermissionError` → `AdapterFailure('NEEDS_ENV')`. `verify-stend-avto` сверяет только
     sha256 и права не проверяет.
  2. Production adapter читает параметры развёртывания только из `STEND_AVTO_DEPLOY`
     (`load_deploy`). Канонический юнит `stend-avto.service` (канон фикстуры, CANON_MISMATCH)
     этой переменной не передаёт. README не объясняет, как доставить её сервису таймера:
     ни через drop-in, ни через `environment.d`. После `chmod 755` установленного adapter
     тот же шов всё равно даёт rc2 `NEEDS_ENV`.

  Воспроизведение через публичный шов И7 с установленными файлами (Git-мир фикстуры, pending back):
  ```
  install rc 0
  installed-0644 rc 2 stdout UNMEASURABLE: NEEDS_ENV stderr_len 0 attempt 2 NEEDS_ENV preview_same True STEND_AVTO_DEPLOY_in_env False
  chmod-755-no-deploy-env rc 2 stdout UNMEASURABLE: NEEDS_ENV stderr_len 0 attempt 2 NEEDS_ENV preview_same True STEND_AVTO_DEPLOY_in_env False
  ```
  `inst.py`: `installed adapter … mode 0o644 X_OK False`; `source adapter mode 0o775`;
  `call_adapter AdapterFailure NEEDS_ENV cause PermissionError`; `unit sets STEND_AVTO_DEPLOY: False`.

  Безопасность И3/И5 не нарушена: preview побайтно прежний, attempt пишется. Нарушено
  достижение результата предмета документированным путём.
  Простейшая форма исправления (зона implementer, канон юнитов не трогается):
  - `install.sh` сохраняет исполняемость adapter и probe (например, 755 для файлов с x-битом
    в источнике), а `verify-stend-avto` сверяет и режим;
  - README §вкл описывает доставку `STEND_AVTO_DEPLOY` пользовательскому сервису
    (`~/.config/environment.d/*.conf` или drop-in `systemctl --user edit stend-avto.service`)
    и права на adapter.

  Architect по Н-39 желательно добавить в `--installation` клетку на исполнимость
  установленного adapter.
- [ ] **С1 (совет; implementer; README).** `ops/server/README.md` §Публикация п.4 и §Откат
  безусловно обещают, что при отказе записи после promote «upstream возвращается к прежнему
  выпуску». Контракт v2 (И3, НЕ ЗАЩИЩАЕТ К-16, R-0924) исключает двойной отказ. README не
  оговаривает его и не говорит об обнаружении рассогласования active/upstream ≠ checkpoint
  и ручном восстановлении. Это расхождение README с замороженным v2; разумно править вместе с Б1.
- [ ] **С2 (совет; implementer; production/README; ловец live).** Сборка mobile в `build()`:
  - нет установки зависимостей выбранного mob SHA;
  - запуск идёт через `npx --yes expo export` с `cwd=mobCheckout`. Если локального `expo`
    нет, `--yes` разрешает скачивание из registry, а И3 требует «никаких latest». Если
    `node_modules` устарели, экспорт молча использует чужие зависимости.

  Образец `deploy.json.example` ставит `mobCheckout`/`mobileRoot` в корень репозитория. Но
  у Complior-mob@68b68345 приложение лежит в `mobile/` (`mobile/app.json`,
  `mobile/package-lock.json`), а корневой `package.json` не содержит `expo` и
  `puppeteer-core` (прочитано `git show`). Отказ сборки в корне — [INFERENCE], без
  Docker/сети не запускалось.
- [ ] **С3 (совет; implementer/оператор; ловец live).** `promote` перечитывает Caddy
  кандидата, чья конфигурация со stage не менялась, и атомарно публикует `upstreamFile`.
  Станционный reverse-proxy, импортирующий upstream, никто не перечитывает. В Caddy `import`
  статичен, так что эффект публикации на previewUrl зависит от операторской настройки
  proxy — [INFERENCE]. Это «импорт upstream оператором», NOT_RUN.
- [ ] **С4 (совет; implementer).** `login_home.cjs` пишет `measurement.json` с одним и тем же
  именем в режимах refusal и login, а `evidenceDir` общий для всех кандидатов. Запись об
  отказе (anonymous/wrong-password) затирается последующим входом; скриншоты остаются.
  И4 просит screenshot+SHA/URL/время+rc по контролям.
- [ ] **С5 (совет; implementer).** `reconcile()` создаёт stateDir с `mkdir(mode=0o700, exist_ok=True)`.
  Режим 0700 у заранее созданного каталога не проверяется и не выставляется; README перекладывает
  это на оператора.
- [ ] **ОСТАТОК-T1 (тест; architect; judges.policy residual).** `check_published_slot` в
  production adapter не покрыт ни одной клеткой. Мой мутант (удаление вызова в `stage()`)
  оставил `candidate-slot-collision` зелёной: клетка проверяет только `compose_values`. Сам
  production честен: `tmp/j/slot.py` → `colliding REFUSED STAGE_FAILED`, `same-identity ACCEPT`,
  `other-slot ACCEPT`.

## Сверка с предметом контракта v2 (чтение кода + своя мера)

- И1: `pending_changes` выполняет `fetch origin main` → `rev-parse refs/remotes/origin/main` →
  проверяет, что принятый SHA лежит в `--first-parent`, затем `rev-list --first-parent --reverse`.
  Журнал append-only идёт в порядке back→mob без дублей. Без целей — `SKIP` без записи.
  Checkpoint вне first-parent или неизвестный → `SOURCE_FAILED` + attempt. Мутант
  `no-first-parent` ловится (`backlog RED BACKLOG_JOURNAL`).
- И2: `flock LOCK_EX|LOCK_NB` на `builder.lock` охватывает весь `reconcile_locked`; занятый замок
  даёт `BUSY` rc0. Мутант `no-lock` ловится (`busy RED`).
- И3: фазы идут строго по порядку. Отказ → `<PHASE>_FAILED` rc1 (или `NEEDS_ENV` rc2) →
  attempt → адресный discard. Preflight трёх временных путей стоит ДО фаз. Сбой любой записи
  после promote приводит к `restore_bytes` preview/checkpoint, компенсационному promote
  принятой пары, `RED: PROMOTE_FAILED` и discard. Мутанты `no-rollback-promote` и
  `no-restore-preview` ловятся адресно. Двойной отказ — К-16, принят v2.
- И4: `login_home.cjs` делает anonymous context → wrong-password context → login context.
  Наблюдаются POST `/api/auth/sign-in/email` и `/v1/session` на origin candidate API, видимый
  `f0-w01`, `version.json` с точной парой. testid и `EXPO_PUBLIC_API_URL` есть в
  Complior-mob@68b68345 (`git grep`). Нового auth-кода и SQL-вставок нет.
- И5: `save` пишет 0600 через tmp + `os.replace`. Preview пишется только после зелёного promote.
  Attempt пишется на каждом RED/NEEDS_ENV, включая SOURCE_FAILED. Пароль идёт в probe через
  путь `secretFile`, не через argv. Stderr adapter отбрасывается (`capture_output`).
  Мутанты `no-attempt-phase`, `no-attempt-source`, `early-preview-*` ловятся.
- И6/И7: точка входа и схема на месте; `protocol.schema.json` побайтно равна канону (`cmp` rc0);
  юниты побайтно равны канону. Install — opt-in, без enable. Расхождение по достижимости — Б1.
- Мёртвого кода не нашёл: все функции adapter и рантайма вызываются из `main`/фаз.
  `CANDIDATE_*` и `DEFAULT_URL_PORTS` используются.

## Проверенное (команда → rc → ключевые строки сырого вывода)

Среда: `TMPDIR=/tmp/dev-harness-verify/rev254b/t PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.
Прогоны шли последовательно, соло. B = `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh`.

| команда | rc | ключевые строки |
|---|---|---|
| `git remote add origin …; git fetch --no-tags origin main wip/254/{reviewer,adversary,critic,arbiter,adversary-history}` | 0 | — |
| `git switch -C wip/254/reviewer 7498c3e5…; git rev-parse HEAD` | 0 | `7498c3e5ae44008e331c659dc99f6818ef83dc53` (= origin/main, = origin/wip/254/reviewer) |
| `bash scripts/pre_judge.sh setup --repo "$PWD" --object 7498c3e5… --subject 254 --role reviewer` | 0 | `JUDGE_BRANCH=wip/254/reviewer` |
| `B --repo .` | 0 | `LIVE_ORACLE_STABS 13 ZHIVYH 0`; `CELLS 40 FAILURES 0` |
| `B --installation` | 0 | `INSTALL_FILES 15 FAILURES 0` |
| `B --model` | 0 | `CELLS 40 FAILURES 0` |
| `B --stabs` | 0 | `STABS 39 ZHIVYH 0`; `LIVE_ORACLE_STABS 13 ZHIVYH 0` |
| `B --catalog` | 0 | `CELLS 40 STABS 39` |
| `B --sintaksis` | 0 | `SYNTAX 0` |
| `python3 -B fixtures/workshop_project/stend_avto_254/context.py` | 0 | `FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0` |
| `bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md` | 0 | `OK` |
| `bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md` | 0 | (пусто) |
| `bash scripts/check_threat_model.sh . contracts/254-stend-avto.md` | 0 | `ЗАЩИЩАЕТ 3 …, НЕ ЗАЩИЩАЕТ 4` |
| `bash fixtures/workshop_project/stend_avto_254/hygiene.sh` | 0 | `итог 4/4 классов закрыто` |
| `B --live` (без config) | 2 | `UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT` |
| `python3 -B tmp/j/mut.py` (11 своих production-мутантов; свой скрипт) | 1 | `MUTANTS 11 LIVING 2`, разбор ниже |
| `python3 -B tmp/j/inst.py` | 0 | Б1, п.1–2 |
| `python3 -B tmp/j/seam.py` | 0 | Б1, шов |
| `python3 -B tmp/j/slot.py` | 0 | ОСТАТОК-T1 |
| `B --repo <git archive af5de61dd ops>` | 1 | `CELLS 40 FAILURES 7` (красное до исправления, 7 post-promote/slot/ports клеток) |
| `B --repo <git archive 0df4e6922 ops>` | 1 | 10 клеток RED (checkpoint/promote/candidate-*), строки CELLS нет |

Своя мера счётных утверждений:
- awk по секции `--repo`: `repo_cells_green 40`;
- awk по секции `--stabs`: `stabs 39 named_red_and_neighbor 39 live_oracle 13 13`;
- `git ls-files ops/server/stend | wc -l` = 12, плюс точка входа и 2 юнита = 15 = INSTALL_FILES.

Production-мутанты `tmp/j/mut.py` (копия `ops`, одна правка, `B --repo <копия> --case`):
- пойманы адресно, при зелёном соседе: `no-attempt-phase`, `no-attempt-source`,
  `no-rollback-promote`, `no-restore-preview`, `early-preview-red`, `early-preview-ok`,
  `no-first-parent`, `no-lock`, `dup-key-accepted` (9);
- `adapter-no-reload`: красная и клетка (`RELOAD_FAILURE_REASON,RELOAD_CHANGED_UPSTREAM`), и сосед
  `adapter-promote-success`. Мутант пойман, сосед тоже проверяет reload;
- `adapter-no-slot-check`: выжил (`candidate-slot-collision GREEN`) → ОСТАТОК-T1.

## Область правки, атомарность, подгонка

- `git log frozen/contracts/254/1^{commit}..HEAD -- ops/server/stend … scripts`. Правки 254
  implementer: 0df4e6922, 6fd850a7c, 217a0750f, 4436d5161. Все пути лежат в
  `ops/server/stend/`, `ops/server/user/stend-avto`, `ops/server/install.sh`,
  `ops/server/README.md` — это ЗОНА implementer, проверено по каждому файлу
  `--name-only`. Architect: ebcf08677, 15d0b36f1, af5de61dd, 8446d26d0, 3d43e3cc7, f4c9e2700,
  только `fixtures/workshop_project/stend_avto_254/` и контракт. Orchestrator: 9e4c3705f, только
  `ci.yml`/`ci-steps.tsv`/`ci-zamery.tsv`. Правки `scripts/*` в диапазоне относятся к чужим
  предметам 247/251/252. Правок судей в зоне нет. Каждый коммит относится к одному предмету.
- Implementer фикстуры не трогал. Architect после реализации только добавлял клетки и стабы
  (`side-parent`, `regressions.py`, 5 новых стабов) и обобщил `source-failed` → `source_failed`.
  Ожидания не ослаблены: удалённые строки `probe.py` заменены равносильными. Красное до
  исправления предъявлено своей мерой (af5de61dd → 7 RED).
- `install.sh`: добавлены только режимы `stend-avto`/`verify-stend-avto` и строка usage;
  прежние режимы не тронуты (diff).

## Остатки (НЕ ЗАЩИЩАЕТ с ловцом reviewer — первыми)

ОСТАТОК: компрометация host/adapter (ловцы изоляция станции/reviewer) — не укусил.
`call_adapter` отбрасывает stderr (`stend_avto.py` call_adapter, `capture_output=True`).
Пароль идёт в probe путём `secretFile`, не argv (`stend_adapter.py` browser). pgPassword
лежит только в отрендеренном compose/api.env в каталоге кандидата 0700 вне дерева.
ОСТАТОК: корректность auth engine (ловцы продуктовые контракты/reviewer) — не укусил. Новой
auth-ветви нет; `login_home.cjs` ходит UI-testid и наблюдает `/api/auth/sign-in/email` и `/v1/session`.
ОСТАТОК: синтетический adapter ≠ настоящий вход (ловцы --live и reviewer до done) — укусил.
Production-путь имеет дыры, невидимые синтетике: Б1 (`install.sh` stend_copy 644 + юнит без
STEND_AVTO_DEPLOY), С2 (`build()` npx/mobCheckout), С3 (`promote()` без reload станции).
ОСТАТОК: К-16 (ловцы live/консультант) — укусил, по чтению кода. Пусть принятая пара — это
начальный операторский checkpoint, и у неё нет Compose-проекта этой обвязки. Тогда
`rollback_publication` → production `promote(accepted)` → `reload_candidate` по
несуществующему плану → PROMOTE_FAILED, который проглатывается; затем `discard` снимает уже
опубликованный кандидат. На первой публикации любой одиночный отказ записи после promote
структурно становится двойным. Это нужно учесть в процедуре R-0924. Без Docker не запускалось.
ОСТАТОК: К-08 (ловец architect) — по вердикту Adversary254d, не перепроверял: мутант
preflight `if False:` выживает.
ОСТАТОК: К-12 (ловцы architect/оператор live) — по вердикту Adversary254d, не перепроверял:
`load_deploy` принимает `apiUrl` с переводом строки или userinfo.

## СВЕРКА-СТАНДАРТОВ / СВЕРКА-АРХИТЕКТУРЫ / ПРОВОДКА / 050

СВЕРКА-СТАНДАРТОВ: AGENTS.md dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`
(grep rc1); `ops/server/README.md` §STEND-AVTO — расхождение: Б1 (вкл), С1 (откат при двойном отказе).
СВЕРКА-АРХИТЕКТУРЫ: контракт «АРХИТЕКТУРА: нет компонента (станционная обвязка вне продукта)».
Размещение соответствует И6 (`ops/server/stend/`, `ops/server/user/stend-avto`). Новых писателей
продуктовой модели и `bindings.json` нет, diff модели нулевой. Долг не расширен, если не
считать Б1/С*. L2/L3 нет; находка архитектуры через `finding new` не требуется.
ПРОВОДКА: `guard=fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh` существует и
подключён шагом `check:stend-avto-254-family-selftest` (`registry/ci-steps.tsv`, `ci.yml` keys).
Это барьер именно этого предмета. ПРОВОДКА-ЭНФОРСМЕНТ обоснована честно: новых норм роли нет.
sourceCanon не объявлен.

050 (каждый новый артефакт: свойство; состояние; совместные правки; глубина; потребитель → класс):
- `stend_avto.py`: И1–И5/И7; state — файлы stateDir, видны в выводе и attempt; 1 файл + README; глубокий (1 аргумент, 3 rc, большая работа); потребитель — B --repo → ESSENTIAL.
- `adapter/stend_adapter.py`: И3/И4/И7 production adapter; state — buildDir/evidence/upstream, путь задаёт deploy; 1 файл + compose; глубокий; потребитель — B (regressions), --live → ESSENTIAL.
- `adapter/deploy.schema.json` и env `STEND_AVTO_DEPLOY`: приватные параметры вне закрытой грамматики И7; новой грамматики И7 не вводит → ESSENTIAL. Доставка env сервису не описана → Б1.
- Env `STEND_AVTO_CONFIG` (ставит рантайм): adapter читает email/secretFile; явный → ESSENTIAL.
- `compose/{docker-compose.candidate.yml,Caddyfile.candidate,upstream.caddy}`: blue/green-контур И3; шаблоны; потребитель — adapter + клетки candidate-* → ESSENTIAL.
- `probe/login_home.cjs`: И4; evidenceDir → ESSENTIAL (С4).
- `config/*.example`: И6 README; потребителя-проверки нет, они документация. Неверный образец `adapter`/`mobCheckout` → Б1/С2.
- `protocol.schema.json`, `stend-avto.{service,timer}`: побайтные копии канона → ESSENTIAL.
- `install.sh` `stend_files/stend_units/stend_rel/stend_copy/install_stend_avto/verify_stend_avto` + швы `OPS_SERVER_STEND_DST/UNIT_DST`: И6; потребитель — B --installation; повторяет форму `check_one` дерева → ESSENTIAL.
ACCIDENTAL-блоков нет.

## НЕ ПРОВЕРЕНО

- `B --live --config` на одноразовом candidate-контуре: без среды rc2, как предусмотрено.
- Реальные Docker/Compose/PG18/Caddy/Chromium и web export Complior-mob.
- Установка и включение на станции, импорт и перечитывание upstream станционным proxy.
- Восстановление после двойного отказа.
- `check_sdacha.sh --run`, `check_zones.sh` (по заданию не запускались), CI-прогон шага.
- К-08/К-12 своей мерой (приняты из вердикта Adversary254d).
- `.review/` origin/main: находок владельца по предмету 254 нет (grep по 254/stend даёт только 109/«stend109» и посторонний номер).

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Reviewer254b` rc0, полный вывод:

```text
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer254b	7498c3e5ae44008e331c659dc99f6818ef83dc53
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer254b	7498c3e5ae44008e331c659dc99f6818ef83dc53
```

## Чего недостаёт для done

1. Implementer закрывает Б1: исполнимость установленного adapter и probe плюс сверка режима
   в `verify-stend-avto`; README и образцы описывают доставку `STEND_AVTO_DEPLOY` сервису
   таймера. Желательно в том же круге закрыть С1 (README по К-16) и С2 (зависимости и каталог
   mobile в build и образце).
2. Architect по Н-39: клетка `--installation` на исполнимость adapter и клетка на
   `check_published_slot` (ОСТАТОК-T1).
3. Узкий повторный вызов reviewer на новом OBJECT по Б1.
4. Станционная `B --live` rc0 `MEASURED: PROMOTION_LOGIN_HOME`; согласование обнаружения и
   восстановления по R-0924 до enable.
