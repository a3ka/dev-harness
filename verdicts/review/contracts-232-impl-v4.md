accept
OBJECT=6b74ca139d2974c2623ca9daba63d33766e63534
СУД: repo=dev-harness; предмет=232; фаза=реализация; роль=reviewer; вызов=4 (по нумерации вердиктов `-impl-v<N>`: прежние reviewer v1 FAIL, v2 accept, v3 accept «финальный узкий» на другом OBJECT; новый OBJECT после ремонта К-09/К-14 по решению арбитра Arb232b; слово владельца R-0456: «reviewer 232 — после accept»); модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5 (по контексту среды судьи; сверка по трассе — оркестратор); сессия=Rev232; SHA=6b74ca139d2974c2623ca9daba63d33766e63534; предыдущий=verdicts/adversary/contracts-232-impl-v6.md (accept, Adv232g) и verdicts/review/contracts-232-impl-v3.md (accept на прежнем OBJECT); исключение=нет
НАХОДКИ: блоков 0. Советы и остатки записаны в `.review/2026-12-03-2321.md` (`status: ready`):
- С-1 — текст отказа на `scripts/pre_judge.sh:523` поменян вне рамки арбитра;
- С-2 — открытая находка Rev232b не перенесена на носитель;
- О-1 — остаток К-16.
СВЕРКА-СТАНДАРТОВ: неприменимо. `AGENTS.md` станции не объявляет документ архитектуры и стандарт кода: `grep -c 'ARCHITECTURE\.md\|CODING-STANDARDS' AGENTS.md` → 0.
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт: «АРХИТЕКТУРА: н/п — станционные двери, продуктовая модель 188 не объявлена»; `bindings.json` нет. Production-писатель один — implementer, `scripts/pre_judge.sh`. Семью пишет architect. Реестр и схема в дельте не менялись, новых зависимостей нет (вызывается уже установленный `check_verdict_karta.sh`), долг не расширен. Уровня diff модели нет.
ОСТАТОК: «ложное содержательное суждение критика» (ловцы critic/reviewer) — не укусил. В дельте `7adfbfe0a..6b74ca139` нет ни одного пути `verdicts/critic/` (пофайловая сверка ниже).
ОСТАТОК: «историческая истинность call=6» (судит reviewer) — не укусил. `registry/` в дельте не менялся. Реестр на OBJECT тот же, что приняли Rev232b/Rev232c.
ОСТАТОК: «конкурентная замена файла/индекса после успешного pre_judge» (К-16; ловцы — судья, повторяющий дверь, и HEAD-only freeze) — укусил как наблюдение, но в пределах заявленного остатка. Своя проба C ниже: после допуска честных байт их можно заменить тем же путём, и повтор двери даёт rc 1. Это строка «НЕ ЗАЩИЩАЕТ» frozen 232 (атомарный commit-hook в 232 не входит), а не блок реализации (п.4).

## Среда и основание

- **pwd копии:** `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tfaefce83e/m`.
- **Ветка.** `git switch -c wip/232/reviewer 6b74ca139…` → rc 128 «a branch named 'wip/232/reviewer' already exists». Разрешённый заданием `git switch -C wip/232/reviewer 6b74ca139…` → rc 0. `git rev-parse HEAD` → `6b74ca139d2974c2623ca9daba63d33766e63534`.
- **pre_judge setup.**
  - Дословная команда задания `bash scripts/pre_judge.sh setup --repo <копия> --object 6b74ca139… --subject 232 --role adversary` → rc 1, `ОТКАЗ: JUDGE_BRANCH_MISMATCH: ветка wip/232/reviewer ≠ wip/232/adversary`. Роль в задании — reviewer, ветка — `wip/232/reviewer`. Это опечатка роли в тексте задания, а не отказ среды.
  - Та же операция с `--role reviewer` → rc 0, `OBJECT=6b74ca139…`, `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/232/reviewer`.
