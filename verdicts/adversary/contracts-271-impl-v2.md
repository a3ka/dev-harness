FAIL
OBJECT=1a2fd7662b5b8fb9ce96bc08e0e9174fc1a1ca73
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=271; фаза=реализация (замороженный 271/1); роль=adversary; вызов=2; сессия=Adv271b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=1a2fd7662b5b8fb9ce96bc08e0e9174fc1a1ca73; предыдущий=Adv271a FAIL К-01/К-02/К-03; исключение=повтор по доказанному дефекту (246)

## К-01 — БЛОКИРУЕТ: новый распознаватель JS-индексов отказывает на длинном обычном ключе

ПРОИСХОЖДЕНИЕ: дельта исправления Adv271a К-01. ОБЯЗАТЕЛЬСТВО: И2 — канон настоящего Node, произвольные дополнительные JSON-поля, валидный forward approved snapshot принимается; И6 — именованный однострочный отказ, а не traceback. СОСТОЯНИЕ: модель `{"snapshot":34,"model":{"<5000 единиц>":"x","2":"y"}}`, digest независимого `canonical.cjs`, чистые репозитории fixture world. Длинный цифровой ключ является допустимой строкой JSON и НЕ индексом JS-массива. НАБЛЮДЕНИЕ: `env PYTHONDONTWRITEBYTECODE=1 python3 tmp/adv271longkey.py` → rc0 скрипта; `node rc 0 digest 123a71756109c4d841d0bc5f8025ef00255255becc1049c97b6e8f26f53df13d`; вызов production `prepare rc 1 stdout ''`, stderr — traceback, заканчивающийся `ValueError: Exceeds the limit (4300 digits) for integer string conversion: value has 5000 digits; use sys.set_int_max_str_digits() to increase the limit`; HEAD остался `refs/heads/main`. Причина — добавленный `js_array_index` без ограничения длины вызывает `int(key)` до сравнения с 4294967294. Ссылка на новый риск непосредственно кода исправления; это не новый полный поиск. Адресная правка: классифицировать индекс без неограниченного преобразования, для всех строк обеспечить байты и digest Node; добавить исполняемый красный случай и соседей длины/границы.

Воспроизведение из корня OBJECT (создать новый файл в собственном `tmp/`, например `tmp/adv271longkey.py`, и запустить указанной командой):

```python
import importlib.util,pathlib,subprocess,json
r=pathlib.Path.cwd();s=importlib.util.spec_from_file_location('probe',r/'fixtures/workshop_project/pin_pr_271/probe.py');p=importlib.util.module_from_spec(s);s.loader.exec_module(p)
b=r/'tmp'/'adv271longkey';b.mkdir();p.world(b,'prepare');a=b/'architecture [literal]';product=b/'product [literal]'
snapshot={'snapshot':34,'model':{'1'*5000:'x','2':'y'}};raw=json.dumps(snapshot).encode();oracle=subprocess.run(['node',str(r/'fixtures/workshop_project/pin_pr_271/canonical.cjs')],input=raw,capture_output=True,check=True);print('node rc',oracle.returncode,'digest',oracle.stdout.decode().strip());p.put(a,'governance/baseline/approved.json',raw);p.put(a,'governance/snapshot-candidate/manifest.json',{'snapshotNumber':34,'status':'APPROVED','approvalStatus':'GRANTED','digest':oracle.stdout.decode().strip()});sha=p.commit(a,'long numeric key');q=subprocess.run(['bash',str(r/'scripts/prepare_pin_pr_271.sh'),'prepare',str(a),sha,str(product),'--branch','pin/test','--work-item','TEST-1'],capture_output=True,text=True);print('prepare rc',q.returncode,'stdout',repr(q.stdout),'stderr',repr(q.stderr));print('head',p.git(product,'symbolic-ref','HEAD').decode().strip())
```

## К-02 — БЛОКИРУЕТ: Git clean filter исполняется во время проверки чистоты

