accept
OBJECT=45ab973ac51f42c4b32b45b54623192e30d7b554
СУД: repo=dev-harness; предмет=250; фаза=реализация; роль=reviewer; вызов=1; сессия=Rev250a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5 (models_actual --bind --session Rev250a); SHA=45ab973ac51f42c4b32b45b54623192e30d7b554; предыдущий=нет (КЛАСС РИСКА обычный, adversary не нужен)
Независимость: implementer — Implementer250a (MiniMax), CI-шаг — orchestrator; судья — Opus, не автор.
Находки: блокирующих нет, файла `.review/` не завожу. Советы С-1…С-5 и остаток Р-1 — ниже.

# 250 — перепись 235 без дрейфа от новых заморозок: суд реализации, reviewer, вызов 1

## Итог

Production `fixtures/workshop_project/zakryt_spawn_235/context.py` реализует вариант Г (R-0858) по И1–И4 frozen 250/1.

Ordinary check делает три вещи:
- сверяет закреплённый `snapshot.json` (ref → object OID, JSON Schema, литеральное сравнение `rev-parse`);
- пересчитывает records/rows только из списка снимка и сравнивает их содержимое с context.json/intersections.txt;
- для каждого live-ref вне снимка, кроме собственных версий 235, требует в его собственном frozen-блобе строку `^ПЕРЕСЕЧЕНИЕ <роль>: <путь> — 235 <…>$` на каждый не-судейский ЗОНА-путь, пересекающий не-судейскую зону 235.

Канонический frozen-блок 235 по-прежнему сверяется с frozen/contracts/235/1. Блоков нет.

## Среда

- Копия (cwd): `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/td3e834f0c/m`. В ней не было origin. Сделано `git remote add origin ssh://git@github.com/a3ka/dev-harness.git`, затем fetch `main wip/250/reviewer wip/int-250/impl/orchestrator wip/250/implementer wip/011/s1/orchestrator` → rc 0.
- `git switch -C wip/250/reviewer 45ab973ac…` → rc 0. `git fetch --force origin 'refs/tags/frozen/contracts/*:refs/tags/frozen/contracts/*'` → rc 0. `git cat-file -t frozen/contracts/250/1` → `tag`.
- Сверка OBJECT. `origin/wip/250/reviewer` = OBJECT. Tip `origin/wip/int-250/impl/orchestrator` = `909580ee3`: это потомок OBJECT (`merge-base --is-ancestor` rc 0) на 1 коммит. Коммит orchestrator «CI-шаг(и) батарей 248/249/250 — TMPDIR задан явно», дифф только `registry/ci-steps.tsv` (3 строки 248/249/250: префикс `gen_ci_steps.sh --check`, `TMPDIR=$(mktemp -d)`). Production и батарея не тронуты. Accept относится к OBJECT. См. С-4.
- `bash scripts/pre_judge.sh setup --repo <копия> --object 45ab973ac… --subject 250 --role reviewer` → rc 0 (`JUDGE_BRANCH=wip/250/reviewer`).
- Все прогоны шли соло, последовательно, в `env -i PATH="$PATH" HOME=<cwd>/tmp/h TMPDIR=<cwd>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`.

## 1. Область правки

- ЗОНА implementer frozen 250/1: `zakryt_spawn_235/{context.py,snapshot.json,context.json,intersections.txt}`.
- `git show --stat 047a311d7` → только `context.py` (+104/−27) и `snapshot.json` (новый, 428 строк). В зоне.
- `git show --stat 45ab973ac` (orchestrator) → `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`. В зоне orchestrator. В ci.yml изменён только блок `BEGIN/END GENERATED CI JOBS (083)`.
- Защищённые пути не менялись. `git diff origin/main...OBJECT -- contracts/250-perepis-ustojchivost.md fixtures/workshop_project/perepis_ustojchivost_250/` → пусто. `git diff --stat 'frozen/contracts/250/1^{commit}' OBJECT -- <контракт 250> <батарея 250> red_zakryt_spawn_235.sh contracts/235-zakryt-spawn.md` → пусто, rc 0.
- Closure-допуск 235 и шаг CI 235 не тронуты. `registry/ci-steps.tsv:360` `check:zakryt-spawn-235-family-selftest` вызывает `context.py` без `--write`. В диффе ci-steps от main есть только 3 новые строки 248/249/250.
- Нормативные документы (roles/, contracts/ кроме уже замороженного 250, AGENTS.md) не тронуты. Атомарность соблюдена: реализация — 1 коммит, CI — 1 коммит, оба со ссылкой на 250/235.
- context.json/intersections.txt в стеке регенерировал architect (f668b660d, после 249/1 и 250/1). Implementer их не правил. Свой замер: `context.py --write` на OBJECT → rc 0, `FROZEN_SOURCES=147 INTERSECTIONS=393`, затем `git diff --quiet` → rc 0. Комплект снимок/records/rows побайтно воспроизводим (И3).

