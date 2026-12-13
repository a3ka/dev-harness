FAIL
OBJECT=9eff0aa7b5770e15931fab643e85b6409776a49b
СУД: repo=dev-harness; предмет=254; фаза=контракт v3; роль=critic; вызов=1; сессия=Crit254y; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=9eff0aa7b5770e15931fab643e85b6409776a49b; предыдущий=нет

## Блоки

БЛОКИРУЕТ contracts/254-stend-avto.md:70 — названная команда не выдаёт объявленную причину для наблюдённого F01.
ОБЯЗАТЕЛЬСТВО: на candidate с F01 `B --live --config ABS_JSON` должен дать rc1 HOME_FAILED, не просто произвольный отказ измерителя.
СОСТОЯНИЕ: реальный spike REPORT.md зафиксировал именно F01 и отказ home; `probe.py:486` передаёт `--live` в `promotion.cjs`. У измерителя один обязательный red reconcile и один обязательный green reconcile; даже если red — HOME_FAILED, F01 на green не даст обязательного успеха. `promotion.cjs:182-184` все предметные исключения превращает в `RED: PROMOTION_MEASUREMENT_FAILED`, не в HOME_FAILED.
НАБЛЮДЕНИЕ: заявленный результат этой команды недостижим по её коду: во внешнем stdout есть только MEASURED, NEEDS_ENV либо PROMOTION_MEASUREMENT_FAILED. Это противоречие самого rc-критерия, не утверждение о проведённом здесь live. Закрывающее свойство: предусмотренный контрактом сценарий F01 измеряется названной командой с различимой HOME_FAILED и без публикации, а успех и отсутствие среды остаются различимы.

БЛОКИРУЕТ contracts/254-stend-avto.md:20 — утрачена обязательная дверь сохранённой v2-сдачи без замены.
ОБЯЗАТЕЛЬСТВО: заданный суду контракт v3 не ослабляет принятый v2 регрессионный страж `LiveWithoutEnv`: B --live без config → rc2, не успех.
СОСТОЯНИЕ: `git show frozen/contracts/254/2^{commit}:fixtures/workshop_project/stend_avto_254/SDACHA.md` содержит `LiveWithoutEnv · ... --live · 2 · 2`; прежний `verify.py` также исполнял эту дверь. В v3 `SDACHA.md:7` единственная дверь запускает `verify.py`, а из его COMMANDS вызов удалён; поиск по семье и `scripts/check_sdacha.sh` не обнаружил заменяющую клетку. `SDACHA.md:87` подтверждает удаление. Сам no-config вызов на OBJECT ещё честно возвращает rc2 — доказан пропуск обязательного стража, не действующая поломка runtime.
НАБЛЮДЕНИЕ: сдача больше не проверяет обязательное доказательство v2; однократный ручной запуск судьи его не заменяет. Вернуть исполняемую проверку rc2 в авторскую дверь, карту сдачи или эквивалентную клетку. Это блок о снятии явно сохранённой обязательной двери, а не утверждение о неисправности честного production.

СОВЕТ contracts/254-stend-avto.md:69 — `promotion.cjs` наблюдает два разных reconcile и браузер, но не измеряет отдельно повторный seed на той же БД, публичный маршрут подтверждения и восстановление provider. `SDACHA.md:81` прямо признаёт отсутствие отдельного оракула этих эффектов. При честном production это замечание к тесту; по `config/judges-policy.json` testFinding=residual — ОСТАТОК architect, ловец reviewer и оператор до enable; не считать зелень старого promotion доказательством И10.

## Карта классов

К-01: блок — удалённая обязательная дверь v2; `verify.py:14-38`, `SDACHA.md:7,87`.
К-02: чисто — вход: слова R-0977/R-0982 в теле OBJECT и REPORT.md spike.
К-03: блок — обязательная дверь LiveWithoutEnv v2, frozen SDACHA и verify.py.
К-04: чисто — `python3 -B /tmp/dev-harness-verify/orch/chk235.py 'v3=9eff0aa7b5770e15931fab643e85b6409776a49b::contracts/254-stend-avto.md'`, rc0.
К-05: блок — F01, команда и заявленная причина расходятся.
К-06: блок — отсутствие исполняемой регрессионной двери rc2; вручную no-config rc2.
К-07: блок — HOME_FAILED не выводится названным live-измерителем.
К-08: чисто — вход: авторские --stabs rc0 и две независимые мутации ниже; внешние эффекты не доказаны статикой.
К-09: чисто — вход: controls и эквивалентные записи environment_cases; это не полный аудит всех грамматик.
К-10: чисто — вход: promotion.cjs assess считает порядок и пару; отдельная недоказанность seed/provider указана остатком.
К-11: чисто — вход: promotion.cjs snapshot до reconcile и отдельный inotify watcher.
К-12: чисто — вход: PyYAML/jsonschema/ast и Node callback в environment_cases.py.
К-13: чисто — вход: И10/И12 ограничивают secretFile/env-file; реальную утечку live не проверяли.
К-14: чисто — --stabs rc0, ENV_EQUIVALENT все GREEN.
К-15: чисто — --model CELLS 62 FAILURES 0, --stabs STABS 44 ZHIVYH 0, LIVE_ORACLE_STABS 13 ZHIVYH 0, ENVIRONMENT_FAILURES 0.
К-16: чисто — вход: И4/И10–И12, REPORT F01, named tunnel/DNS и provider как предпосылки, не выполненные факты.
К-17: н/п — станционная обвязка вне продуктовой модели; новые операции продукта не заявлены.

