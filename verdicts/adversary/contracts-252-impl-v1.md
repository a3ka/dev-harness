FAIL
OBJECT=a21f46befca5c5c5e1a23a7ec6546b896a22e408
СУД: repo=dev-harness; предмет=252; фаза=реализация; роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary252a; SHA=a21f46befca5c5c5e1a23a7ec6546b896a22e408; предыдущий=нет

## БЛОК 1 — слияние при запрещённом повторе СУД

ОБЯЗАТЕЛЬСТВО: contracts/252-architecture-actors.md, «Интерфейс и грамматика»: после СУД и пустой строки в пояснении не допускается повторная строка `СУД:`; неконформная шапка/поля — `CRITIC_VERDICT_INVALID`, rc 1, merge отсутствует. `scripts/merge_architecture_pr.sh:300-301` вместо этого запрещает только префикс `СУД: ` с пробелом.

СОСТОЯНИЕ: настоящий Git в синтетическом мире `probe.world`: корректный committed critic accept, который предок HEAD и origin/main; в конец пояснения добавлена строка `СУД:forged` и новый blob закоммичен и авторизован. Никаких подмен доверенного origin, трасс или кода двери. Ожидание: именованный отказ и ноль merge. НАБЛЮДЕНИЕ: rc 0, `СЛИТО`, в журнале один `gh pr merge ... --match-head-commit <head>`; честный сосед без добавления строки также rc 0. Класс причины: неодинаковая грамматика зарезервированной строки и её проверки. Закрывающее свойство: любой повтор зарезервированного `СУД:` после шапки отказывается независимо от пробела.

Воспроизведение на OBJECT из корня (создаёт только временные миры; fake-gh делает локальный Git merge, реальную сеть не вызывает):

```sh
python3 - <<'PY'
import sys, tempfile
from pathlib import Path
sys.path.insert(0, 'fixtures/workshop_project/architecture_actors_252')
import probe
script = Path('scripts/merge_architecture_pr.sh').read_text()
for attack in (False, True):
    with tempfile.TemporaryDirectory() as d:
        t = Path(d)
        project, harness, env, argv, sha = probe.world(t, 'one-account', script)
        if attack:
            with (harness / argv[7]).open('ab') as f:
                f.write('СУД:forged\n'.encode())
            ref = probe.commit(harness, 'invalid evidence', 'critic')
            probe.git(harness, 'update-ref', 'refs/remotes/origin/main', ref)
            argv[5] = ref
        p = probe.call(argv, project, env)
        events = (t / 'events.jsonl').read_text()
        print('attack=', attack, 'rc=', p.returncode, 'stdout=', repr(p.stdout))
        print('merge=', [s for s in events.splitlines() if '"pr", "merge"' in s])
PY
```

Измерено: оба `rc=0`, оба содержат `СЛИТО` и ровно один merge. SHA мира генерируется при выполнении.

## БЛОК 2 — неименованный отказ на неконформном blob

ОБЯЗАТЕЛЬСТВО: канонический verdict — UTF-8; неконформная шапка/поля дают `CRITIC_VERDICT_INVALID`, rc 1. СОСТОЯНИЕ: тот же мир и честный blob, к пояснению добавлены байты `d0 0a`, blob закоммичен и разрешён. НАБЛЮДЕНИЕ: rc 1, пустой stdout, Python traceback `UnicodeDecodeError: 'utf-8' codec can't decode byte 0xd0 ... invalid continuation byte`; merge не вызван. Причина: `git_evidence` декодирует stdout через `subprocess.run(..., text=True)` до валидации и не перехватывает ошибку (`scripts/merge_architecture_pr.sh:264-281`). Свойство закрытия: неконформные байты дают именованный отказ, не traceback. В приведённом выше воспроизведении заменить добавляемые байты на `f.write(b'\xd0\n')` и вывести `p.stderr` вместо `merge`.

## БЛОК 3 — ошибки среды и грамматики неверно классифицированы

При том же честном мире и PATH с `bash`, `python3`, `readlink`, `dirname`, но без `gh`: rc 1 и `FileNotFoundError: ... 'gh'`, а не `DOOR_INFRA_ERROR` rc 2; merge нет. `call()` запускает отсутствующий исполняемый файл без обработки `OSError` (`scripts/merge_architecture_pr.sh:143-147`). Отсутствие рантайма не является предметным отказом. Воспроизведение: внутри цикла выше после `probe.world` создать `tools = t/'tools'; tools.mkdir()`; для каждого имени из `('bash','python3','readlink','dirname')` выполнить `(tools/name).symlink_to('/usr/bin/'+name)` и назначить `env['PATH']=str(tools)`; напечатать rc и stderr.

Отдельно неконформный `--evidence-ref bad` при fake-gh с `#!/bin/sh\nexit 1\n`: rc 2 `DOOR_INFRA_ERROR: gh pr view ...`, хотя контракт требует для неконформного аргумента `EVIDENCE_ARGUMENT_INVALID`, rc 1. Проверка аргументов расположена после сетевого запроса (`scripts/merge_architecture_pr.sh:231,248-252`). Воспроизведение: после `probe.world` присвоить `argv[5]='bad'`, записать указанный скрипт в `t/'bin/gh'`, chmod 0755, вызвать `probe.call`. Закрывающее свойство: грамматика независима от состояния внешнего инструмента, а отсутствие инструмента классифицируется как среда.

## Таблица проверки задания

