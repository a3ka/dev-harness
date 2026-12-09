# Контракт 198 — модели только в реестре

КЛАСС ЗАДАЧИ: кодовый — один резолвер назначений моделей (единственная точка
разбора цепочки roles→tiers→models в `scripts/roles.ts`) + одна
батарея-матрица «роль × тир × запасная × проект» с обманными стабами; замена
жёстких привязок потребителей резолвом через реестр. Реализация — implementer
после freeze; до freeze реализации нет.

КЛАСС РИСКА: рисковый — основание: подмена ожидаемой модели судьи/роли ломает
независимость суда и учёт (дверь `check_sud_model.sh` — ядро ролевой проводки,
104/173), а молчаливый дефолт модели маскирует потерю назначения; кроме того,
предмет меняет исполняемый шов станционного лаунчера (`workshop`).

КОНТЕКСТ: слово владельца 2026-11-16 ~16:30 UTC через консультанта «модели
через реестр — старт»; номер выдан `next_id.sh` (тег id/CONTRACT/198, строка
реестра 198 уже заминчена, `registry/contracts.tsv`). Принцип владельца:
«чтобы ничего жёсткого не было вписано в харнессе: завтра поменяем модель —
всё переключится само; омп поменял названия — завтра опять может поменять».
Критерий готовности: смена реестра (в духе открытого owner-PR #1000
`owner/critic-terra-1116`) переключает всех потребителей без правки кода —
это доказывается перестановками матрицы. Правило 17 AGENTS.md (ничего жёсткого
про формат/имена внешнего omp) действует на всё написанное здесь: код батареи
не несёт литералов внешних моделей (значения миров выводятся из реестра в
рантайме; литерал есть только внутри обманных стабов — предмет их обмана).

## Предмет

ЕДИНСТВЕННЫЙ источник «какая модель у роли/тира» — `config/agent_models.json`
(models → tiers → roles). Предмет закрывает четыре инварианта:

- **Р1 Резолвер.** `scripts/roles.ts` — единственная точка резолва НАЗНАЧЕНИЯ
  РОЛИ: функция `resolveRoleModel(am, role)` (роль → тир → модель/фолбек/
  autoFallback, именованные отказы) и CLI `--resolve-model <роль> [--root <кат>]`.
  Семантический уровень семейств (`@fam` → id) остаётся в существующем
  `resolveModelRef` — второй разбор не заводится, роль-уровень встраивается в
  тот же модуль тем же разбором.
- **Р2 Дверь.** `scripts/check_sud_model.sh` берёт ожидание (tier, expected,
  fbexpected) у резолвера Р1 (одна TSV-строка, парсинг cut); собственный
  jq-разбор цепочки (`.roles[`/`.tiers[`/`.models[`) удаляется ВМЕСТЕ СО
  ВСЕМИ вызовами jq: после Р2 код двери не зовёт jq вовсе (проверка наличия
  jq уходит вместе с необходимостью) и не называет файл реестра — ни чтением,
  ни путём (комментарии свободны: чтение из комментария не исполняется).
  Обязательства 104/173 (коды rc, литеральные сравнения, алфавиты, фолбек
  только из объявленного списка тира, нормализация имён 173) неизменны;
  отказ резолвера любого имени → fail-closed rc 2 двери; это обязательство
  судится ПОВЕДЕНЧЕСКИ (клетка repo_seam_door_failclosed_resolver: мир с
  «резолвером-отказником», мутация MU-5 вердикта Crit198V2), а не только
  текстом двери.
- **Р3 Шов --fable.** `workshop` берёт модель режима `--fable` резолвом роли
  `consultant` через Р1 (`node scripts/roles.ts --resolve-model consultant
  --root … | cut -f2`); grep литерального семейства, собственное чтение
  конфига и упоминание семейства как источника модели удаляются из КОДА
  блока --fable. Имя флага `--fable` и упоминание флага в коде свободны
  (флаг — имя режима, не значение реестра); значение реестра в кавырочной
  форме `"семейство"` и иды моделей в коде блока — дефект. Read-only
  семантика режима и текст промпта режима неизменны — меняется только
  источник модели. ПОВЕДЕНЧЕСКИ (добавлено по вердикту Crit198V2, блок
  (2), мутация MU-4): зависимость шва от резолвера — ЕДИНСТВЕННАЯ — при
  отказывающем roles.ts путь --fable падает громко (die ДО exec omp,
  сессия не стартует); модель, пережившая отказ резолвера, получена из
  иного источника и красна клеткой repo_seam_fable_failclosed_resolver
  независимо от места и формы чтения (функция того же файла над стражем
  FABLE, файл-хелпер, кэш, литерал-фолбек, молчаливый дефолт) — в
  пределах источника, ДОСТУПНОГО в мире клетки: env-ЗНАЧЕНИЕ с
  приоритетом над резолвером (FABLE_MODEL/SUD_MODEL_TSV и аналогичные)
  этой клеткой не испытывается — окружение вызовов батареи очищено (N6
  Crit198V3, остаток с ловцом — «НЕ ЗАЩИЩАЕТ»). Это граница ОБНАРУЖЕНИЯ,
  не разрешение источника: инвариант Р3 «модель режима — только от
  резолвера» категоричен, env-приоритет запрещён.
- **Р4 Опечатка (малая правка).** `scripts/check_project_session.sh`,
  константа `ZAGOLOVOK_PRAVIL` = «## Правила, каждое из которых уже стоило
  время**ни**» — канон `AGENTS.md:216` (един с `scripts/gen-harness.ts:187`
  `AGENTS_RULES_HEADER`). Сегодня литерал расходится с каноном, секция правил
  никогда не находится, множество правил пусто — недоставка правил проектной
  сессией НЕ обнаруживается (ложное молчание поля pravila). Правка — литерал
  к канону; перечень полей, порядок печати и rc неизменны.

