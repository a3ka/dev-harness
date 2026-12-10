# СДАЧА 186 v+1 (R-0841) — разрешимость тира/фолбека хранителя

Предмет: клетки tier/fallback steward-arch судят разрешимость назначения из
реестра (`roles → tiers → '@семейство' → models[семейство] = непустая версия`),
не значение `@gpt-sol`/`@gpt-astra`; литералы внешних моделей в клетках запрещены
(правило 17); честный мир наследует назначение реестра источника. Изменены ТОЛЬКО
файлы ЗОНА architect: `contracts/186-hranitel-arhitektury.md` (текст v+1 с дословной
строкой РАЗРЕШИЛ-ВЛАДЕЛЕЦ R-0841 в коммите) и батарея
`fixtures/workshop_project/architecture_steward_186/probe.py`. Реестр, роли, скрипты
и производные `.omp/` не тронуты: живое дерево разрешает тир хранителя
(`node scripts/roles.ts --resolve-model architecture-steward` → rc 0,
`steward-arch openai-codex/gpt-6.1-sol openai-codex/gpt-6-astra false`), поэтому
`--repo .` зелёный — краснота «ровно на новых клетках» предъявлена A/B на
переставленном реестре (ниже, К-14), где СТАРАЯ батарея красна ровно клетками
tier/fallback, новая зелёная.

Дельта клеток: `tier`/`fallback` переписаны на разрешимость (пин значения удалён);
новая клетка `live_preserved` (наследование назначения); мутанты значения
`tier_astra`/`wrong_fallback` удалены (смена разрешимого семейства — конформная
перестановка); новые стабы `tier_unresolvable`, `fallback_family_missing`,
`zashito_value` — каждый ловится своей клеткой (Н-39: дефект наблюдаем на входе
привязки). Счёт из прогонов: `--model` 21 ok / 0 красных, rc 0; `--stabs` 34 caught
/ 0 ZHIV, rc 0; `--repo .` 21 ok / 0 красных, rc 0.

## Двери

- батарея-модель · bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --model · 0 · 0
- батарея-стабы · bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --stabs · 0 · 0
- батарея-живое-дерево · bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo . · 0 · 0
- готовность-контракта · bash scripts/check_spec_ready.sh . contracts/186-hranitel-arhitektury.md · 0 · 0
- проводка-грамматика · bash scripts/check_provodka.sh --grammar . contracts/186-hranitel-arhitektury.md · 0 · 0
- гейт-до-суда · bash scripts/pre_critic.sh contracts/186-hranitel-arhitektury.md · 0 · 0

## Карта классов

- К-01 · чисто · bash scripts/pre_critic.sh contracts/186-hranitel-arhitektury.md · 0 · 0
- К-02 · чисто · вход: слово владельца R-0841 (/tmp/dev-harness-verify/orch/R0841-razreshil.txt, строка 1 — в теле коммита правки контракта дословно) и задание /tmp/dev-harness-verify/orch/task-186-198-arch.md часть 186 · - · -
- К-03 · чисто · вход: 198 §Существующее п.1 — 186 читает реестр по СВОЕМУ замороженному интерфейсу, дрейф цепочек исключён парами батарей; дверь L1 и её клетки не тронуты · - · -
- К-04 · чисто · вход: diff пачки — только contracts/186-hranitel-arhitektury.md и fixtures/workshop_project/architecture_steward_186/{probe.py,SDACHA.md}; реестр/роли/скрипты/.omp неизменны · - · -
- К-05 · чисто · вход: каждая строка приёмки v+1 несёт команду и rc (red_architecture_186.sh --model/--stabs/--repo . → rc 0) · - · -
- К-06 · чисто · вход: дверь батареи DOOR_INFRA_ERROR rc 2 (no_git, shallow_clone) — отказ среды ≠ красная клетка, заморожено и не изменено · - · -
- К-07 · чисто · bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo . · 0 · 0
- К-08 · чисто · bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --stabs · 0 · 0
- К-09 · чисто · вход: клетки tier/fallback прогоняют КАЖДОЕ семейство реестра мира на месте модели/фолбека (перестановки, включая GLM/Opus); live_preserved судит дословное наследование · - · -
- К-10 · чисто · вход: батарея печатает ok/KRASNO/caught с именованной причиной по каждой клетке и стабу; счёты в шапке листа из вывода · - · -
- К-11 · чисто · вход: оракул в памяти батареи до вызова субъекта (правило 8): ожидания снимаются из реестра мира в память, диск субъекта как истина не перечитывается · - · -
- К-12 · чисто · вход: разбор ссылки '@семейство' в батарее — одна функция _resolvable; канонический резолвер 198 scripts/roles.ts остаётся единственной точкой резолва для потребителей · - · -
- К-13 · н/п · предмет не оперирует секретами и наружными строками учётных данных · - · -
- К-14 · чисто · вход: A/B на одноразовом клоне с переставленным реестром (steward-arch и судьи на GLM/Opus): СТАРАЯ батарея rc 1, красны РОВНО tier и fallback; НОВАЯ rc 0 во всех трёх режимах, ZHIV=0 — конформная перестановка зелёная, ложная краснота значения устранена · - · -
- К-15 · чисто · вход: числа листа (21 ok / 34 caught / 0 ZHIV / 2 красных старой батареи) — из прогонов, сырой вывод в докладе автора · - · -
- К-16 · чисто · вход: класс риска контракта прежний (рисковый, авторизация); ЗАЩИЩАЕТ дополнен пунктом о пине значения, НЕ ЗАЩИЩАЕТ неизменен · - · -
- К-17 · н/п · предмет — норма и батарея харнесса, раздел «Архитектура 188» контрактом 186 не заводился · - · -

## Дельта

- К-08 · клетка · bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --stabs · 0 · 0
- К-12 · канон/инструмент · bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --model · 0 · 0
- К-14 · клетка · bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo . · 0 · 0
