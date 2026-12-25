FAIL
OBJECT=6e779dfb0e12fe25724c19937348845d6100ab64
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=271; фаза=реализация (замороженный 271/1); роль=adversary; вызов=3; сессия=Adv271c; модель-план=openai-codex/gpt-6.1-terra (по models_actual --bind, см. «МОДЕЛЬНЫЙ СЛЕД»); модель-факт=запуск под сессией Adv271h (агент anthropic/claude-sonnet-5-5 по заголовку среды); привязка Adv271c ↔ строка models_actual расходится с фактом, расхождение не скрыто; SHA=6e779dfb0e12fe25724c19937348845d6100ab64; предыдущий=Adv271b FAIL К-01/К-02; исключение=повтор по доказанному дефекту (246)

# Вердикт adversary 271, вызов 3 (SCOPED на дельте v3). FAIL

Закрыто ли исправление Adv271b? Да, по обоим предметам, но на соседних входах защита пробита:
исполнение чужой команды Git-конфигурации через **submodule** (К-02) и отсутствие отката на
стадии записи lock при **не-OSError** (К-01). Ещё три дефекта И1/И2/И6 (К-03…К-05) — ниже.

Среда: pwd=/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t680c42a9a/m
(`git switch -C wip/271/adversary 6e779dfb0…`, `pre_judge.sh setup` → JUDGE_SCRATCH=<pwd>/tmp/j). Всё в одноразовых
мирах `$PWD/tmp/j/w_*`, маркеры `MARK_*` — безвредные `touch`. Push/сеть/owner-identity не использовались.
Авторы коммитов 3f029cfe8..OBJECT: architect/implementer/orchestrator, author==committer во всех трёх.

## Сырые rc (регресс по одному, nice -n 10, TMPDIR=$PWD/tmp/j, PYTHONDONTWRITEBYTECODE=1)
- `B --repo .` → `CELLS 76 FAILURES 0` rc0; `--repo . --case revision-only` → GREEN rc0 (субъект rc1, byteEqual=false)
- `B --model` → `CELLS 76 FAILURES 0` rc0; `B --stabs` → `STABS 18 ZHIVYH 0` rc0; `--catalog` → `CELLS 76 STABS 18` rc0; `--sintaksis` → `SYNTAX_VALIDATED` rc0
- `check_context.sh` rc0 (`FROZEN_SOURCES 158 INTERSECTIONS 380 PINNED_TAGS 466`); `--future-refs` rc0 (`FUTURE_REFS_UNCHANGED`)
- `parsing_hygiene.sh --repo .` rc0 (4/4 классов), `--model` rc0
- `gen_ci_steps.sh --check` rc0; `verify_ci_parity.sh` rc0; `check_ci_weights.sh` rc0 («веса по замеру: 187 ключей»); `check_provodka.sh . contracts/271-pin-pr-podgotovka.md` rc0
- Шаг `check:pin-pr-271-family-selftest` вызывает: gen_ci_steps --check, `bash -n scripts/prepare_pin_pr_271.sh`, shellcheck 0.11.0 (curl), B --repo/--model/--stabs/--catalog/--sintaksis, check_context.sh, parsing_hygiene --repo — как в контракте. Чужие CI-строки: в `ci.yml` изменены только строки `keys:` матриц (добавлен ключ 271); production без push/merge/gh/сети (grep).
- Батарея на этом OBJECT зелёная, но НЕ ловит ни один из К-01…К-05 (см. «Честность батареи»).

