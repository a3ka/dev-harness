FAIL
OBJECT=bfff47b157d04f0f25f64156f136c0450dccee93
СУД: repo=dev-harness; предмет=177; фаза=реализация (frozen/contracts/177/1); роль=reviewer; вызов=1 (полный); модель-план=назначение реестра роли reviewer (config/agent_models.json, tier audit); сессия=Reviewer177c; SHA=bfff47b157d04f0f25f64156f136c0450dccee93; предыдущий=verdicts/adversary/contracts-177-impl-v1-vyzov5.md (accept, Adv177e, OBJECT тот же); исключение=нет

## Среда

Своя копия `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/ted2cc0000/m`, ветка `wip/177/reviewer`, HEAD ровно OBJECT (`pre_judge.sh setup` rc 0). Воспроизведения — одноразовые SSH-клоны `ssh://git@github.com/a3ka/dev-harness.git` внутри копии: `.rev177-scratch/clone` (detached OBJECT) и `.rev177-scratch/clone-base` (detached 9ec1fa2a6), TMPDIR `.rev177-scratch/tmp`. `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck` выставлен явно в `--sintaksis` и в единственном прогоне листа сдачи. `check_sdacha --run` выполнен ОДИН раз. Регрессы 157/104/161/095/136 не гонялись. Scratch удалён после суда.

## Область

- `git log --no-merges --format='%h %an|%cn' 9ec1fa2a6..bfff47b15` — пять коммитов (57cd85e26, f00980372, d34930112, 6981f46a4, bfff47b15); у каждого author==committer и почта роли (implementer/architect/orchestrator), identity owner не используется.
- `git diff --name-only 9ec1fa2a6 bfff47b15` — ровно 9 файлов: `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv` (ЗОНА orchestrator); `fixtures/workshop_project/zony_proektnyj_reestr_177/{SDACHA.md,build.py,probe.py,source.json}` (ЗОНА architect, ПЕРЕСЕЧЕНИЯ 054/055 — только семья 177); `scripts/check_zones.sh`, `scripts/lib_owner.sh` (ЗОНА implementer). Всё ⊆ ЗОНЫ frozen 177/1; чужие фикстуры, контракт и вердикты не тронуты.
- Контракт не правился: `git diff frozen/contracts/177/1^{commit} bfff47b15 -- contracts/177-zones-proektnyj-reestr.md` → 0 строк.
- Дельта реестров: `ci-steps.tsv` +1 строка `check:zony-proektnyj-reestr-177-family-selftest` (вес 150; --repo/--model/--stabs/--catalog/--sintaksis с pinned shellcheck), `ci-zamery.tsv` +1 строка `150/147/0`; `ci.yml` — перегенерация лент генератором, единственный новый ключ — шаг 177 (попал в l2); `bash scripts/gen_ci_steps.sh --check` → rc 0. Подгонки проверок под код нет.
- Census потребителей: `cat scripts/consumers.d/*.tsv | wc -l` = 6 — как в замере контракта.

## Сырой вывод (команда → rc → секунды → хвост)

Все — в одноразовом клоне на OBJECT, если не названо иное.

