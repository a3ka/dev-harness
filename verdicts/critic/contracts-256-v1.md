accept
OBJECT=b8c798398d5df504ac16b81e0d06a0005b3e6a66
СУД: repo=dev-harness; предмет=256; фаза=контракт v1; роль=critic; вызов=1; сессия=Crit256a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=b8c798398d5df504ac16b81e0d06a0005b3e6a66; предыдущий=нет

## Решение

Блокирующих нарушений не обнаружено. Контракт: `contracts/256-door-187a-approval-trust.md:20-53`. Предъявленная красная дверь отличает текущий production от эталона; подмена protectedRef и потеря rc check обнаружены самостоятельными мутациями. Это не суд готовой реализации: изменения production ещё нет. Слово R-0990 и фактическую авторскую пробу настоящего пина принимаю как свидетельства из задания и `fixtures/workshop_project/approval_trust_256/evidence.txt`, а не как собственный сетевой прогон. Семантика настоящих подписей проверяется моделью, не синтетическим CLI.

## Карта классов

К-01: чисто — `check_sdacha.sh ... --run` rc 0; четыре двери формы rc 0.
К-02: чисто — вход: задание R-0990, контракт §§Существующее и Предмет, `source.json` и авторский evidence настоящего pin.
К-03: чисто — вход: контракт И3 и приёмка 187/226; diff не меняет эти батареи и 203/252.
К-04: чисто — `verify.py --check-235` rc 0; `context.py` rc 0, MISSING 0 EXTRA 0.
К-05: чисто — вход: команды приёмки контракта, SDACHA и зафиксированный до реализации rc 1.
К-06: чисто — вход: `probe.py` source-hash/source-unmerged/source-malformed/check-unavailable и NOT_IMPLEMENTED.
К-07: чисто — вход: настоящая дверь в `probe.py`, честная модель и авторский `--pinned` в evidence; живой пин повторно не запускался.
К-08: чисто — вход: LINKS, `--stabs` и самостоятельные мутации protectedRef/rc ниже.
К-09: чисто — вход: CELLS: pin, чужие HEAD/refs/worktree, кандидат, пустой manifest, legacy, ошибки источника и check.
К-10: чисто — вход: `probe.evaluate`: rc, причина, argv, trust, события check, снимки до/после и cleanup.
К-11: чисто — вход: `world` создаёт trust/digest и fingerprint до субъекта, `evaluate` сравнивает с памятью.
К-12: чисто — вход: canonical `approval-channel.js`, Git, отдельное свидетельство настоящего pin; fixture CLI явно ограничен.
К-13: н/п — вход: синтетическая батарея без секретов, передача секретов не предмет.
К-14: чисто — вход: честные соседи самостоятельных мутаций и LINKS, legacy и renamed-values.
К-15: чисто — вход: `probe.py` CELLS, `build.py` LINKS и независимая AST-сверка `verify.py --counts` в авторском листе.
К-16: чисто — вход: рисковый класс и модель угроз контракта, pin против donor и кандидата.
К-17: н/п — вход: станционный транспорт существующего check, не новые продуктовые операции/схемы; sourceCanon не объявлен.

## Проверено

