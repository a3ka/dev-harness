accept
OBJECT=ea43444faf6067c75cda5d00b98b7b67bf799345
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=261; фаза=реализация v2; роль=reviewer; вызов=1; сессия=Rev261a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=ea43444faf6067c75cda5d00b98b7b67bf799345; предыдущий=нет; исключение=нет.

## Решение

accept на OBJECT `ea43444fa`. Контракт `frozen/contracts/261/2` (5cb5d02d1), файл
контракта на OBJECT побайтно равен замороженному (`git diff --stat 'frozen/contracts/261/2^{commit}' ea43444fa -- contracts/261-stend-prodlenie-dopuskov.md` — пусто).
Блокирующих находок нет: область правки в зонах, каждый новый барьер имеет красный прогон
до исправления, проверки не ослаблены под код, батарея и соседи зелёные по моему счёту,
шаг CI семьи 261 исполнен зелёным на точном head носителя. Находки ниже — процесс и советы;
остатки Adv261e Р-1…Р-7 приняты как остаток (политика 229, testFinding=residual): production
на их состояниях честен по моим независимым пробам.

Условие, которое этот accept НЕ снимает: общий прогон CI носителя `50714405869` на head
`3c006083b` на момент суда (2026-12-21T04:19Z) `in_progress` (jobs `legkij`, `ci (l6 …)` идут;
остальные 13 — success/skipped). Land/done — только после его завершения success; CI и дверь
done этим вердиктом не отменяются.

## 1. Область правки и авторы

