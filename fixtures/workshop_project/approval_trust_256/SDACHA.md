# СДАЧА 256 — передача approval trust в дверь 187а

Шов: настоящий scripts/check_architecture_contract.sh --repo PRODUCT --model-only CONTRACT. Проверяется пропущенная передача trust, а не весь pre_critic чужого проекта. Субъект и resolver исторического BASE; минимальный CLI модели наблюдает argv/путь/JSON/rc, Git настоящий. Канон approval-channel.js побайтно из №24, собственный manifest/оригиналы/журнал/refs. approvals.js fixture — только JSON-loader, НЕ проверка полномочий. Семантика настоящих approvals/anchor/CLI отдельно измеряется --pinned на реальном №24; это не объявляется доказанным синтетикой.

## Двери

- Model · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --stabs · 0 · 0
- Repo-after · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . · 0 · 0
- Catalog · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --sintaksis · 0 · 0
- Census · fixtures/workshop_project/approval_trust_256/context.py · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/256-door-187a-approval-trust.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/256-door-187a-approval-trust.md · 0 · 0
- Threat · bash scripts/check_threat_model.sh . contracts/256-door-187a-approval-trust.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/256-door-187a-approval-trust.md · 0 · 0
- Provodka-done · bash scripts/check_provodka.sh . contracts/256-door-187a-approval-trust.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Chk235-local · fixtures/workshop_project/approval_trust_256/verify.py --check-235 · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py — последовательные двери, canonical syntax, precision, лист; pre_critic на commit проводит orchestrator · - · -
- К-02 · чисто · вход: task-256-architect.md, R-0990; §Существующее и pin source.json; настоящая станционная проба --pinned записывается evidence real-pin · - · -
- К-03 · чисто · вход: frozen 187/4 и 226 сохраняют смысл; 252 не меняется. Старый pin без channel остаётся с прежним ABI; новый с ошибкой channel не откатывается к нему · - · -
- К-04 · чисто · вход: context.json/py — закреплённый census зон, production только implementer, CI только orchestrator; chk235-local использует канон 235 на нашем дереве · - · -
- К-05 · чисто · вход: rc-команды контракта, этот лист и verify.py; Repo-after=0 соответствует этапу после реализации, историческая краснота приведена в §Воспроизведение · - · -
- К-06 · чисто · вход: tool-input/check-unavailable и source-* требуют rc2 ARCH_NOT_EVALUATED; GIT_WORLD/синтаксический сбой не поимка стаба; нет источника BASE → NOT_IMPLEMENTED · - · -
- К-07 · чисто · вход: полный --model на реальной двери/реальном channel, --pinned на реальном CLI №24, не подставная выдача PASS родителем · - · -
- К-08 · чисто · вход: build.LINKS, --stabs NAMED_RED/HONEST_NEIGHBOR; все пары выполняются раздельно, повтор честного контроля обязателен · - · -
- К-09 · чисто · вход: pin/HEAD/dirty worktree/ENV/clone-lock, legacy/channel-present и отказы manifest/hash/ancestry; абсолютная, ./-donor и -donor формы сравниваются в одном Git-мире для веток package-lock/node_modules/runtime manifest; --repo -product проверяется из родительского cwd; значение ровно `-` — modern/legacy ENV/lock и --repo, с OLDPWD-decoy и без OLDPWD, с самостоятельными dotted-соседями · - · -
- К-10 · чисто · вход: rc/первая именованная причина, реальный check argv/cwd/trust, отсутствие check после channel failure, полные before-снимки и исчезновение наблюдаемых временных путей; непокрытая потеря cleanup до check на source-hash явно сохранена в §Остатки с ловцами · - · -
- К-11 · чисто · вход: world строит expected trust/digest и fingerprint в памяти до субъекта; события — только результат, не перечитанный expected-файл субъекта · - · -
- К-12 · чисто · вход: настоящий побайтный approval-channel.js, git plumbing, JSON сравнение структурно; нового station-парсера trust нет; parsing_hygiene новый guard н/п · - · -
- К-13 · н/п · вход: offline синтетические данные, живых секретов/токенов нет; 10-МБ канал консультанта не копируется и не печатается · - · -
- К-14 · чисто · вход: честный сосед каждой мутации, renamed-values/legacy и exact pin при чужом HEAD остаются зелёными; empty-channel новый отказ только при требующем утверждения check · - · -
- К-15 · чисто · вход: --catalog считает живой каталог, verify.py --counts независимо разбирает AST и сопоставляет evidence; source.json генерируется из тех же CELLS/LINKS · - · -
- К-16 · чисто · вход: рисковый источник полномочий, доверенный lock/инструменты и человеческое решение явно вне свойства transport; model gate/reviewer названы ловцами · - · -
- К-17 · н/п · вход: станционный механизм, продуктовые операции/writers/isolationKeys не меняются; sourceCanon не объявлен · - · -

