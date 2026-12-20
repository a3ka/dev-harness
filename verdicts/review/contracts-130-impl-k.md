accept
OBJECT=9821ef3a996a71222fe591dbd67c9c8c9c1ac2f4
СУД: repo=dev-harness; предмет=130; фаза=реализация записи реестров R-1184; роль=reviewer; вызов=1; сессия=Rev130k; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=9821ef3a996a71222fe591dbd67c9c8c9c1ac2f4; предыдущий=нет

Суд reviewer, один полный вызов (AGENTS.md шаг 7). Предмет 130 «тег frozen после текста», frozen/contracts/130/2 → 6b16e2877. Пачка — две записи реестров по слову владельца R-1184 / В-0661: «3. В-0661 да: адресное исключение numeric-conflict для verdicts/review/contracts-130-impl-v2-vyzov3.md (blob a4d99ef9dbaad9265db625f23d3d8c41b37c4460, call 3), затем done 130/2.» Код двери не менялся.

Блокирующих находок нет. Есть строка К ВЛАДЕЛЬЦУ (п.2) и предупреждение К ОРКЕСТРАТОРУ об имени этого вердикта (§Имя вердикта). Оно блокирует done 130/2, если файл влит в main раньше тега.

Все мутации и репетиции шли в одноразовых клонах `git clone --no-local` под `/tmp/rev130k-*` (`mktemp -d`, вне /home/harness, у каждого своя `.git`). Основной репо и чекаут не менялись. Push не делался. Тег 130/2 в основном репо не ставился.

## 1. Область правки и атомарность (п.1, п.5)

```
$ git log --format='%h %an <%ae> | %cn <%ce> %s' 2760ba558..9821ef3a9
9821ef3a9 implementer <implementer@dev-harness.local> | implementer <implementer@dev-harness.local> 130: место реализации для замороженного предмета (станция) — registry/mesto-legacy.tsv (R-1184)
ee6c3a3c6 implementer <implementer@dev-harness.local> | implementer <implementer@dev-harness.local> 130: адресное исключение numeric-conflict для verdicts/review/contracts-130-impl-v2-vyzov3.md (R-1184)
$ git diff --stat 2760ba558..9821ef3a9
 registry/karta-exceptions.json | 11 +++++++++++
 registry/mesto-legacy.tsv      |  1 +
 2 files changed, 12 insertions(+)
```

Ровно два файла, только добавления: удалённых строк 0. Каждый коммит несёт одну запись и ссылку на предмет и R-1184. Автор и коммиттер — implementer. Owner-identity и docs/owner нет. `scripts/done_contract.sh`, пробы и схема не тронуты.

## 2. Запись исключения (п.1 задания)

Добавлена одна запись с полями:
- `blob` = a4d99ef9dbaad9265db625f23d3d8c41b37c4460;
- `call` = "3";
- `kind` = numeric-conflict;
- `carrier` = verdicts/review/contracts-130-impl-v2-vyzov3.md;
- `role` = review;
- `owner_ref` = R-1184;
- `date` = 2026-12-19 (совпадает с датой коммита ee6c3a3c6, 2026-12-19 22:28 UTC);
- `author` = implementer.

Поля `map` нет.

```
$ git rev-parse 2760ba558:verdicts/review/contracts-130-impl-v2-vyzov3.md → a4d99ef9dbaad9265db625f23d3d8c41b37c4460
$ git hash-object verdicts/review/contracts-130-impl-v2-vyzov3.md          → a4d99ef9dbaad9265db625f23d3d8c41b37c4460
$ git rev-parse HEAD:verdicts/review/contracts-130-impl-v2-vyzov3.md       → a4d99ef9dbaad9265db625f23d3d8c41b37c4460
$ git show 2760ba558:verdicts/review/contracts-130-impl-v2-vyzov3.md | grep -n '^СУД:'
3:СУД: repo=dev-harness; предмет=130; фаза=реализация v2; роль=reviewer; вызов=2; …
$ bash scripts/validate_std.sh json registry/karta-exceptions.schema.json registry/karta-exceptions.json → rc=0
$ VALIDATE_STD_PINS=$PWD/ops/server/validators.tsv bash scripts/validate_std.sh json … → rc=0
$ jq '.exceptions|length' : 2760ba558 → 12, OBJECT → 13; дубликатов blob: []
```

