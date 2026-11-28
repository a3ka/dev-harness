FAIL
OBJECT=80d3c5bbb65d04d228f04be7c4caee56f87450e3
СУД: репо=dev-harness; предмет=231; фаза=реализация; роль=reviewer; вызов=1 (полный); сессия=Rev231; модель-факт=anthropic/claude-opus-5-5 (метаданные станции, поле Model); авторы — implementer (Impl231Native/231x/231y), architect (Architect231/231b/231c/231x/231y/231z), orchestrator (CI), owner (.github/actions/pin-jsonschema); предыдущие адверсарные: 2c79ce400 FAIL, archive/231/adversary-v2-fail-fcbf13aff FAIL, archive/231/adversary-v3-fail-977ab1c7c FAIL

# Reviewer 231 — совместимость done-двери с доской 224, реализация, вызов 1 (полный)

**БЛОКИРУЕТ: да — 5 блоков, Б-1…Б-5.** Находки с местами и сырым выводом — в `.review/2026-11-28-2311.md` (`status: ready`).

Сама дверь честна. Мера, которая это показывает:

- `B --repo .` даёт 110/0.
- `--stabs` даёт 30/82, живых 0.
- Регресс 224 `--repo .` даёт 100/0.
- На настоящем дереве main ни один ранее выбиравшийся accept не потерян. Новые отказы — только по грамматике frozen 231.

FAIL ставлю не за логику двери. Если влить OBJECT, CI main покраснеет в соседях: 223, 992, `--model` 224, ci-parity, шард ap2. CI PR #1456 на этом OBJECT уже красен теми же причинами. Версия ведущей «красные heavy-lanes = нет jsonschema 4.26.0» объясняет максимум ap2. Остальные причины другие (Б-1…Б-3).

- Б-1 — architect → v+1 231. Соседние батареи ставят дверь копией одного `scripts/`. При TMPDIR вне Git-чекаута (так в CI) они получают `done: DONE_FORMS_CONFIG`: 223 rc 2, 992 `failures=3`. На main те же прогоны зелёные.
- Б-2 — architect → v+1 231. CI-шаг 224 гоняет `--model`, а эталон 224 не обновлён под DUPLICATE: `KLETKI 100 KRASNYH 2`.
- Б-3 — orchestrator/owner. `check:ci-parity` rc 1, расхождений 3, все от `pin-jsonschema`. На main rc 0.
- Б-4 — orchestrator/owner. ap2: у `done_contract/case_verdikt_fail.sh` нет положительного контроля. [INFERENCE] Причина: `--user`-установка jsonschema под `env -i HOME=…`.
- Б-5 — orchestrator. Переход R-0162 не оформлен. На origin нет `frozen/contracts/224/2`, `201/2`, `231/1`. Строки слова владельца в 224/201 нет.

Советы: С-1 (226 `вызов=аттестат` → CONFLICT; аттестат 231 обязан нести канонический `вызов=N`), С-2 (114 DUPLICATE, сведения), С-3 (устаревший замер 445 с), С-4 (свои живые мутанты, К-08).

## Область правки

Команда: `git diff --stat origin/main...OBJECT`. Merge-base — `dc66ff6a3` (в main). Сейчас origin/main = `614ab81ef`, это 6 коммитов поверх базы; ни один не трогает `scripts/done_contract.sh` (`git diff --stat dc66ff6a3 origin/main` — 4 файла 196/147). 57 файлов, +34212/−136. Файлы по авторам (`git diff-tree` каждого коммита `origin/main..OBJECT`):

| Автор | Файлы | Зона |
|---|---|---|
| implementer (6ea7037b2, ea00f7273, 186d524e9) | только `scripts/done_contract.sh` | ЗОНА implementer 231 ✓ |
| architect (231) | `contracts/231-…`, `fixtures/…/done_round_compat_231/`, `config/done_forms{,.schema}.json`, `contracts/224-…`, `contracts/201-…`, `fixtures/…/svezhest_verdikta_done_224/probe.py` | ЗОНА + ПЕРЕСЕЧЕНИЯ architect 231 ✓ |
| architect (201: 7cf6e14c4, 770f96ee5, a701de6c7, 70da6f9a4, 3bcd2e3ab) | `fixtures/…/done_dver_soderzhatelnaja_201/{SDACHA.md,matrix_996_201*.py}` | ЗОНА architect 201 (`contracts/201-…:151`) ✓ |
| critic | `verdicts/critic/contracts-{231-v1,224-v2,201-v2}.md` | ЗОНА critic ✓ |
| orchestrator (806cffc0a, f094577f5, 80d3c5bbb) | `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`, `.github/workflows/ci.yml` | ЗОНА orchestrator 231 ✓ |
| owner (7e8e0dd8d) | `.github/actions/pin-jsonschema/action.yml` | вне моей оценки зон (слово владельца) |

