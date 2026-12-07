РЕШЕНИЕ: adversary прав; проверять структурную полноту всех workflow_runs до отбора sha/workflow, закрепить клеткой event-foreign-incomplete; исполнение проверяет reviewer, третий adversary не нужен.

# Предмет 243 — конечная граница после исчерпания adversary

OBJECT=e8417a247966f2681e382b214dc96d53494ea873

СУД: repo=dev-harness; предмет=243; фаза=арбитраж реализации после двух FAIL adversary; роль=arbiter; сессия=Arbiter243; модель-план=openai-codex/gpt-6-astra; модель-факт=openai-codex/gpt-6-astra; SHA=e8417a247966f2681e382b214dc96d53494ea873; предыдущий=verdicts/adversary/contracts-243-impl-v2.md (75d9d7363); исключение=нет.

WORKTREE=/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Arbiter243
BRANCH=wip/243/arbiter

Это инженерное решение, не accept реализации, не разрешение публикации и не отмена обязательных подписей или машинных гейтов. Production, батарея и frozen-текст арбитром не изменены.

## Первоисточники и позиции

Прочитаны frozen 243/1 целиком; critic `verdicts/critic/contracts-243-v1.md` (accept контракта, OBJECT 38558a844ce2d09d729a17c6ecb92de7e94bf9d4); оба полных adversary-вердикта с origin/wip/243/adversary и origin/wip/243/adversary-b; production на OBJECT; probe.py, модель PROFILE и model.LINKS, acceptance.py и SDACHA.md семьи 243; config/judges-policy.json и §Быстрый-процесс роли critic.

Команда получения источников (rc=0):

```sh
git fetch origin
git switch -c wip/243/arbiter e8417a247966f2681e382b214dc96d53494ea873
git show 'frozen/contracts/243/1^{commit}:contracts/243-sh5a-ci-required-checks.md'
git show origin/wip/243/adversary:verdicts/adversary/contracts-243-impl-v1.md
git show origin/wip/243/adversary-b:verdicts/adversary/contracts-243-impl-v2.md
```

1. Adversary, вызов 1: отсутствие path у более нового run проверяемого sha позволяло выбрать старый push и допустить неполный ответ. Это production-блок, а не только недостаточность батареи.
2. Adversary, вызов 2: исходный пример закрыт, но ранний continue пропускает неполные записи чужого строкового head_sha. В первоисточнике отдельно оговорено: неверный выбор события этим новым входом **не утверждается**; нарушение — допуск неполного API вопреки обещанному отказу.
3. Автор/оркестратор в задании признаёт происхождение сужения: «честная запись другого sha» означала полную запись, но реализация распространила исключение на любую запись с чужим строковым sha. Несогласия автора с обязательным отказом в переданной позиции нет. Это признание не основание решения: основание — frozen и собственный замер ниже.
4. Реализованная позиция выражена непосредственно в scripts/check_ci_gate.sh:253–262: комментарий ограничивает отказ проверяемым sha, строки 257–258 делают continue до проверки id/path/event. Модель PROFILE, напротив, проверяет типы четырёх структурных полей у всех записей до фильтрации.

## Замер 1 — среда и фактические модели

Первый shell-вызов `pwd` из разрешённой области: `/tmp/dev-harness-verify`, rc=0. Создана самостоятельная копия командой:

```sh
git clone ssh://git@github.com/a3ka/dev-harness.git /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Arbiter243
```

rc=0. Setup перед предметным прогоном:

```sh
bash scripts/pre_judge.sh setup --repo /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Arbiter243 --object e8417a247966f2681e382b214dc96d53494ea873 --subject 243 --role arbiter
```

Сырой stdout, rc=0:

```text
OBJECT=e8417a247966f2681e382b214dc96d53494ea873
JUDGE_SCRATCH=/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Arbiter243/tmp/j
JUDGE_BRANCH=wip/243/arbiter
```

`bash scripts/models_actual.sh --tsv --bind --session Arbiter243`, rc=0, сырой stdout:

```text
arbiter	openai-codex/gpt-6-astra	allowed	Arbiter243	e8417a247966f2681e382b214dc96d53494ea873
arbiter	openai-codex/gpt-6-astra	allowed	Arbiter243	e8417a247966f2681e382b214dc96d53494ea873
```

Реестр на OBJECT: roles.arbiter=plan, tiers.plan.model=@gpt-astra, models.gpt-astra=openai-codex/gpt-6-astra; fallback=@fable, autoFallback=true. В полученном трейсе перехода на fallback нет.

Дополнительно тем же `models_actual.sh --tsv --bind --session <имя>` сверены стороны; каждая команда rc=0. Сырой stdout каждой:

```text
implementer	minimax/MiniMax-M4	allowed	Implementer243h	-
implementer	minimax/MiniMax-M4	allowed	Implementer243h	-
```

