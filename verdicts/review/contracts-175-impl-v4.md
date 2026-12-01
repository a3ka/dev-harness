accept
OBJECT=0d71db65a5bba4f9c6ef5d0fa6e0d17216ab2b92
СУД: репо=dev-harness; предмет=175; фаза=impl-v4; роль=reviewer; вызов=1/2 (полный); модель-план=anthropic/claude-opus-5-5 (config/agent_models.json: roles.reviewer=audit → tiers.audit.model=@opus → models.opus; фолбек @gpt-sol); сессия=Reviewer175; предыдущий=accept (impl-v3, verdicts/review/contracts-175-impl-v3.md); класс задачи=кодовый; класс риска=обычный (frozen 175/2:4)

# Вердикт reviewer 175, impl-v4: миграция оракула под контракт 234 (R-0406)

Итог: **accept**. Блоков нет. Советов 3 (С-1…С-3), все — остатки к тесту при честном production (judges.policy.testFinding=residual, config/judges-policy.json:10) или наблюдения; ни один не блокирует.

- Дельта `3a44101a3..0d71db65a`: один коммит, два файла семьи `tablo_demo_175`. Оба файла лежат в ЗОНЕ architect.
- Строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ совпадает со словом владельца байт в байт.
- Frozen-текст 175 не тронут.
- Изменено ровно одно утверждение оракула: обязательность BACK_LINE. Вместо неё — замкнутый список допустимых форм строки бэкенда и счёт простоя бэкенда в итоге. Все остальные утверждения (PR-строки, mob-строка, харнесс, грамматика итога, rc и stderr, два запроса gh) не изменились.
- Подгонки под код нет: оракул родителя против той же production красный 32/32. Мои мутации (i)–(iv) и мутация «табло игнорирует ORCH_TABLO_CONFIG» красны на своих мирах.

## Среда суда

- Копия: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/tf293958cc/m`, ветка `wip/175/reviewer`. Origin добавлен только для fetch: `ssh://git@github.com/a3ka/dev-harness.git`. Push не делал.
- `git fetch origin wip/175/architect wip/175/reviewer wip/234/reviewer wip/234/implementer main --tags --force` → rc 0.
- `git rev-parse origin/wip/175/architect origin/wip/175/reviewer` → оба `0d71db65a5bba4f9c6ef5d0fa6e0d17216ab2b92` (== OBJECT).
- `git switch -C wip/175/reviewer 0d71db65a…` → rc 0. Родитель OBJECT — `3a44101a31d99d712a0462337f95cf0ec666293b` (`origin/wip/234/implementer`, голова 234). Дерево OBJECT — `fd623f62879871f37f38c608c4b13f3a26ba503f`.
- TMPDIR и scratch лежат внутри копии: `.scratch-rev175/` (не коммитится, удалён после коммита). Живые батареи orch-loop/orch-peak и батарею 103 не запускал.

## 1. Область дельты, зоны, атомарность, слово владельца

```
$ git log --format='%H %an <%ae> | %cn <%ce> | %s' -1 0d71db65a
0d71db65a5bba4f9c6ef5d0fa6e0d17216ab2b92 architect <architect@dev-harness.local> | architect <architect@dev-harness.local> | 175: миграция оракула tablo-demo под контракт 234 (BACK_LINE не обязательна)
$ git log --format='%h %an' 3a44101a3..0d71db65a
0d71db65a architect
$ git diff --stat 3a44101a3 0d71db65a
 fixtures/workshop_project/tablo_demo_175/model.py | 24 ++++++++
 fixtures/workshop_project/tablo_demo_175/probe.py | 72 +++++++++++++++++++++--
 2 files changed, 91 insertions(+), 5 deletions(-)
$ git diff --numstat 3a44101a3 0d71db65a
24	0	fixtures/workshop_project/tablo_demo_175/model.py
67	5	fixtures/workshop_project/tablo_demo_175/probe.py
$ git show 'frozen/contracts/175/2^{commit}:contracts/175-tablo-bez-demo.md' | grep -n '^ЗОНА'
67:ЗОНА architect: contracts/175-tablo-bez-demo.md fixtures/workshop_project/tablo_demo_175/
68:ЗОНА implementer: ops/server/user/orch-tablo ops/server/README.md
...
$ git diff --quiet 3a44101a3 0d71db65a -- contracts/175-tablo-bez-demo.md; echo rc=$?
diff175 rc=0
$ git diff 'frozen/contracts/175/2^{commit}' 0d71db65a -- contracts/175-tablo-bez-demo.md   → пусто
$ git diff --quiet 3a44101a3 0d71db65a -- registry/ .github/; echo rc=$?
ci-reg diff rc=0
$ git show -s --format=%B 0d71db65a | grep -nxF '<строка из задания>'; echo rc=$?
3:РАЗРЕШИЛ-ВЛАДЕЛЕЦ: fixtures/workshop_project/tablo_demo_175/ — миграция оракула 175 под контракт 234: строка бэкенда (BACK_LINE) больше не обязательна; frozen-текст 175 не меняется — слово владельца 2026-12-01 (R-0406)
exact-line rc=0
$ ls fixtures/workshop_project/tablo_demo_175/* | wc -l
3
$ bash scripts/check_charter.sh   (хвост)
уставных документов: 211 · изменений в них: 487 · с разрешения: 487
charter rc=0
```

