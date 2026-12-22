accept
OBJECT=b08cc2ce0deaadb567ec7c292da847978f2e9f81
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=266; фаза=контракт v1; роль=critic; вызов=3; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit266d; SHA=b08cc2ce0deaadb567ec7c292da847978f2e9f81; предыдущий=Crit266c FAIL (К-05, вызов 2); исключение=повтор исправления доказанного дефекта 246

## Область и решение

Повтор ограничен закрытием К-05, последствиями дельты и адресными атаками задания. `git diff --stat edcf37152c68f0a08d8053a108f7878da2424287 b08cc2ce0deaadb567ec7c292da847978f2e9f81`: 6 файлов, 303 вставки, 128 удалений. Контракт меняет два условия, в батарее добавлены одна клетка и один стаб; инварианты не изменены. Дополнительный поиск по 400→429 связан с добавленной клеткой `validation-then-quota` и стабом `no-status` (исправление остатка Crit266c). Другие мутации — адресное задание суда, не новый полный проход.

К-05 закрыт: `contracts/266-sudi-kvota-imenovannyj-otkaz.md:35,59` теперь различает здоровую явно назначенную primary (completed), её 429 вне тира при здоровом fallback (failed без попытки и без квитка) и 429 маршрутной primary при здоровом fallback (completed на fallback). Эти же литералы соответственно в `cases.py` assigned-other, assigned-outside-quota и within-tier; явно назначенная glm при исчерпании — assigned-exhausted. Утверждение об исчерпании всех разрешённых 429 не распространяется на 400→429; эта клетка ожидает completed без квитка. Прежнего противоречия и другого противоречия для названных четырёх входов при сверке инвариантов, разрешённого набора, приёмки и угроз не обнаружено.

## Карта классов
К-01: чисто — `check_sdacha.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md --run` rc 0, двери 10, карта 17/17, дельта 3.
К-02: чисто — вход R-1233/V-0705; смены предмета в дельте нет.
К-03: чисто — `check_context.sh --forward` rc 0, pinned-мир ниже.
К-04: чисто — шесть файлов дельты в зоне architect.
К-05: чисто — контракта строки 35, 39–45, 59 и литералы cases.py; три исхода разведены, назначенная в тире покрыта assigned-exhausted.
К-06: чисто — вход прежний именованный отказ отсутствия runtime.
К-07: чисто — `--repo tmp/mut --case adversary/validation-then-quota` честный контроль rc 0, настоящий omp и loopback.
К-08: чисто — удаление проверки 429: новая клетка rc 1, сосед rc 0; `--stabs` исполнялся в сдаточном листе rc 0.
К-09: чисто — новые литералы cases.py, связка no-status и адресный контроль; К-08/К-09 вызова 1 признаны закрытыми в вызове 2.
К-10: чисто — новый вход проверяет child, HTTP, model_change и отсутствие квитка; адресный вывод ниже.
К-11: чисто — новые ожидания заданы до запуска литералами в cases.py: status, trace и receipt.
К-12: чисто — вход стандартные парсеры и исторические адаптеры.
К-13: н/п — фильтра секретов нет.
К-14: чисто — на удалённом предикате сосед not-quota остаётся зелёным; честный контроль новой клетки зелёный.
К-15: чисто — catalog 38/11, production 38/12, context 170/438/457, полный список ниже.
К-16: чисто — `check_threat_model.sh` rc 0, 3/6; риск и остатки прежние.
К-17: н/п — станционный маршрут, архитектура н/п.

## Команды и доказательства

Среда: `bash scripts/pre_judge.sh setup --repo "$PWD" --object b08cc2ce0deaadb567ec7c292da847978f2e9f81 --subject 266 --role critic` rc 0, OBJECT совпал, JUDGE_BRANCH=wip/266/critic. Тяжёлые команды последовательно через nice -n 10, TMPDIR внутри своей копии, shellcheck 0.11.0. Сдаточный лист, включая --model и --stabs: rc 0, сырой вывод `СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=3)`. Сам лист скрывает внутренний stdout, поэтому отдельный полный вывод --stabs здесь не присваивается: сохранённый architect `evidence.json` заявляет `STAB no-status CONTROL True NAMED_RED True HONEST_NEIGHBOR True` и `STABS 11 ZHIVYH 0`.

Отдельные последовательные команды: B266 --catalog rc 0 `CELLS 38 STABS 11`; B266 --sintaksis rc 0 `SYNTAX`; `check_context.sh` rc 0 `FROZEN_SOURCES 170 INTERSECTIONS 438 PINNED_TAGS 457`; `check_context.sh --forward` rc 0 те же числа, `HISTORICAL_CONTROL True OWN_FUTURE_TAG True FOREIGN_FUTURE_TAG True`; `check_spec_ready.sh` rc 0 `OK`; `check_provodka.sh --grammar` rc 0; `check_threat_model.sh` rc 0 `модель угроз: секция валидна (ЗАЩИЩАЕТ 3 буллет(ов), НЕ ЗАЩИЩАЕТ 6 буллет(ов))`; `check_precision_gate.sh` rc 0 `OK`. B266 --repo . rc 1 `CELLS 38 FAILURES 12`: RED ровно adversary/exhausted, critic/exhausted, critic-sol/exhausted, reviewer/exhausted, arbiter/exhausted, adversary/parent-sonnet, adversary/parent-opus, adversary/reset-unknown, adversary/manual-fallback, adversary/null-fallback, adversary/assigned-exhausted, adversary/effort-exhausted. Это исходный production до реализации, ожидаемый красный, не отказ контракта. У adversary/exhausted реально completed, terra→glm→sonnet, квитка нет; новая validation-then-quota GREEN.