## К-01 (БЛОКИРУЮЩИЙ; И3, И1 «ни одного изменения до завершения проверок», откат на каждой стадии): отказ записи lock НЕ из `OSError` оставляет ветку, HEAD и усечённый lock
Класс: пропущенная стадия отката (production). Предсуществующий код, но в дельте добавлена общая страховка `except Exception → PIN_INFRA rc2`, которая превращает пробой в «аккуратный» rc2 и скрывает его.
Механизм: `prepare()` делает `git switch -c`, затем `lock_path.write_text(json.dumps(prepared, ensure_ascii=False…))` внутри `try … except OSError`. Валидный по стандартной грамматике JSON одинокий суррогат (`"\ud800"`) в неизвестном поле lock (И3: неизвестные поля сохраняются) даёт `UnicodeEncodeError` (ValueError, не OSError) при `write_text`: файл уже усечён `open('w')`, откат не вызывается, исключение уходит в `main()` → `PIN_INFRA` rc2.
Воспроизведение (`tmp/adv271c_world.py` + `tmp/adv271c_rollback.py`, мир: arch с approved/candidate/ pkg/a.json, продукт с lock, где `"extension":{"note":"\ud800"}`, SHA — newer):
```
bash scripts/prepare_pin_pr_271.sh prepare ARCH NEWER PRODUCT --branch pin/x --work-item COMPLIOR-271
→ rc 2; stdout пуст; stderr: PIN_INFRA: 'utf-8' codec can't encode character '\ud800' in position 444: surrogates not allowed
эффект: HEAD=refs/heads/pin/x; branches=[refs/heads/main, refs/heads/pin/x]; wc -c architecture.lock.json = 0; git status: " M architecture.lock.json"
```
То же с суррогатом в ИМЕНИ неизвестного поля (`"\udc00":1`): rc2, ветка `pin/x` создана, lock 0 байт. Ожидаемо: любой отказ после первой записи возвращает HEAD/ветку/lock к исходному (как для `chmod 444`, клетка `prepare-write-failure-rollback` зелёная — но она единственная и бьёт только `OSError`).
Адресная правка: сериализовать и закодировать lock в байты ДО `switch -c` (суррогат → PIN_INPUT rc1 без эффекта), запись — атомарная (temp + rename) и `except Exception` (не только OSError) → rollback + восстановление исходных байт lock; клетка на не-OSError стадии.
Мутации M7 (нет rollback) и M8 (не удалять ветку) красны только `prepare-write-failure-rollback` — клетка для неOSError-пути отсутствует.

## К-02 (БЛОКИРУЮЩИЙ; И1/И3, исполнение команды из Git-конфигурации продукта): clean-фильтр из конфигурации ПОДМОДУЛЯ исполняется во время `git status` проверки чистоты
Класс: неполнота перечня каналов (production). `filter_names(root)` перечисляет `filter.*` только конфигурации корня продукта; `git status` запускает дочерний `git status` в каждом инициализированном submodule с его СОБСТВЕННОЙ конфигурацией (`.git/modules/<n>/config`), `-c`-опции родителя на фильтры подмодуля не распространяются (hooks/fsmonitor распространяются — проверено, нейтрализованы).
Воспроизведение (`tmp/adv271c_channels.py s1`): продукт `product` + submodule `sub` (протокол file разрешён только в сборке мира); в `sub/.gitattributes` `f.txt filter=evil`; `git -C product/sub config filter.evil.clean 'touch <мир>/MARK_sub_clean; cat'`; `touch sub/f.txt` (сдвиг mtime).
```
CONTROL: plain `git -C product status --porcelain` → MARK_sub_clean создан (фильтр рабочий)
markers BEFORE prepare: []
bash scripts/prepare_pin_pr_271.sh prepare ARCH NEWER PRODUCT --branch pin/x --work-item COMPLIOR-271 → rc 0
MARKERS ['MARK_sub_clean']
```
(маркер ставит именно наш вызов; `effect()` моего скрипта после правки не запускает `status`).
Остальные каналы по чек-листу НЕ пробиты (контроль «plain git → маркер» + производство → без маркера): `.git/config`, `include.path`, `includeIf gitdir/hasconfig/onbranch`, `core.attributesFile`, `.git/info/attributes`, `.gitattributes` в подкаталоге, имена драйверов `a=b`, `a=b=c`, пробелы, регистр, юникод `üñí`, `"q"`, `back\slash`, `hash#semi;x`, `-dash`, имя 300 символов, 500 и 3000 драйверов, `core.fsmonitor`, `core.hooksPath`, submodule-hooks (post-checkout/reference-transaction/post-index-change) и submodule-fsmonitor, `diff.external`/`textconv`/`diff.*.command`/`merge.*.driver`/pager/editor/sshCommand/askPass/credential.helper/alias.status/alias.switch (в status/switch не достигаются), GIT_CONFIG_COUNT/KEY_n/VALUE_n/PARAMETERS в окружении вызывающего (маркеров нет; мутант «оба слоя снятия» тоже без маркера — перечисление и так обезвреживает).
Адресная правка: перечислить и обезвредить фильтры каждого инициализированного submodule (рекурсивно) либо не заходить в подмодули при проверке чистоты (`--ignore-submodules=all` + явная проверка gitlink’ов без запуска дочернего git), клетка «фильтр в конфигурации submodule».

