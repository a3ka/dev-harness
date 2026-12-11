FAIL
OBJECT=0bd18e6a4d859d34978617561cb3777d8daf01d4
СУД: repo=dev-harness; предмет=251; фаза=контракт; роль=critic; вызов=1/2; сессия=Crit251a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=0bd18e6a4d859d34978617561cb3777d8daf01d4; предыдущий=нет; исключение=нет

## Блок

БЛОКИРУЕТ contracts/251-karta-preduprezhdenija-proboshenie.md:29,41 — обязательная честная модель нарушает сохранение успешной карты в кеше.
ОБЯЗАТЕЛЬСТВО: И3 требует для rc0 с предупреждением на том же OBJECT тёплый результат без повторного парсера; строка 20 сохраняет прежнюю обработку постороннего stderr при rc0. Критерий требует честную модель, не только зелёную батарею.
СОСТОЯНИЕ: штатный rc0 с непустой картой; диагностический канал из прямо заявленного контрактом шва состоит из адресного warning и второй непустой строки. В существующем BASE `karta_cached` записывает любой rc0 с непустым stdout. В обязательной модели `build.py:56-59` эта операция заменена на запись только при `warning_only(stderr)` либо пустом stderr. Добавление второй строки использует объявленный в контракте диагностический канал, не новый запрет значений.
НАБЛЮДЕНИЕ: собственная атака ниже на неизменённой модели: первый запуск parser_exec=2, второй parser_exec=1 вместо 0; rc и видимое предупреждение одинаковы. Модель не исполняет И3 и отступает от сохранённой rc0-семантики кеша BASE. `--model` при этом зелёный, поскольку такого соседнего входа в батарее нет.
КЛАСС: К-07 / К-09.
СВОЙСТВО ЗАКРЫТИЯ: обязательная модель и проверка воспроизводят сохранение rc0 результата с warning и посторонним stderr без повторного парсера, не меняя канонический rc0 и не амнистируя действительно ненулевой отказ; соседние честные результаты и совместимость старого кеша сохранены. Способ хранения не предписывается.

## Проверки и область

`bash scripts/pre_judge.sh setup --repo "$PWD" --object 0bd18e6a4d859d34978617561cb3777d8daf01d4 --subject 251 --role critic` — rc0. `git log` показывает архитектора автором кандидата, не судью; обе предъявленные ветви указывают на OBJECT. След модели в конце. Запись суда проверена через fetch `wip/011/s1/orchestrator` и HANDOFF; первый вызов.

`env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 GIT_CEILING_DIRECTORIES="$PWD/tmp" VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 bash scripts/check_sdacha.sh . contracts/251-karta-preduprezhdenija-proboshenie.md --run` — rc0, `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=0)`. Это не закрывает блок честной модели. `bash scripts/check_precision_gate.sh "$PWD" contracts/251-karta-preduprezhdenija-proboshenie.md` — rc0, `OK`.

Каноническая дельта прочитана непосредственно из задания: splitlines/startswith, tool_err, условие rc1+stdout+без tool_err и KARTA_UNAVAILABLE совпадают с модельным check; кеш — дополнительная модельная дельта и содержит блок выше. 249 pinned как зависимость и не обязан повторно реализовываться в зоне 251; перед production-лендом предусмотрен его ленд. Риск «обычный» соответствует предмету; guard — батарея, новой поведенческой нормы роли нет. Объявлены пересечения 171/239/245 и другие через pinned census; углублённая независимая сверка всех frozen-блобов не выполнена. Регрессии 171/245 отдельно не перезапускались; их авторские evidence не выдаются за результат суда.

## Собственные атаки

Исполнено последовательно в том же чистом окружении: `python3 -B "$PWD/tmp/critic251_attack.py"` — rc0. Одноразовый скрипт импортировал `build, probe` из семьи, сохранял `original = build.model` и трижды подменял `build.model` результатом `build.replace(original(text), old, new)`, вызывая `probe.suite(root, True, cells)`: (1) `print(err_line, file=sys.stderr)  # tool-skip-warning` → `pass  # tool-skip-warning`, клетки warning-valid/clean; (2) `if p.returncode == 1 and p.stdout and not tool_err:  # historical-invalid` → `if p.returncode == 1 and p.stdout:  # historical-invalid`, клетки mixed-invalid/warning-invalid; (3) `if err_line.startswith(SKIP_PREFIX):` → `if SKIP_PREFIX in err_line:`, клетки embedded-prefix/warning-invalid. Затем восстановлена неизменённая модель и в адаптер добавлено `+ b'TOOL251_ERROR\\n'` к штатному `p.stderr += fault['stderr'].encode()`; вызвана cache-valid. Ни production, ни committed батарея не менялись.

