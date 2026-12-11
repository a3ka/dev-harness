accept
OBJECT=df44d45bf5bed391490b5d191a891e94a6b85549
СУД: repo=dev-harness; предмет=248; фаза=реализация v2 (scoped: ПОТРЕБИТЕЛЬ/census, R-0893 п.14); роль=reviewer; вызов=3 (дополнительный по слову владельца); сессия=Rev248c; модель-план=audit→anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=df44d45bf5bed391490b5d191a891e94a6b85549

# Вердикт reviewer — 248 реализация v2, вызов 3 (scoped)

Объём задан словом владельца R-0893 п.14: служебные строки `ПОТРЕБИТЕЛЬ` и census в contracts/248 v2.
Прежние accept (Rev248a `contracts-248-impl-v1-vyzov1.md`, Rev248b `contracts-248-impl-v1-vyzov2.md`, OBJECT
531c31ff4) получены до заморозки v2. Полный аудит 248 заново не проводился. Адверсарий (impl-v1 vyzov1) в этом
вызове не повторяется.

Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t28e408176/m`,
ветка `wip/248/reviewer` = OBJECT (= `origin/wip/248/reviewer`; OBJECT — предок `origin/main` 5a73209d3).
Запись СУД в HANDOFF `origin/wip/011/s1/orchestrator`, строка 3 (`Rev248c`), есть.

## Находки

Блокирующих нет. Советов нет. В `.review/` по предмету 248 файлов `status: ready` нет: единственный
`.review/2026-12-10-2481.md` имеет `status: done`. Новый файл находок не заводился, потому что находок нет.

## Проверенное (команда → rc, вывод)

### (1) Дельта текста контракта v1→v2 — ровно две служебные строки

- `git rev-parse frozen/contracts/248/1^{commit} frozen/contracts/248/2^{commit}` → `fcd1e192d…`, `03b6e3ef7…`.
  Совпадают с `git ls-remote origin 'refs/tags/frozen/contracts/248/*'` (`^{}`). `git merge-base --is-ancestor
  frozen/contracts/248/2 df44d45bf` → rc 0.
- `git diff frozen/contracts/248/1 frozen/contracts/248/2 -- contracts/248-done-perenos-obekta-sudej.md` → один hunk
  `@@ -56,6 +56,8 @@`, ровно две добавленные строки и ни одной удалённой:
  - `+ПОТРЕБИТЕЛЬ scripts/check_spec_ready.sh: bash scripts/check_spec_ready.sh . contracts/248-done-perenos-obekta-sudej.md`
  - ``+замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv``
- `git show --stat ff8f83f88` (architect): изменён только этот контракт, `2 ++`.
- `git diff --quiet frozen/contracts/248/2 df44d45bf -- contracts/248-…md` → rc 0: на OBJECT текст = v2.
- Итог: дельта не шире слова владельца.

### (2) Корректность строк на OBJECT

- ПОТРЕБИТЕЛЬ исполним. Команда `env -i PATH HOME=<cwd>/tmp/h TMPDIR=<cwd>/tmp/t LANG=C.UTF-8 GIT_CEILING_DIRECTORIES=<cwd>/tmp
  VALIDATE_STD_SHELLCHECK=<пин 0.11.0> bash scripts/check_spec_ready.sh . contracts/248-done-perenos-obekta-sudej.md`
  → `OK`, rc 0.
- Census, мера автора: `cat scripts/consumers.d/*.tsv | wc -l` → `6`, rc 0.
- Census, своя мера:
  - `find scripts/consumers.d -maxdepth 1 -name '*.tsv' -type f | wc -l` → `6`.
  - Поштучно: 6 файлов по одной строке `<writer>\t<consumer>`. Это пары done_contract→check_spec_ready,
    freeze_contract→{check_check_contract_ready, drill_contract_change, spawn_agent},
    lib_registry→{check_spec_ready, spawn_agent}.
  - Гейт В2 (`check_spec_ready.sh:351-441`) сам раскрывает глоб (M2) и сверяет его с выводом команды (M1). Обе меры = 6 = N.
- Пара ПОТРЕБИТЕЛЬ↔писатель верна. Окно v1 трогает писателя `scripts/done_contract.sh`
  (`git diff --stat frozen/contracts/248/1 frozen/contracts/248/2 -- scripts/done_contract.sh` → `55 insertions, 1 deletion`).
  Зарегистрированный потребитель этого писателя — `scripts/check_spec_ready.sh`
  (`consumers.d/done_contract.sh__check_spec_ready_sh.tsv`). Строка ПОТРЕБИТЕЛЬ называет именно его.
- Гейт потребителей на OBJECT: `env -i … bash scripts/check_consumers.sh . contracts/248-done-perenos-obekta-sudej.md`
  → rc 0, вывода нет. Окно frozen/248/2..OBJECT писателей не трогает
  (`git diff --stat frozen/contracts/248/2 df44d45bf -- scripts/done_contract.sh scripts/lib_registry.sh scripts/freeze_contract.sh`
  пуст), поэтому этот зелёный результат ничего не доказывает. Значимость строк проверена отдельно, ниже.
- Строки не декоративны: красное предъявлено. Опыт шёл в одноразовом `git clone --shared` внутри
  `<cwd>/tmp/j/c` на OBJECT. Там удалён тег `frozen/contracts/248/2` и remote origin, поэтому окно = frozen/248/1..HEAD,
  то есть ровно то, которое требовало строк при заморозке v2. После опыта клон удалён.
  - Без мутаций: `check_consumers.sh` → rc 0 (единственная строка — о недоступном живом origin/main, «судится вся история»).
  - Без строки ПОТРЕБИТЕЛЬ (патч `git apply`) → rc 1:
    `потребители 116: писатель scripts/done_contract.sh изменён, потребитель scripts/check_spec_ready.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы`.
  - С census `= 5` → `check_spec_ready.sh` rc 1: `спек-гейт 036: замер расходится: заявлено 5, команда даёт 6`.

### (3) Реализация 248 на OBJECT по существу не изменилась после принятой (531c31ff4)

- `git merge-base --is-ancestor 531c31ff4 df44d45bf` → rc 0.
- `git diff --stat 531c31ff4 df44d45bf -- scripts/done_contract.sh fixtures/workshop_project/done_perenos_248
  config/done_object_transfer.json config/done_object_transfer.schema.json` → изменился только
  `fixtures/workshop_project/done_perenos_248/SDACHA.md`, `3 +, 3 -`. Production и конфиг байт в байт те же.
- Причина правки SDACHA: коммит `9f149baf4` (architect) «лист сдачи после ленда реализации (ProductionAfter rc 0) —
  для суда v2». Меняет только этот файл. Это проза листа сдачи, код проверки не трогается:
  - «production с ожидаемым rc 1» → «production после ленда с ожидаемым rc 0»;
  - core-абзац помечен «Исторический core исправления (до ленда реализации)»;
  - строка `ProductionBefore … --repo . · 1 · 1` → `ProductionAfter … --repo . · 0 · 0`.
- Заявление ProductionAfter rc 0 сверено с независимым источником, логом CI на самом OBJECT (ниже):
  `--repo .` → `CELLS 43 FAILURES 0 RED_CELLS` (пусто). Подгонки проверки под код нет: батарея, build.py, stabs не менялись.
- `registry/ci-steps.tsv`: строка `check:done-perenos-248-family-selftest` между 531c31ff4 и OBJECT не менялась (дифф
  добавляет только шаги 249/250/198). `verdicts/*248*` — только добавления, удалённых или переписанных вердиктов нет.

### (4) CI-шаг check:done-perenos-248-family-selftest на OBJECT

- `gh run list --repo a3ka/dev-harness`:
  - push-run 48737177531 (main, headSha df44d45bf) → success, но тяжёлые lane в нём skipped;
  - PR-run 48722497613 (headSha df44d45bf, `wip/198/ci-matrix2/orchestrator`) → success, все lane l1–l7 и `tyazhelyj-itog` success.
- Лог job 149795053464 (l3, `ref: df44d45bf5bed391490b5d191a891e94a6b85549`), получен через
  `gh api repos/a3ka/dev-harness/actions/jobs/149795053464/logs` → rc 0. Шаг 248 в нём:
  - `--repo .`: `CELLS 43 FAILURES 0`;
  - `--stabs`: `STABS 17 LINKS 20 ZHIVYH 0`;
  - `--catalog`: `CELLS 43 STABS 17 LINKS 20`;
  - `--sintaksis`: `SINTAKSIS 18 SELF_APPLICATION_GREEN`;
  - `--migration`: `MIGRATION_244_R0840 1`;
  - context: `FROZEN 223 SOURCES 135 INTERSECTIONS 331 MISSING 0 EXTRA 0`;
  - итог `замер: check:done-perenos-248-family-selftest 306`, job success.

## Непроверенное

- Полная семантика реализации 248 (инварианты 1–5, батарея, стабы) заново не судилась: это вне объёма R-0893 п.14.
  Её закрывают Rev248a/Rev248b и адверсарий impl-v1 vyzov1.
- Тяжёлые прогоны батареи локально не запускались. Для (4) использован CI-лог на том же SHA.
- Живой `done_contract.sh` (дверь done) не запускался. `zamok_predmeta.sh --sudit` не запускался (запрет задания).

## Строки норм

- СВЕРКА-СТАНДАРТОВ: неприменимо. `AGENTS.md` dev-harness не объявляет документ архитектуры и стандарт кода
  (grep `ARCHITECTURE|CODING-STANDARDS|стандарт кода` по AGENTS.md пуст). Дифф объёма — две строки контракта и
  проза SDACHA, кода нет.
- СВЕРКА-АРХИТЕКТУРЫ: дифф объёма не трогает размещение, зависимости, писателей, операции и `bindings.json`. Долг не
  расширен, diff модели — нулевой уровень (production, конфиг и батарея 248 байт в байт = 531c31ff4). L2/L3 нет.
- ОСТАТОК: К-424 (подлинность слова владельца по записи, ловец reviewer реестрового PR) — не укусил. Реестр
  `config/done_object_transfer{,.schema}.json` в диффе 531c31ff4..OBJECT не менялся.
- ОСТАТОК: К-426 (семантическая полнота суда, удаление позднего вердикта) — не укусил. `verdicts/*248*` в диффе —
  только добавления.
- Паразитная сложность (050). Артефакт — пара служебных строк контракта.
  - (1) Её требуют check_consumers п3/п1-b (038/116), потому что в окне заморозки тронут писатель done_contract.sh.
  - (2) Нового состояния нет: строки — вход гейтов, видны в контракте.
  - (3) При следующей правке того же свойства меняются вместе контракт и `scripts/consumers.d/`. Дифф это число не растил.
  - (4) Новых интерфейсов нет.
  - (5) Потребители — check_consumers/check_spec_ready и дверь done. Грамматика существующая, не дублируется.
  - Итог: ESSENTIAL. Без строки ПОТРЕБИТЕЛЬ гейт красный (опыт выше).
- ПРОВОДКА: каналы не менялись. Гейты, которые судят строки (check_consumers.sh, check_spec_ready.sh), — барьеры именно этого предмета и
  на окне v1 краснеют на удалении/порче строк.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev248c` → rc 0, полный вывод:

```
reviewer	anthropic/claude-opus-5-5	allowed	Rev248c	df44d45bf5bed391490b5d191a891e94a6b85549
reviewer	anthropic/claude-opus-5-5	allowed	Rev248c	df44d45bf5bed391490b5d191a891e94a6b85549
```

## Что делать для done

Этот accept — потомок `frozen/contracts/248/2` на OBJECT df44d45bf. Оркестратор:

1. доставляет коммит вердикта с `wip/248/reviewer` в main (push и land — его этап);
2. запускает дверь `bash scripts/done_contract.sh contracts/248-done-perenos-obekta-sudej.md <причина>` на HEAD, где
   этот вердикт влит.

Если после этого accept изменится поведение, критерий или граница риска 248, accept к изменённому кандидату неприменим.
