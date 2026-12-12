FAIL
OBJECT=daeb61647154e1ae77fd7061152247ef41d2bcda
СУД: repo=dev-harness; предмет=254; фаза=реализация v2; роль=reviewer; вызов=2; сессия=Reviewer254c; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=daeb61647154e1ae77fd7061152247ef41d2bcda; предыдущий=verdicts/review/contracts-254-impl-v2-vyzov1.md (FAIL, Б1)

## Решение и граница

Один узкий исправительный суд: Б1, ОСТАТОК-T1 и регресс дельты 915b4e10c/14810ec1b. Не новый полный поиск. Каноническая установка исправлена: оба новых installed-входа зелёные и независимый публичный И7 достигает build. ОСТАТОК-T1 закрыт своей production-мутацией. Однако новый предикат режимов проверяет other-x вместо owner-x: честный source 0744 снова даёт неисполняемый adapter при install/verify rc0. Это доказанный production-дефект Б2, а не остаток только к тесту. На OBJECT accept не даю.

Находки reslop: `.review/2026-12-12-2542.md`, `status: ready`. По требованию задания коммит содержит один verdict-файл; отдельный reslop-файл сохранён в собственной копии для доставки, а его полный блок ниже продублирован здесь, чтобы находка пережила перенос одного коммита.

pwd=/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t88f82689a/m
Ветка wip/254/reviewer; до вердикта HEAD=OBJECT. Чужой WORKTREE — только адрес доставки, не место записи. Продукт/контракт/фикстуры не редактировал. Scratch и диагностические программы — tmp/j своей копии; TMPDIR задан по заданию, PYTHONDONTWRITEBYTECODE=1. Setup `bash scripts/pre_judge.sh setup --repo "$PWD" --object daeb61647154e1ae77fd7061152247ef41d2bcda --subject 254 --role reviewer` rc0.

## Сначала остатки

- ОСТАТОК: К-08 — не укусил в адресной дельте; прежний preflight-мутант не перезапускался, production-preflight не менялся. Ловец architect/adversary; не объявляю этот прежний пробел закрытым.
- ОСТАТОК: К-12 — не укусил в адресной дельте; load_deploy не менялся, схемная ветвь не переисследовалась. Ловец architect/reviewer, живой конфиг — оператор перед enable.
- ОСТАТОК: К-16 — не укусил: `ops/server/README.md:830-844,883-891` теперь прямо исключает гарантию автовозврата при двойном отказе, как И3/НЕ ЗАЩИЩАЕТ frozen v2. Одиночные отказы не ослаблены; соответствующий регресс зелёный. Ловец live/консультант, согласование обнаружения рассогласования и ручного восстановления до enable по R-0924.
- ОСТАТОК-T1 — закрыт: клетки published-slot-collision/repeat и собственный AST-мутант production ниже.
- С2–С5 из задания остаются прежними остатками с прежними ловцами, не основаниями нового блока. Их содержание здесь не изобретаю: после предписанного fetch `origin/wip/254/reviewer` уже указывает на OBJECT, `git show origin/wip/254/reviewer:verdicts/review/contracts-254-impl-v2-vyzov1.md` rc128 (пути нет), `git log --all -- <этот путь>` пуст. Поэтому дословный прежний отчёт/его советы не проверены; Б1 известен из задания и независимо воспроизведён на старом OBJECT. Нельзя считать эту сессию повторным подтверждением неизвестных подробностей С2–С5.

## Б2 — БЛОКИРУЕТ: other-x вместо owner-x

- [ ] **Implementer: исправить определение исполнимости source и различающие production-клетки.** `ops/server/install.sh:783-790`, применение при установке/verify `:815,844`.

ОБЯЗАТЕЛЬСТВО: И6/И7 frozen-контракта 254 — opt-in установка действующей публичной двери и исполнимого доверенного adapter; адресное задание Б1 требует 755 файлам с owner-x источника, 644 остальным, без лишних +x. Поддерживаемый способ получения входа — документированный OPS_SERVER_SRC, обычная доверенная копия ops/server; приватизация исходного исполняемого adapter до 0744 сохраняет owner-x и все байты.

