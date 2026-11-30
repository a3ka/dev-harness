# СДАЧА 218 — собственный carrier реестра в истории PR (Architect218f)

OBJECT=1b8b32d1d8776021f0965420aba305a803f33832; production=e60a0bf35753399fee6b21b2e21ca5ea6709f4de.
Вход: Rev218 FAIL, Б-1; /tmp/dev-harness-verify/s2-rev218-v1-fail.md и s2-rev218-review-2322.md.
Зона: только fixtures/workshop_project/okno_frozen_v_pr_218/.
Frozen-контракт, scripts/*, CI, registry и семья 228 не изменены.

## Обещание и существующее

218 И3/И5 и 228 И5: собственный carrier registry/owner-overrides.tsv
требует текстового разрешения ТОГО ЖЕ коммита, независимо от permit в TSV.
Переиспользованы World/commit-tree, настоящий bare origin, CLI, Trace2,
observe, JSON-привязки и штатный разбор разрешения reference_razreshil.
Модель сохраняет прежний baseline; lib_owner.sh теперь пинован на main
51c1c391861e40c05653ea29f2043ef62fdffe0b, не на кандидата реализации (С-4).

Новые миры history-registry-*:
- e1: main без реестра, собственные X (правка) и Y (добавление permit на X);
- e3: main добавляет пустой реестр с разрешением; PR от прежней основы
  добавляет свой permit и настоящим двухродительским merge сохраняет его;
- rename: байт-в-байт переименование incoming.tsv в owner-overrides.tsv;
- transient: неразрешённое добавление, затем разрешённое удаление; сама
  правка AGENTS/frozen разрешена, поэтому отсутствие permit не маскирует дефект;
- merge: добавление разрешено, отдельный merge отличается от main-parent
  без своей строки разрешения; отказ должен указывать именно SHA merge.

У каждого маршрута есть честный allowed: отдельный X с РАЗРЕШИЛ для
изменяемого документа, затем разрешённый Y (и разрешённые merge/delete).
Для e1/e3 есть none: без собственного реестра неразрешённый X по-прежнему
отвергается. Charter меняет AGENTS.md; frozen — свой контракт с accept v2,
чтобы действительно различать самоамнистию через permit, а не пустое окно.
Charter: event/explicit × full/incr(cache=HEAD). Frozen: event/explicit;
этот CLI не поддерживает --incr, расширение его интерфейса не входит в Б-1.

ДО субъекта non-PR production charter судит ТОТ ЖЕ HEAD; rc/диагноз
сверяются с литеральными ожиданиями, не снимаются как новый оракул.
E1/E3/rename/transient denied: rc 1, carrier без разрешения; allowed: rc 0;
none: rc 1 за исходную правку. Merge-only: non-PR rc 0 (его first-parent
дельта пуста), PR rc 1 по main-relative дельте — это не заявляется паритетом.
Non-PR frozen не судит carrier отдельно: его разрешение TSV не доказывает
полномочие источника, поэтому независимый carrier-контроль всегда charter.

Reference pr_owner_carriers обходит PR_COMMITS без полного обхода main,
судит A/M/D без MD-фильтра и main-relative merge. Для carrier используется
только прежняя грамматика тела коммита, без grandfather/permit/publication.
В pr_charter carrier не проходит повторно через обычный MD/publication суд.
Ожидания SHA и байтов находятся в памяти до субъекта; строка отказа каждого
неразрешённого carrier сравнивается целой самостоятельной FAIL-строкой.
HEAD/index/cache и ограниченность истории наблюдаются прежним observe.

## Дельта

- Б-1 · клетка · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --model · 0 · 0
- Б-1 · клетка · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --stabs · 0 · 0

Снятие/граница ослабили бы frozen 218/228; Git и прежняя грамматика — канон,
нового парсера нет. Поведенческие клетки нужны для различения публичных CLI.
z36 отключает carrier-суд только charter, z37 только frozen; каждый связан
с denied e1/e3/rename/transient/merge. z38 оставляет только combined merge,
его различают отдельные merge-denied обоих CLI. Привязки — stabs/*.json,
stabs.tsv побайтово производен. Честные эквиваленты — allowed каждой формы.

Старый s21 подавлял только первую ошибку diff-tree: новый независимый
carrier diff всё равно отказывал. Его мутация теперь подавляет именованный
DELTA_UNREADABLE на общей функции отказа; обе прежние fault-клетки и их
ожидания неизменны. Остальные прежние стабы и все 180 клеток сохранены.

## Двери

Команды ниже запускались последовательно с env -u GIT_AUTHOR_NAME
-u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL.
TMPDIR/scratch — внутри копии; shellcheck 0.11.0:
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.

- production-красное · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo . · 1 · 1
- модель · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --model · 0 · 0
- стабы · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --stabs · 0 · 0
- каталог · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --catalog · 0 · 0
- синтаксис · bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --sintaksis · 0 · 0
- регресс-228 · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --repo . · 0 · 0
- pre-critic · bash scripts/pre_critic.sh --repo . contracts/218-okno-frozen-v-pr.md · 0 · 0

Pre-critic запускался с SDACHA_OKRUG=1 и вернул rc 0,
дословный итог: «КРИТИК: дверь зелёная».

## Измерения

Было 180 клеток / 39 стабов / 74 связи; стало 252 / 42 / 86.
Независимый census: AST извлекает Cell/cells/GUARDS без catalog/source.census;
JSON-файлы и TSV пересчитаны отдельно:
OLD 180 NEW 72 TOTAL 252 NEW_CHARTER 48 NEW_FROZEN 24;
DENIED 30 ALLOWED 30 NONE 12;
JSON_FILES 42 JSON_BINDINGS 86 TSV_ROWS 86 TSV_NAMES 42.

```text
--repo . rc=1: KLETKI=252 ZELENYE=222 KRASNYE=30
--model rc=0: KLETKI=252 ZELENYE=252 KRASNYE=0
--stabs rc=0: STABY=42 SVJAZI=86 POIMANY=86 ZHIVYH=0
--catalog rc=0: CELLS=252 MUTATIONS=42 BINDINGS=86
--sintaksis rc=0: SYNTAX rc=0
228 --repo . rc=0: KLETKI=153 ZELENYE=153 KRASNYE=0
pre_critic SDACHA_OKRUG=1 rc=0: КРИТИК: дверь зелёная
```

В production прежние 180 зелёные; из новых 30 denied красные (subject rc 0),
30 allowed и 12 none зелёные. Полный сырой production-вывод: artifact://2802;
финальная модель: bg_589; окончательные стабы: третий --stabs этой сессии.
CLI --raw печатает обе трубы и сохранённый non-PR контроль без пересъёма.
Адресная команда для raw: W --repo . --cell charter-history-registry-e3-denied-event --raw;
после: W --model --cell charter-history-registry-e3-denied-event --raw.
W = bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh.

Сырые строки E3 (stdout пуст в обоих CLI, обе трубы сохранены в RAW repr):
```text
NONPR rc=1
  FAIL уставной документ изменён без разрешения владельца: registry/owner-overrides.tsv в 77f3a686
production PR rc=0
pr: check_charter main=41c5ad5298e11f7c685bf3ebd937fd06c0386edf base=41c5ad5298e11f7c685bf3ebd937fd06c0386edf head=4186a27c5112e5fe03083ea0a6fd30bc4698dde4
  ok   уставной документ изменён с разрешения владельца: AGENTS.md в 3525079c
reference PR rc=1
pr: check_charter main=41c5ad5298e11f7c685bf3ebd937fd06c0386edf base=41c5ad5298e11f7c685bf3ebd937fd06c0386edf head=4186a27c5112e5fe03083ea0a6fd30bc4698dde4
  FAIL уставной документ изменён без разрешения владельца: registry/owner-overrides.tsv в 77f3a686
```
Полные RAW repr адресной пары: artifact://2819 и artifact://2820.

## Карта классов

- К-01 · чисто · вход: назначенные двери выше, production намеренно красен до implementer · - · -
- К-02 · чисто · вход: полный Rev218 FAIL, findings, E1/E3, frozen 218 и 228 И5 · - · -
- К-03 · чисто · вход: прежние 180 и регресс 228, main-relative остаток явно отличён от non-PR · - · -
- К-04 · чисто · вход: только разрешённая семья; scripts/contract/registry не меняются · - · -
- К-05 · чисто · вход: публичные CLI rc/именованные причины и команды дверей · - · -
- К-06 · чисто · вход: Git/CLI ошибки среды дают NOT_IMPLEMENTED, не поимку · - · -
- К-07 · чисто · вход: --model, честные allowed и none каждого CLI · - · -
- К-08 · чисто · вход: --stabs, z36/z37/z38; честный контроль перед каждой мутацией · - · -
- К-09 · чисто · вход: E1/E3/rename/transient/merge, оба CLI, event/explicit и charter incr · - · -
- К-10 · чисто · вход: целая FAIL-строка carrier SHA, rc, обе трубы, состояние дерева/cache · - · -
- К-11 · чисто · вход: ожидаемые SHA/rc/причины в памяти до субъекта, non-PR тоже проверяется · - · -
- К-12 · чисто · вход: Git plumbing, прежняя грамматика разрешений, JSON/TSV, pinned shellcheck · - · -
- К-13 · н/п · вход: секретов нет, синтетические разрешения только во временных мирах · - · -
- К-14 · чисто · вход: allowed пары всех маршрутов зелёные, none по-прежнему отвергается · - · -
- К-15 · чисто · вход: независимый census AST/JSON/TSV согласован с --catalog · - · -
- К-16 · чисто · вход: риск авторизации, доверенные origin/event/PATH не расширены · - · -
- К-17 · н/п · вход: станционный guard, продуктовой модели 188 нет · - · -

## Граница и процесс

Production не исправлялся; зелёное-после — reference, не заявление о готовой реализации.
Батарея 103 не запускалась; полный CI, другие регрессы и новые судьи не назначены.
Новых классов отказа вне Б-1 не добавлено; советы С-1/С-2/С-3 оставлены владельцам.
Процессное наблюдение: независимый carrier-суд сделал старую точечную мутацию
первого diff нечувствительной; расширена только мутация того же класса ошибки,
не ослаблен ни инжектор, ни ожидания клеток. Общий А-NN журнал только в main,
здесь не изменяется. Push не выполнялся.
