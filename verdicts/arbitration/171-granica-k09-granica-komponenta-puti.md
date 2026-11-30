РЕШЕНИЕ: исправить способом клетка — К-09, граница компонента пути; арбитраж не разрешает дополнительный вызов критика.
OBJECT=8d0597fbe89e9ec9a03e649341391bc178aec4c4
СУД: repo=dev-harness; предмет=171; роль=arbiter; модель-план=openai-codex/gpt-6-astra; сессия=Arb171; предыдущий=Crit171c FAIL блок 1; исключение на новый critic-вызов=не предъявлено

# 171: конечная граница К-09

## Источники и позиции

Прочитаны контракт `contracts/171-odin-klass-povtor-klassa-nahodki.md`, reference.py/probe.py/build.py/SDACHA.md батареи, AGENTS.md, roles/arbiter.md, roles/critic.md §Быстрый-процесс/§Остановка; первичные вердикты `/tmp/dev-harness-verify/s2-crit171-v1-escalate.md`, `/tmp/dev-harness-verify/s2-crit171-v1-fail.md`, `/tmp/dev-harness-verify/s2-crit171-v1-fail-3.md`. Образцы формы и границы: `verdicts/arbitration/contracts-143-v2-kritik-budget.md`, `verdicts/arbitration/tcb-granica-put-029.md`. Решение опирается на действующие нормы, не на исторические назначения моделей в образцах.

Автор OBJECT и его коммиттер — `architect <architect@dev-harness.local>`. Позиция автора, зафиксированная в SDACHA §Дельта: ограничение уже переведено на стандартный `Path.is_relative_to`; выключение ограничения ловится на обычном и профильном пути; сужать обязательство нельзя. Критик признаёт первоначальный дефект модели исправленным, но показывает неполноту закрытия той же границы. Отдельного несогласия автора с Crit171c в переданных материалах нет; согласие не предполагается и для созыва по правилу 15 не требуется.

Назначение модели раскрыто из `config/agent_models.json`: arbiter → plan → @gpt-astra → openai-codex/gpt-6-astra, autoFallback=@fable. Модель-факт и отсутствие несовместимого совмещения с consultant сверяет и дописывает оркестратор по трейсу до материализации. Конфиг не выдаётся за замер фактической модели.

## (а) Кто прав и что нарушено

**По открытому блоку прав критик. Это не остаточный риск вне границы угроз.** Доказана ложная достаточность приёмки в области обязательства строки 28 и инвариантов 2–3 (строки 35–36), с честным контролем по строке 49. На OBJECT сама `is_relative_to` правильно отклоняет соседний каталог. Поэтому нельзя описывать находку как уже существующее ложное снятие отказа честной моделью или как production-дефект: production ещё не предъявлен.

Две опоры §Порог установлены независимо:

1. **Источник входа:** обычные создание файла, `git add`, `git commit` автором arbiter; два действительных committed FAIL разных subjectId одного scope. `verdicts/arbitration-fake/klass.md` — достижимый соседний каталог, не специально запрещённое значение и не подмена Git/PATH/state/авторства.
2. **Источник ошибочного механизма:** замена добавленной дельтой операции `Path(path).is_relative_to(Path(verdict_dir) / 'arbitration')` на `str(path).startswith(str(Path(verdict_dir) / 'arbitration'))`. Меняется существующая проверка принадлежности, а не вставляется ветка, отвергающая придуманное значение.

Собственный replay: честный helper сохраняет отказ rc 1 с точным `ОТКАЗ: ODIN_KLASS К-06`, мутант снимает его rc 0 с пустыми потоками. Все объявленные 31 клетка мутанта зелёные. Это основание блока о недостаточности критерия, а не требование ловить все мыслимые программы. К-09 — класс причины суда; К-06 внутри миров — класс двух учтённых FAIL, смешивать их нельзя.

Автор прав в выборе компонентной проверки и в сохранении обязательства. Неправ вывод, что одно выключение проверки пути достаточно для закрытия: он не различает компонент и строковый префикс. Объявить именно этот достижимый обход остатком значило бы сузить уже данное обещание; **К ВЛАДЕЛЬЦУ**, а не полномочие арбитра. Рекомендация — обязательство сохранить и исправить минимально по R-0310.

## (б) Один конечный пакет исправления

**Исправить способом клетка.** Не менять контракт, не строить новый механизм безопасности путей. Architect дополняет батарею и SDACHA в своей зоне; конкретные привязки стабов определяет по коду build.py, не прозой контракта (Н-39).

