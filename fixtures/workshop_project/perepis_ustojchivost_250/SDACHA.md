# СДАЧА 250 — устойчивость переписи 235

Шов — настоящий python3 context.py 235 в самостоятельном Git-world. Model — адресная дельта к BASE, не production-патч. Вариант Г = исторический снимок refs/OID + forward-сверка новых пересечений в новом frozen-блобе. Полномочие на замену live-evidence 235 и узкую implementer-зону запрошено в forks/250-snimok-forward.md; слово не выдумано, freeze не объявлен.

Свойства модели и наблюдения: stdout честных миров задан literal-байтами (2 источника/2 пересечения; после явного честного --write — 3/3), отрицательные rc/причины известны до вызова. Полный readonly-fingerprint файлов/refs/индекса сохранён в памяти до субъекта. Диск субъекта не перечитывается как истина ожиданий. Первоначальный --write — действие проверяемого CLI по подготовке комплекта, не оракул исхода обычной проверки. Все временные Git-миры имеют свой .git под <cwd>/tmp и GIT_CEILING_DIRECTORIES; внешний origin/frozen установки не участвует в их решении.

## Двери

- Model · bash fixtures/workshop_project/perepis_ustojchivost_250/red_perepis_250.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/perepis_ustojchivost_250/red_perepis_250.sh --stabs · 0 · 0
- Repo-before · bash fixtures/workshop_project/perepis_ustojchivost_250/red_perepis_250.sh --repo . · 1 · 1
- Catalog · bash fixtures/workshop_project/perepis_ustojchivost_250/red_perepis_250.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/perepis_ustojchivost_250/red_perepis_250.sh --sintaksis · 0 · 0
- Census · fixtures/workshop_project/perepis_ustojchivost_250/context.py · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/250-perepis-ustojchivost.md · 0 · 0
- Provodka-grammar · bash scripts/check_provodka.sh --grammar . contracts/250-perepis-ustojchivost.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: verify.py — последовательные env -i двери с собственными HOME/TMPDIR; ожидаемая краснота production не выдаётся за реализацию; pre_critic запускает orchestrator · - · -
- К-02 · чисто · вход: task-250-arch.md — варианты А/Б/В/Г, исторический снимок, новое пересечение со строкой/без строки, старый ref, честный --write и полный регресс 235 · - · -
- К-03 · чисто · вход: forks/250-snimok-forward.md — адресная замена только live-evidence 235, прежние И1–И6 и immutable block сохраняются; freeze до слова не заявлен · - · -
- К-04 · чисто · вход: context.py/census — pinned commit/blob/sha256 и симметричные MISSING/EXTRA; четыре production-файла отдельно в зоне implementer, чужая семья неизменна · - · -
- К-05 · чисто · вход: И1–И4 и rc-команды контракта; raw evidence сохраняет ожидаемый/фактический rc каждой двери · - · -
- К-06 · чисто · вход: GIT_WORLD/SETUP_WRITE/SUBJECT_TOOL_FAILURE/SYNTAX/PINNED_BASE_MISSING → rc2; только известный предметный отказ принимается как отрицательный контроль · - · -
- К-07 · чисто · вход: реальный Git init/commit/tag/delete/retag и настоящий CLI; --model та же батарея, production не подменён референсом · - · -
- К-08 · чисто · вход: build.LINKS с NAMED_RED/HONEST_NEIGHBOR; --stabs сначала весь честный контроль, затем собственное предъявление каждого стаба · - · -
- К-09 · чисто · вход: CELLS — непересечение/пересечение/строка/комментарий/чужой путь, старый ref удалён/переписан, собственная поздняя версия, future-pair, явный write, canonical block · - · -
- К-10 · чисто · вход: ожидаемые rc/отдельные каналы и неизменность всех файлов/refs/индекса; счётчик без содержания не является оракулом · - · -
- К-11 · чисто · вход: literal-ожидания и before-fingerprint до субъекта; source.json/context.json собственной семьи закреплены в Git-объектах BASE, не live origin · - · -
- К-12 · чисто · вход: стандартный JSON Schema для ref→OID, прежний формат ЗОНА/ПЕРЕСЕЧЕНИЕ и existing overlaps; bash -n/shellcheck/ast/compile, самописный парсер нового формата не заводится · - · -
- К-13 · н/п · вход: сеть/секреты батарее не нужны, Git-миры синтетические и отдельные; внешние токены не читаются · - · -
- К-14 · чисто · вход: clean/new-unrelated/new-overlap-declared/honest-write — честные соседи запретов; строка с правильным полем зелена, комментарий/чужой путь красны · - · -
- К-15 · чисто · вход: --catalog считает CELLS/LINKS; context.py симметрично сверяет порождённые строки с контрактом и печатает непустой объём/MISSING/EXTRA · - · -
- К-16 · чисто · вход: инструмент CI обычного риска; семантическая полномочность оговорки за critic/reviewer/владельцем, не выведена из наличия строки · - · -
- К-17 · н/п · вход: продуктовые операции/writers/isolationKeys 188 не объявлены, инструмент станции · - · -