```text
architect	openai-codex/gpt-6.1-sol	allowed	Architect243n	0b9c2f74bd58bf9fe4beca969ba7aff004dd0729
architect	openai-codex/gpt-6.1-sol	allowed	Architect243n	0b9c2f74bd58bf9fe4beca969ba7aff004dd0729
```

```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary243b	e8417a247966f2681e382b214dc96d53494ea873
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary243b	e8417a247966f2681e382b214dc96d53494ea873
```

`-` у implementer — отсутствие OBJECT-binding в этой проекции, не выдуманная привязка. Арбитр не автор production или батареи.

## Замер 2 — действительный CLI и граница вывода

Внутри своей копии создан ещё один одноразовый clone с собственным .git:

```sh
git clone ssh://git@github.com/a3ka/dev-harness.git /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Arbiter243/tmp/j/subject
python3 -B /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Arbiter243/tmp/j/measure243.py
```

Обе команды rc=0. measure243.py — только наблюдательный драйвер в scratch, не новая проверка/оракул батареи. Он вызывает **неизменённый gate из OBJECT**, а ROOT — отдельный clone; SHA — HEAD этого ROOT, достижимый из origin/main. Поэтому SUBJECT_SHA ниже не подменяет OBJECT реализации. Git/профиль/resolver настоящие; curl — существующий probe.CURL, сеть API не вызывается. Профиль и project layer построены по полному мобильному входу probe.world, с реальным origin клона; собственных коммитов/тегов и push в эксперименте нет. GITHUB_EVENT_NAME=pull_request намеренно противоречит выбранному push.

Вход: requiredChecks={push: android-e2e, pull_request: ios-e2e}; ci.workflow=.github/workflows/mobile.yml. Check-runs: android-e2e success, ios-e2e skipped, оба completed, total_count=2. Базовый run: id=10, head_sha=SUBJECT_SHA, event=push, path мобильного workflow, status=completed, conclusion=success. К нему по отдельности добавлены id=11/event=pull_request: полная запись с head_sha=f×40; та же без path; запись собственного sha без path; полная запись собственного sha другого workflow. total_count всегда равен числу записей. Между входами production не менялся.

Сырой stdout драйвера (его stderr пуст, rc=0):

```text
SUBJECT_SHA=023eff3da73433d801b77cd767590b9ec00b7380
honest rc 0 stdout '' stderr '  ok   CI зелёный: обязательный итог «android-e2e» success, пропущены итоги других событий (1 из 2), по 023eff3da734 (a3ka/dev-harness)\n'
foreign-complete rc 0 stdout '' stderr '  ok   CI зелёный: обязательный итог «android-e2e» success, пропущены итоги других событий (1 из 2), по 023eff3da734 (a3ka/dev-harness)\n'
foreign-incomplete rc 0 stdout '' stderr '  ok   CI зелёный: обязательный итог «android-e2e» success, пропущены итоги других событий (1 из 2), по 023eff3da734 (a3ka/dev-harness)\n'
same-sha-incomplete rc 1 stdout '' stderr 'ОТКАЗ: CI_REQUIRED_CHECKS_EVENT: запись workflow_run неполна: нужны целый id и строковые head_sha, path, event (sha 023eff3da734, ci.workflow ".github/workflows/mobile.yml")\n'
other-workflow rc 0 stdout '' stderr '  ok   CI зелёный: обязательный итог «android-e2e» success, пропущены итоги других событий (1 из 2), по 023eff3da734 (a3ka/dev-harness)\n'
```

Замер отделяет причину от соседей: ранний continue исключает foreign-incomplete из проверки полноты, а mine затем исключает его по sha. Полные чужие записи не мешают выбору своего события. Смена только принадлежности sha делает одну и ту же неполноту без path то отказом, то допуском.

## Вопрос 1 — обязательство и доказанность

**Прав adversary.** Frozen И3: «Ошибка/отсутствие/неполнота ответа — именованный отказ, не выбор другого события». §Модель угроз прямо включает неполные структурные поля и защищает «от принятия неизвестного/неполного API за зелёное». §Проверяемый шов отдельно требует именованного отказа на неконформном вводе. Нет оговорки «только у записей проверяемого sha». §НЕ ЗАЩИЩАЕТ исключает подмену доверенного API/runtime, но не отменяет явно обещанную обработку неполного ответа.

Две обязанности различны: (а) проверить пригодность ответа, (б) из полного ответа выбрать только свои sha/workflow. Из неприменимости записи к (б) не следует освобождение от (а). Фраза о контрпримере на конформном входе не отменяет соседнее прямое обязательство отказать на неконформном: иначе весь названный malformed-класс защиты исчез бы.

Собственный прогон доказывает **ложный допуск относительно обязательства отказать на неполный API** через поддерживаемый публичный CLI. Он **не доказывает** выбор чужого события, реальный запуск GitHub с таким ответом или допуск фактически проваленного собственного required check. Здесь android выбран правильно; нарушение состоит именно в rc0 вместо обязательного именованного rc1. Такое уточнение уже есть в adversary v2, поэтому его блок не требует преувеличения последствий.

