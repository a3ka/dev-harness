FAIL
OBJECT=6a160e576bd0a5112ef4254562f329bf000181f2
СУД: repo=dev-harness; предмет=235; фаза=реализация frozen/contracts/235/2; роль=adversary; вызов=3 (узкий, санкция R-0546); сессия=Adv235i; модель-план=config/agent_models.json; SHA=6a160e576bd0a5112ef4254562f329bf000181f2

## БЛОКИРУЕТ К-08/К-10: удаление внутренней допустимой ссылки листа после чтения превращает допуск в разрешение

ОБЯЗАТЕЛЬСТВО: contracts/235-zakryt-spawn.md:26 (И2) — «В том же чтении подходящей строки predmet_zakryt сохраняет причину для вызывающего», и шапка scripts/lib_closed_subject.sh:50 — «Лист, исчезнувший или ставший нечитаемым ПОСЛЕ чтения, — неудостоверенный лист (2), а не „строки нет“»; вызывать тот же читатель обязана общая дверь scripts/check_closed_subject.sh (И1/И2: «замок предмета и общая дверь спавна импортируют ОДИН И ТОТ ЖЕ набор функций»).

СОСТОЯНИЕ: внутренняя допустимая лист-ссылка — штатный вход И2 («Обычный файл, в том числе пустой, внутренняя допустимая ссылка листа … различаются согласно прежнему читателю»): registry/closed-without-done.tsv — символическая ссылка на registry/closed-target.tsv внутри того же репозитория; цель — обычный читаемый файл `118<TAB>closed…`. В одноразовом клоне OBJECT (собственный .git) в fixtures/workshop_project/zakryt_spawn_235/probe.py после строки `action = c.name.removeprefix('race-')` вставлены ТОЛЬКО `sheet.rename(sheet.with_name('closed-target.tsv'))` и `sheet.symlink_to('closed-target.tsv')` — то есть лист ДО допуска уже внутренняя ссылка (честное состояние, отдельная мутация двери); синхронизация самой двери (маркер+пауза после `list_sheet` в lib_closed_subject.sh) — существующая race-механика батареи. Родитель после маркера удаляет САМУ ССЫЛКУ (put), не цель: цель-файл остаётся прежним читаемым файлом. Источник входа: законный владелец реестра убирает/переписывает запись реестра во время допуска — тот же источник, что у принятых автором race-delete/race-directory; состояние «внутренняя ссылка листа» не запрещено и прямо названо И2 допустимым.

НАБЛЮДЕНИЕ, команды в одноразовой копии /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Adv235i/tmp/j/symlink-race (клон OBJECT, ветка та же), сырой вывод:
```
python3 -B attack235.py; bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo . --cell race-delete
ADMISSION race-delete rc=0 stdout='' stderr=''
CELL race-delete KRASNO want=(1, '', 'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118\n'); got=(0, '', '')
CELLS=1 KRASNYE=1
```
rc 1 (батарея поймала мою заглушку — зелёной она не стала). Прямой эффект: общая read-only дверь вернула rc 0 и пустые stdout/stderr при увиденном чтением закрытии 118 — запрещённый владельцем предмет начат. Причина в scripts/lib_closed_subject.sh:222: `[ "$LISTA_PRESENT" = 1 ] && { [ ! -f "$f" ] || [ ! -r "$f" ]; }; then return 2` проверяет ЦЕЛЬ `f` (readlink -f, обычный файл, на месте) и не проверяет носитель `$put`: удалённая ссылка не проходит последующий `[ -e "$put" ] || [ -L "$put" ]` и цикл уходит на запасной путь/`return 1` — «строки нет» без своего чтения. Положительный контроль той же мутации честен:
```
bash …/red_zakryt_spawn_235.sh --repo . --cell race-closed-control → rc 1 ОТКАЗ: PREDMET_ZAKRYT: 118: <причина>
bash …/red_zakryt_spawn_235.sh --repo . --cell race-open-control   → rc 0, пусто (открытый предмет запускается)
```
race-directory той же мутации rc 1 (несоответствие диагноза: PREDMET_ZAKRYT вместо REESTR_ZAKRYTIJ_NEDOSTUPEN — замена ссылки каталогом тоже не «удостоверенное отсутствие», но это следствие того же корня). Обход: сверять носитель среза (`$put`) в том же состоянии, что дало LISTA_PRESENT=1, и не подменять неудостоверенное отсутствие листа запасным путём. Клеток-ловцов на symlink-срез в probe.py нет: build.replace-мутация second-read-error-is-open защищает `[ ! -f "$f" ]` по цели; мой стаб ломает только проверку носителя.

## К-01 закрыт по существу, формального ключа нет (совет)

