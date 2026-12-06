accept
OBJECT=586f15d250f7033b5b7ff2858c49bba260eaedd7
СУД: repo=dev-harness; предмет=201; фаза=реализация (frozen/contracts/201/2); роль=reviewer; вызов=2; сессия=Rev201b; модель-план=config/agent_models.json; SHA=586f15d250f7033b5b7ff2858c49bba260eaedd7

## Решение и граница

Содержательный accept всего предмета 201 на указанном OBJECT; production-блоков не обнаружено. Это новый суд v2, не перенос accept на bdf592e09. Предел исполнения — команды адресного задания `/tmp/dev-harness-verify/orch/task-201-reviewer.md`, scoped-регресс и проверка неизменности frozen-поверхностей; полный CI не подменялся локальным полным прогоном.

Свой pwd: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev201b`. Собственный `.git`, судейская ветка `wip/201/reviewer-b`, исходный HEAD равен OBJECT. `origin/wip/201/architect-e` после fetch также равен OBJECT. В WORKTREE доставки и основной checkout не писал; push, живые done и `zamok_predmeta.sh --sudit` не выполнял. Предыдущий reviewer — Rev201, не я; авторы реализации — implementer, конструкции — architect. Самосуждения нет.

Порядок судей: critic-v2 accept — история заморозки; adversary-v6 bcc61459e на текущий OBJECT — ESCALATE без production-блока. Начало reviewer разрешено словом владельца R-0620 из задания. Его достаточность не пересматривалась. Не подтверждённые им 187, миграция и инварианты проверены ниже собственным исполнением/сверкой; отсутствие у него полного различающего исполнения каждого подпункта не объявляю таким исполнением у себя.

## Остатки контракта — проверены до суждения реализации

В НЕ ЗАЩИЩАЕТ нет собственных ID К-NN; ниже К-NN — классификация reviewer, НЗ — порядковый буллет исходного списка.

ОСТАТОК: К-02 — не укусил (НЗ-1): эра внешнего SHA; OBJECT 201 и писатель двери станционные, внешнего продуктового OBJECT в поставке нет.
ОСТАТОК: К-10 — не укусил (НЗ-2): семантика accept и правдивость СВЕРКА-АРХИТЕКТУРЫ; судится весь 201, соответствие инвариантам 0–4 изложено ниже, а не только наличие строки.
ОСТАТОК: К-08 — не укусил (НЗ-7): Git-связность сама не доказывает полноту; поверх чтения механизма выполнены live-201, live-187, 996 и собственные production-мутации.
ОСТАТОК: К-04 — не укусил (НЗ-8): правдивость места/классификации; все 13 строк обязательной миграции сверены с blob и ЗОНАМИ соответствующих frozen-текстов, включая явную внешнюю реализацию 163. У 123 записи нет, как требует контракт.
ОСТАТОК: К-02 — не укусил (НЗ-9): семантика внешнего продуктового SHA относительно версии станционного контракта; для поставки 201 неприменимо. Синтетический compare в батарее доказывает ветвь двери, не приёмку реального продукта.

## 1. Область, история, неподгонка

Выполнены требуемые `git log --format='%h %an/%cn %s' frozen/contracts/201/2..586f15d25` и `git diff --stat bdf592e09 586f15d25 -- scripts fixtures registry contracts`. Этот диапазон включает накопленные main-поставки других предметов: все его файлы нельзя приписывать 201. Проверены соответствующие отдельные истории путей и основание текущего носителя.

`git merge-base origin/main 586f15d25` дал `de15a1e4b1b9e9388ec1b79d50316f480e4f7c26`. bdf592e09 и frozen/201/2 — его предки. Собственная предметная дельта de15a1e4b..OBJECT:

```text
53e098366e12337eddc47e2d4aaea5dc4c81147d architect/architect test(201): distinguish census consumer branch mutations
3db4cb26cb2d064a9c4edcecd56a62f95aff2253 orchestrator/orchestrator 201 К-08: merge-носитель — пост-заморозочные красные кейсы census-пробы check_spec_ready (Architect201k, R-0528)
586f15d250f7033b5b7ff2858c49bba260eaedd7 architect/architect test(201): перезамер эталона ДО 082 после case_v5_*

