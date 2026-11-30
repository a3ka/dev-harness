accept
OBJECT=5cadeea2fa715c58f66cb20afc4c0fe8ae345de8
СУД: repo=dev-harness; предмет=231; фаза=реализация; роль=reviewer; вызов=4 (узкий; слово владельца R-0270, SANKCIJA 20:59:01Z; только дельта Б-1 и Б-3); модель-план=anthropic/claude-opus-5-5; сессия=Rev231d; предыдущие=FAIL a4f0edffa (verdicts/review/contracts-231-impl-v1.md, вызов 3), архив 5541b15c2 и 54eeaeb5a; adversary=verdicts/adversary/contracts-231-impl-v4.md; класс риска=рисковый

# Вердикт reviewer 231, вызов 4 (узкий: Б-1, Б-3), OBJECT 5cadeea2f

Итог: **accept** в пределах узкой области. Блоки Б-1 и Б-3 вызова 3 (a4f0edffa, `.review/2026-11-29-2311.md`) закрыты на OBJECT. Новых блоков на достижимом состоянии нет. Советы С-7…С-9 — в `.review/2026-11-29-2312.md`. Прежние С-1…С-6 остаются советами. Не пересуживалось (закрыто прежними вызовами и арбитром): К-08, Б-2, рестэк, прочие обязательства 231.

