accept
OBJECT=0da86c0065e9f8223d02c754f855d3a245d8a592
СУД: repo=dev-harness; предмет=177; фаза=v1; роль=critic; вызов=3/3 (по SANKCIJA, узкий); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit177c; SHA=0da86c0065e9f8223d02c754f855d3a245d8a592; предыдущий=FAIL К-14 ba50c7ee4; исключение=SANKCIJA dev-harness 177 critic 0da86c0065e9f8223d02c754f855d3a245d8a592 2026-11-30T17:52:52Z. Фактическую модель и запись HANDOFF сверяет оркестратор по трейсу; автор объекта architect, судья Crit177c.

## Решение

Блок К-14 вызова 2 закрыт: `fixtures/workshop_project/zony_proektnyj_reestr_177/probe.py:191` сравнивает снимки непосредственно до и после повторного запроса, не закрепляя число jq при промахе. Самостоятельно воспроизведён полный честный проход с двумя jq и красный проход прежней мутации; соседняя мутация также поймана. Шесть адресных cache-стабов красны своими утверждениями. Новых блокирующих нарушений в затронутой поверхности не обнаружено. Это узкий суд исправления, не новый полный аудит неизменённого контракта; ссылкой на предыдущие решения ниже обозначен вход, а не повторная проверка каждой старой поверхности.

## Карта классов

К-01: чисто — check_sdacha --run rc 0; pre_critic rc 0; дельта=2.
К-02: чисто — вход: неизменённые контракт и R-0330, вердикт вызова 2.
К-03: чисто — вход: прежний вердикт вызова 2; census 206 frozen, 68 пересечений.
К-04: чисто — вход: git diff ac9eec370..OBJECT: четыре файла семьи fixtures 177; precision rc 0.
К-05: чисто — вход: неизменённые команды contracts/177-zones-proektnyj-reestr.md:46–52.
К-06: чисто — --sintaksis rc 0; вход: прежний вердикт вызова 2.
К-07: чисто — --model rc 0, обе честные модели 35/0.
К-08: чисто — --stabs rc 0, 18 пойманы; независимые cache-мутанты красные.
К-09: чисто — вход: прежние 31 клетка и четыре cache-клетки, --model 35/0.
К-10: чисто — вход: probe.py snapshots trace2 и jq между запросами; собственные мутации ниже.
К-11: чисто — вход: trace2 и jq-счётчик принадлежат батарее, а не subject.
К-12: чисто — вход: неизменённый штатный Git trace2 и реальный jq; --sintaksis rc 0.
К-13: н/п — секреты не входят в предмет и дельту.
К-14: чисто — независимый HONEST_DOUBLE_JQ 35/0 rc 0, --model также HONEST_CONTEXT_KEY 35/0.
К-15: чисто — --catalog rc 0: 35 клеток, 18 стабов, 18 связей; --stabs rc 0.
К-16: чисто — вход: неизменённые рисковый класс и граница модели угроз контракта.
К-17: н/п — станционный предмет без объявленной продуктовой модели 188.

## Двери

W = `bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh`. Вызовы из своей копии с `TMPDIR=/tmp/dev-harness-verify`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Общие scratch-двери последовательно; ниже сырой итог и rc.

```text
bash scripts/check_precision_gate.sh . contracts/177-zones-proektnyj-reestr.md
OK
rc=0
python3 fixtures/workshop_project/zony_proektnyj_reestr_177/reference.py --context-missing
FROZEN_CONTRACTS 206 INTERSECTIONS 68
rc=0
bash scripts/check_consumers.sh . contracts/177-zones-proektnyj-reestr.md
rc=0 (без вывода)
SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/177-zones-proektnyj-reestr.md
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=2
  ok   гейт трека: 
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
КРИТИК: дверь зелёная
rc=0
bash scripts/check_sdacha.sh . contracts/177-zones-proektnyj-reestr.md --run
СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=2)
rc=0
W --model
KLETKI=35 KRASNYE=0
HONEST_DOUBLE_JQ KLETKI=35 KRASNYE=0
HONEST_CONTEXT_KEY KLETKI=35 KRASNYE=0
rc=0
W --stabs
STABS=18 ZHIVYH=0
rc=0
W --catalog
KLETKI=35 STABS=18 BINDINGS=18
rc=0
W --sintaksis
SYNTAX rc=0
rc=0
W --repo .
KLETKI=35 KRASNYE=15
rc=1
```

Адресный сырой вывод `W --stabs`:

```text
KRASNO api-cache-repeat RESULT_CACHE: before=(1, 1, 1) after=(2, 2, 2) repeat_delta=(1, 1, 1) (git,git_show,jq)
POJMAN no-cache api-cache-repeat
KRASNO api-cache-denied RESULT_CACHE: before=(1, 1, 1) after=(2, 2, 2) repeat_delta=(1, 1, 1) (git,git_show,jq)
POJMAN no-negative-cache api-cache-denied
KRASNO api-cache-profile RESULT_RC: expected=[0, 1, 1] actual=[0, 0, 0]
POJMAN cache-sha-only api-cache-profile
KRASNO api-cache-root RESULT_RC: expected=[0, 1, 1] actual=[0, 0, 0]
POJMAN cache-profile-only api-cache-root
KRASNO api-cache-repeat RESULT_CACHE: before=(2, 1, 1) after=(3, 1, 1) repeat_delta=(1, 0, 0) (git,git_show,jq)
POJMAN extra-git-repeat api-cache-repeat
KRASNO api-cache-repeat RESULT_CACHE: before=(1, 1, 2) after=(1, 1, 3) repeat_delta=(0, 0, 1) (git,git_show,jq)
POJMAN extra-jq-repeat api-cache-repeat
```

## Собственные проверки

Изолированная материализация в `tmp/zony177-critic-independent` своей копии. Общий префикс P: `import sys;from pathlib import Path;sys.path.insert(0,"fixtures/workshop_project/zony_proektnyj_reestr_177");import probe;probe.SCRATCH=Path.cwd()/"tmp/zony177-critic-independent";probe.SCRATCH.mkdir(parents=True,exist_ok=True)`. Команды — `python3 -B -c '<P>;<тело>'`; ниже точные тела и существенный сырой вывод (остальные клетки при полных проходах выводили ZELENO).

Исходный мутант вызова 1; rc=1:

```python
m=("critic-original","scripts/lib_owner.sh","if [ -z \"${__OWNER_REPO_MATCH[$sha]+set}\" ]; then","if true; then","api-cache-repeat","RESULT_CACHE");r=probe.suite(probe.ROOT,True,mutation=m);red=sum(not x[0] for x in r.values());print("MUTANT_CACHE KLETKI=%s KRASNYE=%s"%(len(r),red));sys.exit(int(red!=0))
```
```text
KRASNO api-cache-repeat RESULT_CACHE: before=(1, 1, 1) after=(2, 2, 2) repeat_delta=(1, 1, 1) (git,git_show,jq)
KRASNO api-cache-denied RESULT_CACHE: before=(1, 1, 1) after=(2, 2, 2) repeat_delta=(1, 1, 1) (git,git_show,jq)
KRASNO api-cache-profile RESULT_CACHE: before=(2, 2, 2) after=(3, 3, 3) repeat_delta=(1, 1, 1) (git,git_show,jq)
KRASNO api-cache-root RESULT_CACHE: before=(2, 2, 2) after=(3, 3, 3) repeat_delta=(1, 1, 1) (git,git_show,jq)
MUTANT_CACHE KLETKI=35 KRASNYE=4
```

Сосед: промах только для положительного кеша; rc=1:

```python
m=("positive-cache-disabled","scripts/lib_owner.sh","if [ -z \"${__OWNER_REPO_MATCH[$sha]+set}\" ]; then","if [ -z \"${__OWNER_REPO_MATCH[$sha]+set}\" ] || [ \"${__OWNER_REPO_MATCH[$sha]}\" = 0 ]; then","api-cache-repeat","RESULT_CACHE");r=probe.suite(probe.ROOT,True,["api-cache-repeat"],m);print("NEIGHBOR",r);sys.exit(int(any(not x[0] for x in r.values())))
```
```text
KRASNO api-cache-repeat RESULT_CACHE: before=(1, 1, 1) after=(2, 2, 2) repeat_delta=(1, 1, 1) (git,git_show,jq)
NEIGHBOR {'api-cache-repeat': (False, 'RESULT_CACHE: before=(1, 1, 1) after=(2, 2, 2) repeat_delta=(1, 1, 1) (git,git_show,jq)')}
```

Честный конвейер с двумя jq, полный проход; rc=0:

```python
m=("independent-double-jq","scripts/lib_owner.sh","show \"$sha:harness.project.json\" 2>/dev/null | jq -ec","show \"$sha:harness.project.json\" 2>/dev/null | jq -c . | jq -ec",None,None);r=probe.suite(probe.ROOT,True,mutation=m);red=sum(not x[0] for x in r.values());print("HONEST_DOUBLE_JQ KLETKI=%s KRASNYE=%s"%(len(r),red));sys.exit(int(red!=0))
```
```text
ZELENO api-cache-repeat rcs=[0, 0] before=(1, 1, 2) after=(1, 1, 2) repeat_delta=(0, 0, 0) (git,git_show,jq)
ZELENO api-cache-denied rcs=[1, 1] before=(1, 1, 2) after=(1, 1, 2) repeat_delta=(0, 0, 0) (git,git_show,jq)
ZELENO api-cache-profile rcs=[0, 1, 1] before=(2, 2, 4) after=(2, 2, 4) repeat_delta=(0, 0, 0) (git,git_show,jq)
ZELENO api-cache-root rcs=[0, 1, 1] before=(2, 2, 4) after=(2, 2, 4) repeat_delta=(0, 0, 0) (git,git_show,jq)
HONEST_DOUBLE_JQ KLETKI=35 KRASNYE=0
```

Production после реализации и живая приёмка Complior-agent не выполнялись и не объявляются выполненными.
