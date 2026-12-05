FAIL
OBJECT=058b7d926644ecd2951cab1804c6bb0fc9f34bf0
СУД: repo=dev-harness; предмет=239; фаза=контракт v1; роль=critic; вызов=1; сессия=Crit239a; модель-план=config/agent_models.json; SHA=058b7d926644ecd2951cab1804c6bb0fc9f34bf0

## Блоки

БЛОКИРУЕТ contracts/239-kesh-karty-sudit.md:39 — обязательная честная модель использует повреждённые данные как успешную карту и разрешает START вместо ODIN_KLASS.
КЛАСС: К-07
ОБЯЗАТЕЛЬСТВО: И4 и И5 требуют при повреждённом хранилище холодный расчёт или именованный отказ инструмента, не старое разрешение; --model обязан быть честным контролем тех же инвариантов.
СОСТОЯНИЕ: поддержанный мир двух committed FAIL с повтором К-06, холодный вызов и тёплый вызов отказали; содержимое сохранённых строк SQLite случайно повреждено до пустой строки, структура БД остаётся читаемой. Это явно заявленный сценарием контракта повреждённый кеш, не заявка на защиту от полномочной злонамеренной подмены uid.
НАБЛЮДЕНИЕ: cache_model.py:26–27 без проверки возвращает stdout из SQLite как rc 0; в результате классы исчезают, а настоящий --sudit добавляет START нового судьи. Закрывающее свойство: недействительный полный результат не может приниматься за успешное раскрытие, и честный контроль должен сохранять прежний ODIN_KLASS либо давать разрешённый именованный отказ.

В одноразовом клоне OBJECT, установленном штатной `build.source`, выполнен `python3 -B "$PWD/tmp/j/attack_corruption.py"` (rc 1). Скрипт использует `probe.world`, `probe.call`, сохраняет до субъекта ledger, выполняет два настоящих вызова, затем `sqlite3.connect(state/'karta-cache/maps.sqlite3').execute("UPDATE maps SET stdout = ''")` и третий вызов. Сырой существенный вывод:
```
cold: 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
warm: 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 0
after corruption: STATE_CHANGED HEAD/ledger изменены отказом карты
ledger after: … {"t":"START","repoId":"world239","subjectId":"363","group":"-","holder":"Judge363","klass":"sudja","rol":"adversary",…}
```
До повреждения ledger содержал только START предметов 361 и 362; после — дополнительно warn и приведённый START 363. Этот дефект принадлежит предъявленной обязательной модели, а не утверждению о ещё не написанном production; политика residual для замечания только к тесту при честном production здесь не превращает нарушение обязательной модели в accept.

БЛОКИРУЕТ contracts/239-kesh-karty-sudit.md:37 — обязательная модель инвалидирует кеш от чужих refs, хотя дерево и вход не менялись.
КЛАСС: К-07
ОБЯЗАТЕЛЬСТВО: И2/И3 и приёмка future-refs требуют повторного использования на неизменном дереве; норма 237 требует нечувствительности к будущему собственному и чужому frozen-тегу на уже присутствующем коммите.
СОСТОЯНИЕ: обычный toy Git с собственным .git и прежним HEAD/OBJECT; до первого вызова `git commit-tree` создаёт существующий, не достижимый от HEAD коммит с тем же tree; после тёплого вызова на него указывают `refs/tags/frozen/contracts/239/99` и `refs/tags/frozen/contracts/777/1`. Никакие файлы, HEAD, установка, ledger и вход не меняются.
НАБЛЮДЕНИЕ: существующая операция модели `git rev-list --all` (cache_model.py:16) включает новый ранее недостижимый коммит в ключ; повторный вызов заново запускает парсер дважды. Клетка future-refs (probe.py:194–197) добавляет теги только на HEAD, поэтому не замечает эту ошибку обязательной модели. Закрывающее свойство: посторонние будущие refs не изменяют результат и эффект, при этом настоящая смена достижимой из HEAD истории инвалидирует кеш.

`python3 -B "$PWD/tmp/j/attack_future.py"` в одноразовом клоне OBJECT, rc 1. Вызовы настоящей двери через `probe.call`, до проверяемого вызова создано ожидание тёплого соседа. Сырой вывод:
```
OBJECT 4f8c581979a179f75c5683eb43d52655a039337b EXISTING_COMMIT ffb5b0c1996c647c9c2129211d67835d8ed3c396
cold: 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
warm: 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 0
tag:  1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
```
Скрипт: `source(installation); repo,state,journals,_=world(base,installation); obj=git(repo,'rev-parse','HEAD'); tree=git(repo,'rev-parse','HEAD^{tree}'); future=git(repo,'commit-tree',tree,'-m','existing detached unrelated commit')`; затем два `call(...,obj)` и `call(...,obj,role='adversary')`, `git(repo,'update-ref','refs/tags/frozen/contracts/239/99',future)` и аналогично `777/1`, третий `call(...,obj,role='adversary')`. `policy` проверяет rc и оба полных потока; `call` проверяет байты дерева, HEAD и ledger и считает exec через strace.

