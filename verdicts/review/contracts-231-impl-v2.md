FAIL
OBJECT=4bda485250302bee937eced084cfc8ba4a9930eb
СУД: репо=dev-harness; предмет=231; фаза=реализация; роль=reviewer; вызов=2 (узкий; scoped после FAIL); сессия=Rev231b; модель-факт=anthropic/claude-opus-5-5 (метаданные станции, поле Model); дельта 80d3c5bbb..OBJECT — owner 0daf54f26 (≡ cc27e5344, `git range-diff` «=») и eaa9e70c3 (≡ b62dc2462, «=»), обе с committer orchestrator, плюс orchestrator 4bda48525; предыдущий: archive/231/reviewer-v1-fail-5541b15c2 FAIL

# Reviewer 231 — реализация, вызов 2 (узкий, по дельте после FAIL вызова 1)

**БЛОКИРУЕТ: да — Б-3, Б-4, Б-5, Б-6.** Находки с местами — в `.review/2026-11-28-2312.md` (`status: ready`).

Б-1 и Б-2 вызова 1 закрыты. Прогоны при TMPDIR вне чекаута:

| Батарея | Итог |
|---|---|
| 223 | 51/0 |
| 992 | `cases=25 failures=0` |
| 224 `--repo .` | 100/0 |
| 224 `--model` | 100/0 |
| 224 `--stabs` | `STABY 23 SVJAZI 62 ZHIVYH 0` |

Не закрыто три вещи:

- Б-3 — паритет: остался неиспользуемый `action.yml`, `check:ci-parity` rc 1.
- Б-4 — среда CI: `ci_sreda_jsonschema.sh` на runner'е падает, потому что pip не может снять debian-пакет jsonschema 4.10.3. CI PR #1456 на OBJECT красен во всех 14 джобах, тяжёлые падают до первого ключа.
- Б-5 — тегов заморозки 224/2, 201/2, 231/1 на origin нет.

Новый блок Б-6 — ответ на пункт консультанта m2837. У сверки вызова записи с именем `-impl-vN-vyzovM` при поколении фазы нет ловца ни в 224, ни в 231. Мутант mP живой в обеих батареях и даёт ложное принятие противоречивой записи. То же у `-impl-aN`.

## Область правки

`git diff --stat 80d3c5bbb..OBJECT`: 31 файл, +315/−102. Цифры задания «27 файлов +270/−98» относятся к одному коммиту `cc27e5344` (`git show --stat`). Сводно: 27 + 3 (`ci_sreda`, `run_ci_lane`, `verify_antiplacebo`) + 1 (`ci.yml`) = 31.

| Коммит | Автор / committer | Файлы | Зона |
|---|---|---|---|
| 0daf54f26 | owner / orchestrator | `arch_ci_review_223/probe.py`, `freeze_contract/fail_closed_992.py`, `svezhest_verdikta_done_224/{build.py, model/done_contract.sh, source.json, stabs/st02…st23}` | owner-патч по R-0212 п.2 — вне моей оценки зон (слово владельца) |
| eaa9e70c3 | owner / orchestrator | `scripts/ci_sreda_jsonschema.sh` (новый), `scripts/run_ci_lane.sh` (+7), `scripts/verify_antiplacebo.sh` (+6) | то же |
| 4bda48525 | orchestrator | `.github/workflows/ci.yml` (−4: два `uses: ./.github/actions/pin-jsonschema` и комментарии) | ЗОНА orchestrator 231 ✓ |

Пустой дифф `git diff --stat 80d3c5bbb..OBJECT` дают:

- `scripts/done_contract.sh`;
- `fixtures/workshop_project/done_round_compat_231`;
- `contracts`, `config`, `registry`, `verdicts`;
- `svezhest_verdikta_done_224/probe.py` и `stabs.tsv`.

Production, frozen 231 и клетки 231 после вызова 1 не менялись, как и заявлено.

Атомарность: у каждого коммита одна задача и ссылка на 231.

## Проверки не переписаны под код

Ожидания соседей не тронуты. Меняются только мир (установка двери) и эталон-вывод 224.

