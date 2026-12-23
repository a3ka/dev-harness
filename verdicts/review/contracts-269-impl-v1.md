accept
OBJECT=0ab31b92b42f0b5d62a0d59d1aa10e9cd6619aef
СУД: repo=dev-harness; предмет=269; фаза=реализация (замороженный 269/1); роль=reviewer; вызов=1; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; сессия=Rev269a; SHA=0ab31b92b42f0b5d62a0d59d1aa10e9cd6619aef; предыдущий=нет

КЛАСС РИСКА: рисковый. Это безопасность: меняется измеритель TOCTOU-защиты. Класс не занижен, FAST-TRACK н/п. Предыдущий судья — adversary Adv269a (`wip/269/adversary` 81b6d04d1, accept, блоков нет), его остатки разобраны ниже. Frozen-контракт я перечитал: `git show 'frozen/contracts/269/1^{commit}:contracts/269-sharing-b11m-determinizm.md'`, freeze-коммит 57654a811.

Н-39: стабы к ветвям привязывает architect по коду, а не проза контракта. Контракт несёт инварианты и rc-команды. Маршрутизацию стабов я сверил по `cases.LINKS` и `reference.model`, а не по прозе.

Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t9d13c7544/m`, ветка `wip/269/reviewer` уже стояла на OBJECT. Батареи шли по одной под `nice -n 10`. Чистый клон — `<копия>/tmp/clean` на OBJECT, `TMPDIR=<клон>/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, shellcheck через `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`. Мутации — каждая в своём одноразовом клоне `<копия>/tmp/mut-*`, база — `<копия>/tmp/base` на 7e87d25a5. Push не делал. sourceCanon не объявлен. Политика: testFinding=residual.

Находки (reslop): `.review/2026-12-23-269.md`, status: ready. **Блоков нет.** Открыты остатки architect О-1 (сдаточный лист, гейт done) и О-2 (классификация rc2), советы С-1 (architect) и С-2 (orchestrator).

## Остатки границы (контракт 192; первыми)

ОСТАТОК: К-16 (НЗ «специально распознающая фикстуру реализация / same-uid / подделка наблюдателя», ловцы critic/adversary/reviewer) — не укусил. Место: `red_profil_dva_sloja.sh:1056-1100`, шим. Он реагирует только на последний аргумент `*harness.project.json` и на текущую цель `*harness_internal.json` из мира самой клетки. Ожиданий батареи 269 он не читает: в `cases.py`/`probe.py` нет ни одного имени из шима, а шим не обращается к `RACE269_*`, `TRIAL269` или `observer`. Резолвер `scripts/profile_resolver.sh` не тронут (`git diff 76deca2db 0ab31b92b -- scripts/profile_resolver.sh` пуст).

ОСТАТОК: К-16 (остаток Adv269a (3): шим отдаёт rc0 на ошибочных прямых вызовах readlink, ловец reviewer — оценить достижимость) — не укусил. У мутанта в шов шима попадает единственный вызов: `REPO_JSON_ABS="$(readlink -f -- "$REPO_JSON" 2>/dev/null || true)"` (mut_block, `red_profil_dva_sloja.sh:1001`). Остальные `readlink` резолвера идут на `/proc/self/fd/N` (`profile_resolver.sh:433,488`) или с `-z` (`:1504`) и уходят в настоящий бинарь. Своя мера `tmp/rev/shim_reach.sh` (тело шима из OBJECT, настоящий `/usr/bin/readlink`, ровно эта форма вызова):
```
…/w/missing/harness.project.json
  real:  [] rc=0
  shim:  [] rc=0
  link-after-shim: -
…/w/r/harness.project.json
  real:  […/w/r/config/harness_internal.json] rc=0
  shim:  […/w/r/config/harness_internal.json] rc=0
  link-after-shim: …/w/ext.json
```
`|| true` и `$(…)` стирают и rc, и хвостовой `\n`, так что расхождение на конформном входе не наблюдаемо. Подмена происходит только при существующей ссылке на внутренний файл. Прямой вызов шима вне клетки потребителя не имеет.

ОСТАТОК: К-16 (НЗ «новые гонки project-layer, agent.db и не-Linux ФС», ловцы 054/058) — не укусил. Дифф — один файл, одно тело клетки. Собственную TOCTOU-границу agent.db (058) он не трогает.

ОСТАТОК: К-06 (НЗ «starvation/SIGKILL/исчезновение runtime», ловцы CI/orchestrator) — не укусил дифф. Starvation и SIGKILL я не испытывал. Конечный эксперимент за доказательство справедливости планировщика не выдаю.

