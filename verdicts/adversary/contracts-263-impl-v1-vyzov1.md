FAIL
OBJECT=a3108cf7dbf86f3dcc9dfff707277d46250b3a66
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=263; фаза=реализация v1; роль=adversary; вызов=1; сессия=Adv263a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=a3108cf7dbf86f3dcc9dfff707277d46250b3a66; предыдущий=нет; исключение=нет.

## БЛОКИРУЕТ К-09: состояние одной пары переносится на другую
ОБЯЗАТЕЛЬСТВО: И1–И3 frozen/contracts/263/1: ключ — предмет/фаза/вызов, для равных первых строк прежний М1 без дополнительной проверки пути; новый контроль пути только для неравной пары данного ключа.
СОСТОЯНИЕ: два разных вызова одной фазы. Вызов 1 — два разных accept-блоба одного автора и OBJECT, строгое потомство, разные пути, оба существуют: для равных первых строк это допустимо по старой М1. Вызов 2 — обычная редакция FAIL→accept по тому же пути. Текущий вызов 3 ссылается на вызов 1. Настоящие коммиты и обе публичные двери. Честный сосед отличается только отсутствием вызова 2.
НАБЛЮДЕНИЕ: при наличии допустимого вызова 2 обе двери дают rc1 «неоднозначный вызов 1»; без него обе rc0. Причина в `scripts/lib_karta_sdachi.sh`: `razl_pervykh=0` инициализируется до цикла по вызовам, устанавливается в 1 при отличии строк, но не сбрасывается на следующей итерации. Поэтому к равной паре последующего номера применяется новая проверка непрерывности. Закрывающее свойство: решение о необходимости проверки путей вычисляется независимо для каждой пары; сохраняется старая семантика равных строк.

## БЛОКИРУЕТ К-10: потеря исторических блобов из пути с LF
ОБЯЗАТЕЛЬСТВО: И1 и И3 — достижимая история, буквальные пути, защита от разного %an и строгая пара; И5 — инвариантность к именам. Отдельно обещано отсутствие ослабления долга М2. Имя с LF — допустимый git-путь и явно задано для атаки.
СОСТОЯНИЕ: настоящая история: `verdicts/critic/contracts-777-v1-bad\nname.md`, FAIL автора critic-a заменён на accept автора critic-b, тот же OBJECT и путь, затем честный текущий вердикт с прямой картой; дельта пуста. Контроль с ASCII-именем при прочих равных; другой контроль — одна identity и ссылка на вызов 1.
НАБЛЮДЕНИЕ: ASCII даёт `check_sdacha` rc1 «последний FAIL: неоднозначный вызов 1», а LF — rc0 «лист зелёный»: подмена судьи и существовавший FAIL исчезли из истории. При одной identity и ссылке ASCII даёт rc0, а LF — rc1 «отсутствует вызов 1». Обе двери затронуты при ссылке. `git rev-list --objects` выдаёт путь до LF без расширения; разбор `[[ "$f" == *.md ]]` выбрасывает оба блоба. Требуется учитывать блобы по безопасному представлению имён и не терять достижимую историю; это свойство не предписывает конкретный алгоритм.

## Воспроизведение
Команды ниже выполняются в копии OBJECT; временные репозитории создаются внутри TMPDIR. Скрипты используют существующий конструктор фикстур и настоящие публичные двери из OBJECT; содержание сценариев приведено полностью ниже. 

```text
TMPDIR="$PWD/tmp/j" nice -n 10 python3 tmp/attack263b.py
honest-ascii karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
honest-ascii sdacha rc 0 stdout 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr ''
honest-newline karta rc 1 stdout '' stderr 'ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: отсутствует вызов 1 (К-01)\n'
honest-newline sdacha rc 1 stdout '' stderr 'ОТКАЗ: предыдущий вердикт: отсутствует вызов 1 (К-01)\n'
hostile-ascii karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
hostile-ascii sdacha rc 1 stdout '' stderr 'ОТКАЗ: последний FAIL: неоднозначный вызов 1\n'
hostile-newline karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
hostile-newline sdacha rc 0 stdout 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr ''

TMPDIR="$PWD/tmp/j" nice -n 10 python3 tmp/attack263c.py
changed-and-equal karta rc 1 stdout '' stderr 'ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n'
changed-and-equal sdacha rc 1 stdout '' stderr 'ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n'
equal-only karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
equal-only sdacha rc 0 stdout 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr ''
```

