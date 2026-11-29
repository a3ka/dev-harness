accept
OBJECT=b5b22db54cbdd8938bcaa06ad8b20c93eb9ef350
СУД: repo=dev-harness; предмет=232; фаза=реализация (frozen v1, refs/frozen-hold/contracts/232/1); роль=reviewer; вызов=2 (узкий; scoped после FAIL); reviewer 1+1; сессия=Rev232b; модель-факт=anthropic/claude-opus-5-5; предыдущие: Rev232 FAIL `78ed2f453` (archive/232/reviewer-v1-fail-78ed2f453), Adv232 accept `9a566b8ce` (archive/232/adversary-v1-accept-9a566b8ce, на прежнем OBJECT 57eda4e29); класс риска=рисковый.
НАХОДКИ: `.review/2026-11-29-0121.md` (status: ready). Блоков 0. Б-1 и Б-2 вызова 1 закрыты. Советов 5: С-1…С-4 перенесены и не ухудшились, С-5 новый.
СВЕРКА-СТАНДАРТОВ: в AGENTS.md станции не объявлены документ архитектуры и стандарт кода (как в вызове 1) — неприменимо.
СВЕРКА-АРХИТЕКТУРЫ: н/п. В контракте `АРХИТЕКТУРА: н/п`, модели 188 и `bindings.json` нет.
- Дельта не вводит новых путей, зависимостей и писателей: `scripts/karta_registry.py` — implementer, семья `karta_krome_232/` — architect.
- Реестр и схема не тронуты.
- Долг не расширен (см. С-5).
ОСТАТОК: «ложное содержательное суждение критика» (ловцы critic/reviewer) — не укусил: в дельте нет вердиктов critic.
ОСТАТОК: «историческая истинность call=6» (судит reviewer) — не укусил: `registry/` в дельте не менялся, live178 blob `0c079b17…` = `git hash-object fixtures/…/live178.md`.

## Область (п.4)

`git diff --name-only 57eda4e29 b5b22db54` даёт 24 пути: `scripts/karta_registry.py` и 23 пути `fixtures/workshop_project/karta_krome_232/**`; прочих путей 0 (фильтр `grep -v '^fixtures/…/karta_krome_232/'` выдал только `scripts/karta_registry.py`).

- `19cc15628` — author implementer, committer orchestrator. Единственный путь — `scripts/karta_registry.py`. `git patch-id --stable` d4f0bb2362f7b5dd = у `2eae0c37b`.
- `b5b22db54` — author architect, committer orchestrator. Все 23 пути в `fixtures/workshop_project/karta_krome_232/`. patch-id b73c21b2183200d3 = у `8d31a888a`.
- Контракт: `git diff --quiet refs/frozen-hold/contracts/232/1 HEAD -- contracts/232-gramm-karta-krome.md` → rc 0.
- CI, вердикты и реестр не тронуты.
- Implementer фикстур не касался, т.е. проверка под код не подогнана.

## Сырой вывод (OBJECT, TMPDIR=tmp/rev232b/tmpdir внутри копии, последовательно, по разу)

Раннер `tmp/rev232b/run.sh`, логи `tmp/rev232b/logs/`. stderr всех прогонов ниже пуст (0 байт).

```text
catalog rc=0 sec=1   первая строка: KLETKI 86 STABY 33 SVJAZI 57
context rc=0 sec=1   … ДЕКЛАРАЦИИ 75 …
B-repo  rc=0 sec=51  KLETKI 86 KRASNYH 0
B-model rc=0 sec=48  KLETKI 86 KRASNYH 0
B-stabs rc=0 sec=107 STABY 33 SVJAZI 57 ZHIVYH 0
R-193   rc=0 sec=71  ИТОГ 193: rc=0 KLETKI=152 ZELENYE=152 KRASNYE=0
R-224   rc=0 sec=229 KLETKI 100 KRASNYH 0
gen-ci  rc=0  (bash scripts/gen_ci_steps.sh --check)
provodka rc=0 (bash scripts/check_provodka.sh . contracts/232-gramm-karta-krome.md)
sintaksis rc=2 VALIDATOR_MISSING при HOME сессии; с HOME=/home/harness (как в SDACHA) rc=0 SINTAKSIS 20 SHELLCHECK 4 JSON_SCHEMA 1
```