- **Клон.** Одноразовый SSH-клон `<копия>/.rev232-scratch/clone`. `git fetch origin main wip/232/adversary-g wip/int-232/orchestrator-j wip/232/adversary-f wip/232/reviewer --tags --force` и `git checkout --detach 6b74ca139…` → rc 0.
- **Пробы.** Отдельный локальный клон `<копия>/.rev232-scratch/ctr` — чтобы пробы не трогали дерево батарей. TMPDIR — `<копия>/.rev232-scratch/tmp`. `VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck`, `VALIDATE_STD_PYTHON=/usr/bin/python3`.
- **frozen.** `git tag -l 'frozen/contracts/232/*'` → один тег `frozen/contracts/232/1`. Контракт прочитан из `frozen/contracts/232/1^{commit}` целиком.
- **Независимость.** Авторы: implementer MiniMax (Impl232q), architect Sol (Architect232o/p), арбитр Astra (Arb232b), adversary Terra (Adv232g). Судья — Opus, предмет и клетки не писал.

## Область (п.2)

Прежний accept reviewer стоит на `b5b22db54`. Это НЕ предок OBJECT: `git merge-base --is-ancestor b5b22db54 6b74ca139` → rc 1. Цепочку 232 перестроили на новый main. Поэтому сырой `git diff b5b22db54 6b74ca139` (508 файлов) несёт чужой main и мерой области не служит.

- **Перенос.** Перенесённый двойник `b5b22db54` — `7adfbfe0a`: тот же заголовок, та же семья. `git diff --stat b5b22db54 7adfbfe0a -- <файлы зоны 232>` показывает только `scripts/pre_judge.sh` (+21/−1). Источник — 229 `4e4965fd4` из main, не 232.
- **Цепочка предмета.** `git log origin/main..6b74ca139` даёт 20 коммитов, author == committer у каждого. Пофайловая сверка `git diff-tree --no-commit-id --name-only -r <c>` по `7adfbfe0a..6b74ca139`:

| Коммит | Автор | Пути | ЗОНА frozen 232 |
|---|---|---|---|
| 4aaa40004, 801e4ebf3 | adversary | `verdicts/adversary/contracts-232-impl-v2.md`, `…-v4.md` | adversary ✓ |
| 017ca6084 | reviewer | `verdicts/review/contracts-232-impl-v3.md` | reviewer ✓ |
| 3203ed8eb, 13ff86f13, 88872721d, **2cba9d1cf** | implementer | только `scripts/pre_judge.sh` | implementer ✓ |
| 3f7a1f04f, 407138d62, 7c1266e2c, 279feebce, 7f5212cb1, **a8b93479a**, **6b74ca139** | architect | только `fixtures/workshop_project/karta_krome_232/**` | architect ✓ |
| cdf5476ca | orchestrator | `.github/workflows/ci.yml` | orchestrator ✓ |
| **c5363edc4** | arbiter | `verdicts/arbitration/contracts-232-b2.md` | вердикт арбитра |

- **Дельта ремонта** `cdf5476ca..6b74ca139`: c5363edc4 → a8b93479a → 2cba9d1cf → 6b74ca139. Production — один файл `scripts/pre_judge.sh` (+41/−19). Выхода за файловую ЗОНУ нет.
- **Отклонение по содержанию** от рамки арбитра «только предикат» одно: С-1 (п.1).

## Сырой вывод (п.3)

Каждая батарея запускалась один раз, последовательно, из клона на OBJECT.

