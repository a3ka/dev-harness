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

Запуск листа (штатные швы 193 И3):
`SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 bash scripts/check_sdacha.sh "$PWD" contracts/198-modeli-tolko-v-reestre.md --run`.
Матрица сохраняет все перестановки и клетки; прямое воспроизведение
2026-12-10 заняло 317,49 с, поэтому умолчание 300 с не подходит.

К-01 Crit198b: при HOME/TMPDIR внутри копии клетка 186 `no_git` удаляла
собственную `.git`, после чего Git находил `.git` внешнего checkout:
вместо инфраструктурного rc 2 получался rc 1 CHECKOUT_NOT_AT_PR_HEAD.
С родительским env и тем же внутренним TMPDIR отказ сохраняется:
причина — граница Git-discovery, не HOME, LANG или git-конфиг.
Матрица теперь помещает временные миры под свой канонический scratch и
передаёт его Git через GIT_CEILING_DIRECTORIES. Контроль — существующие
клетки `no_git` (rc 2) и `l1_merge` (rc 0); батарея 186 не меняется.
Все записи остаются внутри копии; внешний TMPDIR не используется.

Повтор 2026-12-10, последовательно, `env -i` с PATH станции,
HOME=`$PWD/tmp/h`, TMPDIR=`$PWD/tmp/t`, LANG=C.UTF-8 и
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck:
матрица → `MATRIX_WORLDS=4 MATRIX_RUNS=20 FAILURES=0`, rc 0 (237,77 с);
`--model` → `CELLS=30 FAILURES=0`, rc 0;
`--stabs` → `STABS=18 CAUGHT=18`, rc 0;
`--repo .` → `REPO_CELLS=12 FAILURES=0`, rc 0.
`bash -n` и shellcheck матрицы, check_spec_ready (включая census),
check_provodka --grammar → каждый rc 0. Лист с указанными швами →
`СДАЧА: лист зелёный (двери=6 карта=17/17 дельта=5)`, rc 0 (838,13 с).
Адресный контроль `door_probe.py --model` с внутренним TMPDIR:
родительский env без ceiling → rc 1 (`no_git` красна);
чистый env с ceiling → rc 0 (`no_git` rc 2, `l1_merge` rc 0).



## Двери

- Model · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --stabs · 0 · 0
- Repo · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --repo . · 0 · 0
- Matrix · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh · 0 · 0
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
- К-15 · чисто · вход: счёты из вывода команд — CELLS=30/STABS=18/REPO_CELLS=12/MATRIX_WORLDS=4 MATRIX_RUNS=20; census 5/19/18 сверен с деревом · - · -
- К-16 · чисто · вход: класс риска контракта (рисковый, подмена модели судьи) не расширен; N/A-реестр не расширяет разрешённый риск — клетка не исполняется громко, rc 0 только у честной двери на деградированном входе · - · -
- К-17 · н/п · правка батареи/стража CI, продуктовая модель ролей/writers/isolationKeys не меняются · - · -

## Дельта

- К-01 · канон/инструмент · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --stabs · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --model · 0 · 0
- К-14 · клетка · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --stabs · 0 · 0
- К-07 · канон/инструмент · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh · 0 · 0
