FAIL
OBJECT=9d069c7e87e4098531ce07b9f0475765c3b6b188
СУД: repo=dev-harness; предмет=267; фаза=контракт v1; роль=critic; вызов=3; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit267c; SHA=9d069c7e87e4098531ce07b9f0475765c3b6b188; предыдущий=Crit267b

## Блок: прежнее обязательство сужено дельтой

БЛОКИРУЕТ contracts/267-incr-okno-merge-base.md:41, :53, :69; fixtures/workshop_project/incr_merge_base_267/reference.py:59-63 — потолок девяти значащих цифр отвергает положительную десятичную запись, допущенную прежним обязательством.
ПРОИСХОЖДЕНИЕ: дельта
КЛАСС: К-14
ОБЯЗАТЕЛЬСТВО: на OBJECT вызова 2 строка 41 объявляла runtime-шов «положительное целое», а критерий — честные положительные лимиты. Закрывающее свойство Crit267b требовало принимать семантически положительные десятичные записи либо провести сужение грамматики полномочной ролью. Разрешение на сужение в предъявленной дельте не названо; не требуется ни умысел, ни уже наступивший ущерб. Новый потолок не следует из R-1224 и не является только уточнением 01.
СОСТОЯНИЕ: документированный runtime-шов `CI_LEGKIJ_TIMEOUT_SECONDS=1000000000` и немедленный легкий ключ `printf executed`; это положительное целое и ASCII десятичная запись. Механизм — введённый автором в обязательную модель предикат `[ "${#limit}" -gt 9 ]`, после строкового удаления нулей. Контроль — тот же мир с `999999999`.
НАБЛЮДЕНИЕ: `nice -n 10 python3 -B critic267.py` в одноразовом клоне, rc0: `VALUE '999999999' RC 0 EXEC True STDERR '+ printf executed\n'`; `VALUE '1000000000' RC 1 EXEC False STDERR '+ printf executed\nlane: LEGKIJ_TIMEOUT_CONFIG check:nonce\n'`. `timeout 1000000000s true` rc0. Новый контракт прямо предписывает отказ, поэтому отказ не противоречит ему самому, но является сужением ранее заявленной области; объяснение про отсутствие переполнения не доказывает необходимость границы именно на 999999999. Зелёная новая батарея не узаконивает сужение прежнего обязательства.
Закрывающее свойство: сохранить область честных положительных десятичных значений с действующим лимитом и надёжным поведением либо получить явное решение полномочной роли о новой верхней границе; согласовать модель, критерий и адресные клетки. Форму реализации не предписываю.

АРБИТР: повторный FAIL К-14; предмет спора — допустима ли введённая автором граница без решения полномочной роли и каким способом закрыть обязательство. После третьего вызова требуется арбитраж о конечной границе; повтор по доказанному дефекту регулируется 246.

## Проверка К-14 и последствий дельты

`git diff --stat 4b3674576 9d069c7e8` rc0: 6 файлов, +547/−13; изменение модельного runner и таймера обосновывает адресную проверку двусторонности, не новый полный поиск. `timeout 01s true` rc0. В отдельном клоне на обязательной `reference.honest()` реально запущен runner: `01` быстрый rc0 и выполняет ключ; `01` с `sleep 3` rc124, `lane: LEGKIJ_TIMEOUT check:slow (1s)`. Записи `010`, `08`, `09`, 300 нулей перед 1, `999999999` — быстрый rc0; `00`, `-1`, пусто, `1_000`, `1e3`, `0x10`, NBSP перед 1, арабская цифра ١ и завершающий LF — rc1 CONFIG, без запуска. Отсутствующая переменная — rc0, заданная пустая — rc1; в модели `${CI_LEGKIJ_TIMEOUT_SECONDS-120}`, а не `:-`. `+1` — rc1, GNU `timeout +1s true` rc0; новый контракт прямо исключает знак, но ранее говорил положительное целое; это тот же класс сужения, не отдельный блок. В новой явной ASCII-грамматике `_`, экспонента, hex, пробелы и Unicode не принадлежат области; тест не устанавливает их соответствие старому неоднозначному слову «целое».

Своя соседняя мутация: в `reference.honest()` заменён единственный вызов `prefix=(timeout --verbose --kill-after=2s "${limit}s")` на такой же с `"1s"`, при неизменной нормализации и печатаемом `limit`. На `probe.suite` клетка `timeout-decimal-eight-active` дала `RED` причина `TIMEOUT`: rc124, строка `(8s)`, фактически 1.0286с; сосед `timeout` зелён, 1.0233с. То есть клетка различает реальный срок, а не только маркер. Это отдельная проверка от адресных стабов canonical/octal/empty/upper в `reference.LINKS`; привязка стабов к веткам — код architect по Н-39.

## Двери и регресс

`TMPDIR=$PWD/tmp/j PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck nice -n 10 bash scripts/check_sdacha.sh . contracts/267-incr-okno-merge-base.md --run` rc0: `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=6)`. Лист последовательно выполняет отдельно 13 названных в SDACHA команд с проверкой rc, включая --model, --stabs, --catalog, --sintaksis, --before-implementation, context/future-refs, --design и все формы; положенные адресные клетки дельты тоже выполнены. Их stdout лист не предъявляет; не приписываю ему неувиденный вывод.

