accept
OBJECT=15d680ef190675e65b9e3c3ebd79f19c556513d8
СУД: repo=dev-harness; предмет=254; фаза=реализация v4; роль=reviewer; вызов=2 (узкий исправительный, норма 246); сессия=Reviewer254g; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=15d680ef190675e65b9e3c3ebd79f19c556513d8; предыдущий=FAIL Reviewer254f (vyzov1, OBJECT c2a1876b9; находка Б1 — токен-режим tunnel пропускал биты other)

## Решение и граница

Узкий исправительный суд по норме 246: повтор доказанного Б1 на новом OBJECT плюс сверка остального v4 по списку задания. Это не новый полный поиск и не live-приёмка. Блокирующих находок нет. Три совета (С1–С3) ниже. Они не блокируют: ни один не нарушает писанное обязательство frozen 254/4 на достижимом состоянии, и у каждого назван ловец.

**Б1 закрыт поведением.** `ops/server/stend/tunnel/stend-avto-tunnel:46` теперь проверяет `(( (8#$mode & 8#077) != 0 ))`, то есть отказывает при любом бите group/other. Прежний `case *[1-7][0-7]` смотрел на предпоследнюю цифру и пропускал 0604/0602/0606 и все режимы «только other». Adapter `check_tunnel` (`stend_adapter.py:446-462`) уже проверял `mode & 0o077`. Теперь оба модуля классифицируют одинаково.

Своя мера, другим оракулом. Это перечисление шести битов `stat.S_IRGRP…S_IXOTH`, а не маска автора. Домен полный: 0..07777, включая setuid/setgid/sticky. Субъекты настоящие: tunnel и `adapter.check_tunnel`, подменён только cloudflared, argv сверяется. Проба `tmp/j/tunnel_matrix.py` (scratch копии, не в коммите):

```
$ python3 -B tmp/j/tunnel_matrix.py "$PWD"                 # OBJECT
DOMAIN 4096 PRIVATE 64 FOREIGN 4032
MISMATCH 0
rc=0
$ python3 -B tmp/j/tunnel_matrix.py /tmp/tmp.IJiw336VDS    # git archive 3e6772bcf (до ремонта)
DOMAIN 4096 PRIVATE 64 FOREIGN 4032
MISMATCH 448 0001:tunnel_rc=0,launched=True,adapter=False 0002:… 0101:… 0201:…
before rc=1
```

448 = 7 значений «только other» × 64 комбинации owner+спецбитов. Ровно класс Б1, лишних расхождений нет.

Красное у новых клеток, предъявленное мной. `git archive 3e6772bcf` в системный mktemp, затем из нынешней копии `B --repo "$BEFORE" --case NAME`:

```
CELL tunnel-token-other-read RED TUNNEL_TOKEN_MODE_0604_NEEDS_ENV_REQUIRED,TUNNEL_TOKEN_MODE_0604_CLOUDFLARED_STARTED   rc=1
CELL tunnel-token-other-write RED TUNNEL_TOKEN_MODE_0602_…,TUNNEL_TOKEN_MODE_0606_…                                    rc=1
CELL tunnel-token-mode-matrix RED TUNNEL_TOKEN_MODE_0001_NEEDS_ENV_REQUIRED,…                                          rc=1
CELL tunnel-token-mode-parity RED TUNNEL_TOKEN_MODE_0001_…_ADAPTER_TUNNEL_PARITY_REQUIRED,…                            rc=1
```

На OBJECT `B --repo . --case` для тех же четырёх: `CELL … GREEN`, `CELLS 1 FAILURES 0`, rc=0 каждая.

## Область правки (п.1)

`frozen/contracts/254/4` = f59d29f33. Это коммит критика вне линии ветки (`merge-base --is-ancestor` rc1). Поэтому `git diff --name-only frozen..HEAD` (106 путей) включает чужие предметы 255/256 со стороны main. Это не правки ветки. Дельта ветки считается от merge-base ed809bf7d. `git diff --name-only ed809bf7d HEAD` даёт 30 путей:

- implementer (6 коммитов, автор и коммитер implementer): `ops/server/README.md`, `ops/server/install.sh`, `ops/server/stend/{adapter/deploy.schema.json,adapter/stend_adapter.py,compose/docker-compose.candidate.yml,config/deploy.json.example,probe/login_home.cjs,stend-avto-tunnel.service,tunnel/stend-avto-tunnel}`. Всё внутри ЗОНЫ implementer.
- architect (10 коммитов + 1 контракт): `contracts/254-stend-avto.md`, `fixtures/workshop_project/stend_avto_254/*` (19 файлов). Внутри ЗОНЫ architect. `git diff f59d29f33 HEAD -- contracts/254-stend-avto.md` пуст: контракт на OBJECT побайтно равен frozen v4.
- orchestrator: `registry/ci-steps.tsv` (15267fbaf). Внутри ЗОНЫ orchestrator.
- critic: `verdicts/critic/contracts-254-v4.md`. Внутри ЗОНЫ critic.
- Merge 18d2b48e1 (orchestrator): `git show --cc` пуст, разрешений конфликтов нет.
- Б1-дельта 3e6772bcf..15d680ef1. b2dd7032d (architect): только fixtures — tunnel_mode_cases.py, tunnel_mode_model.{py,sh}, probe.py, context.py. 30a8121d6 (implementer): только `ops/server/stend/tunnel/stend-avto-tunnel` (+5/−3). 15d680ef1 (architect): только SDACHA/evidence.
- Правок судей (adversary/reviewer/arbiter) в продукте и фикстурах нет. `scripts/` и `.github/` в дельте ветки отсутствуют. `check_zones.sh` по заданию не запускался, сверка ручная (выше).

Проверка не подогнана под код. Клетки tunnel и стабы — коммит architect b2dd7032d, до production-ремонта 30a8121d6. Implementer фикстур не трогал. Ожидания tunnel-клеток вычисляются из режима (`mode & 0o077`) до вызова субъекта. Это поведение И11 («приватный токен 0600»), а не текст кода. Честная модель `tunnel_mode_model.py` сравнивает цифры независимо от маски оракула.

## Реализация против предмета v4 (п.2)

- **И1/И2/И5/И7, рантайм** (`ops/server/stend/stend_avto.py`). Fetch origin main, first-parent от checkpoint и append-only журнал реализованы. Flock на `stateDir/builder.lock`, BUSY rc0 без записей. Неконформный config отвергается до `reconcile` (`main` → `validate`). attempt пишется на SOURCE_FAILED, на фазовый RED/NEEDS_ENV и на непредвиденный сбой (`except Exception` → SOURCE_FAILED). stderr adapter'а в вывод не попадает.
- **И3** — фазы закрытого порядка. Preflight всех записей идёт до эффекта. Rollback публикации — прежние байты плюс компенсационный promote прежней пары, затем discard кандидата. Двойной отказ — граница К-16, честно описана в README §Публикация п.4.
- **И10 / R-1000** (`seed_robot`, `stend_adapter.py:630-706`). Область `try` начинается с `seed_channel('synthetic')` и охватывает частичное переключение. `finally` вызывает `restore_provider`: канал → `wait_ready_closed` → reload, один раз, на любом исключении, включая BaseException. Первичное исключение перевыбрасывается тем же объектом (тип, причина, traceback). Вторичный отказ даёт закрытую отметку `SEED_PROVIDER_RESTORE_FAILED` без argv/stdout/stderr/cause: путь восстановления идёт через `run(closed=True)` и `from None`. При успехе seed и отказе restore поднимается отказ восстановления, успех не выдаётся. Browser вызывается только после возврата `seed_robot` (`main`, операция `login`). Promote — отдельная фаза, после отказа login рантайм её не начинает. Операторское восстановление — граница НЕ ЗАЩИЩАЕТ, описана в README:830-842.
- **И11** — свой tunnel/unit отдельно от stand-f0-tunnel, `--token-file`, токен не в argv. Б1 закрыт (выше). ALLOWED_ORIGINS дополняется origin кандидата и внешним origin previewUrl.
- **И12** — `deploy.schema.json` требует `emailEnvFile` (path). Compose получает его вторым env_file. Эффективное значение канала берётся у того же `docker compose … config --format json` до первого `up`.
- **И6** — `install.sh stend-avto` / `verify-stend-avto` без enable/start. `systemctl` в ветках stend-avto отсутствует (поиск по install.sh: вызовы только в чужих режимах). Режим `user` ставит только `orch-loop` (`install.sh:871-876`), stend-файлы ставятся исключительно в `stend-avto`.
- Остаточные места задания:
  - (а) отметка двойного отказа не доходит до оператора в штатном пути. Совет С1 ниже, воспроизведено.
  - (б) BOM: config рантайма с BOM → FORMAT_CHANGED. Dotenv с BOM разрешает сам Compose: клетка `email-compose-bom` GREEN, канон `evidence-compose-canon.txt` GREEN. Реальный Compose я не запускал.
  - (в) `check_email_env` возвращается без проверки при пустом `emailEnvFile`. Через публичный шов это недостижимо: схема требует поле, а операция `stage` сначала вызывает `check_prerequisites` → `check_email_file` (NeedsEnv). Мёртвая ветка-страховка, не дефект.
  - (г) stderr неуспешного discard (`note('discard: …')`) поглощается рантаймом так же, как в (а). Входит в С1.
  - (д) не-opt-in install не обнаружен, выше.
  - (е) image_closure следует host-symlink — остаток К-08, ловец live.
  - (ж) К-16 публикации — граница, ловец live/консультант.
  - (з) К-10 — повтор seed на той же БД, публичное подтверждение, возврат provider — только live.
