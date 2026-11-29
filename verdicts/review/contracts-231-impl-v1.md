FAIL
OBJECT=10250ffd9087ae8df244fbfee5fcbb49d7497e3f
СУД: repo=dev-harness; предмет=231; фаза=реализация; роль=reviewer; вызов=1 (полный; reviewer 1+1; после арбитража Arb231 и accept Adv231d); модель-план=anthropic/claude-opus-5-5; сессия=Rev231; предыдущие=нет (reviewer); adversary=verdicts/adversary/contracts-231-impl-v4.md; класс риска=рисковый

# Вердикт reviewer по реализации контракта 231, OBJECT 10250ffd9

Итог: **FAIL**. Три блока: Б-1, Б-2, Б-3. Советов шесть: С-1…С-6. Находки — в `.review/2026-11-29-2311.md`.

**Строка 3 записана по форме задания, но поле `предыдущие=нет (reviewer)` фактически неверно.** В копии есть два вердикта reviewer по реализации 231 (Б-2):
- `archive/231/reviewer-v1-fail-5541b15c2` — полный, FAIL, OBJECT 80d3c5bbb;
- `archive/231/reviewer-v2-fail-54eeaeb5a` — узкий, FAIL, OBJECT 4bda48525.

Сообщить это оркестратору до суда я не смог: запись `agent://Main` отклонена стражем Н-85 («внутренний URI непиннованной сессии запрещён»).

Production-дверь на OBJECT честна. Ложного done на честном коде я не нашёл:
- батарея 231 — 110/0, стабов 30, связей 82, живых 0;
- 224, 223, 992, 201 зелёные, в том числе при TMPDIR в независимом пустом Git;
- рестэк чистый: 36 cherry-pick с равными patch-id и метаданными плюс один новый коммит оркестратора.

Блокирует вот что:
- **Б-1.** Б-6 Rev231b не закрыт. Два мутанта сверки «вызов = объявленный вызов» дают ложный done и проходят полные батареи 231 и 224.
- **Б-2.** Связка подписей и бюджет reviewer опираются на ложную посылку «reviewer ещё не вызывался».
- **Б-3.** Скрытый красный legkij: новая строка FAIL `check:contract-frozen` по 224 и `check:zones` rc 1 (config/done_forms* вне опубликованной зоны). В CI этого не видно, потому что раньше падает check:charter (fail-fast).

Копия судьи: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tea36b5abf/m`.
```
git switch -C wip/231/reviewer 10250ffd9087ae8df244fbfee5fcbb49d7497e3f && git rev-parse HEAD   rc=0
  → 10250ffd9087ae8df244fbfee5fcbb49d7497e3f;  git status --short | wc -l → 0;  git --version → 2.43.0
