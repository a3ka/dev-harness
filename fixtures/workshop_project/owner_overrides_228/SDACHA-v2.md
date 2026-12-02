# СДАЧА 228 v2d — строгое наследование, fixtures для консультанта

База: OBJECT b75a19724f3dc37c1bed64d5f90cc151be53ce19. Ветка: wip/228/v2d/architect. PWD: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/tea4d27738/m`. WORKTREE из задания — адрес доставки, не место записи.

Изменена только семья owner_overrides_228. Frozen-контракт, scripts/**, registry, CI, роли и docs/owner не изменены. Production и owner-PR пути Б принадлежат консультанту (m3511 п.8); второго production-диффа нет. Это не заявление freeze/done, не вердикт критика и не лечение живого main.

## Выравнивание под строгое (2)

- V2-DRAFT.md заменяет широкую семантику узкой: запись результата равна side, запись first-parent равна единственной merge-base; каждый side-carrier со своим текстом. «К ВЛАДЕЛЬЦУ» называет именно это ослабление И5. §Существующее перечисляет все места carrier-суда на OBJECT и файлы будущей production-правки.
- model/merge_inheritance.sh: удалён merge-tree-канон объединения. Теперь две независимые проверки полных ls-tree-записей: first==base и result==side, включая отсутствие, mode/type/OID. Собственный текст всех side-carrier проверяет прежний parser; арность, база, обход достижимых коммитов и запрет рекурсивной подмены текста сохранены.
- inheritance.py: единственная смена ожидания v2b — `inherit:roadmap-clean-both`, CLI 0 → 1. Автоматически слитые непересекающиеся правки обеих сторон больше не разрешены. Остальные входы/ожидания v2b и миграция `merge-branch-only-carrier` сохраняют смысл; вся поимённая сверка ниже.
- `inherit-disabled`: удалена связь с roadmap-clean-both — там отказ теперь честный. Добавлены связи с carrier-incr, roadmap-incr, carrier-library.
- `inherit-names-not-bytes`: якорь entry(tree)!=entry(commit) заменён entry(second)!=entry(commit); дефект тот же — не сравнивать результат с разрешённым side. Добавлены адреса carrier-incr-evil, carrier-library-denied, carrier-pr-evil.
- `inherit-global-conflict`: старого merge-tree-якоря в эталоне больше нет. Стаб сам добавляет глобальный отказ по настоящему merge-tree; прежняя различающая клетка carrier-unrelated-conflict сохранена.
- Стабы v2b `inherit-always`, `inherit-any-approved-commit`, `inherit-last-only`, `inherit-marker-only`, `inherit-nested-authority`, `inherit-octopus`, `inherit-sha-literal` не изменены.
- Новый `inherit-wide-clean-union` восстанавливает прежнее широкое объединение, ловится раздельно roadmap-clean-both и carrier-clean-both. Новый `inherit-first-parent-ignored` снимает только first==base; его ловят first-parent-changed и обе conflict-side-result. Новые `inherit-pr-carrier-skip` / `inherit-pr-carrier-deny-all` различимы соответственно на carrier-pr-evil / carrier-pr-clean.
- build.py: для новых библиотечных PR-клеток извлекает `pr_owner_carriers` и `pr_refuse` побайтово из scripts/check_charter.sh на OBJECT (pinned-предок модели старше 218). Это существующий production-суд без изменения алгоритма, не его двойник и не второй production-патч. Остальная сборка reference прежняя.
- source.json актуализирован по исполняемому census. Связи стабов заданы только stabs/mutations.json; таблицы этого листа — свидетельства для сверки консультантом, не новый frozen-перечень.

## Поимённая сверка v2b: клетка → условие (1)–(4)

Имена таблиц без префикса означают `inherit:<имя>`. CLI rc — настоящий результат check_charter, не rc самой батареи. Каждая обычная клетка предъявляет full и --oracle отдельно; множество отказавших коммитов данного пути сравнивается с памятью до вызова. Положительные строки проверяют совместное выполнение (1)/(2)/(3); отрицательные выделяют названную причину. (4) проверяется отдельной существующей клеткой no-sha-literals.

| Клетка v2b | Условие | CLI rc v2b → v2d | Свойство |
| --- | --- | --- | --- |
| roadmap-one | (1)(2)(3) | 0 → 0 | Один side-carrier ROADMAP |
| agents-one | (1)(2)(3) | 0 → 0 | AGENTS не специальный случай |
| plan-one | (1)(2)(3) | 0 → 0 | Замороженный plan |
| contract-one | (1)(2)(3) | 0 → 0 | Замороженный contract |
| carrier-multiple | (1)(2)(3) | 0 → 0 | Несколько side-коммитов, каждый со своей строкой |
| roadmap-multiple | (1)(2)(3) | 0 → 0 | То же для ROADMAP |
| carrier-unrelated-commit | (3) | 0 → 0 | Noncarrier не требует строки |
| carrier-quoted-path | (3) | 0 → 0 | Честная эквивалентная запись пути |
| carrier-unrelated-conflict | (2) | 0 → 0 | Конфликт другого файла не запрещает p |
| roadmap-clean-both | (2) | 0 → 1 | Обе стороны меняли p без конфликта: запрещён широкий union |
| carrier-evil-bytes | (2) | 1 → 1 | Лишние merge-байты |
| roadmap-evil-bytes | (2) | 1 → 1 | То же для ROADMAP |
| carrier-evil-introduction | (2) | 1 → 1 | Лишние байты при добавлении carrier без MD |
| carrier-no-approval | (3) | 1 → 1 | Side без собственной строки |
| roadmap-no-approval | (3) | 1 → 1 | То же для ROADMAP |
| carrier-first-missing | (3) | 1 → 1 | Первый side-carrier без строки |
| carrier-last-missing | (3) | 1 → 1 | Последний side-carrier без строки |
| carrier-wrong-path | (3) | 1 → 1 | Строка другого пути |
| roadmap-wrong-path | (3) | 1 → 1 | То же для ROADMAP |
| carrier-empty-reason | (3) | 1 → 1 | Пустая причина |
| roadmap-empty-reason | (3) | 1 → 1 | То же для ROADMAP |
| carrier-conflict | (2) | 1 → 1 | Обе стороны меняли p, ручной третий результат |
| roadmap-conflict | (2) | 1 → 1 | То же для ROADMAP |
| carrier-nested | (3) | 1 → 1 | Inner наследует, но outer не заимствует его отсутствующий собственный текст |
| carrier-nested-approved | (3) | 0 → 0 | У каждого вложенного carrier свой текст |
| carrier-octopus | (1) | 1 → 1 | Три родителя не дают наследования |
| carrier-rename-out | (2) | 0 → 0 | Санкционированное удаление старого имени |
| carrier-delete | (2) | 0 → 0 | Точное перенесённое отсутствие записи |
| carrier-mode | (2) | 0 → 0 | Режим перенесён side, не придуман merge |
| carrier-evil-mode | (2) | 1 → 1 | Собственный режим merge |
| carrier-symlink | (2) | 0 → 0 | Тип/байты ссылки строго перенесены side |
| carrier-evil-symlink | (2) | 1 → 1 | Собственный тип/байты ссылки merge |

`merge-branch-only-carrier` (без inherit:) — уже мигрированная в v2b клетка, CLI 0 → 0; (1)/(2)/(3), чистое добавление carrier. В этом задании probe.py не изменён вообще. Разрешение только в side не стало разрешением evil merge.

`no-sha-literals` — (4), CLI-проба литералов остаётся зелёной; `inherit-sha-literal` пойман именно ею, не crash.

## Недостающие клетки

| Новая клетка | Условие | CLI rc | Отдельное предъявление |
| --- | --- | --- | --- |
| carrier-clean-both | (2) | 1 | Валидный TSV меняется обеими сторонами без конфликта: side удаляет первую строку, main добавляет в конец |
| carrier-first-parent-changed | (2) | 1 | Main менял p, merge точно равен side: изолирует именно first==base |
| carrier-conflict-side-result | (2) | 1 | Реальный конфликт carrier, вручную выбран side целиком; result==side не оправдывает изменение main |
| roadmap-conflict-side-result | (2) | 1 | То же для ROADMAP, независимо от специального carrier-суда |
| carrier-incr | (1)(2)(3) | 0 | Непустое --incr-окно с несколькими разрешёнными side-carrier; full carrier и MD, затем oracle/incr |
| roadmap-incr | (1)(2)(3) | 0 | Независимый MD-суд ROADMAP в непустом --incr-окне |
| carrier-incr-evil | (2) | 1 | Лишние merge-байты в том же классе окна |
| carrier-library | (1)(2)(3) | 0 | Прямой вызов настоящего razreshil через CHARTER_LIB=1 |
| carrier-library-denied | (2) | 1 | Парный библиотечный отказ лишним merge-байтам |
| carrier-pr-clean | (2), граница PR | 0 | Чистый merge равен side: combined-дельта пуста, carrier-суд не требует собственного текста merge |
| carrier-pr-evil | (2), граница PR | 1 | Combined-дельта содержит новые merge-байты, именованный отказ именно merge |

Incr-клетки требуют непустой маркер окна, неизменность HEAD/tree и точные байты кеша: на rc 0 — HEAD+LF, на rc 1 — прежняя база+LF. База кеша — первый родитель merge, side не скрыт ею. Библиотечные клетки используют реальный Bash/source и настоящие Git-объекты; g/bad — только штатное окружение импортированного предиката, алгоритм разрешения не подменяется.

Пункты консультанта о лишнем байте, отсутствующей собственной строке, first/last-missing, octopus и нескольких собственных строках уже покрывались v2b; их отрицательные ожидания не ослаблены. Новые двухсторонние входы различают обе части строгого (2) раздельно.

## Все места суда merge-дельты carrier на OBJECT

Номера строк ниже — scripts/check_charter.sh на OBJECT, не прогноз строк production-правки.

| Место | Что судится | Клетка-потребитель |
| --- | --- | --- |
| :1200–1237, вызов :1234 | Полный carrier-проход A/M/D/rename/merge; общий full/oracle/incr; пустой first-parent diff отдельно пропущен | merge-branch-only-carrier (A), carrier-multiple (M), carrier-evil-introduction (отказ) |
| :1385–1472, вызов :1451 | Обычный быстрый MD-проход; carrier также входит в pairs | carrier-multiple; roadmap-one отдельно от carrier-прохода |
| :1240–1308, вызов :1292 | Обычный oracle MD-проход по charter_diff_paths | Те же клетки в собственном --oracle-вызове |
| :1038–1059, :1107–1109, :1249–1258, :1337–1346 | --incr: не ранний пустой выход, per-document окно MD; полный carrier-проход остаётся полным | carrier-incr / roadmap-incr, отрицательная carrier-incr-evil |
| :499–566 | Общий razreshil, собственный текст и будущий источник наследования; carrier изолирован от данных TSV | carrier-library / carrier-library-denied; остальные CLI-клетки проходят его через потребителей |
| :746–781, :808–850, вызов :841 | PR: combined-дельта carrier без MD; pr_charter :949–952 этот путь пропускает | carrier-pr-clean / carrier-pr-evil на настоящем pr_owner_carriers |

У PR-клеток окно задано до субъекта реальным `rev-list HEAD --not HEAD^1`; это проверка carrier-суда и его combined-дельты, НЕ сетевого pr_prepare. Подделки origin и локального сетевого обхода нет. Сетевой выбор PR_MAIN/PR_BASE остаётся покрытием 218, не объявлен проверенным здесь. Добавление пустого carrier вне MD и модификация уже существующего carrier разделены намеренно: починка только одного из двух проходов не даст всем положительным клеткам зелёный результат.

Будущий исполнитель меняет общий предикат/parser и merge-комментарии scripts/check_charter.sh; в scripts/check_zones.sh согласует только комментарий. lib_owner.sh/check_contract_frozen.sh/check_protected.sh не требуют функциональной дельты. Обходы, проверка SHA-протокола и пустой дельты, окна и запрет самоамнистии сохраняются.

## Измеренные двери

W = `bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh`; cwd каждого запуска — PWD выше, --repo разрешён в этот же абсолютный корень. Штатный runner материализует субъекта/миры внутри tmp/scratch-arch228; scripts/** рабочей копии не пишет. Проверки исполнены последовательно. Shellcheck: `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.

