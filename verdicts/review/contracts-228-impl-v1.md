FAIL
OBJECT=732e9db9a4f5af87a09fdd90b9b397fda23cd9ee
СУД: repo=dev-harness; предмет=228; фаза=реализация; роль=reviewer; вызов=1 (полный); модель-план=anthropic/claude-opus-5-5; сессия=Rev228; предыдущий=verdicts/adversary/contracts-228-impl-v2.md

# Вердикт reviewer по реализации контракта 228 (Ш-3)

Итог: **FAIL** — 2 блока, 4 совета. Находки в reslop-формате: `.review/2026-11-29-01.md`.

Копия судьи: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t6e365974c/m`. Я сделал `git switch -C wip/228/reviewer 732e9db9a4f5af87a09fdd90b9b397fda23cd9ee`, затем `git rev-parse HEAD` → `732e9db9a4f5af87a09fdd90b9b397fda23cd9ee`.
- Scratch и TMPDIR: `tmp/rev228` внутри копии.
- Git-эксперименты шли в одноразовом клоне `tmp/rev228/pre` (`git clone --no-hardlinks --no-checkout`, свой `.git`). GIT_DIR/GIT_WORK_TREE на основной .git не использовал, push не делал.
- Контракт: `frozen/contracts/228/2^{commit}:contracts/228-sh3-owner-overrides.md`. SourceCanon не объявлен. Архитектура 188 по контракту не применима.

## (1) Область правки и зоны

`git log --format='%h %an' a0d3ee3dd..732e9db9a` и `git diff-tree --name-only -r` по каждому коммиту:

| коммит | автор | пути | ЗОНА |
| --- | --- | --- | --- |
| 2e8a537db | implementer | registry/owner-overrides.tsv, scripts/check_charter.sh, check_contract_frozen.sh, check_protected.sh, check_zones.sh, lib_owner.sh | implementer — в зоне |
| 27bf388a2 | orchestrator | .github/workflows/ci.yml, registry/ci-steps.tsv, registry/ci-zamery.tsv | orchestrator — в зоне |
| 3173222ac | architect | fixtures/workshop_project/charter_tekst_do_tega_210/{SDACHA.md,probe.py} | architect (v2 ЗОНА) — в зоне |
| 7116f5208 | architect | fixtures/workshop_project/owner_overrides_228/{SDACHA.md,build.py,probe.py,source.json,stabs/mutations.json} | architect — в зоне |
| 732e9db9a | implementer | scripts/check_charter.sh | implementer — в зоне |

Всего 16 файлов, +1057/−425. Путей вне ЗОН нет. Нормативные документы (AGENTS.md, roles/, contracts/) не тронуты, контракт после freeze тоже.

Атомарность: одна задача — один коммит у каждой роли. 2e8a537db сводит три коммита предшественника (ed47d9ad6, 6f30583db, 582dc6506) в один перенос на main, и это один предмет.

Есть одно превышение формулировки ПЕРЕСЕЧЕНИЯ check_zones «только источник исторических исключений»: правка конвейера ls-tree против SIGPIPE. Её требует И7 (замер в 6f30583db: 141/141/141). Записал как С-1.

## (4) Сырой вывод — мои прогоны на OBJECT

`W=fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh`, TMPDIR=`<копия>/tmp/rev228`, `VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck`.

```
W --repo .     RC=0  KLETKI=141 ZELENYE=141 KRASNYE=0                         (47.5 c)
W --model      RC=0  KLETKI=141 ZELENYE=141 KRASNYE=0
               HISTORICAL_SNAPSHOT complete=false REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312 MISMATCHES=0
               SNAPSHOT_CELLS=9 SNAPSHOT_STABS=6 ZHIVYH=0; HISTORICAL_POLICY_CELLS=5 KRASNYE=0   (42.0 c)
