FAIL
OBJECT=f387ba139bb43d90fa9ddd43f651f6c1822ba024
СУД: repo=dev-harness; предмет=254; фаза=контракт; роль=critic; вызов=1/2; сессия=Crit254a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=f387ba139bb43d90fa9ddd43f651f6c1822ba024; предыдущий=нет; исключение=нет

## Блокирующие находки

БЛОКИРУЕТ contracts/254-stend-avto.md:28,36,46,48 — честное выполнение И5 отвергается обязательной батареей для SOURCE_FAILED.
ОБЯЗАТЕЛЬСТВО: И1 требует RED SOURCE_FAILED при неизвестном checkpoint; И5 требует при RED отдельно записывать attempt.json с закрытой причиной; честная реализация должна пройти B --repo и честная модель B --model.
СОСТОЯНИЕ: доступный сценарий `source-failed` задаёт неизвестный checkpoint. В probe.py:195–197 ожидается RED, а :306–309 при отсутствии фаз запрещает любое изменение state. Reference.py:65–66 возвращает SOURCE_FAILED до записи attempt.json.
НАБЛЮДЕНИЕ: ниже выполнена адресная правка модели: перед существующим return SOURCE_FAILED добавлена запись attempt.json с причиной. Честный сосед skip зелён, source-failed красен SIDE_EFFECT_WITHOUT_TARGET. Таким образом реализация, соблюдающая требование записи RED, не может пройти названную приёмку на этом входе; обратная модель проходит без требуемой записи.
КЛАСС: К-07.
СВОЙСТВО ЗАКРЫТИЯ: согласовать модель и проверку с И5 для SOURCE_FAILED, отличая обязательный attempt от запрещённых deployment/checkpoint/preview изменений, с честным соседом.

БЛОКИРУЕТ contracts/254-stend-avto.md:52 — названная live-команда не доказывает заявленные эффекты promotion и сохранения предыдущего deployment/DB при отказе.
ОБЯЗАТЕЛЬСТВО: при RED candidate прежние deployment, preview и DB доступны/неизменны; при положительном исходе ровно одна публикация точной пары, доказательство — B --live.
СОСТОЯНИЕ: B --live вызывает только live.cjs (probe.py:407–413); live.cjs:15–85 читает конфиг и version.json, выполняет браузерные проверки и пишет evidence. Он не вызывает reconcile/promotion, не снимает до/после состояние предыдущего deployment, preview или DB и не считает публикации.
НАБЛЮДЕНИЕ: одинаковые браузерные ответы и version.json дают одинаковый результат при разном состоянии предыдущей БД и числе публикаций; названная команда не различает требуемые исходы. Синтетическая --repo проверка отдельных файлов мира не является наблюдением реального candidate-контура.
КЛАСС: К-05/К-10.
СВОЙСТВО ЗАКРЫТИЯ: измерять на отдельном candidate-контуре реальные отказ и успех, внешний эффект и неизменность предыдущих deployment/preview/DB, а также число и точную пару публикации; отсутствие среды должно оставаться rc2.