## Воспроизведение

`python3 -B fixtures/workshop_project/approval_trust_256/verify.py` последовательно исполнил все двери и check_sdacha --run, сохранил полные stdout/stderr/rc в evidence.json/evidence.txt после production-исправления implementer f18630ff3. Каждый шаг — `RC 0 EXPECTED 0`, итог — `AUTHOR_FAILURES []`. Каталог — `CELLS 51 STABS 19`; модель и production-after-implementation — `CELLS 51 FAILURES 0`, все 51 клетки GREEN, RED нет; стабы — `STABS 19 ZHIVYH 0`, каждый NAMED_RED True и HONEST_NEIGHBOR True. verify.py проверил полный GREEN-набор и пустой RED-набор production; независимая команда verify.py --counts сопоставляет AST-каталог с evidence.

До исправления Б1 на cd386e377 измерены `B --repo . --case relative-root` и `B --repo . --case relative-lock-clone`: каждый rc1, SUBJECT_RC 2, ARCH_NOT_EVALUATED, RELATIVE_PATH_EQUIVALENCE/RC/RESULT/CHECK_NOT_CALLED_ONCE. Полный `B --repo .`: rc1, `CELLS 20 FAILURES 2`, остальные клетки зелёные; оба legacy-соседа имеют SUBJECT_RC 0. Для воспроизведения новой фикстурой: создать системный scratch через `mktemp -d`, затем `git clone --no-hardlinks <абсолютный pwd текущей копии> <scratch>/before`, `git -C <scratch>/before checkout --detach cd386e377` и `bash <абсолютный pwd текущей копии>/fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo <scratch>/before --case relative-root` (ожидается rc1); соседняя команда отличается только `--case relative-lock-clone` (ожидается rc1). Новая фикстура берётся из текущей копии, production — из исторического clone; окружение — как выше. Полный verify.py и check_sdacha --run до исправления не запускались: ожидаемо красны из-за этой двери, целевой rc0 НЕ меняется. Относительный clone конформен: И1 сохраняет прежний смысл clone, прежний arch187_model_prepare передаёт его в git -C из cwd двери без требования абсолютного пути.

`python3 -B fixtures/workshop_project/approval_trust_256/context.py --refresh-catalog` обновляет только клетки/связи source.json из исполняемого каталога, не frozen-census, pin-карту или контракт. На этом шаге каталог и клетки не менялись; полный verify.py штатно пересобрал evidence.json/evidence.txt, включая production-after-implementation и sdacha.

