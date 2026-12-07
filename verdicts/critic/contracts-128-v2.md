FAIL
OBJECT=4bca87fbdf81109f81fc5b66ec28810cccab7b8d
СУД: repo=dev-harness; предмет=128; фаза=контракт v2; роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit128c; модель-факт=openai-codex/gpt-6.1-terra; SHA=4bca87fbdf81109f81fc5b66ec28810cccab7b8d; предыдущий=frozen/contracts/128/1; исключение=нет

## Блок

БЛОКИРУЕТ contracts/128-wait-guard.md:36,63 — обязательная честная модель не выполняет И4 на каждом судимом wait.
ОБЯЗАТЕЛЬСТВО: И4 требует `git -C <установка> remote get-url origin` на каждом судимом wait; И1 и И2 относят к таким вызовам wait ведущей, включая отказ табло, а §Приёмочный критерий предъявляет модель честной.
СОСТОЯНИЕ: ведущая вызывает wait, файл табло отсутствует (поддерживаемая клетка c10); origin установки существует. В модели `runTablo()` возвращает ошибку, после чего ранний `return warnTablo(t.why)` находится перед `await ownRepo()` (model/wait-guard.ts:116-119).
НАБЛЮДЕНИЕ: c10 в `--model` зелена, но наблюдатель реальных запусков Git зафиксировал только создание двух репозиториев и настройку origin, ни одного `remote get-url origin`. На соседней c22 тот же наблюдатель зафиксировал три `remote get-url origin` для трёх wait. Это расхождение обязательной исполняемой модели с текстом, а не только предположение о мутации теста. Предупреждение и fail-open табло при этом сохранены.
КЛАСС: К-07.
СВОЙСТВО ЗАКРЫТИЯ: обязательная модель и проверка должны соответствовать принятой семантике И4 для каждого судимого wait, включая отказ табло; если намерение иное, изменение заявленного обязательства требует полномочного решения, а не молчаливого переписывания под модель.

Свидетель был исполняемым скриптом `tmp/j/git`, который записывал argv и затем делал `exec /usr/bin/git "$@"`; Git и оба .git настоящие, путь записи только в scratch. Команды и сырой итог:
```
PATH="$PWD/tmp/j:$PATH" bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --model --cell c10-tablo-net --seed 42
ok c10-tablo-net
ИТОГ 128 (модель): клеток 1, сошлось 1, расхождений 0 (seed 42)
rc=0
```
Сырой журнал c10 :
```
-C /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit128c/tmp/j/wg128-g5hri84r/inst init -q
-C /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit128c/tmp/j/wg128-g5hri84r/proj init -q
-C /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit128c/tmp/j/wg128-g5hri84r/proj config --local remote.origin.url git@github.com:else/Other_73772.git
-C /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit128c/tmp/j/wg128-g5hri84r/inst config --local --remove-section remote.origin
-C /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit128c/tmp/j/wg128-g5hri84r/inst config --local remote.origin.url https://github.com/team/Desk_51355.v2.git
```
Контроль `PATH="$PWD/tmp/j:$PATH" bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --model --cell c22-pr-svoj --seed 42` → rc 0, `ok c22-pr-svoj`, итог 1/1; в журнале три `-C …/inst remote get-url origin`.

## Карта классов

К-01: чисто — `check_sdacha.sh ... --run` rc 0; precision rc 0, grammar rc 0.
К-02: чисто — вход R-0706 в коммите OBJECT и V-0051/R-0449 в contracts/128-wait-guard.md:8,22–24.
К-03: чисто — `git show frozen/contracts/128/1:contracts/128-wait-guard.md`, v2 И1–И3 и И7; замена множества PR прямо названа.
К-04: чисто — frozen 128/1 и contracts/128-wait-guard.md:75–80: те же зоны, табло вне раздачи.
К-05: чисто — вход contracts/128-wait-guard.md:57–73, rc-команды и станционная граница.
К-06: чисто — вход contracts/128-wait-guard.md:65,73: rc 2 для ошибки якоря и отсутствия runtime.
К-07: блок — обязательная модель не выполняет И4 на каждом судимом wait.
К-08: блок — тот же блок К-07: зелёная c10 не отличает отсутствие чтения origin от обязательного вызова.
К-09: чисто — вход source.json c21–c31; формат origin, пороги и неизвестность.
К-10: чисто — вход wait_guard_128.py run_cell: сравнение reason, порядка, числа и запусков.
К-11: чисто — вход build_cell/run_cell: ожидания строятся до import субъекта.
К-12: чисто — вход acceptance.py и --sintaksis: штатный validate_std, Python, Git.
К-13: н/п — секретов и внешнего API в новых игрушечных origin нет.
К-14: чисто — --stabs rc 0, восемь новых NAMED_RED/HONEST_NEIGHBOR True.
К-15: чисто — --catalog rc 0: 29 клеток, 38 стабов; модель 29/29, стабы 38/38.
К-16: чисто — contracts/128-wait-guard.md:5,82–94: обычный класс, потеря owner и неподконтрольные простои названы.
К-17: н/п — contracts/128-wait-guard.md:6, локальный tool_call, не продуктовая схема или операция 188.