## Граница и остатки
Подделка Git identity/истории — за границей контракта, ловцы изоляция/origin/review. Содержательная ложность судебного решения — ловцы critic/adversary/reviewer. Нераспознаваемый Git rename и >2 редакций — fail-closed, ловцы оператор/reviewer. Иные причины блокировки 274 и done/consumers — ловец orchestrator. sourceCanon не объявлен, архитектурная модель 188 не объявлена. Проверка не утверждает безопасность непрогнанных вариантов.

## Модельный след
`bash scripts/models_actual.sh --tsv --bind --session Adv263a`, rc0:
```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adv263a	a3108cf7dbf86f3dcc9dfff707277d46250b3a66
adversary	openai-codex/gpt-6.1-terra	allowed	Adv263a	a3108cf7dbf86f3dcc9dfff707277d46250b3a66
```

### attack263b.py
```python
import sys,pathlib,tempfile
root=pathlib.Path.cwd();sys.path.insert(0,str(root/'fixtures/workshop_project/dver_181_m1_263'));import probe as p
for label,suffix,second,ref in [('honest-ascii','plain','critic-a',True),('honest-newline','bad\nname','critic-a',True),('hostile-ascii','plain','critic-b',False),('hostile-newline','bad\nname','critic-b',False)]:
 with tempfile.TemporaryDirectory(dir=root/'tmp/j') as d:
  w=pathlib.Path(d);p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>');old='verdicts/critic/contracts-777-v1-'+suffix+'.md';p.put(w,old,p.verdict(obj));p.commit(w,'FAIL','critic-a <a@local>');p.put(w,old,p.verdict(obj,first='accept',block=0));p.commit(w,'accept',second+' <b@local>');curpath='verdicts/critic/contracts-777-v1-current.md';cur=p.verdict(obj,first='accept',block=0,call=2,note='current');cur=cur.replace('К-01: чисто — вход: current','К-01: без изменений с вызова 1') if ref else cur;p.put(w,curpath,cur);p.put(w,'sdacha.md',p.sheet(curpath,()));p.commit(w,'current','architect <a@local>')
  for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(w),curpath]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(w),'contracts/777-work.md','--run'])]:
   x=p.run(cmd,cwd=w);print(label,door,'rc',x.returncode,'stdout',repr(x.stdout.decode()),'stderr',repr(x.stderr.decode()),flush=True)
```

### attack263c.py
```python
import sys,pathlib,tempfile
root=pathlib.Path.cwd();sys.path.insert(0,str(root/'fixtures/workshop_project/dver_181_m1_263'));import probe as p
for variant in ['changed-and-equal','equal-only']:
 with tempfile.TemporaryDirectory(dir=root/'tmp/j') as d:
  w=pathlib.Path(d);p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>')
  a='verdicts/critic/contracts-777-v1-equal-old.md';b='verdicts/critic/contracts-777-v1-equal-new.md';c='verdicts/critic/contracts-777-v1-changed.md'
  p.put(w,a,p.verdict(obj,first='accept',block=0,call=1,note='first'));p.commit(w,'equal-old');p.put(w,b,p.verdict(obj,first='accept',block=0,call=1,note='second'));p.commit(w,'equal-new')
  if variant=='changed-and-equal':
   p.put(w,c,p.verdict(obj,first='FAIL',block=0,call=2));p.commit(w,'changed-old');p.put(w,c,p.verdict(obj,first='accept',block=0,call=2));p.commit(w,'changed-new')
  path='verdicts/critic/contracts-777-v1-current.md';cur=p.verdict(obj,first='accept',block=0,call=3,note='current').replace('К-01: чисто — вход: current','К-01: без изменений с вызова 1');p.put(w,path,cur);p.put(w,'sdacha.md',p.sheet(path,()));p.commit(w,'current','architect <a@local>')
  for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(w),path]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(w),'contracts/777-work.md','--run'])]:
   x=p.run(cmd,cwd=w);print(variant,door,'rc',x.returncode,'stdout',repr(x.stdout.decode()),'stderr',repr(x.stderr.decode()),flush=True)
```

