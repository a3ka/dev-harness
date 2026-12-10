# Контракт 187а — двери и скрипты архитектуры в процессе станции

КЛАСС ЗАДАЧИ: кодовый.
КЛАСС РИСКА: обычный — меняются двери процесса, не права/роли БД, авторизация, деньги, ПД/health-данные и согласия или юридически значимые действия.
КОНТЕКСТ: docs/owner/2026-11-10-plan-i-pravila-arhitektury.md §Восстановлено из решений 2026-11-08…10, пункты 1–9; /home/harness/consultant/spec11/ARCH-IN-WORKFLOW-SPEC.md §4–§8 (источник проектирования, не runtime-зависимость); NABLIUDENIA.md Н-442. 187а — только механические двери. Роли и подача находок — отдельный предмет 188 «187б: роли по архитектуре».

## Существующее

- Frozen 170 уже требует `scripts/make_task.sh --arch-component` и brief из **локального** `R/architecture/`; зелёная батарея `fixtures/workshop_project/arch_component_170/red_arch_component_170.sh` обязана пережить cutover. `STRUCTURE.md` приходит из contextPack 095 и остаётся. После 167 локальная копия архитектуры бэкенда удаляется: переход к закреплённому коммиту lock требует адресного v+1 170 с разрешением владельца. До него не выдавать несовместимый cutover 187а за done. Ранее поддержанные роли с brief с правилами/без сохраняются.
- 095/103/161a уже проводят `make_task`, project contextPack, `--repo` и разделение проектных/инструментальных задач. 996 разрешает профильные `workflowPaths`; признак backend — эффективный `repoId=Complior-back`, не наличие `.harness` (также есть у mob). В backend `architecture.lock.json` закрепляет точный коммит отдельного `CompliorOS-architecture`; читать модель из verify-pin клона, не из HEAD и не из локальной `architecture/`. `STRUCTURE.md` остаётся; `docs/ARCHITECTURE.md` исключается из backend contextPack. Миграция проектного профиля — предпосылка, не скрытая правка проекта.
- `scripts/freeze_contract.sh`, `scripts/pre_critic.sh`, `scripts/done_contract.sh` уже ведут frozen/critic/done, но не связывают область с компонентами модели, результат `check --base`, check-run `arch` на финальном SHA и строку вердикта. 167 проекта держит движок, `bindings.json`, pin и CI: харнесс не запускает движок в done. 186 ведёт хранителя. 188 отдельно проводит нормы ролей, включая автора строки задания и вызов хранителя.
- CI харнесса исполняет `registry/ci-steps.tsv` через `run_ci_lane.sh`; `gen_ci_steps.sh --check` сравнивает сгенерированные lane/shard-блоки с реестром и резолвит bash-путь, но не требует конкретную команду 187. `check_provodka.sh` проверяет существование и упоминание basename объявленного guard в registry/workflow/hook, не точные аргументы или строку приёмки. Прецеденты: 184 объявляет guard самой батареи; 182 и 185 объявляют функциональную дверь, не отдельную батарею; 186 проводит роли без guard. Замороженный 083/1 объявляет guard батареи, а registry и CI-шаги — пересечение с существующими frozen (083/1, 114 и перечисленные ниже), не новая зона architect.
- Арбитраж 1 по 170 (`verdicts/arbitration/170-granica-obeshchanij.md`, resolved, выход А) распределил ремонт шва: 187 v3 — требование двери, 170 v2 — вход задания; сильные инварианты 170 (полный 40-hex SHA — единственный источник brief; применимый lock без локального каталога не даёт пак без брифа) — ТРЕБУЕМОЕ поведение двери 187а. Действующая дверь обслуживает символьный/сокращённый pin (`cat-file -e '<pin>^{commit}'` разрешает `HEAD`, `git archive` берёт дерево головы) и применимость компонента судит только по каталогу `architecture/` (`elif [ -d … ]`).
- v4: `registry/owner-overrides.tsv` и `scripts/lib_owner.sh` (228/177) уже задают буквальное сравнение и срок, но их закрытые ключи обслуживают исторические исключения коммит/путь/актор; они не описывают L3, digest снимка и редакцию контракта. Новый ключ сломал бы frozen 228 и потребовал бы нового писателя. Переиспользуется канал самостоятельной строки `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:` в теле коммита (как в `check_charter.sh`), с публикацией через защищённый main проекта; нового журнала и писателя нет. Читатель — прежний `check_architecture_contract.sh`, ожидаемый предмет передаёт `make_task.sh`.
- v4: семья `workflow_probe.py` уже строит продукт, модель и bare origin с собственными `.git`; новые клетки используют эти миры и настоящие commit/push, без подмены Git. Карта актуальных владельцев пересечений — `context.json`, механический census — `context.py`, закреплённые frozen-блобы — `source.json`.

