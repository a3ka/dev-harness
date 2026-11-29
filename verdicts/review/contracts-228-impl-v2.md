accept
OBJECT=6f3bc8aa6748c417d75b694e8fa83a6dd45822c5
СУД: repo=dev-harness; предмет=228; фаза=реализация; роль=reviewer; вызов=2 (исправительный scoped); модель-план=anthropic/claude-opus-5-5; сессия=Rev228b; предыдущий=verdicts/review/contracts-228-impl-v1.md

# Вердикт reviewer по реализации контракта 228 (Ш-3), вызов 2: исправительный, scoped

Итог: **accept** — 0 блоков, 3 совета (С-1, С-4, С-5). С-4 — условие ленда. Находки: `.review/2026-11-29-02.md`.
Прежний вердикт: `verdicts/review/contracts-228-impl-v1.md` на ветке `archive/228/reviewer-v1-fail-5459cfc91a` (5459cfc91a79b22ffde0556e939e90bf654f9c44). Он был FAIL на 732e9db9a, блоки Б-1 и Б-2.

Копия судьи: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tfe2b61542/m`.
```
git switch -C wip/228/reviewer 6f3bc8aa6748c417d75b694e8fa83a6dd45822c5   rc=0
git rev-parse HEAD → 6f3bc8aa6748c417d75b694e8fa83a6dd45822c5;  git status --short | wc -l → 0;  git --version → 2.43.0
```
- Scratch и TMPDIR: `tmp/rev228b` внутри копии (каталог в .gitignore).
- Pinned shellcheck: `/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck`, читается.
- Git-эксперименты я делал только в одноразовых клонах со своим `.git`: `tmp/rev228b/{pre,land,land2,land3,envx/env}`, `git clone --no-hardlinks`. GIT_DIR и GIT_WORK_TREE на основной .git не использовал. push не делал.
- Контракт: `frozen/contracts/228/2^{commit}:contracts/228-sh3-owner-overrides.md`.
- Scope: дельта `732e9db9a..6f3bc8aa6`. Неизменённые поверхности заново не исследовал.

## (1) Область правки, авторы, атомарность

`git log --oneline 732e9db9a..HEAD`; `git show -s --format='%an %ae'`; `git diff-tree --name-only -r`:

| коммит | автор | пути | ЗОНА контракта |
| --- | --- | --- | --- |
| 0c199dc9c | architect | fixtures/workshop_project/owner_overrides_228/{SDACHA.md,build.py,probe.py,source.json,stabs/mutations.json} | architect — в зоне |
| a2227996c | implementer | scripts/check_charter.sh | implementer — в зоне |
| 6f3bc8aa6 | orchestrator | .github/workflows/ci.yml, registry/ci-steps.tsv, registry/ci-zamery.tsv | orchestrator — в зоне |

- 9 файлов, +128/−22.
- Каждая роль внесла один коммит со ссылкой на предмет и находку (Б-1 / Б-2 Rev228).
- Порядок верный: architect (красные клетки) идёт раньше implementer.
- Implementer файлов батареи не трогал. Architect не трогал production.
- Норма, контракт, AGENTS.md и roles/ не тронуты.

## (2) Мои прогоны на OBJECT (сырой вывод, свой rc)

`W=fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh`, `TMPDIR=<копия>/tmp/rev228b`, `VALIDATE_STD_SHELLCHECK=<pinned 0.11.0>`.
```
W --repo .      RC=0  KLETKI=144 ZELENYE=144 KRASNYE=0                     (51.7 c)
W --model       RC=0  KLETKI=144 ZELENYE=144 KRASNYE=0
                HISTORICAL_SNAPSHOT complete=false REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312 MISMATCHES=0
                SNAPSHOT_CELLS=9 SNAPSHOT_STABS=6 ZHIVYH=0; HISTORICAL_POLICY_CELLS=5 KRASNYE=0     (47 c)
W --stabs       RC=0  STABS=54 BINDINGS=127 ZHIVYH=0; SNAPSHOT ZHIVYH=0; HISTORICAL_STABS=4 BINDINGS=4 ZHIVYH=0   (80 c)
W --catalog     RC=0  CELLS=144 STABS=54 BINDINGS=127 ROWS=148 MATRIX=586  (<1 c)
W --parsing     RC=0  БАТАРЕЯ owner228: итог 4/4 классов закрыто            (14 c)
W --sintaksis   RC=0  SYNTAX rc=0                                          (<1 c)
bash fixtures/workshop_project/charter_tekst_do_tega_210/red_charter_tekst_do_tega_210.sh --repo .
                RC=0  ИТОГ 210: KLETKI=342 ZELENYE=342 KRASNYE=0           (49 c)
