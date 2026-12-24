FAIL
OBJECT=770be0275c9001c9a609e9652ab73fb4c23b5926
СУД: repo=dev-harness; предмет=273; фаза=контракт v1; роль=critic; вызов=1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit273a; SHA=770be0275c9001c9a609e9652ab73fb4c23b5926; предыдущий=-

## К-08 · Неполное обновление production-канона проходит приёмку

БЛОКИРУЕТ contracts/273-fast-ignore-scripts-v4.md:30 — приёмка не различает неполную замену root npm-команд в production-каноне.
КЛАСС: К-08
ОБЯЗАТЕЛЬСТВО: И1 требует, чтобы все root `npm ci` в файле канона использовали `npm ci --ignore-scripts --no-audit --no-fund`. `--repo .` после реализации должен доказать готовность, а не только правильность postgres-проекции.
ОБХОД: в одноразовом собственном Git-клоне изменён реальный `scripts/qualified_runners_259/contexts/complior-back-ci.yml` только в job `postgres`: старая root-команда заменена на новую, пять прежних root-команд в других job оставлены без флага. Это не добавленный произвольный запрет: вход — существующий закоммиченный канон с шестью root-командами (строки 67, 118, 150, 225, 260, 380); источник механизма — операция эталона `replace_root_commands` в `fixtures/workshop_project/fast_ignore_scripts_273/verify.py:44-50`, которая заменяет все вхождения. Её изменение ограничением одного job оставляет production в прямом противоречии И1. При этом `B --repo tmp/mut` rc0, `CELLS 40 FAILURES 0`; `B --regression-v3` в этом клоне rc0, `REGRESSION_V3_CELLS 128 FAILURES 0 []`. Первые команды критериев `--model`/`--stabs` исполняют закреплённый эталон, а не проверяют все root-команды предъявленного production. Это именно нарушающий инвариант production-кандидат, не замечание только к тесту при честной реализации; residual-политика 229 не переводит его в совет.

СОСТОЯНИЕ: одноразовый клон создан `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"`; никаких файлов настоящего production в судейском дереве не менял. В нём применена операция ниже (однократная запись файла в клоне):

```python
from pathlib import Path
p = Path('tmp/mut/scripts/qualified_runners_259/contexts/complior-back-ci.yml')
s = p.read_text()
a = s.index('  postgres:\n')
b = s.index('\n  checks:\n', a)
section = s[a:b]
old = 'npm ci --no-audit --no-fund'
assert section.count(old) == 1
s = s[:a] + section.replace(old, 'npm ci --ignore-scripts --no-audit --no-fund') + s[b:]
p.write_text(s)
print('postgres=1, old_other_jobs=', s.count(old))
```

НАБЛЮДЕНИЕ, сырой существенный вывод реально выполненных команд:

```text
$ python3 -B tmp/mutate273.py
postgres=1, old_other_jobs= 5
rc=0

$ nice -n 10 bash fixtures/workshop_project/fast_ignore_scripts_273/red_fast_ignore_scripts_273.sh --repo tmp/mut
GREEN {"cell": "shell/canon", "expected": 0, "rc": 0, "output": "v1\n", "failures": [], ...}
GREEN {"cell": "lib/canon", "expected": 0, "rc": 0, "output": "v1\n", "failures": [], ...}
CELLS 40 FAILURES 0
rc=0

$ # в tmp/mut, TMPDIR внутри судейской копии
$ nice -n 10 bash fixtures/workshop_project/fast_ignore_scripts_273/red_fast_ignore_scripts_273.sh --regression-v3
LEGACY_271_REFUSED True [...]
REGRESSION_V3_CELLS 128 FAILURES 0 []
rc=0
```

Многоточия обозначают опущенные длинные строки прогонов, а не дословный полный вывод; все 40 и 128 строк соответственно наблюдались зелёными. Механизм: `verify.py:56-60` извлекает только `jobs.postgres.steps`; `regression.py:87-89` загружает проверяемый файл как свой канон. Исправление автору: независимым от проверяемого файла ожиданием проверять все root-команды канона и сохранять различающую красную мутацию частичного обновления; честный полностью обновлённый канон и прежний `.architecture --prefix` должны оставаться зелёными. Это свойство, не требование конкретного парсера.

## Результаты входных дверей

