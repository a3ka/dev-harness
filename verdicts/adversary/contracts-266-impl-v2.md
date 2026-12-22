accept
OBJECT=ab96a847723562cf71a38f01e14b6f3365a97e8f
СУД: repo=dev-harness; предмет=266; фаза=реализация (замороженный 266/1); роль=adversary; вызов=2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv266b; SHA=ab96a847723562cf71a38f01e14b6f3365a97e8f; предыдущий=verdicts/adversary/contracts-266-impl-v1.md

## К-01 — проводка

На OBJECT `bash scripts/check_provodka.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md` → rc0, без вывода; ранее rc1. `bash scripts/check_ci_weights.sh` → rc0 `ok: веса по замеру: 181 ключей`; `bash scripts/gen_ci_steps.sh --check` → rc0 без вывода; `bash scripts/verify_ci_parity.sh` → rc0, `расхождений: 0`. В `registry/ci-steps.tsv:318` действительно соединены через `&&` B266 `--catalog`, `--sintaksis`, `check_context.sh`, `check_context.sh --forward`, с shellcheck 0.11.0. Замер `registry/ci-zamery.tsv:11`: 150, 150, 0. `git diff --stat 374de29bb ab96a8477` → rc0, три пути `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`, 9 insertions(+), 7 deletions(-). `git diff --exit-code 374de29bb ab96a8477 -- .omp/extensions/fallback-route.ts` → rc0, вывода нет.

ОСТАТОК architect: мутация в одноразовом клоне — удалён только вызов B266 `--sintaksis` из команды `registry/ci-steps.tsv:318`. В клоне `bash scripts/check_provodka.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md` → rc0, без вывода; `bash scripts/gen_ci_steps.sh --check` → rc0, без вывода; `bash scripts/verify_ci_parity.sh` → rc0, `расхождений: 0`. Генератор сверяет матрицу ключей, реестр команды исполняет раннер; проверки не гарантируют сохранение отдельного аргумента. Честный OBJECT содержит команду, поэтому это недостаточность проверки, не доказанный дефект production.

## Остатки предыдущего суда

ОСТАТОК: К-02 — укусил; адрес architect. Предыдущий суд `B266 --repo "$PWD/tmp/mut"` после замены вычисления `retryAfterMs` константой `31561000` → rc0 `CELLS 38 FAILURES 0`; независимый loopback с 620000: честный OBJECT `ERRORS []` и `retryAfterMs='620000'`, мутант `ERRORS ['NAMED_REFUSAL']` и `31561000`. На новом OBJECT код не изменён: `.omp/extensions/fallback-route.ts:413-414` читает положительное значение последнего сообщения, иначе `unknown`. Это подтверждённый ранее недостаток батареи, не дефект честной реализации.

ОСТАТОК: К-03 — укусил; адрес architect. Предыдущий суд: удаление `judgeSessions.delete(key)` и `B266 --repo "$PWD/tmp/mut"` → rc0 `CELLS 38 FAILURES 0`; synthetic контроль повторного ID дал честный `receipts=[]`, `aborts=0`, мутант — квиток adversary и `aborts=1`. Достижимость повторного ID в настоящем omp не установлена. Новый OBJECT неизменен: строка 376 удаляет предыдущее состояние.

ОСТАТОК: К-04 — укусил; адрес architect. Предыдущий суд: `EXHAUSTION_WAIT_MS = 400_000` вместо 300_000; `B266 --repo "$PWD/tmp/legacy"` → rc0 `CELLS 38 FAILURES 0`, `python3 fixtures/workshop_project/fallback_subagent_129/battery.py --subject "$PWD/tmp/legacy"` → rc0 `cells=6 red=0`. При 350000 synthetic контроль дал честный порядок `[zai/glm-5.3, openai-codex/gpt-6.1-terra]`, мутант `undefined`. На OBJECT строки 49, 131 сохраняют порог 300000. Это прежние опыты Adv266a, не новые прогоны Adv266b; их относимость обеспечена побайтной неизменностью расширения.

## Регресс на OBJECT

`B266=bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh`; команды запускались с `TMPDIR=$PWD/tmp/j PYTHONDONTWRITEBYTECODE=1 nice -n 10`. `B266 --repo .` → rc0 `CELLS 38 FAILURES 0`; `B266 --model` → rc0 `CELLS 38 FAILURES 0`. Например, adversary/exhausted: failed, trace terra→glm, reason TIER_QUOTA_EXHAUSTED; healthy completed.

`B266 --stabs` → rc0 `STABS 11 ZHIVYH 0`, у каждого CONTROL True NAMED_RED True HONEST_NEIGHBOR True.

`python3 fixtures/workshop_project/fallback_subagent_129/battery.py` → rc0 `cells=6 red=0`.

`bash fixtures/workshop_project/otkaz_po_soderzhaniyu_215/red_otkaz_po_soderzhaniyu_215.sh --repo .` → rc0 `KLETKI=15 KRASNYH=0`.

К-01 закрыт на OBJECT; блокирующее нарушение не доказано. Setup сперва отказал на исходном detached HEAD (rc1 JUDGE_OBJECT_MISMATCH); после перехода на назначенную ветку `wip/266/adversary`, указывающую на OBJECT, setup rc0 и выдал JUDGE_BRANCH=wip/266/adversary.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv266b` → rc0, полный вывод:

```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adv266b	ab96a847723562cf71a38f01e14b6f3365a97e8f
adversary	openai-codex/gpt-6.1-terra	allowed	Adv266b	ab96a847723562cf71a38f01e14b6f3365a97e8f
```
