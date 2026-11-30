# Сдача 168 — v+1, станционный индекс

Кандидат: wip/168/v5/architect от 7938cff8d01b38e2febccfd172afe6c95cd6fbac.
Основание: R-0369, вариант (iii); строка разрешения скопирована из тела 175a131a0.
Эта пачка добавляет только указатель СДАЧА и этот лист. Production, клетки,
стабы, seed, реестры и CI не меняются. «После» ниже — модель переходов Python,
НЕ реализованный production и НЕ доказательство публичного зелёного cutover.

Все команды запускаются из корня своей копии, последовательно. Перед запуском
экспортируются TMPDIR=<абсолютный корень копии>/fixtures/workshop_project/izveshchenie_168/.tmp-168e,
PYTHONDONTWRITEBYTECODE=1 и
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck;
каталог TMPDIR создаётся внутри копии. Каждый внешний прогон батареи/двери:
`env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL`.
Внутри листа команды наследуют это окружение; check_sdacha сам ставит
SDACHA_OKRUG=1 для разрыва рекурсии с pre_critic.

## Двери

- Красное production до cutover · bash fixtures/workshop_project/izveshchenie_168/red_izveshchenie_168.sh --repo . · 1 · 1
- Модель · bash fixtures/workshop_project/izveshchenie_168/red_izveshchenie_168.sh --model · 0 · 0
- Стабы · bash fixtures/workshop_project/izveshchenie_168/red_izveshchenie_168.sh --stabs · 0 · 0
- Сосед 095 · bash fixtures/_krasnye_095.sh . · 0 · 0
- Сосед 161 · bash fixtures/workshop_project/proektnaja_raskladka_161/red_proektnaja_raskladka_161.sh --repo . · 0 · 0
- Сосед 166 · bash fixtures/workshop_project/model_choice_166/red_model_choice_166.sh --repo . · 0 · 0
- Спецификация · bash scripts/check_spec_ready.sh . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md · 0 · 0
- Проводка-грамматика · bash scripts/check_provodka.sh --grammar . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md · 0 · 0
- Потребители — известный отказ старого окна · bash scripts/check_consumers.sh . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md · 1 · 1
- Precision · bash scripts/check_precision_gate.sh . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh --repo . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md · 0 · 0

Первый check_sdacha остановился на строке Потребители: фактический rc 1,
а не предположенный 0. Прямой запуск дал:

```
потребители 116: писатель scripts/done_contract.sh изменён, потребитель scripts/check_spec_ready.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы
rc=1
```

Это открытый отказ существующего frozen..HEAD окна, не зелёная верификация
потребителей. Обязательные двери этой задачи — check_sdacha, pre_critic и
check_charter — не подменены. Включённый для полноты карты consumers остаётся
красным и отражён своим фактическим rc; добавление ПОТРЕБИТЕЛЬ/census в контракт
вне разрешённой здесь единственной строки СДАЧА. Устранение перед freeze/land
передаётся orchestrator; никакая дверь/порог этой пачкой не меняется.

## Карта классов

