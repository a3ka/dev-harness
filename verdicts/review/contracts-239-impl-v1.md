accept
OBJECT=c5d6802eda0c2c5d415e50ff91e0544643aef8fc
СУД: repo=dev-harness; предмет=239; фаза=реализация; роль=reviewer; вызов=1; сессия=Reviewer239; модель-план=config/agent_models.json; SHA=c5d6802eda0c2c5d415e50ff91e0544643aef8fc
Независимость: авторы носителя — implementer (767d51607, production), architect (025c3c417, лист сдачи) и orchestrator (d8fdcf8ad реестр, 42e4df867 merge, c5d6802ed CI). Судья — reviewer, сессия Reviewer239, ни в одном из этих коммитов не участвовал. Класс риска обычный, поэтому reviewer идёт без adversary.
Находки: раздел «## Находки (reslop, status: ready)» в конце этого файла. Р-1 — остаток теста, ловец architect. С-1…С-4 — советы. Блоков нет. Отдельный файл `.review/2026-12-05-2391.md` закоммитить не удалось: `pre_judge.sh verdict` → rc 1 `ОТКАЗ: вне зоны: .review/2026-12-05-2391.md`. Страж я не обходил, находки перенесены сюда дословно.

# 239 KESH-KARTY-SUDIT — суд реализации, reviewer, вызов 1

Итог. Production-дельта — два файла зоны implementer, 189 добавленных и 6 удалённых строк. Кеш реализован так, как требует frozen-текст 239/1 И1–И6. Хранилище — SQLite во внешнем S, `<S>/karta-cache/maps.sqlite3`. Ключ — sha256 от репозитория, OBJECT, HEAD, `rev-list HEAD`, пути, blob и отпечатков четырёх файлов состава. Кешируется только rc 0 с непустым stdout. При чтении проверяются тип, непустота и sha256 записи; любой сбой хранилища ведёт к холодному расчёту. Ledger, арбитраж, allow/deny и порядок отказов судятся заново. Батарею 239 я прогнал своими руками на OBJECT во всех пяти режимах CI: все rc 0, `МУТАЦИИ 8 СВЯЗИ 12 ЖИВЫХ 0`. Свои мутации production — 3 из 4 красные адресной причиной. Четвёртая — blob вне ключа — жива: это пробел батареи при честном production, остаток Р-1. Свои атаки (конкурентная запись, подделка кеша, порядок отказов против прежнего production, refs/replace) блоков не дали.

Н-39: стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды.

## Среда

