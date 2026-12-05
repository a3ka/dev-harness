FAIL
OBJECT=863e606dd96ee9326031ca79b1fcb79a1f840639
СУД: repo=dev-harness; предмет=235; фаза=реализация; роль=reviewer; вызов=2; сессия=Rev235b; модель-план=config/agent_models.json; SHA=863e606dd96ee9326031ca79b1fcb79a1f840639

Технический повтор вызова reviewer по реализации 235 ZAKRYT-SPAWN (SANKCIJA консультанта m3985, D11): прежний accept Rev235a (bdbc5cbda, `verdicts/review/contracts-235-impl-v1.md` на origin/wip/235/reviewer-a) не материализован дверью модели. Прочитан как факт; область, неподгонка, батарея и CI-гейты перепроверены своей мерой — с выводами Rev235a совпадают. Собственная проверка свойства закрытия Arb235a нашла ОДИН блок: после снятого снимка (лист прочитан, закрытие увидено) `predmet_zakryt` повторно смотрит на носитель (`[ -e "$put" ]`, :241) и при его исчезновении между :240 и :241 уходит на запасной путь и отвечает «не закрыт». Воспроизведено на НЕИЗМЕНЁННОЙ двери OBJECT естественной гонкой (17 из 4000 запусков: rc 0, пусто, хотя трасса показывает увиденное закрытие). Это тот же класс, что блок К-02/К-08/К-10 adversary v3 и Решение 1 Arb235a, — свойство закрытия арбитра выполнено не полностью.

СВЕРКА-СТАНДАРТОВ: н/п — AGENTS.md dev-harness не объявляет документа архитектуры/стандарта кода (docs/ARCHITECTURE.md, docs/CODING-STANDARDS.md в дереве нет); вывод Rev235a не опровергнут.
СВЕРКА-АРХИТЕКТУРЫ: н/п — контракт 235 «АРХИТЕКТУРА: н/п»; продуктовая модель 188 и sourceCanon не объявлены; нерасширение долга — второго читателя закрытия нет (см. §2).
ПРОВОДКА: guard=fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh — подключён CI-шагом check:zakryt-spawn-235-family-selftest; `bash scripts/verify_ci_parity.sh` rc 0, `bash scripts/gen_ci_steps.sh --check` rc 0; ПРОВОДКА-ЭНФОРСМЕНТ контракта (чистый энфорсмент реестра владельца) — принято, как у Rev235a.

## Объект, среда, копия