- К-01 · чисто · вход: последовательные двери выше; отдельные check_sdacha --run и SDACHA_OKRUG=1 pre_critic; полная проводка до done остаётся обязанностью orchestrator · - · -
- К-02 · чисто · вход: R-0369 и 175a131a0; вариант (iii), начальное заполнение индекса и первый ack до ленда не объявлены исполненными · - · -
- К-03 · чисто · вход: frozen/contracts/168/1 сопоставлен с 7938cff8d; дельта ниже, 095/161/166 запускаются без изменения их клеток · - · -
- К-04 · чисто · вход: в этой пачке только contracts/168-izveshchenie-proektov-o-mekhanizmakh.md и fixtures/workshop_project/izveshchenie_168/SDACHA.md, оба в зоне architect · - · -
- К-05 · чисто · вход: команды приёмки контракта сохранены; rc 1 production до cutover отличён от rc 0 модели; CI/done не выданы за выполненные · - · -
- К-06 · чисто · вход: baseline содержит точные NOT_IMPLEMENTED для неопределимого предмета ленда и сравнение с ожидаемым rc 0; это наблюдаемый дефект субъекта Б-1, не успех ловли стаба и не отсутствие рантайма · - · -
- К-07 · чисто · вход: --repo вызывает настоящие Bash/Git/публичные двери; --model проверяет только переходы Python, достижимость нового production остаётся приёмкой implementer · - · -
- К-08 · чисто · вход: --stabs, ZHIVYH 0; привязка каждой обманки к своему входу задаётся кодом probe.py/regressions.py/index_cases.py · - · -
- К-09 · чисто · вход: Б-1: два писателя × две формы ветки × used/unused и два brief; Б-2: семь registered brief, два station writer × четыре состояния индекса, registered project land · - · -
- К-10 · чисто · вход: --repo сверяет rc, NOTICE внутри точных ограничителей, пустой stdout при отказе и snapshot Git; --model не подменяет это свидетельство · - · -
- К-11 · чисто · вход: records и tuples ожиданий сняты в память до вызова; subject не перечитывается как источник ожидания после запуска · - · -
- К-12 · чисто · вход: NOTICE сверяется полными строками; профиль/пути даёт существующий World 161; новый парсер формата этой пачкой не введён · - · -
- К-13 · н/п · секреты не добавляются; синтетические проектные профили и Git-миры · - · -
- К-14 · чисто · вход: --model сохраняет положительные registered ack=0/3 без usage, чужой/битый локальный usage, header-only индекс, unused land и незарегистрированный brief · - · -
- К-15 · чисто · вход: независимый AST-подсчёт ниже против двух разных потоков вывода --model/--stabs; уникальные имена не смешаны с числом привязок · - · -
- К-16 · чисто · вход: обычный класс, граница полноты индекса и человеческого прочтения сохранена; отдельная сверка станции не выдана за автоматическую · - · -
- К-17 · н/п · предмет станции без продуктовой модели 188; новых операций продукта нет · - · -

## Дельта

- К-08 · клетка · bash fixtures/workshop_project/izveshchenie_168/red_izveshchenie_168.sh --stabs · 0 · 0
- К-14 · клетка · bash fixtures/workshop_project/izveshchenie_168/red_izveshchenie_168.sh --model · 0 · 0

Б-1/Б-2 — имена входных блоков задачи, не утверждение о новом вердикте.
Единственный локальный critic 168 v1 — исторический accept без карты 193;
он не предъявляется как новая карта/последний FAIL фазы v+1.

Против frozen/contracts/168/1 (команда: `git diff --no-ext-diff frozen/contracts/168/1 7938cff8d -- contracts/168-izveshchenie-proektov-o-mekhanizmakh.md`):

§1: для registered единственный источник used — станционный индекс, локальный
usage не читается/не сверяется. Header-only — явный ноль, absent/zero-byte/malformed
— rc 2 NOT_IMPLEMENTED. Registered без ack — rc 1 NOTICE_ACK_INVALID.
Unregistered без обоих файлов — пустая ограниченная секция. Добавлены переход
с первоначальной станционной сверкой и первым продуктовым ack до ленда,
статическая карта путей/зон продуктов и её явно непройденная живая граница.

§2: пересечение берётся с used (§1), а отказ невалидного usage относится к
выбранному источнику, не локальному файлу registered. §3: запись требуется для
изменённого script из used (§1), не только из проектной декларации. Граница
и НЕ ЗАЩИЩАЕТ: полноту индекса относительно реальных вызовов механизм не
доказывает; отдельную сверку ведёт станционный orchestrator. Критерий дополнен
registered/index сценариями. Append-only журнал, грамматика, отдельный ack,
Git-диапазон done, прежние секции и запрет auto-ack не менялись.

Эта сдача поверх входного tip добавляет одну строку СДАЧА до §Существующее;
других изменений текста контракта нет. Проверяющие предикаты не изменены.

## Независимый счёт

AST разбирается без импорта функций батареи. В probe.py берутся длины literal
cases в honest и stabs; в regressions.py разворачиваются литеральные writer и
BRANCHES и число yield; в index_cases.py — literal brief-кортежи, ключи
INDEX_STATES и два writer. Уникальные имена мутантов считаются отдельно.
Первая попытка ast.literal_eval всего INDEX_STATES отказала на ссылке HEADER;
исправление меры читает только literal keys, не выполняя код субъекта.

