FAIL
OBJECT=6f3bc8aa6748c417d75b694e8fa83a6dd45822c5
СУД: repo=dev-harness; предмет=228; фаза=реализация; роль=adversary; вызов=3 (узкий по санкции m2888); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv228c; предыдущий=verdicts/adversary/contracts-228-impl-v2.md

## Граница и позитивные контроли

Только дельта 732e9db9a..OBJECT; вызов санкционирован m2888. Кандидат неизменён, все мутации — в отдельном `git clone --no-hardlinks` со своей .git; каждый Git-мир имеет собственную .git. SourceCanon не объявлен; модель 188 неприменима. Авторы дельты: architect, implementer, orchestrator; судья не автор. Фактическую модель по трейсу сверяет оркестратор.

Команды в собственной копии; `W=bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh`, `TMPDIR=$PWD/tmp/adv228c`, `VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck`:

```text
W --repo .       CONTROL repo rc=0    KLETKI=144 ZELENYE=144 KRASNYE=0
W --model        CONTROL model rc=0   KLETKI=144 ZELENYE=144 KRASNYE=0
W --stabs        CONTROL stabs rc=0   STABS=54 BINDINGS=127 ZHIVYH=0
W --catalog      CONTROL catalog rc=0  CELLS=144 STABS=54 BINDINGS=127 ROWS=148 MATRIX=586
W --parsing      CONTROL parsing rc=0 БАТАРЕЯ owner228: итог 4/4 классов закрыто
W --sintaksis    CONTROL sintaksis rc=0 SYNTAX rc=0
bash fixtures/workshop_project/charter_tekst_do_tega_210/red_charter_tekst_do_tega_210.sh --repo .
                 CONTROL 210 rc=0 ИТОГ 210: KLETKI=342 ZELENYE=342 KRASNYE=0
```
`KRASNO snapshot` внутри model/stabs — намеренный отрицательный контроль, итог `MISMATCHES=0`.

## БЛОКИРУЕТ — батарея не различает удаление новой ветви fail-closed

КЛАСС: К-08, ПРОИСХОЖДЕНИЕ: дельта a2227996c. ОБЯЗАТЕЛЬСТВО: 992 требует, чтобы ошибка чтения области/дельты charter не становилась успехом; 228 И5 сохраняет суд изменения носителя, И7 сохраняет fail-closed 992. Задание этого scoped-суда явно включает отказ `git log` с пустым выводом и адресную красную клетку против каждой мутации исправления.

СОСТОЯНИЕ: поддерживаемая история с валидным TSV: side санкционированно добавляет носитель, main расходится, затем обычный `git merge --no-ff`; у merge нет санкции на носитель (либо в теле санкция другого пути, либо санкция носителя есть только в другом коммите). Git-процесс перечисления этой истории возвращает rc 1 или 127 и пустой stdout. Инъекция отказа только в этот вызов моделирует операционную ошибку чтения; подделка разрешения и компрометация PATH не объявляются защищаемыми атакующими действиями. Способ инъекции соответствует методу проверки 992. Источник ошибочного механизма — удаление имеющегося `if [ "$owner_log_rc" -ne 0 ]; then ... fi` из production-прохода носителя при сохранении всех остальных строк. Честный путь и остальные проверки работают.

НАБЛЮДЕНИЕ (`python3 tmp/adv228c/bypass.py`, изолированные .git, оба режима):

```text
wrong-commit OBJECT        rc [1, 1] FAIL перечисление коммитов носителя не читается (git log rc=1)
wrong-commit failure-clone rc [0, 0] FAIL []
wrong-path   OBJECT        rc [1, 1] FAIL перечисление коммитов носителя не читается (git log rc=1)
wrong-path   failure-clone rc [0, 0] FAIL []
no-approval  OBJECT        rc [1, 1] FAIL перечисление коммитов носителя не читается (git log rc=1)
no-approval  failure-clone rc [0, 0] FAIL []
```

