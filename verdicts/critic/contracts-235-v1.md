accept
OBJECT=1874ade9e2fb6e7a368b6e26424eb50b55b3c5d2
СУД: репо=dev-harness; предмет=235; фаза=контракт; роль=critic; вызов=2 (исправительный; перенос вердикта Crit235b/Crit235c в путь v1 по SANKCIJA 20:59:01Z; решение не меняется); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit235d; предыдущий=FAIL bf57d6879 (вызов 1, тот же путь); исключение=SANKCIJA

## Закрытие прежнего блока

К-08/К-09 закрыт: contracts/235-zakryt-spawn.md:58, fixtures/workshop_project/zakryt_spawn_235/probe.py:74-84,111-151,381-388. В обоих мирах без профиля новый закрытый резервный лист различает удаление действующей операции fallback; открытый и отсутствующий листы проходят. При существующем стандартном открытом или пустом листе резервный закрытый не побеждает. Мутация из v1 введена в стабы отдельно для обоих миров; обе красные. Соседняя собственная мутация перестановки реально существующего порядка чтения красит все четыре новые клетки приоритета; честные клетки зелёные. Дельта setup применяется только к новым layout; прежние клетки и 18 прежних мутаций не удалены и не изменены. Проверенный hook по-прежнему использует /proc/<pid>/cwd и физическую проверку state, zamok, журнала, session и event до запуска; это не является наблюдением всей файловой системы.

Новых блоков и советов нет. Слово R-0260 о v+1 140 получено по заданию; сама правка остаётся отдельной предпосылкой до freeze, она не объявлена выполненной этим судом.

Перенос на OBJECT: `git diff 323b9bd94 1874ade9e --stat` показал только `fixtures/workshop_project/zakryt_spawn_235/SDACHA.md | 6 ++++++` (1 file changed, 6 insertions). Контракт и батарея не изменены; результаты ниже относятся к проверке Crit235b на 323b9bd94.

## Карта классов

К-01: чисто — check_sdacha --run rc 0, двери=12 карта=17/17 дельта=2.
К-02: без изменений с вызова 1.
К-03: без изменений с вызова 1.
К-04: без изменений с вызова 1.
К-05: чисто — вход: изменённый пункт contracts/235-zakryt-spawn.md:58, W --model.
К-06: без изменений с вызова 1.
К-07: чисто — W --stabs rc 0, честный контроль 127/0.
К-08: чисто — W --stabs rc 0, оба адресных fallback LINK rc 1; соседняя перестановка приоритета ниже.
К-09: чисто — вход: десять новых клеток без профиля, честный контроль 127/0.
К-10: чисто — вход: неизменённое сравнение полного rc/stdout/stderr в probe.py:278-306, новые клетки используют ту же дверь.
К-11: без изменений с вызова 1.
К-12: без изменений с вызова 1.
К-13: без изменений с вызова 1.
К-14: чисто — честные открытый/пустой стандартный лист и открытый/отсутствующий резервный проходят, см. атаку.
К-15: чисто — W --catalog rc 0: CELLS=127 MUTANTS=20 LINKS=20, W --stabs подтверждает.
К-16: без изменений с вызова 1.
К-17: без изменений с вызова 1.

## Команды и результаты

Все команды из собственной копии; TMPDIR=$PWD/tmp/critic235b, VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, VALIDATE_STD_PYTHON=/usr/bin/python3. W = bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh.