Конфликт настоящий: имя `-impl-v2-vyzov3` (форма explicit в `config/done_forms.json`, declared=3) против `вызов=2`. Дверь ищет запись по `$1==blob && $2==declared && $3=="numeric-conflict" && $4==путь && $5==роль` (`scripts/done_contract.sh:316–318`), где роль селектора `review` (`:704`). Значит, `call "3"` — номер имени, как требует 255 И1–И4. Это не метка «2». Запись не является map-записью: `kind` при `map` запрещён схемой. Других записей дифф не трогает.

**Адресность — свои негативные контроли.** HEAD = OBJECT. Опубликованный `origin/main` клона — коммит-мутант поверх OBJECT, в котором подменено одно поле записи. Дверь `done_contract.sh contracts/130-teg-posle-teksta.md "<причина с РАЗРЕШИЛ-ВЛАДЕЛЕЦ:>"`:

| подмена | схема мутанта | rc двери | stderr | теги 130 |
|---|---|---|---|---|
| blob (последний hex-символ) | 0 | 1 | done: VERDICT_ROUND_CONFLICT: review: verdicts/review/contracts-130-impl-v2-vyzov3.md | только 130/1 |
| call "3"→"2" | 0 | 1 | то же | только 130/1 |
| carrier → contracts-130-impl-v2.md | 0 | 1 | то же | только 130/1 |
| role review→adversary | 0 | 1 | то же | только 130/1 |
| kind удалён | 1 | 1 | то же (fail-closed) | только 130/1 |
| HEAD=OBJECT, origin/main=2760ba558 (записи нет) | — | 1 | то же | только 130/1 |

Подмена любого из пяти полей ломает выборку. Реестр читается из `origin/main` установки, а не с HEAD.

## 3. Строка mesto-legacy (п.2 задания)

```
130	bbe3c5d7dd51029d2001740003ac9c76b5fc5847	станция	ЗОНА implementer: `scripts/gitw_teg_130.sh` `scripts/gitw` станции (ЗОНА architect — контракт и фикстуры teg_posle_teksta_130)	implementer (R-1184; ЗОНА 201 registry/mesto-legacy.tsv; классификация по ЗОНА замороженной редакции, как строки 129/132/186)
```

- **(а) Формат.** Все 45 строк файла (заголовок + 44) имеют NF=5 через TAB (`awk -F'\t'`). Файл кончается LF. Строк с `$1=="130"` ровно одна, на 2760ba558 — ноль, поэтому `_mhits=1`, а не «неоднозначна». Канон «станция» соседних строк 129/132/157/186/190 соблюдён.
- **(б) Blob.** `git rev-parse 'frozen/contracts/130/2^{commit}:contracts/130-teg-posle-teksta.md'` → bbe3c5d7dd51029d2001740003ac9c76b5fc5847. Это последняя заморозка: теги `frozen/contracts/130/1`, `/2`, третьей нет. На HEAD тот же blob.
- **(в) Место.** По данным замороженного текста: стр. 80 — `ЗОНА architect: contracts/130-teg-posle-teksta.md fixtures/workshop_project/teg_posle_teksta_130/`, стр. 81 — `ЗОНА implementer: scripts/gitw_teg_130.sh scripts/gitw`. Пути станционные, строки `^ПРОДУКТ:` нет (grep пуст). По правилу миграции 201 (стр. 125: «Место — по ДАННЫМ замороженных редакций (ЗОНА implementer замороженного текста…)»; blob — последней замороженной редакции) получается «станция», однозначно и без усмотрения.
- **(г) Основание.** Поле процитировано из стр. 81 замороженного текста; обратные кавычки и «станции» — по канону строк 129/132. Скобка про ЗОНУ architect пересказывает стр. 80. Ничего не выдумано. Строка не даёт разрешений сверх места: дверь читает из неё только `$1,$2,$3` (`done_contract.sh:1120–1121`). Колонки 4–5 — справочные.
- **(д) Зона.** `ЗОНА implementer: registry/mesto-legacy.tsv` — contracts/201:153. `registry/karta-exceptions.json` — ЗОНА implementer 232:79, 247:111, 255:76. ПЕРЕСЕЧЕНИЕ 255:86–87 «только адресный режим 255»: запись именно этого режима.

**Слово владельца и строка mesto-legacy.** Пункт буквально не назван. Это необходимое следствие «затем done 130/2». Без строки дверь останавливается — это воспроизведено ниже, §4(а). Значение механически выводится из замороженных данных. Классифицировать иначе строка не может.