- Дельта — ровно `model.py` и `probe.py`, путь покрыт ЗОНОЙ architect (frozen 175/2:67).
- author == committer == architect.
- Строка РАЗРЕШИЛ стоит первой колонкой. `grep -x` совпадает с текстом задания полностью.
- Frozen-текст 175, реестр CI и workflow не тронуты. Замер census (3 файла) не изменился.
- Атомарность: одна задача — один коммит, в заголовке ссылка на предмет «175».

Слово владельца R-0406, сверка по частям:

| Часть слова | Результат |
|---|---|
| «ТОЛЬКО в fixtures/workshop_project/tablo_demo_175/» | Да. |
| «снять обязательность BACK_LINE во всех клетках» | Да. `and BACK_LINE in lines` удалён из общего `stream_ok`, а он действует для всех 32 миров. |
| «профиль МИРА chuzhaja_sessija (back.sessions) — данные фикстуры» | Да, см. п.2в. |
| «ожидания не меняются» | Да, см. п.2. |
| «frozen-текст … НЕ трогать» | Да. |

## 2. Не ослаблены ли прочие ожидания (утверждения оракула ДО/ПОСЛЕ)

`run_case` до (3a44101a3) и после (OBJECT); дифф прочитан целиком.

| # | Утверждение | ДО | ПОСЛЕ |
|---|---|---|---|
| A1 | `code == 0` | да | без изменений |
| A2 | stderr пуст | да | без изменений |
| A3 | ровно 2 вызова `gh pr list` | да | без изменений |
| A4 | последняя строка == `итог: стоит без хода — {total}  → …`; total = count + (1 если mob ведёт, иначе 2) | да | **+ `len(back_idle)`** (п.2б) |
| A5 | число PR-строк == count | да | без изменений |
| A6 | нет «НЕ МЕРЖИТЬ» в выводе | да | без изменений |
| A7 | каждая ожидаемая PR-строка `fullmatch` `  СТОИТ \d+ мин PR <репо>#<N> (<ветка>): CI <зелёный/красный>, по нему никто не работает` ровно 1 раз (0 — для невидимых) | да | без изменений (строки 443–446 вне диффа) |
| A8 | mob ведёт → 0 `POTOK_MOB` и `mob_facts == [vedet_line(N)]`, где `vedet_line` = `  mob: ведёт сессия проекта Complior-mob (журнал N мин назад) — станция поток не требует` (frozen 175/2:26); иначе ровно 1 `POTOK_MOB` и 0 фактов | да | без изменений (`vedet_line`, `POTOK_MOB` вне диффа) |
| A9 | ровно 1 `POTOK_HARNESS` | да | без изменений |
| A10 | `BACK_LINE in lines` (строка-литерал наследия) | да | **снято** (п.2а) |
| A10' | строки с префиксом `  бэкенд:` / `  СТОИТ ПОТОК бэкенд:` — 0 или ровно 1, и она ∈ {LEGACY_BACK_FACT; факт свежего журнала с точным N — только если `back_age_s ≤ окна`; `POTOK_BACK.fullmatch` — только если журнала бэкенда в мире нет} | — | **новое** |

