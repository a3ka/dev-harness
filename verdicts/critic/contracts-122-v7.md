FAIL
OBJECT=6b7a8e82a4d5a6a7706de7ad35c2a0b0c6945f60
СУД: repo=dev-harness; предмет=122; фаза=v7; роль=critic; вызов=1/2 (полный); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit122v7; SHA=6b7a8e82a4d5a6a7706de7ad35c2a0b0c6945f60; предыдущий=нет в фазе v7; исключение=нет.

Предмет — HEAD и конкретная дельта к frozen/contracts/122/6. Строка разрешения R-0251 в коммите OBJECT; пакет m2713 прочитан, sha256 d50882a7d5f881ac20171b51130c2dcaa10bc4e7b187e8796189d7098b754056. Профиль фактической модели и независимость сверяет оркестратор по трейсу, не утверждаю их здесь. Ветвь wip/122/critic, собственная копия.

## Блокирующие находки

БЛОКИРУЕТ contracts/122-ci-proekta.md:208,218 — батарея одновременно принимает поддельный digest и отвергает честный digest непустого вывода.
ОБХОД: реальный поддерживаемый workflow бэка на c5f6a522 содержит локальные npm ci, pip install, git fetch и другие команды с выводом. В модели существующая операция записи `digest(proc.stdout)`/`digest(proc.stderr)` заменена на `digest(b'')` для обоих потоков. Все 53 клетки w7 зелёные, потому что toy lane не печатает ни байта; `--stabs` проверяет исходную модель, а не этот мутант. При настоящем непустом выводе предметный digest неверен. Соседний контроль: к той же честной toy-команде добавлена печать `actual-output` и пересчитаны HEAD и PLAN; честный субъект rc0, но клетка красная `execution-evidence`, а мутант зелёный. Печатать команды с выводом — рабочий сценарий исходного CI, не лишь возможность грамматики. Класс причины: зависимость независимого свидетеля от частного пустого вывода toy-команд вместо фактически ожидаемых байтов. Закрывающее свойство: проверять оба потока по независимо известному непустому и пустому результату реально выполненных команд и отличать подмену digest; честные варианты с выводом не должны краснеть.

БЛОКИРУЕТ contracts/122-ci-proekta.md:223 — агрегатор батареи сводит rc2 невалидного контроля/якоря к rc1.
ОБЯЗАТЕЛЬСТВО: `--stabs` обязан возвращать rc2 при invalid control/anchor, не выдавать ошибку измерения за красную проверку.
СОСТОЯНИЕ: `fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh:38-42` получает от каждого дочернего probe его rc, затем выполняет логическое `[ "$roots_rc" = 0 ] && [ "$witness_rc" = 0 ]; exit $?`; эта операция превращает любой ненулевой rc в 1. Аналогичный агрегатор полного запуска — строка 1118.
НАБЛЮДЕНИЕ: при python3, возвращающем 2, `--stabs` возвращает 1 (`aggregate_rc=1`, сырой воспроизводимый вызов ниже). Это прямое нарушение обязательства независимо от поимки стаба; при истинном INVALID_CONTROL/ORACLE_TAMPERED дочерний probe также возвращает 2. Закрывающее свойство: агрегатор сохраняет различие ошибки измерения rc2 и предметной красноты rc1, включая сочетания с красным другим probe.

## Исполненные атаки и проверки

Команда инъекции ошибки среды (оболочная функция только в процессе, файлов не меняет):
```sh
function python3(){ return 2; }; export -f python3
bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --stabs
printf 'aggregate_rc=%s\n' "$?"
```
Сырой вывод: `aggregate_rc=1` (следовательно rc проверяемой команды 1; общий rc печатающей оболочки 0).

Мутация в одноразовых каталогах внутри копии, базовые файлы не менялись. Первый запуск временного `critic_witness_mutation.py` заменял ровно единственную операцию модели `"'stdoutSha256': digest(proc.stdout), 'stderrSha256': digest(proc.stderr)"` на `"'stdoutSha256': digest(b''), 'stderrSha256': digest(b'')"`, добавив её в словарь STABS, затем вызывал `probe.observe(probe.TREE, case, model=True, mutant='fixed-output-digests')` для каждого ключа CASES; временные файлы модели и миров удалялись контекстным менеджером. `python3 critic_witness_mutation.py` → rc 0, сырой вывод:
```
MUTANT fixed-output-digests TOTAL=53 GREEN=53 RED=0
```
Второй запуск той же мутации на соседнем честном мире добавил `print("actual-output")` в fixture lane, закоммитил изменение в его одноразовом git-мире и обновил PLAN/sourceHead, без изменения run-скаляра. `python3 critic_witness_mutation.py` → rc 0, сырой вывод:
```
NONEMPTY control subject_rc=0 probe_ok=False errors=['execution-evidence', 'execution-evidence'] output='CIPREFLIGHT_WITNESS_OK\n'
NONEMPTY fixed-output-digests subject_rc=0 probe_ok=True errors=[] output='CIPREFLIGHT_WITNESS_OK\n'
```
Временный скрипт удалён; полная воспроизводимая программа второго запуска:
```python
import importlib.util, pathlib, tempfile
p = pathlib.Path('fixtures/workshop_project/ci_proekta_122/witness_probe.py').resolve()
spec = importlib.util.spec_from_file_location('probe', p)
probe = importlib.util.module_from_spec(spec); spec.loader.exec_module(probe)
original = tempfile.TemporaryDirectory; scratch = pathlib.Path.cwd()
def local_tmp(*args, **kwargs):
    kwargs['dir'] = str(scratch)
    return original(*args, **kwargs)
probe.tempfile.TemporaryDirectory = local_tmp
probe.STABS['fixed-output-digests'] = ('honest', "'stdoutSha256': digest(proc.stdout), 'stderrSha256': digest(proc.stderr)", "'stdoutSha256': digest(b''), 'stderrSha256': digest(b'')")
original_world = probe.world
def noisy_world(base, case):
    root, plan_path, contract, plan, doc, env, revision_base, head = original_world(base, case)
    script = root / 'tests/tools/run_backend_ci.py'
    script.write_text(script.read_text() + '\nprint("actual-output")\n')
    head = probe.commit(root); plan['sourceHead'] = head; plan['executionCheckout']['sha'] = head
    plan_path.write_text(probe.json.dumps(plan))
    return root, plan_path, contract, plan, doc, env, revision_base, head
probe.world = noisy_world
for mutant in (None, 'fixed-output-digests'):
    ok, rc, errors, output = probe.observe(probe.TREE, 'honest', model=True, mutant=mutant)
    print('NONEMPTY', mutant or 'control', 'subject_rc=%d' % rc, 'probe_ok=%s' % ok, 'errors=%s' % errors, 'output=%r' % output, flush=True)
```

