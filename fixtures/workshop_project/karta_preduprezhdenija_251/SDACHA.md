# СДАЧА 251 — предупреждения карты

Шов — CLI текущего lib_klass_nahodki.py, настоящий Git и штатный парсер. Адаптер исполняет настоящий парсер и меняет только каналы/rc процесса; не генерирует карту. Интеграционный real-reference использует upstream-модель frozen 249 и реальные недекодируемые исторические байты: BASE ещё не содержит production 249. Производственный ленд 249 — зависимость сквозного ленда 251, не скрытая реализация чужого предмета. Модель накладывается на текущую закреплённую базу, сохраняет negative-кеш 245 и бюджет 1500; старый файл stable/23 целиком не переносится.

## Двери

- Model · bash fixtures/workshop_project/karta_preduprezhdenija_251/red_karta_preduprezhdenija_251.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/karta_preduprezhdenija_251/red_karta_preduprezhdenija_251.sh --stabs · 0 · 0
- Production-before · bash fixtures/workshop_project/karta_preduprezhdenija_251/red_karta_preduprezhdenija_251.sh --repo . · 1 · 1
- Catalog · bash fixtures/workshop_project/karta_preduprezhdenija_251/red_karta_preduprezhdenija_251.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/karta_preduprezhdenija_251/red_karta_preduprezhdenija_251.sh --sintaksis · 0 · 0
- Census · fixtures/workshop_project/karta_preduprezhdenija_251/context.py · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/251-karta-preduprezhdenija-proboshenie.md · 0 · 0
- Provodka-grammar · bash scripts/check_provodka.sh --grammar . contracts/251-karta-preduprezhdenija-proboshenie.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py — последовательное чистое окружение, evidence.txt/json с rc каждой двери; pre_critic запускает orchestrator · - · -
- К-02 · чисто · вход: task-251-architect.md, canonical.diff stable/22→23 и И1–И4; production-краснота не замаскирована · - · -
- К-03 · чисто · вход: раздел совместимости — 171/245 пустой stderr уточнён до отсутствия настоящей ошибки; R-0843/V-0408 «в», 239 ключ/целостность сохранены · - · -
- К-04 · чисто · вход: context.py/context.json фиксируют frozen-зоны, полный адрес production только implementer; CI только orchestrator · - · -
- К-05 · чисто · вход: раздел приёмки — каждая нога имеет команду/rc; после freeze не объявлено уже выполненным · - · -
- К-06 · чисто · вход: probe.main — runtime/Git/модельная замена/traceback → NOT_IMPLEMENTED rc2, не RED · - · -
- К-07 · чисто · вход: probe.world/ADAPTER/upstream249 — настоящий CLI/Git/parser; upstream 249 в интеграционной клетке назван явно · - · -
- К-08 · чисто · вход: build.LINKS — адресные мутации с собственным различающим входом и честным соседом, полный контроль до стабов · - · -
- К-09 · чисто · вход: каталог CELLS — rc0/rc1/rc2, stdout есть/нет, warning/error/mixed/неточный префикс, positive/negative warm, чужой блок, реальные ссылки · - · -
- К-10 · чисто · вход: probe.cell — полные каналы честных исходов, warning ровно отдельной строкой, именованный отказ и parser-exec, HEAD/index/ledger/байты · - · -
- К-11 · чисто · вход: expectation и before хранятся до CLI в памяти; отдельные Git-миры, source.json pinned; будущие теги не оракул · - · -
- К-12 · чисто · вход: штатная грамматика карт, Git plumbing, ast/bash-n/shellcheck; warning — точный канонический префикс без второго JSON-парсера · - · -
- К-13 · н/п · вход: только синтетические данные, секреты не читаются и не выводятся · - · -
- К-14 · чисто · вход: clean/warning-valid/warning-invalid/blank-lines и честные соседи build.LINKS, отрицательные каналы не перекрашивают допустимые · - · -
- К-15 · чисто · вход: --catalog считает CELLS/LINKS; context.py выводит непустые SOURCES/INTERSECTIONS/MISSING/EXTRA; итоговые числа из evidence · - · -
- К-16 · чисто · вход: обычный класс диагностики; доверенный producer может подделать разрешённый префикс, ловец 249/reviewer; пропуск неизвестных классов адресно предупреждён · - · -
- К-17 · н/п · вход: продуктовые операции/writers/sourceCanon 188 не объявлены, инструмент станции · - · -

