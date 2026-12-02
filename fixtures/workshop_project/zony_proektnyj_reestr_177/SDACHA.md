# Сдача 177 — проектный источник check_zones

Кандидат: ветка wip/177/v3/architect, вход ac9eec3703ff3444c5dcdda6ff0622744dd9eba4, база reference 51c1c391861e40c05653ea29f2043ef62fdffe0b.
Production и контракт не менялись; честное после — reference, не установленное ядро 12.

После реализации 72cd15694e4d8263ec3e67b97554cac09f6adebe (Implementer177) строка двери --repo . описывает реализованное дерево: W --repo . дал rc 0 (KLETKI=35 KRASNYE=0, 12.13 с).

TMPDIR=/tmp/dev-harness-verify; миры батареи — tmp/zony177 внутри собственной копии.
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.
W = bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh.

## Двери

- Модель · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --model · 0 · 0
- Стабы · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --stabs · 0 · 0
- Каталог · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --catalog · 0 · 0
- Синтаксис · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --sintaksis · 0 · 0
- Репо после реализации · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --repo . · 0 · 0
- Спецификация · bash scripts/check_spec_ready.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Проводка-грамматика · bash scripts/check_provodka.sh --grammar . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Потребители · bash scripts/check_consumers.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Census · fixtures/workshop_project/zony_proektnyj_reestr_177/reference.py --context-missing · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh --repo . contracts/177-zones-proektnyj-reestr.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери выше, отдельные check_sdacha --run и pre_critic; CI подключает orchestrator после реализации · - · -
- К-02 · чисто · вход: неизменённые R-0330/m3131, план Сѡ1 и контракт; sourceCanon станции не объявлен · - · -
- К-03 · чисто · вход: canonical zones_load и высшие frozen-блобы через reference.py --context-missing; 228/1 и 228/2 не правятся · - · -
- К-04 · чисто · вход: дельта только внутри семьи fixtures 177; production, контракт, реестры и CI не изменены · - · -
- К-05 · чисто · вход: неизменённые команды критериев contracts/177-zones-proektnyj-reestr.md; живая приёмка не объявлена выполненной · - · -
- К-06 · чисто · вход: run переводит timeout/exec 126,127/сигнал/синтаксис в NOT_IMPLEMENTED rc 2; Git setup не считается красной клеткой · - · -
- К-07 · чисто · вход: --model запускает настоящий check_zones, API Bash, Git и jq; все честные варианты проходят полный набор · - · -
- К-08 · чисто · вход: --stabs ловит no-cache/no-negative-cache и отдельные лишние Git/jq через RESULT_CACHE; cache-sha-only/cache-profile-only через RESULT_RC · - · -
- К-09 · чисто · вход: прежние клетки сохранены; четыре api-cache-* проверяют разрешение/отказ, смену профиля и корня · - · -
- К-10 · чисто · вход: rc/точные FAIL-пары и пустой stdout; trace2 настоящего Git и прозрачная exec-обёртка настоящего jq наблюдают старты · - · -
- К-11 · чисто · вход: ожидаемые rc и нулевая дельта задаются до вызова; снимки принадлежат проверке; historical.json имеет immutable Git hash и SHA256 в source.json · - · -
- К-12 · чисто · вход: TSV-парсер 228 не дублируется; trace2 читает стандартный json; Git/jq настоящие; bash -n/shellcheck/Python AST — штатные инструменты · - · -
- К-13 · н/п · секреты не вводятся и не передаются; только fixture-профили и данные · - · -
- К-14 · чисто · вход: --model/--stabs включают полный HONEST_DOUBLE_JQ и HONEST_CONTEXT_KEY; первая обработка не ограничена числом Git/jq, на повторе требуется дельта (0,0,0) · - · -
- К-15 · чисто · вход: --catalog и независимый AST-подсчёт сверяют source.json; исторические данные неизменны; census 206 frozen/68 пересечений · - · -
- К-16 · чисто · вход: рисковый класс и модель угроз контракта не изменены; Git/PATH/uid доверенные, repoId не аутентификация · - · -
- К-17 · н/п · станционный предмет без продуктовой модели 188 и новых операций продукта · - · -