## Мутация порога
`git clone --local --no-hardlinks` в tmp/mut; заменено только `--find-renames=50%` на `--find-renames=99%`. `TMPDIR="$PWD/tmp/j" nice -n 10 bash fixtures/workshop_project/dver_181_m1_263/red_dver_181_m1_263.sh --repo tmp/mut` rc1: `RED rename-karta`, `RED rename-sdacha`, `GREEN same-karta`, `GREEN same-sdacha`, `GREEN legacy-ci-181 KLETKI 56 KRASNYH 0`, `CELLS 43 FAILURES 2`. Пороговая мутация поймана, не зелёная обманка.

## Отказ инструмента
`TMPDIR="$PWD/tmp/j" nice -n 10 python3 tmp/attack263d.py` rc0 (скрипт сценария):
```text
honest karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
honest sdacha rc 0 stdout 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr ''
diff-127 karta rc 1 stdout '' stderr 'forced-diff-failure\nОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n'
diff-127 sdacha rc 1 stdout '' stderr 'forced-diff-failure\nОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n'
```
Отказ rename diff не трактуется успехом. Сценарий:
```python
import sys,pathlib,tempfile,subprocess,os
root=pathlib.Path.cwd();sys.path.insert(0,str(root/'fixtures/workshop_project/dver_181_m1_263'));import probe as p
with tempfile.TemporaryDirectory(dir=root/'tmp/j') as d:
 w=pathlib.Path(d);p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>');old='verdicts/critic/contracts-777-v1-old.md';new='verdicts/critic/contracts-777-v1-new.md';p.put(w,old,p.verdict(obj));p.commit(w,'FAIL');(w/old).unlink();p.put(w,new,p.verdict(obj,first='accept',block=0));p.commit(w,'rename');cur='verdicts/critic/contracts-777-v1-current.md';p.put(w,cur,p.verdict(obj,first='accept',block=0,call=2).replace('К-01: чисто — вход: judgment','К-01: без изменений с вызова 1'));p.put(w,'sdacha.md',p.sheet(cur,()));p.commit(w,'current','architect <a@local>')
 bindir=w/'bin';bindir.mkdir(); wrapper=bindir/'git';wrapper.write_text('#!/bin/bash\nfor a in "$@"; do if [ "$a" = diff ]; then echo forced-diff-failure >&2; exit 127; fi; done\nexec /usr/bin/git "$@"\n');wrapper.chmod(0o755)
 for mode in ['honest','diff-127']:
  env=p.environment();env['PATH']=(str(bindir)+':'+env['PATH']) if mode=='diff-127' else env['PATH']
  for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(w),cur]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(w),'contracts/777-work.md','--run'])]:
   x=subprocess.run(cmd,cwd=w,env=env,capture_output=True,text=True);print(mode,door,'rc',x.returncode,'stdout',repr(x.stdout),'stderr',repr(x.stderr),flush=True)
```

## Охват
ЗОНА implementer: `git diff --stat 2a3a27cc8 a3108cf7d` → `scripts/lib_karta_sdachi.sh | 59 ++++++++++++++++++++++++++++++++++++++++++++-`, `1 file changed, 58 insertions(+), 1 deletion(-)`; весь diff в зоне implementer. CI-проводка не судилась. Самостоятельно построенные имена: ASCII, кириллица и LF; кириллица с разными судьями обеими дверями rc1 неоднозначности. Отказ `git diff` rc127 проверен выше. Отдельные построения NUL-подобного имени, симлинка и порога по обе стороны 50% — NOT_RUN; наличие 14 стаба или зелёной семьи не подменяет эти отдельные пробы.

## Сырые контрольные прогоны
Все вызовы по одному, `nice -n 10`, TMPDIR внутри копии, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck; все перечисленные rc0. Ниже полный объединённый stdout/stderr каждого.