- `git switch -C wip/235/critic 323b9bd94ed5d67fee6caf9de3c89ed8a9b6b877 && git rev-parse HEAD`: rc 0, `323b9bd94ed5d67fee6caf9de3c89ed8a9b6b877`.
- `bash scripts/check_sdacha.sh . contracts/235-zakryt-spawn.md --run`: rc 0, `СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=2)`; в лист входят в том числе `--model` и `pre_critic` с ожидаемыми и фактическими rc 0.
- `W --catalog && W --sintaksis`: rc 0; каталог `CELLS=127 MUTANTS=20 LINKS=20`, синтаксис без вывода.
- `W --stabs`: rc 0; честный контроль `CELLS=127 KRASNYE=0`, все 20 LINK rc=1, `MUTANTS=20 LINKS=20 ZHIVYH=0`; в частности:
```
LINK fallback-removed-station check-station-fallback-closed rc=1
LINK fallback-removed-project check-project-fallback-closed rc=1
MUTANTS=20 LINKS=20 ZHIVYH=0
```
- `W --repo .`: rc 1, `SUBJECT_ABSENT: scripts/check_closed_subject.sh`, `CELLS=76 KRASNYE=47`; это ожидаемая красная база до реализации.

Соседняя атака: `git clone -q --no-hardlinks --no-local . tmp/critic235b/attack` (rc 0; клон со своим .git), затем `python3 -B tmp/critic235b/attack/critic235b_attack.py` (rc 0). Скрипт строит reference в одноразовом каталоге клона; `build.replace` однократно заменяет существующую операцию `for put in "$osnovnoj" "$zapasnoj"; do` на `for put in "$zapasnoj" "$osnovnoj"; do`, затем вызывает тот же `probe.exercise` на честной и мутированной версии. Никаких GIT_DIR/GIT_WORK_TREE на основной репозиторий. Сырой вывод:
```
honest check-station-standard-priority-open rc=0 []
honest check-station-standard-priority-empty rc=0 []
honest check-project-fallback-closed rc=0 []
honest check-project-fallback-open rc=0 []
honest check-project-fallback-absent rc=0 []
honest check-project-standard-priority-open rc=0 []
honest check-project-standard-priority-empty rc=0 []
reversed-priority check-station-standard-priority-open rc=1 ["open rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: ЗАКРЫТ-НЕНУЖЕН: за ненадобностью — разработка всех экранов давно перенесена в сессию моба (Complior-mob, линия «Экраны моба»); станция экраны моба не ведёт и к ним не возвращается; v+1 по R-0232 отменён; слово владельца 2026-11-29 R-0247 (прежде: ЗАКРЫТ-ЗАМЕНЁН, R-0113)\\n'"]
reversed-priority check-station-standard-priority-empty rc=1 ["open rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: ЗАКРЫТ-НЕНУЖЕН: за ненадобностью — разработка всех экранов давно перенесена в сессию моба (Complior-mob, линия «Экраны моба»); станция экраны моба не ведёт и к ним не возвращается; v+1 по R-0232 отменён; слово владельца 2026-11-29 R-0247 (прежде: ЗАКРЫТ-ЗАМЕНЁН, R-0113)\\n'"]
reversed-priority check-project-fallback-closed rc=0 []
reversed-priority check-project-fallback-open rc=0 []
reversed-priority check-project-fallback-absent rc=0 []
reversed-priority check-project-standard-priority-open rc=1 ["open rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: ЗАКРЫТ-НЕНУЖЕН: за ненадобностью — разработка всех экранов давно перенесена в сессию моба (Complior-mob, линия «Экраны моба»); станция экраны моба не ведёт и к ним не возвращается; v+1 по R-0232 отменён; слово владельца 2026-11-29 R-0247 (прежде: ЗАКРЫТ-ЗАМЕНЁН, R-0113)\\n'"]
reversed-priority check-project-standard-priority-empty rc=1 ["open rc=1 out='' err='ОТКАЗ: PREDMET_ZAKRYT: 118: ЗАКРЫТ-НЕНУЖЕН: за ненадобностью — разработка всех экранов давно перенесена в сессию моба (Complior-mob, линия «Экраны моба»); станция экраны моба не ведёт и к ним не возвращается; v+1 по R-0232 отменён; слово владельца 2026-11-29 R-0247 (прежде: ЗАКРЫТ-ЗАМЕНЁН, R-0113)\\n'"]
```