- `git log --format='%h %an|%cn %s' 0385c4a0b..HEAD` rc 0: единственный `b8c798398 architect|architect`. `git diff 0385c4a0b HEAD --stat` rc 0: контракт и семья approval_trust_256, production и CI не менялись.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object b8c798398d5df504ac16b81e0d06a0005b3e6a66 --subject 256 --role critic` rc 0.
- `TMPDIR=/tmp/dev-harness-verify/crit256a/t PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh . contracts/256-door-187a-approval-trust.md --run` rc 0: `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=0)`; совпало с заявленным автором rc.
- `bash scripts/check_spec_ready.sh . contracts/256-door-187a-approval-trust.md`, `bash scripts/check_provodka.sh --grammar . contracts/256-door-187a-approval-trust.md`, `bash scripts/check_threat_model.sh . contracts/256-door-187a-approval-trust.md`, `bash scripts/check_precision_gate.sh "$PWD" contracts/256-door-187a-approval-trust.md` — последовательно rc 0; форма угроз: 3/3.
- `python3 -B fixtures/workshop_project/approval_trust_256/verify.py --check-235` rc 0 `CHK235 OK []`; `python3 -B fixtures/workshop_project/approval_trust_256/context.py` rc 0 `FROZEN 231 SOURCES 142 INTERSECTIONS 338 MISSING 0 EXTRA 0`.
- `TMPDIR=/tmp/dev-harness-verify/crit256a/t PYTHONDONTWRITEBYTECODE=1 bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo .` rc 1: 15 RED, legacy GREEN; предъявленный источник ошибок — отсутствие trust, а не случайная ранняя ошибка, согласно выводу каждой клетки.

- В том же окружении `bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --model` rc 0: 16 GREEN, FAILURES 0; `bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --stabs` rc 0: 16 GREEN и сырой итог адресных стабов:

```
STAB omit-trust CASE pinned NAMED_RED True HONEST_NEIGHBOR True ERRORS RC,RESULT,TRUST_ARGV,PINNED_TRUST_BYTES SUBJECT_RC 1
STAB candidate-trust CASE candidate-channel NAMED_RED True HONEST_NEIGHBOR True ERRORS CANDIDATE_OR_DONOR_TRUST,TEMP_NOT_CLEANED SUBJECT_RC 0
STAB donor-head CASE head-differs NAMED_RED True HONEST_NEIGHBOR True ERRORS RC,RESULT,PINNED_TRUST_BYTES SUBJECT_RC 1
STAB empty-trust CASE pinned NAMED_RED True HONEST_NEIGHBOR True ERRORS RC,RESULT,PINNED_TRUST_BYTES SUBJECT_RC 1
STAB ignore-channel-failure CASE source-hash NAMED_RED True HONEST_NEIGHBOR True ERRORS RC,REASON,FALSE_GREEN SUBJECT_RC 0
STAB self-digest CASE digest-mismatch NAMED_RED True HONEST_NEIGHBOR True ERRORS RC,REASON,FALSE_GREEN,BASE_ARGV SUBJECT_RC 0
STAB skip-check CASE check-fail NAMED_RED True HONEST_NEIGHBOR True ERRORS RC,REASON,FALSE_GREEN SUBJECT_RC 0
STAB collapse-rc2 CASE check-unavailable NAMED_RED True HONEST_NEIGHBOR True ERRORS RC,REASON SUBJECT_RC 1
STAB gate-ignored CASE gate-not-pass NAMED_RED True HONEST_NEIGHBOR True ERRORS RC,REASON,FALSE_GREEN SUBJECT_RC 0
STAB always-trust CASE legacy NAMED_RED True HONEST_NEIGHBOR True ERRORS RC,RESULT,LEGACY_ARGV SUBJECT_RC 2
STABS 10 ZHIVYH 0
```

## Независимые атаки

Одноразовые установки созданы `build.write_installation` под `tmp/j`, входы — `probe.evaluate`, временный мир проб — TMPDIR задания. Первая попытка заменяла все три вхождения pin, а не целевое; вторая не нашла условие rc. Она не свидетельство по существу:

```
ATTACK mutable-origin matches 3
CELL head-differs errors ['RC', 'RESULT', 'CHECK_NOT_CALLED_ONCE'] subject_rc 2 infra False stderr '... root: unbound variable ... ARCH_PIN ...'
CELL pinned errors ['RC', 'RESULT', 'CHECK_NOT_CALLED_ONCE'] subject_rc 2 infra False stderr '... root: unbound variable ... ARCH_PIN ...'
ATTACK ignore-model-rc matches 0
CELL check-fail errors [] subject_rc 1 infra False stderr 'ARCH_CHECK: check --base модели красный (rc=1)'
CELL pinned errors [] subject_rc 0 infra False stderr ''
```

Адресный повтор, точная команда:

```sh
TMPDIR=/tmp/dev-harness-verify/crit256a/t PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys,tempfile; from pathlib import Path; sys.path.insert(0,"fixtures/workshop_project/approval_trust_256"); import build,probe; root=Path("tmp/j").resolve(); cases=[("mutable-origin", "    pin=\"$(arch187_pin \"$repo\")\"", "    pin=\"$(git -C \"$root\" rev-parse refs/remotes/origin/main)\"", "head-differs", "pinned"),("ignore-check-rc", build.TRUST_CALL, build.TRUST_CALL+"\n  rc=0", "check-fail", "pinned")];
for name,old,new,case,neighbor in cases:
 with tempfile.TemporaryDirectory(dir=root) as d:
  inst=build.write_installation(Path(d)/name); f=inst/build.SUBJECT; text=f.read_text(); print("ATTACK",name,"matches",text.count(old)); f.write_text(text.replace(old,new));
  for cell in (case,neighbor):
   errors,p,infra=probe.evaluate(inst,cell); print("CELL",cell,"errors",errors,"subject_rc",p.returncode,"infra",infra,"stderr",repr(p.stderr.strip()))'