## Позиция автора после вызова 2/2

СОГЛАСЕН с единственным блоком `verdicts/critic/contracts-187-v1.md`: прямой CI-вызов `check_architecture_contract.sh` не доказывает выполнение батареи. Guard в ПРОВОДКЕ — bash-обёртка батареи, дверь `check_architecture_contract.sh` — отдельный guard и отдельный шаг. До freeze явный rc-гейт `--wiring .` сверяет **два независимых** точных `step`-вызова в реальном `registry/ci-steps.tsv`; `gen_ci_steps.sh --check` сверяет generated workflow с registry. Ролевой поток остаётся 188.

## Позиция автора v3 (адресный v+1 от frozen/contracts/187/2)

Арбитраж 1 по 170 (выход А; слово владельца на адресный v+1 запрошено и вынесено консультантом, №36, вариант А — АРХИТЕКТУРА) назначил носителем шва этот контракт: обязательства 1–3 арбитража — инварианты двери 187а. v3 — НЕ амнистия дефекта v2 и НЕ новый предмет: замороженные обязательства «точный коммит», «не из HEAD», «отсутствие локальной `architecture/` не отменяет закреплённый brief» восстанавливаются в двери, а не переформулируются. Одно место истины на вход: 187 — требование двери (`scripts/make_task.sh`, `scripts/check_architecture_contract.sh`, implementer 187а), 170 v2 — вход задания и его батарея (`symbolic_pin`, `lock_without_dir`, `empty_lock_required`); клетки 187 совпадают с этой моделью отказа по именам `ARCH_PIN`/`ARCH_COMPONENT_NET` и не дублируют входы 170. 54 клетки/56 стабов батареи 187 сохраняются зелёными; расширение v3 — 61 клетка/63 стаба.


## v+1 — v4: свидетельство владельца для L3

Основание: R-0830, V-0391 (09.12.2026), адресный v+1 после frozen/contracts/187/3. Обещание — L3 проходит дверь только с опубликованным решением на точный предмет и редакцию; наблюдение — rc, пак `make_task`, эффект frozen-тега. Затронут только безусловный `ARCH_OWNER`; L1/L2, грамматика строки, pin, членство, ВСЕ зоны, схемы операций, check/CI/reviewer и остальные frozen-обязательства сохраняются. Допуск L3 не заменяет проверку явно записанных предпосылок контракта существующими дверями. Издатель публикует решение только после их закрытия.

Форма решения — самостоятельная строка тела коммита проекта, достижимого по first-parent истории опубликованного защищённого `refs/remotes/origin/main`:

```text
РАЗРЕШИЛ-ВЛАДЕЛЕЦ: АРХИТЕКТУРА-L3 <R-NNNN/V-NNNN> <repoId/subjectId> <contractSha256> <modelCommit> <snapshotDigest> <components> <allow|revoke>
```

