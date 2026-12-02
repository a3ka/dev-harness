# СДАЧА 238 — LAND-GENERATED, исправительный red-before Adv238a

B = bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh. Основание: verdicts/adversary/contracts-238-impl-v1.md, Adv238a, OBJECT 463d101469b838f643ce3a1e5fa795524dc5a549, FAIL (К-10 author-env и абзац санкций; К-08 ENV — контроль, не production-блок). Frozen-контракт, production, CI и source.json не меняются. Шов — настоящий CLI land_agent; --repo не имеет модельного fallback. Модель/мутации разворачиваются только в собственных Git-мирах на pinned-base d389b6eab445941c432e753652a4fac67b48fbe8; Git, lib_zones и генератор настоящие.

Ожидания HEAD/индекса/tracked-байтов, identity, канонической генерации и сообщения сохранены в памяти до execute. Identity читается независимо через git show --format=%an|%ae|%cn|%ce. Тело читается через git cat-file commit как байты, без strip/нормализации: ровно subject, TRACE и (при наличии) отдельный третий абзац санкций, с единственным завершающим LF. Контрпример конформен: обычный корректный веточный tip с generated-конфликтом; ENV меняет только окружение вызова двери, не подготовку коммитов/генерацию/оракул. Допустимая identity-развязка — либо обе identity оркестратора и успешный ленд, либо именованный отказ с прежним HEAD/индексом/деревом и сохранённой веткой; отказ после уже созданного чужого merge не засчитывается.

Scratch — .a238d-scratch внутри собственной копии, каждый Git-мир удаляется TemporaryDirectory; TMPDIR мира рядом с его main. VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck — настоящий v0.11.0. Для долгих ворот SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400. Дверь Repo ниже намеренно ожидает rc 1 до implementer, а не зелёный production.

## Измерения ДО

Собственная адресная репродукция на OBJECT (python3 -B .a238d-scratch/reproduce.py; временный драйвер удаляется после работы): rc 0 драйвера, 7.61 с. Author ENV: rc двери 0, LANDED, intruder|intruder@example.com|orchestrator|orchestrator@dev-harness.local. Committer ENV: rc двери 1, «ОТКАЗ: merge-коммит подписан intruder, ожидался orchestrator — identity оркестратора не применилась», но HEAD уже изменён, identity orchestrator|orchestrator@dev-harness.local|intruder|intruder@example.com. Это тот же класс identity, не новый предмет. Generated-sanctions: rc двери 0, два абзаца, second==TRACE False; прежний judge вернул []. Даты: GIT_AUTHOR_DATE=2001-02-03T04:05:06+00:00 и отдельно GIT_COMMITTER_DATE=2002-03-04T05:06:07+00:00 наследуются, обе двери rc 0; контракт обещает имена/email identity, но не время коммита — новый запрет дат не вводится.

Измеренные лёгкие формы: B --catalog — rc 0, КЛЕТКИ 20 МУТАЦИИ 12 СВЯЗИ 16, 0.04 с; B --sintaksis — rc 0, 0.12 с; python3 -B fixtures/workshop_project/land_generated_238/context.py — rc 0, ИСТОЧНИКИ 128 ДЕКЛАРАЦИИ 73, 0.81 с. Исходные клетки и мутации сохранены; добавлены 5 ENV-клеток и 5 мутаций, существующая generated-sanctions усилена, не заменена.

Полные формы запущены последовательно после 22:06Z по ограничению нагрузки. B --repo . — rc 1, КЛЕТКИ 20 КРАСНЫХ 3, 13.45 с: generated-sanctions (resolution-paragraph), author-env (merge-identity), committer-env (head-rollback/index-tree-rollback/index-rollback/worktree-rollback). ENV-контроли env-path-generated, env-path-mixed, env-trace-generated зелёные; у mixed subject rc 1 с прежним именованным отказом, у остальных subject rc 0. B --model — rc 0, КЛЕТКИ 20 КРАСНЫХ 0, 13.34 с. B --stabs — rc 0, МУТАЦИИ 12 ЖИВЫХ 0, 81.41 с; обе строки WEAK_ORACLE подтверждают принятие дефекта слабым оракулом и отказ точным. Повторные формы в том же последовательном измерении: Catalog rc 0, 20/12/16, 0.08 с; Syntax rc 0, 0.13 с; Context rc 0, 128/73, 1.19 с.

Первый check_sdacha --run — rc 1, 1.29 с: отказ грамматики строки Repo, заявленные поля 1 ≠ 0; исправлено на измеренные 1 · 1 (код ожидания и фактический код). Это дефект оформления листа, не дополнительная production-краснота.

После исправления оформления: bash scripts/check_sdacha.sh . contracts/238-land-generated.md --run — rc 0, «СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)», 146.97 с. bash scripts/pre_critic.sh --repo . contracts/238-land-generated.md — rc 0, «КРИТИК: дверь зелёная», 123.61 с. Обе команды с настоящим shellcheck и SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400, последовательно. Production остаётся красным в трёх названных клетках; зелень формы означает соответствие листу red-before, а не исправление предмета.

## Адресная дельта К-10 / К-08

