accept
OBJECT=8d27a04ecd8677af4ad4f64289e397d34fe92677
СУД: repo=dev-harness; предмет=254; фаза=контракт v4; роль=critic; вызов=1; сессия=Crit254v4; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=8d27a04ecd8677af4ad4f64289e397d34fe92677; предыдущий=нет

## Решение

Рассмотрен закоммиченный текст v4 и его критерий, не суд реализации. Дельта к `frozen/contracts/254/3^{commit}` совпадает с дельтой к 935ed0eca: шапка, И10, приёмка И10 и один остаток; зоны и пересечения не изменены. И10, не «В0/В8» из задания, — подлинное имя по тексту и арбитражу. Риск разрешён только при отказе выполненной попытки восстановления после отказа seed; И3/К-16 публикации не расширен. В коммите 8d27a04ec есть строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ с R-1000; `git log -1 --format=%B 8d27a04ec` rc0. Сверен `origin/wip/254/arbiter:verdicts/arbitration/predmet-254-adversary-c.md`, разделы 2 и 5. Production-ремонт 1db31c766 здесь не принимается вместо последующего суда реализации.

СОВЕТ contracts/254-stend-avto.md:69 — операторское восстановление до повторного допуска есть обязательство, а не наблюдаемый автоматический отказ следующего запуска. Клетки И10 наблюдают один login-вызов и внешнюю попытку восстановления, не повторный запуск после двойного отказа и не действия оператора. SDACHA.md прямо называет этот предел. Не считать зелёные клетки доказательством операторской процедуры.

ОСТАТОК: 254, свидетельство восстановления оператором до повторного допуска после двойного отказа seed/provider; К-10/К-16; ловец reviewer и оператор обязательной live-приёмки. Автоматический межзапусковой блок не предъявлен и не проверен; обязанность оператора не снимается.

## Карта классов

К-01: чисто — check_sdacha --run rc0, spec/provodka/threat/precision rc0.
К-02: чисто — вход: R-1000 в 8d27a04ec, арбитраж §2/§5, diff frozen v3.
К-03: чисто — вход: diff v3/v4 и И3/И10/И12, context.py rc0.
К-04: чисто — вход: неизменные ЗОНА/ПЕРЕСЕЧЕНИЯ в diff; context.py rc0.
К-05: чисто — вход: contracts/254-stend-avto.md:69-70, SDACHA двери 8/8 rc0; операторская приёмка cognitive-only и остаток выше.
К-06: чисто — вход: SDACHA описывает --live без среды rc2; реальный live здесь не запускался.
К-07: чисто — B --repo . rc0, CELLS 111 FAILURES 0.
К-08: чисто — B --stabs rc0 и две адресные мутации ниже.
К-09: чисто — вход: семь cleanup-сценариев seed_cleanup_cases.py:14-21 и область R-1000.
К-10: чисто — вход: seed_cleanup_cases.py наблюдает rc/reason, вызовы и traceback; операторская граница отдельно в остатке.
К-11: чисто — вход: seed_cleanup_cases.py задаёт ошибки и ожидаемые события до вызова adapter; внешний live отдельно.
К-12: чисто — вход: И10 меняет политику исключений, новый парсер не вводится.
К-13: чисто — вход: seed_cleanup_cases.py проверяет отсутствие синтетической секретной детали в stdout/stderr; реальный browser argv вне этого измерения.
К-14: чисто — B --stabs rc0, HONEST_NEIGHBOR True; отдельные соседи мутаций ниже.
К-15: чисто — B --model/--repo ./--catalog/--stabs rc0, CELLS 111, STABS 44, AUTH_STABS 19.
К-16: чисто — вход: слово R-1000, contracts/254-stend-avto.md:5,49,69-70 и отдельный остаток seed; риск класса рисковый.
К-17: н/п — вход: contracts/254-stend-avto.md:6, station-обвязка вне продуктового компонента; модель не изменяется.

## Двери и история

Все команды из корня своей копии, TMPDIR — отдельный системный mktemp вне /home/harness, PYTHONDONTWRITEBYTECODE=1; проверка сдачи с указанными shellcheck и бюджетами задания. `pre_judge.sh setup --repo "$PWD" --object 8d27a04ecd8677af4ad4f64289e397d34fe92677 --subject 254 --role critic` rc0. `git fetch --no-tags origin main wip/254/architect-v4 wip/254/critic` rc128: remote ref architect-v4 не существует; объект уже локален, `git switch -C wip/254/critic 8d27a04...` и `git rev-parse HEAD` rc0, объект совпал.