Миры (`CASES`, `NEW_WORLDS`, `NEW_WORLDS_V3`), шимы `glob`, `find`, `walk`, `getmtime`, `v2_stabs` и прежние 13 v1-мутантов диффом не тронуты: ханки только `@@ -22`, `@@ -43`, `@@ -210`, `@@ -218`, `@@ -269`, `@@ -377`, `@@ -418`, `@@ -426`, `@@ -540`. Ни одно регулярное выражение не расширено: `POTOK_HARNESS`, `POTOK_MOB` и PR-шаблон не тронуты. Новый `POTOK_BACK` имеет ту же форму, что и `POTOK_HARNESS`/`POTOK_MOB`.

**2а. Строка бэкенда не обязательна.** Допустимы ровно четыре формы из слова владельца, сверх них оракул ничего не принимает:
- прежний факт `LEGACY_BACK_FACT`;
- факт свежего журнала с точным N;
- `СТОИТ ПОТОК бэкенд` (fullmatch);
- отсутствие строки.

Две строки бэкенда, «факт без журнала», «факт с чужим N», «СТОИТ» иной формы и «СТОИТ» при журнале в мире — красны (мутанты в п.3). Оракул строже списка в одном месте: «СТОИТ ПОТОК бэкенд» принимается только при `back_age_s is None`, а не при журнале старше окна. Ни одна клетка этот случай не задаёт — см. С-1.

**2б. Итог.** `total += len(back_idle)`: простой бэкенда входит в итог так же, как простой харнесса и mob. Факт свежего журнала в итог не входит. Это подтверждено мутантами `backend_idle_not_counted` (печать без счёта — красный) и `backend_fact_counted` (счёт факта — красный).

**2в. Профиль мира и ORCH_TABLO_CONFIG.** `ops/server/user/orch-tablo:18-24` (родитель, вне дельты):

```
# Данные табло — КОНФИГУРАЦИЯ, а не литералы в коде (234): раздел opsDashboard
# профиля. Источник — ORCH_TABLO_CONFIG (операционный ops.env/ORCH_ENV/ORCH_CONF
# могут задать путь к JSON-профилю), иначе профиль чекаута табло. …
with open(os.environ.get('ORCH_TABLO_CONFIG', os.path.join(REPO, 'harness.project.json')), encoding='utf-8') as _f:
```

Это штатный, документированный вход табло, а не лазейка.

- Проба строит профиль в памяти проверяющего из своих констант `MOB_HOME`/`BACK_HOME` (те же, что задают мир). `fake_open` перехватывает только синтетический путь `/synthetic-tablo-175-profile.json`, остальные `open` идут насквозь. `patch.dict(os.environ, {'ORCH_TABLO_CONFIG': …})` перекрывает ambient-значение.
- Профиль задаётся для всех миров, а не только для `chuzhaja_sessija`. В остальных мирах журнала бэкенда нет, поэтому `back.sessions` пуст по смыслу.
- Сверка с профилем чекаута (`harness.project.json` opsDashboard):
  - `mob.sessions` совпадают по шаблонам (`${HOME}/…/--home-harness-projects-Complior-mob--/*.jsonl` и `*/*.jsonl`);
  - `back.sessions` в чекауте `[]`, в мире — пути BACK_HOME; это данные фикстуры по слову владельца;
  - `stationSessions` в мире `[]` при git-шиме `''` — предметов станции в мирах нет как до, так и после;
  - `tokens` в мире — короткие имена; предметов в мирах нет, поэтому `stream_of` их не читает.
- Мутация «табло игнорирует ORCH_TABLO_CONFIG и читает чекаут» (`vii_ignor_config`) красна на `chuzhaja_sessija` (1/32). Значит, вход не делает оракул слепым к источнику профиля.

**Красное ДО (подгонки нет).** Оракул родителя против production того же дерева (production в дельте не менялась):

