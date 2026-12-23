FAIL
OBJECT=48a1dc115c0ae3f09271c48c656db05659debfbf
СУД: repo=dev-harness; предмет=270; фаза=контракт v1; роль=critic; вызов=1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit270a; SHA=48a1dc115c0ae3f09271c48c656db05659debfbf; предыдущий=-

БЛОКИРУЕТ contracts/270-gitw-teg-130-sibling-dir.md:33 — К-07/К-16: обязательная модель и названный настоящий хотфикс нарушают заявленный fail-closed; ограничение правки только селектором не позволяет обеспечить И3.
ОБЯЗАТЕЛЬСТВО: ошибка чтения ls-tree не даёт успешной публикации; станционный кандидат сохраняет приоритет (И2–И3).
СОСТОЯНИЕ: реальный локальный Git-мир с обеими раскладками, станционным contracts/172-text.md и станционным verdict FAIL, проектным текстом и accept. PATH-fault возвращает 128 только для первого `ls-tree ... -- contracts/`; остальные операции, включая проектный ls-tree, исполняет настоящий Git. Это явно предусмотренный И3 и разделом конформности ошибочный вход, а не утверждение о доверенности PATH в обычной эксплуатации.
НАБЛЮДЕНИЕ: Bash `mapfile ... < <(objgit ls-tree ...)` в scripts/gitw_teg_130.sh:83 не передаёт ошибку процесса в вызывающую сторону: names пуст, читается проектная раскладка, publish возвращает 0 и создаёт frozen-тег в bare origin, игнорируя станционный FAIL. Тот же результат у обязательной модели и самого хотфикса. Существующий сценарий батареи `ls-tree-error` отказывает все ls-tree подряд и потому не отличает эту ошибку от верного fail-closed.
Закрывающее свойство: успешный результат запрещён при отказе любой требуемой операции чтения дерева; адресная клетка должна отказывать именно первое чтение при сохранении работоспособности второго, проверять отказ и отсутствие публикации, а также иметь честного соседа без fault. Согласовать зону/предмет с необходимым исправлением обработки ошибки, не снимая обещанный И3 молча.

## Карта классов
К-01: чисто — вход: сдаточный лист, setup и check_sdacha --run rc0 ниже.
К-02: чисто — вход: задание R-0843 и предмет contracts/270:14–16; настоящий diff 6c88ecc0c.
К-03: чисто — вход: закреплённый источник 130/2 и зона implementer, вывод check_context ниже; изменения 045/071 исключены.
К-04: чисто — check_context --future-refs rc0, frozen 130/2 включает scripts/gitw_teg_130.sh; живых frozen refs в предоставленной копии нет.
К-05: чисто — вход: команды приёмки contracts/270:39–58.
К-06: чисто — вход: probe.py обрабатывает исключения как rc2; отказ subject Git рассматривается отдельно в блоке.
К-07: блок — модель и хотфикс публикуют при ошибке первого ls-tree.
К-08: блок — та же причина: батарея не различает отказ первого чтения от пустого результата.
К-09: чисто — вход: cases.py и worlds.py, два семейства путей и варианты station/project/both; дополнительные регэксп-мутации ниже.
К-10: чисто — вход: worlds.evaluate сравнивает полный результат и обе стороны refs, рабочее дерево и index.
К-11: чисто — вход: literal cases и expected в worlds.py до запуска publish; pinned context и будущие refs ниже.
К-12: чисто — вход: настоящие git init/tag/push и pinned source в reference.py.
К-13: н/п — секретные входы и выводы не входят в область этого предмета.
К-14: чисто — вход: station-layout и project-layout; --stabs имеет честного соседа для каждого стаба.
К-15: чисто — вход: cases.py 22 случая × 2 варианта, stabs.py семь связей; сдаточная дверь rc0.
К-16: блок — заявленный отказ на ошибке ls-tree не исполняется, см. блок выше.
К-17: н/п — станционный Git-гард, новых продуктовых схем или операций не заявлено.

## Воспроизведение блока
В своей копии выполнено `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"` и `git show 6c88ecc0cc456099ccf0ebb9caba756799ed9afc -- scripts/gitw_teg_130.sh | git -C "$PWD/tmp/mut" apply`, rc0. Код следующей пробы (`tmp/fault-priority270.py`) использует существующий worlds.evaluate и только подменяет вход и fault, не guard:
```python
import sys
from pathlib import Path
sys.path.insert(0, str(Path.cwd() / 'fixtures/workshop_project/gitw_teg_sibling_dir_270'))
import cases, worlds
from dataclasses import replace
cases.CASES['ls-tree-error'] = replace(cases.CASES['ls-tree-error'], layout='both', outcome='publish')
original_put = worlds.put
def put(repo, path, text):
    if path == 'verdicts/critic/contracts-172-v1.md': text = 'FAIL\n'
    original_put(repo, path, text)
worlds.put = put
def fault(src, dst):
    Path(dst).write_text('''#!/usr/bin/env bash
for arg in "$@"; do
  if [[ "$arg" == contracts/ ]]; then exit 128; fi
done
exec "${FIXTURE_REAL_GIT:?}" "$@"
''')
worlds.shutil.copyfile = fault
print(worlds.evaluate('ls-tree-error/contracts', Path.cwd() / 'tmp/mut/scripts'))
```
`env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 python3 tmp/fault-priority270.py` rc0, полный вывод:
```
(True, [], {'rc': 0, 'stdout': '', 'stderr': 'To /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/td02643880/m/tmp/j/teg270-r4heuaq6/origin.git\n * [new tag]         frozen/contracts/172/1 -> frozen/contracts/172/1\n'})
```
`True` здесь означает совпадение с намеренно установленным для демонстрации ожиданием ошибочной публикации; worlds.evaluate также сверил обе стороны refs, index и рабочие файлы. Отдельно та же проба только с проектной раскладкой проведена на reference.materialize и на хотфиксе: обе вернули rc0 и создали тег, что нарушает И3 независимо от приоритета.