```
- Scratch и TMPDIR: `<копия>/tmp/rev231`, каталог под `.gitignore:20 tmp/` (`git check-ignore -v` rc 0).
- Shellcheck: `/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck` (`--version` → 0.11.0). `VALIDATE_STD_PYTHON=/usr/bin/python3`, jsonschema 4.26.0.
- Git-эксперименты шли только в одноразовых клонах `git clone --no-hardlinks` со своим `.git`: `tmp/rev231/{base,mut/harm,mut/mP,mut/mN}`. `GIT_DIR`/`GIT_WORK_TREE` на основной репозиторий не использовал. push не делал. WORKTREE задания — только адрес доставки.
- Контракт сверен по блобам:
  - `git diff --quiet refs/frozen-hold/contracts/231/1 10250ffd9 -- contracts/231-sovmestimost-doski-224.md` → rc 0;
  - то же для `224/2` и `201/2` → rc 0;
  - против `frozen/contracts/224/1` и `frozen/contracts/201/1` → rc 1: текст v+1, ожидаемо.
- Запущено фоном, собственным драйвером: `tmp/rev231/runall.py` (группы b231/reg/indep), `tmp/rev231/mut.py`, `tmp/rev231/legkij.py`. Логи — `tmp/rev231/logs/`.

## НАХОДКИ

**Блоки**
- **Б-1 (architect → по Н-39, либо владелец → остаток; различимость, класс К-08; Б-6 Rev231b не закрыт).**
  - Обязательство: frozen 231 инв. 3 — «Явная impl-vV-vyzovK … объявленный вызов всегда совпадает с K; … Прежние impl-aN … сохраняются». Инв. 4 — «противоречие явному vyzov → CONFLICT». Строка приёмки — «конфликтные/нечисловые/дубли/свежий FAIL отказывают своими причинами».
  - **mP:** в `scripts/done_contract.sh:257-258` после проверки поколения в явной ветке добавлена строка `declared=''`.
  - **mN:** `:160` `numbered) : ;;` заменён на `numbered) declared='' ;;`. Это новая строка 231.
  - Каждый мутант найден якорем ровно 1 раз и стоит в собственном клоне. Полные прогоны (`python3 -B tmp/rev231/mut.py full mP mN`, DRIVER_RC=0):
```
MUTANT mP ANCHORS 1
mP B231 RAW_RC 0 | KLETKI 110 KRASNYH 0
mP B224 RAW_RC 0 | KLETKI 100 KRASNYH 0
MUTANT mN ANCHORS 1
mN B231 RAW_RC 0 | KLETKI 110 KRASNYH 0
mN B224 RAW_RC 0 | KLETKI 100 KRASNYH 0
```
  - Прямой вред: `python3 -B tmp/rev231/mut.py harm`, rc 0. Драйвер берёт существующий `probe.suite` 231 и добавляет миры только в памяти. Оракул — полный rc, трубы, диагноз, тег, HEAD.
```
HONEST review-gen-explicit-conflict GREEN  RAW_RC 1      (impl-v2-vyzov2 + «фаза=реализация v2; вызов=3»)
HONEST review-numbered-conflict GREEN  RAW_RC 1          (impl-a1 + «вызов=2»)
HONEST …-equal GREEN RAW_RC 0 (×4)                       HONEST_RED 0
mP review-gen-explicit-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
mP adversary-gen-explicit-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''      mP_RED 2
mN review-numbered-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
mN adversary-numbered-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''         mN_RED 2
(честные соседи -equal у обоих мутантов GREEN RAW_RC 0)
```
  - Итог: регресс этих строк выдаёт done-тег противоречивой записи судьи, а все барьеры CI остаются зелёными. Вход достижим обычным коммитом вердикта, класс Git/PATH не нужен.
  - В 224 прежний ловец сверки (st06: `[ "$call" = "$declared" ]` → `[ -n "$declared" ]`) снят owner-патчем 93d391c8a. Комментарий в `svezhest_verdikta_done_224/build.py`: «the old mutant … is not observable by any 224 cell».
  - С 80d3c5bbb production, семья 231 и текст 231 не менялись: `git diff --stat 80d3c5bbb 10250ffd9 -- scripts/done_contract.sh fixtures/workshop_project/done_round_compat_231 config/done_forms.json config/done_forms.schema.json contracts/231-…` пусто. Значит, Б-6 Rev231b стоит на OBJECT как был. Арбитраж его не рассматривал.
  - Это не предложение нового предмета. Простая форма — две записи в существующем `WORLDS` на обе роли плюс стаб на ветвь, привязку делает architect по коду (Н-39). Либо владелец принимает обе ветви остатком с названным ловцом. Выбор — за владельцем.
- **Б-2 (orchestrator → владелец; финальная связка подписей).**
  - Арбитраж `dbbddc1b5` §2 п.3 и задание исходят из того, что «reviewer ещё не вызывался». Санкция R-0252 «первый полный reviewer в базовом бюджете» дана на этой посылке.
  - История копии:
```
archive/231/reviewer-v1-fail-5541b15c2 2026-11-28 18:31 reviewer  OBJECT=80d3c5bbb…  вызов=1 (полный)  FAIL  (.review/2026-11-28-2311.md Б-1…Б-5)
archive/231/reviewer-v2-fail-54eeaeb5a 2026-11-28 21:38 reviewer  OBJECT=4bda48525…  вызов=2 (узкий)   FAIL  (.review/2026-11-28-2312.md Б-3…Б-6)
```
  - Бюджет reviewer «1 полный + 1 scoped» по истории израсходован, этот суд — третий вызов.
  - Путь этого файла и `вызов=1` совпадают с архивным вердиктом Rev231. Если архивные FAIL reviewer лягут в дерево, дверь выберет Rev231b (`impl-v2`, вызов=2, ключ 2·10⁹) свежее этого вердикта (1·10⁹).
  - Нужно слово владельца о бюджете с верными фактами либо перенумерация вызова оркестратором.
- **Б-3 (orchestrator → владелец; CI-предусловие).** Своя мера `tmp/rev231/legkij.py` — ключи legkij, которые CI не исполнил:
  - На OBJECT `check:contract-frozen` rc 1 даёт новую строку, которой нет на базе c2b467a68: `FAIL contracts/224-svezhest-verdikta-done.md изменён без новой заморозки: на HEAD блоб e754107ca55968628a36098b96a6149cf9dadf20, в заморозке v1 — 2321ade76a1a9bbee65614cfb46d4572e0f68a14`.
  - Причина — `scripts/check_contract_frozen.sh:209-245`, ветвь «предстоящее v+1», условие (б). Первым родителем текст в окне `frozen/contracts/224/1..HEAD` меняет ленд-merge b3b94976d («Merge pull request #1405 …»): блоб a8a216d → 2321ade, это сам текст v1. Строки РАЗРЕШИЛ-ВЛАДЕЛЕЦ в нём нет. Фильтр окна 200 снимает только merge с пустым diff к ^1, а этот diff непуст:
```
358d9ca3e diff_vs_p1_rc=0 (снят фильтром)   b3b94976d diff_vs_p1_rc=1 (p1 a8a216d → 2321ade)   802a6e17f diff_vs_p1_rc=0
```
  - У 201 та же ветвь даёт `ok … блоб равен локальному удержанию refs/frozen-hold/contracts/201/2`.
  - CI 46264986154 этого не видел. Job legkij (141352870038) исполняет `run_ci_lane.sh check:charter check:zones check:ids check:protected check:nabludenia check:contract-frozen`: после `замер: check:charter 68` идёт `##[error]Process completed with exit code 1.` (fail-fast), остальные пять ключей не запускались.
  - Когда 228 починит charter, legkij на OBJECT покраснеет уже по этой строке. Это не одна из известных причин R-0252.
  - Ремонт не проектирую. Это структурное ложное срабатывание окна (б) на ленд-merge v1, класс R-0242 у charter.
  - **Там же скрыт `check:zones`, rc 1.** Коммиты architect 18194d4ca и ef9c46f93 трогают `config/done_forms.json` и `config/done_forms.schema.json` «вне зоны». Зоны читаются из блоба высшей **опубликованной** заморозки (`check_zones.sh:26-27`). Удержание `refs/frozen-hold/contracts/231/1` зон не даёт, а в объединении замороженных зон architect `config/done_forms*` нет. Это остаток Б-5 Rev231/Rev231b: удержание закрывает только `contract-frozen`, не зоны. Зелёным legkij на PR станет только после публикации `frozen/contracts/231/1` либо иного решения владельца.