```
$ python3 .scratch-rev175/p/q/probe.py --repo .      # probe.py+model.py из 3a44101a3
     32 KRASNO
parent-oracle rc=1
175 demo_branch KRASNO pr=0/0 mob_facts=0 potok_mob=1 err='' rc=0
```

Миграция понадобилась ровно из-за A10 и профиля. Тот же субъект под оракулом OBJECT даёт 32/32 ok (п.4).

## 3. Мутации по одной (одна ревизия, своя копия)

Авторские адресные мутанты (из `--stabs`, каждый на своём входе):

```
175 STAB backend_idle_not_counted caught @ mob_bez_sessii      (итог 3 против ожидаемых 4)
175 STAB backend_fact_counted caught @ chuzhaja_sessija          (итог 4 против ожидаемых 3)
175 STAB backend_idle_bad_shape caught @ mob_bez_sessii          («возьми задачу» не fullmatch)
175 CONTROL ctl-backend-current 32/32 ok
175 CONTROL ctl-backend-omitted 32/32 ok
```

Свои мутации production `ops/server/user/orch-tablo` (OBJECT). Харнесс — `.scratch-rev175/mut.py`, один процесс на мутант, `probe.run_case` по всем 32 мирам:

```
MUT honest red=0/32 []
MUT i_fact_bez_zhurnala red=31/32 [все, кроме chuzhaja_sessija]         # elif proj_vedet or s == 'бэкенд'
MUT ib_fact_3min_bez_zhurnala red=31/32 [все, кроме chuzhaja_sessija]   # факт «(журнал 3 мин назад)» без журнала
MUT ii_idle_ne_v_itog red=31/32 [все, кроме chuzhaja_sessija]           # stoit += (s != 'бэкенд')
MUT iii_dve_stroki red=31/32 [все, кроме chuzhaja_sessija]              # СТОИТ ПОТОК бэкенд дважды
MUT iiib_fakt_i_legacy red=32/32                                         # legacy-факт + вторая строка бэкенда
MUT iv_polnoe_imja red=11/32 [mob_session_zel_pr, mob_session_krasny_pr, mob_tolko_prjamoj_zhurnal, mob_tolko_vlozhennyj_zhurnal, mob_granica_okna, chuzhaja_sessija, dom_zhurnal_v_passwd, dom_zhurnal_v_home, dom_dublikat_kornej, mob_granica_minuty, mob_svezhij_i_starshij]
   175 mob_session_zel_pr KRASNO … mob_facts=['  mob: ведёт сессия проекта a3ka/Complior-mob (журнал 5 мин назад) — станция поток не требует'] …
MUT vii_ignor_config red=1/32 ['chuzhaja_sessija']
```

- (i) Ложный факт без журнала красен во всех мирах без журнала бэкенда, на `mob_bez_sessii` в том числе.
- (ii) Печать без счёта красна.
- (iii) Две строки красны.
- (iv) `a3ka/Complior-mob` (форма родителя 05723f926) красна на каждом мире, где mob ведёт: frozen 175/2 п.4 держится дословно. В `chuzhaja_sessija` ту же мутацию ловит факт бэкенда `a3ka/Complior-back`.
- (v) Факт, без домысла. Профиль мира без `back.sessions` при свежем журнале (`json.dumps`-обёртка обнуляет `back.sessions` в профиле, мир прежний):

  ```
  175 chuzhaja_sessija KRASNO … back=['  СТОИТ ПОТОК бэкенд: … больше 20 мин; …'] summary=[…— 4…]/'…— 4…'
  MUT honest red=1/2 ['chuzhaja_sessija']        (mob_bez_sessii — ok)
  ```

  Честная production при пустом `back.sessions` печатает «СТОИТ ПОТОК бэкенд». Оракул это не принимает: в мире журнал есть, поэтому `back_age is None` ложно. «Пусто» молча не проходит.

  Оракул принимает «отсутствие строки» при свежем журнале. Это одна из четырёх форм слова владельца; ни одна клетка не требует присутствия факта (С-2).

Дополнительно — слепая зона по окну бэкенда (замер, не блок):

```
MUT vi_back_vechno_zhivoj red=0/32 []                 # proj_vedet бэкенда без окна
MUT vi_back_vechno_zhivoj red=1/1 ['rev_back_stary']  # свой мир back_age_s=2700 (только в scratch)
MUT honest red=1/1 ['rev_back_stary']                 # честная production на том же мире тоже красна
```

