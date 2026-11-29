accept
OBJECT=62b480d54dae7c1d74dd3afab886f6ef8237f70c
СУД: repo=dev-harness; предмет=228; фаза=реализация; роль=reviewer; вызов=3 (финальный, узкий; слово владельца R-0240 + R-0242; SANKCIJA 14:11:05Z); модель-план=anthropic/claude-opus-5-5; сессия=Rev228c; предыдущие=verdicts/review/contracts-228-impl-v2.md, verdicts/adversary/contracts-228-impl-v4.md; класс риска=рисковый

# Вердикт reviewer по реализации контракта 228 (Ш-3), вызов 3: финальный, узкий

Итог: **accept**. Блоков 0, советов 2 (С-1, С-2). Оба совета вне OBJECT: CI main и вес шага. Находки: `.review/2026-11-29-2283.md`. Прежний `.review/2026-11-29-02.md` сверен и закрыт (`status: done`): С-1 и С-4 исполнены телом ленд-merge 9f2a04261, С-5 закрыт по существу дельтой 228i.

Область — та, что назначили арбитраж Arb228 (`a6b7a1e4f:verdicts/arbitration/predmet-228-232-granica-obekta.md`, §Исполнение/2) и R-0240/R-0242:
- исполнение решения арбитра (К-08);
- дельта R-0242;
- зависимый регресс;
- CI;
- финальная связка подписей.

Полного нового исследования неизменённых поверхностей я не делал.

Копия судьи: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t2ad3059bd/m`.
```
git switch -C wip/228/reviewer 62b480d54dae7c1d74dd3afab886f6ef8237f70c && git rev-parse HEAD   rc=0
  → 62b480d54dae7c1d74dd3afab886f6ef8237f70c;  git status --short | wc -l → 0;  git --version → 2.43.0