Своя мера, другой командой:
- в `probe.py` CASES 74 литеральных ключа плюс 4×3 = 12 сгенерированных `registry-*`, итого 86;
- в каталоге 87 строк: 1 заголовок и 86 имён;
- в `B-stabs.out` 57 строк `RED`, 33 различных стаба, 0 строк `CONTROL`;
- `stabs.tsv` — 57 строк;
- `R-193.out` — 152 строки `193 … ok`;
- `R-224.out` — 100 строк `GREEN`.

С числами задания (86/0, 33/57/0, 152/0, 100/0) совпадает.

CI на GitHub для OBJECT НЕ ПРОВЕРЕН. `gh run list --commit b5b22db54…` → `[]`, голова PR #1473 — `wip/232/orchestrator-c9` @ `980d273a3`.

## Б-1 — закрыт по существу (п.1)

`grep -n 'splitlines\|\.split()' scripts/karta_registry.py scripts/lib_karta_sdachi.sh` → rc 1, совпадений нет. Деление строк — `stroki_lf` (`text.split('\n')`), используется в `normalize`, в выборке `СУД:` и в сборке.

Своя синтетика `tmp/rev232b/b1_probe.py`. Она использует установку OBJECT (копию `scripts/`+`registry/` через `probe.installed`) и настоящий Git-мир с source вызова 5. Исходник — `live178.md`, в котором К-02/03/07 = блок по LF-байтам. Сразу после `## Карта классов` в него вставлена ОДНА LF-строка: 17×`К-NN: чисто — вход: скрытая перекраска` и `## Скрыто`, соединённые разделителем. В установочный реестр добавлена запись: живой 178 сохранён, map = 17×чисто, blob = `hash-object --no-filters` этих байтов. Схема `validate_std json` в каждом варианте rc 0. Швы: `check_verdict_karta.sh R TARGET` (HEAD), `check_verdict_karta.sh R --file TARGET`, `pre_judge.sh verdict --repo R --file TARGET`.

```text
live178-real-registry   head/file/pj rc=0/0/0  КАРТА: 17/17 зелёный | VERDICT_BRANCH=wip/178/critic
lf-neighbour            head/file/pj rc=0/0/0  (те же байты, разделитель = LF)
u2028-hidden            head/file/pj rc=1/1/1  KARTA_REGISTRY_INVALID: normalization differs from deterministic source; pj: ОТКАЗ: KARTA_NE_SHTATNA | карта не штатная: … KARTA_REGISTRY_INVALID
u2028-hidden-in-K-line  head/file/pj rc=1/1/1  KARTA_REGISTRY_INVALID: source map line carries a non-LF line separator
u2029/nel/vt/cr-hidden  head/file/pj rc=1/1/1  KARTA_REGISTRY_INVALID: normalization differs …  (pj — KARTA_NE_SHTATNA)
crlf-hidden, crlf-hidden-in-K-line  rc=1/1/1  KARTA_REGISTRY_INVALID: source map line carries a non-LF line separator
crlf-all-live-map (CRLF 178, map без \r = normalized178)  head rc=1 «вердикт без раздела «## Карта классов»» (прежняя грамматика HEAD до реестра); file/pj rc=1 KARTA_REGISTRY_INVALID: normalization differs
cr-before-K15-live-map  head/file/pj rc=1/1/1  KARTA_REGISTRY_INVALID: source map line carries a non-LF line separator
map-element-u2028       head/file/pj rc=1/1/1  KARTA_REGISTRY_INVALID: map element is not a single LF line
B1_PROBE VARIANTS 13 SEAMS 3 MISMATCH 0   (rc=0)
```

Синтетика красная против дефекта. Та же проба на подкопии с production `57eda4e29:scripts/karta_registry.py` дала `MISMATCH 29`: 29 ложных допусков rc 0, в том числе `u2028-hidden/head,file,pj`, `cr-hidden/*`, `crlf-hidden/*`, `crlf-all-live-map/file,pj` и `cr-before-K15-live-map/*`.

Побайтность сохранена:
- CRLF-исходник при map без `\r` не принимается (`crlf-all-live-map` rc 1);
- map с `\r` в элементе запрещена схемой (`[^\r\n]+`);
- живой 178 принимается;
- честный LF-сосед принимается;
- ослаблений нет.

## Мутанты (подкопия `git clone --no-hardlinks . ./tmp/mut`, B `--repo .`, восстановление после каждого, `RESTORED clean`, подкопия удалена)

Раннер `tmp/rev232b/mutants.py`, логи `tmp/rev232b/logs/mut/`:

```text
M2-blob-prefix-12        rc=1 last='KLETKI 86 KRASNYH 1' RED=1 foreign-sha-last-hex
M2b-blob-prefix-39       rc=1 last='KLETKI 86 KRASNYH 1' RED=1 foreign-sha-last-hex
M2c-blob-startswith-36   rc=1 last='KLETKI 86 KRASNYH 1' RED=1 foreign-sha-last-hex
MB1-splitlines           rc=1 last='KLETKI 86 KRASNYH 9' RED=9 registry-cr-head,registry-cr-file,registry-cr-pj,registry-crlf-head,registry-crlf-file,registry-crlf-pj,registry-u2028-head,registry-u2028-file,registry-u2028-pj
MB1c-splitlines-keep-checks-strip-cr rc=1 last='KLETKI 86 KRASNYH 3' RED=3 registry-crlf-head,registry-crlf-file,registry-crlf-pj
MB1b-no-separator-checks rc=0 last='KLETKI 86 KRASNYH 0' RED=0   → С-5
MB1b-no-separator-checks-P (b1_probe) rc=0 MISMATCH 0          → С-5
OLD-production-B (57eda4e29) rc=1 last='KLETKI 86 KRASNYH 9' RED=9 registry-{cr,crlf,u2028}-{head,file,pj}
```

- **Б-2 закрыт (п.2).** Мутант M2, выживший в вызове 1, теперь краснит клетку поимённо: `REPO foreign-sha-last-hex RED API_RC,API_REASON,CLI_RC,CLI_REASON rc= 0 stdout= КАРТА: 17/17 зелёный`. Так же краснеют префикс 39 и `startswith`.
- **SDACHA подтверждена.** Утверждение «9 новых красных на production до ремонта» подтверждено своей мерой (OLD-production-B).

## Блоки

Нет.

## Советы (не блок; подробности — в `.review/2026-11-29-0121.md`)

- **С-1** (перенесён) — не ухудшился. Читатель реестра, 15 вызовов вперемежку на blob `contracts-229-v1.md`: медиана 0.235 с (`57eda4e29`) против 0.234 с (OBJECT), вывод тождествен. Полная дверь шла при load 25/17: 144.97 с против 195.35 с, rc 0/0. Замер шумный, в сравнение не идёт.
- **С-2, С-3, С-4** (перенесены) — затронутые ими строки в дельте не менялись.
- **С-5** (новый, 050 ACCIDENTAL, правило 4). Ветки `RAZDELITELY` (`scripts/karta_registry.py:99-100`, `:141-144`) не прижаты клеткой. Если их удалить (MB1b), результат B 86/0 и синтетика 39/39: отказ И5 даёт одно неравенство. Проверка элемента строже И2, где запрещены только CR/LF. Вреда в достижимом состоянии нет.

## Паразитная сложность (050), артефакты дельты

- **`stroki_lf`:**
  - (1) И5 — извлечение до LF;
  - (2) состояния нет;
  - (3) 1 файл (+ модель семьи);
  - (4) одна функция, аргумент — текст;
  - (5) `normalize`, сборка, клетки `registry-*`.

  ESSENTIAL.
- **`RAZDELITELY` + две ветки отказа:**
  - (1) И2 «самостоятельные строки» — частично, И5 — избыточно;
  - (2) состояния нет;
  - (3) 1;
  - (4) +2 текста причины;
  - (5) потребителя-клетки нет.

  ACCIDENTAL. Фрагмент и простая форма (`stroki_lf` без веток, проходит B 86/0) названы. Отсутствующего свойства приёмки нет, поэтому совет С-5.
- **Семья клеток `registry-{lf,cr,crlf,u2028}-{head,file,pj}` + ветка `normalization_separator` в `probe.py`:**
  - (1) И5/И8 на трёх швах, ЗАЩИЩАЕТ «от перекраски»;
  - (2) состояние — временные миры;
  - (3) probe.py + build.py + stabs.tsv + source.json, как у соседей;
  - (4) интерфейс B не вырос;
  - (5) CI-шаг `check:karta-krome-232-family-selftest`.

  ESSENTIAL.
- **Клетка `foreign-sha-last-hex` + стабы `st31-splitlines`, `st32-prefix12`, `st33-prefix39`, связь `st03-prefix`:**
  - (1) ЗАЩИЩАЕТ «буквальное равенство» ключа и И5;
  - (2) —;
  - (3) build.py → генерируемые stabs.tsv/source.json;
  - (4) —;
  - (5) `--stabs` в CI-шаге.

  ESSENTIAL. Стаб st31 побайтно равен прежней модели (sha256 `6948f225…`): это обратная мутация, Н-39 соблюдён, привязки задаёт код build.py.
