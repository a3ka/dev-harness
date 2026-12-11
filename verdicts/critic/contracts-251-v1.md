accept
OBJECT=9477e208e8fb4c853c71812089d9c8710be7d4f1
СУД: repo=dev-harness; предмет=251; фаза=контракт; роль=critic; вызов=2/2; сессия=Crit251b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=9477e208e8fb4c853c71812089d9c8710be7d4f1; предыдущий=Crit251a FAIL 840d10a7f; исключение=нет

## Область и решение

Scoped-повтор закрытия блока К-07/К-09 вызова 1 и зависимого регресса. `git diff 840d10a7f 9477e208e` rc0: production не менялся; изменения — rc0 запись/чтение модельного envelope, дополнительная cache-mixed-rc0 клетка, два адресных стаба, каталог, сдаточный лист, evidence и уточнение сохранённого канона в contracts/251-karta-preduprezhdenija-proboshenie.md:20. Существующие клетки не удалены и не ослаблены. Модель теперь кеширует любой rc0 с непустым stdout независимо от stderr, rc1 по-прежнему требует warning-only. Собственная прежняя атака mixed-rc0 зелёная с тёплым parser_exec=0, оба независимых нарушения записи/чтения ловятся новой клеткой; отказ rc2 по-прежнему не кешируется. Прежний блок закрыт без сужения обязательств. Прежний вердикт сохранён в contracts-251-v1-vyzov1-fail.md.

## Проверки

`bash scripts/pre_judge.sh setup --repo "$PWD" --object 9477e208e8fb4c853c71812089d9c8710be7d4f1 --subject 251 --role critic` — rc0. Запись суда проверена в HANDOFF ветви origin/wip/011/s1/orchestrator; автор исправления Architect251e, не Crit251b. След модели ниже.

Прогоны последовательно, соло, в `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 GIT_CEILING_DIRECTORIES="$PWD/tmp" VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700` (B — `bash fixtures/workshop_project/karta_preduprezhdenija_251/red_karta_preduprezhdenija_251.sh`):

