accept
OBJECT=f528856d479f518a9b627155b01827867f80cf4a
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=186; фаза=реализация v3 (РИСКОВЫЙ; один полный вызов, AGENTS.md шаг 7); роль=reviewer; вызов=1/1; сессия=Rev186v3; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=f528856d479f518a9b627155b01827867f80cf4a; предыдущий=verdicts/adversary/contracts-186-impl-v3-vyzov1.md

# Вердикт reviewer — 186 «хранитель архитектуры», реализация v3 (Дельта v+1 R-0841), вызов 1/1

Находки — `.review/2026-12-20-2582.md` (status: ready). Блокирующих нет. Там два ОСТАТКА (К-12, К-09) и пять советов (С-1…С-5).

Рабочая копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/te83db3c1c/m`, ветка `wip/186/reviewer`. После `git switch wip/186/reviewer && git reset --hard f528856d4…` команда `git rev-parse HEAD` дала `f528856d479f518a9b627155b01827867f80cf4a`. `git merge-base --is-ancestor 'frozen/contracts/186/3^{commit}' HEAD` → rc 0 (`ANCESTOR_OK`; тег → `8d47f490573557c24aa8a3a255c90f24285ecc0b`). Значит, OBJECT — потомок заморозки v3. Прежний accept `verdicts/review/contracts-186-impl-v3.md` на 4448dd155 этого условия не выполнял.

Мутации и пробы шли только в одноразовом клоне `tmp/rev186.1ngB8K/clone` (`git clone` копии, свой `.git`, HEAD = OBJECT). Скрипты проб: `tmp/rev186.1ngB8K/{perm_probe,empty_probe,ab_probe,k09_probe}.py`, все с `TMPDIR` внутри копии. Нагрузка перед тяжёлыми прогонами: load1 = 22.56 (батарея 186), 18.66 (гейты), 23.21 (батарея 198) — везде < 24, всё под `nice -n 10`. Адверсарный вердикт прочитан целиком: блоб `c4dc5f8de` (`wip/186/adversary`) совпадает с `c3422335f` — `git diff c3422335f c4dc5f8de --stat` пуст.

## 1. Область правки — соответствует

ЗОНА implementer frozen v3 (`git show frozen/contracts/186/3^{commit}:contracts/186-hranitel-arhitektury.md`, строка 103): `roles/architecture-steward.md config/agent_models.json .omp/agents/architecture-steward.md .omp/config.yml scripts/findings_status.py scripts/architecture_review.py scripts/merge_architecture_pr.sh scripts/check_architecture_pin.sh ops/server/root/systemd/orch-architecture.timer ops/server/root/orch-peak ops/server/install.sh ops/server/README.md roles/orchestrator.md .omp/agents/orchestrator.md`.

```
$ git diff --stat 'frozen/contracts/186/2^{commit}'..HEAD -- <ЗОНА implementer>
 11 files changed, 1770 insertions(+), 189 deletions(-)
$ git diff --stat 'frozen/contracts/186/3^{commit}'..HEAD -- <ЗОНА implementer>
 .omp/agents/orchestrator.md 24 · .omp/config.yml 40 · config/agent_models.json 36 · ops/server/README.md 449 · ops/server/install.sh 150 · roles/orchestrator.md 24 · scripts/merge_architecture_pr.sh 445
 7 files changed, 1001 insertions(+), 167 deletions(-)
$ git diff --stat 'frozen/contracts/186/3^{commit}' HEAD -- fixtures/workshop_project/architecture_steward_186 contracts/186-hranitel-arhitektury.md
 .../architecture_steward_186/door_probe.py | 835 +++++++-------