## 4. Прогоны (сырой вывод, rc из вывода)

```
$ bash scripts/run_ci_lane.sh check:tablo-demo-175-family-selftest
+ bash …/red_tablo_demo_175.sh --repo . && bash …/red_tablo_demo_175.sh --model && bash …/red_tablo_demo_175.sh --stabs
… (32 строки «175 <мир> ok rc=0»; CONTROL ×6 32/32 ok — дважды, в --model и --stabs; 33 строки «STAB … caught»)
замер: check:tablo-demo-175-family-selftest 1
lane rc=0
```

Каждый режим отдельно, счёт своей мерой (awk/grep по выводу, другой командой, чем у автора):

```
$ bash …/red_tablo_demo_175.sh --repo . | awk '{c[$3]++} END{…}'
repo ok 32
repo rc=0
$ bash …/red_tablo_demo_175.sh --model | grep CONTROL
175 CONTROL ctl-glob 32/32 ok
175 CONTROL ctl-fullpath 32/32 ok
175 CONTROL ctl-find 32/32 ok
175 CONTROL ctl-walk 32/32 ok
175 CONTROL ctl-backend-current 32/32 ok
175 CONTROL ctl-backend-omitted 32/32 ok
model rc=0
$ bash …/red_tablo_demo_175.sh --stabs | grep '^175 STAB' | awk '{c[$4]++} END{…}'
stab caught 33
stabs rc=0
$ bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --repo . | tail -4
SHORT_PROFILE renamed back OK name='Retitled-back'
SHORT_PROFILE repo-only-rename OK
OK short-profile-name
KLETKI 40 KRASNYH 0
w234 rc=0
```

- Стабы: 33 = 13 v1 + 17 v2/v3 + 3 миграционных. `ZHIV` — 0.
- W 234: каталог `vynos_znachenij_234/` дельтой не тронут (дифф — 2 файла 175).

## 5. Остатки контракта (НЕ ЗАЩИЩАЕТ frozen 175/2:57-60)

ОСТАТОК: К-1 (правдивость журнала, cognitive-only) — не укусил. Дельта не меняет меру доверия к журналу mob: `vedet_line`, шимы `getmtime`/`glob` и миры вне диффа. Журнал бэкенда — данные мира (`probe.py:265-266`, вне диффа).

ОСТАТОК: К-2 (одновременная работа станции и внешней сессии) — не укусил. Предшествование «в работе предметов — N» в production не тронуто (production вне дельты). Миры по-прежнему без предметов станции (`stationSessions: []`, git-шим `''`; `probe.py:287-299`).

ОСТАТОК: К-3 (намеренное демо без признаков, достоверность GitHub API) — не укусил. Фильтр v1 и 13 v1-мутантов вне диффа, A7 без изменений.

## Паразитная сложность (050)

| Артефакт | (1) свойство | (2) состояние | (3) файлы вместе | (4) глубина | (5) потребитель | Класс |
|---|---|---|---|---|---|---|
| `model.py` `BACK_PRINT`/`BACK_CURRENT`/`honest_backend_current`/`honest_backend_omitted` | двусторонность нового предиката A10': каждая допустимая форма (факт/простой, отсутствие) зелена честной записью (К-14) | нет; текстовая замена над `honest_v2` | model.py+probe.py, как до дельты (2) | 2 функции без аргументов, флагов, env | CONTROLS в `--model`/`--stabs`, CI-шаг | ESSENTIAL: без контролей предикат односторонний |
| `probe.py` `POTOK_BACK`, `LEGACY_BACK_FACT`, предикат строки бэкенда (:459-471) | слово владельца: четыре допустимые формы и счёт простоя | нет; выводится из мира в памяти | 2 | интерфейс не вырос | все клетки батареи | ESSENTIAL: проще не выразить «необязательна, но если есть — одна из форм» |
| `probe.py` профиль мира + `fake_open` + `patch.dict ORCH_TABLO_CONFIG` (:284-306, :415-416) | мир задаёт и журнал, и путь к нему; без этого `chuzhaja_sessija` судится профилем чекаута (`back.sessions: []`) | в памяти, виден в списке patches | 2 | новых флагов/env/rc нет, env подменяется только на время субъекта | все клетки; ловит «игнор конфига» (`vii_ignor_config`) | ESSENTIAL: временный файл-профиль ввёл бы файловое состояние, это не проще |
| 3 мутанта `backend_*` (:594-604) | Н-39: красное у каждого нового предиката | нет | 1 | — | `--stabs`, CI-шаг | ESSENTIAL |
| расширение `detail` (:479-481) | диагностика существующей строки KRASNO | нет | 1 | интерфейс не вырос | человек-читатель красного | не находка |