Б1 adversary вызов 2 — историческое состояние ДО ремонта: production OBJECT 47ddaa6eead3161a871f85d18b7e007bd04d9d44 и architect 3ac64eca9 дают для каждой новой клетки dash-root/dash-lock-clone rc1, SUBJECT_RC 2, ARCH_NOT_EVALUATED вместо rc0; pinned — честный зелёный сосед. Полный каталог того этапа — `CELLS 22`, модель — `CELLS 22 FAILURES 0`, стабы — `STABS 12 ZHIVYH 0`. Для воспроизведения: создать системный scratch через `mktemp -d`, затем `git clone --no-hardlinks <абсолютный pwd текущей копии> <scratch>/before`, `git -C <scratch>/before checkout --detach 3ac64eca9` и `bash <абсолютный pwd текущей копии>/fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo <scratch>/before --case dash-root` (rc1, SUBJECT_RC 2); соседняя команда отличается только `--case dash-lock-clone` (rc1, SUBJECT_RC 2). Вместо 3ac64eca9 допустим исходный OBJECT 47ddaa6eead3161a871f85d18b7e007bd04d9d44; новая фикстура берётся из текущей копии, production — из исторического clone, окружение — как выше. verify.py не сохраняет отдельные ряды «до». Ремонт production 3ccfdcf24 (`cd -- "$root"`) закрывал эти две клетки; результат `CELLS 22 FAILURES 0` относится к каталогу того этапа, не к текущим 51 клетке.

Б1 adversary вызов 3 — историческое состояние ДО корневого ремонта: новые фикстуры 266c0b74a против production b75da96c3 дают `CELLS 41 FAILURES 10`; красны первые десять dependency-клеток §Дельта, остальные GREEN. Это прежний результат из задания, а не ожидание машинных строк текущего листа. Для воспроизведения текущей фикстурой: создать системный scratch через `mktemp -d`, выполнить `git clone --no-hardlinks <абсолютный pwd текущей копии> <scratch>/before`, `git -C <scratch>/before checkout --detach 266c0b74a`, затем `bash <абсолютный pwd текущей копии>/fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo <scratch>/before` (rc1, `CELLS 41 FAILURES 10`) либо ту же команду с каждой из первых десяти `--case` §Дельта (каждая rc1). На 266c0b74a production совпадает с b75da96c3; дополнительный коммит содержит только фикстуры. verify.py не фиксирует отдельное evidence «до»; evidence текущего дерева — только штатный результат полного прогона «после».

Исторический результат до первоначальной реализации: `B --repo .` на BASE e3dcd163d — rc1 CELLS 16 FAILURES 15, pinned без trust красен; verdicts/critic/contracts-256-v1.md, OBJECT b8c798398d5df504ac16b81e0d06a0005b3e6a66. Это не ожидание текущего дерева. Историческая настоящая проба --pinned №24 сохранена на том OBJECT; повтор — `verify.py --pinned <клон модели>` при наличии модели и зависимостей, обычный прогон внешнего checkout не требует.

Проверка внешнего `/tmp/dev-harness-verify/orch/chk235.py` жёстко читает Git основного /home/harness/dev-harness. В изолированной копии тот же канон zone_rows/overlaps 235 — через --check-235; точную внешнюю команду с HEAD::contracts/256-door-187a-approval-trust.md запускает orchestrator ПОСЛЕ доставки коммита.

## Дельта

- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-root-deps · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-lock-clone-deps · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-root-deps-mismatch · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-lock-clone-deps-mismatch · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-root-deps-lock-missing · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-lock-clone-deps-lock-missing · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-root-deps-no-modules · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-lock-clone-deps-no-modules · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case legacy-dash-root-deps · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case legacy-dash-lock-clone-deps · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case deps-absolute · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case deps-mismatch-absolute · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-root-runtime-no-lock · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-lock-clone-runtime-no-lock · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-root-runtime-empty · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-lock-clone-runtime-empty · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case dash-product · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case legacy-dash-root · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case legacy-dash-lock-clone · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --model · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --stabs · 0 · 0

Б1 adversary вызов 3: способ — клетка; прежняя пачка измерила `CELLS 41 STABS 16`, модель `CELLS 41 FAILURES 0`, стабы `STABS 16 ZHIVYH 0`. Утверждение той пачки о закрытии всего класса ведущего дефиса было неверным: значение ровно `-` не предъявлялось и в production b4eab663f трактовалось как OLDPWD. Ниже — 10 клеток этого значения (5 exact и 5 самостоятельных dotted-соседей) и 3 адресных стаба; они фиксируют остаток И1 и регрессию И2. Production исправлен implementer f18630ff3; frozen-контракт, клетки и стабы на этом шаге не меняются.

