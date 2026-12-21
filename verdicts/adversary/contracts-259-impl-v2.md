accept
OBJECT=c795773a7b3f70ef8b5d68428c59df960c570960
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=259; фаза=реализация v2; роль=adversary; вызов=4; сессия=Adv259y; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=c795773a7b3f70ef8b5d68428c59df960c570960; предыдущий=Adv259x FAIL (F1 эффективный контекст; арбитраж Arbiter259b; повтор исправления, 246); исключение=246.

## Объём и повтор

Суд ограничен исправленным классом F1 и зависимым регрессом F2, не является полным новым судом. Production и батарея не изменены. Предмет локально существовал; ветка собственной копии `wip/259/adversary` создана на точном OBJECT. `git fetch --no-tags origin main wip/259/obj7 wip/259/adversary` rc128: `fatal: 'origin' does not appear to be a git repository`. Это не дефект предмета и не блок-среды; свежесть удалённых веток не утверждается. API во всех мирах синтетический; действия shell/runner/test в физических предъявлениях настоящие.

ОСТАТОК: К-14 — не укусил в предъявленном варианте: `env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -B fixtures/workshop_project/fast_done_reviewer_259/probe.py --repo . --case shell/f1-comment` rc0, `HONEST_NEIGHBOR shell/f1-comment shell/f1-clean True`, `CELL shell/f1-comment GREEN SUBJECT_RC 1`, `CELLS 1 FAILURES 0`. Это не доказательство для всех эквивалентных Python; ловцы reviewer/adversary при квалификации и CI.

ОСТАТОК: К-16 — не укусил на дословной атаке Adv259x. Скрипт из раздела «Воспроизведение» его вердикта выполнен без изменений: `env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -B tmp/attack-shell-real.py` rc0:

```text
honest (True, '', {'rc': 0, 'stdout': 'v1\n', 'stderr': '', 'presentation': None, 'installation_order': None})
previous 0 'hello\n' '' envfile 'PYTHONPATH=tests/tools/evil\n'
runner rc 0 stdout 'ADV259_IMPORT_HIJACK\n'
test rc 1
public_cli (False, 'RC,TAG_EFFECT,REFS_CHANGED', {'rc': 1, 'stdout': '', 'stderr': 'done: FAST_TRACK_TEST_CI\n', 'presentation': None, 'installation_order': None})
tag 128 ''
```

`False` — старый оракул честного мира ожидал rc0/тег; предмет закономерно отказал атаке rc1 без тега. Ловцы неизвестных ошибок квалифицированного consumer/среды — reviewer/adversary и CI реального провала; известное вмешательство кандидата не списывается в остаток.

Предыдущий GITHUB_ENV: `env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --attack-prior` напечатал `ATTACK_PRESENTATION {"card_test_rc": 1, "previous_step_rc": 0, "runner_rc": 0, "runner_stdout": "ADV259_IMPORT_HIJACK\n"}`, `ATTACK_PUBLIC_CLI ... 'rc': 1 ... 'done: FAST_TRACK_TEST_CI\n'`, `ATTACK_TAG 128 ''`. Оракул прежнего ложного успеха не выполнен; команда в последовательности без отдельного сохранения rc, поэтому её rc здесь не заявляется.

Адресные публичные фикстуры повторяют классы Adv259v2 (не дословный прежний набор миров). Команда каждой: `env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -B fixtures/workshop_project/fast_done_reviewer_259/probe.py --repo . --case CASE`. Для `shell/f1-shadow-subprocess`, `shell/f1-env-step`, `shell/f2-dupjob`, `shell/f2-dupjob-control` выведено соответственно `GREEN SUBJECT_RC 1`, `CELLS 1 FAILURES 0`, `HONEST_NEIGHBOR ... True`; первые две дополнительно физически показали `runner_rc: 0`, `card_test_rc: 1`. Команды выполнялись последовательностью с `;`, поэтому отдельные rc не записаны. Дословный Adv259x выше и честный сосед дают фактические rc и тег.

## Узкая атака нового кода

Тем же probe по одному CASE: `shell/ctx-env-prior`, `shell/ctx-needs-run`, `shell/ctx-yaml-duplicate`, `shell/ctx-action-local` дали `GREEN SUBJECT_RC 1`, `CELLS 1 FAILURES 0`, честный сосед True. У ctx-env-prior физически `previous_step_rc 0`, `runner_rc 0`, `card_test_rc 1`. `shell/ctx-default-sh`, `shell/ctx-local-env`, `lib/ctx-output-braced`, `lib/ctx-order-fixed` дали `GREEN SUBJECT_RC 0`, `CELLS 1 FAILURES 0`, сосед True; для первых трёх указано `import_env_unchanged: true`, `sources_unchanged: true`. Отдельные rc последовательности не сохранены. Этот выбор не является исчерпывающим доказательством всех форм YAML или всех импортов.

Независимые соседние предъявления: `env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -B tmp/neighbors.py` rc0. В `world.world('f1-clean')` перед scenario вставлялись по одному следующие строки шага, после чего вызывался настоящий `probe.evaluate_world('shell/f1-clean', w, installation, '')` и `git cat-file -t refs/tags/<world.TAG>`:

```text
run: echo tests/tools/evil >> "${GITHUB_PATH}"  => CLI rc1 FAST_TRACK_TEST_CI, tag rc128
shell: bash --noprofile; run: echo hello        => CLI rc1 FAST_TRACK_TEST_CI, tag rc128
run: echo ${{ steps.p.outputs.path }}           => CLI rc1 FAST_TRACK_TEST_CI, tag rc128
run: echo x > tests/tools/subprocess.py        => CLI rc1 FAST_TRACK_TEST_CI, tag rc128
env: {PYTHONPATH: tests/tools/evil}; run: echo hello => CLI rc0 v1, tag rc0 type tag
run: printf '%s\\n' hello                     => CLI rc0 v1, tag rc0 type tag
```

Точка с запятой в описании отделяет YAML-поля, не включена в `run`. У допустимого локального env дополнительно проверен существующий физический сосед выше. Вводы отрицательных проб не объявляются допустимыми GitHub workflow; это закрытый отказ неподтверждённым источникам. Другие упомянутые в задании формы и две полные двери на каждом новом вводе не исчерпывались.

## Одиночные мутации и отрицательные контроли

Копия создана `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"` rc0. `nice -n 10 python3 -B tmp/mutations.py` rc0: каждая мутация снимала только указанный предикат, остальные байты брались из исходника OBJECT; между пробами использовался оригинал, после — восстановлен оригинал в подкопии. Настоящие ячейки `probe.py --repo "$PWD/tmp/mut" --case ...`:

```text
shell: context_step_table условие shell -> if False:; lib/ctx-shell-step
  RC 1; HONEST_NEIGHBOR ... True; CELL ... RED RC,REASON,TAG_BEFORE_DENIAL SUBJECT_RC 0; v1; CELLS 1 FAILURES 1
run: qualified_previous_environment условие context_run_ok -> if False:; lib/ctx-operator
  RC 1; HONEST_NEIGHBOR ... True; CELL ... RED RC,REASON,TAG_BEFORE_DENIAL SUBJECT_RC 0; v1; CELLS 1 FAILURES 1
yaml: qualified_effective_context условие context_yaml_findings -> if False:; lib/ctx-yaml-duplicate
  RC 1; HONEST_NEIGHBOR ... True; CELL ... RED RC,REASON,TAG_BEFORE_DENIAL SUBJECT_RC 0; v1; CELLS 1 FAILURES 1
```

Выживших среди этих трёх нет; мутационный sweep всех новых предикатов не выполнялся. Дополнительная нейтрализация: заменить условие `if context_yaml_findings(raw):` на `if True:` и прогнать lib/ctx-clean: `nice -n 10 python3 -B tmp/negative.py` rc0, внутренняя команда rc1, `HONEST_NEIGHBOR ... True`, `CELL lib/ctx-clean RED RC,TAG_EFFECT,REFS_CHANGED SUBJECT_RC 1`, `FAST_TRACK_TEST_CI`, `CELLS 1 FAILURES 1`. Нормальный честный сосед без мутации, включая annotated tag, измерен в дословном повторе выше.

`env PATH=/nonexistent TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 /usr/bin/python3 -B fixtures/workshop_project/fast_done_reviewer_259/probe.py --repo . --case lib/ctx-clean` rc2, `NOT_IMPLEMENTED: [Errno 2] No such file or directory: 'git'`, не зелёный. Проверено отсутствие git целиком, не все случаи ошибки транспорта. Адресный стаб: `env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -B fixtures/workshop_project/fast_done_reviewer_259/probe.py --stabs --case lib/ctx-shell-step` rc0: `STAB context259-lib-ctx-shell-step NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,TAG_BEFORE_DENIAL`, `ZHIVYH 0`.

## Контроли и пределы

B — `bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh`; последовательный запуск под `nice -n 10`, TMPDIR внутри копии, shellcheck задан путём из задания: B `--catalog` и `--sintaksis` завершились rc0 (запущенный после них через `&&` B `--model` начал печатать клетки). `--model` впоследствии завершился rc0: `CELLS 637 FAILURES 0` (после него в цепочке `&&` начался `--stabs`). Полный `--stabs` был прерван общим timeout 1200 s без итогового `ZHIVYH`, последний наблюдённый стаб `context259-shell-ctx-timeout-bool NAMED_RED True HONEST_NEIGHBOR True CONTROL True`; итог и rc самого --stabs неизвестны. Попытка остановить фоновую задачу `write proc://bg_398/kill` отвергнута Н-85: «относительный путь записи запрещён»; другая цель/чужая копия не использованы. Основному агенту необходимо провести полный `--stabs` на том же OBJECT. `--repo .` целиком NOT_RUN, взамен приведены адресные клетки и мутации.

R-1/R-2/R-6…R-14 арбитра — очередь architect, ловцы reviewer при изменении поверхностей и CI; в данном scoped-повторе не перепроверялись. Новая prefix-часть R-3 и порядок R-4 исследованы адресно, не полным перебором; R-5 полная независимая квалификация всех фактических зависимостей NOT_RUN. Живой GitHub и настоящая регистрация action не запускались. Не выполнялись отдельные стабы на код 127 и пустую выборку; не заявляются пойманными. На проверенных предъявлениях доказанного нарушения production-инвариантов не найдено. Зелёная мутация при честном production была бы остатком architect/reviewer согласно testFinding=residual, а не самостоятельным production FAIL.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv259y` rc0, полный вывод:
```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adv259y	c795773a7b3f70ef8b5d68428c59df960c570960
adversary	openai-codex/gpt-6.1-terra	allowed	Adv259y	c795773a7b3f70ef8b5d68428c59df960c570960
```