```
AST_CENSUS BASE_CELLS=9 B1_CELLS=10 B2_CELLS=16 MODEL_CELLS=35 STAB_BINDINGS=35 UNIQUE_STABS=23
STABS=accept_absent,accept_malformed,accept_zero-byte,ack_zero_default,all_old,all_projects,allow_missing,done_only,eager_contract,empty_brief,land_only,last_only,local_usage_source,registered_ack_default,registered_silence,reject_explicit_zero,reject_registered,require_registered_usage,require_toy_usage,skip_registered_land,skip_used,truncated,validate_registered_usage
rc=0
```

Это счёт модельных сценариев и привязок, НЕ число всех assert публичного --repo:
real_world содержит дополнительные проверки побочного эффекта/тега и условную
позитивную пару. Вторая мера — stdout --model (строки с суффиксом ` ok`) и
--stabs (строки `STAB … caught:`); число уникальных имён берётся из этого
вывода отдельно. Короткий повторимый независимый AST-срез:

```python
import ast
from pathlib import Path
p = Path('fixtures/workshop_project/izveshchenie_168')
trees = {n: ast.parse((p / n).read_text()) for n in ('probe.py', 'regressions.py', 'index_cases.py')}
def function(n, name):
    return next(x for x in trees[n].body if isinstance(x, ast.FunctionDef) and x.name == name)
def cases(f):
    return next(x.value for x in f.body if isinstance(x, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == 'cases' for t in x.targets)).elts
base = len(cases(function('probe.py', 'honest')))
stubs = len(cases(function('probe.py', 'stabs')))
r = function('regressions.py', 'regression_cases')
writers = next(x for x in r.body if isinstance(x, ast.For))
branches = next(x for x in trees['regressions.py'].body if isinstance(x, ast.Assign)
                and any(isinstance(t, ast.Name) and t.id == 'BRANCHES' for t in x.targets)).value
inner = next(x for x in writers.body if isinstance(x, ast.For))
b1 = len(writers.iter.elts) * len(branches.elts) * sum(isinstance(x, ast.Yield) for s in inner.body for x in ast.walk(s))
b1 += sum(isinstance(s, ast.Expr) and isinstance(s.value, ast.Yield) for s in r.body)
i = function('index_cases.py', 'index_cases')
loops = [s for s in i.body if isinstance(s, ast.For)]
states = next(x.value for x in trees['index_cases.py'].body if isinstance(x, ast.Assign)
              and any(isinstance(t, ast.Name) and t.id == 'INDEX_STATES' for t in x.targets))
b2 = len(loops[0].iter.elts) + len(loops[1].iter.elts) * len(states.keys) + sum(isinstance(s, ast.Expr) and isinstance(s.value, ast.Yield) for s in i.body)
print(base, b1, b2, base + b1 + b2, stubs + b1 + b2)
```

## Было production / стало в модели

Сырые фрагменты --repo . на входном production (rc=1); строки не исправлялись
для зелени. Б-1:

```
land_agent unused wip/int-999/architect KRASNO: rc=2 stdout='' stderr='NOT_IMPLEMENTED: предмет контракта приземления не определён (профиль/заморозка)\n' expected=(0, '')
land_agent unused fix/notice-168 KRASNO: rc=2 stdout='' stderr='NOT_IMPLEMENTED: предмет контракта приземления не определён (профиль/заморозка)\n' expected=(0, '')
land_project unused wip/int-999/architect KRASNO: rc=2 stdout='' stderr='land project ОТКАЗ: NOT_IMPLEMENTED: предмет контракта приземления не определён (профиль/заморозка)\n' expected=(0, '')
land_project unused fix/notice-168 KRASNO: rc=2 stdout='' stderr='land project ОТКАЗ: NOT_IMPLEMENTED: предмет контракта приземления не определён (профиль/заморозка)\n' expected=(0, '')
```

Б-2, зелёные пары и отдельный контроль эффекта того же --repo:

```
BRIEF registered missing ack valid usage ok rc=1
station_land index header-only ok rc=0
station_done index header-only ok rc=0
LAND registered no local usage missing record ok rc=1
station_land index absent MUTATED_GIT
station_land index absent KRASNO: rc=0 stdout='Deleted branch wip/168/architect (was 8a75742).\nLANDED main=b5ecb8bd0b09c3053c1f9a12ac82255f5b079c7b branch=wip/168/architect\n' stderr='' expected=(2, 'NOT_IMPLEMENTED')
station_done index absent MUTATED_GIT
station_done index absent KRASNO: rc=0 stdout='' stderr='' expected=(2, 'NOT_IMPLEMENTED')
```