`bash scripts/verify_antiplacebo.sh --scope check_closed_subject` rc 1 «FAIL scope_select отказал (код 1): неизвестный ключ check_closed_subject»; `bash scripts/scope_select.sh . --scope check_closed_subject` rc 1 «неизвестный ключ» — ключ неизвестен, ПОТОМУ ЧТО шапка scripts/check_closed_subject.sh:7 несёт «НЕ БАРЬЕР:» и scope_select.sh:118 `is_barrier` по шапке не выдаёт b. Это не тихая маскировка: единственная функция скрипта — read-only преддверие; он не является точкой входа чьей-либо чужой проверки (grep по дереву: вызовы из make_task/spawn_agent/pre_judge/connect_project/zamok_predmeta/.omp/extensions/spawn-guard.ts — все ДО эффекта и все покрыты клетками семьи), а сама проверка барьеров на изменённых скриптах осталась зелёной: CI #1654 ap1–ap5 pass, локально `bash scripts/scope_select.sh . --changed 9b8c3fc8…` → MODE: full (консервативный полный прогон, rc 0). Задание предписывало ключ «или из scope-карты» — действующей карте такой ключ неизвестен; без собственного ключа приёмка семьи остаётся на CI-lane. Дополнительно: `bash scripts/verify_antiplacebo.sh` целиком не прогонялся (вне узкого вызова, ПРИЁМКА-СУДЬИ v2).

## Закрытие прежних блоков вызова 2 (OBJECT 9b8c3fc86)

- К-02/К-08/К-10 (гонка, обычный лист): на OBJECT в неизменённой копии
  `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo . --cell race-delete` rc 0 `ADMISSION race-delete rc=1 stderr='ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118'`; `--cell race-directory` rc 0 `rc=1 … REESTR_ZAKRYTIJ_NEDOSTUPEN`; `--cell race-rewrite` rc 0 `rc=1 … PREDMET_ZAKRYT: 118: <исходная причина>`; `--cell race-closed-control` rc 0 `rc=1 … PREDMET_ZAKRYT`; `--cell race-open-control` rc 0 `rc=0, пусто`. Воспроизведённые атаки судьи дают контрактный отказ — закрыто ДЛЯ ОБЫЧНОГО ФАЙЛА; найденный выше symlink-срез остаётся блоком.
- К-01 (анти-плацебо rc 1 «нет фикстур»): закрыто шапкой «НЕ БАРЬЕР» по слову владельца R-0546 — см. раздел выше: rc 1 вызова теперь означает «ключ неизвестен карте», не «обязательная фикстура отсутствует».

## Регресс семьи

W = `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh`.
- `W --repo .` (751 c, фон): полный прогон зелёный, итог rc 0, KRASNYE=0.
- `W --stabs` (751 c, фон): rc 0, ЖИВЫХ 0 — все 72 стаба пойманы.
- `W --model` (333.7 c, фон): rc 0, `CELLS=371 KRASNYE=0` — reference (Б) на pinned блобах зелёный целиком.
- `W --catalog` rc 0 `CELLS=371 MUTANTS=72 LINKS=72` (включая LINK second-read-error-is-open race-directory, second-read-decision race-rewrite).
- `W --sintaksis` с VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck rc 0.
- census: `python3 -B …/context.py` rc 1 «frozen context drift» — в отдельной одноразовой копии `context.py --write` rc 0, git diff ровно запись frozen/contracts/239/1 в context.json и 4 пересечения 239 (zamok_predmeta, ci.yml, ci-steps, ci-zamery); остальные 136 записей и 355 пересечений совпадают — живой дрейф тега 239 после OBJECT, не дефект OBJECT, блоком не заявлен.
- Мутации против race-механики — только в одноразовом клоне tmp/j/symlink-race с собственным .git; скрипт атаки целиком описан выше и в судейской копии не оставляет мутаций двери.

## Карта классов

К-01: чисто — шапка НЕ БАРЬЕР по R-0546; scope-ключ карте неизвестен (rc 1), CI ap1–ap5 pass, MODE: full rc 0.
К-02: блок — И2 внутренняя ссылка листа: удаление ссылки после list_sheet → rc 0.
К-03: чисто — census rc 1 только дрейф 239; в --write-копии diff ровно запись 239/1 (+4 пересечения).
К-04: вход — зона adversary verdicts/adversary/; изменение только вердикта.
К-05: вход — контракт 235:58–66; --repo/--model/--stabs/--catalog/--sintaksis каждый rc 0.
К-06: чисто — census rc 1 классифицирован как дрейф среды, не краснота клетки.
К-07: чисто — W --model rc 0 KRASNYE=0 и честные symlink-controls зелёные; живая приёмка четырёх сессий — ловец оператор (К-16), не синтетический суд.
К-08: блок — гонка чтений по носителю-ссылке: решение из снимка, отказ из отсутствия put.
К-09: чисто — 371 клетка каталога; race-срезы и symlink-срез исполнены.
К-10: блок — действительные rc/stdout/stderr CLI при удалении ссылки: 0/пусто/пусто.
К-11: чисто — синхронизация только маркер/пауза в одноразовой копии двери; эффект наблюдает родитель.
К-12: чисто — W --sintaksis rc 0 с pinned shellcheck.
К-13: н/п — секреты не обрабатываются.
К-14: чисто — открытый/отсутствующий реестр и открытые листы зелёные (controls, W --repo .).
К-15: чисто — --stabs rc 0, ЖИВЫХ 0 (72/72), каталог 371/72/72.
К-16: частично — компрометация установки вне испытания; граница контракта прежняя.
К-17: н/п — sourceCanon и продуктовая архитектура не объявлены.