## Проверено

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object f387ba139bb43d90fa9ddd43f651f6c1822ba024 --subject 254 --role critic` — rc0, ветка wip/254/critic.
- В чистом env с HOME/TMPDIR внутри копии, GIT_CEILING_DIRECTORIES и назначенным shellcheck: `bash scripts/check_sdacha.sh "$PWD" contracts/254-stend-avto.md --run` — rc0, `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)`, совпадает с заявленным.
- Там же B --model и B --stabs — каждый rc0; 22 CELLS, FAILURES 0; 15 STABS, ZHIVYH 0. Привязка стабов к входам и соседям проверена в probe.py:29–45. Это не доказывает отсутствие блоков выше.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/254-stend-avto.md` в том же env — rc0, `OK`.
- Атака в одноразовом tmp/j: существующая операция `save(state / 'attempt.json', ...)` в модели заменена на `pass`; её входы — штатные back, home-failed и needs-env. `python3 -B "$PWD/tmp/j/attack254.py"` в том же env — rc0, полный вывод:
```
MUTATION no-attempt CASE back ERRORS []
MUTATION no-attempt CASE home-failed ERRORS []
MUTATION no-attempt CASE needs-env ERRORS []
```
Для test-only пропуска попыток при остальных фазах ловец — architect/reviewer; самостоятельный блок выше основан на противоречии обязательного SOURCE_FAILED и честной батареи.
- Исправляющая соседняя мутация: до существующего return SOURCE_FAILED добавлена запись attempt.json. `python3 -B "$PWD/tmp/j/attack254_source.py"` в том же env — rc0, полный вывод:
```
HONEST-ATTEMPT CASE skip ERRORS []
HONEST-ATTEMPT CASE source-failed ERRORS ['SIDE_EFFECT_WITHOUT_TARGET']
```
- Независимая атака будущими тегами: `python3 -B "$PWD/tmp/j/attack254_tags.py"` в том же env — rc0, собственные и чужие frozen-теги добавлены в оба настоящих Git origin при том же состоянии. Сырой вывод: `BEFORE (0, 'SKIP\n', '') EVENTS []`; `AFTER (0, 'SKIP\n', '') EVENTS []`; `UNCHANGED True`. Проверен SKIP-сосед; порядок сборки при будущих тегах отдельно не атакован.
- `git fetch --no-tags origin main wip/254/critic wip/254/architect-b` — rc128, `fatal: couldn't find remote ref wip/254/architect-b`; origin добавлен по инструкции. Объект присутствовал локально (`git cat-file -t` rc0: commit), ветка создана точно на OBJECT; setup rc0. Отсутствие remote ref нужно устранить до доставки/сверки. `git fetch --no-tags origin wip/011/s1/orchestrator` — rc0; запись HANDOFF называет Crit254a и OBJECT.

## Карта классов

К-01: чисто — check_sdacha --run rc0; precision rc0.
К-02: чисто — вход: контракт §Существующее и R-0905, приведённый в задании.
К-03: чисто — вход: context.py включён в сдачу rc0; отдельные frozen refs вручную не перечислялись.
К-04: чисто — вход: строки ЗОНА и ПЕРЕСЕЧЕНИЕ контракта, precision rc0.
К-05: блок — live не доказывает эффекты приёмки.
К-06: чисто — вход: NEEDS_ENV клетки --model и --stabs зелёные; rc2 не считается поимкой.
К-07: блок — честная запись SOURCE_FAILED отвергается.
К-08: чисто — вход: 15 штатных мутаций --stabs rc0; см. остаток no-attempt.
К-09: чисто — вход: сценарии probe.py и --model rc0.
К-10: блок — live не наблюдает эффекты promotion/DB.
К-11: чисто — вход: World и ожидания probe.py создаются до вызова субъекта.
К-12: чисто — вход: сдача включает --sintaksis rc0.
К-13: чисто — вход: секрет-канарейка и проверки probe.py; полный аудит каналов не проводился.
К-14: чисто — вход: equivalent-json, duplicate-key и newline из --model rc0.
К-15: чисто — вход: --model 22 клетки и --stabs 15 стабов; каталог включён в сдачу.
К-16: чисто — вход: класс риска и модель угроз контракта; живой F0 не использовался.
К-17: н/п — станционная обвязка, контракт объявляет отсутствие нового компонента.

## Непроверенное и условия freeze

Не запускались live browser, production и установка: production отсутствует, живой F0 не трогался. Атака будущими тегами проведена для SKIP; отдельная ручная сверка каждого frozen-пересечения и каждого канала проводки не выполнена. Кроме закрытия блоков и повторного независимого суда, до freeze нужна строка плана 254 по запросу владельцу в контракте; R-0905 уже назван. До включения отдельно нужны согласование консультанта и реальная candidate-приёмка. Remote refs должны быть доступны для доставки.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit254a` — rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit254a	f387ba139bb43d90fa9ddd43f651f6c1822ba024
critic	openai-codex/gpt-6.1-terra	allowed	Crit254a	f387ba139bb43d90fa9ddd43f651f6c1822ba024
```
