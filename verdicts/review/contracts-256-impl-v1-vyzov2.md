accept
OBJECT=47ddaa6eead3161a871f85d18b7e007bd04d9d44
СУД: repo=dev-harness; предмет=256; фаза=реализация v1; роль=reviewer; вызов=2 (узкий исправительный); сессия=Reviewer256b; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=47ddaa6eead3161a871f85d18b7e007bd04d9d44; предыдущий=FAIL Reviewer256a (vyzov1, OBJECT cd386e377)

## Решение

accept. Б1 из vyzov1 закрыт, и это видно по поведению двери. Относительный и абсолютный `ARCHITECTURE_ROOT` одного клона дают одинаковый исход. Относительный `.clone` из lock тоже. Старый ABI с относительной формой не изменился. Production-дельта — только абсолютизация корня и шапка. Все регрессии зелёные: прогнал их сам, по одной. Красная клетка relative-root на BASE красна. Блоков нет. Новые находки С3 (совет, production) и С4 (остаток теста, очередь architect) записаны в `.review/2026-12-14-2562.md` (status: ready).

Модель-план: `config/agent_models.json` roles.reviewer → anthropic/claude-opus-5-5. Модель-факт: `bash scripts/models_actual.sh --tsv --bind --session Reviewer256b` rc0 → `reviewer	anthropic/claude-opus-5-5	allowed	Reviewer256b	47ddaa6eead3161a871f85d18b7e007bd04d9d44`.

