accept
OBJECT=8db87670de36f4999df73fd8c7a9c1a357e30c0c
СУД: repo=dev-harness; предмет=249; фаза=реализация; роль=reviewer; вызов=1; сессия=Rev249a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=8db87670de36f4999df73fd8c7a9c1a357e30c0c

## Решение и граница

Блокирующих находок нет; `.review/` не создавался (задание разрешает там только блокирующие находки). Суд относится только к указанному OBJECT, production-коммиту d41e7a8f4641c747df4b850eee49fc7eb2e08ac8 и CI-коммиту 8db87670d. Стек 244/245/248 и census 235 не пересуживался.

В момент fetch origin/wip/249/reviewer совпадал с OBJECT, но origin/wip/int-249/impl/orchestrator уже указывал на b8b68444ef0f4bc2762954284ff634790e278464. `git ls-remote origin ...` rc0 подтвердил расхождение. `git log 8db87670d..b8b68444e` и `git diff --stat` rc0: дополнительный CI-коммит меняет только registry/ci-steps.tsv (TMPDIR и gen_ci_steps --check для 248/249). Он НЕ включён в этот accept; новая редакция предъявляется по затронутому пути, а не наследует подпись.

Копия суда: /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/td5709d715/m, ветка wip/249/reviewer. setup выполнен rc0; HANDOFF/независимость по заданию сверяет orchestrator. Автор production — implementer, автор батареи — architect; reviewer их работу не писал. Push не выполнялся.

## Остатки и семантика

ОСТАТОК: К-16 — не укусил — contracts/249-karta-nedekodiruemyj-blob.md:405; scripts/karta_registry.py:135–139 исключает blob целиком, не выдумывает потерянные классы; missing-reference в собственном прогоне остаётся rc1 «отсутствует вызов 1», с адресным предупреждением. Это не восстановление усечённого вердикта.

ОСТАТОК: К-11 — не укусил — контракт:406; в diff нет нового доверия к проверяемому ROOT как источнику установочного реестра, записи/история не переписываются. Компрометация установки/PATH/Git не моделировалась; cognitive-only остаток не объявляется доказанно невозможным.

ОСТАТОК: К-03 — не укусил — контракт:407; lib_karta_sdachi.sh:326–332 не меняет фазу, грамматику ссылок или выбор поздней коррекции. phase-isolation/changed-reference/registry-invalid и регрессы 192/232/171 зелены. Семантическую честность всех исторических судов этот accept не удостоверяет.

И1: строгий raw.decode('utf-8'), исключительно UnicodeDecodeError, исключительно исторический вызов. Сопоставление с `git ls-tree -r HEAD -- verdicts/critic/` идёт по полному OID во всём дереве, не по историческому имени/родителю. Предупреждение адресное; `videli[$blob]` до чтения сохраняет однократный учёт; rc3 вызывает continue ДО метаданных и индекса.

И2: --file и обычное чтение blob не получают исторического допуска; перемещённый в корень/соседний подкаталог текущий OID не получает его тоже. Все соответствующие клетки дали rc1 KARTA_REGISTRY_INVALID. Оракул проверяет HEAD/индекс/рабочие байты до/после субъекта.

И3: только rc3 пропускается; прочие ненулевые rc остаются отказом. Нормализация и данные реестра не менялись. Полная раскрытая карта сравнивается с ожидаемыми статусами, включая К-02=блок, а не только со строкой CLI. Нет спец-обработки имён клеток, размера 8191/8192, fixture-номеров или SHA в production.

И4: батарея использует pinned BASE 9e9ec0b0eca96ebb87e7a80b2a72da4c88f66fa2, отдельные Git-миры, ожидаемые каналы/снимки в памяти до субъекта. future-tags реально добавляет собственный/чужой frozen-теги и сравнивает результат. Полный честный контроль предшествует стабам; ошибки инструментов не засчитываются краснотой.

## Область, история, полномочие