- README: пути и команды `install.sh stend-avto|verify-stend-avto`, `~/bin/stend-avto` (BIN_DST по умолчанию `$HOME/bin`, `install.sh:182`), юниты, `config/*.example`, `compose/upstream.caddy`, `Caddyfile.candidate` существуют и совпадают с кодом/юнитами.

## Советы (не блок)

- **С1 — закрытая отметка двойного отказа невидима оператору на штатном пути.** Вход: `call_adapter` (`stend_avto.py:218-246`) снимает stderr adapter'а через `capture_output` и не выводит его никуда, ни в journal, ни в attempt. Воспроизведение: `python3 -B tmp/j/marker_probe.py "$PWD"`. Это настоящий рантайм, git-мир с bare origin и adapter, который на `login` пишет в stderr `SEED_PROVIDER_RESTORE_FAILED` и отвечает LOGIN_FAILED. Результат:

  ```
  RC 1
  STDOUT 'RED: LOGIN_FAILED\n'
  STDERR ''
  ATTEMPT_REASON LOGIN_FAILED ATTEMPT_RC 1
  MARK_IN_STDOUT False MARK_IN_STDERR False MARK_IN_STATE False
  ```

  Почему не блок. И10 требует, чтобы вторичный отказ «отмечался закрытой диагностикой» и не подменял первичный. Отметка есть на шве adapter'а, первичный сохранён. Канал доставки отметки оператору контракт не называет, а И5 прямо запрещает stderr adapter'а в выводе. README:840-842 честно говорит, что отметка живёт в stderr adapter'а. Практический вред ограничен: рантайм после отказа снимает кандидата `down --volumes`, и контейнер с непомещённым provider не переживает discard. Свойство, которого нет: оператор в timer-пути не отличает двойной отказ от одиночного. Ловец: architect (уточнение канала операторской диагностики, если нужно), оператор на live.
- **С2 — паритет tunnel/adapter на symlink.** `tmp/j/symlink_probe.py`: токен — symlink на 0600-файл. Результат: `TUNNEL rc 2 'ОТКАЗ: файл токена tunnel доступен не только владельцу'`, `ADAPTER ACCEPT`. Tunnel смотрит `stat -c %a` самой ссылки (777), adapter — `os.stat` цели. Ошибка закрытая: tunnel не стартует, токен не раскрыт. Но причина вводит в заблуждение, а stage кандидата проходит при недоступном tunnel. Ловец: оператор (README требует обычный файл 0600), live.
- **С3 — бюджет времени.** `ADAPTER_TIMEOUT=600` на фазу и `TimeoutStartSec=900` на весь проход меньше внутренних таймаутов adapter'а (`docker build`/`expo export` 3600, `up` 1800). При холодной сборке дольше 600 с build будет RED на каждом тике. `subprocess.run` убивает только adapter, его дети (docker build) продолжают работать. Контрактного бюджета времени нет, длительность реальной сборки не измерена. Ловец: `B --live`/оператор.

Паразитная сложность (050), семья tunnel-клеток b2dd7032d (`tunnel_mode_cases.py` + `tunnel_mode_model.{py,sh}`) одним артефактом:
1. Свойство: И11 «приватный токен 0600» и паритет с adapter, плюс строка приёмки `B --stabs ZHIVYH 0`.
2. Состояние только во временном каталоге, видно в выводе CELL/TUNNEL_STAB.
3. При следующей правке того же свойства вместе меняются tunnel, adapter и одна клетка-семья. Число не выросло.
4. Интерфейс — 4 имени клеток и 4 стаба, работа — 512 режимов × 2 субъекта. Модуль глубокий.
5. Потребители: `B --repo/--stabs/--catalog`, CI-шаг `check:stend-avto-254-family-selftest`. Логика дерева не дублируется: клетки вызывают настоящий `check_tunnel`.

Итог ESSENTIAL. Production-правка 30a8121d6 нового артефакта не вводит: заменён один предикат.

