# СДАЧА 228 v2e — наследование только носителя

База: OBJECT fdbd62824f013e7c09a364c97db37c4fa86ffe2f. Ветка: wip/228/v2e/architect. PWD: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/tcaa2c45e1/m`. WORKTREE задания — адрес доставки, не место записи.

Изменена только семья fixtures/workshop_project/owner_overrides_228/. Frozen-контракт, scripts/**, registry/**, CI, роли и docs/owner не изменены. Production и owner-PR пути Б принадлежат консультанту; второго production-диффа нет. Это не freeze/done, не вердикт критика и не лечение живого main. Предыдущие замеры v2d сохранены в листе на OBJECT; ниже «до» ссылается на него, а не на повторный прогон старой ошибки.

## Сужение до носителя (R-0431, m3532)

Основание — цитата R-0431 и решение m3532 из задания. Наследование допустимо только для registry/owner-overrides.tsv. Расширение на прочие уставные документы — только словом владельца (228 v+1 обычным порядком). V2-DRAFT.md сузил Предмет, Существующее, М2/М4 и «К ВЛАДЕЛЬЦУ»; frozen/contracts/228/2 не меняется.

### Поимённая миграция ожиданий

CLI rc — результат настоящего check_charter, не rc батареи. Префикс `inherit:` в таблицах обязателен. Во всех шести случаях side-коммиты имеют свою валидную строку, но merge, меняющий НЕ-носитель против первого родителя, не имеет СВОЕЙ строки в теле. Прежний И5 требует отказ именно merge: строка side-коммита НЕ наследуется.

| Клетка | CLI было → стало | Наблюдение |
| --- | --- | --- |
| inherit:roadmap-one | 0 → 1 | ROADMAP; full и oracle отказывают только merge |
| inherit:agents-one | 0 → 1 | AGENTS; full и oracle отказывают только merge |
| inherit:plan-one | 0 → 1 | Уставный замороженный plan; full и oracle отказывают только merge |
| inherit:contract-one | 0 → 1 | Уставный замороженный contract; full и oracle отказывают только merge |
| inherit:roadmap-multiple | 0 → 1 | Обе собственные санкции side не разрешают merge |
| inherit:roadmap-incr | 0 → 1 | Непустое incr-окно в быстром и oracle режиме; кеш остаётся на первом родителе, HEAD/tree неизменны |

Изменена сверх списка консультанта: НЕТ. Новых клеток нет, имена сохранены. Независимая AST-мера сравнения CASES с OBJECT: CHANGED_CELLS=6, NONCARRIER_CASES=13, CARRIER_CASES_UNCHANGED=30. Все carrier-клетки, включая inherit:carrier-nested-approved, побайтово сохраняют свои CASES-значения; код построения миров и проверки результатов не менялся.

### Остальные не-носители: поимённая сверка

Все ожидания ниже сохранены. Отрицательные merge-клетки ROADMAP после сужения больше не выделяют внутреннюю проверку наследования: carrier-only guard уже отказывает merge. Поэтому связи с внутренними мутантами сняты, а соответствующие carrier-аналоги, уже существовавшие на OBJECT, сохраняют различимость причины. Проверка полного множества отказов не позволяет подменить ошибку side-коммита отказом merge.

| Клетка | CLI было → стало | Причина и различающий carrier-аналог |
| --- | --- | --- |
| inherit:roadmap-clean-both | 1 → 1 | Прежний И5; больше не доказательство запрета union. Мутант inherit-wide-clean-union проверяется на inherit:carrier-clean-both |
| inherit:roadmap-evil-bytes | 1 → 1 | Прежний И5; проверка лишних байтов — inherit:carrier-evil-bytes у inherit-names-not-bytes |
| inherit:roadmap-no-approval | 1 → 1 | Отказывают side без своего текста И merge; inherit-always предъявляется на inherit:carrier-no-approval |
| inherit:roadmap-wrong-path | 1 → 1 | Отказывают side с чужим путём И merge; inherit-marker-only различает inherit:carrier-wrong-path |
| inherit:roadmap-empty-reason | 1 → 1 | Отказывают side с пустой причиной И merge; inherit-marker-only различает inherit:carrier-empty-reason |
| inherit:roadmap-conflict | 1 → 1 | Прежний И5; внутренние проверки наследования различает inherit:carrier-conflict у inherit-always |
| inherit:roadmap-conflict-side-result | 1 → 1 | Прежний И5; first==base отдельно различает inherit:carrier-conflict-side-result у inherit-first-parent-ignored |

Других inherit:agents-*, inherit:plan-* и inherit:contract-* клеток нет. Единственный не-carrier incr-сценарий — inherit:roadmap-incr из миграции выше. Библиотечные и PR-клетки используют ТОЛЬКО carrier:

| Клетка | CLI было → стало | Проверяемая причина остаётся различимой |
| --- | --- | --- |
| inherit:carrier-incr | 0 → 0 | Непустой incr, несколько разрешённых side-carrier; inherit-disabled |
| inherit:carrier-incr-evil | 1 → 1 | Лишние merge-байты в непустом окне; inherit-names-not-bytes |
| inherit:carrier-library | 0 → 0 | Настоящий CHARTER_LIB=1 / razreshil; inherit-disabled |
| inherit:carrier-library-denied | 1 → 1 | Библиотечный отказ лишним merge-байтам; inherit-names-not-bytes |
| inherit:carrier-pr-clean | 0 → 0 | Пустая combined-дельта; inherit-pr-carrier-deny-all |
| inherit:carrier-pr-evil | 1 → 1 | Новые merge-байты, отказ именно merge; inherit-pr-carrier-skip и inherit-names-not-bytes |

PR-клетки проверяют настоящий pr_owner_carriers с заранее заданным окном, не сетевой pr_prepare. Новых library/pr клеток на ROADMAP/AGENTS/plans/contracts в дереве нет. Наличие начальных AGENTS/ROADMAP/contracts во всех new_world не означает их merge-дельту.

Прочие содержательные потребители не-носителей, без изменения ожиданий:

- `check_charter:allow`: 0 → 0, линейная дельта AGENTS с grandfather; `charter-unused-reader` остаётся пойман. `check_charter:deny`: 1 → 1, та же дельта без подходящей строки. Наследование merge в обоих отсутствует.
- `check_staged:charter-control`: 0 → 0, делегирование staged AGENTS; `staged-charter-predicate-off` пойман. Это не разрешение merge.
- `authority-other-path`: 1 → 1, собственная строка AGENTS не разрешает carrier; это точность пути, не отказ «не-носитель».
- `unreadable:api:eacces`, `unreadable:api:directory`, `unreadable:api:eloop`: 2 → 2; `unreadable:cli:eacces`, `unreadable:cli:directory`, `unreadable:cli:eloop`: 1 → 1. Перед ошибкой чтения каждый предъявляет честный читаемый grant для линейной дельты AGENTS; оба OSError-стаба пойманы на всех шести адресах.
- `frozen-allow`: 0 → 0; `frozen-deny`: 1 → 1. Реальный frozen/contracts/148 требует пропущенную версию либо соответствующую строку; не merge-наследование. `frozen-unused-reader` / `frozen-broad-exemption` пойманы.
- API `listed`, `missing`, `empty`, `not-listed`, `prefix-query`, `upper-query`, `long-query`, `wrong-path`, `regex-path`, `wrong-door`, `wrong-author`, `unknown-query`, `expired`, `future`, `prefix-scope`, `prefix-scope-sibling`, `bad-fields`, `bad-nul`, `bad-crlf`, `bad-space`, `bad-uppercase`, `bad-prefix`, `bad-unknown`, `bad-reason`, `bad-expiry`, `bad-path`, `bad-path-trailing`, `bad-path-prefix-empty`, `bad-no-lf`, `bad-duplicate`, `bad-tail`, `bad-blank`: все прежние ожидания 0/1/2 сохранены. AGENTS — значение поля scope; API не вызывает charter_merge_inherits. Их адресные стабы пойманы полным --stabs.
- `migration-matrix` и исторический снимок сохраняют литеральные решения для contracts/plans и прочих областей; эталоны не переснимались. Их предмет — точность переноса прежних разрешений, не новая merge-санкция.

### Эталон и стабы

`model/merge_inheritance.sh`: сразу после локальных аргументов добавлено буквальное равенство p == registry/owner-overrides.tsv. Только после него прежние (1)–(4): два родителя/единственная база, result==side ∧ first==base по полным ls-tree-записям, собственный текст каждого reachable side-carrier, без SHA-литералов. Алгоритм после guard не менялся. `inheritance.py`: только шесть флагов allowed True → False; world/exercise неизменны. `build.py` и `probe.py` побайтово равны OBJECT.

Единственный исполняемый реестр адресов — stabs/mutations.json. Все изменения связей поимённо:

| Стаб | Изменение адресов | Оставшееся/новое различающее предъявление |
| --- | --- | --- |
| inherit-disabled | Сняты шесть мигрированных не-carrier клеток | Все прежние carrier-адреса сохранены, включая carrier-incr, carrier-library, carrier-nested-approved |
| inherit-always | Сняты inherit:roadmap-no-approval, inherit:roadmap-conflict | inherit:carrier-no-approval, inherit:carrier-conflict, inherit:carrier-evil-symlink |
| inherit-names-not-bytes | Снята inherit:roadmap-evil-bytes | Прежние семь carrier-адресов, включая incr/library/pr evil |
| inherit-marker-only | Сняты inherit:roadmap-wrong-path, inherit:roadmap-empty-reason | inherit:carrier-wrong-path, inherit:carrier-empty-reason |
| inherit-wide-clean-union | Снята inherit:roadmap-clean-both | inherit:carrier-clean-both |
| inherit-first-parent-ignored | Снята inherit:roadmap-conflict-side-result | inherit:carrier-first-parent-changed, inherit:carrier-conflict-side-result |
| inherit-expanded-charter-paths (НОВЫЙ) | Вместо carrier-only guard допускает также ROADMAP.md/AGENTS.md/plans/*/contracts/* | inherit:roadmap-one, inherit:agents-one, inherit:plan-one, inherit:contract-one, inherit:roadmap-multiple, inherit:roadmap-incr — каждый отдельно POIMAN |

Тела старых мутаций не менялись; остальные стабы и связи сохранены. Новая мутация возвращает широкое наследование, а не безусловный allow. Для carrier guard остаётся эквивалентным, и честные carrier/quoted-path/mode/symlink/nested-approved контроли зелёные до мутаций. Итог независимой JSON-меры: наследующих стабов 14 → 15, связей 49 → 42; вся семья 73 → 74, связей 186 → 179. Source census обновлён; клеток 196 → 196, наследующих 43 → 43, allow 18 → 12, deny 25 → 31. Старые 152 клетки не изменены и зелёные на production OBJECT.

## Измеренные двери

Все команды выполнены последовательно в scratch-клоне `<PWD>/.scratch-228-v2e/repo`, созданном из коммита (i); каждый bash имел cwd=PWD, указанный в начале листа. TMPDIR находился в `<PWD>/.scratch-228-v2e`. `W` — абсолютный путь к red_owner_overrides_228.sh этого клона; `R` — абсолютный корень клона. Production scripts/registry в нём равны OBJECT, owner-правка не применялась. Сам runner материализует субъекта/миры в `R/tmp/scratch-arch228`; это не правка scripts рабочей копии. Shellcheck: `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.