| Команда | После выравнивания (i), rc/свидетельство | Финальный код (ii), rc/свидетельство |
| --- | --- | --- |
| W --model | 0; 185/185/0 | 0; KLETKI=196 ZELENYE=196 KRASNYE=0 |
| W --stabs | 0; 70 стабов, 174 связи, живых 0 | 0; STABS=73 BINDINGS=186 ZHIVYH=0 |
| W --catalog | 0; 185/70/174 | 0; CELLS=196 STABS=73 BINDINGS=186 ROWS=148 MATRIX=586 |
| W --parsing | 0; 4/4 класса | 0; 4/4 класса |
| W --sintaksis | 0; SYNTAX rc=0 | 0; SYNTAX rc=0 |
| W --repo . | 1; KLETKI=185 ZELENYE=169 KRASNYE=16 | 1; KLETKI=196 ZELENYE=177 KRASNYE=19 |
| W --repo . --cell no-sha-literals | Зелёная в полном --repo | 0; KLETKI=1 ZELENYE=1 KRASNYE=0 |

Полный финальный цикл сначала имел 72 стаба/185 связей; затем добавлена только парная связь PR-положительного контроля через новый deny-all-стаб и обновлён census. На окончательном коде заново исполнены полный --stabs и --catalog: 73/186/0. Честные клетки, эталон, production и сценарии не менялись; остальные режимы после этой JSON-дельты повторно не запускались. Полный --stabs заново исполнил честные контроли всех своих адресов, в том числе PR-пару.