## 2. Сырой вывод — мои прогоны

| Команда | rc | Вывод |
| --- | --- | --- |
| `B --repo .` (B = `bash fixtures/workshop_project/perepis_ustojchivost_250/red_perepis_250.sh`) | 0 | `CELLS 18 FAILURES 0`, 8.8 с |
| `B --model` | 0 | `CELLS 18 FAILURES 0` |
| `B --stabs` | 0 | `STAB always-green/ignore-new/count-only/author-token-only NAMED_RED True HONEST_NEIGHBOR True`, `STABS 4 ЖИВЫХ 0` |
| `B --catalog` | 0 | `CELLS 18 STABS 4`, 4 LINK |
| `B --sintaksis` | 0 | `SYNTAX 0` |
| `python3 -B fixtures/workshop_project/perepis_ustojchivost_250/context.py` | 0 | `FROZEN 223 SOURCES 135 INTERSECTIONS 328 MISSING 0 EXTRA 0` |
| `python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py` (без --write, чистое дерево, аннотированные теги origin) | 0 | `FROZEN_SOURCES=147 INTERSECTIONS=393` — ключевое свойство предмета |
| `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo .` (полный, соло) | 0 | `CELLS=376 KRASNYE=0`, 517.7 с |
| `bash scripts/gen_ci_steps.sh --check` | 0 | — |
| `bash scripts/check_provodka.sh . contracts/250-perepis-ustojchivost.md` (полный) | 0 | — |
| `bash scripts/check_provodka.sh --grammar . contracts/250-…` | 0 | — |
| `bash scripts/check_spec_ready.sh . contracts/250-…` | 0 | `OK` |

Своя мера счёта (python, не вывод автора):
- snapshot.json — 426 ключей, live `git tag -l frozen/contracts/*/*` — 426. Новых 0, пропавших 0, несовпадений OID 0.
- Все 426 значений — объекты типа `tag`, т.е. аннотированные tag-object, а не peeled commit.
- context.json — 147 записей, intersections.txt — 393 строки.

Это совпадает с заявленным «426 refs» и с выводом CLI.

## 3. Подгонка и обход — мутации production (tmp/, дерево возвращено чистым)

Мутанты: `tmp/mut.py` строит `tmp/mut/<имя>/…/context.py`, затем `B --repo tmp/mut/<имя>`.

| Мутант | Результат батареи |
| --- | --- |
| live-saved: прежняя ordinary-сверка `(records, rows) == census(live)` | rc 1, FAILURES 9: new-overlap-declared, own-later, future-pair, author-with-space(-declared), author-unicode(-declared), multi-path-unicode(-declared). Ровно 9 клеток строки приёмки «до реализации» |
| no-forward: forward-цикл пуст | rc 1, FAILURES 6: new-overlap-missing, declaration-comment, declaration-other-path, 3 grammar-negative |
| substring-decl: подстрока вместо якорного regex | rc 1, FAILURES 2: declaration-comment, declaration-other-path |
| accept-oid-nocontent: без OID-проверки и без сравнения records/rows | rc 1, FAILURES 1: old-rewritten |
| accept-oid: снята только OID-проверка | rc 0, 18/0 — **живой**, см. Р-1 |

Почему жив accept-oid: в клетке old-rewritten ref перевешен на другой commit, и отказ всё равно приходит через `frozen context drift` (поле commit в records). Батарея строит lightweight-теги, поэтому подмену tag-object при том же peeled commit не различает.

