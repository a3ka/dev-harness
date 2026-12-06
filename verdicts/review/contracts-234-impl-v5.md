FAIL
OBJECT=2edf114bf21fce4d1e861949a8fe4a6caa8a993b
СУД: репо=dev-harness; предмет=234; фаза=реализация v2 (носитель от main 1698933af, ремонт по FAIL adversary); роль=reviewer; вызов=1/1; модель-план=anthropic/claude-opus-5-5; сессия=Rev234b; SHA=2edf114bf21fce4d1e861949a8fe4a6caa8a993b; предыдущий=wip/234/adversary-r (accept) и wip/234/reviewer 3d8096888 (impl-v4 accept на 3a44101a3); исключение=нет

# Вердикт reviewer 234: реализация v2 на OBJECT 2edf114bf — FAIL

Итог: **FAIL**. Два блока, оба в табло. Оба возникли при сведении носителя 234 с main (`add0f09d1`).

- **Б-1.** На станции с установленными данными пропало поведение main 175 v3. Main показывал ведущего бэкенда по живому журналу. В OBJECT профиль станции не задаёт журналы бэкенда, поэтому табло печатает «СТОИТ ПОТОК бэкенд» и добавляет +1 к итогу.
- **Б-2.** После сведения в `orch-tablo` остался мёртвый блок main на 31 строку. Блок считает значения, которые больше никто не читает, и держит литералы. Это accidental-сложность по норме 050: его удаление проходит те же строки приёмки.

Все три пункта FAIL adversary вызова 1 закрыты на OBJECT. Я проверил это независимо: свой стенд коллизии, свои мутанты, регресс 140. Остальные пункты контракта (экран, группы, state, маркер) подтверждены регрессом и моими мутациями.

## Среда суда

