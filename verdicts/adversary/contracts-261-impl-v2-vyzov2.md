FAIL
OBJECT=813bd294627fba6d15bfdaf4f3d4f82d0175c778
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=261; фаза=реализация v2; роль=adversary; вызов=2; сессия=Adv261d; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=813bd294627fba6d15bfdaf4f3d4f82d0175c778; предыдущий=Adv261b FAIL 87e2ab7ce (два дефекта: COMPOSE_FORMAT-эффекты, Infinity-тик; повтор исправления, 246); исключение=246.

## БЛОКИРУЕТ — И3: COMPOSE_FORMAT после записи runtime

ОБЯЗАТЕЛЬСТВО: `contracts/261-stend-prodlenie-dopuskov.md:45` — до отказа COMPOSE_FORMAT нет каталогов/процессов; в контексте исправления Adv261b отказ не должен оставлять материализованный runtime. README 261 заявляет, что отказ COMPOSE_FORMAT не оставляет файлов.

СОСТОЯНИЕ: публичный prepare с валидными synthetic config, secret и base Compose; candidateDir уже существует (повтор подготовки поддержан), но путь `compose.renewal.yml` занят каталогом. Код `prepare` в `ops/server/stend/agent/renewal.py` сначала вызывает `stable_private(runtime, ...)`, потом пытается записать overlay; OSError от overlay классифицируется как COMPOSE_FORMAT без отмены runtime. Это другая достижимая ветвь того же класса частичной материализации, а не специально добавленная мутация.

НАБЛЮДЕНИЕ, rc процесса пробы 0:
```
overlay-is-directory rc 1 out 'RENEWAL: COMPOSE_FORMAT\n' runtime-created True
```
Воспроизведение: создать `World(Path(tempdir))` из `fixtures/workshop_project/stend_renewal_261/probe.py`, `w.write()`, создать `Path(w.config['candidateDir'])` и в нём каталог `compose.renewal.yml`; вызвать `renewal.main(['prepare','--config',str(w.config_path)])` и проверить существование `renewal-runtime.cjs`. Требуемое свойство: отказы, возвращаемые как COMPOSE_FORMAT, не оставляют новых файлов/эффектов даже при отказе записи второго файла. ПРОИСХОЖДЕНИЕ: узкое-закрытие; КЛАСС: К-10. Повтор класса эффектов Adv261b: при споре о границе классификации отказа — арбитру вопрос, допускает ли И3 оставшийся runtime после COMPOSE_FORMAT.

Дополнительно вход без образа в форме пустого/null значения: prepare возвращает PREPARED и создаёт файлы, а не диагностирует неподдержанный образ. Команда и результат ниже. Наличие ключа не гарантирует пригодный image; это отдельный наблюдаемый риск валидации, а не основание для второго независимого блока без дополнительного разрешения семантики Compose.

## Воспроизведение прежних блоков и соседей

Синтетический `World`, отсутствующий candidateDir, удалено `services.role-bootstrap.image`; отдельный лог с буквальным Infinity; прямой `renewal.main`, процесс пробы rc0:
```
missing-image rc 1 out 'RENEWAL: COMPOSE_FORMAT\n' candidate False files []
empty-image rc 0 out 'RENEWAL: PREPARED\n' candidate True files ['compose.renewal.yml', 'renewal-runtime.cjs']
null-image rc 0 out 'RENEWAL: PREPARED\n' candidate True files ['compose.renewal.yml', 'renewal-runtime.cjs']
missing-api rc 1 out 'RENEWAL: COMPOSE_FORMAT\n' candidate False files []
missing-migration rc 1 out 'RENEWAL: COMPOSE_FORMAT\n' candidate False files []
env-list rc 1 out 'RENEWAL: COMPOSE_FORMAT\n' candidate False files []
command-string rc 1 out 'RENEWAL: COMPOSE_FORMAT\n' candidate False files []
command-nonnode rc 1 out 'RENEWAL: COMPOSE_FORMAT\n' candidate False files []
invalid-config rc 1 out 'RENEWAL: CONFIG_FORMAT\n' candidate False files []
bad-secret rc 1 out 'RENEWAL: SECRET_FORMAT\n' candidate False files []
missing-secret rc 2 out 'RENEWAL: SECRET_FILE\n' candidate False files []
empty-command rc 1 out 'RENEWAL: COMPOSE_FORMAT\n' candidate False
observe Infinity rc 1 out 'RENEWAL: TICK_NOT_OBSERVED\n'
observe NaN rc 1 out 'RENEWAL: TICK_NOT_OBSERVED\n'
observe -Infinity rc 1 out 'RENEWAL: TICK_NOT_OBSERVED\n'
observe overflow rc 1 out 'RENEWAL: TICK_NOT_OBSERVED\n'
observe bool rc 1 out 'RENEWAL: TICK_NOT_OBSERVED\n'
observe string rc 1 out 'RENEWAL: TICK_NOT_OBSERVED\n'
observe object rc 1 out 'RENEWAL: TICK_NOT_OBSERVED\n'
observe huge rc 1 out 'RENEWAL: TICK_NOT_OBSERVED\n'
observe boundary rc 0 out 'RENEWAL: OBSERVED\n'
observe good rc 0 out 'RENEWAL: OBSERVED\n'
observe duplicate rc 0 out 'RENEWAL: OBSERVED\n'
observe BOM rc 1 out 'RENEWAL: TICK_NOT_OBSERVED\n'
observe NUL rc 1 out 'RENEWAL: TICK_NOT_OBSERVED\n'
observe no-final-LF rc 0 out 'RENEWAL: OBSERVED\n'
observe CRLF rc 0 out 'RENEWAL: OBSERVED\n'
```
Во всех строках наблюдения корректны прочие поля тика и since-ms=1000; huge — 5000 цифр, duplicate — `time:999,time:2000`. Дубликат принимается по последнему значению; неоднозначность — остаток reviewer, не приписываю контракту запрета duplicate-ключей в JSONL. CRLF и отсутствие завершающего LF с валидной записью — честные положительные контроли, не свидетельства неструктурного шума. Старая точная атака missing-image закрыта; полное свойство отказов — нет. Infinity закрыт.

