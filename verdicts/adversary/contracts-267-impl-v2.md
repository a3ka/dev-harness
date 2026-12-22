accept
OBJECT=99fe543df1bbd7c6a038acfcdc6ab3df4a02bd32
СУД: repo=dev-harness; предмет=267; фаза=реализация (замороженный 267/1); роль=adversary; вызов=2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv267b; SHA=99fe543df1bbd7c6a038acfcdc6ab3df4a02bd32; предыдущий=verdicts/adversary/contracts-267-impl-v1.md (FAIL К-01)

## К-01 предыдущего вердикта — закрыт

Проверен новый OBJECT, не предыдущий кандидат. В отдельном cwd с `registry/ci-steps.tsv` каждая запись имеет четыре TAB-поля: kind, key, вес 1, команда; раннер вызывается `CI_LEGKIJ_TIMEOUT_SECONDS=<лимит> bash <копия>/scripts/run_ci_lane.sh <key> later`. После первой записи помещалась `legkij<TAB>later<TAB>1<TAB>echo LATER`.

- `nested`, команда `timeout --verbose --kill-after=0.2s 0.2s bash -c 'trap "" TERM; sleep 4'`, лимит 5 → rc137, диагностика вложенного TERM/KILL, `lane: отказ ключа nested (rc=137)`; `LEGKIJ_TIMEOUT` и `LATER` отсутствуют.
- `fake`, команда `printf 'timeout: sending signal KILL to command example\n' >&2; exit 137`, лимит 5 → rc137, та же строка команды, `lane: отказ ключа fake (rc=137)`, без `LEGKIJ_TIMEOUT` и `LATER`.
- `control`, команда `exit 137`, лимит 5 → rc137, без `LEGKIJ_TIMEOUT` и `LATER`.
- Положительный контроль: `real`, команда `trap '' TERM; sleep 8`, лимит 1 → rc124 через 3 с, диагностика внешних TERM/KILL и `lane: LEGKIJ_TIMEOUT real (1s)`; поздний ключ не запущен.
- R-1257: лимиты `0`, `+1`, `1000000000` и заданный пустой → rc1 `LEGKIJ_TIMEOUT_CONFIG`, команда и следующий ключ не исполняются; `00001` → rc0, выполнены быстрый и следующий ключи. Полная батарея дополнительно проверяет границу, default и эквивалентные записи.

## Последствия дельты stderr

С тем же способом запуска: `exec 3>&-; echo diagnostic >&2; exit 7`, `exec 2>&3; echo diagnostic >&2; exit 7`, `exec sh -c "echo diagnostic >&2; exit 7"`, `cd /; pwd; echo diagnostic >&2; exit 7` → rc7, диагностика сохранена; `set -e; false; echo bad` → rc1 без `bad`; `trap 'echo trapped >&2' ERR; false; exit 7` → rc7 и `trapped`; незакрытая кавычка `echo '` → rc2, ошибка bash без ложного LEGKIJ_TIMEOUT. `step` с `echo diagnostic >&2; exit 7` при невалидном лимите → rc7 и диагностика, CONFIG нет. Команды `exec 3>&-; echo after-close >&2; exit 7` для обоих kind → rc7 и `after-close`; объединённый канал `printf one; printf two >&2; printf three; printf four >&2; exit 7` → `onetwothreefour`, rc7. При stderr в `/dev/null` оба вида выполнили команду с rc0; при закрытом fd 2 оба вида вывели `executed` на stdout. Эти пробы не утверждают атомарность или глобальный порядок вывода параллельных процессов.

ОСТАТОК: same-uid-процесс самой команды может подделать источник таймера. `legkij`-команда `printf 'timeout: sending signal KILL to command example\n' > /proc/$PPID/fd/2; exit 137`, лимит 5 → rc124 и `lane: LEGKIJ_TIMEOUT parent (5s)` без истечения внешнего лимита. Это не блок данного контракта: `НЕ ЗАЩИЩАЕТ` явно исключает компрометацию same-uid, а команда здесь сама адресует fd родителя. Обычный вложенный timeout и обычный stderr, составлявшие К-01, такого доступа не требуют и теперь корректны. Ловец исключения — reviewer. Строк `НЕ ЗАЩИЩАЕТ` с ловцом adversary нет.

## Чувствительность и честный контроль

В двух одноразовых клонах OBJECT независимо изменены оба вызова `bash -c "exec 2>&3; $cmd"`: мутант 1 заменил их на `bash -c "$cmd"` (старая классификация общего stderr), мутант 2 — на `bash -c "exec 2>&2; $cmd"` (нейтрализация разведения). Для каждого клона по отдельности `nice -n 10 bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh --repo <клон> --case <клетка>`:

| Мутант | Клетка | rc и наблюдение |
|---|---|---|
| 1 | lane-nested-timeout-137 | 1, RED, наблюдаемый rc124, CELLS 1 FAILURES 1 |
| 1 | lane-fake-escalation-stderr | 1, RED, наблюдаемый rc124, CELLS 1 FAILURES 1 |
| 2 | lane-nested-timeout-137 | 1, RED, наблюдаемый rc124, CELLS 1 FAILURES 1 |
| 2 | lane-fake-escalation-stderr | 1, RED, наблюдаемый rc124, CELLS 1 FAILURES 1 |

Честный production `--repo .` и независимая честная модель `--model`: каждый rc0 `CELLS 64 FAILURES 0`. `--stabs` rc0 `STABS 30 ZHIVYH 0`; `normalize-by-command-stderr CONTROL True NAMED_RED True HONEST_NEIGHBOR True`, красны обе клетки; `never-normalize-137` краснит только `timeout-kill`, сосед `lane-status-137` зелёный. Н-39 соблюдён: связи стабов определены исполняемой картой architect, не прозой контракта.

## Регресс и область

Команды последовательно, nice -n 10, TMPDIR внутри копии, PYTHONDONTWRITEBYTECODE=1, заданный shellcheck 0.11.0: `gen_ci_steps.sh --check`, `verify_ci_parity.sh`, `check_ci_weights.sh`, `check_provodka.sh . contracts/267-incr-okno-merge-base.md`, семейство 267 `--repo .`, `--model`, `--stabs`, `--catalog`, `--sintaksis`, `check_context.sh`, и `fixtures/ci_gen_083/red_ci_a_083.sh` — все rc0; последняя: `083-батарея: ok=142 FAIL=0`. Различий parity 0, весов 182. Проверки выполнены цепочкой с `&&`, итог цепочки rc0.

`git diff --stat a02805b61 99fe543df` и по-коммитный `--name-only`: implementer изменил только `scripts/run_ci_lane.sh`; architect — только `fixtures/ci_gen_083/red_ci_a_083.sh` и файлы `fixtures/workshop_project/incr_merge_base_267/`; зоны соблюдены. Это scoped-повтор исправления §246, а не новый полный поиск. Независимость ролей: авторы OBJECT implementer и architect, не adversary. Новых блоков не установлено.

Setup исходного назначенного каталога → rc1 `JUDGE_OBJECT_MISMATCH`; создана разрешённая вложенная копия, checkout OBJECT на wip/267/adversary, повторный setup → rc0. Источник факта модели (`bash scripts/models_actual.sh --tsv --bind --session Adv267b`), полный вывод:

```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv267b	99fe543df1bbd7c6a038acfcdc6ab3df4a02bd32
adversary	openai-codex/gpt-6.1-terra	allowed	Adv267b	99fe543df1bbd7c6a038acfcdc6ab3df4a02bd32
```