W --stabs      RC=0  … HISTORICAL_STABS=4 BINDINGS=4 ZHIVYH=0 (основная часть STABS=53 BINDINGS=121 ZHIVYH=0)
W --catalog    RC=0  CELLS=141 STABS=53 BINDINGS=121 ROWS=148 MATRIX=586
               HISTORICAL_POLICY_CELLS=5 HISTORICAL_STABS=4; SNAPSHOT_CELLS=9 SNAPSHOT_STABS=6
W --parsing    RC=0  БАТАРЕЯ owner228: итог 4/4 классов закрыто
W --sintaksis  RC=0  SYNTAX rc=0   (pinned shellcheck 0.11.0 читаем, запуск состоялся)
bash fixtures/workshop_project/charter_tekst_do_tega_210/red_charter_tekst_do_tega_210.sh --repo .
               RC=0  ИТОГ 210: KLETKI=342 ZELENYE=342 KRASNYE=0                (47.1 c)
bash scripts/gen_ci_steps.sh --check                                  rc=0
bash scripts/check_ci_weights.sh                                      rc=0  ok: веса по замеру: 142 ключей
bash scripts/check_provodka.sh . contracts/228-sh3-owner-overrides.md rc=0
python3 fixtures/workshop_project/owner_overrides_228/context.py       rc=0
```
`KRASNO snapshot …` в выводе `--model` — намеренные негативные пробы снимка, итог снимка ZHIVYH=0. Последние четыре режима я гнал одной цепочкой, 90.3 с суммарно.

Допуск:
```
bash scripts/pre_critic.sh contracts/228-sh3-owner-overrides.md   (без VALIDATE_STD_SHELLCHECK)  rc=1
   ОТКАЗ: сдаточный лист красен (rc=1): строка 9: фактический rc=2 ≠ заявленного 0: … --sintaksis   — среда, не предмет
VALIDATE_STD_SHELLCHECK=<pinned 0.11.0> bash scripts/pre_critic.sh contracts/228-sh3-owner-overrides.md
   rc=0  КРИТИК: дверь зелёная; ok сдаточный лист красен; ok проводка красна   (306.9 c)
```
`check_sdacha.sh --run` и регресс 200/207/217/218 я не гонял, чтобы не перегружать машину на время ручного `--historical`: их заявляет implementer (200/207/217 rc 0), и CI PR #1479 их прогоняет. Здесь это НЕ ПРОВЕРЕНО мной.

## (3) Красное предъявлено, проверки не подогнаны

Батарею OBJECT я прогнал против production до исправления, на клоне `tmp/rev228/pre` @ 3173222ac:
```
W --repo <клон@3173222ac>  RC=1  KLETKI=141 ZELENYE=133 KRASNYE=8
  KRASNO authority-self-permit, -star, -prefix, -committed, -delete, -rename, -merge, check_staged:carrier