Сдаточный лист перезапущен первым на OBJECT в своей копии, TMPDIR=`$PWD/tmp/j`, с указанным валидатором и бюджетом:

```text
$ nice -n 10 bash scripts/check_sdacha.sh . contracts/273-fast-ignore-scripts-v4.md --run
СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=0)
rc=0
$ nice -n 10 bash scripts/check_precision_gate.sh . contracts/273-fast-ignore-scripts-v4.md
OK
rc=0
$ bash fixtures/workshop_project/fast_ignore_scripts_273/red_fast_ignore_scripts_273.sh --project-workflow tmp/mut/scripts/qualified_runners_259/contexts/complior-back-ci.yml
{"path": "tmp/mut/scripts/qualified_runners_259/contexts/complior-back-ci.yml", "command": "npm ci --ignore-scripts --no-audit --no-fund", "ready": true}
rc=0
```

Последняя команда по контракту проверяет именно postgres внешнего проекта, поэтому сама по себе не является отдельным блоком. Лист включает 13 дверей, в том числе model/stabs/before и reference-регрессию; их отдельный сырой вывод этим запуском не публиковался. После доказанного блока и в соответствии с заданием об остановке на блокере остальные индивидуальные тяжёлые атаки и baseline-прогоны не заявляются выполненными. В частности, равенство creatordate на настоящем Git отдельно не испытывалось. Продуктовый CI — NOT_RUN.

ОСТАТОК architect/reviewer: `verify.py` в `--forward` создаёт теги в одной fixture-installation, но затем вызывает `run_cells`, которая создаёт другую установку через `trusted.installation` и копирует каталоги без `.git`; поэтому именованный `FORWARD_UNCHANGED` сам по себе не доказывает проверку субъекта в окружении добавленных refs. Это замечание к тесту, а не установленный production-дефект; `judges.policy.testFinding=residual`.

Наблюдение по npm 11.17.0: `npm/lib/commands/ci.js:48,113-125` связывает root lifecycle с `ignoreScripts`, arborist `rebuild.js:147-163` обходит preinstall/prepare/install/postinstall при этом флаге, `reify.js:244-247` — dependency hooks. Это подтверждает выбранный механизм в названной версии, не заменяя реального продуктового CI.

## Карта классов

К-01: чисто — `check_sdacha.sh ... --run`, rc0; `check_precision_gate.sh`, rc0.
К-02: чисто — вход: задания architect R-1291 и контракт §Предмет; внешняя правка вынесена из станции.
К-03: чисто — вход: замороженный 259/3 и явная миграция в контракте, сдаточная reference-регрессия rc0.
К-04: чисто — вход: строки ЗОНА контракта, production-канон в зоне implementer.
К-05: чисто — вход: команды приёмки контракта и зелёный сдаточный лист.
К-06: н/п — отдельная инъекция отказа среды не запускалась после блока.
К-07: блок — неполное обновление production-канона проходит приёмку.
К-08: блок — неполное обновление production-канона проходит приёмку.
К-09: н/п — исчерпывающий перебор входов не выполнялся после блока.
К-10: чисто — вход: `verify.py:184-244`, наблюдение выхода, эффектов и тега.
К-11: блок — ожидание полного production-канона не проверяет все root-команды.
К-12: чисто — вход: YAML `safe_load`, Git и npm в `verify.py`.
К-13: н/п — отдельная проверка секретов после блока не выполнялась.
К-14: чисто — вход: чистые и yaml-equivalent клетки при прогоне мутанта зелёные.
К-15: чисто — `B --repo tmp/mut`: 40/0; `--regression-v3`: 128/0.
К-16: чисто — вход: класс рисковый и §Модель угроз, внешний CI назван остатком.
К-17: н/п — заявлена станционная квалификация, не новая операция модели продукта.

## Модельный след

```text
$ bash scripts/models_actual.sh --tsv --bind --session Crit273a
critic	openai-codex/gpt-6.1-terra	allowed	Crit273a	770be0275c9001c9a609e9652ab73fb4c23b5926
critic	openai-codex/gpt-6.1-terra	allowed	Crit273a	770be0275c9001c9a609e9652ab73fb4c23b5926
rc=0
```

Попытка адресно передать блок `agent://Main` отказана write-guard Н-85 («внутренний URI непиннованной сессии запрещён»); носитель решения — этот вердикт.
