accept
OBJECT=a3fbba99411be4f94a664f64f03edad049b8a088
СУД: repo=dev-harness; предмет=241; фаза=реализация (frozen/contracts/241/1); роль=reviewer; вызов=1; сессия=Rev241a; модель-план=config/agent_models.json; SHA=a3fbba99411be4f94a664f64f03edad049b8a088

Модель-факт: anthropic/claude-opus-5-5. `bash scripts/models_actual.sh --tsv --bind --session Rev241a | tee <копия>/tmp/j/trace.tsv` → rc 0, строка `reviewer	anthropic/claude-opus-5-5	allowed	Rev241a	a3fbba99…`; `bash scripts/check_sud_model.sh --verdict reviewer --trace <копия>/tmp/j/trace.tsv --object a3fbba99411be4f94a664f64f03edad049b8a088 --session Rev241a --assigned-model anthropic/claude-opus-5-5` → rc 0, `СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт reviewer материализуется`.
Независимость: кандидат — один коммит `a3fbba994` поверх main `e27489188`, author = committer = `implementer <implementer@dev-harness.local>`; судья — reviewer. Предыдущих вердиктов reviewer по 241 нет. Класс риска «обычный» (contracts/241:5), adversary не вызывался; contract-accept — critic вызов 2/2 Crit241b (`origin/wip/241/critic-b:verdicts/critic/contracts-241-v1-vyzov2.md`).

Копия судьи: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev241a` (собственный `.git`, origin = `ssh://git@github.com/a3ka/dev-harness.git`). `git fetch origin wip/241/implementer` → `git rev-parse origin/wip/241/implementer` = `a3fbba99411be4f94a664f64f03edad049b8a088` = OBJECT; `git rev-parse 'frozen/contracts/241/1^{commit}'` = `0dcbf9d5f7d47bb3f897732d98d640fa1c50e0c9`. `JUDGE_SCRATCH=<копия>/tmp/j bash scripts/pre_judge.sh setup --repo "$PWD" --object a3fbba99… --subject 241 --role reviewer` → rc 0 (`JUDGE_BRANCH=wip/241/reviewer`).

## 1. Область правки

- `git diff --stat e27489188d207438d3de9fdf4e0d8ebdfaf07579 a3fbba994` → ровно три пути: `fixtures/check_zones/case_dver_minta_priznanie.sh` (+48/−3), `fixtures/check_zones/case_kommit_vne_zony.sh` (+40/−1), `scripts/check_zones.sh` (+45/−1); итого 128+/5−. Это ровно строка ЗОНА implementer frozen-контракта (`git show frozen/contracts/241/1^{commit}:contracts/241-sh7-b-check-zones-istorija.md`, стр. 110).
- `git diff --stat --exit-code e27489188 a3fbba994 -- scripts/lib_zones.sh scripts/check_staged.sh scripts/freeze_contract.sh scripts/lib_registry.sh scripts/lib_owner.sh contracts/ fixtures/workshop_project/ verdicts/ registry/ .github/` → rc 0, пусто: контракт, батарея `sh7_b_check_zones_241/`, дверь A, кап C, библиотеки, реестры и CI не тронуты.
- Атомарность: один коммит, одна задача; сообщение называет контракт 241, R-0589 и обе заменённые клетки.

## 2. Инварианты против кода (`scripts/check_zones.sh` кандидата)

