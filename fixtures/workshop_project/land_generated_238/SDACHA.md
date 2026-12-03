# СДАЧА 238 — LAND-GENERATED, независимое ПОСЛЕ ремонта К-10

B = bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh. Основание: verdicts/adversary/contracts-238-impl-v1.md, Adv238a, OBJECT 463d101469b838f643ce3a1e5fa795524dc5a549, FAIL (К-10 author-env и абзац санкций; К-08 ENV — контроль, не production-блок); входная копия вердикта: /tmp/dev-harness-verify/adv238a-verdict.md. Независимое ПОСЛЕ Architect238e измерено на 0cf4e459208765a51354629445370a60608f7ce6 (ремонт Implementer238e). Эта сдача меняет только лист; frozen-контракт, production, CI, probe.py и source.json не меняются. Шов — настоящий CLI land_agent; --repo не имеет модельного fallback. Модель/мутации разворачиваются только в собственных Git-мирах на pinned-base d389b6eab445941c432e753652a4fac67b48fbe8; Git, lib_zones и генератор настоящие.

Ожидания HEAD/индекса/tracked-байтов, identity, канонической генерации и сообщения сохранены в памяти до execute. Identity читается независимо через git show --format=%an|%ae|%cn|%ce. Тело читается через git cat-file commit как байты, без strip/нормализации: ровно subject, TRACE и (при наличии) отдельный третий абзац санкций, с единственным завершающим LF. Контрпример конформен: обычный корректный веточный tip с generated-конфликтом; ENV меняет только окружение вызова двери, не подготовку коммитов/генерацию/оракул. Допустимая identity-развязка — либо обе identity оркестратора и успешный ленд, либо именованный отказ с прежним HEAD/индексом/деревом и сохранённой веткой; отказ после уже созданного чужого merge не засчитывается.

Для ПОСЛЕ TMPDIR — .a238e-scratch внутри собственной копии; встроенный scratch suite .a238d-scratch создаётся и удаляется самим probe.py, каждый Git-мир удаляется TemporaryDirectory. VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck — настоящий v0.11.0. Для долгих ворот SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400. Все измерения последовательные, время — /usr/bin/time, rc — фактический код команды. История красного ДО сохранена ниже; исполняемая дверь Repo теперь требует rc 0.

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

Измерено независимо Architect238e на 0cf4e459208765a51354629445370a60608f7ce6, без повторного использования результатов автора реализации:

| Команда | rc | Секунды | Наблюдение |
| --- | --- | --- | --- |
| B --repo . | 0 | 10.21 | КЛЕТКИ 20 КРАСНЫХ 0 |
| B --model | 0 | 13.63 | КЛЕТКИ 20 КРАСНЫХ 0 |
| B --stabs | 0 | 48.29 | МУТАЦИИ 12 ЖИВЫХ 0; оба WEAK_ORACLE подтверждены; прежние контроли и NEIGHBORS зелёные |
| B --catalog | 0 | 0.07 | КЛЕТКИ 20 МУТАЦИИ 12 СВЯЗИ 16 |
| B --sintaksis | 0 | 0.16 | ast.parse, bash -n, настоящий shellcheck |
| python3 -B fixtures/workshop_project/land_generated_238/context.py | 0 | 0.96 | ИСТОЧНИКИ 128 ДЕКЛАРАЦИИ 73 |
| bash fixtures/land_agent/red_knopka_github_069.sh | 0 | 0.88 | красных предъявлено 2 из 2, зелёных контролей 1 из 1 |
| bash fixtures/land_agent/red_push_net_avtopusha.sh | 0 | 1.42 | ленд локален, origin/main не сдвинут |
| bash scripts/verify_antiplacebo.sh . --scope land_agent | 0 | 18.22 | барьеров 1, фикстур 9, предъявлено красным 9; scoped, не общая приёмка |

У двух соседей жёсткие шаблоны mktemp /tmp/red069-knopka.XXXXXX и /tmp/red022-land.XXXXXX перенесены внутрь TMPDIR узкой PATH-обёрткой mktemp; прочие вызовы передаются /usr/bin/mktemp неизменными. Git, генератор и дверь не подменены. Обёртка и счётчик привязок — временные, удаляются вместе со scratch.

