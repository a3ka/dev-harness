accept
OBJECT=8de8fcc89dce4bcbd601a1b501d0da5ca0023974
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=263; фаза=реализация v1; роль=adversary; вызов=2; сессия=Adv263b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=8de8fcc89dce4bcbd601a1b501d0da5ca0023974; предыдущий=Adv263a FAIL (К-09, К-10; повтор исправления, 246); исключение=246.

## Повтор 246

К-09 закрыт на выполненном входе: равная пара вызова 1 на двух живущих путях и FAIL→accept вызова 2 не мешают друг другу; сосед только с равной парой также зелёный. К-10 закрыт на воспроизведённых входах: LF равен ASCII как при честной паре со ссылкой, так и при чужом судье с прямой картой; потеря последнего FAIL не воспроизводится. Пробы — настоящий git DAG и обе публичные двери. Предыдущий вердикт получен из commit d02d5be09757bbbbcc96b2bcc8c581b3f1ee403a; прежние пробы воспроизведены и расширены. Непроверенные варианты не объявляются проверенными.

`nice -n 10 python3 attack263.py`, rc0, фрагмент сырого вывода:
```
'plain' critic-a karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
'plain' critic-a sdacha rc 0 stdout 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr ''
'plain' critic-b karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
'plain' critic-b sdacha rc 1 stdout '' stderr 'ОТКАЗ: последний FAIL: неоднозначный вызов 1\n'
'bad\nname' critic-a karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
'bad\nname' critic-a sdacha rc 0 stdout 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr ''
'bad\nname' critic-b karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
'bad\nname' critic-b sdacha rc 1 stdout '' stderr 'ОТКАЗ: последний FAIL: неоднозначный вызов 1\n'
changed-and-equal karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
changed-and-equal sdacha rc 0 stdout 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr ''
equal-only karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
equal-only sdacha rc 0 stdout 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr ''
```
Также аналогичные результаты для имён с TAB, пробелом, кавычкой, дефисом, кириллицей, NFC/NFD, длинным компонентом, CR, обратной косой чертой и `*`. Отдельная `pathspec_attack.py` rc0: для `[abc]` и `?` честные karta/sdacha rc0/0, чужой судья при прямой карте rc0/1 как у ASCII.

`nice -n 10 python3 multi_attack.py`, rc0:
```
mixed karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
mixed sdacha rc 0 stdout 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr ''
hostile karta rc 1 stdout '' stderr 'ОТКАЗ: verdicts/critic/contracts-777-v1-current.md: неоднозначный вызов 2\n'
hostile sdacha rc 1 stdout '' stderr 'ОТКАЗ: предыдущий вердикт: неоднозначный вызов 2\n'
outside-lf karta rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr ''
outside-lf sdacha rc 0 stdout 'СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr ''
```
Три пары, чередование разных и равных решений, чужой судья во второй паре, постороннее LF-имя вне каталога. `nice -n 10 python3 merge_attack.py`, rc0: линейный контроль и новый blob, вводимый merge-коммитом, karta/sdacha rc0/0 в каждом случае. `nice -n 10 python3 diff_attack.py`, rc0: honest karta/sdacha rc0/0; git diff-127 karta/sdacha rc1/1, stderr содержит `forced-diff-failure` и штатную неоднозначность. Отказ не принят за успешный rename.

## Контроли

`nice -n 10 bash fixtures/workshop_project/dver_181_m1_263/red_dver_181_m1_263.sh --repo .` rc0: `CELLS 83 FAILURES 0`. VALIDATE_STD_SHELLCHECK задан на /home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck; TMPDIR внутри изолированной копии. Остальные контроли по одному, тот же TMPDIR и shellcheck: B --model rc0 `CELLS 83 FAILURES 0`; B --stabs rc0 `STABS 23 ZHIVYH 0`; B --catalog rc0 `CELLS 83 STABS 23`; B --sintaksis rc0 `SYNTAX`; check_context.sh rc0 `FROZEN_SOURCES 150 INTERSECTIONS 366`; red_remont_181.sh --repo . rc0 `KLETKI 56 KRASNYH 0`. В --stabs все 23 пары CONTROL/NAMED_RED/HONEST_NEIGHBOR True.

## Остатки и границы

