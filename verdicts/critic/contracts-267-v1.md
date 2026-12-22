accept
OBJECT=1a06b622103c497349fcd5f2d023f53df6568331
СУД: repo=dev-harness; предмет=267; фаза=контракт v1; роль=critic; вызов=4; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit267d; SHA=1a06b622103c497349fcd5f2d023f53df6568331; предыдущий=Crit267c

## Решение и предел

К-14 Crit267c закрыт: ранее отсутствовавшее право на сужение теперь предъявлено в задании дословным словом владельца R-1257/V-0733, а контракт ссылается на него (строки 43 и 45). Arb267a правомерно не выдавал это разрешение вместо владельца. Frontier, И5 (строка 57) и приёмка (строка 73) одинаково задают unsigned ASCII `^0*[1-9][0-9]*$`, значение 1…999999999 после строкового удаления ведущих нулей без отдельного ограничения длины исходной записи. Отсутствие переменной — 120, пустая, +1 и 1000000000 — CONFIG до ключа. Граница явно обозначена как выбор интерфейса, не как предел Bash/GNU. Для v1 собственная строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в контракте не требуется. Сохранён остаток о PR/218 (строка 94); вопрос PR не входит в предмет.

Это узкий суд исполнения Arb267a по §246, а не новый полный поиск. Пять прежних блоков и прежние неизменённые поверхности повторно не открываются. Изменения модели и клеток рассмотрены только в пределах адресной двусторонности К-14 и зависимого регресса. `git grep -n -E 'ОТВЕТ-ВЛАДЕЛЬЦА|R-__|9 значащих цифр' -- contracts/267-incr-okno-merge-base.md fixtures/workshop_project/incr_merge_base_267/SDACHA.md` rc1, совпадений нет. `R-1257` есть в контракте и сдаче.

## Проверки

`git switch wip/267/critic` и `bash scripts/pre_judge.sh setup --repo "$PWD" --object 1a06b622103c497349fcd5f2d023f53df6568331 --subject 267 --role critic` rc0; HEAD соответствует OBJECT. Создан одноразовый клон `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"`, rc0. Батарея выполнена последовательно в нём с `nice -n 10`, `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1` и `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Для Python-файла использован корректный интерпретатор `python3 -B`, не ошибочная запись `bash .../verify.py` из задания; verify.py пишет evidence только в одноразовый клон.

- `nice -n 10 python3 -B fixtures/workshop_project/incr_merge_base_267/verify.py battery` rc0, `COMMANDS 7 FAILURES 0`: model rc0, 62 клетки, 0 красных; stabs rc0, `STABS 28 ZHIVYH 0`; catalog/sintaksis/context/design rc0; repo rc1, 62 клетки и ровно 29 красных, независимый census совпал с BEFORE_RED. Это ожидаемый production до реализации, не зелёная готовность production. Батарея включает активные 01/08/09/010, kill-after, естественный 137 и selftest.
- Адресная модель: padded-maximum — rc0, stdout содержит `executed`, поздний ключ выполнен; beyond-signed64 — rc1, `lane: LEGKIJ_TIMEOUT_CONFIG check:nonce`, первый и поздний ключи не выполнены. Честный контроль из полной батареи зелён.
- `nice -n 10 bash scripts/check_sdacha.sh . contracts/267-incr-okno-merge-base.md --run` rc0: `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=7)`.
- `nice -n 10 bash scripts/pre_critic.sh --repo . contracts/267-incr-okno-merge-base.md` rc0: `КРИТИК: дверь зелёная`. Оба запуска в клоне с теми же переменными, дополнительно SDACHA_TIMEOUT_SEK=1200 и SDACHA_BUDZHET_SEK=1800; дверь не проверяет живой ODIN-KLASS без `--sostojanie`.

### Адресные мутации и собственный запуск

В одноразовом клоне `nice -n 10 python3 -B address267.py`, rc0; программа и воспроизведение ниже. Сырые строки стаба и соседей (наблюдаемые времена приведены как получены):

```text
MUTANT raw-length-timeout EXPECTED timeout-config-padded-maximum timeout-config-maximum LANE
RED timeout-config-padded-maximum {"reasons": ["LANE", "LANE"], "observation": {"rc": 1, "stdout": "", "stderr": "+ touch started; printf executed\nlane: LEGKIJ_TIMEOUT_CONFIG check:nonce\n", "seconds": 0.011983977165073156}}
GREEN timeout-config-maximum {"reasons": [], "observation": {"rc": 0, "stdout": "executedзамер: check:nonce 0\nзамер: later 0\n", "stderr": "+ touch started; printf executed\n+ touch later\n", "seconds": 0.025097508914768696}}
RESULT {'timeout-config-padded-maximum': ['LANE', 'LANE'], 'timeout-config-maximum': []}
MUTANT unbounded-timeout-19 EXPECTED timeout-config-beyond-signed64 timeout-config-padded-maximum CONFIG
RED timeout-config-beyond-signed64 {"reasons": ["CONFIG"], "observation": {"rc": 0, "stdout": "executedзамер: check:nonce 0\nзамер: later 0\n", "stderr": "+ touch started; printf executed\n+ touch later\n", "seconds": 0.02382987504824996}}
GREEN timeout-config-padded-maximum {"reasons": [], "observation": {"rc": 0, "stdout": "executedзамер: check:nonce 0\nзамер: later 0\n", "stderr": "+ touch started; printf executed\n+ touch later\n", "seconds": 0.022961118957027793}}
RESULT {'timeout-config-beyond-signed64': ['CONFIG'], 'timeout-config-padded-maximum': []}
```

Свой прямой вызов honest runner: unset → rc0, started/later True; empty, +1, 1000000000 и 9223372036854775808 → rc1, started/later False, именованный CONFIG; 300 нулей + 999999999 → rc0, started/later True. Текст команды отображается в stderr до проверки, но маркеры существования показывают, что ключ реально не исполнялся. Отсутствующее значение задано в модели как `${CI_LEGKIJ_TIMEOUT_SECONDS-120}`; запуск быстрого ключа не измеряет 120-секундное истечение.

Для воспроизведения сохранить следующий текст как `address267.py` внутри одноразового клона; `TMPDIR=$PWD/tmp/j PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -B address267.py`:

```python
import os, sys, tempfile, subprocess
from pathlib import Path
root=Path.cwd(); sys.path.insert(0,str(root/'fixtures/workshop_project/incr_merge_base_267'))
import reference, probe
scratch=root/'tmp/j'; scratch.mkdir(parents=True,exist_ok=True)
archive=subprocess.check_output(['git','-C',str(root),'archive',reference.BASE,'scripts','fixtures/charter_fast_113/korpus_113.sh','registry/owner-overrides.tsv'])
for mutant in ('raw-length-timeout','unbounded-timeout-19'):
 red,green,reason=reference.LINKS[mutant]
 print('MUTANT',mutant,'EXPECTED',red,green,reason,flush=True)
 result=probe.suite(archive,reference.mutant(mutant),(red,green),scratch)
 print('RESULT',result,flush=True)
 if reason not in result[red] or result[green]: raise SystemExit(1)