Implementer батарею и конфиг не трогал. Контракт 231 после `frozen/contracts/231/1^{commit}` (d1d51e9fe) не менялся: `git diff --quiet` rc 0. Блобы 231/224/201 на HEAD равны блобам, принятым критиком (`03bdd662c`, `e754107ca`, `ba628aff3`).

Тег `frozen/contracts/231/1` — лёгкий и локальный, на origin его нет. Тексты 224/201 расходятся с frozen /1 без заморозки v2. Это Б-5.

Атомарность: у каждого коммита своя роль и ссылка на предмет. Пачка 201 (5 коммитов architect + 3 critic) — отдельный предмет в том же носителе, но в отдельных коммитах. Откатить её можно частями.

## Проверки не переписаны под код

- Батарея architect (`a2deb90d5`…`838de8f43`) — предок первого коммита implementer `6ea7037b2`.
- После реализации architect трижды усиливал батарею по FAIL адверсария (701f369a5, 2b48a85de, 7068820cf). `git diff 6ea7037b2 HEAD -- …/probe.py` только добавляет:
  - `REVIEW_WORLDS`/`ADVERSARY_WORLDS`, `BYTE_NAME_CASES`, `config-duplicate-key`;
  - побайтовый оракул для новых клеток;
  - `decode(errors='surrogateescape')`: байты не теряются, прежний fullmatch-шаблон сохранён.
  
  Удалённых ожиданий нет. Прежние `WORLDS`/`PRODUCTS`/`CONFIG_*` не изменены. Строк `-` по существу ноль: только перенос строк кортежей и замена `WORLDS[name]` на выбор словаря роли.
- Ожидания снимаются в `make_world` до запуска CLI, носители хешируются в `source.json`. `stabs.tsv` сверяется с `source.json` (`STAB_TSV_CHANGED`).
- Дельта 224-probe — ровно две клетки (CONFLICT → DUPLICATE) и install. Но эталон 224 этой дельтой не обновлён, отсюда Б-2.

## Регресс

Все прогоны — в моей копии на OBJECT, по одному, с `TMPDIR=$PWD/tmp/scratch-rev231`, `PYTHONDONTWRITEBYTECODE=1` и пином shellcheck 0.11.0. B = `bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh`. «indep» — TMPDIR внутри вложенного пустого `git init` без HEAD в моей копии; так воспроизводится CI, где TMPDIR вне чекаута.

