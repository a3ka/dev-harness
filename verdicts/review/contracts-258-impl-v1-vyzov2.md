FAIL
OBJECT=d2666b0b98aaebfea150378faae7be60c4a2bd9c
СУД: repo=dev-harness; предмет=258; фаза=реализация v1; роль=reviewer; вызов=2; сессия=Reviewer258b; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=d2666b0b98aaebfea150378faae7be60c4a2bd9c; предыдущий=verdicts/review/contracts-258-impl-v1-vyzov1.md

## Решение

FAIL. Это исправительный вызов по норме 246. Проверялось только исправление Б1, Б2 и О1 из вызова 1 (`verdicts/review/contracts-258-impl-v1-vyzov1.md`, ветка `wip/258/reviewer-vyzov1`) на новом OBJECT.

- **Б2 закрыт.** `GIT_LITERAL_PATHSPECS`, `GLOB` и `ICASE` больше не меняют исход, все 32 env-клетки на новом коде зелёные. На 2b1306629 они красные.
- **О1 закрыт.** Есть клетки `*-fence-close-four` и `*-fence-close-three`, стабы `review-indent/{done,make}` пойманы.
- **Б1 закрыт по моим трём воспроизведениям А/Б/В, но не по закрывающему свойству.** Объявление класса, которое CommonMark относит к цитате или fence внутри элемента списка, по-прежнему открывает быстрый маршрут: done ставит fast-тег, make выдаёт fast-манифест. Это **Б1-К**, блок. Дефект существовал и на 2b1306629, исправление его не внесло, но и не закрыло.
- **Б3 — регресс, внесённый исправлением, блок.** Одиночный CR перед fence-разделителем или перед `## ` на 2b1306629 давал `not-fast`, на OBJECT даёт `fast`, и done ставит тег. По CommonMark строка класса здесь лежит внутри fenced-блока либо после первого `## `. Источник — моя же формулировка закрывающего свойства в вызове 1: «границы строк — только LF или CRLF». Её нужно было ограничить самой строкой объявления (И1, «самостоятельная строка») и счётом строк И4, а не блочной структурой Markdown. Implementer выполнил её буквально. Блок держится на наблюдаемом регрессе (вход был not-fast, стал fast-тегом), а не на тексте моей формулировки.

Б1-К и Б3 нарушают И1 («только … вне fenced-блоков/цитат», «в преамбуле … до первого `## `»), И9(а) («слово в … fence/цитате → rc1 „контракт не заморожен“, без пака/манифеста») и ЗАЩИЩАЕТ п.1 («от занижения класса через слова карточки … fail-closed»). Оба состояния достижимы: это committed-карточка стандартной формы, в которой заменена одна строка класса.

Отказ того же класса (Б1), что и в вызове 1. По роли («два отказа по одной причине — созывается арбитр») решение об арбитре — за orchestrator. Б2 и О1 повторно не открываются.

## Окружение

- Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t1cf55d505/m`, ветка `wip/258/reviewer`, `git rev-parse HEAD` = OBJECT.
- В исходном окружении было четыре переменные GIT_* (`GIT_EDITOR`, `GIT_PAGER`, `GIT_SEQUENCE_EDITOR`, `GIT_TERMINAL_PROMPT`). Перед прогонами они сняты через `unset`. Проверка `env | grep -c '^GIT_'` в начале прогона показала `GITENV=0`.
- Переменные прогона: `TMPDIR=/tmp/tmp.GVhKroK2oo` (`mktemp -d`), `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`, `SDACHA_TIMEOUT_SEK=1800`, `SDACHA_BUDZHET_SEK=3500`.
- Собственные пробы шли с `TMPDIR=/tmp/dev-harness-verify/rv258b/tmp`. Прежний production собран там же: `oldfull` = `git clone --shared` копии плюс `git checkout 2b1306629 -- scripts` (6 файлов, `+30 −138`). Код проб передавался через `python3 -B -c` и не сохранялся.
- Батарея шла последовательно. После `verify.py --after` изменились `evidence.json` и `evidence.txt`, они восстановлены `git checkout --`. `git status --short` пуст.
- Модель-факт: `bash scripts/models_actual.sh --tsv --bind --session Reviewer258b` rc0, две строки `reviewer	anthropic/claude-opus-5-5	allowed	Reviewer258b	d2666b0b9…`.

## Таблица (а)–(е)

| Пункт | Проверено | Как | Результат |
|---|---|---|---|
| (а) Б1, три воспроизведения | А `bt-info`, Б `u2028` и `fs` (`\x1c`), В `lazy-quote` и `lazy-quote-crlf` | CLI `lib_fast_track.py classify` на committed-блобе (отдельный git-репо, карточка `probe.card("done-fence-<v>")`), новый и старый production; эталон `markdown_it.MarkdownIt("commonmark")` 3.0.0; двери — `probe.evaluate` (done) и `lifecycle` (make) | новый: все `not-fast` rc0; старый: все `fast`; CommonMark: класс скрыт. done-* rc1 без тега, make-* rc1 без fast-манифеста |
| (а) честные соседи | `single`, `quote-blank`, `quote-blank-crlf`, `tilde-bt-info-closed`, `u2028-lf`, `close-three`, `done-crlf-card`, `done-green` | те же двери | все rc0, тег на H (`TAG_EFFECT` чист), make-single rc0 с `fast-track`. CRLF≡LF: `lazy-quote-crlf` ≡ `lazy-quote`, `quote-blank-crlf` ≡ `quote-blank` |
| (а) побочные эффекты нового кода | `split_lines`, `fence_marker`, состояние цитаты, `preamble_region`, граница `## ` | перебор 190 584 карточек (1–3 строки из словаря в 36 элементов вокруг строки класса): production `class_is_fast` против CommonMark | **Б1-К** и **Б3** (ниже). `risky_semantics` теперь ищет по `preamble_region` ⊇ прежней `preamble`, поэтому рисковый смысл не ослаблен, а расширен. Граница `## ` по LF не ослаблена относительно CommonMark, кроме Б3 (одиночный CR). Регресса честной стандартной карточки нет: `done-green`, `done-fence-single`, `done-crlf-card` зелёные |
| (б) Б2 | 32 env-клетки (literal/glob/noglob/icase × scope/done/make/spawn, protected и честный сосед) | `probe.evaluate` на новом и на `oldfull` | новый: 32/32 pass. `scope-protected-env-literal` rc1 `PROTECTED_PATH: "secure/auth.js"`; `done-protected-env-literal` rc1 `done: FAST_TRACK_SCOPE PROTECTED_PATH: "secure/auth.js"` без тега; `scope-safe`/`done-green` с переменной rc0, тег `v1`. Старый: literal → scope rc0, done rc0 с тегом, make rc0, spawn rc0 (WORKTREE выдан); glob/icase → rc2 `NOT_DETERMINED: git`; noglob на исход не влияет |
| (б) `git_env()` и штатные вызовы | все `subprocess` библиотеки | grep `subprocess\.` в `scripts/lib_fast_track.py` | git-вызовы: `git_out`, `git_ok`, `resolve`, создание тега (`:899-902`) и `check_ci_gate.sh` (`:867-868`) идут с `env=git_env()`. Мимо `git_env()` только `curl` (`:660`), он не git. Тег и check_ci_gate работают: `done-green*` rc0, тег аннотированный на H. `GIT_CONFIG_*` снимаются и заменяются `/dev/null`. Двери и раньше экспортировали `GIT_CONFIG_GLOBAL/SYSTEM=/dev/null`, так что поведение не новое |
| (в) клетки различают | Б1 и Б2 красные на 2b1306629, зелёные на OBJECT | `python3 -B …/before_review.py` (6 production-файлов из 2b1306629 в клоне) | rc0: `REVIEW_BEFORE_RED 26 GREEN 220 OLD_CONTROLS 188`, `OBSERVED_RED` = `REQUIRED_RED` (26). Прежняя модель `card_class` красная на 10 Б1-клетках (входит в rc0) |
| (в) стабы и О1 | 90 стабов, в том числе `review-indent/{done,make}` (`{0,3}`→`*`), `review-bt-info`, `review-splitlines`, `review-lazy`, `review-pathspec`, `review-omit-scope` | `B --stabs`, `verify.py --after` | `ZHIVYH 0`, `AST_STABS 90 RUN_CAUGHT 90`. О1 закрыт |
| (в) модель | `model.card_class` | те же векторы | на А/Б/В модель повторяет новый production, прежний дефект не повторяет. На Б1-К и Б3 модель тоже даёт `True`: она построчно зеркалит production, поэтому независимой меры CommonMark у батареи по-прежнему нет (совет С8) |
| (в) прежние клетки не ослаблены | множество клеток и стабов 2b1306629 против OBJECT | импорт `probe.CELLS` и `stabs.LINKS` из двух деревьев | старое: 188 клеток / 48 стабов, новое: 246 / 90. Удалённых 0, изменённых ожиданий 0, удалённых или изменённых стабов 0; добавлено 58 клеток и 42 стаба. Удалённые строки fixtures: evidence/SDACHA перегенерированы. `model.card_class` переписан строже. `probe.git` и `model.run` очищают GIT_* мира. `NAMED_PATH` дополнительно принимает префиксы `FAST_TRACK_SCOPE `/`done: FAST_TRACK_SCOPE `, но для scope-клеток действует прежний закрытый алфавит `SCOPE_OUTPUT`, так что ослабления нет |
| (г) область | `git diff --name-only 2b1306629..OBJECT` | `git log --format='%h %an <%ae> \| %cn <%ce>' --name-only` | 19 файлов. implementer (6ade98814, c47eab410; автор = коммитер, `implementer@dev-harness.local`): только 6 файлов `scripts/` зоны. architect (d2666b0b9): только 13 файлов в `fixtures/workshop_project/fast_track_258/`. Контракт, реестр, CI, `config/`, roles не тронуты |
| (д) сырой вывод | см. раздел ниже | свои прогоны | всё rc0, `AUTHOR_FAILURES []` |
| (е) советы и остатки | С1–С7, О1 | ниже | С1 подтверждён (HTML-блок по-прежнему `fast`); С2–С7 без изменений; О1 закрыт |
| `.review` | ready/partial по 258 | `git diff --name-only OBJECT <ветка> -- .review/` для reviewer-vyzov1, adversary, adversary-vyzov1, int-258/impl; grep `subject:.*258` на OBJECT | только `.review/2026-12-16-2581.md` (status ready, ветка reviewer-vyzov1). Статус не менял. Других 258-файлов нет |