- 223 `probe.py` +14/−0: в `suite()` добавлены `git init` установки и коммит `config/done_forms*.json` с `ops/server/validators.tsv`. Ожидания и состав клеток не тронуты.
- 992 `fail_closed_992.py` +13/−1: копируются `validate_std.sh/.py`, конфиг кладётся в коммит F мира. Строк ожиданий `CASES` в диффе нет.
- 224: `probe.py`/`stabs.tsv` в дельте не менялись. `source.json` меняет только 23 хеша `nositeli`: model и st02…st23, а st01 равен station. `kletki 100`, `svjazi 62` прежние. Против origin/main a835907dc `probe.py` отличается теми же двумя ожиданиями CONFLICT → DUPLICATE и `install`, что я принял в вызове 1. `stabs.tsv` равен main.
- Эталон 224 (`model/done_contract.sh`, `build.py` SELECTOR) получил блок plain-вызова из записи (`declared='' version="$call"`). Это та же семантика, что у production `:246–251` при `plain_call_from_record: true`. С фазой production сбрасывает `declared`, но фазовая ветка тут же ставит `declared="$call"`; итог совпадает.
- `st06-metadata-ignored` перенацелен. Старая подмена `[ "$call" = "$declared" ]` → `[ -n "$declared" ]` стала ненаблюдаема клетками 224 после ожидания DUPLICATE. Новая подмена `: # record call ignored` в новом блоке: те же две клетки `review-/adversary-conflict` её ловят (`--stabs` ниже). Это не ослабление ожиданий. Но строка сверки call/declared в эталоне 224 осталась без стаба 224 (мутант mE живой в 224), см. раздел «Сверка call/declared».

## Регресс (сырые rc; каждая команда по одному разу)

Среда: копия на OBJECT, `PYTHONDONTWRITEBYTECODE=1`, пин shellcheck 0.11.0.

«TMPDIR вне чекаута» воспроизведён так же, как в вызове 1. TMPDIR лежит внутри вложенного пустого `git init` без HEAD (`tmp/rev231b/indep`). Установка, которую мир не сделал Git-репозиторием, не видит конфига родителя. Так ведёт себя CI-runner, где TMPDIR вне checkout.

| Команда | rc | Числа / сырой хвост | с |
|---|---|---|---|
| `bash fixtures/workshop_project/arch_ci_review_223/red_arch_ci_review_223.sh --repo .` | 0 | `KLETKI 51 KRASNYH 0` (своей мерой: `grep -c GREEN` = 51) | 174 |
| `python3 -B fixtures/freeze_contract/fail_closed_992.py` | 0 | `cases=25 observations=25 failures=0 not_applicable=0` | 49 |
| `bash …/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .` | 0 | `KLETKI 100 KRASNYH 0` (`grep -c '^REPO .* GREEN'` = 100) | 385 |
| `… red_svezhest_verdikta_done_224.sh --model` | 0 | `KLETKI 100 KRASNYH 0` (вызов 1: 100/2) | 411 |
| `… red_svezhest_verdikta_done_224.sh --stabs` | 0 | `STABY 23 SVJAZI 62 ZHIVYH 0` (своей мерой: 62 уникальные пары `стаб клетка RED`, 23 уникальных стаба; `st06` ловят `review-/adversary-conflict`) | 642 |
| `bash …/done_round_compat_231/red_done_round_compat_231.sh --repo .` | 0 | `KLETKI 110 KRASNYH 0` (108 `REPO … GREEN` + 2 install224) | 396 |
| `… red_done_round_compat_231.sh --stabs` | 0 | `STABY 30 SVJAZI 82 ZHIVYH 0` (81 строка `^stabs/… RED` + 1 scripts-only) | 838 |
| `bash fixtures/_krasnye_087.sh` (чистый клон OBJECT `--shared`, без `tmp/`) | 0 | `ИТОГ 087: клеток ok=110 КРАСНО=0; стаб-пак: поймано 31/31 (subject)` | 117 |
| `bash scripts/gen_ci_steps.sh --check` | 0 | — | |
| `bash scripts/check_ci_weights.sh` | 0 | `ok: веса по замеру: 142 ключей` | |
| **`npm run check:ci-parity`** | **1** | **`расхождений: 1`** — `FAIL …/.github/actions/pin-jsonschema/action.yml:12: шаг вне разбираемого подмножества: подстановка команды $(...)` (вызов 1: 3) → Б-3 | |
| shellcheck 0.11.0 `-f gcc scripts/ci_sreda_jsonschema.sh`; `bash -n` трёх скриптов | 0; 0 | — | |

