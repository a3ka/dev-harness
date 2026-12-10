accept
OBJECT=e579e0b0c95861dc282ed3cd269c89907f2392ec
СУД: repo=dev-harness; предмет=244; фаза=реализация; роль=adversary; вызов=3; сессия=Adv244c-2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=e579e0b0c95861dc282ed3cd269c89907f2392ec; предыдущий=contracts-244-impl-v1-vyzov1; исключение=слово владельца R-0826/R-0827, узкий вызов

## Область и результат

Узкая граница R-0826 и fail-closed R-0827. Доказанного нарушения production в исследованной области нет. ОСТАТОК в очередь architect: одиночная батарея 244 не различает удаление зачистки потомков; по judges.policy.testFinding=residual это недостаток теста при честном production, не FAIL. Нельзя считать эту батарею доказательством работы зачистки. `КЛАСС РИСКА` контракта — рисковый, безопасность. Внешняя доставка И5 здесь не утверждается.

## Собственные расписания

В изолированном мире настоящий `orch-loop`, receipt пишет scope-шим; `systemctl` синхронно создаёт MARK, GO или STOP непосредственно во время `reap_session`, до возврата проверки в launcher; контроль ничего не создаёт. После первого rc1 второй агент выходит rc0. Без маркера ожидали входа в wait, подтвердили ровно один запуск и подали STOP. `env -i PATH=… HOME=$PWD/tmp/h TMPDIR=$PWD/tmp/t LANG=C.UTF-8 GIT_CEILING_DIRECTORIES=$PWD/tmp VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B $PWD/tmp/schedule244.py` → rc0, сырой результат:

```
CASE none RC 0 CALLS 1 WAIT 1 EARLY 0 STOP_EXISTS True
CASE MARK RC 0 CALLS 2 WAIT 0 EARLY 1 STOP_EXISTS False
CASE GO RC 0 CALLS 2 WAIT 0 EARLY 1 STOP_EXISTS False
CASE STOP RC 1 CALLS 1 WAIT 0 EARLY 0 STOP_EXISTS False
```

Порядок здесь обеспечен синхронным shim systemctl, не задержкой. При MARK/GO сработала прежняя ранняя ветвь; при STOP ветвь ожидания не выбрана. Ожидание без события намеренно бессрочно до разрешающего маркера или STOP, не является таймаутом ошибки. STOP, созданный в ожидании, остаётся файлом при выходе; это наблюдение, не доказанное новое нарушение в узкой области. Уже существующие FIFO-клетки in-window и after-publication при испытании ниже зелёные.

## Мутации и положительный контроль

`env -i … python3 -B $PWD/tmp/attack244.py` → rc0. `…` — та же среда, что выше. Скрипт использует независимую временную установку и настоящие клетки `probe.exercise`; предмет не изменён. Сырые итоги:

```
MUTATION honest {'loop-refusal': True, 'loop-early-marker-rc1': True, 'loop-clean': True}
MUTATION ignore-early-marker {'loop-refusal': True, 'loop-early-marker-rc1': False, 'loop-clean': True}
MUTATION no-cleanup {'loop-refusal': True, 'loop-early-marker-rc1': True, 'loop-clean': True}
MUTATION rc1-is-success {'loop-refusal': False, 'loop-early-marker-rc1': True, 'loop-clean': True}
```

Первый мутант удаляет только проверку отсутствия MARK в условии выбора ветви; второй заменяет вызов `reap_session` на `:`; третий заменяет ранний rc1 на rc0 до выбора ветви. На первом `RED loop-early-marker-rc1`, на третьем `RED loop-refusal`; честный сосед `loop-clean` в обоих зелёный. Полная батарея против второго: `env -i PATH=… HOME=$PWD/tmp/h TMPDIR=$PWD/tmp/t LANG=C.UTF-8 GIT_CEILING_DIRECTORIES=$PWD/tmp VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.0.0/shellcheck python3 -B $PWD/tmp/full244.py` → rc0; `KLETKI 45 KRASNYH 0`, `FULL_MUTATION no-cleanup RC 0`. В этом вызове ошибочно указан путь shellcheck 0.0.0; режим `--repo` его не вызывает, и наблюдаемая зелень к нему не относится. Сценарии loop используют systemctl-шим, возвращающий 1, и не имеют живого потомка для обнаружения удаления cleanup. Источник ошибочного механизма — удаление существующего вызова; проверяемое закрытие — предъявить живой остаток процесса и отличить его зачистку от отсутствия. Это остаток проверки, не утверждение о дефекте честного loop.

Из результата полной батареи: `GREEN loop-marker-in-window`, `GREEN loop-marker-after-publication`; в обоих `SCHEDULE ... PHASES before 1,published 1,before 2,published 2,idle 2 CALLS 2 COUNTERS 2/2`. Live-launcher cells: W8 `RC 1 OMP 0 CHECK 1`, отсутствие config/models/agent сева `RC 1 OMP 0 CHECK 2`; R0 и dev `RC 0 OMP 1`. source.json связывает каждую названную мутацию fail-closed с красными клетками и честным соседом; повтор всех штатных обманок не заявляется.

## Регресс и пределы

`git diff origin/main..e579e0b0c95861dc282ed3cd269c89907f2392ec -- ops/server/user/orch-loop` → rc0: изменены только комментарии к уже существующей ветви rc1, код loop относительно полученного origin/main не менялся. Это обзор diff, не доказательство отсутствия регрессий в остальных файлах. Полную авторскую батарею честного предмета повторно не запускал; позитивный контроль выше — адресные клетки оригинального production. Не проверены живая внешняя доставка И5, реальный systemd пользователя, исчерпывающие межпроцессные расписания и все отдельные мутации карты source.json. Другие классы обманок за пределами узкого санкционированного вызова заново не исследовались.

НЕ ЗАЩИЩАЕТ: в контракте adversary назван совместно с reviewer лишь ловцом умышленной подмены доверенных Git/node/установки и внешних daemon-ов; такой вход выведен за модель угроз. ОСТАТОК: К-16 — не укусил: собственные команды подменяют только disposable systemctl/scope для наблюдения, не доверенную установку и не внешний daemon; указанные выше выводы не объявляются проверкой компрометации.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv244c-2` → rc0:

```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv244c-2	e579e0b0c95861dc282ed3cd269c89907f2392ec
adversary	openai-codex/gpt-6.1-terra	allowed	Adv244c-2	e579e0b0c95861dc282ed3cd269c89907f2392ec
```

## Дополнительный полный прогон

`env -i … python3 -B $PWD/tmp/full244two.py` (та же среда с pinned shellcheck 0.11.0) исполнил полную батарею последовательно против двух мутаций. Для ignore-early-marker сырой итог: `RED loop-early-marker-rc1`, `KLETKI 45 KRASNYH 1`, `FULL_MUTATION ignore-early-marker RC 1`. Для rc1-is-success итог полного прогона в доступном выводе отсутствует; предметная краснота подтверждена адресным прогоном выше, не приписывается полной батарее. Скрипты в tmp были одноразовыми; механизм и наблюдения перечислены здесь.
