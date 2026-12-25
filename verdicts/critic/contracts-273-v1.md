accept
OBJECT=64a39caa5c3a5242c8f362058faad901da2b8b1b
СУД: repo=dev-harness; предмет=273; фаза=контракт v1; роль=critic; вызов=2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit273b; SHA=64a39caa5c3a5242c8f362058faad901da2b8b1b; предыдущий=Crit273a FAIL К-08; исключение=повтор по доказанному дефекту (246)

## Область и решение

Повтор ограничен доказанным дефектом Crit273a, его исправлением и зависимым регрессом. `git diff --stat 770be0275 64a39caa5` rc0: изменены только контракт и `fixtures/workshop_project/fast_ignore_scripts_273/`, production, зоны и пересечения не менялись. К-07/К-08/К-11 прежнего блока закрыты: исходный частичный production-канон теперь красный, а полный независимый эталон зелёный. Приёмка ещё не доказывает готовность production: OBJECT до реализации, ожидаемо красный. Product CI не запускался.

## Воспроизведение и соседи

В одноразовом Git-клоне `git clone --local --no-hardlinks --quiet . "$PWD/tmp/j/mut273"` rc0 изменён только канон: в разделе postgres единственная старая root-команда заменена новой, остальные не менялись. Скрипт применения:

```python
from pathlib import Path
p = Path('tmp/j/mut273/scripts/qualified_runners_259/contexts/complior-back-ci.yml')
s = p.read_text()
a=s.index('  postgres:\n'); b=s.index('\n  checks:\n',a)
old='npm ci --no-audit --no-fund'; new='npm ci --ignore-scripts --no-audit --no-fund'
assert s[a:b].count(old)==1
s=s[:a]+s[a:b].replace(old,new)+s[b:]
p.write_text(s)
print('postgres=1, old_other_jobs=',s.count(old))
```

Сырой существенный вывод (`B` — `bash fixtures/workshop_project/fast_ignore_scripts_273/red_fast_ignore_scripts_273.sh`):

```text
$ python3 -B tmp/j/critic273_original.py
postgres=1, old_other_jobs= 5
rc=0
$ nice -n 10 B --repo tmp/j/mut273
RED {"cell": "shell/canon-complete", "expected": 0, "rc": 1, "output": "", "failures": ["CANON_COMPLETE"], "effect": {"whole_document": true, "yaml_equivalent": false}}
RED {"cell": "lib/canon-complete", "expected": 0, "rc": 1, "output": "", "failures": ["CANON_COMPLETE"], "effect": {"whole_document": true, "yaml_equivalent": false}}
CELLS 60 FAILURES 14
rc=1
$ # В tmp/j/mut273, B --regression-v3
REGRESSION_CANON_REFUSED [{"cell": "static/canon-complete", "expected": 0, "rc": 1, "output": "", "failures": ["CANON_COMPLETE"], "effect": {"whole_document": true, "yaml_equivalent": false}}, ...]
rc=1
```

Многоточие обозначает явно опущенный длинный manifest. Обе `canon-root-postgres` зелёные; оставшиеся пять root-клеток и обе `canon-yaml-equivalent` красные. Адресная соседняя атака `python3 -B tmp/j/critic273_mutations.py` rc0 вызывала `canon.evaluate` непосредственно на независимом pinned эталоне с отдельными изменениями YAML (не полный запуск CLI): каждое из шести «флаг только в этом job» красит пять остальных `canon-root-*`, `canon-complete` и `canon-yaml-equivalent` на обеих дверях; каждое из шести «флага нет только в этом job» красит адресную root-клетку и обе whole-document клетки. Семь команд, `-- --ignore-scripts`, `npm install`, `--ignore-scripts=false`, переименование job и перестановка шагов красны по `CANON_COMPLETE`; первые три неверные команды и переименование дополнительно краснят адресный root. Полный эталон и YAML с иной сериализацией дали `[]`. Перестановка шагов здесь не YAML-эквивалент: И1 требует равенства исторической упорядоченной структуры.

Независимый oracle `canon.py:11-35` перечисляет шесть адресов и получает снимок по фиксированному `catalog.BASE`; фактические шесть root-команд в историческом `scripts/qualified_runners_259/contexts/complior-back-ci.yml` соответствуют адресам. `verify.py:258-269` фиксирует oracle до проверяемой установки; `regression.py:73-90` не использует проверяемый документ как эталон. Исходный contexts manifest считывается до fixture-подмены и сравнивается по binding-полям. Отдельного `PINNED_CONTEXTS`/хэша в этом manifest нет; сравниваются реальные source/runner/dependencies и другие binding-поля. Байты production runner registry вне новой зоны остаются названным в контракте остатком. `--model` запускает настоящие обе done CLI и реальный npm/lane, а не заглушку, принимающую любой вход.

