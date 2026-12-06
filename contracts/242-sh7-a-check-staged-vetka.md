# Контракт 242 — SH-7 дверь A: страж «своя ветка wip/<NNN>/<автор>» (check_staged.sh) в предупреждение (SH7-A-CHECK-STAGED-VETKA)

СТАТУС: ЧЕРНОВИК-ЗАТРАВКА (bootstrap: `make_task --role architect` требует существующий `contracts/242-*.md` в дереве; текст контракта пишет architect).

ПРОДУКТ: станция

КЛАСС ЗАДАЧИ: кодовый (контракт + красные тесты одной пачкой; правка `scripts/check_staged.sh` и замена старых клеток этой двери в том же PR)

КЛАСС РИСКА (предложение владельцу слова): определяет architect с основанием по регламенту (страж касается изоляции записи в ветки; неизвестный класс = рисковый)

## Боль
Слово владельца V-0175, R-0589 (05.12.2026): «одобряю понижение дверей B и A (в порядке B → A, с удалением их старых батарей по одному PR на дверь); вариант C не трогаем — жёсткий кап кругов остаётся за владельцем».
Измеренная боль: страж 018 (`scripts/check_staged.sh:449-497`, предикат `has_own_wip` по ПОСЛЕДНЕМУ компоненту имени ветки) даёт ложные срабатывания на `wip/NNN/implementer-b`, `wip/NNN/architect-h`, `wip/NNN/<группа>/orchestrator`: ≥15 инцидентов (HANDOFF 15 строк, NABLIUDENIA 4, NABLIUDENIA_ARCHITECT 4, dver_brifa_203 1, forks/140 1; предметы 085/093/094/095/098/122/140/187/193/203/218; потери ~40/20/5 мин; две подмены identity owner); 06.12 отказ 018 остановил коммиты Architect239h, Implementer181b/180b/235w и merge-коммиты оркестратора.

## Рамка
Номер 242 выдан станцией (тег `id/CONTRACT/242`, строка реестра `025efda0d` в `origin/main`). Дверь B (контракт 241) — done/contracts/241/1.
Граница ЭТОГО предмета — ТОЛЬКО дверь A:
- `scripts/check_staged.sh:449-497`: отказ «вне своей ветки wip/» для чужой/похожей wip-ветки → предупреждение; жёстким остаётся коммит на `main` и detached HEAD;
- зона автора на staged (`check_staged.sh:960-963`) — НЕ ТРОГАТЬ;
- замена старых клеток этой двери в том же PR: `fixtures/check_staged/case_vetka_chuzhaja_wip.sh`, `case_vetka_pohozhaja_wip.sh` (держать hard: `case_vetka_rabochij_na_main.sh`, `case_vetka_detached.sh`);
ВНЕ предмета: дверь B (check_zones.sh), вариант C (`scripts/freeze_contract.sh` кап кругов критика — НЕ трогать), зона автора.

Опорные источники карты `Scout242DoorA`: `scripts/check_staged.sh:449-497`, `:960-963`; `scripts/zamok_predmeta.sh:1507-1508`; `scripts/gitw_preflight_071.sh:189-258`; `.githooks/pre-push:434-450,503-511`; `scripts/land_agent.sh:205-209`; `fixtures/dver_bugfiks_080/stub_s9.sh:221-259`; образец-предшественник — контракт 241 и батарея `fixtures/workshop_project/sh7_b_check_zones_241/`.
Рамку, «Существующее», frontier-варианты с оправданием болью, инварианты, зоны и красные тесты пишет architect по заданию станции.

## Незаполненные требования:
- текст контракта, инварианты, приёмка, ЗОНА/ПЕРЕСЕЧЕНИЕ, ПРОВОДКА и красные клетки — пишет architect по заданию станции.