## Дельта

- К-14 · клетка · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --model · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --stabs · 0 · 0

Б-1 Crit177b, вызов 2/2, OBJECT ac9eec3703ff3444c5dcdda6ff0622744dd9eba4.
Вердикт /tmp/dev-harness-verify/s2-crit177-v1-fail-2.md прочитан целиком;
внешний файл не выдаётся за закоммиченный ПРЕДЫДУЩИЙ ВЕРДИКТ.

Способ — клетка: исправлен ложный красный без изменения инварианта 5.
Канон формата не доказывает отсутствие повторных процессов; снятие обещания
и изменение допустимого риска не входят в полномочия этой дельты.
Bash снимает накопленные trace2/jq-счётчики после каждого запроса.
Проверка сравнивает снимки непосредственно до и после повторного запроса:
прирост git/git_show/jq равен (0,0,0). На первом запросе каждого контекста
нужен хотя бы один настоящий git show; точное число Git/jq не предписано.
В контекстных клетках повтор — третий запрос после смены профиля/корня;
ожидаемые rc [0,1,1] сохранены. Init выполняется вне наблюдаемых запросов.

Новые предикаты предъявлены по классу: no-cache и сосед no-negative-cache
красят дельту; отдельные extra-git-repeat и extra-jq-repeat красят каждый
счётчик. Отсутствие git show наблюдается в production api-cache-denied.
Честные эквиваленты — двухjq-конвейер критика и полный контекстный ключ
без сброса массива при init — зелёные во всех клетках, не только cache.
Связи мутантов задаёт build.py:MUTATIONS. Новых дверей/обязательств нет.

## Красное-до и зелёное-после

Было: сырой вывод из вердикта Crit177b (не перепрогонялся):

```
KRASNO api-cache-repeat RESULT_CACHE: expected_git=1 expected_jq=1 git=1 git_show=1 jq=2
KRASNO api-cache-denied RESULT_CACHE: expected_git=1 expected_jq=1 git=1 git_show=1 jq=2
KRASNO api-cache-profile RESULT_CACHE: expected_git=2 expected_jq=2 git=2 git_show=2 jq=4
KRASNO api-cache-root RESULT_CACHE: expected_git=2 expected_jq=2 git=2 git_show=2 jq=4
EQUIVALENT_FULL KLETKI=35 KRASNYE=4
rc=1
```

Стало, W --model, фрагмент полного HONEST_DOUBLE_JQ:

```
ZELENO api-cache-repeat rcs=[0, 0] before=(1, 1, 2) after=(1, 1, 2) repeat_delta=(0, 0, 0) (git,git_show,jq)
ZELENO api-cache-denied rcs=[1, 1] before=(1, 1, 2) after=(1, 1, 2) repeat_delta=(0, 0, 0) (git,git_show,jq)
ZELENO api-cache-profile rcs=[0, 1, 1] before=(2, 2, 4) after=(2, 2, 4) repeat_delta=(0, 0, 0) (git,git_show,jq)
ZELENO api-cache-root rcs=[0, 1, 1] before=(2, 2, 4) after=(2, 2, 4) repeat_delta=(0, 0, 0) (git,git_show,jq)
HONEST_DOUBLE_JQ KLETKI=35 KRASNYE=0
HONEST_CONTEXT_KEY KLETKI=35 KRASNYE=0
rc=0
```

W --stabs: исходная reference и оба честных варианта проходят 35/0 ДО мутантов.
Адресные результаты:

```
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
STABS=18 ZHIVYH=0
rc=0
```

Отдельный полный проход исходной мутации Crit177 вызова 1 (`if true; then`):