with tempfile.TemporaryDirectory(dir=scratch) as d:
 p=Path(d); (p/'registry').mkdir(); runner=p/'runner.sh'; runner.write_text(reference.honest()['scripts/run_ci_lane.sh'])
 (p/'registry/ci-steps.tsv').write_text('legkij\tcheck:nonce\t0\ttouch started; printf executed\nstep\tlater\t0\ttouch later\n')
 for value in (None,'','+1','1000000000','0'*300+'999999999','9223372036854775808'):
  for f in ('started','later'): (p/f).unlink(missing_ok=True)
  env=dict(os.environ); env.pop('CI_LEGKIJ_TIMEOUT_SECONDS',None)
  if value is not None: env['CI_LEGKIJ_TIMEOUT_SECONDS']=value
  r=subprocess.run(['bash',str(runner),'check:nonce','later'],cwd=p,env=env,text=True,capture_output=True,timeout=8)
  print('VALUE',repr(value),'RC',r.returncode,'STARTED',(p/'started').exists(),'LATER',(p/'later').exists(),'STDOUT',repr(r.stdout),'STDERR',repr(r.stderr),flush=True)
  expected=0 if value is None or value.startswith('000') else 1
  if r.returncode != expected or (p/'started').exists() != (expected==0) or (p/'later').exists() != (expected==0) or (expected==1 and 'lane: LEGKIJ_TIMEOUT_CONFIG check:nonce' not in r.stderr): raise SystemExit(1)
```

## Карта классов

К-01: чисто — сдаточный лист и pre_critic rc0.
К-02: чисто — вход R-1257 и Arb267a, контракт:43–45,57,73.
К-03: чисто — без изменений с вызова 3.
К-04: чисто — без изменений с вызова 3.
К-05: чисто — команды model/stabs/repo/sdacha, строки 73–77 контракта.
К-06: чисто — без изменений с вызова 3.
К-07: чисто — модель rc0 62/62.
К-08: чисто — адресные мутации и честные соседи выше.
К-09: чисто — область и соседи выше, catalog rc0.
К-10: чисто — наблюдены rc, исполнение первого и позднего ключей, именованный CONFIG.
К-11: чисто — без изменений с вызова 3.
К-12: чисто — без изменений с вызова 3.
К-13: чисто — без изменений с вызова 3.
К-14: чисто — слово владельца и двусторонние адресные входы выше.
К-15: чисто — battery rc0, 62 клетки, 28 стабов, 29 production-красных; сдача 13/17/7.
К-16: чисто — рискованные cache-границы без изменений; PR и холодный budget остаются названными остатками.
К-17: чисто — без изменений с вызова 3.

## Остатки

СОВЕТ fixtures/workshop_project/incr_merge_base_267/SDACHA.md:99 — историческое наблюдение Architect267e заканчивается «ОТКРЫТО — подлинный ответ владельца», хотя выше в том же листе уже указано R-1257. Уточнить историчность статуса по усмотрению автора; это не сужает контракт и не отменяет предъявленного слова владельца. Холодный per-key бюджет 120 не измерен, ловец CI/orchestrator на живом запуске; PR-задержка и отдельное решение по 218 остаются за обозначенным владельцем/ловцом. Старые батареи 083/113/087 проверяются после реализации назначенными ролями.

## Независимость

Назначение `config/agent_models.json`: critic → apex-sol → gpt-terra. Автор Architect267e по `bash scripts/models_actual.sh --tsv --bind --session Architect267e`, rc0, обе строки `architect openai-codex/gpt-6.1-sol allowed Architect267e -`; дефис не подтверждает OBJECT авторским следом. Идентичность автора и OBJECT предъявлены заданием; собственной работы судья не судит.

Полный вывод `bash scripts/models_actual.sh --tsv --bind --session Crit267d`, rc0:

```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit267d	1a06b622103c497349fcd5f2d023f53df6568331
critic	openai-codex/gpt-6.1-terra	allowed	Crit267d	1a06b622103c497349fcd5f2d023f53df6568331
```