**Советы** (полный текст — `.review/2026-11-29-2311.md`)
- **С-1 (orchestrator).** `registry/ci-zamery.tsv:146` `445 1 0`, а CI l6 даёт `замер: check:done-round-compat-231-family-selftest 739`. `check_ci_weights` rc 0.
- **С-2 (architect; 050).** 29 полных копий двери в `stabs/*/done_contract.sh` — 30 584 из 33 117 строк семьи. Мутации можно применять в памяти из `build.py` MUTATIONS, см. §050.
- **С-3 (implementer/architect).** `-` служит маркером «нет reject_on_miss» (`scripts/done_contract.sh:431,163`), но схема допускает `"-"` как ERE. Такое значение молча игнорируется.
- **С-4 (перенос Rev231 С-4: mF/mI/mA, без перемера).** Кандидат и батарея по этим путям не менялись с 80d3c5bbb.
- **С-5 (owner, перенос Rev231b С-5).** `scripts/ci_sreda_jsonschema.sh:32`: после установки версия не перепроверяется.
- **С-6 (orchestrator; заявленное = сделанному).** В задании семья — «~71 файл, 33 937 строк». Моя мера — 40 файлов, +33 117/−0. Предметный diff — 86 файлов, +34 515/−234. «418 файлов» — это `186d524e9..OBJECT` вместе с движением main.

## Рестэк vs изменения 231