```
- Scratch и TMPDIR: `<копия>/tmp/rev228c`, каталог под `.gitignore:20 tmp/`.
- Pinned shellcheck: `/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck`. Python: `VALIDATE_STD_PYTHON=/usr/bin/python3`.
- Git-эксперименты шли только в одноразовых клонах со своим `.git`: `git clone --no-hardlinks`, `tmp/rev228c/{r242,r242e,pre,worlds/*}`.
- `GIT_DIR`/`GIT_WORK_TREE` на основной репозиторий не использовал. push не делал. WORKTREE задания — только адрес доставки.
- Контракт: `frozen/contracts/228/2^{commit}` = f59eb0fb06ef. `git diff --quiet frozen/contracts/228/2^{commit} 62b480d54 -- contracts/228-sh3-owner-overrides.md` → rc 0: контракт не тронут.

## НАХОДКИ

Блоков нет.

- **С-1 (совет; CI; заявленное = сделанному; вне OBJECT).** Предпосылка «check:charter на merge 349d358c8 исправляется этой дельтой» верна наполовину.
  - Живой CI main ccf5a7df2 (legkij, job 141338180362) печатает две строки FAIL на 349d358c:
    - носитель `registry/owner-overrides.tsv`;
    - `contracts/193-svyazka-sdatochnyj-list.md`.
  - Дельта снимает только первую строку (мера ниже, §R-0242). Вторая — законный отказ по И5, а не ложное срабатывание: first-parent diff 193 непуст (+26), санкция R-0168 лежит в коммите ветки da3073572, в теле merge её нет.
  - После ленда 228 legkij/check:charter на main останется красным. Нужен отдельный маршрут владельца.
- **С-2 (совет; CI-вес).** Вес 210 / замер 192 сняты при 144 клетках, теперь клеток 153. Живой CI main: `замер: check:owner-overrides-228-family-selftest 168`. Моя последовательная сумма на OBJECT — 305 с, под нагрузкой соседей, это не CI-замер.
  - `check_ci_weights` rc 0. Timeout lane — 30 мин (`.github/workflows/ci.yml:227`).
  - Совет: перемерить после первого CI-прогона с 153 клетками.

## (1) Область правки, авторы, атомарность

`git log --format='%h %an <%ae> %s' ccf5a7df2..62b480d54`; `git diff --stat ccf5a7df2 62b480d54`; `git diff --name-only … | grep -v -c '^fixtures/workshop_project/owner_overrides_228/'` → 1 (это `scripts/check_charter.sh`).

| коммит | автор | пути | ЗОНА контракта |
| --- | --- | --- | --- |
| 7f56322e5 | architect | `fixtures/workshop_project/owner_overrides_228/` (build.py, probe.py, carrier_git.py, production_mutations.py, stabs/mutations.json, source.json, SDACHA.md) | architect — в зоне |
| 3b2e5c0ec | architect | та же семья | architect — в зоне |
| 62b480d54 | implementer | `scripts/check_charter.sh` | implementer — в зоне |

- Итого 8 файлов, +444/−16. Прочих путей 0: registry/, .github/, contracts/, roles/, AGENTS.md не тронуты. `git diff --stat ccf5a7df2 62b480d54 -- registry .github | wc -l` → 0.
- Порядок верный: architect (красные клетки) идёт раньше implementer. Каждый коммит ссылается на предмет и на К-08 или R-0242.
- **Production ровно +22/−0** (`tmp/rev228c/refeq.py`): `ADDED 22 REMOVED 0 COMMENT 15 CODE 7`.
- 7 строк кода (`check_charter.sh:878-884`, `case "$(g show -s --format=%P …)" … esac`) побайтово совпадают с блоком reference в `build.py`: `CODE_BLOCK_IN_REFERENCE True OCCURRENCES 1`, в production 1 вхождение.
- Implementer файлов батареи не трогал, architect не трогал production.

## (2) Неподгонка проверок под код

- `git diff --stat 6f3bc8aa6 ccf5a7df2 -- fixtures/workshop_project/owner_overrides_228 scripts/check_charter.sh scripts/lib_owner.sh` → пусто. Между объектом Rev228b и базой семья и дверь не менялись, так что вся проверка сводится к дельте.
- **Удалённые строки дельты** (`git diff -U0 … | grep '^-'`) — все 16 разобраны:
  - абзац SDACHA «С-3 оставлен остатком» — заменён фактом;
  - старая строка reference-перечня — заменена rc-capture и SHA-case;
  - сигнатуры `run`/`cli` — добавлен `env=`;
  - `merge_carrier` — проверка HEAD и байтов реестра теперь после КАЖДОГО режима, то есть строже;
  - строка печати ZELENO — к ней добавлен detail;
  - census в `source.json`;
  - `old` у двух стабов (`authority-skip`, `carrier-log-patch`) — якорь поменялся вслед за reference (`2>/dev/null`), **списки `cells` у них не изменились**.
- Своя мера (`tmp/rev228c/count.py`, JSON + AST, не `--catalog`):
```
6f3bc8aa6 STABS 54 BINDINGS 127 NEWDICTS {}
ccf5a7df2 STABS 54 BINDINGS 127 NEWDICTS {}
62b480d54 STABS 59 BINDINGS 137 NEWDICTS {'SECOND_PARENT_CASES': 4, 'CARRIER_FAULTS': 5}
  REMOVED_STABS []      (связи прежних 54 стабов — ни одна не изменена: CHANGED_BINDINGS нет)
  NEW_STABS carrier-log-rc-off[2], carrier-log-sha-off[3], carrier-first-parent-filter-off[2],
            carrier-first-parent-filter-all-merges[1], carrier-first-parent-history-only[2]
```
  Это 144 + 9 = 153 клетки, 54 + 5 = 59 стабов, 127 + 10 = 137 связей. Совпадает с `KLETKI=153` моего `--repo .`, с `--catalog` и с заявлениями SDACHA 228j и Adv228d.
- Вывод: старые ожидания не ослаблены. Новые клетки сравнивают FAIL побайтово, ожидания сняты до вызова субъекта. Нецелевая инъекция даёт rc 2 (`CARRIER_INJECTION_NOT_TARGETED`), а не поимку.

## (3) Мои прогоны на OBJECT (сырой вывод, свой rc)

`W=fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh`; runner `tmp/rev228c/runall.py`, полные логи лежат в `tmp/rev228c/logs/`.
```
W --repo .      RC=0  KLETKI=153 ZELENYE=153 KRASNYE=0                              (77 c)
W --model       RC=0  KLETKI=153 ZELENYE=153 KRASNYE=0
                HISTORICAL_SNAPSHOT complete=false REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312 MISMATCHES=0
                SNAPSHOT_CELLS=9 SNAPSHOT_STABS=6 ZHIVYH=0; HISTORICAL_POLICY_CELLS=5 KRASNYE=0   (66 c)
W --stabs       RC=0  STABS=59 BINDINGS=137 ZHIVYH=0; SNAPSHOT ZHIVYH=0; HISTORICAL_STABS=4 BINDINGS=4 ZHIVYH=0  (133 c)
W --catalog     RC=0  CELLS=153 STABS=59 BINDINGS=137 ROWS=148 MATRIX=586          (<1 c)
W --parsing     RC=0  БАТАРЕЯ owner228: итог 4/4 классов закрыто                    (28 c)
W --sintaksis   RC=0  SYNTAX rc=0                                                   (1 c)
```
`KRASNO snapshot 023f7daf… check_charter` — намеренный отрицательный контроль снимка, а не красная клетка.

**Зависимый регресс и CI-проверки:**
```
bash fixtures/workshop_project/okno_zamorozki_200/red_okno_zamorozki_200.sh --repo .             RC=0  клеток 11, красных 0, зелёных 11
bash fixtures/workshop_project/check_zones_incr_207/red_check_zones_incr_207.sh --repo .         RC=0  KLETKI=50 ZELENYE=50 KRASNYE=0
bash fixtures/workshop_project/incr_pustoe_okno_217/red_incr_pustoe_okno_217.sh --repo .         RC=0  KLETKI=41 ZELENYE=41 KRASNYE=0
bash fixtures/workshop_project/charter_tekst_do_tega_210/red_charter_tekst_do_tega_210.sh --repo . RC=0  ИТОГ 210: KLETKI=342 ZELENYE=342 KRASNYE=0
bash scripts/gen_ci_steps.sh --check                                                             RC=0
bash scripts/check_ci_weights.sh                                                                 RC=0  ok: веса по замеру: 142 ключей
bash scripts/check_provodka.sh . contracts/228-sh3-owner-overrides.md                            RC=0
```

## (4) Красное предъявлено: К-08 и R-0242

**Клетки R-0242 против production до Impl228e.** Одноразовый клон `tmp/rev228c/pre` на 3b2e5c0ec: батарея OBJECT, дверь без фильтра.
```
--repo pre --cell merge-second-parent-only                    RC=1 KRASNO  raw_rc 1  FAIL … registry/owner-overrides.tsv в b1e079b7
--repo .   --cell merge-second-parent-only                    RC=0 ZELENO  raw_rc 0
--repo pre --cell merge-second-parent-only-oracle             RC=1 KRASNO  raw_rc 1  (тот же FAIL)
--repo .   --cell merge-second-parent-only-oracle             RC=0 ZELENO  raw_rc 0
--repo pre|. --cell merge-second-parent-only-side-denied[-oracle]  RC=0 ZELENO на обоих: raw_rc 1, FAIL … в 2c8a3810 (side, не merge)
--repo pre|. --cell merge-branch-only-carrier                 RC=0 ZELENO на обоих (контроль суда merge-дельты)
```
**Production-мутант (своя мера, самый тонкий стаб).** Команда: `python3 fixtures/workshop_project/owner_overrides_228/production_mutations.py --mutation carrier-first-parent-history-only`.
```
production_mutations.py rc=0 (собственный clone --no-hardlinks, полный W --repo <клон-мутанта>)
  KLETKI=153 ZELENYE=149 KRASNYE=4
  PRODUCTION_MUTATION=carrier-first-parent-history-only ANCHORS=1 RAW_RC=1
    RED=[merge-branch-only-carrier, merge-second-parent-only-side-denied, merge-second-parent-only-side-denied-oracle, authority-self-permit-merge]
    MATCH=1  (side-denied: raw_rc 0 вместо обязательного 1 — пропуск side пойман по имени клетки)
```
Остальные четыре production-мутанта (`carrier-log-rc-off`, `carrier-log-sha-off`, `carrier-first-parent-filter-off`, `carrier-first-parent-filter-all-merges`) предъявил Adv228d: 5/5 пойманы. Красное первого из них, `filter-off`, я повторил выше: на 3b2e5c0ec production равен мутанту без фильтра. Связи всех пяти стабов предъявляет мой `W --stabs`: ZHIVYH=0 из 137.

**К-08 (Arb228 §Исполнение/1) исполнен.**
- Reference `build.py` несёт rc-capture, `if owner_log_rc`, SHA-case и first-parent фильтр — тот же протокол, что в production.
- Пять адресных клеток `carrier-log-rc-1/-rc-127/-junk/-crlf/-nonhex`, в обоих режимах. Shim `carrier_git.py` попадает ровно в один argv перечисления, остальные вызовы исполняет настоящий Git. Трасса требует ровно одного попадания, `malformed_body_reads` равно 0.
- Стабы `carrier-log-rc-off` и `carrier-log-sha-off`.
- Честные соседи linear/merge-sanctioned зелёны.
- Абзац SDACHA исправлен.
- Отдельного ремонта production для К-08 не было, как и требовал арбитр. Production-дельта — только R-0242.

## (5) R-0242: реальное ложное срабатывание и атака обхода

**Реальный пример.** Одноразовый клон `tmp/rev228c/r242` на ccf5a7df2:
```
git log --format=%H -s --no-renames --diff-merges=first-parent ustav/1..HEAD -- registry/owner-overrides.tsv
  → 349d358c8f139acdf8c6013cd385b6e8d3143eb8, 9f2a04261fac19cdda1d7c7b8ee3e487384f9529, 2e8a537dbbf153e5e820eca86ffa1d5e4172e977
git diff --quiet 349d358c8^1 349d358c8 -- registry/owner-overrides.tsv   rc=0 (пусто);   … ^2 …  rc=1
```
Тот же клон, в среде как у CI: `tmp/rev228c/r242e`, `env_restore.py`, `RESTORED_ANNOTATED 380`, живой bare origin. `bash <дверь> tmp/rev228c/r242e`, быстрый режим:
```
OBJECT door  rc=1  FAIL … contracts/193-svyazka-sdatochnyj-list.md в 349d358c …          «с разрешения: 639» из 640
BASE door    rc=1  FAIL … registry/owner-overrides.tsv в 349d358c
                   FAIL … contracts/193-svyazka-sdatochnyj-list.md в 349d358c …          «с разрешения: 639» из 640
```
Без восстановления тегов и origin (`tmp/rev228c/r242`) у обеих дверей одинаково ещё 9 строк FAIL по contracts/*.md. Это артефакт среды изолированной копии, разобранный Rev228b. Носитель среди них есть только у BASE.
- Ложное срабатывание носителя снято. Строка по 193 совпадает с живым CI и вне 228 (С-1).
- `--oracle` на полной истории не гонял: Rev228b показал, что за 600 с он не укладывается. Фильтр стоит в общем для обоих режимов цикле (`check_charter.sh:851-888`, до `if [ "$ORACLE" = "1" ]`), а клетки `*-oracle` проверяют `--oracle` на мирах.

**Своя атака на обход** (`tmp/rev228c/attack.py`, собственные миры, `git merge` по-настоящему). Двери: OBJECT и BASE (ccf5a7df2), обе в обоих режимах. Все 4 прогона каждого мира дали одинаковый rc. FAIL_on — у какого коммита отказ.
```
reverse-merge-hide            (X без санкции на ветке, затем merge main в неё: X = ^1, diff^1 пуст; main ff)
     enumerated=[M,X]  OBJECT rc=1 FAIL_on=[X]      BASE rc=1 FAIL_on=[M,X]
ours-sanctioned-side          (side S с санкцией, merge -s ours без санкции, diff^1 пуст)
     enumerated=[M,S]  OBJECT rc=0 FAIL_on=[]       BASE rc=1 FAIL_on=[M]      ← ложный отказ базы снят
side-unsanctioned-taken       (side X без санкции, merge берёт X, diff^1 непуст, merge без санкции)
     enumerated=[M,X]  OBJECT rc=1 FAIL_on=[M,X]    BASE rc=1 FAIL_on=[M,X]
side-unsanctioned-taken-merge-approved  (то же, merge с санкцией)
     enumerated=[M,X]  OBJECT rc=1 FAIL_on=[X]      BASE rc=1 FAIL_on=[X]      ← санкция merge не покрывает side
same-change-both-lines        (S с санкцией на main и X без санкции на side вносят одинаковый блоб)
     enumerated=[S,X]  OBJECT rc=1 FAIL_on=[X]      BASE rc=1 FAIL_on=[X]
octopus-ours-unsanctioned-side (3 родителя, -s ours, merge с санкцией, side1 X без санкции)
     enumerated=[M,X]  OBJECT rc=1 FAIL_on=[X]      BASE rc=1 FAIL_on=[X]
```
**Вывод: обхода нет.**
- Пропускается только merge, у которого блоб носителя равен блобу ^1. Такой merge ничего не вносит в first-parent линию.
- По индукции по ^1-цепи любое фактическое изменение носителя в HEAD внесено одним из двух:
  - не-merge коммитом, который перечислен и судится;
  - merge с непустым diff против ^1, который судится своей строкой, как раньше.
- Коммиты побочных веток по-прежнему перечисляются и судятся сами, в том числе за пустым first-parent diff (reverse-merge-hide, octopus).
- Направление при отказе Git сохранено. `diff --quiet` с rc>1 и пустой `%P` (сбой `git show`) не пропускают merge, а отправляют его в суд. Инъекцию `diff` rc 2 показал Adv228d (`tmp/adv228d/diff_probe.py`, CLI [1,1]). Отдельной ветви кода у этого исхода нет: пропуск даёт только rc 0.

## (6) CI

- `registry/ci-steps.tsv:343`, шаг `check:owner-overrides-228-family-selftest`, вес 210. Шаг вызывает `--repo .`, `--model`, `--stabs`, `--catalog`, `--parsing` и `--sintaksis` с pinned shellcheck 0.11.0 — все шесть режимов, которыми `probe.py:943-1008` гейтит.
- Ручные режимы `--historical`/`--capture` и `production_mutations.py` в CI не входят. Так было и раньше; для этих режимов это задумано.
- `registry/ci-zamery.tsv:145` = `210 192 0`. Ключ есть в lane l6 `.github/workflows/ci.yml:282`. `gen_ci_steps --check` rc 0.
- **На OBJECT CI не запускался:** `gh api repos/a3ka/dev-harness/commits/62b480d5…/check-runs` → `total_count 0`, PR нет. Поэтому CI на OBJECT — NOT_RUN. Эквивалент шага я прогнал сам, все шесть режимов rc 0 (§3).
- **Живой CI main ccf5a7df2**, для отнесения причин:
  - `ci (l6 …owner-overrides-228…)` success, `замер … 168`;
  - `legkij` failure — `check:charter` rc 1, две строки, см. С-1;
  - `obshchij` failure: (а) `И0б/check_charter … incr: check_charter судит 349d358c..ccf5a7df` из-за строки носителя — её снимает эта дельта; (б) Г11-PR (083) — известная причина m2923.

## (7) Финальная связка подписей

Хронология на одном OBJECT:
- Adv228c FAIL v3 (`9a9c5830e`, К-08) на 6f3bc8aa6;
- Arb228 (`a6b7a1e4f`): К-08 — блок, исправлять клеткой; на конечном OBJECT нужны узкие Adv4 и затем Rev3;
- R-0240 + R-0242 и SANKCIJA 14:11:05Z;
- Adv228d accept (`522418914:verdicts/adversary/contracts-228-impl-v4.md`, `OBJECT=62b480d54dae7c1d74dd3afab886f6ef8237f70c`);
- этот вызов на **том же** OBJECT.

Порядок adversary → reviewer соблюдён. Прежние вердикты сохраняются историей:
- Rev228 v1 FAIL — `archive/228/reviewer-v1-fail-5459cfc91a`;
- Rev228b v2 accept — `d339bb4de`, OBJECT 6f3bc8aa6;
- Adv228c v3 FAIL — `9a9c5830e`.

Этот вердикт их не переписывает. Accept Rev228b относится к 6f3bc8aa6 и на OBJECT не переносится; финальная подпись reviewer для OBJECT — этот файл. done 228 я не запускал, публикацию не разрешаю. Фактическую модель и трассу независимости сверяет оркестратор.

## ОСТАТОК (контракт 192), по дельте

- ОСТАТОК: К-1 (подделка строки владельца при общем uid, компрометация Git/PATH/установки) — не укусил. Дельта не вносит новых строк `РАЗРЕШИЛ-ВЛАДЕЛЕЦ` вне миров probe.py. Shim `carrier_git.py` — средство измерения в мире фикстуры, а не путь в production (`check_charter.sh:851-888` вызывает только `g` = `git -C "$ROOT"`).
- ОСТАТОК: К-2 (семантически неверное новое owner-решение) — не укусил. `registry/owner-overrides.tsv` дельтой не тронут.
- ОСТАТОК: К-3 (новые классы исключений вне ключей) — не укусил. Новых вызовов `owner_override_has` и новых ключей нет. Фильтр R-0242 — суждение о дельте носителя, а не новый класс исключения: он не читает реестр.
- ОСТАТОК: К-4 (живой исторический CLI-паритет; ловец — reviewer, полный diff production) — не укусил. Полный diff production — 22 строки, `check_charter.sh:863-884`, прочитан целиком. Решений по grant-строкам он не меняет. `--model`: 78 SHA, MISMATCHES=0. Ручной `--historical` не гонял.

## СВЕРКА-СТАНДАРТОВ

`docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` в станции отсутствуют (`ls` → No such file), AGENTS.md их не объявляет — сверять не с чем. Стиль правки я сверил с соседним кодом того же цикла. Это `case`/`continue` до `razreshil` и шаблон «только rc 0 снимает суд», как в `charter_frozen_publication`-ветви `:949` (`publication_rc`). Соответствует.

## СВЕРКА-АРХИТЕКТУРЫ

Контракт: «АРХИТЕКТУРА: не применимо — станционные двери, продуктовой модели 188 нет».
- Размещение: правка внутри существующего цикла носителя, новых файлов в production нет.
- Новых зависимостей, писателей и операций нет. Чтения `git show -s` и `git diff --quiet` идут через тот же `g`. `bindings.json` не затронут.
- Долг не расширен. Diff модели 188 — уровня L нет.

## ПРОВОДКА (038) и паразитная сложность (050) — новые и раздутые артефакты дельты

- **ПРОВОДКА.** Guard — `red_owner_overrides_228.sh`, барьер именно этого предмета. Он подключён шагом CI со всеми шестью режимами. `check_provodka` rc 0.
- **Фильтр first-parent в `check_charter.sh:878-884` — ESSENTIAL.**
  - (1) Свойство: И5 требует санкции у фактической дельты носителя. Merge без дельты против ^1 — не носитель, а R-0242 снимает ложный отказ.
  - (2) Нового состояния нет.
  - (3) При правке меняются вместе reference `build.py` и 3 стаба, как у прочих операций цикла. Число мест не выросло.
  - (4) Интерфейс не изменился: аргументы, флаги и env те же.
  - (5) Потребители — 4 клетки `merge-second-parent-only*` и `merge-branch-only-carrier`. Более простая форма, `--first-parent` в перечне, теряет суд коммитов side: её ловит `carrier-first-parent-history-only`, см. SDACHA 228j.
- **Клетки `carrier-log-*` и `second_parent_carrier` в probe.py — ESSENTIAL.**
  - (1) Arb228 §Исполнение/1 и R-0242.
  - (2) Состояние — миры во временном каталоге, явно.
  - (3) Одна функция на семью.
  - (4) Узкий интерфейс.
  - (5) Потребители — `--repo`/`--model`/`--stabs` в CI.
- **`carrier_git.py` — ESSENTIAL.**
  - (1) Arb228 требует отказ «только перечисления». Без шва этот отказ не наблюдаем.
  - (2) Состояние — `OWNER_228_GIT_INJECTION` (config/trace) только внутри клетки. Это явно: попадание проверяется трассой.
  - (3) Связанное место одно.
  - (4) Глубина: точное равенство argv, всё прочее — `exec` настоящего Git.
  - (5) Повторяет идею 992-инъекций, но адресует argv, которого у 992 нет (Arb228, «992 … не готовый ловец»).
- **`production_mutations.py` — ESSENTIAL, ручной.**
  - (1) Arb228: «Отдельно предъявить красноту … через `W --repo <копия-мутанта>`: зелень только reference-стабов недостаточна».
  - (2) Клоны во временном каталоге.
  - (4) Два флага: `--reference`, `--mutation`.
  - (5) Потребитель — свидетельство судей (Adv228d и этот вердикт). Не CI-шаг, как и заявлено в SDACHA. Мутации берёт из того же `stabs/mutations.json`, второй грамматики нет.
- **5 стабов — ESSENTIAL.** Каждый адресует одну ветвь reference, связи предъявлены `--stabs`.
