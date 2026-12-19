accept
OBJECT=8d6363a186ba226df683567f364747ff3ef8816b
СУД: repo=dev-harness; предмет=260; фаза=реализация v2; роль=adversary; вызов=2; сессия=Adversary260v2b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=8d6363a186ba226df683567f364747ff3ef8816b; предыдущий=3e3e611562e68b66b629683ed1ce5616df604064

## Повтор блока вызова 1 и граница

Честный production OBJECT, реальный CLI в отдельных игрушечных Git-мирах, изменена только установка-схема. `python3 -B focus260.py`: `{}`, `{"type":123}`, `[]`, `"x"`, `null`, пустой файл, `{"type":"object"}`, `{"type":"object","required":123}` — во всех восьми случаях rc 2, пустой stdout, stderr начинается `DOOR_INFRA_ERROR:`, traceback нет, merge нет. Для примеров сырой вывод:

```text
SCHEMA '{}' ok False rc 2 out '' err 'DOOR_INFRA_ERROR: схема акта непригодна: нет конверта акта: ожидается объект с type=object\n'
SCHEMA '' ok False rc 2 out '' err 'DOOR_INFRA_ERROR: схема акта недоступна: Expecting value: line 1 column 1 (char 0)\n'
SCHEMA '{"type":"object"}' ok False rc 2 out '' err 'DOOR_INFRA_ERROR: схема акта непригодна: нет обязательных полей конверта акта: format, approvals\n'
```

`ok False` здесь — ожидаемое отклонение позитивной клетки `l2-owner`, а не отказ тестового инструмента. Отдельно `B --repo .` проверяет все восемь схем как негативные клетки, включая недопустимый `title: 123`: каждая `OK rc=2`; проверяется отсутствие merge и traceback. Одновременные ошибки (`simultaneous260.py`, схема `{}`): `l2-invalid-record rc 2`, `l2-no-source rc 2`, `l2-classified-l3 rc 2`, stderr `DOOR_INFRA_ERROR: схема акта непригодна: нет конверта акта: ожидается объект с type=object`. Блок предыдущего вызова на предъявленных примерах закрыт.

СОВЕТ: структурный минимум не обеспечивает неизменности всей грамматики. В схеме установки заменены все subschema полей `$defs.approval.properties` на `{}` и удалён `additionalProperties`; метасхема и минимум проходят. При остальных честных файлах и неконформной записи с лишним полем получено:

```text
WEAK l2-owner ok True rc 0 out 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head d0d2489e1873a12a0eb2b13e24b6cf3c96420d0e\n' err ''
WEAK l2-invalid-record ok False rc 0 out 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head d0d2489e1873a12a0eb2b13e24b6cf3c96420d0e\n' err ''
```

Это требует подмены доверенной установки. В предъявленном OBJECT `cmp config/architecture_l2.schema.json fixtures/workshop_project/architecture_door_260/approval.schema.json` rc 0; не предъявлен путь получить такой файл при честной установке. Закрывающее свойство для обнаружения и этого класса повреждения — сверка установки с доверенным каноном/пином; это совет, не требование изменить контракт. Риск принятия ослабленной схемы при её подмене остаётся за границей TCB.

Порядок: в `architecture_l2.py` schema загружается до `rev-parse protected`, `trusted_blob` и чтения/валидации акта; классификация L3 выполняется позднее. Внешние `architecture-prepare`/`architecture-verdict` — отдельная дверь внешнего суда, не валидатор акта. В `merge_architecture_pr.sh` до вызова L2 уже могут отказать аргументы, акторы, вердикт, CI и checkout; при их отказе до акта не доходят. Приоритет rc2 не утверждается для недошедших до L2 входов.

## Независимые мутации production

Одноразовый отдельный `git clone --no-hardlinks --no-local` на OBJECT; каждая замена поодиночке, `bash fixtures/workshop_project/architecture_door_260/red_architecture_260.sh --repo .`, затем восстановление оригинала. Ниже буквальные итоги вывода. Красная клетка с rc 2 из-за отсутствующей схемы не считается предметной поимкой (И6).

