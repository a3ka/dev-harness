FAIL
OBJECT=4b7a2f3486b89b8cd820ff775b10b5c70a259157
СУД: repo=dev-harness; предмет=268; фаза=реализация; роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=adversary openai-codex/gpt-6.1-terra allowed Adv268a 4b7a2f3486b89b8cd820ff775b10b5c70a259157; сессия=Adv268a; SHA=4b7a2f3486b89b8cd820ff775b10b5c70a259157; предыдущий=-

Проверен неизменный OBJECT. `bash scripts/models_actual.sh --tsv --bind --session Adv268a` rc0 выдал две одинаковые строки: `adversary\topenai-codex/gpt-6.1-terra\tallowed\tAdv268a\t4b7a2f3486b89b8cd820ff775b10b5c70a259157`. Исполнитель и orchestrator отличаются от adversary по git-авторству.

## К-01 — БЛОКИРУЕТ: обязательный регресс 258 красный

ОБЯЗАТЕЛЬСТВО: frozen `contracts/268-fast-sudja-slitaya-golova.md:70` требует после реализации штатный `--repo .` семьи 258 с rc0. Сданный OBJECT этого явного критерия не выполняет.

СОСТОЯНИЕ: полная копия OBJECT, `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, pinned shellcheck 0.11.0. Команда `nice -n 10 bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --repo .` → rc1:

```
CELL norms RED NORMS_MISSING SUBJECT_RC 1
CELL route-five-steps RED NORM_MISSING SUBJECT_RC 1
CELL reviewer-real-test RED NORM_MISSING SUBJECT_RC 1
CELLS 246 FAILURES 3
```

НАБЛЮДЕНИЕ: критерий не выполнен, а не только отсутствует отчёт. Причина — унаследованная нормативная рассинхронизация, не выявленный дефект новой judge-ноги: `registry/ci-steps.tsv:359` заранее документирует ровно эти три красные клетки и необходимость уставных замен. В независимой копии baseline `1e2277ee318d5387294a7db1fd7adb6bcab96615` каждая команда той же батареи `--repo . --case norms`, `--case route-five-steps`, `--case reviewer-real-test` дала rc1 с теми же причинами. `git diff --name-only 1e2277ee318d5387294a7db1fd7adb6bcab96615 4b7a2f3486b89b8cd820ff775b10b5c70a259157 -- fixtures/workshop_project/fast_track_258 roles/orchestrator.md roles/reviewer.md contracts/258-fast-track.md` пуст. Это не ошибка среды и не разрешение молча ослабить замороженный критерий. Закрывающее свойство: документированное полномочной ролью согласование критерия и унаследованной нормы либо выполнение заявленной команды rc0; нормативные правки идут своим кругом. Не утверждаю, что implementer изменил эти нормы.

## К-08 — ОСТАТОК architect: судят M вместо H

При `judges.policy.testFinding=residual` (config/judges-policy.json station) это замечание к проверке при честном production, не дополнительный FAIL. В отдельном `git clone --local --no-hardlinks` заменить в `judge_admit` только `result = admit(trusted, card, base, head_sha)` на `result = admit(trusted, card, base, merge)`. Полный прогон `bash fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh --repo <mut>` → rc0 `CELLS 78 FAILURES 0`. Честный production тем же прогоном тоже rc0.

Достижимый вход: в мире `worlds.world('protected-head','alpha')` H меняет `secure/key.js`; после настоящего двухродительского merge восстановить в M содержимое этого файла из B через `git commit --amend` и опубликовать новый M как доверенный `refs/remotes/origin/main`. B≤H и единственный M сохранены. `python3 -B tmp/hidden_change.py` при действующей мутации: production rc1, stderr `PROTECTED_PATH: "secure/key.js"`; мутант rc0, stdout `FAST`. И3 требует отдельно проверять B..H и B..M: это реальный обход ошибочного механизма, который зелёная батарея не различает, но на предъявленном production такого обхода не наблюдалось. Скрипты воспроизведения `tmp/mutate_wrong_head.py` и `tmp/hidden_change.py` оставлены в своей копии; они не часть коммита. Закрывающее свойство — отрицательная клетка, где защищённое изменение H отменено только в M, и честный сосед. Ловец reviewer (оценка честности production); исправление теста — architect.

## К-08 — ОСТАТОК architect: батарея не различает чтение политики M

В отдельном клоне по одной другой мутации: добавить параметр `omit_head=False` в `scope`, заменить `protected_paths(repo, h, 'head')` на `([] if omit_head else protected_paths(repo, h, 'head'))`, а `scope(trusted, base, merge)` вызвать с `omit_head=True`. `bash fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh --repo <mut>` → rc0 `CELLS 78 FAILURES 0`. Контрпример в полном Git-мире `evil-policy/alpha`: после настоящего merge изменить только профиль M на `{broken`, amend merge и обновить доверенный origin/main. Production: rc2, stderr `NOT_DETERMINED: profile.head`; мутант: rc1, stderr `PROTECTED_PATH: "harness.project.json"`. Проверка пропускает удаление существующего чтения/валидации M, потому что проверяемая правка профиля одновременно защищена BUILTIN. Исполняемое воспроизведение в своей копии — `python3 -B tmp/mutate_policy.py`; скрипт восстанавливает файл мутанта. Свойство закрытия — различающая клетка с некорректной политикой M и точным rc/строкой. По той же политике это остаток, не дополнительный FAIL.

## Остальные измерения

`B=fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh`; TMPDIR внутри своей копии. `bash $B --repo .` rc0 `CELLS 78 FAILURES 0`; безопасная слитая голова FAST, protected/evil возвращают PROTECTED_PATH, настоящая дверь для положительного контроля даёт START c OBJECT, для protected/evil/worker/GC/подмены origin отказывает без START. `--model` rc0 `CELLS 78 FAILURES 0`; `--stabs` rc0 `ZHIVYH 0 LIVE []`, все 20 сочетаний имеют CONTROL, NAMED_RED и HONEST_NEIGHBOR True. `--catalog` rc0 `CELLS 78 STABS 10`; `--sintaksis`, `check_context.sh`, `check_provodka.sh . contracts/268-fast-sudja-slitaya-golova.md` rc0. Последовательно выполнены `bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --repo .` rc0 `CELLS 665 FAILURES 0` и `bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --repo .` rc0 `CELLS 54 FAILURES 0`. `gen_ci_steps.sh --check`, `verify_ci_parity.sh`, `check_ci_weights.sh` rc0 (183 ключа). Python `py_compile` rc0. ShellCheck 0.11.0 rc1, 6 замечаний, baseline также 6.

Независимые миры: перенос `app/ui.js` в `secure/renamed.js` — rc1 `PROTECTED_PATH: "secure/renamed.js"`; chmod защищённого `secure/key.js` — rc1 PROTECTED_PATH; chmod безопасного `app/ui.js` — rc0 FAST. Пропуск `--object`, неизвестный klass, пропущенный/пустой/несуществующий main-repo, отсутствие git в PATH — rc2 `NOT_DETERMINED: input`; инъекция GIT_DIR/GIT_WORK_TREE/GIT_CONFIG_COUNT/GIT_REPLACE_REF_BASE в CLI не изменила исход: safe rc0 FAST, protected rc1 PROTECTED_PATH. Инъекция GIT_CONFIG_COUNT и GIT_REPLACE_REF_BASE в настоящую дверь: safe rc0 START, protected и evil rc1 FAST_TRACK_CARD. NUL в argv невозможен на POSIX.

Мутации в отдельном клоне по одной; запуск `bash $B --repo <mut> --case <case>`. Удаление сравнения O=H: object-mismatch rc1 батареи, обе клетки RED (субъект ошибочно FAST). Отключение first-parent: off-mainline rc1, обе RED (judge-ambiguous вместо judge-mainline). Отключение единственности: ambiguous rc1, обе RED (judge-base). Отключение B≤H: base-not-ancestor rc1, обе RED (старый refs.base). Удаление scope(B,M): evil-merge rc1, обе RED (ошибочно FAST). Взятие T из worker repo: poison-worker-origin rc1, обе RED (judge-no-merge). Отключение unreachable: unreachable rc1, обе RED (judge-no-merge).

Отдельные фиктивные исполняемые реализации: exit 127 и exit 1 окрашивают и merged-safe, и protected-head (каждая команда батареи rc1). Константа FAST проходит только merged-safe, но protected-head красна; константный отказ `PROTECTED_PATH: "secure/key.js"` проходит только protected-head, но merged-safe красна. Так отвергнута и постоянно красная проверка, и однообразная константа.

Остатки с ловцом adversary в `НЕ ЗАЩИЩАЕТ` отсутствуют; остальные исключения контракта имеют ловца operator/reviewer и не объявляются проверенной защитой.