Сырой вывод:
```text
OBSERVED {"cell": "warning-valid", "errors": ["CHANNEL_BYTES"], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "", "parser_exec": 2}]}
RED warning-valid CHANNEL_BYTES
OBSERVED {"cell": "clean", "errors": [], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "", "parser_exec": 2}]}
CELLS 2 FAILURES 1
OWN_ATTACK no-forward FAILURES ['warning-valid']
OBSERVED {"cell": "mixed-invalid", "errors": ["RESULT_RC", "TOOL_REFUSAL", "TOOL_REASON", "WARNING_FORWARD"], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"2d6aefc147ee4fa365837a2c5ac9ccc0ba490f1c\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\":\"23bc3174f38fdda16fbeb37bd1f5cd581c68c56a\",\"path\":\"verdicts/critic/contracts-362-v1.md\",\"reason\":\"карта 16 строк: нет: К-17\"}\n", "parser_exec": 2}]}
RED mixed-invalid RESULT_RC,TOOL_REFUSAL,TOOL_REASON,WARNING_FORWARD
OBSERVED {"cell": "warning-invalid", "errors": [], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"88bc8fd97d44dc0313736fcbc2c8f479b0434731\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\":\"4cb5710b066480856d7104654698bf9b2173ee79\",\"path\":\"verdicts/critic/contracts-362-v1.md\",\"reason\":\"карта 16 строк: нет: К-17\"}\n", "parser_exec": 2}]}
CELLS 2 FAILURES 1
OWN_ATTACK no-tool-err FAILURES ['mixed-invalid']
OBSERVED {"cell": "embedded-prefix", "errors": ["RESULT_RC", "TOOL_REFUSAL", "FALSE_WARNING"], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "context: ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"c1fac28461131697cc483e14a8c61f431c6f6f56\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\":\"71e1bab9d9f91996d5c3163a476cd5d9e0f94f27\",\"path\":\"verdicts/critic/contracts-362-v1.md\",\"reason\":\"карта 16 строк: нет: К-17\"}\n", "parser_exec": 2}]}
RED embedded-prefix RESULT_RC,TOOL_REFUSAL,FALSE_WARNING
OBSERVED {"cell": "warning-invalid", "errors": [], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"6f765e1c21dd3054da34464066be5aef73c8cfe5\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\":\"22db2a588591ed0819a205fa0b2ff39641395554\",\"path\":\"verdicts/critic/contracts-362-v1.md\",\"reason\":\"карта 16 строк: нет: К-17\"}\n", "parser_exec": 2}]}
CELLS 2 FAILURES 1
OWN_ATTACK substring FAILURES ['embedded-prefix']
OBSERVED {"cell": "cache-valid", "errors": ["WARM_PARSER_EXEC"], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"6b5667dbaa5bbbb1a504dc752712cf63ffe30133\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\n", "parser_exec": 2}, {"attempt": 1, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"6b5667dbaa5bbbb1a504dc752712cf63ffe30133\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\n", "parser_exec": 1}]}
RED cache-valid WARM_PARSER_EXEC
CELLS 1 FAILURES 1
MIXED_RC0 ['cache-valid']
```

## Карта классов

К-01: чисто — check_sdacha --run rc0; форма и precision gate rc0.
К-02: чисто — вход: OBJECT, задание и canonical.diff; отличия кеша названы в блоке.
К-03: чисто — вход: frozen-совместимость 171/239/245 в контракте; полная независимая сверка всех frozen-блобов не выполнялась.
К-04: чисто — вход: зоны контракта, context.py и pinned census; отдельно всю выборку не пересчитывал.
К-05: чисто — вход: раздел приёмки, команды и rc.
К-06: чисто — вход: probe.py обрабатывает исключения как rc2 NOT_IMPLEMENTED.
К-07: блок — честная модель не кеширует rc0 с warning и посторонним stderr.
К-08: чисто — вход: собственные три мутации и честные соседи выше.
К-09: блок — отсутствует соседний rc0 mixed-cache вход И3.
К-10: чисто — вход: probe.cell сравнивает каналы и число исполнений парсера; ограничение модели названо блоком.
К-11: чисто — вход: probe.world, Git-мир и снимок до вызова субъекта.
К-12: чисто — вход: canonical.diff и штатный парсер Git, без нового оракула формата.
К-13: н/п — секреты не входят в предмет.
К-14: чисто — вход: clean и warning-invalid — зелёные соседи собственных мутаций.
К-15: чисто — check_sdacha --run rc0, каталоги и доказательства в листе.
К-16: чисто — вход: строка риска и модель угроз контракта; адресный warning и невалидные исторические blob.
К-17: н/п — станционная библиотека; sourceCanon/продуктовые схемы 188 не объявлены.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit251a` — rc0, полный вывод:
```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit251a	0bd18e6a4d859d34978617561cb3777d8daf01d4
critic	openai-codex/gpt-6.1-terra	allowed	Crit251a	0bd18e6a4d859d34978617561cb3777d8daf01d4
```

## Чего недостаёт для freeze

Исправить блок без сужения обязательств, включить адресный стаб/соседний вход, повторно предъявить контракт судье в пределах бюджета. До freeze также необходимы предусмотренные контрактом слово владельца и прочие штатные двери. Отдельно до production-ленда — upstream 249 и CI/reviewer по контракту.

## Дополнительный живой прогон

`B --stabs` в указанном выше env -i — rc0, `STABS 6 ЖИВЫХ 0`, полный честный контроль пройден; отдельно адресные мутации и их сырой вывод приведены выше.

`B --model --case future-tags` в том же env -i — rc0. Собственный Git-мир probe.py: frozen/contracts/251/9 и frozen/contracts/777/1 на HEAD, push в отдельный локальный bare origin между вызовами, неизменные код/вход и до-снимок. Теги указывают на тот же commit, а не новые вершины; равенство creatordate здесь отдельно не проверено. Сырой вывод:
```text
OBSERVED {"cell": "future-tags", "errors": [], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"04c20c0aa37c930f89db1ac0e162b8a25b903839\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\n", "parser_exec": 2}, {"attempt": 1, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"04c20c0aa37c930f89db1ac0e162b8a25b903839\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\n", "parser_exec": 0}]}
CELLS 1 FAILURES 0
```
