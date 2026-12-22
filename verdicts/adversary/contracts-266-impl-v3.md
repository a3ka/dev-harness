accept
OBJECT=a217d00c1d8e21c1f401b150d7691a5c17dd151a
СУД: repo=dev-harness; предмет=266; фаза=реализация (замороженный 266/1); роль=adversary; вызов=3; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv266c; SHA=a217d00c1d8e21c1f401b150d7691a5c17dd151a; предыдущий=verdicts/adversary/contracts-266-impl-v2.md

Узкий повтор по дельте §246 после Б-1 reviewer, не новый полный поиск. Доказанного нового блока на достижимом production-состоянии нет. Н-39: стабы к ветвям привязывает architect по коду, а не проза контракта.

## К-01. Дельта и эквивалентность

`git diff --stat ab96a8477 a217d00c1d8e21c1f401b150d7691a5c17dd151a` → rc0, один путь `.omp/extensions/fallback-route.ts`, +9/−10; он входит в frozen ЗОНА implementer. Автор OBJECT — implementer, не adversary. `omp --version` → rc0, omp/18.18.8.

Сравнение исполняемых старой и новой функций: `node tmp/j/compare.mjs` → rc0, real, nonjudge, missing-role, missing-tier, false, null (autoFallback), nonstring, unknown-family, no-at, nonstring-selector, cross-provider: MATCH. Код обеих функций извлечён из соответствующего TS (к копии добавлен только export), реестры записывались в отдельные CFG обеих копий. Для реального adversary обе вернули `{tier:"advisor",fallback:"zai/glm-5.3"}`; для другого провайдера — `{tier:"t",fallback:"other/model"}`. При `tiers.t=null` старая бросает TypeError, новая возвращает `{tier:"t"}`: такого значения в установленном production-реестре нет; неразрешимая конфигурация вне области конформности и отдельно отнесена frozen к reviewer. Не доказано ухудшение И1–И6 на достижимом штатном реестре. Дополнительное чтение CFG внутри `fallbackSelector` не опирается на `exhaustedUntil` или кеш; одновременная смена файла между чтениями экспериментом не проверена.

Удалённый `/retry-after-ms=(\d+)/` и оставшийся `WAIT_MS_IN_ERROR` идентичны; `node tmp/j/compare.mjs` → `regexp /retry-after-ms=(\d+)/ global false sticky false repeated 123 456 lastIndex 0`. В runtime квитке проверены 31561000 и unknown; отдельного наблюдения для нуля нет. По коду отсутствие совпадения или неположительное число даёт `unknown`.

## К-02. Независимый честный контроль и регресс

Последовательно, с `nice -n 10`, `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`; B = `bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh`:

- B --repo . → rc0, CELLS 38 FAILURES 0; B --model → rc0, CELLS 38 FAILURES 0.
- B --catalog → rc0, CELLS 38 STABS 11; B --sintaksis → rc0, SYNTAX; B --stabs → rc0, STABS 11 ZHIVYH 0, все 11 CONTROL/NAMED_RED/HONEST_NEIGHBOR True.
- `bash fixtures/workshop_project/sudi_kvota_266/check_context.sh` → rc0; с `--forward` → rc0, HISTORICAL_CONTROL True OWN_FUTURE_TAG True FOREIGN_FUTURE_TAG True.
- `python3 fixtures/workshop_project/fallback_subagent_129/battery.py` → rc0, cells=6 red=0.
- `bash fixtures/workshop_project/otkaz_po_soderzhaniyu_215/red_otkaz_po_soderzhaniyu_215.sh --repo .` → rc0, KLETKI=15 KRASNYH=0.
- `bash scripts/check_provodka.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md` → rc0.
- `bash scripts/gen_ci_steps.sh --check` → rc0; `bash scripts/verify_ci_parity.sh` → rc0, расхождений 0; `bash scripts/check_ci_weights.sh` → rc0; `npm run gen:harness -- --check` → rc0; `bash scripts/check_ceilings.sh` → rc0.

## К-03. Мутации дельты и остатки

`git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"` → rc0. Каждая мутация отдельно в клоне, одна и та же команда из его корня: `nice -n 10 bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh --repo .`; исходник восстанавливался между мутациями. Честный контроль — К-02 выше.

- `const fallback = undefined` вместо `fallbackSelector(tier)` → rc1, CELLS 38 FAILURES 15. Красные: `within-tier` и `exhausted` у всех пяти судей, `adversary/parent-sonnet`, `parent-opus`, `reset-unknown`, `assigned-outside-quota`, `effort-exhausted`. Например, `adversary/within-tier RED CHILD_RC,TRANSPORT_TRACE,MODEL_CHANGE_TRACE,NAMED_REFUSAL`, упавший ребёнок остановился на terra вместо здорового glm.
- primary вместо fallback (`roster.models` от `roster.tiers[tier].model`) → rc1, CELLS 38 FAILURES 15: те же десять `within-tier`/`exhausted`, `parent-sonnet`, `parent-opus`, `reset-unknown`, `assigned-exhausted`, `effort-exhausted`. Честная primary и здоровый сосед при этом проверены в К-02.
- `WAIT_MS_IN_ERROR` подменён на `/wrong-wait=(\d+)/` → rc1, CELLS 38 FAILURES 11, `NAMED_REFUSAL`: `exhausted` у всех пяти судей, `adversary/parent-sonnet`, `parent-opus`, `manual-fallback`, `null-fallback`, `assigned-exhausted`, `effort-exhausted`; срок стал `unknown` вместо 31561000.
- ОСТАТОК: К-02 — укусил проверку, не production. Заменить только положительный `wait[1]` на литерал `'31561000'`, сохранив `unknown` при отсутствии, → rc0, CELLS 38 FAILURES 0. Все известные сроки батареи совпадают с константой. Очередь architect: различить как минимум два реальных значения ответа провайдера. Политика testFinding=residual: при честном production это не FAIL.

Прежние остатки Adv266b К-03 (`judgeSessions.delete`), К-04 (порог 129), К-05 (`--sintaksis` в CI) здесь не перемутированы: они вне узкой дельты; их предыдущее описание не считается новым замером. Строк `НЕ ЗАЩИЩАЕТ` с ловцом adversary в frozen 266/1 нет; названные там ловцы — изоляция, наблюдение провайдера/orchestrator, прежние двери и reviewer.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv266c` → rc0, полный вывод:

```tsv
adversary	openai-codex/gpt-6.1-terra	allowed	Adv266c	a217d00c1d8e21c1f401b150d7691a5c17dd151a
adversary	openai-codex/gpt-6.1-terra	allowed	Adv266c	a217d00c1d8e21c1f401b150d7691a5c17dd151a
```