```

rc 0, сырой вывод:

```
ATTACK mutable-origin matches 1
CELL head-differs errors ['RC', 'RESULT', 'PINNED_TRUST_BYTES'] subject_rc 1 infra False stderr 'ARCH_CHECK: check --base модели красный (rc=1)'
CELL pinned errors [] subject_rc 0 infra False stderr ''
ATTACK ignore-check-rc matches 1
CELL check-fail errors ['RC', 'REASON'] subject_rc 2 infra False stderr 'ARCH_NOT_EVALUATED: requiredModelGate не PASS (FAIL, rc=0)'
CELL pinned errors [] subject_rc 0 infra False stderr ''
```

Проверка будущих refs на настоящем Git: один сохранённый мир head-differs, тот же субъект/вход, между запусками добавлены `frozen/contracts/256/99` и `frozen/contracts/999/99` в donor; stdout/stderr и rc сравнивались напрямую. Команда:

```sh
TMPDIR=/tmp/dev-harness-verify/crit256a/t PYTHONDONTWRITEBYTECODE=1 python3 -B -c 'import sys,tempfile,os; from pathlib import Path; sys.path.insert(0,"fixtures/workshop_project/approval_trust_256"); import build,probe;
with tempfile.TemporaryDirectory() as d:
 base=Path(d); donor,product,trust,digest=probe.world(base,"head-differs"); inst=build.write_installation(base/"honest"); trace=base/"trace"; env=dict(PATH=os.environ["PATH"],HOME=str(base),TMPDIR=str(base),LANG="C.UTF-8",TRACE256=str(trace),ARCHITECTURE_ROOT=str(donor),GIT_CONFIG_GLOBAL="/dev/null",GIT_CONFIG_SYSTEM="/dev/null"); args=("bash",inst/build.SUBJECT,"--repo",product,"--model-only",probe.CONTRACT); p=probe.run(*args,cwd=product,env=env); probe.git(donor,"tag","frozen/contracts/256/99"); probe.git(donor,"tag","frozen/contracts/999/99"); q=probe.run(*args,cwd=product,env=env); print("BEFORE",p.returncode,repr(p.stdout),repr(p.stderr)); print("AFTER",q.returncode,repr(q.stdout),repr(q.stderr)); print("EQUAL",(p.returncode,p.stdout,p.stderr)==(q.returncode,q.stdout,q.stderr))'
```

rc 0, сырой вывод:

```
BEFORE 0 '  ok   check --base: rc 0, requiredModelGate PASS; вне вердикта модели (unresolved): latency.command-acceptance\nARCH_187A_OK: архитектура сходится с закреплённой моделью\n' ''
AFTER 0 '  ok   check --base: rc 0, requiredModelGate PASS; вне вердикта модели (unresolved): latency.command-acceptance\nARCH_187A_OK: архитектура сходится с закреплённой моделью\n' ''
EQUAL True
```

Первый запуск этой проверки использовал scratch внутри дерева с родительским package.json и закончился дважды rc 2 `Cannot find module './approvals.js'`, с различными временными путями в stderr (EQUAL False); это не предметная краснота. Повтор выше использует явно заданный TMPDIR и настоящую зелёную базу. Равная creatordate здесь неприменима: этот источник выбирает зафиксированный commit, не снимок по датам тегов.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit256a` rc 0, полный вывод:

```
critic	openai-codex/gpt-6.1-terra	allowed	Crit256a	b8c798398d5df504ac16b81e0d06a0005b3e6a66
critic	openai-codex/gpt-6.1-terra	allowed	Crit256a	b8c798398d5df504ac16b81e0d06a0005b3e6a66
```

## Не проверено и freeze

Повторный живой `--pinned`/сеть не запускались по запрету задания; настоящая проба автора записана в evidence. После freeze обязательны implementer, сохранённые батареи 187/226, снятие CI-карантина и суд реализации. Вердикт относится только к указанному OBJECT; для freeze его надо доставить в целевую ветку и выполнить штатный механизм заморозки.
