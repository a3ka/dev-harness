РЕШЕНИЕ
OBJECT=10250ffd9087ae8df244fbfee5fcbb49d7497e3f
СУД: repo=dev-harness; предмет=231; фаза=реализация; роль=arbiter; сессия=Arb231; предыдущий=verdicts/adversary/contracts-231-impl-v3.md

# Предмет 231 — конечная граница после Adv231c

**К-08 закрыт способом `клетка`. Это не accept предмета, не принятие риска и не разрешение публикации. Нужен один узкий adversary 4, затем первый полный reviewer, на одном OBJECT. Дополнительный adversary — К ВЛАДЕЛЬЦУ: предъявленные нормы не дают арбитру полномочия самостоятельно открыть сверхбюджетный adversary-вызов.** Зелёный CI остаётся предварительным условием суда реализации. Done предмета не запускался.

## Первоисточники и граница исследования

Рабочая копия, подтверждённая `pwd`:
`/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t5b73cb78a/m`.
Ветка — ровно `wip/231/arbiter`. Первое действие:

```sh
git switch -C wip/231/arbiter 10250ffd9087ae8df244fbfee5fcbb49d7497e3f && git rev-parse HEAD
```

rc 0; stdout HEAD — `10250ffd9087ae8df244fbfee5fcbb49d7497e3f`. WORKTREE задания не использован для записи.

Через `git show <носитель>:<путь>` прочитаны:

| Источник | Носитель | Результат / предмет |
| --- | --- | --- |
| contracts/231-sovmestimost-doski-224.md | refs/frozen-hold/contracts/231/1 | замороженные обязательства, включая обе роли, настоящий CLI и различимость |
| verdicts/adversary/contracts-231-impl-v1.md | archive/231/adversary-v1-fail-2c79ce400 | FAIL: Unicode-носитель и повтор ключа policy |
| verdicts/adversary/contracts-231-impl-v2.md | archive/231/adversary-v2-fail-fcbf13aff | FAIL: LF/не-UTF-8 потеря носителя |
| verdicts/adversary/contracts-231-impl-v3.md | archive/231/adversary-v3-fail-977ab1c7c | FAIL: отсутствие различимости удаления adversary-guard |
| verdicts/critic/contracts-231-v1.md | 5b8138ecc^ и 5b8138ecc | исходный FAIL установщика 224 и Crit231b accept ремонта |
| roles/arbiter.md, roles/critic.md, roles/adversary.md, roles/reviewer.md, AGENTS.md, config/agent_models.json | OBJECT | нормы суда и назначения |
| verdicts/arbitration/predmet-228-232-granica-obekta.md | a6b7a1e4f | предшествующий арбитраж конечного пакета подписей |

Также прочитаны production, probe.py, build.py (дельта), SDACHA, CI-команда 231, преддверие verdict и §Бюджет roles/orchestrator.md. Полный трассовый факт моделей/fallback в предъявленных Git-артефактах отсутствует; конфиг не подменяет его. Оркестратор дополняет запись этой сессии и сверяет независимость с фактическим consultant до материализации; модель-факт здесь намеренно не вписана. Продуктовая модель 188/sourceCanon не заявлена: `check --base` не является применимой проверкой этой станционной правки.

Позиция автора из задания: production верен и неизменён, К-08 закрыт новыми клетками; CI красен по известным причинам вне самого ремонта 231. Позиция консультанта из задания: арбитраж сейчас, затем штатный узкий вызов без нового слова владельца. Эти пересказы отличены от прочитанных судебных первоисточников. Отдельные R-0085/m2926/m2929 в доступном дереве не найдены: поиск по docs/decisions/forks/verdicts/consultant/HANDOFF, затем по дереву дал лишь ссылки на R-0085, не текст полномочия на Adv4. Санкция Adv3 подтверждена его собственной шапкой; она не объявляется санкцией Adv4.

## 1. Закрыт ли К-08 по существу

**Да. Автор прав о закрытии на OBJECT; Adv231c прав о действительном дефекте прежней батареи.** Вывод v3 не отменяется задним числом: тогда 105 клеток не различали удаление обязательной операции. Теперь тот же мутант красит ровно четыре adversary-клетки полного каталога, а исходная дверь и модель зелёные. Это ремонт доказательства, не ремонт production и не сужение обязательства.