`python3 -B tmp/rev231/patchid.py`, rc 0. Для каждого коммита считается `git show --binary --full-index | git patch-id --stable`, плюс равенство `%an|%ae|%s|%b`. Сравниваются `c2b467a68..10250ffd9` (37) и `dc66ff6a3..wip/231/orchestrator-e1` (40):
```
PAIR 950f561cc <- a2deb90d5 … META_EQUAL True architect        (… 36 строк PAIR, все META_EQUAL True)
PAIR 2254a88df <- 7068820cf PATCHID d8c236bc3619 META_EQUAL True architect
PAIR 8ae2d081f <- 186d524e9 PATCHID cf058c94cdb1 META_EQUAL True implementer
PAIR 2e24bbb29 <- 3f10ab2c8 PATCHID 1bc97f04f7e9 META_EQUAL True owner
NEW  10250ffd9 PATCHID a7e4cf11e798 orchestrator 3 paths: .github/workflows/ci.yml registry/ci-steps.tsv registry/ci-zamery.tsv
NEW_TOTAL 37 PAIRED 36 UNPAIRED 1
DROPPED_OLD 806cffc0a orchestrator … ci.yml, ci-steps.tsv, ci-zamery.tsv
DROPPED_OLD f094577f5 orchestrator … ci.yml, ci-steps.tsv
DROPPED_OLD 80d3c5bbb orchestrator … ci.yml
DROPPED_OLD 4bda48525 orchestrator … ci.yml
OLD_TOTAL 40 DROPPED 4
```
Равенство деревьев (`python3 -B tmp/rev231/treecmp.py`, rc 0):
```
NONCI_DIFF_BYTES_EQUAL True FILES_OLD 83 FILES_NEW 83   (git diff --binary base..tip, исключая 3 CI-файла, побайтово)
CI files diff base..OBJECT: ci.yml 14 +7/-7, ci-steps.tsv +1, ci-zamery.tsv +1
MERGE_BASE_main_OBJECT c2b467a68   BASE_c2b_IS_ANCESTOR_main True   main..OBJECT 37  OBJECT..main 8
dc66ff6a3..OBJECT: 464 files +111058/-3001;  dc66ff6a3..c2b467a68 (движение main): 381 files +76550/-2774
c2b467a68..OBJECT (предмет 231): 86 files +34515/-234;  186d524e9..OBJECT: 418 files +79284/-2877
```
Выводы:
- Рестэк не меняет содержания. Единственная новая дельта — `10250ffd9`: строка шага в `registry/ci-steps.tsv:344`, строка `registry/ci-zamery.tsv:146` и перегенерация lane-раскладки в `ci.yml` (только строки `keys:` внутри `BEGIN/END GENERATED CI JOBS (083)`).
- Четыре выброшенных коммита оркестратора — CI-проводка старой базы. Их итог поглощён `10250ffd9`: `gen_ci_steps --check` rc 0.
- Авторы совпадают с заявленными: architect 21, critic 6, implementer 3, owner 6, orchestrator 1.
- Production между 186d524e9 и OBJECT не менялся: `git diff --quiet 186d524e9 10250ffd9 -- scripts/done_contract.sh fixtures/…/model/done_contract.sh contracts/231-…` → rc 0.

## (1) Область правки, авторы, зоны, атомарность

Пути по коммитам (`git show --name-only` на каждый из `c2b467a68..10250ffd9`) против ЗОНА-строк frozen-hold 231/1 и frozen 224/201:

| автор | коммиты | пути | зона |
| --- | --- | --- | --- |
| architect | 21 | contracts/231, 224, 201; `fixtures/…/done_round_compat_231/`; `svezhest_verdikta_done_224/probe.py`; config/done_forms*.json; `fixtures/…/done_dver_soderzhatelnaja_201/` (SDACHA, matrix_996_201*.py) | по тексту ЗОНА 231 (удержание) и 201 — в зоне. Но `check_zones` засчитывает только опубликованные заморозки, и `config/done_forms*` (18194d4ca, ef9c46f93) у него «вне зоны» (Б-3) |
| critic | 6 | verdicts/critic/contracts-{231-v1,224-v2,201-v2}.md | в зоне |
| implementer | 3 | только `scripts/done_contract.sh` | в зоне |
| orchestrator | 1 | ci.yml, ci-steps.tsv, ci-zamery.tsv | в зоне; ПЕРЕСЕЧЕНИЕ «только свой шаг 231» |
| owner | 6 | `.github/actions/pin-jsonschema/action.yml` (добавлен и удалён); `scripts/ci_sreda_jsonschema.sh`, `run_ci_lane.sh`, `verify_antiplacebo.sh`; `fail_closed_992.py`; `arch_ci_review_223/probe.py`; семья 224 (build.py, model, source.json, 22 стаба) | автор не объявлен (check_zones не судит); основание — R-0212 в телах c1c9cb552 и 3dbdcbbf8 и «R-0212 п.2» в 93d391c8a; у b86c05b18, 370d89988, 2e24bbb29 строки основания нет, они закрывают Б-3/Б-4 Rev231b |