Окружение прогонов: `TMPDIR=/tmp/tmp.JVKArDfyOh` (системный `mktemp -d`, разрешено заданием), `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Тяжёлые прогоны шли последовательно, по одному. Пробу я написал сам: `/tmp/dev-harness-verify/rev256b/relroot2.py` (лежит вне копии). Она строит `probe.world` семьи, запускает дверь копии с `--model-only`, TMPDIR двери на другой глубине (`<base>/door-tmp/deep`) и сверяет fingerprint донора и продукта до и после.

## Таблица

| Пункт | Итог | Доказательство (команда → rc, сырой вывод) |
|---|---|---|
| Б1 (vyzov1) | ЗАКРЫТ поведением | relroot2 на OBJECT: `abs` RC 0 CHECK_CALLS 1 TRUST_FLAG True; `rel '../donor model'` RC 0 CHECK_CALLS 1 TRUST_FLAG True; `lock-rel` RC 0; `lock-abs` RC 0; `legacy-rel`/`legacy-lock-rel` RC 0 TRUST_FLAG False. Везде TMP_LEFT [] и DONOR_PRODUCT_SAME True. На BASE (скрипт cd386e377 в копии): `rel` и `lock-rel` → RC 2 CHECK_CALLS 0 `ARCH_NOT_EVALUATED` |
| Граничные пути | зелёные, кроме С3 (совет) | `rel-dotdot '../candidate project/./../donor model'` RC 0; `rel-symlink '../link donor'` RC 0; `abs-symlink` RC 0; `rel-missing` RC 2 CHECK_CALLS 0 `ARCH_PIN: клон модели не найден` (отказ 187 до trust, check не вызывается); `no-root-at-all` RC 2 CHECK_CALLS 0 `ARCH_PIN: … не задан`; `dash-name '-donor'` RC 2 при `legacy-dash-name` RC 0 → **С3** |
| Приоритет источников | прежний | `env-empty-lock-rel` (ENV='' → clone из lock) RC 0; `prio-env-rel-lock-bogus` (ENV валиден, clone=/nonexistent) RC 0; `prio-env-bogus-lock-ok` (ENV несуществующий, clone валиден) RC 2 `ARCH_PIN: клон модели не найден: ../no such model`, то есть ENV старше lock |
| cwd двери ≠ cwd продукта | один смысл | `cwd-base-rel` (cwd=base, `--repo` продукт, ENV='donor model') RC 0; `cwd-base-lock-rel` RC 0 |
| CDPATH | не меняет разрешение | `cdpath-tmp-rel` (CDPATH=/tmp) RC 0; `cdpath-decoy` (CDPATH на каталог с одноимённым посторонним репо) RC 0 CHECK_CALLS 1. Мутант без `CDPATH=""` → `cdpath-decoy` RC 2, при этом `B --repo . --case relative-root` остаётся rc0 GREEN → **С4** (остаток теста) |
| Красная клетка на BASE | отличает | `git checkout cd386e377 -- scripts/check_architecture_contract.sh`: `B --repo . --case relative-root` rc1 `CELL relative-root RED RELATIVE_PATH_EQUIVALENCE,RC,RESULT,CHECK_NOT_CALLED_ONCE SUBJECT_RC 2`; `--case relative-lock-clone` rc1 RED (те же причины); `--case legacy-relative-root` rc0 GREEN; `--case pinned` rc0 GREEN; откат `git checkout HEAD -- …`, `git diff --quiet HEAD` → CLEAN |
| Дельта production | только абсолютизация и шапка | `git diff cd386e377 47ddaa6ee -- scripts/check_architecture_contract.sh`: +4 строки шапки (:113-117) и +13 строк в `arch187_trust_prepare` (:721-733): `root="$(CDPATH="" cd "$root" 2>/dev/null && pwd -P)" \|\| { ARCH_NOT_EVALUATED; return 2; }` перед `git init/fetch`. Других изменений нет. Все `cd` двери выполняются в подшелле (grep `\bcd\b`), поэтому cwd между `arch187_model_prepare` и `arch187_trust_prepare` один и тот же |
| Зоны | соблюдены | `git log --format='%h %an' cd386e377..47ddaa6ee`: ae4fd88a0 architect (8 файлов семьи approval_trust_256), da52a08b2 implementer (только `scripts/check_architecture_contract.sh`), 47ddaa6ee architect (SDACHA.md, evidence.json, evidence.txt). Красные клетки architect закоммичены ДО production implementer; 47ddaa6ee probe/build не трогает |
| shellcheck 0.11.0 | те же 3, новых нет | HEAD: SC2034:198, SC2020:952, SC2317:1519 (rc1); cd386e377: SC2034:194, SC2020:935, SC2317:1502 (rc1). Сдвиг +4 от шапки и +13 от вставки |
| Контракт | не тронут | `git rev-parse 'frozen/contracts/256/1^{commit}'` = cd681ed6f55328ba573a8e61d8413c2235b458c7; `git diff --stat cd681ed6f 47ddaa6ee -- contracts/` пуст; cd681ed6f — предок OBJECT |
| `B --repo .` | rc0 | 20 строк `CELL … GREEN` (relative-root, relative-lock-clone, legacy-relative-root, legacy-relative-lock-clone SUBJECT_RC 0), `CELLS 20 FAILURES 0` |
| `B --model` | rc0 | `CELLS 20 FAILURES 0` |
| `B --stabs` | rc0 | 11 строк `STAB … NAMED_RED True HONEST_NEIGHBOR True`, среди них `trust-fetch-relative-root CASE relative-root … ERRORS RELATIVE_PATH_EQUIVALENCE,RC,RESULT,CHECK_NOT_CALLED_ONCE SUBJECT_RC 2`; `STABS 11 ZHIVYH 0` |
| `B --catalog` / `--sintaksis` | rc0 / rc0 | `CELLS 20 STABS 11` / вывод пустой |
| `context.py` | rc0 | `FROZEN 231 SOURCES 142 INTERSECTIONS 338 MISSING 0 EXTRA 0` |
| `verify.py` | rc0 | context/catalog/sintaksis/model/stabs/production-after-implementation/spec/grammar/threat/precision/provodka-done/ceilings/chk235-local/sdacha — все `RC 0 EXPECTED 0`, `AUTHOR_FAILURES []`. Перегенерированные evidence.json/evidence.txt совпали с закоммиченными по rc и итоговым строкам; после прогона откатил `git checkout HEAD -- evidence.*` |
| `check_sdacha --run` | rc0 ×2 | `SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700` → `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=1)` rc0. С швами из текста frozen-контракта `1500/3000` → то же, rc0 |
| Сохранение 187 | rc0 | `red_architecture_process_187.sh --repo .` → `CELLS=161 STABS=0 FAILURES=0` (409 с) |
| Сохранение 226 | rc0 | `red_arch_door_profile_key_226.sh --repo .` → `KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0` (132 с) |
| `--pinned kit24` | rc0 | `ok   check --base: rc 0, requiredModelGate PASS; …`, `ARCH_187A_OK`, `REAL_PIN 0609cecf3417a7b66cdc3d4597e5ab56271a40ca RC 0`. kit24 до и после: `status --porcelain` 0/0, md5 `for-each-ref` fd2fbac5…/fd2fbac5… |
| С1/С2 (vyzov1) | записаны остатками | SDACHA.md §«Остатки с ловцами»: «С1 reviewer: … ловцы reviewer/consultant. Новых клеток нет.», «С2 reviewer: наследование GIT_DIR … ловцы reviewer/consultant». В коде не менялись: они советы, не блоки |
| `.review/2026-12-14-2561.md` | Б1 закрыт; С1, С2 открыты как советы-остатки | Б1 — закрыт поведением (строки выше). С1 и С2 код не исправлял, они записаны в SDACHA остатками с ловцами. Закрытие файла после ленда — за оркестратором |

## Находки этого вызова

| ID | Класс | Место | Суть |
|---|---|---|---|
| С3 | совет, production (не блок) | `scripts/check_architecture_contract.sh:730` | Перед значением в `cd "$root"` нет `--`, поэтому корень `-donor` даёт rc2 на современном pin и rc0 на legacy. На настоящем pin №24 (в kit24 есть `package-lock.json`) `arch187_model_prepare` (`:335` `cmp`, `:345` `cd`) отказывает в таком корне ещё до кода 256: собственная проба `cmp -s g -d/f` → rc2, `cd "-d/"` → rc2. Значит, на достижимом реальном состоянии прежний смысл сохранён. На cd386e377 этот случай тоже давал rc2, так что исправление Б1 его не внесло. Простая форма — `cd -- "$root"` |
| С4 | ОСТАТОК теста (testFinding=residual), очередь architect | `probe.py:evaluate` | Очистку `CDPATH=""` батарея не закрепляет: мутант без неё переживает `--case relative-root`. Моя проба `cdpath-decoy` его ловит (rc2). Production на OBJECT корректен |

Полные формулировки — в `.review/2026-12-14-2562.md`.

## Подгонка проверок

Новые ожидания взяты из И1 («Clone из lock и ARCHITECTURE_ROOT сохраняют прежний смысл», «значения путей не специальные случаи»), а не из кода. Относительная клетка обязана дать тот же rc/stdout/stderr, что абсолютный запуск в том же мире (`RELATIVE_PATH_EQUIVALENCE`), а также rc0 и один вызов check. Соседи legacy-* держат прежний ABI. Порядок коммитов: красное (ae4fd88a0) → production (da52a08b2) → лист/evidence (47ddaa6ee). source.json дополнен только 4 клетками и 1 связью, pin и census прежние (`context.py` FROZEN 231 / MISSING 0 / EXTRA 0). Ослаблений нет.

## Остатки с ловцами (192)

- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.1 (компрометация Git/Node/PATH/кода pin, доверенный lock) — не укусил. Дельта добавляет только `cd`/`pwd -P` к уже доверенному значению корня. Место — `:730`.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.2 (ложь издателя) — не укусил: дельта не касается канала.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.3 (same-uid TOCTOU) — не укусил: подмена между `cd`/`pwd -P` и `fetch` равносильна подмене клона, это прежняя граница.

## Проводка, сложность, сверки

ПРОВОДКА: guard — `scripts/check_architecture_contract.sh`, это барьер самого предмета. Дельта ПРОВОДКУ не меняет.

Паразитная сложность (050), по артефактам дельты:
- Абсолютизация корня (`:721-733`, production). (1) И1, один смысл пути. (2) Новых состояний нет: локальный `root`, отказ явный через `ARCH187_REFUSAL`/rc2. (3) Файлов, меняемых вместе, по-прежнему 1+эталон build.py. (4) Интерфейс не вырос. (5) Потребитель — клетки relative-*. ESSENTIAL.
- Клетки relative-root/relative-lock-clone/legacy-relative-* и стаб trust-fetch-relative-root (одна семья фикстур). (1) И1 и закрытие Б1. (2) Состояние — временный мир, явно через TMPDIR. (3) probe/build/source.json, как и у прежних клеток. (4) Каталог вырос на 4+1 при новом свойстве. (5) Потребители — B --repo/--model/--stabs и CI-шаг семьи. ESSENTIAL.
- `context.py --refresh-catalog`. (1) Нужен, чтобы расширить каталог cells/links без перезахвата frozen-census. (2) Пишет source.json только при явном флаге, проверка дрейфа после этого сохраняется. (3) 1 файл. (4) +1 флаг. (5) В строке приёмки потребителя нет, есть потребитель в процедуре SDACHA. Без нового свойства контракта — совет: ACCIDENTAL-кандидат, не блок, потому что нет более простой формы, проходящей те же строки.
- `verify.py --independent`. (1) Перегенерация evidence до ремонта production. (2) Состояние явное. (3) 1 файл. (4) +1 флаг. (5) В строке приёмки потребителя нет, есть в процедуре SDACHA. Совет того же класса, не блок.
- `verify.py` швы 1500/3000 → 1800/2700. Это расходится с текстом приёмки контракта (1500/3000). Я прогнал оба набора, rc0 и там и там, поэтому расхождение не скрывает красного. Наблюдение, не находка.

СВЕРКА-СТАНДАРТОВ: н/п — AGENTS.md станции не объявляет docs/ARCHITECTURE.md / docs/CODING-STANDARDS.md.
СВЕРКА-АРХИТЕКТУРЫ: в контракте `АРХИТЕКТУРА: н/п` (станционная дверь). Размещение — один production-файл в зоне implementer. Зависимости — только закреплённый модуль модели. Писатели, операции и bindings.json н/п. Долг не расширен. Diff модели нет, L2/L3 не затронуты.
sourceCanon не объявлен (996 н/п). `.review/` копии OBJECT: файлов `status: ready/partial` по 256 нет (grep `contracts/256-|^subject: 256` пуст).

## NOT_RUN

- Сеть: CI run 49267676177 и PR #1788 не проверял (сети нет).
- Продуктовые репозитории и живой `merge_architecture_pr.sh` (252 в дельте не менялся).
- Относительный `ARCHITECTURE_ROOT` на настоящем kit24: `--pinned` берёт абсолютный путь, а относительную форму я судил на синтетическом мире.
- Достижимость вызова двери с экспортированным GIT_DIR (С2) по-прежнему не установлена.