## Сверки

СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` станции не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`: `grep -cE 'ARCHITECTURE\.md|CODING-STANDARDS\.md' AGENTS.md` → 0, файлов нет (`ls` → No such file).

СВЕРКА-АРХИТЕКТУРЫ: н/п — у frozen 175/2 строки `АРХИТЕКТУРА` нет (`grep -n '^АРХИТЕКТУРА'` пуст), модель 188 станцией не объявлена, `bindings.json` нет, `tooling/checks/cli.js` в дереве нет. Размещение (семья фикстуры в своей зоне), зависимости (только stdlib: `io`, `json`, `unittest.mock`) и писатели (нет; проба ничего не пишет) не изменились. Долг не расширен.

ПРОВОДКА: канал `role=roles/orchestrator.md` (frozen 175/2:141-142) и CI-шаг `check:tablo-demo-175-family-selftest` (`registry/ci-steps.tsv:301`) дельтой не тронуты; шаг зелён (п.4).

## Советы (не блок)

С-1 (ОСТАТОК → очередь architect, testFinding=residual; К-09/К-14). Ветвь входа «журнал бэкенда старше окна» не задана ни одной клеткой, и оракул в ней неверен.
- Предикат допускает `СТОИТ ПОТОК бэкенд` только при `back_age is None` (`probe.py:468-470`).
- В мире `rev_back_stary` (`back_age_s=2700`, только в scratch) честная production красна: `MUT honest red=1/1`.
- Мутант «бэкенд без окна» (`vi_back_vechno_zhivoj`) зелен на всех 32 мирах.
- Это не ослабление: до миграции окно бэкенда 175 не судила вовсе, а семантика окна бэкенда — предмет 234. Production честна.
- Если владелец захочет, чтобы 175 держала окно бэкенда: условие простоя — `back_age is None or back_age > WINDOW_ARG*60`, плюс клетка со старым журналом бэкенда.

С-2 (остаток слова владельца, не дефект). Оракул 175 больше не доказывает присутствие строки бэкенда ни одной зелёной проверкой.
- `ctl-backend-omitted` 32/32 — табло без строки бэкенда проходит всю семью.
- Сценарий frozen 175/2:47 («строка бэкенда … остаются») текстом остаётся, а батареей больше не держится; frozen-текст по слову владельца не меняется.
- Наличие и форма строки бэкенда — теперь за W 234 (`stabs.tsv:12-13,18-21`, 40/40).
- Прежний факт `LEGACY_BACK_FACT` принимается в любом мире, даже при свежем журнале, без счёта. Это допустимо по слову владельца, но 175 не отличит табло, застрявшее на литерале наследия.

С-3 (наблюдение оркестратору). Счёты frozen 175/2:41-43 («клеток 26», «стабов 26 (13 v1 + 13 v2)») устарели ещё до этой дельты: у родителя 32 мира и 30 стабов. Дельта добавляет 3 стаба (итого 33) и 2 контроля (итого 6). Frozen-текст по слову владельца не трогается, поэтому это не находка к OBJECT. Расхождение «замороженный счёт против факта» стоит закрыть следующей версией контракта.

Находки оформлены в этом вердикте, а не отдельным `.review/`-файлом: задание ограничивает коммит одним файлом вердикта.

## Не проверено

- `scripts/check_zones.sh` не запускал: зона сверена построчно (п.1).
- Живой запуск `python3 ops/server/user/orch-tablo` не делал: production вне дельты, живой шов 234 судим отдельно (3d8096888).
- Скриншотов нет: экран не мобильный. sourceCanon не объявлен.

