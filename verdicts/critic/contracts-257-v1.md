accept
OBJECT=cb33d758e8b837424d54cde12f9f56637b68c7c6
СУД: repo=dev-harness; предмет=257; фаза=контракт v1; роль=critic; вызов=1; сессия=Crit257b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=cb33d758e8b837424d54cde12f9f56637b68c7c6; предыдущий=нет

## Решение

Блокирующего нарушения production-инварианта не установлено. Судится закоммиченный OBJECT, реализация отсутствует. Применяется judges.policy.testFinding=residual: недостаток только измерителя при честной реализации не превращается в FAIL; ловец reviewer. Секреты и реальные сетевые вызовы не использовались.

СОВЕТ contracts/257-stend-agent.md:62 — измеритель live не доказывает независимо все обещанные стадии. `live.py:49-99` принимает любое непустое `processes`, не проверяет наличие service-probe и password sign-in. При удалении существующего вызова `probe(c)` из модельного `live` и синтетических ответах его независимый live-измеритель выдаёт `MEASURED: AI_REPLY`, хотя service checks равны нулю (атака ниже). Это недостаток теста, а не наблюдённый дефект честной production: отдельная синтетическая батарея проверяет service check. Не считать пример реальным live. ОСТАТОК: независимое наблюдение service-probe и password sign-in live-измерителем; К-11; ловец reviewer, очередь architect.

## Карта классов

К-01: чисто — check_sdacha --run rc0, precision rc0.
К-02: чисто — вход: R-1007/R-1008/R-1011/R-1017, предпосылки contracts/257-stend-agent.md:453-463.
К-03: чисто — вход: frozen/contracts/254/4 и пересечения 257; RUNBOOK бэка требует hash-only.
К-04: чисто — context.py rc0; зоны и census contracts/257-stend-agent.md:66 далее.
К-05: чисто — вход: инварианты И1–И10 и команды приёмки, строки 33–64.
К-06: чисто — B --live без config rc2; B --repo до реализации rc1 SUBJECT_MISSING.
К-07: чисто — B --model rc0; реальный live оставлен внешней приёмке.
К-08: чисто — B --stabs rc0, 142 стаба, ZHIVYH 0; собственные две мутации различены ниже.
К-09: чисто — вход: cases.py, schema и budget-варианты на prepare/probe/live.
К-10: чисто — вход: cases.py наблюдает rc, файлы, внешние вызовы и turn identity.
К-11: чисто — вход: cases.py хранит ожидания до субъекта; остаток независимого live witness описан выше, ловец reviewer.
К-12: чисто — B --sintaksis rc0; JSON Schema/PyYAML и pinned schema.
К-13: чисто — вход: privacy-матрица семи процессных фаз и четырёх видов отказа; собственная утечка stderr красна.
К-14: чисто — B --model rc0, equivalent-json и budget lower соседи зелёные.
К-15: чисто — B --catalog и B --stabs: CELLS 150 STABS 142 ZHIVYH 0; verify EXACT_RED 150.
К-16: чисто — вход: рисковый класс, модель угроз и внешние host/accounting/операторские предпосылки.
К-17: н/п — станционная обвязка, продуктовая архитектурная модель не меняется.

## Проверки

Рабочая копия первоначально была detached на 01b4a3f; setup с OBJECT отказал rc1 JUDGE_OBJECT_MISMATCH. `git switch wip/257/critic` перевёл чистую копию на OBJECT, повтор `bash scripts/pre_judge.sh setup --repo "$PWD" --object cb33d758e8b837424d54cde12f9f56637b68c7c6 --subject 257 --role critic` rc0.

С системным TMPDIR, PYTHONDONTWRITEBYTECODE=1 и указанным shellcheck: `bash scripts/check_sdacha.sh . contracts/257-stend-agent.md --run` rc0, `СДАЧА: лист зелёный (двери=2 карта=17/17 дельта=0)`; `bash scripts/check_precision_gate.sh "$PWD" contracts/257-stend-agent.md` rc0 `OK`. `python3 -B fixtures/workshop_project/stend_agent_257/verify.py` rc0 последовательно исполнил:

```text
DOOR model RC 0 EXPECTED 0 MATCH True
DOOR stabs RC 0 EXPECTED 0 MATCH True
DOOR catalog RC 0 EXPECTED 0 MATCH True
DOOR syntax RC 0 EXPECTED 0 MATCH True
EXACT_RED 150 EXPECTED 150
DOOR repo-red RC 1 EXPECTED 1 MATCH True
DOOR installation-before RC 1 EXPECTED 1 MATCH True
DOOR live-without-env RC 2 EXPECTED 2 MATCH True
DOOR context RC 0 EXPECTED 0 MATCH True
DOOR hygiene RC 0 EXPECTED 0 MATCH True
DOOR ceilings RC 0 EXPECTED 0 MATCH True
DOOR spec RC 0 EXPECTED 0 MATCH True
DOOR grammar RC 0 EXPECTED 0 MATCH True
DOOR threat RC 0 EXPECTED 0 MATCH True
DOOR precision RC 0 EXPECTED 0 MATCH True
AUTHOR_CHECK_FAILURES 0
```

B — `bash fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh`; имена model/stabs/catalog/syntax/repo-red/installation-before/live-without-env соответствуют B --model/--stabs/--catalog/--sintaksis/--repo ./--installation/--live. Остальные двери — context.py, hygiene.sh, check_ceilings, check_spec_ready, check_provodka --grammar, check_threat_model и check_precision_gate. Evidence после прогона восстановлено к OBJECT. `git diff 6455206cc cb33d758e --stat` и цепочка авторов проверены; изменение бюджета не удаляет privacy-матрицу. Внешний RUNBOOK бэка подтверждает SHA256-only, транспорт агента — только корневой path.

## Атаки

`python3 -B tmp/j/critic_mutations.py` rc0; одноразовые копии reference.py: (1) существующее условие вывода stderr изменено на безусловное при активной фазе, (2) существующий переход receipt-green сделан безусловным. Каждая проверена с соседним prepare, исходная модель не менялась. Сырой вывод:

```text
stderr attack privacy-up-status ['PRIVATE_DIAGNOSTIC_DISCLOSED', 'RC_OR_CLOSED_OUTPUT'] neighbor prepare []
receipt attack pending-receipt ['RC_OR_CLOSED_OUTPUT'] neighbor prepare []
```

`python3 -B tmp/j/live_witness_attack.py` rc0: в одноразовом репозитории поставлена копия reference.py с заменой существующего `probe(c)` на `pass`; внешний процесс/HTTP заменены World из cases.py, остальное — настоящий live.run. Сырой вывод:

```text
MEASURED: AI_REPLY
live_rc 0 service_checks 0
```

`python3 -B tmp/j/tag_attack.py` rc0: в отдельном локальном Git-клоне без изменения кода, входа и context.json добавлены теги frozen/contracts/257/999 и frozen/contracts/254/999 на HEAD. До и после context.py: rc0, `FROZEN 233 SOURCES 147 INTERSECTIONS 367 MISSING 0 EXTRA 0`, полный stdout и stderr побайтно равны, `SAME_RC_STDOUT_STDERR True`. Census читает конкретные commit/blob из context.json, не дату; случай равной creatordate 223 не относится к этой границе. Тест сравнивал также все напечатанные DONE_OWNER строки.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit257b` rc0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit257b	cb33d758e8b837424d54cde12f9f56637b68c7c6
critic	openai-codex/gpt-6.1-terra	allowed	Crit257b	cb33d758e8b837424d54cde12f9f56637b68c7c6
```

## Не проверено

Реальные AGENT-HOST, PG grants, операторские budgets, ключ, пароль и --live: внешние поставки отсутствуют, синтетика не подтверждает их. Регресс 254 после будущей реализации и живой ответ — будущая приёмка, не результат этого суда. Надёжность независимого live-свидетеля требует рассмотрения указанного остатка до live.
