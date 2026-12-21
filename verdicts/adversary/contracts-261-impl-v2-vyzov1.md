FAIL
OBJECT=21b836d61667bde032a08b48c1551a497d4be003
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=261; фаза=реализация v2; роль=adversary; вызов=1; сессия=Adv261b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=21b836d61667bde032a08b48c1551a497d4be003; предыдущий=нет; исключение=нет.

## БЛОКИРУЕТ 1 — частичная материализация при отказе И3

ОБЯЗАТЕЛЬСТВО: frozen 261/2, `contracts/261-stend-prodlenie-dopuskov.md:45`: неподдержанный base Compose даёт COMPOSE_FORMAT до создания каталогов и процессов. Публичный `prepare` поддерживает переданный оператором base Compose и обязан отказать без эффектов.

СОСТОЯНИЕ: валидные конфигурация и приватный синтетический secret из `probe.py:World`; из base Compose удалено только `services.role-bootstrap.image`; кандидатный каталог изначально отсутствует. `prepare` создаёт каталог и копирует runtime до обращения к обязательному `role['image']` (`ops/server/stend/agent/renewal.py`, функция `prepare`).

НАБЛЮДЕНИЕ: прямой запуск `main(['prepare','--config', ...])` на неизменённом OBJECT, вывод пробы (rc процесса-пробы 0):
```
missing-image rc= 1 output= 'RENEWAL: COMPOSE_FORMAT\n' candidate= True files= ['renewal-runtime.cjs']
```
Воспроизведение: создать `World(Path(tempdir))` из `fixtures/workshop_project/stend_renewal_261/probe.py`, вызвать `w.write()`, удалить `w.base['services']['role-bootstrap']['image']`, записать `yaml.safe_dump(w.base)` в `w.compose`, вызвать production `main` с `w.config_path`, проверить наличие `Path(w.config['candidateDir'])` и содержимое. Класс причины: валидация позднее побочных эффектов. Требуемое свойство: любой COMPOSE_FORMAT до первого изменения кандидата, включая отсутствие image и частичные отказы подготовки, а не только проверенный батареей синтаксический отказ. Весь мир локальный, Docker/PG не вызываются.

## БЛОКИРУЕТ 2 — не-JSON становится свидетельством тика И5

ОБЯЗАТЕЛЬСТВО: frozen `contracts/261-stend-prodlenie-dopuskov.md:49`: читается JSONL, неструктурный шум не становится свидетельством, время числовое и не старее since-ms.

СОСТОЯНИЕ: сохранённый лог содержит единственную строку `{"time":Infinity,"msg":"service lifecycle tick","renewed":[{"serviceRole":"brokeros_agent_router","scopeId":"s","untilAt":"u"}]}`; since-ms=1000. `Infinity` не является JSON-числом; стандартный Python `json.loads` без parse_constant тем не менее принимает его и сравнение проходит. Это достижимый файл лога для публичной операции observe, не настоящий тик.

НАБЛЮДЕНИЕ: прямой вызов production `main` на OBJECT (процесс пробы rc0):
```
infinity-tick rc= 0 output= 'RENEWAL: OBSERVED\n'
```
Воспроизведение: записать приведённую строку в изолированный файл и вызвать `python3 ops/server/stend/agent/renewal.py observe --log-file <файл> --since-ms 1000`. Должно быть rc1 `RENEWAL: TICK_NOT_OBSERVED`. Класс причины: нестрогий JSON и неограниченное не-конечное время; свойство закрытия — только корректная JSON-запись с конечным числовым временем может свидетельствовать о тике.

## Остатки проверки — architect, ловец reviewer

Действует `judges.policy.testFinding=residual`: зелёная обманная мутация при честном production сама по себе не блок. Мутации по одной в одноразовом `git clone --local --no-hardlinks` внутри копии, B на каждый мутант; входы синтетические.

