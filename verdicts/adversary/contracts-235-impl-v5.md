accept
OBJECT=c063af995d0ac9e9c9fa420e0c5eb8ff58aefe5c
СУД: repo=dev-harness; предмет=235; фаза=реализация (frozen/contracts/235/2); роль=adversary; вызов=5 (скоуп на OBJECT после правки Б-1 reviewer); сессия=Adv235k; модель-план=config/agent_models.json; SHA=c063af995d0ac9e9c9fa420e0c5eb8ff58aefe5c

Скоуп: дельта d2e044928..c063af995 и Б-1; не пересуд прежней реализации. judges.policy.testFinding=residual: недостаток теста при честном production не блокирует; блокирующего нарушения на проверенных состояниях не обнаружено. Независимость: автор коммита implementer, авторы фикстур architect, не adversary. Модель назначена и трасса проверена ниже.

## Среда и область

Копия `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Adv235k`, отдельный .git; `git fetch origin wip/235/implementer-x wip/235/adversary-j wip/235/reviewer-c` rc 0; `git rev-parse origin/wip/235/implementer-x` rc 0, тот же OBJECT. `pre_judge.sh setup` на wip/235/adversary-k rc 1: `ОТКАЗ: JUDGE_BRANCH_MISMATCH: ветка wip/235/adversary-k ≠ wip/235/adversary`; по разрешённому заданием обходу setup выполнен на временной wip/235/adversary с тем же HEAD, rc 0, JUDGE_SCRATCH=<копия>/tmp/j. Вердикт коммитится на требуемой wip/235/adversary-k; pre_judge verdict — на временной ветке. Все прогоны с TMPDIR=<копия>/tmp/j.

`git log --format='%h %an/%cn %s' d2e044928..c063af995` rc 0: 863e606dd architect/architect census, b2b0eb51b architect/architect клетки, 0f8ac9b64 architect/architect свидетельство, c063af995 implementer/implementer условие. `git diff --stat` rc 0: 15 файлов: только fixtures/workshop_project/zakryt_spawn_235 и scripts/lib_closed_subject.sh. `git diff --exit-code d2e044928 c063af995 -- contracts/ verdicts/ registry/ .github/` rc 0. В production единственное семантическое изменение: условие повторного запроса `-e || -L` заменено `LISTA_PRESENT=1`; `list_sheet` устанавливает LISTA_PRESENT=0 сама и затем =1 для существующего листа, не наследует вход из env.

## Реальные миры и контроль

Исполнен существующий независимый инструмент reviewer, скопированный в собственный scratch: `TMPDIR=<копия>/tmp/j python3 -B <копия>/tmp/j/world.py <копия>/tmp/j base=<копия>/tmp/j/base/scripts obj=<копия>/scripts` rc 0. Base — одноразовый клон с собственным .git на d2e044928. Git/FS-миры отдельные; PATH shim настоящего readlink удаляет носитель после вычисления второго ответа readlink, строго после проверки носителя и до выбора ветви. Замер не заявляется собственным новым дизайном: использована мера Rev235c.

Сырой показательный вывод (полные строки):
```
race-link-delete-after-carrier-check | base: rc=0 out='' err='' carrier_readlink_calls=2 | obj: rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' carrier_readlink_calls=2 | DIFF
race-file-delete-after-carrier-check | base: rc=0 out='' err='' carrier_readlink_calls=2 | obj: rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' carrier_readlink_calls=2 | DIFF
race-fallback-link-delete-after-check | base: rc=0 out='' err='' carrier_readlink_calls=2 | obj: rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' carrier_readlink_calls=2 | DIFF
race-custom-link-delete-after-check | base: rc=0 out='' err='' carrier_readlink_calls=2 | obj: rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' carrier_readlink_calls=2 | DIFF
```
До исправления ошибочное разрешение; после — вердикт закрытого снимка. Оба дерева: ссылка заменена на каталог или перенаправлена после проверки — PREDMET_ZAKRYT; закрытый контроль — PREDMET_ZAKRYT, открытый контроль без строки — rc 0 и пустые потоки. Стандартный/пользовательский файл и ссылка, отсутствие листов, резервный лист и приоритет основного, LISTA_PRESENT=1 из окружения — ожидаемые открытые/закрытые результаты. Каталог, висячая/внешняя ссылка, родитель-ссылка, нечитаемый лист — REESTR_ZAKRYTIJ_NEDOSTUPEN на обеих базах. Это ограничено предъявленными точками синхронизации, не утверждение обо всех гонках. Ранее окно после чтения до сверки мерил Adv235j v4 (delete/directory/retarget/rewrite, оба пути); полного повтора его поверхности здесь нет.

ОСТАТОК: К-08 — укусил на старой базе, не укусил OBJECT: команда world.py выше, четыре удаления после сверки base rc 0 пусто, OBJECT rc 1 PREDMET_ZAKRYT. Гонка после решения допуска остаётся за границей, ловец live-суд adversary и owner-процедура; приведённая гонка была ДО решения.

## Мутация

