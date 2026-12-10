FAIL
OBJECT=6af267a1371d41ef4b115103fa1d54385a324a81
СУД: repo=dev-harness; предмет=248; фаза=реализация; роль=reviewer; вызов=1; сессия=Rev248a; модель-план=audit→anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=6af267a1371d41ef4b115103fa1d54385a324a81

## Итог

Production 248 честен. `scripts/done_contract.sh` (+55/−1, коммит `8f3bc7744`), `config/done_object_transfer.json` и
`config/done_object_transfer.schema.json` выполняют И1–И6. Батарея на OBJECT у меня: 43/0, `--stabs` ZHIVYH 0.
Регрессы 201/224/231/187 зелёные. Подгонки под батарею нет.

FAIL дан за одну блокирующую находку, и она в CI-проводке (зона orchestrator), не в production:
**Б-1** — шаг `check:done-perenos-248-family-selftest` на OBJECT красный в CI. Подробно — в
`.review/2026-12-10-2481.md` (status: ready).

## Находки

- **Б-1 (orchestrator, БЛОК; класс CI-проводка).** ОБЯЗАТЕЛЬСТВО: последняя строка приёмки 248 — CI-step с
  --repo ., --stabs, --catalog, --sintaksis, --migration и context.py, каждый rc 0. СОСТОЯНИЕ:
  `registry/ci-steps.tsv:307` на OBJECT идёт без TMPDIR и без закреплённого shellcheck. `run_ci_lane.sh` и
  `ci.yml` не задают ни того, ни другого. НАБЛЮДЕНИЕ: CI run 48598650636, job l7, на OBJECT:
  `NOT_IMPLEMENTED: TMPDIR_REQUIRED_OUTSIDE_CHECKOUT` → `lane: отказ ключа check:done-perenos-248-family-selftest (rc=2)`.
  Локальное воспроизведение без TMPDIR дало rc 2 и ту же строку. На голове носителя `f401d8bd2` TMPDIR уже явный,
  но CI run 48607665079 (job l7) падает дальше, на `--sintaksis`:
  `VALIDATOR_PIN: shellcheck фактический 54dc6316… ≠ пин 4da528dd…` (rc=2). Батарея, validate_std и ops/config на
  `f401d8bd2` и OBJECT совпадают: `git diff --stat 6af267a13 f401d8bd2 -- fixtures/workshop_project/done_perenos_248 scripts ops config`
  пусто. Значит, на OBJECT этот же отказ скрыт за `&&`. ЗАКРЫВАЮЩЕЕ СВОЙСТВО: шаг зелёный в CI целиком на
  предъявленном носителе. Простая форма уже есть в дереве (`ci-steps.tsv:329-365`): явный TMPDIR плюс
  `SC=$(mktemp -d) && curl … shellcheck-v0.11.0 … && VALIDATE_STD_SHELLCHECK=…`. Повтор суда — scoped: строка
  шага и зелёный лог lane.
- **С-1 (architect, СОВЕТ; остаток теста, testFinding=residual; ловец — reviewer чтением).** Батарея строит только
  рисковые миры (это видел ещё Adv248a). В production ветвь переноса вложена в
  `if [ "$risk_class" = "рисковый" ]` (`done_contract.sh:1055`). В обычном классе адверсарий не выбирается, сообщения
  переноса быть не может. Обязательство не нарушено, но клетки «обычный класс + запись» нет.
- **С-2 (architect, СОВЕТ; модель и реализация совпадают).** `rev-parse --verify 'origin/main^{commit}'`
  (`done_contract.sh:1083`, то же в `build.py:19`) git разрешает в порядке refs/tags → refs/heads → refs/remotes.
  Я проверил на игрушечном репозитории: локальный тег `origin/main` перекрывает опубликованный remote-tracking ref
  (`warning: refname 'origin/main' is ambiguous.`, выдан локальный c3a28d13 вместо f8956063). И4 называет
  источниками-запретами рабочее дерево, индекс и неопубликованный HEAD установки, но не произвольный локальный ref.
  Компрометация установки вынесена в НЕ ЗАЩИЩАЕТ. Поэтому это не блок. Простая форма:
  `refs/remotes/origin/main^{commit}` и клетка «тег origin/main в установке».

## Проверенное (команда → rc)