## Выполнено

- `bash scripts/check_sdacha.sh . contracts/254-stend-avto.md --run` rc0: `СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)` при TMPDIR и pinned shellcheck из задания. Это не восстанавливает удалённую дверь.
- setup `bash scripts/pre_judge.sh setup --repo "$PWD" --object 9eff0aa7b5770e15931fab643e85b6409776a49b --subject 254 --role critic` rc0.
- `git log --format='%h %an|%cn' origin/main..OBJECT`: один коммит `9eff0aa7b architect|architect`; `git diff HEAD^ HEAD --stat`: 13 файлов, только контракт и семья fixtures. Текущий origin/main уже ушёл вперёд до 70c3162dd: прямой `git diff origin/main OBJECT --stat` дополнительно показывает обратные изменения 247; merge-base с OBJECT — da4422c7a, его же OBJECT^. Это расхождение оснований, не изменение architect вне зоны. Две owner-строки в теле коммита прочитаны.
- `git diff frozen/contracts/254/2^{commit} OBJECT -- contracts/254-stend-avto.md` rc0: изменения версии, дополнительные И8–И12 и пояснения/критерии; прежние И1–И7 сохранены.
- `bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md` rc0 `OK`; `bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md` rc0; `bash scripts/check_threat_model.sh . contracts/254-stend-avto.md` rc0; `bash scripts/check_precision_gate.sh "$PWD" contracts/254-stend-avto.md` rc0 `OK`.
- `python3 -B /tmp/dev-harness-verify/orch/chk235.py 'v3=9eff0aa7b5770e15931fab643e85b6409776a49b::contracts/254-stend-avto.md'` rc0 `v3 OK []`. Изначальная буквальная команда с `OBJECT` вместо SHA дала rc1 `invalid object name 'OBJECT'`; исправлен аргумент, не источник.
- B --model rc0 `CELLS 62 FAILURES 0`; B --stabs rc0 `STABS 44 ZHIVYH 0`, `LIVE_ORACLE_STABS 13 ZHIVYH 0`, `ENVIRONMENT_FAILURES 0`. B --repo . rc1 `CELLS 62 FAILURES 14`; красные ровно image-closure, image-back-checkout и 12 environment_cases.CASES; прежние клетки и image-copied-neighbour зелёные.
- B --live без config: rc2, сырой вывод `UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT`; Docker и live с config не запускались.
- Независимая соседняя атака, rc0:
```
PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys,tempfile,copy; from pathlib import Path; sys.path.insert(0,"fixtures/workshop_project/stend_avto_254"); import environment_cases as e; d=e.controls(); p=Path("tmp/j").resolve(); a=copy.deepcopy(d); a["compose"]["services"]["bootstrap"]["volumes"][0]="${BACK_CHECKOUT}/migrations:/app/migrations:rw"; b=copy.deepcopy(d); b["compose"]["services"]["api"]["env_file"].reverse(); print("I9 honest",e.check(d,"env-migrations",p),"mutant",e.check(a,"env-migrations",p)); print("I12 honest",e.check(d,"provider-email",p),"mutant",e.check(b,"provider-email",p))'
I9 honest [] mutant ['MIGRATIONS_NOT_CHECKOUT_RO']
I12 honest [] mutant ['PROVIDER_PRIVATE_ENV_NOT_WIRED']
```

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit254y` rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit254y	9eff0aa7b5770e15931fab643e85b6409776a49b
critic	openai-codex/gpt-6.1-terra	allowed	Crit254y	9eff0aa7b5770e15931fab643e85b6409776a49b
```
Назначение `critic → apex-sol → @gpt-terra` сверено с config/agent_models.json. OBJECT автор architect; судья не автор.

## Граница и freeze

Не запускались Docker, реальный контур, live с config, внешние DNS/Brevo и патчи spike; их успех не заявляется. Статические клетки не доказывают реальный посев, идемпотентность, режим файлов, браузер, письмо или публикацию. До freeze нужны устранение обоих блоков и новый применимый accept. Вопрос о seed/provider направляется architect как остаток при действующей политике, с ловцом reviewer/оператор.
