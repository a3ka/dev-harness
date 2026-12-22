FAIL
OBJECT=7593c5d9582f17997e1364c43ef0b489e375f1f3
СУД: repo=dev-harness; предмет=264; фаза=реализация (замороженный 264/1); роль=reviewer; вызов=1; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; сессия=Rev264a; SHA=7593c5d9582f17997e1364c43ef0b489e375f1f3; предыдущий=-

КЛАСС=рисковый. Контракт: frozen/contracts/264/1 (884db9061). Копия: /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tfea58a043/m, ветка wip/264/reviewer на OBJECT. `pre_judge.sh setup --repo <копия> --object 7593c5d9… --subject 264 --role reviewer` → rc 0 (`OBJECT=…`, `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/264/reviewer`). sourceCanon не объявлен. Политика testFinding=residual. Push не делал. Предмет не правил: все мутации и пробы — в одноразовых клонах `tmp/{mut,base,fix}` внутри копии.

Находки (reslop): `.review/2026-12-22-264.md`, status: ready. **Один блок Б-1 (production)**, 4 остатка, 2 совета.

## К-01. Область правки, авторство, атомарность — соответствует

```
$ git diff --stat a81157d24 7593c5d95
 scripts/lib_fast_track.py | 129 ++++++++++++++++++++++++++++++++++++++++++----
 1 file changed, 118 insertions(+), 11 deletions(-)
$ git log --format='%H %P %an <%ae> | %s' a81157d24..7593c5d95
7593c5d95… a81157d24… implementer <implementer@dev-harness.local> | implementer 264 v1: sync_tail в scripts/lib_fast_track.py — …
```
Во frozen 264/1 записано `ЗОНА implementer: scripts/lib_fast_track.py`, и дифф ровно её и касается. Фикстуры, роли, CI, registry и контракты не тронуты, поэтому проверка под реализацию не подгонялась (п. 3). Коммит один и ссылается на предмет (п. 5). Норму дифф не меняет (п. 6). Новые строки отказа — только `Refusal(1, 'FAST_TRACK_REVIEW tail')` ×8 и `Refusal(2, 'NOT_DETERMINED: git')` ×5. Обе строки уже есть в базе (`git show a81157d24:scripts/lib_fast_track.py | grep -c` → 4), так что whitelist 259 не расширен.

Подгонки нет. `grep 'fast_done_sync_264|reference|FAST264|sync-main|evil|octopus' scripts/lib_fast_track.py` находит только docstring «нога sync-main» и чужую функцию `qualified_reference`. Литералов клеток, ветвлений по имени клетки и импорта reference.py в production нет. Переменную `FAST264_MUTATION` production не читает.

## К-02 — Б-1 (БЛОК, implementer): линейный шаг sync_tail не видит изменения gitlink

**Место на OBJECT:** `scripts/lib_fast_track.py:2010-2011`
```python
            paths = git_out(repo, 'diff', '--no-renames', '--name-only', '-z',
                            parents[0], current).split(b'\0')
```
В той же функции итоговая дельта O..H (`:1995`) и merged-путь 259 (`:2132`, `:2137`) передают `--ignore-submodules=none`. Проверка отдельного шага этот флаг не передаёт. Тогда Git убирает изменение gitlink из вывода, если в `.gitmodules` рабочего дерева указано `ignore = all` (это tracked-содержимое продукта) или в конфиге репозитория стоит `diff.ignoreSubmodules=all`. git_env снимает только глобальный и системный конфиг. Цепочка до допуска такая: `tail_failed=True` (итоговая дельта видит gitlink), обход идёт по шагам, линейный шаг даёт пустой список путей, merge совпадает с каноническим, `merged=True`, возврат без отказа.

**Нарушено:** И2 («Каждый одно-родительский шаг после O меняет только пути, разрешённые frozen 259/2 И4/И5 … определённый … кодовый линейный шаг — rc1 FAST_TRACK_REVIEW») и И4 («До всех фактов нет done-тега»). Не выполнена и строка приёмки «линейный продуктовый код до/после sync … rc1 FAST_TRACK_REVIEW без тега/записей». Это регресс: frozen 259/2 И4 на базе тот же мир отклонял.

**Воспроизведение 1 — внутренний шов на настоящем Git-DAG** (`tmp/j/probe_gitlink.py`). C0 содержит gitlink `sub`, затем O (проверенный p.txt), затем X1 (gitlink sub 111…→222…, линейный), затем H = `git merge --no-ff` от main Q=B:
```
mode plain   step diff X1^..X1: ['sub']  → sync_tail: Refusal rc=1 reason=FAST_TRACK_REVIEW tail
mode ignore  step diff X1^..X1: []       → sync_tail: ACCEPTED (returned None)   (.gitmodules ignore = all)
mode config  step diff X1^..X1: []       → sync_tail: ACCEPTED (returned None)   (diff.ignoreSubmodules=all)
во всех трёх: net diff --ignore-submodules=none O..H: ['m.txt', 'sub']; ls-tree O sub 1111…, H sub 2222…; refs unchanged: True
```