| Команда | rc | Хвост |
|---|---|---|
| `bash fixtures/workshop_project/karta_krome_232/red_karta_krome_232.sh --repo .` | 0 | `KLETKI 136 KRASNYH 0` (60.9 с) |
| `… --model` | 0 | `KLETKI 136 KRASNYH 0` |
| `… --catalog` | 0 | `KLETKI 136 STABY 50 SVJAZI 96` + 136 имён, из них 18 `pj-working-*` |
| `… --sintaksis` | 0 | `SINTAKSIS 37 SHELLCHECK 4 JSON_SCHEMA 1` |
| `… --stabs` | 0 | `STABY 50 SVJAZI 96 ZHIVYH 0`; последняя связь `st50-mapless-overreach pj-working-head-mapless RED PJ_RC,PJ_OUTPUT` |
| `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400 bash scripts/check_sdacha.sh . contracts/232-gramm-karta-krome.md --run` | 0 | `СДАЧА: лист зелёный (двери=7 карта=17/17 дельта=7)` (1053 с) |
| `bash fixtures/workshop_project/sdacha_193/red_sdacha_193.sh --repo .` | 0 | `ИТОГ 193: rc=0 KLETKI=152 ZELENYE=152 KRASNYE=0` |
| `bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --repo .` | 0 | `ИТОГ 204: rc=0 KLETKI=23 ZELENYE=23 KRASNYE=0` |
| `python3 -B fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.py --repo` | 0 | `committed_main_verdict ok (rc=1)` / `archive_free ok (rc=0)` / `archive_attached ok (rc=1)` |
| `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo` | 0 | пять `ZELENO`: clean rc=0, dirty rc=1, local_fake rc=1, missing_harness rc=2, missing_harness_local_fake rc=2 |
| `bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .` | 0 | `KLETKI 100 KRASNYH 0` |

**Числа своей мерой, другой командой:**
- `git ls-tree -d --name-only 6b74ca139 …/karta_krome_232/stabs/ | wc -l` → 50;
- строк-связей `stabs.tsv` (`awk -F'\t' 'NF==2 && $1~/^st[0-9]/'`) → 96, различных стабов → 50;
- в выводе `--catalog` 18 имён `pj-working-*`, что равно «18 клеток» листа Architect232o (118 + 18 = 136).

Числа листа и Adv232g (136/0, 50/96/0, 136/50/96, 37/4/1) совпадают.

**Красное своей мерой** (`ctr-red.sh`). В клоне `ctr` на OBJECT заменил только `scripts/pre_judge.sh` содержимым `cdf5476ca` (production до ремонта) и запустил B `--repo .` → rc 1, `KLETKI 136 KRASNYH 8`. Красные: `pj-working-new-invalid`, `-new-invalid-staged`, `-head-invalid`, `-head-invalid-staged`, `-head-honest`, `-effective-invalid`, `-reviewer-invalid`, `-read-error`. У каждой ошибочный субъект даёт rc 0 `VERDICT_BRANCH=…` вместо отказа. После восстановления `git status --short` пуст. Это совпадает с «production-ДО 136/8» листа.

**Порядок и подгонка.**
- **Порядок.** `git log --reverse cdf5476ca..6b74ca139`: клетки и стабы architect `a8b93479a` (16:55:12Z) идут ДО production implementer `2cba9d1cf` (20:28:40Z). После production architect менял только `SDACHA.md` (`6b74ca139`).
- **Нет подгонки.** Implementer не трогал ни семьи, ни проверок: `2cba9d1cf` меняет один путь.
- **Н-39.** `build.py` в `a8b93479a` строит st46…st50 как `mutation(..., replace(pj, working_leg, …))` над кодом эталонного `model/pre_judge.sh`. Это литералы кода, а не проза контракта. Строки `stabs.tsv` выведены генератором.

## п.1 Реализация против предмета и решения арбитра

**Решение b2 исполнено.** `scripts/pre_judge.sh:527-542`: после effective-путевой проверки (`:470-481`) и проверки обычного читаемого файла (`:483-484`) стоит `command grep -q '^## Карта классов$' -- "$R/$VREL"`; дальше разбор кода:
- `0` → `karta_predmet=1`;
- `1` → ничего;
- иной код → `KARTA_NE_SHTATNA … файл не прочитан`.