## Мутации проверки — ловец architect, reviewer проверяет честность

Все мутации отдельно в `git clone --local --no-hardlinks . tmp/mut`, после каждой исходный файл возвращён; B запускается `nice -n 10 bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --repo "$PWD/tmp/mut"`. Выводы — сырые итоговые строки и именованные красные клетки:
```
MUTATION early-empty-command
CELLS 255 FAILURES 0
stderr:  RC 0
MUTATION exclusive-time
CELL observe-since-boundary RED RC_OR_OUTPUT
CELLS 255 FAILURES 1
stderr:  RC 1
MUTATION group-mask
CELL secret-group-readable RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELLS 255 FAILURES 1
stderr:  RC 1
MUTATION empty-log
CELL observe-empty-log RED RC_OR_OUTPUT
CELLS 255 FAILURES 1
stderr:  RC 1
```
Первая мутация добавляет `if original == []: Path(config['candidateDir']).mkdir(parents=True, exist_ok=True)` непосредственно перед существующим отказом пустой команды. Честный путь выше отказал без каталога; мутант оставляет каталог. Это ОСТАТОК покрытия проверки, не самостоятельный production-блок по `judges.policy.testFinding=residual`. Три остатка предыдущего вердикта теперь пойманы соответствующими клетками. Условная нейтрализация PATH из предыдущего вердикта отдельно не перегонялась: NOT_RUN, ловец reviewer.

## Контроли

`TMPDIR=$PWD/tmp/j`; B указан выше. Прогоны по одному, `nice -n 10`, для синтаксиса задан `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Сырые итоговые строки:
```
COMMAND --repo
CELLS 255 FAILURES 0
RC 0
COMMAND --model
CELLS 255 FAILURES 0
RC 0
COMMAND --stabs
STABS 248 ZHIVYH 0
CELLS 255 FAILURES 0
RC 0
COMMAND --catalog
CELLS 255 STABS 248
RC 0
COMMAND --sintaksis
RC 0
```
Позитивный контроль --model зелёный, --stabs проверяет честных соседей. Батарея содержит прежние 244 клетки; все 255 зелёные. `diff -u fixtures/workshop_project/stend_renewal_261/reference.py ops/server/stend/agent/renewal.py` rc1: файлы не побайтово равны; полного доказательства семантической эквивалентности нет. README по Infinity и протестированным предвалидациям соответствует; утверждение об отсутствии файлов при любом COMPOSE_FORMAT нарушено указанной пробой. `git diff --stat 21b836d61 813bd2946`: production-пути `ops/server/stend/agent/renewal.py`, `ops/server/README.md` — в зоне implementer; fixture-изменения в зоне architect. Реальный Docker/PG и живой тик — NOT_RUN по запрету выкладки.

Строк с ловцом adversary в НЕ ЗАЩИЩАЕТ нет: привилегированный доступ, изменение секрета, продукт190, реальные PG/UID, настоящий тик и стороннее логирование отданы reviewer/оператору/консультанту.

МОДЕЛЬНЫЙ СЛЕД: `bash scripts/models_actual.sh --tsv --bind --session Adv261d`, rc0:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv261d	813bd294627fba6d15bfdaf4f3d4f82d0175c778
adversary	openai-codex/gpt-6.1-terra	allowed	Adv261d	813bd294627fba6d15bfdaf4f3d4f82d0175c778
```
