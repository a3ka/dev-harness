accept
OBJECT=7fc32a366e0ed4bd5630a4deaaed18af579a667b
СУД: repo=dev-harness; предмет=252; фаза=контракт; роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra; предыдущий=нет; исключение=нет; сессия=Crit252a; модель-факт=openai-codex/gpt-6.1-terra; SHA=7fc32a366e0ed4bd5630a4deaaed18af579a667b

Суд ограничен закоммиченным кандидатом; это не разрешение на изменение frozen 186. Риск обоснован: дверь принимает решение о слиянии. Два заменяемых обязательства названы адресно, остальное сохранено, подлинность трасс и принадлежность выбранной сессии процессу явно за доверенной границей станции. Слово владельца на замену ещё не получено.

СОВЕТ contracts/252-architecture-actors.md:31 — в батарее нет отдельных клеток для каждого неконформного варианта CLI (включая повтор флага и символьный evidence-ref). Это остаток тестирования, не доказанный дефект честной модели; ловец — architect и reviewer реализации.

## Проверено

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 7fc32a366e0ed4bd5630a4deaaed18af579a667b --subject 252 --role critic` — rc 0.
- `env -i ... SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 bash scripts/check_sdacha.sh . contracts/252-architecture-actors.md --run` — rc 0, `СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=0)`. Env: PATH станции, HOME=$PWD/tmp/h, TMPDIR=$PWD/tmp/t, LANG=C.UTF-8, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, GIT_CEILING_DIRECTORIES=$PWD/tmp. Сдача включает model, stabs, repo-before, legacy, catalog, syntax, census, threat, hygiene, spec, полный dry provodka и grammar; каждый с ожидаемым rc.
- В том же env `bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --stabs` — rc 0: 49 клеток, 8 стабов, FAILURES 0; каждый из foreign-head, fail-accepted, self-judge, wrong-model, worktree-evidence, unreachable, skip-trace, unpinned-merge показал `NAMED_RED True HONEST_NEIGHBOR True`. В том числе trace-missing rc2, не зачтён как красное.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/252-architecture-actors.md` — rc 0, `OK`.
- В том же env `bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --legacy` — rc 0, `LEGACY EXPECTED_REFUSAL rc=1 AUTHOR_IS_MERGER`.
- В том же env `bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --repo . --case one-account` — rc 1, `CELL one-account RED rc=2`, старый субъект вывел usage; интерфейсная краснота, не заявленный предметный отказ.

## Собственные мутации и будущие refs

Команда `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 GIT_CEILING_DIRECTORIES="$PWD/tmp" python3 -B "$PWD/tmp/critic_mutations.py"` — rc 0. В одноразовых Git-мирах использованы `build.model`, `build.replace`, `probe.cell`; собственные изменения — отключить сравнение OBJECT, проверку accept и проверку предковости соответственно. Оракул заранее определён probe; `oracle_ok=False` в мутантном плохом входе означает отличение от требуемого отказа. Сырой вывод:

```text
m1 honest one-account oracle_ok= True rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head d3fe74b60f4c8732c9cc8983ee8c8bd587e4d343\n' stderr= ''
m1 mutant_bad other-head oracle_ok= False rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head 503ccb351df26827960a00092ddf7f68e48b5c0b\n' stderr= ''
m1 mutant_neighbor one-account oracle_ok= True rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head 3d0550f3e8a2fe3c3f85fde0d735735949f3c7e5\n' stderr= ''
m2 honest one-account oracle_ok= True rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head 3d0550f3e8a2fe3c3f85fde0d735735949f3c7e5\n' stderr= ''
m2 mutant_bad escalate oracle_ok= False rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head 310b4b9a861eb888d308de963ad8ef3bac4f669e\n' stderr= ''
m2 mutant_neighbor one-account oracle_ok= True rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head e51d1365499a425814743ccfbe666cfd81e9fc65\n' stderr= ''
m3 honest one-account oracle_ok= True rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head e51d1365499a425814743ccfbe666cfd81e9fc65\n' stderr= ''
m3 mutant_bad not-in-head oracle_ok= False rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head 83eb75d4d74c79121b3fee48cb68bc76389c3f9a\n' stderr= ''
m3 mutant_neighbor one-account oracle_ok= True rc= 0 stdout= 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head 0a90ba82b239a7920ed616b6018b08d8ce18fec9\n' stderr= ''
```

Атака refs: `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 GIT_CEILING_DIRECTORIES="$PWD/tmp" python3 -B "$PWD/tmp/critic_tags.py"` — rc 0. Один настоящий Git-мир `ci-red`, те же вход и модель; между вызовами добавлены frozen/contracts/999/1, более поздний коммит в харнессе, обновлён origin/main и добавлен frozen/contracts/998/1. Снятые до каждого вызова отпечатки проверяют отсутствие эффекта субъекта. Сырой вывод:

```text
before: 1 'CI_NOT_GREEN_ON_HEAD\n' '' no_effect True
after: 1 'CI_NOT_GREEN_ON_HEAD\n' '' no_effect True
same_result True
```

Честный сосед `evidence-ancestor` в полном --stabs: rc 0, OK, более поздний собственный коммит и frozen-тег не помешали разрешённому предку. Равная creatordate здесь не является критерием: door читает явно заданный SHA, а не выбирает снимок по дате.

## Карта классов

К-01: чисто — check_sdacha --run rc 0, precision rc 0.
К-02: чисто — вход задания и contract §Существующее/Инварианты.
К-03: чисто — fork 252 и frozen 186, адресная замена при условии слова владельца.
К-04: чисто — зоны и census контракта; сдаточный census rc 0.
К-05: чисто — критерий приёмки и команды листа сдачи.
К-06: чисто — stabs trace-missing rc2, отказы среды не засчитаны стабу.
К-07: чисто — stabs: one-account и evidence-ancestor rc0, реальный Git merge.
К-08: чисто — stabs rc0 и собственные три мутации выше.
К-09: чисто — входы --stabs, в том числе architect/steward, перестановка реестра и формат СУД; остаток CLI назван советом.
К-10: чисто — probe.cell проверяет merge argv, родителей и отпечатки до/после.
К-11: чисто — probe.CELLS и fingerprint до вызова субъекта.
К-12: чисто — Git plumbing и настоящие models_actual/check_sud_model в модели.
К-13: н/п — секреты и живые сетевые данные не входят в синтетический мир.
К-14: чисто — stabs честные соседи и sud-field-order/tab зелёные.
К-15: чисто — --stabs 49 клеток, 8 стабов, каталог входит в сдачу rc0.
К-16: чисто — класс рисковый и доверенная станционная граница, contract §Модель угроз.
К-17: н/п — станционная дверь, продуктовые операции 188 не меняются.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit252a` rc 0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit252a	7fc32a366e0ed4bd5630a4deaaed18af579a667b
critic	openai-codex/gpt-6.1-terra	allowed	Crit252a	7fc32a366e0ed4bd5630a4deaaed18af579a667b
```

Запись вызова сверена с HANDOFF ветки wip/011/s1/orchestrator; автор форка — другая сессия. Модель назначена конфигом, совпадение модели не само по себе нарушение независимости.

## Не проверено и что необходимо для freeze

Реальный внешний PR, настройки GitHub и production после реализации не проверялись; контракт и батарея до реализации не дают доказательства правильности будущей реализации. Нужны независимое подтверждение класса форка и слово владельца на конкретную замену двух обязательств 186, затем предусмотренные маршрутом freeze и суды реализации. Сейчас ОТВЕЧЕНО: нет; этот accept не заменяет разрешение владельца.