### Существующее и карта аргументов production b4eab663f

Карта относится к прежнему production b4eab663f и описывает поток пути к потребителям, а не доказательство корректности всех значений: исключение ровно `-` предъявлено новыми клетками ниже. Исходное значение остаётся в диагностике.

| Место | Путь и потребитель | Клетка / абсолютный сосед |
| --- | --- | --- |
| arch187_root | ENV ARCHITECTURE_ROOT либо clone из lock с прежним приоритетом; исходная строка не становится опцией команды | dash-root/dash-lock-clone, dependency/runtime/legacy-пары |
| arch187_abs_dir | `(CDPATH="" cd -- "$dir" && pwd -P)` с подавлением stderr: для операнда ровно `-` ошибочно выбирает OLDPWD, даже после `--` | прежние абсолютная, ./-donor, -donor формы; новый exact-minus каталог ниже |
| arch187_model_prepare | исходный root проверяется `[ -d ]`; root_abs получается до git cat-file/archive и ветки зависимостей | dash-root/dash-lock-clone и legacy-пары; каждая сравнивается с абсолютной формой |
| arch187_model_prepare, package-lock | `cmp -s --` получает абсолютные пути выгрузки и root_abs; диагностика сохраняет исходный root | обе *-deps, *-deps-mismatch, *-deps-lock-missing; deps-absolute/deps-mismatch-absolute |
| arch187_model_prepare, node_modules | `[ -d "$root_abs/node_modules" ]`, `cd --` абсолютного каталога, `ln -s --` абсолютных путей | обе *-deps-no-modules, *-deps и legacy-dash-*-deps; абсолютные соседи в тех же клетках |
| arch187_model_prepare, runtime manifest | package.json и jq читаются из абсолютного mktemp; при runtime без lock отказ до CLI | обе *-runtime-no-lock (SUBJECT_RC 2 ARCH_BRIEF_DEPS), *-runtime-empty (SUBJECT_RC 0) |
| arch187_trust_prepare | тот же resolver arch187_root/arch187_abs_dir перед приватным git init/fetch/update-ref; donor для fetch абсолютный, origin/main приватного мира равен pin | modern dash/relative-клетки; legacy без channel сохраняет старый ABI |
| arch187_trust_prepare / arch187_model_check | node/channel/CLI/trust/stderr получают только производные абсолютного mktemp | все modern клетки; source-* сохраняют собственные отказы; побайтный канон channel |
| CLI --repo | значение после --repo, включая -product, рано передаётся arch187_abs_dir; профиль, lock, контракт, зоны и git -C получают абсолютный repo | dash-product: буквальный --repo -product из родительского cwd и абсолютный вызов в том же мире |
| Прочие потребители repo/model | brief/snapshot/locate/L3 и библиотечные prepare/check_text/zones получают нормализованные корни; временные пути абсолютны | сохранение 187/226; seam --model-only не объявляет brief/locate/L3 проверенными этой семьёй |

### Ожидания и обманные стабы

В world каждый deps-вход коммитит совпадающий package-lock до pin; mismatch и удаление donor lock делаются после pin. node_modules создаётся до субъекта и отсутствует только у *-deps-no-modules. Исходные trust/digest заданы до запуска. observe фиксирует fingerprint, ожидаемые rc/причину/argv/trust до КАЖДОЙ формы и проверяет каждый запуск отдельно: абсолютный и dotted-соседи не засчитываются по успеху последнего. Все новые формы проверяют весь TMPDIR (`TMP_LEFT []`), отсутствие check после dependency-отказа и неизменность источников. При эквивалентности нормализуется только точное значение root в stderr; весь остальной stderr, stdout и rc должны совпасть. Поэтому mismatch/нет lock/нет modules не могут стать GREEN по одному общему ARCH_BRIEF_DEPS при `cmp: invalid option`.