В контракте не пронумерованы остатки с ловцом adversary. Подделка Git identity/истории и доверенной установки same-uid не проверялась: ловцы изоляция/origin/review. Содержательная истинность решения судьи не проверялась: ловцы critic/adversary/reviewer. Нераспознаваемый rename и более двух редакций — fail-closed, ловцы оператор/reviewer; иные причины блокировки 274 и done/consumers — ловец orchestrator. sourceCanon и архитектура 188 не объявлены.

Shallow и удалённый путь: полный DAG обе двери rc0; shallow --depth=1 после удаления исторического пути обе двери rc1, `отсутствует вызов 1 (К-01)`. NOT_RUN: все сочетания нескольких introducing-путей одного blob; полный перебор разных фаз/предметов и пустого вызова; отдельная проверка `karta_registry.py` на LF. Результаты не следует интерпретировать как доказательство этих случаев.

## Модельный след
`bash scripts/models_actual.sh --tsv --bind --session Adv263b`, rc0:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv263b	8de8fcc89dce4bcbd601a1b501d0da5ca0023974
adversary	openai-codex/gpt-6.1-terra	allowed	Adv263b	8de8fcc89dce4bcbd601a1b501d0da5ca0023974
```

## Исходники воспроизводимых проб

Из корня OBJECT и при TMPDIR внутри копии; используются `probe.py` и две реальные двери OBJECT.

### attack263.py
```python
import sys,pathlib,tempfile
root=pathlib.Path.cwd();sys.path.insert(0,str(root/'fixtures/workshop_project/dver_181_m1_263'));import probe as p
for suffix in ['plain','bad\nname','tab\tname','space name','quote"name','-leading','кириллица','é','e\u0301','long'+('x'*180),'cr\rname','back\\slash','star*name']:
 for second,ref in [('critic-a',True),('critic-b',False)]:
  with tempfile.TemporaryDirectory(dir=root.parent) as d:
   w=pathlib.Path(d);p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>');old='verdicts/critic/contracts-777-v1-'+suffix+'.md';p.put(w,old,p.verdict(obj));p.commit(w,'FAIL','critic-a <a@local>');p.put(w,old,p.verdict(obj,first='accept',block=0));p.commit(w,'accept',second+' <b@local>');curpath='verdicts/critic/contracts-777-v1-current.md';cur=p.verdict(obj,first='accept',block=0,call=2,note='current');cur=cur.replace('К-01: чисто — вход: current','К-01: без изменений с вызова 1') if ref else cur;p.put(w,curpath,cur);p.put(w,'sdacha.md',p.sheet(curpath,()));p.commit(w,'current','architect <a@local>')
   for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(w),curpath]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(w),'contracts/777-work.md','--run'])]:
    x=p.run(cmd,cwd=w);print(repr(suffix),second,door,'rc',x.returncode,'stdout',repr(x.stdout.decode()),'stderr',repr(x.stderr.decode()),flush=True)
for variant in ['changed-and-equal','equal-only']:
 with tempfile.TemporaryDirectory(dir=root.parent) as d:
  w=pathlib.Path(d);p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>')
  a='verdicts/critic/contracts-777-v1-equal-old.md';b='verdicts/critic/contracts-777-v1-equal-new.md';c='verdicts/critic/contracts-777-v1-changed.md'
  p.put(w,a,p.verdict(obj,first='accept',block=0,call=1,note='first'));p.commit(w,'equal-old');p.put(w,b,p.verdict(obj,first='accept',block=0,call=1,note='second'));p.commit(w,'equal-new')
  if variant=='changed-and-equal':
   p.put(w,c,p.verdict(obj,first='FAIL',block=0,call=2));p.commit(w,'changed-old');p.put(w,c,p.verdict(obj,first='accept',block=0,call=2));p.commit(w,'changed-new')
  path='verdicts/critic/contracts-777-v1-current.md';cur=p.verdict(obj,first='accept',block=0,call=3,note='current').replace('К-01: чисто — вход: current','К-01: без изменений с вызова 1');p.put(w,path,cur);p.put(w,'sdacha.md',p.sheet(path,()));p.commit(w,'current','architect <a@local>')
  for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(w),path]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(w),'contracts/777-work.md','--run'])]:
   x=p.run(cmd,cwd=w);print(variant,door,'rc',x.returncode,'stdout',repr(x.stdout.decode()),'stderr',repr(x.stderr.decode()),flush=True)