```
Значит, 8 новых клеток 7116f5208 красны против сломанной реализации и зелёны на 732e9db9a. Порядок правильный: architect (7116f5208) идёт раньше implementer (732e9db9a). Файлы батареи implementer не трогал — у его коммитов только пути `scripts/` и `registry/`.

Стабы (Н-39) лежат в `stabs/mutations.json`. Они мутируют reference `build.py`/`model/`, а не production: `probe.py --stabs` → `materialize(..., model=True, mutation=m)`. Production `lib_owner.sh` написан на чистом bash, а у модели — встроенный python (`ast.parse(... "<<'PY'")`). Поэтому клетки не выведены из production-текста.

Подгонка всё же есть, в одном месте: клетка `authority-self-permit-merge` обходит дефект production и reference. См. Б-1.

## Своя мера (B2d) — миграция данных

Скрипт `tmp/rev228/migr.py` (scratch, не коммитится) сравнивает SHA40-литералы исполняемых строк base-дверей a0d3ee3dd с реестром:
```
TSV_ROWS 219
check_charter          exec_sha_uniq 93  tsv_sha_uniq 93  exec_not_in_tsv 0  tsv_not_in_exec 0
check_zones            exec_sha_uniq 46  tsv_sha_uniq 45  exec_not_in_tsv 1 (4b825dc6… — пустое дерево, теперь plumbing hash-object)  tsv_not_in_exec 0
check_protected        exec_sha_uniq 10  tsv_sha_uniq 10  0 / 0
check_contract_frozen  0 / 0
AFTER: исполняемых SHA40 в четырёх дверях: 0/0/0/0
SCOPES_STAR 2 (0678a949…, 81e6e252… — whole-commit в базе, case "$c" без пути), PREFIX 11
```
- Ключи: grandfather 92, permit 9, delete 13, mint 16 (все `orchestrator` + `registry/contracts.tsv`, как в ветви mint базы), process 87, по одной строке skip-version у двух дверей.
- Строк с основанием, отличным от R-0114, 71: 5 grandfather и 66 process. Это совпадает с заявлением 2e8a537db. Основания R-0212/R-0198 есть в комментариях base-дверей (`check_zones.sh:1718,1730,1745`, `check_charter.sh:323`).
- Дубликатов первых четырёх полей 0. Байтов вне `\t \x21-\x7e` и пробелов 0. Файл кончается LF.

## Блоки

### Б-1 — санкционированный merge с дельтой носителя навсегда красит check_charter

ОБЯЗАТЕЛЬСТВО:
- И5: «добавление, изменение… и merge-дельта требуют строки … РАЗРЕШИЛ-ВЛАДЕЛЕЦ: registry/owner-overrides.tsv <причина> в теле ТОГО ЖЕ коммита». Значит, санкционированная merge-дельта допускается.
- И7: на валидном источнике прежние решения и текст диагностики сохраняются.

МЕСТО:
- `scripts/check_charter.sh:838`: `owner_file_commits="$(g log --format=%H --no-renames --diff-merges=first-parent ustav/1..HEAD -- registry/owner-overrides.tsv)"`, затем `while read owner_c … razreshil "$owner_c" registry/owner-overrides.tsv || bad …`.
- На git 2.43.0 (`git --version`) `--diff-merges=first-parent` выводит patch merge-коммита. В этой копии `git log --format=%H --no-renames --diff-merges=first-parent -1 0cdada75d -- .` печатает sha и следом `diff --git a/contracts/228-… …`.
- Каждая строка patch уходит в razreshil как коммит. Другие проходы той же двери проверяют протокол: `check_charter.sh:1017,1026` — `40:*|64:*` и hex.
- Источник того же текста — reference `fixtures/workshop_project/owner_overrides_228/build.py:91`.

ВХОД 1 — минимальный мир, `tmp/rev228/merge_carrier.sh`, настоящие git init/commit/merge:
```
ustav/1 на base(AGENTS.md, ROADMAP.md)
side: добавить registry/owner-overrides.tsv (1 строка check_charter/grandfather), тело несёт
      «РАЗРЕШИЛ-ВЛАДЕЛЕЦ: registry/owner-overrides.tsv перенос по контракту 228»
main: README.md; git merge --no-ff side, тело merge несёт ту же строку РАЗРЕШИЛ-ВЛАДЕЛЕЦ
$ bash tmp/rev228/merge_carrier.sh <копия> <копия>/tmp/rev228/w1
check_charter (fast) rc=1
  FAIL уставной документ изменён без разрешения владельца: registry/owner-overrides.tsv в diff --g
  FAIL … в index 00 | в new file | в --- /dev | в +++ b/re | в @@ -0,0  | в +check_c
  fatal: ambiguous argument 'diff --git a/registry/owner-overrides.tsv b/registry/owner-overrides.tsv': unknown revision …