- Прочих путей нет, `roles/`, `AGENTS.md` и `registry/*` вне CI не тронуты.
- Атомарность соблюдена: каждый коммит ссылается на свой предмет (231/224/201), задачи не склеены.
- Порядок такой: красные клетки architect (950f561cc, 18194d4ca …) → implementer a575665e7 → клетки 23d4124cd → implementer abc2d1cdf → клетки a6fc5bcff → implementer 8ae2d081f → клетки 2254a88df. Красное каждый раз шло раньше зелёного.
- **Правки frozen-текстов (R-0162).** Строка `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: <путь> …` в первой колонке тела стоит в каждом коммите, меняющем путь: `5cc679b8e`, `037cd8a03` (224), `92df56bc4`, `a19852094` (201) — `git show -s --format=%B` по каждому. CI legkij подтверждает: `ok уставной документ изменён с разрешения владельца: contracts/224… в 037cd8a0 / 5cc679b8; contracts/201… в a1985209 / 92df56bc`.
- Ключи legkij, которые CI не исполнил (fail-fast после charter), — своя мера на OBJECT и на базе:
```
incr-окно засеяно базой рестэка c2b467a68 (`tmp/rev231/legkij.py`, команды — дословно `registry/ci-steps.tsv:50-54`)
check:zones        RC 1  incr: check_zones судит c2b467a6..10250ffd (37 коммитов)  FAIL-строк 816, уникальных 4:
     FAIL коммит вне зоны: architect 18194d4c config/done_forms.json        (и config/done_forms.schema.json)
     FAIL коммит вне зоны: architect ef9c46f9 config/done_forms.json        (и config/done_forms.schema.json)
     — зона architect (объединение ЗАМОРОЖЕННЫХ) содержит config/metering.json, но не config/done_forms*: они есть только в ЗОНА 231, а 231 не опубликован (refs/frozen-hold, тега frozen/contracts/231/1 нет)
check:ids          RC 0  ok номера уникальны и согласованы с регистром выдачи
check:protected    RC 0  коммитов пройдено: 37 · исчезло: 0
check:nabludenia   RC 0
check:contract-frozen RC 1  (полный; вне строк «лёгкий тег» — артефакт копии) OBJECT: FAIL 193 + FAIL 224;  BASE c2b467a68: FAIL 193 (224 ok — заморожен v1, блоб совпадает)
```

## (2) Неподгонка проверок под код

- Последнее изменение семьи 231 — 2254a88df (≡7068820cf), после него семья не менялась: `git diff 7068820cf 10250ffd9 -- fixtures/…/done_round_compat_231/` пусто по равенству patch-id и дерева выше. Ослабление старого оракула v3→v4 проверил Adv231d (census OLD_CASES 105 / NEW 110 / REMOVED []). Повторно его не мерил: дельта та же.
- Implementer файлов батарей не трогал, architect не трогал production (см. таблицу).
- **Ослабление чужого ловца — owner 93d391c8a в 224.** Стаб st06 перенацелен с `[ "$call" = "$declared" ]` на новую строку plain. Сделано правомерно: автор owner, основание R-0212. Но у сверки call/declared в 224 ловца не осталось, а в 231 ловится только ветвь без поколения. Это вклад в Б-1.
- Изменение ожиданий 224 `review-conflict`/`adversary-conflict` (CONFLICT → DUPLICATE) делал architect 4dc934aff — ровно та адресная дельта, которую разрешает frozen 231.

## (3) Мои прогоны на OBJECT (сырой вывод, свой rc)

`B=bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh`, TMPDIR — `tmp/rev231/scratch/b231`.
```
B --catalog      RC=0   0 s   KLETKI 110 STABY 30 SVJAZI 82
B --sintaksis    RC=0   2 s   SINTAKSIS 32 SHELLCHECK 2
B --repo .       RC=0 357 s   KLETKI 110 KRASNYH 0
B --model        RC=0 448 s   KLETKI 110 KRASNYH 0
B --stabs        RC=0 532 s   STABY 30 SVJAZI 82 ZHIVYH 0
```
Своя мера каталога, не через `--catalog`: python по `source.json`/`stabs.tsv`, `grep -c` по логам.
```
SOURCE_LINKS 82 SOURCE_STABS 30 NOSITELI 31; TSV_ROWS 82 TSV_STABS 30 TSV_CASES_DISTINCT 67
REPO-строк в логе --repo 108 + 2 install224-клетки = 110;  MODEL-строк 108;  CONTROL GREEN в --stabs 108
```
К стабам привязаны 67 из 110 клеток, остальные 43 — честные положительные контроли.

