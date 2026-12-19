FAIL
OBJECT=58bad704eb178a9f1579cda9cf690f8c3307a3f7
СУД: repo=dev-harness; предмет=130; фаза=реализация v2; роль=adversary; вызов=1; сессия=Adversary130v2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=58bad704eb178a9f1579cda9cf690f8c3307a3f7; предыдущий=нет

## БЛОКИРУЕТ — пропуск второго настоящего файла из-за цитирования Git

ОБЯЗАТЕЛЬСТВО: contracts/130-teg-posle-teksta.md, инвариант 4: ровно один файл `<dir>/<NNN>-*.md` в выбранной раскладке; два настоящих файла — отказ n=2 до обмена. Исключение действует только на точный draft. Задание явно включает перевод строки в имени.

СОСТОЯНИЕ: в Git-коммите под тегом и main цели находятся два обычных файла `contracts/130-main.md` и `contracts/130-evil\n.md` (буквальный LF в имени; не draft), а также `verdicts/critic/contracts-130-v1.md` с `accept`. Это допустимые имена Git и вход `gitw push` из договора. Это не мутация production: предмет — неизменённый OBJECT. Изолированная локальная bare-цель и клиент, никакого push на origin проекта.

КЛАСС ПРИЧИНЫ: scripts/gitw_teg_130.sh:79, 87–101 читает построчный `git ls-tree --name-only` без `-z`; Git цитирует имена с LF, начиная строку с кавычки, поэтому проверка `^contracts/130-...` не узнаёт второй файл. Дефект существовал до v2, но обязательство 130/1 явно сохранено в v2 и именованный вход включён в предмет суда.

НАБЛЮДЕНИЕ, сырой существенный вывод (`python3 tmp/j/name_probe.py`, rc 0; код воспроизведения ниже):
```
$ git add -A                         rc 0
$ git commit -m 'two contracts'      rc 0
 3 files changed, 3 insertions(+)
 create mode 100644 "contracts/130-evil\n.md"
 create mode 100644 contracts/130-main.md
 create mode 100644 verdicts/critic/contracts-130-v1.md
$ git push origin main               rc 0
$ git tag frozen/contracts/130/1     rc 0
$ git ls-tree --name-only HEAD -- contracts/  rc 0
"contracts/130-evil\n.md"
contracts/130-main.md
$ bash <OBJECT>/scripts/gitw push origin refs/tags/frozen/contracts/130/1  rc 0
 * [new tag] frozen/contracts/130/1 -> frozen/contracts/130/1
$ git --git-dir <isolated-target> show-ref refs/tags/frozen/contracts/130/1  rc 0
73ebb96254362d8d791d12e5843a74ec26e9084b refs/tags/frozen/contracts/130/1
```
Ожидался rc 1 с `под тегом файлов contracts/130-*.md: 2 (нужен ровно один)` и отсутствие тега на цели. Закрывающее свойство: идентификация и счёт полных Git-путей без потерь независимо от Git quoting и разделителей в имени; проверка и n=0, и n=2 и состояния цели, не только текущего примера.

Самодостаточное воспроизведение в одноразовой собственной директории (в Python переменная `subject` — абсолютный путь к копии OBJECT; запись только в `scratch`):
```python
import os, subprocess, tempfile
subject = os.path.abspath('tmp/j/candidate')  # checkout OBJECT
scratch = tempfile.mkdtemp(dir=os.path.abspath('tmp/j'))
bare = scratch + '/target.git'; client = scratch + '/client'
def run(*a, cwd=None, env=None):
    p = subprocess.run(a, cwd=cwd, env=env, text=True, stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
    print('$', repr(a), 'rc', p.returncode, p.stdout, flush=True)
run('git','init','--bare','-b','main',bare)
run('git','clone',bare,client)
run('git','config','user.name','fixture',cwd=client)
run('git','config','user.email','fixture@local',cwd=client)
os.makedirs(client+'/contracts'); os.makedirs(client+'/verdicts/critic')
open(client+'/contracts/130-main.md','w').write('contract\n')
open(client+'/contracts/130-evil\n.md','w').write('second contract\n')
open(client+'/verdicts/critic/contracts-130-v1.md','w').write('accept\n')
run('git','add','-A',cwd=client); run('git','commit','-m','two contracts',cwd=client)
run('git','push','origin','main',cwd=client)
run('git','tag','frozen/contracts/130/1',cwd=client)
run('git','ls-tree','--name-only','HEAD','--','contracts/',cwd=client)
env=os.environ.copy(); env['GIT_EXCHANGE_GUARD_CANONICAL']=bare
run('bash',subject+'/scripts/gitw','push','origin','refs/tags/frozen/contracts/130/1',cwd=client,env=env)
run('git','--git-dir',bare,'show-ref','refs/tags/frozen/contracts/130/1')
```

## Мутации production

Одноразовый отдельный клон OBJECT, каждая мутация независимо от исходника; после каждой следующая строилась заново из OBJECT. `B --repo <clone> --seed 7`, B = `bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh`. Ниже все строки расхождений и итог; `To ...` — начало stderr успешного push (пути временных миров опущены).