| Команда | До (лист v2d на OBJECT) | После v2e: rc и итоговые строки |
| --- | --- | --- |
| W --model | rc 0; 196/196/0 | rc 0; KLETKI=196 ZELENYE=196 KRASNYE=0 |
| W --stabs | rc 0; 73/186/0 | rc 0; STABS=74 BINDINGS=179 ZHIVYH=0 |
| W --catalog | rc 0; 196/73/186 | rc 0; CELLS=196 STABS=74 BINDINGS=179 ROWS=148 MATRIX=586 |
| W --parsing | rc 0; 4/4 | rc 0; БАТАРЕЯ owner228: итог 4/4 классов закрыто |
| W --sintaksis | rc 0; SYNTAX rc=0 | rc 0; SYNTAX rc=0 |
| W --repo R | rc 1; 196/177/19 | rc 1; KLETKI=196 ZELENYE=183 KRASNYE=13 |
| W --repo R --cell no-sha-literals | rc 0; 1/1/0 | rc 0; ZELENO no-sha-literals; KLETKI=1 ZELENYE=1 KRASNYE=0 |

--model: 107.67 s; --stabs: 194.43 s; --parsing: 18.84 s; --repo: 81.20 s (время из выводов инструмента). Остальные времена отдельно не измерены. Все шесть адресов нового стаба напечатали `POIMAN inherit-expanded-charter-paths inherit:<имя>`; живых связей нет.

