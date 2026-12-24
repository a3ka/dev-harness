FAIL
OBJECT=ddc3fffb5f76bbb44d3764a54815742acedfc619
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=271; фаза=реализация (замороженный 271/1); роль=adversary; вызов=1; сессия=Adv271a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=ddc3fffb5f76bbb44d3764a54815742acedfc619; предыдущий=-

## К-01: цифровые ключи нарушают канон Node — БЛОКИРУЕТ, И2

ОБЯЗАТЕЛЬСТВО: digest — JSON.stringify рекурсивно сортированного snapshot по действующему verify-pin.js; произвольные дополнительные JSON-поля входят в конформность. СОСТОЯНИЕ: чистые репозитории fixture world prepare, forward snapshot `{"snapshot":34,"model":{"2":"a","10":"b"}}`, APPROVED/GRANTED, digest вычислен настоящим независимым `canonical.cjs`. НАБЛЮДЕНИЕ: `node canonical.cjs` дал `586e907884d97eb9538f9098863a94a3e49189045878f1cf3b47533c55fe5599`, `prepare` → rc1, stdout пуст, stderr `PIN_APPROVAL\n`. Ожидался rc0. Причина: `canonical_text` вручную выводит отсортированные строковые ключи `"10","2"`, тогда как JSON.stringify перечисляет индексные ключи объекта в числовом порядке `"2","10"` после построения объекта. Это ложный отказ корректного входа, а не только недостаток теста. Адресная правка: точная эквивалентность Node-канону, включая индексные ключи; клетки с корректным и неверным digest, соседние неиндексные ключи.

## К-02: Git hook нарушает изоляцию и оставляет ветку на отказе — БЛОКИРУЕТ, И1/И3

ОБЯЗАТЕЛЬСТВО: кроме одной новой ветки и lock никаких записей в другие файлы продукта; на отказе не оставлять новую ветку. СОСТОЯНИЕ: чистый честный world prepare и исполняемый `.git/hooks/post-checkout`, создающий `hook-created.txt` и возвращающий 0 либо 1. `git status` чист до вызова; хук — конфигурация Git продукта, не изменяет PATH/Git/Node и не требует конкурентного процесса. НАБЛЮДЕНИЕ: при rc hook=0 `prepare` → rc0, stdout заявляет `changedFiles=["architecture.lock.json"]`, но `hook-created.txt` существует; HEAD `refs/heads/pin/test`. При rc hook=1 команда → rc2, stderr `PIN_INFRA: git switch: Switched to a new branch 'pin/test'\n`, файл существует и HEAD уже `refs/heads/pin/test`. Источник — `git switch -c` выполняет post-checkout без изоляции и rollback. Адресная правка: обеспечить обещание побочных эффектов и отсутствие остатка ветки на отказе при доступной конфигурации Git, не только при отсутствующих хуках; клетки и честный сосед.

### Воспроизведение обоих блоков

На OBJECT из корня: создать одноразовый Python-файл внутри `tmp/` со следующим содержимым, запустить `PYTHONDONTWRITEBYTECODE=1 python3 tmp/<имя>.py` (world каталоги должны быть новыми):

```python
import importlib.util, pathlib, subprocess, json
root = pathlib.Path.cwd()
s = importlib.util.spec_from_file_location('probe', root/'fixtures/workshop_project/pin_pr_271/probe.py')
p = importlib.util.module_from_spec(s); s.loader.exec_module(p)
cli = ['bash', str(root/'scripts/prepare_pin_pr_271.sh')]
def setup(name):
    base=root/'tmp'/name; base.mkdir(); p.world(base,'prepare')
    return base/'architecture [literal]', base/'product [literal]'
def prepare(a, product, sha):
    r=subprocess.run(cli+['prepare',str(a),sha,str(product),'--branch','pin/test','--work-item','TEST-1'],capture_output=True,text=True)
    print('rc',r.returncode,'stdout',repr(r.stdout),'stderr',repr(r.stderr))
a,product=setup('repro-271-canon')
snapshot={'snapshot':34,'model':{'2':'a','10':'b'}}
digest=subprocess.run(['node',str(root/'fixtures/workshop_project/pin_pr_271/canonical.cjs')],input=json.dumps(snapshot).encode(),capture_output=True,check=True).stdout.decode().strip()
p.put(a,'governance/baseline/approved.json',snapshot)
p.put(a,'governance/snapshot-candidate/manifest.json',{'snapshotNumber':34,'status':'APPROVED','approvalStatus':'GRANTED','digest':digest})
sha=p.commit(a,'numeric keys'); print('node digest',digest); prepare(a,product,sha)
for name,code in [('repro-271-hook-ok',0),('repro-271-hook-fail',1)]:
    a,product=setup(name); sha=p.git(a,'rev-parse','HEAD').decode().strip()
    hook=product/'.git/hooks/post-checkout'; hook.write_text('#!/bin/sh\ntouch hook-created.txt\nexit '+str(code)+'\n'); hook.chmod(0o755)
    prepare(a,product,sha)
    print('hook file', (product/'hook-created.txt').exists(), 'head',p.git(product,'symbolic-ref','HEAD').decode().strip())
```

## К-03: приёмочная проверка проводки отказывает — БЛОКИРУЕТ

