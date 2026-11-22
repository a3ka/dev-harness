FAIL
OBJECT=98e7fe75dc35c4a5a8cae481441cc02501c725bb
СУД: repo=dev-harness; предмет=207; роль=critic; вызов=2/2 (scoped); фаза=v1; модель-план=openai-codex/gpt-6.1-terra (config/agent_models.json, apex-sol); модель-факт=openai-codex/gpt-6.1-terra (runtime; независимая сверка трассы оркестратором необходима); сессия=Crit207V2; SHA=98e7fe75dc35c4a5a8cae481441cc02501c725bb; предыдущий=verdicts/critic/contracts-207-v1.md FAIL 1e8b7316e0; исключение=нет; класс риска=обычный.

## Блок

БЛОКИРУЕТ contracts/207-check-zones-incr-odin-sud-okna.md:30 — счётчик по-прежнему пропускает повтор существующего batched author lookup, если git вызван через установленный вход `git-log`.
КЛАСС: К-08
ПРОИСХОЖДЕНИЕ: узкое-закрытие
ОБЯЗАТЕЛЬСТВО: И1 и И4 — один `log --no-walk --stdin` на непустое окно, предметная операция независимо от пути; приёмка 7 должна различать повтор суда.
СОСТОЯНИЕ: поддержанный мир батареи w1/c1 — три frozen-контракта с зонами и непустое окно; реальный Git предоставляет `/usr/lib/git-core/git-log` (`git --exec-path` = `/usr/lib/git-core`). Источник механизма — существующий в модели `g log --no-walk ... --stdin < "$TMP/w_commits"`; перед ним продублирована та же операция через `GIT_DIR="$ROOT/.git" /usr/lib/git-core/git-log --no-walk --format='%H%x00%an%x00' --stdin < "$TMP/w_commits" > /dev/null`. Никакой новый запрет значения не добавлен. `git-log` исполняется успешно и читает то же окно.
НАБЛЮДЕНИЕ: полная батарея на этой копии модели — rc 0, `KLETKI=26 ZELENYE=26 KRASNYE=0`. На c1 внешний strace содержит два успешных execve: `execve("/usr/lib/git-core/git-log", ["/usr/lib/git-core/git-log", "--no-walk", "--format=%H%x00%an%x00", "--stdin"], ...) = 0` и `execve("/usr/bin/git", ["git", "-C", "…/w1", "log", "--no-walk", "--format=%H%x00%an%x00", "--stdin"], ...) = 0`. Однако счётчик сообщает `{'rk_rev': 1, 'rk_merges': 1, 'ak': 1, 'dt': 1}`. В `probe.py:39-59` операция ищется как соседние argv `log`, `--no-walk` только после argv0; у `git-log` имя команды находится в argv0. Нужен различающий контроль предметной операции, сохраняющий зелёными честные формы вызова; конкретная реализация не предписывается.
ОБХОД: добавить второй batched lookup через штатный исполняемый `git-log` и пройти все 26 клеток при фактически двух lookup.

Это соседняя мутация прежнего блока о другом пути запуска, а не новый широкий поиск: исправление заменило проверку буквального пути на распознавание argv и realpath. Второй FAIL по той же причине. АРБИТР: созвать арбитра по конечной границе и исправлению счётчика повторных операций git; базовый бюджет 2/2 исчерпан.

### Воспроизведение блокирующей мутации

В одноразовой копии OBJECT, `TMPDIR` внутри копии, следующий код загружает настоящую батарею, заменяет модель только в её одноразовом субъекте и запускает все клетки (не меняя контракт и производственную дверь):

```python
import importlib.util, pathlib
p = pathlib.Path('fixtures/workshop_project/check_zones_incr_207/probe.py').resolve()
s = importlib.util.spec_from_file_location('probe207', p)
m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
b = m.Battery(pathlib.Path('.').resolve())
try:
    tree = b.make_scratch('tree'); base = b.make_scratch('base')
    mut = b.make_scratch('mut'); text = m.MODEL.read_text()
    anchor = '    if ! g log --no-walk'
    assert text.count(anchor) == 1
    extra = '    GIT_DIR="$ROOT/.git" /usr/lib/git-core/git-log --no-walk --format=\'%H%x00%an%x00\' --stdin < "$TMP/w_commits" > /dev/null\n'
    (mut / 'check_zones.sh').write_text(text.replace(anchor, extra + anchor))
    r = m.Runner(b, {'subj': mut, 'base': base}, tree)
    m.cells(r)
    raise SystemExit(m.report(r.results, []))
finally:
    b.cleanup()
```

Выполнено как `python3 .scratch-crit207v2/direct_full.py` rc 0; сырой итог `KLETKI=26 ZELENYE=26 KRASNYE=0`, c1 `ok ... судов={'rk_rev': 1, 'rk_merges': 1, 'ak': 1, 'dt': 1}`. Отдельная `python3 .scratch-crit207v2/attacks.py` rc 0 сняла две строки execve выше, а также: `command-v ... False, 'ak=2 ≠ 1 (судов окна)'`; `env-git ... False, 'ak=2 ≠ 1 (судов окна)'`; `stdout-newline ... False, 'stdout incr ≠ полному прогону производственной двери (байты); out модели ≠ базовой двери (полные байты/rc)'`. Пути `…/w1` в трассе — абсолютные пути одноразового мира; здесь сокращены только они.

## Закрытие прежних блоков и регресс