**Регресс и CI-проверки** (TMPDIR внутри checkout, `tmp/rev231/scratch/reg`):
```
bash scripts/gen_ci_steps.sh --check                                                    RC=0
bash scripts/check_ci_weights.sh                                                        RC=0  ok: веса по замеру: 143 ключей
bash scripts/check_provodka.sh . contracts/231-sovmestimost-doski-224.md                RC=0
bash scripts/check_spec_ready.sh . contracts/231-sovmestimost-doski-224.md              RC=0  OK
bash scripts/validate_std.sh json config/done_forms.schema.json config/done_forms.json  RC=0
python3 -B …/install224.py --case install224-checkout                                   RC=0  historic186/129 RAW 0 GREEN, RED 0
python3 -B …/install224.py --case install224-independent                                RC=0  historic186/129 RAW 0 GREEN, RED 0
python3 -B …/install224.py --case install224-independent --scripts-only                 RC=1  RAW 1 b'done: DONE_FORMS_CONFIG\n', RED 2   (ожидаемый отрицательный контроль)
B --regression224                                                                       RC=0  KLETKI 100 KRASNYH 0, REGRESSION224_RAW_RC 0
bash …/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .            RC=0  KLETKI 100 KRASNYH 0
… 224 --model                                                                           RC=0  KLETKI 100 KRASNYH 0
… 224 --stabs                                                                           RC=0  STABY 23 SVJAZI 62 ZHIVYH 0
bash …/arch_ci_review_223/red_arch_ci_review_223.sh --repo .                            RC=0  KLETKI 51 KRASNYH 0
python3 -B fixtures/freeze_contract/fail_closed_992.py                                  RC=0  cases=25 observations=25 failures=0
bash …/done_dver_soderzhatelnaja_201/red_done_dver_201.sh --stabs                       RC=0  CELLS=62 STABS=27 FAILURES=0
bash …/done_dver_soderzhatelnaja_201/red_done_dver_201.sh --repo .                      RC=0  CELLS=62 STABS=0 FAILURES=0      (production)
bash …/architecture_process_187/red_architecture_process_187.sh --repo .               RC=0  CELLS=111 STABS=0 FAILURES=0     (production)
bash …/sdacha_193/red_sdacha_193.sh --repo .                                           RC=0  ИТОГ 193: KLETKI=152 ZELENYE=152 KRASNYE=0
npm run --silent check:contract-frozen                                                  RC=1  (см. Б-3 и §1)
```
**Независимый пустой Git-контейнер** (`tmp/rev231/scratch/indep`, `git init`, `HEAD_RC 1`) — режим, в котором Rev231 мерил Б-1:
```
224 --repo .        RC=0 380 s  KLETKI 100 KRASNYH 0
223 --repo .        RC=0 213 s  KLETKI 51 KRASNYH 0
992                 RC=0  60 s  cases=25 failures=0
B --regression224   RC=0 261 s  KLETKI 100 KRASNYH 0, REGRESSION224_RAW_RC 0
```
`Permission denied … candidates.tsv` в выводе 992 — это внутренний мир клетки, `failures=0`.

**CI на OBJECT** — run 46264986154, `head_sha 10250ffd9087ae8df244fbfee5fcbb49d7497e3f`, pull_request:
- l1–l7 и ap1–ap5 — pass.
- l6: шаг 231 печатает `KLETKI 110 STABY 30 SVJAZI 82 / KLETKI 110 KRASNYH 0 (repo) / KLETKI 110 KRASNYH 0 (model) / STABY 30 SVJAZI 82 ZHIVYH 0 / SINTAKSIS 32 SHELLCHECK 2 / замер … 739`.
- legkij — fail: две строки `check:charter` на 349d358c (носитель 228 и `contracts/193`). Это известная причина R-0252.
- obshchij — fail: `083-Г11: ok=21 FAIL=1` (`Г11-PR/other-family-selftest`). Тоже известная причина.
- Ключи legkij после charter не исполнены (Б-3).

## (4) Красное предъявлено

