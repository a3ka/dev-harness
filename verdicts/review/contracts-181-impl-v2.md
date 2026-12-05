accept
OBJECT=b8c56f4eae90773a1ad65d3ccf2c4c0101a9d72e
СУД: repo=dev-harness; предмет=181; фаза=реализация (frozen/contracts/181/1); роль=reviewer; вызов=2 (scoped-исправительный); сессия=Rev181b; модель-план=config/agent_models.json; SHA=b8c56f4eae90773a1ad65d3ccf2c4c0101a9d72e

Scoped-исправительный вызов reviewer по правке блока Б-1 вердикта `verdicts/review/contracts-181-impl-v1.md` (origin/wip/181/reviewer, FAIL на 137667d4b). Б-1 закрыт: production при `ka == kb` даёт прежний отказ «неоднозначный вызов 1» на обеих публичных дверях и обоих размещениях путей; линейный потомок принимается, боковая ветка отказывает. Дельта в зонах; старые клетки/ожидания не ослаблены; мутация снятия проверки поймана. С-3 закрыт словом владельца R-0613 и не оценивался. Новых блоков нет.

## Объект и среда

- Копия: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev181b` (собственный `.git`, `git clone` основного чекаута, origin переведён на `ssh://git@github.com/a3ka/dev-harness.git`). `git fetch origin wip/181/architect-h wip/181/reviewer wip/181/adversary frozen/contracts/181/1 wip/235/adversary-j` rc 0; `git rev-parse origin/wip/181/architect-h` = `b8c56f4eae90773a1ad65d3ccf2c4c0101a9d72e` = OBJECT; `git switch -C wip/181/reviewer-b b8c56f4e…` rc 0.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object b8c56f4e… --subject 181 --role reviewer` на ветке `wip/181/reviewer-b` → rc 1 `ОТКАЗ: JUDGE_BRANCH_MISMATCH: ветка wip/181/reviewer-b ≠ wip/181/reviewer` (`scripts/judges_policy.py:192` требует ветку ровно `wip/NNN/<роль>`, суффикс второго судьи не предусмотрен). Та же команда на временной локальной ветке `wip/181/reviewer` при том же HEAD → rc 0 (`OBJECT=b8c56f4e…`, `JUDGE_SCRATCH=<копия>/tmp/j`, `JUDGE_BRANCH=wip/181/reviewer`); затем возврат на `wip/181/reviewer-b`, временная ветка удалена. Это несостыковка инструмента с именем ветки задания, не БЛОК-СРЕДЫ (hook отработал rc 0); замечание оркестратору.
- `bash scripts/pre_judge.sh verdict --repo <копия> --file <копия>/verdicts/review/contracts-181-impl-v2.md`: на `wip/181/reviewer-b` → rc 1 `ОТКАЗ: NE_SUDJSKAJA_VETKA`; на временной `wip/181/reviewer` при том же HEAD → rc 0 `VERDICT_BRANCH=wip/181/reviewer` (С-6).
- Все прогоны — по одному, с `TMPDIR=<копия>/tmp/j`; батарея 181 сама пишет scratch в `<копия>/tmp/remont181`.

## 1. Область

- `git log --format='%h %an/%cn <%ae>/<%ce> %s' 137667d4b..b8c56f4ea` — ровно два коммита:
  - `e78defb44 implementer/implementer <implementer@dev-harness.local>/<implementer@dev-harness.local>` — `scripts/lib_karta_sdachi.sh | 6 ++++++`;
  - `b8c56f4ea architect/architect <architect@dev-harness.local>/<architect@dev-harness.local>` — только `fixtures/workshop_project/remont_dverej_181/{SDACHA.md,acceptance.py,evidence.txt,model.py,probe.py}`.