Резолвер НЕ подставляет ожидаемое значение проверке по её имени/режиму: нет
веток, особых флагов или env-признаков «вызван проверкой» (правило 3 нормы;
ловится парой клеток, в т.ч. `resolver_plain_call_parity`).
Отсутствие роли/тира/алиаса/пустая строка модели — именованный отказ
(ROLE_UNKNOWN / TIER_MISSING / ALIAS_UNRESOLVED / MODEL_EMPTY, rc 1),
отсутствие/неразбор реестра — REGISTRY_MISSING / REGISTRY_INVALID, rc 2;
молчаливый дефолт GLM или любой другой модели запрещён.

Грамматика CLI Р1 (одна строка stdout при rc 0):
`<тир>\t<модель>\t<фолбек|->\t<autoFallback true|false>`; фолбек `-` при
null/отсутствии; autoFallback `false` при отсутствии флага (канон `_comment`
реестра: «без флага подмена ручная», Н-50); литеральный id тира (без `@`)
проходит как есть. `--root` задаёт корень реестра (по умолчанию — относительно
самого скрипта, как `agentModels()`).

## Существующее

Сверено живьём по дереву wip/198/architect (база 1cf5fdd1cd) и origin/main
967d36c028 (теги fetched); расхождения дерева и доков — дереву.

1. **186 v2 ЗАМОРОЖЕН** (тег `frozen/contracts/186/2` = 66d8ea3166, в main
   85afea305d; реализация в полёте — агент Impl186). v+1 уже забрал у 198
   критика-факт двери L1 и ролевые нормы: A1 `scripts/merge_architecture_pr.sh`
   (env-дефолт `zai/glm-5.3` удаляется, цепочка `roles["critic"] → tiers →
   models` с отказом `CRITIC_MODEL_UNRESOLVED`), B1–B3 (батарея 186,
   перестановки @glm/@gpt-terra/@gpt-sol), C10–C13 (`roles/orchestrator.md:438,446`,
   `roles/architecture-steward.md`), D1–D3. **198 не трогает** ни дверь L1, ни
   батарею 186, ни эти нормы: 186 читает реестр сам по СВОЕМУ замороженному
   интерфейсу (ПУТЬ/ЦЕПОЧКА/СРАВНЕНИЕ/ОТКАЗ — дословные обязательства v+1);
   резолвер 198 — точка для остальных потребителей. Дрейф цепочек исключён
   парами батарей: дверь L1 пинится батареей 186 на перестановках, резолвер и
   дверь судей — батареей 198; обе батареи пинят одну и ту же документированную
   цепочку, расхождение любой стороны красит свою батарею.
2. **129** (PR #1008 OPEN, `wip/int-1297/architect`): `read_task_results()` —
   единственный адаптер формата omp, маркер M129. 198 не пересекается: про
   формат внешнего omp здесь не пишется ничего жёсткого (правило 17).
3. **998** (frozen 998/1): гарантирует routing-грамматику, композицую
   роль→тир→модель на живом реестре, паритет тел implementer/implementer-glm,
   фазы дрейфа генератора (`fixtures/pravila_modelei_998/`, decoy_all_roles.ts
   и др.). Закрепления конкретных моделей в его батарее — B4/B5 — предмет
   **998 v+1 по слову владельца**, не 198: батарея 198 НЕ судит паритет тел и
   routing (инварианты 998), она судит согласованность резолва с генерацией
   на перестановках (значения modelRoles/frontmatter == выходу резолвера).
4. **owner-PR #1000** (`owner/critic-terra-1116`, OPEN): смена
   `tiers[roles.critic].model` на `@gpt-terra` — живой сценарий «смена
   реестра переключает всё сама»; toy-реплика в батарее — клетки
   `door_swap_green`/`door_stale_primary` и резолверные перестановки. Владелец
   реестра — owner-PR по нормам 998; 198 значений реестра не меняет.
5. **roles.ts и потребители сегодня**: `resolveModelRef` — единственный разбор
   `@семейство` (генератор и `--resolve-overlay` зовут его); роль-уровня НЕТ —
   поэтому дверь судей дублирует цепочку в jq (`check_sud_model.sh:189–228`),
   а `workshop --fable` (636–647) grep-ит литеральное семейство `fable` —
   обе привязки заменяются вызовом Р1. `models_actual.sh` (TSV — экстрактор
   факта; human — читает СГЕНЕРИРОВАННУЮ декларацию) и
   `.omp/extensions/fallback-route.ts` (читает сгенерированный конфиг) —
   реестровые производные, не меняются. `check_sud_model.sh` УЖЕ без
   vendor-whitelist — замена jq-цепочки на Р1 сохраняет поведение (клетки
   двери зелёны ДО и ПОСЛЕ — регрессионная защита ПЕРЕСЕЧЕНИЯ).
6. **Провайдерная интеграция и эксплуатация** (инвентарь A3/A4/A6/A7):
   workshop-ключи zai/minimax (`:268–275`), OAuth-исключения
   `overlay.sh:167–176`, тариф `config/metering.json` (A6), таймеры
   `ops/server/root/systemd/orch-peak-*` (A7) — НЕ выбор модели: провайдерная
   auth/тарифная/эксплуатационная политика, отдельные предметы и развилки
   (ниже), 198 их не трогает.
7. **Маршрутизация всех 31 группы инвентаря** (консультантский инвентарь
   `/home/harness/consultant/hardcoded-models.md`, A=7/B=5/C=13/D=6; сверено с
   деревом). Владелец определён по живым заморозкам; «198» = зона implementer
   этого контракта:
   - A1, B1–B3, C10–C13, D1–D3 → **186 v2 (уже заморожен, реализация в полёте)**.
   - A2 (workshop --fable) → **198 (Р3)**.
   - Дубль-резолв двери (F-класс `check_sud_model.sh:189–228`) → **198 (Р2)**.
   - Р4 (опечатка заголовка) → **198 (малая правка)** — подтверждена живьём:
     `check_project_session.sh:75` «…стоило время» против канона AGENTS.md:216
     «…стоило времени».
   - B4, B5, C7, D4 → **998 v+1** (слово владельца, отдельный предмет).
   - C1, C2 (arbiter:53,63) и C3, C4 (critic/critic-sol «Sol») → v+1
     владельца норм 166/188/192 — прозa ролей не в зоне 198 (расширение зоны
     чужого предмета запрещено, 061); записи ниже в РАЗВИЛКАХ.
   - C5, C6 (consultant @fable-проза) → v+1 владельца 029.
   - C8 (orchestrator:190, политика остановки slow/task-glm) → v+1 владельца
     оркестраторских норм (живая политика остановки, слово 2026-10-25/26).
   - C9 (слот MiniMax) → РАЗВИЛКА (slot-policy владельца).
   - D5 (145/4), D6 (147/3, 149/2, 163/1) → проектные предметы (Complior-mob,
     Gespräch, CI-моб), не станция.
   - A3, A4, A5 (ключи/OAuth/оверлеи models-*.yml) → отдельный предмет
     провайдерно-лаунчерной политики (вторая очередь инвентаря §7).
   - A6 (тариф метеринга) → РАЗВИЛКА (деньги).
   - A7 (orch-peak) → РАЗВИЛКА (эксплуатационная политика z.ai).
8. **Уже начатое** (сверено по живым PR 2026-11-16, правка по совету 2
   вердикта Crit198V1 и совету 2 вердикта Crit198V2): живых веток/PR по
   резолверу ролей нет. Открытые: #1000 (owner: реестр critic →
   @gpt-terra), #1006 (999 v+1), #1011 (реализация 188), #1017
   (реализация 186 v2), #1019 (197 v+1), плюс старые носители #9xx
   (140/187/999) — НИ один не трогает файлы зоны 198 (scripts/roles.ts,
   check_sud_model.sh, workshop, check_project_session.sh,
   fixtures/…_198/). Закрыты/слиты: #1007 (186 v+1, заменён свежим
   носителем #1017), #1008 (129, заменён #1018), #1009 (MERGED: предмет
   197, CI моба), #1018 (MERGED: 129 приземлён, done), #1020 (MERGED
   2026-11-16: предмет 196, ленд c0ec72e343 «land: wip/int-1968/architect»;
   stat ленд-коммита сверен живьём — только contracts/196 и
   fixtures/…_196/, зона 198 не тронута). Заглушки контракта в дереве
   нет — этот файл и есть контракт (строка реестра заминчена 1cf5fdd1cd).