223 на main в вызове 1 (614ab81ef, тот же режим TMPDIR) дал 51/0, 992 — `failures=0`. Числа клеток соседей дельта не изменила.

Пробой двери на реальном дереве origin/main a835907dc (`tmp/rev231b/realtree2.sh`): клон `--shared`, для OBJECT в коммит положены `scripts/ config/ ops/server/validators.tsv` OBJECT, `bash scripts/done_contract.sh contracts/NNN-*.md "rev231b probe" <клон>`.

| Предмет | дверь main | дверь OBJECT |
|---|---|---|
| 114 | rc 1 `VERDICT_ROUND_CONFLICT: review: …114-impl-v3.md` | rc 1 `VERDICT_ROUND_DUPLICATE: review: 1000000000: …114-impl-v3.md` (С-2) |
| 207 | rc 1 `VERDICT_ROUND_CONFLICT: review: …207-impl-v1.md` | rc 1 `потребители 116 красны: …` — круг пройден, отказ другой двери |
| 226 | rc 1 `VERDICT_ROUND_CONFLICT: review: …226-impl-v1.md` | rc 1 `потребители 116 красны: …` — review пройден. Adversary выбирается после 116 (`:809` < `:1059`); `contracts-226-impl-v2.md:3` несёт `вызов=аттестат` (С-1, вызов 1) |
| 227 | rc 1 `VERDICT_ROUND_CONFLICT: review: …227-impl-v1.md` | rc 1 `потребители 116 красны: …` — круг пройден |

`VERDICT_ROUND_CONFLICT` по 207/226/227 review исчез. Остаются 114 DUPLICATE по инв. 2 и 5 и 226 adversary `вызов=аттестат`: оба известны.

## Среда CI (Б-3/Б-4)

Хуки аддитивны: в `run_ci_lane.sh` и `verify_antiplacebo.sh` дифф состоит только из `+`-строк.

- `run_ci_lane.sh`: `[ -f scripts/ci_sreda_jsonschema.sh ]` идёт от cwd, как и реестр. Отказ среды прерывает lane (`|| exit $?`).
- `verify_antiplacebo.sh`: `[ -f "$SCRIPTS/ci_sreda_jsonschema.sh" ]` от ROOT, под `set -euo pipefail` (`:84`). Отказ rc 2 тоже прерывает. Тестовые корни без скрипта пропускают хук.

Поддельные `python3`/`sudo` в одноразовой копии (`tmp/rev231b/sreda.sh`, журнал вызовов; копия удалена):

| Вход | rc | Вызовы / вывод |
|---|---|---|
| `GITHUB_ACTIONS=` | 0 | вызовов нет |
| CI, версия совпала | 0 | только проба `python3 -c … 4.26.0` |
| CI, версия не совпала, sudo rc 0 | 0 | `sudo -n python3 -m pip install -q --break-system-packages jsonschema==4.26.0` |
| CI, версия не совпала, sudo rc 1 | 2 | `ci_sreda_jsonschema: ОТКАЗ: jsonschema==4.26.0 не установлен (sudo -n pip)` |
| CI, в пинах нет строки `jsonschema` | 2 | `ОТКАЗ: нет строки пина jsonschema в …/nopin.tsv` |
| CI, файла пинов нет | 2 | `ОТКАЗ: нет строки пина jsonschema в …/absent.tsv` |
| CI, настоящий python3 станции (4.26.0), `sudo` — функция-ловушка | 0 | вывода нет, sudo не вызван — установка идемпотентна |

CI PR #1456 (`gh pr checks 1456 --repo a3ka/dev-harness`, `gh api …/runs/46188607913/jobs`): `headSha=4bda48525…`, `completed failure`.