- И1/И2 — основание: `zone_history_241` (стр. 826–846) получает MAIN только через `delivery_main_cached "$ROOT" >/dev/null 2>&1 || return 1` (стр. 830), без `$( )`; затем `g merge-base --is-ancestor "$c" "$main" 2>/dev/null || return 1` (стр. 834). Любой ненулевой код — 1 «не предок» или 128 «ошибка/нет объекта» — даёт `return 1`, то есть прежний `bad` (стр. 868 `zone_history_241 "$zmsg" || bad "$zmsg"`). Код fail-closed.
- Окружение: `DELIVERY_MAIN` из среды на основание не влияет, потому что барьер перезапускается через `env -i` (стр. 119–140). Проверка: тот же мир C с `DELIVERY_MAIN=$(git rev-parse HEAD) bash scripts/check_zones.sh .` → rc 1, прежний FAIL.
- И2 — запись: stderr-строка `ПРЕДУПРЕЖДЕНИЕ: КОММИТ_ВНЕ_ЗОНЫ_В_ИСТОРИИ ${msg} — соответствие исторического коммита зоне не является условием допуска; свежие коммиты проверяются прежним отказом` совпадает с грамматикой contracts/241:77 и с `model.py` PREFIX/REMAINDER. `::warning::` идёт в stdout; `%`→`%25`, CR→`%0D`, LF→`%0A`, и `%` заменяется первым, как требует грамматика GitHub. `fails` не растёт, потому что `bad` не вызывается.
- И2/И4 — фильтр: `case "$msg" in "коммит вне зоны: "*)`. Я перечислил все `bad` фазы сбора решений (`$TMP/dec/$c.bad`, стр. 1270–1812): каждое решение начинается с «коммит вне зоны: » (зона автора и 15 ветвей двери минта 031). Устав, грамматика, СПАСЕНО, реестр заморозок и О-1…О-7 вызывают `bad` вне `zones_replay` и не проходят через `zone_history_241`.
- И3/--incr: правка стоит в единственном цикле воспроизведения `zones_replay`, общем для полного режима и `--incr`. Чтение зон, авторов и путей не меняется; продвижение кеша при rc 0 прежнее.
- «Один заход на корень»: мой зонд с обёрткой `remote.origin.uploadpack` на 5 исторических выходах дал `upload_pack_calls=3` и у кандидата, и у базы `e27489188`. Значит, основание уже снято существующим швом 236 (`delivery_import_pair`/`delivery_import_prepare`), и 241 добавочного сетевого захода не делает.

## 3. Неподгонка старых клеток

- `case_kommit_vne_zony.sh`: зелёные контроли стр. 13/18 базы сохранены (теперь стр. 25/30). Прежние строки 20–22 стали тройкой. (1) Неопубликованный outside: `rc -eq 1` без подавления (стр. 35–36). (2) Тот же SHA опубликован в собственный bare `origin/main`: rc 0, ищутся `ПРЕДУПРЕЖДЕНИЕ: КОММИТ_ВНЕ_ЗОНЫ_В_ИСТОРИИ ` и `::warning::`. (3) Следующий свежий outside — голый `"$BARRIER" "$R"` под `set -e` (стр. 60), финальный rc 1 смешанного окна. Это ровно contracts/241:58.
- `case_dver_minta_priznanie.sh`: база держала `|| true` и на GREEN (стр. 62), и на RED (стр. 83), то есть rc не сверялся вовсе. Кандидат сверяет реальные rc: GREEN `rc -eq 0`, RED до публикации `rc -eq 1`, после публикации rc 0 с предупреждением, mint-причиной `дверь минта 031: ` и `::warning::`; финальная свежая НЕ-mint дельта — голый вызов без `|| true` (стр. 125). Это ровно contracts/241:59, проверка усилена, а не ослаблена.
- Прямой прогон клеток моим клиентом `BARRIER=<копия>/tmp/j/barrier_log.sh`:
  - minta: script-rc 1; вызовы `0, 1 (2×FAIL дверь минта 031), 0 (2×ПРЕДУПРЕЖДЕНИЕ с mint-причиной), 1 (2×ПРЕДУПРЕЖДЕНИЕ + 1×FAIL «дверь минта 031: дельта манифеста не только-добавление (нет frozen-тегов для замены)»)`;
  - kommit: script-rc 1; вызовы `0, 0, 1 (FAIL plans/chuzhoe.md), 0 (ПРЕДУПРЕЖДЕНИЕ), 1 (ПРЕДУПРЕЖДЕНИЕ + FAIL plans/chuzhoe2.md)`.
