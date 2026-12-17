FAIL
OBJECT=9a6b34dc6da2f824a1e4fae901b9b6b3174b62ec
СУД: repo=dev-harness; предмет=259; фаза=реализация v1; роль=adversary; вызов=1; сессия=Adversary259; модель-план=openai-codex/gpt-6.1-terra; модель-факт=zai/glm-5.3; SHA=9a6b34dc6da2f824a1e4fae901b9b6b3174b62ec; предыдущий=нет

## БЛОКИРУЕТ — повтор самостоятельной строки OBJECT пропускается

ОБЯЗАТЕЛЬСТВО: frozen 259 И3 — «Ровно одна самостоятельная строка `OBJECT=<40 lowercase hex>` обязательна; повтор/проза вместо поля → отказ» (rc1 FAST_TRACK_REVIEW без тега, И7).
СОСТОЯНИЕ: настоящий одноразовый Git-мир фикстуры `empty-reviews` (слитый PR canonicalRemote, зелёный CI, required_test, committed verdict-reviewer accept с допустимым OBJECT), плюс одна добавленная строка `OBJECT=invalid` в том же blob; носитель закоммичен автором `reviewer`, API head синхронизирован штатным rehead фикстуры. Источник входа — та же поддерживаемая операция commit_verdict, которой строятся все позитивные миры батареи.
НАБЛЮДЕНИЕ: обе публичные CLI дают rc0 `v1` и создают аннотированный тег. Ошибочный механизм: `scripts/lib_fast_track.py` `reviewer_accept` ищет `re.findall(r'^OBJECT=([0-9a-f]{40})$', ...)` и требует ровно одно СОВПАДЕНИЕ regex — вторая самостоятельная строка OBJECT с неконформным значением не участвует в счёте, хотя И3 запрещает повтор поля, а не повтор совпадения. Красная клетка `duplicate-object` батареи добавляет только дубликат валидного 40-hex значения и потому этот вход не покрывает.

Воспроизведение (tmp/j/attack259.py в своей копии, тот же текст ниже; свежий TMPDIR, PYTHONDONTWRITEBYTECODE=1):

```bash
python3 -B - <<'PY'
import sys, subprocess
from pathlib import Path
repo = Path.cwd()
sys.path.insert(0,str(repo/'fixtures/workshop_project/fast_done_reviewer_259'))
import world
from adapter import commit_verdict, rehead
for case in ('duplicate-malformed-object','foreign-phase'):
 for door in ('shell','lib'):
  with world.world('empty-reviews') as w:
   root=w['root']; path=w['verdict']; old=w['head']
   content=(root/path).read_text()
   if case == 'duplicate-malformed-object': content += 'OBJECT=invalid\n'
   else: content=content.replace('фаза=реализация v1','фаза=контракт v1')
   h=commit_verdict(w,path,content); rehead(w,old,h)
   cmd=['bash',str(repo/'scripts/done_contract.sh'),world.CARD,'fixture closure',str(root)] if door=='shell' else ['python3','-B',str(repo/'scripts/lib_fast_track.py'),'done','--repo',str(root),'--card',world.CARD,'--reason','fixture closure']
   p=subprocess.run(cmd,cwd=root,env=w['env'],capture_output=True,text=True)
   tag=subprocess.run(['git','-C',str(root),'cat-file','-t','refs/tags/'+world.TAG],capture_output=True,text=True)
   print(case,door,'rc=',p.returncode,'stdout=',repr(p.stdout),'stderr=',repr(p.stderr),'tag=',repr(tag.stdout.strip()),flush=True)
PY
```

Сырой вывод (rc запуска 0):

```text
duplicate-malformed-object shell rc= 0 stdout= 'v1\n' stderr= '' tag= 'tag'
duplicate-malformed-object lib rc= 0 stdout= 'v1\n' stderr= '' tag= 'tag'
foreign-phase shell rc= 0 stdout= 'v1\n' stderr= '' tag= 'tag'
foreign-phase lib rc= 0 stdout= 'v1\n' stderr= '' tag= 'tag'
```

Закрывающее свойство (не единственная реализация): счётчик самостоятельных строк `OBJECT=` обязан считать строки поля, а не только конформные значения — тогда повтор с любым значением даёт rc1 FAST_TRACK_REVIEW без тега.

Сопутствующее наблюдение (НЕ блок): `фаза=контракт v1` тоже проходит (rc0, тег) — И3 требует непустую фазу, словарь фаз в тексте не заморожен; координата имени при этом остаётся impl-v1. Остаток: ОСТАТОК: словарь фаз строки СУД не ограничен; K-09 (покрыт каждый вид/необязательное поле объявленного входа); ловец — architect (уточнение конвейера) / reviewer (предмет-сверка).

## Таблица проверки

