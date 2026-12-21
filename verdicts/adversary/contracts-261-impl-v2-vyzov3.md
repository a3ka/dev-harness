FAIL
OBJECT=0fe10f14b62da45b9689fb156ddecf2428ab050c
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=261; фаза=реализация v2; роль=adversary; вызов=3; сессия=Adv261e; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra+zai/glm-5.3+anthropic/claude-sonnet-5-5; SHA=0fe10f14b62da45b9689fb156ddecf2428ab050c; предыдущий=Adv261d FAIL (К-10; повтор исправления, 246); исключение=246.

# Вердикт adversary — реализация 261 «STEND-RENEWAL», повтор исправления доказанных дефектов (§246)

Кандидат: `wip/261/obj3` @ `0fe10f14b62da45b9689fb156ddecf2428ab050c` (база main `21b836d61`). Дельта — четыре коммита: `a37058219` architect, `813bd2946` implementer, `122715c00` architect, `0fe10f14b` implementer. `git diff --stat 21b836d61 0fe10f14b` — 9 файлов, из них в `ops/` ровно `ops/server/README.md` (раздел 261) и `ops/server/stend/agent/renewal.py`; `git diff --name-only 21b836d61 0fe10f14b -- contracts frozen` — 0 строк. Строк `ОСТАТОК:` контракта с ловцом adversary нет (`grep '^ОСТАТОК:' … | grep -c adversary` → 0; пять строк, ловцы reviewer/оператор/консультант), поэтому «укусил/не укусил» по ним не пишется.

## Итог

1. **Доказанные дефекты Adv261b и Adv261d закрыты.** Все воспроизведения (пустой/null/не-строковый image и migration, api/role/services/env/command, overlay-путь занят каталогом, отказ записи второго файла, `Infinity` и родня в тике) дают нужный отказ, пустой stderr и **ноль эффектов**: мир сравнивался снимком `lstat` (вид, права, uid, inode, mtime, размер, байты/цель ссылки) до и после; каталога кандидата нет.
2. **Полная атака на `materialize_private`/`rollback_private`/`prepare` production-дефекта в области исправления не нашла**: 62 впрыснутых отказа в `mkdir/chmod/os.open/write` × 8 состояний, 8 реальных отказов `EFBIG` на середине записи второго файла, права/ссылки/FIFO/каталог на местах файлов, гонка 24×10, идемпотентность, приватность при четырёх umask — откат точен, чужое не удаляется.
3. **Один блок — К-09, происхождение «пропущен-ранее»** (не дельта исправления; связь поиска названа в разделе блока): `prepare` **и обязательная модель `reference.py`** принимают **завершающий LF** в `principalId`, `commandId`, `candidateDir`, `composeFile`, `secretFile` — rc0 `RENEWAL: PREPARED` и созданные каталог и файлы вместо `SECRET_FORMAT`/`CONFIG_FORMAT` до эффектов. Закрывающая правка мала и красных клеток не добавляет (показано в подкопии).
4. Остатки по тесту (`judges.policy testFinding=residual`) — очередь architect, ловец reviewer: 12 мутантов production зелёны для B, хотя наблюдаемо отличаются от честного кода; главный из них — откат НОВЫХ файлов и созданных каталогов (основная форма К-10, в том числе штатный путь `adapter.stage`); клетка записи второго файла привязана к примитиву `os.open`.

## БЛОКИРУЕТ — Б-1: завершающий LF принимается в полях канона с `pattern` на `$` (И3, «пути без CR/LF/NUL»)

ОБЯЗАТЕЛЬСТВО: `contracts/261-stend-prodlenie-dopuskov.md:31` — «Пути абсолютные без CR/LF/NUL»; `:19` — «UUID principal; command [A-Za-z0-9_.:-]{1,128}»; `:45` (И3) — «Неверный JSON/URL/идентификатор/поле → rc1 RENEWAL: SECRET_FORMAT; неверный config → CONFIG_FORMAT … До этих отказов нет каталогов/процессов/bootstrap/up».

КЛАСС: К-09 (конформные и неконформные значения каждого поля канона: LF-хвост ни у одного из пяти полей не проверен — существующие клетки берут встроенный LF: `bad-command` = `bad\ncommand`, `config-newline` = `…\nextra`, `bad-principal` = `not-a-uuid`). ПРОИСХОЖДЕНИЕ: пропущен-ранее — `ops/server/stend/agent/renewal.schema.json` строки 8, 16, 17 (`$defs.path`, `principalId`, `commandId`) и вызов `jsonschema.Draft202012Validator(...).validate` (`renewal.py:216`, `:109-110`) дельтой 813bd2946→0fe10f14b не менялись; в таблицах Adv261b и Adv261d этого входа нет.

СВЯЗЬ ПОИСКА С ДЕЛЬТОЙ (`roles/critic.md` §Быстрый-процесс §Контракт): дельта переставила `prepare` так, что «вся валидация до эффектов» стала свойством, которое этот повтор обязан проверить на каждом входе; задание повтора прямо включает candidateDir (пункт (г)) и «И1–И5 в остальном» (пункт (д)). Свидетельство риска — документированный прежний дефект того же механизма: тот же канон уже обходит этот квирк для URL (`$defs.urlShape.pattern` кончается `(?![\s\S])`, а не `$`), потому что `re.search` в `jsonschema` принимает `\n` перед концом строки, чего JSON Schema (ECMA-262) не допускает; остальные поля того же канона остались на `$`.

СОСТОЯНИЕ: публичный шов `python3 ops/server/stend/agent/renewal.py prepare --config ABS_JSON` с валидными synthetic config, secret и base Compose, в котором ровно одно из пяти полей получило завершающий `\n` (для `composeFile`/`secretFile` существует реальный файл с таким именем). Источник входа: config и secret — входы публичного шва и оператора; secret с LF-хвостом в идентификаторе получается обычным скриптовым чтением значения из файла без обрезки конца строки (`jq --rawfile`, `json.dump(open(...).read())`).

НАБЛЮДЕНИЕ (минимальное воспроизведение из корня клона, rc процесса 0; `probe.World` — мир самой батареи B):

```
import contextlib, importlib.util, io, tempfile
from pathlib import Path
FIX = Path('fixtures/workshop_project/stend_renewal_261')
def load(path, name):
    spec = importlib.util.spec_from_file_location(name, path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module
probe = load(FIX / 'probe.py', 'probe')
subjects = (('production', load(Path('ops/server/stend/agent/renewal.py'), 'prod')),
            ('model', load(FIX / 'reference.py', 'model')))
for field in ('commandId', 'principalId', 'candidateDir'):
    for label, module in subjects:
        with tempfile.TemporaryDirectory() as tmp:
            w = probe.World(Path(tmp))
            (w.config if field == 'candidateDir' else w.secret)[field] += '\n'
            w.write()
            out = io.StringIO()
            with contextlib.redirect_stdout(out):
                rc = module.main(['prepare', '--config', str(w.config_path)])
            print(f'{field:12s} {label:10s} rc={rc} {out.getvalue().strip()}')
```

```
commandId    production rc=0 RENEWAL: PREPARED
commandId    model      rc=0 RENEWAL: PREPARED
principalId  production rc=0 RENEWAL: PREPARED
principalId  model      rc=0 RENEWAL: PREPARED
candidateDir production rc=0 RENEWAL: PREPARED
candidateDir model      rc=0 RENEWAL: PREPARED
```

Полная таблица по пяти полям и контролям (LF-голова, LF-середина, CR-хвост), прогон `attack_j.py` на production (на `reference.py` все двадцать строк совпадают, итоговые три строки ниже). Во всех пяти строках «LF-хвост» создаются каталог кандидата и оба приватных файла; все пятнадцать контрольных строк отказывают, как положено:

```
== TARGET production
principalId   LF-хвост     rc=0 out='RENEWAL: PREPARED'          err='' каталог_кандидата_создан=True файлы=['compose.renewal.yml', 'renewal-runtime.cjs']
principalId   CR-хвост     rc=1 out='RENEWAL: SECRET_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
principalId   LF-голова    rc=1 out='RENEWAL: SECRET_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
principalId   LF-середина  rc=1 out='RENEWAL: SECRET_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
commandId     LF-хвост     rc=0 out='RENEWAL: PREPARED'          err='' каталог_кандидата_создан=True файлы=['compose.renewal.yml', 'renewal-runtime.cjs']
commandId     CR-хвост     rc=1 out='RENEWAL: SECRET_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
commandId     LF-голова    rc=1 out='RENEWAL: SECRET_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
commandId     LF-середина  rc=1 out='RENEWAL: SECRET_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
candidateDir  LF-хвост     rc=0 out='RENEWAL: PREPARED'          err='' каталог_кандидата_создан=True файлы=['compose.renewal.yml', 'renewal-runtime.cjs']
candidateDir  CR-хвост     rc=1 out='RENEWAL: CONFIG_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
candidateDir  LF-голова    rc=1 out='RENEWAL: CONFIG_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
candidateDir  LF-середина  rc=1 out='RENEWAL: CONFIG_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
composeFile   LF-хвост     rc=0 out='RENEWAL: PREPARED'          err='' каталог_кандидата_создан=True файлы=['compose.renewal.yml', 'renewal-runtime.cjs']
composeFile   CR-хвост     rc=1 out='RENEWAL: CONFIG_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
composeFile   LF-голова    rc=1 out='RENEWAL: CONFIG_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
composeFile   LF-середина  rc=1 out='RENEWAL: CONFIG_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
secretFile    LF-хвост     rc=0 out='RENEWAL: PREPARED'          err='' каталог_кандидата_создан=True файлы=['compose.renewal.yml', 'renewal-runtime.cjs']
secretFile    CR-хвост     rc=1 out='RENEWAL: CONFIG_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
secretFile    LF-голова    rc=1 out='RENEWAL: CONFIG_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
secretFile    LF-середина  rc=1 out='RENEWAL: CONFIG_FORMAT'     err='' каталог_кандидата_создан=False файлы=[]
ПРИНЯТО (rc=0): [('principalId', 'LF-хвост'), ('commandId', 'LF-хвост'), ('candidateDir', 'LF-хвост'), ('composeFile', 'LF-хвост'), ('secretFile', 'LF-хвост')]
LF-хвост принят полями: ['candidateDir', 'commandId', 'composeFile', 'principalId', 'secretFile']
контроли (голова/середина/CR) приняты: []
== TARGET model  (reference.py; те же 20 строк, итог)
ПРИНЯТО (rc=0): [('principalId', 'LF-хвост'), ('commandId', 'LF-хвост'), ('candidateDir', 'LF-хвост'), ('composeFile', 'LF-хвост'), ('secretFile', 'LF-хвост')]
LF-хвост принят полями: ['candidateDir', 'commandId', 'composeFile', 'principalId', 'secretFile']
контроли (голова/середина/CR) приняты: []
```

Тот же вход в настоящем Node-рантайме отвергается (строки `const PRINCIPAL_SHAPE`/`COMMAND_SHAPE` вынуты из `ops/server/stend/agent/renewal-runtime.cjs` скриптом, а не перепечатаны):

```
PRINCIPAL_SHAPE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i
COMMAND_SHAPE   = /^[A-Za-z0-9_.:-]{1,128}$/
PRINCIPAL uuid     true
PRINCIPAL uuid+LF  false
PRINCIPAL uuid+CR  false
COMMAND   cmd      true
COMMAND   cmd+LF   false
COMMAND   cmd+CR   false
RC=0
```

То есть `prepare` объявляет `PREPARED`, а `renewal-bootstrap`/`api` на `up` откажут `SECRET_FORMAT`: отказ отложен с места, где контракт требует его «до эффектов», на место после сборки и подъёма; созданные файлы кандидата инертны.

ФАКТЫ ДЛЯ ПОЗИЦИИ АВТОРА И АРБИТРА (не смягчают метку): И1/И2/И4/И5 не затронуты, секреты не раскрываются, рантайм закрывает вход отказом на старте. `candidateDir` и `composeFile` штатный adapter строит сам из identity (`stend_adapter.py:452`, `:465`, `:483`), поэтому через adapter LF-хвост в них недостижим, через публичный шов `prepare --config` — достижим; для `principalId`/`commandId` достижим через оператора. Способ закрытия `граница` сузил бы строки контракта «Пути абсолютные без CR/LF/NUL» и «неверный идентификатор → SECRET_FORMAT»; сужение обязательства — решение полномочной роли, не судьи (`roles/critic.md` §Порог). Не исследовалось: `ops/server/stend/adapter/deploy.schema.json` (контракт 254; его `path` = `^/` без запрета CR/LF) — вне 261.

ПРОВЕРЯЕМОЕ СВОЙСТВО, закрывающее причину (реализация не предписывается): для каждого из пяти полей значение с завершающим LF отвергается тем же кодом, что и встроенный LF (`CONFIG_FORMAT` rc1 для config, `SECRET_FORMAT` rc1 для secret), до первого эффекта (нет каталога кандидата, нет файлов), в production **и** в обязательной модели `reference.py`; честный сосед без LF-хвоста остаётся `PREPARED`; на каждое поле — красная клетка и стаб на возврат `$`.

ДОКАЗАТЕЛЬСТВО ОСУЩЕСТВИМОСТИ (подкопия `tmp/mut`, не часть кандидата; файлы восстановлены): замена `$` на `(?![\s\S])` в трёх pattern (`$defs.path`, `principalId`, `commandId`) — так уже устроен `$defs.urlShape`.

```
# 1) только production-схема, канон не тронут
ЗАМЕНЕНО строк схемы: 3
ПРИНЯТО (rc=0): []
LF-хвост принят полями: []
контроли (голова/середина/CR) приняты: []
attack_j rc 0
B --repo MUT rc 1 ['CELL schema-canon RED SCHEMA_DRIFT', 'CELLS 266 FAILURES 1']
схема восстановлена: True
# 2) и канон fixtures/.../renewal.schema.json, и production-копия
канон и production-схема одинаково правлены: True
attack_j production ['ПРИНЯТО (rc=0): []', 'LF-хвост принят полями: []'] rc 0
attack_j model ['ПРИНЯТО (rc=0): []', 'LF-хвост принят полями: []'] rc 0
B --repo rc 0 ['CELLS 266 FAILURES 0']
B --model rc 0 ['CELLS 266 FAILURES 0']
восстановлено: True
```

Единственная красная клетка в варианте 1 — штатная проверка побайтного равенства канона и production-копии; все остальные клетки зелёные. То есть закрытие — правка канона (зона architect) и его копии (зона implementer) плюс клетки; других клеток оно не ломает.

## Воспроизведение прежних блоков и соседей — закрыто

Полные таблицы — в приложении (А, Б, Ж). Сводка по строкам Adv261d (`attack_a.py`, `attack_b.py`, `attack_g.py`; все — отказ без эффектов, `diff=0`, `candidate=False`):

- image: missing/empty/null/int/bool/list/dict/пробелы/`\t\n` — `rc=1 COMPOSE_FORMAT`; migration: missing/empty/null/int/list/пробелы — то же;
- api: missing/null/str/list; role-bootstrap: missing/null/str; services: list/null; environment: list/null/str — то же;
- command: строка, не-`node`, пустой список, null, словарь, элемент int/null/bool/list/float, первый элемент не строка — то же;
- файл base Compose: пустой, список, скаляр, битый YAML, не-UTF8, anchor-бомба; путь — каталог / отсутствует — то же;
- `invalid-config` → `CONFIG_FORMAT`; `bad-secret` → `SECRET_FORMAT`; `missing-secret`, `public-secret` → rc2 `SECRET_FILE`;
- overlay-путь занят каталогом (блок Adv261d) — `rc=1 COMPOSE_FORMAT … diff=0`; то же runtime, оба, ссылки, FIFO;
- `observe`: `Infinity`, `NaN`, `-Infinity`, `1e999`, `-1e999`, `true`, строка `"2000"`, объект, null, список, 5000 цифр → `TICK_NOT_OBSERVED`; `time == since` → `OBSERVED`; хороший, float, экспонента → `OBSERVED`; BOM и NUL → `TICK_NOT_OBSERVED`; без финального LF и CRLF → `OBSERVED`; нет файла → rc2 `LOG_FILE`; `since-ms` −1/abc/1.5/inf → `CONFIG_FORMAT`.
- Честные соседи (`PREPARED`, режимы 0600/0700): команда по умолчанию, лишние аргументы, интерполированный image, пробел внутри image.

## Атака на исправление (задание, пункты (а)–(д))

**(а) Отказ записи на каждом шаге, остаток и восстановление.** `attack_c.py`: одиночный отказ по номеру вызова в `mkdir/chmod/os.open/write` в 8 состояниях (свежий; вложенный `a/b/c`; пустой существующий 0750; существующий с чужими файлами 0750; устаревшие оба файла; устаревший один runtime; подготовленный с широкими правами; подготовленный с иным overlay), 62 случая. Ожидание: rc1 `COMPOSE_FORMAT`, мир побайтно/по правам/mtime/inode/mtime каталога как был, повтор `prepare` — `PREPARED`. Итог `TOTAL 62 BAD 6`. **Все 6 `DEFECT` — строка `fail=mkdir#1` в состоянии, где каталог уже есть, и это артефакт пробы:** `pathlib.mkdir(exist_ok=True)` глотает любой `OSError`, если каталог существует, поэтому вызов штатно завершается `PREPARED` (в `DIFF` — ровно два наших файла и режим каталога 0700); отказа записи там не было. Остальные 56 впрысков — OK без исключений, созданные каталоги `a/b/c` сняты.

Реальный (не впрыснутый) отказ: `attack_h.py` ставит `RLIMIT_FSIZE`=12288 и `image` длиной 20000: runtime (7655 Б) пишется целиком, overlay рвётся на середине записи системным `EFBIG` — во всех 8 состояниях `rc=1 COMPOSE_FORMAT`, `residue=0`, повтор без лимита `PREPARED`.