Собственные чтения Git (каждая команда rc 0):

```sh
git diff 186d524e9 10250ffd9 -- scripts/done_contract.sh
git diff --stat 186d524e9 10250ffd9
git show 5b8138ecc --stat
git show 7068820cf --stat
git diff 186d524e9 10250ffd9 -- fixtures/workshop_project/done_round_compat_231/probe.py fixtures/workshop_project/done_round_compat_231/build.py
git diff --exit-code 186d524e9 10250ffd9 -- scripts/done_contract.sh fixtures/workshop_project/done_round_compat_231/model/done_contract.sh contracts/231-sovmestimost-doski-224.md
git diff 7068820cf 10250ffd9 -- fixtures/workshop_project/done_round_compat_231/
```

Первая, предпоследняя и последняя команды — пустой вывод. Production, reference и текст 231 не менялись относительно v3; итоговая семья на OBJECT совпадает с 7068820cf. Общий restack-diff — **418 файлов, +79284/−2877**, не только семья 231. Его нельзя целиком выдать за семантически пустую дельту. В настоящем арбитраже проверяется закрытие К-08, не вся принесённая актуальным main история.

В probe.py:69–80 добавлены четыре отказных adversary-входа (LF с Unicode, ASCII LF, FF, CR) и положительный parallel-accept; :113 добавляет их в CASES; :142–143 выбирает набор по роли. Старые определения входов и оракул suite не ослаблены. Оракул :301–323 сравнивает полный байтовый диагноз, rc, трубы, отсутствие тега при отказе и неизменность HEAD; честный сосед требует annotated tag на исходном HEAD. Существующий make_world строит действительные параллельные носители и проверяет merge-base в обе стороны до CLI.

**Исправление неточности имени в позиции автора:** мутант с удалённым вызовом adversary называется **`names-review-only`** — остаётся только review-защита. `names-adversary-only` удаляет review-вызов и проверяется review-клетками. Это видно в build.py:237–243 и подтверждено побайтовым равенством независимо полученной мутации готовому `names-review-only`. Имена обозначают оставшуюся защиту, а не удалённую.

Н-39 дословно: стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды. Ни таблица frozen, ни новое обещание соответствия от арбитра не создавались: ниже — измеренные результаты существующих связей.

### Собственные прогоны

Все Git-миры и единственное изменение production-байтов — в одноразовом клоне с собственным `.git` внутри копии:

```sh
mkdir -p /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t5b73cb78a/m/tmp/arb231-scratch && git clone --no-hardlinks . tmp/arb231-experiment
python3 -B /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t5b73cb78a/m/tmp/arb231-reproduce.py
```

Обе команды rc 0. Вторая последовательно запускает пять режимов, исходный witness, мутантный witness и полный каталог на мутантной копии. Код одноразового драйвера приведён в приложении; нового оракула нет, используется существующий probe.suite. TMPDIR — внутри клона, `VALIDATE_STD_PYTHON=/usr/bin/python3`, `VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck`, `PYTHONDONTWRITEBYTECODE=1`. ShellCheck `--version` показал 0.11.0, importlib.metadata — jsonschema 4.26.0, rc 0. Внешний пин только исполнялся, записи вне копии не было.

Здесь B — полный абсолютный путь `bash <копия>/tmp/arb231-experiment/fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh`; аргумент `--repo` — абсолютный путь этого клона; cwd дочерних команд — тот же клон.

| Исполненная команда | rc | Дословный итог |
| --- | --- | --- |
| B --catalog | 0 | KLETKI 110 STABY 30 SVJAZI 82 |
| B --repo <клон> | 0 | KLETKI 110 KRASNYH 0 |
| B --model | 0 | KLETKI 110 KRASNYH 0 |
| B --stabs | 0 | STABY 30 SVJAZI 82 ZHIVYH 0 |
| B --sintaksis | 0 | SINTAKSIS 32 SHELLCHECK 2 |
| B --repo <клон после удаления одной строки> | 1 | KLETKI 110 KRASNYH 4 |

Дословные адресные строки полного --stabs:

```text
stabs/names-review-only/done_contract.sh adversary-lf-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-review-only/done_contract.sh adversary-lf-ascii-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-review-only/done_contract.sh adversary-nonutf8-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-review-only/done_contract.sh adversary-cr-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-adversary-only/done_contract.sh review-lf-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-adversary-only/done_contract.sh review-lf-ascii-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-adversary-only/done_contract.sh review-nonutf8-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
STABY 30 SVJAZI 82 ZHIVYH 0
```

Ровно воспроизведение v3: удалена **одна** строка `  _validate_carrier_names "$_adir/" adversary || exit 1\n`; мир `witness` — v1 и v1 с настоящим LF перед x, оба accept одного OBJECT, ожидается INVALID без тега. Сырой вывод:

```text
MUTANT_EQUALS_names-review-only True; DELETED_CALLS 1
HONEST adversary-witness GREEN  RAW_RC 1
HONEST WITNESS_RED 0 SUITE_RC 0
MUTANT adversary-witness RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
MUTANT WITNESS_RED 1 SUITE_RC 1
```

`SUITE_RC` — напечатанное `int(red != 0)`, не код отдельного процесса; CLI-коды — `RAW_RC`. Сам драйвер завершился rc 0, удостоверив ожидаемый rc 1 отдельного процесса полной мутантной батареи. Добавление witness выполнялось только в памяти драйвера; новый процесс B читает **неизменённый** каталог из 110 клеток, без witness. Его единственные красные строки и честный сосед:

```text
REPO adversary-lf-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
REPO adversary-lf-ascii-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
REPO adversary-nonutf8-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
REPO adversary-cr-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
REPO adversary-parallel-accept GREEN  RAW_RC 0
KLETKI 110 KRASNYH 4
MUTANT_BATTERY_RAW_RC 1
```

Таким образом, краснота — именно ложный допуск/потеря диагноза/поставленный тег на adversary-именах, не синтаксис, среда или посторонний отказ. Остальные 106 клеток остаются зелёными. На исходном кандидате четыре отказных клетки дают GREEN RAW_RC 1, parallel-accept — GREEN RAW_RC 0. Обе install224-клетки зелёные также в полной мутантной батарее.

## 2. Конечный пакет подписей и полномочие

**Сразу reviewer — нельзя:** у рискового предмета нет accept adversary; последняя подпись — FAIL v3. Crit231b судил контракт и не заменяет суд реализации. Мой вывод о закрытии К-08 также не заменяет обязательную подпись adversary.

Конечный инженерный маршрут:

1. Оркестратор устраняет/штатно разрешает известную красноту интеграционного CI и предъявляет зелёный обязательный CI; заранее сверяет счёт, независимость, OBJECT и полномочие на дополнительный вызов. Сообщённые check:charter/jsonschema-отказы здесь не перепроверялись и не превращены в новый дефект 231. Их внешность к К-08 **не даёт исключения** из AGENTS.md шага 4б и roles/adversary.md §Когда зовут.
2. **Один узкий adversary, вызов 4, на OBJECT=10250ffd9087ae8df244fbfee5fcbb49d7497e3f:** закрытие К-08 в дельте 186d524e9 → OBJECT, точное удаление adversary-вызова, четыре новых отказных входа и честный parallel-accept, раздельность двух role-стабов, отсутствие ослабления прежних ожиданий; repo/model/stabs и непосредственно зависимый регресс установки 224. Не повтор полного исследования неизменённых поверхностей v1–v3. Конкретное новое доказанное нарушение не скрывать ссылкой на scope.
3. После его accept — **первый полный reviewer** на том же OBJECT, не «узкий Rev1»: reviewer ещё не вызывался. Его работа — полный предметный diff 231 и его история, зоны/атомарность, неподгонка, сырые результаты, frozen-обязательства, CI-проводка и финальная связка подписей; restack отделить от изменений 231, а не принять все 418 файлов без анализа происхождения. Полный reviewer остаётся в базовом бюджете; отдельного расширения его бюджета сейчас не требуется.
4. Коммиты вердиктов — носители, не новый production-OBJECT. Если устранение CI требует изменения судимого кандидата, нельзя заранее переносить подписи 10250ffd9 на новый SHA: оркестратор фиксирует конечный 40-hex OBJECT **до** обоих судов, показывает дельту к этому арбитражу и обеспечивает полномочие именно на него. При дополнительном FAIL автоматического следующего круга нет. Машинные гейты, текущие FAIL и история сохраняются; done решается только штатной дверью после всех условий, не этим файлом.