| Клетка | ДО на 463d10146 с усиленным judge Architect238d | ПОСЛЕ на 0cf4e4592 |
| --- | --- | --- |
| generated-sanctions | красна: resolution-paragraph, subject rc 0, санкции склеены со следом | зелена, subject rc 0: cat-file тело точно равно subject / TRACE / санкции, разделённым пустыми строками; оба identity-поля оркестратора |
| author-env | красна: merge-identity, subject rc 0, чужой author | зелена, subject rc 0: author и committer, оба имени/email оркестратора; LANDED и каноническая генерация |
| committer-env | красна: head-rollback/index-tree-rollback/index-rollback/worktree-rollback, subject rc 1 после изменения HEAD | зелена, subject rc 0: обе identity оркестратора, правильные родители и LANDED, ветка удалена |
| env-path-generated | зелена, subject rc 0 | зелена, subject rc 0: ENV не меняет допуск ci.yml |
| env-path-mixed | зелена, subject rc 1 | зелена, subject rc 1: прежний именованный merge-отказ, HEAD/индекс/tracked-дерево восстановлены, MERGE_HEAD отсутствует, ветка сохранена |
| env-trace-generated | зелена, subject rc 0 | зелена, subject rc 0: ENV не меняет точные байты TRACE |

Счёт до/после: Adv238a измерил 15 клеток / 7 мутаций / 11 привязок; усиление Architect238d на 6e2f80b4a — 20 / 12 / 16; перед production-ремонтом --repo имел 20 клеток / 3 красных, --model 20/0 и --stabs 12/0. Независимое ПОСЛЕ — те же 20 / 12 / 16, production 0 красных, модель 0 красных, 0 живых мутаций. Отдельная мера: AST исходников git show для 463d10146, 6e2f80b4a и HEAD, множество уникальных пар (mutant, case), дало соответственно 7/11, 12/16, 12/16; согласуется с catalog, не является повтором его суммирования.

ОСТАТОК К-08/ENV: env-path-generated/env-path-mixed/env-trace-generated были зелёными на production ДО и остались зелёными ПОСЛЕ; это контроли, не исправленные production-дефекты. Адресные env-list и env-trace красны только на модельных мутантах: первый различён разрешённым generated-входом, второй точными байтами абзаца; mixed при env-list остаётся честным отказным соседом, не красной привязкой. Прогон не доказывает отсутствие всех возможных ENV-зависимостей, эквивалентных иных реализаций списка или произвольного восстановления static-оболочки. НЕ ЗАЩИЩАЕТ также от вредоносного генератора/хука, полномочной правки main, новых generated-путей, сбоев origin/GitHub, kill -9, конкуренции и legacy post-merge frozen-отказа: границы frozen 238 не меняются, ловцы — штатные PR-CI/зоны/предметный review и эксплуатация. context.py --live, дата-коммита, сетевые/полные repo-wide батареи этим вызовом не измерялись.

Завершающие двери ПОСЛЕ, последовательно с указанными TMPDIR/shellcheck и бюджетами, без повторов:

| Команда | rc | Секунды | Наблюдение |
| --- | --- | --- | --- |
| bash scripts/check_sdacha.sh . contracts/238-land-generated.md --run | 0 | 103.08 | СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0); Repo исполнен с ожидаемым rc 0 |
| bash scripts/pre_critic.sh --repo . contracts/238-land-generated.md | 0 | 90.64 | КРИТИК: дверь зелёная |

Новых красных клеток production, живых мутаций или неизмеренных обязательных команд задания нет. Эти двери судят форму и исполнимость листа, не заменяют независимый adversary/reviewer.

## Двери