### B --repo .; rc0
```text
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN same-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN rename-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN rename-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN single-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN single-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN judge-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN judge-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN object-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN object-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN missing-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN missing-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN duplicate-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN duplicate-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN fork-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN fork-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN same-commit-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN same-commit-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN empty-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN empty-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN cr-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN cr-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN unknown-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN unknown-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN copy-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN copy-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN email-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN email-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN equal-fail-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN equal-fail-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
GREEN equal-cr-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN equal-cr-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN phase-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN phase-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
GREEN merged-copy-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN merged-copy-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN three-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN three-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN later-fail-empty-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n"]}
GREEN later-fail-closed-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
GREEN prior-fail-empty-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: блок К-04 предыдущего вердикта не закрыт в «## Дельта»\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: блок К-04 предыдущего вердикта не закрыт в «## Дельта»\n"]}
GREEN prior-fail-closed-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
181 review-sankcija GREEN  RAW_RC 0 
181 review-numeric GREEN  RAW_RC 0 
181 review-fraction GREEN  RAW_RC 0 
181 review-conflict GREEN  RAW_RC 1 
181 review-zero GREEN  RAW_RC 1 
181 review-leading-zero GREEN  RAW_RC 1 
181 review-missing GREEN  RAW_RC 1 
181 review-duplicate GREEN  RAW_RC 1 
181 review-plain GREEN  RAW_RC 0 
181 review-late-fail GREEN  RAW_RC 1 
181 adversary-sankcija GREEN  RAW_RC 0 
181 adversary-numeric GREEN  RAW_RC 0 
181 adversary-fraction GREEN  RAW_RC 0 
181 adversary-conflict GREEN  RAW_RC 1 
181 adversary-zero GREEN  RAW_RC 1 
181 adversary-leading-zero GREEN  RAW_RC 1 
181 adversary-missing GREEN  RAW_RC 1 
181 adversary-duplicate GREEN  RAW_RC 1 
181 adversary-plain GREEN  RAW_RC 0 
181 adversary-late-fail GREEN  RAW_RC 1 
map-single GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-linear-sdacha GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-linear-karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
map-other-judge GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-first GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-object GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-parallel GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-phase GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-identical-blob GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-no-object GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-email-same-name GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-late-fail-empty-delta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
map-late-fail-early-delta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
map-first-crlf-lf-karta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-first-lf-crlf-sdacha GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
map-first-crlf-equal-karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
map-merged-copy GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-same-commit-karta-ab GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-karta-ba GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-sdacha-ab GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-sdacha-ba GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
consumer-foreign-suffix GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-foreign-exact GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-own-priority GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-own-probed GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-other-role GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-empty-suffix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-invalid-suffix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-extended-name GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-exact-suffixed-zone GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-wrong-path GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-before-freeze GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-after-done GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-no-change GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-literal-metachar GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-suffixed-zone-prefix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
GREEN legacy-ci-181 KLETKI 56 KRASNYH 0
CELLS 43 FAILURES 0
```

### B --model; rc0
```text
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN same-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN rename-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN rename-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN single-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN single-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN judge-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN judge-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN object-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN object-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN missing-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN missing-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN duplicate-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN duplicate-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN fork-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN fork-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN same-commit-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN same-commit-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN empty-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN empty-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN cr-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN cr-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN unknown-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN unknown-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN copy-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN copy-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN email-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN email-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN equal-fail-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN equal-fail-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
GREEN equal-cr-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN equal-cr-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN phase-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN phase-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
GREEN merged-copy-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN merged-copy-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN three-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN three-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN later-fail-empty-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n"]}
GREEN later-fail-closed-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
GREEN prior-fail-empty-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: блок К-04 предыдущего вердикта не закрыт в «## Дельта»\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: блок К-04 предыдущего вердикта не закрыт в «## Дельта»\n"]}
GREEN prior-fail-closed-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
181 review-sankcija GREEN  RAW_RC 0 
181 review-numeric GREEN  RAW_RC 0 
181 review-fraction GREEN  RAW_RC 0 
181 review-conflict GREEN  RAW_RC 1 
181 review-zero GREEN  RAW_RC 1 
181 review-leading-zero GREEN  RAW_RC 1 
181 review-missing GREEN  RAW_RC 1 
181 review-duplicate GREEN  RAW_RC 1 
181 review-plain GREEN  RAW_RC 0 
181 review-late-fail GREEN  RAW_RC 1 
181 adversary-sankcija GREEN  RAW_RC 0 
181 adversary-numeric GREEN  RAW_RC 0 
181 adversary-fraction GREEN  RAW_RC 0 
181 adversary-conflict GREEN  RAW_RC 1 
181 adversary-zero GREEN  RAW_RC 1 
181 adversary-leading-zero GREEN  RAW_RC 1 
181 adversary-missing GREEN  RAW_RC 1 
181 adversary-duplicate GREEN  RAW_RC 1 
181 adversary-plain GREEN  RAW_RC 0 
181 adversary-late-fail GREEN  RAW_RC 1 
map-single GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-linear-sdacha GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-linear-karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
map-other-judge GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-first GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-object GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-parallel GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-phase GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-identical-blob GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-no-object GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-email-same-name GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-late-fail-empty-delta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
map-late-fail-early-delta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
map-first-crlf-lf-karta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-first-lf-crlf-sdacha GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
map-first-crlf-equal-karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
map-merged-copy GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-same-commit-karta-ab GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-karta-ba GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-sdacha-ab GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-sdacha-ba GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
consumer-foreign-suffix GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-foreign-exact GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-own-priority GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-own-probed GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-other-role GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-empty-suffix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-invalid-suffix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-extended-name GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-exact-suffixed-zone GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-wrong-path GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-before-freeze GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-after-done GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-no-change GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-literal-metachar GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-suffixed-zone-prefix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
GREEN legacy-ci-181 KLETKI 56 KRASNYH 0
CELLS 43 FAILURES 0
```