Это ровно семь непустых ASCII-полей, разделённых одним пробелом после буквального префикса; строка целиком, без кавычек, отступа, CR, повторения или хвоста. Алфавиты: decision — `R-[0-9]{4}/V-[0-9]{4}`; repoId — `[A-Za-z0-9_][A-Za-z0-9._-]*`; subjectId — `[0-9]{3}`; sha256/digest — `[0-9a-f]{64}`, commit — `[0-9a-f]{40}`; components — прежняя грамматика непустого списка ID без дублей в том же порядке, что `АРХИТЕКТУРА: L3 <id,…>`; status — `allow|revoke`. Байты данных не служат разделителями. Кто и когда записал — фактические `%an`, `%ae`, `%aI` коммита-носителя; это атрибуция, не доказательство личности владельца.

Контракт и выданное задание несут ровно одну самостоятельную строку `АРХИТЕКТУРА-РЕШЕНИЕ: R-NNNN/V-NNNN`. Идентификатор совпадает буквально. repoId берётся из эффективного профиля проекта, subjectId — из аргумента `--contract` для `make_task` (также совпадает с `SUBJECT=NNN` задания), из имени выбранного контракта для остальных дверей. Задание не может само сменить предмет решения. Каноническое написание поля предмета решения одно — `<repoId>/<subjectId>` профиля и номера контракта (пример `Complior-back/106`); строка `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:` в теле коммита-носителя контракта — отдельный канал check_charter с путём контракта и редакцией, издатель между написаниями не выбирает. contractSha256 — SHA-256 ПОЛНЫХ байтов выбранного HEAD-блоба профильного контракта; для freeze судится HEAD-блоб, не будущая версия. Решение публикуется отдельным последующим коммитом, поэтому циклической зависимости hash/носитель нет. `modelCommit` и `snapshotDigest` буквально равны `.commit` и `.snapshotDigest` применимого lock, components — строке проверяемого текста. Нормализации, regex/glob из данных, поиска подстроки и встроенного разрешения Complior-back/106 нет.

Читатель фиксирует commit `origin/main` до чтения; рабочее дерево, локальная ветка, теги и непушенный коммит решением не являются. Выбирается самый новый first-parent коммит с записью для пары decision+repoId/subjectId. В нём должна быть ровно одна конформная запись этой пары: дубли/хвост/лишнее поле не дают fallback к старому allow. Только полное буквальное совпадение всех полей при `allow` допускает L3. Нет опубликованной записи/refs, неверная грамматика, поддельный относительно опубликованного решения ID, чужой предмет, компоненты, прежний контракт/модель/снимок, `revoke` — `ARCH_OWNER`, rc 1, до выдачи пака/создания frozen-тега. Синтаксически верная выдумка, опубликованная доверенным издателем, лежит в названной ниже границе, а не считается механически доказанным словом владельца.

Срок — до опубликованного отзыва либо изменения любой связанной редакции/компонентов; расходуемого одноразового токена нет: pre_critic/freeze и повторный make_task проверяют ОДНО решение без записи состояния. Отзыв — новый коммит с теми же decision и предметом и status `revoke`; новое разрешение — новое явно опубликованное решение. Недоступность источника не зелень. Проверка не делает fetch и не проверяет branch protection по сети: обновление доверенного origin/main — обязанность существующего маршрута станции.

Пример ФОРМАТА, не разрешение в коде/реестре: decision `R-0830/V-0391`, subject `Complior-back/106`, modelCommit `49ee040e4e148983e9a446a4c3110e2ac38389a6`, snapshotDigest `b4b8418f2959f75b9c1b26065b991a39e719f00f4c71646fb6465c4d7ce69dd9` (утверждённый снимок №21, основание R-0807/R-0808); contractSha256 и components берутся из точной утверждённой редакции, не сочиняются этим примером.

НЕ ЗАЩИЩАЕТ: клиентскую отправку и runtime admission свидетельство НЕ разрешает; они вне предмета. Компрометация origin/main, ложь издателя о слове владельца, закрытии предпосылок или защищённости remote — cognitive-only, ловцы reviewer и владелец.