Среда: `env -i PATH HOME=<pwd>/tmp/h TMPDIR=<pwd>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.
Всё последовательно, соло.
- `bash scripts/pre_judge.sh setup --repo <pwd> --object 6af267a13… --subject 248 --role reviewer` → 0.
- ОБЛАСТЬ. `git show --stat 8f3bc7744` → ровно `config/done_object_transfer.json`, `config/done_object_transfer.schema.json`,
  `scripts/done_contract.sh` (зона implementer). `git show --stat 6af267a13` → `.github/workflows/ci.yml`,
  `registry/ci-steps.tsv`, `registry/ci-zamery.tsv` (зона orchestrator). Остальное в `origin/main...OBJECT` — уже
  принятые 244/245 (#1740), не моё. `git diff 'frozen/contracts/248/1^{commit}' 6af267a13 -- contracts/248-… fixtures/workshop_project/done_perenos_248/`
  → пусто. `git diff origin/main...6af267a13 -- <те же>` → пусто.
  `cmp config/done_object_transfer.schema.json fixtures/workshop_project/done_perenos_248/schema.json` → 0.
  `config/done_object_transfer.tsv` на OBJECT нет, читателей TSV нет (`git grep done_object_transfer 6af267a13 -- scripts`
  → только .json/.schema.json).
- `B --repo .` → 0: `CELLS 43 FAILURES 0 RED_CELLS` (206 с). hit/crlf/equivalent-json/long-owner/future-installation-tags
  дают RAW_RC 0; same-object и same-object-broken-registry — 0; остальные 36 отказов — RAW_RC 1, GREEN.
- `B --stabs` → 0: `STABS 17 LINKS 20 ZHIVYH 0`. Полный CONTROL зелёный, каждая связь
  `NAMED_RED True HONEST_NEIGHBOR True`.
- `B --catalog` → 0 (`CELLS 43 STABS 17 LINKS 20`); `B --sintaksis` → 0 (`SINTAKSIS 18 SELF_APPLICATION_GREEN`);
  `B --migration` → 0 (`MIGRATION_244_R0840 1`).
- `python3 -B fixtures/workshop_project/done_perenos_248/context.py` → 0
  (`FROZEN 223 SOURCES 135 INTERSECTIONS 331 MISSING 0 EXTRA 0`).
- КРАСНОЕ (моя мера). Отдельный клон в `tmp/j/base`, где `scripts/done_contract.sh` взят из `a29539dde` (дверь до 248):
  `B --repo <клон> --case hit` → 1 (`RED RC,TRANSFER_DIAGNOSIS,ANNOTATED_TAG`); `--case crlf` → 1 (то же);
  честные соседи `--case same-object` → 0 и `--case no-record` → 0. Клон удалён.
- Регресс: `red_done_dver_201.sh` → 0 (`CELLS=62 STABS=0 FAILURES=0`); `red_done_dver_201.sh --stabs` → 0
  (`CELLS=62 STABS=27 FAILURES=0`); `red_svezhest_verdikta_done_224.sh --repo .` → 0 (`KLETKI 100 KRASNYH 0`);
  `red_done_round_compat_231.sh --repo .` → 0 (`KLETKI 130 KRASNYH 0`);
  `red_architecture_process_187.sh --repo .` → 0 (`CELLS=161 STABS=0 FAILURES=0`).
- `bash scripts/gen_ci_steps.sh --check` → 0. CI-шаг на OBJECT вызывает все шесть команд, но без TMPDIR и без
  пина — это Б-1.
- ПОДГОНКА. В ханке `done_contract.sh` нет литералов батареи (777, R-9999, perenos248). Ханк — дельта модели
  `build.py` NEW один-к-одному. Отличие одно: отказ `_new_done_tmp` не кончается die, а уходит в прежний отказ
  «требуется тот же объект» — так тоже fail-closed. Implementer не менял ни батарею, ни контракт.
  Перенос стоит после проверки accept/OBJECT адверсария и внутри рискового класса. Данные и схема читаются
  `git show <commit>:…` из одного commit-а, разрешённого заранее. Валидация по схеме идёт до поиска совпадения.
  Python-разбор отказывает на повторе ключа и повторе пары (blob,from). Сравнение трёх полей — буквальное.
  Успех печатает ровно строку И5 в stderr, отказ — прежнюю строку И4. `$`-хвост в pattern закрыт `not`/maxLength
  в схеме.
- CI-логи: `gh run list --commit 6af267a13…` → run 48598650636 failure;
  `gh api …/jobs/149338551205/logs` (строки 6998-6999) и `gh api …/jobs/149373141854/logs` (7201-7202) — цитаты
  в Б-1.
- Атомарность: реализация — один коммит `8f3bc7744` («248: …»), CI — отдельный `6af267a13`. Нормативных
  документов дифф 248 не трогает.

ОСТАТОК: К-НЕ-ЗАЩИЩАЕТ-1 (подлинность слова владельца по записи; ловец — reviewer миграционного PR) — не укусил.
Запись `config/done_object_transfer.json` совпадает с `fixtures/…/migration.json` побайтно (`cmp` → 0). Все пять
значений совпадают со строкой `config/done_object_transfer.tsv` хотфикса `f852a24ec` (автор owner).
Слово R-0849 в контракте прямо сохраняет «запись Complior-back 244 (R-0840)». Мелочь, не блок: шапка TSV хотфикса
называет R-0843, сама строка — R-0840; в JSON перенесено R-0840, как требует контракт.

ПАРАЗИТНАЯ СЛОЖНОСТЬ (050):
- `config/done_object_transfer.json`: (1) единственный источник переноса по контракту; (2) состояние — явные данные
  в опубликованном commit-е; (3) меняется 1 файл на запись; (4) интерфейс — 5 полей; (5) потребители — дверь и
  `B --migration`. ESSENTIAL.
- `config/done_object_transfer.schema.json`: (1) И3 и канон схемы; (2) состояния нет; (3) 1 файл, побайтно равен
  канону; (4) —; (5) потребители — дверь и `--sintaksis` (self-application). ESSENTIAL.
- Ветвь переноса в `done_contract.sh`: (1) И1–И5; (2) читает только commit origin/main установки, это видно в коде,
  env-источников нет; (3) правка того же свойства трогает 1 файл; (4) новых флагов, env и кодов возврата нет;
  (5) потребитель — батарея 248; грамматику берёт из существующего validate_std json. ESSENTIAL.
- CI-строка ci-steps/ci-zamery: (1) строка приёмки; (2)–(4) —; (5) потребитель CI. ESSENTIAL (с дефектом Б-1).

СВЕРКА-АРХИТЕКТУРЫ: н/п — «АРХИТЕКТУРА: н/п», продуктовая модель 188 не объявлена. Размещение в зонах контракта,
новых зависимостей нет (git/python3/validate_std уже в дереве), писатель реестра — опубликованный main установки,
`bindings.json` не затронут, долг не расширен.
СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` не объявляет docs/ARCHITECTURE.md и CODING-STANDARDS.md
(grep: совпадений нет).
SourceCanon не объявлен — gate сверки 996 не применим.

