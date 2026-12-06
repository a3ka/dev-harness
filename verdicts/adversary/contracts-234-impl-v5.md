accept
OBJECT=ec8c6b53115c9a726de17393230f349620b3fd3e
СУД: repo=dev-harness; предмет=234; фаза=реализация v2 (носитель от main 47a60d38e, ремонты после reviewer FAIL); роль=adversary; вызов=3 (новый OBJECT; счёт по OBJECT 1 из 2); модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary234s; SHA=ec8c6b53115c9a726de17393230f349620b3fd3e; предыдущий=wip/234/adversary-r cd195b872→2fad151dd (accept на 2edf114bf); исключение=нет

## Основание

Повтор ограничен дельтой после 2edf114bf: state/closure, профиль табло, перенос входов миров 235/239 и зависимый регресс. Блокирующих нарушений в проверенных сценариях не обнаружено; политика station `testFinding=residual`. sourceCanon не объявлен, архитектура 188 не применима. Собственная копия `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Adversary234s`, ветка `wip/234/adversary`, исходный HEAD = OBJECT. `pre_judge.sh setup` rc 0 (выполнен после начала первого прогона); мутации и миры только внутри tmp/j собственной копии, собственные .git из ssh-origin. Продукт не коммитится. Диффы 235/239 содержат перенос установочных данных и листы сдачи, без изменений клеток; удалён неиспользуемый блок табло. Дельта с main просмотрена; другие контракты и вердикты в дельте от 2edf пришли с main.

## Свои мутации

Команда `python3 -B .adv234-scratch/mutations.py` создаёт по одной мутации в одноразовом клоне и для каждой запускает W234 `--repo <мутант> --cell <имя>`, затем восстанавливает байты.

| Мутация | Сырой результат |
|---|---|
| `back.sessions=[]` | flat rc 1 `RED dashboard-checkout-flat`; nested rc 1 `RED dashboard-checkout-nested`; neighbor rc 0 `OK dashboard-checkout-neighbor` |
| Только прямая маска | flat rc 0 OK; nested rc 1 RED |
| Префиксный glob, включающий соседний каталог | neighbor rc 1 RED; flat rc 0 OK |
| `back.sessions` из соседнего поля mob | flat и nested rc 1 RED |
| `orch-tablo` завершает процесс 127 | flat rc 2 `NOT_IMPLEMENTED: dashboard-checkout-flat: DASHBOARD_CHECKOUT_EXECUTION`; отказ не принят за успешный ответ |

`python3 -B .adv234-scratch/state_mutations.py`: перенос подготовки state до closure — 235 `--cell unknown-make-architect-dangling-row` rc 1 `KRASNO SIDE_EFFECT_BEFORE_DENIAL`; удаление `_project_state_prepare` — 234 `--cell state-override` rc 1 `RED state-override`. Честная 235-клетка на OBJECT rc 0 `CELLS=1 KRASNYE=0`; на клоне `21f4b3532` rc 1 с тем же `SIDE_EFFECT_BEFORE_DENIAL`.

Полное сравнение `python3 -B .adv234-scratch/before.py`: одноразовый клон OBJECT с одним прежним `make_task.sh` из 21f4b3532; 235 `--repo <клон>` вывел `CELLS=376 KRASNYE=14`, `BEFORE RC 1`. Все 14 — `unknown-make-architect-{dangling,directory,unreadable,escape,parent-link,lib-empty,lib-unreadable}-{row,no-row}`: `SIDE_EFFECT_BEFORE_DENIAL`. OBJECT после — rc 0 `CELLS=376 KRASNYE=0`. Независимая сверка дерева: `git merge-tree --write-tree 47a60d38e 21f4b3532` rc 0, дерево `2f2ab1cf653209dd79ca122fcdf754fb67d312aa`; `git diff --name-only 2f2ab1cf653209dd79ca122fcdf754fb67d312aa ec8c6b531` rc 0 показывает только `scripts/make_task.sh`. Поэтому старое дерево воспроизведено точно.

`python3 -B .adv234-scratch/variants.py`: в проектном worktree закрытый предмет при ролях architect/critic/arbiter — rc 1 `PREDMET_ZAKRYT`, постоянной базы нет; `--task-file` с отсутствующим файлом — то же; architect `--kind brief` rc 1 `брифинг только оркестратору`, базы нет. `--print-context` rc 0, выводит контекст без создания базы (это отдельный read-only режим, не утверждается, что он отказывает). Проверка рассматривает существование отдельной базы, не все возможные внешние эффекты.