- Копия: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev234b`, ветка `wip/234/reviewer`.
- `git rev-parse HEAD` перед судом = `2edf114bf21fce4d1e861949a8fe4a6caa8a993b`.
- Копия получена так: `git clone --no-checkout /home/harness/dev-harness <копия>`. Затем `checkout -b wip/234/reviewer 2edf114bf…`. Теги и ветки забраны fetch в `refs/remotes/origin/*` своей копии.
- Временное лежит в `<копия>/tmp/j` (каталог в .gitignore). Мутации делались в одноразовых клонах `tmp/j/wmut`, `tmp/j/wobj`, `tmp/j/wmain`, у каждого свой `.git`.
- Раскрываю один побочный эффект. Табло версии main (`tmp/j/wmain`, только для сравнения ДО) держит литерал `glob.glob('/home/harness/.local/state/dev-harness-sessions/…')` (`orch-tablo@1698933af:137`). При одном прогоне оно прочитало журналы станции. Это было только чтение, записи не было. Повторно main-табло не запускал.
- Задание требует коммитить один вердикт. Поэтому находки записаны здесь, в формате чекбоксов. Отдельного `.review/` нет.

## Находки

- [ ] **Б-1 (БЛОК; production-данные + сведение).** На станции потеряно поведение main 175 v3 «ведущий бэкенда по живому журналу».
  - **Фрагмент.** `harness.project.json:40`: `"sessions": []` у `opsDashboard.projects.back`. Сведение `add0f09d1` в `ops/server/user/orch-tablo:466-482` взяло сторону 234 для ПОТОКОВ, где ведущего ищет `project_journal_mtime(key)` по профилю. Потребитель main (`elif s == 'бэкенд' and back_vedet`) при этом выброшен. Вывод получен через `git merge-tree --write-tree add0f09d1^1 add0f09d1^2` и diff с фактическим деревом.
  - **Нарушенные обязательства:**
    - задание п.3: при сведении поведение ни одной стороны не теряется;
    - frozen 234/2 §2: «окна активности и UI сохраняются»;
    - frozen 175/3, §Существующее стр.11: журналы бэкенда лежат в `~/.local/state/dev-harness-projects/complior-back/…/--home-harness-projects-Complior-back--/`;
    - frozen 175/3 §6–§7 и единственный результат v3: «строка потока бэкенд определяется его живыми журналами … отсутствие строки недопустимо»;
    - `ops/server/README.md:710` обещает именно этот каталог.
  - **Как воспроизвести.** Мир `tmp/j/home`: свежий `…/--home-harness-projects-Complior-back--/s1.jsonl`. `HOME` и `pwd.getpwuid` подменены на мир (`tmp/j/run_tablo.py`). `gh` — заглушка `[]`, `ORCH_TABLO_CONFIG` не задан, то есть штатный профиль чекаута.
    - main `1698933af`: rc 0, строка `  бэкенд: ведёт сессия проекта Complior-back (журнал 0 мин назад) — станция поток не требует`.
    - OBJECT: rc 0, строка `  СТОИТ ПОТОК бэкенд: ни один предмет не в работе — больше 360 мин; возьми следующую задачу потока`, вклад +1 в `итог`.
    - Контроль: тот же OBJECT с профилем `tmp/j/profile-back-sessions.json`. Отличие только в `back.sessions` — две маски каталога 175/3, той же формы, что у mob. Результат rc 0, `  бэкенд: ведёт сессия проекта Complior-back (журнал 0 мин назад) …`. Код честный, дефект в данных установки.
  - **Достижимость.** `ORCH_TABLO_CONFIG` не пишет ни один установщик: grep по `ops/` и `scripts/` находит его только в самом `orch-tablo` и в README. Табло исполняется из чекаута с его `harness.project.json`. Каталог бэкенда на станции существует: факт зафиксирован в 175/3 стр.11, сам я `$HOME` не трогал.
  - **Последствие.** wait-guard 128 требует хода по «СТОИТ ПОТОК бэкенд», хотя поток ведёт отдельная сессия проекта. Ровно эту боль закрывал 175 v1–v3.
  - **Почему батареи зелёные.** Батарея 175 подставляет профиль своего мира (`tablo_demo_175/probe.py:337-350`, комментарий «the station's profile (whose back.sessions may legitimately be empty)»). Батарея 234 тоже судит на мирах. Данные станции не судит ни одна клетка.
  - **Контраргумент.** У `build.py:DASH` на freeze 234/2 (2026-12-02) тоже `back.sessions: []`. Но 175/3 заморожен позже, 2026-12-05, по слову владельца V-0090. При сведении носитель обязан нести поведение стороны main. Если владелец считает пустые `back.sessions` станции намеренными, это его слово. Тогда README:710 и смысл 175/3 надо привести в согласие — не по этому вердикту.
  - **Ловец:** implementer 234 (`harness.project.json` в его ЗОНЕ). Форму не проектирую.
- [ ] **Б-2 (БЛОК по норме 050; ACCIDENTAL).** Мёртвый блок `ops/server/user/orch-tablo:254-284`.
  - **Состав:** `back_ses`, `back_last`, `back_vedet`, `back_repo`. Внутри литеральный путь `/.local/state/dev-harness-projects/complior-back/…/--home-harness-projects-Complior-back--` и литерал-фолбек `'a3ka/Complior-back'`.
  - **Почему мёртвый.** После сведения `add0f09d1` у этих имён нет ни одного читателя. Grep по `back_vedet|back_repo|back_last` находит только присваивания в 266–284. При этом блок на каждом запуске делает glob по литеральному пути.
  - **Три части нормы 050:**
    - фрагмент — строки 254–284;
    - отсутствующее свойство — ни 234/2 §2, ни 175/3 §6–7 не требуют второго механизма: ведущего по профилю уже даёт `project_journal_mtime`;
    - более простая форма — удаление блока. Мутация M9 (блок удалён в `tmp/j/wmut`): `red_tablo_demo_175.sh --repo <wmut>` rc 0, `175 WORLDS cells=53 green=53 red=0`; `W --repo <wmut>` rc 0, `KLETKI 43 KRASNYH 0`.
  - **Документация.** `ops/server/README.md:710` описывает именно этот мёртвый фолбек: «нет канала/ключа — прежнее `a3ka/Complior-back`». Исполняемый путь (`CONFIG['projects'][key]['repo']`) такого фолбека не имеет.
  - **Ловец:** implementer 234.
- [ ] **О-1 (ОСТАТОК, `judges.policy.testFinding=residual`, ловец architect 234).** Инвариант 234/2 §3 «Неизвестный remote сохраняет группу «-»» не охвачен клеткой.
  - Мутант M14: `scripts/zamok_predmeta.sh` `gruppa_iz_pina`, `printf '-'` заменён на `printf 'harness'`.
  - Мутант выживает: `W --repo <wmut>` rc 0 `KLETKI 43 KRASNYH 0`; `red_odin_agent_140.sh` клона rc 0 `KLETKI 245 KRASNYH 0`.
  - Production честный (`printf '-'`), поэтому это не FAIL.
- [ ] **С-1 (СОВЕТ, ловец architect 152 / владелец).** Черновая батарея `fixtures/workshop_project/oom_zamki_152/probe.py:409` задаёт только `ORCH_MARK`. В режиме `--repo R` она исполняет production `R/ops/server/user/orch-loop` (`subjekt_iz_argumenta`, :959-966).
  - На OBJECT `ORCH_MARK` не читается (верно по 234/2 §5). Значит, `MARK` = default `/tmp/dev-harness-verify/orch-restart`, и `orch-loop:93,97` делает `mkdir -p` и `rm -f "$MARK" "$GO"` по живому пути.
  - Прогон `probe.py --repo .` снял бы живой маркер перезапуска. Я его НЕ исполнял: путь живой.
  - Почему это не блок 234: 152 не заморожен (тегов `frozen/contracts/152/*` нет), шага CI нет, предмет передан бэкенду (HANDOFF). Это не «активный вызывающий тест», и файла нет в ЗОНЕ 234.
- [ ] **С-2 (СОВЕТ).** Порядок ПОТОКОВ отличается от main.
  - OBJECT печатает `бэкенд, харнесс, mob` (сторона 234 при сведении). Main 175 v3 печатал `харнесс, mob, бэкенд`.
  - Ни один frozen-текст и ни одна клетка 175/234 порядок не закрепляют. Записано как наблюдаемая разница UI с main.

ОСТАТОК: К-09 — не укусил. Остаток К-09 закрыт клеткой `cap-fractional`, не обещанием. Мутант M4 (удалено только ` and .cap==(.cap|floor)` в `scripts/zamok_predmeta.sh:319`) → `W --repo <wmut>` rc 1, `RED cap-fractional`, `KLETKI 43 KRASNYH 1`.

ОСТАТОК: НЕ ЗАЩИЩАЕТ «злонамеренная правка доверенной установки полномочным писателем (ловцы PR/review/деплой)» — не укусил как злонамеренная правка. В тех же данных установки найден пропуск Б-1.
- `processEkrany` == `build.py:POLICY`, `config/subject-groups.json` == `build.py:GROUPS` (python-сравнение: True/True).
- `opsDashboard` != `build.py:DASH` только в токенах бэкенда: удалён `back` по Б-3 impl-v3, ранее принято. Остальное совпадает.

Остатки critic `verdicts/critic/contracts-234-v2.md` (ловец reviewer):
- **Миграция миров 140/172/185 — не укусил.** Дифы `closure_235.py`, `process_ekrany_140.py`, `red_predverie_172.py`, `pre_judge_leak_185/probe.py` против main содержат только копирование `harness.project.json` / `config/subject-groups.json`. Клетки, ожидания, проверки и CASES не тронуты. Копии несущие:
  - M10b — мир 140 без профиля: rc 1, honest и 24 прочих получают `PROCESS_EKRANY_CONFIG`; контроль M10c rc 0 `CHECKS=33 BAD=0`;
  - M11 — 185 без groups: `clean KRASNO … GROUP_CONFIG_INVALID`;
  - M12 — 172 без groups: `published KRASNO`;
  - M15 — closure 140 без groups: rc 2 `CLOSURE_CONTROL … GROUP_CONFIG_INVALID`.

  Честные клетки 185 видят настоящие исходы, а не побочный `GROUP_CONFIG_INVALID`: `dirty ZELENO rc=1 … CHECK_NO_LEAK_KRASEN`.
- **Перенос листа — не укусил.** `git rev-parse 2edf114bf:…/SDACHA-impl-v4.md` = `a57c5c897ff1…` = `3a44101a3:…/SDACHA.md`. Байты сохранены.

## Пункты FAIL adversary вызова 1 (Adversary234p, OBJECT add0f09d1)

| Пункт | Независимая проверка на OBJECT | Итог |
|---|---|---|
| БЛОК коллизия basename `owner/repo` | Свой стенд: профиль `tmp/j/two-same.json` (mob `one/shared`, back `two/shared`, оба `pr=true`). Свой `gh` `tmp/j/bin2/gh`: PR 41/42 зелёные, пауза 741 только у `one/shared`. OBJECT: rc 0, `ПАУЗА PR shared#41 …`, `СТОИТ 29 мин PR shared#42 …`, `итог … 4`. Контроль `two-distinct.json`: rc 0, `ПАУЗА PR shared#41`, `СТОИТ 30 мин PR distinct#42`, итог 4. Старое `orch-tablo` из `add0f09d1` на `two-same`: rc 0, ДВА `СТОИТ … shared#41/#42`, итог 5 (дефект виден). Клетка `dashboard-repo-collision` OK; мутант M2 (индексация по basename) → `RED dashboard-repo-collision`, KRASNYH 1. | закрыт |
| Регресс мира 140 `closure_235` | `red_odin_agent_140.sh` rc 0: `KLETKI 245 KRASNYH 0`, `CLOSURE_CONTROL CELLS=3 COPIES=2 KRASNYH=0`, `CLOSURE_SVJAZI 6 ZHIVYH 0`. M15 (откат строки копии groups) → rc 2 `CLOSURE_CONTROL … 'ОТКАЗ: GROUP_CONFIG_INVALID'`, прежний регресс воспроизведён. Дифф `closure_235.py` против main — одна строка: в кортеж копий добавлен `'config/subject-groups.json'`. Это перенос источника данных. | закрыт |
| Остаток К-09: целочисленность cap | M4 → `RED cap-fractional` (см. выше); клетка требует побайтовый stderr, пустой stdout, неизменность состояния и отсутствие START. | закрыт клеткой |

## Область правки и сведение

- **Мера.** `git diff --name-only c2478996f 2edf114bf` = 526 файлов. Это в основном движение main между `c2478996f` и `1698933af`, не дельта предмета. Поэтому мерил дельту против базы main: `git merge-base 1698933af 2edf114bf` = `1698933af…`.
- **Файлы.** `git diff --name-only 1698933af 2edf114bf` = 42 файла. Все входят в ЗОНУ implementer/architect frozen 234/2. Исключение одно — `fixtures/workshop_project/odin_agent_140/closure_235.py`, разрешённое заданием (+1 путь в кортеже). `tablo_demo_175/{model,probe}.py` в дельте отсутствуют: сторона main взята целиком, `git diff 1698933af 2edf114bf` по ним пуст.
- **Норма не тронута.** `git diff frozen/contracts/234/2^{commit} 2edf114bf -- contracts/234-… audit-station.md` = 0 строк.
- **Коммиты предмета.** Все с a==c: `769176b36 761b50c2f 8d1946d60 636efe3f5 404972353 19bb39cf0 05723f926 50f370790 7ec657fab 1098a75b7` (implementer) и `777bd6455 65ef690e5 2f0a2fa09 2c1978cc9` (architect). `e156c44a2` и `83e2271b6` (architect|orchestrator) — коммиты 175/083. Их содержимое равно main: дельта по этим путям пуста.
- **Сведения** (`git merge-tree --write-tree p1 p2` против фактического дерева, в клоне `wmain`):
  - `3a216c835` и `2edf114bf` — auto == actual (`2ee8bd67…`, `3177b2e2…`), чистое сведение.
  - `add0f09d1` отличается ровно в 4 объявленных файлах:
    - `zamok_predmeta.sh` — объединение без потерь. sha строк `+/-`: (база→`0e78e748c`) = (main→OBJECT) = `957786540fbf`; (база→main) = (`0e78e748c`→OBJECT) = `4be568815102`. `klass171()` и блок групп оба на месте, `KATALOG_SLOYA_PROEKTA` взят со стороны main 235.
    - `tablo_demo_175/{model,probe}.py` — сторона main целиком.
    - `orch-tablo` — для ПОТОКОВ взята сторона 234, потребитель main выброшен. Отсюда Б-1 и Б-2.

## Проверки не подогнаны под код

- **Дельта ремонта** (`0e78e748c..2edf114bf`): батарея 234 только добавляет 3 клетки (`dashboard-repo-collision`, `dashboard-repo-distinct`, `cap-fractional`) и 2 связи в `stabs.tsv`. Прежние ожидания не ослаблены. `build.py` меняет только reference-накладку под production (полное `owner/repo`, `short_repo` в строках PR, снятие `sys.exit` без журналов — Б-1 impl-v3).
- **Батареи 997/085/074/090/080/ops_granica** на дельте носителя: только замена имени `ORCH_MARK` → `ORCH_RESTART_MARKER`, 30+/20−. Предикаты не тронуты.
- **Стабы привязаны к коду.** Якоря `MUTANTS` в `probe.py` применяются к reference-накладке `build.py` (`installation(..., mutation=)`, build.py:186-189), а не к production. Например, `'and .cap==(.cap|floor) '` — строка build.py:76. Накладка повторяет ветви production: однострочная jq-проверка против `zamok_predmeta.sh:316-321`; `prs.append((repo,`, `p[0] == _repo`, `pauzy_pr[_repo]` против `orch-tablo:317,335,343`. Мои мутанты тех же ветвей прямо в production (M1–M8, M13) краснят те же клетки, значит привязка к ветвям держится и на production. `W --stabs` rc 0 `STABY 24 SVJAZI 29 ZHIVYH 0`.
- **Пины `source.json`** (`tmp/j/pins.py`, своя мера). Один пин: `audit-station.md` sha256 = `4b9b96b58ef6b5209ebd152ba6d0f943545399f44d8af7f49d9610c52f750147`, совпадает с пином контракта и `source.json` (`PINS 1 DIFF 0`; `sha256sum` то же). `git hash-object` = `a987062a126d06c4d8e7e47a843f67574b2cc96b`.

## Регресс на OBJECT (последовательно, `TMPDIR=<копия>/tmp/j`)

| Команда | rc | Сырой итог |
|---|---|---|
| `bash …/red_vynos_znachenij_234.sh --repo .` | 0 | `KLETKI 43 KRASNYH 0` (39,7 с) |
| `… --model` | 0 | `KLETKI 43 KRASNYH 0` |
| `… --stabs` | 0 | `STABY 24 SVJAZI 29 ZHIVYH 0` |
| `… --sintaksis` | 0 | `FORMAT 0 CATALOG 0 CELLS 43 STABS 24 LINKS 29` |
| `… --catalog` | 0 | каталог JSON |
| `python3 …/corrections.py` | 0 | `AUDIT omitted-selected-line RED AUDIT_MAP_DRIFT`, `omitted-residual-line RED`, `changed-source-pin RED` |
| `bash …/tablo_demo_175/red_tablo_demo_175.sh --repo .` | 0 | `175 WORLDS cells=53 green=53 red=0` |
| `bash …/odin_agent_140/red_odin_agent_140.sh` | 0 | `KLETKI 245 KRASNYH 0`, `CLOSURE_CONTROL CELLS=3 COPIES=2 KRASNYH=0`, `CLOSURE_SVJAZI 6 ZHIVYH 0` |
| `timeout 180 python3 …/process_ekrany_140.py --repo . --evidence "$PWD/.adv234-scratch/evidence"` | 0 | `F0_RESULTS CHECKS=33 BAD=0` |
| `bash …/predverie_172/red_predverie_172.sh` | 0 | стабы `caught` |
| `bash …/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo` | 0 | clean/dirty/local_fake/missing_harness/missing_harness_local_fake ZELENO |
| `… --stabs` | 0 | `STAB missing_as_green caught`, `STAB fallback_to_local caught` |
| `bash fixtures/ops_server/orch_loop_997/probe.sh --cases` | 0 | `997 observed=34 mismatches=0` |
| `python3 …/zakryt_spawn_235/context.py` | 0 | `FROZEN_SOURCES=139 INTERSECTIONS=365` |
| `bash scripts/check_ceilings.sh .` | 0 | `потолки в порядке` |
| `bash scripts/gen_ci_steps.sh --check` | 0 | (пусто) |
| `bash …/proektnaja_raskladka_161/red_proektnaja_raskladka_161.sh --repo .` | 0 | (пусто) |
| `bash fixtures/_krasnye_104.sh` | 0 | `ИТОГ 104: rc=0`, t104-m1…m17 пойманы |
| `bash scripts/check_provodka.sh --grammar . contracts/234-…` | 0 | (пусто) |

## Таблица мутаций (одноразовый клон `tmp/j/wmut`, откат `git checkout`/`clean` после каждой; драйверы `tmp/j/mut.py`, `tmp/j/mut2.py`)

| Мутация | Краснеет | НЕ краснеет |
|---|---|---|
| M1: литералы `CAP_*=3`, `GRP_*_REPO='…'` вместо чтения `config/subject-groups.json` | W rc 1: groups-caps, groups-harness, groups-mob, groups-back, groups-limit-low (KRASNYH 5) | — |
| M2: basename-индексация пауз в `orch-tablo` (`pauzy_pr[short_repo(_repo)]`, `.get(short_repo(repo))`) | W rc 1: dashboard-repo-collision (KRASNYH 1) | — |
| M3: снята jq-проверка групп (`if false && ! jq -e …`) | W rc 1: groups-bad, groups-duplicate, cap-zero, cap-fractional (KRASNYH 4) | — |
| M4: снято `and .cap==(.cap|floor)` | W rc 1: cap-fractional (KRASNYH 1) | — |
| M5: литеральные токены в `tokens()` | W rc 1: dashboard-tokens, -plan, -default-file, -back-tokens, -back-renamed, -back-legacy-negative (6) | — |
| M6: guard — литерал модели вместо `models[modelFamily]` | W rc 1: screen-model, screen-family (2) | — |
| M7: `lib_agent_state.sh` игнорирует `HARNESS_AGENT_STATE_HOME` | W rc 1: state-override, state-recover, state-live, state-missing-manifest, state-inside (5) | — |
| M8: `orch-loop` alias `ORCH_MARK` поверх `ORCH_RESTART_MARKER` | W rc 1: marker-loop (1) | — |
| M9: удалить мёртвый блок `orch-tablo:254-284` (упрощение) | — | 175 rc 0 53/53, W rc 0 43/0 → основание Б-2 |
| M10b: мир 140 без `harness.project.json` | process_ekrany_140 rc 1: honest и 24 клетки `PROCESS_EKRANY_CONFIG` (контроль M10c rc 0 `CHECKS=33 BAD=0`) | — |
| M11: мир 185 без groups | 185 rc 1: `clean KRASNO … GROUP_CONFIG_INVALID` | — |
| M12: мир 172 без groups | 172 rc 1: `published KRASNO` | — |
| M13: литерал `PR_REPOS` | W rc 1: dashboard-repos, dashboard-repo-collision, dashboard-repo-distinct (3) | — |
| M14: неизвестный remote → `harness` | — | W rc 0 43/0; 140 rc 0 245/0 → О-1 |
| M15: closure 140 без копии groups | 140 rc 2 `CLOSURE_CONTROL … GROUP_CONFIG_INVALID` | — |
| M10 (первая попытка, evidence вне клона) | — | rc 2 `NOT_IMPLEMENTED: evidence must be inside own native copy` — отказ среды, не исход; повторено как M10b |

## Паразитная сложность (контракт 050)

| Артефакт | (1) свойство | (2) состояние | (3) файлов вместе | (4) глубина | (5) потребитель / дубль | Класс |
|---|---|---|---|---|---|---|
| `config/subject-groups.json` + jq-блок замка | 234/2 §3 | явное: файл установки, отказ `GROUP_CONFIG_INVALID` | 1 (данные) | интерфейс 0 новых флагов | клетки groups-*; повтора нет | ESSENTIAL |
| `processEkrany` + `ekPolicy()` | §1 | явное: профиль по расположению расширения | 1 | 0 флагов, 1 отказ | screen-*; мир 140 | ESSENTIAL |
| `opsDashboard` + `CONFIG`, `patterns/matches/tokens/short_repo` | §2 | явное: профиль или `ORCH_TABLO_CONFIG` | 1 | 1 env | dashboard-*, 175 | ESSENTIAL |
| `scripts/lib_agent_state.sh` | §4 | явное: env `HARNESS_AGENT_STATE_HOME`/XDG | 1 | 1 функция | state-*, 161 | ESSENTIAL |
| `spawn_agent.sh --recover-missing` | §4 | явный флаг, именованные отказы | 1 | 1 флаг / 4 отказа | state-recover/-live | ESSENTIAL |
| SCHEMA_LEVELS 19 строк | §1/§2 «поля объявляются существующим resolver» | нет | 1 | — | profile-schema | ESSENTIAL |
| Копии источников в мирах 140/172/185, `closure_235.py` | 234/2 §Совместимость, миграция миров | нет | по 1 строке | — | батареи 140/172/185 (M10b/M11/M12/M15) | ESSENTIAL |
| Семья клеток/стабов 234 (`probe.py`, `build.py`, `stabs.tsv`, `verify.py`) | приёмка п.1–4 | файлы results*.json | — | — | ПРОВОДКА guard, CI | ESSENTIAL |
| `orch-tablo:254-284` (мёртвый блок main) | нет | побочный glob литерального пути | дублирует `project_journal_mtime` | 0 потребителей | дубль логики «ведущий по журналу» | **ACCIDENTAL → Б-2** |

## СВЕРКИ

СВЕРКА-СТАНДАРТОВ: н/п. `AGENTS.md` станции не объявляет документ архитектуры и стандарт кода: grep `ARCHITECTURE|CODING-STANDARDS|стандарт кода` в `AGENTS.md` пуст, в `docs/` их нет.

СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт: «АРХИТЕКТУРА: н/п — станция не объявляет продуктовую модель 188». `bindings.json`/модели нет, diff модели нет, долг не расширен.

ПРОВОДКА:
- `guard=fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh` существует и судит именно этот предмет: 43 клетки 234.
- Строка ПРОВОДКА-ЭНФОРСМЕНТ обоснована честно: перенос источников существующих механизмов, не новая поведенческая норма роли.
- `check_provodka.sh --grammar` rc 0.

## НЕ проверено

- Полные `_krasnye_090.sh`, `_krasnye_080.sh`, `_krasnye_074.sh`, `red_cikl_perezapuska_085.sh`, `run_ci_lane.sh check:granica-ispolneniya-093-family-selftest`. 085/093 по контракту только CI/изолированный host. 090/080/074 трогают маркерные двери, на живой станции их не запускал. Их миграция видна только по диффу (имя ENV).
- `check_sdacha.sh … --run`, `pre_critic.sh` — формы перед критиком, вне задания.
- `oom_zamki_152 --repo .` не исполнял (С-1: живой путь маркера).
- Живые `ops.env` станции и фактическое наличие журнала бэкенда в `$HOME` не смотрел (Н-85). Достижимость Б-1 опирается на 175/3 стр.11 и на отсутствие установщика `ORCH_TABLO_CONFIG` в дереве.
- Живой GitHub, CI-ярлыки, соседние предметы, дверь B/A (241/242) — не предмет.
