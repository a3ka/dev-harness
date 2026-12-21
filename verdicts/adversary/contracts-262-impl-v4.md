accept
OBJECT=bb12a519bd5ae3b7f0a918e111934c7e7e11975a
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=262; фаза=реализация v2; роль=adversary; вызов=4; сессия=Adv262d; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=bb12a519bd5ae3b7f0a918e111934c7e7e11975a; предыдущий=Adv262c FAIL (К-09: станция меняет отказ BASE на разрешение; повтор исправления, 246); исключение=246.

## Повтор и узкая атака

На собственных мирах probe.World `nice -n 10 python3 -B tmp/j/route_probe.py` rc0: все 16 комбинаций присутствия четырёх GIT_*_PATHSPECS для station-unset совпали с BASE по rc, побайтным stdout/stderr, наличию маркера и факту изменения следа; 8 отказов rc2 с неизменённым следом и без маркера, 8 успехов rc0. Содержимое нового успешного следа — текущее время, оно между независимыми запусками не сравнивалось побайтно. Предыдущий К-09 закрыт на предъявленном воспроизведении и соседних комбинациях.

station-empty, station-explicit, station-explicit-profile, station-explicit-invalid-profile, station-explicit-profile-alias и project-green без профиля: BASE/OBJECT совпали по тем же наблюдениям для чистого окружения, для конфликтного ICASE+LITERAL и для того же конфликта с внешним HANDOFF_PROFILE=1. Чистые — rc0, конфликт — rc2 «NOT_IMPLEMENTED: нет HANDOFF.md», маркера нет. Профильные profile-main, profile-literal-safe-fresh, profile-literal-top-fresh и profile-alias: чистый, одиночные GLOB/ICASE/NOGLOB/LITERAL, конфликт ICASE+LITERAL и внешний HANDOFF_PROFILE=0 — rc0 с маркером. Таким образом safe-state и :(top), пробы Adv262a/b и маршрутные положительные соседи прошли.

`nice -n 10 python3 -B tmp/j/env_probe.py` rc0: git-wrapper, дающий rc127 только на ls-tree, в profile-main даёт rc2 «NOT_IMPLEMENTED: handoff: git не прочитал refs/heads/main:.harness/HANDOFF.md (rc 127)», маркера нет; честный сосед rc0. На станции ls-tree не вызывается, обе пробы rc0. При отсутствии внешнего HANDOFF_PROFILE Git-потомки не видели его; при внешнем экспортированном HANDOFF_PROFILE=1 у Bash сохраняется export-атрибут: ранние Git-потомки станции видят 1, после инициализации — 0; в профиле — 1. Внешнее значение не переключило маршрут; реальный Git и проверенные сценарии не изменили исход. Это наблюдение об окружении, не утверждение, что переменная никогда не экспортируется.

## Мутации production

В tmp/mut (`git clone --local --no-hardlinks`) по одной мутации от OBJECT, `nice -n 10 python3 -B tmp/j/mutations.py`, адресно B `--repo tmp/mut --case <клетка>`; общий rc0, ниже rc самого B. Станционный вызов g_literal вместо g: station-env-icase-literal и station-env-glob-noglob RED rc1, субъект ошибочно rc0 с маркером. Профильный ls-tree через обычный g: profile-literal-top-fresh и profile-env-glob RED rc1, субъект rc2. Профильный log через g: profile-literal-star-author RED rc1, субъект ошибочно rc0 с маркером; profile-env-glob GREEN rc0, поскольку обычный g с одиночным GLOB здесь не конфликтует. Инверсия маршрута: station-env-icase-literal и profile-literal-star-author RED rc1. Всегда станционный маршрут: станционная клетка GREEN rc0, profile-literal-star-author RED rc1. Всегда профильный: станционная клетка RED rc1, профильная GREEN rc0. Таким образом каждая неэквивалентная мутация поймана различающей клеткой, честные соседи проверены полной батареей.

## Контроли

Последовательно `nice -n 10` при TMPDIR=$PWD/tmp/j, PYTHONDONTWRITEBYTECODE=1 и закреплённом shellcheck: B --model: CELLS 148 FAILURES 0; полный B --stabs: CELLS 148 FAILURES 0, STABS 49 ZHIVYH 0; B --catalog: CELLS 148 STABS 49; B --sintaksis: SYNTAX; B --repo . --compat: все четыре исторические батареи BEFORE_RC 0 AFTER_RC 0 BYTE_EQUAL True, все три station-explicit-* BYTE_EQUAL True CONTROL True CANDIDATE True; check_context.sh: FROZEN_SOURCES 169 INTERSECTIONS 436; полный B --repo .: CELLS 148 FAILURES 0. Общая последовательность rc0; отдельные промежуточные rc оболочка не печатала.

## Граница и среда

sourceCanon не объявлен, архитектура 188 не применима. В НЕ ЗАЩИЩАЕТ нет строки с ловцом adversary. При testFinding=residual замечание только к проверке при честном production не блокирует. Узкий повтор не является полным новым судом. `git rev-parse HEAD` перед судом: OBJECT; ветка wip/262/adversary; `bash scripts/models_actual.sh --tsv --bind --session Adv262d` rc0 указала назначенную и фактическую terra на этом OBJECT. Fetch и push не выполнялись.