- `bash scripts/check_sdacha.sh . contracts/251-karta-preduprezhdenija-proboshenie.md --run` rc0: двери=8 карта=17/17 дельта=2.
- `bash scripts/pre_critic.sh --repo "$PWD" contracts/251-karta-preduprezhdenija-proboshenie.md` rc0: дверь зелёная.
- `B --model` rc0: CELLS 17 FAILURES 0; cache-mixed-rc0 cold=2 warm=0, каналы одинаковы; cache-error rc2 и parser_exec=1 на каждом запуске.
- `B --stabs` rc0: STABS 8 ЖИВЫХ 0, у всех NAMED_RED True и HONEST_NEIGHBOR True; включая стабы записи и чтения mixed-rc0.
- `B --repo .` rc1: CELLS 17 FAILURES 12, ожидаемый production-before.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/251-karta-preduprezhdenija-proboshenie.md` rc0: OK.

## Собственные атаки

В одноразовом `tmp/critic251b_attack.py` без правки committed модели импортированы build/probe; `build.model` поочерёдно подменён через `build.replace(original(text), old, new)`: (1) печать warning заменена на pass, клетки warning-valid/clean; (2) убрано `and not tool_err` из historical-invalid, mixed-invalid/warning-invalid; (3) `startswith(SKIP_PREFIX)` заменён на `SKIP_PREFIX in err_line`, embedded-prefix/warning-invalid. Затем модель восстановлена, к `p.stderr += fault['stderr'].encode()` в адаптере добавлен `+ b'TOOL251_ERROR\\n'`, выполнена cache-valid. `env -i ... python3 -B "$PWD/tmp/critic251b_attack.py"` rc0. Сырой вывод:

```text
OBSERVED {"cell": "warning-valid", "errors": ["CHANNEL_BYTES"], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "", "parser_exec": 2}]}
RED warning-valid CHANNEL_BYTES
OBSERVED {"cell": "clean", "errors": [], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "", "parser_exec": 2}]}
CELLS 2 FAILURES 1
OWN_ATTACK no-forward FAILURES ['warning-valid']
OBSERVED {"cell": "mixed-invalid", "errors": ["RESULT_RC", "TOOL_REFUSAL", "TOOL_REASON", "WARNING_FORWARD"], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"e34cf7cb78c547916a06730dacf69637ed7c70f8\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\":\"a650de29f1a08c0582604bac1a14f8fcc1145218\",\"path\":\"verdicts/critic/contracts-362-v1.md\",\"reason\":\"карта 16 строк: нет: К-17\"}\n", "parser_exec": 2}]}
RED mixed-invalid RESULT_RC,TOOL_REFUSAL,TOOL_REASON,WARNING_FORWARD
OBSERVED {"cell": "warning-invalid", "errors": [], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"30f3f319639b87e4fc82f07105a777664c586767\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\":\"b3cdd95df896d7f94ca50a039c2a167f29988c52\",\"path\":\"verdicts/critic/contracts-362-v1.md\",\"reason\":\"карта 16 строк: нет: К-17\"}\n", "parser_exec": 2}]}
CELLS 2 FAILURES 1
OWN_ATTACK no-tool-err FAILURES ['mixed-invalid']
OBSERVED {"cell": "embedded-prefix", "errors": ["RESULT_RC", "TOOL_REFUSAL", "FALSE_WARNING"], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "context: ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"4df3bccc87431af7ef5338afdc1192ac1d944081\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\":\"6b785a46ed8639503199211f387438a8112b93ab\",\"path\":\"verdicts/critic/contracts-362-v1.md\",\"reason\":\"карта 16 строк: нет: К-17\"}\n", "parser_exec": 2}]}
RED embedded-prefix RESULT_RC,TOOL_REFUSAL,FALSE_WARNING
OBSERVED {"cell": "warning-invalid", "errors": [], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"b7cd0834793f1cd01638216534a691f190405673\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\":\"760127cae44ce36d1f3e3b6198aa276988bc03de\",\"path\":\"verdicts/critic/contracts-362-v1.md\",\"reason\":\"карта 16 строк: нет: К-17\"}\n", "parser_exec": 2}]}
CELLS 2 FAILURES 1
OWN_ATTACK substring FAILURES ['embedded-prefix']
OBSERVED {"cell": "cache-valid", "errors": [], "observed": [{"attempt": 0, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"55b3bec78d079fe04dba3610a2d1d2e2d34c77e8\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\n", "parser_exec": 2}, {"attempt": 1, "rc": 0, "stdout": "", "stderr": "ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {\"commit\": \"55b3bec78d079fe04dba3610a2d1d2e2d34c77e8\", \"path\": \"verdicts/critic/contracts-361-v1.md\", \"reason\": \"historical dependency skipped\"}\n", "parser_exec": 0}]}
CELLS 1 FAILURES 0
MIXED_RC0 []
```

## Карта классов

К-01: чисто — check_sdacha --run и pre_critic rc0; дельта-лист соответствует исследованному diff.
К-02: без изменений с вызова 1.
К-03: без изменений с вызова 1.
К-04: без изменений с вызова 1.
К-05: без изменений с вызова 1.
К-06: без изменений с вызова 1.
К-07: чисто — B --model rc0, собственная mixed-rc0 атака rc0, cold=2 warm=0.
К-08: чисто — три собственные мутации rc0 (каждая адресно красна, сосед зелёный), B --stabs rc0.
К-09: чисто — B --stabs rc0, новые мутации записи и чтения пойманы cache-mixed-rc0.
К-10: чисто — вход probe.cell и B --model: проверены каналы и число выполнений парсера.
К-11: без изменений с вызова 1.
К-12: без изменений с вызова 1.
К-13: без изменений с вызова 1.
К-14: чисто — B --stabs rc0, оба новых предиката имеют зелёный cache-valid.
К-15: чисто — check_sdacha rc0 и B --model/--stabs: 17 клеток и 8 стабов.
К-16: без изменений с вызова 1.
К-17: без изменений с вызова 1.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit251b` rc0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit251b	9477e208e8fb4c853c71812089d9c8710be7d4f1
critic	openai-codex/gpt-6.1-terra	allowed	Crit251b	9477e208e8fb4c853c71812089d9c8710be7d4f1
```

## Непроверенное и freeze

Повтор ограничен дельтой и зависимым регрессом; независимая повторная сверка всех frozen-блобов, отдельные регрессионные батареи 171/245 и полный повтор первого суда не выполнялись. Production ещё не реализован и после реализации требует предусмотренных контрактом проверок/CI/reviewer. До freeze необходимо слово владельца и остальные штатные двери; этот accept относится только к указанному OBJECT.