- Красное до зелёного по каждому дефекту v1–v3 предъявлено историей. Клетки architect шли раньше implementer: 23d4124cd → abc2d1cdf, a6fc5bcff → 8ae2d081f, 2254a88df (К-08) без ремонта production, по решению арбитра. Адресную красноту К-08 на OBJECT (2 role-мутанта, 7 адресных клеток) предъявил Adv231d. Мой полный `--stabs` повторяет её строками `stabs/names-review-only/… adversary-*-name RED …` и `stabs/names-adversary-only/… review-*-name RED …`: ZHIVYH 0 из 82.
- Пробел — сверка вызова (Б-1). Для строк `:160` (numbered, новая) и `:257` (явная с поколением) прогона, где барьер красный, нет: mP и mN проходят обе батареи.

## (5) Финальная связка подписей

- Crit231b accept `5b8138ecc` (контракт).
- Adv231 v1 FAIL (`2c79ce400`, OBJECT bf342bc17), Adv231b v2 FAIL (`fcbf13aff`, 81be45ff8), Adv231c v3 FAIL (`977ab1c7c`, 186d524e9, К-08).
- **Rev231 v1 FAIL (`5541b15c2`, 80d3c5bbb), Rev231b v2 FAIL (`54eeaeb5a`, 4bda48525).**
- Arb231 (`dbbddc1b5`, OBJECT 10250ffd9): К-08 закрыт клеткой. Adv231d accept (`149082814`, тот же OBJECT).
- Этот вызов — на том же OBJECT.

Порядок adversary → reviewer соблюдён. Все FAIL сохранены архивными ветками. Accept Adv231d — узкий, на К-08, и Б-6 Rev231b не покрывает: в его области Б-6 не было. Арбитраж Б-6 не видел (Б-2). done 231 не запускал, публикацию не разрешаю. Модель-факт и независимость сверяет оркестратор.

## ОСТАТОК (контракт 192), по строкам НЕ ЗАЩИЩАЕТ с ловцом reviewer

- ОСТАТОК: К-10 (согласованная ложь суда / удаление позднего вердикта из истории) — **укусил, на уровне процесса**. Два поздних FAIL reviewer есть в истории (archive/231/reviewer-v1-fail-5541b15c2, …-v2-fail-54eeaeb5a), но не учтены арбитражем и заданием. На OBJECT их файлов нет: `git ls-tree -r --name-only 10250ffd9 verdicts | grep 231` → только `verdicts/critic/contracts-231-v1.md`. Ловец — этот reviewer (Б-2).
- ОСТАТОК: К-16 (компрометация Git/PATH/установки) — не укусил. `done_contract.sh:24-26` делает unset GIT_DIR/GIT_WORK_TREE/GIT_INDEX_FILE/… и GIT_CONFIG_GLOBAL/SYSTEM=/dev/null до чтения конфига (`:403`). Конфиг читается из HEAD установки. Мои мутанты — обычные коммиты вердикта, не подмена среды.
- ОСТАТОК: К-03 (незаконный пересмотр frozen) — не укусил по тексту: РАЗРЕШИЛ-ВЛАДЕЛЕЦ стоит в каждом коммите 224/201, блобы равны удержаниям. Задет гейт окна (Б-3) и ловец 224 (st06, Б-1).
- ОСТАТОК: К-17 (независимые дефекты API/профиля/sourceCanon/карты листа) — не укусил. Полный production-diff `c2b467a68..OBJECT -- scripts/done_contract.sh` (+206/−40) прочитан целиком. Соседи в production-режиме зелёные, своя мера: 201 `--repo .` (62/0), 187 `--repo .` (111/0), 193 `--repo .` (152/0), 223, 992, 224. sourceCanon не объявлен.

## СВЕРКА-СТАНДАРТОВ

`docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` в станции отсутствуют, `AGENTS.md` их не объявляет, сверять не с чем. Стиль правки сверен с соседним кодом той же двери:
- **Соответствует:** `die`-фразы прежней грамматики, NUL-разбор как у 210 (`charter_diff_paths`), fail-closed на нечитаемом выводе.
- **Расхождение, совет С-3:** `done_contract.sh:431,163` — sentinel `-` в данных.
- **Расхождение по форме:** чтение конфига (`:403-435`) стоит на верхнем уровне скрипта до разбора `TARGET`, а не функцией рядом с `_select_round_verdict`. Поведение не страдает, я его не блокирую.

## СВЕРКА-АРХИТЕКТУРЫ