`python3 -B .adv234-scratch/order.py`: для OBJECT и старого 21f4b3532 раздельно недопустимая внутренняя база → rc 1 TMPDIR_INSIDE_MAIN, недоступная база → rc 1 TMPDIR_UNAVAILABLE, обычный вход → rc 0. При совмещении закрытого предмета и внутренней базы старый код выдаёт TMPDIR_INSIDE_MAIN, OBJECT — PREDMET_ZAKRYT; это видимое изменение приоритета, соответствующее переносу closure перед создающей базу подготовкой, а не утверждение о сохранении всех сочетаний отказов.

ОСТАТОК: К-09 — не укусил в этой дельте: W234 `--stabs` rc 0, `LINK fractional-cap cap-fractional RED`. В frozen `НЕ ЗАЩИЩАЕТ` строк с ловцом adversary и номерами К-NN нет. Доверенный установочный профиль не атакован как злонамеренная правка (ловцы PR/review/деплой). Прочие перечисленные frozen остатки не расширялись.

## Регресс

W234 = `bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh`; остальные команды ниже — из корня собственной копии. Последовательная цепочка с `TMPDIR=<копия>/tmp/j` вернула rc 0; в силу `&&` каждая перечисленная команда внутри неё также rc 0.

| Команда | Сырой итог |
|---|---|
| W234 `--repo .` | rc 0 `KLETKI 48 KRASNYH 0` |
| W234 `--model` | rc 0 `KLETKI 48 KRASNYH 0` |
| W234 `--stabs` | rc 0 `STABY 26 SVJAZI 32 ZHIVYH 0` |
| W234 `--sintaksis` | rc 0 `FORMAT 0 CATALOG 0 CELLS 48 STABS 26 LINKS 32` |
| `bash fixtures/workshop_project/tablo_demo_175/red_tablo_demo_175.sh --repo .` | rc 0 `175 WORLDS cells=53 green=53 red=0` |
| `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh` | rc 0 `KLETKI 245 KRASNYH 0`; `CLOSURE_SVJAZI 6 ZHIVYH 0` |
| `python3 fixtures/workshop_project/odin_agent_140/process_ekrany_140.py --repo . --evidence <копия>/.adv234-scratch/evidence` | rc 0 `F0_RESULTS CHECKS=33 BAD=0` |
| `bash fixtures/workshop_project/kesh_karty_239/red_kesh_karty_239.sh --repo .` | rc 0 `КЛЕТКИ 16 КРАСНЫХ 0` |
| `bash fixtures/workshop_project/proektnaja_raskladka_161/red_proektnaja_raskladka_161.sh` | rc 0, без итогового вывода |
| `bash fixtures/_krasnye_095.sh` | rc 0 `ИТОГ 095: rc=0` |
| `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo .` | rc 0 `CELLS=376 KRASNYE=0` |

## Непроверенное

Не утверждается исчерпывающий перебор ролей/флагов и комбинаций TMPDIR/STATE_PATH_UNRESOLVABLE/MANIFEST_LINK_UNSAFE/HASH_TOOL_UNUSABLE. Инструмент мимо PATH отдельно не подменялся: был проверен предметный выход 127. Полный поиск всех инвариантов принятой предыдущей дельты, живой GitHub/CI, системная установка и реальные журналы не входят в scoped-вызов. Исходный FAIL adversary по хешу e6bde3c82 отсутствует в refs клона: `git show` rc 128, `git fetch origin e6bde3c82` rc 128; его классы описаны в доступных последующих вердиктах. Старый accept из ветки adversary-r и оба вердикта reviewer прочитаны.

## Модель

`bash scripts/models_actual.sh --tsv --bind --session Adversary234s | tee <копия>/tmp/j/trace.tsv` rc 0: две строки `adversary openai-codex/gpt-6.1-terra allowed Adversary234s ec8c6b53115c9a726de17393230f349620b3fd3e`. `bash scripts/check_sud_model.sh --verdict adversary --trace <копия>/tmp/j/trace.tsv --object ec8c6b53115c9a726de17393230f349620b3fd3e --session Adversary234s --assigned-model openai-codex/gpt-6.1-terra` rc 0: `СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт adversary материализуется`.
