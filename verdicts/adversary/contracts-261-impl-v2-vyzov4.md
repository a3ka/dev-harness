accept
OBJECT=ea43444faf6067c75cda5d00b98b7b67bf799345
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=261; фаза=реализация v2; роль=adversary; вызов=4; сессия=Adv261f; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=ea43444faf6067c75cda5d00b98b7b67bf799345; предыдущий=Adv261e FAIL (Б-1; повтор исправления, 246); исключение=246.

## Решение

Б-1 закрыт на проверенном множестве: пять полей × четыре положения/вида переноса плюс честный сосед, независимо для production и reference. Блокирующих нарушений на адресной дельте не найдено. Это scoped-повтор исправления, не полный новый суд; живой PG, Docker, деплой и hourly tick NOT_RUN.

Команда адресного прогона: `nice -n 10 python3 tmp/j/attack.py` (одноразовая программа импортировала fixture `probe.py`, вызывала `run_cell(repo, model_dir, name)` для всех `LINE_CASES`, а также три регрессионные клетки). rc=0; сырой вывод сокращён только однотипными строками:
```
production line-principalId-lf-tail OK
production line-principalId-cr-tail OK
production line-principalId-lf-head OK
production line-principalId-lf-middle OK
production line-principalId-plain OK
production line-commandId-lf-tail OK
production line-commandId-cr-tail OK
production line-commandId-lf-head OK
production line-commandId-lf-middle OK
production line-commandId-plain OK
production line-candidateDir-lf-tail OK
production line-candidateDir-cr-tail OK
production line-candidateDir-lf-head OK
production line-candidateDir-lf-middle OK
production line-candidateDir-plain OK
production line-composeFile-lf-tail OK
production line-composeFile-cr-tail OK
production line-composeFile-lf-head OK
production line-composeFile-lf-middle OK
production line-composeFile-plain OK
production line-secretFile-lf-tail OK
production line-secretFile-cr-tail OK
production line-secretFile-lf-head OK
production line-secretFile-lf-middle OK
production line-secretFile-plain OK
production compose-format-no-effects OK
production compose-format-overlay-write-failure OK
production observe-nonjson-constant OK
reference line-principalId-lf-tail OK
reference line-principalId-cr-tail OK
reference line-principalId-lf-head OK
reference line-principalId-lf-middle OK
reference line-principalId-plain OK
reference line-commandId-lf-tail OK
reference line-commandId-cr-tail OK
reference line-commandId-lf-head OK
reference line-commandId-lf-middle OK
reference line-commandId-plain OK
reference line-candidateDir-lf-tail OK
reference line-candidateDir-cr-tail OK
reference line-candidateDir-lf-head OK
reference line-candidateDir-lf-middle OK
reference line-candidateDir-plain OK
reference line-composeFile-lf-tail OK
reference line-composeFile-cr-tail OK
reference line-composeFile-lf-head OK
reference line-composeFile-lf-middle OK
reference line-composeFile-plain OK
reference line-secretFile-lf-tail OK
reference line-secretFile-cr-tail OK
reference line-secretFile-lf-head OK
reference line-secretFile-lf-middle OK
reference line-secretFile-plain OK
reference compose-format-no-effects OK
reference compose-format-overlay-write-failure OK
reference observe-nonjson-constant OK
```
`OK` означает, что oracle клетки проверил точные rc/строку, пустой stderr, неизменность base и снимок эффектов при отказе; plain проверяет PREPARED и файлы. Проверка COMPOSE_FORMAT и Infinity — регрессии Adv261b; отказ записи overlay — Adv261d.

Дополнительно те же production/reference через main: U+2028, U+0085, VT, FF, NUL в хвосте principalId, commandId, двух URL и трёх путей. Идентификаторы/URL: rc1 SECRET_FORMAT без каталога; NUL путей: rc1 CONFIG_FORMAT; остальные символы путей допустимы каноном: candidateDir PREPARED, отсутствующий composeFile COMPOSE_FORMAT, отсутствующий secretFile SECRET_FILE. Оба субъекта совпали; это не доказывает непротестированные существующие файлы со всеми такими именами.

