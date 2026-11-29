FAIL
OBJECT=57eda4e29a6c8d02cc3bb711dc953a7aa2fd1f47
СУД: repo=dev-harness; предмет=232; фаза=реализация (frozen v1, refs/frozen-hold/contracts/232/1 = 980d273a3); роль=reviewer; вызов=1 (полный); adversary/reviewer=1+1; сессия=Rev232; модель-план=audit (config/agent_models.json roles.reviewer); модель-факт=anthropic/claude-opus-5-5; предыдущий=adversary Adv232 accept 9a566b8ce (archive/232/adversary-v1-accept-9a566b8ce); класс риска=рисковый (допуск вердикта).
НАХОДКИ: `.review/2026-11-29-2321.md` (status: ready) — блоков 2 (Б-1, Б-2), советов 4 (С-1…С-4).
СВЕРКА-СТАНДАРТОВ: в AGENTS.md станции не объявлены документ архитектуры и стандарт кода (по `ARCHITECTURE\.md|CODING-STANDARDS|sourceCanon` в AGENTS.md — 0 совпадений) — неприменимо.
СВЕРКА-АРХИТЕКТУРЫ: н/п. В контракте `АРХИТЕКТУРА: н/п`: модель 188 не объявлена, `bindings.json` нет, `tooling/checks/cli.js` в дереве нет. Размещение — в зонах. Новая зависимость — python3 для двери карты: она уже была в модели семьи, недостаток python3 закрывается rc 2. Писатели реестра — только implementer-зона. Долг не расширен, кроме С-1.
ОСТАТОК: «ложное содержательное суждение критика» (ловцы critic/reviewer) — не укусил: в диффе нет критических вердиктов.
ОСТАТОК: «историческая истинность call=6» (судит reviewer) — не укусил. Имя исходника `contracts-178-v1-krug6-fail.md`, `К-05` ссылается на вызов 5 (`live178.md:54`), СУД нечисловой (`live178.md:4`). Запись реестра: `call "6"`, `owner_ref R-0168`, blob `0c079b17…` = `git hash-object live178.md`; sha256 `0a7d5c84…` — другая единица, как в контракте.

## Область правки

Носитель-база `d7e7a7fd9` из задания — не предок OBJECT: ветку перебазировали поверх merge #1472 (229). `git range-diff d7e7a7fd9...980d273a3` показывает коммиты 232 как `=`. Поэтому `git diff --name-only d7e7a7fd9 HEAD` даёт 74 файла, включая чужие файлы 229 из main. Это артефакт перебазирования, не правка предмета. Перебазированная база — `980d273a3` (= frozen-hold 232/1, родитель implementer-коммита). Implementer-коммит `c63702475` патч-тождествен `c62f95438` из задания: `git patch-id --stable` у обоих `1b5ddc545c50ead42a591fa965c7d59ccf16a3dc`.

`git diff --name-only 980d273a3 57eda4e29` — 9 файлов:
- implementer `c63702475`: `registry/karta-exceptions.json`, `registry/karta-exceptions.schema.json`, `scripts/check_verdict_karta.sh`, `scripts/karta_registry.py`, `scripts/lib_karta_sdachi.sh`, `scripts/pre_judge.sh` — все шесть в ЗОНЕ implementer;
- orchestrator `57eda4e29`: `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv` — ЗОНА orchestrator.

Превышений нет. Контракт `contracts/232-gramm-karta-krome.md` на OBJECT побайтно равен frozen-hold (`git diff --quiet refs/frozen-hold/contracts/232/1 HEAD -- …` rc 0). Фикстуры и проверки implementer не трогал: в 980d273a3..OBJECT нет путей `fixtures/`, проверка не подогнана. Production — это эталон `model/` семьи плюс комментарии. Дополнительно реализованы ветка «реестра нет → прежняя грамматика», ветка «нет читателя → `KARTA_REGISTRY_INVALID`» и проверка python3 (`diff -u model/* scripts/*`). `registry/karta-exceptions{,.schema}.json` побайтно равны `model/` (`cmp`).

Отклонения исполнителя:
- (1) «Реестр необязателен» — это буквально И3 («Отсутствующий реестр … — исключений нет»). Отсутствие только снимает исключения, т.е. дверь строже. Принять нештатную карту так нельзя: ветка `[ ! -e "$K232_POLICY" ]` отдаёт сырой Git/файл прежней грамматике. Клетки `live-absent`/`honest-absent` зелены на `--repo .`. Реестр из проверяемого ROOT установку не подменяет: путь считается от `BASH_SOURCE`/`__file__` установки, клетки `subject-policy-bait`/`subject-empty-bait` зелены. Fail-open нет.
- (2) Нет python3 → rc 2. В `pre_judge` любой ненулевой rc даёт `KARTA_NE_SHTATNA`, в `freeze_contract` — `die`, т.е. fail-closed.
- (3) `ts`→`_ts` в `save_branch_name` — неиспользуемая локальная, то же в модели, поведение не меняется.

## Сырой вывод (OBJECT, TMPDIR=tmp/rev232/tmpdir внутри копии, по одному разу, последовательно)