Это ИЛИ к прежним основаниям: СДАЧА предмета `:485-526` и HEAD-обязательство `:543-560` остались. Дальше — та же установленная дверь `check_verdict_karta.sh --file` и та же raw-byte сверка индекса (`:561-573`). Грамматика СУД/заголовка не расширена, нового отказа за конфликт идентичностей нет. `registry`/freeze/done/check_sdacha не менялись.

Собственные пробы — `ctr-232.sh` и `ctr-d2.sh`, клон `ctr`, ветка `wip/232/critic`, абсолютный `--file`. Формат строки: метка | rc | stdout | stderr.

```text
A0 OBJ bad232 | rc=1 | '' | ОТКАЗ: KARTA_NE_SHTATNA\nкарта не штатная: ОТКАЗ: …contracts-232-ctr.md: статус вне алфавита (чисто|блок|н/п|ссылка) или нет « — »: К-01: совсем не статус
B OBJ mapless001 | rc=0 | VERDICT_BRANCH=wip/232/critic | ''
B cdf mapless001 | rc=0 | VERDICT_BRANCH=wip/232/critic | ''
B b5b mapless001 | rc=1 | '' | ОТКАЗ: KARTA_NE_SHTATNA\nкарта не штатная: ОТКАЗ: вердикт без раздела «## Карта классов»: …
B OBJ bad001 | rc=1 | '' | ОТКАЗ: KARTA_NE_SHTATNA\nкарта не штатная: ОТКАЗ: …: статус вне алфавита …
B cdf bad001 | rc=0 | VERDICT_BRANCH=wip/232/critic | ''          (дефект К-09 v5 на BASE)
B b5b bad001 | rc=1 | '' | … статус вне алфавита …
B OBJ/cdf/b5b honest001 | rc=0 | VERDICT_BRANCH=wip/232/critic | ''
B2 OBJ mapless232 | rc=1 | '' | … вердикт без раздела «## Карта классов» …   (= cdf)
B3 OBJ honest232 unstaged | rc=0 | VERDICT_BRANCH=wip/232/critic | ''
B3 OBJ honest232 staged   | rc=0 | VERDICT_BRANCH=wip/232/critic | ''
C OBJ replaced-after-admit (index=honest, file=bad) | rc=1 | '' | … статус вне алфавита …
C OBJ replaced-after-admit staged                  | rc=1 | '' | … статус вне алфавита …
D OBJ head-mapless->bad001 | rc=1 | '' | … статус вне алфавита …
D cdf head-mapless->bad001 | rc=0 | VERDICT_BRANCH=wip/232/critic | ''
D2 honest001 over HEAD-mapless unstaged | rc=1 | '' | ОТКАЗ: KARTA_NE_SHTATNA\nкарта не штатная: индекс отличается от --file
D2 honest001 over HEAD-mapless staged   | rc=0 | VERDICT_BRANCH=wip/232/critic | ''
A OBJ   bad232 grep127 | rc=1 | '' | ОТКАЗ: KARTA_NE_SHTATNA\nкарта не штатна: контракт не прочитан: …/contracts/232-gramm-karta-krome.md
A cdf   bad232 grep127 | rc=1 | '' | ОТКАЗ: KARTA_NE_SHTATNA\nкарта не штатная: контракт не прочитан: …/contracts/232-gramm-karta-krome.md
A model bad232 grep127 | rc=1 | '' | ОТКАЗ: KARTA_NE_SHTATNA\nкарта не штатная: контракт не прочитан
```

Входы:
- `bad` — accept, `СУД: repo=dev-harness; предмет=N; роль=critic; вызов=1`, заголовок карты и строка `К-01: совсем не статус`;
- `honest` — тот же заголовок и 17 строк `К-NN: чисто — evidence`;
- `mapless` — только первые две строки;
- `cdf`/`b5b`/`model` — те же входы через копии `scripts/pre_judge.sh` этих ревизий, положенные рядом (та же установленная дверь карты).