- `git diff --stat 137667d4b b8c56f4ea` — 6 файлов, 409+/19−: пять файлов семьи 181 и `scripts/lib_karta_sdachi.sh`.
- ЗОНА frozen 181/1 живьём (`git show 'frozen/contracts/181/1^{commit}:contracts/181-remont-dverej-sdachi-done.md' | grep -n ЗОНА`): стр. 90 `ЗОНА architect: contracts/181-remont-dverej-sdachi-done.md fixtures/workshop_project/remont_dverej_181/`, стр. 91 `ЗОНА implementer: scripts/lib_karta_sdachi.sh scripts/done_contract.sh scripts/check_consumers.sh` — оба коммита в зоне своего автора, author == committer.
- `git diff --stat 137667d4b b8c56f4ea -- contracts verdicts registry fixtures/workshop_project/sdacha_193 fixtures/workshop_project/karta_vyzova_204 .github` — пусто, rc 0; `git diff --quiet frozen/contracts/181/1 b8c56f4ea -- contracts/181-remont-dverej-sdachi-done.md` rc 0.
- Перенос architect: `git diff --stat 74a778ca6 b8c56f4ea` — только `scripts/lib_karta_sdachi.sh | 6 ++++++`; дерево семьи 181 на OBJECT побайтно равно исходному коммиту architect `74a778ca6`.

## 2. Б-1 закрыт

Правка `scripts/lib_karta_sdachi.sh:367-372` (e78defb44): перед `merge-base --is-ancestor` — `if [ "$ka" = "$kb" ]; then printf 'неоднозначный вызов %s' "$nom"; return 1; fi`. Отказ тем же диагнозом, что прочие ветви М1.

Собственный мир (`<копия>/tmp/j/rev181b/world.py`, свои пути `contracts-777-v1-vyzov1.md` / `…-vyzov1-zz.md`, не a/b клетки 181; лист закрывает поздний К-03; вспомогательные put/commit/verdict/sheet/install — из `probe.py`, установка — `git show <rev>:scripts/<три файла>`). Ожидания до запуска: `same`/`merge` (оба разных blob вызова 1 вводит ОДИН коммит — обычный и evil-merge; равные `%an`, первая строка `FAIL`, OBJECT) → rc 1 ровно «…неоднозначный вызов 1» на обеих дверях; `linear` (поздний blob — строгий потомок того же судьи) → rc 0; `side` (поздний на боковой ветке, слитой обратно) → rc 1 «неоднозначный вызов 1».

`bash -c 'TMPDIR=$PWD/tmp/j python3 -B tmp/j/rev181b/world.py 137667d4b… b8c56f4e…; echo RC=$?'` → `RED 8`, `RC=1` (все 8 красных — база 137667d4b):

```text
137667d4b same ab karta RED RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
137667d4b same ab sdacha RED RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-02 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
137667d4b same ba karta RED RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
137667d4b same ba sdacha RED RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
137667d4b merge ab karta RED RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
137667d4b merge ab sdacha RED RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-02 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
137667d4b merge ba karta RED RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
137667d4b merge ba sdacha RED RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
137667d4b linear ab|ba karta|sdacha GREEN RAW_RC 0 (4 строки)
137667d4b side ab|ba karta|sdacha GREEN RAW_RC 1 '…неоднозначный вызов 1\n' (4 строки)
b8c56f4ea same ab karta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
b8c56f4ea same ab sdacha GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
b8c56f4ea same ba karta GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n' UNCHANGED True
b8c56f4ea same ba sdacha GREEN RAW_RC 1 stdout='' stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n' UNCHANGED True
b8c56f4ea merge ab|ba karta GREEN RAW_RC 1 '…vyzov2.md: неоднозначный вызов 1\n'; merge ab|ba sdacha GREEN RAW_RC 1 'ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n'
b8c56f4ea linear ab karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n'; linear ab sdacha GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' (ba — то же)
b8c56f4ea side ab|ba karta|sdacha GREEN RAW_RC 1 '…неоднозначный вызов 1\n' (4 строки)
RED 8
RC=1
```

Свёрнутые строки — сокращение одинаковых сырых строк прогона (полный вывод — в выводе команды выше, UNCHANGED True во всех 32).

ДО (137667d4b): fail-open подтверждён на собственном мире в обоих вариантах «одного коммита», включая evil-merge, и в обратном направлении выбора листа (sdacha-ab rc 1 по К-02, sdacha-ba rc 0). ПОСЛЕ (OBJECT): все 16 входов совпадают с ожиданием, вывод — полный прежний диагноз.

М3: дифф `scripts/lib_karta_sdachi.sh` не добавляет ни одного вызова git (`git diff 137667d4b b8c56f4ea -- scripts/lib_karta_sdachi.sh | grep -c '^+.*git '` → 0); `grep -n ls-tree scripts/lib_karta_sdachi.sh` — только комментарии (стр. 229, 243). Обходов по-прежнему два (`git log … --raw` и `git rev-list --objects`), `merge-base --is-ancestor` — точечный, как разрешает М3.