Раннер `tmp/rev232/run.sh`, логи `tmp/rev232/logs/*.out|err`, stderr всех прогонов пуст:

```text
gen-ci rc=0 sec=0 HEAD=57eda4e29a6c8d02cc3bb711dc953a7aa2fd1f47        # bash scripts/gen_ci_steps.sh --check
provodka rc=0 sec=0 HEAD=57eda4e29a6c8d02cc3bb711dc953a7aa2fd1f47      # bash scripts/check_provodka.sh . contracts/232-gramm-karta-krome.md
B-repo rc=0 sec=33   → KLETKI 73 KRASNYH 0
B-model rc=0 sec=34  → KLETKI 73 KRASNYH 0
B-stabs rc=0 sec=57  → STABY 30 SVJAZI 45 ZHIVYH 0
R-193 rc=0 sec=49    → ИТОГ 193: rc=0 KLETKI=152 ZELENYE=152 KRASNYE=0
R-224 rc=0 sec=143   → KLETKI 100 KRASNYH 0
```

Своя мера, другой командой:
- в `probe.py` CASES — 73 ключа;
- в `B-stabs.out` — 45 строк `^stNN-… <case> RED`, 30 различных стабов, ни одной красной строки CONTROL;
- `stabs.tsv` — 45 строк;
- `R-193.out` — 152 строки `193 … ok`;
- `R-224.out` — 100 строк `GREEN`.

С заявленными Adv232 73/0, 30/45/0, 152/0, 100/0 совпадает.

CI на GitHub для OBJECT НЕ ПРОВЕРЕН. Голова PR #1473 — `wip/232/orchestrator-c9` @ `980d273a3`, т.е. до реализации. `gh run list --commit 57eda4e29…` → `[]`. На `980d273a3` красен только `legkij`: `FAIL contracts/193-svyazka-sdatochnyj-list.md: предстоящее v4 … коммит текста меняет ещё и contracts/140-odin-agent-na-predmet.md` (`check:contract-frozen`). Это названная заданием причина, к production 232 не относится; grandfather #1475 не проверял. Шаг CI `check:karta-krome-232-family-selftest` (`--repo . && --model && --stabs`, бюджет 140, замер 142) сгенерирован, `gen_ci_steps --check` rc 0. `check_provodka` на OBJECT rc 0: guard подключён (в SDACHA до подключения было rc 1).

## Мутанты (подкопия `git clone --no-hardlinks . ./tmp/mut`, B `--repo .`, восстановление после каждого; подкопия удалена)

`tmp/rev232/mutants.py`, логи `tmp/rev232/logs/mut/`:

```text
M1-lib-fallback-on-invalid-registry rc=1 last='KLETKI 73 KRASNYH 17' RED=17 invalid-json,unreadable-registry,schema-missing,schema-invalid,wrong-version,duplicate-sha,duplicate-json-key,prefix-sha,uppercase-sha,mask-sha,repaint-block,repaint-reference,change-reference-target,change-tail,bad-normalized-grammar,missing-normalized-class,change-call
M2-blob-prefix-12 rc=0 last='KLETKI 73 KRASNYH 0' RED=0
M3-door-after-commit-head-mode rc=2 RED=10 pj-honest-accept,pj-honest-fail,pj-invalid-accept,pj-invalid-fail,pj-invalid-call2,pj-live-registered,pj-live-unregistered,pj-local-fake,pj-timeout-not-bypass,pj-role-bypass (все INPUT_MUTATED,INDEX_MUTATED)
  stderr: NOT_IMPLEMENTED: … 'commit', '-qm', 'materialize exactly checked file']: b'On branch wip/178/critic\nnothing to commit, working tree clean\n'
```

- M1 — fail-open библиотеки при битом реестре, откат на сырой Git/файл. Пойман поимённо.
- M2 — сравнение по 12-символьному префиксу. **Выжил** → Б-2.
- M3 — дверь перенесена после `add+commit`, HEAD-режим. Пойман поимённо, 10 RED. Затем батарея падает с rc 2: `commit_equivalence` проверяющего упирается в уже сделанный субъектом коммит. Это и есть «полный B rc 2» у Adv232: дефект субъекта подписан как ошибка среды → С-2. Барьер красный. Привязка st28 в `--stabs` чиста: `st28-after-commit pj-new-invalid RED INPUT_MUTATED,INDEX_MUTATED`, ZHIVYH 0.

## CR/CRLF и побайтность И5 (`tmp/rev232/crlf_probe.py`, `lf_extract.py`; изолированная копия установки, одна схемно-валидная запись)