- `git show d41e7a8f4 --format=fuller --stat` и `git diff-tree --numstat d41e7a8f4^ d41e7a8f4`, rc0: scripts/karta_registry.py +18/−2; scripts/lib_karta_sdachi.sh +5/−2. Других файлов production-коммит не содержит; граница совпадает с ЗОНА implementer frozen 249/1.
- `git diff --exit-code origin/main...8db87670d -- contracts/249-karta-nedekodiruemyj-blob.md fixtures/workshop_project/karta_utf8_249 scripts/lib_klass_nahodki.py fixtures/workshop_project/klass_nahodki_171`, rc0, пусто.
- `git diff --exit-code frozen/contracts/249/1 8db87670d -- contracts/249-karta-nedekodiruemyj-blob.md fixtures/workshop_project/karta_utf8_249`, rc0, пусто. Проверки/фикстуры не подогнаны автором реализации. История семьи: 83947b86a и df073fe65, оба architect, ДО production.
- `git show harness-stable/21:scripts/karta_registry.py | cmp - scripts/karta_registry.py` и аналогично lib_karta_sdachi.sh: каждый rc0, пустые каналы. Независимо подтверждено ПОБАЙТНОЕ равенство, не только совпадение поведения. Локальные lightweight stable/20 и /21 соответствуют peeled remote-тегам (8ce5fee8… и a06f46a5…); общий fetch тегов отвергал замену некоторых старых локальных тегов, поэтому эти два пина сверены отдельно через ls-remote.
- Production — один атомарный коммит со ссылкой на 249; CI — отдельный коммит orchestrator в объявленной зоне. Норма не ослаблена молча: frozen-текст неизменён; forks/249-istoricheskij-utf8.md содержит ОТВЕЧЕНО: да и R-0857 «да, KARTA хотфиксом» именно на границу 193/232.
- CI добавляет check:karta-utf8-249-family-selftest с --repo ., --stabs, --catalog, --sintaksis, context.py, запись замера 60/8/0 и сгенерированную раскладку. `gen_ci_steps.sh --check` rc0; `check_provodka.sh` rc0 подтверждает подключение предметного guard. Guard-only обоснован чистым энфорсментом существующей двери, новой нормы роли нет.

## Своя мера

Отдельный AST-подсчёт CELLS/LINKS (не команда --catalog), rc0:

```text
AST cells 17 stabs 5 bindings 10
Executed cells 17 unique 17 missing set()
Production spec literals []
```

Executed cells посчитаны по собственному сырому --repo выводу, а не по его итоговой строке. Отдельно по context.json и самостоятельным строкам контракта, rc0:

```text
Independent manifest source records 135 unique 135
Independent contract intersections 318 unique 318
```

223 — исторический размер закреплённой выборки из manifest, не утверждение о количестве сегодняшних frozen-тегов. Полный повтор census 235 не входил в этот суд.

Красное ДО реализации предъявлено в неизменённом evidence.txt (это исторический авторский прогон, не выдан за мой). Самостоятельный подсчёт его строк RED, rc0:

```text
Historical red cells 6 history-8191,history-8192,history-file,missing-reference,future-tags,history-subdir-absent
```

Собственный --stabs заново предъявил красное для каждого из пяти адресных дефектов и зелёного соседа (сырой фрагмент ниже).

## Выполненные команды и сырой вывод

Все батареи шли СОЛО последовательно через `reslop t -- <команда>`. Для E ниже использован в точности:

```sh
env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck
```

B = `bash fixtures/workshop_project/karta_utf8_249/red_karta_utf8_249.sh`. Коды ниже — непосредственно выданные reslop коды, не вывод автора.

| Команда после reslop t -- | rc | Сырой итог |
|---|---:|---|
| E B --repo . | 0 | CELLS 17 FAILURES 0 RED_CELLS |
| E B --stabs | 0 | STABS 5 ЖИВЫХ 0 |
| E B --model | 0 | CELLS 17 FAILURES 0 RED_CELLS |
| E B --catalog | 0 | CELLS 17 STABS 5 |
| E B --sintaksis | 0 | SYNTAX 0 |
| E python3 -B fixtures/workshop_project/karta_utf8_249/context.py | 0 | FROZEN 223 SOURCES 135 INTERSECTIONS 318 MISSING 0 EXTRA 0 |
| E bash fixtures/workshop_project/karta_krome_232/red_karta_krome_232.sh --repo . | 0 | KLETKI 136 KRASNYH 0 |
| E bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --repo . | 0 | KLETKI=71 ZELENYE=71 KRASNYE=0 |
| E bash fixtures/workshop_project/normy_roley_svyazki_192/red_normy_roley_svyazki_192.sh --repo . | 0 | CELLS=46 GREEN=46 |
| bash scripts/gen_ci_steps.sh --check | 0 | пусто |
| bash scripts/check_provodka.sh . contracts/249-karta-nedekodiruemyj-blob.md | 0 | пусто |
| bash scripts/check_spec_ready.sh . contracts/249-karta-nedekodiruemyj-blob.md | 0 | OK |