## Предмет, вход и порядок

Только кодовый предмет проекта `repoId=Complior-back` в профильных `workflowPaths.contracts` получает требования 187а. Харнесс, mob, документальные задачи и контракты модулей отдельного репозитория архитектуры не получают новый отказ. Отсутствие локальной `R/architecture/` после 167 НЕ переводит backend в legacy. Профиль читается существующим резолвером; компонент определяет закреплённая версия модели. Если pin не разрешается — именованный отказ до заморозки, не brief из HEAD.

`scripts/make_task.sh` для backend кодового задания требует самостоятельную строку `АРХИТЕКТУРА: L1|L2|L3 <id,…>`; ID `[A-Za-z0-9_][A-Za-z0-9._-]*`, список непустой без дублей и прозы. Пустая/отсутствующая строка — `ARCH_LINE_MISSING`; L3 — отказ до решения владельца. Для каждого продуктового пути `ЗОНА implementer:` задания вызывается `node tooling/checks/cli.js locate --path <путь>` закреплённой модели; неразмещённый путь — `PATH_WITHOUT_COMPONENT`, размещённый в ином компоненте — `ARCH_ZONE`. Сверяются ВСЕ объявленные пути и компоненты, не только первый. Кто пишет строку задания — норма 188; 187а судит её наличие и смысл на входе двери.

`make_task --arch-component` доставляет brief `--compact` из **точного** SHA `architecture.lock.json`: `--with-rules` для architect/critic/arbiter, без него для implementer/adversary/reviewer. Две версии модели (local и lock) в одном пакете не смешиваются; `STRUCTURE.md` присутствует, устаревший `docs/ARCHITECTURE.md` в backend пакете отсутствует. Отсутствие локального `architecture/` не мешает закреплённому brief.


Грамматика pin (v3, обязательство 1 арбитража 170-1): значение `.commit` `architecture.lock.json` — полный 40-hex SHA в канонической форме git (строчные `[0-9a-f]{40}`). Символьный (`HEAD`, имя ветки) и сокращённый pin НЕ принимаются: разрешимость git (`cat-file -e '<pin>^{commit}'`) не заменяет грамматику, «сначала разрешить HEAD в SHA» не является выполнением неизменного lock — после перемещения HEAD клона источником остаётся тот же полный SHA. Неконформный либо неразрешимый pin — именованный отказ `ARCH_PIN` (неконформный: «закреплённый pin не полный 40-hex SHA: <pin>»; неразрешимый: «коммит <pin> не разрешается в клоне модели»), rc 1, пустой stdout, `brief` не вызывается. Судится после строки «АРХИТЕКТУРА:» и до зон (порядок `arch187_line` → `arch187_model_prepare` → `arch187_zones`), ДО вопроса о флаге — безфлаговой вызов с неконформным pin отказывает `ARCH_PIN`, не `ARCH_COMPONENT_NET`.

Применимость требования компонента (v3, обязательство 2 арбитража 170-1): для кодового `--kind task` требование `--arch-component` применимо при локальном каталоге `architecture/` (старое требование frozen 170/1, любой проект — сохраняется, не сужается одним backend) ИЛИ при применимом lock (режим 187а: эффективный `repoId=Complior-back` и файл `architecture.lock.json`), в том числе БЕЗ локальной копии `architecture/`. Кодовый предмет без флага в применимом состоянии — отказ `ARCH_COMPONENT_NET` (rc 1, пустой stdout, пак не выдаётся), не успешный пак без брифа. Требование флага и источник pinned-brief — РАЗНЫЕ предикаты: источник по-прежнему определяется режимом 187а; документальный предмет гейта не получает. Правила ролей, список компонент через запятую (`ARCH_COMPONENT_ID` до первого вызова брифа), сохранность карты/manifest и общий бюджет 40000 — без изменений (обязательство 3).