```

Широкий diff принадлежит в основном чужим предметам. Атрибуция по `git log --format='%h %an %s' 'frozen/contracts/186/2^{commit}'..HEAD -- <зона>`:
- Коммиты 186 в зоне implementer после v2: `92f94383a`, `413436d53`, `1da87cd49` (только `scripts/merge_architecture_pr.sh`) и `dad7b417c` (`roles/architecture-steward.md`, `roles/orchestrator.md`, оба `.omp/agents/*`). Все в зоне, автор implementer, ссылка на 186 есть. Их судил прежний вызов reviewer (v2).
- Дельта v3 (R-0841) — только ЗОНА architect: `74d3131cb` (probe.py) и `b944659f3` (контракт + SDACHA.md). Реестр, роли, скрипты и `.omp` дельтой v3 не тронуты, как и заявлено в SDACHA К-04.
- После заморозки v3 зону 186 трогали: 252 (`10dcb1b1a`, `72203c399` — `merge_architecture_pr.sh`, `door_probe.py`), 260 (`143c355b7`, `b4321aa31`), 254, 257, 258, 244, 245, 246 и owner-PR реестра. Пересечение каждого объявлено строкой ПЕРЕСЕЧЕНИЕ своего контракта, например `contracts/252-architecture-actors.md:127-130,173`, `contracts/260-dver-arhitektury-l2-vneshnij-objekt.md:111`. Регресс 186 после них зелёный (п.5).
- Текст контракта на OBJECT равен тегу: `git diff --stat 'frozen/contracts/186/3^{commit}' HEAD -- contracts/186-hranitel-arhitektury.md` пуст, rc 0.

## 2. Верность production инвариантам §Дельта v+1 (R-0841) — своей мерой

Перестановочный мир на НАСТОЯЩИХ резолвере и генераторе (`python3 -B tmp/rev186.1ngB8K/perm_probe.py <клон>`). Семейства берутся из реестра клона в рантайме, литералов моделей в пробе нет:

```
families 13
PERM model=@fable: resolve rc=0 gen rc=0 check rc=0 wired=True yml_matches_registry=True
PERM model=@glm: resolve rc=0 gen rc=0 check rc=0 wired=True yml_matches_registry=True
… (все 13 семейств на месте model, затем все 13 на месте fallback — та же строка)
PERM fallback=@sonnet: resolve rc=0 gen rc=0 check rc=0 wired=True yml_matches_registry=True
NEG tier_model_ghost: resolve rc=1 [ОТКАЗ: ALIAS_UNRESOLVED: семейство в tiers.steward-arch.model не разрешается …] gen rc=1 [FAIL неизвестное семейство «@ghost-family» в tiers.steward-arch.model …] check rc=1
NEG tier_fallback_ghost: resolve rc=1 [ОТКАЗ: ALIAS_UNRESOLVED: … tiers.steward-arch.fallback …] gen rc=1 check rc=1
NEG tier_model_version_empty: resolve rc=1 [ОТКАЗ: MODEL_EMPTY: модель в tiers.steward-arch.model разрешается в пустую строку] gen rc=0 check rc=0
NEG tier_model_version_blank: resolve rc=0 [steward-arch	   	zai/glm-5.3	true] gen rc=0 check rc=0
NEG role_on_missing_tier: resolve rc=1 [ОТКАЗ: TIER_MISSING: …] gen rc=1 [FAIL тир «ghost-tier» присвоен роли, но в config/agent_models.json его нет] check rc=1
PERM_FAILURES 0
rc=0
```

`yml_matches_registry=True` значит, что `.omp/config.yml` несёт `steward-arch: "<models[семейство]>"` либо `# фолбек: <models[семейство]>`, а агент сохраняет `model: ["@steward-arch"]`. Все 26 перестановок конформны и проходят production без правки кода. ПРОВОДКА ТИРОМ и смена реестра без правки кода исполнены.

На пустой и пробельной версии генератор 198 отвечает rc 0. Барьер 186 на живом дереве их ловит (`python3 -B tmp/rev186.1ngB8K/empty_probe.py <клон>`):

```
empty: gen rc=0 … yml='  steward-arch: ""  # фолбек: zai/glm-5.3'
empty: probe --repo . rc=1
    186 tier KRASNO: неверный tier
    186 critic_assigned KRASNO: неверный critic_assigned
blank: gen rc=0 … yml='  steward-arch: "   "  # фолбек: zai/glm-5.3'
blank: probe --repo . rc=1
    186 tier KRASNO: неверный tier
    186 critic_assigned KRASNO: неверный critic_assigned
```

Инвариант «непустая строка-версия» держит барьер 186 в CI (`check:hranitel-arhitektury-186-family-selftest`, `registry/ci-steps.tsv:311`, режимы `--repo .`/`--model`/`--stabs`). Генератор 198 вне зоны 186 — совет С-5 владельцу 198.

Красное предъявлено для дельты v3. A/B на переставленном живом реестре, семейства выбраны в рантайме (`python3 -B tmp/rev186.1ngB8K/ab_probe.py <клон>`):

```
permuted steward-arch -> @sonnet @fable
gen rc 0
OLD --repo . rc=1 red=2
    186 tier KRASNO: неверный tier
    186 fallback KRASNO: неверный fallback
NEW --repo . rc=0 red=0
```

Это подтверждает SDACHA К-14: старая батарея (`74d3131cb^`) пинила значение и краснела ложно, новая зелёная.

Дверь L1 (`scripts/merge_architecture_pr.sh`) на конформных и неконформных входах исполнена клетками `door *` (п.5, `--repo .`). Реестр-перестановки critic (`l1_merge`, `registry_terra`, `registry_sol`, `registry_fallback_change`) дают rc 0 и СЛИТО. Шесть отказов реестра дают `CRITIC_MODEL_UNRESOLVED`, тринадцать подмен факта — `CRITIC_MODEL_MISMATCH`.

## 3. Остатки К-12 и К-09 — решение: (а) принимаемый остаточный риск

Решение обосновано текстом. §Дельта v+1 R-0841 определяет РАЗРЕШИМОСТЬ как свойство реестра: `roles["architecture-steward"] → тир → tiers[тир].model — ссылка @семейство → models[семейство] — непустая строка-версия; … внешний omp models не нужен`. Клетка `tier` по тексту — «перестановочный мир (каждое семейство реестра на месте модели обязано разрешаться)». Требования исполнять `scripts/roles.ts` на переставленном реестре в замороженном тексте нет. ЗАЩИЩАЕТ (строка 202) не обещает ловить отказ резолвера на конформном семействе. Production я проверил сам: 26/26 перестановок дают rc 0 со значением реестра (п.2). Значит, К-12 — слабость клетки при честном production, а не нарушение обязательства.

К-09. Production `scripts/findings_status.py` на срезе без `governance/findings/` (`python3 -B tmp/rev186.1ngB8K/k09_probe.py …`):

```
no_findings_dir: rc=0 stdout='' stderr=''
empty_findings_dir(.keep only): rc=1 stdout='ПРОСРОЧЕНО: governance/findings/.keep\n'
unreadable_ref: rc=2 stderr='NOT_IMPLEMENTED: git ls-tree -r --name-only deadbeef -- governance/findings/: fatal: Not a valid object name deadbeef'
```

rc 0 при нуле находок соответствует §Приёмка п.2 и коду `0 — просрочки нет`. Мутант адверсария `if not names: return 1` — ложная краснота конформного входа, батарея её не ловит. Это слабость теста при честном production. Вторая строка (`.keep` считается находкой) — fail-closed, исключений текст не задаёт: совет С-4.

ОСТАТОК: 186; К-12; reviewer (своя проба perm_probe 26/26, этот вердикт) + CI-шаг батареи 198 (резолвер) — в очередь architect: перестановки tier/fallback исполнять через `scripts/roles.ts --resolve-model --root <мир>`.
ОСТАТОК: 186; К-09; reviewer (своя проба k09_probe, этот вердикт) — в очередь architect: вход «срез без находок → rc 0» в клетке status_cli.

Остаток модели угроз (контракт 192, строки НЕ ЗАЩИЩАЕТ с ловцом reviewer):
ОСТАТОК: НЕ-ЗАЩИЩАЕТ-3 (Арбитраж 186-1 РЕШЕНИЕ 3, нормализация сравнения модели критика) — не укусил. Когнитивная проверка всего пути `scripts/merge_architecture_pr.sh` на OBJECT, включая правки 252/260:
- реестр берётся от realpath двери (`:117`);
- `assigned_critic_model` возвращает строку реестра байт в байт (`:251,258,260`; `strip()` только в предикатах пустоты и алиаса);
- блоб режется только по `\n` (`:339`), так что CR остаётся в значении;
- `part.lstrip(' \t')` снимает подушку ПЕРЕД именем поля после `;`, значение после `=` не трогается (`:363,368`);
- сравнение `fields['модель-факт'] != critic_model` (`:376`) и `модель-план` (`:378`) литеральное, трасса сверяется кортежем с тем же `critic_model` (`:399`).

casefold, NFKC, bare-эквивалентности, сопоставления по семейству и fallback-множества нет. Клетки `accept_fact_*` (13) и `field_after_separator_spaces` (rc 0) это подтверждают.
ОСТАТОК: НЕ-ЗАЩИЩАЕТ-1 (подлинность модели по строке review, реальный ruleset) — не укусил. Дверь зовёт настоящий `check_sud_model.sh` (`:410-420`), отказ — `CRITIC_TRACE_REJECTED`. Живой GitHub не предмет и не запускался.

## 4. Неподгонка проверок

- В `probe.py` литералов внешних моделей нет: `grep 'openai-codex/|zai/|anthropic/|minimax/|gpt-6|glm-5|claude-'` по `fixtures/workshop_project/architecture_steward_186` находит их только в `door_probe.py` (TOY_MODELS, обманные стабы) и в SDACHA.md. TOY_MODELS — синтетический toy-реестр двери, его входы (`openai-codex/gpt-6-sol` при `zai/glm-5.3`, `zai/glm-4.6`) дословно предписаны замороженной приёмкой (строки 97–98). R-0841 явно сохраняет обязательства двери L1. Живой реестр дверью батареи не пинится, правило 17 не нарушено.
- Честный мир НАСЛЕДУЕТ назначение из реестра (`honest()`, `probe.py:139-149`). Недостающий тир заполняется семействами мира в рантайме.
- Оракул не повторяет production: `_resolvable` — независимый разбор реестра, а не вызов `roles.ts`. У этой независимости есть цена: оракул не исполняет production-резолвер (К-12). Принято как остаток.
- Клетки пишет architect (`74d3131cb`), не implementer. Реализация v3 в зоне implementer пуста — подгонять было нечего.
- НЕ ЗАЩИЩАЕТ честен: три строки (семантика модели/реальный GitHub, недоступность станции, полнота Unicode-свидетелей) не противоречат коду. Новых обещаний, которых код не держит, дельта не добавила.
- Счёт заявлений — своей мерой, отдельной командой по выводу прогона (`grep -c`, а не повтор батареи): probe-клеток в `--repo .` 22 (19 по `^186 [a-z_]+ ok:` без `door|pin` плюс `l1`/`l2`/`l3`), всех ok-строк в `--repo .` 108 и в `--model` 108, KRASNO 0. `--stabs`: строк `186 STAB` 34, `caught` всего 90 (34 STAB + 56 door/pin), ZHIV 0. SDACHA «34 caught / 0 ZHIV» совпадает. «21 ok» не совпадает с 22 — совет С-1, лист architect.

## 5. Двери (scoped) — сырой вывод, rc

```
=== red_architecture_186.sh --repo .
186 role ok … 186 tier ok: tier / 186 fallback ok: fallback / 186 live_preserved ok: наследование назначения реестра / 186 critic_assigned ok / 186 generated ok: генерация …
186 door l1_merge ok: rc=0 output=СЛИТО: a3ka/CompliorOS-architecture PR 42 head cdd15b42aa317f1f7e0fe3417974f0f6a7fb03bd
186 door accept_fact_foreign ok: rc=1 output=CRITIC_MODEL_MISMATCH
186 door registry_terra ok: rc=0 output=СЛИТО: … / registry_sol ok: rc=0 / registry_fallback_change ok: rc=0
186 door accept_fact_{glm,fallback,same_family,superstring,padded,padded_lead_space,padded_lead_tab,padded_tail_space,padded_tail_tab,fullwidth,bare,suffixed} ok: rc=1 output=CRITIC_MODEL_MISMATCH
186 door registry_{missing,invalid_json,no_critic_role,no_tier,alias_unresolvable,model_empty} ok: rc=1 output=CRITIC_MODEL_UNRESOLVED
186 door l2_without_owner ok: rc=1 output=L2_OWNER_APPROVAL_REQUIRED / l3_without_owner ok: rc=1 output=L3_OWNER_APPROVAL_REQUIRED
186 door author_merger ok: rc=1 output=ACTORS_NOT_INDEPENDENT / checkout_main_l1 ok: rc=1 output=CHECKOUT_NOT_AT_PR_HEAD
186 pin pin_merged ok: rc=0 output=ПИН ВЕРЕН: … ← COMPLIOR-186 / pin_wrong ok: rc=1 output=ARCHITECTURE_PIN_MISMATCH / pin_arch_head ok: rc=1
rc=0
=== red_architecture_186.sh --model
… 108 ok, 0 KRASNO
rc=0
=== red_architecture_186.sh --stabs
186 STAB plan_astra caught @ tier: неверный tier
186 STAB tier_unresolvable caught @ tier: неверный tier
186 STAB fallback_family_missing caught @ fallback: неверный fallback
186 STAB zashito_value caught @ live_preserved: мир подменяет назначение реестра
186 STAB critic_role_deleted caught @ critic_assigned … stale_generated caught @ generated …
… 34 STAB + 56 door/pin caught, 0 ZHIV
rc=0
```

Клетка `door shallow_clone` печатает traceback подложного `gh` и rc 2 `DOOR_INFRA_ERROR` — ожидаемый инфраструктурный отказ (frozen К-06), клетка ok. Мутанты значения `tier_astra`/`wrong_fallback` в выводе `--stabs` отсутствуют (удалены по R-0841), `plan_astra` на месте.

```
=== red_modeli_reestra_198.sh --repo .   → REPO_CELLS=12 FAILURES=0, NA-РЕЕСТР=0, rc=0
=== red_modeli_reestra_198.sh --model    → CELLS=32 FAILURES=0, NA-РЕЕСТР=0, rc=0
=== red_modeli_reestra_198.sh --stabs    → STABS=21 CAUGHT=21, rc=0
=== frozen text diff (186/3..HEAD)       → пусто, rc=0
=== npm run -s gen:harness -- --check    → харнес соответствует roles/ (13 ролей), rc=0
=== check_provodka.sh . contracts/186…   → rc=0 (полный, до done)
=== check_provodka.sh --grammar …        → rc=0
=== check_precision_gate.sh . …          → OK, rc=0
=== check_sdacha.sh . … --run            → СДАЧА: лист зелёный (двери=6 карта=17/17 дельта=3), rc=0
=== check_charter.sh                     → rc=1: 20 FAIL, все — чужие контракты (242, 180, 233, 237, 234, 235, 236, 231, 232, 228, 223, 227, 226, 218); коммиты 186 (17fbc73c, 8d47f490, b944659f) — «ok … с разрешения владельца»
=== check_contract_frozen.sh             → rc=1: 453 FAIL, из них не «лёгкий тег» — 0; в этой копии все frozen-теги лёгкие (`git cat-file -t frozen/contracts/186/3` → commit), артефакт среды копии; строка предмета: «contracts/186-hranitel-arhitektury.md — заморожен v3, блоб совпадает побайтово, вердикты v1..v3 разрешают»
=== verify_antiplacebo.sh --scope merge_architecture_pr | check_architecture_pin → rc=1 «FAIL scope_select отказал (код 1)»
```

`verify_antiplacebo --scope` неприменим. Все production-скрипты 186 объявлены `# НЕ БАРЬЕР: субъект (SUBJECT) батареи … red_architecture_186.sh` (`merge_architecture_pr.sh:2`, `check_architecture_pin.sh:2`, `findings_status.py:2`, `architecture_review.py:2`), ключей анти-плацебо у них нет. Scoped-регресс затронутого барьера — сама семейная батарея 186 в трёх режимах (выше). rc=1 обоих гейтов уставов вызван чужими предметами и средой копии, frozen-текста 186 не касается.

## Паразитная сложность (050) — артефакты дельты v3 (`74d3131cb`, probe.py +121/−20)

- `_resolvable` (`probe.py:120-127`): (1) свойство РАЗРЕШИМОСТЬ R-0841; (2) состояния нет, чистая функция; (3) при правке свойства меняется один файл; (4) интерфейс в 2 аргумента против полного разбора ссылки — глубокий; (5) потребители — клетки tier/fallback/live_preserved и `honest()`. Повтора грамматики нет: `roles.ts` в мир батареи не импортируется — К-12. ESSENTIAL.
- Клетка `live_preserved` + глобальная `_SOURCE` (`:16,331-354,617`): (1) НАСЛЕДОВАНИЕ R-0841; (2) состояние — глобальная переменная модуля, видна только побочным эффектом `main()`; (3) один файл; (4) интерфейс клетки не растёт, а источник передаётся неявно; (5) потребители — строка приёмки (строка 93) и стаб `zashito_value`. Клетка ESSENTIAL, неявность `_SOURCE` ACCIDENTAL. Это совет С-3: более простая форма (аргумент) проходит те же строки, но отсутствующего свойства нет, поэтому не блок.
- Перестановочные циклы tier/fallback (`:262-276,316-330`): (1) «перестановочный мир» приёмки; (2) пишут переставленный реестр в одноразовый мир, состояние явное; (3) один файл; (4) интерфейс не растёт; (5) потребитель — строка приёмки 93. ESSENTIAL, слабость исполнения — К-12.
- Семья стабов `tier_unresolvable`/`fallback_family_missing`/`zashito_value` (`:543-570`): (1) клетки-стабы R-0841; (2) мутируют только мир; (3) один файл; (4) —; (5) `--stabs` в CI. ESSENTIAL.

## Проверенное

- OBJECT = HEAD копии, потомок `frozen/contracts/186/3`, контракт байт в байт равен тегу.
- Область правки: дельта v3 — только ЗОНА architect, зона implementer на v3 не тронута, чужие правки зоны объявлены ПЕРЕСЕЧЕНИЕМ (252/260 и др.).
- Production на 26 конформных перестановках и 5 неконформных входах (п.2). Барьер 186 красен на пустой и пробельной версии, A/B старой и новой батареи.
- Путь сравнения модели критика в двери после 252/260 — строгий (п.3).
- К-09/К-12 воспроизведены по смыслу, production честен, остатки записаны с ловцами.
- Двери 186 (три режима), 198 (три режима), gen:harness, check_provodka (полный и grammar), check_precision_gate, check_sdacha --run — rc 0.
- Модель-факт: `bash scripts/models_actual.sh --tsv --bind --session Rev186v3` → `reviewer	anthropic/claude-opus-5-5	allowed	Rev186v3	f528856d479f518a9b627155b01827867f80cf4a`, rc 0. Модель-план — назначение роли reviewer: `node scripts/roles.ts --resolve-model reviewer` → `audit	anthropic/claude-opus-5-5	openai-codex/gpt-6.1-sol	true`.

СВЕРКА-СТАНДАРТОВ: `AGENTS.md` dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` — неприменимо.

СВЕРКА-АРХИТЕКТУРЫ: дельта v3 — батарея харнесса и текст контракта. Размещение: клетки в `fixtures/workshop_project/architecture_steward_186/`, production не тронут. Зависимости: батарея читает `config/agent_models.json` мира, а не живую станцию. Писатели: architect (клетки); у реестра единственный писатель — владелец, 186 его не пишет. Операции не добавлены, `bindings.json` не затронут, долг не расширен, diff модели проекта отсутствует, L2/L3 нет.

ПРОВОДКА: guard `scripts/merge_architecture_pr.sh` и `scripts/check_architecture_pin.sh` — субъекты батареи этого предмета, клетки `door *`/`pin *` исполняют именно их. CI-шаг `check:hranitel-arhitektury-186-family-selftest` (`registry/ci-steps.tsv:311`) запускает bash-обёртку `--repo .`/`--model`/`--stabs`. Role-каналы `roles/architecture-steward.md` и `roles/orchestrator.md` на месте, `check_provodka.sh` полный → rc 0.

FAST-TRACK: не применяется — предмет рисковый (авторизация слияния L1), быстрый класс не заявлен.

## NOT_RUN

- Живой GitHub, реальный `merge_architecture_pr.sh` на настоящем PR, станционные сервисы, push — запрещены заданием.
- Полный CI и полный `verify_antiplacebo` — дело CI (ПРИЁМКА-СУДЬИ v2: только scoped).
- `pre_critic.sh`/`check_ceilings.sh` — гейты до суда critic, пройдены на фазе заморозки, к суду реализации не относятся.
