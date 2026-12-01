FAIL
OBJECT=19bb39cf0a8a3f9e10c4a2eb7724496a79a98786
СУД: репо=dev-harness; предмет=234; фаза=impl-v2; роль=reviewer; вызов=1/1 полный; модель-план=anthropic/claude-opus-5-5 (config/agent_models.json: roles.reviewer=audit → tiers.audit.model=@opus → models.opus; фолбек @gpt-sol); сессия=Reviewer234e; предыдущий=нет в этой фазе; adversary=origin/wip/234/adversary:verdicts/adversary/contracts-234-impl-v2.md (47add5ce7, БЛОК-СРЕДЫ доставки, область чисто) и archive/234/adversary-v1-8ebfd1e41 (FAIL К-10/К-09, остаток К-08); класс риска=рисковый

# Вердикт reviewer 234, impl-v2, вызов 1 (полный), OBJECT 19bb39cf0

Итог: **FAIL**.

- Б-1…Б-3 — production-дефекты табло (`ops/server/user/orch-tablo` и `harness.project.json:opsDashboard`), их чинит implementer.
- Б-4 — противоречие двух замороженных текстов (175/2 и 234/1). Implementer его не закрывает: нужно решение architect/владельца.
- Б-5 — условие ленда для orchestrator: полномочные v+1 016/085/090/140 не заморожены.

W 234 на OBJECT зелёная: 39/39, стабы 19/24 с 0 живых. Батареи 104/140/161/997/080/074/085 тоже зелёные. Но W не видит начальные данные установки: все её миры накладывают build.DASH. Кроме того, табло OBJECT роняет батарею 175 и её CI-шаг. Находки в формате reslop — `.review/2026-12-01-01.md`.

## Среда суда