### Почему нужно слово владельца

Консультант прав о последовательности «сначала арбитраж», но автоматическое полномочие на **adversary 4** из предъявленного текста не следует:

- AGENTS.md §Арбитр и §Остановка critic буквально дают специальный выход **«три critic-вызова → арбитраж → один узкий вызов критика»**. Они не называют новый базовый adversary-бюджет.
- §Реализация устанавливает adversary рискового предмета предел одного полного и одного scoped-вызова. Общая отсылка adversary к §Быстрый-процесс переносит контроль бюджета и scope, но не заменяет слово «критика» в отдельном исключении новой финансовой санкцией любой роли.
- §Счёт требует доступной отдельной санкции именно сверхбюджетного вызова; AGENTS.md правило 12 и roles/arbiter.md запрещают арбитру разрешать новый суд самим вердиктом. Для Adv3 санкция названа; для Adv4 — нет.
- Прочитанный прецедент 228/232 прямо предписывает дополнительный Adv4 после конечного ремонта **только после отдельной санкции владельца**. В этой части нет основания молча установить противоположное правило для 231.

Это не запрос владельцу решать, достаточно ли клеток: инженерная граница уже разрешена здесь. **К ВЛАДЕЛЬЦУ — один вопрос о бюджете:** разрешить ли один дополнительный узкий Adv4, затем штатный первый reviewer без изменения обязательств и без обхода CI? Рекомендованный ответ — да.

Дословное предложение строки (не подпись и не уже данное разрешение):

> РАЗРЕШИЛ-ВЛАДЕЛЕЦ: предмет 231 — после арбитража predmet-231-granica-adversary и зелёного обязательного CI разрешаю один дополнительный узкий adversary вызов 4 на OBJECT 10250ffd9087ae8df244fbfee5fcbb49d7497e3f только на закрытие К-08 Adv231c, адресные мутации имён обеих ролей, честные соседи и зависимый регресс; после его accept — первый полный reviewer на том же OBJECT в базовом бюджете. Новый полный adversary-суд, принятие риска и обход машинных гейтов не разрешаю; обязательные accept и порядок adversary → reviewer сохраняются.

Если итоговый кандидат изменится, до санкционированного вызова строка должна адресовать его фактический SHA, а не «любой будущий». Это предложение не записывает полномочие владельца от имени арбитра. Нового круга настоящим решением не назначено.

## 3. Остатки и ловцы

**К-08 не оставлен риском: исправление уже предъявлено различающим. Нового остаточного риска или сужения frozen нет.** Отсутствие подписей/зелёного CI — незавершённые обязательные условия, не «принятый остаток».

Сохраняются прежние границы 231; готовые строки, не требующие ослабления контракта:

> НЕ ЗАЩИЩАЕТ: от согласованной содержательной лжи судей или удаления позднего вердикта из истории; ловцы — независимый reviewer, pre_judge/замок предмета и контроль origin. Арбитраж не удостоверяет истинность всех будущих accept.

> ОСТАТОК: 231; К-10; reviewer — целостность истории и содержательная истинность суда вне доказательства выбора наличных HEAD-носителей.

> НЕ ЗАЩИЩАЕТ: от компрометации Git/PATH/доверенной установки и программы, распознающей стенд; ловцы — изоляция, CI и независимые adversary/reviewer. Конечная батарея не доказывает любые программы.

> ОСТАТОК: 231; К-16; adversary, reviewer, CI — прежняя граница доверенной среды; в этом арбитраже она не расширялась и заново не атакована.

> НЕ ЗАЩИЩАЕТ: от независимых дефектов API/профиля/sourceCanon/карты листа и незаконного пересмотра frozen; ловцы — reviewer полного предметного diff, существующие профильные/исторические семьи и CI-гейты frozen/charter. Их наличие не объявляется новым собственным полным регрессом.

> ОСТАТОК: 231; К-03, К-17; reviewer, CI — чужие обязательства и интеграционная история, не заменяемые зеленью семьи 231.

