accept
OBJECT=94eebf002d5476a9cb7f91122955b8edce4fb11e
СУД: repo=dev-harness; предмет=130; фаза=реализация v2; роль=reviewer; вызов=1; сессия=Reviewer130v2; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=94eebf002d5476a9cb7f91122955b8edce4fb11e; предыдущий=нет

Суд перед слиянием, реализация контракта 130 v2 «тег после текста» (рисковый класс; adversary вызов 2 = accept на b4b5d0ece).
Кандидат — голова PR #1813 `wip/int-130/v2/orchestrator` = OBJECT (`gh api repos/a3ka/dev-harness/pulls/1813` → head 94eebf002d54…, state open).
Контракт: `refs/frozen-hold/contracts/130/2` → 6b16e2877. Blob `contracts/130-teg-posle-teksta.md` там и на OBJECT один и тот же: bbe3c5d7dd51029d2001740003ac9c76b5fc5847.
Все прогоны — в одноразовых клонах со своим `.git` внутри собственной копии (`.rev130/obj`, `obj2`, `c_prez`, `c_carrier`). Push не делался.

Блокирующих находок нет. Советы С-1…С-4 и наблюдения Н-1, Н-2 — ниже.

## 1. Область правки (п.1 задания)

`git log --format='%h %an|%cn %s' d6d67eb96..OBJECT` — 14 коммитов, линейная цепочка без merge main:

| Коммит | Автор | Пути |
|---|---|---|
| 083d2fda8, b0c608e37 | critic | verdicts/critic/contracts-130-v2.md |
| de0c2b234, 714715055 | architect | contracts/130-teg-posle-teksta.md, fixtures/workshop_project/teg_posle_teksta_130/{SDACHA.md, check_v2.sh, model/gitw_teg_130.sh, podmena.py, red_teg_posle_teksta_130.sh} |
| 6b16e2877 | orchestrator | merge-носитель, своих путей нет |
| 4d73554fe | implementer | scripts/gitw_teg_130.sh (11 строк: исключение draft) |
| 58bad704e | architect | SDACHA.md, check_v2.sh |
| 708882089 | adversary | verdicts/adversary/contracts-130-impl-v2.md (FAIL вызова 1) |
| 43e7f78b4 | architect | SDACHA.md, check_v2.sh, model/gitw_teg_130.sh, podmena.py, red_teg_posle_teksta_130.sh |
| 3d5e6a5e0 | implementer | scripts/gitw_teg_130.sh (19 строк: `ls-tree -z`, разбор по NUL) |
| b4b5d0ece | architect | SDACHA.md, check_v2.sh |
| 94eebf002 | adversary | verdicts/adversary/contracts-130-impl-v2-vyzov2.md |

`git diff --name-only d6d67eb96..OBJECT` — 10 путей:
- зона architect (frozen 130/2, стр. 80) — 6 путей: contracts/130-…, fixtures/workshop_project/teg_posle_teksta_130/ ×5;
- зона implementer (стр. 81) — scripts/gitw_teg_130.sh;
- судейские — 3 вердикта.

Выхода за зоны нет. `scripts/gitw` не менялся.

`git diff --quiet 6b16e2877 HEAD -- contracts/ scripts/gitw scripts/gitw_preflight_071.sh fixtures/gitw fixtures/gitw_predpolet` → rc 0. Контракт после заморозки не правился, 071/045 и их батареи не тронуты.

Атомарность: у implementer два коммита, по одному на дефект, каждый со ссылкой «130 v2» и только с файлом своей зоны. Implementer фикстуры не трогал. Architect после реализации (b4b5d0ece) правил только SDACHA.md и check_v2.sh: `run 1` → `run 0` для `--repo . --seed 7`. Переход заранее назван в критерии 2 контракта: «После реализации implementer та же полная команда → rc 0».

## 2. Неподгонка (п.2 задания)

