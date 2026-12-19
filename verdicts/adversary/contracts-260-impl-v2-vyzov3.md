accept
OBJECT=c18e3e3fd231d6477c840501232992b183bcaf94
СУД: repo=dev-harness; предмет=260; фаза=реализация v2; роль=adversary; вызов=3; сессия=Adversary260v3; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=c18e3e3fd231d6477c840501232992b183bcaf94; предыдущий=c18e3e3fd231d6477c840501232992b183bcaf94

## Граница повтора

Узкая сверка с принятым вызовом 2 (`verdicts/adversary/contracts-260-impl-v2-vyzov2.md`): семантической дельты нет, прежний accept переносится. Независимость по авторам: production — implementer, прежний вердикт — adversary; этот вызов судит только его добавление и адресный регресс, не собственную правку production. Новый полный поиск и повтор всех мутаций вызова 2 не проводились.

```text
$ git rev-parse HEAD
c18e3e3fd231d6477c840501232992b183bcaf94
$ git log --format='%h %an|%cn %s' -3
c18e3e3fd adversary|adversary 260: adversary implementation v2 repeat verdict
8d6363a18 implementer|implementer 260 v2: проверка схемы акта (метасхема 2020-12 + грамматика акта): повреждённая или бессодержательная → rc 2 DOOR_INFRA_ERROR
e15516ac2 architect|architect 260: красные клетки схемы и адресные мутации ancestry/baseline
$ git diff --stat 8d6363a18 HEAD
 verdicts/adversary/contracts-260-impl-v2-vyzov2.md | 126 +++++++++++++++++++++
 1 file changed, 126 insertions(+)
$ git diff --quiet 8d6363a18 HEAD -- . ':(exclude)verdicts/adversary/contracts-260-impl-v2-vyzov2.md'
rc 0
```

`bash scripts/models_actual.sh --tsv --bind --session Adversary260v3` rc 0: дважды `adversary\topenai-codex/gpt-6.1-terra\tallowed\tAdversary260v3\tc18e3e3fd231d6477c840501232992b183bcaf94`. Назначение `adversary → advisor → @gpt-terra` в `config/agent_models.json`.

## Собственный регресс

Одноразовый отдельный `git clone --no-hardlinks --no-local .` с собственным `.git`; HEAD клона — OBJECT. Временный каталог внутри клона создан через `tempfile.mkdtemp`, `TMPDIR` указывает на него, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Перед батареями `sleep 120`: load1 5.58, диск 78%. B — `bash fixtures/workshop_project/architecture_door_260/red_architecture_260.sh`; команды последовательно в клоне:

```text
B --repo .     LOAD 5.38 ATTEMPT 0; 53 CELL OK; FAILURES 0; rc 0
B --stabs      LOAD 5.72 ATTEMPT 0; 20 STAB NAMED_RED True HONEST_NEIGHBOR True; FAILURES 0; rc 0
B --catalog    CELLS 53 STABS 20; rc 0
```

Позитивный контроль на production: `CELL l2-owner OK rc=0`, `CELL l1 OK rc=0`; `--repo .` читает файлы production из клона. `--stabs` исполняет модель и 20 отдельных именованных стабов с честными соседями; это не утверждение, что заново выполнены все независимые мутации прошлого суда.

Живая адресная проба прежнего блока: `python3 -B <clone>/focus260v3.py`, настоящий CLI в отдельных игрушечных Git-мирах, меняется только схема установки. Проверялись rc, начало stderr, отсутствие traceback, отсутствие события merge и неизменность fingerprint рабочего репозитория:

```text
l2-schema-empty          rc 2 stdout '' stderr 'DOOR_INFRA_ERROR: схема акта непригодна: нет конверта акта: ожидается объект с type=object\n' merges 0 unchanged True ok True
l2-schema-type-invalid   rc 2 stdout '' stderr начинается 'DOOR_INFRA_ERROR: схема акта непригодна: 123 is not valid under any of the given schemas' merges 0 unchanged True ok True
l2-schema-array          rc 2 stdout '' stderr начинается "DOOR_INFRA_ERROR: схема акта непригодна: [] is not of type 'object', 'boolean'" merges 0 unchanged True ok True
l2-schema-empty-file     rc 2 stdout '' stderr 'DOOR_INFRA_ERROR: схема акта недоступна: Expecting value: line 1 column 1 (char 0)\n' merges 0 unchanged True ok True
python3 -B <clone>/focus260v3.py: rc 0
```

## Перенесённые остатки

ОСТАТОК: 260; К-08; architect — батарея вызова 2 не различила восемь удалений частей структурного минимума и перестановку загрузки после чтения акта (`B --repo .`, `FAILURES 0`, rc 0 для каждой такой мутации; подробности в вердикте вызова 2). Это остаток к проверке при честном production, не доказанное достижимое нарушение production; политика `testFinding=residual`, оценка честности — reviewer.

ОСТАТОК: 260; К-06; architect — в вызове 2 cwd-мутация дала `B --repo .`, `FAILURES 19`, rc 1, но краснила отказом среды, а не предметным различением подложной схемы. Адресный различающий мир остаётся за проверкой.

СОВЕТ: сверять схему установки с доверенным каноном/пином, если требуется выявлять и ослабление грамматики при подмене установки. В вызове 2 такая подмена позволила неконформную запись; путь к ней при честной установке не предъявлен, поэтому не блок. Строк `НЕ ЗАЩИЩАЕТ` с ловцом adversary в контракте нет.

НЕ ПРОВЕРЕНО: живой GitHub и rulesets, публикация owner-акта и сквозной done/land; этот узкий повтор не расширяет доказательства вызова 2 за его границы.