check_charter --oracle rc=1   (те же 7 FAIL)
контроль: тот же мир, HEAD=side (линейно, санкционированное добавление): check_charter rc=0
```

ВХОД 2 — дерево предмета. Клон `tmp/rev228/pre`, `git checkout -B landsim a0d3ee3dd`, затем `git merge --no-ff 732e9db9a` с телом «Merge pull request #1479 …» и строкой `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: registry/owner-overrides.tsv …`:
```
merge eeea480cac5ef4c8c571a1869f53acbb561ee49f (parents a0d3ee3dd…, 732e9db9a…)
bash scripts/check_charter.sh .  → FAIL по носителю: 102 «в +check_c», 104 «в +check_z», 13 «в +check_p»,
   по одному «в diff --g», «в index 00», «в new file», «в --- /dev», «в +++ b/re», «в @@ -0,0 » = 225
   (219 = число строк реестра + 6 заголовков diff)
git log --format=%H --no-patch --no-renames --diff-merges=first-parent ustav/1..HEAD -- registry/owner-overrides.tsv
   → eeea480cac5ef4c8c571a1869f53acbb561ee49f, 2e8a537dbbf153e5e820eca86ffa1d5e4172e977   rc=0
```
Прочие FAIL в клоне — публикация frozen 210 без живого origin. Они одинаковы с контрольным прогоном на 732e9db9a (`CONTROL rc=1`, `contracts/228…в 74f6d2e0`, `contracts/218…` и т.д.) и к находке не относятся.

ДОСТИЖИМОСТЬ:
- Любой merge-коммит, чей first-parent diff меняет носитель. Сюда входит ленд самого PR #1479 merge-коммитом (так лендятся PR на main: 0cdada75d, 1bd39a206) и каждая будущая правка реестра через PR.
- Носитель по И5 нельзя освободить ни grandfather, ни permit, а строки diff не пройдут razreshil никогда. Первый такой merge в first-parent истории main оставит check_charter красным навсегда, в обоих режимах.

ПОЧЕМУ БАТАРЕЯ НЕ ЛОВИТ:
- Клетки «санкционированный merge носителя → rc 0» нет.
- `authority-self-permit-merge` проверяет «rc 1 и нет ok-строки» и прямо оговаривает дефект. `probe.py:366-367`: «in the merge world rc stays 1 even on production (diff noise of the owner-file log)».
- `SDACHA.md:207` относит его к «качеству диагностики, не обходу», вне предмета. Классификацию я не принимаю: на санкционированном входе дверь даёт ложный отказ, который нельзя снять. Это прямое противоречие И5 в коде, который ввёл сам 228. Решения владельца о выносе в отдельный контракт в контракте и ROADMAP нет.

ЗАКРЫВАЮЩЕЕ СВОЙСТВО:
- Санкционированный merge с дельтой носителя → check_charter rc 0 в обычном режиме и в `--oracle`.
- Несанкционированный merge → rc 1 с одной строкой «… registry/owner-overrides.tsv в <merge8>». Мусорных FAIL быть не должно.
- Простая форма: `--no-patch` в вызове `:838` (выше показан ровно нужный список) или протокол `-z` с проверкой hex, как в `:993-1027`.
- Правится в двух местах: production (implementer) и `build.py:91` плюс новая клетка (architect).

Класс: перенос граней — merge-грань И5 реализована только для отказа.

### Б-2 — CI-шаг не вызывает --model и --catalog

ОБЯЗАТЕЛЬСТВО: ПРОВОДКА-ЭНФОРСМЕНТ контракта 228: «Self-test 228 до реализации вызывает --model/--stabs/--sintaksis/--catalog/--parsing, после также --repo .».

МЕСТО: `registry/ci-steps.tsv:343` содержит только `W --repo . && W --stabs && W --parsing && … W --sintaksis`. Сообщение 27bf388a2 это и называет: «--repo 47 + --stabs 66 + --parsing 15 + --sintaksis ~12».

ДОСТИЖИМОСТЬ:
- `--catalog` (сверка census, `probe.py:778-779` → `SOURCE_CENSUS_DRIFT`) в CI не идёт.
- Полный `--model` не идёт. `--stabs` на честном reference гонит только 103 привязанные клетки, а `--parsing` — 4 клетки `--model --cell`. 38 из 141 клетки на reference в CI не проверяются.
- Регресс reference или дрейф census после ленда пройдёт зелёный CI, хотя приёмка требует `W --model` rc 0 и `W --catalog` rc 0.
- У соседних семей `--model` в шаге есть: ci-steps.tsv:325 (210), :328 (217), :340 (227), :342 (226).

ЗАКРЫВАЮЩЕЕ СВОЙСТВО: шаг вызывает все шесть режимов, замер снят заново, `gen_ci_steps --write/--check` rc 0.

## Советы

Подробно — в `.review/2026-11-29-01.md`, С-1…С-4:
- С-1 — правку check_zones против SIGPIPE назвать в ленд-коммите или в SDACHA.
- С-2 — переснять устаревший замер 150/140 с; поправить «4 стаба» в 27bf388a2.
- С-3 — дать безымянному отказу цикла носителя при ошибке `git log` имя.
- С-4 — ленд-merge с дельтой носителя обязан сам нести строку РАЗРЕШИЛ-ВЛАДЕЛЕЦ; GitHub-тело «Merge pull request» её не несёт.

## (2) Соответствие §Предмету (кроме блоков)

- **Читатель.** `scripts/lib_owner.sh` разбирает файл целиком до ответа: ровно 5 TAB, замкнутые ключи, SHA записи 40 lowercase hex, `-` только у skip-version, scope без dot/dotdot/пустых компонентов, actor, `R-NNNN`, календарная дата. NUL → SOH через `tr`, проверяется нехватка завершающего LF. eval и glob из данных нет: prefix — `"${scope%/\*}"/*` с кавычками.
- **Коды и имя отказа.** rc 0/1/2; `OWNER_OVERRIDES_INVALID: registry/owner-overrides.tsv:<n|argument>: …`.
- **Двери.** Все четыре зовут `owner_override_validate || exit 1` до суда.
- **Автор.** mint и process передают автора `"$an"`. grandfather, permit, delete и skip-version вызываются без автора, а значит, и без строк с конкретным актором: все такие строки имеют `*`.
- **Пустое дерево.** Вычисляется plumbing: `g hash-object -t tree --stdin </dev/null`.
- **Грани без изменений.** `[ "$vmax" = "5" ]` у check_zones skip-version сохранён. Whole-commit 0678a949/81e6e252 оставлены `*`/`*`, как в базе (case без пути и без автора).
- **Самоамнистия (И5).** Guard стоит до обеих ветвей razreshil (`check_charter.sh:510`). В `is_charter_path` есть ветвь носителя (`:422`). 8 клеток красны до исправления и зелёны после (см. (3)).

## (5) CI-проводка

Шаг `check:owner-overrides-228-family-selftest`, вес 150, замер `registry/ci-zamery.tsv:145` = `150 140 0` (64 строки реестра замеров тоже несут 0 в 4-м поле). `gen_ci_steps --check` rc 0, `check_ci_weights` rc 0, `check_provodka` rc 0. Неполнота режимов — Б-2.

## (6) Остатки контракта (контракт 192)

НЕ ЗАЩИЩАЕТ контракта 228, пункты по порядку:
- ОСТАТОК: К-1 (подделка строки владельца при общем uid / Git / PATH) — не укусил. Строку `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: registry/owner-overrides.tsv …` в 2e8a537db написал implementer со ссылкой на контракт 228. Это и есть тот cognitive-only остаток правила 11, который контракт признаёт; ловец — origin/CI и независимый суд. Место: тело 2e8a537db.
- ОСТАТОК: К-2 (семантически неверное новое owner-решение) — не укусил. Новых решений нет: 219 строк — перенос, своя мера SHA-паритета выше. Основания 71 строки R-0212/R-0198 взяты из комментариев base-дверей.
- ОСТАТОК: К-3 (новые классы исключений вне ключей) — не укусил. `__owner_key_ok` закрыт семью ключами И2, а `owner_override_has` вызывается только из 7 мест дверей: charter 2, zones 3, protected 1, frozen 1 (`grep -c 'owner_override_has [a-z]'`).
- ОСТАТОК: К-4 (живой пересъём исторического CLI-паритета; ловец — reviewer, полный diff production) — не укусил. Ручной `--historical`: 40 SHA, MISMATCHES=0, complete=false, остановлен по TIME_BUDGET (см. раздел ниже). Полный diff production прочитан: lib_owner.sh целиком, дифф четырёх дверей. Расхождение поведения, кроме Б-1, не найдено. Запись остатка верна по форме: необязательная ручная команда, в CI её нет, она названа cognitive-only, решение о границе — за оркестратором.

## Ручной --historical (необязательная команда, остаток К-4)

```
TMPDIR=<копия>/tmp/rev228 python3 fixtures/workshop_project/owner_overrides_228/historical.py --historical --repo .
… HISTORICAL_SHA <sha> doors=4  (строка на каждый перепроверенный SHA)
UNREPRODUCIBLE 47a12d46a95dc8434c9bc759a43d479b412417e2 check_zones BASELINE_TIMEOUT
HISTORICAL_STOPPED TIME_BUDGET
HISTORICAL_MANUAL complete=false REPRODUCIBLE_SHAS=40 EXCLUDED_SHAS=2 MISMATCHES=0
HIST RC=0            (2400.2 c)
```
Прогон остановился по бюджету времени, полным он не был. На 40 воспроизведённых SHA × 4 двери расхождений нет. Исключено 2: один из них — таймаут baseline check_zones, тот самый класс нестабильности из НЕ ЗАЩИЩАЕТ. Паритет на остальных SHA моим прогоном не доказан: complete=false, как и записано в остатке.

## СВЕРКА-СТАНДАРТОВ

`docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` в станции отсутствуют (`ls` → No such file), AGENTS.md их не объявляет. Сверять не с чем.

## СВЕРКА-АРХИТЕКТУРЫ

Контракт: «АРХИТЕКТУРА: не применимо — станционные двери, продуктовой модели 188 нет». Размещение: новая библиотека `scripts/lib_owner.sh` и реестр `registry/` следуют существующему стилю lib_registry/lib_zones. bindings.json не затронут. Новых писателей и операций нет: реестр меняется только коммитом с санкцией. Долг не расширен. Diff модели — L-уровня нет (модели 188 нет).

## ПРОВОДКА (038) и паразитная сложность (050)

- **ПРОВОДКА.** guard = `red_owner_overrides_228.sh` — барьер именно этого предмета, подключён шагом ci-steps.tsv:343. ПРОВОДКА-ЭНФОРСМЕНТ обоснован честно: перенос данных существующих стражей, поведенческой нормы роли нет. Полнота вызова — Б-2.
- **lib_owner.sh — ESSENTIAL.**
  - (1) Требуется И3: один валидирующий читатель.
  - (2) Состояние — кэш разбора в памяти процесса по ROOT. Он явный (`__OWNER_ROOT`), сбрасывается при смене ROOT.
  - (3) Правка свойства касается одного файла плюс строк реестра. До диффа было три двери.
  - (4) Интерфейс — 2 функции, 4 аргумента, rc 0/1/2. За ним вся грамматика И1/И2/И4.
  - (5) Потребители — четыре двери и приёмка W.
- **registry/owner-overrides.tsv — ESSENTIAL** (Предмет).
- **Фолбэк-стаб `owner_override_stub` в трёх дверях — ESSENTIAL по И3/992.** Нет библиотеки, но есть файл → rc 2. Нет ни того, ни другого → исключений нет, как и раньше. Повтор одного блока в трёх файлах — совет не выношу: так в дереве уже подключаются lib_* (тот же шаблон `if [ -f "$SELF_DIR/lib_….sh" ]`).
- **Цикл носителя в check_charter — ESSENTIAL** по И5. Дефект формы — Б-1.
- **CI-шаг — ESSENTIAL.** Неполнота — Б-2.