- Смена `# ПРИЧИНА:` обоснована. `verify_antiplacebo.sh` (стр. 863–866) объявляет причину вырожденной, если её подстрока есть в выводе rc-0 вызова. По И2 предупреждение дословно несёт прежний диагноз, поэтому и «коммит вне зоны», и «дверь минта 031: дельта манифеста не только-добавление» попали бы в зелёный вывод. Новые причины `FAIL коммит вне зоны` и `FAIL коммит вне зоны: orchestrator` по-прежнему называют отказ FAIL-строкой `bad`, а предупреждение текста `FAIL` не содержит.
- `timeout 300 bash scripts/verify_antiplacebo.sh --scope check_zones/case_kommit_vne_zony` → rc 0, «повторный прогон красный кодом 1 — «FAIL коммит вне зоны»»; `--scope check_zones/case_dver_minta_priznanie` → rc 0, «… «FAIL коммит вне зоны: orchestrator»».

## 4. Сырой вывод (мои прогоны; B = `bash fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh`, `TMPDIR=<копия>/tmp/j`)

- ДО, одноразовый `git clone --no-local` базы `e27489188` в `<копия>/tmp/j/base`: `B --repo .` → rc 1, `KLETKI 18 KRASNYH 7` (RED: history-zone, history-zone-other-values, mixed-zone, history-mint-invalid, history-origin-future-tags [FIRST 1, ожидалось 0], history-incr, history-future-tags).
- ПОСЛЕ, копия на OBJECT: `B --repo .` → rc 0, `KLETKI 18 KRASNYH 0` (все 20 строк `OK`, оба ORIGIN_TRANSITION ожидаемые).
- `B --model` → rc 0, `KLETKI 18 KRASNYH 0`. `B --catalog` → rc 0, `KLETKI 18 STABY 10`. `B --origin-transition` → rc 0, `KLETKI 2 KRASNYH 0` (history FIRST 0 SECOND 1, fresh FIRST 1 SECOND 1, MISSING_REMOTE True).
- `B --sintaksis`: без валидатора → rc 2 `VALIDATOR_MISSING: shellcheck` (отказ среды, не краснота). С `VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck` (sha256 `4da528dd…a55b` = `ops/server/validators.tsv`) → rc 0.
- `python3 -B fixtures/workshop_project/sh7_b_check_zones_241/context.py` → rc 0, `FROZEN_SOURCES 137 INTERSECTIONS 332`.
- `B --stabs` (последним) → rc 0, `STABY 10 ZHIVYH 0`. Все 10 строк `STAB … NAMED_RED True HONEST_NEIGHBOR True`, стена 17 с.
- `timeout 300 bash scripts/verify_antiplacebo.sh --scope check_zones` → rc 0, `барьеров: 1 · фикстур: 42 · предъявлено красным повторным прогоном: 42`. Первый прогон дал rc 1 «дерево изменилось вне $WORK — ./tmp/j/probe241.sh»: во время прогона я сам писал зонд в tmp/j, причина моя, кандидат ни при чём. Повтор без параллельной записи → rc 0.
- `bash scripts/check_ceilings.sh .` → rc 0, «потолки в порядке».
- Форма CI: одноразовый клон `<копия>/tmp/j/ci`, origin = GitHub, `git fetch origin main --tags`, HEAD = OBJECT, кеш `<копия>/tmp/j/ci-zones.sha` = `e27489188…`. `bash scripts/check_zones.sh --incr <кеш> .` → rc 0, `incr: check_zones судит e2748918..a3fbba99 (1 коммит)`, `замороженных контрактов: 219 · объявленных авторов: 5 · коммитов в диапазонах: 218 · проверено по зонам: 203`, FAIL/ПРЕДУПРЕЖДЕНИЕ/`::warning::` — 0. Кеш продвинут до `a3fbba99411be4f94a664f64f03edad049b8a088`.
- Соседи `--repo .`: `check_zones_incr_207` → rc 0, `KLETKI=50 ZELENYE=50 KRASNYE=0`; `okna_istorii_236` → rc 0, `КЛЕТКИ 70 КРАСНЫХ 0`; `owner_overrides_228` → rc 0, `KLETKI=198 ZELENYE=198 KRASNYE=0`.
- Свои миры, публичный CLI (`<копия>/tmp/j/probe241.sh`, собственный bare origin в каждом). Кандидат: свежий однокоммитный merge → rc 1, тот же в `--incr` → rc 1, кеш не создан; опубликованный merge → rc 0, warn 1, wf 1, `--incr` то же, кеш = HEAD, повтор `--incr` → rc 0 без повторных предупреждений; rename свежий → rc 1, опубликованный → rc 0 + запись; поддельный `refs/remotes/origin/main` → rc 1; опубликовано только в `origin/feature` → rc 1; живой `origin/main` ушёл объектом, которого нет локально → rc 1; origin недоступен → rc 1; пустое окно → rc 0. Пути с `%`, CR, LF: свежие → rc 1 (3 FAIL); опубликованные → rc 0, в stdout ровно 3 строки `::warning::`, `100%25x`, `cr%0Dx`, `lf%0Ax`, сырых CR в stdout нет. stderr свежих входов (A1, A1-incr, B1, C1, D1, E1, F1, G1) с точностью до SHA побайтно равен базе `e27489188` — прежний диагноз сохранён. stdout всех свежих входов пуст.