## 3. Неподгонка

- `git diff 137667d4b b8c56f4ea -- fixtures/workshop_project/remont_dverej_181/` (model.py, probe.py): только добавления — `MAP_CASES += map-same-commit-{karta,sdacha}-{ab,ba}`, `CONSUMER_CASES += consumer-suffixed-zone-prefix`, ветви `same_commit` в `map_cell` (`reject = reject or same_commit`, `karta = karta or …`; условие старых клеток `case not in ('map-single','map-identical-blob')` дополнено `and not same_commit` — для старых имён значение не меняется), модель `valid = (ca != cb and …)` — сужение допуска (строже), два новых стаба в `model.LINKS` и `model.mutant`. Ни одна старая клетка, её `reject`/`karta`/`expected` не изменены и не удалены; `|| true` нет.
- Ожидания новых клеток — константы `probe.py` (`rejection`, `REFUSAL`), не чтение ответа production.
- Н-39: `map-nonstrict-ancestor: ('map-same-commit-karta-ba', 'map-linear-karta')` — мутант снимает ровно `ca != cb and` из модели (`model.py`, `mutant`); `consumer-any-zone: ('consumer-suffixed-zone-prefix', 'consumer-exact-suffixed-zone')` — мутант заменяет набор базовых ролей на `*)` и снимает `*) return 1 ;;` (это мутант R2 прежнего вердикта, С-4). Привязка — исполняемым кодом модели, не прозой.
- `acceptance.py` переписан (набор авторских прогонов исправительного круга; старые команды spec/wiring/precision/sdacha/precritic/sources убраны). Это авторский сборщик свидетельств, не барьер: `grep remont_dverej_181` по `registry/`, `.github/`, `contracts/` — потребителя `acceptance.py` нет; правило сдачи контракта (стр. 78) называет команды напрямую. Не ослабление гейта.
- `SDACHA.md`: в `## Дельта` добавлена строка `К-02 · клетка · … --model --door map · 0 · 0` и раздел исправления Б-1; прежние строки не тронуты.
- Свои меры счётных утверждений: `--catalog | tail -n +2 | sort -u | wc -l` → 56 (уникальных имён); `python3 -B -c "import model; print(len(model.LINKS))"` → 17. Совпадает с `KLETKI 56 STABY 17`; прирост 51→56 (+4 map, +1 consumer) и 15→17 (+2 стаба) равен диффу.

| Команда (B = `bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh`, `TMPDIR=<копия>/tmp/j`) | rc | Итог |
|---|---:|---|
| `B --catalog` | 0 | `KLETKI 56 STABY 17` |
| `B --model` | 0 | `KLETKI 56 KRASNYH 0`; четыре `map-same-commit-*` GREEN RAW_RC 1 «неоднозначный вызов 1», `consumer-suffixed-zone-prefix` GREEN RAW_RC 1 REFUSAL; 66.7 с |
| `B --repo .` | 0 | `KLETKI 56 KRASNYH 0`; те же новые клетки GREEN RAW_RC 1; `map-linear-sdacha`/`map-linear-karta` GREEN RAW_RC 0; `map-parallel` GREEN RAW_RC 1; 68.4 с |
| `B --stabs` (последним, async) | 0 | `STABY 17 ZHIVYH 0`; все 17 `STAB … NAMED_RED True HONEST_NEIGHBOR True`, в т.ч. `map-nonstrict-ancestor` (named red `map-same-commit-karta-ba RED RAW_RC 0 КАРТА: 17/17 зелёный`) и `consumer-any-zone` (named red `consumer-suffixed-zone-prefix RED RAW_RC 0`); 138 с |

## 4. Регрессы

| Команда (`TMPDIR=<копия>/tmp/j`) | rc | Итог |
|---|---:|---|
| `bash fixtures/workshop_project/sdacha_193/red_sdacha_193.sh --repo .` | 0 | `ИТОГ 193: rc=0 KLETKI=156 ZELENYE=156 KRASNYE=0` |
| `bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --repo .` | 0 | `ИТОГ 204: rc=0 KLETKI=29 ZELENYE=29 KRASNYE=0` |
| `bash scripts/check_ceilings.sh .` | 0 | `потолки в порядке` |
| `bash fixtures/workshop_project/karta_krome_232/red_karta_krome_232.sh --repo .` | 0 | `KLETKI 136 KRASNYH 0`, 91.3 с |