## К-03 (ЛОЖНЫЙ ОТКАЗ; И1 «dirty — PIN_DIRTY», п.3 задания): чистый продукт с рабочим безвредным фильтром даёт ложный PIN_DIRTY
Класс: следствие обезвреживания (ложный отказ, безопасная сторона). Мир `tmp/adv271c_channels.py s4`: `filter.eol.clean=sed 's/\r$//'`, `filter.eol.smudge=sed 's/$/\r/'`, `untouched.txt filter=eol`, рабочий файл `caller\r\n` записан ДО `git add` (индекс/blob — `caller\n`).
```
CONTROL plain git status --porcelain → '' ; после touch (сдвиг mtime) plain git status → ''   (продукт чист)
bash scripts/prepare_pin_pr_271.sh prepare … → rc 1, stderr PIN_DIRTY, эффекта нет
```
`filter.x.clean=cat` (тождественный) ложного dirty НЕ даёт. Ложный clean при обезвреженном фильтре не найден (скрытое фильтром изменение показывается как M → PIN_DIRTY).
Замечание: обход требует решения архитектора (сравнение содержимого без фильтров ≠ семантика продукта); дефект засчитан по формулировке п.3 задания, а не как нарушение безопасности.

## К-04 (И6: PIN_INFRA rc2 маскирует валидный вход)
Класс: рекурсия Python вместо входного отказа. (а) валидный JSON `approved.json` с вложенностью уже на 900 уровнях (точный порог не выяснялся): `canonical_text` рекурсивен (генератор + вызов на уровень) → `PIN_INFRA: maximum recursion depth exceeded` rc2 (мир `tmp/adv271c_inputs.py`: `{"snapshot":34,"model":[[…]]}` глубины 900, 995, 1500, 5000 → rc2 во всех; настоящий `canonical.cjs` обрабатывает глубину 1000). Дифференциал: `'['*1000+']'*1000` node rc0 (байты `[[…]]`), Python `EXC RecursionError`. (б) lone-суррогат в ключе `files` (`"pkg/\ud800"`) → rc2 `PIN_INFRA: 'utf-8' codec can't encode…` (эффекта нет) вместо `PIN_PATH`/`PIN_INPUT`.
Ожидаемо по заданию п.1: именованный отказ rc1 (`PIN_INPUT`), не PIN_INFRA. Правка: ловить `RecursionError` и `UnicodeEncodeError` в `parse_json`/`canonical_text`/`safe_path` → `PIN_INPUT`/`PIN_PATH`, либо итеративный канон.

## К-05 (И2: `snapshot.snapshot` проверяется нестрого)
`if snapshot.get('snapshot') is not None and snapshot['snapshot'] != number` — в Python `True == 1`. Мир: `approved.json={"snapshot":true,"model":{}}`, `manifest.snapshotNumber=1`, digest корректный → `prepare` rc0, ветка создана (ожидалось PIN_APPROVAL: «snapshot.snapshot совпадает с номером»). Правка: сравнивать с проверкой `type(x) is not bool` (и int/float-совпадением по значению). Влияние малое (официальная дверь отклонит), но это ослабление И2.

## К-01 задания Adv271b (длинные цифровые ключи/числа) — ЗАКРЫТ
Дифференциальный прогон `tmp/adv271c_diff.py`: Python-канон (`parse_json(doubles=True)` + `canonical_text`) против настоящего `fixtures/workshop_project/pin_pr_271/canonical.cjs --bytes`, байт-в-байт: 1847 документов (числа `1e308 1e309 -1e309 1+5000 нулей -777…(5000) 1e999999999999 1e-999999999999 -0 -0.0 0e0 5e-324 2e-324 1e-324 2^53±1 2^64 1.7976931348623157e308/…59e308 0.1 1e21 1e-7 1.0 …`, ключи-индексы `0 00 -0 4294967294 4294967295 4294967296 42949672940 9999…(5000) 1000…(4999) 0111…(4999) ١٢٣ １２ ` и т.д., юникод/суррогаты/`\u2028 \u2029 \u007f \u0000 \u001f __proto__`, вложенность, пустые структуры, 1500 случайных документов с mixed keys). Расхождений по значениям нет; различий два, оба не в числах/ключах: BOM (`\ufeff{}`: node rc1, Python принимает — `json.loads(bytes)` снимает BOM/UTF-16; совет, официальный verify отвергнет) и К-04(а). Ключ 4301/5000 цифр — `prepare-key-4301/5000` зелёные; `js_array_index` до `int()` проверяет форму. Дубликаты/NaN/Infinity/невалидный JSON — `PIN_INPUT` rc1 (клетки зелёные).