## Воспроизведение

`python3 -B fixtures/workshop_project/perepis_ustojchivost_250/verify.py` запускает запрошенные проверки СОЛО последовательно в env -i: PATH станции, LANG=C.UTF-8, HOME=<cwd>/tmp/h, TMPDIR=<cwd>/tmp/t, pinned shellcheck 0.11.0, SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700. Raw каналы и rc — evidence.txt/evidence.json. Отдельный `--regressions` исполняет полный неизменённый 235 --repo . тем же чистым окружением и пишет evidence-regressions.txt/json. Ожидаемые rc листа — контракт прогона, не утверждение о неисполненных проверках; фактические результаты сообщаются raw evidence и докладом автора.

## Наблюдение процесса

Кандидат в общий main-журнал без А-номера: задание требует одновременно устойчивый исторический снимок и отказ на новом необъявленном пересечении. Простая изоляция от всех новых тегов удовлетворяет только первой половине и делает защиту плацебо. Закрыто конструкцией Г: два разных направления доказательства, pinned старое свидетельство и forward-строка НОВОГО frozen-блоба; цена предотвращена до суда. Источник task-250-arch.md и context.py235; класс конструкции. Общий NABLIUDENIA_ARCHITECT.md не меняется в wip по правилу общего журнала. Во время авторской правки неверные номера строк повредили cell(); tool выдал syntax warning, регион перечитан и исправлен до сдачи. Это повтор А-128, не новое расширение предмета.

## Выполненные авторские прогоны

Последовательный verify.py в указанном чистом окружении: rc0, UNEXPECTED 0. Полные каналы — evidence.txt/json.

| Команда | rc | Наблюдаемый итог |
| --- | ---: | --- |
| B --model | 0 | CELLS 12 FAILURES 0 |
| B --stabs | 0 | STABS 3 ЖИВЫХ 0; каждый NAMED_RED True / HONEST_NEIGHBOR True |
| B --repo . | 1 | CELLS 12 FAILURES 3; RED только new-overlap-declared, own-later, future-pair |
| B --catalog | 0 | CELLS 12 STABS 3; все концы LINK существуют |
| B --sintaksis | 0 | SYNTAX 0 |
| context.py | 0 | FROZEN 223 SOURCES 135 INTERSECTIONS 328 MISSING 0 EXTRA 0 |
| check_spec_ready | 0 | OK |
| check_provodka --grammar | 0 | пустые каналы |
| check_sdacha --run | 0 | двери=8 карта=17/17 дельта=0 |
| check_provodka (done) | 1 | guard не подключён; ожидаемая предпосылка orchestrator после реализации |

Полный done-гейт не объявляется зелёным и не обходится: production до freeze намеренно красен, CI подключает свой исполнитель после реализации. pre_critic/суд/freeze не запускались. Первая форма Census в листе содержала `python3 -B`, не входящий в алфавит check_sdacha; заменена штатным исполняемым путём context.py до окончательной зелёной сдачи, без изменения обязательства.

Полный неизменённый регресс 235: `verify.py --regressions` → rc0 UNEXPECTED 0; `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo .` → rc0, CELLS=376 KRASNYE=0, 442.94 с. Raw stdout/stderr/rc — evidence-regressions.txt/json. Это проверка closure-предмета, не подмена будущего зелёного context.py235.