- Копия: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/wip-239-reviewer`, ветка `wip/239/reviewer`. Это `git worktree add -b wip/239/reviewer … c5d6802ed` от основного чекаута; HEAD=OBJECT. WORKTREE задания — адрес доставки, в него я не писал.
- Первое место копии, `/tmp/dev-harness-worktrees/…`, страж Н-85 отказал в записи: путь вне null-allowlist `/tmp/dev-harness-verify/**`. Копия перенесена `git worktree move` в разрешённый путь, цель операции прежняя.
- `VALIDATE_STD_SHELLCHECK=… bash scripts/pre_judge.sh setup --repo "$PWD" --object c5d6802eda0c2c5d415e50ff91e0544643aef8fc --subject 239 --role reviewer` → rc 0: `OBJECT=c5d6802…`, `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/239/reviewer`.
- Scratch: `<копия>/tmp/rev239/battery/` (прогонщик батареи и сырые .out/.err; во время прогона лежали в `.scratch-rev239/`) и `<копия>/tmp/rev239/` (`attack.py`, `mut.py`). В коммит не входят. Живой state `/home/harness/.local/state/…` не использовался. `zamok_predmeta.sh --sudit` вызывался только в одноразовых мирах `probe.world`.

## 1. Область, атомарность, норма

- `git diff --stat de3359ba6 c5d6802ed` → 7 путей: `.github/workflows/ci.yml` (14), `fixtures/workshop_project/kesh_karty_239/SDACHA.md` (4), `registry/ci-steps.tsv` (+1), `registry/ci-zamery.tsv` (+1), `registry/contracts.tsv` (2), `scripts/lib_klass_nahodki.py` (+180/−1), `scripts/zamok_predmeta.sh` (15).
- `registry/contracts.tsv` — локальный REPLACE реестра d8fdcf8ad orchestrator, это база задания. `git diff --stat d8fdcf8ad c5d6802ed` → 6 файлов, без `registry/contracts.tsv`.
- ЗОНЫ сверены живьём по `git show 'frozen/contracts/239/1^{commit}:contracts/239-kesh-karty-sudit.md'`:
  - implementer — `scripts/zamok_predmeta.sh scripts/lib_klass_nahodki.py scripts/lib_karta_sdachi.sh`. 767d51607 трогает только два первых.
  - architect — `contracts/239-… fixtures/workshop_project/kesh_karty_239/`. 025c3c417 трогает только SDACHA.md.
  - orchestrator — `registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml`. c5d6802ed трогает ровно эти три.
- Merge 42e4df867 чистый: `git show --cc --format= 42e4df867 | wc -l` → 0.
- Frozen-текст не менялся. `frozen/contracts/239/1^{commit}` = de3359ba6. Blob контракта на теге и на OBJECT один: `acc676b8a8f99eed0f83ee6f2bfde24fef8098fe`.
- Батарея после заморозки не менялась. `git diff --name-status frozen/contracts/239/1^{commit} HEAD -- fixtures/` → только `SDACHA.md`, numstat `2 2`. Короткие blob на теге и на OBJECT равны: build.py 13c59201d, cache_model.py a0c22a626, context.py 71b08d4ff, evidence.txt b6075e257, probe.py 6fea1e509, red_kesh_karty_239.sh 814470154, source.json 9613b4cb5.
- Атомарность: одна задача — один коммит со ссылкой «239:». Production — 767d51607, лист — 025c3c417, CI — c5d6802ed, перенос — merge 42e4df867. Связки задач нет.
- Норма не тронута: `roles/`, `config/`, `AGENTS.md` в диффе отсутствуют.

## 2. Неподгонка проверки под код

- Implementer (767d51607) не трогал ни одного файла `fixtures/`. Батарея, модель и оракул побайтно равны замороженным (§1).
- Единственная правка листа (architect 025c3c417) — две строки:
  - вводный абзац: «Это red-before: production не изменён.» заменено на «Лист после реализации 239: production — …; red-before зафиксирован в истории предыдущей версии листа.» Остальной текст абзаца прежний;
  - строка 12: `- Repo-before · … --repo . · 1 · 1` → `- Repo-after · … --repo . · 0 · 0`. Ровно это требует приёмка: «После реализации та же команда обязана дать rc 0».
- Остальные 10 дверей, 17 строк карты и 2 строки дельты неизменны: diff hunks затрагивают только строки 3 и 12. В CI-шаге нет `|| true`, пропуска режимов, `--case` и смягчения причин. Шаг исполняет `--repo . && --model && --stabs && --catalog && … --sintaksis` (`registry/ci-steps.tsv:355`).

## 3. Продукт против И1–И6 (production-дифф прочитан целиком)

- **И1.** Шов прежний: `klass171` получил необязательный 4-й аргумент, вызывается из `sudit()` (`scripts/zamok_predmeta.sh:1481-1483`). OBJECT берётся тем же `object_iz "$task"`, что и ветка суда ниже (`:1511`). Вне грамматики OBJECT подставляется пустая строка, и helper работает без кеша (`args.object or None`, `lib_klass_nahodki.py:465`). `object_iz` всегда возвращает 0, `set -e` в двери нет (`:247` — `set -uo pipefail`), так что прежний отказ BITYJ_VHOD/ODIN_KLASS не перехватывается. `pre_critic.sh:124` и `pre_judge.sh:280` вызывают helper без `--object`, их семантика прежняя.
  - Своя мера, сценарий D: helper без `--object` → `(1, '', 'ОТКАЗ: ODIN_KLASS К-06\n')`, 2 exec, state = `['uchet.jsonl']`, каталога кеша нет.
  - Своя мера, сценарий E: прежний production `git archive de3359ba6` против кандидата, один мир, свежие копии state. Для task без OBJECT, с двумя OBJECT и с валидным OBJECT вывод `(rc, stdout, stderr)` одинаков: `(1, '', 'ОТКАЗ: ODIN_KLASS К-06\n')`, `same True` во всех трёх. Кеш создан только при валидном OBJECT.
- **И2.** Ключ: `dannye = [str(repo.resolve()), object_id, head, sorted(istoriya), path, blob, sostav]` (`:227`).
  - История берётся `rev-list HEAD`, не `--all` (`:260`), поэтому посторонние refs на недостижимый commit ключ не меняют.
  - Состав — sha256 четырёх файлов установки (`:100-101`). Он совпадает с тем, что реально читает раскрытие: `lib_karta_sdachi.sh` берёт `K232_KOREN/registry/karta-exceptions.json` (`:338-339`), `karta_registry.py` — `HOME/registry/karta-exceptions{,.schema}.json` (`:34-36`), корень — каталог установки. Входы раскрытия ссылок — `git log … HEAD` и `rev-list --objects … HEAD` (`lib_karta_sdachi.sh:209,218`), они покрыты HEAD и историей.
  - Валидатор `validate_std.sh` в состав не входит — совет С-2.
  - `refs/replace` меняет прочитанные байты при прежнем blob oid — совет С-1, сценарий F.
- **И3.** Каталог кеша — `self.state / 'karta-cache'` (`:274`). Создаётся только после найденных судейских START (`:372`), это не START/RELEASE.
  - Клетки first-write, warm-read, future-refs и foreign-future-refs зелёные на `--repo .` (§4): тёплое чтение — 0 exec.
  - Мутант «каталог в R» красен с причиной `CACHE_IN_REPO` (§6).
- **И4.** Пишется только при `returncode == 0 and stdout` (`:338`). Запись — `INSERT OR REPLACE` в одной транзакции SQLite, параметризованная (`:315-316`). Чтение проверяет `isinstance(str)`, непустоту и sha256 (`:296-305`). Ошибки `OSError`/`sqlite3.Error` ведут к холодному расчёту (`:270-283`, `:290-295`). Исторически нештатная карта (rc 1) и отказ инструмента (rc 3) не кешируются: в invalid-map второй вызов — 1 exec.
  - Сценарий A: 6 параллельных холодных процессов на одном S. Все шесть → `(1, '', 'ОТКАЗ: ODIN_KLASS К-06\n')`, строк 2, `PRAGMA integrity_check` = `ok`. Затем новый процесс: тот же вывод, 0 exec.
  - Сценарий B: подделка записи с согласованным digest и текстом `$(touch …/PWNED)`. Результат — rc 2 `NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE not enough values to unpack …`, 0 exec, `pwned False`. Байты кеша не исполняются, а неформатная запись даёт именованный отказ инструмента, не разрешение.
- **И5.** Арбитраж, ledger и allow/deny считаются после карты, как прежде (`:374-452`). Ledger-live зелёная на `--repo .`: helper с `--object` видит удаление START и даёт rc 0. Arbiter-escape (`:353`) и роль critic-sol двери не тронуты.
- **И6.** Мир, BASE и strace — батареи. Поддельный HIT невозможен: свидетелем служит exec `karta171` в trace, а не текст.
- Дефектов TOCTOU нет: прочитанная строка живёт в памяти и повторно не читается. SQL-инъекции нет: все значения — параметры `?`. Кеш не меняет rc 2 «нечем проверить»: KARTA_UNAVAILABLE и прочие отказы прежние.

## 4. Сырой вывод — батарея 239 на OBJECT

Прогонщик `tmp/rev239/battery/run.sh` запускал режимы последовательно, без параллельных прогонов, cwd — копия. `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. B = `bash fixtures/workshop_project/kesh_karty_239/red_kesh_karty_239.sh`, всё асинхронно.

| команда | rc | с | хвост stdout | stderr |
| --- | --- | --- | --- | --- |
| `B --repo .` | 0 | 152 | 16 строк `CASE … ok`; `КЛЕТКИ 16 КРАСНЫХ 0` | пусто |
| `B --model` | 0 | 189 | 16 строк `CASE … ok`; `КЛЕТКИ 16 КРАСНЫХ 0` | пусто |
| `B --catalog` | 0 | 0 | `КЛЕТКИ 16 МУТАЦИИ 8 СВЯЗИ 12` | пусто |
| `B --sintaksis` | 0 | 0 | `СИНТАКСИС rc=0` | пусто |
| `B --stabs` | 0 | 454 | `КЛЕТКИ 16 КРАСНЫХ 0`; 12 `POIMAN`, 8 `NEIGHBOR … ok`; `МУТАЦИИ 8 СВЯЗИ 12 ЖИВЫХ 0` | пусто |

Наблюдения `--repo .`, дословно:
```
CASE first-write ok {"cold": 2, "cache_files": 1}
CASE warm-read ok {"cold": 2, "second": 0}
CASE tree-change ok {"cold": 2, "second": 2}
CASE history-change ok {"cold": 2, "second": 2}
CASE object-change ok {"cold": 2, "second": 2}
CASE map-change ok {"cold": 2, "second": 2}
CASE grammar-change ok {"cold": 2, "second": 2}
CASE ledger-live ok {"cold": 2, "second": 0}
CASE invalid-map ok {"cold": 2, "second": 1}
CASE future-refs ok {"cold": 2, "second": 0}
CASE foreign-future-refs ok {"cold": 2, "second": 0}
CASE cache-empty ok {"cold": 2, "warm": 0, "second": 2}
CASE cache-truncated ok {"cold": 2, "warm": 0, "second": 2}
CASE cache-deleted ok {"cold": 2, "warm": 0, "second": 2}
CASE cache-unreadable ok {"cold": 2, "warm": 0, "second": 2}
CASE uncached-policy ok {"cold": 2}
КЛЕТКИ 16 КРАСНЫХ 0
```
Поимки `--stabs`: blind-tree (tree-change TREE_NOT_INVALIDATED, history-change HISTORY_NOT_INVALIDATED), beside-map (first-write CACHE_IN_REPO), blind-object (object-change OBJECT_NOT_INVALIDATED), blind-map (map-change и grammar-change MAP_NOT_INVALIDATED), no-write и no-read (warm-read CACHE_NOT_READ), accept-empty (cache-empty и cache-truncated CORRUPT_CACHE_ACCEPTED), all-refs (future-refs и foreign-future-refs CACHE_NOT_READ). Соседи всех 8 мутантов `ok`.

Счёт своей мерой — `grep -c` по сырым файлам и AST-разбор исходников, не повтор команды автора:
- `^POIMAN` → 12, `^NEIGHBOR` → 8, `^CASE .* ok` в repo.out → 16;
- `ast.literal_eval` по `MUTATIONS` в build.py → 8 мутаций и 12 связей, по `CASES` в probe.py → 16.

Время: сумма моих режимов — 795 с против замера orchestrator 1408 с и веса 1410 (`registry/ci-zamery.tsv`). Вес — верхняя граница CI-лейна, а не обещание предмета. Расхождение по носителю не блок.

Лист сдачи целиком на OBJECT, один прогон, асинхронно: `SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800 VALIDATE_STD_SHELLCHECK=… bash scripts/check_sdacha.sh "$PWD" contracts/239-kesh-karty-sudit.md --run` → rc 0 за 1156 с. Бюджет тот же, что у Crit239c. Сырой вывод:
```
СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=2)
```
С бюджетом по умолчанию дверь падает. `bash scripts/pre_critic.sh --repo . contracts/239-kesh-karty-sudit.md` → rc 1 за 495 с: `ОТКАЗ: сдаточный лист красен (rc=1): ОТКАЗ: строка 11: таймаут 300 с команды: bash fixtures/workshop_project/kesh_karty_239/red_kesh_karty_239.sh --stabs`. Причина — `--stabs` 454 с больше стандартных 300 с check_sdacha. Это бюджет среды, не предмет: `--stabs` гоняет только модель и одинаков до и после реализации. Совет С-4.

## 5. Соседи и двери листа

- `bash scripts/check_ceilings.sh .` → rc 0, `потолки в порядке`.
- `bash scripts/gen_ci_steps.sh --check` → rc 0.
- `bash scripts/verify_ci_parity.sh` → rc 0, `… matrix-ключей: 47 … расхождений: 0`.
- Своя мера ключей CI (python по `keys:` в ci.yml, de3359ba6 против OBJECT): 197 → 198, добавлен ровно `check:kesh-karty-239-family-selftest`, удалённых нет. Ключ стоит в `.github/workflows/ci.yml:270`; перестановка лейнов — вывод генератора, и `--check` его подтвердил.
- `check_spec_ready.sh . contracts/239-…` → rc 0 `OK` (2.1 с); `check_precision_gate.sh` → rc 0 `OK` (18.3 с); `check_provodka.sh` → rc 0 (0.1 с); `context.py` → rc 0 `ИСТОЧНИКИ 128 ПЕРЕСЕЧЕНИЯ 81` (0.7 с). Своя мера: `awk '/^ПЕРЕСЕЧЕНИЕ /'` по frozen-тексту → 81.
- Выборочная семья соседа: `bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --repo .` → rc 0 за 66 с, `KLETKI=70 ZELENYE=70 KRASNYE=0`. Совпадает с заявленными Implementer239 70/70.

## 6. Свои мутации production (одноразовые копии кандидата)

`tmp/rev239/mut.py` копирует `scripts/` и `registry/` OBJECT, делает замену ровно одного совпадения и вызывает `probe.py --repo <копия> --case <клетка>` той же батареи.

| мутант | клетка | rc | с | вывод |
| --- | --- | --- | --- | --- |
| ключ без OBJECT: `object_id` → `'const'` | object-change | 1 | 21.1 | `CASE object-change KRASNO OBJECT_NOT_INVALIDATED parser_calls=0` |
| ″ | warm-read (сосед) | 0 | 22.3 | `ok {"cold": 2, "second": 0}` |
| без проверки digest: `… != digest:` → `if False:` | cache-truncated | 1 | 34.8 | `KRASNO CORRUPT_CACHE_ACCEPTED STATE_CHANGED …` |
| ″ | warm-read (сосед) | 0 | 21.5 | `ok {"cold": 2, "second": 0}` |
| кеш в R: `self.state` → `self.repo` | first-write | 1 | 9.8 | `KRASNO CACHE_IN_REPO байты/имена/режимы карты изменились` |
| ключ без blob: `path, blob, sostav]` → `path, sostav]` | map-change / tree-change / warm-read | 0 / 0 / 0 | 22.5 / 18.2 / 8.8 | все `ok` — **мутант жив** |

Мутант «ключ без blob» не пустой. Сценарий G: в истории два FAIL-blob одного пути под одним HEAD. Честный production без кеша и с кешем → `(1, '', 'ОТКАЗ: ODIN_KLASS К-06\n')`, 3 exec. Мутант → `(0, '', '')`, 2 exec. Production честен: blob в ключе, `:227`. По Г-5 (testFinding=residual) это остаток Р-1 в очередь architect, не FAIL.

## 7. Атаки вне каталога батареи (`tmp/rev239/attack.py`, rc 0, 40.75 с)

```
A concurrent [(1, '', 'ОТКАЗ: ODIN_KLASS К-06\n')] all_deny True
A rows/integrity (2, 'ok')
A warm (1, '', 'ОТКАЗ: ODIN_KLASS К-06\n') parser_execs 0
B forged-garbage 2 NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE not enough values to unpack (expected 2, parser_execs 0 pwned False
C forged-allow (0, '', '') parser_execs 0
D no-object (1, '', 'ОТКАЗ: ODIN_KLASS К-06\n') parser_execs 2 state ['uchet.jsonl']
E no-object old (1, '', 'ОТКАЗ: ODIN_KLASS К-06\n') new (1, '', 'ОТКАЗ: ODIN_KLASS К-06\n') same True new_state ['uchet.jsonl']
E two-objects old (1, '', 'ОТКАЗ: ODIN_KLASS К-06\n') new (1, '', 'ОТКАЗ: ODIN_KLASS К-06\n') same True new_state ['uchet.jsonl']
E valid old (1, '', 'ОТКАЗ: ODIN_KLASS К-06\n') new (1, '', 'ОТКАЗ: ODIN_KLASS К-06\n') same True new_state ['karta-cache', 'karta-cache/maps.sqlite3', 'uchet.jsonl']
F cold-with-replace (0, '', '') parser_execs 2
F uncached-after-delete (1, '', 'ОТКАЗ: ODIN_KLASS К-06\n') parser_execs 2 head_history_same True
F cached-after-delete (0, '', '') parser_execs 0
F door-after-delete RED STATE_CHANGED HEAD/ledger изменены отказом карты
G honest-nocache (1, '', 'ОТКАЗ: ODIN_KLASS К-06\n') parser_execs 3
G honest-cache (1, '', 'ОТКАЗ: ODIN_KLASS К-06\n') parser_execs 3
G mutant-cache (0, '', '') parser_execs 2
```
- C — подмена кеша тем же uid с согласованным digest даёт allow. По контракту это НЕ ЗАЩИЩАЕТ: «хранилище не является криптографическим свидетельством авторства». См. ОСТАТОК К-13.
- F — `refs/replace`. Строка `door-after-delete RED STATE_CHANGED` — моя метка: дверь пропустила спавн и записала START в ledger одноразового мира. Не блок: та же подмена даёт allow и без кеша (`cold-with-replace`, 2 exec), это прежнее свойство пути 171. Кеш новой возможности не создаёт. Совет С-1.

## Остатки контракта (НЕ ЗАЩИЩАЕТ с ловцом reviewer)

ОСТАТОК: К-13 — укусил: НЗ «полномочная злонамеренная подмена доверенной установки или кеша тем же uid». Сценарий C: запись `maps` с согласованным sha256 и картой без `блок` → `(0, '', '')`, 0 exec. Место в диффе — `scripts/lib_klass_nahodki.py:296-305`: digest хранится рядом с данными и проверяет целостность, не авторство. Контракт относит это к изоляции, зонам и deployment. Не блок.
ОСТАТОК: К-16 — не укусил: НЗ «гонка произвольной конкурентной правки R/установки во время расчёта и kill -9». Честная конкуренция (сценарий A, 6 процессов) даёт одинаковый вывод, целую БД и тёплое чтение. Запись — одна транзакция SQLite (`:315-317`), рваной строки нет. Ошибки блокировки ведут к пропуску записи или холодному расчёту (`:279`, `:293`, `:318`). Kill -9 посреди записи мной не измерялся.

## Паразитная сложность (050)

- `--object` helper'а и 4-й аргумент `klass171` (`lib_klass_nahodki.py:459-465`, `zamok_predmeta.sh:297,1481-1483`).
  - (1) Свойство: И1 «разрешён необязательный --object» и И2 «OBJECT в ключе».
  - (2) Состояние: нет, значение явно в argv.
  - (3) Совместная правка: 2 файла, ровно форма модели build.py.
  - (4) Интерфейс: +1 необязательный флаг; пусто означает прежнюю семантику.
  - (5) Потребители: клетки ledger-live и invalid-map, дверь. Чужой грамматики не повторяет.
  - ESSENTIAL.
- `CACHE_SOSTAV` и `cache_sostav()` (`:100-101`, `:205-216`).
  - (1) Свойство: И2 «состав вычисления».
  - (2) Состояние: нет, читает 4 файла установки.
  - (3) Новый вход грамматики требует правки этого списка, т.е. 1 файл сверх грамматики. Связность выросла на 1, и это цена И2.
  - (4) Мелкий, но без интерфейса.
  - (5) Потребители: клетки map-change и grammar-change, мутант blind-map.
  - ESSENTIAL. Совет С-2 о неполноте.
- `cache_kljuch()` (`:220-228`).
  - (1) И2.
  - (2) Состояния нет.
  - (3) 1 файл.
  - (4) Чистая функция.
  - (5) Потребители: tree-, history-, object-change.
  - `sorted(istoriya)` при наличии HEAD не избыточна: `git replace` для commit меняет историю без смены oid HEAD. ESSENTIAL.
- `KartaCache` (`:231-320`) и состояние `<S>/karta-cache/maps.sqlite3`.
  - (1) И3 «внешний S» и И4 «целостность и атомарность».
  - (2) Новое состояние в S. Оно названо в докстринге модуля, но в выводе двери не печатается, как и требует И3 («запись не меняет … uchet.jsonl»).
  - (3) Правка формата — 1 файл.
  - (4) Интерфейс: `kljuch`/`prochitat`/`zapisat`; за ним SQLite, проверка целостности и обработка сбоев. Модуль не мелкий.
  - (5) Потребители: first-write, warm-read и cache-*. Логики `lib_incr.sh` не повторяет.
  - Более простая форма, файл на ключ с rename, сравнима и не проще с учётом digest и сбоев. ESSENTIAL.
  - Без вытеснения: размер растёт с числом OBJECT × FAIL-карт. Контракт этого не требует, так что это наблюдение, не находка.
- `karta_cached()` (`:324-340`).
  - (1) И3/И4.
  - (2) Состояния нет.
  - (3) 1 файл.
  - (4) Одна точка выбора hit/cold.
  - (5) Потребитель — `check()`.
  - ESSENTIAL.
- CI-шаг и замер (`registry/ci-steps.tsv:355`, `registry/ci-zamery.tsv:157`, ключ в ci.yml).
  - (1) Строка приёмки «CI-step check:kesh-karty-239-family-selftest исполняет B --repo ., --model, --stabs, --catalog, --sintaksis».
  - (2) Нет.
  - (3) 3 файла — штатная форма соседних шагов.
  - (4) н/п.
  - (5) Потребители: CI, gen_ci_steps --check, verify_ci_parity.
  - ESSENTIAL.

СВЕРКА-АРХИТЕКТУРЫ: контракт «АРХИТЕКТУРА: н/п — станционный процесс, продуктовая модель 188 не объявлена». `tooling/checks/cli.js` отсутствует (`ls` → No such file). Размещение — существующие файлы зоны implementer. Новая зависимость — модуль stdlib `sqlite3`, он есть в ПРЕДПОСЫЛКАХ. Новый писатель — только `<S>/karta-cache` (И3). Операций и `bindings.json` нет. Долг не расширен, уровень diff модели н/п.
СВЕРКА-СТАНДАРТОВ: AGENTS.md dev-harness не объявляет docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md (`grep -c` → 0, файлов нет). Сверять дифф не с чем. «Заявлено = сделано» сверено своей мерой: 16/8/12 (§4), 81 пересечение (§5), 197 → 198 ключей CI (§5).

## Карта классов

К-01: чисто — check_sdacha --run rc 0 (двери=11 карта=17/17 дельта=2) за 1156 с; строка Repo-after `--repo . · 0 · 0` подтверждена моим прогоном rc 0
К-02: чисто — R-0537 «первый прогон пишет, повторный читает, смена дерева инвалидирует» — first-write, warm-read, tree-change зелёные на --repo . (§4)
К-03: чисто — frozen-блоб контракта acc676b8a неизменен; батарея побайтно равна заморозке; прежние вызовы 171 без --object прежние (D, E)
К-04: чисто — дифф в зонах: implementer 2 файла, architect SDACHA, orchestrator 3 CI-файла; implementer не трогал fixtures/
К-05: чисто — все пять CI-режимов B rc 0 своими прогонами (§4); двери листа по отдельности rc 0 (§5)
К-06: чисто — сбой хранилища ведёт к холодному расчёту, неформатная запись — к именованному rc 2 (B), а не к красной клетке; cache-unreadable зелёная
К-07: чисто — --repo . на настоящем production кандидата rc 0, 16/16; свои атаки A–G на настоящих --sudit/helper/Git
К-08: чисто — свои мутанты OBJECT/digest/R красные адресной причиной; мутант «ключ без blob» жив — ОСТАТОК Р-1 по Г-5, production честен
К-09: чисто — 16 клеток покрывают OBJECT/HEAD/историю/состав/refs/повреждения; вне каталога G и F разобраны в §6–§7
К-10: чисто — сравнивается полный (rc, stdout, stderr), содержимое state и внешний exec karta171, не HIT-строка
К-11: чисто — свидетель — внешний strace, ожидания в памяти до вызова; мои атаки сравнивают с прежним production (E)
К-12: н/п — нового формата вердикта нет; SQLite — stdlib, параметризованные запросы
К-13: чисто — секретов и сети нет; подмена кеша тем же uid — ОСТАТОК К-13 укусил, вне границы
К-14: чисто — соседи всех 8 стабов ok; мои соседи warm-read зелёные на мутантах OBJECT и digest
К-15: чисто — 16/8/12 и 81 своей мерой (grep -c, ast.literal_eval, awk); время 795 с против веса 1410 названо
К-16: чисто — класс риска обычный по смыслу: кешируется только результат парсера, решения нет; С-1 разобран как прежнее свойство 171
К-17: н/п — АРХИТЕКТУРА н/п, модель 188 не объявлена

## Что НЕ проверено

- Семьи sdacha_193, karta_vyzova_204 и karta_krome_232 в `--repo .` мной не запускались. Свидетельство — заявление Implementer239 и CI PR #1656. klass_nahodki_171 проверена выборочно, 70/70 rc 0 (§5).
- Kill -9 посреди записи SQLite — не измерялся, обоснование по транзакционности.
- Живой замер повторного судейского спавна — за orchestrator после выхода 239, по контракту.
- CI-прогон PR #1656 («16 pass») accept не подменяет и мной не перепроверялся.

## Находки (reslop, status: ready)


Вердикт accept, блоков нет. Production-код 767d51607 честен против И1–И6 на всех моих входах. Ниже один остаток теста (testFinding=residual, Г-5) и четыре совета. Сырые команды, rc и репро лежат в вердикте, §3 и §6.

- [ ] **Р-1 (architect, остаток теста, К-08).** Батарея не различает blob карты в ключе, если путь и HEAD прежние.
  - Мутант в одноразовой копии кандидата: в `scripts/lib_klass_nahodki.py` заменено единственное вхождение `sorted(istoriya), path, blob, sostav]` → `sorted(istoriya), path, sostav]`.
  - `probe.py --repo <копия> --case` для map-change, tree-change и warm-read → rc 0, все три `ok`. Мутант жив.
  - Мутант ошибается на конформном мире (сценарий G, `tmp/rev239/attack.py`). Путь `verdicts/critic/contracts-362-v1.md` исправлен вторым FAIL-коммитом, К-06 `блок` → `н/п`. Честный production без кеша и с кешем → `(1, '', 'ОТКАЗ: ODIN_KLASS К-06\n')`, 3 exec парсера. Мутант → `(0, '', '')`, 2 exec: вторая версия карты прочитана из записи первой.
  - Production честен: blob в ключе (`scripts/lib_klass_nahodki.py:227`). Клетку под этот вход привязывает architect по коду (Н-39). Вид входа: два committed FAIL-blob одного пути под одним HEAD.
- [ ] **С-1 (architect/владелец, совет, граница модели угроз).** `refs/replace` меняет текст, прочитанный по тому же blob oid. Ключ при этом не меняется.
  - Наблюдение: `git cat-file --batch` после `git replace <b1> <b2>` печатает заголовок с oid b1 и содержимое b2. Значит, blob из заголовка — не идентичность прочитанных байтов.
  - Сценарий F. Ref replace подменяет blob карты 362 на версию с `К-06: н/п`. Холодный расчёт с кешем → rc 0, 2 exec. После `git replace -d` HEAD и `rev-list HEAD` прежние (`head_history_same True`). Без кеша → rc 1 `ОТКАЗ: ODIN_KLASS К-06`. С кешем → rc 0, 0 exec. Дверь `--sudit` с кешем пропустила спавн: ledger изменён.
  - Почему не блок. Replace-подмена даёт тот же allow и без кеша: холодный расчёт F — 2 exec, rc 0. Это прежнее свойство пути 171, а кеш лишь продлевает результат для того же OBJECT после снятия ref. Новой возможности у того, кто пишет refs R, нет. Это правка R тем же uid, сторона НЕ ЗАЩИЩАЕТ.
  - Форма, если владелец захочет закрыть: добавить в общие части ключа отпечаток `git for-each-ref refs/replace/` либо исполнять обе стороны с `GIT_NO_REPLACE_OBJECTS=1`. Второй вариант меняет поведение 171 и требует нового контракта.
- [ ] **С-2 (implementer/architect, совет, состав вычисления).** `scripts/karta_registry.py:124-125` валидирует реестр через `scripts/validate_std.sh json`. Этого валидатора и его пинов нет в `CACHE_SOSTAV` (`scripts/lib_klass_nahodki.py:100-101`).
  - Валидатор влияет только на rc, не на содержимое rc 0. Поэтому hit не выдаёт неверных строк карты. Но если правка валидатора начнёт отказывать реестру, именованный rc 2 до первой смены ключа скроется за старым hit.
  - И2 перечисляет «грамматику, нормализатор и установочные данные/схему». Валидатор прямо не назван, поэтому это совет, не блок.
- [ ] **С-3 (architect, совет, лист сдачи).** `SDACHA.md`, строка карты К-04: «CI и общие журналы не тронуты». На OBJECT CI тронут — штатная проводка orchestrator c5d6802ed в его зоне. Строка описывает авторскую пачку, но читается как свойство OBJECT. Уточнить формулировку при следующей правке листа. На rc не влияет.
- [ ] **С-4 (architect/orchestrator, совет, бюджет листа).** Дверь `Mutations` (`--stabs`) идёт дольше стандартного таймаута check_sdacha 300 с: на этой станции 454 с.
  - Замер: `bash scripts/pre_critic.sh --repo . contracts/239-kesh-karty-sudit.md` на OBJECT → rc 1 за 495 с, `ОТКАЗ: строка 11: таймаут 300 с команды: … --stabs`. С `SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800` (как у Crit239c) лист зелёный, rc 0 за 1156 с.
  - Production это не задевает: `--stabs` гоняет только модель и одинаков до и после реализации. Но голый `pre_critic` следующего круга упадёт на бюджете среды. Варианты: объявить бюджет в задании судьи либо разнести дверь — решает architect/orchestrator.
