accept
OBJECT=ac9e52e324982e75232c3beb1297fea4df6367b7
СУД: repo=dev-harness; предмет=252; фаза=реализация; роль=adversary; вызов=2; модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary252b; модель-факт=openai-codex/gpt-6.1-terra; SHA=ac9e52e324982e75232c3beb1297fea4df6367b7; предыдущий=Adversary252a FAIL (1a6024ada, OBJECT a21f46bef)

## Узкий повтор и регресс

Судится закоммиченный OBJECT, автор исправления implementer, автор этого вердикта — другая сессия. Сравнение модели с автором не критерий независимости. Тяжёлые команды выполнялись последовательно в `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. `B = bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh`.

| Проверка | Результат |
|---|---|
| БЛОК 1: повтор зарезервированной строки | Закрыт на воспроизведении и соседях. Добавленные в закоммиченный и разрешённый blob `СУД:forged`, `СУД: forged`, повтор после пустой строки, без конечного LF, с NBSP после двоеточия, с CRLF, а также строки `OBJECT=`, `REPOSITORY=`, `PR=`, `AUTHOR_SESSION=` дали rc1 `CRITIC_VERDICT_INVALID`, пустой stderr, 0 merge. Честный сосед rc0, один merge. |
| БЛОК 2: невалидные байты | Закрыт: `d0 0a`, overlong `c0 af`, суррогат `ed a0 80`, NUL и BOM в начале дали rc1 `CRITIC_VERDICT_INVALID`, stderr пуст, merge нет. Честный UTF-8 проходит. Миллион символов допустимой пояснительной строки и одиночный CR внутри пояснения приняты rc0; произвольная пояснительная часть не задаёт предела длины или запрета CR. |
| БЛОК 3: инструмент и грамматика | Закрыт на воспроизведениях: отсутствующий `gh` и неисполняемый `gh` в изолированном PATH: rc2 `DOOR_INFRA_ERROR: executable unavailable: gh`, traceback и merge нет. Fake-gh с exit 1 и 127: rc2 `DOOR_INFRA_ERROR`, merge нет. `--evidence-ref bad` при exit 1, newline в PATH вердикта, пробел в critic-session, повтор флага и лишний аргумент: rc1 `EVIDENCE_ARGUMENT_INVALID`, журнал gh пуст. В B проверены также неконформные PR/ref/path/session/flag при неработающем и отсутствующем gh. |
| К-09: режим blob | Закрыт: точечное удаление проверки режима в копии субъекта краснит обе клетки `verdict-symlink`, `verdict-executable`, причём `one-account` остаётся зелёной; полная `B --repo <мутант>` rc1 `CELLS 70 STABS 0 FAILURES 2`. Честная `B --repo .` обе клетки отвергает rc1 `NO_COMMITTED_CRITIC_VERDICT`, в целом rc0. |
| К-08: синтаксически сломанные стабы 186 | Закрыт: `bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --stabs` rc0; теперь до запуска `compile`, без syntax-ошибки; `stub_silent_glm_fallback caught: rc=1 output=CRITIC_MODEL_MISMATCH`, `stub_nfkc caught: rc=0 output=`. Исход сравнивается с честным контролем и отказы среды не засчитываются. |
| Регресс 252 | `B --repo .` rc0 `CELLS 70 STABS 0 FAILURES 0`; `B --model` rc0 то же; `B --stabs` rc0 `CELLS 70 STABS 14 FAILURES 0`, `ЖИВЫХ 0`; `--catalog`, `--sintaksis`, `--legacy` rc0, последний `EXPECTED_REFUSAL rc=1 AUTHOR_IS_MERGER`. `python3 fixtures/workshop_project/architecture_actors_252/red_actors_252_context.py` rc0 `MISSING 0 EXTRA 0`. |
| Регресс 186 | `bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo .`, `--model`, `--stabs` — каждый rc0. |
| Форма, зоны и шаги 1, 4–7 | `bash scripts/check_ceilings.sh`, `npm run gen:harness -- --check`, `bash scripts/check_provodka.sh --grammar . contracts/252-architecture-actors.md`, `bash scripts/check_sdacha.sh . contracts/252-architecture-actors.md --run`, `bash scripts/gen_ci_steps.sh --check` — каждый rc0; сдача: `двери=12 карта=17/17 дельта=0`. `git diff --name-only f1dab5d22 ac9e52e32` содержит только перечисленные в задании зоны. `git diff a21f46bef ac9e52e32 -- scripts/merge_architecture_pr.sh`: функциональная дельта — порядок проверки аргументов, обработка ошибок вызова и blob/зарезервированной строки; проверка шагов 1 и 4–7 не удалена и не ослаблена этим diff. Их поведение дополнительно проверено клетками B, включая вторую страницу CI и положительный match-head merge. |

## Воспроизведение

Предыдущий БЛОК 1 и соседи воспроизводятся на настоящем Git и синтетических трассах, без внешнего слияния. Запуск из корня OBJECT:

```sh
python3 - <<'PY'
import sys, tempfile
from pathlib import Path
sys.path.insert(0, 'fixtures/workshop_project/architecture_actors_252')
import probe
script = Path('scripts/merge_architecture_pr.sh').read_text()
for payload in (None, 'СУД:forged\n'.encode(), 'OBJECT=x\n'.encode(), b'\xd0\n', b'\xc0\xaf\n'):
    with tempfile.TemporaryDirectory(dir='tmp/t') as d:
        t = Path(d).resolve()
        project, harness, env, argv, sha = probe.world(t, 'one-account', script)
        if payload is not None:
            with (harness / argv[7]).open('ab') as f: f.write(payload)
            argv[5] = probe.commit(harness, 'invalid evidence', 'critic')
            probe.git(harness, 'update-ref', 'refs/remotes/origin/main', argv[5])
        p = probe.call(argv, project, env)
        events = (t / 'events.jsonl').read_text() if (t / 'events.jsonl').exists() else ''
        print(repr(payload), p.returncode, repr(p.stdout), repr(p.stderr),
              sum('"pr", "merge"' in line for line in events.splitlines()))