1. `stamp >= since_ms` → `stamp > since_ms` в `renewal.py`. `nice -n 10 bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --repo "$PWD/tmp/mut"` rc0, `CELLS 244 FAILURES 0`. Дополнительный локальный лог с `time=1000`, `--since-ms 1000`:
```
honest rc= 0 output= 'RENEWAL: OBSERVED\n'
mutant rc= 1 output= 'RENEWAL: TICK_NOT_OBSERVED\n'
```
Должна различать отдельная положительная граничная клетка И5; имеющиеся tick-good=2000 и tick-old=999 не различают равенство.
2. `target.stat().st_mode & 0o077` → `target.stat().st_mode & 0o007`: rc0 `CELLS 244 FAILURES 0`, хотя файл режима 0640 становится принимаемым; имеющийся public-secret использует 0644. Нужна отрицательная клетка группового чтения.
3. Перед окончательным `raise Refusal('TICK_NOT_OBSERVED')` добавить `if Path(path).stat().st_size == 0: return`: rc0 `CELLS 244 FAILURES 0`; пустой файл ошибочно свидетельствует об успехе. Нужна отдельная пустая JSONL-клетка, не только пустой массив.
4. Там же добавить `if not os.environ.get('PATH'): return`: rc0 `CELLS 244 FAILURES 0`. Это условная нейтрализация для отсутствующего PATH, не доказательство дефекта production или реального отсутствия инструмента; отдельный вызов отсутствующего инструмента с rc127 не выполнен (NOT_RUN).

Команда для пунктов 2–4: в подкопии заменить указанный фрагмент на указанный, затем B `--repo <подкопия>`; между мутациями восстанавливать исходные байты. Сырой итог каждого запуска:
```
MUTATION group-readable-secret 'target.stat().st_mode & 0o077' -> 'target.stat().st_mode & 0o007'
rc 0 summary CELLS 244 FAILURES 0 stderr ''
MUTATION empty-log-success "    raise Refusal('TICK_NOT_OBSERVED')" -> "    if Path(path).stat().st_size == 0: return\n    raise Refusal('TICK_NOT_OBSERVED')"
rc 0 summary CELLS 244 FAILURES 0 stderr ''
MUTATION command-not-found-success "    raise Refusal('TICK_NOT_OBSERVED')" -> "    if not os.environ.get('PATH'): return\n    raise Refusal('TICK_NOT_OBSERVED')"
rc 0 summary CELLS 244 FAILURES 0 stderr ''
```

## Контроли и границы

B = `bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh`; TMPDIR внутри копии; команды выполнены последовательно с `nice -n 10`. Сырые итоговые строки:
```
COMMAND --repo .
CELLS 244 FAILURES 0
RC 0
COMMAND --model
CELLS 244 FAILURES 0
RC 0
COMMAND --stabs
STABS 237 ZHIVYH 0
CELLS 244 FAILURES 0
RC 0
COMMAND --catalog
CELLS 244 STABS 237
RC 0
COMMAND --sintaksis
RC 0
```
`--model` — положительный контроль; `--stabs` также выполнил честного соседа для каждого из 237 стабов. Для синтаксиса задан `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. На начало нагрузка `/proc/loadavg`: `9.70 11.31 12.24 10/14109 2630846`. Зоны implementer покрывают все пути из `git diff-tree --no-commit-id --name-only -r 89c806f11` и `82cf7a6a3`; реальный стенд, Docker и PG не запускались. Отдельные пробы гонок и истинных внешних отказов rc127 — NOT_RUN, не считать зелёными.

Контракт не назначает adversary ловцом ни одной строки НЕ ЗАЩИЩАЕТ: привилегированный доступ и изменения секрета — reviewer/оператор; семантика продукта — reviewer/консультант; реальные PG и UID — reviewer/оператор; живой тик — оператор/консультант; сторонние логи — reviewer/оператор. Поэтому обязательных строк остатка с ловцом adversary нет; эти реальные проверки не выполнялись.

МОДЕЛЬНЫЙ СЛЕД: `bash scripts/models_actual.sh --tsv --bind --session Adv261b`, rc0, полный вывод:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv261b	21b836d61667bde032a08b48c1551a497d4be003
adversary	openai-codex/gpt-6.1-terra	allowed	Adv261b	21b836d61667bde032a08b48c1551a497d4be003
```
