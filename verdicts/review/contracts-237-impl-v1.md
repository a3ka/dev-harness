accept
OBJECT=79e38e7a0be8a9a919be0c51c62789440b82d442
СУД: репо=dev-harness; предмет=237; фаза=реализация; роль=reviewer; вызов=1 (полный); модель-план=audit → @opus (фолбэк @gpt-sol), config/agent_models.json .roles.reviewer="audit"; сессия=Rev237b; предыдущий=нет; исключение=нет
архивная строка трассы моделей — не назначение; факт сверяется с назначением реестра audit=@opus
УЧЁТ (повтор записи оркестратора): `СУД: repo=dev-harness; предмет=237; фаза=реализация; роль=reviewer; вызов=1/2 (полный; класс ОБЫЧНЫЙ — adversary не требуется; «1 полный + ≤1 scoped»); модель-план=anthropic/claude-opus-5-5 (назначение audit=@opus); сессия=Rev237b; SHA=79e38e7a0be8a9a919be0c51c62789440b82d442; предыдущий=нет; исключение=нет`; модель-факт=anthropic/claude-opus-5-5 (по среде судьи; сверка по трассе `models_actual --bind --session Rev237b` — оркестратор).

# 237 — суд реализации, reviewer, вызов 1 (полный)

Кандидат: OBJECT 79e38e7a0 — int-форма носителя `wip/int-237/orchestrator-f` (PR #1586): merge --no-ff (author=committer=orchestrator), первый родитель origin/main 90d0db7ef, второй — коммит implementer ba83ea2e5. Контракт `contracts/237-krasnyj-main.md` на OBJECT равен frozen/contracts/237/1: `git diff --stat frozen/contracts/237/1 HEAD -- contracts/237-krasnyj-main.md fixtures/workshop_project/krasnyj_main_237/SDACHA.md` → пусто, rc 0. Независимость: реализация — implementer (Impl237, MiniMax), контракт — architect (Sol), критик контракта — Terra; судья — Opus, не автор.

Итог: три нормы доставлены побайтно, каждая один раз и только в своей роли. Производные получены генератором. Дельта — ровно 6 файлов зоны implementer, только добавления. Различающие проверки доставки (Приёмка п.2) краснеют на базе и на контрольных дефектах, на OBJECT зелёные. Приёмка п.3 и п.4 исполнены на одноразовом клоне. CI на OBJECT зелёный. Блоков нет. Отмечу отдельно: на OBJECT `pre_critic` и `check_sdacha --run` дают rc 1, а задание ждало rc 0 (пункт E). Причина ровно одна — строка листа 10 «Provodka-before» с заявленным rc 1 до implementer (С-1). Это свойство замороженного листа в зоне architect, а не дефект реализации.

## Среда

- Копия судьи: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t928cc16ef/m`, `git switch -c wip/237/reviewer 79e38e7a0…` → rc 0, `git rev-parse HEAD` = OBJECT.
- `bash scripts/pre_judge.sh setup --repo <копия> --object 79e38e7a0… --subject 237 --role reviewer` → `JUDGE_BRANCH=wip/237/reviewer`, rc 0.
- Воспроизведения: одноразовый SSH-клон `<копия>/.rev237-scratch/clone`, `git fetch origin wip/int-237/orchestrator-f main`, `git checkout --detach 79e38e7a0…`. В клоне HEAD = FETCH_HEAD = OBJECT, origin/main = 90d0db7ef. TMPDIR = `<копия>/.rev237-scratch/tmp`. После каждой мутации `git status --short | wc -l` → 0. Scratch удалён до коммита вердикта.

## Проверки (сырой вывод, rc)

**A. Область, авторство, атомарность.**
- `git log --no-merges --format='%h %an|%cn|%ae|%ce %s' origin/main..79e38e7a0` → одна строка: `ba83ea2e5 implementer|implementer|implementer@dev-harness.local|implementer@dev-harness.local roles: нормы карантина красного main и собственного мира батареи (контракт 237)`. Author равен committer. Коммит ровно один и ссылается на предмет.
- `git merge-base origin/main 79e38e7a0` = `git rev-parse origin/main` = 90d0db7ef.
- `git diff --numstat 90d0db7ef 79e38e7a0` → `6 0` по каждому из шести путей: `.omp/agents/{architect,critic,orchestrator}.md` и `roles/{architect,critic,orchestrator}.md`. Это ровно ЗОНА implementer frozen 237. Удалений 0, значит прежние секции не переписаны.
- `git diff --quiet ba83ea2e5 79e38e7a0 -- roles .omp/agents` → rc 0: merge ничего не вносит в роли сверх коммита implementer.
- `git diff --name-only 90d0db7ef 79e38e7a0 -- config/agent_models.json scripts registry .github | wc -l` → 0. Нет новых дверей, скриптов, CI-строк, колонок реестра и смены моделей (Ш-7, И1).

**B. Нормы побайтно (своя мера: python-сравнение с полем ПРОВОДКА контракта, `str.count`, не grep автора).**
```
norms: 3 ['roles/architect.md', 'roles/critic.md', 'roles/orchestrator.md']
NORM roles/orchestrator.md len 1634 roles/orchestrator.md=1 roles/architect.md=0 roles/critic.md=0 .omp/agents/orchestrator.md=1 .omp/agents/architect.md=0 .omp/agents/critic.md=0
NORM roles/architect.md len 1131 roles/orchestrator.md=0 roles/architect.md=1 roles/critic.md=0 .omp/agents/orchestrator.md=0 .omp/agents/architect.md=1 .omp/agents/critic.md=0
NORM roles/critic.md len 1325 roles/orchestrator.md=0 roles/architect.md=0 roles/critic.md=1 .omp/agents/orchestrator.md=0 .omp/agents/architect.md=0 .omp/agents/critic.md=1
HDR roles/orchestrator.md 1 MARK 1   section-bytes 1801 | HDR .omp/agents/orchestrator.md 1 MARK 1   section-bytes 1801 | SECTION-EQ orchestrator True
HDR roles/architect.md 1 MARK 1      section-bytes 1295 | HDR .omp/agents/architect.md 1 MARK 1      section-bytes 1295 | SECTION-EQ architect True
HDR roles/critic.md 1 MARK 1         section-bytes 1486 | HDR .omp/agents/critic.md 1 MARK 1         section-bytes 1486 | SECTION-EQ critic True
```
Длина нормы указана в байтах UTF-8. HDR — число вхождений заголовка `## Красный main и мир батареи (контракт 237)`. MARK — маркер `Норма-строка (ПРОВОДКА roles/<роль>.md, заморожена 237/1):` своей роли. Секция роли побайтно равна секции производного. Вставка в роль: пустая строка, заголовок, пустая, маркер, пустая, норма — 6 строк. В производном генератор ставит секцию перед `## Что обязано остаться после тебя`.

**C. Проводка и генерат (Приёмка п.1–2).**
- OBJECT: `bash scripts/check_provodka.sh . contracts/237-krasnyj-main.md` → rc 0; `bash scripts/check_provodka.sh --grammar . contracts/237-krasnyj-main.md` → rc 0; `npm run -s check:gen` → `харнес соответствует roles/ (13 ролей)`, rc 0.
- База без норм (`git checkout --detach origin/main` = 90d0db7ef, контракт 237 в дереве есть): `проводка: норма-строка не найдена в role-файле: roles/orchestrator.md`, rc 1.
- Контрольные дефекты (`.rev237-scratch/mut.sh`: удалить одну норму, проверить, `git checkout`, проверить снова):
```
проводка: норма-строка не найдена в role-файле: roles/orchestrator.md
rc delete-orchestrator=1
rc restore-orchestrator=0
проводка: норма-строка не найдена в role-файле: roles/architect.md
rc delete-architect=1
rc restore-architect=0
проводка: норма-строка не найдена в role-файле: roles/critic.md
rc delete-critic=1
rc restore-critic=0
  FAIL расходится с roles/critic.md: critic.md
Перегенерируйте: node scripts/gen-harness.ts
rc check:gen-corrupt=1
rc gen:harness=0
харнес соответствует roles/ (13 ролей)
rc check:gen-after=0
dirty-lines=0
```
Проверка различимости работает для каждой из трёх ролей, а не только для первой, которую называет база. После `gen:harness` дерево чистое, то есть закоммиченные производные побайтно равны генерации.

**D. Потолок персоны.** `npm run -s check:ceilings` → `ok персоны: 13 файл(ов), потолок 90112 байт`, `потолки в порядке`, rc 0. `wc -c`: roles/orchestrator.md = 83568 (< 90112), roles/architect.md = 56155, roles/critic.md = 51418; .omp/agents/orchestrator.md = 83911. Потолок 90112 внесён коммитом 023e58f40 (`owner: потолок персоны 81920 → 90112 байт (237, R-0407)`), он предок 90d0db7ef: `git merge-base --is-ancestor` rc 0.

**E. Формы контракта.**
- `bash scripts/pre_critic.sh --repo . contracts/237-krasnyj-main.md` на OBJECT → все двери ok (предпосылки, трек, 187а skip, модель угроз, потолки, проводка), затем `ОТКАЗ: сдаточный лист красен (rc=1): ОТКАЗ: строка 10: фактический rc=0 ≠ заявленного 1: bash scripts/check_provodka.sh . contracts/237-krasnyj-main.md`, rc 1 (49 с).
- `bash scripts/check_sdacha.sh . contracts/237-krasnyj-main.md --run` на OBJECT → `ОТКАЗ: строка 10: фактический rc=0 ≠ заявленного 1: …check_provodka.sh …`, rc 1.
- Диагноз своей мерой (`.rev237-scratch/row10.sh`, одноразовый клон). Только у строки 10 заявка `· 1 · 1` заменена на `· 0 · 0`, после чего `check_sdacha --run` → `СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=0)`, rc 0. Лист восстановлен, dirty-lines=0. Значит, единственный красный пункт — строка до implementer, и pre_critic (строка 11 листа) в остальном зелёный.
- База 90d0db7ef: `check_sdacha --run` → `СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=0)`, rc 0.
- OBJECT: `bash scripts/check_precision_gate.sh . contracts/237-krasnyj-main.md` → `OK`, rc 0; `bash scripts/check_spec_ready.sh . contracts/237-krasnyj-main.md` → `OK`, rc 0.
- Приёмка п.4: `python3 -B fixtures/workshop_project/arch_ci_review_223/context_freeze.py` → rc 0 (23 с). Строки без хвоста RED:
```
CONTEXT before-freeze rc=0 DECLARATIONS=75
CONTEXT missing-snapshot rc=2 expected=2
CONTEXT own-frozen rc=0 DECLARATIONS=75
CONTEXT own-highest-frozen rc=0 DECLARATIONS=75
CONTEXT equal-date-annotated rc=1 expected=1
CONTEXT later-date-annotated rc=0 expected=0
CONTEXT boundary-equivalent rc=0 expected=0 (equal/later)
CONTEXT numeric-highest-frozen rc=1 expected=1 SOURCE=frozen/contracts/000/1000
CONTEXT numeric-version-equivalent -> numeric-highest-frozen rc=1 expected=1
CONTEXT own-highest-in-snapshot rc=0 DECLARATIONS=75
CONTEXT self-included rc=1 expected=1
CONTEXT only-first-self-excluded rc=1 expected=1
CONTEXT literal-equality-equivalent rc=0 expected=0
CONTEXT KLETKI 8 STABY 12 EKVIVALENTY 3 ZHIVYH 0
```
Кроме того, 7 строк вида `… -> numeric-highest-frozen rc=0 expected=0 RED` (контрольные дефекты пойманы). Файл в дельте не менялся.

**Приёмка п.3 (обратимый карантин, своя мера).** Одноразовый клон, `.rev237-scratch/drill3.sh`. Ключ `check:vesa-114-family-selftest` взят как реально единственное покрытие: он есть в `package.json`, в `registry/ci-steps.tsv` ровно 1 step-строка, исключения нет, замер есть.
```
key-in-package=True
step-lines-with-key=1 zamer=1
rc check-start=0
rc parity-start=0
1	1	registry/ci-steps.tsv
gen_ci_steps: дрейф блока JOBS — побайтовое расхождение с генерацией из реестра
rc check-stale-matrix=1
rc write=0
rc check-after-write=0
rc weights=0 zamer-still=1
  FAIL скрипт «check:vesa-114-family-selftest» есть в приёмке, но отсутствует в CI и не объявлен исключением
rc parity-no-exception=1
rc parity-with-exception=0
 .github/workflows/ci.yml        | 2 +-
 config/ci_parity_exceptions.txt | 3 ++-
 registry/ci-steps.tsv           | 2 +-
rc write-restore=0
rc check-restored=0
rc parity-restored=0
dirty-lines=0
```
Строка закомментирована `#` первым байтом и сохранена (numstat `1 1`). Замер на месте, батарея и npm-ключ не удалялись. `config/ci_parity_exceptions.txt` на OBJECT не оканчивается переводом строки: первое добавление без ведущего `\n` склеилось с последней записью и дало rc 1. Повтор с `\n` дал rc 0. Это наблюдение о форме файла для будущего оператора карантина, а не дефект 237.

**F. Смысл норм (role-канал, И2–И7, R-0348).** Байты норм — ровно поле ПРОВОДКА frozen 237/1 (п. B). Implementer не добавил ни одного слова сверх полей контракта: заголовок, маркер и норма. Сверка текста с И-пунктами:
- И2: «Предметный отказ step на HEAD main по job-логу run_ci_lane: за ≤30 мин от UTC первого такого отказа … повтор CI не обнуляет срок» — совпадает. URL run/job, HEAD, ключ, причина, начало/конец UTC и `ХОЗЯИН:` указаны в причине ленда и в соседнем комментарии реестра.
- И3: «сохрани полную step-строку registry/ci-steps.tsv с # первым байтом, батарею, npm-ключ и замер, выполни gen_ci_steps.sh --write/--check, при утрате покрытия добавь ci_parity_exceptions с причиной и хозяином и проверь verify_ci_parity.sh», носитель — «обычным зелёным PR/лендом». Совпадает.
- И4: «хозяин чинит в своей ветке и своим ремонтным лендом возвращает строку, убирает временное исключение/комментарий, регенерирует workflow и предъявляет зелёный run_ci_lane». Проверка возврата reviewer'ом ремонтного предмета передана скобкой cognitive-only «судят reviewer ленда и владелец», см. С-2.
- И5: «charter/zones/frozen/уставные защиты не выключай — ремонт полномочными данными, missing-remote/сеть/неизвестный диагноз не повод карантина; … просрочку докладывай владельцу без обхода 071/167/218». Совпадает.
- И6 (architect): «собственный Git-мир с отдельным .git и управляемым origin либо явно закреплённый исторический снимок … ожидания … фиксируй в памяти до субъекта, живой информационный census не выдавай за исторический оракул». Совпадает.
- И7 (critic): «добавь более позднюю собственную версию и чужой frozen-тег … сравни rc, предметные stdout/stderr и эффект … без тегов снимка допустим именованный rc 2 NOT_IMPLEMENTED … честного соседа … (для снимка 223 равная creatordate включается)». Совпадает.
Нет ни расхождения, ни усиления, ни расширения. Новых дверей, скриптов и колонок нет (п. A).

**G. CI.**
- `gh pr view wip/int-237/orchestrator-f --json …` → `{"baseRefName":"main","headRefOid":"79e38e7a0be8a9a919be0c51c62789440b82d442","mergeable":"MERGEABLE","number":1586,"state":"OPEN"}`. Head PR равен OBJECT.
- `gh pr checks wip/int-237/orchestrator-f` → rc 0: 16 pass (klass, legkij, obshchij, tyazhelyj-itog, ci l1–l7, antiplacebo ap1–ap5) и 1 skipping (`vorota`). Своя мера согласуется с «16/16 success» при исключённом skipping.
- `bash scripts/ci_klass.sh dokaz 79e38e7a0be8a9a919be0c51c62789440b82d442` → `dokaz 79e38e7a0be8a9a919be0c51c62789440b82d442`, rc 0.

**Проверка не подогнана.** Дельта не трогает ни одной проверки, фикстуры или листа (п. A). `check_provodka`, `gen-harness`, `check_ceilings`, `check_sdacha` и context_freeze 223 исполнялись в версиях main.

## Блоки

Нет.

## Советы (не блоки)

С-1 (architect / orchestrator, лист 237, класс — процесс). `fixtures/workshop_project/krasnyj_main_237/SDACHA.md:10` `- Provodka-before · bash scripts/check_provodka.sh . contracts/237-krasnyj-main.md · 1 · 1` — заявка о состоянии до implementer. На OBJECT она по построению даёт rc 0 (этого требует Приёмка п.2), поэтому `check_sdacha --run` и `pre_critic` (строка 11 включает лист) дают rc 1. Ожидание задания E «rc 0 на OBJECT» не выполнено именно по этой причине; репро и диагноз — в п. E. Нарушения обязательства реализации нет: п.1 — «правило формы контракта», лист — в зоне architect, implementer его не правит. Потребителя этой двери после ленда нет: `grep -E 'sdacha|pre_critic'` по `scripts/done_contract.sh`, `scripts/land_agent.sh`, `scripts/check_ci_gate.sh` → пусто; CI 16 pass. Та же форма «*-before · 1 · 1» есть в листах 229/232/234/236. Вопрос владельцу/architect: явно не исполнять строки «до implementer» при суде реализации (либо отразить это в задании), чтобы E не предъявлялся как rc 0.

С-2 (architect / владелец, вопрос, не FAIL). Обязанность reviewer'а ремонтного предмета проверить возврат (И4, Приёмка п.6) в ПРОВОДКЕ передана только скобкой cognitive-only в норме orchestrator. Строки 237 в `roles/reviewer.md` нет: ПРОВОДКА её не требует, frozen-дизайн. По 027 мера, которой не было на freeze, — не FAIL. Это вопрос, нужен ли reviewer-канал.

С-3 (информационно). Тело ba83ea2e5 сообщает «потолок персоны 81920 … pre_critic rc 1 по этой причине». На OBJECT это устарело: потолок 90112 (023e58f40), `check:ceilings` rc 0, а pre_critic красен только по С-1. Правка не нужна, коммит судится по содержимому.

Находки ведутся в этом вердикте, отдельный `.review/…` не заведён: задание запрещает правки вне вердикта.

## Паразитная сложность (050)

- Секции 237 в трёх ролях вместе с генерируемыми производными (одна семья): (1) И1 и поле ПРОВОДКА frozen 237/1 — role-канал поведенческой нормы; (2) нового состояния нет — текст персоны, виден в файле; (3) при следующей правке меняются 2 файла на роль (роль + генерат через `gen:harness`), число не выросло; (4) интерфейса нет — ни аргументов, ни флагов, ни env; (5) потребители — `check_provodka` (Приёмка п.2) и `check:gen`, грамматику они не повторяют. ESSENTIAL.

ОСТАТОК: НЗ-1 «организационный пропуск срока / забывание возврата (ловцы reviewer ленда и владелец)» — не укусил: в дельте нет ни карантина, ни возврата; норма доставлена (п. B, C).
ОСТАТОК: НЗ-2 «дефект продукта/батареи 223 и стоимость кругов Н-472» — не укусил: fixtures/workshop_project/arch_ci_review_223 дельтой не тронут, context_freeze rc 0.
ОСТАТОК: НЗ-3 «зависимости непересуженных старых батарей (ловцы critic и CI)» — не укусил в дельте: батарей в дельте нет, CI 16 pass.
ОСТАТОК: НЗ-4 «сеть / missing-remote / Н-473 / int-форма» — не укусил: int-форма OBJECT предъявлена оркестратором, CI зелёный, `ci_klass dokaz` rc 0.

ПРОВОДКА (038): три role-канала существуют и подключены (п. B). Барьер — `check_provodka` именно этого контракта: красный на базе и на удалении каждой нормы (п. C). guard-канал не заявлен, ПРОВОДКА-ЭНФОРСМЕНТ честно обосновывает это тем, что предмет — действия ролей, а Ш-7 запрещает новые двери. Принимается.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документ архитектуры и стандарт кода: `grep -n -E 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` → пусто, rc 1. Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ: контракт 237 «АРХИТЕКТУРА: н/п». Размещение — только roles/ и генерат .omp/agents/. Зависимостей, писателей, операций и `bindings.json` в дельте нет. Долг не расширен. diff модели L0: продуктовой модели 188 нет, `tooling/checks/cli.js` в дереве отсутствует (`ls` → No such file), находок L1–L3 не заводил.
Режим проекта / sourceCanon: не объявлен (КОНТЕКСТ контракта).

## Карта классов

К-01: чисто — check_provodka --grammar rc 0, precision rc 0, spec_ready rc 0; полная проводка rc 1 на базе 90d0db7ef и rc 0 на OBJECT; pre_critic/check_sdacha rc 1 только по строке 10 листа (С-1)
К-02: чисто — три нормы доставлены по одной в свою роль; в scripts/registry/.github/config дельты 0 файлов, новых дверей нет
К-03: чисто — numstat 6×(+6/−0), прежние нормы 071/218/167/186/188/192/193 не тронуты; генерат тем же коммитом, gen:harness без diff, check:gen rc 0
К-04: чисто — дельта 90d0db7ef..79e38e7a0 ровно 6 путей ЗОНЫ implementer, author=committer=implementer, merge сверх них ничего не вносит
К-05: чисто — Приёмка п.1–4 исполнена командами с rc (п. C, E, п.3); п.5–6 cognitive-only, в дельте без инцидента
К-06: чисто — context_freeze missing-snapshot rc=2 expected=2; нормы architect/critic допускают только именованный rc 2 NOT_IMPLEMENTED
К-07: чисто — drill3: комментарий step, --check rc 1 → --write → rc 0, weights rc 0, parity rc 1 → исключение → rc 0, возврат → rc 0
К-08: чисто — удаление каждой из трёх норм rc 1 с именем role-файла, восстановление rc 0; устаревшая матрица --check rc 1
К-09: чисто — норма orchestrator различает предметный отказ и missing-remote/сеть/защиты; drill с потерей покрытия npm-ключа и возвратом
К-10: чисто — норма orchestrator называет URL run/job, HEAD, ключ, UTC начала/конца и ХОЗЯИН; норма critic сравнивает rc, предметные stdout/stderr и эффект
К-11: чисто — норма architect «ожидания … фиксируй в памяти до субъекта»; дельта не заявляет будущих действий выполненными
К-12: чисто — дельта — только текст персон; нового парсера, оракула и CI-строки нет
К-13: н/п — сетевого протокола и вывода секретов дельта не вводит
К-14: чисто — context_freeze own-frozen/own-highest-frozen DECLARATIONS=75, later/equal-date и boundary-equivalent совпадают с ожиданием, ZHIVYH 0
К-15: чисто — 75 деклараций и KLETKI 8 STABY 12 EKVIVALENTY 3 подтверждены своим прогоном; лист судит ровно К-01…К-17
К-16: чисто — класс обычный, adversary не требуется; норма запрещает выключать charter/zones/frozen/уставные защиты; срок и возврат — cognitive-only с ловцами
К-17: н/п — продуктовая модель 188 не объявлена, tooling/checks/cli.js отсутствует

## Что НЕ запускал

- Живой инцидент карантина/возврата на main (Приёмка п.6). Контракт прямо говорит: «не нужен реальный аварийный main».
- Атака будущим тегом сверх context_freeze 223 (п.5 — cognitive-only, для новой или изменяемой батареи; в дельте батарей нет).
- `check_verdict_karta.sh`: дверь принимает только `<verdicts>/critic/…` (scripts/check_verdict_karta.sh:81–83), для reviewer-пути она неприменима. Грамматика секции сверена `karta_proverit` из scripts/lib_karta_sdachi.sh до коммита.