Закрывающее свойство: только committed-запись под компонентом `<профильный verdict_dir>/arbitration/` снимает повтор. Одноимённый префикс вне этого компонента не снимает его; действительная запись внутри, в том числе во вложенном каталоге, снимает. Проверяются rc, полные stdout/stderr и неизменность HEAD/ledger на двух действительных FAIL. Недоступность/краш не засчитываются поимкой.

Конечные различия для этого пакета:

- **Соседний каталог с префиксом** `arbitration-fake/klass.md` и **соседний файл с префиксом** `arbitration.md`: обе формы реально сохранены Git; честный субъект отказывает, показанная мутация ошибочно разрешает. Это одна причина «префикс вместо компонента», не два новых блока. Сохранить различимость как для `verdicts`, так и для уже поддерживаемого профильного `.harness/court`.
- **Честная пара:** прежние receipt/project-receipt и запись `arbitration/sub/klass.md`. Вложенность нужна, чтобы закрытие не подменило принадлежность проверкой только непосредственного родителя или одного имени файла. Реализацию `is_relative_to` менять не требуется.
- **`..` и абсолютный аргумент записи/`git add`:** в замере оба способа приводят к обычному repo-relative Git-пути. Выход через `arbitration/../arbitration-fake/klass.md` становится тем же sibling; вход через `arbitration-fake/../arbitration/klass.md` — честным arbitration. Отдельная декартова батарея этих написаний не требуется: различаемая операция получает уже каноническое имя из Git. Это не утверждение о допустимости любого произвольного `workflowPaths.verdicts`: поле профиля в этих замерах оставлено штатным, граница нормализации произвольных профилей здесь не пересуждается.
- **Обычные симлинки файла и каталога:** воспроизводимы Git, но дополнительного обхода не дают. `git show COMMIT:path` читает blob ссылки, не её цель; `diff-tree` не обходит каталог по ссылке. В обоих профилях reference и мутант сохранили точный отказ. Не требовать файлового realpath-сканера или нового запрета симлинков. Сохранить чтение committed Git-объектов, не подменять его чтением рабочего дерева/разыменованием ссылок. Самостоятельная новая symlink-батарея для закрытия показанной префиксной мутации не нужна.

Критерий исполнения: честные пары зелёные; адресная мутация префикса поймана предметным несовпадением результата; прежнее выключение проверки продолжает ловиться; зависимые прежние клетки не регрессируют. Счёт клеток/стабов/привязок пересчитать из кода и обновить SDACHA, не зафиксировать произвольное число в контракте. Это конечный пакет, не новый полный аудит таблицы классов, JSON, авторства, ledger или табло.

## Остаток и ловцы

ОСТАТОК: 171 — подмена доверенных Git/PATH/state/авторства одним uid; К-09; reviewer

Готовая строка для «НЕ ЗАЩИЩАЕТ» (смысл уже имеется в контракте, новая строка не обязательна): «От подмены доверенных Git/PATH/state/авторства одним uid; ловец reviewer и штатная изоляция». Подмена самого Git, искусственно изготовленные неконформные деревья вместо обычного Git-пути и захват среды вызова не становятся новым обязательством этого исправления.

ОСТАТОК: 171 — семантическая неполнота конечной батареи для иных, не предъявленных замен программы; К-09; reviewer, CI

Готовая строка: «Конечная батарея не доказывает эквивалентность произвольной реализации на всех входах; ловцы reviewer по реальной дельте и CI по закреплённым регрессам». Это ограничение доказательства, не разрешение пропускать предъявленный контрпример и не исключение путей из обязательства. CI ловит именно закреплённые регрессы, не обещает находить неизвестные мутации. Предмет обычного риска; новый adversary-вызов этим решением не вводится.

## Бюджет и дальнейший маршрут

Инженерный предел проверки исполнения — **один узкий вызов критика** только на приведённое свойство, дельту батареи/SDACHA и зависимый регресс. **Это предел scope, а не санкция запуска.** Два содержательных вызова завершились FAIL; базовый бюджет исчерпан. Кроме них первичный Crit171 оставил ESCALATE среды. §Счёт учитывает новые платные сессии после обрыва; переименование повторного полного суда в «1/2» само по себе не списывает первый запуск. Оркестратор обязан сверить трассу/учёт, но при любом из этих вариантов свободного базового вызова нет. Никакого обнуления счёта этим арбитражем нет.

**К ВЛАДЕЛЬЦУ — только ресурс следующей подписи:** разрешить ровно один узкий critic-вызов после исполнения настоящего решения? Рекомендованный ответ — да, только на исполнение К-09 и зависимый регресс, с сохранением accept и всех машинных дверей. В предоставленных материалах такой санкции нет. Пока владельца нет, architect может подготовить исправление и доказательства; новый суд, freeze и принятие риска не разрешены. Ни арбитраж, ни зелёная локальная батарея не заменяют accept. Новый FAIL после законно разрешённой узкой проверки — владельцу, не автоматический следующий круг.

