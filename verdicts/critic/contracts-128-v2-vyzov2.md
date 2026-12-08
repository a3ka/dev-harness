accept
OBJECT=da236bdde9ea5712f1a35c8d3ca9b1ac4d37bc28
СУД: repo=dev-harness; предмет=128; фаза=контракт v2; роль=critic; вызов=2/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit128e; модель-факт=openai-codex/gpt-6.1-terra; SHA=da236bdde9ea5712f1a35c8d3ca9b1ac4d37bc28; предыдущий=Crit128c FAIL 1/2, Crit128d БЛОК-СРЕДЫ; исключение=нет

## Решение

Исправительный проход: проверены закрытие К-07/К-08 и последствия переноса проверки пригодности табло, а не новый полный поиск. Модель теперь соответствует И4: на непригодном табло origin не читается. Полномочие: R-0706 в теле OBJECT определяет своё репо по origin и fail-closed при неопределённости; frozen 128/1 И5 требует fail-open на непригодном табло, не требует чтения origin. Изменение порядка не сужает эти обязательства: на непригодном табло строки не судятся, принадлежность не определяется; на пригодном неопределённая принадлежность по-прежнему fail-closed. Это не подгонка обязательной модели в противоречии канону.

СОВЕТ contracts/128-wait-guard.md:32,36,63 — ОСТАТОК в очередь architect, ловец reviewer: батарея не наблюдает побочный вызов Git на непригодном табло. Самостоятельная мутация переносит существующий `await ownRepo()` перед `runTablo()`; достижимые c10 и c13 дают ошибочное чтение origin вопреки И2/И4, но обе клетки зелены. Честная модель не имеет этого дефекта. По действующей `judges.policy.testFinding=residual` недостаточность только теста при честном коде не блокирует; reviewer должен проверить реальный порядок в реализации. Это отдельное свойство от проверки результата предупреждения; необнаружение не следует называть пойманным стабом.

## Карта классов

К-01: чисто — `check_sdacha.sh ... --run` rc 0; precision rc 0; форма и дельта 17/17, 2.
К-02: чисто — вход R-0706 в commit OBJECT, V-0051/R-0449 и предмет contracts/128-wait-guard.md:8,22–24.
К-03: чисто — `git show frozen/contracts/128/1:contracts/128-wait-guard.md`; frozen И5 сохраняет fail-open, отличие состава PR названо.
К-04: чисто — contracts/128-wait-guard.md:75–80: зоны architect/implementer и перенос контракта orchestrator.
К-05: чисто — contracts/128-wait-guard.md:57–73: команды, rc и граница станционных проверок.
К-06: чисто — contracts/128-wait-guard.md:65,73: ошибка якоря и отсутствие runtime дают rc2.
К-07: чисто — модель c10/c12/c13 и c22 с Git-свидетелем; ранее названное противоречие И4 устранено.
К-08: чисто — честная модель соответствует И4; остаток выше: раннее чтение Git не различается тестом, при честной модели не блокирует по политике residual.
К-09: чисто — без изменений с вызова 1; дельта не меняет грамматику входов, только последовательность пригодности и чтения origin.
К-10: чисто — без изменений с вызова 1; проверяемый результат и оракул не изменены; остаток побочного эффекта указан выше.
К-11: чисто — вход `wait_guard_128.py` build_cell/run_cell и внешняя обёртка реального Git: субъект не производит свидетель наблюдения.
К-12: чисто — без изменений с вызова 1; источники валидаторов и предметная грамматика не изменены.
К-13: н/п — в области дельты нет новых секретных входов или сетевого API.
К-14: чисто — сосед c22 для мутации подстроки rc 0, c27 rc 1; проверки отказа табло приведены ниже.
К-15: чисто — `git diff --stat` 7 файлов +581/−31, совпадает с дельта-листом; счёт проверяется сдаточным листом.
К-16: чисто — без изменений с вызова 1; обычный риск и границы contracts/128-wait-guard.md:5,82–94 не изменены, кроме уточнения порядка чтения.
К-17: н/п — локальный tool_call, новые схемы или операции архитектуры 188 не вводятся.

## Учёт и свидетельства

`git fetch origin wip/128/architect-h wip/128/critic-b` rc 0; `git rev-parse origin/wip/128/architect-h` = OBJECT. Автор OBJECT — architect; судья Crit128e не автор. `bash scripts/models_actual.sh --bind --session Crit128e` rc 0: `critic openai-codex/gpt-6.1-terra allowed Crit128e da236bdde9ea5712f1a35c8d3ca9b1ac4d37bc28`, совпадает с записью действующего HANDOFF и назначением. Предыдущий вызов 1 — FAIL, вызов Crit128d прерван по среде, круг не потрачен; повтор — 2/2.

`bash scripts/pre_judge.sh setup --repo "$PWD" --object da236bdde9ea5712f1a35c8d3ca9b1ac4d37bc28 --subject 128 --role critic` rc 0; scratch `tmp/j`. `SDACHA_TIMEOUT_SEK=1500 SDACHA_BUDZHET_SEK=3000 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/128-wait-guard.md --run` rc 0: `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=2)`. `bash scripts/check_precision_gate.sh "$PWD" contracts/128-wait-guard.md` rc 0, `OK`.

