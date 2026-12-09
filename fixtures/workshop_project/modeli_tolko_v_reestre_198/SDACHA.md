# СДАЧА 198 — правка барьера R-0841 (чужая модель из живого реестра) + батарея-матрица «переставленный реестр»

Обещание: «чужая» модель клеток двери выводится ИЗ ЖИВОГО РЕЕСТРА (id любого
другого СЕМЕЙСТВА, чем семейства назначенных роли), не «primary другого
судьи»; реестр без чужих семейств — именованный статус N/A-реестр (строка
в выводе + счётчик итога), не IndexError и не молчаливое зелёное; новая
батарея-матрица держит свойство «перестановка реестра не краснит барьеры»
прогоном 186/198/222/173 на 4 перестановках судейских тиров в одноразовых
клонах своим .git. Наблюдение: прогоны настоящих барьеров на живом дереве,
одноразовых копиях реестра и клонах мира; ожидания — оракул в памяти
батареи (собственный разбор python) ДО вызова субъекта. Правка только в
зоне architect семьи 198 (probe.py, stabs/, matrix_reestra_198.sh) и текст
контракта v+1 по РАЗРЕШИЛ-ВЛАДЕЛЕЦ R-0841.

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/review/contracts-198-impl-v1.md

Воспроизведение отказа ДО правки (одноразовая копия, все судьи → @glm):
`--model` умирает трейсбеком `IndexError: list index out of range` в
c_door_verdict_foreign_fb (probe.py:629 v3 — выбор «чужой» из primary
судей `[...][0]`), перед этим ложная краснота door_spawn_foreign_refused
«нет чужой модели»; батарея 222 клеткой sosed-198-door-cells видела тот же
отказ. ПОСЛЕ правки тот же мир → `CELLS=30 FAILURES=0` rc 0.

Режимы семьи 198: --model / --stabs / --repo <корень> (замороженный
интерфейс батареи; --catalog/--sintaksis/context.py в семье отсутствуют —
правка R-0841 новых режимов не вводит, frozen-интерфейс сохранён).

ПРЕДЛАГАЕМЫЙ ШАГ CI (зона orchestrator, registry/ci-steps.tsv — файл не
правился; mint/gen_ci_steps --write за оркестратором):

    step	check:matrix-reestra-198-family-selftest	0	bash fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh

Вес 0 до первого замера окна (локальный замер полного прогона ~6 мин;
тяжёлый lane, последовательный). Замер ci-zamery — за оркестратором.

## Двери

- Model · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --stabs · 0 · 0
- Repo · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --repo . · 0 · 0
- Matrix · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh · 0 · 0
- Shellcheck-matrix · bash scripts/validate_std.sh bash fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh · 0 · 0
- Spec-ready · bash scripts/check_spec_ready.sh . contracts/198-modeli-tolko-v-reestre.md · 0 · 0
- Provodka-grammar · bash scripts/check_provodka.sh --grammar . contracts/198-modeli-tolko-v-reestre.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери листа зелёные (rc 0 в графе), СДАЧА одна в контракте, грамматика ПРОВОДКА guard-каналом, замороженная форма итоговой строки сохранена (клетка-сосед 222 парсит регэксом) · - · -
- К-02 · чисто · вход: слово владельца R-0841 (файл /tmp/dev-harness-verify/orch/R0841-razreshil.txt, строка 2 — contracts/198), задание m4533 п.1: правка барьера 198 + матрица; 186 v+1 — другой агент, не тронут (зона fixtures/workshop_project/architecture_steward_186/ без правок) · - · -
- К-03 · чисто · вход: чужие frozen-обязательства сохранены — клетки 222 (door_spawn_fallback_refused, door_spawn_foreign_refused, door_stale_primary, repo_door_judges) существуют и семантика 222 неизменна (объявленная → rc 0, необъявленная → rc 1); клетка 222 sosed-198-door-cells зелена на всех мирах матрицы · - · -
- К-04 · чисто · вход: все новые файлы в ЗОНА architect семьи 198; коммиты architect-identity; provenance — три коммита батареи + коммит контракта с РАЗРЕШИЛ-ВЛАДЕЛЕЦ · - · -
- К-05 · чисто · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --model · 0 · 0
- К-06 · чисто · вход: worlds/пустая выборка матрицы — именованный отказ/красное rc 1 (счётчики миров/прогонов печатаются, ноль отказ); отказы среды в клетках двери — rc 2 двери не тронуты · - · -
- К-07 · чисто · вход: барьеры гоняются против настоящих scripts/roles.ts, check_sud_model.sh, gen-harness.ts, workshop живого дерева и клона; стаб-двойники только в stabs/ · - · -
- К-08 · чисто · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --stabs · 0 · 0
- К-09 · чисто · вход: конформные входы покрыты — многосемейный реестр (чужая из реестра), все судьи на одном семействе (прежний IndexError-вход), реестр без чужих семейств (N/A-реестр именован), перестановки матрицы (4 формы); демаркация 019 в контракте · - · -
- К-10 · чисто · вход: клетки судят rc/stderr двери и вывод вывода батареи целиком (CELL…/NA-РЕЕСТР), не ref-строки · - · -
- К-11 · чисто · вход: оракул в памяти батареи (собственный разбор), ожидания снимаются до вызова субъекта; семейства матрицы — позиционно из реестра мира, литералов внешних моделей в коде нет · - · -
- К-12 · чисто · вход: git-факты — клон своим .git, перестановка правкой ТОЛЬКО config/agent_models.json; никакой самописной замены валидаторов · - · -
- К-13 · н/п · новых секретов/сетевых разрешений нет; батарея offline, ключи-заглушки только в поведенческих песочницах (как прежде) · - · -
- К-14 · чисто · вход: честная запись остаётся зелёной — вывод чужой из реестра на многосемейном реестре ЗЕЛЕН (клетка door_foreign_from_registry), N/A возникает только на реестре без чужих семейств и с именованной причиной; замороженная итоговая строка не изменилась (222 зелена) · - · -
- К-15 · чисто · вход: счёты из вывода команд — CELLS=30/STABS=18/REPO_CELLS=12/MATRIX_WORLDS=4 MATRIX_RUNS=20; census 6/19/18 сверен с деревом · - · -
- К-16 · чисто · вход: класс риска контракта (рисковый, подмена модели судьи) не расширен; N/A-реестр не расширяет разрешённый риск — клетка не исполняется громко, rc 0 только у честной двери на деградированном входе · - · -
- К-17 · н/п · правка батареи/стража CI, продуктовая модель ролей/writers/isolationKeys не меняются · - · -

## Дельта

- К-08 · клетка · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --stabs · 0 · 0
- К-09/К-14 · клетка · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --model · 0 · 0
- К-07 · канон/инструмент · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh · 0 · 0