Полный собственный stdout B --repo . (stderr раннера пуст):

```text
OK clean-direct rc= 0 reason= accepted
OK clean-reference rc= 0 reason= accepted
OK history-8191 rc= 0 reason= accepted
OK history-8192 rc= 0 reason= accepted
OK history-file rc= 0 reason= accepted
OK current-head rc= 1 reason= KARTA_REGISTRY_INVALID
OK current-file rc= 1 reason= KARTA_REGISTRY_INVALID
OK current-map rc= 1 reason= KARTA_REGISTRY_INVALID
OK historical-still-head rc= 1 reason= KARTA_REGISTRY_INVALID
OK missing-reference rc= 1 reason= отсутствует вызов 1
OK changed-reference rc= 1 reason= отсутствует вызов 99
OK registry-invalid rc= 1 reason= normalization differs
OK phase-isolation rc= 1 reason= отсутствует вызов 1
OK future-tags rc= 0 reason= accepted
OK moved-to-other-subdir rc= 1 reason= KARTA_REGISTRY_INVALID
OK moved-to-sibling-subdir rc= 1 reason= KARTA_REGISTRY_INVALID
OK history-subdir-absent rc= 0 reason= accepted
CELLS 17 FAILURES 0 RED_CELLS
```

--model дал тот же перечень результатов. Сырой фрагмент собственного --stabs (между строками опущены уже показанный честный контроль и подробные repr каналов RED; перечислены ВСЕ результаты стабов):

```text
STAB silent-skip NAMED_RED True HONEST_NEIGHBOR True
STAB all-errors NAMED_RED True HONEST_NEIGHBOR True
STAB current-replace NAMED_RED True HONEST_NEIGHBOR True
STAB missing-found NAMED_RED True HONEST_NEIGHBOR True
STAB parent-dir-only NAMED_RED True HONEST_NEIGHBOR True
STABS 5 ЖИВЫХ 0
```

--catalog, полный stdout:

```text
CELLS 17 STABS 5
LINK silent-skip history-8192 clean-reference
LINK all-errors registry-invalid clean-reference
LINK current-replace current-head clean-direct
LINK missing-found missing-reference clean-reference
LINK parent-dir-only moved-to-other-subdir history-subdir-absent
```

Полные логи собственной копии: `.log/2026-12-10-env-01.raw.log` (--repo), `-02` (--stabs), `-03` (--model), `-04` (--catalog), `-05` (--sintaksis), `-06` (context), `-07` (232), `-08` (171), `-09` (192); `.log/2026-12-10-bash-01.raw.log` (gen), `-02` (provodka), `-03` (spec). Значимые результаты перенесены сюда, поэтому вердикт не зависит от сохранения игнорируемого .log.

## Паразитная сложность — пять вопросов 050

В строках: (1) свойство; (2) состояние/явность; (3) совместно меняемые файлы; (4) интерфейс/работа; (5) потребитель и дублирование. Артефакты перечислены по собственному scoped diff, не по всему носителю.

