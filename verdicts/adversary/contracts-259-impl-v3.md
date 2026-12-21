accept
OBJECT=0abee4731c6f4d5b480b46b6e96cf602b4f1c517
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=259; фаза=реализация v2; роль=adversary; вызов=5; сессия=Adv259z; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=0abee4731c6f4d5b480b46b6e96cf602b4f1c517; предыдущий=Adv259y accept на c795773a7 (вызов 4); основание=повтор на финальном OBJECT после исправления Б-1/Б-2 (246).

## Область и решение

Повтор ограничен двумя блоками reviewer и последствиями дельты; это не новый полный поиск. `git diff --stat c795773a7 0abee4731` rc0: 11 файлов fixtures/workshop_project/fast_done_reviewer_259 и только один production-файл scripts/lib_fast_track.py, всего 12 файлов. `git grep -n qualified_scope_environment 0abee4731` rc1, вывода нет. Удалённая функция проверяла пустой mapping env workflow и job; оставшаяся qualified_environment проверяет в точности это и дополнительно env целевого шага. Отдельная охрана не потеряна.

В main установка вызывается после разбора argv, до чтения кандидата; прежний локальный `except Refusal: pass` оставлен, и перемещён под внешний try. Прочие исключения установки теперь закрыто дают rc2 `NOT_DETERMINED: input`, а не traceback/rc1. Адресные ctx-order и ctx-order-fixed на OBJECT зелёны (также входят в полный --repo), --installation rc0 `HISTORICAL_BASE 884dc49f00527c15e74b4eddf28ef9f6485a4ffa RC 0`. Б-1 и Б-2 закрыты на предъявленной дельте; нарушения production не доказаны.

ОСТАТОК: К-14 — не укусил на `nice -n 10 python3 -B fixtures/workshop_project/fast_done_reviewer_259/probe.py --repo . --case shell/f1-comment`: rc0, `HONEST_NEIGHBOR shell/f1-comment shell/f1-clean True`, `CELL shell/f1-comment GREEN SUBJECT_RC 1`, `CELLS 1 FAILURES 0`. Это адресная проверка, не исчерпывающая квалификация Python.

ОСТАТОК: К-16 — не укусил на `nice -n 10 python3 -B fixtures/workshop_project/fast_done_reviewer_259/probe.py --repo . --case shell/ctx-shadow-yaml`: rc0, `HONEST_NEIGHBOR shell/ctx-shadow-yaml shell/ctx-clean True`, `CELL shell/ctx-shadow-yaml GREEN SUBJECT_RC 1`, `CELLS 1 FAILURES 0`. Полная квалификация consumer/зависимостей не выполнялась; ловцы reviewer/adversary и реальный CI, неизвестные ошибки доверенной среды не доказаны отсутствующими.

## Исполнение и собственные мутации

Среда: `TMPDIR=$PWD/tmp/j PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`; команды последовательно под `nice -n 10`. B = `bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh`. Цепочка B --model, --catalog, --sintaksis, --stabs (полный один раз), --repo . выполнена через && и завершилась rc0; следовательно каждая из пяти команд rc0. Сырые итоги по порядку: `CELLS 665 FAILURES 0`; `CELLS 665 STABS 344`; у --sintaksis нет отдельной итоговой строки; `ZHIVYH 0`; `CELLS 665 FAILURES 0`. --repo включает 14 no-git отказов rc2 и 14 соответствующих успешных git-соседей rc0. Исполнение CI на удалённом HEAD, живого GitHub и реальных продуктовых репозиториев не заявляется.

Одноразовый клон `git clone --local --no-hardlinks . tmp/mut` rc0. Мутации поочерёдно заменяли только `except`/расположение раннего installation в scripts/lib_fast_track.py, между ними и после исходник восстанавливался.

1. Перенос installation() обратно за пределы внешнего try: `probe.py --repo tmp/mut --case lib/cli-nogit-scope` rc1, `RED RC,OUTPUT SUBJECT_RC 1`, traceback FileNotFoundError; `HONEST_NEIGHBOR ... True`. Отдельный `lib/cli-git-scope` rc0 GREEN SUBJECT_RC 0. `lib/ctx-order` и `lib/ctx-order-fixed` rc0 GREEN. Таким образом адресная клетка ловит именно старый Б-1, не ломая честного соседа.
2. Замена только раннего `except Refusal:` на `except Exception:`. Все 14 клеток `shell|lib/cli-nogit-{scope,classify,card-path,subject-admit,spawn-admit,admit,done}`, каждая отдельной командой `probe.py --repo tmp/mut --case CASE`, rc0, `GREEN SUBJECT_RC 2`, `HONEST_NEIGHBOR ... True`, `CELLS 1 FAILURES 0`. Отдельно `lib/ctx-order` и `lib/ctx-order-fixed` также rc0 GREEN. Это живой мутант относительно этих предъявлений, не утверждение о полном прогоне всех 665 клеток на мутанте.

ОСТАТОК К-08, architect/reviewer: указанное семейство не различает проглатывание временного сбоя ранней установки. Независимая проба в отдельном `world.world('empty-reviews')`: через sitecustomize единственный первый `subprocess.run` с argv[0] `git` бросает `OSError('temporary failure')`, последующие вызовы нормальны; вызов настоящей lib CLI `done --repo ROOT --card world.CARD --reason 'fixture closure'`, затем `git cat-file -t refs/tags/<world.TAG>`. Честный код: rc2, stdout пустой, stderr `NOT_DETERMINED: input\n`, tag rc128 отсутствует. Мутант с `except Exception: pass`: rc0, stdout `v1\n`, stderr пустой, tag rc0 `tag\n`. Источник сбоя здесь намеренно синтетический хук среды; он показывает пропуск в тесте мутированной реализации, а не дефект честного production и не доказывает достижимость такой подмены в доверенной среде. По testFinding=residual замечание отправляется architect, не FAIL.

Дополнительная проба PATH в отдельных синтетических мирах `empty-reviews`, команда scope с настоящими base/head: поддельный git с rc0 и пустым выводом дал прежнему c795773a7 и OBJECT одинаковые rc2, stdout пустой, `NOT_DETERMINED: profile.base`; поддельный git, печатающий чужой toplevel `/`, дал тот же результат у обоих. Обёртка, отказывающая первому `rev-parse --show-toplevel` (Refusal) и делегирующая остальные вызовы настоящему git, дала прежнему и новому коду одинаковые rc0 `FAST_TRACK_SCOPE 0\n`. Это не утверждение безопасности поддельного Git: он вне замороженной модели угроз; проверено отсутствие ухудшения в этих трёх конкретных входах.

Ветви остальных задач вне области повтора, ранее названные R-1/R-2/R-6…R-14, остаются в очереди architect/reviewer/CI. Подробные исходные классы и границы прежнего accept Adv259y не переобъявляются закрытыми этим повтором. Scope shell фикстура вызывает настоящую check_fast_track_scope.sh, прочие shell-клетки используют прозрачный bash exec library CLI, а не все предварительные станционные двери.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv259z` rc0:

```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adv259z	0abee4731c6f4d5b480b46b6e96cf602b4f1c517
adversary	openai-codex/gpt-6.1-terra	allowed	Adv259z	0abee4731c6f4d5b480b46b6e96cf602b4f1c517
```