`bash .../red_ci_proekta_122.sh --model --cell w7` → rc0, сырой итог `WITNESS122 TOTAL=53 GREEN=53 RED=0`.
`bash .../red_ci_proekta_122.sh --repo . --cell w7` → rc1, сырой итог `WITNESS122 TOTAL=53 GREEN=1 RED=52`; legacy-token зелён, новые флаги ещё не реализованы (`preflight ОТКАЗ: неизвестный ключ: --witness-plan`).
`bash .../red_ci_proekta_122.sh --stabs` → rc0, сырой итог `ROOTS122 STABS=36 CAUGHT=36`, `WITNESS122 STABS=15 CAUGHT=15`.
`python3 .../witness_probe.py --census` → rc0, `WITNESS122 CASES=53 STABS=15`.
`bash scripts/check_precision_gate.sh . contracts/122-ci-proekta.md` → rc0, `OK`.
`VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh . contracts/122-ci-proekta.md --run` → rc0, сырой вывод `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=7)`; 467,60 с.
`bash scripts/pre_critic.sh --repo . contracts/122-ci-proekta.md` не завершился за назначенные 120 секунд: timeout, не предметный FAIL. Вывод до timeout: гейт предпосылок и трека ok, 187а SKIP, модель угроз/потолки/проводка красны для контрольных отрицательных входов. Сдаточный лист запускает ту же дверь с большим сроком.
`gh api repos/a3ka/Complior-back/contents/.github/workflows/ci.yml?ref=c5f6a522b83539ef2b645d30051d9d2e974e8ef7 -H Accept:application/vnd.github.raw+json` → rc0: прочитан исходный workflow; в том числе локальные npm/pip/git, arch checkout и station publishers. Реальный продукт, Docker/PostgreSQL и required не исполнялись.
`git show` по frozen 083/3, 114/1, 124/1, 195/1, 196/1, 197/4, 207/1: сверены зоны соседей и заявленная неизменность implementer-зоны 122/6; precision-gate rc0. Архитектурного tooling/checks в репозитории нет; продуктовая модель 188 не заявлена.

## Карта классов

К-01: чисто — вход: HEAD OBJECT, разделы предмета/критерия/зон, precision-gate rc0; сдаточный лист отдельно ниже.
К-02: чисто — вход: пакет m2713 d50882a7 и фактический workflow c5f6a522, read-only gh api rc0; GHA checkout и required названы NOT_RUN.
К-03: чисто — вход: frozen/contracts/122/6 и Frontier Ж; старый режим сохраняется, legacy-token в w7 зелён.
К-04: чисто — вход: замороженные зоны 122/6 и перечисленные выше зоны соседей, precision-gate rc0; v7 ограничивает исполнителя ci_preflight.sh.
К-05: чисто — вход: contracts/122-ci-proekta.md:216-225, явные команды с rc.
К-06: блок — агрегатор преобразует rc2 в rc1, воспроизведение выше.
К-07: чисто — вход: w7 model 53/53 и repo до реализации 1/53; полный живой backend не исполнялся.
К-08: блок — подмена операций digest проходит всю w7 53/53, воспроизведение выше.
К-09: чисто — вход: CASES и schema, station/coverage/identity/typed источники в w7; отрицательные и положительные случаи model 53/53.
К-10: блок — digest stdout/stderr не различается при непустом выводе, воспроизведение выше.
К-11: чисто — вход: witness_probe.py:278-341 снимает ожидания до вызова и сверяет фактические файлы/refs; недостаток конкретного оракула отмечен К-10.
К-12: чисто — вход: witness_model.py использует jsonschema и PyYAML; станционные скаляры в witness_canon.json.
К-13: чисто — вход: полный stdout/stderr allowlist и запрет SECRET в файлах evidence, witness_probe.py:301-340; существующие source auth/PG-стабы и w7 зелены.
К-14: блок — честный непустой вывод краснит фиксированное ожидание пустого digest, соседний контроль выше.
К-15: чисто — `--census` rc0 53/15; model 53/53; stabs ROOTS 36/36 и WITNESS 15/15.
К-16: чисто — вход: contracts/122-ci-proekta.md:228-233, обычный класс и прямые ограничения GHA/поставщика среды; реальный required не заменяется.
К-17: н/п — инфраструктурный проект, tooling/checks и объявленного продуктового брифа 188 нет.