## 5. Мутации (свои, не из `model.LINKS`; каждая в одноразовом клоне `<копия>/tmp/j/mut-<имя>` с собственным `.git`; `<копия>/tmp/j/run_mut241.sh`)

| Мутация `zone_history_241` | батарея 241 `--repo .` | старые клетки (antiplacebo scoped) | мой зонд |
| --- | --- | --- | --- |
| escape-removed (`escaped="$msg"`) | поймана: rc 1, KRASNYH 1 (`history-zone-other-values`) | не ловят (обе rc 0) | поймана: G2 — 4 строки stdout, сырой CR, нет `%25/%0D/%0A` |
| ancestry-error-open (код 128 у `is-ancestor` → исторический) | **жива**: rc 0, KRASNYH 0 | не ловят | поймана: E1 → rc 0 + предупреждение на объекте main, которого нет локально |
| basis-subshell (`main="$(delivery_main_cached …)"`) | поймана: rc 1, KRASNYH 7 (все исторические) | не ловят | вся история снова rc 1: кешированная ветка `delivery_main_cached` не печатает SHA, подстановка даёт пустой MAIN → fail-closed |
| tracking-ref (`refs/remotes/origin/main` вместо живого) | поймана: rc 1 (`stale-tracking-ref`) | не ловят | поймана: C1, E1, F1 → rc 0 |

Старые клетки не обязаны различать эти ветви: их предмет — разделяющая пара (contracts/241:58–59). Батарея ловит 3 из 4, четвёртая — ОСТАТОК-1 ниже.

## Находки

- ОСТАТОК-1 (тест, residual по judges.policy.testFinding; не FAIL). Где: `fixtures/workshop_project/sh7_b_check_zones_241/` (model.py/acceptance.py) — нет клетки на ветвь И1 «отсутствующий локально объект или ошибка ancestry не дают исторического освобождения» (contracts/241:75). Мутация ancestry-error-open (`… || { [ "$?" -ne 1 ] || return 1; }`) переживает батарею 241 (rc 0, KRASNYH 0) и обе старые клетки. Production честен: `scripts/check_zones.sh:834` возвращает 1 на любой ненулевой код; мой мир E1 на кандидате → rc 1, на мутанте → rc 0. Закрытие: клетка «опубликован в origin/main, затем живой main продвинут объектом, которого нет локально» с ожиданием rc 1 и прежнего диагноза. Ловец — architect (зона батареи), очередь architect.
- СОВЕТ-1 (тест). `fixtures/check_zones/case_dver_minta_priznanie.sh:97–98,125`: свежие RED-вызовы сверяют только rc. Mint-специфичность причины держится лишь `case` на историческом предупреждении (стр. 109) и общей причиной `FAIL коммит вне зоны: orchestrator`. Причину сузили вынужденно (правило вырожденности antiplacebo, см. §3). Простая форма: захватить stderr вызова стр. 97 и сверить `дверь минта 031: дельта манифеста не только-добавление`. Сейчас текст на деле присутствует (мой прямой прогон, §3). Ловец — implementer при следующем касании клетки.
- СОВЕТ-2 (эксплуатация, вне кода). Если живой `origin/main` продвинулся между checkout и шагом check:zones, объект может отсутствовать локально, и по И1 история снова краснеет: E1 → rc 1. Это сознательный fail-closed контракта (contracts/241:75,125), не дефект. За двухнедельным наблюдением следит orchestrator (contracts/241:105), ловец — reviewer.