bash fixtures/workshop_project/okno_zamorozki_200/red_okno_zamorozki_200.sh       RC=0  клеток 11, красных 0
bash fixtures/workshop_project/incr_pustoe_okno_217/red_incr_pustoe_okno_217.sh --repo .   RC=0  KLETKI=41 ZELENYE=41 KRASNYE=0
bash scripts/gen_ci_steps.sh --check                                    rc=0
bash scripts/check_ci_weights.sh                                        rc=0  ok: веса по замеру: 142 ключей
bash scripts/check_provodka.sh . contracts/228-sh3-owner-overrides.md   rc=0
```
- `KRASNO snapshot …` в `--model` и `--stabs` — намеренный негативный контроль снимка. Снимок даёт ZHIVYH=0.
- Семью 207 (check_zones) я не гонял: дельта check_zones не меняет.

**Своя мера (B2d), отдельной командой от `--catalog`.** Python-счёт по `stabs/mutations.json`: на OBJECT стабов 54, связей 127; на 732e9db9a — 53 и 121.
- Прирост: стабов +1 (`carrier-log-patch`), связей +6: `carrier-log-patch` +3, `authority-body-off` +2, `authority-skip` +1.
- Клетки: 141 + 3 новые = 144. Совпадает с `KLETKI` моего прогона `--repo .`.
- Заявления «144 клетки, 54 стаба, 127 связей» в 0c199dc9c и 6f3bc8aa6 подтверждены.

## (А) Б-1 выражен чисто, стаб адресен

**Клетки, `probe.py:293-336` и `:376-421`.**
- `carrier_diagnostics` пропускает в stderr только строки `  ok   `, `  FAIL ` и итог `уставных документов:`. Строки `fatal:` и patch-мусор запрещены.
- Отрицательный исход проверяется побайтовым равенством перечня FAIL ожидаемой строке, которая собрана до вызова.
- Прежний обход в `authority-self-permit-merge` («rc stays 1 even on production (diff noise …)») удалён. Клетка теперь требует ровно два канонических отказа на offender: от цикла носителя и от MD-прохода с пояснением грамматики. Мусор не допускается.
- Новые клетки:
  - `merge-sanctioned-carrier` — санкция и в side, и в merge → rc 0;
  - `merge-branch-only-carrier` — санкция только в side → rc 1 с одной строкой SHA8 merge;
  - `linear-sanctioned-carrier` — без merge → rc 0.
- Каждая клетка гоняется в обоих режимах и проверяет, что родители merge — `[parent, branch]`.

**Красное против сломанной реализации.** Батарею OBJECT я гонял против production 732e9db9a: клон `tmp/rev228b/pre` и клетки по одной через `--cell`.
```
--repo tmp/rev228b/pre --cell merge-sanctioned-carrier     RC=1 KRASNO (fatal: ambiguous argument 'diff --git a/registry/…')
--repo .               --cell merge-sanctioned-carrier     RC=0 ZELENO
--repo tmp/rev228b/pre --cell merge-branch-only-carrier    RC=1 KRASNO        | --repo . RC=0 ZELENO
--repo tmp/rev228b/pre --cell authority-self-permit-merge  RC=1 KRASNO        | --repo . RC=0 ZELENO
--repo tmp/rev228b/pre --cell linear-sanctioned-carrier    RC=0 ZELENO        | --repo . RC=0 ZELENO  (контроль)
```

**Адресность стаба (своя мера).** Скрипт `tmp/rev228b/stab_check.py` сначала гоняет честный reference на связанных клетках. Затем применяет мутацию и гоняет все клетки `merge-/linear-/authority*/delete*/check_charter*`.
```
STAB carrier-log-patch occurrences_in_reference=1  HONEST all True
  CAUGHT_BY ['authority-self-permit-merge', 'merge-branch-only-carrier', 'merge-sanctioned-carrier']  DECLARED_NOT_CAUGHT []