PY
```

Наблюдение: честный сосед `0`, `СЛИТО`, 1 merge; четыре изменённых blob `1`, `CRITIC_VERDICT_INVALID`, 0 merge. SHA мира формируется при запуске. Аналогично проверялись остальные байтовые и зарезервированные варианты таблицы. Для блока 3 использован тот же `probe.world`: при `argv[5]='bad'` и fake-gh `#!/bin/sh\nexit 1\n` вызов не достигает fake-gh; при PATH только с symlink на bash/python3/readlink/dirname без gh возвращается rc2. Для неисполняемого варианта в этом же закрытом PATH создан файл `gh` режима 0644.

Мутация К-09 не меняет production дерева: скопировать `scripts/merge_architecture_pr.sh` в `.git/scratch-adv252/mutant/scripts/merge_architecture_pr.sh`, заменить единственное `if not entry or entry[0] != '100644':` на `if False:`, затем `B --repo .git/scratch-adv252/mutant`. Наблюдение: `CELL verdict-symlink RED rc=0`, `CELL verdict-executable RED rc=0`, `CELL one-account OK rc=0`, `FAILURES 2` и rc1. Нейтрализованы только проверки режима, сосед подтверждает работоспособность мутанта.

## Остатки и замечания

- ОСТАТОК: К-09 — укусил в вызове 1, **не укусил в вызове 2**: команда и вывод мутации выше; ловец architect, закрытие подтверждено двумя видами blob и честным соседом.
- ОСТАТОК: К-08 — укусил в вызове 1, **не укусил в вызове 2**: команда 186 `--stabs` и предметные результаты выше; ловец architect.
- ОСТАТОК: К-16 — не укусил: `B --repo .` rc0, `merger-is-author` rc1 `ACTORS_NOT_INDEPENDENT`; подлинность JSONL, origin и принадлежность вызова доверенной сессии не подделывались, ловец станционный аудит START/reviewer.
- ОСТАТОК: К-16 — не укусил: fake-gh синтетически производит локальный merge, но не судит качество critic accept и реальные GitHub ruleset/права; ловцы независимый суд/checker и ruleset/MIGRATION.md.
- ОСТАТОК: К-16 — не укусил полностью: конечная батарея не исчерпывает все нормализаторы и враждебный рантайм; ловцы critic/adversary/reviewer. Отказы gh 1/127/отсутствие и неисполняемость испытаны выше.
- СОВЕТ, ловец orchestrator: если fake-gh исполняется и зависает (`exec sleep 30`), внешняя команда `timeout 2 <канонический вызов двери>` возвратила rc124, stdout/stderr пусты, журнал содержит только `invoked`, merge нет. Собственного таймаута у двери в этом опыте не наблюдалось. Контракт не устанавливает длительность ожидания зависшего gh; не приравниваю внешнюю отмену к доказанному обязательному именованному отказу.

## НЕ проверено

Реальный внешний merge не выполнялся. При первой попытке проверить неисполняемый fake-gh PATH содержал также системный gh: поиск исполняемого файла пропустил fake-gh и запустил настоящий `gh pr view`; тот отказал до предметного ответа с просьбой `gh auth login`/`GH_TOKEN`, rc2, merge не вызван. Поэтому этот опыт не засчитан; повтор с закрытым PATH приведён выше. Сетевой обмен этой первой попытки отдельно не трассировался. Исчерпывающий перебор входов, гонка перемещения ref, прямые подмены TSV адаптера, подлинность доверенных трасс, побайтовая сверка нормы 186/2 и фактические GitHub-настройки не проверены. Отсутствие таймаута не доказывает ошибку предметного отказа после завершения gh. Предмет и батарея в коммит не включены.