Отклонение от практики: последние 11 коммитов в `registry/mesto-legacy.tsv` — с bcc26a9e6 (2026-11-23) по ff83d9d85 (2026-12-11) — писал владелец под owner-identity, у каждого своё R-слово о месте. Implementer'ом строки писались до 2026-11-21: 6d50ad48b, 55780891b, d3c2a7655. Эта строка написана implementer'ом по выведенному, а не названному полномочию. Зона 201 это разрешает, и FAIL здесь нет.

**К ВЛАДЕЛЬЦУ/консультанту: подтвердить**, что «затем done 130/2» (R-1184) покрывает запись места «станция» для blob bbe3c5d7… implementer'ом. Альтернатива — строка по прежней практике owner-коммитом. Значение строки при этом не меняется.

## 4. Воспроизведение двери на чистых клонах (п.3 задания)

Скрипт `.scratch-rev130k/rehearse.py` (в коммит не входит), BASE=/tmp/rev130k-61vs4nic. В каждом клоне: `git switch -C main <sha>`, `git update-ref refs/remotes/origin/main <sha>`, локальный `user.name=reviewer`. Теги `frozen/contracts/130/1`, `/2` и `done/contracts/130/1` пришли клоном. Причина — две строки: проза и `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: R-1184 (В-0661) done 130/2`.

```
=== (а) commit1 без mesto-legacy: HEAD=ee6c3a3c67a5… origin/main=ee6c3a3c67a5…
rc=1  stderr: done: место реализации предмета 130 не установлено — нет объявления ПРОДУКТ: и нет применимой записи registry/mesto-legacy.tsv
=== контроль main 2760ba558: HEAD=origin/main=2760ba5585ba…
rc=1  stderr: done: VERDICT_ROUND_CONFLICT: review: verdicts/review/contracts-130-impl-v2-vyzov3.md
=== (б) OBJECT: HEAD=origin/main=9821ef3a996a…
rc=0  tags: ['done/contracts/130/1', 'done/contracts/130/2']
  tag: refs/tags/done/contracts/130/2 tag → 9821ef3a996a71222fe591dbd67c9c8c9c1ac2f4, tagger Fixture <fixture@local>, аннотация = причина
SUMMARY 9 / 9 OK         (а, контроль main, контроль origin/main, 5 мутантов, б)
SRC done tags: ['done/contracts/130/1']    — в основном репо 130/2 нет
```

Обе записи нужны и достаточны. Без исключения дверь даёт CONFLICT, без строки места — «место не установлено», с обеими — тег. Tagger «Fixture» и пустой stdout при rc 0 — прежнее поведение двери: `done_contract.sh:1365/1368`, `git -c user.name=Fixture … tag -a`. Пачкой это не внесено. Шапка двери обещает «stdout: v<N>», это расхождение вне пачки.

## 5. Батареи (п.4 задания), дерево OBJECT

```
$ bash fixtures/workshop_project/done_chislovaja_metka_255/red_done_chislovaja_metka_255.sh --catalog → KLETKI 33 STABY 14 SVJAZI 17, rc=0
$ python3 -B …/done_chislovaja_metka_255/probe.py --model   → KLETKI 33 KRASNYH 0, rc=0
$ python3 -B …/done_chislovaja_metka_255/probe.py --repo .  → KLETKI 33 KRASNYH 0, rc=0
$ python3 -B …/done_chislovaja_metka_255/probe.py --stabs   → STABY 14 SVJAZI 17 ZHIVYH 0, rc=0
$ python3 -B fixtures/workshop_project/done_metki_247/probe.py --repo . → KLETKI 28 KRASNYH 0, rc=0
$ python3 -B fixtures/workshop_project/karta_krome_232/probe.py --repo . → KLETKI 136 KRASNYH 0, rc=0
$ bash fixtures/workshop_project/uchetnye_puti_219/red_uchetnye_puti_219.sh --repo . → KLETKI=35 ZELENYE=35 KRASNYE=0, rc=0
```

Батарея 201 шла на чистых клонах, `.scratch-rev130k/b201.py`, BASE=/tmp/rev130k-201-9714a6e3:

```
=== object 9821ef3a9 --model   rc=0  CELLS=62 STABS=0 FAILURES=0
=== object 9821ef3a9 --repo .  rc=1  RED karta-jq-vyzovov: механизм _json_one_object вызван 6 раз (ожидалось 5: пути/профиль/check-runs/repoId/compare)
                                     CELLS=62 STABS=0 FAILURES=1
=== main 2760ba558 --repo .    rc=1  RED karta-jq-vyzovov: механизм _json_one_object вызван 6 раз (ожидалось 5: …)
                                     CELLS=62 STABS=0 FAILURES=1
```