## Воспроизведение

`python3 -B fixtures/workshop_project/karta_preduprezhdenija_251/verify.py --capture` — только авторское закрепление source/context/пересечений. Обычная context.py не переснимает новые refs и не пишет. `verify.py` — последовательные команды в эквивалентном env -i с PATH, HOME=<cwd>/tmp/h, TMPDIR=<cwd>/tmp/t, LANG=C.UTF-8 и pinned shellcheck. `verify.py --regressions` — старые семьи 171/245, по одной. Полные каналы/rc — evidence.txt/json и evidence-regressions.txt/json. До production переносить красную дверь в CI нельзя; полный check_provodka до подключения guard ожидаемо rc1, не выполненный done. После реализации строку Production-before меняют на Production-after rc0 уполномоченным изменением листа; production-обещание не ослабляется.

## Наблюдение процесса

Кандидат в общий main-журнал без А-номера: задание предлагает переносить каноническую дельту только check(), но текущий positive-cache теряет stderr, а negative-cache отвергает warning и повторяет парсер. Цена предотвращена чтением karta_cached/negative_razbor до авторской пачки; источник — BASE scripts/lib_klass_nahodki.py и task-251-architect.md; класс конструкции/раздачи. Закрыто предъявлениями обоих warm-путей и сохранением результата в том же кеше. Общий NABLIUDENIA_ARCHITECT.md дополняется только в main, не в этой wip-ветке. Нового отдельного предмета не нужно: сохранение warning в кеше прямо дано заданием 251.

## Выполненные авторские прогоны

`verify.py` и затем `verify.py --regressions` исполнены последовательно в чистом окружении: оба rc0 UNEXPECTED 0. Полные каналы — evidence.txt/json и evidence-regressions.txt/json.

| Команда | rc | Наблюдение |
|---|---:|---|
| B --model | 0 | CELLS 16 FAILURES 0 |
| B --stabs | 0 | STABS 6 ЖИВЫХ 0; каждый NAMED_RED True / HONEST_NEIGHBOR True |
| B --repo . (Production-before) | 1 | CELLS 16 FAILURES 11 |
| B --catalog | 0 | CELLS 16 STABS 6 |
| B --sintaksis | 0 | SYNTAX 0 |
| context.py | 0 | FROZEN 227 SOURCES 138 INTERSECTIONS 326 MISSING 0 EXTRA 0 |
| check_spec_ready | 0 | OK |
| check_provodka --grammar | 0 | пустые каналы |
| check_sdacha --run | 0 | двери=8 карта=17/17 дельта=0 |
| check_provodka (полный done-гейт) | 1 | guard не подключён — предусмотренная задача orchestrator после реализации |
| 171 --repo . | 0 | KLETKI=71 ZELENYE=71 KRASNYE=0 |
| 245 --repo . | 0 | CELLS 37 FAILURES 0 |

Production-before красен ровно на warning-valid, warning-invalid, mixed-invalid, warning-rc2-empty, warning-rc2-stdout, blank-lines, other-blob-blocks, cache-valid, cache-invalid, future-tags, real-reference. Реальный источник ссылки сохраняет блок К-06, но текущий consumer теряет его upstream warning; отрицательные tool-error/неточный префикс/cache-error уже сохраняют прежний отказ. Кэш-клетки честной модели: cold parser_exec=2, warm=0 при побайтно прежних каналах; cache-error повторяет parser_exec=1 и rc2, не кешируется.

Независимые единицы подсчёта: --catalog считает данные CELLS/LINKS; --model/--stabs реально исполняют клетки/адресные пары и печатают свои итоги. Источники frozen-пересечений потребителя — 171, 239, 245. Production, прежние семьи, CI и роли в авторской пачке не менялись. pre_critic/freeze/суд не запускались; полного зелёного done до CI-проводки нет. Неясностей инженерной реализации нет; нужны предусмотренные production/CI/суды и upstream-ленд 249.
