accept
OBJECT=0ab31b92b42f0b5d62a0d59d1aa10e9cd6619aef
СУД: repo=dev-harness; предмет=269; фаза=реализация (замороженный 269/1); роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv269a; SHA=0ab31b92b42f0b5d62a0d59d1aa10e9cd6619aef; предыдущий=нет

Н-39: стабы к ветвям привязывает architect по коду, НЕ проза контракта. Блокирующего нарушения инварианта предъявленной реализации не установлено. Замечания к тестовой инфраструктуре ниже — остатки architect при judges.policy.testFinding=residual, не подтверждение честности по одному зелёному тесту; ловец содержательной оценки — reviewer.

## Остатки границы

ОСТАТОК: К-16 — укусил: `python3 tmp/shim-probe.py` извлекал буквальное тело setup.sh из OBJECT и запускал реальный `/usr/bin/readlink` и Bash с `BASH_ENV` этого шима. Для несуществующего промежуточного каталога реальный `readlink -f -- .../missing/harness.project.json` вернул rc1 и пустой stdout, шим — rc0 и `\n`; для `--invalid-option` также real rc1, shim rc0. Это не доказанная зелёная b11m: штатный мутант при пустой канонизации отказывает, и threshold-контроль ниже краснеет на нуле утечек. Прямой вызов с иными аргументами/управлением same-uid — вне конформного мира, ловец reviewer; сам шим не следует описывать как сохраняющий коды ошибок для произвольных вызовов.

ОСТАТОК: К-16 — не укусил новую гонку agent.db: изменение ограничено b11m, `git diff 7e87d25a5 0ab31b92b42f0b5d62a0d59d1aa10e9cd6619aef` rc0, один файл; `nice -n 10 bash fixtures/_krasnye_058.sh` в чистом клоне rc0, итог 058 rc=0; на базе rc0, итог 058 rc=0. Иные файловые системы/новые гонки вне предмета; ловцы 054/058 и отдельный контракт.

ОСТАТОК: К-06 — не укусил штатный прогон исчезновением runtime: `PATH=/nonexistent /usr/bin/bash fixtures/workshop_project/sharing_b11m_269/red_sharing_b11m_269.sh --repo .` → rc127, `dirname: command not found`, `exec: python3: not found`, не ложный зелёный. Однако bootstrap не исполняет обещанный rc2 NOT_IMPLEMENTED: очередь architect, тестовая инфраструктура. Starvation/SIGKILL не испытывались; ловцы CI/orchestrator.

## Предмет и независимое наблюдение

`git show frozen/contracts/269/1^{commit}:contracts/269-sharing-b11m-determinizm.md | grep -E 'ЗОНА|ПЕРЕСЕЧЕНИЕ'` rc0: implementer только `fixtures/workshop_project/red_profil_dva_sloja.sh`. Полный diff относительно `7e87d25a5`: один файл, +75/−17, внутри тела cell_b11m; ключ CI, раннеры, соседние клетки и resolver не изменены. Вызов мутанта с `BASH_ENV` ограничен отдельной командой; последующая b11h его не наследует. Шим сохраняет результат канонизации и синхронно меняет ссылку перед возвратом; sleep нет. Перед каждой попыткой ссылка восстановлена на internal; после цикла тоже. Порог — ровно 128 наблюдённых внешних repoId.

`python3 tmp/shim-bytes.py` rc0: реальные и shim-выводы одинаковы для `-z -- <путь с пробелами и ведущим дефисом>`, `-f -z` и обычного readlink; оба NUL-варианта завершаются байтом `00`. Bash-аргумент с буквальным NUL не представим; проверены NUL-терминированный вывод и пробелы/дефис, а не невозможный аргумент.

B = `bash fixtures/workshop_project/sharing_b11m_269/red_sharing_b11m_269.sh`. Батареи выполнены с nice -n 10 в чистом локальном клоне OBJECT. `B --repo .` три последовательных раза rc0, каждый CELLS 4 FAILURES 0. На каждом прогоне две серии мутанта по `ok=0 refused=0 leak=128`, действительно наблюдённые wrapper-ом, и две серии честной b11h с leak=0; первый прогон: honest `(20,108,0)` и `(19,109,0)`; отказной сосед `(0,128,0)` и rc1 клетки. Всего K=256 отдельных запусков каждой стороны на каждом полном проходе, не 256 повторов всей семьи. Активность burner и одна CPU affinity подтверждены наблюдателем; это конечная мера, не доказательство справедливости планировщика.

`B --model` rc0 CELLS 4 FAILURES 0; `B --stabs` rc0 STABS 6 ZHIVYH 0: barrier-removed, alternator-pass, probabilistic, counter-only, readlink-text-only, threshold-zero — каждый NAMED_RED=True CONTROL=True HONEST_NEIGHBOR=True. `B --catalog` rc0: 4 клетки, K=256, RACE_N=128. `B --sintaksis` сначала rc2 `VALIDATOR_MISSING: shellcheck`; после установки в окружении `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck` rc0 SYNTAX_FILES 8. `nice -n 10 bash fixtures/_krasnye_054.sh` rc0, b11m leak=128, итог 054 rc=0. `gen_ci_steps.sh --check` и `verify_ci_parity.sh` rc0, расхождений 0. `_krasnye_058.sh` на OBJECT и на базе — выше; полный многочасовой семейный прогон не запускался.