| Команда | rc | Числа / сырой хвост |
|---|---|---|
| `B --repo .` | 0 | `KLETKI 110 KRASNYH 0` (173 с) |
| `B --model` | 0 | `KLETKI 110 KRASNYH 0` (161 с) |
| `B --stabs` | 0 | CONTROL 110/110 GREEN; `STABY 30 SVJAZI 82 ZHIVYH 0` (280 с) |
| `B --catalog` | 0 | `KLETKI 110 STABY 30 SVJAZI 82` |
| `B --sintaksis` | 0 | `SINTAKSIS 32 SHELLCHECK 2` |
| `B --repo <OBJECT + done_contract.sh main>` (красное-до) | 1 | `KLETKI 110 KRASNYH 66`: прежние 56 из SDACHA + 10 новых (`config-duplicate-key`, `review-unicode-digit-second`, `review-cr-name`, `review-lf-name`, `review-lf-ascii-name`, `review-nonutf8-name`, `adversary-{lf,lf-ascii,nonutf8,cr}-name`); `adversary-parallel-accept` GREEN |
| `red_svezhest_verdikta_done_224.sh --repo .` | 0 | `KLETKI 100 KRASNYH 0` |
| `red_svezhest_verdikta_done_224.sh --repo <до-реализации>` | 1 | `KLETKI 100 KRASNYH 2` — ровно `review-conflict`, `adversary-conflict` (CONFLICT) |
| **`red_svezhest_verdikta_done_224.sh --model`** | **1** | **`KLETKI 100 KRASNYH 2`**: `MODEL review-conflict RED DIAGNOSIS rc=1 … VERDICT_ROUND_CONFLICT …impl-v4.md` и то же у adversary → Б-2 |
| `red_arch_ci_review_223.sh --repo .` (TMPDIR в чекауте) | 0 | `KLETKI 51 KRASNYH 0` — зелёный случайно |
| **`red_arch_ci_review_223.sh --repo .` (indep)** | **2** | **`NOT_IMPLEMENTED: ARCH223: UNRELATED_REFUSAL review-merge b'done: DONE_FORMS_CONFIG\n'`** → Б-1 |
| то же на main `614ab81ef` (indep) | 0 | `KLETKI 51 KRASNYH 0` |
| **`python3 -B fixtures/freeze_contract/fail_closed_992.py`** (indep и в чекауте) | **1** | **`cases=25 … failures=3`**: A-done-log, A-done-order, B-done-versions `control_rc=1`, `CONTROL: done: DONE_FORMS_CONFIG` → Б-1 |
| то же на main (indep) | 0 | `failures=0` |
| `red_done_dver_201.sh --repo .` (indep), OBJECT / main | 0 / 0 | `CELLS=62 STABS=0 FAILURES=0` оба |
| `verify_antiplacebo.sh --scope done_contract` | 0 | `ok case_verdikt_fail.sh: зелёный контроль есть` (локально jsonschema системный, `/usr/local/lib/python3.12/dist-packages`); в CI ap2 — FAIL → Б-4 |
| `bash scripts/gen_ci_steps.sh --check` | 0 | — |
| `bash scripts/check_ci_weights.sh` | 0 | `ok: веса по замеру: 142 ключей` |
| **`npm run check:ci-parity`** | **1** | **`расхождений: 3`** — 2× `uses ./.github/actions/pin-jsonschema → …/.github/workflows/.github/actions/pin-jsonschema не содержит action.yml`, `action.yml:12: … подстановка команды $(...)`; на main rc 0, `расхождений: 0` → Б-3 |
| `bash fixtures/_krasnye_087.sh` (чистый клон OBJECT `tmp/clean-obj`) | 0 | `ИТОГ 087: клеток ok=110 КРАСНО=0; стаб-пак: поймано 31/31`. В моей копии с `tmp/` было rc 1, `К10-исп … дерево без учётных путей не построено`: `k10_tree` копирует `cp -a` всё дерево вместе с моими scratch-клонами — это артефакт моей копии, не OBJECT. На main rc 0, 110/0 |
| `bash scripts/validate_std.sh json config/done_forms.schema.json config/done_forms.json` | 0 | — |
| `python3 -B …/done_round_compat_231/context.py` | 0 | каталог ЗОНА/ПЕРЕСЕЧЕНИЕ |
| `bash scripts/check_provodka.sh . contracts/231-…` | 0 | — |
| `bash scripts/check_spec_ready.sh . contracts/231-…` | 0 | `OK` |
| `bash -n scripts/done_contract.sh` | 0 | — |
| shellcheck 0.11.0 `-f gcc` OBJECT против main | 1 / 1 | множества совпадают поштучно: SC2034 ×4 (ARCH187_LIB, NEXT_ID_LIB, dir, vmax), SC1010, SC2295 note — новых нет |

CI PR #1456, run 46171709494, `headSha=80d3c5bbb…`, падающие шаги (`gh api …/jobs`):

- `obshchij` — «Проверка паритета с CI».
- l1 — `ОТКАЗ: само-проверка: toy-мир не зелёный на check:ci-parity rc=1`.
- l3 — `MODEL review-conflict RED … KLETKI 100 KRASNYH 2`.
- l4 — `B-done-versions … CONTROL: done: DONE_FORMS_CONFIG`, `отказ ключа check:document`.
- l5 — `NOT_IMPLEMENTED: ARCH223: UNRELATED_REFUSAL review-merge b'done: DONE_FORMS_CONFIG\n'`.
- ap2 — `FAIL done_contract/case_verdikt_fail.sh: нет положительного контроля`.

Шаг `pin-jsonschema` в каждой job прошёл. Значит, jsonschema поставлен, и причины l1/l3/l4/l5/obshchij другие.

Счёт своей мерой, другой командой: grep сырых логов, не `--catalog`.

- REPO GREEN — 108 строк `^REPO <клетка> GREEN` плюс 2 `install224-*` (`RED 0`) = 110.
- CONTROL — 108 уникальных плюс 2 install224.
- Связей `^stabs/…` 81 плюс 1 `scripts-only` (`install224-independent RED 2`) = 82. Уникальных стабов 29 + 1 = 30.

