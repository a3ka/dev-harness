# Сдача 177 — проектный источник check_zones

Кандидат: ветка wip/177/v2/architect, вход ba8fd82ee7a5618709fab96fcd10557f2e324151, база reference 51c1c391861e40c05653ea29f2043ef62fdffe0b.
Production не менялся; честное после — reference, не уже установленное ядро 12.
TMPDIR задания /tmp/dev-harness-verify; собственные миры батареи — tmp/zony177 внутри копии.
Pinned shellcheck: /home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.

## Двери

- Модель · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --model · 0 · 0
- Стабы · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --stabs · 0 · 0
- Каталог · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --catalog · 0 · 0
- Синтаксис · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --sintaksis · 0 · 0
- Красное-до · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --repo . · 1 · 1
- Спецификация · bash scripts/check_spec_ready.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Проводка-грамматика · bash scripts/check_provodka.sh --grammar . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Потребители · bash scripts/check_consumers.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Census · fixtures/workshop_project/zony_proektnyj_reestr_177/reference.py --context-missing · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh --repo . contracts/177-zones-proektnyj-reestr.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери выше, отдельные check_sdacha --run и pre_critic; CI подключает orchestrator после реализации · - · -
- К-02 · чисто · вход: R-0330/m3131, план Сѡ1, §Существующее/предмет/живая приёмка контракта; sourceCanon станции не объявлен · - · -
- К-03 · чисто · вход: canonical zones_load плюс живые высшие frozen-блобы в reference.py --context; 228/2 существует вопреки исходной ссылке только на 228/1, оба текста не правятся · - · -
- К-04 · чисто · вход: ЗОНА architect охватывает только новый контракт и семью; production/CI чужими исполнителями · - · -
- К-05 · чисто · вход: каждый критерий имеет rc-команду; живой этап до ядра 12 не выдан за выполненный · - · -
- К-06 · чисто · вход: run переводит timeout/exec 126,127/сигнал/синтаксис в NOT_IMPLEMENTED rc 2; Git setup не засчитывается как красная клетка · - · -
- К-07 · чисто · вход: --model и --stabs запускают настоящий check_zones, API Bash и настоящий Git; профиль соответствует существующему profile_resolver · - · -
- К-08 · чисто · вход: MUTATIONS build.py; no-cache и no-negative-cache наблюдаются отдельными RESULT_CACHE по настоящим Git/jq, cache-sha-only и cache-profile-only — RESULT_RC при смене профиля и корня в одном Bash · - · -
- К-09 · чисто · вход: listed/unlisted, два источника/конфликты, absent/empty/invalid, чужая/отсутствующая историческая область, две двери зон; грамматика TSV остаётся предметом 228 · - · -
- К-10 · чисто · вход: CLI судит rc и точные самостоятельные FAIL-пары; зелёный rc с FAIL запрещён; API stdout пуст; HEAD/реестры проверяются против памяти до вызова · - · -
- К-11 · чисто · вход: ожидаемые rc/пары/байты сняты в память до субъекта; historical.json имеет immutable Git hash и отдельный SHA256 в source.json · - · -
- К-12 · чисто · вход: TSV-парсер 228 не дублируется; JSON читает jq; Git-объекты строит Git; bash -n/shellcheck/Python AST — штатные инструменты; зоны через zones_load · - · -
- К-13 · н/п · секреты не вводятся и не передаются; в миры попадают только fixture-профили/данные · - · -
- К-14 · чисто · вход: зелёные пары api-listed/api-local/api-mint/api-duplicate/api-local-conflict/api-station-conflict/station-cli и точное нестандартное JSON-имя api-repo-newline-exact против соответствующих запрещённых соседей · - · -
- К-15 · чисто · вход: --catalog проверяет source.json по живому списку cells/MUTATIONS и размерам historical.json; capture-history печатает 7 SHA/58 строк/15 объектов; census --context перечисляет 206 frozen и 68 межавторских пересечений · - · -
- К-16 · чисто · вход: рисковый класс — права авторов; доверенные Git/установка/uid и неаутентифицированность repoId прямо ограничены, ловцы названы · - · -
- К-17 · н/п · станционный предмет без продуктовой модели 188, без новых операций продукта · - · -

## Дельта

- К-08 · клетка · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --stabs · 0 · 0