- Падают 14 джоб: l1–l7, ap1–ap5, legkij, obshchij. `klass` — pass. `vorota` и `tyazhelyj-itog` пропущены.
- Причины по сырым логам:
  - l6 (141114112320), ap2 (141114112464), legkij (141114041608): `ERROR: Cannot uninstall jsonschema 4.10.3, RECORD file not found. Hint: The package was installed by debian.`, затем `ci_sreda_jsonschema: ОТКАЗ: jsonschema==4.26.0 не установлен (sudo -n pip)` и `exit code 2`. У остальных lane и шардов тот же шаг падает за 11–26 с. [INFERENCE] Причина у них та же; лог я открыл у трёх джоб.
  - obshchij: шаг «Проверка паритета с CI» — Б-3.
- Ни одна батарея в CI до ключей не дошла. CI ничего не подтверждает: Б-4 не закрыт, а расширен с ap2 на все джобы.

## Сверка call/declared для имён `-impl-vN-vyzovM` (пункт консультанта m2837)

Стабы 224 (`stabs.tsv`): 23 стаба, 62 связи. Ни один не мутирует строку сверки (`model :213` / production `:263`). `st06` теперь мутирует блок plain-вызова, `st16`/`st17` — фазовую ветку (поколение ≠ версия, фаза без вызова).

Где `declared` непуст на строке сверки:

| Ветвь | Production | Ловец |
|---|---|---|
| (в) явное имя без поколения | `declared=M` из имени (`:157`) | 231 `explicit-unchecked` ← `review-/adversary-explicit-conflict` |
| (а) явное имя с `фаза=реализация vN` | `declared=M`, проверка поколения `:257–258` | **нет** |
| (б) `-impl-aN` (numbered) | `declared=N` (`:155`) | **нет** |
| фаза у не-явного имени | `declared="$call"` (`:260`) — тавтология | н/п |
| legacy | отдельная проверка `:241–245` | 231 (вне вопроса) |
| plain при `plain_call_from_record` | `declared=''` (`:249`) | 224 `st06` (новый) |

Мутанты — по одному прогону на батарею; клоны OBJECT с одной заменой, закоммиченной в клоне (`tmp/rev231b/mutant.sh`):

| Мутант | 224 `--repo <клон>` | 231 `--repo <клон>` | Прямая мера вреда (`tmp/rev231b/selector.sh`: `_select_round_verdict` из файла двери, правила из `config/done_forms.json`) |
|---|---|---|---|
| mE: `:263` `[ "$call" = "$declared" ]` → `[ -n "$declared" ]` (старый st06) | rc 0, `100/0` — **живой** | rc 1, `KLETKI 110 KRASNYH 4` (`review-/adversary-explicit-conflict`, `review-/adversary-config-call-disabled`) — пойман | — |
| **mP**: в явной ветке после `[ "$version" = "$phase_version" ] \|\| die` добавлено `declared=''` | rc 0, `100/0` — **живой** | rc 0, `110/0` — **живой** | `impl-v2-vyzov2` + `СУД: фаза=реализация v2; вызов=3`: честная rc 1 `done: VERDICT_ROUND_CONFLICT: review: …`; mP rc 0 `SELECTED … first=accept` |
| **mN**: `numbered) : ;;` → `numbered) declared='' ;;` | rc 0, `100/0` — **живой** | rc 0, `110/0` — **живой** | `impl-a1` + `СУД: вызов=2`: честная rc 1 CONFLICT; mN rc 0 `SELECTED` |

Контроли на той же мере, честная дверь:

- `impl-v2-vyzov2` + `вызов=2` → rc 0;
- `impl-a1` + `вызов=1` → rc 0;
- `impl-v1-vyzov2` + `вызов=3` → rc 1 CONFLICT.

Форма (а) живая: `verdicts/adversary/contracts-186-impl-v2-vyzov2.md` несёт `фаза=реализация v2 …; вызов=2/2`, и клетки 224 `historic186`/`record-adversary-*` везут её с совпадающим вызовом. Обязательство — frozen 231 инв. 3 и 4. Мутант — ложное принятие, достижимо без подмены Git/PATH/установки → **Б-6** (architect, v+1 231; стабы привязывает architect по коду — Н-39).

## Свои мутанты вызова 1 (С-4)