В частности, имя LF/CR/FF у непосредственного кандидата **не** относится к исключению Git/PATH: это достижимый обычным Git commit вход, доказанный witness. Нельзя вернуть его в остаток ради окончания суда.

## 4. Что исправлять автору

- **Implementer:** по К-08 исправлять нечего. Не менять правильный production ради удобства проверки.
- **Architect:** конечное исправление способом `клетка` исполнено 7068820cf и сохранено на OBJECT. Новые клетки/стабы или новая версия текста 231 для данного блока не требуются. В передаче судье называть мутанты правильно: удаление adversary — names-review-only; удаление review — names-adversary-only.
- **Orchestrator:** подготовить указанный конечный пакет, санкцию/учёт/фактические модели и CI; сохранить все старые вердикты. Красное в мутантной батарее — ожидаемое доказательство, а не задание implementer его «озеленить». Если новый суд обнаружит настоящий production-дефект — implementer; дефект клеток или текста — architect, с соблюдением капа, без скрытого продления.

## Приложение: точный одноразовый драйвер

Файл `tmp/arb231-reproduce.py` был записан только для исполнения предъявленного v3-воспроизведения, затем удаляется вместе с экспериментальным клоном. Его исполняемая часть ниже; это не новая проверка проекта и не замена оракула.

```python
import importlib.util
import os
from pathlib import Path
import subprocess
import sys

root = Path(__file__).resolve().parent / 'arb231-experiment'
here = root / 'fixtures/workshop_project/done_round_compat_231'
scratch = root / 'tmp/arb231-scratch'
scratch.mkdir(parents=True, exist_ok=True)
os.environ.update(TMPDIR=str(scratch), PYTHONDONTWRITEBYTECODE='1',
                  VALIDATE_STD_PYTHON='/usr/bin/python3',
                  VALIDATE_STD_SHELLCHECK='/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck')
command = ['bash', str(here / 'red_done_round_compat_231.sh')]
for args in (['--catalog'], ['--repo', str(root)], ['--model'], ['--stabs'], ['--sintaksis']):
    print('COMMAND', command + args, flush=True)
    result = subprocess.run(command + args, cwd=root)
    print('COMMAND_RAW_RC', args, result.returncode, flush=True)
    if result.returncode:
        sys.exit(result.returncode)

sys.path.insert(0, str(here))
spec = importlib.util.spec_from_file_location('probe', here / 'probe.py')
probe = importlib.util.module_from_spec(spec)
spec.loader.exec_module(probe)
production = root / 'scripts/done_contract.sh'
honest = production.read_bytes()
anchor = b'  _validate_carrier_names "$_adir/" adversary || exit 1\n'
assert honest.count(anchor) == 1
mutant = honest.replace(anchor, b'')
assert mutant == (here / 'stabs/names-review-only/done_contract.sh').read_bytes()
print('MUTANT_EQUALS_names-review-only True; DELETED_CALLS 1', flush=True)
probe.WORLDS['witness'] = ([('v1', 'accept', None), ('v1\nx', 'accept', None)], 1, 'VERDICT_ROUND_INVALID')
probe.BYTE_NAME_CASES += ('adversary-witness',)
for label, carrier in (('HONEST', honest), ('MUTANT', mutant)):
    red = probe.suite(carrier, ['adversary-witness'], label, root)
    print(label, 'WITNESS_RED', red, 'SUITE_RC', int(red != 0), flush=True)
production.write_bytes(mutant)
print('COMMAND', command + ['--repo', str(root)], flush=True)
result = subprocess.run(command + ['--repo', str(root)], cwd=root)
print('MUTANT_BATTERY_RAW_RC', result.returncode, flush=True)
sys.exit(0 if result.returncode == 1 else 2)
```

Вне одноразового клона production, клетки, frozen и чужие вердикты не правились. Постоянный результат — только этот файл, один коммит identity arbiter. Отдельные полные регрессы 224/201, общий verify_antiplacebo, внешний CI, дополнительные суды и живой done не запускались; наличие двух адресных install224-клеток не выдаётся за полный регресс 224. Фактические SHA коммита и вывод обязательного послекоммитного `pre_judge.sh verdict` передаются в докладе.