## Оценка остатка адверсария

Adv248a передал architect, что батарея не строит нерисковый мир. Это не блок обязательства: production
верен чтением (С-1), а мутация, которую нашёл адверсарий, расширяет существующий предикат риска, в 248 не
меняющийся. Это остаток теста (testFinding=residual), он уходит в очередь architect.

## Непроверенное

- `B --model`, `check_spec_ready`, `check_provodka --grammar`, `check_sdacha --run` я не гонял: это ворота
  контракта/архитектора до freeze, implementer их не трогал.
- `224 --model/--stabs`, `231 --stabs/--sintaksis`, `187 --model/--stabs` не гонял: scoped регресс ограничен
  `--repo .` и 201 bare/--stabs по заданию.
- Полный CI на исправленном носителе с пином shellcheck не видел — его ещё нет.
- Сквозной прогон двери с локальным тегом origin/main (С-2) не делал: показано только разрешение ref в git.
- Живой done 244 на станции не запускал — запрещено, отдельный этап.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev248a` → 0, полный stdout:
```
reviewer	anthropic/claude-opus-5-5	allowed	Rev248a	6af267a1371d41ef4b115103fa1d54385a324a81
reviewer	anthropic/claude-opus-5-5	allowed	Rev248a	6af267a1371d41ef4b115103fa1d54385a324a81
```
`config/agent_models.json`: reviewer → `audit`.

## Чего недостаёт до done

1. Orchestrator закрывает Б-1: в шаге `check:done-perenos-248-family-selftest` явный TMPDIR (уже в `f401d8bd2`)
   и закреплённый shellcheck 0.11.0 для `--sintaksis` по образцу соседних шагов. Затем зелёный CI lane с этим
   шагом на носителе.
2. Носитель предъявляется новым OBJECT. Повтор reviewer — scoped: строка ci-steps.tsv, `gen_ci_steps --check`,
   зелёный CI-лог шага. Production и батарея не менялись, полный повтор не нужен, пока `git diff` кандидата
   против OBJECT по `scripts config fixtures/workshop_project/done_perenos_248` пуст.
3. Затем land и done 248 штатной дверью.