D2 unstaged: индекс уже несёт закоммиченный бескартный блоб, рабочие байты другие. Это обещанный И8 отказ «индекс отличается от --file». Финальная дверь после `git add` даёт rc 0, как требует И8.

**Сверка обязательств frozen 232 с кодом OBJECT (дельта ремонта и названный зависимый регресс).**

| Обязательство | Где исполнено | Различающая клетка / проба |
|---|---|---|
| И1–И6 (реестр, формат, отказ, blob, нормализация, первая запись) | дельта ремонта не трогает: `registry/`, `karta_registry.py`, `lib_karta_sdachi.sh`, `check_verdict_karta.sh` не менялись | прежние клетки live-/config-/registry-*/foreign-* в 136/0; стабы st01…st33 живыми не стали |
| И7 — нештатная карта критика → rc 1 до коммита, stdout пуст, `ОТКАЗ: KARTA_NE_SHTATNA` + `карта не штатная` и причина; штатная → rc 0 `VERDICT_BRANCH=` | `pre_judge.sh:527-542` + `:561-564` | pj-working-new/head/effective/reviewer-invalid(-staged); st46; пробы A0/B/D (BASE пропускал) |
| И7 — бескартный сосед без оснований не становится красным | основание достаточное, не необходимое | pj-working-new/head-mapless(-staged); st50; проба B mapless001 rc 0 |
| И7 — ошибка чтения рабочего файла не равна отсутствию | ветвь `*)` на `:538-541` | pj-working-read-error; st49 |
| И7 — самостоятельная строка, не подстрока | `'^## Карта классов$'` | pj-working-paragraph, pj-required-*; st48 |
| И7 — прежние основания СДАЧА/HEAD сохранены | `:485-526`, `:543-560` | pj-required-missing, pj-head-obligation; st47, st34 (HEAD), st41…st45 (предмет) |
| И8 — raw-byte индекс после add, финальная дверь | `:565-572`, без изменений | pj-index-*, st29/st30; пробы B3/D2 |
| И8 — чужой путь у явной двери → rc 1 | не менялось | граница И8, см. «Дверь карты для этого файла» |
| ПРОВОДКА `guard=…/red_karta_krome_232.sh` | `registry/ci-steps.tsv:322` вызывает guard в `--repo . && --model && --stabs` | — |
| КЛАСС РИСКА «рисковый» | adversary accept того же OBJECT есть (Adv232g v6) | — |
| ЗОНА | п.2 | — |

Обязательства без исполняющего кода или без красной клетки в дельте ремонта не найдены.

## п.4 Остаток К-16 и остатки Adv232g

- **К-16.** Frozen 232 §«НЕ ЗАЩИЩАЕТ», строка 3: «от конкурентной замены файла/индекса после успешного pre_judge; ловец — судья повторяет дверь для изменённых байтов и HEAD-only freeze». Проба C: после успешного допуска честной карты (B3) байты заменены тем же путём, повтор двери → rc 1 (unstaged и staged). Обещание предмета этим не нарушено. Класс — остаток контракта, ловец назван. Не блок.
- **Совет Adv232g К-10** (`карта не штатна`) воспроизведён своим входом A и разобран как С-1. Почему не блок:
  - дверь остаётся fail-closed: rc 1, stdout пуст, первая строка ровно `ОТКАЗ: KARTA_NE_SHTATNA`;
  - вход достижим только через сломанный инструмент (grep rc 127), а frozen 232 §«Не защищает» говорит: «сломанный мир/инструмент не дефект продукта»;
  - форма второй строки по И7 обещана для нештатной карты/замены и нечитаемого файла вердикта, а не для ошибки чтения контракта.

  При этом правка лежит вне рамки арбитра «только предикат» и расходится с эталоном model и с BASE. Поэтому она записана советом С-1 со `status: ready`: до закрытия или решения владельца она блокирует merge gate IV-1б.

## п.5 Бескартные и прежние вердикты