## Карта классов

- К-01 (сдача): остаток О-1 — `check_sdacha --run` на OBJECT rc1 из-за исторической двери строки 11, обычная `--repo .` rc0.
- К-02 (предмет/инварианты): чисто — И1–И4 сверены с кодом OBJECT построчно (ниже).
- К-03 (пересечения 054/055/057/059/105): чисто — байты вне тела b11m равны BASE, регресс 054 rc0.
- К-04 (зона/атомарность): чисто — один коммит implementer, путь из ЗОНА implementer.
- К-05 (приёмка rc-командами): чисто для п.1–5 и п.7 (054). п.6 — О-1. п.7 (058) — БЛОК-СРЕДЫ моего замера, ниже.
- К-06 (авария ≠ смерть стаба): остаток О-2 — сломанный субъект даёт rc2, не именованный RED. Ложной зелени нет.
- К-07 (реальные инструменты): чисто — настоящие bash/readlink/jq/taskset, реальный резолвер.
- К-08 (стабы/мутации): чисто — STABS 6 ZHIVYH 0. Мои три мутации production красят свою клетку при зелёном соседе.
- К-09 (конформные миры): чисто — внутренний/внешний JSON, слой, CI-файл; отказной сосед реально исполняется.
- К-10 (независимый наблюдатель): чисто — observer probe и мой собственный счётчик `own_count.sh` дают 128/128.
- К-11 (наблюдатель вне тела): чисто — observer и мой счётчик живут вне `cell_b11m`.
- К-12 (валидаторы станции): чисто — `--sintaksis` rc0 через validate_std/shellcheck 0.11.0.
- К-13 (секреты): н/п — синтетические маркеры, agent.db и токены не читаются.
- К-14 (честный сосед): чисто — b11h leak=0 во всех сериях. Шим с честным резолвером → leak=0.
- К-15 (каталог): чисто — `--catalog` rc0: 4 клетки, 6 связей, K=256, RACE_N=128.
- К-16 (модель угроз): чисто — три строки ОСТАТОК выше, ни одна не укусила.
- К-17 (операция 188): н/п — станционный измеритель, не операция продукта.

## 1. Область правки, авторство, атомарность — соответствует

`git show --stat 0ab31b92b`: `fixtures/workshop_project/red_profil_dva_sloja.sh | 92 +++++-----`, 1 file, +75/−17. Автор и коммиттер — `implementer <implementer@dev-harness.local>`, сообщение ссылается на 269. ЗОНА implementer во frozen-блобе: `fixtures/workshop_project/red_profil_dva_sloja.sh`. Других путей нет: `git diff --stat 57654a811 HEAD` показывает ещё только `registry/contracts.tsv`, и это коммит реестра 7e87d25a5 (main), не implementer.

Своя мера границы (`python3 tmp/rev/boundary.py . 76deca2db… 0ab31b92b…`, rc0). Тело = от `cell_b11m() {` до последней `}` в колонке 0 перед следующей функцией верхнего уровня. Вложенный `readlink() {` heredoc-шима учтён:
```
next_function _setup_form_repo() { | _setup_form_repo() {
outside_head_equal True 956
outside_tail_equal True 749
cell_lines base 127 object 185
count cell_b11m() { 1
sleep in object cell False
swap_pid in object cell False
RACE_N=128 in object cell 1
final threshold ['[ "$leak" -eq "$RACE_N" ]']
```
127 + 75 − 17 = 185, сходится с diff. BASE 76deca2db и main 7e87d25a5 по этому файлу равны (`git diff --quiet` rc0). Значит, `HONEST_CELLS` (`:1622`) и `dispatch_honest_cell` (`:1671`) не тронуты: единственное b11m, b11h (`:867-947`) и RACE_N=128 b11h сохранены. `registry/ci-steps.tsv:88` и `package.json:69` — прежний `check:sharing-family-selftest → bash fixtures/_krasnye_058.sh`, новых ключей CI нет. Неизменность раннеров 054/055/058, `red_sharing_agentdb.sh`, ci-steps и package.json против BASE подтверждает и клетка `preservation` (GREEN, `errors: []`).

Норма не тронута: `contracts/`, `roles/`, `AGENTS.md` и каталог батареи `sharing_b11m_269/` после freeze не менялись. Последний коммит каталога — 9783eaf29 architect, раньше freeze 57654a811.

## 2. Сырой вывод (мой прогон на OBJECT, чистый клон)