`git diff 6b16e2877..OBJECT -- contracts/` пуст. Изменения фикстур — добавления и одно ужесточение. Проверено своей мерой:
- Клетки. Множество CELLS носителя — 67 id, на OBJECT — 83. `comm -23 старые новые | wc -l` → 0: ни одна прежняя клетка не удалена. Добавлены ровно c68–c83.
- Стабы. Пары `(sid, клетка)` первых 48 стабов на носителе и на OBJECT совпадают (md5 ef5d6359…). Якоря s47/s48/s49 адаптированы к массиву `names` (`[ -z "$names" ]` → `[ "${#names[@]}" -eq 0 ]`, `${pre_re}` → `$draft_path`): дефект-класс тот же. Добавлены s52–s59 и словарь честных соседей NEIGHBORS. Сосед исполняется и на модели, и на той же мутации. Это ужесточение: стаб, ломающий любой вход, больше не засчитывается.
- Раннер. Удалённые строки — только расширения case-списков и одна замена: `grep -Fxq "$expected_line"` → `test "$(<err)" = "$expected_line"`. Новое сравнение строже: требует равенства всего stderr, а не одной строки.
- check_v2.sh `--gates`: удалена дверь `pre_critic` — см. С-1. Приёмка от этого не ослаблена: я прогнал `pre_critic` сам, rc 0.

**Красное предъявлено мною** на одноразовых кандидатах. Дерево OBJECT; `scripts/gitw_teg_130.sh` взят из старого коммита:
- `c_prez` — из 4d73554fe, blob d08ee194…, код v2 до `-z`;
- `c_carrier` — из 6b16e2877, blob db1be2f1…, носитель.

Раннер и клетки — с OBJECT. `B=bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh`.
```
$ B --candidate …/c_prez --cell c68-dva-lf --seed 7
  КЛЕТКА c68-dva-lf: РАСХОЖДЕНИЕ — publish rc=0, ожидался 1; … * [new tag] frozen/contracts/244/1 -> frozen/contracts/244/1
rc=1
$ B --candidate …/c_prez --cell c69-dva-kavychka --seed 7
  КЛЕТКА c69-dva-kavychka: РАСХОЖДЕНИЕ — publish rc=0, ожидался 1; … [new tag] …
rc=1
$ B --candidate …/c_prez --cell c79-odin-lf --seed 7
  КЛЕТКА c79-odin-lf: РАСХОЖДЕНИЕ — publish rc=1, ожидался 0; stderr: gitw ТЕГ-ОТКАЗ: frozen/contracts/244/1: текст не в main цели: под тегом файлов contracts/244-*.md: 0 (нужен ровно один)
rc=1
$ B --candidate …/c_prez --cell c83-odin-kavychka-bez-accept --seed 7
  КЛЕТКА c83-odin-kavychka-bez-accept: РАСХОЖДЕНИЕ — нет точной причины отказа: … вердикт критика не в main цели …
rc=1
$ B --candidate …/c_carrier --cell c68-dva-lf --seed 7      → rc=1 (publish rc=0, ожидался 1)
$ B --candidate …/c_carrier --cell c69-dva-kavychka --seed 7 → rc=1 (publish rc=0, ожидался 1)
$ B --candidate …/c_carrier --cell c79-odin-lf --seed 7      → rc=1 (publish rc=1, ожидался 0; n=0)
$ set -o pipefail; B --candidate …/c_prez --seed 7 | grep -E "РАСХОЖДЕНИЕ|ИТОГ"
  КЛЕТКА c68…c83: РАСХОЖДЕНИЕ (16 строк, ровно c68–c83)
  ИТОГ 130 (продукт): клеток 83, сошлось 67, расхождений 16 (seed 7, NNN 244, v 1)
rc=1
```
Красные ровно c68–c83, прежние c01–c67 сходятся. Это совпадает с отрицательным контролем SDACHA (там он снят на dbf7350cc = 43e7f78b4 без вердикта adversary). Код до `-z` красен на новых клетках, OBJECT зелёный (§3): проверка различает дефект, а не подогнана.

## 3. Сырой вывод на OBJECT (п.3 задания)