ПРОИСХОЖДЕНИЕ: дельта 14810ec1b, новый stend_owner_exec; основание соседней пробы — именно его новая семантика, не неизменённый runtime.
КЛАСС: К-07 (достижимость поставленной двери), связанный К-14 (честный owner-only сосед).

ПРИЧИНА: `case "$(stat -c %a ...)" in *[1357])` проверяет последнюю octal-цифру, т.е. other. Имя/комментарий функции обещают владельца. Тот же ошибочный классификатор используется verify, поэтому он удостоверяет собственную ошибку.

СОСТОЯНИЕ: в одноразовой собственной копии source adapter chmod 0744; установленный юнит доставляет STEND_AVTO_DEPLOY, JSON и приватные файлы подготовлены по установленным образцам, deploy 0600. Перехвачен только первый build checkout (намеренный rc51); fetch/main настоящие локальные Git. Вход не требует Docker/Chromium и не компрометирует PATH субъекта для обхода: shim ограничивает внешний build, а ошибка возникает до него.

НАБЛЮДЕНИЕ: `reslop t -- python3 -B <pwd>/tmp/j/seam.py` rc0 — это успешное воспроизведение ожидаемого дефекта, не зелёная production-приёмка. Сырой существенный вывод:

```text
VARIANT=baseline
INDEPENDENT_FILES=15 MODE_MISMATCHES=[]
verify-stend-avto: RC=0; сверка stend-avto: 15/15
reconcile: RC=1; STDOUT='RED: BUILD_FAILED\n'; STDERR=''
CHECKOUT_REACHED=True RELEASE_UNCHANGED=True
# намеренно chmod установленного adapter 0644:
verify-stend-avto: RC=1; ... (режим 644, ожидался 755)

VARIANT=owner-only
install stend-avto: RC=0
MODE .local/state/dev-harness/stend/adapter/stend_adapter.py SOURCE=0o744 EXPECTED=0o755 ACTUAL=0o644
INDEPENDENT_FILES=15 MODE_MISMATCHES=['.local/state/dev-harness/stend/adapter/stend_adapter.py']
verify-stend-avto: RC=0; сверка stend-avto: 15/15
reconcile: RC=2; STDOUT='UNMEASURABLE: NEEDS_ENV\n'; STDERR=''
CHECKOUT_REACHED=False RELEASE_UNCHANGED=True
DIRECT_ADAPTER=PermissionError ERRNO=13

VARIANT=other-only
MODE .local/state/dev-harness/stend/config/deploy.json.example SOURCE=0o645 EXPECTED=0o644 ACTUAL=0o755
INDEPENDENT_FILES=15 MODE_MISMATCHES=['.local/state/dev-harness/stend/config/deploy.json.example']
verify-stend-avto: RC=0; сверка stend-avto: 15/15
reconcile: RC=1; STDOUT='RED: BUILD_FAILED\n'; STDERR=''
CHECKOUT_REACHED=True RELEASE_UNCHANGED=True
```

Вторая сторона того же класса: source образца 0645 (owner-x отсутствует, other-x есть) получает лишний +x 0755. Реальный приватный deploy, созданный командой README `install -m 600`, во всех мирах остался 0600; утечку секрета не утверждаю. В baseline все копии сверены собственной Python-мерой `stat.S_IMODE` и `stat.S_IXUSR`: исполняемые 0755, остальные 0644, world-writable нет; байты каждого адресата равны соответствующему источнику.

Минимальное воспроизведение причины без Git-миров и без реальных внешних сервисов (операции только внутри собственной копии; полный уже исполненный И7-сценарий — tmp/j/seam.py):

```python
from pathlib import Path
import os, shutil, subprocess, tempfile
r = Path.cwd()
d = Path(tempfile.mkdtemp(dir=r / 'tmp/j', prefix='owner-bit-'))
s = d / 'src'
shutil.copytree(r / 'ops/server', s)
(s / 'stend/adapter/stend_adapter.py').chmod(0o744)
e = dict(os.environ, OPS_SERVER_SRC=str(s), OPS_SERVER_BIN_DST=str(d/'bin'),
         OPS_SERVER_STEND_DST=str(d/'runtime'), OPS_SERVER_STEND_UNIT_DST=str(d/'units'))
for mode in ('stend-avto', 'verify-stend-avto'):
    print(mode, subprocess.run(['bash', str(r/'ops/server/install.sh'), mode], env=e).returncode)
a = d/'runtime/adapter/stend_adapter.py'
print(oct(a.stat().st_mode & 0o777))  # на OBJECT 0o644, требуется 0o755
subprocess.run([str(a)], input='{}', text=True, capture_output=True, env=e)  # PermissionError
```