Через права (реальный EACCES): `attack_b.py` B15–B22 и `attack_f.py` — родитель только для чтения; существующий runtime 0400 с иным содержимым; существующий overlay 0400 с иным содержимым и иным runtime (откат первого файла: байты, режим, mtime, inode); каталог 0755/0500; нечитаемые файлы 0200/0000; каталог 0000 — везде отказ до эффектов, `diff=0`. Честные случаи (равное содержимое при 0400/0500, права 0644/0755, чужие файлы в каталоге) — `PREPARED` с приведением к 0600/0700 и нетронутыми чужими файлами.

**(б) Гонка и повтор.** `attack_e.py`: 2-й и 3-й `prepare` не меняют байты, mtime, inode, права, mtime каталога; при изменённом base Compose overlay переписывается на месте (тот же inode), runtime не трогается; отказ второго вызова ничего не трогает; 24×10 одновременных `prepare` в один свежий каталог — 240/240 `PREPARED`, конечное состояние корректно и стабильно; с джиттером 160/160; треть процессов с битым Compose — только `PREPARED`/`COMPOSE_FORMAT` (80/48), каталог корректен.

**(в) Откат сам падает.** `attack_d.py` D2: чужие файлы и каталоги в каталоге, созданном этим вызовом (файл, каталог, файл в родителе; свежий и вложенный) — `foreign_intact=True`, наши файлы убраны, непустой каталог остаётся. D1 — двойной отказ (основной отказ записи **и** отказ отката: `unlink`, `rmdir`, `chmod`, `utime`): остаются наши файлы/каталоги, rc1 `COMPOSE_FORMAT`, чужое не удалено, stderr пуст. Это сбой отката в уже испорченном окружении: **остаток, не блок** (обязательство «отказ до эффектов по валидации» соблюдено; отказ записи первичен).

**(г) Ссылки, каталоги, FIFO на местах целей.** `attack_b.py` B1–B14: каталог, ссылка на файл, висячая ссылка, FIFO на месте runtime/overlay; регулярный файл, ссылка на файл, висячая ссылка, файл-родитель на месте candidateDir — `COMPOSE_FORMAT`, `diff=0`, без зависания на FIFO. Исключение — ссылка на **каталог** на месте candidateDir: принимается (см. «Наблюдения»).

**(д) И1–И5 в остальном.** Приватность (`attack_e.py` E5, umask 000/022/077/277): каталог 0700, файлы 0600, владелец наш, значения секретов в overlay/stdout/stderr — `leaked=0`. Валидные соседи — `PREPARED`, 0600/0700. `observe` — таблица в приложении Ж. Нарушение остального — Б-1.

**(е) Зоны и README.** Изменены только `ops/server/README.md` (раздел 261) и `ops/server/stend/agent/renewal.py` в зоне implementer; фикстуры семьи — зона architect; `contracts/`, `frozen/` не тронуты; ни один манифест не хэширует `renewal.py`. README совпадает с кодом по каждому утверждению: валидация config/secret/base Compose до каталога кандидата (приложение А), единая материализация с откатом первого файла и созданных каталогов (В, Г, З), закрытый алфавит `RENEWAL: …`, `observe` строгий (приложение Ж). Оговорка: README и код **не** обещают отказа для ссылки на каталог на месте candidateDir; формулировка «ссылка… отвергается заранее» из задания верна только для ссылок и не-каталогов на месте файлов и candidateDir-файла.

## Мутации проверки — ловец architect, reviewer проверяет честность

Мутации применялись по одной к `ops/server/stend/agent/renewal.py` в подкопии (`git clone --local --no-hardlinks`, HEAD = OBJECT), на каждую — `B --repo <подкопия>`; файл восстанавливался после каждой, подкопия чиста. Контроль-тождество зелёный (честный контроль). Сырой вывод кампании, 36 строк (ширина обрезана до 260 символов):

```
MUTATION control-identity: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION rollback-skip-restore-mode: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-overlay-write-failure RED EFFECT_BEFORE_VALIDATION']
MUTATION rollback-skip-restore-mtime: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-overlay-write-failure RED EFFECT_BEFORE_VALIDATION']
MUTATION rollback-skip-unlink-new-file: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION rollback-skip-rmdir-created: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION rollback-skip-folder-mode: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-overlay-write-failure RED EFFECT_BEFORE_VALIDATION']
MUTATION rollback-skip-folder-mtime: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION rollback-new-inode: predicted=RED actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]  <== PREDICTION_MISMATCH
MUTATION rollback-not-called: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-overlay-write-failure RED EFFECT_BEFORE_VALIDATION']
MUTATION rollback-except-narrowed: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-overlay-write-failure RED EFFECT_BEFORE_VALIDATION']
MUTATION upfront-nonfile-removed: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION upfront-symlink-removed: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION upfront-both-removed: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION upfront-folder-nondir-removed: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION created-always-empty: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION folder-chmod-700-removed: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION strip-removed: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION image-not-checked: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 3'] RED=['compose-format-image-empty RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION', 'compose-format-image-null RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION', 'compose-format-image-nonstri
MUTATION migration-not-checked: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 3'] RED=['compose-format-migration-empty RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION', 'compose-format-migration-null RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION', 'compose-format-m
MUTATION command-nonstring-arg-allowed: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-command-nonstring-arg RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION']
MUTATION empty-command-allowed: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-command-empty RED RC_OR_OUTPUT']
MUTATION early-empty-command (Adv261d): predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-command-empty RED EFFECT_BEFORE_VALIDATION']
MUTATION early-mkdir-whitespace-value: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION early-mkdir-api-not-dict: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION early-mkdir-empty-image: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 2'] RED=['compose-format-image-empty RED EFFECT_BEFORE_VALIDATION', 'compose-format-image-null RED EFFECT_BEFORE_VALIDATION']
MUTATION api-dict-check-removed: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION stable-final-chmod-644: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 15'] RED=['prepare RED PRIVATE_MODES_LOST', 'equivalent-json RED PRIVATE_MODES_LOST', 'repeat-files RED PRIVATE_MODES_LOST', 'preserve-command RED PRIVATE_MODES_LOST', 'compose
MUTATION stable-early-chmod-removed: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION stable-always-rewrite: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['repeat-files RED REPEAT_CHANGED_FILES']
MUTATION stable-open-mode-644-transient: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION mkdir-mode-755-transient: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION observe-exclusive-time: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['observe-since-boundary RED RC_OR_OUTPUT']
MUTATION observe-nonfinite-allowed: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['observe-nonjson-constant RED RC_OR_OUTPUT']
MUTATION observe-bool-time-allowed: predicted=GREEN actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]
MUTATION observe-empty-log-ok: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['observe-empty-log RED RC_OR_OUTPUT']
MUTATION secret-group-mask: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['secret-group-readable RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION']
PREDICTION_MISMATCHES 1
```

Сводка: 17 мутантов пойманы (откат: режим файла, mtime файла, режим каталога, откат не вызван, `except` сужен; валидация: image, migration, не-строковый аргумент, пустая команда, ранний `mkdir` на пустой команде и на пустом image; приватность и идемпотентность: 0644 в конце, постоянная перезапись, маска секрета; `observe`: исключающая граница, нечисловые константы, пустой лог). 18 не пойманы при честном production. Разбор непойманных (кроме контроля) — своими пробами против каждого мутанта; сырой вывод пробы в приложении К:

- **Наблюдаемое отличие от честного кода есть, клетки нет — остатки Р-1 (3 мутанта) и Р-2 (9 мутантов): 12.** Р-1: `rollback-skip-unlink-new-file`, `rollback-skip-rmdir-created`, `created-always-empty`. Р-2: `upfront-symlink-removed`, `upfront-nonfile-removed`, `upfront-both-removed`, `folder-chmod-700-removed`, `stable-early-chmod-removed`, `strip-removed`, `early-mkdir-whitespace-value`, `early-mkdir-api-not-dict`, `observe-bool-time-allowed`. Состояние и наблюдение для каждого — в Р-1, Р-2 и приложении К.
- **Различия моими пробами не найдено, исход равен (4)**: `upfront-folder-nondir-removed`, `api-dict-check-removed`, `stable-open-mode-644-transient`, `mkdir-mode-755-transient` — ни одна из шести моих проб (`a`, `b`, `c`, `e`, `f`, `h`) их не различает (`отличий_в_пробах=0`, приложение К). Объяснение по коду — вывод, не измерение: каталог 0700 до записи файлов и общий `except` в `prepare` перекрывают эти проверки по исходу.
- **Предикаты, не различающие мутанта, но не обязательства (2)**: `rollback-skip-folder-mtime` — mtime каталога после отката не восстанавливается; моя матрица C красна (12 строк), проба H красна (3 строки), B зелена; в контракте восстановление mtime каталога не названо. `rollback-new-inode` — откат пересоздаёт файл вместо записи на месте; **на этой ФС `unlink` + немедленное создание возвращает тот же номер inode 200 из 200** (`tmp/inode_reuse.py`, ФС `ext2/ext3`-семейства по `stat -f`), поэтому и inode-предикат клетки, и моя проба C/B/H его не видят; повтор этого одного мутанта 8 раз дал GREEN в 7 случаях и RED в одном; в начале этого же вызова кампания давала RED. Это нестабильное обнаружение, а не стабильная красная клетка; обязательства «тот же inode» в контракте нет.