```text
v0-live178 blob=0c079b17… no-new-entry      door --file rc=0; api чисто,блок,блок,чисто,чисто,чисто,блок,…; pre_judge rc=0
v1-crlf-all blob=79ae2323… schema rc=0       door --file rc=0 КАРТА: 17/17 зелёный; pre_judge rc=0
v2-lone-cr-before-k15 blob=79ea82a5… schema rc=0   door --file rc=0; pre_judge rc=0
v3-u2028-hidden-without-entry blob=42c61267…  door rc=1 К-05: ссылка вне грамматики; pre_judge rc=1 ОТКАЗ: KARTA_NE_SHTATNA
v3-u2028-hidden-with-entry blob=42c61267… schema rc=0  door --file rc=0 КАРТА: 17/17 зелёный; api 17×чисто; pre_judge rc=0 VERDICT_BRANCH=wip/178/critic
LF-extract(v3) == normalized178 (real lines with блок): True
production normalize(v3) == hidden clean map: True
LF-extract(v3) statuses K02/K03/K07: ['К-02: блок', 'К-03: блок', 'К-07: блок']
LF-extract(crlf) == normalized178: False ; production: True
```

Вывод — реальный дефект И5, а не остаток доверенной установки (Б-1). Запись допустима по схеме и добавлена только конфигурацией (И6). Контракт обещает отказ на любой записи, чья map не равна побайтной экстракции: ЗАЩИЩАЕТ «от перекраски», клетки repaint-*. Production же принимает карту, перекрашивающую видимые LF-строки `блок` К-02/03/07 в `чисто`. CR — частный случай того же `splitlines()`. На живом реестре сейчас не укусило: одна запись 178; `tmp/rev232/scan_blobs.py` по 1000 достижимым blob-ам `verdicts/critic/*.md` нашёл 0 не-UTF-8, 0 с CR, 0 с Unicode-разделителями.

СОВЕТ 2 Adv232 (симлинк каталога critic на reviewer-ветке): сам не воспроизводил. [INFERENCE] Git не добавляет путь за симлинком, а HEAD-only freeze/check_sdacha судят закоммиченное дерево, поэтому материализовать critic-файл так нельзя. Согласен — не блок.

## Блоки

- **Б-1** (implementer + клетка architect): `scripts/karta_registry.py:69,124,131` — `splitlines()` вместо побайтного деления по LF; И5 и ЗАЩИЩАЕТ «от перекраски» нарушены записью, добавленной только конфигурацией. Подробности, простая форма и клетка — в `.review/2026-11-29-2321.md`.
- **Б-2** (architect): слепое пятно на «буквальное равенство» ключа. Мутант с 12-символьным префиксом выжил на B `--repo .` (73/0), сосед `foreign-sha-prefix` ловит только префиксы ≤ 8.

## Советы (не блок)

- **С-1:** реестр перечитывается и валидируется на каждый исторический blob. Дверь на `contracts-229-v1.md`: 9.88 → 78.66 с, rc 0/0.
- **С-2:** батарея подписывает мутацию субъекта как `NOT_IMPLEMENTED` rc 2 (M3).
- **С-3:** строгий `decode()` даёт `KARTA_REGISTRY_INVALID` на не-UTF-8 незарегистрированном blob.
- **С-4:** `--содержимое` в комментариях против `--content` в коде; в шапке rc 2 нет python3.

## Паразитная сложность (050)

- `scripts/karta_registry.py`:
  - (1) И1–И6 — читатель реестра;
  - (2) состояние явное: реестр и схема установки, ключ — аргумент;
  - (3) при правке нормализации меняется 1 файл (+ модель семьи);
  - (4) интерфейс — 2 формы argv и rc 0/1, работа скрыта значительная;
  - (5) потребители — lib/дверь, клетки B. ESSENTIAL. Порождение процесса на каждый blob — ACCIDENTAL (С-1): простая форма есть, но отсутствующего свойства приёмки нет, поэтому совет.
- `registry/karta-exceptions{,.schema}.json`: (1) И1/И2/И6; (2) данные установки; (3) 1+1; (4) —; (5) validate_std и клетки config-*. ESSENTIAL.
- `lib_karta_sdachi.sh` `karta_tekst_bloha`/`karta_tekst_fajla`: (1) И1/И3/И4/И8; (2) путь установки — явный; (3) 1; (4) 2 аргумента, rc 0/1; (5) karta_index, karta_proverit, дверь. ESSENTIAL.
- `check_verdict_karta.sh --file`: (1) И8; (2) argv; (3) 1; (4) +1 флаг под новую функцию; (5) pre_judge и клетки content-*. ESSENTIAL.
- `pre_judge.sh` ветвь `KARTA_NE_SHTATNA` и сверка индекса: (1) И7/И8; (2) явное, rc/stderr; (3) 1; (4) интерфейс не вырос, только новый код отказа; (5) клетки pj-*. ESSENTIAL.
- CI-шаг `check:karta-krome-232-family-selftest` + замер: (1) ПРОВОДКА guard; (2) —; (3) ci-steps + zamery + генерируемый ci.yml, как у соседей; (4) —; (5) check_provodka rc 0. ESSENTIAL.

## Предмет для повтора

После ремонта Б-1 (код + клетка) и Б-2 (клетка/стаб) нужен scoped-повтор reviewer на новом OBJECT:
- B `--repo .`/`--model`/`--stabs`, регресс 193/224;
- мутанты M2 (префикс 12) и Б-1 (`splitlines`) обязаны краснеть поимённо;
- CR/U+2028-проба выше обязана дать `KARTA_REGISTRY_INVALID`.