ЗАКРЫВАЮЩЕЕ СВОЙСТВО: решение о 755/644 основано на S_IXUSR независимо от group/other; при 0744 adapter ставится исполнимым и И7 достигает build, при 0645 образец не получает +x; verify не удостоверяет неверный режим. Это не требование новой функции или нового сценария: соседняя запись уже заявленного свойства исполнения. Закрытие Б1 на канонических режимах признаю; Б2 — дефект нового предиката, не повтор прежнего hardcoded-644 механизма. Вопроса инженерного спора пока нет.

## Б1 и T1: красное/зелёное предъявлено

Все проверки проекта запускались через `reslop t -- ...`, последовательно, без параллельного исполнения батарей. Полный сырой вывод сохранён в .log и tmp/j собственной копии, ключевые строки — здесь.

1. `reslop t -- python3 -B <pwd>/tmp/j/old_red.py` rc0. Скрипт сохранил батарею из OBJECT в tmp/j/candidate-battery, выполнил `git switch --detach 7498c3e5a` rc0, запустил её installation против старого production (переустановив ROOT на свою копию), вернулся на wip/254/reviewer rc0. Никаких правок tracked-файлов:

```text
BATTERY_OBJECT=daeb61647154e1ae77fd7061152247ef41d2bcda SUBJECT_OBJECT=7498c3e5a
CELL installed-executables RED INSTALLED_NOT_EXECUTABLE_stend_adapter.py,INSTALLED_SEAM_INSTALLED_EXECUTABLES,INSTALLED_BUILD_NOT_REACHED
CELL installed-deploy-environment RED INSTALLED_SEAM_INSTALLED_DEPLOY_ENVIRONMENT,INSTALLED_BUILD_NOT_REACHED
INSTALL_FILES 15 CELLS 2 FAILURES 2
OLD_INSTALLATION_RC=1
RESTORE_BRANCH_RC=0
```

2. На OBJECT B --installation rc0, клетки 43/44 зелёные. Независимый И7 выше: не просто presence/hash, adapter реально запущен, unit-derived env доставлен, build достигнут. Поле adapter взято из установленного stend.json.example; deploy — из установленного deploy.json.example по пути Environment юнита. Runtime выставляет STEND_AVTO_CONFIG. Внешние Docker/сеть/службы не вызывались; прежние active/DB/preview/checkpoint побайтно сохранены при намеренном build-отказе.

3. B --stabs rc0, существенные сырые строки:

```text
STAB adapter-no-slot-check CASE published-slot-collision NAMED_RED True HONEST_NEIGHBOR True ERRORS PUBLISHED_SLOT_COLLISION_ACCEPTED,COMPOSE_BEFORE_SLOT_REFUSAL NEIGHBOR_ERRORS
STAB installed-adapter-no-exec CASE installed-executables NAMED_RED True HONEST_NEIGHBOR True ERRORS INSTALLED_NOT_EXECUTABLE_stend_adapter.py,INSTALLED_SEAM_INSTALLED_EXECUTABLES,INSTALLED_BUILD_NOT_REACHED NEIGHBOR_ERRORS
STAB installed-no-deploy-delivery CASE installed-deploy-environment NAMED_RED True HONEST_NEIGHBOR True ERRORS INSTALLED_SEAM_INSTALLED_DEPLOY_ENVIRONMENT,INSTALLED_BUILD_NOT_REACHED NEIGHBOR_ERRORS
EQUIVALENT EnvironmentFile CASE installed-executables GREEN True ERRORS
EQUIVALENT EnvironmentFile CASE installed-deploy-environment GREEN True ERRORS
STABS 42 ZHIVYH 0
```