`scripts/pre_critic.sh --repo R` через `scripts/check_architecture_contract.sh` запускает `check --base` закреплённой модели против утверждённого снимка: rc 0 продолжает при прочих зелёных ногах, rc 1 — `ARCH_CHECK`, rc 2/`NOT_EVALUATED` — `ARCH_NOT_EVALUATED`, никогда зелёный результат. Точное сообщение об отказе доступно судье; решение критика о содержательной архитектуре — норма 188.

`scripts/freeze_contract.sh` проверяет HEAD-блоб применимого backend-контракта: самостоятельная строка `АРХИТЕКТУРА:` по той же грамматике, для каждого продуктового пути `ЗОНА implementer:` — `locate --path`, компонент в списке строки и путь внутри `implementationPathHint` этого компонента (граница компонента, не строковый prefix). Неразмещённый путь — `PATH_WITHOUT_COMPONENT`, чужой — `ARCH_ZONE`. Требуемая операция имеет схемы входа/выхода и не DRAFT, иначе `ARCH_DRAFT`. Отказ не создаёт frozen-тег и не меняет реестр.

`scripts/done_contract.sh` по финальному SHA продуктового main читает успешный check-run `arch` CI проекта по ЭТОМУ SHA: чужой SHA, отсутствующий, красный, skipped или `NOT_EVALUATED` → `ARCH_CI`; движок в done не запускается. Вердикт reviewer на OBJECT содержит самостоятельную непустую строку `СВЕРКА-АРХИТЕКТУРЫ:`; без неё `ARCH_REVIEW`. Отказ не создаёт done-тег. Содержательная сверка reviewer — предмет 188, 187а проверяет только свидетельство на двери.

ИСТОЧНИК: `путь@sha256 §раздел` модели пока нельзя честно предъявить: `sourceCanon` не включает модель, `module.js` не несёт разделов. ОСТАТОЧНЫЙ РИСК (cognitive-only): человек неверно интерпретирует поле модели; ловец — critic и reviewer предмета 188 по exact pin и diff, не ложная ссылка на `module.js`.

## Приёмочный критерий

