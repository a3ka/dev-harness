FAIL
OBJECT=56e33d8206b413c0963a3e7d79436bf941cfe7ad

Суд: предмет 250, critic, вызов 1/2; сессия Crit250a. Запись СУД и независимость сверяются оркестратором согласно заданию; строка учёта в копию не передана. Предмет и батарея закоммичены в OBJECT.

## Находка

БЛОКИРУЕТ contracts/250-perepis-ustojchivost.md:41 — обязательная модель молча теряет допустимые имена авторов зон. КЛАСС: К-09.
ОБЯЗАТЕЛЬСТВО: И2 требует для каждого нового не-судейского пути зоны при пересечении с 235 отказа rc1 с ref и путём, если адресная строка отсутствует. По строкам 52–53 обязательная честная модель должна воплощать это свойство.
СОСТОЯНИЕ: в отдельном Git-мире после снимка создан `frozen/contracts/812/1`, его блоб содержит `ЗОНА Alex Smith: scripts/check_closed_subject.sh` без ПЕРЕСЕЧЕНИЕ. Это поддерживаемый вход: scripts/lib_zones.sh:159–170 принимает непустое имя автора с пробелами и без табуляции, а исходная предметная операция census в fixtures/workshop_project/zakryt_spawn_235/context.py:49–54 разбирает любую строку `ЗОНА `, не ограничивая имя. Обязательная модель заменяет её на `re.findall(r'^ЗОНА ([A-Za-z0-9_-]+): (.+)$', ...)` (fixtures/workshop_project/perepis_ustojchivost_250/build.py:39), поэтому пропускает строку целиком.
НАБЛЮДЕНИЕ: после успешного `--write` ordinary check обязательной модели вернула rc0, пустой stderr и прежние 2 источника/2 пересечения вместо rc1. Это дефект самой предъявленной обязательной модели, а не только замечание о тесте при честном production. Критерий `--model` при этом не содержит этого случая.
ОБХОД: неизменённая обязательная модель и батарея проходят предъявленную проверку, хотя реально опубликованный конформный новый frozen с таким именем автора и необъявленным пересечением пропускается.
СВОЙСТВО ЗАКРЫТИЯ: обязательная модель и различающая проверка охватывают допустимую грамматику имён авторов без молчаливой потери зоны; необъявленное пересечение отказывает с адресной причиной, сосед с правильной адресной строкой проходит. Способ реализации не предписывается.

## Доказательство атаки

`env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 GIT_CEILING_DIRECTORIES="$PWD/tmp" PYTHONDONTWRITEBYTECODE=1 python3 -B "$PWD/tmp/attack250.py"` → rc0. Скрипт в одноразовом каталоге `tmp` импортировал `build` и `probe`, строил модель из BASE, делал Git init, freeze 018/1 и 235/1 на `scripts/check_closed_subject.sh`, исполнял модель с `--write`, затем записывал `contracts/812-world.md` с единственной строкой зоны `ЗОНА Alex Smith: scripts/check_closed_subject.sh`, коммитил и ставил тег 812/1 и снова вызывал ordinary CLI. Сырой вывод:

```
MUTANT always-green bad_accepted_by_battery= False bad_rc= 0 honest_neighbor= True neighbor_rc= 0
MUTANT ignore-new bad_accepted_by_battery= False bad_rc= 0 honest_neighbor= True neighbor_rc= 0
MUTANT count-only bad_accepted_by_battery= False bad_rc= 0 honest_neighbor= True neighbor_rc= 0
BASE write rc 0 out 'FROZEN_SOURCES=2 INTERSECTIONS=2\n' err ''
FUTURE undeclared multiword author rc 0 out 'FROZEN_SOURCES=2 INTERSECTIONS=2\n' err ''
```

Содержимое одноразового `tmp/attack250.py` для воспроизведения:

```python
import sys,tempfile
from pathlib import Path
sys.path.insert(0,str(Path.cwd()/'fixtures/workshop_project/perepis_ustojchivost_250'))
import build,probe
base=probe.baseline(); honest=build.model(base)
for mutant in ('always-green','ignore-new','count-only'):
    source=build.model(base,mutant)
    bad,detail=probe.cell(source,build.LINKS[mutant][0]); good,neigh=probe.cell(source,build.LINKS[mutant][1])
    print('MUTANT',mutant,'bad_accepted_by_battery=',bad,'bad_rc=',detail['rc'],'honest_neighbor=',good,'neighbor_rc=',neigh['rc'],flush=True)
with tempfile.TemporaryDirectory(dir=Path.cwd()/'tmp',prefix='attack250-') as d:
    root=Path(d); probe.git(root,'init','-q','--template='); probe.put(root,build.SUBJECT,honest)
    zone='scripts/check_closed_subject.sh'
    probe.freeze(root,'018','1',zone); probe.freeze(root,'235','1',zone)
    cmd=['python3','-B',root/build.SUBJECT]
    result=probe.run(cmd+['--write'],root); print('BASE write rc',result.returncode,'out',repr(result.stdout.decode()),'err',repr(result.stderr.decode()),flush=True)
    probe.put(root,'contracts/812-world.md','# contract\nЗОНА Alex Smith: '+zone+'\n')
    probe.git(root,'add','--','contracts/812-world.md'); probe.git(root,'commit','-qm','future contract'); probe.git(root,'tag','frozen/contracts/812/1')
    result=probe.run(cmd,root); print('FUTURE undeclared multiword author rc',result.returncode,'out',repr(result.stdout.decode()),'err',repr(result.stderr.decode()),flush=True)
```