**Воспроизведение 2 — обе публичные CLI, наблюдатель 259/264.** В одноразовом клоне `tmp/mut` к семье добавлены две скретч-клетки. Предмет не правился. Мир взят от `code-before-merge`:
```diff
+        if case in ('gitlink-before-merge', 'gitlink-plain'):
+            modules = '[submodule "vendor"]\n\tpath = app/vendor\n\turl = ./vendor\n'
+            if case == 'gitlink-before-merge':
+                modules += '\tignore = all\n'
+            p.put(root, '.gitmodules', modules)
+            (root / 'app/vendor').mkdir(parents=True, exist_ok=True)
+            g(root, 'update-index', '--add', '--cacheinfo', '160000,' + '1' * 40 + ',app/vendor')
         common = p.commit(root, 'common base')
 …
+        if case in ('gitlink-before-merge', 'gitlink-plain'):
+            g(root, 'update-index', '--cacheinfo', '160000,' + '2' * 40 + ',app/vendor')
+            g(root, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'commit', '-qm', 'unreviewed gitlink bump before sync')
+            first = g(root, 'rev-parse', 'HEAD')
 (catalog: 'gitlink-before-merge': (1, 'FAST_TRACK_REVIEW'), 'gitlink-plain': (1, 'FAST_TRACK_REVIEW'))
```
```
--repo <OBJECT>    --case lib/gitlink-before-merge   → CELL … RED RC,REASON,TAG_BEFORE_DENIAL,OBJECT_DB_CHANGED SUBJECT_RC 0 / stdout "v1"   rc=1
--repo <OBJECT>    --case shell/gitlink-before-merge → CELL … RED RC,REASON,TAG_BEFORE_DENIAL,OBJECT_DB_CHANGED SUBJECT_RC 0 / stdout "v1"   rc=1
--repo <a81157d24> --case lib/gitlink-before-merge   → CELL … GREEN SUBJECT_RC 1   rc=0
--repo <a81157d24> --case shell/gitlink-before-merge → CELL … GREEN SUBJECT_RC 1   rc=0
--repo <OBJECT>    --case lib|shell/gitlink-plain    → SUBJECT_RC 2 «NOT_DETERMINED: "app/vendor"» (scope 258 видит gitlink без ignore; моё ожидание rc1 в скретч-каталоге неточно — это контроль, а не находка)
```
OBJECT ставит done-тег и выдаёт `v1` на непроверенное изменение продуктового gitlink после accept. База в том же мире отказывает с rc1.

**Минимальная форма исправления**, проверена в клоне `tmp/fix` (OBJECT + одна строка): `git_out(repo, 'diff', '--no-renames', '--ignore-submodules=none', '--name-only', '-z', parents[0], current)`.
```
--repo tmp/fix --case lib/gitlink-before-merge   → GREEN SUBJECT_RC 1   rc=0
--repo tmp/fix --case shell/gitlink-before-merge → GREEN SUBJECT_RC 1   rc=0
--repo tmp/fix (вся семья 54 + 4 скретч)          → CELLS 58 FAILURES 2 (только lib/shell gitlink-plain: rc2 из scope, см. выше)
```

**Класс:** доказанный дефект production на достижимом состоянии. Вход — настоящий Git-DAG и tracked `.gitmodules`, то есть то, что контракт в разделе «Конформность» прямо допускает. Ни одна строка НЕ ЗАЩИЩАЕТ его не покрывает: от «скомпрометированного Git/GitHub/PATH/same-uid» здесь ничего нет, Git отрабатывает штатно по tracked-атрибуту. Это не остаток теста, поэтому БЛОК. То, что в семье нет такой клетки, вынесено отдельно как О-1 для architect.

## К-03. Реализация против §Предмет и И1–И4 (прочее) — соответствует

