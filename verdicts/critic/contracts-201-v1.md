FAIL
OBJECT=6be72a6ea0429fd555b5dec7bbc59ca9c8601143

СУД: repo=dev-harness; предмет=201; фаза=контракт; роль=critic; вызов=1/2; модель-план=config/agent_models.json critic → apex-sol → @gpt-terra; сессия=Crit201V1; модель-факт=openai-codex/gpt-6.1-terra; SHA=6be72a6ea0429fd555b5dec7bbc59ca9c8601143; предыдущий=нет; исключение=нет. `bash scripts/models_actual.sh --tsv --bind --session Crit201V1` rc 0: critic / openai-codex/gpt-6.1-terra / allowed / Crit201V1 / данный OBJECT. Автор коммита — architect; согласно заданию модель автора zai/glm-5.3. Запись до вызова — HANDOFF state-WT, строка предмета 201. Независимость соблюдена.

## Блокирующие находки

**БЛОКИРУЕТ contracts/201-done-dver-soderzhatelnaja-sverka.md:39–40 — постфактум записанный вердикт не привязывает его OBJECT к реализации последней заморозки.**
ОБЯЗАТЕЛЬСТВО: задание architect, строка «ТРЕБУЕМЫЕ СВОЙСТВА», требует OBJECT, равный/потомок реализации последней замороженной версии, а не только коммит файла вердикта после F; слово владельца в контракте :9 требует accept на объект с реализацией последней заморозки.
СОСТОЯНИЕ: в одном репозитории есть старый коммит B без реализации, затем F, затем новый файл reviewer-accept с OBJECT=B; F предок коммита файла, B доступен локально. Это обычный путь записи вердикта после freeze, а не переписанная история.
НАБЛЮДЕНИЕ: все предикаты :39–40 и локальное исключение :49 выполнены, модель возвращает rc 0, хотя F не предок OBJECT. Выполненная атака ниже. Свойство закрытия: обнаруживать связь именно судимого объекта с реализацией последней версии, учитывая различные репозитории и допустимые доказательства переноса; одно датирование файла вердикта её не доказывает.

**БЛОКИРУЕТ contracts/201-done-dver-soderzhatelnaja-sverka.md:49,89,93,327 — локальный OBJECT безусловно отключает проверку продукта, хотя владелец потребовал влитость внешней реализации.**
ОБЯЗАТЕЛЬСТВО: слово владельца :9 и задание architect требуют проверять влитость внешней реализации в main продукта, не станционного пакета. Консультант не уполномочен сужать это обязательство.
СОСТОЯНИЕ: предмет станция→продукт, свежие одинаковые подписи на локально разрешимый станционный OBJECT, а продуктовая реализация не влита. Исходный измеренный класс — 163: исходное исследование `/tmp/dev-harness-verify/consultant/VERIFY-done-content-1117.md` §«Дефект done-двери» и строка 163 в таблице фиксируют незавершённый внешний продукт и прошедший старую дверь accept этапа A. Локально разрешимый OBJECT как условие отдельно прямо объявлен контрактом :93; конкретный исторический SHA 163 в этом клоне не разрешился, поэтому не утверждаю, что именно этот SHA сейчас пройдёт новую ветвь.
НАБЛЮДЕНИЕ: по :49 внешний compare не выполняется, а :93 прямо признаёт отсутствие защиты; роль оркестратора как ловец не заменяет требуемую проверку двери. Свойство закрытия: определять необходимость проверки по факту внешней реализации и не пропускать её лишь из-за локальной доступности какого-либо OBJECT; либо получить адресное решение владельца о границе риска до принятия.

**БЛОКИРУЕТ contracts/201-done-dver-soderzhatelnaja-sverka.md:37–40,67,111–112 — батарея не отличает vmax от выбора старой заморозки.**
ОБХОД: источник входа — объявленный измеренный рабочий случай 991/999 (:14): несколько версий frozen, последний accept относится к старой. Исходная операция модели `is_ancestor(root, f['frozen'], f['cid'])` использует выбранный F; в атаке вместо этого F выбирается первый тег, то есть старейшая версия. На мире с /1 до accept и /2 после accept честная модель отказывает, мутант возвращает `(0, '')`; при этом вся 28-клеточная `--model` батарея мутанта зелёная, потому что каждый её мир создаёт не более одного frozen-тега (`dver_probe.py:302–314`). Сырые результаты и точная замена ниже. Закрывающее свойство — различающая клетка на несколько существующих версий с проверкой именно максимума и результата двери, не просто ещё один тест наличия тега.