- На 9a0692f5f8 `python3 .scratch-crit207v2/old_k0.py` rc 0: база и модель rc 0, 0/0/0/0, stdout `b''`, одинаковые stderr и оставшийся кеш базы. Прежнее И1 безусловно требовало ненулевых судов. На OBJECT И1 согласовано с ранним выходом; `--model` подтвердил k0 0/0/0/0. Собственный K=0 с merge: база и модель rc 0, 0/0/0/0; пустое окно с K>0: 1/1/0/0, rc 0.
- `python3 .scratch-crit207v2/old_repro.py` rc 0: каждое из трёх отдельных предъявлений старой батарее — `tac rc 0`, `stdout rc 0`, `bin-git rc 0`, каждый `KLETKI=19 ZELENYE=19 KRASNYE=0`. На OBJECT прямые `W --model --mutation PATERN:K0-SUDIT-OKNO`, `PATERN:REPLAY-TAC`, `PATERN:STDOUT-DUBL`, `PATERN:GIT-INYM-PUTEM` вернули соответственно rc 1: k0 `rk_rev=1 ≠ 0`, e14 несовпадение stderr/порядка, e1 несовпадение stdout, c1 `ak=2 ≠ 1`.
- Соседний `sort` вместо `cp` при первом случайном порядке хешей прошёл e14; при предъявлении двух коммитов с обратным лексикографическим порядком `b9df3440`, `2edf7a5d` `python3 .scratch-crit207v2/sort_case.py` rc 0 вывел `sort reversed ... False` и расхождение порядка/stderr. Это показывает зависимость различимости от порядка хешей, а не заявляет ложный отказ честной модели. `echo` без текста пойман и в `--model`, и в независимом `--repo`-пути (`python3 .scratch-crit207v2/repo_stdout.py` rc 0: `stdout incr ≠ полному прогону производственной двери (байты)`). Повтор rev-list пойман: `rk_rev=2 ≠ 1`.
- Сверены сами `stabs.tsv` и якоря `probe.py`: две заглушки; `PROPUSK-SUDA-VTOROGO`, `PODMENA-VERDIKTA`, `OBREZKA-OKNA`, `KESH-OKNA-IGNOR`, `SCHETCHIK-CHECKED`, `KESH-NE-PISHETSJA`, `PROPUSK-MERGE-ISKL`, `SPASENO-NE-CHITAETSJA`, а также K0-SUDIT-OKNO, REPLAY-TAC, STDOUT-DUBL, GIT-INYM-PUTEM и их соседние предъявления имеют адресные связи. Кеш окна/контрактного replay проверяется отдельными предъявлениями KESH-OKNA-IGNOR и PROPUSK-SUDA-VTOROGO; отдельного стаба с буквальным именем «кеш контрактов» нет. `W --stabs` rc 0: `MUTACII=18 SVJAZI=18 POIMANY=18 ZHIVYH=0`. Н-39 соблюдён: связи в данных и коде, не в прозе контракта.
- `W --repo .` rc 1: `KLETKI=26 ZELENYE=20 KRASNYE=6`, красны ровно c1–c6; `W --model` rc 0: `KLETKI=26 ZELENYE=26 KRASNYE=0`. Честные h1–h4 (`/bin/git`, `command git`, симлинк, `exec -a`) зелёные 1/1/1/1. W — `bash fixtures/workshop_project/check_zones_incr_207/red_check_zones_incr_207.sh`.
- `bash scripts/check_sdacha.sh "$PWD" contracts/207-check-zones-incr-odin-sud-okna.md --run` rc 0: `СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=5)`; `bash scripts/pre_critic.sh contracts/207-check-zones-incr-odin-sud-okna.md` rc 0: `КРИТИК: дверь зелёная`.
- `check_spec_ready`, `check_ids`, `check_ceilings`, `check_provodka --grammar`, `check_precision_gate`, `check_threat_model` с аргументами приёмки 6 — каждый rc 0. `npm run check:antiplacebo -- --scope check_zones` выполнен один раз, без конкурентных записей: rc 0, `барьеров: 1 · фикстур: 42 · предъявлено красным повторным прогоном: 42`.

## Карта классов

К-01: без изменений с вызова 1; сдаточный лист и форма повторно rc 0.
К-02: без изменений с вызова 1.
К-03: без изменений с вызова 1; регресс семьи 42/42 rc 0.
К-04: без изменений с вызова 1; precision rc 0.
К-05: без изменений с вызова 1.
К-06: без изменений с вызова 1; отдельная инъекция отказа среды не выполнялась.
К-07: чисто — K=0 базы и модели и пустое окно проверены выше.
К-08: блок — прямой git-log обходит счётчик операций.
К-09: чисто по прежним блокам — K=0, merge и порядок replay предъявлены выше.
К-10: чисто по прежнему блоку — stdout-дубль и пустая строка пойманы.
К-11: чисто по прежнему блоку — сравнение stdout с заранее полученным производственным каноном, включая --repo.
К-12: без изменений с вызова 1.
К-13: без изменений с вызова 1; секреты не предмет.
К-14: чисто по изменённым предикатам — четыре честные формы git, K=0 и обычная модель зелёные.
К-15: чисто по дельте — --repo 26/20/6, --model 26/26/0, --stabs 18/18/18/0.
К-16: без изменений с вызова 1.
К-17: без изменений с вызова 1; архитектурная модель 188 не меняется.