- И2. Обход идёт по first-parent от H к O, `current = first` (`:2002-2037`). Линейный шаг проверяется через `allowed_path` между соседними коммитами. Merge: `len(parents) != 2` → rc1. Q берётся как `second in rev-list base`, где base — это `fresh['base']['sha']` authoritative PR (`:2283-2309`, вызов `reviewer_accept(repo, base, …)`). Поздний M в Q-проверке не участвует. Если O не на цепочке, обход доходит до корня без родителей и даёт rc1. Неизвестный O → `cat-file -e` → rc2 (клетка missing-object).
- И3. Используется `git merge-tree --write-tree P Q` в `tempfile.TemporaryDirectory` с `git init --bare`. Объекты продукта читаются через `objects/info/alternates`, окружение — git_env (GLOBAL/SYSTEM=/dev/null). У bare-репозитория нет HEAD-атрибутов, а у scratch-копии нет конфига драйверов. rc 0 → tree, rc 1 → None → rc1, любой другой rc → rc2. Tree сверяется с `rev-parse C^{tree}` по полному OID. Сырой stdout и stderr наружу не выходят (capture_output, читается только первая строка). Автор merge сравнивается с REVIEW_ROLE по `%an` — тот же способ, что у `reviewer_commits` 259.
- И1. Если в линейном хвосте одни verdict-пути, сохраняется прежняя семантика 259: ранний `return` при `not tail_failed and not merges`. Если merge есть, replay обязателен, даже когда итоговая дельта выглядит как verdict-only (evil-main-drop: на базе RED, на OBJECT GREEN). `done_contract.sh` не тронут (дифф из одного файла).
- И4. До фактов тега нет. Побочных записей нет: клетки проверяют refs, object DB и tag; Adv264 сделал снимки до и после. Ровно одной альтернативой заменена итоговая проверка O..H; post-merge fallback (`merged_accept`) не тронут.

## К-04. Сырой вывод — своя мера (`nice -n 10`, TMPDIR=<копия>/tmp/j/tN, по одной, pinned shellcheck 0.11.0, PYTHONDONTWRITEBYTECODE=1)

На OBJECT (`tmp/j/battery-object.log`):
```
B264 --repo .     rc=0  CELLS 54 FAILURES 0
B264 --model      rc=0  CELLS 54 FAILURES 0
B264 --catalog    rc=0  CELLS 54 STABS 36
B264 --sintaksis  rc=0
B264 --stabs      rc=0  ZHIVYH 0   (36 строк STAB, все «CONTROL True NAMED_RED True HONEST_NEIGHBOR True»)
red_fast_done_reviewer_259.sh --repo .  rc=0  CELLS 665 FAILURES 0
red_fast_track_258.sh --repo .          rc=1  CELLS 246 FAILURES 3: norms (NORMS_MISSING), route-five-steps (NORM_MISSING), reviewer-real-test (NORM_MISSING)
```
На чистом клоне базы a81157d24 (`tmp/base`, `tmp/j/battery-base.log`):
```
red_fast_track_258.sh --repo .                       rc=1  CELLS 246 FAILURES 3: norms, route-five-steps, reviewer-real-test (те же три)
B264 --repo . --before-implementation                rc=0  CELLS 54 FAILURES 20  BEFORE_EXACT True UNEXPECTED [] MISSING []
```
Счёт перепроверен другой командой (grep по сырым файлам, не по итоговой строке): 264 `--repo .` GREEN=54 RED=0; `--stabs` STAB=36, ALLTRUE=36; 259 CELL=665 GREEN=665 RED=0; 258 CELL=246 RED=3 на OBJECT и на базе. Красное предъявлено (п. 4): на базе 20 клеток BEFORE_RED красны, на OBJECT зелёные. В 258 три красные клетки совпадают на базе и на OBJECT, значит, это не регресс 264 (О-4).

## К-05. Остатки и советы

- О-1 (architect, residual): в семье нет gitlink-клетки при `ignore=all`, поэтому Б-1 прошёл 54/54. Скретч-форма приведена в К-02.
- О-2 (architect; совпадает с Adv264 К-08): предикат автора merge клетками не отделён, тот же мир ловит `reviewer_commits`.
- О-3 (вне 264; frozen 258 `scope()` `:1125`): та же слепота к gitlink при `ignore=all` в B..H, проверки protectedPaths и gitlink-rc2 молчат. Поведение было в 258 до 264, нужен отдельный предмет.
- О-4 (orchestrator, вне 264): три красные клетки 258. Проза 259 v2 в roles/reviewer.md и roles/orchestrator.md не перенесена.
- С-1: если tempfile не может создать каталог, наружу уходит rc2 с меткой `NOT_DETERMINED: input`, а не `git`. Ловить OSError внутри `canonical_merge_tree`.
- С-2: если O не на first-parent цепочке, обход идёт до корня истории. Дешевле отказать по `rev-list --first-parent H` до обхода.

Остаток adversary К-08 (мутант `if False:` на авторе merge прошёл 54 клетки) я сверил с кодом: `reviewer_commits` делает `diff-tree -m` по каждому родителю, и в reviewer-merge он даёт отказ `identity`. Значит, это нехватка изоляции клетки, а не дефект production. Классифицирую как ОСТАТОК architect, не FAIL.