Отказ на этой странице не является запрещённым ложным отказом: отсутствие path не разрешено грамматикой полного workflow_run. Полная чужая запись, напротив, должна оставаться безвредной. Возможность/частота «честно неполной» записи в живом GitHub не установлена и для этого решения не нужна: malformed/неполнота — явно заявленный сценарий frozen. Исключить его ссылкой на предполагаемую безошибочность API нельзя.

## Вопрос 2 — конечный ремонт и исполнители

Открытый production-блок один: silent-drop неполной workflow_run до проверки структурной полноты. Решение: **исправить способом клетка**, с узкой production-правкой существующей проверки; не объявлять остаточным риском и не менять frozen.

Порядок:

1. **Architect** в `fixtures/workshop_project/ci_required_checks_243/` добавляет `event-foreign-incomplete` на приведённый вход: rc1, именованный CI_REQUIRED_CHECKS_EVENT, раздельные трубы; полный чужой sha и полный другой workflow сохраняют правильный допуск. Привязка предметной порчи/ста́ба к клетке и честному соседу — в коде существующей семьи/model.LINKS по Н-39. Ошибочный механизм уже существует: пропуск чужого sha до общей проверки; не изобретать иной специальный запрет. На текущем OBJECT новая клетка обязана быть адресно красной, честная модель — зелёной. Уточнить SDACHA/свидетельство в той же зоне. Не переписывать контракт ради списка клеток.
2. **Implementer** меняет только необходимое в своей frozen-зоне: `scripts/check_ci_gate.sh`. Убрать раннее освобождение чужого строкового head_sha от существующей проверки dict/int id/string head_sha/path/event; эта проверка должна пройти по **всем** записям перед фильтром mine. Исправить противоречащий этому комментарий. Точный фильтр sha/path, max id и последующие правила события оставить по прежнему обязательству. Это одна проверка полноты, без новой грамматики, retry, API-запросов или второго парсера. Остальные разрешённые implementer-пути (`scripts/profile_resolver.sh`, `harness.project.json`, `fixtures/ci_b_087/_toy.sh`, `_orakul.py`, `fixtures/check_ci_gate/_repo.sh`) данным дефектом не затронуты и менять их не требуется.
3. **Reviewer** проверяет реальную дельту и предъявленную красную→зелёную клетку: не только отсутствие continue по тексту, но отказ неполного чужого run при сохранении полных соседей. Проверяет, что стаб воспроизводит именно существовавший пропуск, а не посторонний дефект; затем существующие обязательные scoped-команды/интеграцию в рамках своего полного вызова.

Почему не «граница»: исключение неполных чужих записей сузило бы уже обещанную защиту. Почему не «канон/инструмент»: JSON-парсер не устанавливает полноту структурных полей. Почему не «снятие»: потребность получать событие не отменяется. Новая строка НЕ ЗАЩИЩАЕТ не нужна — дефект исправляется, риск не принимается.

Прежние тестовые остатки о swallowed resolver и success-before-max по v2 уже адресно закрыты; их заново не открываю и не выдаю чужие прогоны за свои. Исторический К-04 о двух mock-файлах остаётся у reviewer согласно v1/v2, не относится к настоящему production-блоку и не разрешается этим арбитражем.

## Вопрос 3 — следующий суд

**Третий adversary не нужен; исполнение этой одной проверки и адресной клетки проверяет reviewer в ещё не начатом штатном вызове 243 (кап 2), без нового adversary-круга.**

Основание — замер отделил общий пропуск от полных соседей, а исправление возвращает уже существующую проверку на все элементы; неизвестного механизма или смены риска не требуется. По config/judges-policy.json adversaryCalls=2, onExhaustion=arbiter; два содержательных FAIL уже исчерпали этот бюджет. Решение не даёт санкции на третий вызов и не превращает FAIL в accept. Reviewer получает полный штатный предмет, а закрытие этого блока проверяет адресно. Обязательные подписи и машинные двери сохраняются: если отдельная дверь требует новой adversary-подписи, этот файл не её замена и не разрешение обхода; без отдельной санкции владельца вызова сверх капа нет. Здесь инженерной необходимости такого вызова не установлено.

## Вопрос 4 — что не решалось

Не выбираю дословный текст диагностики; нужен именованный отказ, а не косметическое совпадение фразы. Не переоцениваю И1–И6 вне дефекта, живой GitHub/его права и частоту повреждённых ответов. Широкая батарея, новая клетка и исправленный production арбитром не запускались: исправление исполняют назначенные роли после этого решения. Новых тестов/оракулов или production-кода арбитр не добавляет.

Сужения обязательства, смены разрешённого риска и нового бюджета это решение не предусматривает; вопрос о воле владельца не открыт. Для завершения инженерного блока требуются перечисленные правка, клетка и проверка reviewer, а не новый арбитраж.