`HEAD=94eebf002d5476a9cb7f91122955b8edce4fb11e`. Перед прогонами load1 4.4–14; диск 84%. Каждая команда — со своим `TMPDIR=$(mktemp -d)`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`.
```
$ B --catalog | grep -E '^(CELLS|STABS) '         → CELLS 83 / STABS 56            rc=0
$ B --repo . --seed 7    → ИТОГ 130 (продукт): клеток 83, сошлось 83, расхождений 0 (seed 7, NNN 244, v 1)   rc=0
$ B --repo . --seed 42   → ИТОГ 130 (продукт): клеток 83, сошлось 83, расхождений 0 (seed 42, NNN 272, v 1)  rc=0
$ B                      → ИТОГ 130 (продукт): клеток 83, сошлось 83, расхождений 0 (seed 514, NNN 241, v 2) rc=0
$ B --repo . --legacy --seed 7 → ИТОГ 130 (продукт): клеток 48, сошлось 48, расхождений 0                      rc=0
$ B --model --seed 7     → ИТОГ 130 (модель): клеток 83, сошлось 83, расхождений 0                               rc=0
$ B --model --seed 42    → ИТОГ 130 (модель): клеток 83, сошлось 83, расхождений 0                               rc=0
$ B --stabs --seed 7     → ИТОГ 130 (стабы): стабов 56, поймано 56, непойманных 0                                rc=0
$ B --stabs --seed 42    → ИТОГ 130 (стабы): стабов 56, поймано 56, непойманных 0                                rc=0
$ B --stabs --legacy --seed 7 → ИТОГ 130 (стабы): стабов 29, поймано 29, непойманных 0                           rc=0
$ B --cell net-takoj     → NOT_IMPLEMENTED: нет такой клетки: net-takoj                                          rc=2
```

**Своя мера** (не строка ИТОГ). Скрипт считает строки `^КЛЕТКА`/`^СТАБ`/`^СОСЕД` в выводе:
- `--stabs --seed 7`: rc=0; `ПОЙМАН —` 56; «НЕ ПОЙМАН/РАСХОДИТСЯ» 0; `СОСЕД …: СОШЛОСЬ` 8; уникальных s 56.
- CELLS по массиву кода раннера: 83 уникальных id. STABS по кортежам `('s…` в podmena.py: 56.
- Своя мера на `--repo . --seed 7` дала один раз rc 1 — это Н-1.

Соседние барьеры (тот же клон OBJECT):
```
$ bash fixtures/_krasnye_045.sh scripts/gitw          → gitw/red_gitw_obmen.sh rc=0; итог: 1 файлов, провалов 0      rc=0 (59s)
$ bash fixtures/gitw/red_gitw_obmen.sh                → gitw: батарея зелёная (клетки г0-г28б + 38 стабов на своих клетках)  rc=0
$ bash fixtures/check_no_leak/red_dver_retake_ahead.sh → ok: дверь ahead-переснятия 056 — все ворота пройдены (а0..а10, два прогона)  rc=0
$ bash fixtures/check_metering/red_home_raskrytie_064.sh → ok: 064 — … (ЗК зелёный, С1-С4 пойманы, все ТРИ клетки боли зелёные)  rc=0
$ bash fixtures/workshop_project/dver_brifa_203/red_dver_brifa_203.sh --repo . → CELLS=21 STABS=0 FAILURES=0 ZHIVYH=0  rc=0
$ bash fixtures/_krasnye_071.sh                        → честные клетки: 41/41 зелёные; стаб-пак 21/21 + дифф 21/21  rc=0 (2436s)
```

Двери формы, критерий 5 контракта:
```
$ bash scripts/pre_critic.sh contracts/130-teg-posle-teksta.md                → КРИТИК: дверь зелёная   rc=0 (332s)
$ bash scripts/check_threat_model.sh . contracts/130-teg-posle-teksta.md      → ЗАЩИЩАЕТ 6, НЕ ЗАЩИЩАЕТ 6 rc=0
$ bash scripts/check_provodka.sh --grammar . contracts/130-teg-posle-teksta.md → rc=0
$ bash scripts/check_provodka.sh . contracts/130-teg-posle-teksta.md           → rc=0 (полная проводка)
$ bash scripts/check_spec_ready.sh . contracts/130-teg-posle-teksta.md         → OK rc=0
$ bash scripts/check_precision_gate.sh . contracts/130-teg-posle-teksta.md     → OK rc=0
$ bash scripts/check_ceilings.sh .                                             → потолки в порядке rc=0
$ bash fixtures/workshop_project/teg_posle_teksta_130/check_v2.sh --syntax     → CHECK_V2 mismatches 0 rc=0
$ SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=600 bash scripts/check_sdacha.sh . contracts/130-teg-posle-teksta.md --run
                                                                               → СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=4) rc=0
$ bash scripts/validate_std.sh bash scripts/gitw_teg_130.sh                    → SC2034 rc appears unused, rc=1 (С-4)
```

**Живой контрпример блока вызова 1** (`.rev130/probe_lf.sh`).
- Мир: свой bare-origin и клон, `core.quotepath=true`. В main лежат `contracts/130-main.md`, `contracts/130-evil<LF>.md` и `verdicts/critic/contracts-130-v1.md` (accept); над тем же коммитом стоит тег.
- Вызов: `GIT_EXCHANGE_GUARD_CANONICAL=<bare> bash <scripts>/gitw push origin refs/tags/frozen/contracts/130/1`.
- Наличие тега на цели проверяется отдельным `git --git-dir <bare> show-ref --verify`.
```
  ls-tree без -z: "contracts/130-evil\n.md"|contracts/130-main.md|
--- two-obj      [130-main.md + 130-evil<LF>.md, OBJECT]   rc=1
  stderr: gitw ТЕГ-ОТКАЗ: frozen/contracts/130/1: текст не в main цели: под тегом файлов contracts/130-*.md: 2 (нужен ровно один)
  тег на цели: show-ref rc=1
--- two-prez     [тот же мир, гард 4d73554fe]             rc=0   * [new tag] …   тег на цели: show-ref rc=0
--- two-carrier  [тот же мир, гард 6b16e2877]             rc=0   * [new tag] …   тег на цели: show-ref rc=0
--- one-obj      [единственный 130-only<LF>.md, OBJECT]   rc=0   тег на цели: rc=0   (prez/carrier: rc=1, n=0)
--- cr-obj       [130-main.md + 130-a<CR>.md, OBJECT]     rc=1   … : 2 (нужен ровно один); тег на цели: rc=1 (prez/carrier: rc=0, тег ушёл)
--- draft-obj    [130-main.md + 130-v2-draft.md, OBJECT]  rc=0   тег на цели: rc=0   (carrier: rc=1 n=2 — исходная боль R-1135 п.6)
hold rc=0
gitw ТЕГ-ОТКАЗ: frozen/contracts/130/1: текст не в main цели: под тегом файлов contracts/130-*.md: 2 (нужен ровно один)
publish rc=1
refs после publish:  refs/frozen-hold/contracts/130/1      (локального refs/tags/frozen нет)
тег на цели: show-ref rc=1
```
Блок вызова 1 закрыт на OBJECT. Тот же мир на коде до `-z` публикует тег. Это красное предъявлено.

Поправка о собственной пробе: первая редакция `probe_lf.sh` передавала имена через `read`. `read` резал имя с LF, и мир «двух файлов» фактически содержал один `.md`. Результат той редакции не засчитан. В исправленной редакции имена идут отдельными аргументами, и печать `ls-tree без -z` подтверждает состав мира.

Код production (OBJECT, `judge_tag`, стр. 76–104):
- `mapfile -d '' -t names < <(objgit ls-tree -z --name-only …)` — и для корня, и для `.harness/`;
- fallback выбирается до draft-фильтра;
- draft исключается только при точной форме `^${pre_re}${dir}/${nnn}-v([0-9]+)-draft\.md$` и при `k =~ ^0*([2-9]|[1-9][0-9]+)$`.

Своим разбором я проверил k = 01, 1, 000, 0010, 2, 12: исключаются только k ≥ 2. Регулярное выражение bash без REG_NEWLINE: `[^/]+` захватывает LF, а `$` совпадает только с концом строки. Поэтому `130-evil\n.md` считается, а `130-v2-draft\n.md` исключением не является (клетка c77). Неудачный `ls-tree` даёт пустой массив и в итоге n=0 — это отказ, fail-closed.

## 4. CI (п.4 задания)

`gh api repos/a3ka/dev-harness/actions/runs?head_sha=94eebf002…` — один прогон 50460757603 `ci` (pull_request, .github/workflows/ci.yml). Итог: `completed success head=94eebf002d5476a9cb7f91122955b8edce4fb11e`.

Check-runs коммита: total=17. Из них 16 `completed/success` и 1 `completed/skipped` — `vorota`. По `ci.yml:64` `vorota` идёт только при `github.event_name == 'push'`, на pull_request штатно пропускается.

Положительное свидетельство шага 130 на точном HEAD: job 155699621623 (lane l5, success). Лог: `HEAD is now at 94eebf002 130 v2: adversary повтор проверки путей`, затем `ИТОГ 130 (продукт): клеток 83, сошлось 83, расхождений 0 (seed 8456, NNN 132, v 1)` и `замер: check:teg-posle-teksta-130-family-selftest 7`. Шаг 071 (`check:gitw-predpolet-family-selftest`) — lane l6, success.

`check_ci_gate.sh` я не запускал — см. Н-2.

## 5–6. Остатки вне зоны и мёртвое

- Другие читатели `ls-tree --name-only` без `-z` — совет С-3, не блок. Их предмет 130 v2 не заявлял: зона implementer — `scripts/gitw_teg_130.sh scripts/gitw`.
- Отладочных файлов, tmp/ и draft-файлов в дельте нет: 10 путей §1, все штатные. `check_v2.sh` — служебный прогон, названный в контракте («Служебный прогон сдачи»).

## Паразитная сложность (050)

- **`judge_tag`: `-z` + `mapfile` + цикл `for` (3d5e6a5e0).**
  1. Свойство: И-4 «ровно один `<dir>/<NNN>-*.md`» по полным путям.
  2. Состояние — локальный массив, явное.
  3. Меняется 1 файл плюс зеркальная модель в зоне architect — как и до дельты.
  4. Интерфейс гарда не менялся.
  5. Потребитель — c68–c83 в `--repo` и CI-шаг l5.

  ESSENTIAL. Более простой формы, проходящей c68/c79, нет: построчное чтение красно.
- **Исключение draft (4d73554fe).**
  1. Свойство: Грамматика v2, R-1135 п.6.
  2. Новое состояние не вводится.
  3. Модель + production.
  4. Интерфейс не менялся.
  5. Потребители — c49–c67.

  ESSENTIAL.
- **Клетки c68–c83 (семья фикстур).** Закрывают FAIL вызова 1. Потребитель — CI-шаг. ESSENTIAL.
- **Стабы s52–s59 + NEIGHBORS + ветка соседа в раннере.**
  1. Свойство: §Конструкция «связи мутаций и различающих входов — только podmena.py».
  2. Состояние явное — 4-е поле `podmena.py list`.
  3. Вместе меняются по-прежнему два файла.
  4. Вывод `list` вырос на одно поле, функциональность — на проверку соседа.
  5. Потребитель — `--stabs` (check_v2 `--batteries`); в CI не подключён, как и прежние `--stabs`.

  ESSENTIAL: более простой формы, проходящей К-08 SDACHA, не названо.

## ОСТАТОК / СВЕРКИ

ОСТАТОК: строк `НЕ ЗАЩИЩАЕТ` с ловцом reviewer в контракте нет. Ловцы: CI `check:contract-frozen`, cognitive-only, TCB, отказ publish. R-4 — ловец консультант. Кусать нечего.
СВЕРКА-СТАНДАРТОВ: н/п — `grep -nE 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` пуст (rc 1); документов архитектуры и стандарта кода в `docs/` нет.
СВЕРКА-АРХИТЕКТУРЫ: н/п — `git ls-files | grep bindings.json` пуст, модели 188 у станционного репо нет. Размещение: гард остался в `scripts/`. Зависимости и писатели прежние: пишутся только `refs/frozen-hold/*` и `refs/tags/frozen/*`, как в 130/1. Долг не расширен. Находка 188 не заводилась.
FAST-TRACK: н/п — класс рисковый, маршрут через adversary.
Мобильный экран: н/п.

## Находки (reslop)

---
status: ready
---
- [ ] **С-1 (совет, architect).** `SDACHA.md` и `check_v2.sh --gates` (b4b5d0ece/43e7f78b4) сняли дверь `bash scripts/pre_critic.sh contracts/130-teg-posle-teksta.md`. Критерий 5 контракта её называет. Лист больше не несёт весь критерий 5. Мой прогон на OBJECT — rc 0 («КРИТИК: дверь зелёная», 332 с), так что критерий выполнен. Советую вернуть дверь в лист либо явно назвать в контракте при следующей версии, кто её исполняет.
- [ ] **С-2 (совет, orchestrator/adversary).** Вердикт вызова 1 (708882089) перезаписал `verdicts/adversary/contracts-130-impl-v2.md`. На main этот файл был `accept` круга 2 реализации 130 v1 (9b46e3568, OBJECT 0e12b19d7). После слияния в дереве main по этому пути будет FAIL вызова 1 v2. История цела, `zamok_predmeta.sh:1959–1968` судит по коммитам. Но имя «impl-v2» одновременно значит «контракт v2» и «круг 2 v1». Советую развести схему имён.
- [ ] **С-3 (совет, вне зоны, R-4).** Другие читатели `ls-tree --name-only` без `-z`: `scripts/dovodka_ui.sh:144`, `scripts/make_task.sh:930`, `scripts/check_skills.sh:292`, `scripts/lib_zones.sh:311` и `:472`. В задании указана `lib_zones.sh:250` — это строка комментария, реальные вызовы на 311/472. Предметом 130 v2 они не заявлены.
- [ ] **С-4 (совет, implementer, не новое).** `validate_std.sh bash scripts/gitw_teg_130.sh` → rc 1, SC2034 `rc appears unused` на стр. 168 (`sostav`). Тот же отказ на гарде 4d73554fe (стр. 154 носителя) — дельтой не внесён.

## Наблюдения

- **Н-1 (не блок, недоказано).** Из 24 моих продуктовых прогонов `B --repo . --seed 7` на OBJECT ровно один дал rc 1: 83 строки КЛЕТКА, 82 сошлось, 1 расхождение, при этом c68–c83 сошлись все 16. Прогон шёл одновременно с `pre_critic` в том же клоне при load1 ≈ 30. Скрипт подсчёта (`count.sh`) не сохранил имя клетки — пробел моей меры. Остальные 23 прогона дали rc 0, 83/83: 9 последовательно в том же клоне, 6 параллельно (2×3) в том же клоне, 8 в отдельном клоне `obj2` под нагрузкой батареи 071. CI на HEAD тоже 83/83 (seed 8456). Дефект production не доказан. Ловец — CI-шаг l5. Если повторится, оркестратору: снять полный вывод клетки.
- **Н-2 (не блок).** `check_ci_gate.sh` (режим 4б) требует, чтобы sha лежал на `origin/main` (`scripts/check_ci_gate.sh:184–188`, «коммит … не на origin/main»). Голова PR до слияния этому по построению не отвечает. Кроме того, у моей копии нет remote. Поэтому дверь не запускалась. CI удостоверен напрямую по GitHub API (§4). Дверь `check_ci_gate.sh` на main после слияния — за оркестратором.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Reviewer130v2` rc 0:
```
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer130v2	94eebf002d5476a9cb7f91122955b8edce4fb11e
```

НЕ ПРОВЕРЕНО:
- живой push тега на origin станции;
- сквозной done/ленд 273 (R-4);
- `check_ci_gate.sh` (Н-2);
- полный набор каждой отдельной мутации на всей батарее.
