FAIL
OBJECT=47f6bacb5b58200729e6b35b4591b2194c8ddaf1
СУД: repo=dev-harness; предмет=187; фаза=контракт v+1 (v4, до заморозки frozen/contracts/187/4); роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra (config/agent_models.json roles.critic→tiers.apex-sol→@gpt-terra); сессия=Crit187a; модель-факт=openai-codex/gpt-6.1-terra (allowed); SHA=47f6bacb5b58200729e6b35b4591b2194c8ddaf1; предыдущий=frozen/contracts/187/3; исключение=нет

Полный вызов 1/2 по контракту 187 v4 (проверка архитектурной строки задания). Предмет закоммичен: HEAD моей копии = OBJECT = origin/wip/187/critic-v4. Набор артефактов полон: предмет, критерий с rc-командами, исполнители/зоны, СДАЧА-лист. Слово владельца R-0830/V-0391 несено строкой РАЗРЕШИЛ-ВЛАДЕЛЕЦ в единственном меняющем контракт коммите 47f6bacb5 (грамматика check_charter «<путь> <причина>» соблюдена). Замеренные числа автора подтверждены живыми прогонами: каталог 157/147 DANGLING=[], census 222/366/MISSING=0, модель 157/0/0, production --repo . rc 1 ровно на 12 новых RED (valid/reused/future-tags/equivalent-body/unmapped/foreign-zone × task/freeze), честные соседи зелёные, все прежние клетки на production зелёные. Три блока ниже точечны и не требуют переделки предмета.

## Блокирующие находки

БЛОКИРУЕТ-1 (К-08/К-09) contracts/187-arhitektura-v-processe.md:30,40 — обязательство «запись достижима по first-parent истории origin/main» не имеет различающей клетки; специально написанная мутация переживает батарею.
ОБЯЗАТЕЛЬСТВО: :30 «строка тела коммита проекта, достижимого по first-parent истории опубликованного защищённого refs/remotes/origin/main»; :40 «Выбирается самый новый first-parent коммит с записью для пары decision+repoId/subjectId», «рабочее дерево, локальная ветка, теги и непушенный коммит решением не являются».
СОСТОЯНИЕ (источник входа): merge в защищённый main — штатный маршрут публикации проекта; запись решения в теле коммита боковой ветки публикуется в origin/main merge-коммитом и остаётся вне его first-parent линии; сценарий прямо утверждён заявленной областью чтения (first-parent).
НАБЛЮДЕНИЕ (источник ошибочного механизма; одноразовый клон …/c907157c/Crit187a-mut1, HEAD=OBJECT, мутации только в клоне):
- мутация: из существующей операции читателя owner_decision.authorized (fixtures/workshop_project/architecture_process_187/owner_decision.py, вызов git(root,'log','--first-parent',…)) удалён аргумент '--first-parent';
- зонд tmp/probe_merge.py — валидная по всем семи полям запись существует ТОЛЬКО на боковой ветке, влитой --no-ff в origin/main: честный читатель AUTHORIZED=False; мутировавший AUTHORIZED=True — допуск L3 по неопубликованной first-parent записью;
- батарея под мутацией `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --model` — rc 0, CELLS=157 STABS=0 FAILURES=0: различающей клетки нет; в SPECS/STABS нет ни клетки, ни стаба на не-first-parent запись.
КЛАСС: К-08 (обязательство без различающей клетки), К-09 (непокрытый вид входа).
СВОЙСТВО ЗАКРЫТИЯ: клетки owner-task-merge-record/owner-freeze-merge-record (валидная запись только на merge-ветке, first-parent линия записи не несёт) → rc 1 ARCH_OWNER без пака/тега; стаб owner-firstparent-blind привязан к ним кодом STABS; после исправления мои мутации этого вердикта обязаны стать адресными стабами батареи (прогон --stabs).

БЛОКИРУЕТ-2 (К-03/К-05) contracts/187-arhitektura-v-processe.md:28,69 — из критерия удалено frozen-обязательство о зелёности батареи 170.
ОБЯЗАТЕЛЬСТВО: frozen/contracts/187/3, раздел «Приёмочный критерий»: «Дано: frozen 170 до санкции v+1; когда bash fixtures/workshop_project/arch_component_170/red_arch_component_170.sh --model и --repo .; тогда rc 0 на текущей версии. Cutover источника brief происходит только после согласованного v+1 170…» — действующее обязательство на каждом предъявлении 187 (шов по арбитражу 170-1, выход А); v4:28 сам обещает «…и остальные frozen-обязательства сохраняются».
СОСТОЯНИЕ: `git diff frozen/contracts/187/3 47f6bacb5 -- contracts/187-arhitektura-v-processe.md` — 12 удалённых строк, пункт 170 среди них; в новом критерии (:69 далее) и в дверях СДАЧА (sdacha_187.md) команды arch_component_170 нет; §Существующее:9 обязательство «обязана пережить cutover» осталось без команды готовности.
НАБЛЮДЕНИЕ: поведенческого регресса нет — мой прогон обеих команд сегодня зелёный (--repo . rc 0; --model rc 0), удалено именно доказательство, а не поведение; frozen 170 по-прежнему /1 (v2 не санкционирован), условие пункта действует.
КЛАСС: К-03 (чужие frozen-обязательства), К-05 (пункт готовности без команды).
СВОЙСТВО ЗАКРЫТИЯ: вернуть пункт критерия (обе команды, rc 0, «на текущей версии») либо дверь сдаточного листа с теми же командами.