## Батарея и сырой вывод (п.3)

Последовательно, соло. Перед каждым тяжёлым прогоном свой `TMPDIR=$(mktemp -d)` вне /home/harness, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. `B=bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh`.

| Команда | rc | Ключевые строки сырого вывода |
|---|---|---|
| `B --repo .` | 0 | `CELL tunnel-token-mode-parity GREEN` … `CELLS 125 FAILURES 0`; `LIVE_ORACLE_STABS 13 ZHIVYH 0`; `PROMOTION_RESULT_CONTROLS 13 STABS 6 FAILURES 0` |
| `B --installation` | 0 | `VERIFY installed-source-canonical RC 0 STDOUT 'сверка stend-avto: 18/18\n'`; `INSTALL_FILES 18 CELLS 5 FAILURES 0` |
| `B --model` | 0 | `CELLS 125 FAILURES 0` |
| `B --stabs` | 0 | `STABS 44 ZHIVYH 0`; `IMAGE_CLOSURE_FAILURES 0`; `ENVIRONMENT_FAILURES 0`; `AUTH_STABS 25 ZHIVYH 0`; `TUNNEL_STABS 4 ZHIVYH 0` |
| `B --catalog` | 0 | `CELLS 125 STABS 44`; `AUTH_STABS 25`; `TUNNEL_MODES 512 DOMAIN 0000..0777 MASK 0077`; `TUNNEL_CONTROL tunnel-token-private-modes MODES 0400,0600,0700`; `TUNNEL_STABS 4` |
| `B --sintaksis` | 0 | `SYNTAX 0` |
| `python3 -B fixtures/workshop_project/stend_avto_254/context.py` | 0 | `FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0` |
| `bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md` | 0 | `OK` |
| `bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md` | 0 | (пусто) |
| `bash scripts/check_threat_model.sh . contracts/254-stend-avto.md` | 0 | `модель угроз: секция валидна (ЗАЩИЩАЕТ 3 буллет(ов), НЕ ЗАЩИЩАЕТ 5 буллет(ов))` |

Своя мера счётных утверждений. Это другая команда, Python-подсчёт по сырому выводу, а не чтение итоговой строки. В выводе `--repo .`: `CELL_LINES 125 UNIQUE 125 Counter({'GREEN': 125})`. В выводе `--stabs`: `STAB_LINES 44 AUTH_STAB_LINES 25 TUNNEL_STAB_LINES 4 FALSE_FLAGS 0`, то есть ни одного `NAMED_RED False`/`HONEST_NEIGHBOR False`. Числа SDACHA (125/44/25/4, 18 файлов, 5 клеток) подтверждены.

Обманные стабы краснят свои клетки. Мои 3 мутации production в копии, каждая отдельно, откат `git checkout -- ops/` (итог `OPS_CLEAN`):

```
MUTATED seed-swallow-restore (stend_adapter.py: `if primary is None:` → `if False:`)
CELL robot-cleanup-success-restore-failed RED SEED_BROWSER_AFTER_FAILURE,SEED_PRIMARY_EXCEPTION_REPLACED,SEED_PRIMARY_RC_REASON_REPLACED  rc=1
CELL robot-seed-fresh GREEN  rc=0
MUTATED source-failed-no-attempt (stend_avto.py: SOURCE_FAILED без write_attempt)
CELL source-failed RED ATTEMPT_MISSING_OR_FORMAT  rc=1
CELL skip GREEN  rc=0
MUTATED adapter-tunnel-mask-007 (check_tunnel: 0o077 → 0o007)
CELL tunnel-token-mode-parity RED TUNNEL_TOKEN_MODE_0010_ADAPTER_PRIVATE_PREDICATE_REQUIRED,…_ADAPTER_TUNNEL_PARITY_REQUIRED,…  rc=1
CELL tunnel-token-other-read GREEN  rc=0
OPS_CLEAN
```

## НЕ ПРОВЕРЕНО (п.4)

- `B --live` (без config ожидается rc2 NEEDS_ENV) — не запускался.
- Установка/включение на станции, реальные Docker/PG18/Chromium/Brevo/Cloudflare/DNS — не запускались.
- Настоящий `docker compose config` (compose_email_cases.py), полный `verify.py` (перезаписывает evidence.txt — запись в дерево) и `check_sdacha.sh --run` — не запускались.
- `environment_cases.py --repo .` отдельно не запускался: его клетки входят в `B --repo .`.
- `check_zones.sh` по всей истории — по заданию не запускался, сверка ручная.