Предсказание в таблице: единственное расхождение с моим предсказанием — `rollback-new-inode` (причина выше).

## Остатки (judges.policy testFinding=residual; не блок; очередь architect, ловец reviewer)

Production при честном коде во всех пунктах корректен; замечания только к тесту (`roles/critic.md` §Политика судей 229, Г-5). Оценка честности production — когнитивная, ловец reviewer.

**Р-1 — откат НОВЫХ файлов и созданных каталогов не имеет различающей клетки (К-08/К-10; штатный путь `adapter.stage`).** Мутанты `rollback-skip-unlink-new-file`, `rollback-skip-rmdir-created`, `created-always-empty` зелёны (`CELLS 266 FAILURES 0`); моя матрица C красна на них:

```
=== МУТАНТ rollback-skip-unlink-new-file
  attack_c.py: rc=0 DEFECT-строк=22
     fresh                          fail=chmod#2  DEFECT residue diff=2
     fresh                          fail=chmod#3  DEFECT residue diff=3
     fresh                          fail=open#2  DEFECT residue diff=2
     fresh                          fail=write#1  DEFECT residue diff=2
     fresh                          fail=write#2  DEFECT residue diff=3
     fresh-nested(a/b/c)            fail=chmod#2  DEFECT residue diff=4
  attack_b.py: rc=0 DEFECT-строк=0
=== МУТАНТ rollback-skip-rmdir-created
  attack_c.py: rc=0 DEFECT-строк=16
     fresh                          fail=chmod#1  DEFECT residue diff=1
     fresh                          fail=chmod#2  DEFECT residue diff=1
     fresh                          fail=chmod#3  DEFECT residue diff=1
     fresh                          fail=open#1  DEFECT residue diff=1
     fresh                          fail=open#2  DEFECT residue diff=1
     fresh                          fail=write#1  DEFECT residue diff=1
  attack_b.py: rc=0 DEFECT-строк=0
=== МУТАНТ created-always-empty
  attack_c.py: rc=0 DEFECT-строк=16
     fresh                          fail=chmod#1  DEFECT residue diff=1
     fresh                          fail=chmod#2  DEFECT residue diff=1
     fresh                          fail=chmod#3  DEFECT residue diff=1
     fresh                          fail=open#1  DEFECT residue diff=1
     fresh                          fail=open#2  DEFECT residue diff=1
     fresh                          fail=write#1  DEFECT residue diff=1
  attack_b.py: rc=0 DEFECT-строк=0
rollback-skip-unlink-new-file    DEFECT по состояниям: {'fresh': 5, 'fresh-nested(a/b/c)': 5, 'existing-empty-0750': 5, 'existing-foreign-0750': 5, 'existing-stale-runtime-only': 2}
rollback-skip-rmdir-created      DEFECT по состояниям: {'fresh': 7, 'fresh-nested(a/b/c)': 9}
created-always-empty             DEFECT по состояниям: {'fresh': 7, 'fresh-nested(a/b/c)': 9}
```

Причина слепоты B: клетки `compose-format-overlay-write-failure` и `compose-format-overlay-is-directory` заранее создают и каталог, и оба файла. `rollback-skip-unlink-new-file` красен и в состояниях «каталог кандидата уже есть, файлов нет» — это путь первой подготовки через `adapter.stage` (`stend_adapter.py:452-454` создаёт каталог до `prepare_renewal`); после отказа записи второго файла оставался бы новый `renewal-runtime.cjs`. Закрывающее свойство: клетка «отказ записи второго файла» для состояний «каталога нет», «каталог есть, файлов нет», «вложенные родители не существуют», красная на трёх мутантах, честный сосед зелёный. Это основная форма К-10 (частичная запись из свежего кандидата), дважды бывшая блоком.

**Р-2 — ещё девять наблюдаемых отличий без клетки (К-08/К-09).** Состояние → наблюдение для каждого мутанта (честный код / мутант; `tmp/gap_demo2.py`, `tmp/gap_demo6.py`, `tmp/gap_demo.py`, сырой вывод в приложении К):

- `folder-chmod-700-removed`: существующий каталог кандидата 0755 → `режим_каталога=0o700` / `0o755`;
- `stable-early-chmod-removed`: повтор при равном содержимом и файлах 0644 → `['0o600', '0o600']` / `['0o644', '0o644']`;
- `strip-removed`: image из пробелов → `rc=1 COMPOSE_FORMAT` / `rc=0 PREPARED`;
- `early-mkdir-whitespace-value`: image из пробелов → каталог не создан / `каталог_кандидата_создан=True` при том же отказе;
- `early-mkdir-api-not-dict`: `services.api` не словарь → каталог не создан / `каталог_кандидата_создан=True` (тот же класс «эффект до отказа», что блок Adv261d);
- `observe-bool-time-allowed`: тик с `time=true`, `--since-ms 1` → `TICK_NOT_OBSERVED` / `OBSERVED`;
- `upfront-symlink-removed` и `upfront-both-removed`: ссылка на файл и висячая ссылка на месте overlay/runtime → `COMPOSE_FORMAT` / `PREPARED` с записью **через** ссылку (`diff=3`; проба `attack_b.py`: 3 красные строки); `upfront-nonfile-removed` и `upfront-both-removed`: FIFO на месте overlay/runtime → `COMPOSE_FORMAT` / `INTERNAL_ERROR` (ни одной клетки B с FIFO или ссылкой нет).

Закрывающее свойство: на каждое из этих состояний — клетка; честный сосед зелёный. Состояния достижимы только локальному владельцу каталога кандидата (0700), поэтому по силе это остаток, а не блок.

**Р-3 — ложный красный (К-14): клетка `compose-format-overlay-write-failure` привязана к примитиву `os.open`.** Клетка впрыскивает отказ в `os.open(<overlay>, O_WRONLY…)`; честные эквивалентные записи без этого вызова не получают отказа и клетка краснеет. Подкопия `tmp/mut2`, замена только функции записи, `B --repo` на каждую (вывод `tmp/alt_honest.py`):

```
ALT H2-pathlib-writer: rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-overlay-write-failure RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION']
ALT H3-open-builtin-writer: rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-overlay-write-failure RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION']
```

H2 = `path.write_bytes(payload)` + `chmod 0600`, H3 = `with open(path, 'wb')` + `chmod 0600`; остальные 265 клеток на них зелёные, и нейтральная проба H (реальный `EFBIG`, не зависит от примитива) честна на обоих (`SUMMARY H BAD= 0`, вывод `tmp/alt_honest2.py` в приложении К). Это не дефект production, а привязка клетки к реализации. Закрывающее свойство: отказ записи второго файла впрыскивается способом, не зависящим от примитива (например, `RLIMIT_FSIZE` с `image` длиннее лимита, как в моей пробе H), либо клетка принимает любой честный писатель. (Для альтернативы с временным файлом и `os.replace` проба H находит остаток `compose.renewal.yml.tmp` — это недочёт моей самодельной альтернативы без очистки при отказе, а не production; её в доказательство К-14 не беру.)

**Р-4 — предикаты, не различающие мутантов (К-08, наблюдение).** `rollback-new-inode` (нестабильно, 7 GREEN из 8 повторов; inode переиспользуется 200/200) и `rollback-skip-folder-mtime` (B зелена, моя C красна). Если восстановление «на месте» — намерение, различать его надо не номером inode, а, например, открытым дескриптором или жёсткой ссылкой на прежний файл, созданными до вызова. Обязательства в контракте нет.

**Р-5 — прежний остаток Adv261d без изменений.** Дубликат ключа `time` в JSONL-тике (`999`, затем `2000`) → `OBSERVED` (последнее значение побеждает); в `observe` JSONL — свидетельство, а не контрактная строка с отказом на дубликат; ловец reviewer.

**Р-6 — прерывание посреди материализации (вне обязательств 261).** `KeyboardInterrupt`/`SystemExit` в момент записи overlay оставляют первый файл и созданный каталог (откат ловит только `OSError`); повтор `prepare` сходится (состояние «runtime есть, overlay нет» = состояние «устаревший один runtime» матрицы C). В контракте 261 про прерывания нет ни слова (`grep` по `прерыв|KeyboardInterrupt|SIGINT|SIGTERM|BaseException|сигнал|interrupt` — пусто), в отличие от 257. Ловец reviewer.