БЛОКИРУЕТ-3 (К-01) fixtures/workshop_project/architecture_process_187/sdacha_187.md:17 — реранн сдаточного листа красен: дверь repo-before-v4 не проходит собственный дверной бюджет.
ОБЯЗАТЕЛЬСТВО: roles/critic.md 192/1 — «сначала перезапусти сдаточный лист автора (bash scripts/check_sdacha.sh <корень> <контракт> --run), расхождение его rc с заявленным — блок К-01 без разбора по существу».
СОСТОЯНИЕ: лист заявляет repo-before-v4 rc 1 при зелёном листе; дверь check_sdacha без ключей профиля даёт команде таймаут 300 с (умолчание SDACHA_TIMEOUT_SEK/BUDZHET_SEK=300/900; harness.project.json ключей sdacha.* не несёт).
НАБЛЮДЕНИЕ: два реранна `bash scripts/check_sdacha.sh /tmp/…/Crit187a contracts/187-arhitektura-v-processe.md --run` — оба rc 1, «ОТКАЗ: строка 17: таймаут 300 с команды: bash fixtures/…/red_architecture_process_187.sh --repo .» (первый — под моей concurrency, снят; второй — соло). Прямой замер той же команды соло: real 8m22.656s, rc 1, CELLS=157 FAILURES=12. Собственные числа автора («Измерение»: 536.91 с на все восемь дверей) не оставляют этой двери 300 с даже при авторской скорости; acceptance.py автора ставит каждой команде timeout=1800 — листу нужен тот же запас.
КЛАСС: К-01 (сдаточный лист).
СВОЙСТВО ЗАКРЫТИЯ: штатный шов sdacha.timeoutSec/budgetSec в harness.project.json (например ≥720/1500) либо ускорение презентации --repo . до <300 с; закрывающий реранн листа rc 0.

## Советы (не блокируют)

СОВЕТ-1 contracts/187-arhitektura-v-processe.md:40,42 — обещан отказ при отсутствии самих refs («Нет опубликованной записи/refs … Недоступность источника не зелень»), но ветка не выражена ни клеткой, ни моделью: зонд tmp/probe_norefs.py после `git update-ref -d refs/remotes/origin/main` даёт NOREF_result=EXCEPTION CalledProcessError (честная модель падает, а не отказывает). Ловец: клетка owner-task/owner-freeze-no-refs → ARCH_OWNER и graceful-ветка в модели.
СОВЕТ-2 — команды проводки v4-критерия (--wiring ., gen_ci_steps.sh --check, check_provodka.sh) не входят в сдаточный лист; мною прогнаны rc 0, но лист их не доказывает. Ловец: дверь листа или явная ссылка на CI-шаг check:architecture-process-187-family-selftest.
СОВЕТ-3 contracts/187-arhitektura-v-processe.md:44 — пример формата называет предмет решения `Complior-back/106`, строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ коммита-носителя — `contracts/187-arhitektura-v-processe.md v4` (канал check_charter), владелец в R-0830/V-0391 — `Complior-back/106` (канал проекта). При реализации читателя стоит сверить каноническую форму предмета решения в обоих каналах, чтобы издателю не приходилось выбирать между двумя написаниями.

## Проверено (команда; rc)