## Зоны и проводка

ЗОНА architect: contracts/198-modeli-tolko-v-reestre.md fixtures/workshop_project/modeli_tolko_v_reestre_198/
ЗОНА implementer: scripts/roles.ts scripts/check_sud_model.sh workshop scripts/check_project_session.sh
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml

ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/modeli_tolko_v_reestre_198/ — 054 новая семья каталога; файлы 054 не меняются.
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/modeli_tolko_v_reestre_198/ — 055 новая семья каталога; файлы 055 не меняются.
ПЕРЕСЕЧЕНИЕ implementer: scripts/roles.ts — 002 только добавление роль-уровня резолва (resolveRoleModel + CLI --resolve-model); прежний разбор/инварианты не меняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/roles.ts — 010 только добавление роль-уровня резолва (resolveRoleModel + CLI --resolve-model); прежний разбор/инварианты не меняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/roles.ts — 998 только добавление роль-уровня резолва (resolveRoleModel + CLI --resolve-model); routing-грамматика, паритет тел и фазы генератора 998 не меняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_sud_model.sh — 099 только источник ожидаемой модели (вызов roles.ts --resolve-model); обязательства двери неизменны
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_sud_model.sh — 104 источник ожидаемой модели (замена jq-цепочки :189–228 вызовом roles.ts --resolve-model); обязательства двери (rc 0/1/2, алфавиты, литеральные сравнения, привязка вердикта) неизменны
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_sud_model.sh — 173 то же; нормализация имён sud_same_model не тронута
ПЕРЕСЕЧЕНИЕ implementer: workshop — 002 только блок --fable (источник LIVE_MODEL); прочие блоки не меняются
ПЕРЕСЕЧЕНИЕ implementer: workshop — 005 только блок --fable (источник LIVE_MODEL); прочие блоки не меняются
ПЕРЕСЕЧЕНИЕ implementer: workshop — 010 только блок --fable (источник LIVE_MODEL); топология ролей не меняется
ПЕРЕСЕЧЕНИЕ implementer: workshop — 028 только блок --fable (источник LIVE_MODEL); прочие блоки не меняются
ПЕРЕСЕЧЕНИЕ implementer: workshop — 030 только блок --fable (источник LIVE_MODEL); инвентарь/гонки спавна не меняются
ПЕРЕСЕЧЕНИЕ implementer: workshop — 054 только блок --fable (источник LIVE_MODEL); профили/слои проекта не меняются
ПЕРЕСЕЧЕНИЕ implementer: workshop — 055 только блок --fable (источник LIVE_MODEL); прочие блоки не меняются
ПЕРЕСЕЧЕНИЕ implementer: workshop — 058 только блок --fable (источник LIVE_MODEL); прочие блоки не меняются
ПЕРЕСЕЧЕНИЕ implementer: workshop — 060 только блок --fable (источник LIVE_MODEL); самодостаточность/экспорты 060 не меняются
ПЕРЕСЕЧЕНИЕ implementer: workshop — 070 только блок --fable (источник LIVE_MODEL); прочие блоки не меняются
ПЕРЕСЕЧЕНИЕ implementer: workshop — 105 только блок --fable (источник LIVE_MODEL); прочие блоки не меняются
ПЕРЕСЕЧЕНИЕ implementer: workshop — 125 только блок --fable (источник LIVE_MODEL); прочие блоки не меняются
ПЕРЕСЕЧЕНИЕ implementer: workshop — 996 только блок --fable (источник LIVE_MODEL); проектный контекст/топология не меняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_project_session.sh — 125 только литерал заголовка правил к канону AGENTS.md; перечень полей, порядок печати, rc неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только новая строка 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только замер 198; чужие строки неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только шаг 198; чужие шаги неизменны
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только шаг 198; чужие шаги неизменны