## Честность батареи (мутации по одной в одноразовой копии `tmp/j/mut`, `B --repo .`)
- М1 (`int()` без bound длины): красные `prepare-key-4301`, `prepare-key-5000`; М1b (+без проверки ведущего 0): +`prepare-index-boundaries`.
- М3 (нет перечисления фильтров): 7 красных (`prepare-filter-*`); М13 (`status` не FILTER_CAPABLE): те же 7; М4 (нет `required=false`): `prepare-filter-process/required/failure`; М10 (нет `process=`): `prepare-filter-process`.
- М6 (нет `core.hooksPath`): `prepare-post-checkout`, `-post-checkout-failure`, `-hooks-path`, `-reference-transaction`; М9b (нет `core.fsmonitor=false` в `git()`): `prepare-fsmonitor` красная (первый вариант М9 попал в `filter_names`, не в `git()` — перезапущен).
- М7 (нет rollback) и М8 (не удалять ветку): красна одна `prepare-write-failure-rollback`.
- Выжили (прогон `FAILURES 0`): М2 (убрать bound `bounded_int`) — эквивалентный мутант, `int()` бросает `ValueError`, перехватывается → `PIN_INPUT`; М5/М5b/М5c (оставить `GIT_CONFIG_COUNT` в `.sh`, в lib, в обоих) — эквивалентны: инъекция фильтра через `GIT_CONFIG_COUNT/KEY/VALUE` без снятия не даёт маркера, перечисление `git config` видит и обезвреживает имя; М11 (нет `smudge=`) и М14 (`switch` не FILTER_CAPABLE) — эквивалентны (switch на тот же commit не раскладывает файлы), но клеток нет; М15 (нет `clean=` при заданном `process=`) эквивалентен (process приоритетнее); **М12 (пропуск имён драйверов с `=`): батарея зелёная, а мутант ИСПОЛНЯЕТ фильтр (мир `s3`, драйвер `a=b`: `MARK_n0` создан) — клетки на имена с `=` нет.** Тестовый пробел, production честен (остаток по testFinding=residual).
- Нет клеток для: submodule-фильтр (К-02), не-OSError после switch (К-01), глубокая вложенность (К-04), ложный dirty (К-03), `snapshot:true` (К-05).
- `--stabs`: 18 стабов, ЖИВЫХ 0 (CONTROL/NAMED_RED/HONEST_NEIGHBOR выводятся). Ожидания клеток независимы (`node canonical.cjs`, литералы) — не оспорено.

## Совет (вне блока, предсуществующее/остаток контракта)
- `status`-проверка чистоты уважает `update-index --assume-unchanged/--skip-worktree`: при скрытой правке `architecture.lock.json` (`USER LOCAL EDITS`) `prepare` rc0 и перезаписывает файл (мир `s5`, обе формы). Не ослабление дельты (так было в Impl271a), но пробел относительно «dirty tracked — PIN_DIRTY»; рекомендовано `git diff-index`/`ls-files -v`.
- Поле lock `1e999`/целое > 4300 цифр → `PIN_INPUT` вместо «сохранить структурно» (допустимо); `-0` в неизвестном поле пишется как `0`.
- BOM/UTF-16 вход принимается Python и отвергается node (см. дифференциал).
- Остатки контракта «НЕ ЗАЩИЩАЕТ» (компрометация Git/Node/PATH, ложное owner-одобрение): строк остатка с ловцом adversary нет; `ОСТАТОК: К-NN` не применим. Предсуществующее вне предмета (check_zones, 113, флаки) не исследовалось.

## Адресные правки (для implementer/architect)
1. К-01: сериализация lock до `switch -c`, `except Exception` вокруг записи, атомарная запись, клетка не-OSError.
2. К-02: фильтры подмодулей (рекурсивно) либо `--ignore-submodules=all` + gitlink-проверка; клетка.
3. К-03: решить (архитектор) — допустить работу с рабочим фильтром либо объявить ограничение «продукт без нетождественных фильтров» в контракте.
4. К-04: `RecursionError`/`UnicodeEncodeError` → `PIN_INPUT`/`PIN_PATH` (или итеративный канон).
5. К-05: строгая проверка типа `snapshot.snapshot`.
6. Батарея: клетки на `=`-имена драйверов, submodule-фильтр, не-OSError после switch, глубина, `snapshot:true`.

## МОДЕЛЬНЫЙ СЛЕД (`bash scripts/models_actual.sh --tsv --bind --session Adv271c`, сырой вывод, rc0)
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv271c	6e779dfb0e12fe25724c19937348845d6100ab64
adversary	openai-codex/gpt-6.1-terra	allowed	Adv271c	6e779dfb0e12fe25724c19937348845d6100ab64
```
Замечание: идентификатор моего агента — Adv271h, исполняющая модель по заголовку среды — anthropic/claude-sonnet-5-5; строка привязки сессии Adv271c показывает другую модель. Не подменено и не сглажено.