## Карта классов
К-01: н/п — суд реализации миграции оракула; контракт не менялся: git diff 3a44101a3 0d71db65a -- contracts/175-tablo-bez-demo.md rc 0 (пусто)
К-02: чисто — слово владельца R-0406: строка РАЗРЕШИЛ grep -nxF rc 0, дельта только fixtures/workshop_project/tablo_demo_175/ (diff --stat 2 файла); sourceCanon не объявлен
К-03: чисто — frozen 175/2 не тронут; mob-строка :26, PR-строки, харнесс вне диффа; мутант iv «a3ka/Complior-mob» red 11/32
К-04: чисто — git diff --name-only 3a44101a3 0d71db65a = 2 файла под ЗОНА architect frozen 175/2:67; author==committer architect; registry/.github diff rc 0
К-05: чисто — run_ci_lane check:tablo-demo-175-family-selftest rc 0; --repo rc 0; --model rc 0; --stabs rc 0; W234 --repo rc 0
К-06: н/п — дельта не вводит отказов среды; ветвь SUBJECT_ABSENT rc 2 вне диффа
К-07: чисто — оракул родителя 3a44101a3 против той же production: 32 KRASNO rc 1; оракул OBJECT: 32 ok rc 0; субъект — настоящий ops/server/user/orch-tablo через exec
К-08: чисто — backend_idle_not_counted/backend_fact_counted/backend_idle_bad_shape caught; свои i/ib/ii/iii red 31/32, iiib 32/32, iv 11/32, vii 1/32
К-09: чисто — четыре допустимые формы покрыты (legacy 4×32, current 32, omitted 32, fact @ chuzhaja_sessija); ветвь «журнал бэкенда старше окна» без клетки — ОСТАТОК С-1
К-10: чисто — судится полный вывод: все строки с префиксами бэкенда (≤1), точный N факта, последняя строка == итог
К-11: чисто — профиль мира строится в памяти проверяющего из констант probe, ambient ORCH_TABLO_CONFIG перекрыт; vii_ignor_config red 1/32
К-12: н/п — формат строк задан frozen-текстом и 234, внешнего валидатора нет
К-13: н/п — секретов дельта не читает и не печатает
К-14: чисто — ctl-backend-current 32/32 и ctl-backend-omitted 32/32; ложный красный вне клеток (stale-бэкенд) — ОСТАТОК С-1
К-15: чисто — своя мера awk/grep: repo ok 32, CONTROL 6×32/32, stab caught 33, W234 KLETKI 40 KRASNYH 0, numstat 24/0 и 67/5
К-16: чисто — класс риска обычный (frozen 175/2:4); ОСТАТОК К-1…К-3 не укусили
К-17: н/п — станция не объявляет модель 188

## Проверка карты и доставка

```
$ bash -c 'source scripts/lib_karta_sdachi.sh; karta_stroki "$(cat verdicts/review/contracts-175-impl-v4.md)"'
К-01 н/п|К-02 чисто|К-03 чисто|К-04 чисто|К-05 чисто|К-06 н/п|К-07 чисто|К-08 чисто|К-09 чисто|К-10 чисто|К-11 чисто|К-12 н/п|К-13 н/п|К-14 чисто|К-15 чисто|К-16 чисто|К-17 н/п
karta_stroki rc=0
$ bash scripts/check_verdict_karta.sh . verdicts/review/contracts-175-impl-v4.md
ОТКАЗ: путь вердикта вне грамматики verdicts/critic/…: verdicts/review/contracts-175-impl-v4.md
check_verdict_karta rc=1
$ bash scripts/pre_judge.sh verdict --repo <копия> --file <копия>/verdicts/review/contracts-175-impl-v4.md
VERDICT_BRANCH=wip/175/reviewer
pre_judge rc=0
```

Отказ `check_verdict_karta` — замер: дверь знает только путь critic. Путь не правился (как у 3d8096888 и 3229c1bb4). Грамматику карты проверил той же библиотекой напрямую: rc 0, 17 строк.

Модель-факт дописывает оркестратор.