Сравнение с BASE ремонта `cdf5476ca` и с прежним accept `b5b22db54` — пробы B/B2/D.

- **Бескартный файл без оснований** (001 без СДАЧА) на OBJECT → rc 0, как на `cdf5476ca`. На `b5b22db54` было rc 1: тогда дверь карты стояла на любом critic-пути. Предикат предметности ввели `3203ed8eb`/`13ff86f13`/`88872721d` до этой дельты. Арбитр b2 требует сохранить это: «Не превращать исторический сосед в вечно-красный».
- **Бескартный файл предмета с СДАЧА** (232) → rc 1 на OBJECT и на BASE.
- **Честная карта** → rc 0 на всех трёх ревизиях.
- **Различие OBJECT/BASE** только одно: файл с рабочим заголовком без прежних оснований (bad001; ранее бескартный HEAD + bad). Это и есть исполненное решение b2.

Добавленных ветвей две: рабочее основание и его отказ чтения. Обе объяснены решением b2 (а)1. Третья правка — текст `:523` (С-1) — решением не объяснена.

## п.6 Открытые находки владельца

`git ls-tree -r --name-only 6b74ca139 .review/ | wc -l` → 270. Те, что со `status: ready|partial` и упоминают «232», проверены по контексту:

| Файл | Где «232» | Относится к предмету 232? |
|---|---|---|
| 2026-10-04-02 | номер run 37232180926 | нет |
| 2026-10-13-03 | `_mir.sh:232` | нет |
| 2026-10-18-01, 2026-10-19-20 | TS2322 | нет |
| 2026-10-19-30 | 232 px | нет |
| 2026-10-21-08/09 | sha 7b172323… | нет |
| 2026-10-21-19 | «путей 232» | нет |
| 2026-10-21-23 | f232007bd | нет |
| 2026-11-07-81 | probe.py:2313 | нет |
| 2026-11-09-91 | sha …8232f… | нет |
| 2026-11-10-96 | tree bf23244e | нет |
| 2026-11-29-2311 | blob 2321ade | нет |

В дереве OBJECT открытых находок предмета 232 нет. Вне дерева OBJECT есть `.review/2026-11-29-0121.md` (Rev232b, `status: ready`, С-1…С-5 открыты). Он лежит только в `088f328d9` (`archive/232/reviewer-v2-accept-088f328d9`) — это С-2 нового файла. Этот вызов добавляет `.review/2026-12-03-2321.md` (`status: ready`, С-1, С-2, О-1).

## Блоки

Нет.

## Советы

- **С-1** (implementer; дефект диагностики вне рамки арбитра). `scripts/pre_judge.sh:523`: `карта не штатна: контракт не прочитан: $map_contract` → вернуть `карта не штатная: …`. Вход A, наблюдение и закрывающее свойство — в `.review/2026-12-03-2321.md`. Ловец — implementer и адресный повтор пробы A. Покрытия клеткой нет; это остаток теста для architect.
- **С-2** (orchestrator). Перенести на носитель 232 или штатно закрыть `.review/2026-11-29-0121.md` Rev232b.

## Паразитная сложность (050)

- **Ветвь `working_leg` в production** (`pre_judge.sh:527-542`, 16 строк вместе с комментарием) — ESSENTIAL.
  1. Свойство: И7 + решение b2 (а)1.
  2. Состояние: один rc grep → `karta_predmet`, явно в rc/stderr.
  3. Связанные файлы: production + `model/pre_judge.sh` + `build.py` (`working_leg`). Копии в 30 стабах (`git ls-tree … | grep -c /pre_judge.sh$` → 30) генерирует `build.py`, это не ручная связь. Число вручную связанных мест выросло на одно — это эталон, обязательный по §Предмет.
  4. Глубина: интерфейс не изменился — флагов, env и кодов нет.
  5. Потребитель: клетки pj-working-* в шаге CI `:322`. Грамматику не дублирует, канон зовёт тот же.