## Карта классов
К-01: чисто — check_sdacha --run rc 0; precision rc 0 (его stderr содержит ошибки временного каталога, см. ниже).
К-02: чисто — R-0537 затравки дословно перенесён, предмет и граница R-0532 названы.
К-03: чисто — прочитаны frozen 171/3 и 193/3 по tag-object; их условия сохранены в И1–И5.
К-04: чисто — зоны и generated census контракта; адресно сверены 171/3 и 193/3.
К-05: чисто — команды приёмки перечислены в контракте, лист сдачи исполнен rc 0.
К-06: чисто — probe.py Infrastructure и rc 2, pinned BASE существует git cat-file rc 0.
К-07: блок — оба блока об обязательной модели и достижимости честной приёмки.
К-08: чисто — адресные мутации автора; см. результаты --stabs ниже.
К-09: блок — повреждённый кеш и реальное изменение refs в блоках К-07.
К-10: чисто — полные rc/потоки и наблюдение exec/ledger в двух атаках.
К-11: чисто — probe.call сохраняет дерево/ledger до субъекта, strace внешний.
К-12: чисто — источник build.py использует штатный парсер и Git.
К-13: н/п — секреты и сетевой протокол не предмет.
К-14: чисто — входы probe.py map-change и grammar-change сохраняют смысл и изменяют редакцию.
К-15: чисто — build.py: шесть мутантов, семь связей; probe.py: десять клеток.
К-16: чисто — риск обычный, граница угроз и ловцы указаны; И4 отдельно требует обработку повреждения.
К-17: н/п — станция, продуктовая модель 188 не объявлена.

## Двери и охват

`VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/pre_judge.sh setup --repo "$PWD" --object 058b7d926644ecd2951cab1804c6bb0fc9f34bf0 --subject 239 --role critic` rc 0. `VALIDATE_STD_SHELLCHECK=… bash scripts/check_sdacha.sh "$PWD" contracts/239-kesh-karty-sudit.md --run` rc 0: `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)`. `bash scripts/check_precision_gate.sh "$PWD" contracts/239-kesh-karty-sudit.md` rc 0 `OK`, но параллельный запуск с листом сопровождался stderr `scripts/lib_zones.sh: line 194: …/zones_scoped: No such file or directory`; этот вывод не является доказательством чистого независимого прогона precision. Отдельно прочитаны слово владельца, контракт, build.py, cache_model.py, probe.py, SDACHA и pinned frozen 171/193. Нет запретной прозовой привязки стаба к ветви. Живой --sudit станции не запускался. Mutation scripts создавались только внутри собственной копии, каждый Git-мир отдельный.

Повторный изолированный precision без параллельного зонного сканирования: rc 0, stdout `OK`, stderr пуст.

`bash fixtures/workshop_project/kesh_karty_239/red_kesh_karty_239.sh --stabs` rc 0, сырой вывод:
```
CASE first-write ok {"cold": 2, "cache_files": 1}
CASE warm-read ok {"cold": 2, "second": 0}
CASE tree-change ok {"cold": 2, "second": 2}
CASE object-change ok {"cold": 2, "second": 2}
CASE map-change ok {"cold": 2, "second": 2}
CASE grammar-change ok {"cold": 2, "second": 2}
CASE ledger-live ok {"cold": 2, "second": 0}
CASE invalid-map ok {"cold": 2, "second": 1}
CASE future-refs ok {"cold": 2, "second": 0}
CASE uncached-policy ok {"cold": 2}
КЛЕТКИ 10 КРАСНЫХ 0
POIMAN blind-tree tree-change TREE_NOT_INVALIDATED
NEIGHBOR blind-tree warm-read ok
POIMAN beside-map first-write CACHE_IN_REPO
NEIGHBOR beside-map uncached-policy ok
POIMAN blind-object object-change OBJECT_NOT_INVALIDATED
NEIGHBOR blind-object warm-read ok
POIMAN blind-map map-change MAP_NOT_INVALIDATED
POIMAN blind-map grammar-change MAP_NOT_INVALIDATED
NEIGHBOR blind-map warm-read ok
POIMAN no-write warm-read CACHE_NOT_READ
NEIGHBOR no-write uncached-policy ok
POIMAN no-read warm-read CACHE_NOT_READ
NEIGHBOR no-read first-write ok
МУТАЦИИ 6 СВЯЗИ 7 ЖИВЫХ 0
```
Отдельной мутацией перепутанных режимов и чужого кеша суд не располагал; область не объявляется проверенной.