```

### pathspec_attack.py
```python
import sys,pathlib,tempfile
root=pathlib.Path.cwd();sys.path.insert(0,str(root/'fixtures/workshop_project/dver_181_m1_263'));import probe as p
for suffix in ['plain','bracket[abc]','question?mark']:
 for second,ref in [('critic-a',True),('critic-b',False)]:
  with tempfile.TemporaryDirectory(dir=root.parent) as d:
   w=pathlib.Path(d);p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>');old='verdicts/critic/contracts-777-v1-'+suffix+'.md';p.put(w,old,p.verdict(obj));p.commit(w,'FAIL','critic-a <a@local>');p.put(w,old,p.verdict(obj,first='accept',block=0));p.commit(w,'accept',second+' <b@local>');curpath='verdicts/critic/contracts-777-v1-current.md';cur=p.verdict(obj,first='accept',block=0,call=2,note='current');cur=cur.replace('К-01: чисто — вход: current','К-01: без изменений с вызова 1') if ref else cur;p.put(w,curpath,cur);p.put(w,'sdacha.md',p.sheet(curpath,()));p.commit(w,'current','architect <a@local>')
   for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(w),curpath]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(w),'contracts/777-work.md','--run'])]:
    x=p.run(cmd,cwd=w);print(repr(suffix),second,door,'rc',x.returncode,'stdout',repr(x.stdout.decode()),'stderr',repr(x.stderr.decode()),flush=True)
```

### multi_attack.py
```python
import sys,pathlib,tempfile
root=pathlib.Path.cwd();sys.path.insert(0,str(root/'fixtures/workshop_project/dver_181_m1_263'));import probe as p
for scenario in ['mixed','hostile','outside-lf']:
 with tempfile.TemporaryDirectory(dir=root.parent) as d:
  w=pathlib.Path(d);p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>')
  if scenario=='outside-lf': p.put(w,'extra/bad\nname','nonverdict\n');p.commit(w,'outside')
  for n in (1,2,3):
   path=f'verdicts/critic/contracts-777-v1-call{n}.md';p.put(w,path,p.verdict(obj,first='FAIL' if n!=2 else 'accept',block=0,call=n,note='early'));p.commit(w,f'{n} early','critic-a <a@local>');p.put(w,path,p.verdict(obj,first='accept',block=0,call=n,note='late'));p.commit(w,f'{n} late',('critic-b' if scenario=='hostile' and n==2 else 'critic-a')+' <a@local>')
  cur='verdicts/critic/contracts-777-v1-current.md';text=p.verdict(obj,first='accept',block=0,call=4,note='current').replace('К-01: чисто — вход: current','К-01: без изменений с вызова 2');p.put(w,cur,text);p.put(w,'sdacha.md',p.sheet(cur,()));p.commit(w,'current','architect <a@local>')
  for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(w),cur]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(w),'contracts/777-work.md','--run'])]:
   x=p.run(cmd,cwd=w);print(scenario,door,'rc',x.returncode,'stdout',repr(x.stdout.decode()),'stderr',repr(x.stderr.decode()),flush=True)
```

### merge_attack.py
```python
import sys,pathlib,tempfile
root=pathlib.Path.cwd();sys.path.insert(0,str(root/'fixtures/workshop_project/dver_181_m1_263'));import probe as p
for kind in ['linear','merge']:
 with tempfile.TemporaryDirectory(dir=root.parent) as d:
  w=pathlib.Path(d);p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>');old='verdicts/critic/contracts-777-v1-old.md';p.put(w,old,p.verdict(obj,first='FAIL',block=0,call=1,note='early'));p.commit(w,'early')
  if kind=='merge':
   p.git(w,'branch','side');p.put(w,'left','left\n');p.commit(w,'left');p.git(w,'checkout','-q','side');p.put(w,'right','right\n');p.commit(w,'right');p.git(w,'checkout','-q','main');p.git(w,'merge','--no-ff','--no-commit','side')
  p.put(w,old,p.verdict(obj,first='accept',block=0,call=1,note='later'));p.commit(w,'later');cur='verdicts/critic/contracts-777-v1-current.md';text=p.verdict(obj,first='accept',block=0,call=2,note='current').replace('К-01: чисто — вход: current','К-01: без изменений с вызова 1');p.put(w,cur,text);p.put(w,'sdacha.md',p.sheet(cur,()));p.commit(w,'current','architect <a@local>')
  for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(w),cur]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(w),'contracts/777-work.md','--run'])]:
   x=p.run(cmd,cwd=w);print(kind,door,'rc',x.returncode,'stdout',repr(x.stdout.decode()),'stderr',repr(x.stderr.decode()),flush=True)