С SDACHA (110/30/82) и докладом Adv231c всё сходится.

## Семантика на настоящем дереве

Харнесс `tmp/realdata.sh`: функция `_select_round_verdict` и правила `config/done_forms.json` из HEAD установки. Он прогнан по всем NNN обеих ролей дерева origin/main, отдельно для двери OBJECT и для двери main. Пар роль/предмет 311, OK 230 → 238. Переходов OK→отказ нет, смены выбранного файла нет. 8 переходов отказ→OK, у каждого выбран действительно свежий accept по ключу:

- review 158 → `impl-v9` (вызов=10 > `impl-v8` вызов=9);
- review 161 → `impl-v2` (2 > `impl.md` 1);
- review 207, 208, 226, 227 → единственный `impl-v1` (вызов=2/3/2/2);
- adversary 208 → `v3` (вызов=3 > `v1` вызов=2);
- adversary 223 → `impl-v1` (вызов=2).

Ещё 19 пар сменили причину отказа.

Предметы из задания:

| Предмет | main | OBJECT |
|---|---|---|
| 207 review | CONFLICT `impl-v1` | OK `impl-v1` accept; полная дверь дальше отказывает «потребители 116 красны» (другая дверь, не круг) |
| 227 review | CONFLICT `impl-v1` | OK; полная дверь — тот же отказ «потребители 116» |
| 226 review | CONFLICT `impl-v1` | OK `impl-v1` accept |
| 226 adversary | CONFLICT `impl-v1` | **CONFLICT `impl-v2`**: `вызов=аттестат` — неканоничный вызов, инв. 4 → С-1 |
| 114 review / adversary | CONFLICT | **DUPLICATE 1000000000**: `impl-v3` (review) / `impl-v4` (adversary) с `вызов=1` равны `impl-v1` (1,0); инв. 2 + 5, предмет уже done → С-2 |

Имена носителей (`tmp/names.py`, NUL-список HEAD): `VERDICTS 1979 CANDIDATES 797 REJECTED 0 NONASCII 0`, на main `1977/798/0/0`. Ни одно действующее имя проверкой LF/CR/не-UTF-8 не отвергнуто. Неизменный прежний отказ `review 118: VERDICT_ROUND_INVALID …impl-v2b.md` даёт reserved-грамматика, на main он тот же.

## Свои мутанты и дефекты честной production

Дефекта честной production на достижимом конформном состоянии не нашёл. Остатки v1–v3 (потеря носителя Unicode/CR/LF/FF, дубль ключа policy, асимметрия ролей) закрыты:

- клетки `review-*-name`, `adversary-*-name`, `config-duplicate-key`;
- стабы `quoted-carriers`, `line-carriers`, `config-duplicate-accepted`, `names-review-only`, `names-adversary-only` — все пойманы в `--stabs`;
- census 797/0.

Непокрытое состояние без подмены Git/PATH/установки я ищу на трёх своих мутантах — их нет в `stabs.tsv`. Каждый — отдельный клон OBJECT с одной заменой (`tmp/mutate.py`) и полный `B --repo <клон>`:

| Мутант | `B --repo` | Вред на честной production |
|---|---|---|
| mF: проверка дублей только верхнего уровня policy (`unique(json.load(…, object_pairs_hook=lambda p: p))`) | rc 0, `KRASNYH 0` — живой | нет: хук `object_pairs_hook` честной вызывается на каждом объекте (вложенные повторы отказаны, Adv231b К-12). Конфиг — доверенные данные установки → С-4 |
| mI: проверка имён без фильтра «непосредственный» (`or b"/" in path[len(prefix):]` снят) | rc 0, `KRASNYH 0` — живой | направление — ложный отказ на подкаталоге, не ложный done → С-4 |
| mA: `diff-tree` без `-z` при NUL-разборе (сверка дельты F==CID фактически выключена) | rc 0, `KRASNYH 0` — живой в 231; 224 `--repo <mA>` rc 0, 100/0 | ловит соседняя семья 201: `red_done_dver_201.sh --repo .` в клоне mA — rc 1, `FAILURES=2`: `RED a-drevo-object-do-realizacii: rc=0 expected=1 reason=не связан с последней заморозкой`, то же `a-drevo-realizacija-v-f` (ложный done пойман). Честная `-z` на тех же клетках зелёная (201 на OBJECT 62/0). Своей клетки у 231 нет → С-4 |

## Остатки

Строки «НЕ ЗАЩИЩАЕТ» с ловцом reviewer (контракт 231 :87–91):