ПРОВОДКА:
- guard=fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh
- guard=fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh
ПРОВОДКА-ЭНФОРСМЕНТ: батарея подключается в CI bash-раннером `bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh` (--model зелёный прогон; repo-клетки швов исполняются только `--repo <root>` — зелёный --model repo-прогон не заменяет, РЕШЕНИЕ 5 арбитража 198-1), не как python-проба; repo-клетки швов (R4–R11) закрывают собственное чтение реестра швом ТРЁМЯ слоями: (окно) код двери целиком и блок --fable по стражу FABLE — имя файла реестра, jq в двери, значения реестра (семейство в кавычках/ид) в блоке; (достижимость) транзитивно зовомые из блока --fable функции того же файла, в т.ч. определённые ВЫШЕ стража; (поведение) в мире с отказывающим roles.ts («резолвер-отказник») дверь обязана fail-closed rc 2, путь --fable — падать громко ДО exec omp; ответ шва, переживший отказ резолвера, идёт из иного источника — краснота НЕЗАВИСИМА от места и формы чтения (файл-хелпер, кэш, литерал-фолбек, молчаливый дефолт) в пределах источника, ДОСТУПНОГО в мире клетки; env-ЗНАЧЕНИЕ с приоритетом над резолвером (N6 Crit198V3) этими прогонами не испытывается — окружение вызовов батареи очищено, остаток с ловцом в «НЕ ЗАЩИЩАЕТ». Закрытие MU-1/MU-2 вердикта Crit198V1 (переименование переменных, форма "fable"[ ]*:) и MU-4/MU-5 вердикта Crit198V2 (вынос чтения из окна функцией того же файла / файлом-хелпером с фолбеком) — обе пары мутаций воспроизведены одноразовыми копиями и красны ровно на клетках своего слоя (замеры в счётах). Матрица «переставленный реестр» (правка R-0841) — второй guard: подключается в CI своим bash-раннером `bash fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh` — страж «смена реестра не краснит барьеры»: набор барьеров, читающих живой реестр через свои батареи (198 --model/--repo, 186/222/173 --model), обязан быть зелёным на 4 перестановках судейских тиров в одноразовых клонах дерева своим .git.
СДАЧА: fixtures/workshop_project/modeli_tolko_v_reestre_198/SDACHA.md

## Приёмочный критерий

Форма — сценарии (дано/когда/тогда) и правила; каждой зелёной клетке
сопоставлена негативная на том же мире (полный перечень клеток и привязка
стабов — КОД батареи `probe.py` (словари CELLS и STAB_BIND), не проза — Н-39).
Все ожидания вычисляются оракулом в памяти батареи (собственный разбор мира на
python) ДО вызова субъекта; значения миров — toy-иды, выводимые из реестра
рантаймом (инвариантность к значениям). Замеры и пробы перемерены по живому
дереву (выводы команд ниже).

- Дано: мир с реестром живой-формы (13 ролей, toy-иды); когда
  `node <мир>/scripts/roles.ts --resolve-model <роль> --root <мир>`; тогда
  rc 0 и строка `тир\tмодель\tфолбек\tautoFallback` == оракулу для КАЖДОЙ роли
  (клетка resolver_matrix_base; сегодня красна — CLI нет, rc 0 с пустым
  выводом). Негативная: роль вне roles → rc 1 ROLE_UNKNOWN, не строка с
  моделью (resolver_role_unknown).
- Правило; перестановка основной модели роли / версии семейства / фолбека /
  autoFallback — правкой ТОЛЬКО мира; резолвер следует без правки кода
  (resolver_primary_swap, resolver_family_version_swap,
  resolver_fallback_swap, resolver_autofallback_toggle). Негативная на той же
  перестановке: прямая заглушка «всегда модель X» обязана краснеть минимум
  одной клеткой матрицы (словарь двойников — `stabs/`, назначение каждого —
  код `STAB_BIND` в `probe.py`).
- Правило; битые входы — именованные отказы, не дефолт: тира нет → rc 1
  TIER_MISSING; алиас не разрешается → rc 1 ALIAS_UNRESOLVED; пустая строка
  модели → rc 1 MODEL_EMPTY; файла реестра нет → rc 2 REGISTRY_MISSING; тело
  не JSON → rc 2 REGISTRY_INVALID (resolver_tier_missing …
  resolver_registry_invalid).
- Правило; резолвер не различает «вызов проверки»: три вызова без маркеров
  (разный cwd, зачищенный env, нейтральный родитель — bash -c 'node …',
  закрывающий канал ppid по совету 1 вердикта Crit198V1, мутация MU-3b)
  байт-равны и равны оракулу (resolver_plain_call_parity).
- Правило; `--root` ≠ каталог скрипта: скрипт в A, реестр в B — резолв идёт
  по --root (resolver_root_foreign; резолвер, молча игнорирующий --root,
  красен — закрытие совета 3 вердикта Crit198V1).