Б-1 Crit177, вызов 1/2, OBJECT ba8fd82ee7a5618709fab96fcd10557f2e324151.
Входной вердикт: /tmp/dev-harness-verify/s2-crit177-v1-fail.md (прочитан целиком).
Вердикт не находится в HEAD под verdicts/critic/; абсолютный внешний путь не
выдаётся за закоммиченный ПРЕДЫДУЩИЙ ВЕРДИКТ.

Способ — клетка: существующий Git trace2 даёт структурные события запуска
настоящего Git; прозрачная jq-обёртка считает старты и exec передаёт неизменные
argv/потоки/rc настоящему jq. Проверяется эффект, не устройство массива.
Канон одного формата/статическая граница не доказывают отсутствие повторного
вычисления; снятие обещания инварианта 5 не входит в полномочия исправления.
Контракт/production не изменены.

api-cache-repeat: два разрешённых запроса одного SHA/пути, один Bash и один init;
api-cache-denied: два отказа чужому текущему repoId, также один init.
Мутация критика no-cache и сосед no-negative-cache красят соответственно
RESULT_CACHE. api-cache-profile меняет только текущий профиль того же корня
и повторяет init; api-cache-root меняет только корень при прежнем текущем repoId
на обычный Git-репозиторий без санкционированного объекта и повторяет init.
Обе контекстные клетки требуют [0, 1, 1], а не старый кешированный [0, 0, 0].
cache-sha-only сохраняет кеш на любом init; cache-profile-only сбрасывает его
лишь при смене repoId, игнорируя смену Git-корня. Каждый привязан в build.py
ровно к входу, где его дефект наблюдаем.

## Наблюдаемое красное и честное после

До реализации, W --repo .:

```
KLETKI=35 KRASNYE=15
rc=1
```

Именованные красные: cli-listed, cli-unlisted, cli-readiness-denied,
cli-readiness-allowed, cli-invalid, api-listed, api-invalid, api-mint,
historical-seven, api-local-conflict, api-repo-newline-exact и четыре api-cache-*.
CLI до исправления не применяет семь станционных строк; api-invalid получает
«нет разрешения» вместо ошибки второго источника. readiness-негатив до исправления
красен множеством лишних FAIL, а не своим закономерным отказом; честная модель
оставляет ровно одну требуемую пару. repoId сравнивается каноническими JSON-строками,
чтобы command substitution не обрезал значимый LF внутри значения; честное такое
имя остаётся допустимым, чужое соседнее не амнистируется.

Честный контроль внутри W --stabs:

```
KLETKI=35 KRASNYE=0
STABS=16 ZHIVYH=0
rc=0
```

Все связи предъявлены отдельно после честного контроля. --catalog:

```
KLETKI=35 STABS=16 BINDINGS=16
rc=0
```

Не проверены и не объявляются выполненными: production после implementer,
регресс соседних батарей после cutover, живой Complior-agent/ядро 11↔кандидат,
отдельная owner-строка readiness, подключение CI и done/тег ядра 12.


## Б-1: сырые различающие результаты

Было — вывод Crit177 на входном ba8fd82 (повторно не прогонялся):

```
MUTANT_CACHE KLETKI=31 KRASNYE=0
rc=0
rc 0 git_show_count 2
```

Стало — та же замена условия на `if true; then` в материальной reference.
Команда полного прохода:

```bash
python3 -B -c 'import sys;sys.path.insert(0,"fixtures/workshop_project/zony_proektnyj_reestr_177");import probe;m=next(m for m in probe.build.MUTATIONS if m[0]=="no-cache");probe.SCRATCH.mkdir(parents=True,exist_ok=True);r=probe.suite(probe.ROOT,True,mutation=m);red=sum(not x[0] for x in r.values());print("MUTANT_CACHE KLETKI=%s KRASNYE=%s"%(len(r),red));sys.exit(int(red!=0))'
```

```
KRASNO api-cache-repeat RESULT_CACHE: expected_git=1 expected_jq=1 git=2 git_show=2 jq=2
KRASNO api-cache-denied RESULT_CACHE: expected_git=1 expected_jq=1 git=2 git_show=2 jq=2
KRASNO api-cache-profile RESULT_CACHE: expected_git=2 expected_jq=2 git=3 git_show=3 jq=3
KRASNO api-cache-root RESULT_CACHE: expected_git=2 expected_jq=2 git=3 git_show=3 jq=3
MUTANT_CACHE KLETKI=35 KRASNYE=4
rc=1
```

Честное после, `W --model`:

```
ZELENO api-cache-repeat rcs=[0, 0] git_show=1 jq=1
ZELENO api-cache-denied rcs=[1, 1] git_show=1 jq=1
ZELENO api-cache-profile rcs=[0, 1, 1] git_show=2 jq=2
ZELENO api-cache-root rcs=[0, 1, 1] git_show=2 jq=2
KLETKI=35 KRASNYE=0
rc=0
```

Старты считаются только внутри запросов owner_override_has: инициализация
контекста отдельно не ограничивается числом jq/Git. trace2 JSON разбирается
стандартным json, `start.argv` проверяется структурно; считаются и лишние
Git-команды, не только show. Счётчик jq не читает данные профиля/ожидания субъекта.
Ожидаемые rc и числа определены до запуска Bash.

Адресные соседи, `W --stabs` (честный контроль 35/0 предшествует стабам):

```
KRASNO api-cache-denied RESULT_CACHE: expected_git=1 expected_jq=1 git=2 git_show=2 jq=2
POJMAN no-negative-cache api-cache-denied
KRASNO api-cache-profile RESULT_RC: expected=[0, 1, 1] actual=[0, 0, 0]
POJMAN cache-sha-only api-cache-profile
KRASNO api-cache-root RESULT_RC: expected=[0, 1, 1] actual=[0, 0, 0]
POJMAN cache-profile-only api-cache-root
STABS=16 ZHIVYH=0
rc=0
```

Отдельное предъявление каждому счётчику: после успешного
`__owner_project_match "$sha" || continue` добавлялся вызов соответственно
`jq -n null >/dev/null` либо `git -C "$ROOT" rev-parse --verify HEAD >/dev/null`.
Вызовы: `probe.suite(probe.ROOT, True, ["api-cache-repeat"], mutation)`;
процесс возвращал 1 при любой красной клетке:

```
KRASNO api-cache-repeat RESULT_CACHE: expected_git=1 expected_jq=1 git=1 git_show=1 jq=3
rc=1
KRASNO api-cache-repeat RESULT_CACHE: expected_git=1 expected_jq=1 git=3 git_show=1 jq=1
rc=1
```

Честная эквивалентная реализация НЕ сбрасывает массив при init, но индексирует
его полным `cache_key="$ROOT|$__OWNER_PROJECT_ID|$1"` вместо одного SHA.
Та же четвёрка проверяет функциональный эффект и кеш, не требует именно сброса:

```
ZELENO api-cache-repeat rcs=[0, 0] git_show=1 jq=1
ZELENO api-cache-denied rcs=[1, 1] git_show=1 jq=1
ZELENO api-cache-profile rcs=[0, 1, 1] git_show=2 jq=2
ZELENO api-cache-root rcs=[0, 1, 1] git_show=2 jq=2
HONEST_CONTEXT_KEY KLETKI=4 KRASNYE=0
rc=0
```

Независимый пересчёт, не через импорт/len cells и MUTATIONS: стандартный
`ast.parse` нашёл literal return функции cells и элементы присваивания MUTATIONS,
сосчитал связи по пятому полю каждого tuple и сравнил с source.json:

```
AST_CENSUS KLETKI=35 STABS=16 BINDINGS=16 CACHE_CELLS=4 CACHE_STABS=4
rc=0
```

Итого было 31/12/12, стало 35/16/16 (клетки/стабы/связи).
Исторические данные и их SHA256 не менялись.

## Итог последовательных дверей исправления

Все двери выполнялись по одной, не одновременно. Финальный check_sdacha --run
после уточнения api-cache-root (полный профиль/слой и независимый первый commit,
не пустой каталог вместо проекта) заново выполнил команды листа с ожидаемыми rc:

```
СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=1)
rc=0
```

Отдельно после него:

```
SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/177-zones-proektnyj-reestr.md
КРИТИК: дверь зелёная
rc=0
bash scripts/check_consumers.sh . contracts/177-zones-proektnyj-reestr.md
rc=0
bash scripts/check_precision_gate.sh . contracts/177-zones-proektnyj-reestr.md
OK
rc=0
```

## Процессное наблюдение

Н-85 отказал Python-пробе с текстовой мутацией и неявным cwd до исполнения;
другие вызовы той же копии ранее принимались. Отказ доложен Main.
Закрыто явным абсолютным cwd той же собственной копии (без смены маршрута,
git-origin или обхода гарда); повторная проба дала HONEST_CONTEXT_KEY 4/0.
Для журнала А-NN запись возможна только orchestrator в main, не в этой wip.
Новых отказов продукта вне Б-1 не обнаружено.