mF, mI и mA по-прежнему живы. Мера: `git diff --stat 80d3c5bbb..OBJECT -- scripts/done_contract.sh fixtures/workshop_project/done_round_compat_231` пуст. Production и батарея побайтно те же, что в вызове 1: исход прогонов детерминирован кандидатом, повтор не нужен. Вред прежний: mF/mI — без ложного done, mA ловит семья 201. Это остаётся советом С-4.

## Остатки

- ОСТАТОК: НЗ-1 (согласованная ложь суда / удаление позднего вердикта) — не укусил: дельта не трогает `verdicts/`.
- ОСТАТОК: НЗ-2 (компрометация Git/PATH/установки) — не укусил. Требование «установка = Git-репозиторий с конфигом на HEAD» теперь выполнено в мирах 223/992/224 (дельта `0daf54f26`), и при TMPDIR вне чекаута они зелёные. Остальные соседи прошли CI вызова 1 (run 46171709494: l2/l6/l7/ap1/ap3–5 — success).
- ОСТАТОК: НЗ-3 (незаконный пересмотр frozen) — укусил: Б-5 без изменений.
- ОСТАТОК: НЗ-4 (независимые дефекты; ловцы — семьи 187/201/213/992/996) — 992 больше не укусил: `failures=0`. Новое — среда CI (Б-4) не даёт CI исполнить ни одну семью. Это не дефект двери, но ловец НЗ-4 в CI сейчас выключен.

## Норма 050 (паразитная сложность)

- `scripts/ci_sreda_jsonschema.sh`:
  - (1) не контрактное свойство 231, а среда CI для `validate_std json`, которого требует frozen 231 `:187` (setting);
  - (2) состояние — системный пакет runner'а, побочный эффект; в выводе виден только отказ;
  - (3) версия — один источник, `ops/server/validators.tsv`;
  - (4) интерфейс — env `GITHUB_ACTIONS`, `VALIDATE_STD_PINS`, rc 0/2, без аргументов: мелкий, по делу;
  - (5) потребители — `run_ci_lane.sh` и `verify_antiplacebo.sh`.
  - ESSENTIAL по свойству, но форма не проходит строку приёмки «CI зелёный»: Б-4. Совет С-5 — нет перепроверки после установки.
- Хуки в `run_ci_lane.sh`/`verify_antiplacebo.sh`:
  - (1) то же свойство;
  - (2) без нового состояния;
  - (3) два места вызова одного скрипта; одно место (общий вход CI) нашлось бы только в ci.yml, а К5 087 его запрещает;
  - (4) н/п;
  - (5) CI.
  - ESSENTIAL.
- Установка Git в мирах 223/992 (+14/+13):
  - (1) frozen 231 `:187`;
  - (2) явное: коммит установки в мире;
  - (3) 3 копии одного шаблона (223, 992, 224 `install`), выросло с 1 до 3;
  - (5) батареи соседей.
  - ESSENTIAL. Общий установщик сократил бы (3), но строк приёмки это не меняет — не находка.
- Блок plain-вызова в эталоне 224 + 22 перегенерированных стаба:
  - (1) R-0162, ожидание DUPLICATE;
  - (3) `build.py` генерирует стабы — меняется один SELECTOR;
  - (5) `--model`/`--stabs` 224.
  - ESSENTIAL.
- `.github/actions/pin-jsonschema/action.yml` — потребителя нет (ci.yml его больше не зовёт), а паритет он краснит. ACCIDENTAL:
  - фрагмент — весь файл;
  - отсутствующее свойство — нет потребителя;
  - более простая форма — удаление; та же строка приёмки (`check:ci-parity` rc 0, как на main) проходит.
  - Блок Б-3.

## Сверки

- СВЕРКА-АРХИТЕКТУРЫ: н/п — контракт: «АРХИТЕКТУРА: н/п — ремонт станционного писателя без продуктовой модели 188». В дельте нет `bindings.json`, новых писателей и операций. Долг не расширен, диффа модели нет, уровня L1–L3 нет.
- СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` станции не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (как в вызове 1).
- Режим проекта 996: sourceCanon не объявлен; мобильного экрана нет.
- ПРОВОДКА (038): шаг 231 в `registry/ci-steps.tsv` в дельте не менялся (`gen_ci_steps --check` rc 0). Среда для шага — Б-4.
