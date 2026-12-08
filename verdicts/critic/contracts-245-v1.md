accept
OBJECT=eb18fb430673e9ba59538e4b1cbd1dd40c15cef8
СУД: repo=dev-harness; предмет=245; фаза=контракт v1; роль=critic; вызов=2/2; сессия=Crit245b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=eb18fb430673e9ba59538e4b1cbd1dd40c15cef8; предыдущий=Crit245a FAIL вызов 1/2; исключение=нет

## Граница повтора

Рассмотрены закрытие К-07/К-11 и тестового остатка К-08 вызова 1, дельта 6fbb39af6 и eb18fb430, зависимый регресс. Неизменённые поверхности повторно не исследованы. Контракт: `contracts/245-odin-klass-dyry-sessii.md:71-73,87,171`. Первоначальное собственное обещание произвольной неизменности явно исправлено: история `--all` и новый достижимый critic-вердикт — другой предметный вход; предупреждение не подавляется. 237/1 И6 допускает refs как предметный вход внутри управляемого мира, а не зависимость постоянной батареи от внешних refs установки; И7 требует сравнения в неизменном мире и честного соседа внутри границы. Не изменены И1–И5 и таблица утверждённых R-0756 замен; ключ/инвалидации 239 и живой отбор сохранены. Дельта не устанавливает новую амнистию или изменение frozen-обязательств. В замороженном 244 `git show c2de7ddc4bc5405fd6cebfbb1c40ee10fb70fd50:contracts/244-shm1-model-ne-zapiraet-start.md` rc 0: у implementer в зоне ops/server/README.md; у 245 новая строка пересечения точно там. Сгенерированный census: 142 источника, 113 пересечений, 27 клеток.

Счёт и независимость: HANDOFF state-s1 строка 8; `bash scripts/models_actual.sh --tsv --bind --session Crit245b` rc 0 дважды напечатал `critic\topenai-codex/gpt-6.1-terra\tallowed\tCrit245b\teb18fb430673e9ba59538e4b1cbd1dd40c15cef8`. Назначение соответствует config; автор изменений architect, не этот судья. `git remote -v`, `git fetch origin wip/245/architect-c`, `git switch -C wip/245/critic eb18fb430673e9ba59538e4b1cbd1dd40c15cef8`, `git rev-parse origin/wip/245/architect-c` и `bash scripts/pre_judge.sh setup --repo "$PWD" --object eb18fb430673e9ba59538e4b1cbd1dd40c15cef8 --subject 245 --role critic` rc 0; origin SHA совпал. Scratch — собственная копия `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit245b/tmp/j`.

## Проверки

Официальная команда `SDACHA_TIMEOUT_SEK=1500 SDACHA_BUDZHET_SEK=3000 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/245-odin-klass-dyry-sessii.md --run` rc 0: `СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=3)`. Первая попытка rc 1 с `ОТКАЗ: строка 16: фактический rc=1 ≠ заявленного 0: bash scripts/check_provodka.sh . contracts/245-odin-klass-dyry-sessii.md`: во время её выполнения судья ошибочно переключил HEAD при создании disposable-клона; ветка восстановлена и официальный лист запущен повторно без вмешательства. Это не выдаётся за отказ кандидата. `python3 -B fixtures/workshop_project/odin_klass_dyry_245/context.py` rc 0: `FROZEN_SOURCES 142 INTERSECTIONS 113 CELLS 27`. Precision и pre_critic повторно не запускались по заданию.

`TMPDIR="$PWD/tmp/j" bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --stabs` rc 0: `CELLS 27 FAILURES 0`, `STABS 24 ЖИВЫХ 0`. Адресные результаты:

```text
STAB future-verdict-hidden NAMED_RED True HONEST_NEIGHBOR True 'FUTURE_VERDICT_RESULT'
STAB double-door NAMED_RED True HONEST_NEIGHBOR True 'DOOR_CALL_COUNT 2'
STAB door-argv-changed NAMED_RED True HONEST_NEIGHBOR True "DOOR_ARGV_CHANGED [['/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit245b/tmp/j/odin245-lnmkm5kv/stabs/door-argv-changed/red/installation/scripts/zamok_predmeta.sh', '--sudit', '--sostojanie', '/proc/self/cwd/state/zamok', '--zhurnaly', '/proc/self/cwd/state', '--repo', '/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit245b/tmp/j/odin245-lnmkm5kv/stabs/door-argv-changed/red', '/proc/self/cwd/state/.zamok140-event-3172816-lm8sfpxcfyg.json']]"
```

## Собственные атаки

`python3 -B "$PWD/tmp/j/future245b.py"` rc 0. Реальный Git-мир 239 с собственным `.git`, отдельным bare origin и snapshot `frozen/contracts/245/1`; до вызовов созданы недостижимые commits с тем же деревом авторов implementer и critic. Сначала собственный и чужой теги указали на не-critic commit, затем другая пара — на critic commit, локально и в origin. Одни и те же DATA/OBJECT/HEAD и ledger; `n` — внешний strace-счёт parser exec. Модель накладывается на disposable installation; production — исходная pinned installation без этой накладки. Сырой вывод:

```text
KIND model SNAPSHOT 1e9de8170f9964391fb6f96cd8855047d63cc7d4 FUTURE ec68c55c03bea7bb74b85bb7a0b68de0f5d93a2a
COLD (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"1e9de8170f9964391fb6f96cd8855047d63cc7d4","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 2)
BEFORE (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"1e9de8170f9964391fb6f96cd8855047d63cc7d4","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 0)
SAME_SET (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"1e9de8170f9964391fb6f96cd8855047d63cc7d4","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 0)
NEW_VERDICT (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"1e9de8170f9964391fb6f96cd8855047d63cc7d4","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"ec68c55c03bea7bb74b85bb7a0b68de0f5d93a2a","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 0)
EQUAL_SAME_SET True
HISTORY_NEIGHBOR (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"1e9de8170f9964391fb6f96cd8855047d63cc7d4","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"ec68c55c03bea7bb74b85bb7a0b68de0f5d93a2a","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 2)
KIND production SNAPSHOT ca71a8a340e1e48fab500357d140a892ac2998e6 FUTURE 68acd43c755b903942045bc30b351b8d25eeed4f
COLD (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"ca71a8a340e1e48fab500357d140a892ac2998e6","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 2)
BEFORE (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"ca71a8a340e1e48fab500357d140a892ac2998e6","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 1)
SAME_SET (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"ca71a8a340e1e48fab500357d140a892ac2998e6","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 1)
NEW_VERDICT (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"ca71a8a340e1e48fab500357d140a892ac2998e6","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"68acd43c755b903942045bc30b351b8d25eeed4f","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 2)
EQUAL_SAME_SET True
HISTORY_NEIGHBOR (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"ca71a8a340e1e48fab500357d140a892ac2998e6","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\nПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"68acd43c755b903942045bc30b351b8d25eeed4f","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n', 3)
```

В production повторный invalid по-прежнему разбирается — это ожидаемая краснота до реализации, не зелёная модель. Повтор критика 1 доказывает различие живого входа, а не изоляцию от окружения установки; battery также проверяет обе операции добавления тегов по отдельности, со снимком и origin.

В собственном clone `.git` поверх honest model второй последовательный `judgeAsync` на штатном task (прежняя мутация критика 1): `python3 -B "$PWD/tmp/j/double245b.py"` rc 0, затем `TMPDIR="$PWD/tmp/j" bash fixtures/workshop_project/odin_klass_dyry_245/red_odin_klass_dyry_245.sh --repo "$PWD/tmp/j/mutant" --case hook-once` rc 1, сырой вывод:

```text
RED hook-once DOOR_CALL_COUNT 2
CELLS 1 FAILURES 1
```

Независимый сосед стаба скрытия вердикта: замена существующего `git log --all --full-history` на `git log --branches --full-history` поверх honest model, `python3 -B "$PWD/tmp/j/future-mutation.py"` rc 0. Тот же B с `--repo "$PWD/tmp/j/mutant" --case cache-future-verdict` rc 1:

```text
RED cache-future-verdict FUTURE_VERDICT_RESULT
CELLS 1 FAILURES 1
```

Тот же B с `--case cache-future` rc 0, сырой вывод:

```text
FUTURE cache-future frozen/contracts/245/2 (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"a375f4514639974ffa84c33a050fa8a1a1011d42","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n') parser_exec 0
FUTURE cache-future frozen/contracts/998/1 (0, '', 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"a375f4514639974ffa84c33a050fa8a1a1011d42","path":"verdicts/critic/contracts-362-v1.md","reason":"карта 16 строк: нет: К-17"}\n') parser_exec 0
OBSERVED cache-future cold 2 warm 0 after 0
ok cache-future 
CELLS 1 FAILURES 0
```

Проверялся scoped-повтор, не реализация. Живой station `--sudit`, пост-реализационные семейства и station wall-clock не запускались.

## Карта классов

К-01: чисто — check_sdacha --run rc 0, дельта 3; первоначальный сбой вызван переключением HEAD судьи, описан выше.
К-02: чисто — входы R-0731/V-0290/R-0756 и дельта contracts/245:71-73,87; текст И1–И5 не изменён.
К-03: чисто — 239/1 И2–И5, 237/1 И6–И7 и git show frozen 244; новые frozen замены не объявлены.
К-04: чисто — git show frozen 244 и context.py rc 0, 142/113.
К-05: чисто — без изменений с вызова 1; check_sdacha --run rc 0.
К-06: чисто — без изменений с вызова 1.
К-07: чисто — собственный future245b.py rc 0: модель и production, два типа refs и HEAD-сосед.
К-08: чисто — --stabs rc 0 и независимая двойная дверь rc 1 DOOR_CALL_COUNT 2.
К-09: чисто — без изменений с вызова 1; два класса нового Git-входа показаны future245b.py.
К-10: чисто — future245b.py наблюдает rc/stdout/stderr и strace, hook-once считает вызовы/argv.
К-11: чисто — probe.py хранит литеральный оракул до вызова; --branches мутант красный, фиксированный сосед зелёный.
К-12: чисто — без изменений с вызова 1; настоящие Git/parser и strace в future245b.py.
К-13: н/п — секретные входы вне предмета, без изменений с вызова 1.
К-14: чисто — --stabs rc 0, 24 HONEST_NEIGHBOR True; cache-future независимого --branches мутанта rc 0.
К-15: чисто — context.py rc 0 142/113/27; --stabs rc 0 24/24.
К-16: чисто — без изменений с вызова 1; И1–И5 и fail-closed в дельте не изменены.
К-17: н/п — станционный инструмент, продуктовая модель 188 не затронута, без изменений с вызова 1.