4. Собственный `tmp/j/slot.py`: AST-удаление ровно вызова check_published_slot из production stage, без использования author mutation-helper. __file__/шаблоны настоящего adapter сохранены, мутация только в памяти. Через адресные клетки 41/42, `reslop t -- python3 -B <pwd>/tmp/j/slot.py` rc0:

```text
OWN_AST_MUTANT adapter-no-slot-check CASE=published-slot-collision HONEST_ERRORS=[] MUTANT_ERRORS=['PUBLISHED_SLOT_COLLISION_ACCEPTED', 'COMPOSE_BEFORE_SLOT_REFUSAL']
OWN_AST_MUTANT adapter-no-slot-check CASE=published-slot-repeat HONEST_ERRORS=[] MUTANT_ERRORS=[]
```

Таким образом, T1 закрыт именно production-удалением защиты; честный повтор той же identity не отрезан. Новые installation-клетки судят stdout/rc, достижение checkout и сохранность release, а не наличие Environment-строки. Отказ от полного byte-равенства service только по Environment/EnvironmentFile компенсирован поведенческой проверкой доставки и честным EnvironmentFile-соседом; остальные байты канона сохранены.

## Регресс и сырой вывод

Запуск: `TMPDIR=/tmp/dev-harness-verify/rev254c/t PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck reslop t -- python3 -B <pwd>/tmp/j/checks.py` rc0 у драйвера; дочерние rc перечислены отдельно, не скрыты общим rc. B = bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh.

| Команда | rc | Сырая ключевая строка |
|---|---:|---|
| B --repo . | 0 | CELLS 44 FAILURES 0 |
| B --installation | 0 | INSTALL_FILES 15 CELLS 2 FAILURES 0 |
| B --model | 0 | CELLS 44 FAILURES 0 |
| B --stabs | 0 | STABS 42 ZHIVYH 0 |
| B --catalog | 0 | CELLS 44 STABS 42 |
| B --sintaksis | 0 | SYNTAX 0 |
| python3 -B fixtures/workshop_project/stend_avto_254/context.py | 0 | MISSING 0 EXTRA 0 (хвост строки отчёта) |
| bash -n ops/server/install.sh | 0 | вывод пуст |
| bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md | 0 | OK |
| bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md | 0 | вывод пуст |
| bash scripts/check_threat_model.sh . contracts/254-stend-avto.md | 0 | модель угроз: секция валидна (ЗАЩИЩАЕТ 3 буллет(ов), НЕ ЗАЩИЩАЕТ 4 буллет(ов)) |
| bash scripts/gen_ci_steps.sh --check | 0 | вывод пуст |
| B --live | 2 | UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT |

Уточнение соседнего 074: буквальный путь задания `red_server_obvajka_074.sh` не существует (rc127). Найденный настоящий `fixtures/ops_server/red_server_obvjazka_074.sh --repo .` запущен отдельно через reslop, rc1, 3.71с. Сырой диагноз:

```text
k5b: станция /home/harness/bin/orch-loop разошлась со снимком 2026-10-02
  КРАСНО: cell_k5b
честная часть: 7/7 зелёная
биекция №2: честная-196 зелёная 1/1, посторонний красный 1/1
к1b-каналы: честные 6/6, ленивые пойманы 6/6
итог 074: красных клеток=1 стабы=8/8
```

074 целиком НЕ зелёный. Это наблюдение внешней станции против фиксированного снимка, а не регресс stend/install: 254 не меняет живой /home/harness/bin/orch-loop; честные installer-клетки и ARTIFACTS_UNITS-биекция зелёные. Станционный drift здесь не исправлял и повторным прогоном не подтверждал. Environment-блок соседнего измерения не скрывает Б2 и не превращён в production-FAIL 254.

## Область, авторы, своя мера

`git diff --stat origin/main..HEAD` при origin/main=1e6b2597d показывает 52 пути, а не обещанные заданием 12: main уже содержит последующее приземление 246. Общая база OBJECT с main — 2d376b3cb. Корректная предметная дельта `git diff --name-status origin/main...HEAD` и `git diff --name-only 2d376b3cb HEAD` — ровно 12 путей. Независимый разбор списка путей и Python AST определений, не повтор B --catalog (`python3 -B <pwd>/tmp/j/count.py`, rc0):

