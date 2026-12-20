accept
OBJECT=f1d25759b1a6d20b94c05feffb4eda2f672bbffd
СУД: repo=dev-harness; предмет=261; фаза=контракт v2; роль=critic; вызов=2/2 (1 содержательный); сессия=Crit261v2b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=f1d25759b1a6d20b94c05feffb4eda2f672bbffd; предыдущий=Crit261v2 (ESCALATE среды, 9ab1fe933a3ae679a6cbd6c83813d55bb61690b1); исключение=нет.

## Область и учёт

Предъявлен узкий v2: три пересечения с 235 и миграция bridge-мира 257; предмет v1 заново не пересуждается. Вопреки заданной шапке «вызов=1» в доступной истории есть платный запуск Crit261v2 на том же OBJECT, завершившийся ESCALATE среды без содержательного вердикта; его результат называет коммит 9ab1fe933a3ae679a6cbd6c83813d55bb61690b1 в отдельной копии. Этот запуск учитывается как второй фактический и первый содержательный; config/judges-policy.json задаёт station.criticCalls=2 и environmentRetries=2. Счёт v1 3/3 отдельный; его предыдущий accept — verdicts/critic/contracts-261-v1.md, OBJECT 2fe702aa6817a4838ab44f8fd0dbe9d20d350718. Оркестратор обязан сверить START/освобождение и реальный счёт до материализации.

`git diff frozen/contracts/261/1 HEAD -- contracts/261-stend-prodlenie-dopuskov.md` показывает изменение заголовка, строки состояния и только трёх пересечений; инварианты, клетки и зоны v1 не изменены. `git log -1 --format=%B 6ddee6e90` содержит строку `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:` в первом столбце, с R-1200. Подлинность слова при общем uid cognitive-only; ловец — оркестратор по исходному каналу. `git show 9bf36eacf` показывает добавление приватного синтетического secret для трёх включённых bridge-сценариев при неизменном disabled. Текст frozen 257 не изменён: `git diff --stat 'frozen/contracts/257/1^{commit}' HEAD -- contracts/257-stend-agent.md` пуст, rc0. Его frozen `ЗОНА architect: contracts/257-stend-agent.md fixtures/workshop_project/stend_agent_257/` включает bridge.py и SDACHA.md; 261 разрешает остальную дельту в собственной семье.

Фактическая сессия этого запуска — Crit261v2b, не указанная в задании Crit261v2. Сырой `bash scripts/models_actual.sh --tsv --bind --session Crit261v2b`, rc0:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit261v2b	f1d25759b1a6d20b94c05feffb4eda2f672bbffd
critic	openai-codex/gpt-6.1-terra	allowed	Crit261v2b	f1d25759b1a6d20b94c05feffb4eda2f672bbffd
```
Также заданная команда `--session Crit261v2`, rc0:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit261v2	f1d25759b1a6d20b94c05feffb4eda2f672bbffd
critic	openai-codex/gpt-6.1-terra	allowed	Crit261v2	f1d25759b1a6d20b94c05feffb4eda2f672bbffd
```

## Собственные измерения

`mkdir -p /tmp/dev-harness-verify/crit-$$ && echo ok`: rc0, сырой вывод `ok`. `pre_judge.sh setup` rc0, OBJECT и ветка совпали. `git fetch --no-tags origin main` rc0; отдельный fetch тега 261/1 rc1 `would clobber existing tag` (локальная облегчённая ссылка; для census использован настоящий независимый SSH-клон).

В собственном SSH-клоне с настоящим .git, на OBJECT с merge опубликованного origin/wip/235/pin (71796466f9c43065378c2a45c00c6c4747276b31) и лёгким frozen/contracts/261/2 на OBJECT: `python3 fixtures/workshop_project/zakryt_spawn_235/context.py` rc0, сырой вывод:
```
FROZEN_SOURCES=158 INTERSECTIONS=431
```
Это не утверждение, что исходный 261/1 без пина перестал краснить census. Пин и снятие карантина — отдельная работа 235.

`bash scripts/check_precision_gate.sh . contracts/261-stend-prodlenie-dopuskov.md`: rc0, `OK`. Threat-model rc0, `модель угроз: секция валидна (ЗАЩИЩАЕТ 4 буллет(ов), НЕ ЗАЩИЩАЕТ 5 буллет(ов))`; provodka --grammar и spec_ready rc0.