## Собственные замеры

Рабочая копия (pwd): `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/tede131416/m`.
Ветка: `wip/171/arbiter`. Fetch выполнен с `ssh://git@github.com/a3ka/dev-harness.git`; после `git switch -C wip/171/arbiter FETCH_HEAD` HEAD ровно OBJECT. Delivery WORKTREE не изменялся. Все writable миры — внутри этой копии, очищены TemporaryDirectory; исходные контракт/фикстуры не правились.

### 1. Точный replay критика

```sh
env PYTHONDONTWRITEBYTECODE=1 TMPDIR=/tmp/dev-harness-verify python3 -c 'from pathlib import Path; exec(Path("/tmp/dev-harness-verify/s2-crit171-v1-fail-3.md").read_text().split("```python\n")[1].split("```")[0])'
```

rc=0, сырой вывод (слово PASS печатает исходный скрипт критика):

```text
off-path-receipt PASS expected rc/streams/head/ledger
receipt PASS expected rc/streams/head/ledger
project-off-path-receipt PASS expected rc/streams/head/ledger
project-receipt PASS expected rc/streams/head/ledger
sibling reference rc= 1 stdout= '' stderr= 'ОТКАЗ: ODIN_KLASS К-06\n'
sibling mutant rc= 0 stdout= '' stderr= ''
```

Затем, отдельно и последовательно:

```sh
env PYTHONDONTWRITEBYTECODE=1 TMPDIR=/tmp/dev-harness-verify python3 -c 'from pathlib import Path; exec(Path("/tmp/dev-harness-verify/s2-crit171-v1-fail-3.md").read_text().split("```python\n")[2].split("```")[0])'
```

rc=0, сырой вывод:

```text
KLETKI=31 ZELENYE=31 KRASNYE=0
```

### 2. Соседние представления и профильная пара

Команда исполнена один раз, rc=0:

```sh
env PYTHONDONTWRITEBYTECODE=1 TMPDIR=/tmp/dev-harness-verify python3 -c 'from pathlib import Path; exec(Path("verdicts/arbitration/171-granica-k09-granica-komponenta-puti.md").read_text().split("```python\n")[1].split("```")[0])'
```

Полный измерительный блок ниже — запись эксперимента, не добавленный тест/оракул поставки. В results: имя субъекта, rc, stdout, stderr, неизменность HEAD/ledger.

```python
import sys, tempfile, shutil, json, hashlib
from pathlib import Path
root = Path.cwd()
sys.path.insert(0, str(root / 'fixtures/workshop_project/klass_nahodki_171'))
import build, probe
with tempfile.TemporaryDirectory(prefix='arb171-path-', dir=root) as td:
    t = Path(td)
    src = t / 'reference'
    build.reference(src)
    mutant = t / 'mutant'
    shutil.copytree(src, mutant)
    f = mutant / 'scripts/lib_klass_nahodki.py'
    f.write_text(build.replace(f.read_text(), "Path(path).is_relative_to(Path(verdict_dir) / 'arbitration')", "str(path).startswith(str(Path(verdict_dir) / 'arbitration'))"))
    for index, verdict_dir in enumerate(('verdicts', '.harness/court')):
        for kind in ('sibling-dir', 'prefix-file', 'dotdot-out', 'absolute-out', 'nested-in', 'dotdot-in', 'absolute-in', 'symlink-file', 'symlink-dir'):
            d = t / (str(index) + '-' + kind)
            d.mkdir()
            repo, state = probe.world(d, verdict_dir)
            ids = [probe.verdict(repo, state, '361', 1), probe.verdict(repo, state, '362', 1)]
            record = {'scope': hashlib.sha256(str(state.resolve()).encode()).hexdigest(), 'repoId': 'world171', 'class': 'К-06', 'verdicts': ids}
            text = 'РЕШЕНИЕ\nОДИН-КЛАСС: ' + json.dumps(record, ensure_ascii=False) + '\n'
            v = repo / verdict_dir
            (v / 'arbitration').mkdir()
            (v / 'arbitration-fake').mkdir()
            paths = {
                'sibling-dir': v / 'arbitration-fake/klass.md',
                'prefix-file': v / 'arbitration.md',
                'dotdot-out': v / 'arbitration/../arbitration-fake/klass.md',
                'absolute-out': (v / 'arbitration-fake/klass.md').absolute(),
                'nested-in': v / 'arbitration/sub/klass.md',
                'dotdot-in': v / 'arbitration-fake/../arbitration/klass.md',
                'absolute-in': (v / 'arbitration/klass.md').absolute(),
            }
            if kind in paths:
                path = paths[kind]
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_text(text)
                probe.git(repo, 'add', str(path))
            else:
                target = v / 'critic/receipt.md'
                target.write_text(text)
                if kind == 'symlink-file':
                    (v / 'arbitration/klass.md').symlink_to('../critic/receipt.md')
                else:
                    (v / 'arbitration/link').symlink_to('../critic', target_is_directory=True)
                probe.git(repo, 'add', verdict_dir)
            probe.git(repo, 'commit', '-q', '-m', kind, author='arbiter')
            names = probe.git(repo, 'diff-tree', '--root', '--no-commit-id', '--name-only', '-r', 'HEAD', '--', verdict_dir).splitlines()
            head = probe.git(repo, 'rev-parse', 'HEAD')
            ledger = (state / 'uchet.jsonl').read_bytes()
            observations = []
            for source in (src, mutant):
                p = probe.run(['python3', source / 'scripts/lib_klass_nahodki.py', '--repo', repo, '--sostojanie', state, '--role', 'critic'], env={'HARNESS_PROJECT_LAYER_ROOT': str(repo)})
                unchanged = head == probe.git(repo, 'rev-parse', 'HEAD') and ledger == (state / 'uchet.jsonl').read_bytes()
                observations.append((source.name, p.returncode, p.stdout, p.stderr, unchanged))
            print(verdict_dir, kind, 'git-paths=', repr(names), 'results=', repr(observations), flush=True)
```