| Команда | rc | с | Хвост |
|---|---:|---:|---|
| W --repo . | 0 | 9.76 | `KLETKI=41 KRASNYE=0` |
| W --model | 0 | 807.13 | `HONEST_CONTEXT_KEY KLETKI=41 KRASNYE=0` (41/0 также plain и HONEST_DOUBLE_JQ; 807 с — пик нагрузки станции, в прогоне листа та же дверь прошла за десятки секунд) |
| W --stabs | 0 | 42.52 | `STABS=24 ZHIVYH=0`, все 24 `POJMAN` адресные |
| W --catalog | 0 | <1 | `KLETKI=41 STABS=24 BINDINGS=24` |
| W --sintaksis (pinned shellcheck) | 0 | <1 | `SYNTAX rc=0` |
| check_spec_ready | 0 | <1 | `OK` |
| check_provodka --grammar | 0 | <1 | — |
| check_consumers | 0 | <1 | — |
| check_precision_gate | 0 | <1 | `OK` |
| reference.py --context | 0 | 62.28 | `FROZEN_CONTRACTS 216 INTERSECTIONS 68` |
| gen_ci_steps --check | 0 | <1 | — |
| SDACHA_OKRUG=1 pre_critic | 0 | 22.24 | `КРИТИК: дверь зелёная` |
| **check_sdacha --run (pinned shellcheck)** | **1** | **70.02** | **`ОТКАЗ: строка 17: фактический rc=0 ≠ заявленного 1: bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --repo .`** |
| red_owner_overrides_228 --repo . | 0 | 76.26 | `KLETKI=198 ZELENYE=198 KRASNYE=0` |
| red_check_zones_incr_207 --repo . | 0 | 80.49 | `KLETKI=50 ZELENYE=50 KRASNYE=0` |
| red_incr_pustoe_okno_217 --repo . | 0 | 14.99 | `KLETKI=41 ZELENYE=41 KRASNYE=0` |
| red_okno_frozen_v_pr_218 --repo . | 0 | 87.11 | `KLETKI=254 ZELENYE=254 KRASNYE=0` |
| W --repo . на базе 9ec1fa2a6 (clone-base) | 1 | 9.19 | `KLETKI=35 KRASNYE=15`, отказы именованные `RESULT_RC`/`RESULT_DIAG` |

Свои меры против заявленных: клетки 41 = мой независимый AST-подсчёт `cells()` (41, без повторов) и source.json census 41/24/24; стабы 24 = мой подсчёт `MUTATIONS` (24) и `--catalog` BINDINGS=24; ожидание задания «--repo . КЛЕТКИ=41 КРАСНЫЕ=0» и «--stabs 24/0 живых» подтверждено дословно. Красное-до/зелёное-после подтверждено на паре 9ec1fa2a6 → OBJECT.

## Блоки