ПРОИСХОЖДЕНИЕ: узкое закрытие Adv271a К-02, соседний механизм исполнения конфигурации Git. ОБЯЗАТЕЛЬСТВО: И1/И3 — без посторонних записей и без изменений до окончания проверок, чистый продукт готовится. СОСТОЯНИЕ: чистый продукт, committed `.gitattributes` с `architecture.lock.json filter=evil`, локальная конфигурация `filter.evil.clean=touch FILTER_EXECUTED; cat`, изменено только время lock, содержимое равно index. Это обычная Git-конфигурация продукта, не подмена Git/PATH и не конкурентный процесс. Контроль чистоты отдельно использует `-c filter.evil.clean=cat`, чтобы измерение само не исполняло фильтр. НАБЛЮДЕНИЕ: `env PYTHONDONTWRITEBYTECODE=1 python3 tmp/adv271filter2.py` → rc0 скрипта; `before status rc 0 stdout '' marker False`; `prepare rc 1 stdout '' stderr 'PIN_DIRTY\n'`; `filter-created True`; HEAD `refs/heads/main`. Команда сама создала посторонний файл и ложно отказала чистому продукту. Зелёная батарея 62/62 его не обнаруживает. Причина — `git status` запускает чистящий фильтр при stat-отличии; `core.hooksPath`/`core.fsmonitor` не изолируют `filter.*`. Адресная правка: исключить выполнение конфигурационных фильтров в достигаемых командах и при этом честно распознавать tracked/untracked dirty; добавить отдельную клетку настоящего clean filter с независимым чистым контролем и полный state до/после. Проверить соседние git-конфигурационные исполнители, не подменяя Git.

Воспроизведение из корня OBJECT, новый файл `tmp/adv271filter2.py`:

```python
import importlib.util,pathlib,subprocess,os
r=pathlib.Path.cwd();s=importlib.util.spec_from_file_location('probe',r/'fixtures/workshop_project/pin_pr_271/probe.py');p=importlib.util.module_from_spec(s);s.loader.exec_module(p)
b=r/'tmp'/'adv271filter2';b.mkdir();p.world(b,'prepare');a=b/'architecture [literal]';product=b/'product [literal]'
p.put(product,'.gitattributes',b'architecture.lock.json filter=evil\n');p.commit(product,'attributes');p.git(product,'config','filter.evil.clean','touch FILTER_EXECUTED; cat');p.git(product,'config','filter.evil.smudge','cat');os.utime(product/'architecture.lock.json',None)
env=dict(os.environ,GIT_OPTIONAL_LOCKS='0');before=subprocess.run(['git','-c','filter.evil.clean=cat','-c','core.hooksPath=/dev/null','-c','core.fsmonitor=false','-C',str(product),'status','--porcelain','--untracked-files=all'],env=env,capture_output=True,text=True);print('before status rc',before.returncode,'stdout',repr(before.stdout),'marker',(product/'FILTER_EXECUTED').exists())
sha=p.git(a,'rev-parse','HEAD').decode().strip();q=subprocess.run(['bash',str(r/'scripts/prepare_pin_pr_271.sh'),'prepare',str(a),sha,str(product),'--branch','pin/test','--work-item','TEST-1'],capture_output=True,text=True);print('prepare rc',q.returncode,'stdout',repr(q.stdout),'stderr',repr(q.stderr));print('filter-created',(product/'FILTER_EXECUTED').exists());print('head',p.git(product,'symbolic-ref','HEAD').decode().strip())
```

## Проверка обманных изменений

`env PYTHONDONTWRITEBYTECODE=1 python3 tmp/adv271mutations.py` → rc0; одноразовый локальный clone без hardlink, по одной замене scripts/lib_pin_pr_271.py, после каждой отдельный `nice -n 10 bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh --repo .` с TMPDIR и pinned shellcheck. Фактический вывод:

- UTF-16 вместо `return indices + others`: rc1, RED prepare-index-keys, prepare-mixed-keys, prepare-index-boundaries, prepare-nested-index-keys, prepare-array-index-keys; `CELLS 62 FAILURES 5`.
- Удалён `-c core.hooksPath=...`: rc1, RED prepare-post-checkout, prepare-post-checkout-failure, prepare-hooks-path, prepare-reference-transaction; `CELLS 62 FAILURES 4`.
- Оба вызова rollback заменены `note = ''`: rc1, RED prepare-write-failure-rollback `["product-unchanged"]`, `CELLS 62 FAILURES 1`.
- Удаление ветки заменено `rev-parse HEAD`: rc1, RED prepare-write-failure-rollback `["product-unchanged"]`, `CELLS 62 FAILURES 1`.
- Убрана проверка `ref ... == base` перед удалением ветки: rc0 `CELLS 62 FAILURES 0`. ОСТАТОК проверки, а не самостоятельный production-блок: в измеренном мире посторонней конкурентной замены refs нет, а конкурентный процесс вне модели угроз; не доказан достижимый инвариантный обход от этой мутации.
- Из status убран `GIT_OPTIONAL_LOCKS=0`: rc0 `CELLS 62 FAILURES 0`. ОСТАТОК проверки: здесь не предъявлено изменения index на поддерживаемом входе; одного зелёного мутанта недостаточно для блока.

## Закрытие прежних блоков и контроль

Adv271a К-01 частично: пять новых клеток цифрового порядка зелены, и собственное `env PYTHONDONTWRITEBYTECODE=1 python3 tmp/adv271canon.py` → rc0 `DOCUMENTS 300 BYTES_AND_SHA256_EQUAL` (mixed index/non-index, границы, astral, surrogate, числа, вложенные массивы); но К-01 выше доказывает незакрытый класс для иной допустимой строки. Adv271a К-02 частично: клетки hook/fsmonitor и отказ записи зелены; соседний filter остаётся блоком К-02. К-03 закрыт: `nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_provodka.sh . contracts/271-pin-pr-podgotovka.md` → rc0 без вывода.

Позитивный контроль на OBJECT, B=`bash fixtures/workshop_project/pin_pr_271/red_pin_pr_271.sh`, те же `nice`, TMPDIR и окружение: B `--repo .` → rc0 `CELLS 62 FAILURES 0`; `--repo . --case revision-only` → rc0 `CELLS 1 FAILURES 0`, субъект rc1, byteEqual=false, semanticEqual=true; `--model` → rc0 `CELLS 62 FAILURES 0`; `--stabs` → rc0 `STABS 14 ZHIVYH 0`; `--catalog` → rc0 `CELLS 62 STABS 14`; `--sintaksis` → rc0 `SYNTAX_VALIDATED`. `check_context.sh` и `--future-refs` → rc0; `parsing_hygiene.sh --repo .` → rc0, 4/4. `gen_ci_steps.sh --check`, `verify_ci_parity.sh`, `check_ci_weights.sh` → rc0; parity 0 расхождений, weights 186. Сценарии tracked/untracked dirty и forward/approval/digest/path включены в зелёные клетки. Имплементация compare не изменена адресной дельтой; общая Git-обёртка изменена. Исполняемые LINKS привязывают 14 стабов к названной проверке и честному соседу. Авторский correction-checks.json сообщает 12 адресных красных на Impl271a — это авторское свидетельство, не собственный повтор.

Зоны: `git log --format='%H %an %cn %s' --name-only f4d9bb49b..1a2fd7662` → rc0: три fixture-коммита architect/architect, два scripts-коммита implementer/implementer, CI-коммит orchestrator/orchestrator; diff реестров добавляет только собственный шаг и замер. Production по исходнику не исполняет push/fetch/pull/merge/gh; `merge-base` — проверка предка, не merge. Остатки контракта не назначают adversary ловцом для компрометации Git/Node/PATH и ложного owner-одобрения.

Остаточные риски, не предъявленные как доказанные нарушения: альтернативные `core.sshCommand`, editor, pager, diff.external/textconv, include/config, attributesFile, worktreeConfig, submodule, окружение GIT_*, сигналы и сбой самого отката отдельно полностью не исчерпаны. SIGKILL не запускает atexit; это остаток, не доказанный блок. Полный поиск на повторе не выполнялся.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv271b` → rc0:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv271b	1a2fd7662b5b8fb9ce96bc08e0e9174fc1a1ca73
adversary	openai-codex/gpt-6.1-terra	allowed	Adv271b	1a2fd7662b5b8fb9ce96bc08e0e9174fc1a1ca73
```