Остальные registered brief и zero-byte/malformed в том же прогоне также красны;
полный вывод содержит профильные временные абсолютные пути. Ни один этот
отказ не объявляется исправленным листом сдачи.

Стало в --model (сырой фрагмент, полный прогон rc=0):

```
land_agent unused wip/int-999/architect ok
land_agent used missing wip/int-999/architect ok
land_agent unused fix/notice-168 ok
land_agent used missing fix/notice-168 ok
land_project unused wip/int-999/architect ok
land_project used missing wip/int-999/architect ok
land_project unused fix/notice-168 ok
land_project used missing fix/notice-168 ok
BRIEF unregistered missing usage ack ok
BRIEF registered valid usage ack ok
BRIEF registered missing usage ack ok
BRIEF registered ack zero no usage ok
BRIEF registered ack latest no usage ok
BRIEF registered foreign local usage ok
BRIEF registered malformed local usage ok
BRIEF registered invalid ack no usage ok
BRIEF registered missing ack valid usage ok
station_land index header-only ok
station_land index absent ok
station_land index zero-byte ok
station_land index malformed ok
station_done index header-only ok
station_done index absent ok
station_done index zero-byte ok
station_done index malformed ok
LAND registered no local usage missing record ok
rc=0
```

--stabs, сырой фрагмент (полный прогон rc=0):

```
STAB eager_contract caught: land_agent unused wip/int-999/architect
STAB skip_used caught: land_agent used missing wip/int-999/architect
STAB require_toy_usage caught: BRIEF unregistered missing usage ack
STAB reject_registered caught: BRIEF registered valid usage ack
STAB registered_silence caught: BRIEF registered missing usage ack
STAB require_registered_usage caught: BRIEF registered ack zero no usage
STAB require_registered_usage caught: BRIEF registered ack latest no usage
STAB local_usage_source caught: BRIEF registered foreign local usage
STAB validate_registered_usage caught: BRIEF registered malformed local usage
STAB registered_silence caught: BRIEF registered invalid ack no usage
STAB registered_ack_default caught: BRIEF registered missing ack valid usage
STAB reject_explicit_zero caught: station_land index header-only
STAB accept_absent caught: station_land index absent
STAB accept_zero-byte caught: station_land index zero-byte
STAB accept_malformed caught: station_land index malformed
STAB reject_explicit_zero caught: station_done index header-only
STAB accept_absent caught: station_done index absent
STAB accept_zero-byte caught: station_done index zero-byte
STAB accept_malformed caught: station_done index malformed
STAB skip_registered_land caught: LAND registered no local usage missing record
ZHIVYH 0
rc=0
```

## Граница и процесс

Не проверены: production после implementer; живые продуктовые ack/новые зоны
back/mob; первоначальное заполнение станционного индекса; CI-подключение,
полная проводка до done и сам done. Исторический V2-PREDLOZHENIE.md остаётся
предложением до слова владельца; текущий смысл — контракт и R-0369.

Процессное наблюдение: v+1 старого frozen автоматически вооружает дверь 193,
хотя у исторического контракта не было листа. Исправление — явный указатель и
лист, без изменения двери или клеток. Общий журнал А-NN только в main;
эта wip его не изменяет. Нового класса дефекта продукта вне входных Б-1/Б-2
этой узкой пачкой не установлено.

## Итог обязательных дверей

После исправления заявленного rc consumers, без изменения его поведения,
последовательно выполнены:

```
bash scripts/check_sdacha.sh . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md --run
СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=2)
rc=0
SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/168-izveshchenie-proektov-o-mekhanizmakh.md
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=1
  ok   гейт трека: 
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
КРИТИК: дверь зелёная
rc=0
```

Формулировки «модель угроз красна»/«проводка красна» выше — буквальный stdout
действующего pre_critic при rc 0; лист не переименовывает их в иной результат.
095/161/166, spec-ready, grammar и precision выполнены самой дверью листа,
не объявлены отдельными новыми ручными прогонами. check_charter выполняется
после коммита со строкой РАЗРЕШИЛ; его сырой результат — в докладе на HEAD.