`nice -n 10 bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh --catalog` rc0: `CELLS 60 STABS 26`. Та же команда с `--repo .` rc1: `CELLS 60 FAILURES 28`, ожидаемая краснота ещё не реализованного production. Точное множество BEFORE_RED подтверждено уже названной дверью --before-implementation внутри сдачи. Предыдущие d7/d8/d9, foreign/ahead, unsafe и timeout/kill включены в модельный контроль и стабы сдачи; необъявленной дельты там не выявлено. Независимый `--oracle` не изменялся.

## Карта классов

К-01: чисто — сдаточный лист rc0, 13 дверей, 17/17, дельта 6.
К-02: чисто — без изменений с вызова 2; R-1224 и PR-граница не изменены.
К-03: чисто — без изменений с вызова 2; d7/d8/d9 сохраняются.
К-04: н/п — без изменений с вызова 2; зоны не изменены.
К-05: чисто — вход: строки 69–73, команды model/stabs/repo и сдачи.
К-06: н/п — без изменений с вызова 2; граница отказа среды не менялась.
К-07: чисто — без изменений с вызова 2; область ускорения cache/PR прежняя.
К-08: чисто — собственная мутация фиксированного таймера и честный сосед, выше; сдача rc0.
К-09: чисто — входы 01/010/08/09/нуль/пусто/знак/Unicode/граница, реальные вызовы выше.
К-10: чисто — собственная мутация печатает 8s, но истекает через 1с; клетка красная.
К-11: н/п — без изменений с вызова 2; oracle не менялся.
К-12: чисто — реальный GNU timeout 01s и 1000000000s, rc0.
К-13: н/п — без изменений с вызова 2; секреты не предмет.
К-14: блок — сужение положительных целых без решения полномочной роли.
К-15: чисто — `--catalog` rc0 60/26, `--repo .` rc1 60/28, сдача rc0.
К-16: чисто — без изменений с вызова 2; риск кеша и PR-граница прежние.
К-17: н/п — без изменений с вызова 2; станционный барьер, не операция продукта 188.

## Остатки и советы

СОВЕТ contracts/267-incr-okno-merge-base.md:41 — default 120 секунд не обоснован холодным живым замером. Контракт честно назначает первый живой прогон; ловец orchestrator/CI. Старые s7 и батареи 083/113 назначены architect после freeze и включены в приёмку; остаток ловят reviewer/adversary. PR-charter игнорирует кеш, отдельное решение по PR/zones — владельцу; ускорение PR не обещано. Советы С-4/С-5 первого вызова покрыты текстом И4 и дословной цитатой R-1224.

## Воспроизведение

Создать в копии судьи `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"`; файл `critic267.py` ниже запускается из корня этого клона с `TMPDIR=$PWD/tmp/j PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -B critic267.py`. Скрипт использует `reference.honest()` и `probe.suite`, не меняет production. Вывод адресной мутации приведён выше.

```python
import os, sys, tempfile, subprocess
from pathlib import Path
root=Path(__file__).resolve().parent
sys.path.insert(0,str(root/'fixtures/workshop_project/incr_merge_base_267'))
import reference, probe
scratch=root/'tmp/j'; scratch.mkdir(parents=True,exist_ok=True)
with tempfile.TemporaryDirectory(dir=scratch) as d:
 p=Path(d); (p/'registry').mkdir(); runner=p/'runner.sh'
 runner.write_text(reference.honest()['scripts/run_ci_lane.sh'])
 (p/'registry/ci-steps.tsv').write_text('legkij\tcheck:nonce\t0\tprintf executed\nlegkij\tcheck:slow\t0\tsleep 3\n')
 for value in [None,'','1','01','010','08','09','0'*300+'1','999999999','1000000000','00','-1','+1','1_000','1e3','0x10','\u00a01','١','1\n']:
  env=dict(os.environ); env.pop('CI_LEGKIJ_TIMEOUT_SECONDS',None)
  if value is not None: env['CI_LEGKIJ_TIMEOUT_SECONDS']=value
  r=subprocess.run(['bash',str(runner),'check:nonce'],cwd=p,env=env,text=True,capture_output=True,timeout=8)
  print('VALUE',repr(value),'RC',r.returncode,'EXEC','executed' in r.stdout,'STDERR',repr(r.stderr),flush=True)
 env=dict(os.environ,CI_LEGKIJ_TIMEOUT_SECONDS='01')
 r=subprocess.run(['bash',str(runner),'check:slow'],cwd=p,env=env,text=True,capture_output=True,timeout=8)
 print('SLOW 01 RC',r.returncode,'STDERR',repr(r.stderr),flush=True)
archive=subprocess.check_output(['git','-C',str(root),'archive',reference.BASE,'scripts','fixtures/charter_fast_113/korpus_113.sh','registry/owner-overrides.tsv'])
files=reference.honest(); key='scripts/run_ci_lane.sh'
old='prefix=(timeout --verbose --kill-after=2s "${limit}s")'; assert files[key].count(old)==1
files[key]=files[key].replace(old,'prefix=(timeout --verbose --kill-after=2s "1s")')
print('MUTATION normalized-message-but-fixed-timer',flush=True)
print('RESULT',probe.suite(archive,files,('timeout-decimal-eight-active','timeout'),scratch),flush=True)
```

## След модели

`bash scripts/models_actual.sh --tsv --bind --session Crit267c`, rc0:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit267c	9d069c7e87e4098531ce07b9f0475765c3b6b188
critic	openai-codex/gpt-6.1-terra	allowed	Crit267c	9d069c7e87e4098531ce07b9f0475765c3b6b188
```
