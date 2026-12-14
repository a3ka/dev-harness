accept
OBJECT=c5a4116326ec7103fc900d1b84e95bb873998c08
СУД: repo=dev-harness; предмет=255; фаза=реализация v1; роль=reviewer; вызов=1; сессия=Reviewer255a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=c5a4116326ec7103fc900d1b84e95bb873998c08; предыдущий=нет (adversary accept Adversary255a, тот же OBJECT).

## Решение

accept. Блокирующих находок нет. Production честно исполняет 255 И1–И5 на всех входах, которые я прогнал. Все приёмочные команды контракта на OBJECT дают rc0. На production до реализации (6112f8391) батарея 255 краснеет ровно положительными клетками. Фикстуры соседних семей 247/231/224 не потеряли ни одной клетки, стаба или связи. Есть три совета и один ОСТАТОК теста (К-09, очередь architect). Блоком они не являются: ни один не показывает нарушения писаного обязательства на достижимом состоянии.

Контракт: `frozen/contracts/255/1^{commit}` = 654043bef. Текст `contracts/255-done-chislovaja-metka-protivorechit-imeni.md` на OBJECT совпадает с frozen (`git diff --quiet` rc0). Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/td087de65b/m`, ветка wip/255/reviewer, HEAD = OBJECT. Среда: `TMPDIR=/tmp/rev255.W23qd4` (системный `mktemp -d`, вне /home/harness, разрешённое заданием исключение), `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Все тяжёлые прогоны шли по одному.

## Область правки

`git diff --name-status origin/main..OBJECT` (origin/main = 6112f8391) — 32 пути. Авторы по `git diff-tree` каждого коммита:

| Коммит | Автор | Пути | Зона по frozen |
|---|---|---|---|
| ca6ea2991 | implementer | `scripts/done_contract.sh`, `scripts/karta_registry.py`, `registry/karta-exceptions.json`, `registry/karta-exceptions.schema.json` | 255/1 ЗОНА implementer — ровно 4 пути, один коммит |
| c924d2aeb | architect | `fixtures/workshop_project/done_metki_247/**` | 247/3 ЗОНА architect `fixtures/workshop_project/done_metki_247/`; дельта канона разрешена 247/3 И6 |
| 89977986f | architect | 247/** + `done_round_compat_231/{SDACHA.md,evidence-post255*}` + `svezhest_verdikta_done_224/{SDACHA.md,evidence-post255*,exception247.py}` + `done_chislovaja_metka_255/evidence-post255*` | 231/3 ЗОНА architect `done_round_compat_231/`; 224/4 ЗОНА architect `svezhest_verdikta_done_224/`; 255/1 ЗОНА architect |
| de57e3f42 | orchestrator (merge) | своих правок нет: `git diff 89977986f de57e3f42` пуст | — |
| c5a411632 | orchestrator | `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`, `.github/workflows/ci.yml` | 255/1 ЗОНА orchestrator |

`git diff --name-status 654043bef HEAD -- contracts/ forks/ roles/ AGENTS.md fixtures/workshop_project/done_chislovaja_metka_255` показывает только два добавленных evidence-post255* в каталоге 255. Контракты, форки и роли не тронуты. Клетки, стабы, probe/build/source.json семьи 255 после freeze не менялись. `check_zones.sh` по всей истории не запускал (так велит задание), сверял вручную по таблице выше. Атомарность соблюдена: production — один коммит implementer, фикстуры — коммиты architect, CI — коммит orchestrator.

## Сырой вывод (мои прогоны на OBJECT)

B = `bash fixtures/workshop_project/done_chislovaja_metka_255/red_done_chislovaja_metka_255.sh`

| Команда | rc | Итог |
|---|---|---|
| `B --repo .` | 0 | 33 строки `REPO <клетка> GREEN`: 12 положительных RAW_RC 0, 21 отказная RAW_RC 1; `KLETKI 33 KRASNYH 0` (93 с) |
| `B --stabs` | 0 | `STABY 14 SVJAZI 17 ZHIVYH 0` (142 с) |
| `B --catalog` | 0 | `KLETKI 33 STABY 14 SVJAZI 17` |
| `B --sintaksis` | 0 | `SINTAKSIS 16 SHELLCHECK 2 SCHEMA_SELF_APPLICATION` |
| `python3 -B fixtures/workshop_project/done_chislovaja_metka_255/context.py` | 0 | `FROZEN_SNAPSHOT 231 OVERLAPS 359 MISSING 0` |
| `bash scripts/gen_ci_steps.sh --check` | 0 | вывода нет |
| `bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh --repo .` | 0 | `KLETKI 28 KRASNYH 0` |
| `… done_metki_247 … --stabs` | 0 | `STABY 10 SVJAZI 13 ZHIVYH 0`; `--catalog` → `KLETKI 28 STABY 10 SVJAZI 13` |
| `bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --repo .` | 0 | `KLETKI 130 KRASNYH 0` (install224-checkout/independent `RED 0`) |
| `… done_round_compat_231 … --stabs` | 0 | `EXCEPTION247_ZHIVYH 0`; `STABY 33 SVJAZI 86 ZHIVYH 0` (вместе с --repo 1050 с) |
| `bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .` | 0 | `KLETKI 100 KRASNYH 0` |
| `… svezhest_verdikta_done_224 … --stabs` | 0 | `EXCEPTION247_ZHIVYH 0`; `STABY 23 SVJAZI 62 ZHIVYH 0` (вместе 803 с) |
| `SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 bash scripts/check_sdacha.sh . contracts/255-done-chislovaja-metka-protivorechit-imeni.md --run` | 0 | `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)` (199 с) |

CI-шаг `check:done-chislovaja-metka-255-family-selftest` (registry/ci-steps.tsv:372) исполняет `--repo .`, `--stabs`, `--catalog`, `--sintaksis` с закреплённым shellcheck 0.11.0 и `context.py` — ровно тот набор, которого требует приёмка. CI run 49250722466 я не видел: сети нет (см. NOT_RUN).

## Подгонка проверок

1. **Красное до реализации — моя мера.** В копии восстановил 4 production-пути из 6112f8391 (`git restore --source=6112f8391 --worktree -- scripts/done_contract.sh scripts/karta_registry.py registry/karta-exceptions.json registry/karta-exceptions.schema.json`), прогнал `B --repo .` и откатил (`git checkout -- scripts registry`, после чего `git status` чист). Результат: rc1, `KLETKI 33 KRASNYH 9`. Красные: hit-review, hit-adversary, explicit-review, explicit-adversary, explained-number, sankcija-number, fraction-number, future-tags, equivalent-json. Все дают `RED RC,PIPES,ANNOTATED_TAG RAW_RC 1 'done: VERDICT_ROUND_CONFLICT: <роль>: <путь>'`. Остальные 24 зелёные, в том числе old-nonnumeric, matching-number и matching-broken-registry. Это ровно та форма, которую требует строка приёмки («положительные числовые конфликты красны… прежние нечисловые и совпадающие числа зелёные в обоих состояниях»). Совпадает с историческим замером SDACHA на BASE 230fe1d33: production-пути 230fe1d33 и 6112f8391 идентичны, `git diff --stat` пуст.
2. **Ожидания клеток против текста контракта.** Ожидания взяты из probe.py:make_world. Положительные (12): адресные legacy/explicit обеих ролей, свободное пояснение, SANKCIJA, N/M, будущие теги, эквивалентный JSON, прежняя нечисловая метка 247, совпадающее число, совпадающее число при битом реестре. Это И1 и И3 («совпадающий числовой токен не зависит от исправности реестра»). Отказные (21) — по одной на каждое поле И1 (blob, байт, call, carrier, role, нет записи, запись без kind), по одной на каждое отклонение И2/И3 (нет owner_ref, лишнее поле, неизвестный kind, дубль blob, дубль ключа, рабочее дерево установки, реестр субъекта, нет origin, битый реестр, новый kind на нечисловой метке, ведущий ноль) и И4 (длинный знаменатель, повтор поля, конфликт фазы). Маркер отказа — дословный `done: VERDICT_ROUND_CONFLICT: <роль>: <путь>` из И1. Под поведение кода ожидания не подогнаны: каталог 255 закоммичен до реализации и после неё не менялся.
3. **Чужие семьи не ослаблены — моя мера.** AST-сравнение 6112f8391 → OBJECT (временный скрипт в копии, потом удалён):
   - 247: CASES 24 → 28, удалённых нет, добавлены numeric-schema/extra-field/no-carrier/map-review. Связи stab→вход 10 → 13, удалённых нет. Носители 11 → 12, сменился hash только у `model/karta-exceptions.schema.json`: это разрешённая дельта канона 247/3 И6.
   - 224/`exception247.py`: PINNED_CASES 11 → 15, удалённых нет. BOUNDARY_CASES 6 → 6, без изменений. STAB_BIND 3 → 4, удалённых и изменённых нет. SNAPSHOT e85b8e4ad → c924d2aeb.
   - 231: правки только в SDACHA.md и evidence, код батареи не тронут.
   - Канон 247 после правки — побайтная копия схемы 255/1: `git hash-object` у production-схемы, `done_metki_247/model/…`, `done_chislovaja_metka_255/model/…` и у той же схемы в 654043bef и в frozen 255/1 даёт один blob 706c58057501cb59964bc09b1db6cded8cf886b0.
   - Подмена канона без обновления пина краснеет: в копии заменил `"numeric-conflict"` на `"numeric-conflicT"` в `done_metki_247/model/karta-exceptions.schema.json`, `red_done_metki_247.sh --catalog` дал rc2 `NOT_IMPLEMENTED: CARRIER_CHANGED model/karta-exceptions.schema.json`; файл откатил.
4. **Модель против production.** `git diff --no-index` между `done_chislovaja_metka_255/model/done_contract.sh` и `scripts/done_contract.sh` показывает разницу только в комментариях и в строке `# shellcheck disable` модели. Предикаты NEW_ROWS, NEW_LOOKUP и MATCH совпадают побайтно. Implementer реализовал эталон architect (Н-39: стабы привязаны к коду эталона), а батарея судит production реальным CLI.

## Корректность production (`git diff 6112f8391..OBJECT`)

- **И1.** Ветвь входит только при каноническом `^([1-9][0-9]*)(/([1-9][0-9]*))?$`, explicit или legacy и `N != declared` (scripts/done_contract.sh:306-320). Совпадающий N идёт прежним путём, `_load_registry` не вызывается. Подмена берётся из записи, где одновременно выполнено `$1==blob(HEAD:f) && $2==declared && $3=="numeric-conflict" && $4==f && $5==role`. Иначе — `die "done: VERDICT_ROUND_CONFLICT: $role: $f"`. Знаменатель сохраняется. Plain и numbered в ветвь не входят.
- **Ранний отказ не меняет диагноз.** До 255 конфликтный N для explicit/legacy всегда падал на прежних сверках (:367-370, :389-390). Все отказы внутри цикла СУД-строк дают тот же текст `VERDICT_ROUND_CONFLICT: $role: $f`. Поэтому ранний die неотличим по rc и обоим потокам.
- **И2/И3.** Схема — побайтный канон. `kind` = const, при kind обязательны carrier и role, map запрещён, без kind запрещены carrier и role. Реестр и схема читаются из одного `origin/main^{commit}` установки. Повтор ключа (python hook), схема (validate_std json) и дубль blob по всем видам записей обнуляют реестр целиком. jq отдаёт строки только из полей с закрытыми алфавитами (reason/author в строку не входят).
- **Нечисловая метка 247** теперь берёт только запись без kind (`$3 == "legacy"`), а numeric-conflict её не подменяет — так требует И2. `karta_registry.py` пропускает kind-записи при выборе карты.
- **И5.** `jq` по реестру: 8 → 12 записей. Четыре новые записи `kind=numeric-conflict`, `role=adversary`, `owner_ref=R-0934`, carrier `.harness/verdicts/adversary/contracts-263-impl-K.md`, пары b1708313…→3, 7879c371…→4, 3fbea548…→5, f1d8f8fb…→6 — дословно как в И5.
- **Ловушки.** `set -e`/pipefail: `$(… || true)` и `[ -n … ] || die` ведут себя корректно, `_load_registry` вызывается не в subshell, `_registry_rows` сохраняется. Длина N и M ограничена 9 цифрами до подстановки. Обхода через рабочее дерево или реестр субъекта нет: клетки worktree-record и subject-record проходят rc1. SANKCIJA снимается до ветви, клетка sankcija-number проходит.
- **Shellcheck.** `bash scripts/validate_std.sh bash scripts/done_contract.sh` даёт rc1 и на OBJECT, и на pristine 6112f8391 (restore в копии, потом откат). Набор одинаковый: 6 находок SC2034×4, SC2295, SC1010, все в чужих строках. Номера строк сдвинулись на +37 (29/632/649/661/714/906 против 29/595/612/624/677/869). Новых находок от правки нет.

## Находки этого вызова

| ID | Класс | Место | Суть |
|---|---|---|---|
| С1 | ОСТАТОК теста (judges.policy.testFinding=residual), очередь architect | `fixtures/workshop_project/done_chislovaja_metka_255/probe.py:make_world` | Все положительные клетки имеют номер имени 3. Подтверждаю К-09 adversary своей мерой (ниже). |
| С2 | совет, production, не блок | `scripts/done_contract.sh:315-317` (awk-поиск 255) | Сравнение в awk не строго литеральное, а И2 требует, чтобы сравнения untrusted строк были литеральными. Ложного допуска это не даёт. |
| С3 | совет (050), не блок | `fixtures/workshop_project/done_metki_247/stabs/case-insensitive/numeric-schema.sh`, build.py:219-222 | Мутант «схема пропущена для numeric-conflict» лежит в каталоге чужого стаба case-insensitive, чтобы сохранить frozen census 247 из 9 каталогов. Имя пути вводит в заблуждение. |

**С1 — моя мера К-09.** Временный `python3 -B .scratch255/k09.py` (удалён после прогона): тот же suite 255, реальный CLI, production-схема.
- Мутант `token="3${_numeric_den:+/$_numeric_den}"` против полного CASES: `MUTANT_FULL_SUITE_ERRORS 0`, то есть батарея его не ловит.
- Честный production на мире legacy `contracts-777-impl-4.md` с записью call=4 и токеном 1: `legacy-call4 HONEST_ERRORS 0`. Мутант на том же мире: `RED RC,PIPES,ANNOTATED_TAG RAW_RC 1 'done: VERDICT_ROUND_CONFLICT: review: verdicts/review/contracts-777-impl-4.md'`, MUTANT_ERRORS 1.
- Explicit `impl-v2-vyzov5.md`, call=5: честный — 0 ошибок, мутант — RAW_RC 1, тот же диагноз.

Вред ограничен направлением fail-closed. Константа может только ложно отказать, когда номер имени не 3: финальная сверка `call == declared` (:389-390) остаётся. Ложный done она не даёт. Но production-реестр несёт вызовы 4, 5, 6, а батарея их ветвь не отличает от константы. Поэтому клетка с номером имени ≠3 (legacy и/или explicit) и связанный с ней стаб «константа вместо call записи» нужны. Это ловец architect, не FAIL реализации: production честен.

**С2 — подробно.**
- `-v p="$f"` обрабатывает escape-последовательности. Проба: `awk -v p='a\.md' 'BEGIN{print p}'` печатает `a.md` с warning.
- `$1 == b` сравнивает числа, когда обе стороны похожи на число. Проба: поле `1111…112` против `-v b=1111…111` (по 40 цифр) печатает `NUMERIC_EQ`.

Почему это недостижимо:
- Путь. f проходит фильтр `^<каталог>/contracts-NNN-[^/]*\.md$` (:665, :1180) и форму explicit/legacy с литеральным хвостом (`-impl-N.md`, `-impl-vV-vyzovN.md`, `-rN.md`). Чтобы после снятия escape получился чужой carrier, escape должен укоротить строку между литеральными префиксом и хвостом, а awk-escape без перевода строки (перевод строки ломает построчный список) так не умеет.
- Blob. Нужна опубликованная владельцем запись с 40-значным десятичным blob и второй такой же blob, совпадающий примерно в 16 значащих цифрах. Это класс подбора прообраза SHA-1.

Более простая форма, проходящая те же строки приёмки: передавать значения через `ENVIRON` и сравнивать как строки (`"" $1 == "" b`). Тот же шаблон `$1 == b` был в поиске 247 и до 255.

**С3.** Свойство — frozen 247/3 census и отдельная связь мутанта со схемой. Явной формы без нарушения census нет: новый каталог дал бы 10 вместо 9. Поэтому это совет, а не ACCIDENTAL-блок.

**Наблюдение (не находка).** Пин адаптера 224/231 `SNAPSHOT = c924d2aeb` и `SCHEMA_PIN = 654043bef` переживают только слияние без squash или rebase (SDACHA 247 «Канон после 255» это оговаривает). 654043bef уже на main. Прежний пин e85b8e4ad тоже на main (`merge-base --is-ancestor` rc0), так что main принимает merge-коммиты. Ловец — orchestrator доставки.

Файл `.review/` не создаю: блокирующих или существенных находок нет. Открытых `.review/*.md` по 255 (status ready/partial, subject 255) в копии OBJECT нет: grep `^subject:.*255` пуст.

## Остатки с ловцами (192)

- ОСТАТОК: НЕ ЗАЩИЩАЕТ «ложный исторический номер / несанкционированная публикация реестра» (ловцы owner, review данных, живой done 263) — не укусил в пределах проверяемого. Четыре пары реестра дословно равны И5, owner_ref=R-0934. Принадлежность blob настоящей истории Complior-back 263 не проверена (NOT_RUN). Место — `registry/karta-exceptions.json:87-130`.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ «компрометация Git/PATH/установки» (ловец adversary/reviewer) — не укусил. Дельта не добавляет новых внешних исполняемых, кроме уже используемых git/awk/jq/python3. Место — `scripts/done_contract.sh:310-318`.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ «рассогласование HEAD форм 231 с origin/main реестра 247» (ловец reviewer установки) — не укусил. Формы читаются прежним путём (`_forms_rows`), реестр — из origin/main. Дельта не добавляет третьего источника.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ «новые ошибки судейских заданий» (ловец check-sud-call) — не укусил: грамматика `вызов=` не расширена.
- ОСТАТОК: К-09 (adversary, ловец architect) — укусил тест, не production. Подробно — С1.

## Проводка, сложность, сверки

ПРОВОДКА: guard = `fixtures/workshop_project/done_chislovaja_metka_255/red_done_chislovaja_metka_255.sh`. Это барьер самого предмета, он подключён шагом `check:done-chislovaja-metka-255-family-selftest`, а `gen_ci_steps.sh --check` даёт rc0. ПРОВОДКА-ЭНФОРСМЕНТ обоснована: поведенческих норм ролей нет, есть только расширение done-гейта.

Паразитная сложность (050), по артефактам дельты:
- Ветвь numeric-conflict в `_select_round_verdict` (+21 строка кода). (1) 255 И1/И4. (2) Новых состояний нет: локальные `_numeric_*`, отказ явный через die. (3) Вместе меняются тот же файл и эталон 255. (4) Интерфейс CLI не вырос. (5) Потребители — B --repo и CI. ESSENTIAL.
- Три столбца строки реестра (kind/carrier/role) и предикат `$3 == "legacy"`. (1) И1 и И2: запись не подменяет нечисловую метку. (2) Состояние явное, `_registry_rows`. (3) 1 файл. (4) Интерфейс без изменений. (5) Клетки legacy-entry и new-kind-nonnumeric. ESSENTIAL.
- Канон схемы (+allOf if/then/else). (1) И2. (2) Данные. (3) Production-схема и пины 247/255 — побайтная копия одного blob. (4) Расширения нет. (5) --sintaksis self-application и клетки 247/255. ESSENTIAL.
- 4 записи реестра. (1) И5. ESSENTIAL.
- Изменение `karta_registry.py` (условие `'kind' not in x`). (1) И2: «новый вид не даёт карту». 1 строка. ESSENTIAL.
- Фикстуры 247: SCHEMA_PIN вместо SCHEMA_247, 4 клетки, 1 мутант. Изменение 224/231: SNAPSHOT плюс PINNED_CASES/STAB_BIND. (1) 247/3 И6, единый канон 255 И2. (2) Состояние — immutable пины, видимые в коде. (3) Файлов, меняемых вместе при следующей правке канона, стало меньше: второй словарь SCHEMA_247 удалён. (4) Флагов нет. (5) Потребители — B247/B231/B224 и их CI-шаги. ESSENTIAL. Путь мутанта — совет С3.
- `done_metki_247/acceptance255.py` и evidence/results-post255*. (1) Свидетельства прогонов SDACHA. (2) Пишет только evidence. (3) 1 файл. (4) Флаги `--step1`/`--sdacha-only`/`--family`. (5) В строке приёмки потребителя нет, он есть в процедуре SDACHA. Совет того же класса, что у 256 (`verify.py`): ACCIDENTAL-кандидат без более простой формы, проходящей те же строки, — не блок.

СВЕРКА-СТАНДАРТОВ: н/п — AGENTS.md станции не объявляет docs/ARCHITECTURE.md / docs/CODING-STANDARDS.md (grep пуст).
СВЕРКА-АРХИТЕКТУРЫ: в контракте `АРХИТЕКТУРА: н/п` (станционная дверь). Размещение — 4 production-пути в зоне implementer. Зависимости прежние: git, jq, awk, python3, validate_std. Писатель реестра — implementer одним срезом. Операции, bindings.json — н/п. Долг не расширен: новых shellcheck-находок нет, второго механизма или TSV нет. Diff модели нет, L2/L3 не затронуты.
sourceCanon не объявлен (996 н/п).

## NOT_RUN

- Сеть: CI run 49250722466 и PR #1789 не проверял.
- Живой done на настоящих тегах и Complior-back 263. Не проверено, что четыре blob действительно принадлежат `.harness/verdicts/adversary/contracts-263-impl-{3..6}.md` на c14b1d4c. По контракту это ловец review данных и живого done 263 orchestrator после публикации.
- `B --model` и `B --tag-invariance` отдельно не запускал. Обе двери вошли в мой зелёный `check_sdacha --run` (двери=9).
- Каталоги 231/224 (`--catalog`) отдельно не запускал. Их счётчики 130/33/86 и 100/23/62 видны в моих итоговых строках --repo/--stabs.
- Исчерпывающий перебор сочетаний полей записи не делал, только клетки батареи и пробы выше.