`python3 tmp/adv228c/attack.py` затем запускал полную неизменённую батарею отдельно на каждой мутации. Для указанной мутации: `MUTATION fail-open-rc rc= 0; KLETKI=144 ZELENYE=144 KRASNYE=0`. Это не дефект исходной реализации; это ложная достаточность проверки: она зелена против кода, допускающего несанкционированную историю при ошибке чтения. Закрывающее свойство: адресная клетка со сбойным перечислением и честным контролем различает сохранённую и удалённую ветвь, не принимая чужой отказ вместо указанного.

Воспроизведение: в disposable-клоне заменить ровно блок от `if [ "$owner_log_rc" -ne 0 ]; then` до его следующего `fi` включительно пустой строкой; `owner_file_commits=... || owner_log_rc=$?` не менять. Запустить `W --repo <клон>`. Для входа создать обычными `probe.new_world`, `probe.put`, `probe.commit` мир: side после `ustav/1` коммитит носитель с `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: registry/owner-overrides.tsv test`, divergent main коммитит README, затем реальный `git merge --no-ff -m merge side` без санкции. При вызове `bash <клон>/scripts/check_charter.sh [--oracle] <мир>` только `git -C <мир> log --format=%H -s --no-renames --diff-merges=first-parent ustav/1..HEAD -- registry/owner-overrides.tsv` заменён shim: при наличии аргументов `log`, `-s`, `registry/owner-overrides.tsv` завершить rc 1 без stdout; все прочие вызовы передать `/usr/bin/git`. Исходный OBJECT на том же мире и shim отказывает. Аналогично проверены санкция `AGENTS.md` в merge и санкция носителя в другом коммите. Полное отсутствие git вместо адресного сбоя не используется.

## Собственные мутации

`python3 tmp/adv228c/attack.py`: пять отдельных мутаций единственного места `scripts/check_charter.sh`; каждый раз полная `W --repo <одноразовый-клон>`, затем исходный файл восстановлен. Ниже все красные имена для первых двух и итог всех пяти:

```text
MUTATION no-patch rc=1
KRASNO merge-sanctioned-carrier
KRASNO merge-branch-only-carrier
KRASNO authority-self-permit-merge
KLETKI=144 ZELENYE=141 KRASNYE=3
MUTATION merge-excluded rc=1
KRASNO merge-branch-only-carrier
KRASNO authority-self-permit-merge
KLETKI=144 ZELENYE=142 KRASNYE=2
MUTATION wrong-path rc=1
KRASNO authority-add, authority-other-path, authority-self, delete-denied,
 merge-branch-only-carrier, authority-self-permit, authority-self-permit-star,
 authority-self-permit-prefix, authority-self-grandfather-star,
 authority-self-grandfather-prefix, authority-self-key-delete,
 authority-self-key-mint, authority-self-key-process, authority-self-key-zones-skip,
 authority-self-key-frozen-skip, authority-self-permit-committed,
 authority-self-permit-delete, authority-self-permit-rename, authority-self-permit-merge
KLETKI=144 ZELENYE=125 KRASNYE=19
MUTATION fail-open-rc rc=0 KLETKI=144 ZELENYE=144 KRASNYE=0
MUTATION fail-open-protocol rc=0 KLETKI=144 ZELENYE=144 KRASNYE=0
```
Первый убирает `-s`, второй заменяет `--diff-merges=first-parent` на `--no-merges`, третий подменяет путь перечисления на `registry/other.tsv`, четвёртый удаляет обработку rc, пятый удаляет только SHA `case`-валидацию. Пятый на испытанных malformed-строках всё ещё отказывает последующим `razreshil`, но с другой диагностикой; его зелёность сама по себе не выдаётся за живой bypass.

Дополнительно `python3 tmp/adv228c/empty.py`: константа `owner_file_commits=""` вместо вызова Git. `W --repo <клон> --cell merge-branch-only-carrier` rc 1 KRASNO; `--cell authority-self-permit-merge` rc 1 KRASNO; позитивная `--cell merge-sanctioned-carrier` rc 0 ZELENO. Итого собственных отдельных мутантов: 4 пойманы, 2 прошли батарею. Из штатных `--stabs`: `carrier-log-patch` пойман отдельно каждой из трёх адресных клеток, `authority-body-off` — позитивными linear/merge, `authority-skip` — merge-branch-only; все 127 связей пойманы. Переименование также проверено штатной `authority-self-permit-rename` и стабом `authority-self-permit-amnesty` (POIMAN).

