accept
OBJECT=ad48d840c6dcacc11b53ff838b6d97aac14be414
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=268; фаза=реализация (замороженный 268/2); роль=adversary; вызов=3; сессия=Adv268c; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=ad48d840c6dcacc11b53ff838b6d97aac14be414; предыдущий=Adv268b accept; Rev268a FAIL Б-1; исключение=повтор по доказанному дефекту (§246)

`bash scripts/models_actual.sh --tsv --bind --session Adv268c` rc0:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv268c	ad48d840c6dcacc11b53ff838b6d97aac14be414
adversary	openai-codex/gpt-6.1-terra	allowed	Adv268c	ad48d840c6dcacc11b53ff838b6d97aac14be414
```

Суд ограничен исправлением Rev268a Б-1 и его последствиями. `git diff eaee942acf3db9999306518261911a589a3dabcd ad48d840c6dcacc11b53ff838b6d97aac14be414 -- scripts/lib_fast_track.py` показывает новый отказ `is_ancestor(trusted, head, base) → judge-no-merge` после проверки `base ≤ head`. Замена только этой операции в одноразовой копии восстанавливает ложный FAST на защищённом H. В неизменённом кандидате тот же вход даёт `judge-no-merge`, а соседний настоящий no-ff merge даёт FAST. Дефект Б-1 закрыт на предъявленной топологии; ложный допуск в проверенной дельте не воспроизведён. Локальные копии и scratch только внутри своей копии, тяжёлые прогоны последовательно, nice 10, TMPDIR внутри клона, pinned shellcheck 0.11.0, PYTHONDONTWRITEBYTECODE=1.

## Проверка и мутации

B=`fixtures/workshop_project/fast_sudja_slitaya_268/red_fast_sudja_slitaya_268.sh` из чистого клона на OBJECT.
- `nice -n 10 bash $B --repo .` → rc0 `CELLS 92 FAILURES 0`; обе protected/safe ff+later ячейки rc2 `NOT_DETERMINED: refs.base:judge-no-merge`, lock-клетки отказывают без START, оба честных no-ff соседа rc0 FAST.
- `nice -n 10 bash $B --model` → rc0 `CELLS 92 FAILURES 0`; `--catalog` → rc0 `CELLS 92 STABS 13`; `--sintaksis` → rc0; `--stabs` → rc0 `ZHIVYH 0 LIVE []`, в том числе обе строки `accept-preexisting-head` имеют `CONTROL True NAMED_RED True HONEST_NEIGHBOR True`.
- Ожидания прямых клеток — литералы `cases.py:15-18`, до вызова субъекта `probe.py:evaluate`; реальный Git DAG — `worlds.py`, `merge --ff-only` и поздний `merge --no-ff`; `lock.py` проверяет эффект двери. Стаб привязан исполняемым LINKS, а удаление фактической двухстрочной проверки — `mutations.py`.
- Для OBJECT4 в чистую копию скопирован `git show eaee942acf3db9999306518261911a589a3dabcd:scripts/lib_fast_track.py`. `nice -n 10 bash $B --repo ../old-subject --case <case>` для каждого из `judge-ff-later-merge-protected`, `judge-ff-later-merge-safe`, `lock-ff-later-merge-protected`, `lock-ff-later-merge-safe` → rc1, `CELLS 2 FAILURES 2`. Все четыре direct-клетки имеют субъект rc0 `FAST`, четыре lock-клетки субъект rc0 `PUSCHEM`, `CHANNELS,RC,DENIAL_LEDGER`. На OBJECT все восемь зелёные; ошибка исторического субъекта предметная, не ошибка запуска.
- `nice -n 10 python3 -B tmp/mutations268.py` rc0 (каждый мутант в отдельном клоне; по две alpha/beta клетки): удаление guard → `judge-ff-later-merge-protected` rc1, оба RED, субъект rc0 FAST; инверсия аргументов → `judge-ff-later-merge-honest` rc1, оба RED, субъект rc2 judge-no-merge; замена отказа на `judge-base` → protected rc1, оба RED, субъект rc2 judge-base; удаление отказа/допуск → protected rc1, оба RED, субъект FAST. Честный сосед зелёный для удаления и другого отказа.
- Перестановка guard до проверки B≤H: `nice -n 10 bash $B --repo ../mut-moved` rc0 `CELLS 92 FAILURES 0`, хотя она меняет точную причину отказа. См. О-1 ниже.
- Свой соседний DAG (`python3 -B tmp/graph-mutant268.py` rc0): защищённая H попала в main ff, затем main получил дополнительный коммит B (H<B), далее PR от B слит no-ff в M. Предъявлен H. Кандидат: `rc 2 stdout '' stderr 'NOT_DETERMINED: refs.base:judge-base\n'`; переставленная проверка: `rc 2 stdout '' stderr 'NOT_DETERMINED: refs.base:judge-no-merge\n'`. Ни один из них не выдаёт FAST. Этот вход использует настоящий Git и поддерживаемые ff и no-ff, без подмены доверенного репозитория.

## Регресс

В чистом клоне команды `nice -n 10 bash fixtures/workshop_project/<семейство>/red_<семейство>.sh --repo .`:
- `fast_track_258`: rc1, `CELLS 246 FAILURES 3`, ровно `CELL norms RED NORMS_MISSING SUBJECT_RC 1`, `CELL route-five-steps RED NORM_MISSING SUBJECT_RC 1`, `CELL reviewer-real-test RED NORM_MISSING SUBJECT_RC 1`. Это три известные клетки, разрешённые frozen 268/2.
- `fast_done_reviewer_259`: rc0, `CELLS 665 FAILURES 0`.
- `fast_done_sync_264`: rc0, `CELLS 54 FAILURES 0`.
- `bash scripts/gen_ci_steps.sh --check` rc0; `bash scripts/verify_ci_parity.sh` rc0, расхождений 0; `bash scripts/check_ci_weights.sh` rc0, 185 ключей.

## Остатки

О-1, ловец architect: батарея не различает порядок двух предикатов при H<B, хотя Frontier требует `judge-base` при B≰H. Доказательство — полный зелёный мутант и собственный DAG выше. Это только слабость батареи, не наблюдённый дефект OBJECT; `config/judges-policy.json` устанавливает `testFinding=residual`, оценка честности — reviewer. Не блокирует accept.

## Карта классов

К-01: чисто — catalog rc0, 92 клетки / 13 стабов.
К-02: н/п — sourceCanon не объявлен в контракте.
К-03: чисто — 258 rc1 ровно три известные; 259/264 rc0.
К-04: чисто — scoped diff `scripts/lib_fast_track.py` и фикстур; авторы implementer и architect соответственно (`git log`).
К-05: чисто — команды и rc приведены в проверке.
К-06: н/п — сбоев среды в приведённых командах не наблюдалось.
К-07: чисто — реальная батарея `--repo .` rc0; honest no-ff FAST.
К-08: остаток — О-1 (перестановка порядка отказов).
К-09: остаток — О-1, H<B не различён батареей.
К-10: чисто — `probe.py:evaluate` сравнивает полный rc/stdout/stderr, снимки до/после; lock-путь проверен полным `--repo`.
К-11: чисто — `worlds.py` создаёт собственные Git-репозитории и origin/main; `--repo` вызывает кандидат.
К-12: чисто — `--model` rc0, ожидания литеральные, до субъекта.
К-13: н/п — новых секретов и каналов вывода предикат не вводит.
К-14: чисто — `--stabs` rc0, 26 CONTROL/NAMED_RED/HONEST_NEIGHBOR True.
К-15: чисто — `--catalog` rc0 CELLS 92 STABS 13; полный прогон rc0 CELLS 92 FAILURES 0.
К-16: чисто — удаление guard воспроизвело защищённый ложный FAST; OBJECT на нём отказывает.
К-17: н/п — контракт указывает архитектура н/п, проверяется Git-дверь без продуктовой модели.

## Границы

ОСТАТОК: К-16 НЗ-1 — не укусил: `--repo .` rc0, атака не подменяла доверенный R; компрометация Git/refs вне модели.
ОСТАТОК: К-16 НЗ-2 — не укусил: `--repo .` rc0, ambiguous alpha/beta дают rc2 judge-ambiguous.
ОСТАТОК: К-16 НЗ-3 — не укусил на исправленном примере: `--repo .` rc0, ff-later-merge-protected alpha/beta дают rc2 judge-no-merge; собственный H<B сосед — rc2 judge-base.
ОСТАТОК: К-16 НЗ-4 — не укусил: `--repo .` rc0, грамматика карточки и корректность продукта не менялись в scoped diff; ложный смысл интеграции за границей суда.
ОСТАТОК: К-03 НЗ-5 — не укусил: `fast_track_258 --repo .` rc1, `CELLS 246 FAILURES 3`, ровно три известные norm-ячейки, перечисленные выше.

`RED_113_FULL=1` не запускался по запрету задания; Rev268a С-1/С-2 и прежние классы вне дельты не пересуживались. Семь CI-ключей отдельно не запускались; зелёный CI на OBJECT указан в задании, своей мерой не утверждается. Полный baseline 258 на `1e2277ee3` отдельно не запускался; сверена точная известная тройка по frozen 268/2.