Исторический снимок в model/stabs: complete=false, REPRODUCIBLE_SHAS=78, EXCLUDED_SHAS=4, DECISIONS=312, MISMATCHES=0. SNAPSHOT_CELLS=9/SNAPSHOT_STABS=6/ZHIVYH=0; historical policy 5 клеток/4 стаба, красных/живых 0. Строка KRASNO snapshot — штатный отрицательный самоконтроль, не новый отказ продукта.

## Поимённые ожидаемые красные --repo

```text
merge-branch-only-carrier
inherit:roadmap-one
inherit:agents-one
inherit:plan-one
inherit:contract-one
inherit:carrier-multiple
inherit:roadmap-multiple
inherit:carrier-unrelated-commit
inherit:carrier-quoted-path
inherit:carrier-unrelated-conflict
inherit:carrier-nested
inherit:carrier-nested-approved
inherit:carrier-rename-out
inherit:carrier-delete
inherit:carrier-mode
inherit:carrier-symlink
inherit:carrier-incr
inherit:roadmap-incr
inherit:carrier-library
```

Это только клетки v2b и добавленные клетки, ожидающие production-наследования. После узкого выравнивания roadmap-clean-both больше не красна на production. Carrier-nested красна до реализации из-за дополнительного отказа inner: ожидаемый v+1-отказ outer проверяется отдельно, side/inner-FAIL не выдаётся за него. PR-положительный контроль уже зелён на OBJECT благодаря пустой combined-дельте; это не доказательство наличия наследования.