## Фактические двери

Все тяжёлые вызовы последовательно, `nice -n 10`, TMPDIR внутри своей копии, `PYTHONDONTWRITEBYTECODE=1`, указанный shellcheck, бюджет сдачи 2400/900. Формальные двери `check_spec_ready`, `check_provodka --grammar`, `check_threat_model`, `check_precision_gate`, `check_ceilings`, `check_predposylki`, B `--catalog`, `--sintaksis`: каждая rc0. Сырые ключевые итоги:

```text
$ nice -n 10 bash scripts/check_sdacha.sh . contracts/273-fast-ignore-scripts-v4.md --run
СДАЧА: лист зелёный (двери=15 карта=17/17 дельта=3)
rc=0
$ nice -n 10 B --model
CELLS 60 FAILURES 0
rc=0
$ nice -n 10 B --repo .
CELLS 60 FAILURES 42
rc=1
$ nice -n 10 B --regression-v3 --reference
REGRESSION_V3_CELLS 128 FAILURES 0 []
rc=0
$ nice -n 10 B --forward
FORWARD_UNCHANGED True
rc=0
$ nice -n 10 bash fixtures/workshop_project/fast_ignore_scripts_273/check_context.sh
FROZEN_SOURCES 159 INTERSECTIONS 389 PINNED_TAGS 467
rc=0
$ nice -n 10 bash fixtures/workshop_project/fast_ignore_scripts_273/check_context.sh --future-refs
FROZEN_SOURCES 159 INTERSECTIONS 389 PINNED_TAGS 467
OWN_FUTURE_REF True FOREIGN_FUTURE_REF True
rc=0
```

`check_sdacha` отдельно исполнял `--repo . --before-implementation` и сверял точное множество BEFORE_RED, а не только число. В сыром `--repo .` причины включают `CANON_BYTES`, `CANON_ROOT_COMMAND`, `CANON_COMPLETE` и реально наблюдаемые `INSTALL_EXECUTED`/изменение runner и результата lane; это ожидаемое состояние до реализации, не отказ инструмента. Стаб-связи определены в `catalog.LINKS`/`canon.links` по коду, а не прозой контракта (Н-39). Отдельный `nice -n 10 B --stabs` rc0:

```text
STAB no-flag CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB shell-only CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB lib-only CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB after-separator CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB npm-install CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB env-override CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB swallow-rc CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB partial-postgres CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB partial-last CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB partial-first-3 CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB missing-root-harness-fixtures CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB missing-root-arch CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB missing-root-backend CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB missing-root-postgres CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB missing-root-checks CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB missing-root-runtime-r0 CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB extra-root CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB last-after-separator CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB last-npm-install CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB manifest-runner-pin CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB manifest-context-binding CONTROL True NAMED_RED True HONEST_NEIGHBOR True
ZHIVYH 0
```

## Будущие refs и остаток

СОВЕТ contracts/273-fast-ignore-scripts-v4.md:56 — `--forward` исправлен относительно первого вердикта лишь частично: `verify.py:365-377` добавляет refs в Git установки `target`, но `evaluate` создаёт отдельный `world.world`, а CLI вызывается с `--repo`/аргументом `w['root']`; tags на установке не являются tags проверяемого candidate repo. При этом номера новых tags — 273/999, номер candidate — 777. Поэтому само `FORWARD_UNCHANGED True` не свидетельствует, что candidate subject видел будущие refs. Это замечание к тесту при честном production, по `judges.policy.testFinding=residual` — ОСТАТОК architect, ловец reviewer, не блок.

Независимо выполнена атака настоящим Git: одна fixture-installation, для каждой двери один candidate world/H и неизменные входы; после первого вызова удалён только созданный done tag, через `git commit-tree` создан будущий потомок, на него в candidate repo поставлены `frozen/contracts/777/99` и чужой `frozen/contracts/999/99`, затем повторён тот же CLI. Не изменены HEAD, код, API, файлы и lane. `nice -n 10 python3 -B tmp/j/critic273_future_same.py` rc0; существенный сырой вывод:

```text
WORLD shell head 567f8906f297c92549838e6329efa9f993d88b06 future 867fa2d216f039af629ea2a12860e820d3e15870 refs frozen/contracts/777/99
frozen/contracts/999/99 npm_rc 0 lane_rc 0
RESULT shell {"before": {"rc": 0, "stdout": "v1\n", "stderr": "", "tagtype": "tag", "tag_commit": "567f8906f297c92549838e6329efa9f993d88b06", "head": "567f8906f297c92549838e6329efa9f993d88b06", "unchanged_files": true, "added_refs": ["409b0a250f47a43f041d767f40711ffdb5786dcd refs/tags/done/contracts/777/1"]}, "after": {"rc": 0, "stdout": "v1\n", "stderr": "", "tagtype": "tag", "tag_commit": "567f8906f297c92549838e6329efa9f993d88b06", "head": "567f8906f297c92549838e6329efa9f993d88b06", "unchanged_files": true, "added_refs": ["3f319984daceaa4a87212531283b99c97dd83c13 refs/tags/done/contracts/777/1"]}}
WORLD lib head a93aae9638d8aa2e498e167ed0e15960a7eb6ef7 future e7c1bd77cf5fe92023b64b90b0385173368837b1 refs frozen/contracts/777/99
frozen/contracts/999/99 npm_rc 0 lane_rc 0
RESULT lib {"before": {"rc": 0, "stdout": "v1\n", "stderr": "", "tagtype": "tag", "tag_commit": "a93aae9638d8aa2e498e167ed0e15960a7eb6ef7", "head": "a93aae9638d8aa2e498e167ed0e15960a7eb6ef7", "unchanged_files": true, "added_refs": ["0a954125d25645866f5f2b7c4cd15071ae7c859b refs/tags/done/contracts/777/1"]}, "after": {"rc": 0, "stdout": "v1\n", "stderr": "", "tagtype": "tag", "tag_commit": "a93aae9638d8aa2e498e167ed0e15960a7eb6ef7", "head": "a93aae9638d8aa2e498e167ed0e15960a7eb6ef7", "unchanged_files": true, "added_refs": ["f6c527012be3238a4e00fcf2b12474b302ac29cf refs/tags/done/contracts/777/1"]}}
```

SHA annotated tag объекта различается из-за времени создания; предметный эффект — тот же единственный annotated done tag на том же H. Равный `creatordate` отдельно не испытывался; эта атака не выдаётся за проверку пограничного времени снимка.

## Карта классов

К-01: чисто — `check_sdacha --run`, grammar, precision, threat и остальные формальные двери rc0.
К-02: чисто — без изменений с вызова 1, вход: вердикт Crit273a и предмет контракта.
К-03: чисто — `--regression-v3 --reference` rc0, 128/0; мутант отказан.
К-04: чисто — без изменений с вызова 1, вход: diff ограничен контрактом и батареей.
К-05: чисто — команды изменённой приёмки и лист сдачи, rc приведены выше.
К-06: н/п — без изменений с вызова 1; инъекция отказа среды не запускалась.
К-07: чисто — независимый model 60/0 и partial-postgres 60/14.
К-08: чисто — шесть отдельных неполных замен и `--stabs` 21/0.
К-09: чисто — новые ветви canon проверены соседями выше; прочее без изменений с вызова 1.
К-10: чисто — самостоятельная проверка будущих refs на обеих CLI; остаток `--forward` выше.
К-11: чисто — `canon.expected`, фиксированный BASE, исходный manifest и regression до подмены.
К-12: чисто — без изменений с вызова 1, вход: YAML safe_load и pinned снимок.
К-13: н/п — без изменений с вызова 1; отдельная проверка секретов не запускалась.
К-14: чисто — модель и иная YAML-сериализация зелёные; порядок шагов является частью И1.
К-15: чисто — `--catalog` rc0, 60 клеток, 21 стаб, 42 BEFORE_RED; наблюдены 60/42 и 60/0.
К-16: чисто — без изменений с вызова 1, вход: модель угроз и класс риска контракта.
К-17: н/п — без изменений с вызова 1; станционная квалификация, не операция продукта.

## Модельный след

```text
$ bash scripts/models_actual.sh --tsv --bind --session Crit273b
critic	openai-codex/gpt-6.1-terra	allowed	Crit273b	64a39caa5c3a5242c8f362058faad901da2b8b1b
critic	openai-codex/gpt-6.1-terra	allowed	Crit273b	64a39caa5c3a5242c8f362058faad901da2b8b1b
rc=0
```