`.review/` на origin/main по предмету 254: единственный файл `.review/2026-12-12-2542.md`, находка ревьюера Б2 v2, `status: done`, закрыта 123b334c0. Открытых находок владельца по 254 нет.

## Остатки с ловцом (п.5, контракт 192)

- ОСТАТОК: К-16 (seed, R-1000) — не укусил писанное: попытка возврата, сохранение primary, закрытая отметка и отсутствие browser/promote есть в коде (`seed_robot`) и в клетках robot-cleanup-*. Наблюдаемость отметки оператором — совет С1. Ловец: reviewer (этот вызов), оператор на live.
- ОСТАТОК: К-16 (публикация, И3) — не укусил: `rollback_publication` → `discard_candidate` (`stend_avto.py:184-205, 365-369`), двойной отказ описан в README §Публикация п.4 и §Откат. Ловец: live/консультант/оператор восстановления.
- ОСТАТОК: К-08 (secretFile mode в статической seed-клетке) — не укусил: `read_secret` проверяет `mode & 0o077` (`stend_adapter.py:484-500`). Ловец: reviewer.
- ОСТАТОК: К-08 (не-opt-in install) — не укусил: stend-файлы ставит только режим `stend-avto`, enable/start нет. Ловец: reviewer.
- ОСТАТОК: К-08 (image_closure и host-symlink) — не укусил в диффе (bind ro `${BACK_CHECKOUT}/migrations`, `/tests/tools`). Реальный checkout не измерен. Ловец: live.
- ОСТАТОК: К-08 (preflight/verify-install, неразличающие мутации) — не укусил: verify сверяет и sha256, и режим (`install.sh:839-859`). Ловец: reviewer, architect/CI.
- ОСТАТОК: К-13 (argv браузера) — не укусил: в argv `node login_home.cjs <descriptor>`, пароль читается из secretFile внутри пробы (`login_home.cjs:51`), launch args только `--disable-dev-shm-usage`. Ловец: оператор на live.
- ОСТАТОК: К-12 (приватные deploy URL) — не переиспытывался. Ловец: reviewer/live.
- ОСТАТОК: К-10 (повтор seed на той же БД, публичное подтверждение email, возврат provider) — только live. Ловец: оператор до enable.
- НЕ ЗАЩИЩАЕТ «компрометация host/adapter», «корректность auth engine», «доступность tunnel/Expo» — вне суда; ловцы по контракту.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (поиск пуст) — н/п. Станционная обвязка сверена с `ops/server/README.md` §STEND-AVTO — соответствует, кроме неточности, описанной в совете С1 (README:827 «закрытой диагностикой оператора» при том, что штатный путь её не доставляет).

СВЕРКА-АРХИТЕКТУРЫ: контракт — «нет компонента (станционная обвязка вне продукта)». Размещение: ops/server/stend и fixture-семья, сохранено. Новых зависимостей нет (cloudflared — предпосылка оператора). Новых писателей нет: stateDir пишет только рантайм. Новых операций контейнера нет. `bindings.json` не затронут. Долг не расширен. Diff модели отсутствует, L2/L3 нет.

ПРОВОДКА: guard `fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh` существует. Он — барьер именно этого предмета: клетки исполняют ops/server/stend. В CI подключён шагом `check:stend-avto-254-family-selftest` (`registry/ci-steps.tsv`, 15267fbaf).

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Reviewer254g`, rc 0:

```
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer254g	15d680ef190675e65b9e3c3ebd79f19c556513d8
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer254g	15d680ef190675e65b9e3c3ebd79f19c556513d8
```

План: `config/agent_models.json` roles.reviewer=`audit` → tiers.audit.model=`@opus` → `anthropic/claude-opus-5-5`. Факт совпадает.

## Чего недостаёт для done

- Обязательная станционная `B --live --config ABS_JSON` на одноразовом candidate-контуре. Включает свидетельства И10–И12: свежая БД и повтор, публичное подтверждение, возврат provider, письмо Brevo, внешний доступ по постоянному DNS. Без исправления F01 в мобе live честно даёт HOME_FAILED.
- Согласование с консультантом до enable: previewUrl/credentialRef, окно миграции, процедура восстановления при рассогласовании active/upstream ≠ checkpoint (R-0924). Сюда же — операторская процедура для двойного отказа seed (С1).
- Установка/включение оператором после приёмки.
- Приземление orchestrator'ом. Судебная часть v4: adversary вызов 3 accept (`origin/wip/254/adversary:verdicts/adversary/contracts-254-impl-v4-vyzov3.md`) и этот accept на том же OBJECT.