B261: --model rc0 `CELLS 244 FAILURES 0`; --stabs rc0 `STABS 237 ZHIVYH 0`, с честным повтором 244/0; --catalog rc0 `CELLS 244 STABS 237`; --sintaksis rc0 с заданным shellcheck. Отдельный B261 --repo . на OBJECT при load1=17.43: rc0 `CELLS 244 FAILURES 0`, включая зелёные bridge-enabled, bridge-disabled и bridge-agent-command. Вопреки предположению задания этот OBJECT уже содержит production renewal.py и renewal-runtime.cjs (git ls-tree rc0; implementer commit 89c806f11): красных клеток SUBJECT_MISSING здесь нет.

B257 на OBJECT: --repo . rc0 `CELLS 231 FAILURES 0` (load1=16.81), --model rc0 231/0, --stabs rc0 226/0, --catalog rc0 231/226. На origin/main 781fd8feb собственные --repo . rc0 `CELLS 231 FAILURES 0` (load1=15.70), --model rc0 231/0, --stabs rc0 226/0, --catalog rc0 231/226. Подсчёт строк листа независимым Python-чтением разделов: `DOORS 14`, `CLASSES 17`.

`SDACHA_BUDZHET_SEK=7200 SDACHA_TIMEOUT_SEK=4200 bash scripts/check_sdacha.sh . contracts/261-stend-prodlenie-dopuskov.md --run` rc0; load1 при запуске 22.31. Полный stdout/stderr:
```
СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=0)
```
stderr пуст.

Авторский evidence-v2-doors.txt — исторический OBJECT 16bc662d, там production rc0 244/0; evidence-v2-sdacha.txt — OBJECT 6ddee6e90 и сообщает rc0 `СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=0)`. Эти авторские результаты не выдаются за собственный прогон HEAD. evidence-v2c-doors-not-run.txt честно сохраняет 10 NOT_RUN при load1=31.25634765625, не зелень.

## Собственная мутация дельты

В одноразовом SSH-клоне на OBJECT удалена новая операция `document['renewalSecretFile'] = str(secret)` из bridge.py, остальное не изменено. Команда `TMPDIR=/tmp/dev-harness-verify/crit261-main bash fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh --repo . --case bridge-enabled`, load1=16.74, rc1, сырой вывод:
```
CELL bridge-enabled RED AGENT_BRIDGE_MISSING
CELLS 1 FAILURES 1
```
На той же мутации честный сосед `... --repo . --case bridge-disabled`, load1=16.36, rc0:
```
CELL bridge-disabled GREEN 
CELLS 1 FAILURES 0
```

## Карта классов

К-01: чисто — sdacha --run rc0 14/17 и лёгкие двери выше.
К-02: чисто — вход: R-1200 в коммите 6ddee6e90, diff frozen 261/1.
К-03: чисто — diff frozen 257/1 по тексту пуст; bridge-сценарии мигрированы без удаления клеток.
К-04: чисто — frozen зона architect 257 включает миграцию; precision rc0 и census rc0 в указанном мире.
К-05: чисто — вход: неизменённые команды приёмки v1 и 14 строк SDACHA.
К-06: чисто — вход: историческое evidence-v2c явно называет NOT_RUN, не успех.
К-07: чисто — --model обеих семей, --repo на OBJECT и sdacha --run rc0.
К-08: чисто — --stabs 261 и 257 rc0; удаление передачи нового поля краснит bridge-enabled.
К-09: чисто — вход: изменения 261 только три пересечения, обязательства v1 сохранены.
К-10: чисто — вход: diff bridge.py сохраняет прежний helper oracle; авторские стабы rc0.
К-11: чисто — вход: census на реальном SSH-клоне с собственным .git и pinned snapshot.
К-12: чисто — вход: canonical validators и неизменённые обязательства v1.
К-13: чисто — вход: bridge.py генерирует только синтетический secret mode 0600; реальные файлы не читаются.
К-14: чисто — bridge-disabled остаётся зелёным при собственной мутации, честные соседи --stabs зелёные.
К-15: чисто — собственный подсчёт 14/17; каталоги 244/237 и 231/226.
К-16: чисто — вход: класс риска рисковый сохранён, threat-model rc0.
К-17: н/п — станционная обвязка, sourceCanon не объявлен, архитектура продукта не меняется.

ОСТАТОК: подлинность разрешения при общем uid; К-02; оркестратор сверяет канал владельца.
ОСТАТОК: live census старого frozen 261/1 до отдельного пина 235; К-03; оркестратор и владелец 235.
ОСТАТОК: настоящий PG audit и hourly tick; К-12; reviewer и оператор после отдельного разрешения.