Прежние связи build.LINKS сохраняются без изменения: `deps-cmp-without-option-end` → dash-root-deps, `deps-cmp-without-option-end-lock` → dash-lock-clone-deps; сосед обоих — deps-absolute. `deps-node-modules-without-option-end` → dash-root-deps/deps-absolute, `repo-without-option-end` → dash-product/deps-absolute, `trust-root-without-option-end` → dash-root/relative-root. Это адресные мутации reference model, а не снятие избыточной защиты production, где потребители получают абсолютные пути.

Честная эквивалентная запись каждому прежнему запрету: абсолютная и ./-donor формы того же donor, а для --repo — абсолютная форма того же -product. Reference model сохраняет cmp -s -- и cd --; для канонизации donor/repo добавлен суффикс `/.`, исключающий специальный операнд cd без специальной ветки по значению пути. Суффикс применяется после прежних мутаций, поэтому снятие -- по-прежнему различимо на -donor/-product. Нового формата/оракула канала и новых обязательств контракту не добавлено.

### Б1 reviewer вызов 3 — клетки значения ровно `-` и закрытие

Существующее: CELLS/world/observe/evaluate задают ожидания и before в памяти до субъекта; build.model строит субъект из неизменного исторического BASE; build.LINKS — единственная привязка адресных мутаций. Повторно используются тот же публичный --model-only, настоящий Git и канонический approval-channel, без проверки текста production.

Каталог добавляет пары (различающий вход / самостоятельный зелёный сосед):

| Вход | Зелёный сосед | Шов |
| --- | --- | --- |
| `minus-root` | `minus-root-dotted` | современный pin, ENV ARCHITECTURE_ROOT |
| `minus-lock-clone` | `minus-lock-clone-dotted` | современный pin, lock.clone, ENV удалён |
| `legacy-minus-root` | `legacy-minus-root-dotted` | прежний ABI без channel, ENV |
| `legacy-minus-lock-clone` | `legacy-minus-lock-clone-dotted` | прежний ABI без channel, lock.clone |
| `minus-product` | `minus-product-dotted` | --repo из родительского cwd настоящего продукта с именем `-` |

Каждая exact-клетка в одном Git-мире предъявляет абсолютный путь, `./-` и ЛИТЕРАЛЬНЫЙ `-`, сосед — только первые две эквивалентные формы. Каждый набор повторяется с отсутствующим OLDPWD и с OLDPWD на отдельный пустой oldpwd-decoy. Ожидание всех форм — rc0, ARCH_187A_OK, ровно один check с прежним/современным argv соответственно, неизменность источников и пустой TMPDIR. Ни одна форма не засчитывается по зелени соседней: observe судит каждый запуск отдельно и затем сравнивается полный rc/stdout/stderr без нормализации дефиса.

Для --repo отдельно вызывается абсолютный oldpwd-decoy: ожидается rc0 ARCH_187A_SKIP без check и без изменения источников/decoy. Это отрицательный контроль, отличающий обработку настоящего продукта от перехода по OLDPWD; ожидание SKIP фиксируется в памяти до первого вызова.

Машинные команды §Двери и прежней дельты не ослабляются: конечное требование Repo-after остаётся rc0, а краснота текущего шага записана ниже только как воспроизведение на названном OBJECT, не как новая постоянная дверь с ожидаемым rc1.

Измерено на неизменном production OBJECT ef56bf2d5: `CELLS 51 FAILURES 5`, rc1. RED только `minus-root`, `minus-lock-clone`, `legacy-minus-root`, `legacy-minus-lock-clone`, `minus-product`. Все прежние 41 клетки и все пять новых dotted-соседей GREEN. Четыре donor/legacy-клетки: literal `-` → SUBJECT_RC 2, ARCH_PIN, check не вызван; абсолютная/`./-` → rc0 и check. Для --repo literal `-`: без OLDPWD SUBJECT_RC 2, с decoy SUBJECT_RC 0, но RESULT/CHECK_NOT_CALLED_ONCE; абсолютная/`./-` остаются rc0 ARCH_187A_OK. Таким образом rc0 SKIP не засчитывается как успех.