Три мутации — самостоятельные вызовы `build.model(BASE, mutant)` и `probe.cell` для входов `build.LINKS`; `bad_accepted_by_battery=False` значит различающая клетка красная при rc0 мутанта, честный сосед зелёный. Это не мутация для описанного выше дефекта модели: там исполнена сама обязательная модель.

## Карта классов

К-01: чисто — `check_sdacha.sh --run` rc0; `check_precision_gate.sh` rc0.
К-02: чисто — вход задания и contracts/250:9–35; слово владельца и строка плана явно предпосылки, не выданы за полученные.
К-03: чисто — contracts/250:35 и forks/250-snimok-forward.md; разрешение на замену запрошено, не присвоено.
К-04: чисто — contracts/250:64–70 и `check_precision_gate.sh` rc0; зоны исполнителей названы.
К-05: чисто — вход contracts/250:49–61, перечислены rc-команды и этапы.
К-06: чисто — вход probe.py:29–35, 115–122 и контракта И4: сбой инструмента отдельно от предметного отказа.
К-07: блок — обязательная модель пропускает допустимую зону; см. находку К-09.
К-08: чисто — собственные три мутации, результаты выше; это не доказательство полноты всех клеток.
К-09: блок — потеря допустимых имён авторов зон.
К-10: чисто — вход probe.py:56–60, 109–126: проверяются rc, каналы, before/after файлов, refs и индекса.
К-11: чисто — вход probe.py:68–75, 109–110: ожидания и before сохранены до вызова субъекта.
К-12: чисто — вход build.py:20–25, существующий overlaps context.py235; синтаксис авторов расходится с каноном, см. блок К-09.
К-13: н/п — секретные входы не входят в предмет.
К-14: чисто — вход probe.py:79–91, ссылки LINKS и собственные три честных соседа выше; сосед с именем автора с пробелом не испытан.
К-15: чисто — сдаточный лист rc0 и precision rc0; самостоятельного пересчёта всех численных утверждений нет.
К-16: чисто — contracts/250:3–5 и 409–420, инструмент CI обычного риска, исключён подлог снимка доверенным писателем.
К-17: н/п — sourceCanon и продуктовые операции 188 не объявлены, контракт инструмента станции.

## Проверено и пределы

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 56e33d8206b413c0963a3e7d79436bf941cfe7ad --subject 250 --role critic` → rc0.
- В чистом env -i с HOME/TMPDIR внутри копии, pinned shellcheck и указанными лимитами `bash scripts/check_sdacha.sh "$PWD" contracts/250-perepis-ustojchivost.md --run` → rc0, `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=0)`.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/250-perepis-ustojchivost.md` → rc0, `OK`.
- В том же чистом окружении `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo .` → rc0, `CELLS=376 KRASNYE=0`.
- В том же окружении B: `--model` rc0 CELLS 12 FAILURES 0; `--stabs` rc0 STABS 3 ЖИВЫХ 0, все три NAMED_RED/HONEST_NEIGHBOR True; `--repo .` rc1, RED ровно new-overlap-declared, own-later, future-pair; `--catalog` rc0 CELLS 12 STABS 3; `--sintaksis` rc0 SYNTAX 0.
- `python3 -B fixtures/workshop_project/perepis_ustojchivost_250/context.py` rc0: FROZEN 223 SOURCES 135 INTERSECTIONS 328 MISSING 0 EXTRA 0. `bash scripts/check_provodka.sh . contracts/250-perepis-ustojchivost.md` rc1: guard не подключён, как и предусмотрено до CI-работы orchestrator.
- Самостоятельный Git-мир и три мутации — команда и сырой вывод выше.
- Непроверено: полная атака на rename/symlink, подмену снимка доверенным писателем, annotated tag, версии 9/10 и неконформные теги. Четырёхзначный номер вне действующей грамматики выдачи (`scripts/next_id.sh:46–55`), поэтому отсутствие тега 1000 само по себе не доказывает допустимый сценарий. Эффективность будущего production и post-implementation CI не проверялась: production ещё не реализован.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit250a` → rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit250a	56e33d8206b413c0963a3e7d79436bf941cfe7ad
critic	openai-codex/gpt-6.1-terra	allowed	Crit250a	56e33d8206b413c0963a3e7d79436bf941cfe7ad
```

## Чего недостаёт для freeze

Закрыть блок и получить обязательный accept; получить слово владельца на адресную замену frozen 235 и перенос четырёх файлов implementer, а также строку плана 250. CI-подключение guard и миграция комплекта предусмотрены после реализации, до done, не предъявлены как уже выполненные.