| Мутация (замена в `judge_tag`) | rc | Наблюдение |
|---|---:|---|
| a: удалить проверку числа k ≥ 2, оставить regex формы | 1 | c57, c58: `publish rc=0, ожидался 1`; 65/67 |
| b: убрать `^` и `$` только из regex исключения draft | 0 | 67/67 |
| c: fallback при пустом списке ИЛИ единственном корневом точном draft | 1 | c65: `publish rc=0, ожидался 1`; 66/67 |
| d: разрешить `.bak` в regex исключения draft | 0 | 67/67 |
| e: исключить любой `${nnn}-*-draft.md` | 1 | c54, c57, c58: `publish rc=0, ожидался 1`; 64/67 |
| f: выполнять исключение только при пустом `pre` | 1 | c61: `publish rc=1, ожидался 0` (n=2); c63: `publish rc=0, ожидался 1`; 65/67 |

Зелёные b и d не предъявляются блоком: следующий независимый точный regex исходного множества `^${pre_re}${dir}/${nnn}-[^/]+\.md$` всё равно исключает пути с лишним префиксом/суффиксом и `.md.bak`. Удаление якорей только на первом фильтре и расширение исключения до `.bak` на наблюдаемом множестве не меняют счётчик. Для доказательства дефектной проверки нужны достижимый вход и ошибочный эффект; одних зелёных семантически нейтральных замен недостаточно.

## Прочие измерения

- Позитивный контроль: `B --repo . --seed 7` rc 0, `ИТОГ 130 (продукт): клеток 67, сошлось 67, расхождений 0`; c49–c67 все `СОШЛОСЬ`.
- `bash fixtures/workshop_project/teg_posle_teksta_130/check_v2.sh --batteries` rc 0, `CHECK_V2 mismatches 0`: включает каталог CELLS 67 STABS 48, модель seed 7/42 67/67, стабы seed 7/42 48/48, legacy product 48/48, legacy stabs 29/29, полный product 67/67, неизвестная клетка rc 2. Стабы всегда-допуск/всегда-отказ пойманы c02/c01; n=0 c51 и c63 пойманы s35 и s47; s03 (`имя вместо blob`) пойман c03, s46 (`чужой префикс вердикта`) — c61, s48 (раннее исключение draft) — c65. Это позитивный контроль модели, не доказательство отсутствия блокирующего production-дефекта выше.
- Исторический контроль `B --repo <clone checkout 6b16e2877c6f8561c67a379e53cbc8fbae6c8bd1> --seed 7` rc 1: 60/67; только c49/c51/c59/c60/c61/c63/c65, как в листе. Строка «Production после v2» совпадает с текущим замером 67/67.
- `bash fixtures/workshop_project/teg_posle_teksta_130/check_v2.sh --syntax` rc 0, три вызова validate_std rc 0, `CHECK_V2 mismatches 0`.
- `bash fixtures/gitw/red_gitw_obmen.sh` rc 0: `gitw: батарея зелёная (клетки г0-г28б + 38 стабов на своих клетках)`.
- shellcheck 0.11.0 `scripts/gitw_teg_130.sh` rc 1, SC2034 на строке 163 `rc appears unused`; заданием установлен как существовавший до v2, новой находкой не объявляется.
- `git diff --name-only 6b16e2877c6f8561c67a379e53cbc8fbae6c8bd1 OBJECT`: только `fixtures/workshop_project/teg_posle_teksta_130/SDACHA.md`, `.../check_v2.sh`, `scripts/gitw_teg_130.sh`. В зоне; `scripts/gitw` не менялся, батарея и модель не менялись (в fixtures только SDACHA и check_v2). Production-дельта — исключение draft и локальные pre/pre_re.
- Анализ источников regex: `dir` и `nnn` извлекаются только после соответствия закреплённой GRAM `(contracts|plans)/([0-9]{3})`; `pre_re` — константа пустая либо экранированная `\\.harness/`. Внедрение метасимволов через имя тега в эти переменные не достигается. Выбор pre до фильтра подтверждён c64/c65; проектные blob/accept — c66/c67; обратная смешанная раскладка c64.

ОСТАТОК: сквозная done/ленд и другие читатели NNN-*.md; К-03; консультант (R-4 контракта, вне предмета).

НЕ ПРОВЕРЕНО: отдельные live-входы с symlink/исполняемым и пустым draft, пробелом/Unicode/вложенным каталогом; отдельные атаки отсутствующего PATH-инструмента и возвращающего 127 двойника; отдельные смешанные раскладки с разнесёнными только вердиктами; live push в сетевой origin. По этим пунктам выводов об отсутствии дефектов нет. Остатки НЕ ЗАЩИЩАЕТ с ловцом adversary в контракте 130 не указаны.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adversary130v2`, rc 0, полный вывод:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary130v2	58bad704eb178a9f1579cda9cf690f8c3307a3f7
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary130v2	58bad704eb178a9f1579cda9cf690f8c3307a3f7
```