Снимок в --model/--stabs: `HISTORICAL_SNAPSHOT complete=false REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312 MISMATCHES=0`; `SNAPSHOT_CELLS=9 SNAPSHOT_STABS=6 ZHIVYH=0`. Policy: `HISTORICAL_POLICY_CELLS=5 KRASNYE=0`; `HISTORICAL_STABS=4 BINDINGS=4 ZHIVYH=0`. KRASNO snapshot — штатная отрицательная проба проверки, не отказ продукта.

Независимая одноразовая мера AST/JSON и byte-сверка с git cat-file на OBJECT: rc 0, изменены ровно шесть CASES-флагов, все 30 carrier CASES сохранены; 74/179 и 15/42 подтверждены отдельно от --catalog/--stabs. Проверены равные байты scripts/check_charter.sh, scripts/check_zones.sh, scripts/check_protected.sh, scripts/check_contract_frozen.sh, scripts/lib_owner.sh, registry/owner-overrides.tsv, frozen-контракта в рабочем дереве, probe.py и build.py. Одноразовый измеритель и scratch-клон удалены перед сдачей, не входят в коммиты.

## Поимённые красные --repo: до → после

«До» — поимённый список листа на OBJECT, «после» — фактический полный --repo выше. Набор после точно равен прежнему минус шесть мигрированных, расхождений нет.