**К-01 (лист сдачи, ЗОНА architect; reslop `.review/2026-12-04-01.md`).** `fixtures/workshop_project/zony_proektnyj_reestr_177/SDACHA.md:17` — «Красное production до исправления · bash …red_zony_proektnyj_reestr_177.sh --repo . · 1 · 1» — описывает дерево ДО ремонта 6981f46a4 (KRASNYE=2, ровно K1/K2). На OBJECT та же команда даёт rc 0, `KLETKI=41 KRASNYE=0` (мой прогон выше; согласен с зелёным CI PR #1632). Лист сдачи — дверь формы замороженного Приёмочного критерия: «bash scripts/check_sdacha.sh . contracts/177-zones-proektnyj-reestr.md --run … → каждый rc 0». Мой единственный прогон на OBJECT: `ОТКАЗ: строка 17: фактический rc=0 ≠ заявленного 1`, rc 1 (70.02 с, сравнение заявленного и фактического rc — `scripts/check_sdacha.sh:342`, от скорости станции не зависит). Нарушение обязательства контракта на достижимом состоянии OBJECT. Репро: одноразовый клон, `git checkout --detach bfff47b15`, затем `bash scripts/check_sdacha.sh . contracts/177-zones-proektnyj-reestr.md --run` → rc 1. Причина процессная: вторую итерацию листа (d34930112, клетки K1–K6) писали против красного production, ремонт 6981f46a4 лёг после, а актуализация строки двери (как это сделал f00980372 для первой итерации: «Репо после реализации · … · 0 · 0») не выполнена — implementer не мог править зону architect. Закрытие: актуализировать строку двери до факта (0·0, 41/0) и финальную запись последовательной двери — на доставленном дереве; перегенерации не требуется.

## Советы

- **С-1 (architect).** Таблица «Измерения» и «Граница» листа описывают дерево кандидата b96dd1145: W --repo . rc 1/KRASNYE=2, 228→153/153/0, 218→71/8/63 rc 1. На OBJECT мои прогоны: W --repo . rc 0 (41/0), 228→198/198/0, 218→254/254/0, 207→50/50/0, 217→41/41/0. Читающий лист владелец получает числа чужого дерева — обновить вместе с закрытием К-01.

## Остатки (НЕ ЗАЩИЩАЕТ, ловцы; контракт 192)

- ОСТАТОК: живой паритет агента только синтетикой (ловец reviewer по evidence) — **не укусил**: живая приёмка orchestrator до тега ядра 12 в этой пачке не заявлена выполненной (SDACHA «Граница и наблюдение процесса»); без evidence (HEAD установки/проекта, команды, rc, полные пары FAIL: до owner-строки ровно один FAIL по паре 0e98f2f3 × readiness-149, после — 0) done не открывать.
- ОСТАТОК: подделка Git/PATH/памяти процесса, осознанное присвоение чужого repoId при общем uid (ловцы profile 996, owner-процедура, adversary/reviewer) — **не укусил**: вне доверенной среды, заявленная граница контракта не менялась.
- ОСТАТОК: неверное содержание нового санкционированного решения (ловцы владелец и независимый суд) — **не укусил**: реестр 228 в этой пачке не пополнялся, carrier не ослаблен (сосед 228 зелёный своей мерой).
- ОСТАТОК: исторические станционные разрешения SHA без проектного профиля, импорт остальных дверей/skip-version в проекты (ловец — отдельный адресный предмет) — **не укусил**: клетки api-other-door/station-unchanged/api-sha-* зелёные, ключи станционной записи ограничены check_zones/process|mint в `owner_override_has`.
- ОСТАТОК адверсария (вызов 3, ловец architect): мутанты срока, `*`, `dir/*` — **не укусил**: закрыты клетками K4–K6 (api-until-future/api-scope-star/api-scope-directory); мой --stabs ловит все три адресно (`POJMAN dated-row-skipped`, `star-scope-skipped`, `directory-scope-skipped`).

## Карта классов (лист 177, моя мера)

- К-01 — блок — дверь листа «Красное production до исправления · rc 1» расходится с доставленным деревом (rc 0); check_sdacha --run rc 1 — см. блок К-01 вердикта.
- К-02 — чисто — инварианты frozen 177/1 соблюдены: opt-in init после ROOT (check_zones.sh:411), дом установки по физическому пути библиотеки, валидация обоих источников до ответа, привязка repoId по полному SHA, кеши на оба корня (мой прогон батареи 41/0).
- К-03 — чисто — прежние 35 клеток не ослаблены: дельта probe.py только добавляет клетки/мутанты и расширяет snapshot на linked-источник; historical_sha256 прежний (3b8381f8…), семь HISTORICAL SHA зелёные.
- К-04 — чисто — дельта семьи только 4 файла внутри zony_proektnyj_reestr_177/.
- К-05 — блок — «production остаётся красным до implementer» на OBJECT уже не так; лист не отражает сделанное (та же причина, что К-01).
- К-06 — чисто — run батареи прежний: timeout/exec/синтаксис → rc 2 NOT_IMPLEMENTED; относительное имя разрешимо в обоих cwd (клетка api-library-relative создаёт scripts во втором cwd).
- К-07 — чисто — --model гонит настоящий CLI/Bash API/Git/jq: 41/0 в plain, HONEST_DOUBLE_JQ и HONEST_CONTEXT_KEY.
- К-08 — чисто — 24 мутанта связаны с клетками в MUTATIONS; --stabs 24/0, каждый пойман своей клеткой.
- К-09 — чисто — K1/K2, срок 2099-12-31, `*`, `dir/*`, ROOT/init с другим repoId и недоступным SHA — все клетки зелёные на OBJECT.
- К-10 — чисто — cli-library-link: rc 1, пустой stdout, семь точных FAIL-пар; кеши — снимки trace2/jq с repeat_delta=(0,0,0).
- К-11 — чисто — ожидания и байты реестров/HEAD снимаются в память до вызова; контроль SUBJECT_MUTATED_INPUT на месте.
- К-12 — чисто — TSV судит прежний читатель 228 (второго парсера нет); AST/bash -n/pinned shellcheck rc 0.
- К-13 — н/п — только синтетические профильные данные.
- К-14 — чисто — reference и оба честных варианта проходят все 41 клетку до мутантов (мой прогон).
- К-15 — чисто — --catalog 41/24/24 = source.json = мой независимый AST-подсчёт (cells()=41 уникальных, MUTATIONS=24, HONEST_CONTROLS=2).
- К-16 — чисто — рисковый класс и граница доверенной среды не изменены.
- К-17 — н/п — станционный предмет без продуктовой модели 188.

## ПРОВОДКА (контракт 038)

`guard=fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh` существует, исполним и является барьером именно предмета 177 (не любым скриптом дерева): клетки выше судят инварианты 1–6. Поведенческой нормы 029-класса роль-каналом не требуется — ПРОВОДКА-ЭНФОРСМЕНТ с обоснованием чистого энфорсмента существующей двери и R-0330 принят. Потребитель в строке приёмки: CI `check:zony-proektnyj-reestr-177-family-selftest` (ci-steps.tsv, ci-zamery.tsv 150/147/0, l2 в ci.yml), включая `--repo .` после реализации. Census 6 строк подтверждён своей мерой.

## Паразитная сложность (контракт 050)

Новые артефакты диффа: функция `owner_override_project_init` (+стаб в check_zones.sh:279), состояние `__OWNER_STATION_ROOT/__OWNER_PROJECT_ID/__OWNER_SOURCES/__OWNER_REPO_MATCH`, канонизация `__OWNER_LIBRARY_SOURCE` через readlink -f при source, строка CI-шага и замера. (1) Каждый требуется именованным инвариантом frozen 177/1 (1: opt-in API; 3: привязка repoId и ограничение ключей; 5: кеши на оба корня; дом по самой библиотеке). (2) Состояние видно в аргументах/возвратах и сбрасывается init; скрытых env/файлов нет. (3) Число файлов, меняющихся вместе, диффом не выросло (9 файлов, все в зонах; повторная правка того же свойства — те же lib_owner.sh/лист). (4) Интерфейс вырос на одну функцию и один вызов двери — медленнее функциональности не растёт. (5) Потребитель — CI-шаг и лист сдачи; вторая грамматика TSV не заведена (прежний читатель один). Более простая форма тех же свойств не проходит строки приёмки — мутанты no-init/no-cache/cache-sha-only/library-link-name/library-relative-init красят свои клетки. Сложность ESSENTIAL.

## Сверки

- СВЕРКА-СТАНДАРТОВ: AGENTS.md станции не объявляет документов архитектуры/стандарта кода (grep по ARCHITECTURE/CODING-STANDARDS — пусто) — н/п; механические двери (структура, lint, standards) в CI зелёные по данным оркестратора (PR #1632, 16 SUCCESS + 1 SKIPPED).
- СВЕРКА-АРХИТЕКТУРЫ: н/п — продуктовой модели 188 нет (АРХИТЕКТУРА: н/п в контракте 177); расхождения модели и работы не обнаружено, находка 188 не создавалась.
- Находки reslop: `.review/2026-12-04-01.md` (status: ready) — блок К-01 и совет С-1.

## Итог

Предметная механика 177 на OBJECT зелёная моей мерой целиком (батарея 41/0, стабы 24/0, форма, соседи 228/207/217/218, красное-до/зелёное-после, область и зоны). Единственный блок — К-01: лист сдачи не актуализирован после ремонта 6981f46a4, дверь формы `check_sdacha --run` на OBJECT красна (rc 1, строка 17). После закрытия К-01 (зона architect, актуализация строки двери и измерений на доставленном дереве) — принять на повторной предъявке той же двери; повтор full-вызова не требуется.