## Строки норм

ОСТАТОК: НЗ-2 «семантическая несовместимость чисто сливаемых изменений … предмет-сверка reviewer на H» — не укусил: дифф не меняет продуктовый integration/test-путь (`required_test` и CI-проверки не тронуты).
ОСТАТОК: НЗ-4 «промежуточный откат на старой verdict-only ноге; ловец аудит reviewer» — не укусил: ветка `not tail_failed and not merges → return` сохраняет итоговую семантику 259 буквально (клетка verdict-only зелёная). Б-1 — другой путь: шаговая проверка при наличии merge.
ОСТАТОК: НЗ-1 (скомпрометированный Git/same-uid, ловец reviewer/владелец) — не укусил. Б-1 не опирается на компрометацию: Git штатно исполняет tracked `.gitmodules`.
СВЕРКА-СТАНДАРТОВ: н/п. В AGENTS.md нет `ARCHITECTURE.md|CODING-STANDARDS` (grep пуст), docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md отсутствуют. В пределах дерева есть расхождение с внутренним соглашением файла: все прочие git diff хвоста 259 передают `--ignore-submodules=none` (`:1995`, `:2132`, `:2137`), а `:2010` — нет. Это и есть Б-1.
СВЕРКА-АРХИТЕКТУРЫ: н/п. В контракте «АРХИТЕКТУРА: н/п — станционная Git-дверь». `tooling/checks/cli.js` в дереве нет, bindings.json и модель не тронуты. Новые писатели не появились: replay пишет только в одноразовую scratch-.git. Долг не расширен.
ПРОВОДКА (038): guard=scripts/lib_fast_track.py — барьер именно этого предмета (`reviewer_accept → sync_tail`). ПРОВОДКА-ЭНФОРСМЕНТ обоснована: механическая дверь, норма ролей не меняется. CI-шаг — не предмет этого суда.
Мобильный экран: н/п. FAST-TRACK R-1012/R-1018: н/п (класс рисковый, не быстрый маршрут). Предмет-сверка 996: sourceCanon не объявлен.

Паразитная сложность (050):
- `canonical_merge_tree`. (1) Обязательна по И3: настоящий merge-tree в одноразовой собственной .git. (2) Состояние — временный каталог; он виден только внутри функции и удаляется контекстом. (3) Затрагивает 1 файл. (4) Интерфейс — (repo, P, Q) → tree | None | Refusal; работа за ним — init, alternates, merge-tree. (5) Потребители — все клетки sync/evil. ESSENTIAL.
- `sync_tail`. (1) Обязательна по И2/И1: шаговая first-parent нога и обязательный replay. (2) Состояния нет. (3) Затрагивает 1 файл. В нём по-прежнему два места с грамматикой «итоговая дельта + allowed_path», и Б-1 появился именно из-за их рассинхронизации флага. Более простую форму не требую: она прошла бы те же строки, но расхождение решается одной строкой. (5) Потребитель — `reviewer_accept`. ESSENTIAL.
- `import tempfile`. ESSENTIAL (И3).

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev264a` → rc 0, полный вывод перед коммитом:
```text
reviewer	anthropic/claude-opus-5-5	allowed	Rev264a	7593c5d9582f17997e1364c43ef0b489e375f1f3
reviewer	anthropic/claude-opus-5-5	allowed	Rev264a	7593c5d9582f17997e1364c43ef0b489e375f1f3
```
С назначенной модели не уходил.

## NOT_RUN

Не запускал: `check_sdacha.sh --run`, check_spec_ready, check_provodka (full/grammar), check_threat_model, context.py — контракт frozen и в диффе не меняется. CI-шаг 264 — не предмет. Живой GitHub-PR тоже не проверял.

## Вывод

FAIL по одному блоку Б-1. OBJECT 7593c5d95 допускает непроверенное изменение продуктового gitlink в линейном шаге O..H перед sync-merge, если в tracked `.gitmodules` стоит `ignore = all`: обе CLI выдают rc0 `v1` и done-тег. База в том же мире отказывает с rc1. Это нарушает И2/И4 frozen 264/1 и регрессирует frozen 259/2 И4. Исправление — одна строка (`--ignore-submodules=none` в diff линейного шага), его проверка в клоне: семья 54/54 плюс gitlink-клетки зелёные. Остальное соответствует: область, батарея 54/0, стабы ZHIVYH 0 (36/36), 259 665/0, 258 — три предсуществующие красные клетки, совпадающие с базой. Повторный суд после исправления идёт по 246: адресная дельта плюс воспроизведение К-02.
