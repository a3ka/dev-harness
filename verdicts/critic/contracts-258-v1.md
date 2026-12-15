FAIL
OBJECT=513363b5ad5887e526794463839b42c831cf23da
СУД: repo=dev-harness; предмет=258; фаза=контракт v1; роль=critic; вызов=1; сессия=Crit258b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=513363b5ad5887e526794463839b42c831cf23da; предыдущий=нет

## Блок

БЛОКИРУЕТ contracts/258-fast-track.md:53 — прямая CI-проводка не доказывает исполнение теста на проверяемом HEAD.
ОБХОД: в настоящем Git-мире `done-green` заменить committed workflow на `on: workflow_dispatch` с тем же прямым `run: node test/integration.cjs`, не запускать workflow_dispatch, а на H предъявить успешный check-run другого workflow. Изменённый тест, scope, PR и approval остаются корректными. Обязательная модель (`test_requirement.py:130–147`) проверяет текст шага и его локальные `if`, но не факт запуска этого workflow/job; `check_ci_gate.sh` допускает успешный check-run другого workflow при отсутствии ci.requiredChecks. Модель возвращает rc0 и ставит done-тег на H, хотя тест CI не исполнял. Это не мутация специально добавленным запретом: источник входа — поддерживаемый GitHub workflow и уже существующий успешный check-run на H; ошибочный механизм — имеющаяся в обязательной модели проверка только синтаксиса активного шага без связи с фактическим выполнением. И10(б), норма reviewer и слово R-1018 требуют тест, исполняемый CI в этом PR. Свойство закрытия: положительное свидетельство исполнения именно соответствующей команды/шага на H либо fail-closed при отсутствии такого свидетельства; красный контрпример и честный запущенный сосед. Смысл теста остаётся reviewer, но наличие реально исполненного шага нельзя выводить из текста и постороннего check-run.
КЛАСС: К-10.

## Карта классов

К-01: чисто — `check_sdacha.sh --run` rc0 с указанной средой; precision rc0.
К-02: чисто — вход: R-1012/R-1018 и И1–И10 предъявленного контракта; исходное слово вне дерева отдельно не проверено.
К-03: чисто — вход: И6, --compat после реализации и зафиксированный census.
К-04: чисто — вход: раздел зон контракта, context.py и порядок исполнения; precision rc0.
К-05: чисто — вход: раздел приёмки и лист SDACHA, 11 дверей rc0 по сдаточному прогону.
К-06: чисто — вход: И2/I7 и отсутствие shellcheck даёт именованный отказ среды, а не красную клетку.
К-07: блок — не доказана связь исполнения CI с командой теста.
К-08: чисто — две собственные адресные мутации и --stabs; блок К-10 относится к честной модели.
К-09: чисто — вход: CELLS в probe.py, lifecycle.py и test_requirement.py; модель не охватывает описанный в блоке случай исполнения.
К-10: блок — не доказана связь исполнения CI с командой теста.
К-11: чисто — вход: probe.py хранит ожидаемые rc и снимок до вызова субъекта.
К-12: чисто — вход: Git glob и schema в модели; YAML-разбор test_requirement.py.
К-13: чисто — вход: whitelist И8 и PRIVATE_OUTPUT в probe.py.
К-14: чисто — честные соседи обеих собственных мутаций и --stabs.
К-15: чисто — --catalog rc0 CELLS 146 STABS 28; --stabs rc0 ZHIVYH 0.
К-16: чисто — вход: рисковый класс, модель угроз и внешние хозяева предпосылок контракта.
К-17: н/п — станционный маршрут, не продуктовая операция или изменение модели writers.

## Проверки

`bash scripts/pre_judge.sh setup --repo "$PWD" --object 513363b5ad5887e526794463839b42c831cf23da --subject 258 --role critic` — rc0, OBJECT совпадает, ветка wip/258/critic. Git-автор кандидата architect, судья critic.

`bash scripts/check_ceilings.sh .`, `bash scripts/check_spec_ready.sh . contracts/258-fast-track.md`, `bash scripts/check_provodka.sh --grammar . contracts/258-fast-track.md`, `bash scripts/check_threat_model.sh . contracts/258-fast-track.md`, `bash scripts/check_precision_gate.sh "$PWD" contracts/258-fast-track.md` — последовательно rc0.

`bash scripts/check_sdacha.sh . contracts/258-fast-track.md --run` без пинованного shellcheck — rc1: фактический rc2 у --sintaksis. Повтор с `TMPDIR=$(mktemp -d) PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck` — rc0 `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)`. Первый результат — недонастроенная среда, не отказ предмета.

B = `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh`. `B --catalog` rc0: `CELLS 146 STABS 28`. `B --stabs` rc0, сырой вывод:

```text
STAB always-green NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,NAMED_PATH
STAB ignore-space NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,NAMED_PATH
STAB ignore-leading-dash NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,NAMED_PATH
STAB ignore-deletion NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,NAMED_PATH
STAB ignore-rename-source NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,NAMED_PATH
STAB empty-policy NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON
STAB no-review NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED
STAB stale-review NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED
STAB free-text-class NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,TAG_BEFORE_DENIAL,REFS_CHANGED
STAB make-any-card NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,DENIAL_EFFECT
STAB make-prose NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,DENIAL_EFFECT
STAB make-fence NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,DENIAL_EFFECT
STAB make-quote NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,DENIAL_EFFECT
STAB make-ignore-scope NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,DENIAL_EFFECT
STAB spawn-no-manifest NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,DENIAL_EFFECT
STAB lock-ignore-fast NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON REASON
STAB legacy-unfrozen NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,DENIAL_EFFECT
STAB legacy-spawn NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,DENIAL_EFFECT
STAB legacy-lock NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,DENIAL_EFFECT
STAB test-accept-code-only NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED
STAB test-accept-unbound-ci NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED
STAB test-accept-deleted NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED
STAB test-accept-rename NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED
STAB test-ignore-ci-defaults NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED
STAB route-six-steps NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON NORM_MISSING
STAB route-with-architect NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON NORM_MISSING
STAB route-outside-norm NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON NORM_MISSING
STAB reviewer-no-scenario NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON NORM_MISSING
ZHIVYH 0
```

## Собственные атаки

Все выполнялись в одноразовой копии под `tmp/j/attack`, системный TMPDIR, `PYTHONDONTWRITEBYTECODE=1`. Команда `python3 -B "$PWD/tmp/j/attack258.py"`: в model.py заменить чтение объединения обеих политик на `patterns = []`, запустить --model --case scope-protected и scope-safe; во второй попытке заменить `if not changed: raise ...` на `if not changed: pass` и запустить done-test-code-only и done-test-added. Сырой вывод, rc команды 0:

```text
MUTATION model.py scope-protected RC 1
CELL scope-protected RED RC,REASON,NAMED_PATH SUBJECT_RC 0
FAST_TRACK_SCOPE 0

CELLS 1 FAILURES 1
MUTATION model.py scope-safe RC 0
CELL scope-safe GREEN  SUBJECT_RC 0
CELLS 1 FAILURES 0
MUTATION test_requirement.py done-test-code-only RC 0
CELL done-test-code-only GREEN  SUBJECT_RC 1
CELLS 1 FAILURES 0
MUTATION test_requirement.py done-test-added RC 0
CELL done-test-added GREEN  SUBJECT_RC 0
CELLS 1 FAILURES 0
```

Вторая попытка не является поимкой: отдельная проверка существования regular blob отказала. Независимая мутация `python3 -B "$PWD/tmp/j/attack258b.py"`: в test_requirement.py заменить существующий `if not active: raise refusal(1, 'FAST_TRACK_TEST_CI')` на `if not active: pass`; сосед registry-active. Сырой вывод, rc команды 0:

```text
MUTATION test_requirement.py done-test-registry-only RC 1
CELL done-test-registry-only RED RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED SUBJECT_RC 0
v1

CELLS 1 FAILURES 1
MUTATION test_requirement.py done-test-registry-active RC 0
CELL done-test-registry-active GREEN  SUBJECT_RC 0
CELLS 1 FAILURES 0
```

Контрпример блока: `python3 -B "$PWD/tmp/j/ci258.py"` rc0. Использован `probe.world('done-green')`; файл workflow закоммичен изменением H; ссылки origin/main, head.sha PR list/detail, review commit_id и head_sha synthetic check-run приведены к новому H; никакой workflow_dispatch не выполнялся. Реальные Git-коммиты и штатный check_ci_gate, synthetic API — только транспорт. Сырой вывод:

```text
WORKFLOW 'name: test\non: workflow_dispatch\njobs:\n  integration:\n    runs-on: ubuntu-latest\n    steps:\n      - run: node test/integration.cjs\n'
CI: unrelated successful check on H; no workflow_dispatch run
RC 0 STDOUT 'v1\n' STDERR ''
DONE_TAG_ON_H True
```

Атака future refs: `python3 -B "$PWD/tmp/j/tag258.py"` rc0; тот же Git-мир `done-green`, до субъекта сохранены rc, обе трубы, тип тега и его commit. Затем штатный done-тег удалён только в одноразовом мире, добавлены annotated frozen/contracts/777/99 и frozen/contracts/999/99 в него и отдельный настоящий bare origin, обновлена refs/remotes/origin/future; остальные входы и H не менялись. Сырой вывод:

```text
rc 0 stdout 'v1\n' stderr '' annotated tag on_H True
rc 0 stdout 'v1\n' stderr '' annotated tag on_H True
SAME True
```

Закреплённый census `context.py` читает список тегов из context.json, не использует срез creatordate; сосед равной creatordate к нему не применим. Production fast-двери пока нет; этот опыт — про модель, не про реализацию.

ОСТАТОК: полнота protectedPaths и скрытая рисковая семантика вне списка; К-16; продуктовый reviewer.
ОСТАТОК: качество, утверждения и реальный сценарий внутри исполняемого теста; К-10; независимый reviewer.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit258b` rc0, полный вывод:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit258b	513363b5ad5887e526794463839b42c831cf23da
critic	openai-codex/gpt-6.1-terra	allowed	Crit258b	513363b5ad5887e526794463839b42c831cf23da
```

## Не проверено

Реальная GitHub-учётная запись reviewer, продуктовая CI-среда и будущая production-реализация не являются доказанными настоящим синтетическим API. Отдельная scoped verify_antiplacebo для 258 не запускалась: ключа нового отсутствующего барьера на HEAD нет. Проверка не доказывает произвольную неподгонку будущей реализации; ловцы — adversary/reviewer.