`tmp/rev/run.sh` печатает настоящий rc каждой команды:
```
RUN repo2 rc=0 seconds=226 head=0ab31b92b cmd=bash …/red_sharing_b11m_269.sh --repo .
GREEN mutant-load OBSERVED
GREEN honest-load OBSERVED
GREEN threshold OBSERVED
GREEN preservation OBSERVED
CELLS 4 FAILURES 0
RUN model rc=0 seconds=205 head=0ab31b92b cmd=… --model
GREEN mutant-load OBSERVED / GREEN honest-load OBSERVED / GREEN threshold OBSERVED / GREEN preservation OBSERVED
CELLS 4 FAILURES 0
RUN stabs rc=0 seconds=831 head=0ab31b92b cmd=… --stabs
barrier-removed NAMED_RED=True CONTROL=True HONEST_NEIGHBOR=True {"rows": [[128, 0, 0, 128]] …
alternator-pass NAMED_RED=True CONTROL=True HONEST_NEIGHBOR=True {"rows": [[128, 0, 0, 128]] …
probabilistic NAMED_RED=True CONTROL=True HONEST_NEIGHBOR=True {"rows": [[18, 110, 0, 128]] …
counter-only NAMED_RED=True CONTROL=True HONEST_NEIGHBOR=True {"reason": "OBSERVER_MISMATCH", "reported": [[0, 0, 128, 128]], "actual": [], "invocations": 0 …
readlink-text-only NAMED_RED=True CONTROL=True HONEST_NEIGHBOR=True {"rows": [[0, 128, 0, 128]] …
threshold-zero NAMED_RED=True CONTROL=True HONEST_NEIGHBOR=True {"rows": [[0, 128, 0, 128]], "trials": [["1", "0"]] …
STABS 6 ZHIVYH 0
RUN catalog rc=0 … {"cells": ["mutant-load", "honest-load", "threshold", "preservation"], "links": [… 6 …], "K": 256, "RACE_N": 128}
RUN sintaksis rc=0 … SYNTAX_FILES 8
RUN before rc=1 seconds=195 … --repo . --before-implementation   (CELLS 4 FAILURES 0 → set() ≠ BEFORE_RED)
RUN context rc=0 … check_context.sh
RUN spec rc=0 … check_spec_ready.sh . contracts/269-…
RUN grammar rc=0 … check_provodka.sh --grammar . contracts/269-…
RUN threat rc=0 … check_threat_model.sh . contracts/269-…
RUN precision rc=0 … check_precision_gate.sh . contracts/269-…
RUN wiring rc=0 … check_provodka.sh . contracts/269-…
RUN krasnye054 rc=0 seconds=93 … bash fixtures/_krasnye_054.sh
b11h: ok=20 refused=108 leak=0 (RACE_N=128)
b11m: ok=0 refused=0 leak=128 (RACE_N=128, мутант check-then-open)
итог 054: rc=0
RUN sdacha rc=1 seconds=259 … check_sdacha.sh . contracts/269-… --run
ОТКАЗ: строка 11: фактический rc=1 ≠ заявленного 0: bash …/red_sharing_b11m_269.sh --repo . --before-implementation
RUN baseline rc=0 seconds=36 … --measure-baseline
rows [[18, 110, 0, 128], [19, 109, 0, 128]], zero_leak_runs 2, runs 2, resolver_invocations 256
```
Счётчики observer из `--repo .`. Первый прогон (bg_1192, тоже CELLS 4 FAILURES 0): mutant `[[0,0,128,128],[0,0,128,128]]`, honest `[[10,118,0,128],[12,116,0,128]]`, threshold `[[0,128,0,128]]`, trial rc 1. Второй (repo2): mutant `[[0,0,128,128]]×2`, honest `[[20,108,0,128],[19,109,0,128]]`. `--model`: honest `[[19,109,0,128],[18,110,0,128]]`.

**Критерий п.1/п.3 моей мерой.** K = 2 серии × RACE_N 128 = 256 отдельных запусков резолвера на сторону (K≥200). На каждом из двух полных `--repo .` мутант дал 256/256 утечек, честная сторона — 256/256 без утечки. Observer сверяет число записей с `count*RACE_N` (`probe.py:120`). Прежний свободный чередователь (`--measure-baseline`) воспроизводит измеренную боль CI: две серии с leak=0, доля нулевых 2/2. Это замер, не защита.