- Дано: мир двери с 4 судейскими ролями; когда
  `bash <мир>/scripts/check_sud_model.sh --spawn critic <модель> --root
  <мир>`; тогда: назначенная primary → rc 0; ЛЮБАЯ объявленная в реестре
  модель (запасная тира, иное семейство, устаревшая после перестановки) —
  rc 0 (контракт 222); необъявленная → rc 1 «модель не объявлена»
  (door_spawn_primary / door_spawn_fallback_refused /
  door_spawn_foreign_refused — регрессионная защита ПЕРЕСЕЧЕНИЯ 104/173).
  Трасса вердикта: allowed на primary → rc 0, denied на ОБЪЯВЛЕННОЙ запасной
  → rc 0, denied на чужой → rc 1 «фолбэк вне списка тира»
  (door_verdict_fallback_flow, door_verdict_foreign_fallback).
- Правило (правка R-0841, слово владельца 2026-12-09): «чужая» модель клеток
  двери выводится ИЗ ЖИВОГО РЕЕСТРА — id любого ДРУГОГО семейства, чем
  семейства назначенных роли (primary/fallback), не «primary другого
  судьи»: реестр, где все судьи на одном семействе (owner-PR в духе
  #1719/#1000), — конформный вход, прежде дававший IndexError в
  c_door_verdict_foreign_fb и ложную красноту «нет чужой модели» в
  door_spawn_foreign_refused. Реестр БЕЗ чужих семейств — именованный
  статус N/A-реестр с причиной (строка в выводе и счётчик итога
  NA-РЕЕСТР), не падение батареи и не молчаливое зелёное. Клетки:
  door_foreign_from_registry (мир воспроизведения: все судьи на одном
  семействе, иные семейства в models есть — чужая взята из реестра и её
  нет ни у одного судьи: spawn rc 0, denied rc 1 «фолбэк вне списка
  тира») и door_foreign_na_named (реестр без чужих семейств: вывод чужой —
  (None, именованная причина), не IndexError; дверь на нём честна — spawn
  на primary rc 0, denied на объявленном фолбэке rc 0). Тот же класс
  закрыт в перестановочных клетках resolver_primary_swap, door_swap_green,
  door_stale_primary, gen_fallback_chain (одно семейство — N/A-реестр, не
  IndexError) и в repo_door_judges (чужая — из реестра, проверка не
  выпадает молча на реестре с одним семейством у судей).
- Правило; перестановка реестра критика (toy-реплика owner-PR #1000) без
  правки кода: НОВАЯ модель проходит дверь rc 0 (door_swap_green), СТАРАЯ
  отказывает rc 1 (door_stale_primary — краснота двусторонняя, не «любая
  не-GLM»); словарь двойников двери — `stabs/`, назначение каждого — код
  `STAB_BIND` в `probe.py`.
- Правило; битый реестр в двери — fail-closed rc 2, не 0/1
  (door_broken_registry, door_no_role).
- Дано: мир с roles/ и генератором; перестановка версии семейства; когда
  `node scripts/gen-harness.ts` в мире; тогда `.omp/agents/<роль>.md`
  `model: ["@<тир>"]` и `.omp/config.yml` `  <тир>: "<id>"` следуют реестру,
  `--check` rc 0 (gen_follows_registry); живая цепочка подмены строится только
  для fallback+autoFallback:true и снимается при false (gen_fallback_chain).
  Зона 198 — согласованность значений с резолвером; паритет тел/роутинг — 998.
- Правило; проектный оверлей разворачивается реестром мира: смена версии
  семейства меняет развёрнутый id, ссылка `@семейство` в вывод не протекает
  (overlay_registry_swap); неизвестное семейство → rc 1 «неизвестное
  семейство» (overlay_unknown_family).
- Дано: пара фактов сессий, проектная потеряла правило основной; когда
  `bash <мир>/scripts/check_project_session.sh --main-argv … --project-argv …`;
  тогда stdout содержит «РАСХОЖДЕНИЕ pravila», rc 1
  (pravila_missing_detected — сегодня КРАСНА: опечатанный литерал оставляет
  поле глухим); доставленная норма не флагается pravila
  (pravila_delivered_ok).
- Дано: живое дерево `--repo .`; когда раннер батареи; тогда: repo-клетки
  резолвера (repo_resolver_cli, repo_resolver_matrix — все роли живого
  реестра), двери (repo_door_judges), швов-СВОЙСТВА окна
  (repo_seam_no_registry_read — код шва не называет файл реестра;
  repo_seam_door_no_own_parse — код двери не зовёт jq и не несёт фильтров
  цепочки; repo_seam_fable_no_registry_values — код блока --fable не несёт
  значений реестра), швы-позитив (repo_seam_door_resolver,
  repo_seam_fable_resolver — ВЫЗОВ roles.ts --resolve-model в КОДЕ шва,
  комментарий-упоминание вызовом не считается), достижимость
  (repo_seam_fable_reachable_no_own_read — транзитивно зовомые из блока
  --fable функции того же файла не называют реестр и не несут его
  значений), поведение (repo_seam_door_failclosed_resolver,
  repo_seam_fable_failclosed_resolver — см. следующий пункт) и опечатки
  (repo_pravila_live) зелёны ПОСЛЕ замены; ДО замены честно красны
  seams/резолвер/опечатка (замер ниже). Свойство, а не дословные токены:
  переименованные переменные (MU-1) и форма "fable"[ ]*:
  (MU-2) клетками ПОЙМАНЫ — обе мутации вердикта Crit198V1 воспроизведены
  одноразовой копией и красны ровно на трёх клетках свойства.
- Правило (поведение; MU-4/MU-5 вердикта Crit198V2): в песочнице — верная
  копия дерева (дверь: scripts/ ЦЕЛИКОМ и реестр; шов --fable: вся цепочка
  запуска — scripts/, roles/, config/, .omp/, лаунчер, стаб-omp первым в
  PATH) с «резолвером-отказником» на месте roles.ts (поверхность модуля
  для импортёров сохранена реэкспортом оригинала, прямой запуск —
  именованный отказ rc 2, НИКОГДА не даёт модель); тогда: дверь обязана
  отказать fail-closed rc 2 с именованным отказом, путь `workshop --fable`
  — упасть громко (rc≠0) и НЕ дойти до exec omp. Позитивный контроль обеих
  клеток — прогон с родным roles.ts ДО подмены (дверь rc 0 на назначенной
  primary; exec стаб-omp достигнут); негодный прогон (контроль красен) —
  именованная красная «поведенческий прогон невозможен», не зелёное.
- Правило (батарея-матрица «переставленный реестр», правка R-0841, страж
  CI): `bash fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh`
  строит одноразовые клоны дерева своим .git (история и теги frozen/* —
  барьерам 173/222) и правит ТОЛЬКО config/agent_models.json четырьмя
  перестановками СУДЕЙСКИХ тиров (все судьи на одном ином семействе — форма
  IndexError-отказа; все на втором ином; роли переставлены циклом; фолбеки
  на иное семейство; семейства выбираются позиционно из реестра — правило
  17, тир steward-arch предмета 186 не трогается); в каждом мире гоняет
  барьеры, читающие живой реестр: 198 `--model` и `--repo <мир>`, 186
  `--model`, 222 `--model`, 173 `--model` — каждый rc 0, итог
  `MATRIX_WORLDS=4 MATRIX_RUNS=20 FAILURES=0` rc 0; пустая выборка
  (миров/прогонов 0) — красное. Расширение набора барьеров
  (`grep -rln agent_models.json fixtures/ scripts/`) — отдельный предмет
  по слову оркестратора, не молчаливое расширение зоны.

Граница класса «шов берёт модель/ожидание НЕ от резолвера» (вердикт
Crit198V2 блок (2), арбитраж 198-1 РЕШЕНИЕ 1): перечислены ИСПЫТАННЫЕ
способы, каждому поставлена клетка; это конечная карта испытаний двумя
несущими якорями (текст окна/достижимости — ИЛИ — поведение при
резолвере-отказнике), не теорема о всех программах. Привязка двойников —
КОД `STAB_BIND` в probe.py (Н-39); таблица ниже — карта
«способ → клетка(и)»:

| способ (шов берёт НЕ у резолвера) | клетка(и) |
|---|---|
| чтение реестра внутри ОКНА, любой инструмент — имя файла названо (jq/python3/node/cat/grep) | repo_seam_no_registry_read |
| jq/цепочка `.roles[`/`.tiers[`/`.models[` в двери без имени файла | repo_seam_door_no_own_parse |
| значения реестра (семейство в кавычках/ид) в блоке --fable | repo_seam_fable_no_registry_values |
| вызов резолвера только в КОММЕНТАРИИ, код зовёт иное | repo_seam_door_resolver; repo_seam_fable_resolver |
| вынос чтения в функцию ТОГО ЖЕ файла (над стражем FABLE; MU-4) | repo_seam_fable_reachable_no_own_read; repo_seam_fable_failclosed_resolver (замер mutD: красны обе) |
| чтение файлом-хелпером с фолбеком на резолвер (MU-5) | repo_seam_door_failclosed_resolver |
| кэш/литерал-фолбек/молчаливый дефолт при отказе резолвера | repo_seam_door_failclosed_resolver; repo_seam_fable_failclosed_resolver |
| чтение лаунчером вне окна и достижимости — поведенчески различимо ТОЛЬКО в пределах переживания отказа: клетка красна, когда иной источник действительно переживает отказник на испытанном входе (чтение работает на пути отказа; отказник НЕ останавливает путь до него); источник, доступный в мире клетки, но обусловленный успехом резолвера (отказник останавливает путь ДО альтернативного чтения — исполнение достигает его лишь после успешного вызова), этой клеткой не различается; текстовый якорь ловит форму, различимую в тексте достижимого кода; остаток — «НЕ ЗАЩИЩАЕТ» (маскировка/условный доступ, N6) | repo_seam_fable_failclosed_resolver (предел — переживание отказа); остаток — ловцы «НЕ ЗАЩИЩАЕТ» |
| маскировка ИМЕНИ файла реестра (конкатенация/глоб) — остаток | текстовым слоям не ловится, поведенческим безразлична; ловец — критик/адверсарий на диффе |

Остатки обнаружения за пределами карты — N6 (env-ЗНАЧЕНИЕ приоритетом
над резолвером), N9 (дверь «вызван проверкой» при чужом ppid) и маскировка
имени файла — названы с ловцами в «НЕ ЗАЩИЩАЕТ»; непокрытые батареей, они
НЕ разрешают альтернативный источник: обязательства Р2/Р3
«ожидание/модель — только от резолвера» категоричны.

Команды приёмки (rc; v3 — 2026-11-16/17, правка R-0841 — 2026-12-09,
перемерены на живом дереве ветки wip/198/architect-a, HEAD 3feb00011):
- `bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --model` → `CELLS=30 FAILURES=0` + строка `NA-РЕЕСТР=0` rc 0 (реализация в main; новые клетки R-0841 зелёны)
- `bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --stabs` → `STABS=18 CAUGHT=18` rc 0 (новый стаб decoy_door_verdict_foreign_ok пойман клеткой door_verdict_foreign_fallback)
- `bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --repo .` → `REPO_CELLS=12 FAILURES=0` + строка `NA-РЕЕСТР=0` rc 0
- красное ДО правки R-0841 (воспроизведение отказа, одноразовая копия
  реестра, все судьи → @glm): `--model` умирает трейсбеком
  `IndexError: list index out of range` в c_door_verdict_foreign_fb
  (probe.py, выбор «чужой» из primary судей `[...][0]`), до этого ложная
  краснота door_spawn_foreign_refused «нет чужой модели»; после правки тот
  же мир → `CELLS=30 FAILURES=0` + строка `NA-РЕЕСТР=0` rc 0.

замер: `ls -d fixtures/workshop_project/modeli_tolko_v_reestre_198/* | wc -l` = 6 census fixtures/workshop_project/modeli_tolko_v_reestre_198/*
замер: `ls fixtures/workshop_project/modeli_tolko_v_reestre_198/stabs/decoy_* | wc -l` = 19 census fixtures/workshop_project/modeli_tolko_v_reestre_198/stabs/decoy_*
привязки STAB_BIND: `grep -c "^    ('decoy_" fixtures/workshop_project/modeli_tolko_v_reestre_198/probe.py` = 18 (19-й файл — компонент двойника decoy_registry_lookup_helper.sh, ставится инсталлером decoy_door_helper_fallback.sh, отдельной привязки не требует: его дефект наблюдается через дверь)

Счёты по выводу команд (2026-12-09, живое дерево, правка R-0841): `--model`
→ `CELLS=30 FAILURES=0` + строка `NA-РЕЕСТР=0` rc 0; `--stabs` → `STABS=18 CAUGHT=18`
rc 0; `--repo .` → `REPO_CELLS=12 FAILURES=0` + строка `NA-РЕЕСТР=0` rc 0; матрица →
`MATRIX_WORLDS=4 MATRIX_RUNS=20 FAILURES=0` rc 0; клеток-функций в
probe.py `grep -c '^@cell('` = 30 (мир-клетки, из них новые R-0841:
door_foreign_from_registry, door_foreign_na_named), записей REPO_CELLS
`grep -c "^    ('repo_" …/probe.py` = 12; прежние счёты v3 (красные до
реализации: `CELLS=28 FAILURES=27`, `REPO_CELLS=12 FAILURES=23`) —
вердикты Crit198V1/V2, мутации MU-1/MU-2/MU-4/MU-5 и их замеры
неизменны.

Демаркация конформности (019): конформный вход — реестр живой грамматики
(семейство → непустой «провайдер/id»; тир: model «@семейство»|литерал,
fallback «@семейство»|null|отсутствует, autoFallback bool|отсутствует; роли →
существующие тиры) и аргументы в алфавитах двери (104). Валидный контрпример
= инвариантность к значениям (toy-иды/перестановки) ∧ расхождение на
конформном входе (другая назначенная модель). Неконформные входы (битый JSON,
пустая модель, отсутствие роли) — клетки именованных отказов, не контрпримеры
инвариантности.

## Модель угроз

ЗАЩИЩАЕТ:
- от второго разбора цепочки roles→tiers→models у потребителей: единственная
  точка roles.ts; собственное чтение реестра швом закрывается ТРЁМЯ слоями
  repo-клеток — ОКНО (файл двери; блок --fable по стражу FABLE: имя файла
  реестра, jq в двери, значения реестра — свойство, не дословные токены,
  MU-1/MU-2), ДОСТИЖИМОСТЬ (транзитивно зовомые из блока --fable функции
  того же файла, в т.ч. над стражем — MU-4) и ПОВЕДЕНИЕ (при отказывающем
  резолвере дверь fail-closed rc 2, путь --fable умирает до exec omp;
  ответ из иного источника различается двумя формулами в их пределах:
  текстово — формой, различимой в тексте достижимого кода; поведенчески —
  лишь когда источник действительно переживает отказник на испытанном входе (MU-4/MU-5: файл-хелпер, кэш, литерал-фолбек, молчаливый дефолт — испытаны в этих пределах; источник, доступный в мире клетки, но обусловленный успехом резолвера (отказник останавливает путь ДО альтернативного чтения), этими формулами не различается — обещания «каждый источник» нет); пределы обоих якорей — «НЕ ЗАЩИЩАЕТ» ниже);
  вызов резолвера в КОММЕНТАРИИ вызовом не считается;
- от молчаливого дефолта модели при отсутствии роли/тира/алиаса/реестра:
  именованные отказы rc 1/2 с точным именем в выводе;
- от «надстройки, подменяющей ответы проверкам»: оракул в памяти батареи,
  зачищенный env, нейтральный cwd, тройной вызов без маркеров — включая
  НЕЙТРАЛЬНОГО родителя bash (канал ppid закрыт, совет 1/MU-3b)
  (resolver_plain_call_parity);
- от резолвера, молча игнорирующего --root: клетка «скрипт в A, реестр в B»
  (resolver_root_foreign, совет 3);
- от застревания системы на старой модели при смене реестра: перестановки
  primary/версии/фолбека/autoFallback переключают резолвер, генератор, дверь
  и проектный оверлей без правки кода (включая toy-реплику owner-PR #1000);
- от падения и ложной красноты БАРЬЕРОВ на переставленном реестре (правка
  R-0841): «чужая» модель выводится из живого реестра по семейству —
  реестр, где все судьи на одном семействе (GLM/Opus), конформен; реестр
  без чужих семейств даёт именованный N/A-реестр (строка + счётчик
  NA-РЕЕСТР), не IndexError и не молчаливое зелёное; батарея-матрица
  держит это свойство прогоном 186/198/222/173 на 4 перестановках.
- от маскировки недоставки правил опечатанным заголовком: клетка
  pravila_missing_detected на живом сверщике.

НЕ ЗАЩИЩАЕТ:
- от неверного НАЗНАЧЕНИЯ владельцем — реестр есть истина входа, семантика
  выбора моделей за владельцем (998/owner-PR);
- от дрейфа цепочки двери L1 архитектуры — её пинирует собственная батарея
  186 v2 (см. Существующее 1), не 198;
- от провайдерной auth/ключевой политики (A3/A4), тарифов метеринга (A6),
  эксплуатационных таймеров z.ai (A7) — вне предмета (РАЗВИЛКИ);
- от устаревшей прозы ролей C1–C9 — v+1 владельца соответствующих норм
  (166/188/192/029/оркестраторские), не молчаливая правка 198;
- (cognitive-only остаток, совет 1 вердикта Crit198V2) текстовые слои
  (окно/достижимость) читают код шва как текст: преднамеренная ОБФУСКАЦИЯ —
  сборка имени файла реестра конкатенацией, ГЛОБ-маской имени
  ("config/agent_*.json") или иной маскировкой имени, регэксп-маскировка
  значения ("fa.ble") — формально проходима; требует правки шва ради
  обхода (не респелла); ПОВЕДЕНЧЕСКИМ клеткам (отказник) маскировка
  безразлична, пока альтернативный источник ДОСТУПЕН в мире клетки и не
  обусловлен предварительным успехом резолвера — композиции маскировки с
  условным доступом, иной средой или обязательным вызовом резолвера до
  иного источника этим не закрываются (текстовая достижимость — конечный
  разбор, не полный анализ достижимости Bash); ловец — adversary/reviewer
  потока данных на диффе; отказник доказывает отказ на своём входе, не
  универсальное происхождение значений;
- (остаток обнаружения, N6 Crit198V3) env-ЗНАЧЕНИЕ как ПРИОРИТЕТ над
  резолвером — FABLE_MODEL/SUD_MODEL_TSV и аналогичные: шов берёт
  модель/ожидание из переменной окружения, вызов резолвера остаётся в
  иной ветви. Батарея эти значения НЕ подаёт: окружение её вызовов
  очищено, зелёный отказный прогон без заданного env остаток не закрывает
  (замер критика Crit198V3: батарея зелёна при живом обходе). Это
  непокрытый источник, НЕ исключение из обязательств: инварианты Р2/Р3
  «ожидание/модель — только от резолвера» категоричны, реализация с
  env-приоритетом дефектна даже при зелёной батарее. Ловцы — adversary на
  диффе реализации (присваивание LIVE_MODEL/TSV и полный путь до
  exec/сравнения; при найденном env-входе — вызов с конформным значением,
  фиксирующий источник; наличие --resolve-model в другой ветви не
  оправдание) и reviewer источников присваивания; очистка среды CI этот
  случай не испытывает;
- (остаток, совет 3 вердикта Crit198V2; N9 Crit198V3) паритет
  нейтрального родителя заявлен только для резолвера
  (resolver_plain_call_parity); дверь с веткой «вызван проверкой» (ложь
  при чужом ppid) клеткой не покрыта — резолверная parity-клетка не
  свидетельствует о паритете двери. Ловец — критик/адверсарий на диффе
  (ветвление по ppid/контексту; сравнение наблюдения через обычного
  потребителя с проверочным вызовом); найденная в двери подмена ожидания
  исправляется в рамках Р2 — отдельный предмет по слову владельца нужен
  только для расширения механической защиты, не для признания
  неправильного результата допустимым;
- (cognitive-only остаток) конечный набор перестановок не доказывает
  универсальность резолва на всём пространстве JSON-значений; демаркация
  выше ограничивает претензию конформными входами; ловец — критик/адверсарий
  на дополнительных контрпримерах в границах демаркации.
- (остаток проводки) зелёный `--model` не заменяет repo-прогон: repo-клетки
  исполняются только `--repo <root>` (раннер без аргумента — USAGE rc 2);
  регресс предъявленных способов и выпадение шовных клеток из CI ловят
  orchestrator проводки (исполнение на реализации именованных `--model`,
  `--stabs`, `--repo .` с сохранением позитивных контролей) и reviewer;
- (остаток конечной карты) неполнота карты испытанных способов и перенос
  из песочницы в живую цепочку: связанный с диффом контрпример в рамках
  Р1–Р4 (источник входа и ошибочного механизма) ловит adversary рисковой
  реализации перед reviewer; это не бесконечный поиск специальных ветвей
  и не универсальное доказательство всех программ.

## РАЗВИЛКИ ДЛЯ ВЛАДЕЛЬЦА (воля/риск/деньги — не решаются 198)

1. A6 метеринг: тариф в `config/metering.json` привязан к конкретному MiniMax
   id; при смене модели тариф не переезжает (proxy не находит цену). Тариф —
   факт, не alias; вынос тарифного справочника в реестр с fail-closed —
   отдельный предмет по слову владельца.
2. A7 orch-peak: таймеры паузы z.ai — станционная эксплуатация; при полном
   отказе GLM пауза теряет смысл. Изменение — ops-предмет по слову владельца.
3. C9 слот «ВСЕГДА под MiniMax»: привязка льготного слота к ролям против
   модели — slot-policy владельца, 198 не расширяет allowance.
4. 998 v+1 (B4/B5/C7/D4) и чистка прозы C1–C6/C8: нужны v+1 соответствующих
   владельцев норм (166/029/998/оркестраторские) — запрос отдельными
   предметами.
5. Полный отказ от GLM (миграция tiers.default.fallback/task-glm/slow и
   удаление models.glm) — вторая очередь инвентаря, только по слову владельца.

ПРЕДПОСЫЛКИ:
- setting bash, python3, git, node (type-stripping, как у gen-harness), jq (дверь) — всё уже в CI харнесса; новых CI secrets/variables/environments и настроек репозитория НЕ требуется

## Незаполненные требования:
нет
