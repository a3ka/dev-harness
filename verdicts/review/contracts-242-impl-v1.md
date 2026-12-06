accept
OBJECT=8895a80f0ddcf5e46d6d1669a0102a4f978bbd6e
СУД: репо=dev-harness; предмет=242; фаза=реализация v1 (носитель от main 43fe6fffe); роль=reviewer; вызов=1/2; модель-план=anthropic/claude-opus-5-5; сессия=Rev242; SHA=8895a80f0ddcf5e46d6d1669a0102a4f978bbd6e; предыдущий=wip/242/adversary (accept на 8895a80f0); исключение=нет
МОДЕЛЬ-ФАКТ: bound trace содержит anthropic/claude-opus-5-5 allowed (две строки) и openai-codex/gpt-6.1-sol denied (объявленный автофолбэк тира); check_sud_model rc0. Ниже — дословные строки, без сокрытия fallback.

## Решение и остатки границы

БЛОКОВ production 242 не найдено. Accept относится к неизменному OBJECT и зоне implementer, не удостоверяет будущую интеграцию CI оркестратором. Копия: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev242`, ветка `wip/242/reviewer`; HEAD при начале суда равен OBJECT. Судья не автор реализации; автор/коммиттер кандидата — implementer, автор неизменённой батареи — architect. Эффективная политика (`python3 -B scripts/judges_policy.py resolve --repo .`, rc0): reviewerCalls=2, adversaryCalls=2, testFinding=residual. Честность production оценена cognitive-only, ловец reviewer.

Сначала проверены все строки «НЕ ЗАЩИЩАЕТ» frozen 242/1:

- ОСТАТОК: К-16 — укусил: сознательно пониженная запись в чужую wip. `OK foreign rc=0 expected=0 EFFECT=True`; участок диффа `scripts/check_staged.sh:499–508`. Это И2/R-0589, не production-дефект. Ловцы: предупреждение/журнал, reviewer, прежняя staged-зона и перечисленные контрактом внешние механизмы.
- ОСТАТОК: К-16 — укусил: отсутствие собственной живой ветки сохраняет прежнюю премису; `no-spawn-main` и `suffix-only` rc0/EFFECT=True; сбор has_own_wip не менялся. Подмена identity/обход хука/враждебный runtime отдельно не атакованы; ловцы — spawn/доставка, доверенный CI и reviewer. Неизменность внешних механизмов установлена по диффу, не полным исполнением.
- ОСТАТОК: К-03 — не укусил в диффе: только три разрешённых файла, без двери B/check_zones и C/freeze_contract. Иные исторические отказы и жёсткий кап не исследованы; их ловцы остаются прежними.

## Находки — полный пакет, статус ready

- [ ] R1 — ОСТАТОК, К-09 (неполнота различения батареи), очередь architect 242, ловец reviewer. Существующая операция `scripts/check_staged.sh:481` — буквальное сравнение последнего компонента с автором. Подмена только этой операции сравнением lower-case проходит неизменённую батарею: `RAW_RC 0 COUNTED_ROWS 33 COUNTED_RED 0`. Независимый настоящий Git-мир: собственная живая `wip/242/implementer`, текущая `wip/242/IMPLEMENTER`, автор implementer, staged `scripts/test.sh` в замороженной зоне. На OBJECT rc0, самостоятельная stderr-строка «ПРЕДУПРЕЖДЕНИЕ: …», stdout начинается с `::warning::`; после мутации rc0, stderr пустой, записи нет. Источник входа — поддерживаемое создание/переключение Git-ветки; источник ошибочного механизма — ослабление существующего равенства, не добавленный произвольный запрет. Нарушаемое свойство И1–И2 — буквальность/видимость несовпадения. Production регистрозависим; дифф не меняет сравнение. Это независимо подтверждает остаток adversary, но не блокирует честную реализацию при testFinding=residual.
- [ ] R2 — ОСТАТОК, К-14/К-07 (негерметичная историческая проверка), очередь architect семьи 080, ловец orchestrator/CI. Прямой `red_dver_bugfiks_080.sh` на одноразовых клонах базы и OBJECT одинаково rc1: стаб-s1 не различён, 8/9; это не регресс 242. Причина: `stub_s1.sh:7–9` читает effective `git config user.name`; `red_dver_bugfiks_080.sh:128–150,371–387` не изолирует глобальный config toy-мира. `git config --show-origin --get user.name` в среде судьи вывел `file:/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.gitconfig implementer`. Тот же OBJECT, с единственным изменением среды `GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null`, даёт rc0 и 9/9. Это доказанная разница среды, способная объяснить зелёный запуск без inherited user.name; фактическое состояние main CI и его global config не запрашивались (живой GitHub исключён заданием), поэтому их зелень не утверждается. Не чинить в 242.

Других блоков или советов не предъявляется. Оба остатка не закрыты этим accept. Находки помещены в единственный разрешённый заданием файл вердикта; продукт не исправлялся.

## Обязательства, область, история

Источник: `git show frozen/contracts/242/1^{commit}:contracts/242-sh7-a-check-staged-vetka.md`, rc0; frozen-коммит `c34eb94d4ac2a8173f3a2365c6b466a2ec00066f`. И1–И5, замена Р2/Р4, приёмка, ЗОНА, ПЕРЕСЕЧЕНИЯ и НЕ ЗАЩИЩАЕТ прочитаны. R-0589/V-0175 сверено с дословной цитатой в frozen и заданием: понижение A после B, C не трогаем. Исходный живой журнал владельца отдельно не удостоверялся.

`git log 43fe6fffe..8895a80f0` (rc0) — один предметный коммит `8895a80f0`, author=committer=`implementer <implementer@dev-harness.local>`, сообщение содержит 242. `git diff --name-only 43fe6fffe 8895a80f0` (rc0), дословно:

```
fixtures/check_staged/case_vetka_chuzhaja_wip.sh
fixtures/check_staged/case_vetka_pohozhaja_wip.sh
scripts/check_staged.sh
```

Это в точности зона implementer; нормативные документы не правились. Полный diff прочитан. Обновлённые комментарии production и заголовки клеток объясняют разрешённую замену старых обязательств; норма под реализацию не подгонялась.

Неподгонка: дерево `fixtures/workshop_project/sh7_a_check_staged_242/` имеет одинаковый tree-id на базе и OBJECT: `82b023d361570b8959e9b49084e9706a235c0b45`; его история указывает на architect-коммит `71aab705c`. Contract blob на frozen-теге и OBJECT одинаков: `fdf1c5a02dbef8dca1fc7c7b840d553e55b39125`. Р1 main: одинаковый blob `def6fac640c686d1ab0029c645e47e1c418a8ae8`; Р3 detached: одинаковый blob `b91f1d81c3eae9eb6a1a693c838471cdb288e319`. Команда сравнения blob-id rc0. Р2/Р4 не удалены: own-контроль явно проверяет rc0; чужая/похожая wip явно проверяет rc0, warning/::warning:: и имя ветки; затем отдельный staged-путь вне зоны. Финальный `|| true` относится к протоколу старого раннера: он снимает настоящий rc барьера и требует именованное красное повторным прогоном. На OBJECT обе клетки предъявлены красными именно «вне зоны:», main/detached — прежней веточной причиной. Проверка двух полных труб дополнительно независима от старых клеток: неизменённый B.

И1: премисы и буквальное сравнение не ослаблены; own/other-number/nested и no-spawn сохраняют поведение. И2: предупреждение только при `wip/*`, stderr плюс экранированный workflow stdout, без выхода из суда путей. И3: ненулевой symbolic-ref обнуляет cur_branch даже при непустом stdout; main/non-wip/detached и обе ошибки — rc1/прежний диагноз. И4: общий цикл судит каждый путь и сохраняет rc1 вне зоны (:975–979); это исполнено для всех форм каталога, identity/control и mint. И5: в каждом запуске B EFFECT=True (HEAD/refs/index/config/files не меняются); новая ветвь только выводит данные. Прежняя mint-развилка и её main-проверка не переписаны.

ПРОВОДКА: `.githooks/pre-commit:35` по-прежнему exec-ит именно check_staged; `registry/ci-steps.tsv:276` сохраняет ap3/check_staged. Guard — барьер данного предмета, а ПРОВОДКА-ЭНФОРСМЕНТ обоснован сменой тяжести существующего решения хука без нормы роли. Новая CI selftest-семья/замер — отдельная зона orchestrator, в OBJECT их нет; данный accept не означает выполненного CI-cutover/наблюдения предупреждений.

Цепочка: critic `verdicts/critic/contracts-242-v1.md` accept на `71aab705c3904b258efa87106ecde63fd6f1f43e` (контракт); adversary `verdicts/adversary/contracts-242-impl-v1.md` прочитан из его собственного коммита `63dbb0c7fe06a89058a8fb74d69ea3965b71f1b1`, accept на текущем OBJECT. Выборочно перепроверены его residual про регистр, fail-closed через B, staged-зона и legacy 080; остальные его атаки не переписывались как собственные. Живой учёт HANDOFF и прежние фактические trace авторов/судей отдельно не удостоверены; перед материализацией это остаётся обязанностью orchestrator.

## Собственные прогоны — команды, сырой результат, rc

B = `bash fixtures/workshop_project/sh7_a_check_staged_242/red_sh7_a_242.sh`.
TMPDIR=`<копия>/tmp/j`. База — `<копия>/tmp/j/base`, отдельный .git, HEAD=`43fe6fffeb5295a0087e4bea12a34e72b2479559`; OBJECT для AP/080/мутаций — `<копия>/tmp/j/obj`, отдельный .git, HEAD=OBJECT. Копии созданы локально, в origin не пушились. Временные изменения production сделаны только в obj и восстановлены в finally; основной кандидат судьи не редактировался.

```
B --repo .  [OBJECT]
KLETKI 33 KRASNYH 0
RC_REPO=0

B --repo .  [base]
KLETKI 33 KRASNYH 15
RC_BASE_REPO=1

B --model
OK future-foreign rc=0 expected=0 EFFECT=True
OK future-own rc=0 expected=0 EFFECT=True
KLETKI 33 KRASNYH 0
RC_MODEL=0

B --stabs
STABY 13 ZHIVYH 0
RC_STABS=0

B --catalog
future-foreign
future-own
RC_CATALOG=0

B --sintaksis
RC_SINT=0

python3 -B fixtures/workshop_project/sh7_a_check_staged_242/context.py
FROZEN_SOURCES 139 INTERSECTIONS 320
RC_CTX=0

bash scripts/verify_antiplacebo.sh . --scope check_staged  [obj]
SCOPED: барьеров 1 из выборки — не для приёмки
  ok   check_staged/case_vetka_chuzhaja_wip.sh: зелёный контроль есть, повторный прогон красный кодом 1 — «вне зоны:»
  ok   check_staged/case_vetka_detached.sh: зелёный контроль есть, повторный прогон красный кодом 1 — «вне своей ветки wip/»
  ok   check_staged/case_vetka_pohozhaja_wip.sh: зелёный контроль есть, повторный прогон красный кодом 1 — «вне зоны:»
  ok   check_staged/case_vetka_rabochij_na_main.sh: зелёный контроль есть, повторный прогон красный кодом 1 — «вне своей ветки wip/»
барьеров: 1 · фикстур: 33 · предъявлено красным повторным прогоном: 33
RC_AP=0
```

Синтаксис использовал `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Первые прогоны приведены с исходным rc команды до tail/grep, снятым через PIPESTATUS, а не rc фильтра. Legacy/мутации запускались через `reslop t --`; ниже использованы raw logs, не только сжатое «exit: 0».

Своя мера чисел: список входов probe — 9 SHAPES × (in-zone/outside) + 15 самостоятельных = 33; LINKS в model — 13 разных пар, все 13 в собственном --stabs вывели NAMED_RED True HONEST_NEIGHBOR True. В собственном DO-прогоне 15 RED: foreign, similar, implementer-suffix, architect-suffix, nested-foreign, escaped-branch; их шесть outside; branch-error-output, control-foreign, future-foreign. Остальные строки OK; runtime-красноты нет. Контекст независимо пересчитан `source.json?q=length` (139) и `wc -l intersections.txt` (320, rc0). Для AP независимый glob `fixtures/check_staged/case_*.sh` содержит 33 имени: 4 веточных, 1 вне зон, 4 control/python, 8 staged, 4 уставных, 1 draft, 11 mint; соответствует 33 реальным красным повторным прогонам. Мутационный пробник независимо считает строки OK/RED, а не доверяет footer.

```
reslop t -- bash fixtures/dver_bugfiks_080/red_dver_bugfiks_080.sh [base]
клетка стаб-s1: stab_rc=0 clean_rc=0 (ожидалось РАЗЛИЧИЕ)
стаб-пак: 8/9 поймано, диффпроба 9/9
честная часть: 31/31 зелёная
080-батарея ОТКАЗ: батарея красная: стабы=8/9 дифф=9/9 честные=31/31
RC_080_BASE=1

reslop t -- bash <копия>/tmp/j/obj/fixtures/dver_bugfiks_080/red_dver_bugfiks_080.sh
клетка стаб-s1: stab_rc=0 clean_rc=0 (ожидалось РАЗЛИЧИЕ)
стаб-пак: 8/9 поймано, диффпроба 9/9
честная часть: 31/31 зелёная
080-батарея ОТКАЗ: батарея красная: стабы=8/9 дифф=9/9 честные=31/31
RC_080_OBJECT=1

reslop t -- env GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null bash fixtures/dver_bugfiks_080/red_dver_bugfiks_080.sh [obj]
стаб-пак: 9/9 поймано, диффпроба 9/9
честная часть: 31/31 зелёная
итог 080-батареи: предъявлений стабы 9/9 + дифф 9/9 + честные 31/31
RC_080_CLEAN_CONFIG=0
```

Неизменённый s9 на обоих объектах и в clean-конфиге: `stab-s9: caught (s_rc=0 c_rc=1)`, `diff-s9: green (clean stub на чистом входе rc=0)`. Историческая копия веточного блока на env-bot без frozen-зоны не достигается; её не нужно было править.

## Собственные мутации

Команда: `reslop t -- python3 -B <копия>/tmp/j/reviewer_probe.py`, `RC_REVIEWER_PROBE=0`. B/модель не менялись; по одной мутации только production в disposable obj. В конце `REVIEWER_PROBE_RC=0 RESTORED_ORIGINAL=True`. Каждая строка — отдельный запуск B --repo obj с 33 исполненными строками, сравнивающий rc, обе трубы и эффект.

| Мутация существующей операции | Сырой rc B | Свой подсчёт RED | Какие клетки краснеют / НЕ краснеют |
| --- | ---: | ---: | --- |
| Равенство последнего компонента → substring/glob `*author*` | 1 | 6 | similar, implementer-suffix, architect-suffix и их outside; own остаётся OK. Исчезает обязательный warning, даже при равных rc. |
| Убрать %-экранирование (`escaped=warning`) | 1 | 2 | escaped-branch, escaped-branch-outside; остальные OK. |
| После печати ::warning:: сразу `exit 0` | 1 | 14 | шесть warning-форм и их outside, control-foreign, future-foreign; foreign-outside реально rc0 вместо rc1. Own остаётся OK. |
| Буквальное равенство → lower-case обеих сторон | 0 | 0 | НЕ краснеет ни одна клетка; отдельный Git-контроль различает, см. R1. |

Точные выдержки независимого Git-контроля регистра из raw log:

```
MUTATION case-insensitive-current-component RAW_RC 0 COUNTED_ROWS 33 COUNTED_RED 0
KLETKI 33 KRASNYH 0
MUTANT_CASE_DIFFERENT rc 0 STDOUT 'judged: scripts/test.sh\nscripts/\nok: staged в зоне автора implementer (1 путь/путей)\n' STDERR ''
REVIEWER_PROBE_RC=0 RESTORED_ORIGINAL=True
```

На OBJECT тот же вход имеет rc0; обе полные трубы содержат диагноз с `«wip/242/IMPLEMENTER»`, stderr начинается `ПРЕДУПРЕЖДЕНИЕ:`, stdout — `::warning::ПРЕДУПРЕЖДЕНИЕ:`. Полный вывод обеих версий — `tmp/j/obj/.log/2026-12-06-python3-01.raw.log`; полные stdout/stderr каждого B — `tmp/j/<имя-мутации>.stdout/.stderr`. Невозможные CR/LF в настоящем Git-ref не выдаются за протестированные имена: %-случай исполнен, CR/LF-замены проверены чтением :504–505.

## Паразитная сложность — пять вопросов по артефактам дельты

- `scripts/check_staged.sh`, развилка warning/hard и переменные msg/warning/escaped: (1) И2–И3 требуют различить wip и hard-состояния и выдать две трубы с escaping; голый rc0 те же строки приёмки не проходит; (2) только временные shell-значения, результат явно виден в stdout/stderr/rc, новых файлов/каталогов состояния или env-входов нет; (3) production и два санкционированных старых case, всё те же три файла поведения, новой связки источников истины нет; (4) интерфейс ROOT/rc прежний, добавлен ровно контрактный вывод, флагов/новой грамматики нет; (5) потребители — hook и ap3/check_staged; используется существующий предикат, не новая grammar/роль. ESSENTIAL.
- Семья двух заменяемых case и их `fail()`/capture-asserts: (1) §Замена Р2/Р4 и И2/И4/И5 требуют own-контроля, настоящего warning и последующего красного вне зоны; удаление/`|| true` вместо assertions не различает требуемые rc; (2) явные disposable GREEN/WARN Git-миры под WORK и временные out/rc, постоянного состояния нет; (3) те же два именных case обязательны замороженным перечнем, число совместно меняющихся файлов не выросло; (4) интерфейс раннера не расширен, короткий fail только прерывает ложный контроль; (5) оба реально потребляются scoped AP и ap3; используются прежние `_repo.sh` и BARRIER, не копия production-механизма. ESSENTIAL. Одинаковый маленький fail в двух предписанных case не основание требовать нового общего модуля.

СВЕРКА-СТАНДАРТОВ: н/п проектным docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md — AGENTS.md этой станции их не объявляет; нормативные секции AGENTS.md «Воркфлоу майлстоуна» и правила 3–4, 8–9 применены (неизменный кандидат, независимые красные предъявления, собственный подсчёт, файл вердикта).

СВЕРКА-АРХИТЕКТУРЫ: frozen 242 объявляет архитектуру 188 неприменимой (станционный Git-guard). Размещение и зависимости прежние: один check_staged плюс два существующих case, новых writers/операций записи нет, bindings.json/модель не вводились и не менялись; diff модели отсутствует, расширения архитектурного долга этим диффом не обнаружено. L2/L3-изменений, требующих решения владельца, не предъявлено.

## Привязка фактической модели

После записи вердикта выполнено:
`bash scripts/models_actual.sh --tsv --bind --session Rev242 | tee <копия>/tmp/j/trace.tsv`.
Дословный вывод (поля разделены TAB):

```
reviewer	anthropic/claude-opus-5-5	allowed	Rev242	8895a80f0ddcf5e46d6d1669a0102a4f978bbd6e
reviewer	anthropic/claude-opus-5-5	allowed	Rev242	8895a80f0ddcf5e46d6d1669a0102a4f978bbd6e
reviewer	openai-codex/gpt-6.1-sol	denied	Rev242	8895a80f0ddcf5e46d6d1669a0102a4f978bbd6e
RC_MODELS_ACTUAL=0 RC_TEE=0
```

`bash scripts/check_sud_model.sh --verdict reviewer --trace <копия>/tmp/j/trace.tsv --object 8895a80f0ddcf5e46d6d1669a0102a4f978bbd6e --session Rev242 --assigned-model anthropic/claude-opus-5-5`:

```
СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт reviewer материализуется
RC_SUD_MODEL=0
```

`denied` означает автофолбэк; ветвь `check_sud_model.sh:425–435` сверяет его с объявленным fallback тира, не амнистирует произвольную модель. Guard принял приведённую трассу целиком. Живой учёт вызова/независимости перед материализацией сверяет orchestrator.

## НЕ проверено

Живой GitHub/фактический CI-журнал и среда main CI; новая orchestrator CI-семья, генерация/замер, двухнедельное наблюдение предупреждений; кап C и дверь B исполнением; hostile Git/runtime при общем uid, identity owner, обход хука, внешние pre-push/land/gitw/zamok целиком; отдельная атака будущими refs origin мира (в собственном B только future-* installation); невозможные CR/LF/NUL в Git-ref; исчерпывающий перебор всех допустимых имён/путей. Полный AP и неизменённые контрактные ceilings/spec/precision/sdacha не перепрогонялись: это не заявляется как новый результат reviewer. Предыдущий critic имеет свои результаты этих дверей, но они не подменяют текущую проверку реализации. Pre_judge и коммит выполняются после окончательной записи этого файла; их фактические rc передаются вместе с SHA вердикта.