- Syntax · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --sintaksis · 0 · 0
- Catalog · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --catalog · 0 · 0
- Model · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --model · 0 · 0
- Mutations · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --stabs · 0 · 0
- Repo · bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --repo . · 0 · 0
- Context · fixtures/workshop_project/land_generated_238/context.py · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/238-land-generated.md · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/238-land-generated.md · 0 · 0
- Provodka · bash scripts/check_provodka.sh . contracts/238-land-generated.md · 0 · 0
- Source · bash scripts/check_project_sources.sh --repo . --contract contracts/238-land-generated.md --stage done · 0 · 0
- Precritic · bash scripts/pre_critic.sh --repo . contracts/238-land-generated.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: исполняемые двери листа и 17 классов, штатная грамматика check_sdacha; Repo требует измеренный rc 0 после ремонта · - · -
- К-02 · чисто · вход: задания Architect238d/Architect238e и Adv238a, frozen 238/1; ровно identity/абзац и ENV-контроль, без датного запрета · - · -
- К-03 · чисто · вход: CONTROLS clean-merge/identity/sanctions/frozen на каждом мутанте, ordinary-сообщение и legacy frozen не меняются · - · -
- К-04 · чисто · вход: только fixtures/workshop_project/land_generated_238/; production/контракт/CI/снимок не изменяются · - · -
- К-05 · чисто · вход: независимые B --repo/--model/--stabs/--catalog/--sintaksis и Context rc 0; измеренное ДО отделено от измеренного ПОСЛЕ · - · -
- К-06 · чисто · вход: MISSING_SHELLCHECK/MODEL_ANCHOR_CHANGED/SUBJECT_UNAVAILABLE дают rc 2; инструментальный отказ не засчитывается subject-краснотой · - · -
- К-07 · чисто · вход: честная модель на pinned-base и реальный production через отдельные sources, без fallback; настоящие Git/генератор/lib_zones · - · -
- К-08 · чисто · вход: LINKS и NEIGHBORS; --stabs проверяет каждый различающий вход, прежние контроли и честных соседей; ENV-list/trace ловятся мутантами, остаточная граница названа в ПОСЛЕ · - · -
- К-09 · чисто · вход: все исходные клетки сохранены; author/committer ENV раздельно, санкции с отдельным абзацем и без санкций, list/trace ENV отдельно · - · -
- К-10 · чисто · вход: обе находки Adv238a воспроизведены ДО, после ремонта generated-sanctions/author-env/committer-env зелёные; judge судит оба имени/email и точные байты тела · - · -
- К-11 · чисто · вход: before/tree_before/index_before/files_before/expected_ci/expected_paragraphs до execute, ENV применяется только при вызове субъекта · - · -
- К-12 · чисто · вход: настоящий git cat-file/show/plumbing, gen_ci_steps --check, ast.parse/bash -n/shellcheck; самописного разбора формата нет · - · -
- К-13 · н/п · credentials/секреты/сетевой протокол не предмет; Git-миры без внешнего origin · - · -
- К-14 · чисто · вход: CONTROLS и NEIGHBORS на мутациях, equivalent-registry; слабый оракул принимает два адресных дефекта при красном точном · - · -
- К-15 · чисто · вход: Catalog 20/12/16, независимый AST-счёт уникальных пар 11/16/16 на Adv238a/Architect238d/HEAD; Context 128/73, без обновления снимка · - · -
- К-16 · чисто · вход: рисковый класс безопасности main; область frozen 238 сохранена, временные миры локальны и удаляются · - · -
- К-17 · н/п · station Git без объявленной модели 188, новых продуктовых writers/scope_id нет · - · -

## Рефлексия

Кандидат для main-журнала, без номера/правки общего файла в wip: проверка наличия санкций и только первой строки второго абзаца ложно подтверждала точный абзац; проверка лишь committer не подтверждает identity-пару. Цена — два production-блока Adv238a и этот исправительный круг. Класс — конструкция оракула. Закрыто точными байтами cat-file, обоими identity-полями и отдельным доказательством, что слабые предикаты принимают адресные мутанты. NABLIUDENIA_ARCHITECT.md вне зоны, перенос записи — оркестратором в main.

Наблюдение Architect238e для оркестратора, без новой записи в main-журнале из wip: зелёные ENV-контроли нельзя выдавать за production-красноту ДО или за устранённый дефект; измеренный эффект здесь — различение двух модельных ENV-мутаций при сохранении честных соседей. Класс — трактовка доказательства, цена — отдельное разведение остатка К-08 и двух блоков К-10 в листе. Закрыто поклеточной таблицей ДО/ПОСЛЕ и явной границей выше; новых открытых процессных дефектов этим вызовом не установлено.