152 старые клетки зелёные как на OBJECT; иных красных нет. Независимая source-мера: probe.py побайтово равен OBJECT. Против b2f1d380c прежние функции неизменны, кроме уже разрешённых в v2b docstring carrier_world, ожидания merge_carrier и добавления inheritance в cells. Старый registry клеток структурно равен после удаления только двух добавленных inheritance-строк. В отдельной мере сначала ошибочно не учтён docstring carrier_world; после сверки реального diff он отделён от исполняемой дельты, источник не подгонялся.

Независимый census AST/JSON: V2B_CASES=32, изменена 1 (roadmap-clean-both), остальные 31 сохранены; новых 11; TOTAL_INHERIT=43, ALLOW=18, DENY=25; INHERIT_STABS=14, BINDINGS=49, UNBOUND=[]. Суммы общей семьи независимо подтверждены --catalog и --stabs.

## Карта классов сдачи

- К-01 · чисто · команды/rc таблицы выше; freeze/done не заявлены.
- К-02 · чисто · V2-DRAFT: узкая смена И5 названа, самодельной санкции нет.
- К-03 · чисто · §Существующее и карта всех мест carrier-суда на OBJECT; готовый PR-суд переиспользован.
- К-04 · чисто · только owner_overrides_228; contracts/scripts/registry/CI не правятся.
- К-05 · чисто · предмет — rc настоящих CLI и библиотечных функций, не смена процесса заморозки.
- К-06 · чисто · --stabs; crash/якорь/таймаут дают rc 2, не поимку.
- К-07 · чисто · Git init/commit-tree/merge/ls-tree, настоящий parser/source; без двойника Git.
- К-08 · чисто · --stabs 73/186/0, честные контроли до каждого набора мутаций.
- К-09 · чисто · четыре условия; отрицательная грамматика именована; старые 152 не меняются.
- К-10 · чисто · rc и множество (путь, коммит) до субъекта; incr-маркер/кеш; PR-отказ именно merge.
- К-11 · чисто · ожидаемые значения в памяти до вызова; baseline/snapshot не переснимаются.
- К-12 · чисто · Git plumbing, bash -n/pinned shellcheck, Python ast; имена literal/NUL.
- К-13 · н/п · секреты не нужны.
- К-14 · чисто · quoted-path, multiple, unrelated-conflict, перенесённые mode/symlink, PR clean остаются зелёными на честном контроле.
- К-15 · чисто · --catalog + независимые AST/JSON-меры и 152 зелёных из --repo.
- К-16 · чисто · рисковая авторизация, узкое ослабление явно на решение владельцу.
- К-17 · н/п · станционный предмет без модели 188.