Контракт: «АРХИТЕКТУРА: н/п — ремонт станционного писателя без продуктовой модели 188».
- Размещение: данные — `config/` рядом с `agent_models.json`/`zashivki.json`; схема проверяется существующим `validate_std json`, второго валидатора нет.
- Писатель прежний, новой операции нет. Новый читатель — `git -C <установка> show HEAD:config/…`.
- `bindings.json` не затронут, долг не расширен, уровня diff модели L нет.

## ПРОВОДКА (038) и паразитная сложность (050)

**ПРОВОДКА.** `check_provodka 231` rc 0. Guard `red_done_round_compat_231.sh` — барьер именно этого предмета. Шаг `check:done-round-compat-231-family-selftest` (`registry/ci-steps.tsv:344`) вызывает `--catalog`, `--repo .`, `--model`, `--stabs`, `--sintaksis` — ровно набор строки потребителя. `ПРОВОДКА-ЭНФОРСМЕНТ` честно обоснована: новой нормы роли нет.

**050 — пять ответов по артефактам диффа:**
- **`config/done_forms.json` + `.schema.json` — ESSENTIAL.**
  - (1) R-0162 и «Источник допустимых форм»: формы только данными.
  - (2) Состояние явное: blob HEAD установки, отказ `DONE_FORMS_CONFIG`.
  - (3) Новая форма меняет 1 файл, раньше меняла код.
  - (4) Глубина: 6 ключей против 5 веток кода.
  - (5) Потребитель — дверь и клетки config-*.
- **Production-дельта `done_contract.sh` (+206/−40) — ESSENTIAL.**
  - (1) Инв. 1–6, К-09/К-10, NUL-имена.
  - (2) Новых env/флагов нет.
  - (3) Не выросло.
  - (4) CLI прежний, rc прежние.
  - (5) CI-шаг.
  - Внутри два куска, которые можно считать [INFERENCE] ACCIDENTAL. Первый — встроенный python `_validate_carrier_names` рядом с bash-конвейером `_git_names_z`: два чтения одного `ls-tree -z`. Второй — отдельный python-проход на дубль ключа перед validate_std. Более простую форму, проходящую те же строки, я не измерял — совет не выношу.
- **Семья `done_round_compat_231/` (40 файлов, +33 117) — смешанная.**
  - probe/build/install224/context/acceptance/SDACHA/source.json/stabs.tsv — ESSENTIAL: строки приёмки называют каждый.
  - **29 копий `stabs/*/done_contract.sh` (30 584 строки, 92 % семьи) — ACCIDENTAL, совет С-2:**
    - (1) Свойство «каждая связь исполняется самостоятельно» копий не требует.
    - (2) Это производное состояние, закреплённое хешами в `source.json`.
    - (3) Правка reference требует перегенерации всех 29 копий — 30 файлов на одну правку.
    - (4) Интерфейс узкий, но артефакт мелкий: одна строка мутации — 1043 строки копии.
    - (5) Грамматика мутаций уже живёт в `build.py` MUTATIONS.
    - Более простая форма — применять мутации к reference в памяти, как делали Arb231/Adv231d/этот вердикт. Строки приёмки «MUTATIONS/build.py → source.json/stabs.tsv» она проходит. Блоком не выношу: тот же шаблон в 224/228, и по слову владельца — только совет.
  - `model/done_contract.sh` (1043) — ESSENTIAL: «Reference копирует исходную дверь».
- **CI-проводка (`10250ffd9`) — ESSENTIAL.** Строка потребителя, генератор `--check` rc 0.
- **Owner `scripts/ci_sreda_jsonschema.sh` — ESSENTIAL.**
  - (1) ПРЕДПОСЫЛКИ «jsonschema по ops/server/validators.tsv».
  - (2) Читает env GITHUB_ACTIONS и VALIDATE_STD_PINS, rc 0/2 заявлены в шапке.
  - (5) Потребители — run_ci_lane и verify_antiplacebo.

**Оценка размера («переусложнена, задача сверх простая»).** Предмет функционально прост: три формы, данные в конфиге. Но копии стабов — это 92 % строк семьи и 89 % предметного diff (30 584 из 34 515), а батарея (110 клеток, 30 стабов) за четыре круга adversary всё ещё не различает две ветви сверки вызова (Б-1). Сложность выросла вширь, по классам имён/носителей, а не там, где лежит обязательство инв. 3.