Обязательство приёмки: полный check_provodka rc0. Команда `nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_provodka.sh . contracts/271-pin-pr-podgotovka.md` → rc1, stderr `проводка: guard не подключён: scripts/prepare_pin_pr_271.sh не вызывается в .githooks/ или .github/workflows/`. Сосед `bash scripts/check_provodka.sh . contracts/270-gitw-teg-130-sibling-dir.md` при том же окружении → rc0, без вывода; это не заявленный общий долг 270. Адресная правка: корректная проводка/классификация CLI в существующем механизме, без обхода защит и чужих изменений; тот же полный вызов на 271 должен стать rc0.

## Контроли и мутации

Позитивный контроль на неизменённом OBJECT: `nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --repo .` → rc0, `CELLS 50 FAILURES 0`. Дополнительно compare одинакового реального `tooling/fixtures/private-ports` → rc0, `byteEqual=true semanticEqual=true`; отсутствующий `tooling/fixtures/private-*` → rc1 `PIN_PACKAGE`.

Независимые одноразовые `git clone --local --no-hardlinks` внутрь `tmp/`, по одной точечной замене в копии `scripts/lib_pin_pr_271.py` и B `--repo .` (`nice -n 10`, окружение выше):
- `entries[path] = (mode.decode('ascii'), oid.decode('ascii'))` → `entries[path] = ('100644', oid.decode('ascii'))`: rc1, `RED file-mode`, `CELLS 50 FAILURES 1`.
- `if ancestor.returncode != 0:` → `if False and ancestor.returncode != 0:`: rc1, `RED prepare-rollback`, `FAILURES 1`.
- удалить из approval условие `or candidate.get('digest') != digest`: rc1, `RED prepare-digest-mismatch`, `FAILURES 1`.
- `return (0 if not changed else 1), result` → `return (0 if same else 1), result`: rc1, RED `numeric-same-literal`, `revision-only`, `json-equivalent`, `FAILURES 3`.
- `if name == IGNORED_FILE and isinstance(value, dict):` → `if isinstance(value, dict):`: rc1, RED `other-file-version`, `payload-version`, `json-type-preserved`, `FAILURES 3`.
- `parse_int=JsonNumber, parse_float=JsonNumber` → `parse_int=float, parse_float=float`: rc1, 11 красных числовых/типовых клеток, `FAILURES 11`.
- в начале compare `raise Refusal('PIN_INPUT')`: rc1, `FAILURES 30`; отказ не замаскирован под успех.
- перед формированием результата prepare создать `(Path(product) / 'unrelated-created').write_text('bad')`: rc1, четыре RED `product-files`, `FAILURES 4`.
- перед формированием результата prepare выполнить `git(product, '-c', 'user.name=bad', '-c', 'user.email=bad@example.test', 'commit', '--allow-empty', '-m', 'bad')`: rc1, четыре RED `forbidden-command`, `branch`, `FAILURES 4`.
- заменить `blob_at(root, target, path)` при подсчёте hashes на `(Path(root) / path).read_bytes()`: rc2, сначала `RED prepare-source-not-head ["lock"]`, затем `NOT_IMPLEMENTED TOOL ... PIN_INFRA: [Errno 2] No such file or directory`; тест отличил подмену, но итоговый rc2 — не полный красный набор.
- заменить `if candidate.get('status') != 'APPROVED' or candidate.get('approvalStatus') != 'GRANTED'` на `if False`: rc1, RED `prepare-unapproved`, `FAILURES 1`.

Батарея зелена на реальных дефектах К-01 и К-02; находки блокируют именно из-за наблюдаемого нарушения production-контракта, а не по одному лишь недостатку теста. Остатки `НЕ ЗАЩИЩАЕТ` из 271/1 не назначают ловца adversary: компрометация Git/Node/PATH и ложное owner-одобрение не заявлены здесь как блоки.

## Регресс и scope

Поочерёдно с теми же TMPDIR, shellcheck, `nice -n 10`: B `--model` rc0 `CELLS 50 FAILURES 0`; `--stabs` rc0 `STABS 9 ZHIVYH 0`; `--catalog` rc0 `CELLS 50 STABS 9`; `--sintaksis` rc0 `SYNTAX_VALIDATED`; `check_context.sh` rc0 и `--future-refs` rc0; `parsing_hygiene.sh --repo .` rc0 `4/4`. `scripts/gen_ci_steps.sh --check` rc0; `scripts/verify_ci_parity.sh` rc0, расхождений 0; `scripts/check_ci_weights.sh` rc0, 186 ключей. Батареи 270, 268, 259, 264 `--repo .` rc0: соответственно `CELLS 52/92/665/54 FAILURES 0`. По ошибочно вызванной `bash scripts/check_provodka.sh` без аргументов rc1, stderr требует `<корень-дерева> <отн-путь-контракта>`; отдельно корректный вызов приведён в К-03.

`git diff --name-only f4d9bb49b57eb255a34046098e7dd03491d3103e ddc3fffb5f76bbb44d3764a54815742acedfc619` → rc0, ровно пять путей: `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`, `scripts/lib_pin_pr_271.py`, `scripts/prepare_pin_pr_271.sh`.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv271a` → rc0:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv271a	ddc3fffb5f76bbb44d3764a54815742acedfc619
adversary	openai-codex/gpt-6.1-terra	allowed	Adv271a	ddc3fffb5f76bbb44d3764a54815742acedfc619
```
