accept
OBJECT=d29ce78f024a1ce08725829ad0cc364549d81456
СУД: repo=dev-harness; предмет=254; фаза=контракт v3; роль=critic; вызов=2; сессия=Crit254z; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=d29ce78f024a1ce08725829ad0cc364549d81456; предыдущий=contracts-254-v3 вызов 1 (FAIL)

## Повтор и граница

Повтор ограничен двумя блоками Crit254y и последствиями исправительной дельты; прежние чистые поверхности заново полным проходом не исследовались. Оба блока закрыты:

- contracts/254-stend-avto.md:70, fixtures/workshop_project/stend_avto_254/promotion.cjs:157 — второй reconcile с точным rc1 и `RED: HOME_FAILED\n` после проверки снимка и нуля событий даёт наружу rc1 `RED: HOME_FAILED`; другой отказ, изменение состояния или событие не получают этот диагноз. MEASURED и NEEDS_ENV различены. Новые адресные стабы в promotion_failure_test.cjs исполняют measure/main с синтетическим IO; собственная соседняя мутация ниже также поймана. Это не живое измерение.
- fixtures/workshop_project/stend_avto_254/verify.py:18,60 — LiveWithoutEnv возвращена в исполняемую авторскую дверь и проверяет не только rc2, но точный stdout и пустой stderr; SDACHA.md:31–33 включает дверь в дельта-карту. Без config отдельный запуск действительно дал rc2 и `UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT`.

СОВЕТ contracts/254-stend-avto.md:69 — прежний остаток К-10 сохраняется: promotion не является отдельным оракулом публичного подтверждения, повторного seed и восстановления provider. SDACHA.md явно передаёт свидетельства reviewer и оператору до enable. Статическая зелень не доказывает посев, режим 0600, настоящий браузер, письмо или публикацию; ручная внешняя приёмка и окружение остаются обязательными.

## Карта классов

К-01: чисто — возврат LiveWithoutEnv, verify.py:18,60 и no-config rc2.
К-02: без изменений с вызова 1 — слова R-0977/R-0982 в commit OBJECT.
К-03: чисто — сохранённая v2 дверь снова исполняется; SDACHA.md:31–33.
К-04: чисто — chk235 rc0; architect-дельта ограничена контрактом и семейством fixtures.
К-05: чисто — promotion_failure_test.cjs: новый HOME_FAILED отличается от MEASURED и NEEDS_ENV.
К-06: чисто — no-config rc2 и точный NEEDS_ENV, без запуска контура.
К-07: чисто — синтетическое исполнение реального measure/main и соседняя мутация ниже; реальный live не запускался.
К-08: чисто — --stabs: прежняя потеря причины и пять соседних мутантов различены; независимые изменения I9 и I12 ниже.
К-09: без изменений с вызова 1 — отдельные честные эквиваленты автора в --stabs.
К-10: без изменений с вызова 1 — остаток указан выше; новое условие не выдаёт синтетический IO за live.
К-11: без изменений с вызова 1 — снимок до reconcile и независимый наблюдатель; новый тест подменяет IO явно.
К-12: без изменений с вызова 1 — исходные YAML/JSON/AST/Node-инструменты.
К-13: без изменений с вызова 1 — И10/И12 и SDACHA; живые секреты не исследованы.
К-14: чисто — HOME_FAILED с иным первым redReason и успех сохраняются; --stabs честные соседи зелёные.
К-15: чисто — вывод содержит CELLS 62 FAILURES 0, STABS 44 ZHIVYH 0, PROMOTION_RESULT_CONTROLS 13 STABS 6 FAILURES 0.
К-16: без изменений с вызова 1 — F01, отдельный F0, provider и tunnel в контракте; внешний факт не заявлен.
К-17: без изменений с вызова 1 — host-обвязка вне продуктовой модели.