VM runtime-world сравнил bootstrap/api production и reference: четыре поля секрета, честный uppercase UUID и суффиксы LF, CR, U+2028, U+0085, NUL. Для честных — api rc0/1 execve, bootstrap rc0/BOOTSTRAPPED; для каждого суффикса rc1 `RENEWAL: SECRET_FORMAT\n`, 0 событий, оба рантайма. Хост-команда `node tmp/j/regex.cjs` rc0: для `a`+LF/CR/U+2028/U+0085 и `/^a$/` и `/^a(?![\s\S])/` дали false, для `a` — true. В JavaScript без multiline `$` не принимает завершающий LF, в отличие от Python `re.search`; производство загружает свою схему из `agent/renewal.schema.json`, runtime содержит отдельные regexp для идентификаторов и побайтовый URL_PATTERN. Общая эквивалентность на всех строках не доказана.

## Барьеры и мутация

`export TMPDIR="$PWD/tmp/j" VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`; далее каждый прогон `nice -n 10 bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh`:
```
--repo .      CELLS 291 FAILURES 0    rc=0
--model       CELLS 291 FAILURES 0    rc=0
--stabs       STABS 273 ZHIVYH 0; CELLS 291 FAILURES 0    rc=0
--catalog     CELLS 291 STABS 273    rc=0
--sintaksis                          rc=0
```

Изолированная мутация: `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"`; в копии production-схемы вернуть `$` вместо `(?![\s\S])` только в `commandId`. `nice -n 10 bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh --repo tmp/mut`, сырой результат:
```
CELL line-commandId-lf-tail RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION
CELL line-commandId-plain GREEN
CELL schema-canon RED SCHEMA_DRIFT
CELLS 291 FAILURES 2
MUTANT_RC=1
```
То есть не только сравнение байтов: различающая клетка поймала восстановленный механизм, честный сосед зелён. Остальные обязательные классы обманных стабов отдельно не запускались в этом узком повторе; авторская батарея stabs — не свидетельство дополнительных независимых мутаций.

`cmp fixtures/workshop_project/stend_renewal_261/renewal.schema.json ops/server/stend/agent/renewal.schema.json`: rc0. `git diff --stat 2a3a27cc8 ea43444fa -- ops/`:
```
 ops/server/README.md                       |  16 +++-
 ops/server/stend/agent/renewal.py          | 122 +++++++++++++++++++++++++----
 ops/server/stend/agent/renewal.schema.json |  12 +--
 3 files changed, 129 insertions(+), 21 deletions(-)
```
В зоне implementer. Однако требуемая проверка `git diff --name-only 2a3a27cc8 ea43444fa -- contracts frozen` выдала `contracts/263-dver-181-m1-pereimenovannyj-fail.md`, не пустоту. `git log --oneline 2a3a27cc8..ea43444fa -- contracts frozen` пуст: наблюдаемое расхождение относительно этой базы не доказывает правку 263 в кандидатных коммитах; оркестратору проверить интеграцию основы, не приписывая это implementer.

## Остатки и пределы

Текущий remote `git fetch --no-tags origin wip/261/adversary` rc0, но `git show FETCH_HEAD:verdicts/adversary/contracts-261-impl-v2.md` rc128: `fatal: path 'verdicts/adversary/contracts-261-impl-v2.md' does not exist in 'FETCH_HEAD'`. Поэтому первоначальные формулировки R-1…R-7 не доступны для самостоятельной перепроверки; их закрытие не утверждается, ловец reviewer. Дополнительная находка deploy.schema 254 из задания — вне области 261, наблюдение, не блок. Другие классы входов (суррогаты, сверхдлинные значения и отдельные поля Compose) в этом адресном прогоне NOT_RUN.

МОДЕЛЬНЫЙ СЛЕД, полный вывод `bash scripts/models_actual.sh --tsv --bind --session Adv261f`, rc0:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv261f	ea43444faf6067c75cda5d00b98b7b67bf799345
adversary	openai-codex/gpt-6.1-terra	allowed	Adv261f	ea43444faf6067c75cda5d00b98b7b67bf799345
```