### B --stabs; rc0
```text
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN same-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN rename-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN rename-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN single-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN single-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN judge-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN judge-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN object-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN object-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN missing-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN missing-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN duplicate-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN duplicate-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN fork-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN fork-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN same-commit-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN same-commit-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN empty-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN empty-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN cr-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN cr-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN unknown-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN unknown-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN copy-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN copy-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN email-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN email-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN equal-fail-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN equal-fail-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
GREEN equal-cr-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN equal-cr-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN phase-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN phase-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
GREEN merged-copy-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN merged-copy-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN three-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN three-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n"]}
GREEN later-fail-empty-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n"]}
GREEN later-fail-closed-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
GREEN prior-fail-empty-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: блок К-04 предыдущего вердикта не закрыт в «## Дельта»\n", "unchanged": true, "expected": [1, "", "ОТКАЗ: блок К-04 предыдущего вердикта не закрыт в «## Дельта»\n"]}
GREEN prior-fail-closed-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n", ""]}
181 review-sankcija GREEN  RAW_RC 0 
181 review-numeric GREEN  RAW_RC 0 
181 review-fraction GREEN  RAW_RC 0 
181 review-conflict GREEN  RAW_RC 1 
181 review-zero GREEN  RAW_RC 1 
181 review-leading-zero GREEN  RAW_RC 1 
181 review-missing GREEN  RAW_RC 1 
181 review-duplicate GREEN  RAW_RC 1 
181 review-plain GREEN  RAW_RC 0 
181 review-late-fail GREEN  RAW_RC 1 
181 adversary-sankcija GREEN  RAW_RC 0 
181 adversary-numeric GREEN  RAW_RC 0 
181 adversary-fraction GREEN  RAW_RC 0 
181 adversary-conflict GREEN  RAW_RC 1 
181 adversary-zero GREEN  RAW_RC 1 
181 adversary-leading-zero GREEN  RAW_RC 1 
181 adversary-missing GREEN  RAW_RC 1 
181 adversary-duplicate GREEN  RAW_RC 1 
181 adversary-plain GREEN  RAW_RC 0 
181 adversary-late-fail GREEN  RAW_RC 1 
map-single GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-linear-sdacha GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-linear-karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
map-other-judge GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-first GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-object GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-parallel GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-phase GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-identical-blob GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-no-object GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-email-same-name GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-late-fail-empty-delta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
map-late-fail-early-delta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
map-first-crlf-lf-karta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-first-lf-crlf-sdacha GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
map-first-crlf-equal-karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
map-merged-copy GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-same-commit-karta-ab GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-karta-ba GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-sdacha-ab GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-sdacha-ba GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
consumer-foreign-suffix GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-foreign-exact GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-own-priority GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-own-probed GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-other-role GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-empty-suffix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-invalid-suffix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-extended-name GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-exact-suffixed-zone GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-wrong-path GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-before-freeze GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-after-done GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-no-change GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-literal-metachar GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-suffixed-zone-prefix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
GREEN legacy-ci-181 KLETKI 56 KRASNYH 0
RED same-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN single-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
STAB old-refusal CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED judge-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
STAB any-author CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED object-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
STAB any-object CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED missing-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
STAB missing-object CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED duplicate-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
STAB duplicate-object CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED fork-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
STAB any-ancestry CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED same-commit-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
STAB nonstrict CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED empty-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
STAB any-first CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED cr-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
STAB normalize-cr CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED copy-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [1, "", "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n"]}
GREEN rename-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
STAB any-file CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED rename-karta {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 1\n", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
GREEN same-karta {"rc": 0, "stdout": "КАРТА: 17/17 зелёный\n", "stderr": "", "unchanged": true, "expected": [0, "КАРТА: 17/17 зелёный\n", ""]}
STAB no-rename CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED same-sdacha {"rc": 1, "stdout": "", "stderr": "ОТКАЗ: блок К-02 предыдущего вердикта не закрыт в «## Дельта»\n", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
GREEN single-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
STAB keep-old CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED later-fail-empty-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [1, "", "ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n"]}
GREEN same-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
STAB ignore-last-fail CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED prior-fail-empty-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [1, "", "ОТКАЗ: блок К-04 предыдущего вердикта не закрыт в «## Дельта»\n"]}
GREEN same-sdacha {"rc": 0, "stdout": "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", "stderr": "", "unchanged": true, "expected": [0, "СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n", ""]}
STAB erase-earlier-call CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STABS 14 ZHIVYH 0
```