Копия судьи: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tf37001557/m`.
```
git switch -C wip/231/reviewer 5cadeea2fa715c58f66cb20afc4c0fe8ae345de8 && git rev-parse HEAD   rc=0 → 5cadeea2fa715c58f66cb20afc4c0fe8ae345de8; git status --short | wc -l → 0
```
- Scratch и TMPDIR — `<копия>/tmp/rev231d`, под `.gitignore:20 tmp/`. Драйверы: `tmp/rev231d/drv.py`, `census.py`, `nohold.py`. Логи и rc — `tmp/rev231d/logs/{*.out,*.err,results*.json}`.
- Shellcheck: `/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck`. `VALIDATE_STD_PYTHON=/usr/bin/python3`.
- Git-эксперименты шли только в одноразовых клонах со своим `.git` (`tmp/rev231d/cl/*`). Клон собирался так: `git init`, затем `git fetch <копия> '+refs/*:refs/*'` (refs как у копии, без origin), затем `git switch -C wip/231/reviewer <sha>`. `GIT_DIR`/`GIT_WORK_TREE` на копию не использовал, push не делал.
- `git diff --quiet refs/frozen-hold/contracts/231/1 5cadeea2f -- contracts/231-sovmestimost-doski-224.md` → rc 0.

## Кандидат: что вошло после 10250ffd9

```
git log --format='%h %an %s' 10250ffd9..5cadeea2f   → 433664523 architect «две адресные клетки конфликтов вызова по Б-1 Rev231»,
    5cadeea2f orchestrator merge origin/main (ad4d35721); остальное — история main (228 ленд, owner 21a857ab2 grandfather-пары, ustav/1 → d7aa2f6ea)
git diff 10250ffd9 5cadeea2f -- scripts/done_contract.sh | wc -l                     → 0   (production не менялся; accept Adv231d на 10250ffd9 применим к двери)
git diff --stat 10250ffd9 5cadeea2f -- fixtures/workshop_project/done_round_compat_231/ → 5 files, 75 insertions(+), 6 deletions(-)
git diff --stat 10250ffd9 433664523 -- . ':!fixtures/workshop_project/done_round_compat_231' → пусто (architect трогал только семью 231)
git diff --stat 433664523 5cadeea2f -- <семья 231> scripts/done_contract.sh config/done_forms*.json contracts/231-… → пусто
git merge-tree --write-tree 433664523 ad4d35721 → 99a3fb0382f4…  rc 0;  git rev-parse 5cadeea2f^{tree} → 99a3fb0382f4…  (merge — чистое авто-слияние, ручной правки нет)
git rev-parse 'ustav/1^{commit}' → d7aa2f6eaf768f90f72c644dfeaa28225bf2c993 (в копии и во всех клонах)
```

## НАХОДКИ

**Блоки:** нет.

**Закрытие блоков вызова 3:**
- **Б-1 — закрыт.** Обязательство: frozen 231 инв. 3 и 4, ветви сверки «вызов = объявленный вызов» в явной форме с поколением (`done_contract.sh:257-258`) и в форме numbered (`:160`). Обе ветви теперь имеют ловца по имени. Меру см. в §Б-1.
- **Б-3 — закрыт по локальной мере.** Ключи legkij, прежде скрытые fail-fast, на OBJECT зелёные. Исключение — `check:contract-frozen` с 381 строкой Н-35 «лёгкий тег». Это артефакт копии, множество побайтово равно main `ad4d35721` (см. §Б-3). Итог PR-CI на head 5cadeea2f прикладывает оркестратор.

**Советы** (`.review/2026-11-29-2312.md`):
- **С-7 (architect; 050).** Поле `source.json` `kletki` (пишет `build.py:276`) не читается ни probe, ни CI. Это состояние без потребителя.
- **С-8 (architect).** Мир `gen-explicit-conflict` даёт строку `СУД: фаза=реализация; вызов=3; фаза=реализация v2`, а не буквальную форму из Б-1. Ветвь достигнута (mP красит клетку), но держится на правиле «фаза без поколения — проза».
- **С-9 (architect).** Доказательства SDACHA.md:15 лежат в `tmp/b1-evidence-231/*` под `.gitignore` и в дереве отсутствуют. Мои прогоны их подтвердили.

## Б-1: две клетки, мутанты mP/mN (своя мера)

`W=bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh` — команды шага `check:done-round-compat-231-family-selftest` (`registry/ci-steps.tsv:344`). Прогоны параллельные, у каждого свой TMPDIR `tmp/rev231d/t/<job>`.

**Честный код** (копия, HEAD = OBJECT):
```
W --catalog            RC=0   0 s  KLETKI 112 STABY 32 SVJAZI 84
W --sintaksis          RC=0   3 s  SINTAKSIS 34 SHELLCHECK 2
W --repo .             RC=0 497 s  REPO review-gen-explicit-conflict GREEN  RAW_RC 1
                                   REPO review-numbered-conflict GREEN  RAW_RC 1
                                   KLETKI 112 KRASNYH 0
W --model              RC=0 497 s  MODEL review-gen-explicit-conflict GREEN  RAW_RC 1 / MODEL review-numbered-conflict GREEN  RAW_RC 1 / KLETKI 112 KRASNYH 0
W --stabs              RC=0 739 s  mutations/mP/done_contract.sh review-gen-explicit-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
                                   mutations/mN/done_contract.sh review-numbered-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
                                   STABY 32 SVJAZI 84 ZHIVYH 0
W --regression224      RC=0 479 s  KLETKI 100 KRASNYH 0 / REGRESSION224_RAW_RC 0
bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .   RC=0 477 s  KLETKI 100 KRASNYH 0
```
Своя мера по логам, python-разбор строк, а не итоговая строка автора:
- `--repo .`: 110 строк REPO + 2 клетки install224 = 112, RED 0.
- `--model`: так же, 110 + 2, RED 0.
- `--stabs`: CONTROL 110 строк, RED 0. Строк стабов 83, все RED, GREEN нет. Плюс связь install-носителя — итого 84.

**Мутанты production** собраны МОЕЙ заменой строки в своих клонах, не через build.py MEMORY_MUTATIONS. Коммит — identity reviewer, родитель — OBJECT.
```
mP  ANCHORS 1   diff: @@ -256,6 +256,7 @@  [ "$version" = "$phase_version" ] || die …CONFLICT…  +        declared=''
mP  W --repo tmp/rev231d/cl/mP   RC=1 471 s
    REPO review-gen-explicit-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
    REPO review-numbered-conflict GREEN  RAW_RC 1      REPO review-explicit-conflict GREEN RAW_RC 1   REPO adversary-explicit-conflict GREEN RAW_RC 1
    KLETKI 112 KRASNYH 1          (разбор: SUITE_RED ['review-gen-explicit-conflict'] — ровно своя клетка)
mN  ANCHORS 1   diff: @@ -157,7 +157,7 @@  -          numbered) : ;;   +          numbered) declared='' ;;
mN  W --repo tmp/rev231d/cl/mN   RC=1 468 s
    REPO review-numbered-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
    REPO review-gen-explicit-conflict GREEN  RAW_RC 1
    KLETKI 112 KRASNYH 1          (разбор: SUITE_RED ['review-numbered-conflict'] — ровно своя клетка)
```
На 10250ffd9 те же мутанты давали `B231 RAW_RC 0 | KLETKI 110 KRASNYH 0` (вызов 3). Теперь у каждого RAW_RC 0 и выдан done-тег — ложный done: противоречивая запись проходит. Ловит его ровно адресная клетка.

Проверил, что честный отказ новых клеток идёт из сверки вызова, а не из соседней проверки. Чтение `done_contract.sh:139-264`:
- Мир `v2-vyzov2` даёт version=2, declared=2, phase_version=2. Проверка поколения проходит, а `call 3 ≠ declared 2` даёт CONFLICT `:263-264`.
- Мир `a1` (numbered) даёт declared=1, `call 2 ≠ 1` даёт CONFLICT.

Мутант, гасящий именно `declared`, выдаёт тег. Значит, клетка различает именно эту ветвь.

**Аддитивность (не ослаблены прежние 110 клеток и 82 связи).** `python3 -B tmp/rev231d/census.py`, rc 0, по блобам `git show 10250ffd9:` / `5cadeea2f:`:
```
WORLDS_OLD 34 WORLDS_NEW 36  WORLDS_ADDED ['gen-explicit-conflict', 'numbered-conflict'] WORLDS_REMOVED []  WORLDS_CHANGED []  WORLDS_ORDER_OLD_PRESERVED True
NEW_WORLD gen-explicit-conflict ([('v2-vyzov2', 'accept', '3; фаза=реализация v2')], 1, 'VERDICT_ROUND_CONFLICT')
NEW_WORLD numbered-conflict ([('a1', 'accept', '2')], 1, 'VERDICT_ROUND_CONFLICT')
NOSITELI_OLD 31 NOSITELI_NEW 33  OLD_HASHES_EQUAL True
LINKS_OLD 82 LINKS_NEW 84 PREFIX_EQUAL True  LINKS_ADDED [mutations/mP → review-gen-explicit-conflict, mutations/mN → review-numbered-conflict]
STABS_DISTINCT_OLD 30 NEW 32;  OTHER_KEYS_EQUAL {base, production_base, line_carriers_base, role_carriers_base: True}  NEW_KEYS ['kletki']
TSV_OLD 82 TSV_NEW 84 TSV_PREFIX True;  BUILD_MUTATIONS_SRC_EQUAL True
PROBE_LINES_REMOVED 3: CASES-выражение (сужено только для adversary-вариантов двух НОВЫХ миров), чтение носителя (ветвь in-memory), bash -n файла → bash -n stdin
```
Каталог старого кандидата — клон `cat_old` на 10250ffd9, `W --catalog` rc 0. Сравнение с каталогом OBJECT:
```
OLD 110 NEW 112 REMOVED [] ADDED ['review-gen-explicit-conflict', 'review-numbered-conflict'] OLD_ORDER_KEPT True
```
Числа автора (SDACHA.md:17-25: 112/0, 32/84/0, `ANCHORS=1`, мутанты красны своей клеткой) подтверждены другой командой — моим драйвером, моей заменой и разбором логов.

## Б-3: legkij на OBJECT (своя мера)

Каждый ключ — отдельный вызов `bash scripts/run_ci_lane.sh <ключ>`, так что fail-fast не маскирует следующие. Дополнительно — полный вызов lane с шестью ключами в порядке CI (`.github/workflows/ci.yml` job legkij). Кеши `tmp/ci-incr/{charter,zones,ids,protected}.sha` засеяны базой.

**OBJECT, кеш = ad4d35721** (main, второй родитель OBJECT — то, что PR восстановит из кеша main; окно 39 коммитов):
```
check:charter          RC=0 133 s  incr: check_charter судит ad4d3572..5cadeea2 (39 коммитов) · уставных документов: 206 · изменений в них: 18 · с разрешения: 18
check:zones            RC=0 201 s  incr: check_zones судит ad4d3572..5cadeea2 (39 коммитов) · FAIL-строк 0
check:ids              RC=0   0 s
check:protected        RC=0   1 s  коммитов пройдено: 39 · исчезло: 0
check:nabludenia       RC=0   0 s
check:contract-frozen  RC=1  24 s  FAIL-строк 381, все «тег refs/tags/frozen/… — лёгкий (объект commit…) (Н-35)»; не-лёгких FAIL 0
     ok contracts/224-svezhest-verdikta-done.md — предстоящее v2: … блоб равен локальному удержанию refs/frozen-hold/contracts/224/2 …
     ok contracts/201-… — предстоящее v2: … удержанию refs/frozen-hold/contracts/201/2 …;  ok contracts/231-… — черновик, не заморожен
lane (6 ключей по порядку CI)  RC=1 360 s  замер: check:charter 134 / check:zones 200 / check:ids 1 / check:protected 1 / check:nabludenia 0 / check:contract-frozen 25
     lane: отказ ключа check:contract-frozen (rc=1)   — не-лёгких FAIL 0
```
**CI-режим contract-frozen без удержаний.** CI checkout берёт только heads и tags, ветвь (в) там без hold. `tmp/rev231d/nohold.py`: клоны, из которых удалены все 25 `refs/frozen-hold/*`.
```
NH_obj  (OBJECT)      RC=1  FAIL 381 (все лёгкие);  ok 224 — предстоящее v2: … локальное удержание недостижимо (CI), коммиты текста не трогают других файлов contracts/ и plans/ …;  ok 201 — то же
NH_main (ad4d35721)   RC=1  FAIL 381 (все лёгкие);  ok 224 — заморожен v1, блоб совпадает;  ok 201 — то же
```
**Базы для различения артефакта:**
```
main ad4d35721 (кеш d7aa2f6ea): charter 0 · zones 0 (14 коммитов) · ids 0 · protected 0 · nabludenia 0 · contract-frozen 1 (381 лёгких)
множества FAIL-строк contract-frozen:  OBJ 381 MAIN 381 OBJ-MAIN [] MAIN-OBJ [];  NH_OBJ 381 NH_MAIN 381 NH_OBJ-NH_MAIN [] NH_OBJ-OBJ []
git cat-file -t frozen/contracts/224/1 → commit;  id/CONTRACT/234 → commit;  ustav/1 → commit   (лёгкие теги — свойство копии)
прежний кандидат 10250ffd9 (кеш c2b467a68, мера вызова 3): charter 0 · zones 1 · ids 0 · protected 0 · nabludenia 0 · contract-frozen 1
     zones: 4×204 «FAIL коммит вне зоны: architect 18194d4c|ef9c46f9 config/done_forms.json|config/done_forms.schema.json»
     contract-frozen сверх лёгких: «FAIL contracts/193-… изменён без новой заморозки» и «FAIL contracts/224-… изменён без новой заморозки: … e754107c… / 2321ade7…»
OBJECT с кешем c2b467a68 (окно 73, вместе с движением main): charter 0 · ids 0 · protected 0 · nabludenia 0 · contract-frozen 1 (381 лёгких)
     zones 1: 2×93 «FAIL коммит вне зоны: orchestrator cb9b6cd2|2d4b986e registry/contracts.tsv — дверь минта 031: тег id/CONTRACT/234|235 не аннотированный»
       — коммиты main (минт строк 234/235), лёгкие id-теги копии; в окне PR (от кеша main) их нет; строк done_forms* нет
```
Вывод:
- Причины вызова 3 сняты данными. `check:contract-frozen` по 224 закрыт grandfather-парой `check_charter/grandfather b3b94976d × contracts/224` из `21a857ab2`: `grandfather_pair` пропускает ленд-merge в ветви (в). Пара действует и с удержанием, и в CI-режиме.
- Пары `check_zones/process 18194d4ca|ef9c46f93 × config/done_forms*` снимают 816 строк зон.
- Скрипты не менялись. Owner-коммит `21a857ab2` меняет 5 строк `registry/owner-overrides.tsv` и несёт РАЗРЕШИЛ-ВЛАДЕЛЕЦ с R-0270.
- Остаётся только множество Н-35 «лёгкий тег», побайтово равное main. [INFERENCE] В CI с `fetch-tags: true` теги приходят аннотированными с origin. Подтверждает или опровергает это PR-CI оркестратора на head 5cadeea2f.

## СВЕРКА-СТАНДАРТОВ

`docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` отсутствуют (`ls` → No such file). `AGENTS.md` станции их не объявляет. Дельта вызова — только фикстуры 231, production-кода в ней нет.
- Форма фикстуры сверена с соседним кодом той же семьи:
  - мутации задаются данными (якорь → замена) в `build.py`, как прежние MUTATIONS — **соответствует**;
  - `build.one` требует единственного якоря — **соответствует**;
  - хеш носителя сверяется до вызова субъекта — **соответствует**.
- Расхождение — совет С-7: поле `kletki` без потребителя.

## СВЕРКА-АРХИТЕКТУРЫ

Контракт: «АРХИТЕКТУРА: н/п — ремонт станционного писателя без продуктовой модели 188».
- Размещение — в существующей семье `fixtures/workshop_project/done_round_compat_231/`. Новых файлов и каталогов в дереве нет: mP/mN живут только в памяти.
- Зависимости: probe теперь импортирует `build` (`probe.py:15`) ради MEMORY_MUTATIONS и `one`. Цикла импорта нет, у `build.py` main под guard.
- Писатели и операции не менялись, `bindings.json` не затронут. Долг не расширен, дельта убирает 2 потенциальные полные копии двери. Diff модели L не возникает.

## ОСТАТОК (контракт 192), по строкам НЕ ЗАЩИЩАЕТ с ловцом reviewer, в пределах дельты

- **ОСТАТОК: К-10** (согласованная ложь суда / удаление позднего вердикта) — **не укусил в дельте.** Вердикты прежних вызовов reviewer названы в строке 3 и в задании. Путь этого файла совпадает с a4f0edffa. Переназначение пути — решение оркестратора (Б-2 вызова 3 санкционирован, не пересуживаю).
- **ОСТАТОК: К-16** (компрометация Git/PATH/установки) — **не укусил.** Мутанты — обычные коммиты в клонах. Дверь `done_contract.sh` не менялась (diff пуст).
- **ОСТАТОК: К-03** (незаконный пересмотр frozen) — **не укусил.** Текст 231 равен удержанию (`git diff --quiet` rc 0). Дельта architect frozen не трогает. Owner-коммит 21a857ab2 меняет только данные исключений и несёт РАЗРЕШИЛ-ВЛАДЕЛЕЦ.
- **ОСТАТОК: К-17** (дефекты API/профиля/sourceCanon/карты листа) — **не укусил.** Production-diff пуст. Регресс 224 даёт 100/0 дважды (`--regression224` и `--repo .`). sourceCanon не объявлен.

## Область (Б-1, Б-3)

- **Область правки.** Автор 433664523 — architect, изменены только 5 файлов семьи 231. Это ровно та простая форма, которую называл Б-1: две записи WORLDS и стаб на каждую ветвь, привязанный architect по коду (Н-39). Production и frozen не тронуты.
- Merge 5cadeea2f — чистое авто-слияние main, 23 пути main, ни один не касается двери, семьи 231, `config/done_forms*` или текстов 231/224/201.
- **Неподгонка.** Implementer в дельте не участвовал. Ожидания прежних 110 клеток не менялись: WORLDS_CHANGED [], REMOVED [].
- **Красное предъявлено.** Каждый новый ловец красен против своего мутанта, а на честном коде зелёный (см. §Б-1).
- **Атомарность.** Один коммит architect на один блок (Б-1). Б-3 закрыт отдельным owner-коммитом данных 21a857ab2 (PR #1491).
- **050**, артефакты дельты — пять ответов:
  - **MEMORY_MUTATIONS (build.py) + ветвь in-memory в probe.carriers — ESSENTIAL.**
    - (1) Свойство: frozen 231 инв. 3/4 и строка приёмки «конфликтные … отказывают своими причинами». Без ловцов mP/mN это обязательство не различалось.
    - (2) Состояние явное: якорь и замена — в коде, хеш результата — в `source.json`, вывод печатает имя носителя.
    - (3) Правка свойства меняет build.py и source.json/stabs.tsv (перегенерация), как прежде. Файлов-копий не прибавилось: +0 вместо +2×1043 строк.
    - (4) Интерфейс CLI прежний (`--repo/--model/--stabs/--catalog/--sintaksis/--regression224`), работа за ним выросла на 2 связи.
    - (5) Потребитель — шаг CI `check:done-round-compat-231-family-selftest` (`--stabs`). Грамматика та же, что у MUTATIONS, и не повторена.
  - **Две записи WORLDS и две клетки — ESSENTIAL.** (1) инв. 3/4. (2) Состояния нет. (3) 1 файл. (4) —. (5) Строки `--repo`/`--model`.
  - **Поле `source.json` `kletki` — ACCIDENTAL.** (5) Потребителя нет. Даю советом С-7, без блока.

## Сырые команды и rc (сводка)

```
python3 -B tmp/rev231d/drv.py                                          (h_*: catalog 0, sintaksis 0, repo 0, model 0, stabs 0, reg224 0, 224repo 0)
python3 -B tmp/rev231d/drv.py mP mN L_obj_ad4 L_obj_ad4_all L_obj_c2b L_main_ad4 L_old_10250 cat_old
    mP_repo 1 · mN_repo 1 · cat_old 0
    L_obj_ad4:  charter 0 · zones 0 · ids 0 · protected 0 · nabludenia 0 · contract-frozen 1 (381 лёгких)   L_obj_ad4_all lane 1 (на contract-frozen)
    L_obj_c2b:  charter 0 · zones 1 (лёгкие id-теги main) · ids 0 · protected 0 · nabludenia 0 · contract-frozen 1 (381 лёгких)
    L_main_ad4: charter 0 · zones 0 · ids 0 · protected 0 · nabludenia 0 · contract-frozen 1 (381 лёгких)
    L_old_10250: charter 0 · zones 1 (done_forms*) · ids 0 · protected 0 · nabludenia 0 · contract-frozen 1 (193, 224 + 381 лёгких)
python3 -B tmp/rev231d/nohold.py                                       NH_obj contract-frozen 1 (381 лёгких) · NH_main 1 (381 лёгких)
python3 -B tmp/rev231d/census.py                                       rc 0
```
(Первый запуск drv.py не смог собрать клоны: `git fetch '+refs/*:refs/*'` получил отказ «refusing to fetch into branch refs/heads/main checked out». Это исправлено указанием HEAD init-репо на несуществующую ветку, и клоны собраны вторым запуском. Честные прогоны первого запуска клонов не требовали.)

Связка: вызов 4 узкий, после Adv231d accept (149082814, на 10250ffd9; дверь с тех пор не менялась) и Rev231 FAIL (a4f0edffa). Порядок adversary → reviewer соблюдён. done 231 не запускал. Модель-факт и независимость сверяет оркестратор.
