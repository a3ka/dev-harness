accept
OBJECT=10fd810ca4226be9990422cffb6be7f41b55f93e
СУД: репо=dev-harness; предмет=229; фаза=impl-v1; роль=reviewer; вызов=3 (скоупный повтор после FAIL Б-1/Б-2); модель-план=audit → @opus (фолбэк @gpt-sol), config/agent_models.json .roles.reviewer/.tiers.audit; сессия=Rev229c; предыдущий=FAIL Rev229b Б-1/Б-2 (коммит 3ad93e0a5)

# 229 — суд реализации, reviewer, вызов 3 (скоупный повтор Б-1/Б-2)

Кандидат: `wip/229/implementer` = 10fd810ca4226be9990422cffb6be7f41b55f93e (PR #1494). Контракт: `contracts/229-g1-g9-judges-policy.md`, блоб на HEAD = frozen/contracts/229/1 (`git diff --stat frozen/contracts/229/1 HEAD -- contracts/229-g1-g9-judges-policy.md` → пусто, rc 0). База дельты — c353d45fd (accept Adv229d; FAIL Rev229b).

Итог: Б-1 и Б-2 закрыты. Своя мера, красное против c353d45fd и приёмка 229 зелёные; зависимые батареи 140/167/208/211 с включённой станционной политикой тоже зелёные. Блоков нет. Советы С-1…С-5 ниже. С-2 после Б-1 стал живым: это ОСТАТОК для rollout, а не блок 229.

## Проверки

1. **База.** `git fetch origin wip/229/implementer main`, `git switch -C wip/229/reviewer FETCH_HEAD`, `git rev-parse HEAD` → `10fd810ca4226be9990422cffb6be7f41b55f93e`, совпадает с OBJECT. Тег `frozen/contracts/229/1` взят fetch'ем только 229/*.

2. **Область правки ⊆ ЗОНА (frozen/contracts/229/1, строки 103–104, `git show`).** `git diff --name-status c353d45fd HEAD` → 33 файла.
   - 8f980f74e (author `architect`): 31 файл, все под `fixtures/workshop_project/judges_policy_229/` (зона architect). Своя мера: `git diff c353d45fd 8f980f74e --name-only | grep -v '^fixtures/workshop_project/judges_policy_229/'` → пусто, rc 1.
   - 10fd810ca (author `implementer`): `harness.project.json` (+1/−0) и `scripts/judges_policy.py` (+7/−1), оба в зоне implementer (строка 104).
   - Поправка к счёту задания: там названы «judges_policy.py +8/−1» и «пачка 29 файлов». Своя мера `git diff --numstat 8f980f74e 10fd810ca` даёт `1 0 harness.project.json`, `7 1 scripts/judges_policy.py` (вместе +8/−1). `git diff --name-only c353d45fd 8f980f74e | wc -l` → 31. Расхождение только в счёте брифа; производство и зоны это не затрагивает.

3. **Атомарность.** Два коммита, каждый с префиксом «229:» и своей дельтой: фикстура architect, затем production implementer. Порядок «сначала клетки, потом код» соблюдён.

4. **Б-1 закрыт (Frontier А «Станционный профиль явно включает station»).**
   - `jq -c '.judges' harness.project.json` → `{"policy":"station"}` (harness.project.json:11).
   - `python3 scripts/judges_policy.py resolve --repo .` → `{"criticCalls": 2, "reviewerCalls": 2, "adversaryCalls": 2, "environmentRetries": 2, "interruptionRetries": 2, "onExhaustion": "arbiter", "adversary": "risk-only", "testFinding": "residual", "waitingOwner": "yield-slot"}`, rc 0. Это ровно `config/judges-policy.json .station` (сверено `cat`).
   - Ремонт фикстуры: `probe.py:65` `src.pop('judges', None)` и `probe.py:74` `layer['defaults'].pop('judges', None)`. ABSENT больше не наследует политику из ROOT. В прогоне `--repo .` при production со station клетки `policy-absent ok` и `policy-layer ok` зелёные по своей причине. Отдельный seed-контроль `python3 fixtures/workshop_project/judges_policy_229/profile_seed_229f.py` → `STATION_SEED policy-absent ok`, `STATION_SEED policy-layer ok`, RC_SEED=0: station в repo-слое и полный объект с interruptionRetries=9 в слое проекта.
   - Новая клетка `station-policy` (`probe.py:228-238`) читает профиль проверяемого корня. На `--repo .` это настоящий станционный профиль, а не мир `profile()`.

5. **Б-2 закрыт (Г-1 «Ненулевой hook даёт rc 2, БЛОК-СРЕДЫ с командой/rc»).** Код: `scripts/judges_policy.py:209-215`, `try/except OSError` → `БЛОК-СРЕДЫ: hooks.judgeSetup rc=127|126` + `HOOK_COMMAND=<argv json>: <ошибка>`, `return 2`.
   - Своя мера `bash tmp/rev229c/hooks.sh`: локальный клон своей копии на `wip/229/reviewer` при HEAD=OBJECT, `.hooks.judgeSetup` вписан jq в рабочее дерево клона, вызывается настоящий `scripts/pre_judge.sh setup --repo <клон> --object OBJECT --subject 229 --role reviewer`:
     ```
     == false hook=["false"]
     БЛОК-СРЕДЫ: hooks.judgeSetup rc=1
     rc=2
     == missing hook=["/nonexistent-rev229c-hook"]
     БЛОК-СРЕДЫ: hooks.judgeSetup rc=127
     HOOK_COMMAND=["/nonexistent-rev229c-hook"]: [Errno 2] No such file or directory: '/nonexistent-rev229c-hook'
     rc=2
     == noexec hook=["…/tmp/rev229c/w/noexec.sh"]   (chmod 600)
     БЛОК-СРЕДЫ: hooks.judgeSetup rc=126
     HOOK_COMMAND=["…/noexec.sh"]: [Errno 13] Permission denied: '…/noexec.sh'
     rc=2
     == ok hook=["true"]
     OBJECT=10fd810ca4226be9990422cffb6be7f41b55f93e
     JUDGE_SCRATCH=…/tmp/rev229c/w/tmp/j
     JUDGE_BRANCH=wip/229/reviewer
     rc=0
     == invalid policy (judges.policy="stationX")
     POLICY_INVALID: profile ОТКАЗ: значение вне алфавита: judges.policy: judges.policy: unknown unit: stationX
     rc=1
     == invalid policy partial object
     POLICY_INVALID: profile ОТКАЗ: значение вне алфавита: judges.policy: 'reviewerCalls' is a required property …
     rc=1
     ```
     Невалидная политика по-прежнему даёт rc 1 POLICY_INVALID: путь `main()` `except (ValueError, OSError, …)` (scripts/judges_policy.py:248-250) не изменён.

6. **Красное предъявлено (своя мера против сломанной реализации).** В том же клоне возвращены `harness.project.json` без `judges` и `scripts/judges_policy.py` из c353d45fd (`git show c353d45fd:scripts/judges_policy.py`), затем `W --repo <клон> --case <c>`:
   ```
   station-policy KRASNO STATION_POLICY_NOT_EXPLICIT {}                     RC=1
   setup-hook-missing KRASNO RC 1!=2 b'' b"POLICY_INVALID: [Errno 2] No such file or directory: '…/nonexistent-229-hook'\n"   RC=1
   setup-hook-not-executable KRASNO RC 1!=2 b'' b"POLICY_INVALID: [Errno 13] Permission denied: '…/setup.py'\n"           RC=1
   policy-absent ok                                                          RC=0
   ```
   Новые клетки краснеют ровно на дефектах Rev229b Б-1/Б-2 и зеленеют на OBJECT. Клон восстановлен `git checkout -- harness.project.json scripts/judges_policy.py`.

7. **Проверка не подогнана под код.** `jq` по `source.json .stab_vhod`, c353d45fd → HEAD: `{"stabs":39,"links":52}` → `{"stabs":41,"links":55}`. `diff` отсортированных пар «стаб связь» дал только три добавления (`hook-launch-policy-invalid setup-hook-missing`, `hook-launch-policy-invalid setup-hook-not-executable`, `station-policy-absent station-policy`) и ни одного удаления. `SETUP_CASES` только расширен (`probe.py:298-300`), `CASES += (*OWN_CASES, 'station-policy')`. Ожидания прежних клеток не ослаблены. `setup-hook-fails` по-прежнему требует строку `БЛОК-СРЕДЫ: hooks.judgeSetup rc=7`; проверка теперь построчная (`line in r.stderr.splitlines()`), это строже прежнего `command(r, rc, текст)`, и добавлен отрицательный якорь `HOOK_LAUNCH_IS_POLICY`. `--stabs` сверяет собственную причину новых стабов (`probe.py:415-419`, `STAB_WRONG_REASON`). Фикстуры менял architect, а не implementer.
   - Перепин `source.json` 140/5→140/7 и 224/1→224/2: своя мера `git ls-remote origin 'refs/tags/frozen/contracts/140/*' 'refs/tags/frozen/contracts/224/*'` даёт `73f515549a… refs/tags/frozen/contracts/140/7^{}` и `6081ed201c… refs/tags/frozen/contracts/224/2^{}`, ровно записанные commit. Это актуализация на последние замороженные версии, а не ослабление.

8. **Приёмка 229, сырой вывод (своя копия, `--repo .`).**
   - `bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --repo .` → первая строка `KLETKI 139 STABY 41 SVJAZI 55`, далее 139 строк `<клетка> ok`, включая `setup-hook-missing ok`, `setup-hook-not-executable ok`, `policy-absent ok`, `policy-layer ok`, `station-policy ok`, и итог `KLETKI 139 KRASNYH 0`, rc=0 (377 с).
   - `--catalog` → `KLETKI 139 STABY 41 SVJAZI 55`, RC_CATALOG=0.
   - `--sintaksis` с `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck` → `SINTAKSIS 0`, RC_SINTAKSIS=0. Без переменной: `NOT_IMPLEMENTED: SHELLCHECK_UNAVAILABLE`, rc 2. Это среда, валидатор не найден.
   - `--stabs` → `KLETKI 139 KRASNYH 0`, затем 55 строк `STAB … RED …`, `STABY 41 SVJAZI 55 ZHIVYH 0`, RC=0 (511 с). Новые связи:
     ```
     STAB station-policy-absent station-policy RED STATION_POLICY_NOT_EXPLICIT {}
     STAB hook-launch-policy-invalid setup-hook-missing RED RC 1!=2 b'' b"POLICY_INVALID: [Errno 2] No such file or directory: '…/nonexistent-229-hook'\n"
     STAB hook-launch-policy-invalid setup-hook-not-executable RED RC 1!=2 b'' b"POLICY_INVALID: [Errno 13] Permission denied: '…/setup.py'\n"
     ```
   - Дубль своей мерой (другая команда, импорт модулей): `python3 -c 'import probe, build; …'` → `CASES 139 UNIQUE 139 MUTATIONS 41 LINKS 55`. Ручной пересчёт вывода `--stabs`: 55 строк STAB, 41 различное имя (28 механических + 13 norm-Г-*), ни одной ZHIV.

9. **Влияние включённой политики на зависимые батареи.** С Б-1 дверь станции больше не legacy (`JUDGE_POLICY` ≠ null, scripts/zamok_predmeta.sh:535).
   - `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh` → `STANCIONNYE: 45 клеток …`, `KLETKI 245 KRASNYH 0`, RC_140=0.
   - `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh --stabs` → `MODEL_KLETKI 244 KRASNYH 0`, `SVJAZI 212`, `MODEL_ZHIVYH 0`, `SUBJEKT_TOZHDESTVO 147 POJMANO 0`, `SUBJEKT_SVJAZI 212`, RC_140_STABS=0.
   - `python3 fixtures/workshop_project/odin_agent_140/probe.py --model` → `MODEL_KLETKI 244 KRASNYH 0`, RC_MODEL=0.
   - Станционный контроль 140 в чистом клоне (`git clone ssh://git@github.com/a3ka/dev-harness.git /tmp/dev-harness-verify/rev229c-clone`, `git fetch origin wip/229/implementer`, `git checkout 10fd810ca…`; `bash fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh`) → 45 строк `PROBA … OK`, `PROB VSEGO 45 KRASNYH 0`, RC_STANCIJA=0. Ручной счёт PROBA по группам: p01–p09 9, p10×6, p11–p14 4, p15×5, p16×4, p17×5, p18×5, p19×5, p20 1, m01 1; итого 45.
   - `bash fixtures/workshop_project/obryv_167/red_obryv_167.sh --repo .` → `CHECKED 8 CASES; FAILURES 0`, RC_167=0.
   - `bash fixtures/workshop_project/zamok_object_predok_208/red_zamok_object_predok_208.sh --repo .` → `SUBJEKT 208: KLETKI 35 KRASNYH 0`, RC_208=0.
   - `bash fixtures/workshop_project/d52_bootstrap_sudej_211/red_d52_bootstrap_sudej_211.sh --repo .` → `SUBJEKT 211: KLETKI 91 KRASNYH 0`, RC_211=0.

10. **Опасна ли дельта для политики судей (adversary на эту дельту не вызывался).**
    - Производственный перехват узкий: только `OSError` из запуска `subprocess.run(hook)`. Ненулевой rc hook идёт прежней ветвью. Грамматика hook (argv-массив строк без NUL) судится резолвером до запуска (scripts/profile_resolver.sh:1178), поэтому `TypeError` по типу элемента недостижим. `cwd=repo` взят через `resolve(strict=True)` (scripts/judges_policy.py:178), значит `FileNotFoundError` от cwd недостижим, и 127 означает именно отсутствующий argv[0]. `ENOEXEC`/`EACCES`/`IsADirectory` → 126, как у shell. Политика и счёт здесь не задеты: setup в учёт не пишет.
    - Включение станционной политики: технический кап Г-3 (2/2) и предупреждающий Г-4 (2/2/2) теперь действуют на живой станции. Это и есть выбранная конструкция Frontier А. Зависимые батареи (п. 9) зелёные. Побочный эффект против живого журнала разобран в С-2.

## Блоки

Нет.

## Советы (не блоки)

С-1 (architect/implementer, Г-8, из Rev229b, без изменений). `policy()` (scripts/judges_policy.py:83-91) при отказе резолвера без слова «judges.policy» возвращает None, то есть legacy. Эталон модели в этом случае fail-closed. С Б-1 это стало значимее: на станции со station-политикой битый соседний ключ профиля, например `hooks.judgeSetup` не argv, молча выключает кап и пороги. Нарушения обязательства 229 не доказано: в Г-8 «отсутствие эффективного ключа не ошибка» про ключ, а не про отказ профиля.

С-2 (orchestrator/architect, интеграция Г-2/Г-3/Г-4 с 167). С Б-1 эффект стал живым, поэтому это ОСТАТОК к rollout. Маска `verdict_sessii` (scripts/zamok_predmeta.sh:1876, строка базы 167) — `verdicts/review/contracts-<NNN>-v[0-9]*.md`. Своя мера: `case verdicts/review/contracts-229-impl-v1.md in verdicts/review/contracts-229-v[0-9]*.md) …` → `NOMATCH`; для `contracts-229-v1.md` → `MATCH`. Принятое имя reviewer-вердикта — `contracts-<NNN>-impl-vN.md`: его используют Rev229b (3ad93e0a5) и этот вердикт по заданию, а `done_contract.sh:144-155` (224) его разбирает. Живой журнал `…/32bcfd57/zamok/uchet.jsonl:97`: `RELEASE … "holder":"Rev229b","prichina":"obryv_bez_verdikta"`, хотя FAIL-вердикт Rev229b закоммичен. Причин может быть две: маска или недоступность коммита для `git log --all` двери; какая из них сработала, не различал. Пока политика включена, такой reviewer-вердикт: (а) не расходует reviewerCalls Г-4, потому что `accounting` считает только `verdikt_zakommiten` (scripts/judges_policy.py:148), и предупреждение по reviewer слепо; (б) считается техническим `obryv_bez_verdikta` Г-3 по OBJECT; (в) reviewer-БЛОК-СРЕДЫ под этим именем не даёт `blok_sredy`. Блоком 229 это не считаю: Г-2 прямо сохраняет «прежние commit/author/роль/session/OBJECT-проверки» читателя 167, а Г-4 привязан к RELEASE `verdikt_zakommiten`. Ловец есть: rollout до done требует «нуля RELEASE obryv_bez_verdikta на вспомогательной операции» (контракт, строка 85), и с `-impl-vN` он покраснеет. Решение за orchestrator/architect до rollout: имя reviewer-вердикта либо маска 167.

С-3 (implementer, Г-1). Ветка незапускаемого hook теперь печатает `HOOK_COMMAND=<argv>` (scripts/judges_policy.py:214). Ветка ненулевого rc (`:216-219`) печатает только `rc=N`, без argv. Две формы диагноза одного исхода «БЛОК-СРЕДЫ» расходятся. Буква Г-1 исполнена именем ключа, как в Rev229b.

С-4 (orchestrator). Rollout остаётся гейтом done (контракт, строка 85). В этом суде не предъявлялся и не требовался.

С-5 (architect, 050). `profile_seed_229f.py` не имеет потребителя ни в строке приёмки, ни в шаге CI: `grep profile_seed_229f registry .github` → пусто, ссылка есть только в SDACHA.md:64. Он подменяет глобал `p.ROOT` модуля, то есть состояние видно только побочным эффектом. Свойство, что policy-absent/policy-layer не наследуют станционный seed, для repo-слоя уже даёт `--repo .`, раз production несёт station. Для слоя проекта проще одна клетка каталога или шаг CI. Без потребителя это не барьер, а разовый замер.

## Паразитная сложность (050) по артефактам дельты

- `scripts/judges_policy.py` try/except: (1) Г-1 «ненулевой hook → rc 2 БЛОК-СРЕДЫ»; (2) нового состояния нет, исход виден в rc и stderr; (3) 1 production-файл + 1 стаб, число файлов не выросло; (4) интерфейс не растёт (rc 2 уже был в докстринге :26-27); (5) потребитель — клетки setup-hook-missing/not-executable. ESSENTIAL.
- `harness.project.json` `judges.policy=station`: (1) Frontier А; (2) явное состояние профиля; (3) 1; (4) —; (5) клетка station-policy. ESSENTIAL.
- `probe.py` station_case + 2 setup-клетки + проверка причины стабов: (1) Frontier А, Г-1; (2) нет; (3) probe/build/source; (4) каталог +3 клетки; (5) `W --repo .`/`--stabs` в CI (шаг check:judges-policy-229-family-selftest без изменений). ESSENTIAL.
- `model/harness.project.json`, `model/registry/harness-project.json`, `model/ci.yml`: (1) честный станционный профиль эталона для `--model station-policy`; (2) нет; (3) генерирует build.py; (5) `--model`. ESSENTIAL.
- Стабы `station-policy-absent`, `hook-launch-policy-invalid`: (1) красное для двух новых барьеров; (5) `--stabs`. ESSENTIAL.
- `profile_seed_229f.py`: (1) Г-8 «нет обоих — старый режим» при станционном seed; (2) неявно, через подмену `p.ROOT`; (3) +1 файл; (4) —; (5) потребителя нет. ACCIDENTAL, совет С-5. Не блок: строки приёмки его не требуют, и без него они проходят так же.

ОСТАТОК: НЗ-1 «ложное описание судьёй команды среды / ложная декларация честности production» — не укусил. В дельте нет закоммиченного `БЛОК-СРЕДЫ`. Честность production проверена своей мерой (п. 5, 6, 10).
ОСТАТОК: НЗ-2 «непослушание LLM нормам Г-4…Г-9» — не укусил. Роль-файлы и нормы дельтой не тронуты (п. 2).
ОСТАТОК: НЗ-3 «подмена установки/Git/PATH/схемы одним uid» — не укусил. Дельта не трогает резолвер, схему и pre_judge.sh. `HOOK_COMMAND` печатает argv, но не исполняет его повторно.
ОСТАТОК: НЗ-4 «дефекты 230/224» — не укусил в дельте. Смежное наблюдение про читателя 167 под включённой политикой — С-2.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документ архитектуры и стандарт кода: `grep -n -E 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` → пусто. Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ: размещение — модуль в `scripts/`, данные в `config/`, профиль в корне, без изменений; зависимости — дверь → модуль → существующий резолвер, второго читателя hook или политики нет; писатели журнала не менялись, setup в учёт не пишет; операции — перехват исхода запуска hook; `bindings.json` в дельте нет; долг не расширен; diff модели L0: продуктовой модели и `tooling/checks/cli.js` в дереве нет, находок L1–L3 не заводил.

## Что НЕ запускал

- `process_ekrany_140.py --model/--evidence` (ни в копии, ни в чистом клоне). Дельта не трогает fixtures/workshop_project/odin_agent_140/. Этот контроль в scope повтора не назван.
- `scripts/pre_critic.sh`, `check_sdacha.sh … --run`, `scripts/gen_ci_steps.sh --check`. CI и registry дельтой не тронуты.
- Батареи 218/222/224/230. Их носители и production дельтой не тронуты; перепин 140/7 и 224/2 сверен через `ls-remote` (п. 7).
- Rollout трёх живых судов (С-4) — гейт done, не этот суд.