```text
OWN_AST_CASES 23 + 19 + 2 = 44
OWN_AST_STABS 21+6+5+8+2 = 42
OWN_SCOPE 12 FIXTURES 9 PRODUCTION 3
CURRENT_TREE_OBJECT daeb61647154e1ae77fd7061152247ef41d2bcda
```

В задании арифметическая описка: fixtures **9**, не 8 (всего с production 12). Пути architect: fixtures/workshop_project/stend_avto_254/{SDACHA.md,adapter_model.py,evidence-sdacha.txt,evidence.txt,installation_cases.py,installed_adapter_model.py,probe.py,regressions.py,verify.py}. Пути implementer: ops/server/{README.md,install.sh,stend/stend-avto.service}. Каждый в своей ЗОНА frozen254/2. Контракт/реестр/CI предметной дельтой не менялись. `git diff --quiet frozen/contracts/254/2^{commit} HEAD -- contracts/254-stend-avto.md` rc0: frozen-норма не тронута.

`git show --format=fuller --stat 915b4e10c 14810ec1b`: первый author=committer architect, второй implementer; атомарные коммиты с 254/Б1 в предмете, fixture отдельно от production. Расширенный предписанный git log от frozen254/1 просмотрен: дельта текущего вызова только эти авторы/зоны; более ранние 254-фикстуры architect, реализации implementer. Автор реализации новых проверок/фикстур не менял. Я — независимый reviewer, реализации не писал. Имя автора проверено, семейство модели не использовано как условие отказа.

В .review текущего дерева поиск по 254/STEND-AVTO не обнаружил относящейся к этому предмету находки владельца; совпадения чисел в других предметах не засчитаны. Список .review origin/main просмотрен. Новая Б2 — моя адресная production-находка.

## README, проводка, архитектура и сложность

README доставку env описывает правдиво: юнит/оба образца существуют после установки, %h подставляется в пользовательский HOME; `install -m 600` проверен реальным install в disposable HOME. Ручному вызову теперь явно нужен STEND_AVTO_DEPLOY. Оговорки К-16 повторяют frozen-границу и не обещают возврат после двойного отказа. Нет утверждения, что этот синтетический контроль доказал работающий systemd/Docker/UI.

ПРОВОДКА: предметный guard — red_stend_avto_254.sh, вызывающий именно probe.py этой семьи; installation теперь достигает поставленной И7-двери, а не произвольного чужого скрипта. CI-проводка не менялась, gen_ci_steps --check rc0. Guard-only обоснован: station enforcement без новой общей поведенческой нормы роли.

СВЕРКА-СТАНДАРТОВ: AGENTS.md §§Воркфлоу майлстоуна, Правила 3/4/9 — красное, собственная мера и материализованный вердикт предъявлены; станционная обвязка сверяется с ops/server/README.md. Отдельные продуктовые docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md этим AGENTS.md не объявлены, их продуктовая сверка н/п. Расхождение с заявленным смыслом source-owner-x — Б2, ops/server/install.sh:783-790, не замаскировано зелёным shellcheck.

СВЕРКА-АРХИТЕКТУРЫ: контракт объявляет «нет компонента (станционная обвязка вне продукта)». Размещение ops/server и fixture-family сохранено; новых продуктовых зависимостей/писателей/операций нет; bindings.json и модель не менялись, долг модели не расширен, уровень diff модели — отсутствует. Несоответствие битов доступа — дефект station-кода, не расхождение продуктовой архитектурной модели; оснований finding188 L2/L3 не обнаружено в этой дельте.

050 — пять ответов по каждому новому/раздутому артефакту (семья case-фикстур рассматривается единым артефактом):