**Р-7 — двойной отказ (основной отказ записи + отказ отката) в уже испорченном окружении.** Остаются наши файлы/каталоги, чужое не удалено, rc1 `COMPOSE_FORMAT`. Остаток по заданию, не блок.

## Наблюдения (не обязательства контракта; не блок)

- **Ссылка на каталог на месте candidateDir принимается.** `candidate-symlink-to-DIR`: `rc=0 PREPARED`, файлы пишутся в целевой каталог, у цели режим 0755 → 0700, чужой файл цел (`foreign_intact=True`). Код отвергает ссылки и не-каталоги на местах файлов и не-каталог на месте candidateDir, но не ссылку на каталог; формулировка задания «ссылка на месте candidateDir отвергается заранее» верна не полностью. Граница доверия — тот же владелец (каталог 0700).
- **Жёсткая ссылка на внешний файл на месте overlay записывается насквозь** (`outside-secret.txt` перезаписан; `diff=4`). Создание жёсткой ссылки на чужой файл в каталоге 0700 требует прав владельца файла (`protected_hardlinks`), поэтому не нарушает ни одного обязательства.
- **Родители, создаваемые `mkdir(parents=True)`, получают режим по umask** (0775 при umask 0002); 0700 имеет только сам каталог кандидата (E6).
- И `prepare`, и `observe` во всех пробах пишут ровно одну строку закрытого алфавита; stderr пуст.

## Контроли

Контрольные прогоны B на OBJECT, по одному, `nice -n 10`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`, сырой rc; вывод отфильтрован по строкам `CELLS`/`STABS`/`RED`:

```
COMMAND --repo .
CELLS 266 FAILURES 0
RC=0
COMMAND --model
CELLS 266 FAILURES 0
RC=0
COMMAND --stabs
STABS 268 ZHIVYH 0
CELLS 266 FAILURES 0
RC=0
COMMAND --catalog
CELLS 266 STABS 268
RC=0
COMMAND --sintaksis
RC=0
COMMAND 254 --repo .   (fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh)
CELL tunnel-token-mode-parity GREEN
CELLS 125 FAILURES 0
RC=0
COMMAND 257 --repo .   (fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh)
CELL i7-prepare-keyboardinterrupt GREEN
CELLS 231 FAILURES 0
RC=0
```

Честный позитивный контроль: мутация-тождество `control-identity` — `CELLS 266 FAILURES 0`; честные соседи проб A5, B, E, F, H (повтор без лимита) — `PREPARED`.

`pre_judge`: `bash scripts/pre_judge.sh verdict --repo <клон> --file <абсолютный путь этого файла>` → `VERDICT_BRANCH=wip/261/adversary`, rc 0 (файл на ветке `wip/261/adversary`).

## NOT_RUN и ограничения

- Docker, PG18, bind UID, настоящий часовой тик, живой стенд — NOT_RUN: их ловец по контракту reviewer/оператор (строки `ОСТАТОК:` К-03/К-06/К-12/К-13), внутри изолированного суда недоступны по заданию. Рантайм Node проверен только в части форм идентификаторов (регулярные выражения вынуты из production-файла).
- Полный прогон CI репозитория не запускался; только батарея B семьи 261 и регрессия соседних семейств 254 и 257.
- `scripts/zamok_predmeta.sh --sudit` не запускался (по заданию). Блок-среды нет: ни один инструмент не отказал.
- Не исследовались поверхности вне задания: прежние контракты 254/257 кроме регрессии батарей, deploy-схема 254.

## Приложение — сырой вывод ключевых проб

Пробы лежат в `tmp/` клона (каталог игнорируется git) и в коммит не входят; общие правила: строки `DIFF` опущены, ширина обрезана до 230 символов, где указано. Прогон на чистом дереве, `HEAD=0fe10f14b62da45b9689fb156ddecf2428ab050c`.

### А. `attack_a.py` — base Compose, config и secret (Adv261b/Adv261d и соседи)

```
== A1 непригодные значения base Compose: ожидание rc1 COMPOSE_FORMAT, дерево мира без изменений
missing-image                                rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
empty-image                                  rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
null-image                                   rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
int-image                                    rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
bool-image                                   rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
list-image                                   rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
dict-image                                   rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
ws-image                                     rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
tabnl-image                                  rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
missing-migration                            rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
empty-migration                              rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
null-migration                               rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
int-migration                                rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
list-migration                               rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
ws-migration                                 rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
missing-api                                  rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
api-null                                     rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
api-str                                      rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
api-list                                     rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
missing-role                                 rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
role-null                                    rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
role-str                                     rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
services-list                                rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
services-null                                rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
env-list                                     rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
env-null                                     rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
env-str                                      rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
command-string                               rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
command-nonnode                              rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
command-empty                                rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
command-null                                 rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
command-dict                                 rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
command-int-arg                              rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
command-null-arg                             rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
command-bool-arg                             rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
command-list-arg                             rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
command-float-arg                            rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
command-first-nonstr                         rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
== A2 непригодный файл base Compose целиком
compose-empty-file                           rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
compose-list                                 rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
compose-scalar                               rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
compose-bad-yaml                             rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
compose-non-utf8                             rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
compose-anchor-bomb                          rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' candidate=False diff=0 OK
== A3 compose-путь — каталог / отсутствует
compose-is-dir                               rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0 OK
compose-missing                              rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0 OK
== A4 config/secret отказы (Adv261d: invalid-config, bad-secret, missing-secret)
invalid-config                               rc=1 out='RENEWAL: CONFIG_FORMAT\n' err='' diff=0 OK
bad-secret                                   rc=1 out='RENEWAL: SECRET_FORMAT\n' err='' diff=0 OK
missing-secret                               rc=2 out='RENEWAL: SECRET_FILE\n' err='' diff=0 OK
public-secret                                rc=2 out='RENEWAL: SECRET_FILE\n' err='' diff=0 OK
== A5 честные соседи: валидный base Compose обязан готовиться (позитивный контроль)
valid-default-command                        rc=0 out='RENEWAL: PREPARED\n' err='' files=['compose.renewal.yml', 'renewal-runtime.cjs'] modes={'renewal-runtime.cjs': '0o600', 'compose.renewal.yml': '0o600'} dirmode=0o700 OK
valid-extra-args                             rc=0 out='RENEWAL: PREPARED\n' err='' files=['compose.renewal.yml', 'renewal-runtime.cjs'] modes={'renewal-runtime.cjs': '0o600', 'compose.renewal.yml': '0o600'} dirmode=0o700 OK
valid-interpolated-image                     rc=0 out='RENEWAL: PREPARED\n' err='' files=['compose.renewal.yml', 'renewal-runtime.cjs'] modes={'renewal-runtime.cjs': '0o600', 'compose.renewal.yml': '0o600'} dirmode=0o700 OK
valid-image-internal-space                   rc=0 out='RENEWAL: PREPARED\n' err='' files=['compose.renewal.yml', 'renewal-runtime.cjs'] modes={'renewal-runtime.cjs': '0o600', 'compose.renewal.yml': '0o600'} dirmode=0o700 OK
== SUMMARY A BAD= 0
RC=0
```

### Б. `attack_b.py` — цели записи, права, ссылки, FIFO (строки `DIFF` опущены)

```
== B1-B8: путь файла занят каталогом/ссылкой/FIFO — отказ без единого эффекта
overlay-is-directory (Adv261d)                 rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
runtime-is-directory                           rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
both-directories                               rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
overlay-symlink-to-file                        rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
overlay-symlink-dangling                       rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
runtime-symlink-to-file                        rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
overlay-fifo                                   rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
runtime-fifo                                   rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
== B9-B14: candidateDir — файл / ссылка / каталог-по-ссылке / родитель-файл
candidate-is-regular-file                      rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
candidate-symlink-to-file                      rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
candidate-symlink-dangling                     rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
candidate-parent-is-file                       rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
candidate-symlink-to-DIR (наблюдение)          rc=0 out='RENEWAL: PREPARED\n' err='' diff=3 target_mode=0o700 target_files=['compose.renewal.yml', 'foreign.txt', 'renewal-runtime.cjs'] foreign_intact=True
== B15-B22: отказ записи через права (реальный EACCES)
parent-readonly: mkdir EACCES (кандидата нет)  rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0 parent_entries=[] OK
existing runtime 0400+иное содержимое: EACCES на 1-м файле rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
existing overlay 0400+иное: EACCES на 2-м файле (откат 1-го) rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
то же, но candidateDir 0755 (откат режима каталога) rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
candidateDir 0500 + оба файла 0400 иные: отказ, режим каталога rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0  OK
повтор prepare при равном содержимом и 0400/0500 (честный) rc=0 out='RENEWAL: PREPARED\n' err='' diff=3 dir=0o700 files={'compose.renewal.yml': '0o600', 'renewal-runtime.cjs': '0o600'} OK
повтор prepare: 0644/0755 → снова 0600/0700 (честный) rc=0 out='RENEWAL: PREPARED\n' err='' diff=3 dir=0o700 files={'compose.renewal.yml': '0o600', 'renewal-runtime.cjs': '0o600'} OK
== B23-B25: прочее
prepare в каталог с чужими файлами (честный)   rc=0 out='RENEWAL: PREPARED\n' err='' diff=3 foreign_intact=True files=['compose.renewal.yml', 'existing', 'renewal-runtime.cjs', 'unrelated.txt'] dirmode
overlay — жёсткая ссылка на внешний файл (наблюдение) rc=0 out='RENEWAL: PREPARED\n' err='' diff=4 outside_now='secrets:\n  stend-renewal:\n    file: /hom'
== SUMMARY B BAD= 0
RC=0
```

### В. `attack_c.py` — одиночный отказ в примитив записи, 8 состояний (строки `DIFF` опущены)

```
== C1 одиночный отказ в каждый примитив записи; ожидание: rc1 COMPOSE_FORMAT, мир побайтно/по правам/mtime/inode как был, повтор PREPARED
fresh                          fail=mkdir#1  OK
fresh                          fail=chmod#1  OK
fresh                          fail=chmod#2  OK
fresh                          fail=chmod#3  OK
fresh                          fail=open#1  OK
fresh                          fail=open#2  OK
fresh                          fail=write#1  OK
fresh                          fail=write#2  OK
fresh-nested(a/b/c)            fail=mkdir#1  OK
fresh-nested(a/b/c)            fail=mkdir#2  OK
fresh-nested(a/b/c)            fail=mkdir#3  OK
fresh-nested(a/b/c)            fail=mkdir#4  OK
fresh-nested(a/b/c)            fail=mkdir#5  OK
fresh-nested(a/b/c)            fail=chmod#1  OK
fresh-nested(a/b/c)            fail=chmod#2  OK
fresh-nested(a/b/c)            fail=chmod#3  OK
fresh-nested(a/b/c)            fail=open#1  OK
fresh-nested(a/b/c)            fail=open#2  OK
fresh-nested(a/b/c)            fail=write#1  OK
fresh-nested(a/b/c)            fail=write#2  OK
existing-empty-0750            fail=mkdir#1  DEFECT rc/out 0 'RENEWAL: PREPARED\n' err=''; residue diff=3
existing-empty-0750            fail=chmod#1  OK
existing-empty-0750            fail=chmod#2  OK
existing-empty-0750            fail=chmod#3  OK
existing-empty-0750            fail=open#1  OK
existing-empty-0750            fail=open#2  OK
existing-empty-0750            fail=write#1  OK
existing-empty-0750            fail=write#2  OK
existing-foreign-0750          fail=mkdir#1  DEFECT rc/out 0 'RENEWAL: PREPARED\n' err=''; residue diff=3
existing-foreign-0750          fail=chmod#1  OK
existing-foreign-0750          fail=chmod#2  OK
existing-foreign-0750          fail=chmod#3  OK
existing-foreign-0750          fail=open#1  OK
existing-foreign-0750          fail=open#2  OK
existing-foreign-0750          fail=write#1  OK
existing-foreign-0750          fail=write#2  OK
existing-stale-both            fail=mkdir#1  DEFECT rc/out 0 'RENEWAL: PREPARED\n' err=''; residue diff=3
existing-stale-both            fail=chmod#1  OK
existing-stale-both            fail=chmod#2  OK
existing-stale-both            fail=chmod#3  OK
existing-stale-both            fail=open#1  OK
existing-stale-both            fail=open#2  OK
existing-stale-both            fail=write#1  OK
existing-stale-both            fail=write#2  OK
existing-stale-runtime-only    fail=mkdir#1  DEFECT rc/out 0 'RENEWAL: PREPARED\n' err=''; residue diff=3
existing-stale-runtime-only    fail=chmod#1  OK
existing-stale-runtime-only    fail=chmod#2  OK
existing-stale-runtime-only    fail=chmod#3  OK
existing-stale-runtime-only    fail=open#1  OK
existing-stale-runtime-only    fail=open#2  OK
existing-stale-runtime-only    fail=write#1  OK
existing-stale-runtime-only    fail=write#2  OK
prepared-equal-loose-modes     fail=mkdir#1  DEFECT rc/out 0 'RENEWAL: PREPARED\n' err=''; residue diff=3
prepared-equal-loose-modes     fail=chmod#1  OK
prepared-equal-loose-modes     fail=chmod#2  OK
prepared-equal-loose-modes     fail=chmod#3  OK
prepared-overlay-differs       fail=mkdir#1  DEFECT rc/out 0 'RENEWAL: PREPARED\n' err=''; residue diff=1
prepared-overlay-differs       fail=chmod#1  OK
prepared-overlay-differs       fail=chmod#2  OK
prepared-overlay-differs       fail=chmod#3  OK
prepared-overlay-differs       fail=open#1  OK
prepared-overlay-differs       fail=write#1  OK
== C1 TOTAL 62 BAD 6
RC=0
```

(Шесть `DEFECT` — `fail=mkdir#1` в состоянии «каталог уже есть»; разбор в пункте (а).)