Для всех следующих атак B266 = `bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh`, subject `tmp/mut` — собственный локальный клон со своей .git. Текст `reference.extension()` установлен в его production; каждая мутация заменяет ровно названную существующую операцию, не добавляет специальный фильтр. Выводы ниже — дословные строки реально выполненных отдельных команд и их rc.

1. Повтор Crit266c: удалена проверка `message.errorStatus !== 429` заменой соответствующего `if` на `if (false) return;`.
```
# честный контроль: B266 --repo tmp/mut --case adversary/validation-then-quota; rc 0
CELL adversary/validation-then-quota GREEN - {"child": "completed", "trace": ["gpt-terra", "glm", "sonnet"], "changes": ["gpt-terra", "glm", "sonnet"], "receipts": [], "parent_rc": 0, "requests": 3, "init_chain": {"primary": "stub-openai-codex/gpt-terra", "chain": ["stub-zai/glm"]}}
CELLS 1 FAILURES 0
# мутант: та же команда; rc 1
CELL adversary/validation-then-quota RED CHILD_RC,TRANSPORT_TRACE,MODEL_CHANGE_TRACE,NAMED_REFUSAL {"child": "failed", "trace": ["gpt-terra", "glm"], "changes": ["gpt-terra", "glm"], "receipts": [{"reason": "TIER_QUOTA_EXHAUSTED", "tier": "advisor", "role": "adversary", "retryAfterMs": "31561000"}], "parent_rc": 0, "requests": 2, "init_chain": {"primary": "stub-openai-codex/gpt-terra", "chain": ["stub-zai/glm"]}}
CELLS 1 FAILURES 1
# мутант, B266 --repo tmp/mut --case adversary/not-quota; rc 0
CELL adversary/not-quota GREEN - {"child": "completed", "trace": ["gpt-terra", "glm"], "changes": ["gpt-terra", "glm"], "receipts": [], "parent_rc": 0, "requests": 2, "init_chain": {"primary": "stub-openai-codex/gpt-terra", "chain": ["stub-zai/glm"]}}
CELLS 1 FAILURES 0
```
Честный сосед not-quota также отдельно запускался до мутации rc 0 с тем же результатом. Источник входа — поддерживаемые provider validation и quota, ошибочный механизм — удалённая существующая статус-проверка; красный результат предметный, не инфраструктурный.

2. Собственная мутация `const delay = wait ? wait[1] : 'unknown';` → `const delay = 'unknown';`:
```
# B266 --repo tmp/mut --case adversary/exhausted; rc 1
CELL adversary/exhausted RED NAMED_REFUSAL {"child": "failed", "trace": ["gpt-terra", "glm"], "changes": ["gpt-terra", "glm"], "receipts": [{"reason": "TIER_QUOTA_EXHAUSTED", "tier": "advisor", "role": "adversary", "retryAfterMs": "unknown"}], "parent_rc": 0, "requests": 2, "init_chain": {"primary": "stub-openai-codex/gpt-terra", "chain": ["stub-zai/glm"]}}
CELLS 1 FAILURES 1
# B266 --repo tmp/mut --case adversary/reset-unknown; rc 0
CELL adversary/reset-unknown GREEN - {"child": "failed", "trace": ["gpt-terra", "glm"], "changes": ["gpt-terra", "glm"], "receipts": [{"reason": "TIER_QUOTA_EXHAUSTED", "tier": "advisor", "role": "adversary", "retryAfterMs": "unknown"}], "parent_rc": 0, "requests": 12, "init_chain": {"primary": "stub-openai-codex/gpt-terra", "chain": ["stub-zai/glm"]}}
CELLS 1 FAILURES 0
```

3. Собственная мутация значения `role` в конструировании квитка → `role: 'adversary'`:
```
# B266 --repo tmp/mut --case critic/exhausted; rc 1
CELL critic/exhausted RED NAMED_REFUSAL {"child": "failed", "trace": ["gpt-terra", "glm"], "changes": ["gpt-terra", "glm"], "receipts": [{"reason": "TIER_QUOTA_EXHAUSTED", "tier": "apex-sol", "role": "adversary", "retryAfterMs": "31561000"}], "parent_rc": 0, "requests": 2, "init_chain": {"primary": "stub-openai-codex/gpt-terra", "chain": ["stub-zai/glm"]}}
CELLS 1 FAILURES 1
# B266 --repo tmp/mut --case adversary/exhausted; rc 0
CELL adversary/exhausted GREEN - {"child": "failed", "trace": ["gpt-terra", "glm"], "changes": ["gpt-terra", "glm"], "receipts": [{"reason": "TIER_QUOTA_EXHAUSTED", "tier": "advisor", "role": "adversary", "retryAfterMs": "31561000"}], "parent_rc": 0, "requests": 2, "init_chain": {"primary": "stub-openai-codex/gpt-terra", "chain": ["stub-zai/glm"]}}
CELLS 1 FAILURES 0
```
Обе собственные мутации пойманы адресными клетками; не утверждается, что для них отдельно прогонялась вся батарея.

## Остатки

СОВЕТ contracts/266-sudi-kvota-imenovannyj-otkaz.md:45,62 — после реализации обязательны станционные регрессы 129/215 и полная проводка; на этом OBJECT production не менялся, эти послереализационные прогоны не выполнялись. Ожидание orchestrator — cognitive-only, ловцы task/СУД-аудит и reviewer; потолок персоны orchestrator поднимает владелец отдельно. Fetch недоступен и не использовался, все нужные объекты были локально.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit266d` rc 0 при входе, после тяжёлых прогонов и перед записью вердикта; полный вывод последнего прогона:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit266d	b08cc2ce0deaadb567ec7c292da847978f2e9f81
critic	openai-codex/gpt-6.1-terra	allowed	Crit266d	b08cc2ce0deaadb567ec7c292da847978f2e9f81
```