| Артефакт | (1) свойство frozen | (2) состояние/явность | (3) совместно меняемые файлы | (4) интерфейс/скрытая работа | (5) потребитель/дублирование; вывод |
|---|---|---|---|---|---|
| check_mode | И6 установка/сверка | читает stat адресата, имя и режим явны в stderr | install.sh; рост межфайловой связности отсутствует | путь+режим→rc, без env/состояния | verify-stend-avto; побайтовый hash не заменяет mode, ESSENTIAL |
| stend_owner_exec | И6/И7 исполнимость | читает source-mode, аргумент явный | install.sh | путь→rc, новый predicate мал и ошибочен (Б2) | stend_mode; свойство существенно, корректность не принята |
| stend_mode | И6/И7 нормализация режима | выводит 755/644, состояние не пишет | install.sh | путь→строка, общий выбор для install/verify | обе ветви, не второй словарь runtime; ESSENTIAL-свойство |
| расширенные install/verify ветви | И6 | install пишет только шовные адресаты, verify читает; режимы диагностируются | install.sh плюс проверки семейства | прежние команды, без новых флагов/env | B --installation и И7; ESSENTIAL |
| Environment STEND_AVTO_DEPLOY в юните | И7 production adapter | путь приватного operator-config явен | unit+README, эта связка добавлена ради доставки | существующая env-ручка adapter, новых нет | timer/manual documented path; ESSENTIAL |
| README-разделы | И6 и граница И3/К-16 | описывают config, без скрытых записей | README+unit для пути доставки | операторские команды, не дополнительный механизм | установка/приёмка оператором; ESSENTIAL |
| семья case-фикстур: installation_cases/installed_adapter_model, adapter_model, regressions, probe, verify, SDACHA/evidence | И3/И6/И7, независимое различение установленного пути и опубликованного slot | disposable HOME/origin/markers; rc/эффекты наблюдаемы, батарея env не наследует | публичный runner, общие World/CASE/MUTATIONS сохранены; семья выросла двумя файлами, не второй публичной CLI | прежние режимы; файловая установка+публичный вызов, model delivery не выдан за production | B --repo/--installation/--stabs и production mutation; шаблоны/грамматика переиспользуются; ESSENTIAL. Ни один простой hash/presence-контроль не ловит исходный Б1 |

Самостоятельного ACCIDENTAL-блока не заявляю. Верификатор verify.py и evidence честно маркируют историческое красное ДО Б1; зелёное текущего OBJECT здесь получено напрямую, а не принято по сохранённому отчёту автора.

## НЕ ПРОВЕРЕНО / что недостаёт для done

- Настоящее B --live: запущена только форма без config, rc2 NEEDS_ENV; реальный login/home/promotion не измерен. Docker/PG18/Chromium/Caddy, доступность HTTP и живые credentials — NOT_RUN.
- Установка/enable/start на станции, миграция F0, импорт upstream оператором — NOT_RUN. R-0924: enable только после согласованного обнаружения/ручного восстановления. Ничего из этого не разрешаю данным вердиктом.
- Полные несвязанные frozen/CI-батареи не запускались: область — предписанный scoped-регресс. Нового CI-check-run на OBJECT здесь не удостоверял.
- Для done: сначала закрыть доказанный Б2 production-исправлением и адресными красными/зелёными клетками, получить accept на новом OBJECT; затем обязательная настоящая --live и предусмотренное согласование/станционная приёмка. Исчерпание круга само по себе не закрывает доказанный дефект (246).
- Неполученный прежний vyzov1 не подменён пересказом автора; доступность его полного артефакта/содержания С2–С5 остаётся ограничением доказательной базы, но не мешает воспроизведённому Б2.

## Модельный след перед коммитом

`TMPDIR=/tmp/dev-harness-verify/rev254c/t PYTHONDONTWRITEBYTECODE=1 bash scripts/models_actual.sh --tsv --bind --session Reviewer254c`, rc0, полный вывод:

```text
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer254c	daeb61647154e1ae77fd7061152247ef41d2bcda
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer254c	daeb61647154e1ae77fd7061152247ef41d2bcda
reviewer	openai-codex/gpt-6.1-sol	denied	Reviewer254c	daeb61647154e1ae77fd7061152247ef41d2bcda
```

Факт этой сессии — anthropic/claude-opus-5-5; denied Sol не назван исполненной моделью. Собственная копия сохраняется. Полные исходные логи: .log/2026-12-12-python3-{01,02,03,04}.raw.log, .log/2026-12-12-bash-01.raw.log, tmp/j/seam.log. Никакого push/owner-identity/записи в чужой WORKTREE.