Связи живут в LINKS/NEIGHBORS probe.py, не в frozen-контракте. author-env удаляет нейтрализацию author ENV у модельного субъекта, сохраняя post-check обоих имён: собственный вход ловит также неатомарный отказ. committer-only дополнительно убирает author post-check: чужой author принимается при честном committer. glued-sanctions убирает единственную пустую строку перед непустыми санкциями: красит существующую generated-sanctions. env-list меняет литеральное сравнение с ci.yml на ${LG_GENERATED_PATH:-.github/workflows/ci.yml}: env-path-generated обязан отличить отказ на разрешённом generated-входе. env-trace меняет TRACE на ${LG_GENERATED_TRACE:-TRACE}: env-trace-generated обязан отличить подмену байтов следа.

Для committer-only и glued-sanctions --stabs дополнительно требует rc субъекта 0 и ровно merge-identity либо resolution-paragraph в сильном judge; прежние слабые предикаты (только committer и первая строка второго абзаца) обязаны принять тот же результат. Поэтому краснота доказывает усиление оракула, а не случайный отказ инструмента. На каждом мутанте прежние clean-merge/identity/sanctions/frozen зелены. Честные соседи новых мутантов заданы NEIGHBORS: generated-only без враждебного ENV, нейтрализуемый committer-env, mixed-conflict при ENV-list, неизменный generated при другом ENV. Они обязаны остаться зелёными на соответствующем мутанте. env-path-mixed — контроль отказа, не фиктивная красная связь: при конфликте ci.yml И other.txt замена одного элемента списка на other.txt всё ещё обязана отказать.

## ПОСЛЕ

Не измерено (после implementer). Исправление production не заявляется. После реализации ожидаемый rc Repo переводится в 0 и измеряется интегратором заново, без смены frozen-инвариантов.

## Двери

- Syntax · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --sintaksis · 0 · 0
- Catalog · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --catalog · 0 · 0
- Model · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --model · 0 · 0
- Mutations · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --stabs · 0 · 0
- Repo · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --repo . · 1 · 1
- Context · fixtures/workshop_project/land_generated_238/context.py · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/238-land-generated.md · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/238-land-generated.md · 0 · 0
- Provodka · bash scripts/check_provodka.sh . contracts/238-land-generated.md · 0 · 0
- Source · bash scripts/check_project_sources.sh --repo . --contract contracts/238-land-generated.md --stage done · 0 · 0
- Precritic · bash scripts/pre_critic.sh --repo . contracts/238-land-generated.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: исполняемые двери листа и 17 классов, штатная грамматика check_sdacha; Repo ожидает красное до реализации · - · -
- К-02 · чисто · вход: задание Architect238d и Adv238a, frozen 238/1; ровно identity/абзац и ENV-контроль, без датного запрета · - · -
- К-03 · чисто · вход: CONTROLS clean-merge/identity/sanctions/frozen на каждом мутанте, ordinary-сообщение и legacy frozen не меняются · - · -
- К-04 · чисто · вход: только fixtures/workshop_project/land_generated_238/; production/контракт/CI/снимок не изменяются · - · -
- К-05 · чисто · вход: B --repo/--model/--stabs/--catalog/--sintaksis, Context; текущий red-before отделён от неизмеренного после · - · -
- К-06 · чисто · вход: MISSING_SHELLCHECK/MODEL_ANCHOR_CHANGED/SUBJECT_UNAVAILABLE дают rc 2; инструментальный отказ не засчитывается subject-краснотой · - · -
- К-07 · чисто · вход: честная модель на pinned-base и реальный production через отдельные sources, без fallback; настоящие Git/генератор/lib_zones · - · -
- К-08 · чисто · вход: LINKS и NEIGHBORS; --stabs проверяет каждый различающий вход, прежние контроли и честных соседей; ENV-list на generated и mixed · - · -
- К-09 · чисто · вход: все исходные клетки сохранены; author/committer ENV раздельно, санкции с отдельным абзацем и без санкций, list/trace ENV отдельно · - · -
- К-10 · чисто · вход: К-10 Adv238a воспроизведён; judge судит оба имени/email и точные байты тела, включая отказ с уже изменённым HEAD · - · -
- К-11 · чисто · вход: before/tree_before/index_before/files_before/expected_ci/expected_paragraphs до execute, ENV применяется только при вызове субъекта · - · -
- К-12 · чисто · вход: настоящий git cat-file/show/plumbing, gen_ci_steps --check, ast.parse/bash -n/shellcheck; самописного разбора формата нет · - · -
- К-13 · н/п · credentials/секреты/сетевой протокол не предмет; Git-миры без внешнего origin · - · -
- К-14 · чисто · вход: CONTROLS и NEIGHBORS на мутациях, equivalent-registry; слабый оракул принимает два адресных дефекта при красном точном · - · -
- К-15 · чисто · вход: Catalog 20/12/16, независимый AST-счёт LINKS; Context 128/73, без обновления снимка · - · -
- К-16 · чисто · вход: рисковый класс безопасности main; область frozen 238 сохранена, временные миры локальны и удаляются · - · -
- К-17 · н/п · station Git без объявленной модели 188, новых продуктовых writers/scope_id нет · - · -

## Рефлексия

Кандидат для main-журнала, без номера/правки общего файла в wip: проверка наличия санкций и только первой строки второго абзаца ложно подтверждала точный абзац; проверка лишь committer не подтверждает identity-пару. Цена — два production-блока Adv238a и этот исправительный круг. Класс — конструкция оракула. Закрыто точными байтами cat-file, обоими identity-полями и отдельным доказательством, что слабые предикаты принимают адресные мутанты. NABLIUDENIA_ARCHITECT.md вне зоны, перенос записи — оркестратором в main.