## След и проверки
`bash scripts/models_actual.sh --tsv --bind --session Crit270a` rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit270a	48a1dc115c0ae3f09271c48c656db05659debfbf
critic	openai-codex/gpt-6.1-terra	allowed	Crit270a	48a1dc115c0ae3f09271c48c656db05659debfbf
```
Начальный setup на доставленном detached HEAD rc1 `JUDGE_OBJECT_MISMATCH`; `git switch wip/270/critic` и повтор setup rc0, OBJECT совпал.

`nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=900 bash scripts/check_sdacha.sh . contracts/270-gitw-teg-130-sibling-dir.md --run` rc0:
```
СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=0)
```
Этот лист повторно запускает model, stabs, repo-before-exact, catalog, syntax, context, future-refs и названные двери формы; зелёный лист не устраняет доказанное нарушение модели.

`nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh --stabs` rc0, полный вывод:
```
STAB whole-directory-empty sibling-product-dir/contracts CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB whole-directory-empty sibling-product-dir/plans CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB always-project station-priority/contracts CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB always-project station-priority/plans CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB any-markdown sibling-other-number/contracts CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB any-markdown sibling-other-number/plans CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB skip-blob project-stale-blob/contracts CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB skip-blob project-stale-blob/plans CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB skip-verdict project-no-verdict/contracts CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB skip-verdict project-no-verdict/plans CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB project-verdict-at-root project-layout/contracts CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB project-verdict-at-root project-layout/plans CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB ignore-duplicates project-duplicate/contracts CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STAB ignore-duplicates project-duplicate/plans CONTROL True NAMED_RED True HONEST_NEIGHBOR True
ZHIVYH 0 LIVE []
```
`check_context.sh --future-refs` rc0:
```
FUTURE_REFS_UNCHANGED PINNED_SOURCE_CONTROL_RED
FROZEN_SOURCES 158 INTERSECTIONS 378 PINNED_TAGS 463
SOURCE frozen/contracts/130/2 6b16e2877c6f8561c67a379e53cbc8fbae6c8bd1 contracts/130-teg-posle-teksta.md 2a8c4e2d1ea36df61a582098a15fc64995b129bdb886fd4695815e5cd2fc504a
ЗОНА implementer: scripts/gitw_teg_130.sh scripts/gitw
```
Проба context.py создаёт в клоне Git новые refs frozen/contracts/270/999 и frozen/contracts/999/999 и повторяет census по закреплённым OID. Текущая копия не содержит локальных frozen-тегов (`git for-each-ref ...` rc0, пусто); независимое сравнение с живыми тегами поэтому недоступно, pin-объекты проверяет context. Наличие или отсутствие меток в копии не объявляется контрпримером.

## Мутации селектора
`python3 tmp/mutations270.py` rc0; в одноразовом клоне по очереди изменён только regex настоящего хотфикса, после каждой мутации запущен B --repo tmp/mut. Сырые итоговые строки:
```
MUTANT no-start-anchor rc 0
CELLS 44 FAILURES 0
MUTANT no-end-anchor rc 1
CELLS 44 FAILURES 2
MUTANT cross-directory rc 0
CELLS 44 FAILURES 0
MUTANT no-number rc 1
CELLS 44 FAILURES 2
```
Удаление `$` краснит sibling-extension/contracts и /plans; удаление номера — sibling-other-number/contracts и /plans, `ERRORS outcome,local-refs,remote-refs`, subject rc1 «файлов 0». Зелёные мутации не объявляются блоком: использованный `ls-tree` не рекурсивен, а каждый возвращённый путь уже имеет заданный начальный префикс; достижимого нарушения от этих двух изменений не предъявлено. Инверсия приоритета и прежняя проверка пустоты непосредственно предъявлены стабы автора выше.

Остаток: доверенность Git/PATH и origin за пределом модели угроз; использованный PATH-fault — диагностическая проверка явно обещанного И3, не атака на доверенную установку.

Прямой `B --repo .` до правки: rc1, `CELLS 44 FAILURES 8`; красны ровно четыре sibling-класса на contracts и plans, каждый с причиной `под тегом файлов ...: 0`. Остальные 36 клеток зелёные.