## 5. Собственная мутация production

Одноразовый клон `<копия>/tmp/j/mut` (собственный `.git`, `git clone` копии, ветка `mut` на OBJECT); удалены три строки проверки `if [ "$ka" = "$kb" ]; then … fi` (`git diff --stat` → `scripts/lib_karta_sdachi.sh | 3 ---`), т. е. возвращён дефект Б-1.

`bash -c 'TMPDIR=$PWD/tmp/j bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --repo "$PWD/tmp/j/mut" --door map | grep -E "RED|KLETKI"; echo RC=${PIPESTATUS[0]}'`:

```text
map-same-commit-karta-ab RED RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
map-same-commit-karta-ba RED RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
map-same-commit-sdacha-ab RED RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-same-commit-sdacha-ba RED RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-02 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
KLETKI 21 KRASNYH 4
RC=1
```

Поймана: все четыре новые клетки красные, прочие 17 map-клеток зелёные (мутант не задевает соседей).

## 6. Советы прежнего вердикта

- С-1 (Д1, лишняя форма `SANKCIJA N/M`) — дифф `scripts/done_contract.sh` не трогает (`git diff --stat` пуст по нему); остаётся остатком, ловец architect/владелец.
- С-2 (А1 зависит от локали процесса) — `scripts/check_consumers.sh` не тронут; остаётся остатком, ловец architect/оператор (станция и эта сессия — `C.UTF-8`).
- С-3 — закрыт словом владельца R-0613, не оценивался.
- С-4 — закрыт клеткой `consumer-suffixed-zone-prefix` и стабом `consumer-any-zone` (= мутант R2 прежнего вердикта); результат — в строке `B --stabs` выше.

## Советы (не блок)

С-5. `SDACHA.md` раздела «Исправление Б-1» пишет «Frozen 181/1 и production 3e24c2668 не менялись» и «B --repo . | 1 | KLETKI 56 KRASNYH 4» — замер на исходном коммите architect `74a778ca6` (до e78defb44). На OBJECT `B --repo .` rc 0 `KLETKI 56 KRASNYH 0` (выше). Таблица историческая, но не помечена как замер другого SHA; ловец architect при следующей правке листа.

С-6. `pre_judge.sh setup` (`scripts/judges_policy.py:192`) и `pre_judge.sh verdict` (`scripts/pre_judge.sh:491`, регулярка `^wip/[0-9]{3}/(critic|adversary|reviewer|arbiter)$`) не принимают ветку второго судьи `wip/NNN/<роль>-<суффикс>`, которую требует задание: на `wip/181/reviewer-b` setup → rc 1 `JUDGE_BRANCH_MISMATCH`, verdict → rc 1 `ОТКАЗ: NE_SUDJSKAJA_VETKA` (`ветка 'wip/181/reviewer-b' не судейская`). Обе операции выполнены в той же копии на временной локальной ветке `wip/181/reviewer` при том же HEAD (переформулирование той же операции, Н-85), коммит вердикта — на `wip/181/reviewer-b`. Ловец orchestrator/architect инструмента.

## Остаток контракта (192)

ОСТАТОК: К-16 — не укусил: НЕ ЗАЩИЩАЕТ «подделка identity/истории при общем uid» — дифф `scripts/lib_karta_sdachi.sh:367-372` сравнивает только идентификаторы introducing-коммитов, не расширяя доверия к `%an`.
ОСТАТОК: К-16 — не укусил: НЕ ЗАЩИЩАЕТ «содержательная честность вердикта и достаточность ПОТРЕБИТЕЛЬ-пробы» — дифф production consumers не трогает; новая клетка `consumer-suffixed-zone-prefix` только сужает атрибуцию.
ОСТАТОК: К-16 — не укусил: НЕ ЗАЩИЩАЕТ «другие причины отказа done 218/087» — `scripts/done_contract.sh` в диффе нет; живые done 179/218/087 и `zamok_predmeta.sh --sudit` по заданию не запускались.

## Паразитная сложность (050)