Копия судьи: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/tdf63c18eb/m`.

```
git remote add origin ssh://git@github.com/a3ka/dev-harness.git; git fetch origin wip/234/reviewer wip/234/implementer main wip/234/adversary wip/234/architect --tags --force  rc 0
FETCH_HEAD: 19bb39cf0a8a… wip/234/reviewer; 19bb39cf0a8a… wip/234/implementer; 21c0a60e5 main; 47add5ce7 wip/234/adversary; 65ef690e5 wip/234/architect
git switch -C wip/234/reviewer 19bb39cf0a8a3f9e10c4a2eb7724496a79a98786 && git rev-parse HEAD   → 19bb39cf0a8a3f9e10c4a2eb7724496a79a98786
```

Все батареи и мутации исполнены в одноразовом клоне `tmp/rv234/clone` (`git clone --no-local <копия>`, checkout OBJECT). Это одна ревизия батареи и субъекта. Запуск шёл через `tmp/rv234/run.sh`:

- `env -u GIT_AUTHOR_* -u GIT_COMMITTER_*`;
- `TMPDIR=tmp/rv234/tmpdir`;
- `ORCH_RESTART_MARKER=tmp/rv234/mark/orch-restart`;
- `ORCH_MARK=tmp/rv234/mark/orch-mark-decoy`.

В окружении оболочки был унаследован `ORCH_RESTART_MARKER=/tmp/dev-harness-verify/orch-restart-s2`. Он переопределён, файл не создан: `ls` → «No such file». Каждая строка `run.sh` печатает `HEAD=19bb39cf0 dirty=0`, кроме мутанта, который восстановлен (см. ниже).

Базовое дерево `tmp/rv234/base` (worktree клона на `7acf83eed`) использовано только для сравнения 175. Диагностическое дерево `tmp/rv234/diag` (worktree на OBJECT) правилось только для атрибуции причин 175. Свидетели: `tmp/rv234/{stream_diff.py,tablo_witness.py,tablo_live_paths.py,tablo_station_empty.py,diag_patch.py}`. Логи: `tmp/rv234/logs/*.{out,err}`. Каталог `tmp/` под `.gitignore:20`.

## 1. Область правки

```
git log --format='%h %an|%cn' 7acf83eed..HEAD
19bb39cf0 implementer|implementer   65ef690e5 architect|architect   777bd6455 architect|architect
404972353 implementer|implementer   636efe3f5 implementer|implementer   8d1946d60 implementer|implementer
761b50c2f implementer|implementer   769176b36 implementer|implementer      (author==committer по всей цепочке; email <роль>@dev-harness.local)
git show 'frozen/contracts/234/1^{commit}:contracts/234-vynos-zashityh-znachenij.md' | grep '^ЗОНА'   → строки 97–102
```

Пофайловая проверка: `git diff-tree --name-only -r` по каждому коммиту.

- Коммиты implementer трогают только `.omp/extensions/spawn-guard.ts`, `harness.project.json`, `scripts/profile_resolver.sh`, `ops/server/user/orch-tablo`, `config/subject-groups.json`, `scripts/zamok_predmeta.sh`, `scripts/{lib_agent_state,make_task,spawn_agent}.sh`, `fixtures/workshop_project/proektnaja_raskladka_161/{SPEC.md,probe.py}`, `ops/server/{README.md,root/orch-peak,user/orch-loop}` и фикстуры 080/090/ops_granica/997/085/074. Всё это внутри ЗОНЫ implementer.
- Коммиты architect трогают только `fixtures/workshop_project/vynos_znachenij_234/`.
- `git diff --stat 7acf83eed HEAD -- contracts/ registry/ .github/ roles/ AGENTS.md` → пусто. `git diff --quiet 'frozen/contracts/234/1^{commit}' HEAD -- contracts/234-…md` → rc 0.

Норма не тронута. Превышения зоны нет. Implementer не менял семью `vynos_znachenij_234/`, то есть проверка под реализацию не подогнана.

Атомарность соблюдена: подпачки A/B/C/D/E и починка табло — отдельные коммиты со ссылкой «234».

## 2. Сырой вывод — своя мера

W = `bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh`, в клоне.

```
W --repo .     rc 0   … DASHBOARD_SESSION absent|present|stale|renamed|removed OK / OK back-sessions-absent / OK cap-zero / KLETKI 39 KRASNYH 0
W --model      rc 0   KLETKI 39 KRASNYH 0
W --stabs      rc 0   LINK zero-cap cap-zero RED / LINK phantom-back-session back-sessions-absent RED / LINK fixed-back-label back-sessions-absent RED / STABY 19 SVJAZI 24 ZHIVYH 0
W --catalog    rc 0
W --sintaksis  rc 0   FORMAT 0 CATALOG 0 CELLS 39 STABS 19 LINKS 24
python3 -B …/corrections.py --sessions-equivalent   rc 0   EQUIVALENT_CONTROLS 3 KRASNYH 0
python3 -B …/corrections.py                         rc 0   (AUDIT omitted-selected-line|omitted-residual-line|changed-source-pin RED AUDIT_MAP_DRIFT — мутации отвергнуты)
```

Подсчёт другой командой (не по итоговой строке автора):

- `grep -cE '^(OK|RED) ' W-repo.out` → 39; уникальных имён 39; `^RED` → 0.
- `grep -c '^LINK' W-stabs.out` → 24; не-RED среди LINK → 0; уникальных стабов (`awk '{print $2}' | sort -u | wc -l`) → 19.
- `wc -l stabs.tsv` → 24; `source.json`: cells=39, mutants=19.

Числа автора и adversary совпадают с моей мерой.

Мутант cap-zero (в клоне, затем восстановлен):

```
grep -c 'and .cap>=1 ' scripts/zamok_predmeta.sh → 1; удалено ровно это вхождение; git diff --stat → 1 file, 1+/1-
W --repo . --cell cap-zero   rc 1   RED cap-zero / KLETKI 1 KRASNYH 1
W --repo .                   rc 1   RED cap-zero / KLETKI 39 KRASNYH 1
cp zamok.orig → git status --porcelain | wc -l → 0
W --repo . --cell cap-zero   rc 0   OK cap-zero / KLETKI 1 KRASNYH 0
```

## 3. Поверх судей

**(а) Дифф orch-tablo и README против прежних инвариантов.** Сверка начальных данных установки с прежними литералами:

- processEkrany (3 remotes, policyPath, policyBlob, modelFamily=gpt-sol → `openai-codex/gpt-6.1-sol`) побайтово равен прежним `EK_*`.
- subject-groups (dev-harness/Complior-mob/Complior-back, cap 3) равен прежним `CAP_*`/`GRP_*` и литералу `'dev-harness'`.
- opsDashboard прежним литералам НЕ равен: отличаются mob.sessions и back.tokens (Б-2, Б-3).

Прежние 37 клеток 234 architect ослабил в одном месте. В `dashboard-back-*` снято требование постоянной строки бэкенда и счёта (`probe.py` 404972353..65ef690e5). Этот эффект перенесён в адресную `back-sessions-absent`. Внутри семьи 234 это честный перенос. Чужую семью 175 перенос не затронул: её оракул `BACK_LINE` и обязательства 175/2 остались (Б-1, Б-4).

**(б) Регрессы**, клон, одна ревизия, маркеры в scratch:

```
bash fixtures/_krasnye_104.sh                                                        rc 0   ИТОГ 104: rc=0
bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh                  rc 0   KLETKI 245 KRASNYH 0
bash fixtures/workshop_project/proektnaja_raskladka_161/red_proektnaja_raskladka_161.sh --repo .   rc 0   (stdout/stderr пусты)
bash fixtures/ops_server/orch_loop_997/probe.sh --cases                              rc 0   997 observed=34 mismatches=0
bash fixtures/_krasnye_080.sh                                                        rc 0   итог 080-батареи: предъявлений стабы 9/9 + дифф 9/9 + честные 31/31
bash fixtures/_krasnye_074.sh                                                        rc 0   итог 074: красных клеток=0 стабы=8/8
bash fixtures/ops_server/red_cikl_perezapuska_085.sh                                 rc 0   итог 085: красных=0, стабы=46/46, диффпроба=33/33
```

Не запускались: 090 (`_krasnye_090.sh`) и 093 lane. Они вне списка задания; 093 — только CI или изолированный host.

Дополнительно запущен CI-шаг `check:tablo-demo-175-family-selftest` (`registry/ci-steps.tsv:301`): у 175 общий субъект `orch-tablo`. Файлы батареи 175 между `7acf83eed` и OBJECT не менялись: `git diff --quiet … -- fixtures/workshop_project/tablo_demo_175/` → rc 0.

```
[base 7acf83eed] red_tablo_demo_175.sh --repo .   rc 0   KRASNO 0, ok 32
[OBJECT]         red_tablo_demo_175.sh --repo .   rc 1   KRASNO 32/32 (каждая клетка rc=1 субъекта)
[OBJECT]         red_tablo_demo_175.sh --model    rc 0   CONTROL ctl-walk 32/32 ok
[OBJECT]         red_tablo_demo_175.sh --stabs    rc 0
```

**(в) Остаток Adversary234d (окно mtime).** В вердикте вызова 2 он записан: «ОСТАТОК К-09/К-10 … Ловец остатка — architect». В SDACHA на OBJECT его нет: grep `mtime|устарев|ОСТАТОК` даёт только формулировки v2-scoped архитектора, лист сделан для OBJECT 404972353. Production-окно честное: `orch-tablo:313` `proj_vedet = bool(proj_last) and proj_last >= NOW.timestamp() - WINDOW * 60`. Это не блок, а совет С-1 архитектору.

**(г) Ложный зелёный, урок К-14.** Новые клетки не привязаны к необязательным форматам:

- `corrections.py --sessions-equivalent` зелёна для другого текста неактивности, для basename repo и для `.cap>0`;
- предикат idle — класс слов, а не дословная строка;
- имя в present ищется как отдельный токен.

Ложный зелёный другого рода есть: начальные данные установки `opsDashboard` не проверяет ни одна клетка W (миры накладывают `build.DASH`, у которого mob.sessions другой). Поэтому дефекты Б-2/Б-3 проходят W.

## НАХОДКИ

### 1. Б-1 — табло роняет батарею и CI-шаг 175

ПРОИСХОЖДЕНИЕ: дельта (761b50c2f, 19bb39cf0; данные 769176b36)
КЛАСС: К-03, К-07
ОБЯЗАТЕЛЬСТВО: census 234 «ПЕРЕСЕЧЕНИЕ implementer: ops/server/user/orch-tablo — 175 … неизменные обязательства сохраняются»; frozen/contracts/175/2 обязательства 3 и 4 (путь журналов mob; «печатается ровно строка `  mob: ведёт сессия проекта Complior-mob (журнал N мин назад) — станция поток не требует`»); CI `check:tablo-demo-175-family-selftest`.
НАБЛЮДЕНИЕ: та же ревизия батареи даёт rc 0 на базе и rc 1, 32/32 KRASNO на OBJECT. Причины атрибутированы по шагам в diag-дереве (`tmp/rv234/diag_patch.py`):

```
step1: base = matches(stationSessions) с данными-каталогом + basename в строке-факте → субъект rc 0 (было rc 1), KRASNO 32 (BACK_LINE/итог)
step2: + прежняя постоянная строка бэкенда, цикл ('харнесс','mob')               → KRASNO 10 (все — mob_* : mob_facts=0)
step3: + mob.sessions = …/--home-harness-projects-Complior-mob--/…                 → rc 0, KRASNO 0, ok 32
```

- Причина 1, `orch-tablo:87`: `base = dirname(dirname(p))` от glob `…/--home-harness-dev-harness--/*/*.jsonl`. Пустой результат даёт `sys.exit('нет журналов сессий оркестратора')`. Прежний код делал `glob(<каталог>)` и при отсутствии журналов субагентов продолжал работу. Свидетель `tmp/rv234/tablo_station_empty.py`: каталог сессии станции есть, в нём только прямой журнал ведущего → rc 1, stderr `нет журналов сессий оркестратора`. Это достижимо на свежем старте станции до первого субагента.
- Причина 2 — Б-2.
- Причина 3, `orch-tablo:321`: печатается `CONFIG['projects'][key]['repo']`, то есть `a3ka/Complior-mob`, а 175/2 обязательство 4 требует ровно `Complior-mob`. Тот же текст в README:704.
- Причина «постоянная строка бэкенда» — Б-4, не implementer.

ПРОСТАЯ ФОРМА: basename repo в строке-факте (объявленный честный эквивалент 234: `corrections.py --sessions-equivalent`) и база станции без потери «каталог есть, журналов нет». Обе формы проходят строки приёмки 234: W накладывает build.DASH, К-14-эквиваленты зелёны.

### 2. Б-2 — живая сессия моба не видна табло на станции

ПРОИСХОЖДЕНИЕ: дельта (данные 769176b36)
КЛАСС: К-03, К-10
ОБЯЗАТЕЛЬСТВО: 234/1 п.2 «окна активности и UI сохраняются»; 175/2 обязательство 3 (путь `…/--home-harness-projects-Complior-mob--`, формы `*.jsonl` и `*/*.jsonl`).
НАБЛЮДЕНИЕ: `harness.project.json:32-33` указывает каталог `--home-harness-dev-harness-projects-Complior-mob--`. Такого каталога на станции нет (`ls` → No such file). Существующий каталог: `--home-harness-projects-Complior-mob--`, 783 журнала, новейший 2026-12-01 01:11 UTC при now 01:11. Свидетель `tmp/rv234/tablo_live_paths.py` запускает настоящий orch-tablo OBJECT. Журналы станции в нём частные; дом из passwd только читается (mtime).

```
### OBJECT-DATA … rc=0
  СТОИТ ПОТОК бэкенд: ни один предмет не в работе — 58 мин; возьми следующую задачу потока
  СТОИТ ПОТОК харнесс: ни один предмет не в работе — 75 мин; возьми следующую задачу потока
  СТОИТ ПОТОК mob: ни один предмет не в работе — 97 мин; возьми следующую задачу потока
итог: стоит без хода — 3  → сделай следующий шаг по каждой строке СТОИТ до wait
### PATHS-AS-ON-HOST (mob — прежний литерал; back — каталог Complior-back) rc=0
  бэкенд: ведёт сессия проекта a3ka/Complior-back (журнал 0 мин назад) — станция поток не требует
  СТОИТ ПОТОК харнесс: ни один предмет не в работе — 75 мин; возьми следующую задачу потока
  mob: ведёт сессия проекта a3ka/Complior-mob (журнал 0 мин назад) — станция поток не требует
итог: стоит без хода — 1  → сделай следующий шаг по каждой строке СТОИТ до wait
```

После ленда wait-guard 128 потребовал бы хода по mob при живой сессии проекта. Это ровно регресс 175 v2.
ПРОСТАЯ ФОРМА: прежний литерал в данных, одна строка JSON. W не задета.

### 3. Б-3 — признак `back` переклассифицирует 63 из 215 контрактов в «бэкенд»

ПРОИСХОЖДЕНИЕ: дельта (данные 769176b36; код 761b50c2f)
КЛАСС: К-03, К-08
ОБЯЗАТЕЛЬСТВО: 234/1 п.2 «… UI сохраняются»; 175/2 «харнесс, бэкенд … не меняется».
НАБЛЮДЕНИЕ: прежний код классифицировал поток так: тексты контрактов и задания — по `Complior-mob`/`Complior-back`, источник плана — по `Слот 2`/`back`/`beka`. OBJECT для всех трёх входов использует один список `tokens`, причём back = `["Complior-back","back","beka"]` (`harness.project.json:39`). Подстрока `back` есть в fallback/rollback/backend/feedback.

```
python3 tmp/rv234/stream_diff.py <копия> origin/main     → SUBJECTS 238 CONTRACTS 215 CHANGED 63
  (среди них 234/235/229/128/090/093 харнесс→бэкенд; 107/135/140/995/999 mob→бэкенд)
BACK_TOKENS='["Complior-back","beka"]' …                 → CHANGED 2 (992, back-e2e-pokrytie: источник плана с «back»)
```

Сквозной свидетель `python3 tmp/rv234/tablo_witness.py 234` — настоящий orch-tablo, один работающий агент Implementer234:

```
### OBJECT-DATA back.tokens=['Complior-back', 'back', 'beka'] rc=0
  РАБОТАЕТ 234 [frozen]: Implementer234 (0 мин)
  бэкенд: в работе предметов — 1
  СТОИТ ПОТОК харнесс: ни один предмет не в работе — 75 мин; возьми следующую задачу потока
### ALT-back=[Complior-back,beka] rc=0
  харнесс: в работе предметов — 1
```

Работающий харнесс-предмет засчитан бэкенду, и харнесс объявлен стоящим. Это ложное требование хода.
ПРОСТАЯ ФОРМА: признаки `["Complior-back","beka"]` (сдвиг 2 против 63); W от данных установки не зависит. Если нужна точная прежняя классификация, нужны раздельные признаки текста и источника плана. Это вопрос architect к форме поля, потому что в контракте одно поле `tokens`.

### 4. Б-4 — противоречие frozen 175/2 и 234/1 о строке бэкенда (ESCALATE-составляющая)

ПРОИСХОЖДЕНИЕ: конструкция контракта (Совместимость 234 не перечисляет 175)
КЛАСС: К-03
ОБЯЗАТЕЛЬСТВО:

- 175/2 «всё остальное поведение табло (… харнесс, бэкенд …) не меняется»; батарея 175 требует `BACK_LINE = '  бэкенд: ведёт сессия проекта Complior-back — станция его предметы НЕ исполняет'` в каждой клетке.
- 234/1 п.2 «Отсутствие журналов не изображает активность».
- FAIL К-10 Adversary234 v1 закрыт удалением этой строки (19bb39cf0).
- Census 234: «175 … конфликтующие перечислены в разделе Совместимость», но 175 там нет.

НАБЛЮДЕНИЕ: diag step1→step2 выше. Без постоянной строки 175 красна при любом честном production. С ней — FAIL К-10. Начальные данные `projects.back.sessions: []` делают бэкенд на станции вечным `СТОИТ ПОТОК бэкенд … возьми следующую задачу потока`, хотя станция предметы бэкенда не исполняет (OBJECT-DATA выше). Живая сессия Complior-back при этом есть: `--home-harness-projects-Complior-back--`, 1883 журнала, новейший 0 мин.
РЕШЕНИЕ НУЖНО: architect/владелец — v+1 175 (миграция оракула BACK_LINE и счёта) и/или выбор начальных данных back.sessions. Implementer и судья это не решают.

### 5. Б-5 — полномочные v+1 не заморожены на кандидате (условие ленда)

ПРОИСХОЖДЕНИЕ: порядок предмета (ПРЕДПОСЫЛКИ и «Порядок» 234)
КЛАСС: К-03
НАБЛЮДЕНИЕ:

```
git tag -l 'frozen/contracts/{085,090,016,140}/*' → 085/1 085/2 | 090/1 | 016/1…016/4 | 140/1…140/7 (140/7 = d0cecc97b «closure-допуск 235», без processEkrany/CONFIG)
git log --all -- contracts/085-… → d531629a8 wip/085/f/architect «085 v3: каноническая замена ENV-имени маркера по контракту 234»
git log --all -- contracts/016-… → 197b71abb wip/016/f/architect «016 v5: явный recovery …»
git log --all -- contracts/140-… → 6d44ae0de/dc2b4e36d wip/140/* «140 v8: конфигурационные policy/модель …»
090 v+N: 7ab8befaa (локальный main станции; git merge-base --is-ancestor 7ab8befaa origin/main → не предок)
```

OBJECT уже меняет поведение, которое закрепляют 016/4 (`--recover-missing` при живой ветке), 085/2 (ожидаемые строки с ORCH_MARK в батарее), 090/1 (ORCH_MARK) и 140/6 (POLICY в коде). Ленд до заморозки этих v+1 оставит main в противоречии с действующими frozen-текстами. Это условие ленда для orchestrator, не дефект кода implementer.

### Советы (не блок)

- С-1 (architect): остаток окна mtime Adversary234d перенести в SDACHA и добавить связь «окно снято» с mtime>0.
- С-2 (architect): клетка начальных данных установки `opsDashboard` против прежних литералов или решений — она поймала бы Б-2 и Б-3.
- С-3 (implementer): пустой `ORCH_TABLO_CONFIG=` → FileNotFoundError, rc 1 (совет Adversary234 v1 остаётся открытым).
- С-4 (implementer): README:704 и код расходятся в имени проекта (часть Б-1).

ОСТАТОК: К-1 (НЕ ЗАЩИЩАЕТ п.1 «злонамеренная правка доверенной установки полномочным писателем», ловцы PR/review/деплой) — не укусил. processEkrany и subject-groups побайтово равны прежним литералам (§3а). Расхождения opsDashboard — ошибочные данные, а не обход политики (Б-2/Б-3). Профиль внешнего проекта авторитетом не стал: spawn-guard читает `join(HERE,'..','..','harness.project.json')` по расположению расширения.

СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` станции не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (`ls` → No such file).

СВЕРКА-АРХИТЕКТУРЫ: н/п — контракт: «АРХИТЕКТУРА: н/п — станция не объявляет продуктовую модель 188»; `bindings.json`/finding-дверь 188 неприменимы.

ПАРАЗИТНАЯ СЛОЖНОСТЬ (050), по артефактам диффа:

- `scripts/lib_agent_state.sh` / `agent_state_base`: (1) 234 п.4 «один lib выбирает базу»; (2) состояние явно в env `HARNESS_AGENT_STATE_HOME`/`XDG_STATE_HOME`/`HOME`, печатается в отказах; (3) 1 файл вместо двух копий литерала — число уменьшилось; (4) интерфейс 0 аргументов, 1 функция; (5) потребители make_task/spawn_agent, клетки state-*. ESSENTIAL.
- `config/subject-groups.json` + jq-предикат: (1) п.3; (2) файл рядом с установкой, отказ `GROUP_CONFIG_INVALID`; (3) 1 файл данных; (4) мелкий интерфейс, только чтение; (5) клетки groups-*/cap-zero. ESSENTIAL.
- `harness.project.json:processEkrany`/`opsDashboard` + 17 строк SCHEMA_LEVELS: (1) п.1–2 и «поля объявляются существующим resolver»; (2) явные данные профиля; (3) схема и данные — 2 места, как требует контракт; (4) —; (5) profile-schema, screen-*, dashboard-*. ESSENTIAL (дефекты Б-2/Б-3 — в значениях, не в форме).
- `spawn_agent.sh --recover-missing`: (1) п.4 и Совместимость 016 «явный recovery»; (2) флаг виден в argv, 4 именованных отказа; (3) 1 файл; (4) 1 флаг на 1 операцию; (5) клетки state-recover/state-live. ESSENTIAL.
- `orch-tablo` patterns/matches/tokens/project_journal_mtime и env `ORCH_TABLO_CONFIG`: (1) п.2; (2) env явный; (3) 1 файл; (4) 4 малые функции; (5) клетки dashboard-* и back-sessions-absent. ESSENTIAL.
- `PROJECT_KEYS` для отображения «бэкенд→back»: только перевод UI-имени в ключ профиля, ACCIDENTAL не доказан. Совет не выношу.