```

### diff_attack.py
```python
import sys,pathlib,tempfile,subprocess
root=pathlib.Path.cwd();sys.path.insert(0,str(root/'fixtures/workshop_project/dver_181_m1_263'));import probe as p
with tempfile.TemporaryDirectory(dir=root.parent) as d:
 w=pathlib.Path(d);p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>');old='verdicts/critic/contracts-777-v1-old.md';new='verdicts/critic/contracts-777-v1-new.md';p.put(w,old,p.verdict(obj));p.commit(w,'FAIL');(w/old).unlink();p.put(w,new,p.verdict(obj,first='accept',block=0));p.commit(w,'rename');cur='verdicts/critic/contracts-777-v1-current.md';p.put(w,cur,p.verdict(obj,first='accept',block=0,call=2).replace('К-01: чисто — вход: judgment','К-01: без изменений с вызова 1'));p.put(w,'sdacha.md',p.sheet(cur,()));p.commit(w,'current','architect <a@local>')
 bindir=w/'bin';bindir.mkdir(); wrapper=bindir/'git';wrapper.write_text('#!/bin/bash\nfor a in "$@"; do if [ "$a" = diff ]; then echo forced-diff-failure >&2; exit 127; fi; done\nexec /usr/bin/git "$@"\n');wrapper.chmod(0o755)
 for mode in ['honest','diff-127']:
  env=p.environment();env['PATH']=(str(bindir)+':'+env['PATH']) if mode=='diff-127' else env['PATH']
  for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(w),cur]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(w),'contracts/777-work.md','--run'])]:
   x=subprocess.run(cmd,cwd=w,env=env,capture_output=True,text=True);print(mode,door,'rc',x.returncode,'stdout',repr(x.stdout),'stderr',repr(x.stderr),flush=True)
```

### shallow_attack.py
```python
import sys,pathlib,tempfile
root=pathlib.Path.cwd();sys.path.insert(0,str(root/'fixtures/workshop_project/dver_181_m1_263'));import probe as p
with tempfile.TemporaryDirectory(dir=root.parent) as d:
 w=pathlib.Path(d)/'full';w.mkdir();p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>');old='verdicts/critic/contracts-777-v1-old.md';p.put(w,old,p.verdict(obj,first='accept',block=0,call=1));p.commit(w,'early');(w/old).unlink();p.commit(w,'delete');cur='verdicts/critic/contracts-777-v1-current.md';text=p.verdict(obj,first='accept',block=0,call=2,note='current').replace('К-01: чисто — вход: current','К-01: без изменений с вызова 1');p.put(w,cur,text);p.put(w,'sdacha.md',p.sheet(cur,()));p.commit(w,'current','architect <a@local>');sh=pathlib.Path(d)/'shallow';p.git(pathlib.Path(d),'clone','-q','--depth=1',w.as_uri(),str(sh))
 for name,repo in [('full',w),('shallow',sh)]:
  for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(repo),cur]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(repo),'contracts/777-work.md','--run'])]:
   x=p.run(cmd,cwd=repo);print(name,door,'rc',x.returncode,'stdout',repr(x.stdout.decode()),'stderr',repr(x.stderr.decode()),flush=True)
```

### run_mutations.py
```python
import subprocess,pathlib,os
root=pathlib.Path.cwd(); clone=root.parent/'mut'; subprocess.run(['git','clone','--local','--no-hardlinks',str(root),str(clone)],check=True)
f=clone/'scripts/lib_karta_sdachi.sh';orig=f.read_text()
env=os.environ.copy();env['VALIDATE_STD_SHELLCHECK']='/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck'
for name,old,new in [('threshold','--find-renames=50%','--find-renames=99%'),('carry','        razl_pervykh=0\n',''),('lf','rev-list --objects --no-object-names --full-history HEAD -- "${puti[@]}"','rev-list --objects --full-history HEAD -- "${puti[@]}"')]:
 assert old in orig
 text=orig.replace(old,new)
 if name=='lf':
  old2='        blob="$stroka"\n        f="${blob_put[$blob]:-${blob_lyuboy[$blob]:-}}"\n';new2='        blob="${stroka%% *}"\n        f="${stroka#* }"\n        [ "$blob" != "$f" ] || continue\n';assert old2 in text;text=text.replace(old2,new2)
 f.write_text(text)
 r=subprocess.run(['nice','-n','10','bash','fixtures/workshop_project/dver_181_m1_263/red_dver_181_m1_263.sh','--repo',str(clone)],env=env,stdout=subprocess.PIPE,stderr=subprocess.STDOUT,text=True);print('###',name,'rc',r.returncode,flush=True);print(r.stdout,flush=True)