Блокирующих находок нет.

## Паразитная сложность (050)

- `zone_history_241()` (scripts/check_zones.sh:807–846, 20 строк кода): (1) свойство И2 — тяжесть «коммит вне зоны» для истории, достижимой из живого origin/main, с записью `::warning::`. (2) Новое состояние только читается: кеш `DELIVERY_MAIN*` существующей библиотеки и `$c` из `zones_replay`, явных побочных эффектов кроме двух строк вывода нет. (3) Дальнейшая правка свойства затрагивает 1 файл production + семью 241; число не выросло. (4) Интерфейс — один аргумент и rc 0/1, работа скрыта за ним: глубокий модуль. (5) Потребители — строка приёмки `B --repo .` и CI check:zones; грамматика основания не повторяется, переиспользован `delivery_main_cached`. ESSENTIAL.
- Правки двух старых клеток (одна семья case-фикстур): (1) contracts/241:52–59 требует разделяющей пары. (2) Состояние — собственный bare origin в `$WORK`, явное. (3) Файлов не прибавилось. (4) Новых флагов, env и файлов нет. (5) Потребитель — `verify_antiplacebo --scope check_zones`. ESSENTIAL.

## ПРОВОДКА (038)

`guard=scripts/check_zones.sh` существует, подключён шагом CI `legkij check:zones bash scripts/check_zones.sh --incr tmp/ci-incr/zones.sha` (registry/ci-steps.tsv:50) и является барьером именно этого предмета. ПРОВОДКА-ЭНФОРСМЕНТ обоснован честно: меняется тяжесть существующего CI-входа, поведенческой нормы роли нет. Новый CI-шаг семьи — объём orchestrator (PR #1671), сюда не входит.

ОСТАТОК: К-16 — не укусил — НЕ ЗАЩИЩАЕТ п.1 «подмена identity/удостоверенного origin или Git/runtime при общем uid» (ловец reviewer по диффу): дифф identity и remote не трогает; основание берётся только из штатного `delivery_main_cached` (стр. 830); `DELIVERY_MAIN` из среды снимается `env -i` (проверено).
ОСТАТОК: К-16 — не укусил — НЕ ЗАЩИЩАЕТ п.2 «содержательное соблюдение зоны принятой истории» (ловцы журнал предупреждений, reviewer, владелец): понижение ограничено историческим «коммит вне зоны» (стр. 836–839); свежие входы с точностью до SHA побайтно равны базе; иные причины предупреждениями не становятся (`history-no-declaration` rc 1, стаб `all-failures-warn` убит).
ОСТАТОК: К-16 — не укусил — остаток critic Crit241b «merge и rename вне именованных клеток» (ловец reviewer): однокоммитный merge и rename проверены в моих мирах A/B в полном режиме и `--incr`, решения совпадают, batched-потоки сохранены (соседи 207: 50/0 и 236: 70/0).

СВЕРКА-АРХИТЕКТУРЫ: н/п — contracts/241:6 «АРХИТЕКТУРА: не применимо», продуктовая модель 188 и `bindings.json` не объявлены. Размещение — существующий файл guard в зоне implementer; новые зависимости и писатели не появились, только чтение `lib_zones.sh` через существующий шов; долг не расширен. Расхождений модели и работы нет, finding не создавалась.
СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`. shellcheck v0.11.0 на трёх файлах кандидата даёт только старые замечания: SC2034 на стр. 281–330 check_zones.sh и SC2148 в стр. 1 клеток, у базы те же.

## Карта классов

К-01: чисто — pre_judge setup rc 0; B --catalog rc 0 (KLETKI 18 STABY 10); B --sintaksis rc 0 с pinned shellcheck; check_ceilings rc 0.
К-02: чисто — дифф реализует contracts/241:75–83 (И1–И5) и R-0589 дверь B; дверь A и кап C не тронуты (git diff --exit-code rc 0).
К-03: чисто — заменены ровно две клетки contracts/241:58–59 разделяющей парой; смешанные семьи сохранены; antiplacebo --scope check_zones rc 0, фикстур 42.
К-04: чисто — git diff --stat e27489188 a3fbba994 = три пути ЗОНА implementer (contracts/241:110); author = committer = implementer.
К-05: чисто — каждая строка приёмки исполнена с rc: B --repo/--model/--catalog/--origin-transition/--stabs/--sintaksis rc 0, context.py rc 0.
К-06: чисто — без валидатора B --sintaksis вернул rc 2 VALIDATOR_MISSING, а не красную клетку.
К-07: чисто — честный мир зелёный той же командой: B --repo . rc 0 KRASNYH 0; форма CI --incr на клоне с живым origin rc 0; недоступный/неполный реестр — прежний rc 1 missing-remote (origin-transition SECOND 1).
К-08: чисто — мутации escape-removed, basis-subshell и tracking-ref пойманы батареей 241 своими клетками; ветвь «ошибка ancestry/нет объекта» без клетки (мутация ancestry-error-open жива) — ОСТАТОК-1, residual по testFinding в очередь architect, production честен (E1 rc 1).
К-09: чисто — мои миры: merge, rename, tracking-ref, другая ветка origin, нет объекта, недоступный origin, %/CR/LF, пустое окно, full и --incr — все по И1–И3.
К-10: чисто — сверены rc, обе трубы и побайтное (с точностью до SHA) равенство stderr свежих входов с базой; кеш --incr проверен содержимым.
К-11: чисто — свидетели вне субъекта: собственные bare origin и одноразовые клоны; база получена отдельным clone.
К-12: чисто — грамматика ::warning:: сверена с каноном GitHub (%→%25 первым, CR, LF); самописного оракула нет.
К-13: н/п — секретов предмет не касается.
К-14: чисто — честные эквиваленты зелёные: опубликованный merge/rename rc 0; пустое окно rc 0; CI-форма rc 0 без предупреждений.
К-15: чисто — числа взяты из вывода моих прогонов: KLETKI 18 KRASNYH 0/7, STABY 10 ZHIVYH 0, фикстур 42, соседи 50/70/198, upload_pack_calls 3/3.
К-16: чисто — класс риска «обычный» соответствует диффу (понижается только тяжесть повторного аудита истории); остатки модели угроз — ОСТАТОК-строки выше, не укусили.
К-17: н/п — архитектура 188 и sourceCanon для предмета не объявлены (contracts/241:6).

## Не проверено

- Полный `bash scripts/check_zones.sh .` по всей истории (≈3054 с у Implementer241) не запускался, по ПРИЁМКЕ-СУДЬИ v2 это работа CI. Форма CI `--incr` исполнена.
- `check_sdacha.sh --run`, `check_spec_ready`, `check_provodka`, `check_precision_gate` — листы architect и critic, контракт не менялся; не перезапускались.
- PR-носитель #1671 и CI-шаг семьи — объём orchestrator, не судился.
- Среда: `verify_antiplacebo.sh` при `TMPDIR=<копия>/tmp/j` сообщил run-каталог `/tmp/verify_antiplacebo-*`, а не каталог внутри TMPDIR. Это свойство инструмента, на суд не влияет.