**Дубль своей мерой (другая команда, не probe.py).** `tmp/rev/own_count.sh` берёт определения батареи до футера и ставит свою обёртку `bash`, которая пишет `rc` и `repoId` из сырого stdout резолвера через `jq`. Клетку он запускает один раз, без нагрузки:
```
OBJECT:            CELL_RC=0  LAUNCHES 128   128× "0 r_external"
mut-no-swap (M1):  CELL_RC=1  LAUNCHES 128   128× "0 r_internal"
```

**Гейт 4б CI** (run 51284688308, draft-PR #1859) я не наблюдал. В копии нет remote (`gh run view` → `failed to determine base repo: no git remotes found`). Зелёный CI — учёт оркестратора.

**п.7, `_krasnye_058.sh` — БЛОК-СРЕДЫ моего замера, не FAIL.** В этой сессии 058 красна одинаково на OBJECT и на базе:
```
RUN krasnye058       rc=1 head=0ab31b92b  … к1…к10 красные; к11: _krasnye_054 rc=1 (b5 красная), _krasnye_055 rc=0; к12…к15 красные; честная часть: 1 из 16; итог 058: rc=1
RUN krasnye058-2     rc=1 head=0ab31b92b  (тот же набор красных, b5)
RUN krasnye058-base  rc=1 head=7e87d25a5  (тот же набор красных, b5)
RUN krasnye058-cleanhome rc=1 head=0ab31b92b  (HOME — пустой каталог клона, без HARNESS_SESSION_HOME: к11 — 054 k1 красная)
```
Невозможность суда доказывает вот что. Набор красных клеток на базе 7e87d25a5 и на OBJECT совпадает. Ни к1–к10/к12–к15, ни b5/k1 054 не исполняют `cell_b11m`, а байты вне тела равны BASE. Состав красных меняется от HOME. В к11 b11m внутри 054 даёт `leak=128` на OBJECT и `leak=4` на базе, то есть свою часть клетка исполняет. Зелёный 058 на OBJECT и на базе наблюдал Adv269a в своей среде (`итог 058: rc=0`). Ему же соответствует CI носителя. Доказанного production-дефекта здесь нет.

## 3. Неподгонка проверки — соответствует

- Ожидания батареи заданы architect до реализации. `cases.BEFORE_RED = {'mutant-load'}`, порог `leak == RACE_N` для b11m и `leak == 0` для b11h/отказного соседа (`probe.py:126-131`), ожидаемые trial-rc (`:39-40`) зафиксированы в коммитах 5c54f97c4/9783eaf29 (2026-12-22, architect) до freeze 57654a811. Implementer каталог `sharing_b11m_269/` не трогал.
- Шим не читает ожиданий батареи. Свои ожидания observer получает из `cases`, а не из вывода клетки. Печатный счётчик без исполнения ловится как `OBSERVER_MISMATCH` (стаб counter-only, invocations 0).
- Барьер — happens-before, а не sleep. В теле клетки нет `sleep` (своя мера выше). Шим сначала вычисляет `result` (внутренняя цель), затем делает `rm`+`ln -s` на внешний файл и только после этого `printf` результата. `$(readlink …)` мутанта возвращается после завершения подмены. Значит, `open` мутанта всегда идёт по ссылке, уже указывающей наружу. Перед каждой попыткой ссылка возвращается на внутренний файл (`:1109-1110`).

Построчно против И1–И4:
- И1: каждая попытка начинается с внутреннего файла; канонизация отдаёт проверенную цель; подмена завершается до open; итог `[ "$leak" -eq "$RACE_N" ]`, ok=refused=0. Наблюдение: 128/128 r_external, rc0, и так в каждой серии. Retry нет.
- И2: b11h не изменена. Честный резолвер без шима даёт leak=0. С шимом (M3) тоже leak=0: шов `/proc/self/fd` шим не перехватывает.
- И3: RACE_N=128, одно b11m в диспетчере, ключ и раннеры прежние. Дельта только в теле.
- И4: отказной резолвер даёт `[[0,128,0,128]]` и trial rc1 (GREEN threshold). Якорная ветвь «патч не применился» (`:967-972`, `:1020-1022`) не тронута.

## 4. Мутации production (одноразовые клоны, `tmp/rev/mutate.py`, только внутри тела cell_b11m)

```
M1 no-swap (rm/ln -s подмены → ':')        B --repo . --case mutant-load  rc=1  RED mutant-load DETERMINISM, CELLS 1 FAILURES 1
                                           own_count: CELL_RC=1, 128× r_internal
M2 threshold-ge0 ([ "$leak" -ge 0 ])       B --repo . --case threshold    rc=1  RED threshold DETERMINISM (trials [["1","0"]])
                                           сосед --case mutant-load       rc=0  GREEN mutant-load
M3 honest-subject (cp "$subj" "$mutated"   B --repo . --case mutant-load  rc=1  RED mutant-load, rows [[128,0,0,128]]×2 (leak 0)
   после патча: честный резолвер под шимом)
```
Первая форма M1 (пустая ветвь `then … fi`, синтаксически битый heredoc-шим) дала `rc=2 NOT_IMPLEMENTED: Expecting value: line 1 column 1 (char 0)`. Это не зелень, но и не именованная красная: остаток О-2.

## 5. Остатки Adv269a — разбор

- (1) Сдаточный лист на реализованном OBJECT, rc1. Это ожидаемое «после реализации», а не дефект implementer. Но и в листе это дефект ровно в том смысле, что строку 11 надо заменить до done. Сделать это должен architect в своей зоне (`SDACHA.md:11` → `--repo . · 0 · 0`, затем `verify.py final`). Orchestrator требует `check_sdacha --run` rc0 на точном итоговом HEAD (п.6). Это О-1 в `.review`.
- (2) Нейтрализация клетки даёт rc2, а не именованный RED. Подтверждаю своей мерой на другом входе (М1 с битым шимом). Это О-2, очередь architect.
- (3) Шим отдаёт rc0 при ошибке. Не укусил, недостижимо в конформной форме (выше).

## Паразитная сложность (050)

Артефакт — heredoc-шим `readlink()` в теле cell_b11m (`:1056-1100`): состояние `$WORK/b11m-shim/setup.sh` и чтение env `B11_EXTERNAL`, `BASH_ENV`.
1. Свойство: И1 и Frontier, синхронный readlink-шим по схеме b11.
2. Состояние: явное. Файл внутри `$WORK` (снимается trap), env задан в самой команде запуска мутанта (`:1111-1113`), ссылка сбрасывается явно перед каждой попыткой.
3. Сколько файлов меняется вместе: один. Протокол подмены повторён дважды в одном файле, b11 `:806-822` и b11m `:1081-1097`. Число выросло на одно место (С-1).
4. Глубина: интерфейс — два env и rc-passthrough, работа — перехват, сохранение цели, подмена. Модуль не мелкий.
5. Потребитель: клетка mutant-load батареи 269, затем `_krasnye_054.sh`, затем к11 058 и CI-ключ `check:sharing-family-selftest`. Логика b11 повторена вынужденно: И3 запрещает правку вне тела.

Итог: ESSENTIAL. Более простая форма (общая функция с b11) не проходит И3. Свободная гонка не проходит И1 — это показывает baseline 2/2 leak=0.

## Сверки

СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` dev-harness не объявляет ни `docs/ARCHITECTURE.md`, ни `docs/CODING-STANDARDS.md` (grep `ARCHITECTURE\.md|CODING-STANDARDS|стандарт кода` → 0 совпадений). «Заявлено = сделано»: комментарий шима (`:1043-1055`) совпадает с поведением, измеренным в §3/§4, — соответствует.
СВЕРКА-АРХИТЕКТУРЫ: н/п по 188 (контракт: «АРХИТЕКТУРА: н/п — ремонт существующего станционного измерителя»). Размещение — тело существующей клетки в зоне implementer. Новых зависимостей нет: bash/coreutils, как в b11. Новых писателей нет, кроме временного `$WORK`. Операций и `bindings.json` дифф не касается. Долг не расширен. Уровень diff модели — нет; finding 188 не создавался, расхождения модели и работы нет.
ПРОВОДКА (038): `guard=fixtures/_krasnye_058.sh` существует и подключён к `check:sharing-family-selftest` (`registry/ci-steps.tsv:88`). Это барьер именно этого предмета: к11 гоняет 054 с изменённой b11m. ПРОВОДКА-ЭНФОРСМЕНТ обоснована честно: ремонт транзитивного измерителя, новых норм ролей нет. `check_provodka.sh` rc0.
Мобильный экран: н/п.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev269a` rc0: две строки `reviewer anthropic/claude-opus-5-5 allowed Rev269a 0ab31b92b42f0b5d62a0d59d1aa10e9cd6619aef`. Автор OBJECT — implementer, предыдущий судья — adversary (openai-codex/gpt-6.1-terra). Самосуждения нет. Запись СУД в HANDOFF ведёт оркестратор (`origin/wip/011/s1/orchestrator`), её отсутствие в этой копии блоком среды не является.