STAB authority-body-off  occurrences=1  HONEST all True  DECLARED_NOT_CAUGHT []  (ловят также authority-add-allowed, delete-allowed, …)
STAB authority-skip      occurrences=1  HONEST all True  DECLARED_NOT_CAUGHT []
```
- `carrier-log-patch` ловят ровно три merge-клетки и никакие другие.
- Мутация убирает только `--no-patch` из единственного вызова и возвращает дефект 732e9db9a.
- Н-39 соблюдён: стабы привязаны к ветвям кода reference (`build.py:91`), а не к прозе контракта.
- Reference (`--no-patch`) и production (`-s`) различаются текстом, но не исходом: на git 2.43 все 144 клетки зелёные и на модели, и на `--repo .`.

## (Б) Production `scripts/check_charter.sh:838-866` (a2227996c)

Правка: `g log --format=%H -s --no-renames --diff-merges=first-parent ustav/1..HEAD -- registry/owner-overrides.tsv 2>/dev/null`, `|| owner_log_rc=$?`.
- Если rc≠0 — именованный `bad`.
- Каждая строка проходит проверку `40:*|64:*` и hex, как в быстром режиме `:1015-1030`. Не-SHA даёт именованный `bad`.
- `--diff-merges=first-parent` сохранён.
- Цикл стоит до развилки `if [ "$ORACLE" = "1" ]`, поэтому он общий для обоих режимов.

**Протокол на живой истории (своя мера):**
```
git log --format=%H -s --no-renames --diff-merges=first-parent -300 -- .   → lines=300 nonsha=0
git log --format=%H    --no-renames --diff-merges=first-parent -300 -- .   → lines=358480 nonsha=358180
git log --format=%H -s … ustav/1..HEAD -- registry/owner-overrides.tsv     → 2e8a537dbbf153e5e820eca86ffa1d5e4172e977
```
Подтверждаю заявление implementer: `-s` уже стоит в `check_zones.sh:505` и `check_contract_frozen.sh:219` (grep).

**Мой минимальный мир Б-1 (вход 1 вызова 1).** Скрипт `tmp/rev228b/merge_carrier.sh <door> <scratch> <variant>`.
- Состав мира: `ustav/1`, ветка side добавляет носитель со строкой `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: registry/owner-overrides.tsv …`, main расходится, затем настоящий `git merge --no-ff`.
```
variant=both   (санкция в side и в merge):  DOOR=OBJECT  fast rc=0, --oracle rc=0, FAIL нет
                                            DOOR=732e9db9a fast rc=1, --oracle rc=1: 7 мусорных FAIL («в diff --g», «в index 00», «в +check_c», …) + 6 fatal
variant=branch (санкция только в side):     DOOR=OBJECT  fast rc=1, --oracle rc=1, ровно 1 строка:
       FAIL уставной документ изменён без разрешения владельца: registry/owner-overrides.tsv в cf789f1f   (cf789f1f = merge)
                                            DOOR=732e9db9a rc=1: та же строка + 7 мусорных FAIL + 6 fatal
variant=linear (без merge):                 обе двери rc=0 в обоих режимах (контроль)
```

**Отказ при сбое: инъекция (своя мера, барьером батареи не закреплено, см. С-5).** Обёртка `tmp/rev228b/fake-git/git` ломает только вызов перечня носителя: в аргументах есть `-s` и `registry/owner-overrides.tsv`.
```
FAKE=fail (exit 128)  fast rc=1 / --oracle rc=1: FAIL перечисление коммитов носителя не читается (git log rc=128): проверить невозможно — git fsck и повтор
FAKE=junk (+2 строки) fast rc=1 / --oracle rc=1: FAIL неверный коммит git log носителя: «not-a-sha-line»
                                                 FAIL неверный коммит git log носителя: «ABCDEF0123456789ABCDEF0123456789ABCDEF01»