### B --catalog; rc0
```text
CELLS 43 STABS 14
same-karta
same-sdacha
rename-karta
rename-sdacha
single-karta
single-sdacha
judge-karta
judge-sdacha
object-karta
object-sdacha
missing-karta
missing-sdacha
duplicate-karta
duplicate-sdacha
fork-karta
fork-sdacha
same-commit-karta
same-commit-sdacha
empty-karta
empty-sdacha
cr-karta
cr-sdacha
unknown-karta
unknown-sdacha
copy-karta
copy-sdacha
email-karta
email-sdacha
equal-fail-karta
equal-fail-sdacha
equal-cr-karta
equal-cr-sdacha
phase-karta
phase-sdacha
merged-copy-karta
merged-copy-sdacha
three-karta
three-sdacha
later-fail-empty-sdacha
later-fail-closed-sdacha
prior-fail-empty-sdacha
prior-fail-closed-sdacha
legacy-ci-181
```

### B --sintaksis; rc0
```text
SYNTAX
```

### bash fixtures/workshop_project/dver_181_m1_263/check_context.sh; rc0
```text
FROZEN_SOURCES 150 INTERSECTIONS 366
LIVE_GIT_SHOW frozen/contracts/181/1^{commit}:contracts/181-remont-dverej-sdachi-done.md ba92e6ed0ee63f2a7483bdb6c74168305a31fbd7
ЗОНА architect: contracts/181-remont-dverej-sdachi-done.md fixtures/workshop_project/remont_dverej_181/
ЗОНА implementer: scripts/lib_karta_sdachi.sh scripts/done_contract.sh scripts/check_consumers.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
LIVE_GIT_SHOW frozen/contracts/193/3^{commit}:contracts/193-svyazka-sdatochnyj-list.md f059ac84873eec9580359912978fa5792b349994
ЗОНА implementer: scripts/check_sdacha.sh scripts/check_verdict_karta.sh scripts/lib_karta_sdachi.sh scripts/pre_critic.sh scripts/freeze_contract.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
LIVE_GIT_SHOW frozen/contracts/204/1^{commit}:contracts/204-karta-vyzova-po-faze.md fd294feda1b08c36d08f90dd3b2d50e3f083d445
ЗОНА implementer: scripts/lib_karta_sdachi.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
LIVE_GIT_SHOW frozen/contracts/232/1^{commit}:contracts/232-gramm-karta-krome.md 27bdfae85bbac91feb8beebd8e1ab967a3c28c02
ЗОНА implementer: scripts/lib_karta_sdachi.sh scripts/check_verdict_karta.sh scripts/pre_judge.sh scripts/karta_registry.py registry/karta-exceptions.json registry/karta-exceptions.schema.json
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
LIVE_GIT_SHOW frozen/contracts/239/1^{commit}:contracts/239-kesh-karty-sudit.md de3359ba620caab751c9cf0c7e917d086b642e64
ЗОНА implementer: scripts/zamok_predmeta.sh scripts/lib_klass_nahodki.py scripts/lib_karta_sdachi.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
LIVE_GIT_SHOW frozen/contracts/249/1^{commit}:contracts/249-karta-nedekodiruemyj-blob.md 3945e312cb311bbb4064ad492aa8ea5e8c8ab9b9
ЗОНА implementer: scripts/lib_karta_sdachi.sh scripts/karta_registry.py
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
```

### bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --repo .; rc0
```text
181 review-sankcija GREEN  RAW_RC 0 
181 review-numeric GREEN  RAW_RC 0 
181 review-fraction GREEN  RAW_RC 0 
181 review-conflict GREEN  RAW_RC 1 
181 review-zero GREEN  RAW_RC 1 
181 review-leading-zero GREEN  RAW_RC 1 
181 review-missing GREEN  RAW_RC 1 
181 review-duplicate GREEN  RAW_RC 1 
181 review-plain GREEN  RAW_RC 0 
181 review-late-fail GREEN  RAW_RC 1 
181 adversary-sankcija GREEN  RAW_RC 0 
181 adversary-numeric GREEN  RAW_RC 0 
181 adversary-fraction GREEN  RAW_RC 0 
181 adversary-conflict GREEN  RAW_RC 1 
181 adversary-zero GREEN  RAW_RC 1 
181 adversary-leading-zero GREEN  RAW_RC 1 
181 adversary-missing GREEN  RAW_RC 1 
181 adversary-duplicate GREEN  RAW_RC 1 
181 adversary-plain GREEN  RAW_RC 0 
181 adversary-late-fail GREEN  RAW_RC 1 
map-single GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-linear-sdacha GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-linear-karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
map-other-judge GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-first GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-object GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-parallel GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-phase GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-identical-blob GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-no-object GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-other-email-same-name GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-late-fail-empty-delta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
map-late-fail-early-delta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
map-first-crlf-lf-karta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-first-lf-crlf-sdacha GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
map-first-crlf-equal-karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
map-merged-copy GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-same-commit-karta-ab GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-karta-ba GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-sdacha-ab GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
map-same-commit-sdacha-ba GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
consumer-foreign-suffix GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-foreign-exact GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-own-priority GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-own-probed GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-other-role GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-empty-suffix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-invalid-suffix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-extended-name GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-exact-suffixed-zone GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-wrong-path GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-before-freeze GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-after-done GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-no-change GREEN RAW_RC 0 stdout='' stderr='' UNCHANGED True
consumer-literal-metachar GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
consumer-suffixed-zone-prefix GREEN RAW_RC 1 stdout='' stderr='потребители 116: писатель scripts/freeze_contract.sh изменён, потребитель fixtures/reader.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы\n' UNCHANGED True
KLETKI 56 KRASNYH 0
```

## Варианты rename
`TMPDIR="$PWD/tmp/j" nice -n 10 python3 tmp/attack263e.py` rc0. Space, кириллица, case-only, цепочка и A→B→A: обе двери rc0; copy: обе rc1 неоднозначность. LF в позднем пути: karta rc0, sdacha rc1 `ОТКАЗ: блок К-02 предыдущего вердикта не закрыт в «## Дельта»`, несмотря на допустимую замену FAIL→accept. Это дополнительное проявление того же класса потери LF-имени. Сценарий:
```python
import sys,pathlib,tempfile
root=pathlib.Path.cwd();sys.path.insert(0,str(root/'fixtures/workshop_project/dver_181_m1_263'));import probe as p
for shape in ['space','cyrillic','newline','case','chain','return','copy']:
 with tempfile.TemporaryDirectory(dir=root/'tmp/j') as d:
  w=pathlib.Path(d);p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>');prefix='verdicts/critic/contracts-777-v1-';a=prefix+'old.md';b=prefix+{'space':'new name','cyrillic':'новое','newline':'new\nname','case':'OLD','chain':'mid','return':'mid','copy':'new' }[shape]+'.md';p.put(w,a,p.verdict(obj));p.commit(w,'FAIL')
  if shape!='copy':(w/a).unlink()
  if shape in ('chain','return'):
   p.put(w,b,p.verdict(obj));p.commit(w,'intermediate rename');(w/b).unlink();b=a if shape=='return' else prefix+'new.md'
  p.put(w,b,p.verdict(obj,first='accept',block=0));p.commit(w,'accept');cur=prefix+'current.md';p.put(w,cur,p.verdict(obj,first='accept',block=0,call=2).replace('К-01: чисто — вход: judgment','К-01: без изменений с вызова 1'));p.put(w,'sdacha.md',p.sheet(cur,()));p.commit(w,'current','architect <a@local>')
  for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(w),cur]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(w),'contracts/777-work.md','--run'])]:
   x=p.run(cmd,cwd=w);print(shape,door,'rc',x.returncode,'stdout',repr(x.stdout.decode()),'stderr',repr(x.stderr.decode()),flush=True)
```
