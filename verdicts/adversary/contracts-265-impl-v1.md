accept
OBJECT=de6d888249f3c6539b972c1c38b1c0bf2a851173
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=265; фаза=реализация; роль=adversary; вызов=1; сессия=Adv265h-2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=de6d888249f3c6539b972c1c38b1c0bf2a851173.

Судья Adv265h-2 независим от автора implementer. `bash scripts/models_actual.sh --tsv --bind --session Adv265h-2` rc0: две строки `adversary openai-codex/gpt-6.1-terra allowed Adv265h-2 de6d888249f3c6539b972c1c38b1c0bf2a851173`. Назначение роли advisor в config — та же модель.

## Область и источник политики

`git diff 783bc3b65 de6d888249f3c6539b972c1c38b1c0bf2a851173` rc0: одна строка в scripts/architecture_object.py, удалена только пара `--root`, `a.repo`. В доставленной копии `origin/main` уже указывает на b4bb9d5b71ba8886a7fd00650c6237f7387afbc9 и его diff с OBJECT содержит также изменения параллельной ветви 259; merge-base — именно 783bc3b6527fb5e25b6d6180b9525c537ca1743e. Поэтому область кандидата сверена с его фактическим родителем, а не с переместившимся указателем.

`architecture_object.py` вызывает абсолютный путь scripts из расположения своего файла, задаёт cwd=a.repo, передаёт object/session отдельными argv; `check_sud_model.sh` обнуляет root при старте и при отсутствии argv --root выбирает SELF_DIR/.., после чего вызывает `node "$SELF_DIR/roles.ts" ... --root "$root"`. Переменные HARNESS_ROOT, ORCH_REPO_ROOT, AGENT_MODELS_ROOT и ROOT не выбирают корень в этом пути.

Собственная атака: в одноразовом каталоге внутри tmp/j создан config/agent_models.json с назначением critic=attacker/fake-model; cwd и четыре указанные переменные указывают туда; отдельно поданы TSV с реальной назначенной и подложной моделью, одинаковые session и OBJECT. `nice -n 10 python3 -B tmp/registry-attack-265.py` rc0, наблюдение:
```
honest model= openai-codex/gpt-6.1-terra rc= 0 stdout= 'СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт critic материализуется\n' stderr= ''
foreign model= attacker/fake-model rc= 1 stdout= '' stderr= 'ОТКАЗ: вердикт не материализуется: судья critic на модели attacker/fake-model, тир apex-sol (Н-270)\n'
```
Эта проверка напрямую упражняет настоящий gate; сквозной позитивный контроль и отрицательные входы — батарея ниже. Компрометация установки, same-uid/PATH и подложный журнал — явно вне контракта, ловец reviewer/оператор; произвольная подмена транспорта — ловец действующие батареи трасс и reviewer. Строк с ловцом adversary в НЕ ЗАЩИЩАЕТ нет.

## Контроли

Из корня, последовательно с nice -n 10, TMPDIR=$PWD/tmp/j, PYTHONDONTWRITEBYTECODE=1 и VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck:
- `bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --model`: rc0, CELLS 20 FAILURES 0. Честный project-accept rc0 EXTERNAL_VERDICT_READY; чужие model/object/session и пустой транспорт rc1 CRITIC_TRACE_REJECTED; native-empty rc2 DOOR_INFRA_ERROR.
- `... --stabs`: rc0, STABS 4 ZHIVYH 0; для return-judge-root, always-accept, skip-trace-gate и model-from-trace соответственно CONTROL True NAMED_RED True HONEST_NEIGHBOR True.
- `... --catalog`: rc0 CELLS 20 STABS 4; `... --sintaksis`: rc0 SYNTAX.
- `... --repo .`: rc0 CELLS 20 FAILURES 0.
- `bash fixtures/workshop_project/arh_root_265/check_context.sh`: rc0 FROZEN_SOURCES 152 INTERSECTIONS 363 PINNED_TAGS 457.
- `bash fixtures/workshop_project/architecture_door_260/red_architecture_260.sh --model`: rc0 FAILURES 0.

## Мутации

В отдельном `git clone --local --no-hardlinks . tmp/mut`, по одной, после каждой восстановлены исходные байты. Команда для каждой — `nice -n 10 bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --repo "$PWD/tmp/mut"`; runner `python3 -B tmp/mutations-265.py` rc0. Наблюдавшиеся красные клетки и rc:
```
return-judge-root: rc1; RED project-accept, project-renamed-accept, static-no-judge-root; CELLS 20 FAILURES 3
explicit-install-root: rc1; RED static-no-judge-root, static-preserved-260; CELLS 20 FAILURES 2
omit-session: rc1; RED project-accept, project-renamed-accept, station-accept, station-renamed-accept, static-preserved-260; CELLS 20 FAILURES 5
omit-object: rc1; те же пять RED; CELLS 20 FAILURES 5
skip-trace-gate: rc1; RED project-other-model, project-other-object, project-foreign-session, project-empty-trace, station-other-model, station-other-object, station-foreign-session, station-empty-trace, static-preserved-260; CELLS 20 FAILURES 9
```
При возврате root честные project-accept и project-renamed-accept выдали rc1 CRITIC_TRACE_REJECTED. При пропуске gate каждый из восьми отрицательных входов ошибочно дал rc0 EXTERNAL_VERDICT_READY, но батарея их поймала; честный project-accept остался GREEN. Отказ без содержательного ответа и пустая трасса проверены соответствующими native-empty/empty-trace клетками; константное разрешение и модель из соседнего поля — штатными always-accept/model-from-trace стабами. Живых мутаций в пределах задания не обнаружено.

NOT_RUN: живой merge в защищённый архитектурный репозиторий и продуктовые PR.
