accept
OBJECT=6d91c9e4fe3af8135943a28f1de0481c33b74676
СУД: repo=dev-harness; предмет=264; фаза=реализация (замороженный 264/1); роль=adversary; вызов=2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv264b; SHA=6d91c9e4fe3af8135943a28f1de0481c33b74676; предыдущий=verdicts/adversary/contracts-264-impl-v1.md

Суд ограничен исправлением доказанного Б-1 Rev264a (§246) и тем же классом конфигурационной невидимости gitlink. sourceCanon не объявлен. Класс рисковый; judges.policy.testFinding=residual. Предмет и батарея не менялись. В начале исходный detached HEAD был c021522007fdca30c3f5b7563fec1821f4ecce3d и setup отказал rc1 JUDGE_OBJECT_MISMATCH; ветка wip/264/adversary уже указывала на OBJECT. После `git switch wip/264/adversary` `bash scripts/pre_judge.sh setup --repo "$PWD" --object 6d91c9e4fe3af8135943a28f1de0481c33b74676 --subject 264 --role adversary` → rc0, OBJECT совпал, JUDGE_SCRATCH=<копия>/tmp/j, JUDGE_BRANCH=wip/264/adversary.

## К-01. Б-1 закрыт на обеих CLI

`env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 nice -n 10 python3 -B tmp/j/reproduce264.py` → rc0. Использован настоящий `worlds.world` клетки `code-before-merge` с transport и независимым наблюдателем 259: в C0 добавлены tracked .gitmodules и gitlink `sub`; после O и reviewer V единственным продуктовым изменением X1 обновлён gitlink; далее canonical `merge --no-ff` main Q=B. Варианты: `.gitmodules ignore=all` и вместо него локальный `diff.ignoreSubmodules=all`. Для каждого из вариантов сделаны отдельные миры и запуски lib и shell, а также честный сосед sync-main без обновления gitlink. Старый код получен из `git show 7593c5d9582f17997e1364c43ef0b489e375f1f3:scripts/lib_fast_track.py` в отдельную scratch-установку; другие скрипты взяты из OBJECT.

```text
                         invalid lib          invalid shell        honest lib/shell
.gitmodules, OBJECT      rc1 FAST_TRACK_REVIEW tail  rc1 done: FAST_TRACK_REVIEW tail  rc0 v1 / rc0 v1
.gitmodules, old         rc0 v1                rc0 v1               rc0 v1 / rc0 v1
config, OBJECT           rc1 FAST_TRACK_REVIEW tail  rc1 done: FAST_TRACK_REVIEW tail  rc0 v1 / rc0 v1
config, old              rc0 v1                rc0 v1               rc0 v1 / rc0 v1
```

Все 16 проверок наблюдателя `observer=True`, снимки object DB `objects_same=True` (для rc0 исключён единственный созданный tag object); для отказа наблюдатель проверял отсутствие тега и неизменность refs, index/config/worktree. Для успеха наблюдатель подтвердил единственный аннотированный тег на H. Старый код воспроизводимо допускает запрещённый шаг, исправленный отказывает и сохраняет честный сосед. Скретч-скрипт создаёт мир через monkeypatch `prior.commit`: на `common base` выполняет `git add -A; git update-index --add --cacheinfo 160000 <HEAD> sub; git commit`; на `unreviewed before sync` удаляет обычный `app/unreviewed.txt`, выполняет `git add -A; git update-index --add --cacheinfo 160000 <HEAD> sub; git commit`; вызывает `observer.evaluate_world` и `object_snapshot` из `fixtures/workshop_project/fast_done_sync_264/probe.py`. Конфигурация и проверки указаны выше; идентичные SHA не используются как оракул.

## К-02. Класс и границы

`git diff --stat 7593c5d9582f17997e1364c43ef0b489e375f1f3 6d91c9e4fe3af8135943a28f1de0481c33b74676` → rc0, `scripts/lib_fast_track.py | 4 ++--`, один файл, 2 вставки и 2 удаления; это вся frozen implementer-зона. Единственная семантическая поправка — `--ignore-submodules=none` в diff линейного шага. Коммит OBJECT — implementer, не автор суда.