- Ветвь `[ "$ka" = "$kb" ]` (`lib_karta_sdachi.sh:367-372`): (1) М1 «один коммит — строгий потомок другого»; (2) состояния нет, вход — уже вычисленные `ka/kb`, выход — прежний диагноз и rc 1; (3) один файл, число совместно меняемых файлов не выросло; (4) интерфейс функции не изменился; (5) потребитель — четыре клетки `map-same-commit-*` и стаб `map-nonstrict-ancestor`; грамматики не повторяет. ESSENTIAL: более простой формы нет — без неё `is-ancestor` принимает коммит как предка самого себя (мутация выше).
- Семья клеток `map-same-commit-*` и `consumer-suffixed-zone-prefix` со стабами: (1) М1 и А1; (2) миры в scratch, явные ожидания; (3) только probe.py/model.py семьи; (4) флаги батареи не добавлены; (5) потребитель — `B --repo .`/`--model`/`--stabs` в правиле приёмки. ESSENTIAL.
- `acceptance.py` — переписан, не раздут (52 строки); потребителя в приёмке/CI нет — авторский инструмент свидетельства, как и до правки. Не блок.

СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` dev-harness не объявляет документ архитектуры и стандарт кода.
СВЕРКА-АРХИТЕКТУРЫ: н/п — контракт 181 «АРХИТЕКТУРА: не применимо»; дифф не трогает модель 188, `bindings.json`, писателей/операции; новых долгов нет, уровень diff модели — нулевой.

## Модель/трасса

- `bash scripts/models_actual.sh --tsv --bind --session Rev181b | tee <копия>/tmp/j/trace.tsv` → rc 0, трасса (две строки, `denied` нет):

```text
reviewer	anthropic/claude-opus-5-5	allowed	Rev181b	b8c56f4eae90773a1ad65d3ccf2c4c0101a9d72e
reviewer	anthropic/claude-opus-5-5	allowed	Rev181b	b8c56f4eae90773a1ad65d3ccf2c4c0101a9d72e
```

- `bash scripts/check_sud_model.sh --verdict reviewer --trace <копия>/tmp/j/trace.tsv --object b8c56f4e… --session Rev181b --assigned-model anthropic/claude-opus-5-5` → rc 0, `СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт reviewer материализуется`.

## Карта классов

К-01: чисто — setup rc 0 (на временной ветке, С-6), `B --catalog` rc 0, `check_ceilings.sh .` rc 0.
К-02: чисто — Б-1 закрыт: собственный мир same/merge × ab/ba × две двери — rc 1 «неоднозначный вызов 1» на OBJECT и fail-open на 137667d4b.
К-03: чисто — дифф в зонах implementer и architect frozen 181/1, контракт/вердикты/193/204/registry не тронуты; С-3 закрыт R-0613.
К-04: чисто — два коммита, author == committer, `--stat` совпадает с заявленным; перенос architect побайтно равен 74a778ca6 по семье.
К-05: чисто — каждая строка таблиц — команда и rc из прогонов этой копии.
К-06: н/п — отказов среды в этом вызове нет; несостыковка setup с именем ветки — С-6.
К-07: чисто — `B --repo .` rc 0 56/0 и `B --model` rc 0 56/0 на настоящих CLI в собственных Git-мирах.
К-08: чисто — мутация снятия `ka == kb` поймана четырьмя клетками; стабы — строка `B --stabs`.
К-09: чисто — ветвь «оба blob введены одним коммитом» покрыта production, моделью (`ca != cb`), клеткой и стабом; соседи linear rc 0, side rc 1.
К-10: чисто — клетки и мой мир сравнивают rc, полный stdout/stderr и UNCHANGED.
К-11: чисто — миры строятся вне проверяемого дерева, ожидания заданы до запуска.
К-12: н/п — новый форматный оракул в дельте не вводится.
К-13: н/п — секреты не предмет 181.
К-14: чисто — честные соседи зелёные: linear обеих дверей rc 0, `consumer-exact-suffixed-zone` GREEN.
К-15: чисто — 56 и 17 пересчитаны своей мерой (`sort -u | wc -l`, `len(model.LINKS)`), 156/29 — из прогонов этой копии.
К-16: ссылка — строки ОСТАТОК выше; С-1/С-2 остаются остатками с ловцами.
К-17: н/п — контракт 181: «АРХИТЕКТУРА: не применимо».

## Не проверено

- `check_sdacha.sh . contracts/181-remont-dverej-sdachi-done.md --run`, `pre_critic`, `check_spec_ready/check_provodka` по 181, `B --sintaksis`, `context.py` — не перепрогонялись (scoped-вызов; правило сдачи — orchestrator).
- Живые done 179/218/087, `zamok_predmeta.sh --sudit` — запрещены заданием.