```bash
python3 -B -c 'import sys;sys.path.insert(0,"fixtures/workshop_project/zony_proektnyj_reestr_177");import probe;probe.SCRATCH.mkdir(parents=True,exist_ok=True);m=next(m for m in probe.build.MUTATIONS if m[0]=="no-cache");r=probe.suite(probe.ROOT,True,mutation=m);red=sum(not x[0] for x in r.values());print("MUTANT_CACHE KLETKI=%s KRASNYE=%s"%(len(r),red));sys.exit(int(red!=0))'
```

```
KRASNO api-cache-repeat RESULT_CACHE: before=(1, 1, 1) after=(2, 2, 2) repeat_delta=(1, 1, 1) (git,git_show,jq)
KRASNO api-cache-denied RESULT_CACHE: before=(1, 1, 1) after=(2, 2, 2) repeat_delta=(1, 1, 1) (git,git_show,jq)
KRASNO api-cache-profile RESULT_CACHE: before=(2, 2, 2) after=(3, 3, 3) repeat_delta=(1, 1, 1) (git,git_show,jq)
KRASNO api-cache-root RESULT_CACHE: before=(2, 2, 2) after=(3, 3, 3) repeat_delta=(1, 1, 1) (git,git_show,jq)
MUTANT_CACHE KLETKI=35 KRASNYE=4
rc=1
```

W --repo . (production ещё без реализации):

```
KRASNO api-cache-repeat RESULT_RC: expected=[0, 0] actual=[1, 1]
KRASNO api-cache-denied RESULT_CACHE: missing_git_show query=1 counts=(0, 0, 0)
KRASNO api-cache-profile RESULT_RC: expected=[0, 1, 1] actual=[1, 1, 1]
KRASNO api-cache-root RESULT_RC: expected=[0, 1, 1] actual=[1, 1, 1]
KLETKI=35 KRASNYE=15
rc=1
```

W --catalog и независимый подсчёт без импорта cells/MUTATIONS:
ast.parse нашёл literal return cells и элементы присваиваний MUTATIONS,
HONEST_CONTROLS; пятое поле каждого стаба сверено с клетками, числа с source.json.

```
KLETKI=35 STABS=18 BINDINGS=18
rc=0
AST_CENSUS KLETKI=35 STABS=18 BINDINGS=18 CACHE_CELLS=4 CACHE_STABS=6 HONEST_CONTROLS=2
rc=0
SYNTAX rc=0
rc=0
FROZEN_CONTRACTS 206 INTERSECTIONS 68
rc=0
```

Было 35/16/16, стало 35/18/18 (клетки/стабы/связи); честных вариантов
в HONEST_CONTROLS стало 2. Исторические данные/SHA256 не менялись.

## Граница предъявления и процесс

Не проверены: production после implementer, соседние батареи после cutover,
живой Complior-agent/ядро 11↔кандидат, отдельная owner-строка readiness,
подключение CI и done/тег ядра 12. Push не выполняется архитектором.
Новых отказов продукта вне задания не обнаружено.
Процессное наблюдение: точный суммарный счётчик первой обработки подменил
обещание отсутствия повторного вычисления устройством reference. Закрыто
дельтой между запросами и постоянными честными контролями до мутантов.
Запись А-NN — только orchestrator в main, не в этой wip.

## Итог последовательных дверей

Первый check_sdacha --run отказал на строке Census: алфавит листа допускает
`bash <файл> | <файл>`, но не `python3 <файл>`. Команда строки исправлена
на прямой запуск существующего executable reference.py; смысл проверки тот же.
После исправления двери выполнялись строго по одной:

```
bash scripts/check_sdacha.sh . contracts/177-zones-proektnyj-reestr.md --run
СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=2)
rc=0
SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/177-zones-proektnyj-reestr.md
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=2
  ok   гейт трека: 
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
КРИТИК: дверь зелёная
rc=0
bash scripts/check_consumers.sh . contracts/177-zones-proektnyj-reestr.md
rc=0
bash scripts/check_precision_gate.sh . contracts/177-zones-proektnyj-reestr.md
OK
rc=0
```