- Копия: /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev235b (git clone основного чекаута с собственным .git; origin переназначен на ssh://git@github.com/a3ka/dev-harness.git). `git fetch origin wip/235/architect-z3 wip/235/adversary-j wip/235/reviewer-a main` rc 0; `git rev-parse origin/wip/235/architect-z3` = 863e606dd96ee9326031ca79b1fcb79a1f840639 = OBJECT. `refs/frozen-hold/contracts/235/2` на origin отсутствует (`git ls-remote origin` показывает только frozen/contracts/235/1) — взят fetch'ем из основного чекаута: тег d2ba05341 → commit 9153833f5.
- Ветка: задание требует `wip/235/reviewer-b`, а `pre_judge.sh setup` и `pre_judge.sh verdict` принимают только `^wip/[0-9]{3}/reviewer$` (`setup` на reviewer-b → rc 1 `JUDGE_BRANCH_MISMATCH: ветка wip/235/reviewer-b ≠ wip/235/reviewer`). Поэтому setup/verdict/коммит выполнены на локальной `wip/235/reviewer` (HEAD = OBJECT), а `wip/235/reviewer-b` указывает на тот же коммит вердикта.
- `TMPDIR=<копия>/tmp/j bash scripts/pre_judge.sh setup --repo <копия> --object 863e606dd… --subject 235 --role reviewer` → RC=0, `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/235/reviewer`.
- Все прогоны последовательно, по одному; длинные — async с явным `echo RC=`. Живой `zamok_predmeta.sh --sudit` и живые done 179/218/087 не запускались.

## 1. Область правки

- `git diff --numstat d2e04492888fa6cab414e7919335be78535aa7b1 863e606dd` → `31 0 fixtures/workshop_project/zakryt_spawn_235/context.json`, `3 0 fixtures/workshop_project/zakryt_spawn_235/intersections.txt` — ровно два файла census, только добавления.
- Цепочка `git log --format='%h %an/%cn %s' 1892fa674..863e606dd`: `git rev-list --count` → 40 (35 обычных + 5 merge; у Rev235a «37 + 5» — расхождение счёта, на вывод о зонах не влияет); автор = коммиттер в каждом. Файлы по авторам (`git log --no-merges --name-only`, своя группировка):
  - implementer: только scripts/{check_closed_subject,lib_closed_subject,zamok_predmeta,make_task,spawn_agent,pre_judge,connect_project}.sh и .omp/extensions/spawn-guard.ts — зона implementer (контракт, строки ЗОНА).
  - orchestrator: только registry/ci-steps.tsv, registry/ci-zamery.tsv, .github/workflows/ci.yml — зона orchestrator.
  - critic: только verdicts/critic/contracts-235-v2.md.
  - architect: contracts/235-zakryt-spawn.md и fixtures/workshop_project/zakryt_spawn_235/** — зона architect; ВНЕ зоны 235 — odin_agent_140 (25e512fc5, 7c4e0dc33) и d52_bootstrap_sudej_211 (03a1599c7): `git merge-base --is-ancestor <c> 9153833f5` истинно для всех трёх — до заморозки 235/2, в кандидате, судимом critic v2; kesh_karty_239 (d2e044928) — зона architect контракта 239 (`contracts/239-kesh-karty-sudit.md:73`), правка FILES ради закрытой двери 235. Выход за зону 235 нет; совпадает с Rev235a.
- Frozen-текст: `git rev-parse 863e606dd:contracts/235-zakryt-spawn.md` = `refs/frozen-hold/contracts/235/2^{commit}:…` = a5fa3d52558138f0e85992c5ce3d3b4512781fd7; к frozen/contracts/235/1 (9efacf5858…) — `11 insertions, 11 deletions` (согласованная дельта v2, R-0445). Норма не тронута молча.

## 2. Неподгонка

`git diff --numstat refs/frozen-hold/contracts/235/2^{commit} 863e606dd -- fixtures/workshop_project/zakryt_spawn_235/ contracts/235-zakryt-spawn.md` (без логов): SDACHA.md 84/5, build.py 26/0, context.json 156/45, intersections.txt 9/0, probe.py 96/2, source.json 20/4; контракт — 0.
- probe.py: удалены только `for … in mutations():` (заменён выборкой `links` с `NOT_IMPLEMENTED: empty mutation sample` на пустой) и итог `MUTANTS={len(mutations())}` (теперь по выборке). Добавлены 8 race-клеток, `admission_race` с оракулом и разрешённой дельтой дерева в памяти ДО запуска двери, 4 стаба (second-read-error-is-open, second-read-decision, carrier-check-removed, profile-disjunction-as-conjunction). Ожидания не смягчены, `|| true`/пропусков нет.
- build.py: только добавление (CARRIER_CHECK и перенос скана в list_sheet в reference-модели). source.json: каталог 366/70/70 → 374/74/74.
- Один читатель: двери make_task/spawn_agent(×2)/pre_judge/zamok --sudit/subagent-pin/hook вызывают `scripts/check_closed_subject.sh`, тот — `predmet_zakryt` из `scripts/lib_closed_subject.sh` (grep по `check_closed_subject|predmet_zakryt|_closed_gate`). Второго источника закрытия нет.
- История блоков: adversary v1 (4bc3e628c) К-01 «неудостоверенный реестр = пропуск», К-02 «дубль SUBJECT» → клетки unknown-*/duplicate-* зелёные в моём `--repo .`; adversary v2 (721509ca5) К-01 анти-плацебо → шапка `НЕ БАРЬЕР` + семейная батарея (76e8fa8e7), К-02/К-08/К-10 гонка обычного листа → race-delete/directory/rewrite зелёные; adversary v3 (17445cdfc) symlink-срез → c855d5154 + race-link-delete зелёная; остаток critic v2 (`||`→`&&`) → стаб profile-disjunction-as-conjunction. Закрыты все, КРОМЕ части свойства Arb235a (ниже, §Блок).

## Блок Б-1 (К-02/К-08/К-10): снимок увидел закрытие — дверь отвечает «не закрыт» при исчезновении носителя между :240 и :241

ПУТЬ: scripts/lib_closed_subject.sh:240–241, :262–264 (`predmet_zakryt`).
```
240    if [ "$LISTA_PRESENT" = 1 ] && { [ ! -f "$put" ] || [ ! -r "$put" ] || [ "$(readlink -f -- "$put")" != "$f" ]; }; then return 2; fi
241    if [ -e "$put" ] || [ -L "$put" ]; then
…
258      return "$rc" # snapshot-235
259    fi
262    [ "$osnovnoj" = "$koren/registry/closed-without-done.tsv" ] || return 1
```
ОБХОД: после того как `list_sheet` снял лист (LISTA_PRESENT=1, rc=0, CLOSED_REASON=причина) и сверка носителя :240 прошла, :241 ЗАНОВО спрашивает файловую систему о носителе. Носитель, исчезнувший в окне :240→:241, ведёт в ветку «листа нет»: запасной путь `.harness/registry/…` (удостоверенно отсутствует) → `return 1` → дверь `exit 0`. Для пользовательского workflowPaths.registry — сразу `return 1` (:262). Снимок отброшен.
ОБЯЗАТЕЛЬСТВО: И1 (строка есть → rc 1 `PREDMET_ZAKRYT`; лист не удостоверен → `REESTR_ZAKRYTIJ_NEDOSTUPEN`), И2 («внутренняя допустимая ссылка листа» — штатный вход), НЕ ЗАЩИЩАЕТ №2 «допуск судит состояние чтения»; свойство закрытия Arb235a (verdicts/arbitration/contracts-235-impl-vyzov3.md, Решение 1, 82bbb9f2f): «если чтение сняло лист (LISTA_PRESENT=1), predmet_zakryt возвращает либо вердикт снимка, либо 2; переход на запасной путь и return 1 („не закрыт“) после снятого снимка невозможны, каким бы ни стал носитель $put». Собственная шапка кода :29–34 обещает то же.
СОСТОЯНИЕ (достижимое, тот же источник входа, что принят Arb235a замер 5): лист `registry/closed-without-done.tsv` — внутренняя ссылка на `closed-target.tsv` со строкой `118<TAB>closed-by-owner`; носитель транзитно отсутствует, как при `git checkout`, меняющем лист-ссылку (`unlink` → `symlink`). Профиля нет (станционная раскладка). Строку закрытия никто не удалял; цель жива.
НАБЛЮДЕНИЕ (сырой вывод; проба `<копия>/tmp/j/carrier_race.py`, вне коммита; дверь — `scripts/check_closed_subject.sh` дерева OBJECT БЕЗ правок; отдельный процесс в цикле `unlink`+`symlink` носителя с удержанием присутствия U(0, 3 мс); трасса `bash -x` в отдельный fd `BASH_XTRACEFD`, т.к. дверь глушит fd 2 вызова predmet_zakryt; «snapshot_saw_closure» = в трассе есть `CLOSED_REASON=closed-by-owner` из единственного чтения):
```
HOLD=0.003 python3 -B tmp/j/carrier_race.py <копия> <копия>/tmp/j/cr 4000 200   → RC=0 SEC=75
RUNS=3789 rc=1 stderr='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner' snapshot_saw_closure=True
RUNS=168 rc=1 stderr='ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118' snapshot_saw_closure=True
RUNS=23 rc=0 stderr='' snapshot_saw_closure=False        ← носитель отсутствовал ДО чтения: принятый остаток Arb235a
RUNS=17 rc=0 stderr='' snapshot_saw_closure=True         ← ОБХОД: чтение увидело закрытие, дверь ответила «открыт»
RUNS=3 rc=1 stderr='ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118' snapshot_saw_closure=False
TOTAL=4000 BYPASS_AFTER_SNAPSHOT=17
```
Трасса одного обхода (`bypass.trace`, строки 874–927, пути сокращены до `W/`):
```
+ CLOSED_REASON=closed-by-owner
+ return 0
+ '[' 0 = 2 ']'
+ '[' 1 = 1 ']'
+ '[' '!' -f W/registry/closed-target.tsv ']'
+ '[' '!' -r W/registry/closed-target.tsv ']'
+ '[' 1 = 1 ']'
+ '[' '!' -f W/registry/closed-without-done.tsv ']'
+ '[' '!' -r W/registry/closed-without-done.tsv ']'
++ readlink -f -- W/registry/closed-without-done.tsv
+ '[' W/registry/closed-target.tsv '!=' W/registry/closed-target.tsv ']'
+ '[' -e W/registry/closed-without-done.tsv ']'          ← носитель исчез здесь
+ '[' -L W/registry/closed-without-done.tsv ']'
+ '[' W/registry/closed-without-done.tsv = W/registry/closed-without-done.tsv ']'
+ for put in "$osnovnoj" "$zapasnoj"
+ LISTA_PUT=W/.harness/registry/closed-without-done.tsv
… list_sheet → return 1 (удостоверенное отсутствие запасного)
+ return 1
+ case "$rc" in
+ exit 0
```
Детерминированное предъявление механизма (одноразовая копия scripts/, пауза вставлена ПЕРЕД :241 — тем же приёмом, что `admission_race` батареи после list_sheet):
```
python3 -B tmp/j/carrier_race.py <копия> <копия>/tmp/j/cr 0 2000 pause   → RC=0
PAUSE control: rc=1 stdout='' stderr='ОТКАЗ: PREDMET_ZAKRYT: 118: closed-by-owner\n' snapshot_saw_closure=True target_alive=True
PAUSE delete:  rc=0 stdout='' stderr='' snapshot_saw_closure=True target_alive=True
```
Все входы (make_task, spawn_agent явный/авто, pre_judge prepare, zamok --sudit, subagent-pin, task-hook) вызывают эту дверь — обход наследуют все [INFERENCE: по grep вызовов; отдельные входы гонкой не гонялись]. Для обычного файла-листа окно то же (удаление между :240 и :241) [INFERENCE: не измерено].
ПОЧЕМУ БАТАРЕЯ ЗЕЛЕНА: `admission_race` паузит только сразу после `list_sheet` (probe.py, якорь `rc=0; list_sheet "$1" || rc=$?`), то есть ДО сверки :233/:240; окно :240→:241 клетками и стабами не адресовано (по Н-39 привязка — работа architect).
СВОЙСТВО ЗАКРЫТИЯ (не предписание реализации): после снятого снимка (LISTA_PRESENT=1) никакое последующее состояние носителя `$put` не ведёт к запасному пути или `return 1`; ответ — вердикт снимка либо 2. Исполнимость измерена в одноразовом клоне `tmp/j/feas` (одна строка: условие :241 заменено на `[ "$LISTA_PRESENT" = 1 ]`; `bash -n` rc 0): та же естественная гонка → `TOTAL=4000 BYPASS_AFTER_SNAPSHOT=0` (rc 0 только при `snapshot_saw_closure=False`, 39 — принятый остаток); пауза → `PAUSE delete: rc=1 … PREDMET_ZAKRYT: 118: closed-by-owner`; 14 адресных клеток (8 race-*, 3 check-*-inside-link, 2 check-*-fallback-closed, check-project-absent) → `FEAS CELLS=14 NONZERO=0`. Полную семью на feas не гонял. Исполнители по зонам: implementer — scripts/lib_closed_subject.sh; architect — клетка, адресующая окно после сверки носителя (красная на OBJECT), и стаб.

## 3. Сырой вывод (свой, TMPDIR=<копия>/tmp/j; W = bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh)

- `python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py` → RC=0, `FROZEN_SOURCES=138 INTERSECTIONS=362` (2.5 с).
- `W --catalog` → RC_CATALOG=0, `CELLS=374 MUTANTS=74 LINKS=74`.
- `bash scripts/check_ceilings.sh .` → RC_CEIL=0 «потолки в порядке»; `bash scripts/gen_ci_steps.sh --check` → RC_GEN=0; `bash scripts/verify_ci_parity.sh` → RC_PARITY=0 «расхождений: 0».
- `W --repo .` → RC=0 SEC=679, `CELLS=374 KRASNYE=0`; ADMISSION race-delete/race-directory/race-link-delete → `REESTR_ZAKRYTIJ_NEDOSTUPEN: 118`, race-rewrite/closed-control/link-closed-control → `PREDMET_ZAKRYT: 118: ЗАКРЫТ-НЕНУЖЕН…`, open-control ×2 → rc=0 пусто.
- `W --model` → RC=0 SEC=486, `CELLS=374 KRASNYE=0`.
- `bash fixtures/workshop_project/kesh_karty_239/red_kesh_karty_239.sh --repo .` → RC=0 SEC=414, `КЛЕТКИ 16 КРАСНЫХ 0`.
- `W --stabs` (последним, один) → STABS_RC=0 SEC=864, `MUTANTS=74 LINKS=74 ZHIVYH=0`; своим подсчётом по выводу: 74 строки `LINK … rc=1`, 0 `STAB_ZHIV`; хвост `LINK carrier-check-removed race-link-delete rc=1`, `LINK profile-disjunction-as-conjunction check-profile-broken rc=1`.
- Счётные утверждения задания/Rev235a (374/0, 374/74/74, 138/362, 16/0) подтверждены своими прогонами; число коммитов цепочки (40 = 35 + 5 merge) и файлов 863e606dd (2) — своим подсчётом.

## 4. Мутации (собственные, одноразовые клоны с собственным .git)

- М5 (не совпадает с М1–М4 Rev235a и с 74 LINK): `tmp/j/mut5/scripts/lib_closed_subject.sh:249` `if [ -L "$d" ] || [ ! -d "$d" ] || [ ! -x "$d" ]; then` → `if false; then` (родители существующего листа не удостоверяются), `bash -n` OK. `W --repo . --cell <c>`:
  - check-station-parent-link: мутант RC=1 `KRASNO … PREDMET_ZAKRYT` вместо REESTR_ZAKRYTIJ_NEDOSTUPEN; чистое дерево RC=0.
  - check-project-parent-link: мутант RC=1 KRASNO; чистое RC=0.
  - unknown-make-architect-parent-link-no-row: мутант RC=1 `KRASNO rc=0 stdout='=== make_task contract=761 …'` (пак собран — fail-open); чистое RC=0.
  ПОЙМАНА адресно.
- Окно Б-1 — не мутация, а дефект неизменённого OBJECT (см. §Блок).

## 5. Остатки и советы (не блок)

- ОСТАТОК теста (Rev235a М4, не опровергаю): task-hook пропускает неконформный `SUBJECT=0118`; ловец architect.
- ОСТАТОК теста: снятие `[ ! -r "$put" ]` в :240 проходит адресные race-клетки (замечено заданием); полная семантика держится соседними проверками; ловец architect.
- ОСТАТОК контракта (Arb235a, принят): носитель отсутствует в момент `[ -e "$f" ]` list_sheet — честное «удостоверенное отсутствие»; в моей гонке это строки `snapshot_saw_closure=False rc=0`; ловцы — owner-процедура закрытия и live-суд.
- СОВЕТ (процесс, не 235-production): d2e044928 — по тексту коммита «оформлено оркестратором из staged файлов Architect239h», но автор/коммиттер `architect`; scripts/check_zones.sh различает исполнителей по user.name. Содержимое — зона architect 239; ловец — оркестратор.
- СОВЕТ (среда): `pre_judge.sh setup/verdict` принимают только `wip/NNN/reviewer`; задание повтора выдаёт `wip/NNN/reviewer-b` — расхождение грамматики ветки повтора с дверью; ловец — оркестратор.

## Модель/трасса

`bash scripts/models_actual.sh --tsv --bind --session Rev235b | tee <копия>/tmp/j/trace.tsv` → RC_TRACE=0:
```
reviewer	anthropic/claude-opus-5-5	allowed	Rev235b	863e606dd96ee9326031ca79b1fcb79a1f840639
reviewer	anthropic/claude-opus-5-5	allowed	Rev235b	863e606dd96ee9326031ca79b1fcb79a1f840639
```
`bash scripts/check_sud_model.sh --verdict reviewer --trace <копия>/tmp/j/trace.tsv --object 863e606dd96ee9326031ca79b1fcb79a1f840639 --session Rev235b --assigned-model anthropic/claude-opus-5-5` → RC_DOOR=0, «СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт reviewer материализуется». denied-строк нет.

## Карта классов

К-01: чисто — setup rc 0; catalog rc 0; context.py rc 0 (138/362).
К-02: блок — И1/И2 и свойство Arb235a: после снятого снимка носитель, исчезнувший между :240 и :241, даёт «не закрыт» (Б-1).
К-03: чисто — блоб контракта OBJECT = frozen-hold/235/2 (a5fa3d52…), дельта к 235/1 — согласованные 11/11 строк v2.
К-04: чисто — каждый коммит цепочки в зоне автора; 140/211 до заморозки, 239 — зона architect 239; 863e606dd — два файла census, только добавления.
К-05: чисто — счётные утверждения пересчитаны своей мерой (374/0, 374/74/74, 138/362, 16/0, 40 коммитов, 2 файла).
К-06: ссылка — W --sintaksis мной не гонялся; свидетельство Rev235a (rc 0 с pinned shellcheck).
К-07: чисто — W --repo . RC=0 374/0; W --model RC=0 374/0.
К-08: блок — гонка чтений: решение снимка отброшено повторной проверкой носителя :241 (17/4000 на неизменённой двери); W --stabs STABS_RC=0 74/74/0 этого окна не адресует.
К-09: чисто — честные открытые и отсутствующие соседи зелёны во всех мирах батареи; open-control rc 0 пусто.
К-10: блок — действительные rc/stdout/stderr двери при исчезновении носителя после сверки: 0/пусто/пусто вместо отказа.
К-11: чисто — мутации и гонки только в одноразовых клонах/мирах tmp/j с собственным .git; основной чекаут не тронут.
К-12: ссылка — синтаксис по Rev235a; мои правки клонов проверены bash -n.
К-13: н/п — секретов дифф не касается.
К-14: чисто — ложного запрета открытого не найдено; race-open-control и race-link-open-control rc 0.
К-15: чисто — собственная мутация М5 поймана адресно (3 клетки); окно Б-1 клетками не адресовано — часть закрытия Б-1.
К-16: чисто — границы НЕ ЗАЩИЩАЕТ соблюдены; Б-1 не подпадает под №2: изменение после чтения, до решения.
К-17: н/п — продуктовая архитектура 188 и sourceCanon не объявлены.