По `scripts/lib_fast_track.py:1995,2010` оба name-only diff sync_tail передают `--ignore-submodules=none`, `--no-renames`, `-z`; пути проверяются `allowed_path`, типы заметок — `ls-tree`, а не status. Для merge полное дерево сравнивается по OID с canonical merge-tree во временной bare .git, без diff/status. Вспомогательные git-вызовы запускаются через `git_env` (:241): удаляются все GIT_*, системный и глобальный конфиг отключены; субмодульные `status.submoduleSummary` и форматирующий `core.quotePath` на эти NUL name-only/tree сравнения не влияют. Post-merge diff :2132/:2137 также явно устанавливают ignore-submodules=none. Анализом не установлена ослабленная проверка в новой ноге; это не утверждение о скомпрометированном Git или обо всех возможных конфигурациях вне обозначенного класса.

Вне новой ноги `scope()` :1125/:1136 и `reviewer_commits` :1884 не принуждают ignore-submodules=none; локальная конфигурация и tracked ignore=all могут скрыть gitlink. `required_test` :1511 тоже не принуждает флаг, но дополнительно требует regular blob теста на H. Это унаследованные 258/259 поверхности, дельта их не меняет; по заданию и frozen зоне 264 они не объявлены новым блоком.

## К-03. Остатки прежних судов

- О-1, architect: `--catalog` rc0 (`CELLS 54 STABS 36`) не содержит gitlink/ignore=all клетки; найденный выше контроль старого кода демонстрирует риск регрессии. Production-код сейчас отказывает, поэтому это остаток проверки, не FAIL при testFinding=residual.
- О-2, architect: по закоммиченному Adv264a `git show d63431871:verdicts/adversary/contracts-264-impl-v1.md`, выключение только предиката автора merge давало `--repo tmp/mut` rc0 `CELLS 54 FAILURES 0`; Rev264a указал ловец `reviewer_commits`. Обе поверхности не менялись в единственной двухстрочной дельте; недостаток изоляции остаётся остатком, не доказательством отказа честного production.
- О-3, владелец/architect вне 264: слепота scope 258 к gitlink при ignore=all сохранена; см. К-02. О-4: три старые красные клетки 258 подтверждены историческим измерением Rev264a на базе a81157d24 и предыдущем OBJECT и текущим прогоном К-04.
- С-1, совет вне исправляемого класса: при OSError создания tempfile верхний обработчик :2420 выводит `NOT_DETERMINED: input`, а не `git`; воспроизводимый публичный путь именно этого сбоя в данном повторе не установлен. С-2: обход до корня при O вне first-parent — совет о стоимости, дельта его не меняет.
- НЗ-клеток с ловцом adversary в frozen 264/1 не заявлено. Остальные границы НЕ ЗАЩИЩАЕТ принадлежат reviewer/владельцу, CI либо orchestrator; компрометированный Git и семантическая совместимость изменений не проверялись.

## К-04. Регрессии

Прогоны из корня с `PYTHONDONTWRITEBYTECODE=1`, `nice -n 10`, отдельными `TMPDIR=$PWD/tmp/j/<имя>`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`:

```text
bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --repo .     -> rc0 CELLS 54 FAILURES 0
bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --model      -> rc0 CELLS 54 FAILURES 0
bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --catalog    -> rc0 CELLS 54 STABS 36
bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --sintaksis  -> rc0
bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --stabs      -> rc0 ZHIVYH 0
bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --repo . -> rc0 CELLS 665 FAILURES 0
bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --repo . -> rc1 CELLS 246 FAILURES 3
  CELL norms RED NORMS_MISSING; CELL route-five-steps RED NORM_MISSING; CELL reviewer-real-test RED NORM_MISSING
```

Все 36 строк stabs: CONTROL True, NAMED_RED True, HONEST_NEIGHBOR True. Нулевая выборка отсутствует. Три клетки 258 совпадают с измерением Rev264a на базе a81157d24 (закоммиченный `baa1a5691:verdicts/review/contracts-264-impl-v1.md`, К-04); предсуществующее вне дельты 264, не новый регресс.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv264b` → rc0, полный вывод перед коммитом:
```text
adversary	openai-codex/gpt-6.1-terra	allowed	Adv264b	6d91c9e4fe3af8135943a28f1de0481c33b74676
adversary	openai-codex/gpt-6.1-terra	allowed	Adv264b	6d91c9e4fe3af8135943a28f1de0481c33b74676
```
Модель не менялась. Б-1 закрыт, нового доказанного блока в исследованном классе нет; остатки направлены по владельцам выше.