После implementer f18630ff3 измерено штатным полным verify.py: `B --repo .` → rc0 `CELLS 51 FAILURES 0`, включая все 5 exact-клеток и 5 dotted-соседей; `B --model` → rc0 `CELLS 51 FAILURES 0`; `B --stabs` → rc0 `STABS 19 ZHIVYH 0`, у каждого NAMED_RED True и HONEST_NEIGHBOR True; `B --catalog` → rc0 `CELLS 51 STABS 19`; `B --sintaksis` → rc0; `context.py` → rc0 `FROZEN 231 SOURCES 142 INTERSECTIONS 338 MISSING 0 EXTRA 0`. Production-исправление — одна строка `case $dir in /*) ;; *) dir="./$dir" ;; esac` в arch187_abs_dir перед прежним `cd --`: префикс `./` у относительных путей исключает специальный операнд `-`, абсолютные пути не меняются.

Мутационная самопроверка проведена штатным --stabs: `minus-donor-oldpwd` → minus-root/minus-root-dotted, `minus-legacy-oldpwd` → legacy-minus-root/legacy-minus-root-dotted, `minus-repo-oldpwd` → minus-product/minus-product-dotted. Возврат cd/OLDPWD-семантики для donor, legacy и repo красит соответствующую exact-клетку, её dotted-сосед зелён. Мутант работает только в отдельной временной installation, честная модель на диске не меняется и отката tracked-файла не требует. Связи исполняются из build.LINKS, не из текста контракта.

Полный verify.py завершился rc0: context/catalog/sintaksis/model/stabs/production-after-implementation/spec/grammar/threat/precision/provodka-done/ceilings/chk235-local/sdacha — каждый `RC 0 EXPECTED 0`, итог `AUTHOR_FAILURES []`. Вложенный check_sdacha --run: `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=21)`, rc0; швы SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700. Отдельная проверка обновлённого листа — `bash scripts/check_sdacha.sh . contracts/256-door-187a-approval-trust.md --run` с теми же швами. Регрессии 187/226, --pinned, живой pre_critic и CI на этом шаге не проверяются; исторические результаты не выдаются за новый прогон.

## Остатки с ловцами

С1 reviewer: отсутствие файла после no-op prepareApprovalTrust в изменённом коде pin — вне модели угроз доверенного pin; ловцы reviewer/consultant. Новых клеток нет.

С2 reviewer: наследование GIT_DIR первыми git init/update-ref; достижимость входа не установлена, ловцы reviewer/consultant. Новых клеток нет.

К-10 adversary: мутация потери cleanup `ARCH187_MODEL_TMP=""` перед отказом channel переживает source-hash, поскольку до check временный путь не наблюдается этой клеткой. Усиление TMPDIR-проверки dash/exact-minus клеток этот остаток source-hash не закрывает; ловец architect.

С4 reviewer: CDPATH отдельной клеткой этой семьи не закреплён; ловец reviewer. С3 reviewer: прежние dash-root/dash-lock-clone покрывали -donor, но НЕ значение ровно `-`; оно теперь предъявлено exact-minus клетками §Дельта, production-ремонт implementer f18630ff3 даёт каждой GREEN.

С5 reviewer: сообщения dependency-отказа сохраняют root «как задан», не канонический. Клетки *-deps-mismatch, *-deps-lock-missing и *-deps-no-modules сравнивают полный stderr абсолютной/./-donor/-donor форм после замены именно заданного root на `<ROOT>` (probe.evaluate); это закрепляет эквивалентность текста с нормализацией значения пути. Отдельного предиката «диагностика содержит именно исходную форму» нет: пустой/унифицированный без пути текст может остаться зелёным при сохранении ARCH_BRIEF_DEPS. Остаток — точное представление пути в диагностике; ловец reviewer.

С6 reviewer: при отказе нормализации --repo присваивание до `||` теряет исходный аргумент, поэтому текст `корень проекта не найден:` может печатать пустое значение. Старое поведение, совет из verdicts/review/contracts-256-impl-v1-vyzov3.md; этим шагом не исправляется, ловец reviewer.