fixtures/check_spec_ready/case_v5_census_sravnenie_konstanta.sh
fixtures/check_spec_ready/case_v5_census_vetv_propushchena.sh
fixtures/check_spec_ready/case_v5_regression_census_chestnyj.sh
fixtures/verify_antiplacebo/do_check_spec_ready_082.txt
4 files changed, 170 insertions(+), 1 deletion(-)
```

ЗОНА/ПЕРЕСЕЧЕНИЕ прочитаны из `frozen/contracts/201/2^{commit}:contracts/201-done-dver-soderzhatelnaja-sverka.md`, не по памяти. Первичная реализация и реестр — implementer; семья 201 и дооснащение 187 — architect; CI-реестры/генерация — orchestrator. Новая census-семья лежит в frozen/contracts/036/4:220 (`fixtures/check_spec_ready/`), эталон — в frozen/contracts/082/1:161 (точный путь), оба — зона architect. Это пересечение разрешённой R-0528 дельты с существующими union-зонами, не молчаливое присвоение implementer-пути архитектором. Аналогичный принцип union-зон уже применён предыдущим reviewer к дооснащению 996. Коммиты атомарны: тесты, merge-носитель, перезамер; смешанной production-правки в них нет.

Собственная сверка frozen/201/2..OBJECT:

```text
61  0 fixtures/check_spec_ready/case_v5_census_sravnenie_konstanta.sh
64  0 fixtures/check_spec_ready/case_v5_census_vetv_propushchena.sh
38  0 fixtures/check_spec_ready/case_v5_regression_census_chestnyj.sh
7   1 fixtures/verify_antiplacebo/do_check_spec_ready_082.txt
```

Существующие восемь case-файлов не менялись. Удаление в эталоне — замена итогового счёта 8 на 11, не отмена причины или клетки. Все три новых кейса проверяют честный вывод целиком как `OK`, а испорченному соседу отказывает настоящий BARRIER. Исторический мутант берётся из точного коммита 17cb73b2aecacac6798483c826c4e02d139c99de, а не будущего frozen/ref; мутации привязаны к входам кодом. Встречающийся литерал `|| true` — часть точного якоря старой строки цикла, не подавление результата проверки. Положительные и отрицательные исходы не расширены.

`git diff frozen/contracts/201/2^{commit} OBJECT -- contracts/201-done-dver-soderzhatelnaja-sverka.md` пуст (0 строк). Оба blob: `ba628aff3e4649e90e6b686bdedc899b5adb546d`. Также пуст diff frozen/2..OBJECT для семьи 201, всей семьи architecture_process_187 и `scripts/check_spec_ready.sh`. Норма внутри текущего механического ремонта не переписана.

У `scripts/done_contract.sh` после frozen/2 есть 206 добавлений/40 удалений, но история называет ровно три унаследованных production-коммита 231: a575665e7 (формы из HEAD-конфига), abc2d1cdf (байтовые имена/дубль policy), 8ae2d081f (неприемлемые имена до фильтров). Это не скрытая дельта 201; прочитаны текущий скрипт и этот diff. Проверки связности F/CID/OBJECT, compare и риск не отключены. Initial 201-ремонты bdf592e09/860c7c21d принадлежат implementer, предшествующие красные клетки ce2c54dd0 — architect. Проверки не написаны исполнителем production под собственный ответ.

## 2. Содержательная сверка production

- Инвариант 0: шаг 6б находится после ПОТРЕБИТЕЛЕЙ и до клапана 7; (г) внутри 187а. Порядок (а) → (б) → (в) → (а²) сохранён. Исторические изменения 187/223/224/226/231 не выдаются за новую 201-правку. Условия исходных отказов проверены чтением текущих участков и соседними live-батареями; не заявляю мутацию каждого старого отказа.
- (а): максимум frozen-версии, именованный отказ перечисления, anchored OBJECT, связь коммита вердикта с F; локальному OBJECT при F<CID требуется F⊆OBJECT, при F==CID — OBJECT⊆F плюс сравнение деревьев. Последний шаг читает raw/NUL diff-tree и вычитает лишь точные выбранные свидетельства; изменения прочих путей, modes, OID, удаления и gitlinks не исключены по зоне/каталогу.
- (б): профильный repoId через существующий резолвер. Продукту — локальный OBJECT и ancestry к HEAD. Станции — явное frozen-ПРОДУКТ либо ровно одна blob-привязанная запись HEAD:mesto-legacy; рабочее дерево и индекс не свидетельство. Неизвестное/неоднозначное место — отказ. Станция требует локальный OBJECT, объявленный внешний продукт отвергает локальный станционный SHA. Внешнему SHA compare обязателен: только identical/behind, остальные состояния/ошибки — именованный отказ.
- JSON обоих API-маршрутов проходит сырым файлом до `jq -s`: ровно один объект, проверка rc до использования stdout. NUL не теряется в shell substitution. Числовой status не переименовывается в отсутствие поля. Собственные дополнительные входы пустого/отсутствующего ответа и массива также отказаны без done-тега.
- (в): класс из последнего frozen-текста, иначе HEAD:risk-legacy; отсутствие записи означает рисковый. Свежий выбранный adverse-вердикт обязан быть accept и нести тот же литеральный OBJECT. В текущем собранном дереве выбор круга уже обслуживается принятой зависимостью 224/231, а не старой ancestry-селекцией из описания «Существующее».
- (г): точное arch либо начало `arch ` / `arch (`; archive/architecture/arche/march не подходят, completed/success и SHA-проверка сохранены с унаследованным правилом продуктового предка 187.
- Миграция: независимо прочитаны 13 исходных frozen-текстов, их implementer-зоны и blob. Все 13 троек (NNN, blob, место) встречаются в реестре ровно один раз; 163 прямо объявляет реализацию CI в Complior-mob. Всего сейчас 35 строк данных, каждая по 5 TAB-полей; остальные — последующие классификации иных предметов, не новые обязательные строки миграции 201.

СВЕРКА-АРХИТЕКТУРЫ: размещение — существующий писатель done, профильные реестры рядом с risk-legacy и существующие fixture-семьи; зависимости — git/jq/curl и прежние профильные библиотеки, inherited schema-validation 231 не новый механизм 201; писатели — done-тег по-прежнему пишет только дверь, реестры читаются с HEAD, новые кейсы пишут только свои одноразовые Git-миры; операции — чтение Git/API и итоговый тег после барьеров, новые post-freeze операции только тестовые; bindings.json, architecture.lock.json и tooling/checks/cli.js у станции отсутствуют, diff архитектурной модели L0; расширения архитектурного долга или расхождения модели/работы не обнаружено.
СВЕРКА-СТАНДАРТОВ: AGENTS.md станции не объявляет docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md; сверка их разделов неприменима. Сверены применимые AGENTS.md: раздельные роли/зоны, неизменность frozen, собственная мера счётных утверждений и закоммиченный вердикт. sourceCanon в профильном входе не объявлен, отдельный source-gate не требовался.

## 3. Собственные команды и сырой вывод

Все проектные проверки запускались через `reslop t --`; тяжёлые — async без дедлайна, последовательно. Каждый wrapper печатал фактический RC. Общие TMPDIR и JUDGE_SCRATCH: `<pwd>/tmp/j`. Полные сырые логи остаются в собственной копии, ниже сохранены предметные строки и статусы, не пересказ «всё прошло».

Для 996 создан отдельный неизменённый клон `<pwd>/tmp/j/matrix-repo` с собственным `.git` и HEAD=OBJECT. TMPDIR остаётся `<pwd>/tmp/j`, то есть вне дерева TOOLS этого клона, но строго внутри разрешённой копии. Это соблюдает измеренное условие SDACHA:31–33 и не засоряет проверяемое дерево его собственным scratch. Код/оракул 996 не менялись.

```text
$ timeout 60 bash scripts/verify_antiplacebo.sh --scope check_spec_ready
  ok   check_spec_ready/case_v5_census_sravnenie_konstanta.sh: зелёный контроль есть, повторный прогон красный кодом 1 — «спек-гейт 036: замер расходится: заявлено 6, команда даёт 7»
  ok   check_spec_ready/case_v5_census_vetv_propushchena.sh: зелёный контроль есть, повторный прогон красный кодом 1 — «спек-гейт 036: замер расходится: заявлено 7, команда даёт 6»
  ok   check_spec_ready/case_v5_regression_census_chestnyj.sh: зелёный контроль есть, повторный прогон красный кодом 1 — «спек-гейт 036: замер расходится: заявлено 6, дерево даёт 7»
барьеров: 1 · фикстур: 11 · предъявлено красным повторным прогоном: 11
RC=0

$ bash fixtures/workshop_project/done_dver_soderzhatelnaja_201/red_done_dver_201.sh --repo .
GREEN b-vneshnij-nul-hvost: rc=1 expected=1 reason=влитость в main продукта a3ka/toy-mob не проверена: ответ API не разобран (синтаксическая ошибка JSON
GREEN b-vneshnij-nul-v-znachenii: rc=1 expected=1 reason=влитость в main продукта a3ka/toy-mob не проверена: ответ API не разобран (синтаксическая ошибка JSON
GREEN b-vneshnij-nul-v-klyuche: rc=1 expected=1 reason=влитость в main продукта a3ka/toy-mob не проверена: ответ API не разобран (синтаксическая ошибка JSON
GREEN b-vneshnij-status-chislo: rc=1 expected=1 reason=влитость в main продукта a3ka/toy-mob не проверена: неподдерживаемое значение status
GREEN g-arch-nul-hvost: rc=1 expected=1 reason=ARCH_CI: ответ check-runs не разобран (синтаксическая ошибка JSON
GREEN karta-jq-vyzovov: механизм _json_one_object × 5, jq вне механизма не читает недоверенные байты
CELLS=62 STABS=0 FAILURES=0
RC=0

$ bash fixtures/workshop_project/done_dver_soderzhatelnaja_201/red_done_dver_201.sh --model
CELLS=62 STABS=0 FAILURES=0
RC=0

$ bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo .
CELLS=111 STABS=0 FAILURES=0
RC=0

$ PYTHONDONTWRITEBYTECODE=1 python3 fixtures/workshop_project/rezhim_996/probe.py --matrix
996: examined=111 mutants=76 mismatches=0
RC=0

$ bash scripts/check_spec_ready.sh . contracts/201-done-dver-soderzhatelnaja-sverka.md
OK
RC=0
$ bash scripts/check_ceilings.sh .
потолки в порядке
RC=0
$ bash scripts/gen_ci_steps.sh --check
[stdout пуст]
RC=0
$ bash scripts/verify_ci_parity.sh
workflow-команд: 18 · скриптов в приёмке: 86 · объявленных исключений: 28 · matrix-ключей: 47 · анти-плацебо-запусков: 2 · расхождений: 0
RC=0
$ bash scripts/check_provodka.sh . contracts/201-done-dver-soderzhatelnaja-sverka.md
[stdout пуст]
RC=0

$ bash fixtures/workshop_project/done_dver_soderzhatelnaja_201/red_done_dver_201.sh --stabs
STAB s-g-nul-transport-terjaet-bajty caught @ g-arch-nul-hvost
CELLS=62 STABS=27 FAILURES=0
RC=0
```

Основные raw-файлы относительно pwd: `.log/2026-12-06-timeout-01.raw.log`, `.log/2026-12-06-bash-01.raw.log` (live-201), `-02` (model), `-03` (187), `-04`…`-08` (гейты), `-09` (stabs). Матрица: `tmp/j/matrix-repo/.log/2026-12-06-python3-01.raw.log`.

Собственная ДРУГАЯ мера, не повтор авторского вывода: AST-разбор CASES/STABS; перечисление файлов census; самостоятельный Git lookup blob каждой строки миграции; подсчёт записей raw-логов и каталогов 187/996:

```text
AST_CASES 62 AST_STABS 27 CASE_UNIQUE 62
CASES_BY_GROUP {'a': 9, 'b': 28, 'v': 11, 'g': 14}
STAB_TARGETS_MISSING []
CENSUS_CASE_FILES 11
MESTO_ROWS 35 COLUMNS {5: 35}
MIGRATION_TOTAL 13
CONSUMER_TSV_LINES 6
RC=0
INDEPENDENT_187_CATALOG_PARTS [96, 10, 4] UNIQUE_SCENARIOS 110 PLUS_BOUNDARY_SELFCHECK 1 TOTAL 111
INDEPENDENT_996_CASES 111 MUTANTS 76
RAW_201_GREEN_CELLS 62 RAW_STABS 27 CAUGHT 27 ZHIV 0
```

Числа 45/15/30 в старом тексте — сохранённая история согласно арбитражу 2 и SDACHA, не нынешний отчёт. Число 54 для 187 в задании/SDACHA устарело относительно собранного дерева: фактически 111, в том числе старые done-маршруты; это не сужение батареи до 54 (С-2 ниже). Сводные числа чужих общих барьеров вроде CI parity/ceilings цитируются только как их диагностический вывод, не как доказательство покрытия 201.

## 4. Две собственные production-мутации

Клон `<pwd>/tmp/j/mutant` создан с собственным `.git` и `--no-hardlinks` на OBJECT. Тестовые ожидания взяты из неизменённой батареи 201 в памяти ДО вызова. Перед каждой мутацией исходный скрипт читался заново из чистого основного судимого дерева, заменялся ровно один якорь только в mutant. Мутации census Adv201g не повторялись.

Команды: `reslop t -- python3 <pwd>/tmp/j/mutate.py legacy`, затем `... mutate.py status`, обе с TMPDIR/JUDGE_SCRATCH=`<pwd>/tmp/j`, PYTHONDONTWRITEBYTECODE=1. Driver вызывает существующие build/live батареи и проверяет rc, причину и наличие done/contracts/777/*; не заменяет публичную дверь моделью.

Первая меняет источник места с HEAD на рабочую копию. Источник входа — поддерживаемые staged/unstaged изменения реестра (§Модель угроз, блок К-10 krug 3); ошибочный механизм — замена существующего `git show`, не новое искусственное запрещение входа.

```text
MUTATION legacy 'git show "HEAD:$_mreg"' -> 'cat "$ROOT/$_mreg"'
GREEN b-legacy-zakomchennaja-zapis rc=0 expected=0 tags='done/contracts/777/1'
RED b-legacy-rabochaja-zapis rc=0 expected=1 tags='done/contracts/777/1'
RED b-legacy-staged-zapis rc=0 expected=1 tags='done/contracts/777/1'
MUTATION_FAILURES=2
RC=1
```

Вторая меняет присутствующее unsupported status в absent. Источник входа — наблюдавшийся Adv201c JSON `{"status":5}` и текущая адресная клетка; ошибочный механизм — замена уже существующей ветви классификатора. Причина отказа проверяется, одного rc1 недостаточно.

```text
MUTATION status 'else "unsupported" end' -> 'else "absent" end'
GREEN b-vneshnij-produkt-vlit rc=0 expected=0 tags='done/contracts/777/1'
RED b-vneshnij-status-chislo rc=1 expected=1 tags=''
done: влитость в main продукта a3ka/toy-mob не проверена: ответ API без поля status
MUTATION_FAILURES=1
RC=1
```

Обе мутации пойманы адресно; обе сохранили честного зелёного соседа. На настоящем OBJECT те же клетки зелёные в полном live-прогоне. Это красное against broken production, не только модельные стабы.

Дополнительно `reslop t -- python3 <pwd>/tmp/j/inputs.py` изменяет только файл внешнего ответа в новых мирах существующих положительных клеток (пусто, файл отсутствует, JSON-массив). Подлинный OBJECT, без мутации:

```text
INPUT compare empty rc=1 tags='' ok=1
done: влитость в main продукта a3ka/toy-mob не проверена: ответ API не разобран (пустой ввод: JSON-документов нет)
INPUT compare missing rc=1 tags='' ok=1
done: влитость в main продукта a3ka/toy-mob не проверена: curl rc=31
INPUT compare array rc=1 tags='' ok=1
done: влитость в main продукта a3ka/toy-mob не проверена: ответ API не разобран (ответ не JSON-объект)
INPUT checkruns empty rc=1 tags='' ok=1
INPUT checkruns missing rc=1 tags='' ok=1
INPUT checkruns array rc=1 tags='' ok=1
INPUT_FAILURES=0
RC=0
```

Checkruns дали соответственно ARCH_CI с причиной пустого JSON, curl rc=31 и не-объекта; полные SHA-диагностики в `.log/2026-12-06-python3-03.raw.log`. Отсутствующий файл шима означает фактическую ошибку чтения/транспорта, не доказательство chmod-нечитаемости при любом uid. Raw мутаций — `-01`/`-02` того же python3-префикса.

## 5. Паразитная сложность (050)

По каждому новому/раздутому предметному артефакту: (1) свойство; (2) состояние/явность; (3) совместные файлы; (4) глубина интерфейса; (5) потребитель/дублирование.

- Семья case_v5_* (один артефакт): (1) consumer/census обязательство frozen/201/2:120–121, К-08/R-0528 — различать удаление сравнения M1 и независимого M2; (2) явные одноразовые Git-миры и закреплённый исторический источник, нет нового общего state; (3) три case-файла и эталон 082, число выросло тремя case-файлами; (4) прежний интерфейс REPO/WORK/BARRIER, новых флагов/env нет, за ним реальные контроль и порча; (5) `verify_antiplacebo --scope check_spec_ready` и CI ap2, сравнение выполняет существующий барьер, не новый census-парсер. ESSENTIAL: конечные различающие отказы имеют три разные причины M1/M2, один постоянно красный финальный вызов их не заменяет.
- Эталон do_check_spec_ready_082.txt: (1) неизменный протокол сравнения 082 после расширения семьи; (2) явный текстовый снимок с rc/основанием; (3) сам эталон связан с составом семьи, дополнительных писателей/состояния не появилось; (4) интерфейс отсутствует, данные для существующего comparer; (5) diff_scoped_082.sh, не вторая реализация проверки. ESSENTIAL: прежние 8 вместо 11 не являются эквивалентным эталоном.
- Семья 201, включая matrix_996_201.py/proof и SDACHA (унаследована из frozen/2): (1) инварианты 0–4 и исходный критерий 996 111/≤1; (2) ожидания в памяти, child-потоки/rc явны, scratch одноразовый; (3) локальная семья, исходный 996 не копируется и не меняется вместе с ней; (4) публичные режимы прежние, адаптер переводит конкретный полный stdout-протокол в rc без нового executor/DSL; (5) приёмка/сдаточный лист, каталог 996 берётся из источника, JSON — каноническим jq. ESSENTIAL; в нынешней post-freeze дельте не раздувалась.
- Шаг 6б, JSON-helper/временные файлы и реестр места (унаследованная production-конструкция): (1) привязка заморозки, влитость, same-OBJECT, byte-safe отказ и явная классификация; (2) профильные Git-данные явны, временные файлы под EXIT-trap; (3) дверь плюс реестр, новые флаги/второй писатель не добавлены; (4) прежний CLI двери скрывает содержательные проверки, внутренний JSON-helper обслуживает несколько маршрутов; (5) публичная done-дверь, live-201 и проверенные выше соседние батареи. ESSENTIAL; чужая политика форм 231 переиспользуется, не продублирована 201. Нового ACCIDENTAL-артефакта с доказанной более простой эквивалентной формой не обнаружено.

## 6. Советы и непроверенное

С-1 — СОВЕТ / остаток интеграционного теста, ловец architect, CI-писатель orchestrator: `registry/ci-steps.tsv:318` по-прежнему запускает у 201 только `--stabs` (модель), не `--repo .`. Проводка существует и зелена; мои live-прогоны подтверждают production на OBJECT. Это прежний остаток, не доказанный production-дефект и не новый критерий слияния. Полный CI/живой GitHub compare здесь не запускались.

С-2 — СОВЕТ / счётная актуализация, ловец architect: `SDACHA.md:53,86–88` и frozen-проза говорят 187 CELLS54; живой собранный каталог — 111. Это рост соседней семьи, не изменение критерия 201 и не основание молча редактировать frozen-норму. Нынешние цифры явно предъявлены выше.

Не исполнялись: полный CI/общий antiplacebo, живые done, 187 `--model/--stabs`, полный `check_sdacha --run`/pre_critic и отдельный matrix adapter/proof. Их исторический accept критика не переавторствуется. Выполнены все явно перечисленные команды reviewer-задания, включая живую 187 и исходную 996, две собственные production-мутации и дополнительные fail-closed входы. Перечисленное непроверенное не называется зелёным и не означает недоделанную production-правку.

## Карта классов
К-01: чисто — spec/ceilings/provodka rc0; frozen-текст неизменен, полный SDACHA повторно не заявлен.
К-02: чисто — вход frozen/201/2, R-0620 и полное задание; инварианты и остатки сверены, внешний продукт не предмет этой поставки.
К-03: чисто — live-187 rc0 CELLS111; исходная 996 rc0 examined111 mismatches0; diff frozen/2 для двух fixture-семей пуст.
К-04: чисто — история и точные frozen-зоны 201/036/082 в §1; четыре новых пути принадлежат architect, production 201 не менялся post-freeze.
К-05: чисто — все команды адресного задания выполнены с собственными rc в §3–4; стадии и непроверенное названы отдельно.
К-06: чисто — scoped census предъявляет rc1 с причиной; error-входы API отказаны; нет принятия неполученного rc за зелень.
К-07: чисто — live-201 rc0 CELLS62, live-187 rc0, 996 rc0 на точном OBJECT с собственным изолированным scratch.
К-08: чисто — census 11/11 rc0; модельные стабы 27/27; две собственные production-мутации пойманы с зелёными соседями.
К-09: чисто — вход CASES и живые ветви station/product/API/legacy/risk/arch; дополнительные empty/missing/array обоих маршрутов rc1 без тега; не заявлено исчерпание открытых языков.
К-10: чисто — live-оракул проверяет rc/причину/тег; мутация status показывает различимость неверной причины при том же rc1.
К-11: чисто — ожидания в памяти раннера до субъекта, API-файлы вне toy-мира; реестр читается из HEAD, рабочие/staged мутации пойманы.
К-12: чисто — JSON через jq -s; ancestry/diff через Git plumbing; новый case не реализует второй парсер census.
К-13: н/п — новых секретных входов post-freeze нет; прежние GITHUB_TOKEN/GH_TOKEN не выводились и не менялись.
К-14: чисто — положительные клетки и обе собственные честные соседние записи зелёные; константная ложная краснота не принята за доказательство.
К-15: чисто — самостоятельные AST/каталоги/подсчёты и Git blob-lookup в §3; 62/27, census11, migration13, registry35, 996111/76; устаревшие 18754 явно отделены от фактических111.
К-16: чисто — риск авторизации соответствует двери done; НЕ ЗАЩИЩАЕТ не использован для обхода обязательных отказов.
К-17: н/п — станция без архитектурной модели/bindings/sourceCanon; содержательная СВЕРКА-АРХИТЕКТУРЫ приведена отдельно, L0.

## Среда, модель и материализация

Первый `pre_judge.sh setup` на wip/201/reviewer-b дал ожидаемый известный дефект инструмента:

```text
ОТКАЗ: JUDGE_BRANCH_MISMATCH: ветка wip/201/reviewer-b ≠ wip/201/reviewer
RC=1
```

Разрешённый заданием обход: временная ветка wip/201/reviewer на том же HEAD, setup → OBJECT=586f15d250f7033b5b7ff2858c49bba260eaedd7, JUDGE_SCRATCH=<pwd>/tmp/j, JUDGE_BRANCH=wip/201/reviewer, RC=0. Вердикт записан на назначенной wip/201/reviewer-b; pre_judge verdict вызывается на временной reviewer, после чего коммит — снова на reviewer-b с identity reviewer.

Фактическая модель не пересказывается как «все строки allowed». Полный сырой результат выполненной после проверок команды `bash scripts/models_actual.sh --tsv --bind --session Rev201b | tee <pwd>/tmp/j/trace.tsv`:

```text
reviewer	anthropic/claude-opus-5-5	allowed	Rev201b	586f15d250f7033b5b7ff2858c49bba260eaedd7
reviewer	anthropic/claude-opus-5-5	allowed	Rev201b	586f15d250f7033b5b7ff2858c49bba260eaedd7
reviewer	openai-codex/gpt-6.1-sol	denied	Rev201b	586f15d250f7033b5b7ff2858c49bba260eaedd7
RC=0
```

На этом точном trace выполнено, без удаления denied-строки:

```text
$ bash scripts/check_sud_model.sh --verdict reviewer --trace /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev201b/tmp/j/trace.tsv --object 586f15d250f7033b5b7ff2858c49bba260eaedd7 --session Rev201b --assigned-model anthropic/claude-opus-5-5
СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт reviewer материализуется
RC=0
```

По установленному в задании критерию rc0 вердикт допустим. Наличие denied в исходном trace сохранено как наблюдение, не скрыто и не переименовано в allowed.