- git switch -C wip/187/critic-v4 47f6bacb5…; git rev-parse: HEAD = origin/wip/187/critic-v4 = OBJECT
- bash scripts/pre_judge.sh setup --repo <копия> --object 47f6bacb5… --subject 187 --role critic; rc 0 (под грамматикой setup ветка временно названа wip/187/critic; судейская ветка — wip/187/critic-v4)
- bash scripts/check_sdacha.sh <копия> contracts/187-arhitektura-v-processe.md --run; rc 1 ОТКАЗ строка 17 (дважды; второй раз соло)
- bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --model; rc 0 (real 1m2.4s; CELLS=157 STABS=0 FAILURES=0)
- bash …red_architecture_process_187.sh --repo .; rc 1 (real 8m22.656s; RED ровно 12: owner-{task,freeze}-{valid,reused,future-tags,equivalent-body,unmapped,foreign-zone}; FAILURES=12; все прежние клетки GREEN)
- bash …red_architecture_process_187.sh --catalog; rc 0 (CELLS=157 STABS=147 DANGLING=[])
- python3 fixtures/workshop_project/architecture_process_187/context.py; rc 0 (FROZEN_BLOBS=222 OVERLAPS=366 MISSING=0)
- bash scripts/check_precision_gate.sh <копия> contracts/187-arhitektura-v-processe.md; rc 0 (OK)
- bash scripts/check_spec_ready.sh . contracts/187-arhitektura-v-processe.md; rc 0
- bash scripts/check_provodka.sh --grammar . contracts/187-arhitektura-v-processe.md; rc 0
- bash scripts/check_provodka.sh . contracts/187-arhitektura-v-processe.md; rc 0
- bash …red_architecture_process_187.sh --wiring .; rc 0; bash scripts/gen_ci_steps.sh --check; rc 0; bash scripts/check_ceilings.sh .; rc 0
- bash fixtures/workshop_project/arch_component_170/red_arch_component_170.sh --repo .; rc 0; … --model; rc 0
- атаки в одноразовом клоне Crit187a-mut1 (каждая исполнена): probe_fallback — fallback-мутация ПОЙМАНА батареей (rc 1, «broken fixture: owner-task-extra-field»); probe_merge + батарея под first-parent-мутацией — НЕ поймана (БЛОКИРУЕТ-1); probe_norefs — EXCEPTION (СОВЕТ-1)
- git log frozen/contracts/187/3..47f6bacb5 -- contracts/187-arhitektura-v-processe.md — единственный коммит 47f6bacb5, строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле
- двери 1–5 листа (context/syntax/catalog/model/stabs) зелёные в обоих рераннах (rc совпали до отказа на строке 17); wiring уже интегрирован: registry/ci-steps.tsv:305-306, ci-zamery.tsv:106-107

## Непроверенное

- полный pre_critic на OBJECT — прогнан оркестратором до вызова (повтор не требовался заданием)
- --stabs отдельным живым прогоном мною не повторялся: rc 0 подтверждён дважды внутри рераннов листа (дверь 5) и каталогом 147/DANGLING=[]
- живой fetch и branch protection проекта — контракт прямо выводит их из области (:42); snapshots/модель проекта — вне предмета v4

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit187a`; rc 0; дословно и полностью:

```
critic	openai-codex/gpt-6.1-terra	allowed	Crit187a	47f6bacb5b58200729e6b35b4591b2194c8ddaf1
critic	openai-codex/gpt-6.1-terra	allowed	Crit187a	47f6bacb5b58200729e6b35b4591b2194c8ddaf1
critic	zai/glm-5.3	denied	Crit187a	47f6bacb5b58200729e6b35b4591b2194c8ddaf1
```

Назначение роли: config/agent_models.json roles.critic → apex-sol → @gpt-terra (fallback @glm, autoFallback=false). Строк следа вне допустимого списка тира нет (denied-строка — незапрошенный переход внутри объявленной цепочки тира); сессия Crit187a привязана к OBJECT задания.

## Карта классов

К-01: блок — реранн сдаточного листа rc 1: таймаут 300 с двери repo-before-v4 (соло-замер той же команды 8m22.656s)
К-02: чисто — вход: слово владельца R-0830/V-0391; дельта ограничена L3-evidence; клиентская отправка и runtime admission не разрешены (контракт :46)
К-03: блок — удалён frozen-пункт критерия о зелёности батареи 170 (БЛОКИРУЕТ-2)
К-04: чисто — вход: git show --stat 47f6bacb — только контракт и fixtures (ЗОНА architect); census context.py rc 0 MISSING=0
К-05: блок — вместе с К-03: прежнее обязательство осталось без команды готовности
К-06: чисто — вход: именованные отказы rc 1/2 различены клетками (check-rc2-real-gate rc 2 GREEN в живом прогоне); батарея средой не краснела
К-07: чисто — вход: live() гонит настоящие make_task/freeze_contract/pre_critic/done_contract/check_architecture_contract.sh в собственных Git-мирах; --repo . rc 1 ровно на 12 новых клетках
К-08: блок — first-parent обязательство без различающей клетки: мутация пережила --model rc 0 (БЛОКИРУЕТ-1)
К-09: блок — тот же блок: не-first-parent запись — непокрытый вид входа
К-10: чисто — вход: судятся rc, именованная причина и эффект пака/тега; pin-диагностики — независимый оракул (selfcheck 9/9)
К-11: чисто — вход: SPECS закреплены данными до субъекта; census читает закреплённые блобы source.json
К-12: чисто — вход: семь полей сверяются буквально, Git — plumbing; самописного оракула формата нет
К-13: н/п — секреты не вводятся; сеть батареи — только локальные bare origin
К-14: чисто — вход: valid/reused/future-tags/equivalent-body/l1/l2 GREEN в живом прогоне --model rc 0
К-15: чисто — вход: каталог 157/147 DANGLING=[] rc 0; census 222/366/0 rc 0; RED=12 живым прогоном rc 1; противоречие «536.91 с автора против дверного бюджета 300 с» ушло в К-01
К-16: чисто — вход: КЛАСС РИСКА обычный с основанием (:4); модель угроз с непустыми ЗАЩИЩАЕТ/НЕ ЗАЩИЩАЕТ; остатки названы по свойству с ловцами (:46)
К-17: н/п — модель и правила архитектуры продукта не меняются; снимок №21 — пример формата (:44), не встроенное разрешение