- `bash scripts/check_sdacha.sh . contracts/254-stend-avto.md --run` rc0: `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=8)`; совпадает с заявлением автора.
- `bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md` rc0; `bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md` rc0; `bash scripts/check_threat_model.sh . contracts/254-stend-avto.md` rc0; `bash scripts/check_precision_gate.sh "$PWD" contracts/254-stend-avto.md` rc0.
- `python3 -B fixtures/workshop_project/stend_avto_254/context.py` rc0: `FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0`.
- B=`bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh`: `B --model` rc0 CELLS 111 FAILURES 0; `B --stabs` rc0 STABS 44 ZHIVYH 0, AUTH_STABS 19 ZHIVYH 0; `B --catalog` rc0 CELLS 111 STABS 44, AUTH_STABS 19; `B --repo .` rc0 CELLS 111 FAILURES 0. Все семь robot-cleanup GREEN. Шесть seed-стабов по коду дали NAMED_RED True и HONEST_NEIGHBOR True.
- Одноразовый снимок `git archive 99bb3dacb | tar -x -C <scratch>`; текущий `B --repo <scratch>` rc1 CELLS 111 FAILURES 45, все семь robot-cleanup RED, robot-seed-fresh и robot-seed-repeat-cooldown GREEN. Доремонтный evidence хранится на OBJECT, а не на 99bb3dacb: предложенный `git show 99bb3dacb:fixtures/workshop_project/stend_avto_254/evidence-arbitration-red.txt` rc128, файла в том коммите нет; чтение с OBJECT rc0 и совпадает с собственным замером.
- `bash scripts/check_contract_frozen.sh .` rc1: контракт 254 блоб 4e773664c837ffeff4c477434810ad5a7732ea95 отличается от frozen v3 3ac6e7b3ac17c50d4f48fdfc24de2795b5b8577e; до freeze v4 это ожидаемо. Кроме того, в данной копии команда выводит многочисленные FAIL лёгких исторических тегов (например frozen/contracts/001/1), поэтому её rc1 нельзя объяснить только v4-дельтой.

## Адресные атаки

На двух одноразовых `git archive HEAD` под tmp/j менялся только `ops/server/stend/adapter/stend_adapter.py`; батарея вызывалась из исходного OBJECT против каждого снимка, каталоги удалены. Замена `seed_channel(values, 'provider')` на `pass` удаляет существующий возврат; замена `if primary is None:` на `if True:` подменяет первичное исключение вторичным. Использованы входы partial-switch и phase-restore-failed из seed_cleanup_cases.py; собственные мутации совпадают по механизму с соответствующими стабами, но исполнялись отдельно.

Сырые предметные строки вывода (перед каждой строкой также выводились одинаковые 13 LIVE_ORACLE_STABS и 13 PROMOTION_RESULT_CELL/6 PROMOTION_RESULT_STAB, все их контроли зелёные):

```text
B --repo <remove-restore> --case robot-cleanup-partial-switch; rc=1
CELL robot-cleanup-partial-switch RED SEED_CLEANUP_NOT_ATTEMPTED,SEED_CLEANUP_NOT_READY_RELOADED
CELLS 1 FAILURES 1
B --repo <remove-restore> --case email-channel-provider; rc=0
CELL email-channel-provider GREEN
CELLS 1 FAILURES 0
B --repo <mask-primary> --case robot-cleanup-phase-restore-failed; rc=1
CELL robot-cleanup-phase-restore-failed RED SEED_PRIMARY_EXCEPTION_REPLACED,SEED_PRIMARY_RC_REASON_REPLACED,SEED_RESTORE_PRIVATE_DETAIL_DISCLOSED,SEED_SECONDARY_DIAGNOSTIC_MISSING
CELLS 1 FAILURES 1
B --repo <mask-primary> --case robot-seed-fresh; rc=0
CELL robot-seed-fresh GREEN
CELLS 1 FAILURES 0
```

Дополнительно на настоящем Git в одноразовом локальном clone: `python3 -B fixtures/workshop_project/stend_avto_254/context.py` rc0, затем `git tag frozen/contracts/254/999 HEAD`, `git tag frozen/contracts/248/999 HEAD`, `git tag frozen/contracts/777/999 HEAD` — каждый rc0, повтор той же команды rc0, stdout/stderr и rc идентичны; `IDENTICAL True`, `FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0`. Это атака закреплённого контекста, а не доказательство приёмки живого deployment.

## Модель и непроверенное

Назначение OBJECT: critic → apex-sol → @gpt-terra. `bash scripts/models_actual.sh --tsv --bind --session Crit254v4` rc0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit254v4	8d27a04ecd8677af4ad4f64289e397d34fe92677
critic	openai-codex/gpt-6.1-terra	allowed	Crit254v4	8d27a04ecd8677af4ad4f64289e397d34fe92677
```

Фактические fallback следы других ролей и запись HANDOFF с фактической сессией в этом суде не подтверждены; orchestrator обязан сверить независимость и дополнить счёт до материализации. Не запускались живые Docker/PG/Chromium/Brevo/tunnel, --live с конфигурацией, восстановление оператором и повторный допуск; это не свидетельства done/enable. Дверь frozen остаётся красной до отдельного штатного freeze и устранения расхождений тегов среды.
