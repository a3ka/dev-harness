accept
OBJECT=732e9db9a4f5af87a09fdd90b9b397fda23cd9ee
СУД: repo=dev-harness; предмет=228; фаза=реализация; роль=adversary; вызов=2 (scoped); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv228b; предыдущий=verdicts/adversary/contracts-228-impl-v1.md

## Граница и независимость

Суд ограничен дельтой 3173222ac..732e9db9a и непосредственно зависимыми проверками И5/И7. Предыдущие блоки проверены шире исходного примера; иные поверхности не пересудились. Авторы дельты: architect 7116f5208, implementer 732e9db9a; судья adversary. SourceCanon не объявлен; архитектура 188 не применима по контракту. Оснований для блокирующей находки не установлено.

Рабочий каталог судьи `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t4e226caf3/m`; `git switch -C wip/228/adversary-b 732e9db9a4f5af87a09fdd90b9b397fda23cd9ee` и `git rev-parse HEAD` дали OBJECT. Для мутаций создан `git clone --no-hardlinks --no-checkout . tmp/adv228b/mutant`, затем checkout --detach OBJECT; у клона собственный .git. Scratch находится внутри копии. Push не выполнялся.

## Позитивный контроль

`W=bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh`; TMPDIR — абсолютный путь `tmp/adv228b` внутри копии. Результаты реально запущенных команд:

```
W --repo .      rc=0  KLETKI=141 ZELENYE=141 KRASNYE=0
W --model       rc=0  KLETKI=141 ZELENYE=141 KRASNYE=0
  HISTORICAL_SNAPSHOT complete=false REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312 MISMATCHES=0
  SNAPSHOT_CELLS=9 SNAPSHOT_STABS=6 ZHIVYH=0
  HISTORICAL_POLICY_CELLS=5 KRASNYE=0
W --stabs       rc=0  STABS=53 BINDINGS=121 ZHIVYH=0; HISTORICAL_STABS=4 BINDINGS=4 ZHIVYH=0
W --catalog     rc=0  CELLS=141 STABS=53 BINDINGS=121 ROWS=148 MATRIX=586
W --parsing     rc=0  БАТАРЕЯ owner228: итог 4/4 классов закрыто
W --sintaksis   rc=0  SYNTAX rc=0
bash fixtures/workshop_project/charter_tekst_do_tega_210/red_charter_tekst_do_tega_210.sh --repo .
                rc=0  ИТОГ 210: KLETKI=342 ZELENYE=342 KRASNYE=0
```
`VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck` задан для --sintaksis. Строки `KRASNO snapshot ...` внутри --model/--stabs/--parsing — намеренные негативные пробы snapshot, итог snapshot ZHIVYH=0, не красная модель.

## Закрытие блоков и соседние случаи

Команда `python3 tmp/adv228b/cases.py`: использовались `probe.materialize(..., repo=OBJECT)`, настоящие Git-миры `probe.new_world`/`probe.commit`, затем действительный check_charter в двух режимах. Выведенные пары кодов (обычный, --oracle):

```
authority-self                         PASS (1,1)
authority-self-permit                  PASS (1,1)
authority-self-permit-star             PASS (1,1)
authority-self-permit-prefix           PASS (1,1)
authority-self-grandfather-star        PASS (1,1)
authority-self-grandfather-prefix      PASS (1,1)
authority-self-key-delete              PASS (1,1)
authority-self-key-mint                PASS (1,1)
authority-self-key-process             PASS (1,1)
authority-self-key-zones-skip          PASS (1,1)
authority-self-key-frozen-skip         PASS (1,1)
authority-self-permit-committed        PASS (1,1)
authority-self-permit-delete           PASS (1,1)
authority-self-permit-rename           PASS (1,1)
authority-self-permit-merge            PASS (1,1)
authority-self-permit-allowed          PASS (0,0)
```
Здесь PASS означает также проверку диагностической строки об отсутствии санкции, отсутствия ложного ok для нарушителя и неизменности HEAD, как определено в probe.py. Данные называются в живом TSV; committed-сценарий дополнительно закрепляет строку в санкционированном следующем коммите. У merge общий rc=1 сам по себе не доказывает отсутствие амнистии, поэтому проверяется отсутствие ok-строки именно для merge-коммита. Сценарий allowed несёт в теле того же коммита `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: registry/owner-overrides.tsv fixture approval`.