- ОСТАТОК: НЗ-1 (согласованная ложь суда / удаление позднего вердикта; ловцы — pre_judge, замок, origin, reviewer) — не укусил. Дифф `verdicts/` меняет только `verdicts/critic/` (3 новых файла, удалений 0).
- ОСТАТОК: НЗ-2 (компрометация Git/PATH/установки; ловцы — изоляция, CI, adversary/reviewer; у Adv231 — К-16) — укусил, на стороне CI и без атаки: Дверь теперь требует, чтобы установка была Git-репозиторием с конфигом на HEAD. Это обычное состояние CI-соседей, а не компрометация, и оно даёт отказ DONE_FORMS_CONFIG — ложного done нет, но есть массовый регресс соседей (Б-1). Само место — `scripts/done_contract.sh`, блок «231: ДОПУСТИМЫЕ ФОРМЫ — ИЗ КОНФИГА УСТАНОВКИ», `_forms_root`.
- ОСТАТОК: НЗ-3 (незаконный пересмотр frozen; ловец — порядок R-0162 и оформление слова владельца до freeze) — укусил: Б-5.
- ОСТАТОК: НЗ-4 (независимые дефекты API/профиля/sourceCanon/карты; ловцы — семьи 187/201/213/992/996 и полный production-diff reviewer; у Adv231 — К-17) — укусил: семья 992 красна (Б-1). Production-дифф по хункам: селектор круга на правилах конфига, проверка имён носителей (python), `_git_names_z`, чтение конфига, литералы ПРОДУКТ, `diff-tree -z`. F/CID/OBJECT, same-OBJECT, профиль и ПРОВОДКА не тронуты.

## Норма 050 (паразитная сложность)

- `config/done_forms.json` + `.schema.json`:
  - (1) R-0162, «Источник допустимых форм»;
  - (2) состояние явное, committed blob установки;
  - (3) новая форма — 1 файл (было: код);
  - (4) н/п;
  - (5) потребители — дверь, `B --model`.
  - ESSENTIAL.
- Цикл правил в `_select_round_verdict`:
  - (1) инв. 1–3;
  - (2) состояния нет;
  - (3) 1 место вместо 5 веток;
  - (4) интерфейс прежний;
  - (5) `B`.
  - ESSENTIAL.
- `_validate_carrier_names` (python в heredoc):
  - (1) инв. 1, FAIL Adv231b;
  - (2) состояния нет;
  - (3) правка свойства — 1 функция, 2 вызова;
  - (4) 2 аргумента и rc 0/1 против побайтовой проверки — глубокий модуль;
  - (5) клетки `*-name`.
  - ESSENTIAL. Новая зависимость двери от python3 — уже в ПРЕДПОСЫЛКАХ.
- `_git_names_z`:
  - (1) инв. 1 (Adv231);
  - (2)–(4) мелкий, но единственный;
  - (5) клетки unicode.
  - ESSENTIAL.
- Проверка дублей policy (python): (1) К-09 Adv231. ESSENTIAL.
- `diff-tree -z`-разбор:
  - (1) свойства в контракте не названо, это починка ложного отказа на не-ASCII имени;
  - (5) своей клетки у 231 нет, mA ловит только семья 201.
  - Нужное свойство, но без своей клетки → С-4.
- CI-шаг 231: (1) ПРОВОДКА. ESSENTIAL. Самодостаточен: shellcheck 0.11.0 через `curl` как у 223/226, `python3` из PATH.
- `pin-jsonschema` + `uses:` — owner/orchestrator. Поднимает паритет 087 (Б-3) и не закрывает ap2 (Б-4).

## Сверки

- СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт: «АРХИТЕКТУРА: н/п — ремонт станционного писателя без продуктовой модели 188». В диффе нет `bindings.json`, новых писателей и операций; писатель тега прежний. Долг не расширен, диффа модели нет.
- СВЕРКА-СТАНДАРТОВ: н/п. `AGENTS.md` станции не объявляет `docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` (`grep -c` = 0).
- Режим проекта 996: sourceCanon не объявлен (КОНТЕКСТ), мобильного экрана нет.
- ПРОВОДКА (038): guard `red_done_round_compat_231.sh` существует. CI-шаг 231 зовёт его `--repo/--model/--stabs/--sintaksis/--catalog`, `check_provodka` rc 0. ПРОВОДКА-ЭНФОРСМЕНТ честна: механика писателя, поведенческой нормы роли нет.
