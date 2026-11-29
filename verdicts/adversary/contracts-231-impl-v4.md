accept
OBJECT=10250ffd9087ae8df244fbfee5fcbb49d7497e3f
СУД: repo=dev-harness; предмет=231; фаза=реализация; роль=adversary; вызов=4 (узкий; слово владельца R-0252 после арбитража Arb231; SANKCIJA 14:09:33Z); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv231d; предыдущий=verdicts/adversary/contracts-231-impl-v3.md

## Граница и исходное состояние

Закрытие К-08 подтверждено: оба точных однооперационных мутанта пойманы, 0 прошли; 7 адресных красных срабатываний, 2 дополнительных независимых соседних красных срабатывания. Честные и противоположные роли остаются зелёными. Нового доказанного блокирующего нарушения в разрешённой области нет. Это не полный adversary и не reviewer. Модель-факт и независимость оркестратор сверяет по трассе; CI данным вердиктом не объявляется зелёным.

Собственная копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t1b81d69c5/m`. Первое действие `git switch -C wip/231/adversary 10250ffd9087ae8df244fbfee5fcbb49d7497e3f && git rev-parse HEAD`: rc 0, HEAD `10250ffd9087ae8df244fbfee5fcbb49d7497e3f`. Эксперименты в собственном `git clone --no-hardlinks . tmp/adv231d-experiment`, rc 0, с отдельным `.git`, без push. TMPDIR внутри клона, VALIDATE_STD_PYTHON=/usr/bin/python3, VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, PYTHONDONTWRITEBYTECODE=1. WORKTREE задания не использован для записи.

`git diff --exit-code 186d524e9 10250ffd9 -- scripts/done_contract.sh fixtures/workshop_project/done_round_compat_231/model/done_contract.sh contracts/231-sovmestimost-doski-224.md`: rc 0, пусто. Общий restack — 418 файлов +79284/−2877, не только 231. В семействе 231 семь изменённых файлов; четыре новых отказа adversary и один честный parallel-accept, два role-стаба. Н-39: связь стаба с ветвью задаёт architect по коду, не проза. Неизменённые поверхности v1–v3 повторно не исследованы. SourceCanon и модель 188 не объявлены.

`python3 -B tmp/census231.py`, сравнение данных старого probe из `git show 186d524e9:fixtures/workshop_project/done_round_compat_231/probe.py` и текущего: rc 0:
```
OLD_CASES 105 NEW_CASES 110 REMOVED []
WORLDS OLD_PRESERVED True
REVIEW_WORLDS OLD_PRESERVED True
PRODUCTS OLD_PRESERVED True
CONFIG_CASES OLD_PRESERVED True
CONFIG_REFUSALS OLD_PRESERVED True
BYTE_NAME_CASES OLD_PRESERVED True
```
Старый оракул не ослаблен предметной дельтой. Побайтовое сравнение production с имеющимися стабами после удаления одного вызова (`python3 -B -c ...`), rc 0:
```
COUNTS 1 1
REMOVE_ADVERSARY_EQUALS_names-review-only True
REMOVE_REVIEW_EQUALS_names-adversary-only True
```
`names-review-only` оставляет review-защиту, удаляет adversary; `names-adversary-only` наоборот.

## Атаки и честные соседи

`python3 -B tmp/roles231.py; printf 'DRIVER_RC=%s\n' "$?"`, rc 0. Драйвер загружает существующий `probe.py`; каждый раз вызывает `probe.suite` на одних восьми клетках и независимых Git-мирах, сравнивающих rc, трубы, диагноз, tag и HEAD. Мутации получены удалением ровно одной строки из production: `  _validate_carrier_names "$_adir/" adversary || exit 1\n` либо `_validate_carrier_names "${_PROFILE_VERDICTS_DIR%/}/" review || exit 1\n`. Вывод:
```
SUITE HONEST
HONEST adversary-lf-name GREEN RAW_RC 1
HONEST adversary-lf-ascii-name GREEN RAW_RC 1
HONEST adversary-nonutf8-name GREEN RAW_RC 1
HONEST adversary-cr-name GREEN RAW_RC 1
HONEST adversary-parallel-accept GREEN RAW_RC 0
HONEST review-lf-name GREEN RAW_RC 1
HONEST review-lf-ascii-name GREEN RAW_RC 1
HONEST review-nonutf8-name GREEN RAW_RC 1
SUITE_RED HONEST 0
SUITE NO_ADVERSARY
NO_ADVERSARY adversary-lf-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
NO_ADVERSARY adversary-lf-ascii-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
NO_ADVERSARY adversary-nonutf8-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
NO_ADVERSARY adversary-cr-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
NO_ADVERSARY adversary-parallel-accept GREEN RAW_RC 0
NO_ADVERSARY review-lf-name GREEN RAW_RC 1
NO_ADVERSARY review-lf-ascii-name GREEN RAW_RC 1
NO_ADVERSARY review-nonutf8-name GREEN RAW_RC 1
SUITE_RED NO_ADVERSARY 4
SUITE NO_REVIEW
NO_REVIEW adversary-lf-name GREEN RAW_RC 1
NO_REVIEW adversary-lf-ascii-name GREEN RAW_RC 1
NO_REVIEW adversary-nonutf8-name GREEN RAW_RC 1
NO_REVIEW adversary-cr-name GREEN RAW_RC 1
NO_REVIEW adversary-parallel-accept GREEN RAW_RC 0
NO_REVIEW review-lf-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
NO_REVIEW review-lf-ascii-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
NO_REVIEW review-nonutf8-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
SUITE_RED NO_REVIEW 3
DRIVER_RC=0
```
Честный parallel-accept требует annotated done на исходном HEAD; отказные клетки требуют полный побайтовый диагноз и отсутствие тега. Мутанты дают ложный done, но батарея их различает.

Независимый сосед только в памяти: `v1` и `v2\nx` против честных `v1` и `v3`, обе роли; `python3 -B tmp/neighbors231.py; printf 'DRIVER_RC=%s\n' "$?"`, rc 0:
```
HONEST review-adv231d-lf GREEN RAW_RC 1
HONEST adversary-adv231d-lf GREEN RAW_RC 1
HONEST review-adv231d-honest GREEN RAW_RC 0
HONEST adversary-adv231d-honest GREEN RAW_RC 0
SUITE_RED HONEST 0
NO_ADVERSARY review-adv231d-lf GREEN RAW_RC 1
NO_ADVERSARY adversary-adv231d-lf RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
NO_ADVERSARY review-adv231d-honest GREEN RAW_RC 0
NO_ADVERSARY adversary-adv231d-honest GREEN RAW_RC 0
SUITE_RED NO_ADVERSARY 1
NO_REVIEW review-adv231d-lf RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
NO_REVIEW adversary-adv231d-lf GREEN RAW_RC 1
NO_REVIEW review-adv231d-honest GREEN RAW_RC 0
NO_REVIEW adversary-adv231d-honest GREEN RAW_RC 0
SUITE_RED NO_REVIEW 1
DRIVER_RC=0
```

## Батареи и зависимый регресс

B = `bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh` в клоне. Сырые результаты из выполненного `python3 -B fixtures/workshop_project/done_round_compat_231/acceptance.py` (этот старый драйвер до реализации ожидал rc 1 для production, поэтому сам вернул rc 1 несмотря на ожидаемую после реализации зелень; отдельно оцениваются фактические rc):
```
model RAW_RC 0 EXPECTED 0
KLETKI 110 KRASNYH 0
stabs RAW_RC 0 EXPECTED 0
STABY 30 SVJAZI 82 ZHIVYH 0
sintaksis RAW_RC 0 EXPECTED 0
catalog RAW_RC 0 EXPECTED 0
KLETKI 110 STABY 30 SVJAZI 82
repo RAW_RC 0 EXPECTED 1
KLETKI 110 KRASNYH 0
install-checkout RAW_RC 0 EXPECTED 0
install-independent RAW_RC 0 EXPECTED 0
scripts-only RAW_RC 1 EXPECTED 1
regression224-checkout RAW_RC 0 EXPECTED 0
KLETKI 100 KRASNYH 0
REGRESSION224_RAW_RC 0
regression224-independent RAW_RC 0 EXPECTED 0
KLETKI 100 KRASNYH 0
REGRESSION224_RAW_RC 0
production224-checkout RAW_RC 0 EXPECTED 1
KLETKI 100 KRASNYH 0
production224-independent RAW_RC 0 EXPECTED 1
KLETKI 100 KRASNYH 0
production201 RAW_RC 0 EXPECTED 0
CELLS=62 STABS=0 FAILURES=0
production187 RAW_RC 0 EXPECTED 0
CELLS=111 STABS=0 FAILURES=0
production193 RAW_RC 0 EXPECTED 0
ИТОГ 193: rc=0 KLETKI=152 ZELENYE=152 KRASNYE=0
```
Последний запуск acceptance.py включает также другие исторические проверки; их результаты не переименовываются в полный суд. Его sintaksis задаёт собственный путь shellcheck; отдельная команда с указанным пином:
```
B --catalog && B --sintaksis
KLETKI 110 STABY 30 SVJAZI 82
SINTAKSIS 32 SHELLCHECK 2
```
Цепочка rc 0. Отдельно `python3 -B tmp/repo231.py` буферизовал полный B --repo .: `RAW_RC 0`, `KLETKI 110 KRASNYH 0`, `STDERR b''`.

Адресные строки полного B --stabs:
```
stabs/names-review-only/done_contract.sh adversary-lf-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-review-only/done_contract.sh adversary-lf-ascii-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-review-only/done_contract.sh adversary-nonutf8-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-review-only/done_contract.sh adversary-cr-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-adversary-only/done_contract.sh review-lf-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-adversary-only/done_contract.sh review-lf-ascii-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/names-adversary-only/done_contract.sh review-nonutf8-name RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
STABY 30 SVJAZI 82 ZHIVYH 0
```
В независимом пустом Git TMPDIR отдельно `bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .`: `KLETKI 100 KRASNYH 0`, `PRODUCTION_224_RC=0`. Отдельно `install224.py --case install224-checkout` rc 0, оба historic RAW 0; `--case install224-independent` оба historic RAW 0 и RED 0. Негативный контроль `--case install224-independent --scripts-only`: оба historic RAW 1 `done: DONE_FORMS_CONFIG`, RED 2, SCRIPTS_ONLY_RC=1. Зависимый регресс выполнен и в checkout, и в независимом пустом Git.

## Среда и остаток

Первый небуферизованный driver оборвался на 13-й repo-клетке без rc и сводки; его частичный вывод не засчитывался. Tool issue зарегистрирован. Дополнительная попытка буферизованного --stabs дважды отклонена Н-85: сначала `/tmp/scratch`, затем `/usr/bin/python3` классифицированы как недопустимая запись; повторения этой формы или изменения цели не было. Попытка сообщить `agent://Main` также отклонена Н-85. До отказа уже был запущен отдельный acceptance.py, успешно измеривший model/stabs как выше; отдельный ограниченный repo-контроль также завершился. Следовательно эти отказы не подменяют результаты и не блокируют завершённое доказательство.

ОСТАТОК: К-16 — не укусил в данной области: компрометация Git/PATH/установки исключена frozen, атаки используют настоящий Git и адресное удаление существующих операций; см. команды выше. Класс PATH повторно не расширялся на узком вызове.
ОСТАТОК: К-17 — не укусил: модель 188/sourceCanon не объявлены, production с базы неизменён (приведённый diff rc 0). Остальные старые остатки — прежние ловцы и reviewer, не новое принятие риска.

Советы: нет. Новые фикстуры, клетки и ветки по 231 не предлагались.