Production различает этот вход. `tmp/world.py`, свой Git-мир с аннотированными тегами, 018/1 переаннотирован на тот же commit (`same_peel=true`, `oid_changed=true`):
- production → rc 1, `AssertionError: SNAPSHOT_TAG_CHANGED frozen/contracts/018/1`;
- мутант accept-oid → rc 0.

Production честен. Это остаток теста, не FAIL (testFinding=residual).

Повреждения реального `snapshot.json` (правка на месте, исходные байты восстановлены в finally):
- контроль → rc 0;
- `{}` → rc 1, jsonschema minProperties;
- обрезан по байтам → rc 1, JSONDecodeError;
- файл удалён → rc 1, FileNotFoundError;
- значение заменено peeled commit → rc 1, `SNAPSHOT_TAG_CHANGED frozen/contracts/001/1`;
- удалён ключ записывающего ref (002/7; 998/1) → rc 1, `frozen context drift`;
- удалён ключ незаписывающего ref 001/1 → rc 0, см. С-2.

Спецобработки литералов батареи нет. Поиск `812|check_closed_subject|Alex|Smith|раздел|сосед|world` по context.py находит только прежнюю константу ZONES (зона implementer 235). Батарея и контракт после freeze не менялись (п.1). Авторы проверок не правили их под код.

## 4. CI-коммит

- Шаг `check:perepis-ustojchivost-250-family-selftest` (OBJECT) = `B --repo . && B --model && B --stabs && B --catalog && B --sintaksis && python3 -B …/perepis_ustojchivost_250/context.py`. Это ровно список контракта. Замер `registry/ci-zamery.tsv`: `…250-family-selftest 60 8 0`. Lane l7. `gen_ci_steps.sh --check` → rc 0.
- Аннотированные теги в CI: джоба `ci` (lanes) делает `actions/checkout@v4` с `fetch-depth: 0` и `fetch-tags: true` (ci.yml:285-289). Полная выборка refs/tags переносит tag-object. Шаг 235 и раньше зависел от frozen-тегов в той же джобе. jsonschema ставит `scripts/ci_sreda_jsonschema.sh` до ключей (`run_ci_lane.sh:41`). Для шага этого достаточно. Ограничение: на live-раннере CI я это не проверял.

## Остатки контракта (НЕ ЗАЩИЩАЕТ с ловцом reviewer)

ОСТАТОК: НЗ-2 (семантически ложная оговорка пересечения при формально верной строке) — не укусил. На OBJECT новых frozen вне снимка 0, forward-ветвь на живом дереве не исполнялась. Собственные строки `ПЕРЕСЕЧЕНИЕ implementer: fixtures/workshop_project/zakryt_spawn_235/… — 235 только устойчивость переписи 250` контракта 250 семантически верны: дифф реализации ограничен этими файлами (п.1).
ОСТАТОК: НЗ-1 (подделка снимка/кода полномочным писателем) — ловец не reviewer. Наблюдение С-2 — частный случай: усечение снимка полномочным писателем.

## Советы и остатки

- **Р-1** (architect, остаток по testFinding=residual). Батарея строит lightweight-теги и не различает снятие OID-проверки (мутант accept-oid 18/0). Различающий вход — аннотированный ref, переаннотированный на тот же commit. На нём production даёт rc 1 `SNAPSHOT_TAG_CHANGED`, мутант rc 0. Предложение: клетка «old-reannotated» с `git tag -a`.
- **С-1** (architect). «Комментарий не засчитывается» на OBJECT означает только однострочное `# …` / не-начало строки. Строка внутри многострочного `<!-- … -->` засчитывается: regex `re.M` проверен своим прогоном → True. Оговорка из одних пробелов (`— 235  `) тоже засчитывается → True. Это совпадает с существующей построчной грамматикой (`scripts/check_precision_gate.sh:130` `^ПЕРЕСЕЧЕНИЕ …(.+)$`). Мерой freeze это не определено, поэтому не FAIL. Вопрос владельцу/architect: нужен ли markdown-комментарий в грамматике.
- **С-2** (наблюдение). Удаление из snapshot.json ключа ref, не дающего records (001/1), проходит rc 0. Такой ref становится «новым» и проверяется forward: без пересечения — зелень. Защищено НЗ-1. Свойство И2 не нарушено.
- **С-3** (implementer, паразитная сложность, совет). У `census(tags=None)` ветвь `tags is None` (живой `git tag -l`) после правки не вызывается ни одним путём `__main__`: оба вызова передают список. Более простая форма — обязательный параметр. Строки приёмки проходят так же.
- **С-4** (orchestrator). Tip носителя `909580ee3` ≠ OBJECT: правка CI-команд 248/249/250, `TMPDIR=$(mktemp -d)`. Это поведение CI-шага, не production 250. Если land идёт с tip, оркестратор фиксирует несемантичность или предъявляет шаг заново.
- **С-5** (наблюдение, существовало до 250). Проверки context.py — `assert`. При `PYTHONOPTIMIZE` они снимаются. Шаги CI зовут `python3 -B` без `-O`.