### Г. `attack_d.py` — откат сам падает; чужое в созданном каталоге (ширина обрезана до 230)

```
== D1 двойной отказ: основной отказ записи + отказ ОТКАТА (окружение уже испорчено) — информационно
fresh                    write#2 + rollback unlink#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=3 left=['candidate with spaces/', 'candidate with spaces/compose.renewal.yml (613B)', 'candidate with spaces/renewal-runtime
fresh                    write#2 + rollback unlink#2: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=2 left=['candidate with spaces/', 'candidate with spaces/compose.renewal.yml (613B)']
fresh                    write#2 + rollback rmdir#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=1 left=['candidate with spaces/']
fresh                    open#2 + rollback unlink#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=2 left=['candidate with spaces/', 'candidate with spaces/renewal-runtime.cjs (7655B)']
fresh                    open#2 + rollback rmdir#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=1 left=['candidate with spaces/']
fresh-nested(a/b/c)      write#2 + rollback unlink#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=5 left=['a/', 'a/b/', 'a/b/c/', 'a/b/c/compose.renewal.yml (601B)', 'a/b/c/renewal-runtime.cjs (7655B)']
fresh-nested(a/b/c)      write#2 + rollback unlink#2: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=4 left=['a/', 'a/b/', 'a/b/c/', 'a/b/c/compose.renewal.yml (601B)']
fresh-nested(a/b/c)      write#2 + rollback rmdir#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=3 left=['a/', 'a/b/', 'a/b/c/']
fresh-nested(a/b/c)      open#2 + rollback unlink#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=4 left=['a/', 'a/b/', 'a/b/c/', 'a/b/c/renewal-runtime.cjs (7655B)']
fresh-nested(a/b/c)      open#2 + rollback rmdir#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=3 left=['a/', 'a/b/', 'a/b/c/']
existing-stale-both      write#2 + rollback chmod#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=3 left=['candidate with spaces/', 'candidate with spaces/compose.renewal.yml (613B)', 'candidate with spaces/existing/', 'can
existing-stale-both      write#2 + rollback utime#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=3 left=['candidate with spaces/', 'candidate with spaces/compose.renewal.yml (613B)', 'candidate with spaces/existing/', 'can
existing-stale-both      open#2 + rollback chmod#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=2 left=['candidate with spaces/', 'candidate with spaces/compose.renewal.yml (69B)', 'candidate with spaces/existing/', 'candi
existing-stale-both      open#2 + rollback utime#1: rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=2 left=['candidate with spaces/', 'candidate with spaces/compose.renewal.yml (69B)', 'candidate with spaces/existing/', 'candi
== D2 чужие файлы в каталоге, созданном этим вызовом: откат НЕ удаляет чужое
fresh                    foreign=file     rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' foreign_intact=True our_files_left=[] left=['candidate with spaces/', 'candidate with spaces/foreign.txt (7B)']
fresh                    foreign=dir      rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' foreign_intact=True our_files_left=[] left=['candidate with spaces/', 'candidate with spaces/foreigndir/', 'candidate with spaces/foreigndir/x.t
fresh                    foreign=topfile  rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' foreign_intact=True our_files_left=[] left=['candidate with spaces/', 'candidate with spaces/foreign-top.txt (7B)']
fresh-nested(a/b/c)      foreign=file     rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' foreign_intact=True our_files_left=[] left=['a/', 'a/b/', 'a/b/c/', 'a/b/c/foreign.txt (7B)']
fresh-nested(a/b/c)      foreign=dir      rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' foreign_intact=True our_files_left=[] left=['a/', 'a/b/', 'a/b/c/', 'a/b/c/foreigndir/', 'a/b/c/foreigndir/x.txt (7B)']
fresh-nested(a/b/c)      foreign=topfile  rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' foreign_intact=True our_files_left=[] left=['a/', 'a/foreign-top.txt (7B)']
RC=0
```

### Д. `attack_e.py` — идемпотентность, гонка, приватность