- **Семья клеток pj-working-* (18) и стабы st46…st50 (11 связей)** — ESSENTIAL. Каждая клетка различает своё свойство решения b2: новый/HEAD/effective/reviewer-путь, staged, бескартный сосед, подстрока, ошибка чтения. Без них ремонт не проходит строку арбитра «удаление только нового основания краснит адресную клетку» — это проверено своей мерой: 8 красных на production до ремонта.
- **Текст `:523`** — не артефакт сложности, а дефект текста: С-1.

## Карта классов
К-01: чисто — check_sdacha.sh --run rc 0 «лист зелёный (двери=7 карта=17/17 дельта=7)»; pre_judge setup --role reviewer rc 0.
К-02: чисто — решение contracts-232-b2 (а)1–3 сверено с pre_judge.sh:527-542; пробы B/D различают BASE и OBJECT.
К-03: чисто — регресс 193/224/204/172/185 --repo rc 0 (таблица «Сырой вывод»).
К-04: чисто — git diff-tree по 7adfbfe0a..6b74ca139: production только scripts/pre_judge.sh, семья только karta_krome_232/.
К-05: чисто — каждая строка таблицы «Сырой вывод» несёт команду и rc.
К-06: чисто — проба A: grep rc 127 даёт rc 1 KARTA_NE_SHTATNA, не допуск; текст второй строки — совет С-1.
К-07: чисто — B --repo . rc 0 KLETKI 136 KRASNYH 0 на OBJECT.
К-08: чисто — production cdf5476ca на той же семье: rc 1 KLETKI 136 KRASNYH 8; B --stabs rc 0 STABY 50 SVJAZI 96 ZHIVYH 0.
К-09: чисто — вход v5 (bad001) unstaged на OBJECT rc 1, на cdf5476ca rc 0; staged — клетка pj-working-new-invalid-staged в B --repo . 136/0.
К-10: чисто — во всех пробах сняты rc, stdout и stderr целиком.
К-11: чисто — собственные входы ctr-232.sh/ctr-d2.sh/ctr-red.sh вне батареи автора.
К-12: чисто — production вызывает установленный check_verdict_karta.sh --file, своего парсера нет.
К-13: н/п — секретов и сетевых входов в дельте нет.
К-14: чисто — честная карта и бескартный сосед 001 rc 0 на OBJECT; honest staged rc 0.
К-15: чисто — 50 каталогов стабов, 96 связей, 18 pj-working-* посчитаны git ls-tree/awk, а не по выводу батареи.
К-16: чисто — проба C: замена после допуска ловится повтором двери rc 1; атомарность — остаток НЕ ЗАЩИЩАЕТ.
К-17: н/п — продуктовая модель 188 не объявлена.

## Дверь карты для этого файла

- **До коммита, в копии.** `bash scripts/check_verdict_karta.sh . --file verdicts/review/contracts-232-impl-v4.md` → rc 1, `ОТКАЗ: путь вердикта вне грамматики verdicts/critic/…: verdicts/review/contracts-232-impl-v4.md`. Это ожидаемая граница И8: явная дверь карты принимает только effective critic-каталог (решение b2 §(б)).
- **Строгость текста карты.** Те же байты положены в клон `ctr` по пути `verdicts/critic/contracts-232-revmap.md`, затем `bash scripts/check_verdict_karta.sh . --file verdicts/critic/contracts-232-revmap.md` → rc 0, `КАРТА: 17/17 зелёный`. Копию удалил, `git status --short` пуст.
- **После коммита.** Двухаргументный HEAD-режим `bash scripts/check_verdict_karta.sh . verdicts/review/contracts-232-impl-v4.md` — результат в докладе.

## Не делалось

- done и freeze не запускались, push не делался.
- Полные `check_zones.sh` и безфлаговая 071 не запускались. Батарея 206 (2226 клеток) не повторялась: она есть у Adv232g, а этот вызов scoped.