## Выполнено

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object d29ce78f024a1ce08725829ad0cc364549d81456 --subject 254 --role critic` rc0.
- `git log --format='%h %an|%cn %s' origin/main..OBJECT` rc0: один architect-коммит плюс предыдущий critic-вердикт; тело содержит две разрешающие строки. `git diff 4e8ae0919 OBJECT --stat` rc0: только контракт и семейство fixtures. `git diff frozen/contracts/254/2^{commit} OBJECT -- contracts/254-stend-avto.md` rc0: добавлены версия, И8–И12 и соответствующие пояснения/критерии; И1–И7 сохранены.
- `bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md; bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md; bash scripts/check_threat_model.sh . contracts/254-stend-avto.md; python3 -B /tmp/dev-harness-verify/orch/chk235.py 'v3=d29ce78f024a1ce08725829ad0cc364549d81456::contracts/254-stend-avto.md'` общий rc0; вывод `OK`, форма модели угроз валидна, `v3 OK []`. Индивидуальные rc трёх первых команд в этой последовательности отдельно не захвачены. `bash scripts/check_precision_gate.sh "$PWD" contracts/254-stend-avto.md` rc0 `OK`.
- Запрошенные `python3 -B fixtures/workshop_project/stend_avto_254/verify.py --model` и `--stabs` не поддерживаются driver: каждая напечатала usage, общий rc1. Фактические режимы находятся у B. Последовательность `B --model; B --stabs; B --live; node fixtures/workshop_project/stend_avto_254/promotion_failure_test.cjs` с TMPDIR и PYTHONDONTWRITEBYTECODE из задания завершилась общим rc0; отдельно rc первых двух не захвачен. Вывод: `CELLS 62 FAILURES 0`, `STABS 44 ZHIVYH 0`, `LIVE_ORACLE_STABS 13 ZHIVYH 0`, `ENVIRONMENT_FAILURES 0`, `PROMOTION_RESULT_CONTROLS 13 STABS 6 FAILURES 0`. Отдельный B --live без config: rc2, точный stdout выше.
- `B --repo .` rc1: `CELLS 62 FAILURES 14`; красные — image-closure, image-back-checkout и 12 environment-клеток; старые клетки и image-copied-neighbour зелёные. Production и патчи spike не изменялись.
- Независимая атака двух конфигурационных клеток: `PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys,copy; from pathlib import Path; sys.path.insert(0,"fixtures/workshop_project/stend_avto_254"); import environment_cases as e; d=e.controls(); p=Path("tmp/j").resolve(); a=copy.deepcopy(d); a["compose"]["services"]["bootstrap"]["volumes"][0]="${BACK_CHECKOUT}/migrations:/app/migrations:rw"; b=copy.deepcopy(d); b["compose"]["services"]["api"]["env_file"].reverse(); print("I9 honest",e.check(d,"env-migrations",p),"mutant",e.check(a,"env-migrations",p)); print("I12 honest",e.check(d,"provider-email",p),"mutant",e.check(b,"provider-email",p))'` rc0:
```
I9 honest [] mutant ['MIGRATIONS_NOT_CHECKOUT_RO']
I12 honest [] mutant ['PROVIDER_PRIVATE_ENV_NOT_WIRED']
```
- Независимая соседняя мутация новой передачи причины: одноразовая копия promotion.cjs и promotion_failure_test.cjs внутри tmp/j; заменён единственный `throw new Error('HOME_FAILED')` на `throw new Error('PROMOTION_MEASUREMENT')`, запущен `node <scratch>/promotion_failure_test.cjs`. Команда оболочки `python3 -B tmp/j/attack254.py && rm tmp/j/attack254.py` rc0 (скрипт проверял ненулевой rc теста и удалён); результат изменённого теста rc1:
```
PROMOTION_RESULT_CELL green-home-failed RED {"rc":1,"out":"RED: PROMOTION_MEASUREMENT_FAILED"}
PROMOTION_RESULT_CELL home-with-other-red-control RED {"rc":1,"out":"RED: PROMOTION_MEASUREMENT_FAILED"}
PROMOTION_RESULT_CELL success GREEN {"rc":0,"out":"MEASURED: PROMOTION_LOGIN_HOME"}
PROMOTION_RESULT_CELL needs-env GREEN {"rc":2,"out":"UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT"}
PROMOTION_RESULT_STAB critic-generic-failure CASE green-home-failed NAMED_RED true HONEST_NEIGHBOR true ACTUAL {"rc":1,"out":"RED: PROMOTION_MEASUREMENT_FAILED"}
PROMOTION_RESULT_STAB guess-home-for-any-failure CASE other-phase NAMED_RED true HONEST_NEIGHBOR false ACTUAL {"rc":1,"out":"RED: HOME_FAILED"}
PROMOTION_RESULT_STAB ignore-failed-state CASE home-changed-db NAMED_RED false HONEST_NEIGHBOR false ACTUAL {"rc":1,"out":"RED: PROMOTION_MEASUREMENT_FAILED"}
PROMOTION_RESULT_STAB ignore-failed-publications CASE home-published-upstream NAMED_RED false HONEST_NEIGHBOR false ACTUAL {"rc":1,"out":"RED: PROMOTION_MEASUREMENT_FAILED"}
PROMOTION_RESULT_STAB substring-home CASE home-text-in-noise NAMED_RED false HONEST_NEIGHBOR false ACTUAL {"rc":1,"out":"RED: PROMOTION_MEASUREMENT_FAILED"}
PROMOTION_RESULT_STAB ignore-failed-status CASE home-wrong-failure-rc NAMED_RED false HONEST_NEIGHBOR false ACTUAL {"rc":1,"out":"RED: PROMOTION_MEASUREMENT_FAILED"}
PROMOTION_RESULT_CONTROLS 13 STABS 6 FAILURES 7
MUTANT_TEST_RC 1
```
Прочие девять control-клеток в этом прогоне GREEN. Это синтетический IO, а не утверждение о настоящих событиях Docker.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit254z` rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit254z	d29ce78f024a1ce08725829ad0cc364549d81456
critic	openai-codex/gpt-6.1-terra	allowed	Crit254z	d29ce78f024a1ce08725829ad0cc364549d81456
```
config/agent_models.json: critic → apex-sol → @gpt-terra. Автор OBJECT architect, не этот судья.

## Freeze и непроверенное

Этот accept относится только к указанному OBJECT; после семантической правки нужен новый применимый суд. Не запускались Docker, --live с config, patch spike, внешний DNS/Brevo и тяжёлый check_sdacha --run; их успех не заявляется. Операторские предпосылки и обязательная настоящая станционная приёмка до enable/done не заменяются этим accept.