```

**Симуляция ленда PR #1479.** Одноразовые клоны, база a0d3ee3dd, `git merge --no-ff 6f3bc8aa6`:
```
land  (тело «Merge pull request #1479 …» + РАЗРЕШИЛ-ВЛАДЕЛЕЦ: registry/owner-overrides.tsv …), merge ce4be317:
      check_charter fast rc=1 — FAIL по носителю 0; остаются 8 FAIL contracts/*.md (среда копии, см. «Отдельный пункт»)
      check_charter --oracle — NOT_RUN: полный оракул по 9450 коммитам не уложился в 600 с (Command timed out).
      Цикл носителя общий для обоих режимов (код выше), --oracle проверен на минимальном мире.
land2 (то же тело БЕЗ строки), merge 3b9451f1:
      fast rc=1 — ровно 1 FAIL носителя: «… registry/owner-overrides.tsv в 3b9451f1» + те же 8 FAIL среды
land3 (как land, но клон от env с восстановленными annotated-тегами и живым origin), merge 0f792deb:
      fast rc=0  «уставных документов: 205 · изменений в них: 635 · с разрешения: 635»
```
Мусорных FAIL нет ни в одном варианте. Б-1 закрыт: санкционированный merge-ленд с дельтой носителя проходит, несанкционированный даёт одну именованную диагностику.

## (В) CI-шаг (6f3bc8aa6)

`registry/ci-steps.tsv`, шаг `check:owner-overrides-228-family-selftest`:
- вес 210;
- режимы `--repo . && --model && --stabs && --catalog && --parsing && <pinned shellcheck> --sintaksis` (grep: все шесть);
- `registry/ci-zamery.tsv:145` = `210 192 0`;
- ключ есть в `.github/workflows/ci.yml` (`grep -c` = 1).

`gen_ci_steps --check` rc 0, `check_ci_weights` rc 0, `check_provodka` rc 0.

Своя мера длительности — сумма моих последовательных прогонов шести режимов: 52 + 47 + 80 + 0 + 14 + 0 ≈ 193 с. Это согласуется с замером 192 с, вес 210 перекрывает. Б-2 закрыт.

## Отдельный пункт: 8 FAIL `check_charter.sh .` по contracts/*.md

Предсуществуют, к носителю не относятся. Это **артефакт среды копии**, а не дефект предмета и не дефект базы.

```
bash scripts/check_charter.sh .  (копия, OBJECT)   rc=1, 8 FAIL «уставной документ изменён без разрешения владельца: contracts/…»:
   229 в dc8d553f, 228 в 74f6d2e0, 223 в 1df7351b, 227 в 7b457d11, 226 в 1d343cd4, 218 в 12ddea41, 218 в aa1c6ac0, 224 в b3b94976
   все восемь — merge-коммиты ленда («Merge pull request #14xx …»; 12ddea41 — sync-merge orchestrator)
git remote → (пусто);  git for-each-ref refs/tags --format='%(objecttype)' | sort | uniq -c → 1467 commit (0 tag)
git cat-file --batch-all-objects --batch-check='%(objecttype)' → 936 tag-объектов в хранилище (annotated-объекты есть, refs «очищены» до commit)
```
Механизм виден в коде (`check_charter.sh:603-667`, `charter_frozen_publication`, контракт 210). Освобождение публикацией требует трёх условий:
- `refs/tags/frozen/contracts/NNN/1` — annotated tag (`[ "$typ" = tag ] || return 1`);
- живой origin;
- тот же объект на origin.

В копии refs лёгкие, поэтому функция возвращает 1 ещё до проверки origin, и дверь пишет «без разрешения» вместо освобождения.

Эксперимент `tmp/rev228b/env_artifact.sh`: одноразовый клон, origin из клона снят, база двери — `git show a0d3ee3dd:scripts/check_charter.sh`, прочие scripts/*.sh совпадают с базой.
```
A1 HEAD-door,  лёгкие теги, без origin        rc=1 contractFAIL=8 otherFAIL=0  («без разрешения владельца»)
A2 BASE-door a0d3ee3dd, лёгкие теги, без origin rc=1 contractFAIL=8 otherFAIL=0  (те же 8 строк)
   восстановлено 7 annotated refs (tag-объект с «tag frozen/contracts/NNN/1» и «object <тот же коммит>»)
B1 HEAD-door,  annotated, без origin           rc=1 contractFAIL=8  («не могу проверить публикацию заморозки: …» — rc 2 fail-closed)
C1 HEAD-door,  annotated, живой origin (bare-клон)  rc=0 contractFAIL=0 otherFAIL=0
C2 BASE-door,  annotated, живой origin              rc=0 contractFAIL=0 otherFAIL=0
```
Вывод:
- Набор из 8 FAIL побайтово одинаков на базе и на правке: A1 = A2.
- Он исчезает у обеих дверей, когда у копии есть annotated frozen-теги и живой origin с теми же объектами.
- Носитель `registry/owner-overrides.tsv` ни в одной строке не участвует.
- Наблюдение Impl228d верно. Причина — среда изолированной копии: нет origin и refs тегов лёгкие. В CI (живой origin) этих FAIL нет, и CI PR #1479 зелёный.

## Советы (подробно — `.review/2026-11-29-02.md`)

- **С-1** (перенос из вызова 1, открыт): правка SIGPIPE в check_zones не названа. Назвать её в теле ленд-merge.
- **С-4 — УСЛОВИЕ ЛЕНДА (согласен с оркестратором).** Merge-коммит ленда PR #1479 сам обязан нести `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: registry/owner-overrides.tsv <причина>`. Без строки main законно краснеет по И5 — показано на land2: ровно 1 FAIL «… в 3b9451f1». Со строкой проходит: land и land3.
- **С-5** (architect): абзац SDACHA «С-3 оставлен остатком … без именованного FAIL» противоречит production a2227996c. Две новые ветви отказа (не-SHA и `git log rc≠0`) не закреплены клеткой и стабом, красное показано только моей инъекцией. Не блок: И5 имени отказа не задаёт, отказ закрытый.

Находки вызова 1: Б-1, Б-2, С-2 закрыты; С-3 закрыт в production (расхождение документа вынесено в С-5); С-1 и С-4 открыты. Статус `.review/2026-11-29-01.md` не меняю: чекбоксы закрыты не все.

## ОСТАТОК (контракт 192), по дельте

- ОСТАТОК: К-1 (подделка строки владельца при общем uid/Git/PATH) — не укусил. Дельта новых строк `РАЗРЕШИЛ-ВЛАДЕЛЕЦ` не вносит: в 0c199dc9c, a2227996c и 6f3bc8aa6 таких строк нет, только фикстуры миров `probe.py`.
- ОСТАТОК: К-2 (семантически неверное новое owner-решение) — не укусил. `registry/owner-overrides.tsv` дельтой не тронут.
- ОСТАТОК: К-3 (новые классы исключений вне ключей) — не укусил. Новых вызовов `owner_override_has` и новых ключей нет. `check_charter.sh:838-866` только перечисляет коммиты.
- ОСТАТОК: К-4 (живой исторический CLI-паритет; ловец — reviewer, полный diff production) — не укусил. Полный diff production в дельте — `check_charter.sh:838-866`, прочитан целиком. Цикл судит только носитель и решений по grant-строкам не меняет. `--model` снимок: 78 SHA, MISMATCHES=0. Ручной `--historical` в этом вызове не гонял: production решений паритета дельта не касается.

## СВЕРКА-СТАНДАРТОВ

`docs/ARCHITECTURE.md` и `docs/CODING-STANDARDS.md` в станции отсутствуют, AGENTS.md их не объявляет — сверять не с чем. Стиль двери сверен с соседним кодом того же файла: шаблон rc-capture и `bad`, как в `check_charter.sh:1015-1030` — соответствует.

## СВЕРКА-АРХИТЕКТУРЫ

Контракт объявляет: «АРХИТЕКТУРА: не применимо — станционные двери, продуктовой модели 188 нет».
- Размещение: правка внутри существующего цикла носителя.
- Новых зависимостей, писателей и операций нет. `bindings.json` не затронут.
- Долг не расширен: удалён обход шума в клетке и абзац «наблюдение вне предмета».
- Diff модели 188 — уровня L нет.

## ПРОВОДКА (038) и паразитная сложность (050) — новые и раздутые артефакты дельты

- **ПРОВОДКА.** Guard — `red_owner_overrides_228.sh`, барьер именно этого предмета. Подключён шагом CI со всеми режимами ПРОВОДКА-ЭНФОРСМЕНТ (`--model/--stabs/--sintaksis/--catalog/--parsing` + `--repo .`). `check_provodka` rc 0.
- **`-s` в перечне носителя — ESSENTIAL.**
  - (1) Нужен по И5/И7: санкционированный merge допускается.
  - (2) Состояния нет.
  - (3) Связанные места: один вызов production плюс `build.py:91` и стаб. Так было и до диффа.
  - (4) Интерфейс не вырос.
  - (5) Потребители — клетки merge-*. Флаг повторяет уже живущий канон check_zones/check_contract_frozen.
- **Ветвь отказа `owner_log_rc` и проверка 40/64 hex — ESSENTIAL** по 992: сломанный протокол перечисления — непроверенная история, а не история без нарушений.
  - (2) Состояние — явная переменная rc в диагностике.
  - (3) Связанное место одно.
  - (4) Новых аргументов и env нет.
  - (5) Повторяет грамматику `:1015-1030` того же файла, а не вводит вторую. Потребителя в батарее нет — это С-5, не блок.
- **`carrier_diagnostics` и `merge_carrier` в probe.py — ESSENTIAL.**
  - (1) Положительная merge-грань И5 и запрет мусора в диагностике.
  - (2) Состояние — миры во временном каталоге.
  - (3) Одна функция-оракул на четыре клетки вместо подстрочных проверок.
  - (4) Интерфейс узкий: result, offender, single.
  - (5) Потребители — 4 клетки в `--repo/--model/--stabs`.
- **Стаб `carrier-log-patch` — ESSENTIAL.** Ловит ровно три merge-клетки (своя мера выше).
- **CI-шаг (6f3bc8aa6) — ESSENTIAL.** Режимы, которых требует ПРОВОДКА-ЭНФОРСМЕНТ. Замер снят заново.