| Клетка | До | После |
| --- | --- | --- |
| merge-branch-only-carrier | красная | красная |
| inherit:roadmap-one | красная | зелёная |
| inherit:agents-one | красная | зелёная |
| inherit:plan-one | красная | зелёная |
| inherit:contract-one | красная | зелёная |
| inherit:carrier-multiple | красная | красная |
| inherit:roadmap-multiple | красная | зелёная |
| inherit:carrier-unrelated-commit | красная | красная |
| inherit:carrier-quoted-path | красная | красная |
| inherit:carrier-unrelated-conflict | красная | красная |
| inherit:carrier-nested | красная | красная |
| inherit:carrier-nested-approved | красная | красная |
| inherit:carrier-rename-out | красная | красная |
| inherit:carrier-delete | красная | красная |
| inherit:carrier-mode | красная | красная |
| inherit:carrier-symlink | красная | красная |
| inherit:carrier-incr | красная | красная |
| inherit:roadmap-incr | красная | зелёная |
| inherit:carrier-library | красная | красная |

Уточнение к формулировке задания «красные только разрешено для носителя»: из ожидаемых 13 клеток inherit:carrier-nested отрицательна для OUTER, но обязана допустить чистый INNER. На production OBJECT она красна из-за дополнительного отказа inner, как уже зафиксировано на OBJECT в листе v2d. Это прежний ожидаемый адрес, не новый отказ и не ослабление проверки outer. `inherit:carrier-nested-approved` сохранена с allow; исправление консультанта v3 здесь не применялось. PR clean уже зелён на OBJECT благодаря пустой combined-дельте; это не доказательство реализации наследования.

## Граница и рефлексия

Не проверены: owner-правка консультанта v3 и production с ней, исторический живой replay/клон main, смежные батареи 207/210/217/218/083/087/229 с owner-правкой, сетевой pr_prepare, paid critic, pre_critic/freeze/done черновика. Для интегратора после owner-правки требуется тот же --repo с ожидаемым rc 0; этот результат здесь не заявляется.

Наблюдение процесса для main-журнала, без ручного А-номера в wip: сужение домена делает прежние отрицательные адреса внутреннего алгоритма тривиально отказными. Счётчик «клетка зелёная» этого не выявляет; поимённая перепривязка к уже существующим carrier-аналогам и живой --stabs сохраняют различимость без расширения предмета. Недостаток закрыт этой пачкой. Журнал роли в main из wip не правится.

Коммиты по логике: (i) 3288d921f — эталон, шесть флагов, связи и census; (ii) черновик и этот лист. Author==committer architect; push не выполняется.