`python3 tmp/adv228b/attacks.py`: изменения AGENTS.md с подходящими строками check_charter/grandfather и check_charter/permit отдельно: каждый обычный/--oracle rc=0 и диагностика «изменён с разрешения владельца». Значит новый guard не отключил оба разрешения для другого пути.

`python3 tmp/adv228b/paths.py`: для добавления staged через реальный Git:
```
registry/owner-overrides.tsv    git diff --cached --name-only: registry/owner-overrides.tsv  check_staged rc=0 delegated
./registry/owner-overrides.tsv  git diff --cached --name-only: registry/owner-overrides.tsv  check_staged rc=0 delegated
Registry/owner-overrides.tsv    git diff --cached --name-only: Registry/owner-overrides.tsv  check_staged rc=1 ОТКАЗ: вне зоны
nested/registry/owner-overrides.tsv git diff --cached --name-only: nested/registry/owner-overrides.tsv check_staged rc=1 ОТКАЗ: вне зоны
```
Последние два — другие файлы на регистрозависимой ФС, не синонимы носителя. Начальная попытка вызвать предикат через `source` без библиотечного режима ошиблась на инициализации `cd`, её rc не является свидетельством о предикате; выше приведён действительный staged-путь.

## Собственные мутации

Команда `python3 tmp/adv228b/attacks.py` выполняла каждую замену отдельно в клоне, восстанавливая файл между опытами. Для каждой фактическая команда — `W --repo <абсолютный tmp/adv228b/mutant> --cell <имя>`. Сырые результаты:

```
permit-guard       --cell authority-self-permit        rc=1 KRASNO authority-self-permit        KLETKI=1 ZELENYE=0 KRASNYE=1
grandfather-guard  --cell authority-self               rc=1 KRASNO authority-self               KLETKI=1 ZELENYE=0 KRASNYE=1
carrier-predicate  --cell check_staged:carrier          rc=1 KRASNO check_staged:carrier          KLETKI=1 ZELENYE=0 KRASNYE=1
prefix-exception   --cell authority-self-permit-prefix  rc=1 KRASNO authority-self-permit-prefix  KLETKI=1 ZELENYE=0 KRASNYE=1
```
Первая мутация закрывает общий if перед permit и открывает безусловный if только для permit; вторая добавляет перед guard `if [ "$p" = registry/owner-overrides.tsv ] && grandfather_pair "$c" "$p"; then return 0; fi`; третья удаляет ветвь `registry/owner-overrides.tsv) return 0 ;;` из is_charter_path; четвёртая до разбора тела добавляет `if [ "$p" = registry/owner-overrides.tsv ] && owner_override_has check_charter/permit "$c" registry/other; then return 0; fi` — точная область носителя не совпадает с registry/other, но область `registry/*` совпадает. Четыре пойманы, ноль прошли. Это отдельные запуски адресных клеток, не утверждение об исключительной красноте полного набора. --stabs отдельно поймал все 121 связи, включая permit во всех новых исторических клетках и staged.

Классы отказ/константа/пустой вход/чужое поле проверялись полным первым судом; неизменённый читатель повторно не атакован по scoped-границе. В новом предикате проверены нейтрализация отдельных ветвей и соседний prefix-вариант. Ошибка инструмента PATH относится к неизменённому читателю, дополнительных утверждений по ней нет.

## Советы

СОВЕТ: сохранить отдельный явный позитивный контроль неточного соседнего пути и normal/oracle, а также различать неудачное подключение функции от результата предиката; в этом суде первые попытки прямого вызова не были действительными.

## Преддверие среды

`bash scripts/pre_judge.sh verdict --repo <своя-копия> --file <абсолютный-путь-этого-вердикта>` → rc 1, `ОТКАЗ: NE_SUDJSKAJA_VETKA`, `ветка wip/228/adversary-b не судейская`. Преддверие распознаёт лишь точное имя роли adversary, тогда как задание прямо требует ветку с суффиксом -b. Цель не менялась; конфликт маршрута передаётся оркестратору.