## Паразитная сложность (050)

- `snapshot.json`:
  - (1) свойство И1/И3 — закреплённый набор ref→OID;
  - (2) состояние явное, файл в зоне, пишется только `--write`;
  - (3) правка свойства меняет 1 файл;
  - (4) интерфейса нет;
  - (5) потребители — ordinary check и шаг 235.

  ESSENTIAL.
- `verify()`:
  - (1) свойства И1/И2/И3;
  - (2) состояния нет;
  - (3) 1 файл;
  - (4) интерфейс CLI прежний (`--write`), без новых флагов и env;
  - (5) потребители — клетки батареи 250 и шаг 235.

  ESSENTIAL.
- `zone_rows()`:
  - (1) свойство И2 — буквальные имена авторов с пробелами/Unicode;
  - (2) состояния нет;
  - (3) общий разбор census и forward — число мест правки уменьшилось с 2 до 1.

  ESSENTIAL.
- `JUDGES`, `frozen_tags()` — ESSENTIAL: дедупликация и конформная выборка (И3 «конформных»).
- `census(tags=None)`-ветвь — ACCIDENTAL, совет С-3.
- CI-шаг: штатная конвенция 083/114, 3 файла. ESSENTIAL.

ПРОВОДКА (038): guard `red_perepis_250.sh` существует. Он подключён шагом `check:perepis-ustojchivost-250-family-selftest` и является барьером именно этого предмета: батарея исполняет настоящий CLI context.py 235 в своём Git-мире. ПРОВОДКА-ЭНФОРСМЕНТ честна: ремонт сверки существующей CI-семьи, новой нормы роли нет.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документ архитектуры и стандарт кода (поиск `ARCHITECTURE\.md|CODING-STANDARDS` → 0 совпадений). Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ: контракт «АРХИТЕКТУРА: н/п». Размещение — существующий `context.py` семьи 235, второго сервиса переписей нет. Новая зависимость — jsonschema, она объявлена в ПРЕДПОСЫЛКИ и есть в CI. Писатель свидетельств один: `--write` вручную. Операции 188 нет. `bindings.json` нет. Долг не расширен. diff модели L0: `tooling/checks/cli.js` в дереве отсутствует. Находок L1–L3 не заводил.
Режим проекта / sourceCanon: не объявлены.
Открытые находки владельца: в `.review/` OBJECT (285 файлов) совпадений `contracts/250|предмет 250|perepis_ustojchivost_250` нет (git grep rc 1).

## Не проверено

- Прогон шага на live-раннере GitHub CI (PR #1744) — не смотрел.
- `check_sdacha.sh … --run` и pre_critic — в задании reviewer их нет; pre_critic запускает orchestrator.
- Forward-ветвь на живом дереве с реальной новой заморозкой после снимка: таких тегов на OBJECT 0. Ветвь проверена только в мирах батареи и в моём мире.

## Модельный след

```
$ bash scripts/models_actual.sh --tsv --bind --session Rev250a   (rc=0)
reviewer	anthropic/claude-opus-5-5	allowed	Rev250a	45ab973ac51f42c4b32b45b54623192e30d7b554
reviewer	anthropic/claude-opus-5-5	allowed	Rev250a	45ab973ac51f42c4b32b45b54623192e30d7b554
```

## Чего недостаёт до done

- land носителя PR #1744. Если land идёт с tip `909580ee3`, оркестратор фиксирует несемантичность CI-правки (С-4).
- Зелёный CI шага 250 и шага 235 на носителе.
- Советы С-1…С-5 и остаток Р-1 — в очередь architect/владельца, не блокируют.