Красная клетка `karta-jq-vyzovov` предсуществует на main `2760ba558`: та же строка, тот же FAILURES=1. Пачка код не трогала, поэтому клетка к ней не относится. **ОСТАТОК вне пачки** — ловец владелец 201 / architect; это не блок.

## Имя вердикта — К ОРКЕСТРАТОРУ (не находка пачки)

Имя `verdicts/review/contracts-130-impl-k.md` задано заданием. Оно не подходит ни под одну форму `config/done_forms.json` и ни под один `reserved`. Дверь собирает носителей ревью по `contracts-130-[^/]*\.md` (`done_contract.sh:699`). Носителей больше одного, поэтому имя без формы даёт `VERDICT_ROUND_MISSING` (`:246–251`). Замер — `.scratch-rev130k/name_k.py`, клон /tmp/rev130k-name-gq21wcrh, HEAD = OBJECT + этот файл:

```
=== contracts-130-impl-k.md: HEAD=d405434fa732… rc=1 stdout=''
  stderr: done: VERDICT_ROUND_MISSING: review: verdicts/review/contracts-130-impl-k.md
  tags: ['done/contracts/130/1']
```

Если этот вердикт влит в main ДО `done 130/2`, дверь откажет. Есть два пути. Первый: ставить тег на main с OBJECT до вливания этого файла. Второй: переименовать файл в имя вне `verdicts/review/contracts-130-*`, тогда дверь его не видит. Имя формы explicit/legacy/plain не годится: такой файл станет кругом и может стать свежим вместо vyzov3. Решение за оркестратором. Я сохранил имя по заданию.

## Паразитная сложность (050)

Новых скриптов, флагов, env и ветвей нет. Две строки данных в существующих реестрах, потребители — `done_contract.sh` (`_load_registry`, шаг 6б места).
- **Запись karta-exceptions.** (1) 255 И1–И4 + R-1184. (2) Состояние явное, в опубликованном реестре. (3) Меняется 1 файл. (4) Интерфейс не менялся. (5) Потребитель — дверь done 130/2. ESSENTIAL: без неё CONFLICT (§4).
- **Строка mesto-legacy.** (1) 201 шаг 6б, правило миграции. (2) Состояние явное. (3) Меняется 1 файл. (4) Интерфейс не менялся. (5) Потребитель — дверь. ESSENTIAL: без неё «место не установлено» (§4а).

## ОСТАТОК / СВЕРКИ

ОСТАТОК: строк `НЕ ЗАЩИЩАЕТ` с ловцом reviewer в frozen 130/2 нет: `grep -ciE 'ловец[^;]*(reviewer|ревьюер)'` → 0. Ловцы — CI `check:contract-frozen`, отказ publish, консультант. Кусать нечего.
ОСТАТОК вне пачки: `karta-jq-vyzovov` батареи 201 — красная на main 2760ba558 (§5), ловец владелец 201 / architect.
СВЕРКА-СТАНДАРТОВ: н/п — `grep -nE 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` пуст (rc 1).
СВЕРКА-АРХИТЕКТУРЫ: н/п — модели 188 у станции нет (`git ls-files | grep bindings.json` → только фикстура import315_119). Размещение: данные в существующих `registry/*`. Зависимости и писатели прежние: писатель зоны — implementer по 201/255. Новых операций нет. Долг не расширен. Находка 188 не заводилась.
FAST-TRACK: н/п — карточка не объявляет «КЛАСС РИСКА: быстрый»; класс пачки — обычный, данные.
Мобильный экран: н/п.

Находок для `.review/` нет: блокирующих и советов к пачке нет. Строки К ВЛАДЕЛЬЦУ и К ОРКЕСТРАТОРУ — вопросы маршрута, они не относятся к коду пачки.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev130k` rc 0:
```
reviewer	anthropic/claude-opus-5-5	allowed	Rev130k	9821ef3a996a71222fe591dbd67c9c8c9c1ac2f4
```

НЕ ПРОВЕРЕНО:
- живой done 130/2 на origin станции — за оркестратором после решения по имени вердикта;
- что push не делался, проверено только по своей копии: remote у неё нет, `refs/remotes/origin/main` = 2760ba558.