**БЛОКИРУЕТ contracts/201-done-dver-soderzhatelnaja-sverka.md:72–81 — проза контракта сама привязывает восемь стабов к клеткам.**
ОБЯЗАТЕЛЬСТВО: `AGENTS.md` §«Воркфлоу майлстоуна», шаг 1, прямо запрещает пару «обманный стаб ↔ ветвь» в контракте (Н-39); задание повторяет: привязку делает architect по коду, контракт несёт инварианты и rc-команды.
СОСТОЯНИЕ: каждая строка :74–81 содержит явную пару `стаб … @ клетка …`.
НАБЛЮДЕНИЕ: запрет нарушен независимо от того, соответствует ли пара коду. Свойство закрытия: убрать пары из текста контракта, сохранив исполняемую привязку в коде батареи и различающие инварианты.

**БЛОКИРУЕТ contracts/201-done-dver-soderzhatelnaja-sverka.md:111 — приёмка голой двери противоречит исполняемому свидетельству.**
ОБЯЗАТЕЛЬСТВО: там сказано, что при голом прогоне тегов done/contracts/777/* в мирах нет; :63 требует у зелёных клеток тег.
СОСТОЯНИЕ: собственный голый прогон предъявил 11 ожидаемо зелёных случаев и 15 ошибочно rc0 вместо отказа; `dver_probe.py:477–480` сам проверяет существование тегов. Сдаточный лист прямо подтверждает создание тега в зелёных случаях.
НАБЛЮДЕНИЕ: требование отсутствия тегов во всех мирах не выполняется; при этом раннер ещё и удаляет временные миры и не выдаёт отдельного свидетельства о каждом теге. Уточнить предмет и машинно доказуемый критерий для честных и дефектных миров, не требуя невозможного.

## Атаки: команда и сырой вывод

Окружение всех запусков очищено от GIT_AUTHOR_NAME/EMAIL/DATE и GIT_COMMITTER_NAME/EMAIL/DATE. Мутации выполнены только в одноразовом клоне; исходники кандидата не изменялись.

1. `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_AUTHOR_DATE -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL -u GIT_COMMITTER_DATE PYTHONDONTWRITEBYTECODE=1 python3 tmp/critic201_object.py` — rc 0. Скрипт импортировал `dver_probe.py`, построил `a-verdict-posle-zamorozki`, передвинул frozen/1 на `impl`, записал новый post-freeze вердикт с OBJECT=`b0`, затем вызвал `model` с соответствующими git-фактами:
```
freeze ancestor of verdict: True
freeze ancestor of OBJECT: False
model: (0, '')
```

2. `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_AUTHOR_DATE -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL -u GIT_COMMITTER_DATE PYTHONDONTWRITEBYTECODE=1 python3 tmp/critic201_attack.py` — rc 0. Скрипт построил `a-accept-staroj-versii`, переименовал старый тег на /2 и поставил /1 на b0; далее заменил в памяти ровно `is_ancestor(root, f['frozen'], f['cid'])` на `is_ancestor(root, git(root, 'rev-parse', git(root, 'tag', '-l', 'frozen/contracts/777/*').splitlines()[0]), f['cid'])` и запустил `main()` с `--model`. Вывод полностью:
```
case: frozen/1 before verdict; frozen/2 after verdict
honest newest: (1, 'done: accept ревьюера verdicts/review/contracts-777-impl-v1.md предшествует последней заморозке frozen/contracts/777/1 — accept старой версии не открывает done новой')
mutant oldest: (0, '')
GREEN a-verdict-posle-zamorozki: rc=0 expected=0
GREEN a-ravenstvo-frozen-verdikt: rc=0 expected=0
GREEN a-accept-staroj-versii: rc=1 expected=1 reason=предшествует последней заморозке
GREEN a-net-zamorozki: rc=1 expected=1 reason=нет заморозки frozen/contracts/777/*
GREEN a-verdikt-bez-object: rc=1 expected=1 reason=без строки OBJECT=
GREEN b-produkt-vlito: rc=0 expected=0
GREEN b-produkt-object-mimo-main: rc=1 expected=1 reason=не предок HEAD — реализация не влита в main продукта
GREEN b-produkt-object-otsutstvuet: rc=1 expected=1 reason=отсутствует в репо продукта
GREEN b-vneshnij-produkt-vlit: rc=0 expected=0
GREEN b-vneshnij-ne-vlit: rc=1 expected=1 reason=— реализация не влита
GREEN b-vneshnij-bez-stroki: rc=1 expected=1 reason=строки ПРОДУКТ: в контракте нет
GREEN b-vneshnij-stroka-krivaja: rc=1 expected=1 reason=ПРОДУКТ: вне грамматики
GREEN b-vneshnij-api-nedostupen: rc=1 expected=1 reason=влитость в main продукта a3ka/toy-mob не проверена
GREEN v-riskovyi-sopostavimyj-object: rc=0 expected=0
GREEN v-riskovyi-bez-adversarii: rc=1 expected=1 reason=accept адверсария не найден
GREEN v-riskovyi-drugoj-object: rc=1 expected=1 reason=, ревьюера — на
GREEN v-riskovyi-svezhij-fail: rc=1 expected=1 reason=вердикт адверсария
GREEN v-adversarii-bez-object: rc=1 expected=1 reason=адверсария
GREEN v-obychnyj-bez-adversarii: rc=0 expected=0
GREEN v-default-riskovyi-bez-zapisi: rc=1 expected=1 reason=accept адверсария не найден
GREEN v-legacy-obychnyj: rc=0 expected=0
GREEN v-klass-neodnoznachen: rc=1 expected=1 reason=класс риска контракта неоднозначен
GREEN g-arch-tochno-imja: rc=0 expected=0
GREEN g-arch-v-skobkah: rc=0 expected=0
GREEN g-arch-s-probelom: rc=0 expected=0
GREEN g-archive: rc=1 expected=1 reason=ARCH_CI
GREEN g-architecture: rc=1 expected=1 reason=ARCH_CI
GREEN g-march: rc=1 expected=1 reason=ARCH_CI
CELLS=28 STABS=0 FAILURES=0
mutated oldest-freeze model rc= 0
```
Примечание: первая строка отказа модели ошибочно печатает `/1` даже в созданном мире, где настоящая последняя заморозка `/2`; это отдельное наблюдение того же класса неправильной привязки к версии.

Точные тексты одноразовых скриптов атак (запускаются из корня клона):

`tmp/critic201_object.py`:
```python
import importlib.util, tempfile
from pathlib import Path
p=Path('fixtures/workshop_project/done_dver_soderzhatelnaja_201/dver_probe.py')
s=importlib.util.spec_from_file_location('probe201',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
with tempfile.TemporaryDirectory(prefix='critic201obj-',dir='tmp') as d:
 root, contract, f=m.build(Path(d).resolve(),'a-verdict-posle-zamorozki','station')
 m.git(root,'tag','-f','frozen/contracts/777/1',f['impl'])
 m.put(root,f['review_file'],m.verdict_text(f['b0']))
 m.git(root,'add','-A'); m.git(root,'commit','-qm','post-freeze accept old object')
 f.update(frozen=f['impl'],object=f['b0'],cid=m.git(root,'rev-parse','HEAD'),head=m.git(root,'rev-parse','HEAD'))
 print('freeze ancestor of verdict:',m.is_ancestor(root,f['frozen'],f['cid']))
 print('freeze ancestor of OBJECT:',m.is_ancestor(root,f['frozen'],f['object']))
 print('model:',m.model(root,f))
```

`tmp/critic201_attack.py`:
```python
import importlib.util, tempfile, sys
from pathlib import Path
p=Path('fixtures/workshop_project/done_dver_soderzhatelnaja_201/dver_probe.py')
s=importlib.util.spec_from_file_location('probe201',p); m=importlib.util.module_from_spec(s); s.loader.exec_module(m)
with tempfile.TemporaryDirectory(prefix='critic201-',dir='tmp') as d:
    root, contract, f=m.build(Path(d).resolve(), 'a-accept-staroj-versii', 'station')
    newest=f['frozen']; oldest=f['b0']
    m.git(root,'tag','-d','frozen/contracts/777/1')
    m.git(root,'tag','frozen/contracts/777/1',oldest)
    m.git(root,'tag','frozen/contracts/777/2',newest)
    print('case: frozen/1 before verdict; frozen/2 after verdict',flush=True)
    print('honest newest:',m.model(root,f),flush=True)
    f['frozen']=oldest
    print('mutant oldest:',m.model(root,f),flush=True)
source=p.read_text()
old="is_ancestor(root, f['frozen'], f['cid'])"
new="is_ancestor(root, git(root, 'rev-parse', git(root, 'tag', '-l', 'frozen/contracts/777/*').splitlines()[0]), f['cid'])"
assert source.count(old)==1
ns={'__name__':'critic201_mutant','__file__':str(p.resolve())}
exec(compile(source.replace(old,new),str(p),'exec'),ns)
sys.argv=['dver_probe.py','--model']
rc=ns['main']()
print('mutated oldest-freeze model rc=',rc)
raise SystemExit(rc)
```

## Гейты и прогоны

- `scripts/pre_critic.sh --repo . contracts/201-done-dver-soderzhatelnaja-sverka.md`, `check_spec_ready.sh`, `check_precision_gate.sh`, `check_threat_model.sh`, `check_ceilings.sh` — выводы `КРИТИК: дверь зелёная`, `OK`, `OK`, валидна 5/6, потолки в порядке соответственно. Повторный запуск пяти команд, соединённых &&, завершился rc 0: следовательно каждая из пяти вернула rc 0.
- `red_done_dver_201.sh`: rc 1 по ожидаемому числу `CELLS=28 STABS=0 FAILURES=17`; 15 красных случаев имеют живой rc0 вместо требуемого отказа, два arch — rc1 вместо требуемого rc0. `--model`: `CELLS=28 STABS=0 FAILURES=0`; `--stabs`: `CELLS=28 STABS=8 FAILURES=0`, все восемь caught. В составном запуске отдельные rc двух последних не распечатаны; итог процесса rc0 относится к последней команде.
- `red_architecture_process_187.sh --repo .`, `--model`, `--stabs`: соответственно `CELLS=54 STABS=0 FAILURES=0`, `CELLS=54 STABS=0 FAILURES=0`, `CELLS=54 STABS=56 FAILURES=0`. Индивидуальные rc составного запуска не напечатаны. `PYTHONDONTWRITEBYTECODE=1 python3 fixtures/workshop_project/rezhim_996/probe.py --matrix`: `examined=111 mutants=76 mismatches=1`, rc1; существование этого же несовпадения в базлайне здесь не переисполнялось, заявлено автором.
- `scripts/check_sdacha.sh` отсутствует (`test -f` rc1): известное окно по заданию, не самостоятельный блок. SDACHA прочитан и сопоставлен с прогонами.
- Числа строк: 409 review-файлов, 160 файлов с `^OBJECT=`; 339 строк done_contract.sh; `risk-legacy.tsv` 6 физических строк, включая заголовок (пять записей). Сверка не меняет найденных блоков.

## Карта классов

К-01: блок — Н-39 и противоречие сдачи; вход AGENTS.md шаг 1 и контракт :72–81/:111.
К-02: блок — OBJECT и внешний продукт; вход задание architect «ТРЕБУЕМЫЕ СВОЙСТВА» и исходное исследование 163.
К-03: чисто — вход frozen-обязательства, перечисленные контрактом :22, и прогон 187/996 выше; отдельная полная повторная проверка всех frozen не утверждается.
К-04: чисто — вход ЗОНА и ПЕРЕСЕЧЕНИЕ :117–307; precision gate OK.
К-05: блок — внутренне противоречивый пункт приёмки :111.
К-06: чисто — вход :51 и модельная клетка API 404; системные отказы среды отдельно не атакованы.
К-07: блок — :111 требует отсутствия всех тегов при зелёных тегирующих клетках.
К-08: блок — мутация выбора старейшего frozen выше.
К-09: блок — рабочая область нескольких версий 991/999 отсутствует в клетках :67.
К-10: блок — контрпример старого OBJECT принят моделью; вход атаки выше.
К-11: чисто — вход `dver_probe.py:451–480`, проверка возвращаемого значения и тегов вне проверяемого процесса.
К-12: чисто — вход :38–56, использование Git и JSON API; полнота внешней ветви — блок К-02.
К-13: н/п — проверка секрета не предмет контракта; токен только транспорт API :51.
К-14: чисто — вход зелёные клетки равенства, legacy и arch в выводах модели.
К-15: чисто — вход собственные числа батарей и независимые подсчёты выше.
К-16: блок — граница внешней реализации сужает слово владельца; основание :9/:49/:93.
К-17: н/п — механизм станции, а не операция продуктовой архитектуры; вход :30–34.

## Советы и пределы

СОВЕТ contracts/201-done-dver-soderzhatelnaja-sverka.md:50 — «ровно одна строка» и отдельный отказ только для нескольких различных значений оставляют неопределённым дубликат одинаковых строк; уточнить диагностику и тест по норме отказа на неразобранное объявление.

СОВЕТ contracts/201-done-dver-soderzhatelnaja-sverka.md:326–328 — вопросы 117/139 и не-GitHub требуют решения владельца в пределах действующих обязательств; данные консультанта не являются разрешением на исключение. Само отсутствие достижимости исторического OBJECT к main не объявляю дефектом без согласованного альтернативного доказательства переноса.

Не проверялись живой GitHub compare, фактическое состояние внешних PR после среза и продуктовый CI; применённые API-ответы — миры батареи. Отдельные мутации всех остальных названных механизмов, кроме штатных `--stabs` и двух атак выше, не выполнялись. Дерево основного чекаута не изменялось.