Все приёмочные прогоны — последовательно, `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Полные выводы наблюдались при суде; временные миры не доставляются как артефакт.

| Раздел | Статус и наблюдение |
|---|---|
| а | **не закрыто**: БЛОК 1–3. `B --repo .` rc0, 49 клеток, FAILURES 0: other-head, fail, escalate, worktree-only/repair, недостижимый/не в HEAD ref, вердикт после ref, чужой author/PR, duplicate field проверены. Отдельно все режимы файла и спецсимволы не перебраны. |
| б | Частично: в `B --repo .` три равенства сессий `ACTORS_NOT_INDEPENDENT`, чужая роль/модель/object `ACTOR_TRACE_MISMATCH`, отсутствующая трасса rc2; `renamed-sessions`, одинаковые модели и steward зелёные. Подмена фактической принадлежности вызова сессии вне доверенной границы. |
| в | Частично: лог позитивного соседа содержит только `pr view`, `api --paginate .../check-runs`, npm, `pr merge`; `reviews` и `api user` не вызывались. Поиск `ARCH_CRITIC_LOGINS|merge_architecture_pr.sh|/reviews` в scripts, roles, .omp/agents, docs не обнаружил живой старый маршрут. Важно: fake-gh батареи **отвечает** на `api user` и `reviews`, а не отказывает, вопреки описанию задания; это не доказывает отсутствие вызовов без журнала. |
| г | Частично: матрица `B --repo .` ловит красный CI, красную вторую страницу, чужого app, чужой/грязный checkout, baseline FAIL, L2/L3, отсутствие COMPLIOR; позитив даёт ровно один match-head merge и два родителя. Отдельный fake-gh с отказом merge: rc2 `DOOR_INFRA_ERROR`, вызов записан ровно один раз, успех не напечатан. |
| д | Частично: `B --model`, `--stabs` rc0, 49 клеток, 8 стабов `NAMED_RED True HONEST_NEIGHBOR True`; 186 `--repo .`, `--model`, `--stabs` rc0, ZHIV не наблюдалось. Независимые мутации production в синтетическом мире: удаление origin/main-ancestry поймано `unreachable-ref`, удаление сверки OBJECT — `other-head`, удаление `--paginate` — `ci-page-two-red`; все три ошибочно сливают в мутанте, честный сосед зелёный. Удаление проверки режима `100644` прошло все 49 клеток B: FAILURES 0; это остаток батареи, не дефект честного production. Полностью миграцию всех старых login-мутаций и уникальность каждого splice отдельно не измерял. |
| е | Частично: `git diff --name-only f1dab5d22 a21f46bef` выдал 8 файлов, все в перечисленных зонах. `npm run gen:harness -- --check`, `bash scripts/check_ceilings.sh`, `bash scripts/check_provodka.sh --grammar . contracts/252-architecture-actors.md`, `bash scripts/gen_ci_steps.sh --check`, `bash scripts/check_sdacha.sh . contracts/252-architecture-actors.md --run` — все rc0; последний: `СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=0)`. Побайтное сравнение нормы 186/2 отдельно не выполнено. |

Другие результаты: B `--legacy` rc0 `EXPECTED_REFUSAL rc=1 AUTHOR_IS_MERGER`; `--catalog`, `--sintaksis`, `red_actors_252_context.py` rc0, последний `MISSING 0 EXTRA 0`. Пустые страницы check-runs: rc1 `CI_NOT_GREEN_ON_HEAD`, без merge. Мутация постоянного назначения модели в 186 `--stabs` поймана (`stub_hardcode_glm`, `stub_hardcode_gpt`, rc1 `CRITIC_MODEL_MISMATCH`). Не весь класс возможных констант или чужих полей исчерпан.

## ОСТАТОК и замечания к проверке

- ОСТАТОК: К-16 — не укусил: `B --repo .` rc0, `merger-is-author` rc1 `ACTORS_NOT_INDEPENDENT`; подделку доверенных JSONL, origin и принадлежности процесса не испытывал: это явно вне границы, ловец reviewer/станционный аудит START.
- ОСТАТОК: К-16 — не укусил: fake-gh локально мержит только toy Git; корректность содержательного accept и реальные GitHub ruleset/права не испытывались; ловцы независимый суд/checker и ruleset/MIGRATION.md.
- ОСТАТОК: К-09 — укусил: удаление проверки режима blob `if not entry or entry[0] != '100644':` → `if False:`; прогон `probe.cell(mutant, case)` по всем `probe.CELLS` даёт 49/49 OK. Честная реализация режим проверяет, поэтому это остаток architect, не отдельный production-блок. Двусторонняя клетка: executable/symlink против regular blob.
- ОСТАТОК: К-08 — укусил: `bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --stabs` rc0 помечает `stub_silent_glm_fallback` и `stub_nfkc` как caught, хотя оба дают `IndentationError`, а не предметное различение. Ловец architect; честные соседи для этих двух синтаксически сломанных стабов не доказаны данным выводом.
- ОСТАТОК: К-16 — не укусил полностью: произвольный враждебный рантайм/все нормализаторы не исчерпываются конечной батареей; ловцы critic/adversary/reviewer. Непосредственно испытаны пустые страницы и отсутствие gh; последний — доказанный production-БЛОК 3, не прикрыт остатком.

## Не проверено

Реальный GitHub/слияние внешних PR — NOT_RUN по границе задания; все данные и merge синтетические. Отдельно не выполнены исчерпывающий перебор путей/режимов blob, гонка перемещения ref, прямые подмены TSV адаптера и побайтовая сверка нормы 186/2; зелёная батарея не является доказательством этих дополнительных сценариев. Предмет не менялся.