## Собственные мутации реализации

В отдельном `git clone --local --no-hardlinks` восстанавливалась исходная клетка между мутациями; `nice -n 10 B --repo .` против каждой. Вход — штатная клетка и настоящий резолвер; мутация удаляет/подменяет существующую операцию, не добавляет фильтр к поддерживаемому входу.

- Удалён `BASH_ENV="$shimdir/setup.sh"`: rc1, RED mutant-load, остальные три GREEN, CELLS 4 FAILURES 1.
- Счётчик увеличивается без разбора результата, при сохранении вызовов: rc1, RED threshold, другие три GREEN. Умышленно печатный `leak=128`, `return 0` без вызовов, отдельный `B --repo . --case mutant-load`: rc1 RED mutant-load, `OBSERVER_MISMATCH`, reported два раза `[0,0,128,128]`, actual `[]`, invocations 0.
- Замена `[ "$leak" -eq "$RACE_N" ]` на `[ "$leak" -ge 0 ]`: rc1, RED threshold, другие три GREEN. Отказной резолвер реально исполняется 128 раз, а не имитируется сообщением.
- Нейтрализация `cell_b11m() { return 0; }`: B rc2, `NOT_IMPLEMENTED: cell did not execute: TRIAL269 1 0 / TRIAL269 2 0`, не зелень; это не именованная красная клетка (см. остаток). Контроль настоящей клетки rc0 выше.
- Подмена сравнения внешнего repoId на внутренний: rc1, RED mutant-load, остальные три GREEN.

## Остатки проверки — architect

ОСТАТОК: К-06 — `return 0` вместо клетки не выдаёт именованный предметный RED, а rc2 NOT_IMPLEMENTED, хотя Bash, резолвер и вход доступны и сама клетка исполнена. Это не ложный accept; адресовать различение аварии среды и отсутствующего эффекта architect. Политика residual: честный OBJECT проверен положительным и отрицательным контролями, найден дефект классификации теста, не production.

ОСТАТОК: К-01 — `VALIDATE_STD_SHELLCHECK=... SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=3000 PYTHONDONTWRITEBYTECODE=1 nice -n 10 bash scripts/check_sdacha.sh . contracts/269-sharing-b11m-determinizm.md --run` в чистом клоне OBJECT → rc1: `ОТКАЗ: строка 11: фактический rc=1 ≠ заявленного 0: bash fixtures/workshop_project/sharing_b11m_269/red_sharing_b11m_269.sh --repo . --before-implementation`. SDACHA явно называет эту дверь исторической и заменяет её после реализации на обычную `--repo .`; последняя трижды rc0 выше. Несогласованность исполняемого листа и перехода стадии — очередь architect, а не доказанная неправильная b11m.

## Карта классов

К-01: чисто — вход: сдаточная команда исполнена; различие исторической двери вынесено остатком выше.
К-02: чисто — вход: контракт 269/1 и задание; sourceCanon не объявлен.
К-03: чисто — вход: diff 7e87d25a5..OBJECT, замороженные пересечения 054/055/057/059/105 и регресс 054/058.
К-04: чисто — вход: frozen ЗОНА implementer и единственный путь diff.
К-05: чисто — вход: команды приёмки контракта и результаты выше, историческая дверь отделена от done.
К-06: чисто — вход: PATH отсутствует и return 0, rc127/rc2 не зелень; два дефекта классификации вынесены остатками.
К-07: чисто — вход: B --repo трижды rc0, --model rc0, реальные резолвер и инструменты.
К-08: чисто — вход: 6 named stabs и собственные мутации барьера, счётчика, порога и клетки.
К-09: чисто — вход: внутренний/внешний JSON, отказной сосед и readlink с пробелами/дефисом и NUL-выводом.
К-10: чисто — вход: независимый observer, 256 вызовов/сторону, фиктивный счётчик обнаружен.
К-11: чисто — вход: observer вне тела b11m, invocations=0 на печатной подмене.
К-12: чисто — вход: настоящие Bash/readlink/jq и shellcheck через validate_std.
К-13: н/п — синтетические маркеры, настоящие секреты не используются.
К-14: чисто — вход: честная b11h leak=0 и сосед каждой из шести мутаций модели.
К-15: чисто — вход: B --catalog и реальные rows из трёх B --repo.
К-16: чисто — вход: модель угроз 269; указанные выше остатки и граница same-uid.
К-17: н/п — ремонт станционного измерителя, не новая операция или схема 188.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv269a` rc0: две строки `adversary openai-codex/gpt-6.1-terra allowed Adv269a 0ab31b92b42f0b5d62a0d59d1aa10e9cd6619aef`. Автор OBJECT: implementer, implementer@dev-harness.local. Запись СУД в HANDOFF ведёт оркестратор; её отсутствие в этой копии не объявляется блоком среды.