- scripts/karta_registry.py, git/main, ветвь decode/--historical/rc3: (1) И1/И2 требуют различить исторический UTF8-пропуск от текущего отказа; общий catch/replace не проходит current-head/moved-клетки; (2) постоянного состояния нет, контекст явно в argv commit/path, результат в rc/stderr; (3) декодер и вызывающая библиотека, два файла вместо прежнего одного места отказа, согласование rc необходимо; (4) один контекстный режим и результат скрывают строгий decode, рекурсивную проверку OID и адресную диагностику; (5) потребитель karta_index и семейный CI, грамматика карты не дублируется. ESSENTIAL.
- scripts/lib_karta_sdachi.sh, karta_index/karta_tekst_bloha: (1) И1/И3 — исключить ТОЛЬКО специальный результат ДО индекса, не подавить прочие ошибки; без передачи контекста moved/missing-reference не различить; (2) переиспользован локальный rc и прежний набор videli, новой env/файлов состояния нет; (3) те же два согласуемых файла; (4) внешняя дверь неизменна, внутренний helper передаёт argv; (5) существующий index/CLI и CI, второго индекса/парсера нет. ESSENTIAL.
- registry/ci-steps.tsv, новая строка: (1) frozen приёмка требует подключить пять команд семьи; (2) только декларация запуска, постоянного runtime-состояния нет; (3) реестр, замер, генерируемый workflow — прежняя тройка, без новой конвенции; (4) один ключ семейства за полным набором проверок; (5) runner CI и gen --check, логика тестов не скопирована. ESSENTIAL.
- registry/ci-zamery.tsv, новая строка: (1) объявленная зона/критерий CI требует замер для шага; (2) явные данные 60/8/0, без новой ручки; (3) та же тройка; (4) существующий табличный интерфейс; (5) генератор распределения CI, не вторая батарея. ESSENTIAL.
- .github/workflows/ci.yml, перераскладка: (1) критерий gen_ci_steps --check требует соответствия реестру; (2) генерируемый граф запуска, не собственное состояние; (3) та же тройка; (4) старый интерфейс lanes/keys; (5) GitHub Actions, соответствие подтверждено генератором, не ручная дублирующая реализация. ESSENTIAL.

Новых функций, читаемых env-переменных или каталогов состояния в scoped production diff нет. Семья case-фикстур унаследована неизменной от freeze, не новый артефакт реализации.

СВЕРКА-СТАНДАРТОВ: AGENTS.md §Воркфлоу майлстоуна и §Правила, каждое из которых уже стоило времени — в проверенной области соответствует (зоны, неизменная проверка, именованный отказ, полномочие на границу frozen). Этот AGENTS.md не объявляет продуктовых docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md; сверка отсутствующих назначений не имитируется.

СВЕРКА-АРХИТЕКТУРЫ: н/п по явной строке контракта (станционная библиотека, не продуктовая операция 188). Размещение остаётся в установочном декодере и существующем историческом индексе; зависимость только на прежний Git; новых писателей/операций/consumes/bindings.json нет, модель/debt не изменены, уровень diff модели отсутствует. L2/L3-изменений в scoped diff нет.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev249a` → rc0, ПОЛНЫЙ наблюдавшийся вывод:

```text
reviewer	anthropic/claude-opus-5-5	allowed	Rev249a	8db87670de36f4999df73fd8c7a9c1a357e30c0c
reviewer	anthropic/claude-opus-5-5	allowed	Rev249a	8db87670de36f4999df73fd8c7a9c1a357e30c0c
reviewer	openai-codex/gpt-6.1-sol	denied	Rev249a	8db87670de36f4999df73fd8c7a9c1a357e30c0c
```

Последняя строка не скрыта: denied — отвергнутый маршрут, не фактическая модель этого суда; текущая модель соответствует allowed Opus и назначению audit. Сверку записи/независимости материализует orchestrator согласно заданию.

## Непроверенное; чего недостаёт до done

Не запускались полная CI/verify_antiplacebo, живой rollout Complior-back, изменение production, мутации вне уже адресованной семьи, push/freeze/done. Авторский check_sdacha --run не повторялся: его неизменённая историческая строка Repo-before требует rc1; её нельзя выдавать за текущую production-приёмку или менять под реализацию. Вместо этого все предъявленные обязательные команды после реализации исполнены выше со своими rc0.

Отдельные BOM/overlong/surrogate/symlink опыты из совета Crit249b не выполнены; сама production-ветвь использует штатный строгий decoder и OID, не whitelist одной ошибки/путей. Расширенное доказательство всех исторических грамматик не заявляется.

Для done orchestrator должен доставить этот reviewer-коммит, сохранить независимость/СУД, пройти штатные CI/done-гейты точного кандидата и обработать изменившийся CI-SHA по scoped-порядку. В реализации 249 на указанном OBJECT незакрытых блоков не найдено. Подпись не заменяет эти операции.