## Находки (reslop-формат; файл `.review/2026-12-16-2581.md` по заданию не трогаю)

- [ ] **Б1-К — БЛОКИРУЕТ, production и модель. Цитата или fence внутри элемента списка прячет объявление класса, а production классифицирует его как `fast`.** Production исправляет implementer, клетки и модель — architect.
  - ОБЯЗАТЕЛЬСТВО: И1 «вне fenced-блоков/цитат»; И9(а) «слово в … fence/цитате → rc1 „контракт не заморожен“, без пака/манифеста»; ЗАЩИЩАЕТ п.1. Закрывающее свойство Б1 из вызова 1: «Строка, продолжающая абзац цитаты без пустой строки, остаётся в цитате».
  - МЕСТО: `scripts/lib_fast_track.py:345` (`QUOTE_OPEN = ^ {0,3}>` не видит цитату после маркера списка) и `:404-456` (`preamble`: контейнер «элемент списка» не моделируется, поэтому fence внутри него считается верхнеуровневым). Модель `fixtures/…/model.py` `card_class` устроена так же.
  - ВХОДЫ (строка класса стандартной карточки заменена на вектор, LF):
    - `list-lazy-quote`: «- > цитата владельца», «КЛАСС РИСКА: быстрый». CommonMark: `bullet_list_open, blockquote_open, inline 'цитата владельца\n<CLASS>\n…'`, класс — lazy continuation цитаты. Тот же исход у `ol-lazy-quote` («1. > …») и у маркеров `*`, `+`, `1)`, `-   >`, `- >>`.
    - `list-fence`: «- пункт», «   ```», «```», класс. CommonMark: fence элемента списка закрывается вместе со списком, «```» в колонке 0 открывает новый fence, и класс попадает в токен `fence`. Production считает, что «   ```» открыл fence, а «```» его закрыл.
  - НАБЛЮДЕНИЕ: `classify` на committed-блобах `2843ff316412` (list-lazy-quote), `2a459c6ba3a1` (ol-lazy-quote), `f8773b0b2fd0` (list-fence) — новый production rc0 `fast`, старый тоже `fast`. Дверь done (настоящий `scripts/done_contract.sh`, `probe.evaluate("done-fence-<v>")` с ожиданием честного отказа (1,'') и отключённым FENCE_ORACLE): `honest_refusal=False fail=RC,TAG_BEFORE_DENIAL,REFS_CHANGED rc=0` stdout `v1` для всех трёх, то есть fast-тег поставлен. Дверь make (`lifecycle`, ожидание (1,'контракт не заморожен')): `rc=0 fast_manifest=True fail=RC,REASON,DENIAL_EFFECT` для всех трёх.
  - БОЛЕЕ ПРОСТАЯ ФОРМА (fail-closed по И1): строка элемента списка (`^ {0,3}([-+*]|\d{1,9}[.)])( |$)`) в преамбуле до строки класса снимает быстрый класс, пока пустая строка не закроет контейнер. Другой вариант — эталонный разбор CommonMark. Клетки done-* и make-* по каждому вектору, честный сосед — список, закрытый пустой строкой, перед строкой класса.

- [ ] **Б3 — БЛОКИРУЕТ, регресс исправления: одиночный CR (не перед LF) скрывает от production fence-разделитель и границу `## `.**
  - ОБЯЗАТЕЛЬСТВО: И1 «в преамбуле … до первого `## `, вне fenced-блоков»; ЗАЩИЩАЕТ п.1 «fail-closed». В CommonMark §2.1 одиночный CR — конец строки. Контрактное «CRLF эквивалентен LF» и счёт физических строк И4 (по LF) касаются строки объявления и формы, а не того, где кончается fenced-блок.
  - МЕСТО: `scripts/lib_fast_track.py:350-365` (`split_lines`: одиночный CR остаётся символом строки), отсюда `preamble` и `preamble_region`. Модель `physical_lines` устроена так же.
  - ВХОДЫ: `cr-fence` — «x\r```», класс, «```». CommonMark: `inline 'x'`, `fence '<CLASS>\n'`. `cr-heading` — «Проза\r## Раздел», класс. CommonMark: `heading 'Раздел'`, затем класс, то есть класс стоит после первого `## `.
  - НАБЛЮДЕНИЕ: `classify` на committed-блобе `416991713925` (cr-fence): новый rc0 `fast`, **старый rc0 `not-fast`**. Тот же разрыв у `db5b4d8731bf` («Проза\r```», класс). `class_is_fast` для cr-heading: новый `True`, старый `False`. Дверь done, cr-fence: новый `rc=0` `v1`, `TAG_BEFORE_DENIAL,REFS_CHANGED`; старый (`oldfull`) `rc=1` `done: вердикт ревьюера не найден…` (полный путь). Дверь make, cr-fence: новый `rc=0 fast_manifest=True`, старый `rc=1 ОТКАЗ: контракт не заморожен: 761`.
  - БОЛЕЕ ПРОСТАЯ ФОРМА: одиночный CR в преамбуле → `not-fast` (fail-closed). Тогда «самостоятельная строка» и счёт И4 остаются по LF/CRLF, а клетки `u2028`/`fs` не меняются. Клетки: done-* и make-* для `cr-fence` и `cr-heading`, честный сосед — `done-crlf-card`.

- [ ] **С8 — совет (батарея): модель `card_class` и `physical_lines` построчно зеркалят production.** Поэтому Б1-К и Б3 модель тоже считает `fast`, и FENCE_ORACLE их не отличает. Независимая мера — `markdown_it` (в окружении 3.0.0, `/usr/lib/python3/dist-packages`) как оракул fixtures по fence/цитате/`## `. В ПРЕДПОСЫЛКАХ контракта её нет, решает architect.

## Сырой вывод (свои прогоны на OBJECT, последовательно)

B = `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh`.

| Команда | rc | Вывод (существенное) |
|---|---|---|
| `B --repo .` | 0 | `CELLS 246 FAILURES 0` (309 с) |
| `B --model` | 0 | `CELLS 246 FAILURES 0` (83 с) |
| `B --stabs` | 0 | последние строки `STAB review-omit-scope/spawn-icase NAMED_RED True HONEST_NEIGHBOR True CONTROL True REASON RC,REASON,DENIAL_EFFECT`, итог `ZHIVYH 0` (293 с) |
| `B --catalog` | 0 | `CELLS 246 STABS 90` |
| `B --sintaksis` | 0 | вывод пуст |
| `B --compat --repo .` | 0 | хвост: check_zones `барьеров: 1 · фикстур: 42 · предъявлено красным повторным прогоном: 42` (96 с) |
| `python3 -B …/context.py` | 0 | `FROZEN 444 INTERSECTIONS 464 CELLS 246 STABS 90` |
| `python3 -B …/before_review.py` | 0 | `CELLS 246 FAILURES 26`, `REVIEW_BEFORE_SUBJECT_RC 1`, `REVIEW_BEFORE_RED 26 GREEN 220 OLD_CONTROLS 188`, `OBSERVED_RED` = `REQUIRED_RED` (317 с) |
| `python3 -B …/verify.py --after` | 0 | ceilings, context, catalog, sintaksis, model, stabs, production-after, fences-before, review-before, hygiene, spec, grammar, threat, precision, compatibility, sdacha — все `RC 0 EXPECTED 0`; `AST_CELLS 246 RUN_GREEN 246 AST_STABS 90 RUN_CAUGHT 90`; `AUTHOR_FAILURES []` (2549 с). После прогона `evidence.json`/`evidence.txt` восстановлены |
| `bash scripts/gen_ci_steps.sh --check` | 0 | вывод пуст |
| `node scripts/gen-harness.ts --check` | 0 | `харнес соответствует roles/ (13 ролей)` |
| `bash scripts/check_provodka.sh . contracts/258-fast-track.md` | 0 | вывод пуст |
| `bash scripts/check_ceilings.sh .` | 0 | `правила: 1 файл(ов), потолок 30720 байт (AGENTS.md — 33280)`, `потолки в порядке` |
| `bash scripts/models_actual.sh --tsv --bind --session Reviewer258b` | 0 | `reviewer	anthropic/claude-opus-5-5	allowed	Reviewer258b	d2666b0b9…` ×2 |

Дубль своей мерой (B2d), отдельной командой: импорт `probe.CELLS` и `stabs.LINKS` из дерева OBJECT даёт 246/90, из дерева 2b1306629 — 188/48. Это совпадает с `context.py` и `--catalog`. Перебор CommonMark: 190 584 карточки, расхождений в опасную сторону (production `fast`, CommonMark скрывает) — 22 без HTML, все про контейнер-список (Б1-К). Отдельные прогоны с HTML и одиночным CR дали С1 и Б3. Расхождения в безопасную сторону (production `not-fast` при видимом по CommonMark классе, например «>», затем класс) — fail-closed; честная стандартная карточка их не задевает.

## Советы С1–С7 и остаток О1 (одним абзацем)

О1 закрыт: клетка `close-four` и стаб `review-indent` пойманы. С1 подтверждён и не изменился: HTML-блок («<!--»/«<div>» и далее класс) по-прежнему даёт `fast` (перебор). Это остаточный риск НЕ ЗАЩИЩАЕТ п.4, ловец — reviewer. И1 HTML не называет, поэтому С1 остаётся советом. С2–С7 исправлением не затронуты (дельта дверей — только строка `unset`), оцениваю их как прежде.

Попутное наблюдение вне дельты, без класса находки: тег закрытия создаётся с `-c user.name=Fixture -c user.email=fixture@local` (`lib_fast_track.py:900`, так же было на 2b1306629). Передаю orchestrator как вопрос, оценки не даю: норма 246 не открывает новый поиск.

## Остатки с ловцами (192)

- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.1 (неполнота product protectedPaths) — не укусил, продуктовых файлов в дельте нет.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.2 (скомпрометированные Git/PATH/харнесс) — не укусил. Б2 закрыт: штатные GIT_* больше не меняют политику.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.3 (релиз, реальное E2E) — не укусил, вне дельты.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.4 (подлинность карточки, скрытый смысл; ловец reviewer) — укусил на краю: HTML (С1, совет). Явные fence и цитата — это И1, не остаток, поэтому Б1-К и Б3 идут блоками.
- ОСТАТОК: НЕ ЗАЩИЩАЕТ п.5 (пустышка-тест) — не укусил.
- ОСТАТОК О1 (adversary вызов 2) — закрыт клеткой и стабом.

## Сложность (050), новые артефакты дельты

- `git_env()`. (1) И2, И5 «ENV не политика». (2) Состояния нет. (3) Один файл; двери дублируют `unset`, это резерв, стаб `review-pathspec` снимает обе защиты. (4) Интерфейс пустой. (5) Потребитель — все git-вызовы библиотеки. ESSENTIAL.
- `split_lines`. (1) И1 и И4: LF/CRLF. (2)–(4) Чистая функция. (5) `preamble`, `card_form`, `card_fields`, `required_test`. ESSENTIAL. Дефект Б3 — в том, что функция применена к блочной структуре.
- `preamble_region`. (1) И9(а) — рисковый смысл. (5) `risky_semantics`. ESSENTIAL, свойство усилено.
- Состояние цитаты в `preamble`. (1) И1. ESSENTIAL, неполно (Б1-К).
- Семья fixtures (`before_review.py`, `source.json`, новые клетки и стабы) одним артефактом. (1) И7: красное на прежнем субъекте. (2) Миры только в TMPDIR. (3) Только каталог семьи. (5) `verify.py` (`review-before`). ESSENTIAL.

СВЕРКА-СТАНДАРТОВ: н/п. AGENTS.md станции не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` (как в вызове 1). Дельта — 6 файлов `scripts/` и семья fixtures.
СВЕРКА-АРХИТЕКТУРЫ: `АРХИТЕКТУРА: н/п` в контракте. Размещение — production в `scripts/` зоны implementer, fixtures в каталоге семьи. Новых зависимостей нет. Писатель тега — по-прежнему только `fast_done`. Операции и `bindings.json` — н/п. Долг не расширен. Diff модели архитектуры нет, L2/L3 не затронуты, `finding new` не требуется.
sourceCanon не объявлен (996 н/п). ПРОВОДКА: `check_provodka.sh` rc0, двери предмета не менялись, кроме строки `unset`.

## NOT_RUN

- Живой GitHub API (PR #1803, reviews, check-runs) не опрашивал. CI-прогоны OBJECT мной не наблюдались.
- `zamok_predmeta.sh --sudit` на живом состоянии не запускал, только в батарейных мирах (`B --repo .`).
- Векторы Б1-К и Б3 для дверей spawn и zamok не прогонял. Обе двери идут через тот же `admit` и `preamble` [INFERENCE по коду: исход тот же, что у make].
- GFM-пресет `markdown_it` не прогонял: `gfm-like` требует linkify, его нет в окружении. Эталон — `commonmark`.
- `check_zones.sh` и `check_charter.sh` на истории не запускал. Область сверена по `git log --name-only` и identity коммитов.
- Полный исследовательский поиск по норме 246 не открывал. Б1-К найден перебором CommonMark против нового кода цитаты и fence, то есть в пределах задания (а).