```
== E1 повторный prepare на подготовленном каталоге: байты, mtime, inode, права, mtime каталога — те же
1-й/2-й/3-й вызов PREPARED                                   OK 
снимок мира после 2-го и 3-го вызова равен снимку после 1-го OK diff12=0
== E2 повтор с изменившимся base Compose: overlay обновляется на месте, runtime не трогается
runtime без изменений (байты, inode, mtime)                  OK 
overlay переписан на месте (тот же inode, новые байты)       OK 
== E3 отказ ВТОРОГО вызова на подготовленном каталоге не трогает прежние файлы
base Compose испорчен: отказ, дерево мира не изменилось      OK rc=1 out='RENEWAL: COMPOSE_FORMAT\n' diff=0
image пустой: отказ, дерево мира не изменилось               OK rc=1 out='RENEWAL: COMPOSE_FORMAT\n' diff=0
секрет стал публичным: отказ, дерево мира не изменилось      OK rc=2 out='RENEWAL: SECRET_FILE\n' diff=0
== E4 гонка: N параллельных prepare в ОДИН свежий каталог (фикс. конфиг), несколько раундов
   results: {(0, 'RENEWAL: PREPARED\n', ''): 240}
24×10 одновременных prepare: все rc0 PREPARED, пустой stderr, конечное состояние корректно и стабильно OK 
   results (с джиттером): {(0, 'RENEWAL: PREPARED\n', ''): 160}
16×10 с джиттером: то же                                     OK 
   results (треть процессов с битым base Compose): {(1, 'RENEWAL: COMPOSE_FORMAT\n', ''): 48, (0, 'RENEWAL: PREPARED\n', ''): 80}
смесь хороших и отказных: только PREPARED|COMPOSE_FORMAT, каталог корректен OK 
== E5 приватность: режимы/владелец/секреты после успешного prepare (разные umask)
umask 0000: dir=0700 files={'renewal-runtime.cjs': '0600', 'compose.renewal.yml': '0600'} owner_ok=True leaked=0 OK 
umask 0022: dir=0700 files={'renewal-runtime.cjs': '0600', 'compose.renewal.yml': '0600'} owner_ok=True leaked=0 OK 
umask 0077: dir=0700 files={'renewal-runtime.cjs': '0600', 'compose.renewal.yml': '0600'} owner_ok=True leaked=0 OK 
umask 0277: dir=0700 files={'renewal-runtime.cjs': '0600', 'compose.renewal.yml': '0600'} owner_ok=True leaked=0 OK 
== E6 глубокая цепочка создаваемых родителей: режимы промежуточных каталогов (наблюдение)
   rc/out (0, 'RENEWAL: PREPARED\n') modes {'a': '0775', 'a/b': '0775', 'a/b/c': '0700'}
== SUMMARY E BAD= 0
RC=0
```

### Е. `attack_f.py` — нечитаемые существующие файлы и каталог

```
existing runtime 0200 (не читается): отказ до эффектов       rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0 OK
existing overlay 0000 (не читается): отказ до эффектов       rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0 OK
оба 0000: отказ до эффектов                                  rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0 OK
candidateDir 0000 (не листается): отказ до эффектов          rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' diff=0 OK
candidateDir 0500 + файлы 0644 иные (честный)                rc=0 out='RENEWAL: PREPARED\n' err='' dirmode=0o700
== SUMMARY F BAD= 0
RC=0
```

### Ж. `attack_g.py` — `observe` (таблица Adv261b/Adv261d и соседи)

```
== G1 observe: таблица Adv261d и соседи
Infinity                                         rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
NaN                                              rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
-Infinity                                        rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
overflow 1e999                                   rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
overflow -1e999                                  rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
bool true                                        rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
string "2000"                                    rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
object                                           rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
null                                             rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
list                                             rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
huge 5000 digits                                 rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
boundary time==since                             rc=0 out='RENEWAL: OBSERVED\n' err='' OK
just below boundary                              rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
good                                             rc=0 out='RENEWAL: OBSERVED\n' err='' OK
good float                                       rc=0 out='RENEWAL: OBSERVED\n' err='' OK
good exp                                         rc=0 out='RENEWAL: OBSERVED\n' err='' OK
duplicate time 999,2000 (наблюдение Adv261d)     rc=0 out='RENEWAL: OBSERVED\n' err='' OK
BOM                                              rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
NUL inside                                       rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
no final LF                                      rc=0 out='RENEWAL: OBSERVED\n' err='' OK
CRLF                                             rc=0 out='RENEWAL: OBSERVED\n' err='' OK
empty log                                        rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
noise then good                                  rc=0 out='RENEWAL: OBSERVED\n' err='' OK
tick substring msg                               rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
failed msg                                       rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
renewed empty                                    rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
renewed numeric                                  rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
other role                                       rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
top-level array                                  rc=1 out='RENEWAL: TICK_NOT_OBSERVED\n' err='' OK
missing log                                      rc=2 out='RENEWAL: LOG_FILE\n' err='' OK
since-ms=-1                                      rc=1 out='RENEWAL: CONFIG_FORMAT\n' err='' OK
since-ms=abc                                     rc=1 out='RENEWAL: CONFIG_FORMAT\n' err='' OK
since-ms=1.5                                     rc=1 out='RENEWAL: CONFIG_FORMAT\n' err='' OK
since-ms=inf                                     rc=1 out='RENEWAL: CONFIG_FORMAT\n' err='' OK
== SUMMARY G BAD= 0
RC=0
```

### З. `attack_h.py` — реальный `EFBIG` на середине записи второго файла

```
== H: огромный image делает overlay > RLIMIT_FSIZE, runtime < RLIMIT_FSIZE: второй файл рвётся на середине записи (реальный EFBIG)
fresh                          rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=0 OK
fresh-nested(a/b/c)            rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=0 OK
existing-empty-0750            rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=0 OK
existing-foreign-0750          rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=0 OK
existing-stale-both            rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=0 OK
existing-stale-runtime-only    rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=0 OK
prepared-equal-loose-modes     rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=0 OK
prepared-overlay-differs       rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=0 OK
== SUMMARY H BAD= 0
```

### И. `attack_k.py` — прерывание посреди материализации (наблюдение Р-6)

```
KeyboardInterrupt  fresh                  вышло=KeyboardInterrupt остаток_разницы=2 ['candidate with spaces', 'andidate with spaces/renewal-runtime.cjs']
KeyboardInterrupt  existing-stale-both    вышло=KeyboardInterrupt остаток_разницы=2 ['candidate with spaces', 'andidate with spaces/renewal-runtime.cjs']
SystemExit         fresh                  вышло=SystemExit остаток_разницы=2 ['candidate with spaces', 'andidate with spaces/renewal-runtime.cjs']
SystemExit         existing-stale-both    вышло=SystemExit остаток_разницы=2 ['candidate with spaces', 'andidate with spaces/renewal-runtime.cjs']
```

### К. Пробы непойманных мутантов (Р-1…Р-4)

`tmp/gap_demo2.py` — наблюдаемое отличие мутантов от честного кода (первые пять строк — честный контроль):

```
[honest                        ] существующий каталог 0755 -> rc=0 RENEWAL: PREPARED режим_каталога=0o700
[honest                        ] повтор при равном содержимом и 0644 -> rc=0 RENEWAL: PREPARED режимы_файлов=['0o600', '0o600']
[honest                        ] image из пробелов -> rc=1 RENEWAL: COMPOSE_FORMAT каталог_кандидата_создан=False
[honest                        ] api не словарь -> rc=1 RENEWAL: COMPOSE_FORMAT каталог_кандидата_создан=False
[honest                        ] time=true, since-ms=1 -> rc=1 RENEWAL: TICK_NOT_OBSERVED
[folder-chmod-700-removed      ] существующий каталог 0755 -> rc=0 RENEWAL: PREPARED режим_каталога=0o755
[stable-early-chmod-removed    ] повтор при равном содержимом и 0644 -> rc=0 RENEWAL: PREPARED режимы_файлов=['0o644', '0o644']
[strip-removed                 ] image из пробелов -> rc=0 RENEWAL: PREPARED каталог_кандидата_создан=True
[early-mkdir-whitespace-value  ] image из пробелов -> rc=1 RENEWAL: COMPOSE_FORMAT каталог_кандидата_создан=True
[early-mkdir-api-not-dict      ] api не словарь -> rc=1 RENEWAL: COMPOSE_FORMAT каталог_кандидата_создан=True
[observe-bool-time-allowed     ] time=true, since-ms=1 -> rc=0 RENEWAL: OBSERVED
восстановлено: True
```

`tmp/gap_demo.py`, `tmp/gap_demo6.py` — ссылки на месте файла:

```
=== МУТАНТ upfront-symlink-removed
  attack_c.py: rc=0 DEFECT-строк=0
  attack_b.py: rc=0 DEFECT-строк=3
     overlay-symlink-to-file                        rc=0 out='RENEWAL: PREPARED\n' err='' diff=3  DEFECT
     overlay-symlink-dangling                       rc=0 out='RENEWAL: PREPARED\n' err='' diff=3  DEFECT
     runtime-symlink-to-file                        rc=0 out='RENEWAL: PREPARED\n' err='' diff=3  DEFECT
=== МУТАНТ upfront-nonfile-removed
    overlay-fifo                                   rc=1 out='RENEWAL: INTERNAL_ERROR\n' err='' diff=0  DEFECT
    runtime-fifo                                   rc=1 out='RENEWAL: INTERNAL_ERROR\n' err='' diff=0  DEFECT
    == SUMMARY B BAD= 2
=== МУТАНТ upfront-both-removed
    overlay-symlink-to-file                        rc=0 out='RENEWAL: PREPARED\n' err='' diff=3  DEFECT
    overlay-symlink-dangling                       rc=0 out='RENEWAL: PREPARED\n' err='' diff=3  DEFECT
    runtime-symlink-to-file                        rc=0 out='RENEWAL: PREPARED\n' err='' diff=3  DEFECT
    overlay-fifo                                   rc=1 out='RENEWAL: INTERNAL_ERROR\n' err='' diff=0  DEFECT
    runtime-fifo                                   rc=1 out='RENEWAL: INTERNAL_ERROR\n' err='' diff=0  DEFECT
    == SUMMARY B BAD= 5
```

`tmp/gap_demo5.py` — четыре мутанта без отличий в шести пробах (a,b,c,e,f,h; формат `скрипт:строки_DEFECT+сумма_BAD`):

```
upfront-nonfile-removed            отличий_в_пробах=4 (a:0+0 b:2+2 c:0+0 e:0+0 f:0+0 h:0+0)
upfront-both-removed               отличий_в_пробах=10 (a:0+0 b:5+5 c:0+0 e:0+0 f:0+0 h:0+0)
upfront-folder-nondir-removed      отличий_в_пробах=0 (a:0+0 b:0+0 c:0+0 e:0+0 f:0+0 h:0+0)
api-dict-check-removed             отличий_в_пробах=0 (a:0+0 b:0+0 c:0+0 e:0+0 f:0+0 h:0+0)
stable-open-mode-644-transient     отличий_в_пробах=0 (a:0+0 b:0+0 c:0+0 e:0+0 f:0+0 h:0+0)
mkdir-mode-755-transient           отличий_в_пробах=0 (a:0+0 b:0+0 c:0+0 e:0+0 f:0+0 h:0+0)
восстановлено: True
```

`tmp/gap_demo3.py` — mtime каталога и пересоздание файла при откате:

```
=== МУТАНТ rollback-skip-folder-mtime
  attack_c.py: rc=0 DEFECT-строк=12
     existing-empty-0750            fail=chmod#2  DEFECT residue diff=1
     existing-empty-0750            fail=chmod#3  DEFECT residue diff=1
     existing-empty-0750            fail=open#2  DEFECT residue diff=1
     existing-empty-0750            fail=write#1  DEFECT residue diff=1
  attack_b.py: rc=0 DEFECT-строк=0
  attack_h.py: rc=0 DEFECT-строк=3
     existing-empty-0750            rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=1 DEFECT
     existing-foreign-0750          rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=1 DEFECT
     existing-stale-runtime-only    rc=1 out='RENEWAL: COMPOSE_FORMAT\n' err='' residue=1 DEFECT
=== МУТАНТ rollback-new-inode
  attack_c.py: rc=0 DEFECT-строк=0
  attack_b.py: rc=0 DEFECT-строк=0
  attack_h.py: rc=0 DEFECT-строк=0
```

`rollback-new-inode`, повтор кампании 8 раз одним мутантом (`python3 tmp/mutate.py rollback-new-inode`), сырой вывод:

```
MUTATION rollback-new-inode: predicted=RED actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]  <== PREDICTION_MISMATCH
MUTATION rollback-new-inode: predicted=RED actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]  <== PREDICTION_MISMATCH
MUTATION rollback-new-inode: predicted=RED actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]  <== PREDICTION_MISMATCH
MUTATION rollback-new-inode: predicted=RED actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]  <== PREDICTION_MISMATCH
MUTATION rollback-new-inode: predicted=RED actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]  <== PREDICTION_MISMATCH
MUTATION rollback-new-inode: predicted=RED actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]  <== PREDICTION_MISMATCH
MUTATION rollback-new-inode: predicted=RED actual=GREEN rc=0 ['CELLS 266 FAILURES 0'] RED=[]  <== PREDICTION_MISMATCH
MUTATION rollback-new-inode: predicted=RED actual=RED rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-overlay-write-failure RED EFFECT_BEFORE_VALIDATION']
```

`tmp/inode_reuse.py` — переиспользование номера inode после `unlink` и немедленного создания:

```
каталог фикстур (там B создаёт миры): тот же inode после unlink+create: 200/200; ФС: 5089485779073816954
TMPDIR: тот же inode после unlink+create: 200/200; ФС: 5089485779073816954
fs-type=ext2/ext3
```

`tmp/alt_honest.py` (B на честных альтернативных писателях, `tmp/mut2`) и `tmp/alt_honest2.py` (нейтральная проба H на тех же писателях; `H1` — моя самодельная альтернатива с временным файлом без очистки при отказе, в доказательство не берётся):

```
ALT H1-atomic-rename-writer: rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-overlay-write-failure RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION']
ALT H2-pathlib-writer: rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-overlay-write-failure RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION']
ALT H3-open-builtin-writer: rc=1 ['CELLS 266 FAILURES 1'] RED=['compose-format-overlay-write-failure RED RC_OR_OUTPUT,EFFECT_BEFORE_VALIDATION']
ALT H0-original: rc=0 ['== SUMMARY H BAD= 0'] defects=[]
ALT H1-atomic-rename-writer: rc=0 ['== SUMMARY H BAD= 16'] defects=["fresh                          rc=1 out='RENEWAL: COMPOSE_FORMAT\\n' err='' residue=2 DEFECT", ...]
ALT H2-pathlib-writer: rc=0 ['== SUMMARY H BAD= 0'] defects=[]
ALT H3-open-builtin-writer: rc=0 ['== SUMMARY H BAD= 0'] defects=[]
restored: True
```

## МОДЕЛЬНЫЙ СЛЕД

Команда `bash scripts/models_actual.sh --tsv --bind --session Adv261e` (rc 0), вывод полностью, поля разделены TAB:

```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv261e	0fe10f14b62da45b9689fb156ddecf2428ab050c
adversary	openai-codex/gpt-6.1-terra	allowed	Adv261e	0fe10f14b62da45b9689fb156ddecf2428ab050c
adversary	zai/glm-5.3	denied	Adv261e	0fe10f14b62da45b9689fb156ddecf2428ab050c
adversary	anthropic/claude-sonnet-5-5	denied	Adv261e	0fe10f14b62da45b9689fb156ddecf2428ab050c
```

Назначение роли по резолверу — `node scripts/roles.ts --resolve-model adversary --root <клон>` → `advisor	openai-codex/gpt-6.1-terra	zai/glm-5.3	true` (тир, назначенная модель, объявленный фолбэк тира, autoFallback).

Сверка этой трассы дверью — `bash scripts/check_sud_model.sh --verdict adversary --trace <файл с выводом выше> --object 0fe10f14b62da45b9689fb156ddecf2428ab050c --session Adv261e --root <клон>` → rc 1, stderr: `ОТКАЗ: фолбэк вне списка тира: adversary на anthropic/claude-sonnet-5-5, тир advisor (Н-270)`.

Человекочитаемый `bash scripts/models_actual.sh --session Adv261e` → rc 1: «роль сессии architect, заявлена модель openai-codex/gpt-6.1-sol» (умолчание зоны, не роль судьи), «anthropic/claude-sonnet-5-5 openai-codex/gpt-6.1-terra zai/glm-5.3 делегировано 0», «гейт по ПОСЛЕДНЕЙ: РАСХОЖДЕНИЕ»; значима трасса `--tsv --bind` выше.

Что это значит. Сессия начата на назначенной модели (две строки `allowed`); далее трасса фиксирует две смены через content-fallback (`denied`): на `zai/glm-5.3` — объявленный фолбэк тира `advisor` — и на `anthropic/claude-sonnet-5-5`, которого в списке тира нет. Вторая смена — причина rc 1 двери `check_sud_model --verdict`: по её собственному правилу такой вердикт не материализуется. Какая часть работы на какой модели сделана, трасса не различает (она хранит смены моделей, а не авторство шагов), поэтому строка `СУД` перечисляет все модели трассы в порядке её строк, а не одну. Я не выдаю этот вердикт за вердикт судьи своей модели и не объявляю его принятым дверью. Содержательные выводы получены детерминированными запусками: команды и их вывод приведены выше и повторяются независимо от того, какая модель их читает; блок Б-1 воспроизводится пятнадцатью строками сниппета из его раздела без моих проб. Решение — материализовать вердикт как есть либо перезапустить суд на назначенной модели — за оркестратором (`roles/critic.md` §Независимость); мой вывод от него не зависит.