OBJECT не потомок `2a3a27cc8`: `git merge-base 2a3a27cc8 ea43444fa` = `21b836d61` (land PR #1833).
Поэтому `git diff --stat 2a3a27cc8 ea43444fa` показывает 28 файлов, из них 16 — удаления 263
(contracts/263…, fixtures/…/dver_181_m1_263/, verdicts/critic/contracts-263-v1.md, registry), т.е.
сторона main, а не кандидат: `git log 2a3a27cc8..ea43444fa -- contracts frozen` пуст.
Своя мера дельты — от merge-base и от носителя:

```
$ git diff --stat 21b836d61 ea43444fa | tail -1
 12 files changed, 5575 insertions(+), 63 deletions(-)
$ git diff --stat 2a3a27cc8 3c006083b      # носитель PR #1837 против main
 fixtures/workshop_project/stend_renewal_261/{SDACHA.md, evidence-redcells-survey.txt,
   evidence-v2-lf-cells.txt, evidence-v2-redcells.txt, evidence-v2-redcells2.txt, probe.py,
   reference.py, renewal.schema.json, verify.py}
 ops/server/README.md | 16, ops/server/stend/agent/renewal.py | 122, ops/server/stend/agent/renewal.schema.json | 12
 12 files changed, 5575 insertions(+), 63 deletions(-)
$ git log -1 --format=%P 3c006083b
2a3a27cc85949bdca53635eb423b59c5a2a32a55 ea43444faf6067c75cda5d00b98b7b67bf799345
```

Носитель = merge OBJECT в main `2a3a27cc8`, его дерево против main — ровно дельта OBJECT.

Коммиты и пути (`git diff-tree --name-only -r`), author==committer по имени и почте:

| коммит | %an=%cn | пути | зона |
|---|---|---|---|
| a37058219 | architect | fixtures/…/stend_renewal_261/{SDACHA.md, evidence-redcells-survey.txt, evidence-v2-redcells.txt, probe.py, reference.py, verify.py} | architect ✓ |
| 813bd2946 | implementer | ops/server/README.md, ops/server/stend/agent/renewal.py | implementer ✓ |
| 122715c00 | architect | fixtures/…/stend_renewal_261/{SDACHA.md, evidence-v2-redcells2.txt, probe.py, reference.py, verify.py} | architect ✓ |
| 0fe10f14b | implementer | ops/server/README.md, ops/server/stend/agent/renewal.py | implementer ✓ |
| 7e79ea3a8 | architect | fixtures/…/stend_renewal_261/{SDACHA.md, evidence-v2-lf-cells.txt, probe.py, renewal.schema.json, verify.py} | architect ✓ |
| ea43444fa | implementer | ops/server/stend/agent/renewal.schema.json | implementer ✓ |

README: дельта только внутри раздела «Продление допусков стенда (контракт 261)» (строки 1205–1252),
чужие разделы не тронуты — ПЕРЕСЕЧЕНИЕ 245 соблюдено. Атомарность: каждый коммит — одна
задача круга со ссылкой на предмет (261 v2 + вердикт-основание).

## 2. Красное предъявлено (своя мера, подкопия `git clone --local --no-hardlinks`)

`B --repo <подкопия>` на каждом architect-коммите (production — предыдущий implementer):

```
== a37058219 rc=1
CELL compose-format-no-effects RED EFFECT_BEFORE_VALIDATION
CELL observe-nonjson-constant RED RC_OR_OUTPUT
CELLS 255 FAILURES 2
== 122715c00 rc=1
CELL compose-format-image-empty RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL compose-format-image-null RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL compose-format-image-nonstring RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL compose-format-migration-empty RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL compose-format-migration-null RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL compose-format-migration-nonstring RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL compose-format-command-nonstring-arg RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL compose-format-overlay-is-directory RED EFFECT_BEFORE_VALIDATION
CELL compose-format-overlay-write-failure RED EFFECT_BEFORE_VALIDATION
CELLS 266 FAILURES 9
== 7e79ea3a8 rc=1
CELL line-principalId-lf-tail RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL line-commandId-lf-tail RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL line-candidateDir-lf-tail RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL line-composeFile-lf-tail RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL line-secretFile-lf-tail RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL schema-canon RED SCHEMA_DRIFT
CELLS 291 FAILURES 6
```

Каждый круг: architect красит → implementer зеленит, без касания fixtures (implementer-коммиты
путей в fixtures/ не имеют).

## 3. Проверка не подогнана под код

- Удалённые строки probe.py/verify.py в трёх architect-коммитах (`git show … | grep '^-'`) —
  только перенос перечней в константы (SECRET_MODES, COMPOSE_FORMAT), вынос режима
  `--redcells` и уточнение `check_log` (у `observe-*` — ровно одна запись JSONL, остальные
  клетки сохранили префикс-шум). Ни одно ожидание не ослаблено.
- Тавтологии — своя мера: production `renewal.py` и `renewal-runtime.cjs` подменены вырожденными
  стабами (всегда успех / всегда отказ), четыре сочетания, `B --repo <подкопия>`:
  ```
  stub_prepared+stub_rt_ok   rc=1 CELLS 291 FAILURES 282   green=9
  stub_prepared+stub_rt_fail rc=1 CELLS 291 FAILURES 179   green=112
  stub_refuse+stub_rt_ok     rc=1 CELLS 291 FAILURES 285   green=6
  stub_refuse+stub_rt_fail   rc=1 CELLS 291 FAILURES 182   green=109
  зелёные во всех четырёх: bridge-agent-requires-secret bridge-agent-unread-profile bridge-disabled deploy-config-field schema-canon
  ```
  Все пять — субъекты вне подменённых файлов (adapter/schema; `bridge-disabled` — легаси-ветвь,
  обязана быть зелёной по контракту). Клеток renewal.py/runtime, зелёных на любом коде, нет.
- `--stabs`: 273 строки `STAB … NAMED_RED True HONEST_NEIGHBOR True`, 273 уникальных имени,
  строк с иным значением — 0 (счёт `grep '^STAB ' | grep -v 'NAMED_RED True HONEST_NEIGHBOR True'` пуст).
- reference.py не копирует production: по истории направление обратное — `materialize_private`
  появился в reference коммитом architect `122715c00` (00:13Z) раньше production `0fe10f14b`.
  Production почти дословно повторяет reference (см. совет С-6).

## 4. Сырой вывод контрольных прогонов на OBJECT

`export TMPDIR=$PWD/tmp/j VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`,
по одному, `nice -n 10`; счёт строк — моей командой (`wc -l`, `grep -c`, `sort -u`), не по сводке:

```
B --repo .     rc=0 lines=292 green=291 red=0 uniq=291   CELLS 291 FAILURES 0
B --model      rc=0 lines=292 green=291 red=0 uniq=291   CELLS 291 FAILURES 0
B --stabs      rc=0 lines=566 (291 CELL, 273 STAB)       STABS 273 ZHIVYH 0 / CELLS 291 FAILURES 0
B --catalog    rc=0 lines=565 (291 CASE, 273 STAB)       CELLS 291 STABS 273
B --sintaksis  rc=0 (пустой вывод)
stend_agent_257/red_stend_agent_257.sh --repo .  rc=0 cell=231 green=231   CELLS 231 FAILURES 0
stend_avto_254/red_stend_avto_254.sh --repo .    rc=0 CELL GREEN=125        CELLS 125 FAILURES 0
                                                 LIVE_ORACLE_STABS 13 ZHIVYH 0; PROMOTION_RESULT_CONTROLS 13 STABS 6 FAILURES 0
cmp ops/server/stend/agent/renewal.schema.json fixtures/workshop_project/stend_renewal_261/renewal.schema.json  rc=0
bash scripts/check_provodka.sh --grammar . contracts/261-…md   rc=0
bash scripts/check_threat_model.sh . contracts/261-…md         rc=0  (ЗАЩИЩАЕТ 4, НЕ ЗАЩИЩАЕТ 5)
bash scripts/check_spec_ready.sh . contracts/261-…md           rc=0  OK
bash scripts/check_sdacha.sh . contracts/261-…md --run         rc=1  ОТКАЗ: строка 11: фактический rc=0 ≠ заявленного 1: … --repo .   (см. С-4)
```

254 включает install/verify-stend-avto в одноразовом адресате: инвентарь содержит
`agent/renewal.py`, `agent/renewal-runtime.cjs`, `agent/renewal.schema.json` (строки MODE) —
приёмочная строка «install.sh stend-avto / verify-stend-avto … сохраняют штатный инвентарь» исполнена.

CI носителя PR #1837, head `3c006083b`:
```
gh api repos/a3ka/dev-harness/actions/jobs/156516852757 → head_sha 3c006083bccffa5fc9f10d6bc9bcbb716e7a4dd5, conclusion success
лог job (ci l7): 11824 «+ bash scripts/gen_ci_steps.sh --check && … red_stend_renewal_261.sh …»
                 12116 CELLS 291 FAILURES 0 / 12390 STABS 273 ZHIVYH 0 / 12682 CELLS 291 FAILURES 0
                 13247 CELLS 291 STABS 273 / 13248 замер: check:stend-renewal-261-family-selftest 18
run 50714405869: status in_progress (legkij, ci l6); прежние прогоны ветки (d46bc498c, 34d1a708a) success
```

## 5. Реализация против §Предмет (чтение кода + свои пробы)

Пробы `tmp/j/rev_probe.py`, `tmp/j/rev_probe2.py` (импорт production `renewal.py`, свой мини-мир,
своё сравнение дерева по режиму и байтам), rc=0:

```
R1 fresh-nested       rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0 []      # отказ записи 2-го файла
R1 existing-empty     rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0 []      # путь adapter.stage (каталог уже есть)
R1 existing-foreign   rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0 []
R2 symlink-at-overlay         rc=1 COMPOSE_FORMAT diff=[] outside='foreign'
R2 dangling-symlink-runtime   rc=1 COMPOSE_FORMAT diff=[]
R2 fifo-at-overlay            rc=1 COMPOSE_FORMAT diff=[]
R2 existing-dir-0755          rc=0 PREPARED cand_mode=0o700
R2 whitespace-image           rc=1 COMPOSE_FORMAT diff=[] (каталога нет)
R2 api-not-dict               rc=1 COMPOSE_FORMAT diff=[] (каталога нет)
R2 candidate-is-symlink-to-dir rc=0 PREPARED (файлы в цели; см. Adv261e «Наблюдения»)
OBS honest-tick               (0, 'RENEWAL: OBSERVED\n', '')    # time=2000, since=2000: граница >=
OBS since-after               (1, 'RENEWAL: TICK_NOT_OBSERVED\n', '')
OBS missing-log               (2, 'RENEWAL: LOG_FILE\n', '')
OBS dup-time-key              (0, 'RENEWAL: OBSERVED\n', '')   # Р-5
OBS non-utf8-noise-then-tick  (1, 'RENEWAL: INTERNAL_ERROR\n', '')  # С-1
OBS no-log-arg                (1, 'RENEWAL: INTERNAL_ERROR\n', '')  # С-2
PREP honest (0, 'RENEWAL: PREPARED\n', '')
UID overlay 1004:1005 1004:1005 secret_owner 1004:1005 proc 1004:1005
LEAK overlay has password False has renewalUrl False
MODES 0o700 0o600 0o600
LF principalId (1, 'RENEWAL: SECRET_FORMAT\n', '') dir_created False
LF commandId   (1, 'RENEWAL: SECRET_FORMAT\n', '') dir_created False
```

По инвариантам (код `ops/server/stend/agent/renewal.py`, `renewal-runtime.cjs` на OBJECT):
- И1: `CREATE ROLE "${name}" LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS NOINHERIT PASSWORD '<SCRAM verifier>'`
  только при отсутствии роли; `GRANT brokeros_service_renewal … WITH ADMIN FALSE, INHERIT FALSE, SET TRUE`;
  аудит — ровно одно членство с точным именем, все флаги; несоответствие → ROLE_NOT_MINIMAL без
  REVOKE/ALTER; имя ограничено `^[a-z][a-z0-9_]{0,62}$` до интерполяции, verifier — base64/`$:` без
  кавычки. Соблюдено (настоящий PG — К-12 ниже).
- И2: overlay несёт только `secrets.file` (локатор), команды и `user`; `environment` есть лишь у
  `renewal-bootstrap` и это `MIGRATION_DATABASE_URL`, взятый из base Compose (не новый URL). Runtime
  `start()` ставит ровно четыре SERVICE_*, удаляет MIGRATION_DATABASE_URL, execve исходной
  команды; пароль в SQL — только verifier. Соблюдено.
- И3: порядок `prepare` — схема config → приватный секрет (rc2 SECRET_FILE / rc1 SECRET_FORMAT) →
  полная валидация base Compose и подготовка обоих payload → `materialize_private` с откатом;
  одна строка закрытого алфавита, stderr пуст. Соблюдено (R1/R2 выше).
- И4: `api.depends_on renewal-bootstrap: service_completed_successfully`, bootstrap ждёт
  role-bootstrap; исходная команда (257 stand-entry) оборачивается `api -- *original`.
  Соблюдено (клетки bridge-* и мои R2/PREP).
- И5: `msg ==` точное, `time` int/float не bool, конечное (`parse_constant`/`parse_float`), `>= since_ms`,
  `renewed` непустой список с router-записью со scopeId/untilAt. Соблюдено.
- Строгий JSON config/secret: `object_pairs_hook=strict_pairs`, мусор после JSON отвергает `json.loads`.
- Раздельность DSN: разные decoded LOGIN, одинаковый path — в Python и в runtime `load()`.

## Находки

Блокирующих — 0.

П-1 (процесс, оркестратор; не блок OBJECT, обязательно до done). FAIL-вердикты Adv261b, Adv261d,
Adv261e не закоммичены ни в одну ветку origin: `origin/wip/261/adversary` содержит только
`verdicts/adversary/contracts-261-impl-v2.md`, созданный `895b9ced8` (Adv261f accept, 113 строк
вставки, файл новый); ветки `wip/261/{a261v2,arbiter,critic,f2,fix,g2,impl,v2fin}` — только
critic/arbiter-вердикты. Текст Adv261e живёт лишь в `/tmp/dev-harness-verify/v261c/contracts-261-impl-v2.md`
(вне репозитория). Adv261f сам записал, что Р-1…Р-7 ему недоступны. Задание reviewer утверждало
обратное («вердикты на origin/wip/261/adversary»). Требуется материализация трёх FAIL-вердиктов
под отдельными именами; остатки Р-1…Р-7 зафиксированы ниже в этом файле, чтобы очередь architect
не зависела от /tmp.

П-2 (процесс, наблюдение владельцу/оркестратору). Production v1 (`89c806f11`, `82cf7a6a3`,
implementer) вошла в main носителем заморозки `5cb5d02d1` (`frozen/contracts/261/2`) до суда
adversary/reviewer: `git merge-base --is-ancestor 89c806f11 5cb5d02d1` rc0, `--first-parent` main
содержит `5cb5d02d1`. Порядок контракта «… → adversary/reviewer → поставка» нарушен по времени
слияния, не по содержанию: этот accept покрывает всю production 261 на OBJECT (v1 + v2), а не
только дельту.

С-1 (совет). `observe`: невалидный UTF-8 в любой строке лога → `INTERNAL_ERROR` rc1 даже при
последующем корректном тике (`UnicodeDecodeError` при итерации файла вне внутреннего `try`).
Отказ закрытый, ложного OBSERVED нет; обязательства терпеть невалидную кодировку контракт не
содержит. Простейшая форма — `open(path, errors='replace')` или `rb` + построчный decode.

С-2 (совет). `observe` без `--log-file` → `INTERNAL_ERROR` (open(None) → TypeError), хотя соседний
`prepare` без `--config` даёт `CONFIG_FORMAT`. В алфавите, не нарушение.

С-3 (совет, К-12). `user` overlay — `os.getuid():os.getgid()` процесса prepare, а README:1221–1222
говорит «uid:gid владельца файла». Для непривилегированного процесса совпадает (маска 0077 +
успешное чтение ⇒ владелец), проба: `secret_owner 1004:1005 = proc 1004:1005`. Под root overlay
получил бы `0:0`; контракт отдаёт совпадение UID оператору — остаток, не блок.

С-4 (совет, architect). SDACHA.md — красный checkpoint круга 3: дверь `ProductionRedCheckpoint`
ждёт rc1, на OBJECT `check_sdacha.sh --run` rc1 «фактический rc=0 ≠ заявленного 1». Это
pre_critic-дверь (done_contract её не зовёт), лист сам оговаривает переход к rc0; при следующей
правке семьи — привести лист к пост-реализационному состоянию.

С-5 (совет, 050). verify.py набирает по флагу на круг (`--redcells`, `--lf-cells`,
`--observe-survey`) и по evidence-файлу (+5072 строки сырого вывода). Одна форма
`--red-before <клетки>` покрыла бы все три; в приёмке потребителя у этих флагов нет.

С-6 (совет). production ≈ reference (те же функции и ветви, переименования). Независимость
батареи держится на оракулах probe.py, зафиксированных до субъекта (моя проба тавтологий выше это
подтверждает), а не на reference; общие слепые зоны (Р-1…Р-4) у них общие.

## Паразитная сложность (050), по артефактам диффа

- `renewal.py: materialize_private/rollback_private` — (1) И3 «отказ без эффектов» при отказе записи второго файла; (2) состояние явное: снимки в аргументах, исход — rc/строка; (3) 1 файл (+README); (4) интерфейс 2 аргумента против отката файлов/каталогов/режимов — глубокий; (5) потребитель — клетки compose-format-overlay-*; ESSENTIAL.
- `renewal.py: finite_number` + строгий разбор observe — (1) И5 «не свидетельство»; (2) нет состояния; (3) 1; (4) мелкий, но равен свойству; (5) observe-nonjson-constant; ESSENTIAL.
- `renewal.py: проверки image/migration/command/api dict` — (1) И3 COMPOSE_FORMAT до эффектов; (2) нет; (3) 1; (4) —; (5) compose-format-*; ESSENTIAL.
- `renewal.schema.json: $ → (?![\s\S])` ×6 — (1) «пути без CR/LF/NUL», формы id; (2) нет; (3) 2 файла (канон + копия) — побайтовое равенство требует контракт; (4) —; (5) line-*, schema-canon; ESSENTIAL.
- `README 261 (+12 строк)` — описание отказов/отката; потребитель — оператор; ESSENTIAL.
- `probe.py клетки/стабы (семья 255→291 / 248→273)` — (1) К-08/К-09/К-10; (2) мини-мир на клетку, явно; (3) probe.py+reference.py; (5) `B` в CI; ESSENTIAL.
- `verify.py --redcells/--lf-cells/--observe-survey` + 4 evidence-файла — (1) свидетельство красного-до (SDACHA); (3) +1 флаг и +1 файл на круг — выросло; (4) интерфейс растёт быстрее функции; (5) потребителя в приёмке/CI нет; ACCIDENTAL — совет С-5 (более простая форма названа, но блок не даёт: строки приёмки на неё не опираются).

СВЕРКА-СТАНДАРТОВ: AGENTS.md dev-harness не объявляет документ архитектуры и стандарт кода (`git grep -E 'ARCHITECTURE\.md|CODING-STANDARDS' ea43444fa -- AGENTS.md` пуст) — сверять не с чем; станционная обвязка ops/server.
СВЕРКА-АРХИТЕКТУРЫ: контракт «АРХИТЕКТУРА: нет компонента»; `bindings.json`/модели в дереве нет (`git ls-files | grep bindings.json` пуст). Размещение — внутри существующего ops/server/stend/agent/; новых зависимостей нет (jsonschema, PyYAML, node:crypto, pg из образа уже использовались 254/257); писатель файлов кандидата — только `prepare`; операций Docker/PG станция в prepare не выполняет; долг не расширен; diff модели — нет (уровень —).
СВЕРКА-ПРОВОДКИ: role-канал `roles/orchestrator.md:296` «До done/тега прогони done_contract.sh; ручной git tag done/… — обход гейта.» существует на OBJECT; ПРОВОДКА-ЭНФОРСМЕНТ обоснован (новой поведенческой нормы нет). CI-шаг `check:stend-renewal-261-family-selftest` есть в main (`registry/ci-steps.tsv:315`, `ci-zamery.tsv:8`, `ci.yml` lane l7; PR #1833 MERGED → 21b836d61) и исполняет `--repo . / --stabs / --catalog / --sintaksis`; исполнение на head носителя доказано логом job (выше).

## Остатки контракта (192): ловец reviewer

ОСТАТОК: К-13 (привилегированный доступ, изменение secret после prepare) — не укусил: runtime `load()` (renewal-runtime.cjs:32–54) заново проверяет ровно четыре поля, URL-канон, LOGIN, пароль, principal/command при каждом bootstrap/api; изменение файла после prepare даёт SECRET_FORMAT, не обход. Дубликат ключа JS `JSON.parse` принимает (последний) — граница «операторский файл после prepare», вне обязательств.
ОСТАТОК: К-03 (семантика продукта190, истёкшие допуски) — не укусил: станция продукт не меняет, observe требует router-записи в штатном тике, таймер не форсирует.
ОСТАТОК: К-12 (настоящие PG-права и bind UID) — не укусил по коду: DDL/GRANT/аудит минимальны и fail-closed (§5 И1); UID = процесс prepare = владелец файла при непривилегированном запуске (С-3). Настоящий PG18 audit — NOT_RUN до слова владельца.
ОСТАТОК: К-06 (настоящий hourly tick) — не укусил; NOT_RUN до разрешённой выкладки.
ОСТАТОК: К-13 (логирование секрета продуктом/PostgreSQL) — не укусил в обвязке: в SQL только SCRAM verifier, вывод станции — закрытый алфавит; `MIGRATION_DATABASE_URL` в env renewal-bootstrap — прежнее значение base Compose 254, не новый секрет. Аудит логирования PG — оператор.

## Остатки Adv261e Р-1…Р-7 (testFinding=residual; очередь architect, ловец reviewer)

Источник — вердикт Adv261e вне git (`/tmp/dev-harness-verify/v261c/contracts-261-impl-v2.md`, §Остатки), см. П-1.
- Р-1 — откат новых файлов/созданных каталогов без различающей клетки (мутанты rollback-skip-unlink-new-file, rollback-skip-rmdir-created, created-always-empty зелёны). Production честен на этих состояниях (мои R1: fresh-nested, existing-empty — путь adapter.stage, existing-foreign → diff=0). Не укусил production; остаток теста: нужна клетка «отказ записи 2-го файла» из состояний «каталога нет / есть пустой / вложенные родители».
- Р-2 — 9 наблюдаемых отличий без клетки (ссылка/FIFO на месте файла, chmod каталога 0700, whitespace image, api не dict, observe time=true …). Production честен (мои R2). Остаток теста.
- Р-3 — клетка `compose-format-overlay-write-failure` привязана к `os.open` (ложный красный на честном `write_bytes`/`open`). Production не затронут; остаток теста К-14 — впрыск отказа, независимый от примитива (RLIMIT_FSIZE).
- Р-4 — нестабильный inode-предикат, mtime каталога после отката; обязательства нет. Остаток.
- Р-5 — дубликат `time` в JSONL → OBSERVED (подтверждено: `OBS dup-time-key (0, OBSERVED)`). И5 требует структуры тика, не отказа на дубликат в логе продукта; не нарушение. Остаток.
- Р-6 — KeyboardInterrupt/SystemExit посреди материализации; контракт 261 прерываний не называет; повтор сходится. Остаток.
- Р-7 — двойной отказ (запись + откат) в испорченном окружении. Остаток.
Все семь — замечания к тесту при честной production; приняты как остаток, не FAIL.

## NOT_RUN

Docker, PG18, bind UID, настоящий тик, живой стенд — по контракту вне поставки (до слова владельца).
Полный CI репозитория локально не запускался; общий run носителя в момент суда не завершён (см. Решение).

## МОДЕЛЬНЫЙ СЛЕД

`bash scripts/models_actual.sh --tsv --bind --session Rev261a` rc=0:
```
reviewer	anthropic/claude-opus-5-5	allowed	Rev261a	ea43444faf6067c75cda5d00b98b7b67bf799345
reviewer	anthropic/claude-opus-5-5	allowed	Rev261a	ea43444faf6067c75cda5d00b98b7b67bf799345
```
