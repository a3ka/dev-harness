БЛОК-СРЕДЫ
OBJECT=3362329d6ddd89e65ee747e17df3a5caacf372d1
СУД: repo=dev-harness; предмет=239; фаза=контракт v2; роль=critic; вызов=2; сессия=Crit239b; модель-план=config/agent_models.json; SHA=3362329d6ddd89e65ee747e17df3a5caacf372d1; предыдущий=verdicts/critic/contracts-239-v1.md

СРЕДА-КОМАНДА: `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/239-kesh-karty-sudit.md --run`
СРЕДА-RC: 1
НАБЛЮДЕНИЕ: `ОТКАЗ: строка 11: таймаут 300 с команды: bash fixtures/workshop_project/kesh_karty_239/red_kesh_karty_239.sh --stabs` (414.64 с весь лист). Лист не завершён, заявленную зелёную сдачу воспроизвести не удалось; accept не выносится. Одновременно работал отдельный --stabs; это могло увеличить продолжительность. Прямой отдельный прогон --stabs завершился rc 0 за 318.45 с. Предыдущие запуски с моим внешним лимитом 300 с были прерваны этим лимитом, не предметной краснотой.

## Выполненные адресные проверки

Оба прежних сценария воспроизведены в одноразовых мирах, исходные файлы прежних атак недоступны. `build.source`, `probe.world`, `probe.call`, `probe.policy`, настоящий Git/CLI и внешний strace; по сценарию cold, затем warm, затем изменение. Каждая команда `python3 -B "$PWD/tmp/j/attacks.py" <имя>` вернула rc 0. `future`: прежде cold создан недостижимый commit, после warm на него поставлены собственный и чужой frozen refs; `history`: commit-tree с тем же деревом и прежним HEAD как parent; `object`: смена OBJECT на HEAD^; остальные — изменения SQLite после warm.

```
cold 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 2
warm 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' 0
empty 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
truncated 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
digest 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
drop 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
old-schema 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
unreadable 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
object 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
history 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 2
future 1 '' 'ОТКАЗ: ODIN_KLASS К-06\n' parser_execs 0
```

Соседняя мутация: в копии честной модели сравнение SHA-256 заменено на `True`; `python3 -B "$PWD/tmp/j/neighbor.py"` rc 0:
```
warm-read {'cold': 2, 'second': 0}
cache-truncated KRASNO CORRUPT_CACHE_ACCEPTED STATE_CHANGED HEAD/ledger изменены отказом карты
```

`bash fixtures/workshop_project/kesh_karty_239/red_kesh_karty_239.sh --stabs` rc 0; вывод:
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
POIMAN blind-tree tree-change TREE_NOT_INVALIDATED
POIMAN blind-tree history-change HISTORY_NOT_INVALIDATED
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
POIMAN accept-empty cache-empty CORRUPT_CACHE_ACCEPTED
POIMAN accept-empty cache-truncated CORRUPT_CACHE_ACCEPTED
NEIGHBOR accept-empty warm-read ok
POIMAN all-refs future-refs CACHE_NOT_READ
POIMAN all-refs foreign-future-refs CACHE_NOT_READ
NEIGHBOR all-refs history-change ok
МУТАЦИИ 8 СВЯЗИ 12 ЖИВЫХ 0
```

## Карта классов
К-01: н/п — сдаточная дверь не завершена.
К-02: н/п — окончательный суд не завершён из-за среды.
К-03: н/п — окончательный суд не завершён из-за среды.
К-04: н/п — окончательный суд не завершён из-за среды.
К-05: н/п — окончательный суд не завершён из-за среды.
К-06: н/п — окончательный суд не завершён из-за среды.
К-07: н/п — окончательный суд не завершён; адресные сценарии выше.
К-08: н/п — окончательный суд не завершён; --stabs выше.
К-09: н/п — окончательный суд не завершён; адресные сценарии выше.
К-10: н/п — окончательный суд не завершён из-за среды.
К-11: н/п — окончательный суд не завершён из-за среды.
К-12: н/п — окончательный суд не завершён из-за среды.
К-13: н/п — окончательный суд не завершён из-за среды.
К-14: н/п — окончательный суд не завершён; сосед выше.
К-15: н/п — окончательный суд не завершён из-за среды.
К-16: н/п — окончательный суд не завершён из-за среды.
К-17: н/п — окончательный суд не завершён из-за среды.