## Карта классов
К-01: н/п — двери формы этой фазы не перезапускались (суд реализации), контракт не менялся: git diff --quiet frozen/contracts/234/1 HEAD -- contracts/234-…md rc 0
К-02: н/п — sourceCanon не объявлен; полнота аудита — W --catalog rc 0, corrections.py rc 0
К-03: блок — Б-1 табло роняет 175; Б-2 путь mob; Б-3 признак back; Б-4 противоречие 175/2 и 234/1; Б-5 v+1 не заморожены
К-04: чисто — git diff-tree по каждому из 8 коммитов 7acf83eed..OBJECT: все пути в ЗОНЕ своего автора, author==committer
К-05: чисто — W --repo/--model/--stabs/--catalog/--sintaksis и регрессы 104/140/161/997/080/074/085 исполнены, rc выше
К-06: чисто — probe.py:112 rc субъекта ≠0 → RuntimeError DASHBOARD_SESSION_EXECUTION; :345-347 и :374 исключение → NOT_IMPLEMENTED rc 2, не поимка
К-07: блок — Б-1 CI-шаг check:tablo-demo-175-family-selftest на OBJECT rc 1 (32/32), на 7acf83eed rc 0
К-08: блок — Б-3 начальные данные opsDashboard без различающей клетки; мутант cap-zero своей мерой RED 1/39 rc 1, восстановлен rc 0
К-09: чисто — W --repo . DASHBOARD_SESSION absent/present/stale/renamed/removed OK; остаток окна mtime — С-1, ловец architect
К-10: блок — Б-2 живая сессия mob на станции не видна (tablo_live_paths.py: СТОИТ ПОТОК mob при журнале 0 мин)
К-11: чисто — ожидания back-sessions-absent в памяти probe.py, git/gh — пустые stub, журналы частные
К-12: чисто — W --sintaksis rc 0 FORMAT 0 (JSON Schema, compile, bash -n, shellcheck, node --check)
К-13: н/п — секреты не читаются, новый вывод секретов не вводится
К-14: чисто — corrections.py --sessions-equivalent rc 0 EQUIVALENT_CONTROLS 3 KRASNYH 0
К-15: чисто — своя мера: 39 клеток, 24 LINK, 19 стабов, 0 RED/0 живых совпадают с выводом автора
К-16: чисто — рисковый класс; НЕ ЗАЩИЩАЕТ п.1 не укусил (ОСТАТОК выше), live-маркер не создан
К-17: н/п — станция не объявляет модель 188

## Проверка карты и доставка

```
bash scripts/check_verdict_karta.sh . verdicts/review/contracts-234-impl-v2.md
ОТКАЗ: путь вердикта вне грамматики verdicts/critic/…: verdicts/review/contracts-234-impl-v2.md
rc=1
```

Это замер, а не правка пути: дверь знает только critic-путь. Грамматику карты я проверил той же библиотекой напрямую:

```
bash -c 'source scripts/lib_karta_sdachi.sh; karta_stroki "$(cat verdicts/review/contracts-234-impl-v2.md)"'
К-01 н/п|К-02 н/п|К-03 блок|К-04 чисто|К-05 чисто|К-06 чисто|К-07 блок|К-08 блок|К-09 чисто|К-10 блок|К-11 чисто|К-12 чисто|К-13 н/п|К-14 чисто|К-15 чисто|К-16 чисто|К-17 н/п   rc=0
bash scripts/pre_judge.sh verdict --repo <копия> --file <копия>/verdicts/review/contracts-234-impl-v2.md
VERDICT_BRANCH=wip/234/reviewer   rc=0
```

Модель-факт дописывает оркестратор.