| Замена | Сырой итог |
|---|---|
| `Draft202012Validator.check_schema(schema)` → `pass` | `CELL l2-schema-invalid-keyword RED rc=0 ... СЛИТО`; `FAILURES 1`, B rc 1 |
| убрать проверку `schema.get('type') != 'object'` | `FAILURES 0`, B rc 0 |
| убрать включение format/approvals в root `required` | `FAILURES 0`, B rc 0 |
| убрать включение format/approvals в root `properties` | `FAILURES 0`, B rc 0 |
| убрать проверку `approvals.type == array` | `FAILURES 0`, B rc 0 |
| убрать проверку `approvals.items` | `FAILURES 0`, B rc 0 |
| убрать проверку `$defs.approval.type == object` | `FAILURES 0`, B rc 0 |
| убрать девять полей из проверки `approval.required` | `FAILURES 0`, B rc 0 |
| убрать девять полей из проверки `approval.properties` | `FAILURES 0`, B rc 0 |
| `load_schema()` после чтения source | `FAILURES 0`, B rc 0 |
| ошибка метасхемы/минимума → `deny('L2_OWNER_APPROVAL_INVALID')` | семь клеток `l2-schema-* RED rc=1` с `L2_OWNER_APPROVAL_INVALID`; `FAILURES 7`, B rc 1 |
| вместо обработки ошибки схемы `raise` | семь клеток красные, в том числе `l2-schema-type-invalid RED rc=1` с `Traceback`; `FAILURES 7`, B rc 1 |
| `SCHEMA` от `Path.cwd()` | 19 красных, в том числе `l2-owner RED rc=2` с `DOOR_INFRA_ERROR: схема акта недоступна`; `FAILURES 19`, B rc 1; это инфраструктура, не различение подложной схемы |
| `(sha, protected)` → `(sha,)` | `CELL l2-base-outside-protected RED rc=0 ... СЛИТО`; `FAILURES 1`, B rc 1 |
| финальный `check(approved_path, ...)` → `check(snapshot, ...)` | `CELL l2-owner-snapshot-differs RED rc=0 ... СЛИТО`; `FAILURES 1`, B rc 1 |

ОСТАТОК: 260; К-08; architect — батарея не различает перечисленные восемь удалений частей структурного минимума и перестановку загрузки после чтения акта. Не выдана за красную зелёная мутация; полезны адресные испорченные схемы и одновременные ошибки схемы/акта с честными соседями. Это замечание к проверке при честном production, а не наблюдённое нарушение production: эффективный `config/judges-policy.json` задаёт `testFinding=residual`, оценка честности — reviewer. Достижимость небезопасного состояния из честной установки этими мутациями не показана.

ОСТАТОК: 260; К-06; architect — cwd-мутация краснит отказом среды, а не правильной предметной поимкой подложной схемы. Требуется отдельный различающий мир, если это свойство предполагается проверять батареей.

Два остатка вызова 1 по ancestry и owner-snapshot теперь укушены адресными клетками, см. таблицу и отдельный `--production-residuals` ниже. В `НЕ ЗАЩИЩАЕТ` контракта нет строк с ловцом adversary; остальные названные границы — owner/CI/reviewer и critic, а не объекты этого повтора.

## Позитивные контроли и регресс

Команды выполнялись последовательно в отдельном клоне, `TMPDIR` внутри собственной копии, `PYTHONDONTWRITEBYTECODE=1`, shellcheck 0.11.0. Перед батареями ожидание 120 с: load1 8.78, диск 83%; перед order-мутацией повторно 120 с: load1 10.22, диск 84%. `B` — `bash fixtures/workshop_project/architecture_door_260/red_architecture_260.sh`. Сырой итог и rc:

```text
B --repo .                       FAILURES 0                         rc 0
B --model                        FAILURES 0                         rc 0
B --stabs                        20 NAMED_RED True HONEST_NEIGHBOR True; FAILURES 0  rc 0
B --catalog                      CELLS 53 STABS 20                   rc 0
B --sintaksis                    SYNTAX 0                            rc 0
B --repo . --production-residuals
PRODUCTION_STAB base-not-protected NAMED_RED True HONEST_CONTROL True HONEST_NEIGHBOR True rc=0
PRODUCTION_STAB candidate-is-baseline NAMED_RED True HONEST_CONTROL True HONEST_NEIGHBOR True rc=0
FAILURES 0                                                            rc 0
python3 -B fixtures/workshop_project/architecture_door_260/context.py
FROZEN 236 SOURCES 148 INTERSECTIONS 378 MISSING 0 EXTRA 0
AST_CELLS 53 AST_STABS 20                                            rc 0
SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=600 bash scripts/check_sdacha.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md --run
СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)                  rc 0
bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo .   rc 0
bash fixtures/workshop_project/architecture_actors_252/red_actors_252.sh --repo .
CELLS 70 STABS 0 FAILURES 0                                          rc 0
bash scripts/gen_ci_steps.sh --check                                  rc 0
bash scripts/verify_ci_parity.sh                                      rc 0
workflow-команд: 18 · скриптов в приёмке: 86 · объявленных исключений: 28 · matrix-ключей: 47 · анти-плацебо-запусков: 2 · расхождений: 0
```

`git log --oneline 3e3e61156..OBJECT` показал e15516ac2 (клетки) и 8d6363a18 (production). `git diff --name-only 3e3e61156 OBJECT` — только `fixtures/workshop_project/architecture_door_260/` и `scripts/architecture_l2.py`, обе зоны разрешены; контракт не менялся. Diff fixtures от 874cb2ceb содержит также текстовые замены, не буквально только добавления: рассмотренная замена предиката rc в существующих клетках сохраняет прежнюю ветвь rc1; ссылки прежних 15 стабов сохранены, все 20 прошли, 252 зелёная. Модельный след перед коммитом: `bash scripts/models_actual.sh --tsv --bind --session Adversary260v2b` rc 0, дважды `adversary\topenai-codex/gpt-6.1-terra\tallowed\tAdversary260v2b\t8d6363a186ba226df683567f364747ff3ef8816b`.

НЕ ПРОВЕРЕНО: сквозная цепочка done/land; живой GitHub, rulesets и CI; живая публикация owner-акта; живые START/RELEASE; все возможные повреждения схемы и все входы вне адресного повтора. Synthetic external-prepare/verdict не доказывают живой маршрут.

## Дословные строки исходов мутаций

```text
$ B --repo .  # check-schema
CELL l2-schema-invalid-keyword RED rc=0 {"stdout": "СЛИТО: a3ka/CompliorOS-architecture PR 42 head 1df9b0ee79409409c61f046dcae85ab464f89614\n", "stderr": ""}
FAILURES 1
$ B --repo .  # root-object
FAILURES 0
$ B --repo .  # required
FAILURES 0
$ B --repo .  # properties
FAILURES 0
$ B --repo .  # approval-type
FAILURES 0
$ B --repo .  # approval-items
FAILURES 0
$ B --repo .  # approval-def
FAILURES 0
$ B --repo .  # fields-required
FAILURES 0
$ B --repo .  # fields-properties
FAILURES 0
$ B --repo .  # error-rc
CELL l2-schema-empty RED rc=1 {"stdout": "L2_OWNER_APPROVAL_INVALID\n", "stderr": ""}
FAILURES 7
$ B --repo .  # traceback
CELL l2-schema-empty RED rc=1 {"stdout": "L2_OWNER_APPROVAL_INVALID\n", "stderr": ""}
FAILURES 7
$ B --repo .  # cwd
CELL l2-owner RED rc=2 {"stdout": "", "stderr": "DOOR_INFRA_ERROR: схема акта недоступна: [Errno 2] No such file or directory: '/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t41b52e6aa/m/architecture-260-mdge98s3/architecture/config/architecture_l2.schema.json'\n"}
FAILURES 19
$ B --repo .  # protected
CELL l2-base-outside-protected RED rc=0 {"stdout": "СЛИТО: a3ka/CompliorOS-architecture PR 42 head 5dde2437dfd5afb047ed06b42531635ad7a224c7\n", "stderr": ""}
FAILURES 1
$ B --repo .  # snapshot
CELL l2-owner-snapshot-differs RED rc=0 {"stdout": "СЛИТО: a3ka/CompliorOS-architecture PR 42 head 9f833bcedde32fc81b484311bd467af62a88397b\n", "stderr": ""}
FAILURES 1
$ B --repo .  # load_schema after source
FAILURES 0
```