| Граница | Наблюдение |
|---|---|
| Независимость и подлинность вердикта (И1–И3) | `B --repo .` rc0 CELLS 153 FAILURES 0 (171 с): честный verdict-descendant rc0, verdict-tail-two rc0, CRLF rc0; rc1 у self-author, code-reviewer, role-critic/adversary (каталог и строка СУД), отсутствующих/пустых/дублированных роль/фаза/вызов/модель-факт, record-absent, late-fail, round-ten-fail, duplicate-round, conflict-round, other-number, nonancestor, no-object, duplicate-object (валидный дубликат), tail-code/test/card/other/prefix/rename, dirty, untracked, work-symlink, blob-symlink (rc2), second-line, prose, BOM, cr-junk, spaces, accept-with; unknown-object rc2. Пробой сверх батареи: повтор OBJECT с неконформным значением — rc0 (блок выше). |
| GitHub reviews (И6–И7) | Та же батарея: approved-no-verdict rc1 (APPROVED ничего не открывает); changes rc1; dismissed rc0; comment-after-changes rc1; reviews-malformed/truncated/duplicate rc2; reviews-5xx rc0 при честном committed accept; empty-reviews rc0. Живой GitHub API и собственный HTTP endpoint не собирались — shim 258. |
| Не-регресс ног (И1/И4/И8) | Та же батарея: protected rc1 FAST_TRACK_SCOPE, ci-red rc1, test-missing rc1, unmerged rc1, ordinary/risky rc1 FAST_TRACK_NOT_FAST, full-path-unchanged зелёная (done_contract.sh побайтно равен BASE), future-tags rc0, root-layout rc0, все пять форм имён rc0. TOCTOU/ENV-политика покрыты клетками env-literal/glob/noglob/icase семей 258 (зелёные в --model и выборочно в --repo .). |
| Мутации | `B --stabs` rc0 ZHIVYH 0 (37 с): 12 стабов, каждый NAMED_RED True HONEST_NEIGHBOR True CONTROL True. Это мутации эталона фикстуры; независимые CLI-контрпримеры выше. |
| Регрессии | Последовательно, соло, свежий TMPDIR перед каждой: `B --repo .` rc0 CELLS 153 FAILURES 0; `B --model` rc0 CELLS 153 FAILURES 0 (149 с); `B --stabs` rc0 ZHIVYH 0; `B --catalog` rc0 CELLS 153 STABS 12; `B --sintaksis` rc0 (5 классов закрыто); `B --installation` rc0; `context.py` rc0; `hygiene.sh` rc0 итог 5/5. 258: `--model` rc0 CELLS 246 FAILURES 0 (150 с); стабы 258 — дверями листа `verify.py --door suite-258-1..4` rc0 каждая (66/57/88/59 с), суммарно 90 стабов ZHIVYH 0; `--catalog` rc0 CELLS 246 STABS 90; `--sintaksis` rc0. `--repo .` 258 целиком не гонялся (~6 мин, известный остаток): по `--case` три клетки норм красные — norms RED NORMS_MISSING rc1, route-five-steps RED NORM_MISSING rc1, reviewer-real-test RED NORM_MISSING rc1; выборочно зелёные done-green, scope-safe, make-fast, lock-fast, flow-fast, done-test-added — все rc0. Двери листа 259: model-1 rc0 (48 с), model-2 rc0 (47 с), repo-1 rc0 (49 с), repo-2 rc0 (50 с); `verify.py --partitions` rc0 (PARTITIONS model=153/2 repo=153/2 suite-258=246/4 STABS_259 12 STABS_258 90); `--partition-regression` rc0 (6 контролей дроп/дубликат + честные перестановки). Evidence-файлы откатаны `git checkout -- fixtures/`. |
| Зона | `git diff --name-only 481af7913 OBJECT`: production только scripts/lib_fast_track.py; fixtures — fast_done_reviewer_259/ (9 файлов) и fast_track_258/{probe.py,SDACHA.md}; registry/ci-steps.tsv (орchestrator, только строки 259). `git diff 481af7913 OBJECT -- contracts/259-fast-done-reviewer-verdikt.md` пуст (rc0); scripts/done_contract.sh не изменён (full-path-unchanged зелёная). Иного нет — находок зоны нет. |
| NOT_RUN | Живой GitHub API; продуктовые репозитории; настоящее ревью модели reviewer; релиз harness-stable. |
| Остатки | См. сопутствующее наблюдение выше (словарь фаз, K-09, ловец architect/reviewer). Замороженные НЕ ЗАЩИЩАЕТ (подделка Git author/PATH, same-uid TOCTOU, бессодержательный accept, скрытые изменения с полным откатом, самоссылочный OBJECT=H) остаются за ловцами владельца/архитектурного обзора/reviewer/consultant — новых остатков сверх них не заявляю. |

B = `bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh`.

Нагрузка станции (R-1096): load1 перед каждым тяжёлым прогоном <10 (пики прогона до ~9.9 в мониторе двери); один тяжёлый прогон задержан до спада load1 с 10.8 до 5.9; диск ≤68%; свои каталоги миров — только внутри одноразовых TMPDIR. Остаток в системном /tmp после прогонов (чужие/прежние, rm в системном /tmp запрещён write-guard): worker259-fr8pau41, worker259-ukw4d2y5, worker259-d1s6ianr, worker259-i12j_m8q, worker259-2ychc4qm, worker259-hx9zfbl6, worker259-kbh0709n, worker259-nfqxkdth, worker259-av1o984n, worker259-djfev8il, verify259-zchg40bj, verify259-1xi5nprj, verify259-chy81b04, verify259-bq44e2m1, verify259-p417xp6l.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adversary259` rc0, полный вывод (последний запуск, перед коммитом вердикта):

```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary259	9a6b34dc6da2f824a1e4fae901b9b6b3174b62ec
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary259	9a6b34dc6da2f824a1e4fae901b9b6b3174b62ec
adversary	zai/glm-5.3	denied	Adversary259	9a6b34dc6da2f824a1e4fae901b9b6b3174b62ec
```

Назначение роли (config/agent_models.json: roles.adversary → тир advisor → @gpt-terra) в трейсе allowed; фактическая модель сессии — zai/glm-5.3 (строка denied: не назначение роли). Совпадение/расхождение модели судьи с назначением само по себе не отказ (контракт 166); материализация вердикта преддверием — `pre_judge.sh verdict` rc0. Отмечаю как факт среды, не как БЛОК-СРЕДЫ: суд полностью выполним и выполнен.