## Граница и рефлексия

Не запускались и не заявляются: production-реализация/применение диффа, исторический клон main, живые full/--incr на двух исторических merge, смежные ключи 207/210/217/218/083/087/229 с применённым изменением, сетевой pr_prepare, paid critic, pre_critic/freeze/done черновика. Это исключено дельтой задания, а не заменено моделью. Механизм rc 0 на историческом ROADMAP-merge здесь не установлен; не выдаётся за наследование либо grandfather без прогона.

Подлинность строки при общем uid остаётся cognitive-only: ловцы правило 11, изоляция, origin/CI и независимый adversary. Octopus, неоднозначная база и изменение p обеими сторонами без своего текста не наследуют санкции.

Наблюдение процесса для main-журнала, без ручного А-номера в wip: формулировки «нет собственных байтов» недостаточно для различения чистого объединения и точного импорта side. Триангуляция result==side, first==base и отдельные мутации каждой проверки устраняет эту двусмысленность. Carrier проверяется несколькими проходами; положительная клетка только на добавление не заменяет модификацию, непустое incr-окно и библиотечный потребитель. Эти уроки закрыты данным выравниванием, а не расширением frozen-текста.

Коммиты: (i) 9621c5143 — выравнивание; (ii) 4ad2969af — недостающие клетки/связи; (iii) этот лист. Author==committer architect; push не выполняется. Одноразовые измерители и логи удаляются из scratch перед сдачей, в поставку не входят.