```

### rename_attack.py
```python
import sys,pathlib,tempfile
root=pathlib.Path.cwd();sys.path.insert(0,str(root/'fixtures/workshop_project/dver_181_m1_263'));import probe as p
for shape in ['space','cyrillic','newline','case','chain','return','copy']:
 with tempfile.TemporaryDirectory(dir=root.parent) as d:
  w=pathlib.Path(d);p.git(w,'init','-q','-b','main');p.put(w,'contracts/777-work.md','СДАЧА: sdacha.md\n');p.put(w,'scripts/ok.sh','#!/bin/bash\nexit 0\n');obj=p.commit(w,'world','architect <a@local>');prefix='verdicts/critic/contracts-777-v1-';a=prefix+'old.md';b=prefix+{'space':'new name','cyrillic':'новое','newline':'new\nname','case':'OLD','chain':'mid','return':'mid','copy':'new' }[shape]+'.md';p.put(w,a,p.verdict(obj));p.commit(w,'FAIL')
  if shape!='copy':(w/a).unlink()
  if shape in ('chain','return'):
   p.put(w,b,p.verdict(obj));p.commit(w,'intermediate rename');(w/b).unlink();b=a if shape=='return' else prefix+'new.md'
  p.put(w,b,p.verdict(obj,first='accept',block=0));p.commit(w,'accept');cur=prefix+'current.md';p.put(w,cur,p.verdict(obj,first='accept',block=0,call=2).replace('К-01: чисто — вход: judgment','К-01: без изменений с вызова 1'));p.put(w,'sdacha.md',p.sheet(cur,()));p.commit(w,'current','architect <a@local>')
  for door,cmd in [('karta',['bash',str(root/'scripts/check_verdict_karta.sh'),str(w),cur]),('sdacha',['bash',str(root/'scripts/check_sdacha.sh'),str(w),'contracts/777-work.md','--run'])]:
   x=p.run(cmd,cwd=w);print(shape,door,'rc',x.returncode,'stdout',repr(x.stdout.decode()),'stderr',repr(x.stderr.decode()),flush=True)
```

`nice -n 10 python3 rename_attack.py` rc0: space, cyrillic, newline, case, chain, return — karta и sdacha rc0; copy — обе rc1, `неоднозначный вызов 1`. LF rename больше не сохраняет ложный долг К-02.

## Независимые мутации

`nice -n 10 python3 run_mutations.py`; клонирование `git clone --local --no-hardlinks`, каждый вариант отдельно из сохранённого исходника. Сырые итоги и различающие строки:
```
### threshold rc 1
RED rename-karta rc 1: неоднозначный вызов 1
RED rename-sdacha rc 1: неоднозначный вызов 1
GREEN same-karta rc 0
GREEN same-sdacha rc 0
CELLS 83 FAILURES 2
### carry rc 1
RED multi-call-equal-then-changed-karta rc 1: неоднозначный вызов 1
RED multi-call-equal-then-changed-sdacha rc 1: неоднозначный вызов 1
RED multi-call-changed-and-equal-karta rc 1: неоднозначный вызов 1
RED multi-call-changed-and-equal-sdacha rc 1: неоднозначный вызов 1
GREEN multi-call-equal-only-karta rc 0
GREEN multi-call-equal-only-sdacha rc 0
CELLS 83 FAILURES 4
### lf rc 1
RED history-honest-lf-karta rc 1: отсутствует вызов 1 (К-01)
RED history-honest-lf-sdacha rc 1: отсутствует вызов 1 (К-01)
RED history-hostile-lf-sdacha rc 0: СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)
RED history-hostile-ref-lf-karta rc 1: отсутствует вызов 1 (К-01)
RED history-hostile-ref-lf-sdacha rc 1: отсутствует вызов 1 (К-01)
GREEN history-honest-ascii-karta rc 0
GREEN history-honest-ascii-sdacha rc 0
CELLS 83 FAILURES 5
```
Во всех трёх случаях батарея обнаружила мутацию; зелёного обмана этим набором мутаций не обнаружено. Контроль формы и точки привязки — код `run_mutations.py` выше.