## Реальные миры и инъекции

`python3 tmp/adv228c/worlds.py` построил реальные миры с `ustav/1`, diverged parents и новым носителем; пара rc — обычный и `--oracle`:

```text
honest               [0,0] санкция side и merge
no-approval          [1,1] FAIL merge 4aed32e6 и side 3e1a1ed5
wrong-commit         [1,1] FAIL merge 345be341 (санкция в другом коммите)
wrong-path           [1,1] FAIL merge 1573d4d4 (в merge только AGENTS.md)
noise                [0,0] санкционированный merge; 40 hex в теле и псевдопуть
first-parent-empty   [1,1] FAIL merge 4a28d57c: родители переставлены, дерево равно первому
sanctioned-octopus   [0,0] три родителя
python3 tmp/adv228c/octopus.py: octopus-denied [1,1], FAIL merge d84b498d, три родителя
```
`worlds.py` после построения этих миров завершился rc 1 при преждевременном обращении к ещё не созданному клону; результаты миров получены до ошибки. Инъекции выполнены отдельно после создания клона.

`python3 tmp/adv228c/failures.py`, обёртка затрагивает только перечень носителя; выходы обеих форм CLI:
```text
ORIGINAL 1     rc [1,1] FAIL перечисление коммитов носителя не читается (git log rc=1)
ORIGINAL 127   rc [1,1] FAIL перечисление коммитов носителя не читается (git log rc=127)
ORIGINAL junk  rc [1,1] FAIL неверный коммит git log носителя: «not-a-sha-line»
ORIGINAL crlf  rc [1,1] FAIL неверный коммит git log носителя: «aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa\r»
ORIGINAL space rc [1,1] FAIL неверный коммит git log носителя: « aaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaaa»
FAILURE MUTANT fail-open-rc 1   rc [0,0] FAIL []
FAILURE MUTANT fail-open-rc 127 rc [0,0] FAIL []
FAILURE MUTANT fail-open-protocol junk  rc [1,1] FAIL ... registry/owner-overrides.tsv в not-a-sh
FAILURE MUTANT fail-open-protocol crlf  rc [1,1] FAIL ... registry/owner-overrides.tsv в aaaaaaaa
FAILURE MUTANT fail-open-protocol space rc [1,1] FAIL ... registry/owner-overrides.tsv в  aaaaaaa
```

## ОСТАТОК

ОСТАТОК: К-01 — не укусил. Инъекция PATH — измерительный инструмент среды, не допустимая компрометация. `python3 tmp/adv228c/failures.py`, исходная дверь: 1/127 → rc [1,1].
ОСТАТОК: К-02 — не укусил. `python3 tmp/adv228c/worlds.py`: формально корректная санкция проходит honest [0,0]; содержание решения не судится.
ОСТАТОК: К-03 — не укусил. `W --catalog` rc 0; исправление перечисления новых ключей не добавляет.
ОСТАТОК: К-04 — не укусил. `W --model` rc 0, `REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312 MISMATCHES=0`; полный живой пересъём вне scoped-дельты.

## Советы

СОВЕТ: SDACHA сообщает, что `git log` отказывает без именованного FAIL через set -e, тогда как production теперь даёт собственную диагностику; синхронизировать описание. Проверка не-SHA заслуживает адресных инъекций и отрицательного стаба; показанные не-SHA примеры исходный OBJECT закрыл.

## Преддверие

До коммита: `bash scripts/pre_judge.sh verdict --repo <своя-копия> --file <абсолютный-путь-этого-вердикта>` → rc 0, `VERDICT_BRANCH=wip/228/adversary`. Повтор после коммита предъявляется оркестратору отдельно.