Git-свидетель `tmp/j/git`: `printf '%s\n' "$*"` в журнал и `exec /usr/bin/git "$@"`; собственные настоящие .git миров, не двойник Git. B = `bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh`. С `PATH="$PWD/tmp/j:$PATH"` B `--model --cell c10-tablo-net --seed 42` и B `--model --cell c22-pr-svoj --seed 42` обе rc 0 и `ok`; c10 — ноль `remote get-url origin`, c22 — три вызова `-C …/inst remote get-url origin` на три wait. B `--candidate .` для тех же c10 и c22 обе rc 0; ноль чтений в обеих: production v1 ещё не реализует новую операцию. Для c12-pustoj и c13-bez-itoga модель и production каждая rc 0 `ok`, во всех четырёх случаях ноль чтений Git. В журнале присутствуют реальные init/config обоих .git, поэтому ноль не является отсутствием свидетеля.

## Мутации

Одноразовый клон `tmp/j/mutation` с собственной .git; кандидат — копия честной модели с одной предметной заменой; батарея из судейской копии. Ниже полный предметный вывод выполненных атак:

1. Перенос существующего `await ownRepo()` перед `runTablo()` (раннее чтение даже при отказе); B `--candidate "$PWD/tmp/j/mutation" --cell c10-tablo-net --seed 42` и аналогично c13 с Git-свидетелем, каждая rc 0:
```
ok c10-tablo-net
ИТОГ 128 (кандидат): клеток 1, сошлось 1, расхождений 0 (seed 42)
ok c13-bez-itoga
ИТОГ 128 (кандидат): клеток 1, сошлось 1, расхождений 0 (seed 42)
```
Журнал каждой клетки содержит `-C …/inst remote get-url origin` после настройки origin. НЕ поймана — остаток выше.
2. Удаление чтения при пригодном табло (передаётся null вместо `await ownRepo()`), B `--candidate "$PWD/tmp/j/mutation" --cell c22-pr-svoj --seed 42` rc 1:
```
РАСХОЖДЕНИЕ c22-pr-svoj:1:zagolovok
РАСХОЖДЕНИЕ c22-pr-svoj:2:zagolovok
ИТОГ 128 (кандидат): клеток 1, сошлось 0, расхождений 1 (seed 42)
```
3. Кэш промиса `ownRepo()`, B `--candidate "$PWD/tmp/j/mutation" --cell c30-origin-svezhij --seed 42` rc 1:
```
РАСХОЖДЕНИЕ c30-origin-svezhij:1:ozhidalsya-PASS-fakt-BLOCK
ИТОГ 128 (кандидат): клеток 1, сошлось 0, расхождений 1 (seed 42)
```
4. `pr[1] === own` заменено на `pr[1].includes(own)`, B `--candidate "$PWD/tmp/j/mutation" --cell c27-pr-podstroka --seed 42` rc 1:
```
РАСХОЖДЕНИЕ c27-pr-podstroka:0:ozhidalsya-PASS-fakt-BLOCK
РАСХОЖДЕНИЕ c27-pr-podstroka:1:ozhidalsya-PASS-fakt-BLOCK
ИТОГ 128 (кандидат): клеток 1, сошлось 0, расхождений 1 (seed 42)
```
Тот же мутант, сосед c22: rc 0 `ok c22-pr-svoj`, итог 1/1.

Проверка будущих refs в том же отдельном клоне: B `--model --cell c21-pr-chuzhoj --seed 42` до и после `git tag frozen/contracts/128/999` и `git tag frozen/contracts/999/999` rc 0, одинаково `ok c21-pr-chuzhoj`, итог 1/1; после добавления тегов честный сосед c22 также rc 0 `ok`, итог 1/1. Источник ожидаемого — source.json и генерируемые данные, не Git refs/снимок, поэтому creatordate здесь не является предикатом. Живой omp tool_call/станционный рестарт вне этого суда.

Дополнительно `git update-ref refs/remotes/origin/frozen/contracts/128/999 HEAD` и аналогично `999/999` в одноразовом клоне; B `--model --cell c21-pr-chuzhoj --seed 42` rc 0, `ok`, итог 1/1.

## Приёмочная пачка

`python3 -B fixtures/workshop_project/wait_guard_128/acceptance.py` в одноразовом клоне после восстановления production из OBJECT — rc 0, `ACCEPTANCE_FAILURES 0`. Внутри неё B `--candidate <клон> --seed 42` rc 1, 23/29: красны ровно c21, c23, c24, c25, c27, c30, `BASE_NAMED_RED ... exact=True`; B `--model --seed 42` rc 0, 29/29; B `--stabs --seed 42` rc 0, 38/38, восемь новых NAMED_RED/HONEST_NEIGHBOR True; B `--catalog` rc 0, CELLS 29 STABS 38; B `--sintaksis` с указанным VALIDATE_STD_SHELLCHECK rc 0. Ceilings, Spec, Precision, Mirror, Threat, Wiring, Grammar и вложенный Sdacha — каждый rc 0. Приёмочный раннер сохраняет полные stdout/stderr в evidence.txt одноразового клона; собственная мутация раннего чтения в штатные стабы пока не входит.