## Доказательства и атаки

`bash scripts/pre_judge.sh setup --repo "$PWD" --object 4bca87fbdf81109f81fc5b66ec28810cccab7b8d --subject 128 --role critic` → rc 0. `check_sdacha.sh "$PWD" contracts/128-wait-guard.md --run` с заданными SDACHA_TIMEOUT_SEK=900, SDACHA_BUDZHET_SEK=3000 и VALIDATE_STD_SHELLCHECK → rc 0, `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)`. `bash scripts/check_precision_gate.sh "$PWD" contracts/128-wait-guard.md` → rc 0, OK; `bash scripts/check_provodka.sh --grammar . contracts/128-wait-guard.md` → rc 0. Модель роли подтверждена `bash scripts/models_actual.sh --tsv --bind --session Crit128c` rc 0; фактическая запись вызова на origin/main:HANDOFF.md:9 совпадает.

B = `bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh`. `B --candidate . --seed 42` → rc 1, 23/29: красны ровно c21, c23, c24, c25, c27, c30; 18 старых зелены. `B --model --seed 42` → rc 0, 29/29. `B --stabs --seed 42` → rc 0, 38/38, восемь новых NAMED_RED и HONEST_NEIGHBOR True. `B --catalog` → rc 0, CELLS 29 STABS 38; `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck B --sintaksis` → rc 0.

Собственные мутации в одноразовом SSH-клоне с отдельным .git, B из судейской копии; результат каждой команды указан сырьём:
- Кэш промиса `ownRepo()` вместо нового чтения: `B --candidate "$PWD/tmp/j/mutation" --cell c30-origin-svezhij --seed 42` → rc 1: `РАСХОЖДЕНИЕ c30-origin-svezhij:1:ozhidalsya-PASS-fakt-BLOCK`, `ИТОГ 128 (кандидат): клеток 1, сошлось 0, расхождений 1 (seed 42)`.
- Удаление очистки Git routing env из `ownRepo`: `B --candidate "$PWD/tmp/j/mutation" --cell c29-origin-ustanovki --seed 42` → rc 1: `РАСХОЖДЕНИЕ c29-origin-ustanovki:0:ozhidalsya-BLOCK-fakt-PASS`, итог 0/1.
- Замена `pr[1] === own` на `pr[1].includes(own)`: `B --candidate "$PWD/tmp/j/mutation" --cell c27-pr-podstroka --seed 42` → rc 1: `РАСХОЖДЕНИЕ c27-pr-podstroka:0:ozhidalsya-PASS-fakt-BLOCK`, `РАСХОЖДЕНИЕ c27-pr-podstroka:1:ozhidalsya-PASS-fakt-BLOCK`, итог 0/1. Тот же мутант, сосед c22 → rc 0: `ok c22-pr-svoj`, итог 1/1.

Проверка refs на настоящем Git в одноразовом клоне: `B --model --cell c21-pr-chuzhoj --seed 42` до и после добавления `frozen/contracts/128/999` и чужого `frozen/contracts/999/999` → в обоих случаях rc 0, `ok c21-pr-chuzhoj`, итог 1/1. Источник истины этой батареи — source.json и генератор, не снимок тегов; история и теги в oracle не входят. Живой omp tool_call и перезапуск не исполнялись: это предусмотренная станционная граница.

`python3 -B fixtures/workshop_project/wait_guard_128/acceptance.py` в одноразовом клоне после восстановления production 128/1 → rc 0, `BASE_NAMED_RED ... exact=True`, `ACCEPTANCE_FAILURES 0`. Первую попытку rc 1 (`exact=False`, красна только c27) не считаю проверкой OBJECT: она началась, когда в клоне ещё находился мой мутант сравнения; следующая попытка прошла после возврата исходного файла до запуска.

Полные строки результата мутации GIT routing:
```
РАСХОЖДЕНИЕ c29-origin-ustanovki:0:ozhidalsya-BLOCK-fakt-PASS
ИТОГ 128 (кандидат): клеток 1, сошлось 0, расхождений 1 (seed 42)
```
Полные строки результата контрольного соседа:
```
ok c22-pr-svoj
ИТОГ 128 (кандидат): клеток 1, сошлось 1, расхождений 0 (seed 42)
```