В5/С5 reviewer: отдельного предиката «stderr содержит исходный root» по-прежнему нет. Требование собственного rc/именованной причины сохранено, диагностика честного production проверялась reviewer; остаток точного представления пути не объявляется закрытым, ловец reviewer. Новые exact-minus клетки этого свойства не обещают.

## Наблюдение процесса

Кандидат в общий main-журнал без А-номера: задание правильно требует источник по pin, но штатный approval-channel читает protected origin/main, а approvals.js исторический anchor делает git show относительно архивного корня. Прямая команда channel в git archive не имеет Git-контекста, а вызов на donor выбирает более позднюю публикацию. Класс конструкции — смешение pinned-кода с mutable ref его данных. Закрыто одним приватным Git-контекстом для channel И check; красная клетка head-differs и реальная --pinned. Общий NABLIUDENIA_ARCHITECT.md в wip не меняется по правилу журнала, запись на main — за ведущей сессией.

Кандидат в общий main-журнал без А-номера: лист и генератор evidence сохраняли ожидание Repo-before=1 после реализации, хотя контракт уже задавал переход той же команды к rc0. Класс процедуры — ожидание этапа «до» осталось действующей дверью этапа «после». Закрыто Repo-after=0 и проверкой полного GREEN-набора/пустого RED-набора/итога в production-after-implementation; историческая краснота остаётся отдельным измеренным свидетельством, не ложным ожиданием текущего дерева.

Кандидат в общий main-журнал без А-номера: все пути донора были абсолютными, а TMPDIR=base совпадал по глубине с cwd продукта; относительная проба при таком размещении могла случайно пройти неправильный git -C fetch. Цена — один блок Б1 reviewer после зелёной семьи. Источник — verdicts/review/contracts-256-impl-v1-vyzov1.md и probe.evaluate. Класс конструкции — проверка инвариантности пути без различающего размещения. Закрыто TMPDIR=base/door-tmp/deep, одним Git-миром для абсолютного/относительного запусков и адресным стабом; запись в общий main-журнал остаётся за orchestrator.

Кандидат в общий main-журнал без А-номера: относительный путь с ведущим дефисом не был представлен после ремонта абсолютизации; cd без терминатора опций отказывает на конформном имени. Цена — блок Б1 adversary вызов 2, источник задания — verdicts/adversary/contracts-256-impl-v1-vyzov2.md. Класс конструкции — проверка инвариантности пути без различающего лексического значения. Закрыто парой ENV/lock-клеток и адресным стабом с честным относительным соседом; production исправлен 3ccfdcf24, evidence перегенерируется штатным полным verify.py. Общий main-журнал в wip не меняется.

Кандидат в общий main-журнал без А-номера: две адресные починки path-инвариантности оставляли неисполненную ветку зависимостей — лексическое значение `-donor` не пересекалось с package-lock/node_modules. Цена — повторный Б1 adversary вызов 3 после зелёной семьи. Источник — verdicts/adversary/contracts-256-impl-v1-vyzov3.md; класс конструкции — проверка одного потребителя пути вместо его потока по командам. Закрыто картой всех аргументов production, dependency/runtime/legacy ENV+clone матрицей, отдельной --repo -product клеткой и адресными cmp/cd стаба́ми. Общий main-журнал в wip не меняется.

Кандидат в общий main-журнал без А-номера: батарея принимала терминатор опций `--` за защиту от специального операнда builtin `cd -`. Цена — Б1 reviewer вызов 3 после зелёной семьи, источник — verdicts/review/contracts-256-impl-v1-vyzov3.md. Класс конструкции — смешение разбора опций и семантики операнда, а также отсутствие exact-значения в проверке эквивалентности. Закрыто отдельными modern/legacy ENV/lock и --repo клетками с OLDPWD-decoy/без OLDPWD, зелёными dotted-соседями и тремя адресными стабами; production f18630ff3 добавляет `./` перед относительным операндом в arch187_abs_dir, полный verify.py подтвердил GREEN каждой клетки. Общий main-журнал в wip не меняется.