Сырой вывод:

```text
verdicts sibling-dir git-paths= ['verdicts/arbitration-fake/klass.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 0, '', '', True)]
verdicts prefix-file git-paths= ['verdicts/arbitration.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 0, '', '', True)]
verdicts dotdot-out git-paths= ['verdicts/arbitration-fake/klass.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 0, '', '', True)]
verdicts absolute-out git-paths= ['verdicts/arbitration-fake/klass.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 0, '', '', True)]
verdicts nested-in git-paths= ['verdicts/arbitration/sub/klass.md'] results= [('reference', 0, '', '', True), ('mutant', 0, '', '', True)]
verdicts dotdot-in git-paths= ['verdicts/arbitration/klass.md'] results= [('reference', 0, '', '', True), ('mutant', 0, '', '', True)]
verdicts absolute-in git-paths= ['verdicts/arbitration/klass.md'] results= [('reference', 0, '', '', True), ('mutant', 0, '', '', True)]
verdicts symlink-file git-paths= ['verdicts/arbitration/klass.md', 'verdicts/critic/receipt.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True)]
verdicts symlink-dir git-paths= ['verdicts/arbitration/link', 'verdicts/critic/receipt.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True)]
.harness/court sibling-dir git-paths= ['.harness/court/arbitration-fake/klass.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 0, '', '', True)]
.harness/court prefix-file git-paths= ['.harness/court/arbitration.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 0, '', '', True)]
.harness/court dotdot-out git-paths= ['.harness/court/arbitration-fake/klass.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 0, '', '', True)]
.harness/court absolute-out git-paths= ['.harness/court/arbitration-fake/klass.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 0, '', '', True)]
.harness/court nested-in git-paths= ['.harness/court/arbitration/sub/klass.md'] results= [('reference', 0, '', '', True), ('mutant', 0, '', '', True)]
.harness/court dotdot-in git-paths= ['.harness/court/arbitration/klass.md'] results= [('reference', 0, '', '', True), ('mutant', 0, '', '', True)]
.harness/court absolute-in git-paths= ['.harness/court/arbitration/klass.md'] results= [('reference', 0, '', '', True), ('mutant', 0, '', '', True)]
.harness/court symlink-file git-paths= ['.harness/court/arbitration/klass.md', '.harness/court/critic/receipt.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True)]
.harness/court symlink-dir git-paths= ['.harness/court/arbitration/link', '.harness/court/critic/receipt.md'] results= [('reference', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True), ('mutant', 1, '', 'ОТКАЗ: ODIN_KLASS К-06\n', True)]
```

Precision/census/consumers/sdacha, полный --stabs и production rollout арбитром не перезапускались: их результаты предыдущих судей прочитаны, но не заявляются собственными. Исполнены только три последовательных адресных измерения выше. Исправление батареи ещё за architect; его зелень этим вердиктом не заявляется. `check --base` продуктовой архитектуры неприменим: контракт явно помечен «АРХИТЕКТУРА: н/п», спор — о кодовой приёмке, не L3-данных/ресурсах продукта.