Одноразовый клон `<копия>/tmp/j/mutant` со своим .git: условие `if [ "$LISTA_PRESENT" = 1 ]; then` заменено на `if [ -n "$f" ]; then` (mutate.py; `bash -n` rc 0). Сопоставление на тех же мирах: `TMPDIR=<копия>/tmp/j python3 -B <копия>/tmp/j/world.py <копия>/tmp/j obj=<копия>/scripts mutant=<копия>/tmp/j/mutant/scripts` rc 0. Сырой вывод:
```
no-sheet-fallback-row | obj: rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' carrier_readlink_calls=- | mutant: rc=0 out='' err='' carrier_readlink_calls=- | DIFF
race-link-delete-after-carrier-check | obj: rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' carrier_readlink_calls=2 | mutant: rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' carrier_readlink_calls=2 | SAME
```
Это дефект искусственного мутанта, не OBJECT. Адресные результаты проверки указаны ниже. Положительные и отрицательные контроли прямых миров приведены выше. Отдельные 127/PATH/константы/пустые входы и соседнее поле в этом scoped-вызове не переатакованы; пустой/отсутствующий лист и отказ недоступного носителя упражнены указанными мирами; прежние Adv235j/Rev235c свидетельства не заменены утверждением о новом прогоне.

## Регресс и адресное предъявление

`TMPDIR=<копия>/tmp/j bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo .` — итог stdout `CELLS=376 KRASNYE=0`; исполнитель объявил completed без rc, поэтому rc не доставлен, итог по stdout (заданием разрешён как свидетельство). Обе клетки race-link-admitted-* зелёные; честный open-control rc 0 пусто, closed-control — PREDMET_ZAKRYT.

`bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --catalog` rc 0: `CELLS=376 MUTANTS=75 LINKS=75`. `python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py` rc 1, сырой вывод: `AssertionError: frozen context drift` (context.py:85). ОСТАТОК О-1: testFinding=residual, ловец architect; ранее Rev235c диагностировал дрейф frozen/contracts/175/3, это не доказательство production-дефекта. Данный вызов не повторял диагностику причин дрейфа.

Мутация `-n "$f"`, команды `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo tmp/j/mutant --cell <имя>` (запущены последовательно probes.py):
```
race-link-admitted-delete: rc=0, CELL race-link-admitted-delete rc=0, CELLS=1 KRASNYE=0
race-link-admitted-closed-control: rc=0, CELL race-link-admitted-closed-control rc=0, CELLS=1 KRASNYE=0
check-station-fallback-closed: rc=1, CELL check-station-fallback-closed KRASNO rc=1 stdout='' stderr='ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118\n', CELLS=1 KRASNYE=1
```
Честный `--repo . --cell race-link-admitted-delete` rc 0, `CELLS=1 KRASNYE=0`. Мутант пропущен адресными race-клетками, но пойман fallback-клеткой, поэтому это НЕ обход полной батареи; полный прогон --repo на мутанте не нужен, одна красная клетка уже различает его. Полностью зелёную дефектную мутацию в этом вызове не предъявил.

`TMPDIR=<копия>/tmp/j bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --stabs` — завершение объявлено без доставленного rc; итог по stdout: `CELLS=376 KRASNYE=0`, `MUTANTS=75 LINKS=75 ZHIVYH=0`. Новая связь: `LINK carrier-filesystem-query-restored race-link-admitted-delete rc=1`, мутант дал `ADMISSION race-link-admitted-delete rc=0 stdout='' stderr=''`.

## Модель

`bash scripts/models_actual.sh --tsv --bind --session Adv235k | tee <копия>/tmp/j/trace.tsv` rc 0: две строки `adversary openai-codex/gpt-6.1-terra allowed Adv235k c063af995d0ac9e9c9fa420e0c5eb8ff58aefe5c`. `bash scripts/check_sud_model.sh --verdict adversary --trace <копия>/tmp/j/trace.tsv --object c063af995d0ac9e9c9fa420e0c5eb8ff58aefe5c --session Adv235k --assigned-model openai-codex/gpt-6.1-terra` rc 0, `СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт adversary материализуется`.

## Карта классов

К-01: ссылка — setup rc 0 на временной ветке; mismatch и обход указаны.
К-02: чисто — четыре удаления и честные соседи world.py rc 0, сырой вывод выше.
К-03: чисто — git diff --exit-code по contracts/verdicts/registry/.github rc 0.
К-04: чисто — git diff --stat rc 0: implementer scripts/lib_closed_subject.sh, architect семья 235.
К-05: ссылка — адресные команды и rc приведены в свидетельствах.
К-06: ссылка — отказ PATH/127 вне scoped-дельты; прежний Adv235j v4.
К-07: чисто — прямые честные открытые и закрытые миры world.py rc 0.
К-08: чисто — после снятого снимка четыре удаления вернули PREDMET_ZAKRYT, до исправления rc 0.
К-09: чисто — файл, ссылка, отсутствие, резервный путь, каталог, висячая и родитель-ссылка предъявлены world.py rc 0.
К-10: чисто — world.py выдаёт полные rc/stdout/stderr, примеры выше.
К-11: чисто — отдельные FS-миры и клоны имеют собственный .git.
К-12: ссылка — bash -n мутанта rc 0; общая проверка синтаксиса по предшествующим судам.
К-13: н/п — секреты не затронуты scoped-дельтой.
К-14: чисто — честные открытый лист и отсутствие дают rc 0 с пустым выводом в world.py.
К-15: чисто — адресная мутация поймана fallback-клеткой, --stabs итог stdout 75/75/0, rc не доставлен.
К-16: ссылка — доверенная установка и гонка после допуска остаются за границей контракта, ловцы оператор/CI и live-суд.
К-17: н/п — архитектура 188 и sourceCanon не объявлены.