- Дано автономные Git-миры продукта/модели, закреплённый A при отличном HEAD B; когда `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --model`, затем `--stabs`, затем `--catalog`; тогда каждый rc 0, честные контроли зелены, живых стабов нет; привязки различающих входов — код батареи, не замороженный список клеток. Валидный контрпример расходится на конформном входе при инвариантности к значениям.
- Дано production до v4; когда тот же скрипт `--repo .`; тогда rc 1, красны только новые предъявления допуска L3/сохранения проверок после допуска; после реализации rc 0. Отсутствие решения, чужой предмет/редакция/компоненты, неопубликованная запись (в том числе валидная запись только на боковой ветке за пределами first-parent линии либо недоступность самих published refs), поддельный ID, подстрока/лишнее поле/отзыв дают `ARCH_OWNER` rc 1 без пака и frozen-тега; точное опубликованное allow — rc 0 при остальных зелёных ногах; повтор того же решения и эквивалентное обрамление тела коммита остаются зелёными.
- Дано L1/L2 либо harness/mob/документальный предмет; когда публичные двери батареи судят их; тогда прежние rc, отсутствие нового требования решения. Дано L3 с честным решением и немаппленным/чужим путём либо дублем ID; тогда rc 1 `PATH_WITHOUT_COMPONENT`/`ARCH_ZONE`/`ARCH_LINE_MISSING` соответственно, без выдачи пака/тега.
- Дано backend без/с пустой строкой архитектуры; когда `make_task`/freeze; тогда rc 1 `ARCH_LINE_MISSING`. Дано честный backend; тогда pinned brief из A, не B, `STRUCTURE.md` есть, `docs/ARCHITECTURE.md` нет, `--with-rules` ровно для architect/critic/arbiter; отсутствие локальной architecture/ не отменяет brief. Входы и npm-граница frozen 170 сохраняются.
- Дано символьный/сокращённый/неразрешимый pin; когда `make_task` с флагом либо без; тогда rc 1 `ARCH_PIN` с полным диагностируемым значением, пустой stdout, brief не вызывается; pin судится до `ARCH_COMPONENT_NET`. Дано полный разрешимый pin, применимый lock без локального каталога либо локальный каталог без lock и нет флага; тогда rc 1 `ARCH_COMPONENT_NET`, пак не создан. Прежняя грамматика pin и область 170 не сужаются.
- Дано DRAFT/неполные схемы операции; когда freeze; тогда `ARCH_DRAFT` rc 1 без тега; честный контракт rc 0. Дано check rc 1 либо 2/NOT_EVALUATED; когда pre_critic; тогда прежний `ARCH_CHECK`/`ARCH_NOT_EVALUATED`; при честном rc 0 модели и остальных зелёных ногах дверь rc 0.
- Дано отсутствующий/чужой/красный/skipped check-run arch либо свидетельство reviewer; когда done; тогда прежние отказы/предупреждения и правило финального SHA*/эффекта done-тега сохраняются, как в существующей батарее и замороженных уточнениях ARCH_CI.
- Дано: frozen 170 до санкции v+1; когда `bash fixtures/workshop_project/arch_component_170/red_arch_component_170.sh --model` и `--repo .`; тогда rc 0 на текущей версии. Cutover источника brief происходит только после согласованного v+1 170, без изменения остальных обязанностей 170.
- Дано: исправленный черновик; когда `bash scripts/pre_critic.sh contracts/187-arhitektura-v-processe.md`, затем `bash scripts/check_precision_gate.sh . contracts/187-arhitektura-v-processe.md`, затем `bash scripts/check_ceilings.sh .`; тогда каждый rc 0. До freeze после подключения CI orchestrator: `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --wiring .` и `bash scripts/gen_ci_steps.sh --check` и `bash scripts/check_provodka.sh . contracts/187-arhitektura-v-processe.md` → каждый rc 0; точный `step` в registry исполняет `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo .`, другой `step` отдельно вызывает `bash scripts/check_architecture_contract.sh --repo . contracts/187-arhitektura-v-processe.md`. Если первый step отсутствует, запускает Python вместо bash или пропускает `--repo .`, rc 1 `CI_BATTERY_187_MISSING_OR_NOT_EXACT`; если нет второго, rc 1 `CI_DIRECT_ARCH_187_MISSING`. Парный точный toy-реестр → rc 0.
- Правило формы; команды `bash scripts/check_spec_ready.sh . contracts/187-arhitektura-v-processe.md`, `bash scripts/check_provodka.sh --grammar . contracts/187-arhitektura-v-processe.md`, `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --sintaksis`, `python3 fixtures/workshop_project/architecture_process_187/context.py` — каждая rc 0. `context.py` проверяет закреплённый census, не подменяет поведенческий оракул живыми refs.
- Правило проводки; `--wiring .`, `bash scripts/gen_ci_steps.sh --check`, `bash scripts/check_provodka.sh . contracts/187-arhitektura-v-processe.md` — каждая rc 0 после интеграции orchestrator. Батарея и прямой guard остаются двумя независимыми точными step в прежней CI-проводке; подмена/потеря первого — `CI_BATTERY_187_MISSING_OR_NOT_EXACT`, второго — `CI_DIRECT_ARCH_187_MISSING`. Новых CI-файлов/секретов нет.
ПОТРЕБИТЕЛЬ fixtures/check_check_contract_ready/: bash fixtures/check_check_contract_ready/doc_048/probe_zhivoy_vyzov_048.sh
ПОТРЕБИТЕЛЬ fixtures/drill_contract_change/: bash scripts/verify_antiplacebo.sh --scope drill_contract_change
ПОТРЕБИТЕЛЬ scripts/spawn_agent.sh: bash scripts/verify_antiplacebo.sh --scope spawn_agent
ПОТРЕБИТЕЛЬ scripts/check_spec_ready.sh: bash scripts/check_spec_ready.sh . contracts/187-arhitektura-v-processe.md
замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv

## Модель угроз

ЗАЩИЩАЕТ:
- От заморозки вне объявленных компонентов и DRAFT, от ложного зелёного rc 2 модели.
- От done по зелёному чужого SHA или без свидетельства reviewer.
- От подмены CI-батареи прямым вызовом двери защищает `--wiring` по реальным `step`-строкам registry, с независимым `gen_ci_steps.sh --check` по generated workflow.
- От брифа по символьному/сокращённому pin (двигающемуся вместе с HEAD клона модели) и от успешного пака кодового предмета без обязательного компонента при применимом lock или локальном каталоге `architecture/`.
НЕ ЗАЩИЩАЕТ:
- Вход задания 170 (свои источники, npm-граница вне режима 187а, порядок списка компонент) — зона 170 v2; совпадение имён отказов `ARCH_PIN`/`ARCH_COMPONENT_NET` — общая модель шва, не двойной канон.
- От ложной модели/сознательного обхода project CI; движок и суд проекта владеют этим свойством.
- От человеческой ссылки на модель как `ИСТОЧНИК:` до совместимой поддержки sourceCanon.

ПРЕДПОСЫЛКИ:
- setting Проектный CI предоставляет check-run `arch` на точном backend SHA и закреплённый clone из `architecture.lock.json`; секреты/variables/environments не вводятся предметом 187а.
- setting Проектный профиль исключает `docs/ARCHITECTURE.md` из backend contextPack; отдельная проектная миграция и v+1 170 согласуются до done.

## Зоны и проводка

ЗОНА architect: contracts/187-arhitektura-v-processe.md fixtures/workshop_project/architecture_process_187/
ЗОНА implementer: scripts/make_task.sh scripts/freeze_contract.sh scripts/pre_critic.sh scripts/done_contract.sh scripts/check_architecture_contract.sh
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только новый шаг 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только замер 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только сгенерированный шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только шаг 187; чужие шаги сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только строка 187; чужие строки сохранены.
ПЕРЕСЕЧЕНИЕ architect: contracts/187-arhitektura-v-processe.md — 993 только собственный новый контракт 187; чужой текст не меняется.
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_process_187/ — 054 только новая семья 187; чужие fixture не меняются.
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_process_187/ — 055 только новая семья 187; чужие fixture не меняются.

ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_process_187/ — 105 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_process_187/ — 201 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/architecture_process_187/ — 226 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_architecture_contract.sh — 203 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_architecture_contract.sh — 226 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 038 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 094 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 168 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 181 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 184 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 201 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 223 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 224 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 226 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 231 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 236 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 992 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 996 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 013 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 027 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 036 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 038 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 043 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 060 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 078 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 084 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 122 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 154 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 193 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 226 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 229 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 992 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/freeze_contract.sh — 996 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 095 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 103 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 136 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 161 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 166 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 168 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 169 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 170 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 184 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 203 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 226 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 229 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 234 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 235 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/make_task.sh — 996 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 072 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 094 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 095 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 103 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 122 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 158 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 171 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 184 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 191 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 193 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 996 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только адресная дельта 187/4; остальные обязательства сохранены.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только адресная дельта 187/4; остальные обязательства сохранены.

ПРОВОДКА:
- guard=fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh
- guard=scripts/check_architecture_contract.sh
ПРОВОДКА-ЭНФОРСМЕНТ: двери судят byte-структуру строки, путь/компонент, check-rc, pin и check-run; содержательную архитектурную оценку получают от отдельного предмета 188.
СДАЧА: fixtures/workshop_project/architecture_process_187/sdacha_187.md

## Незаполненные требования:
нет
