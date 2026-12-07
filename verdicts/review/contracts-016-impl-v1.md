accept
OBJECT=1fcf14e31c26213f526b928105df7bfe88ec819d
ПРОДУКТ: станция
СУД: репо=dev-harness; предмет=016; фаза=реализация v5; роль=reviewer; вызов=1/2; модель-план=anthropic/claude-opus-5-5; сессия=Rev016; SHA=1fcf14e31c26213f526b928105df7bfe88ec819d; предыдущий=wip/016/adversary (accept на OBJECT); исключение=нет

## Основание и неизменяемый кандидат

Собственная копия: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev016`, ветка `wip/016/reviewer`. После clone/checkout первый `git rev-parse HEAD` в этой копии: `1fcf14e31c26213f526b928105df7bfe88ec819d`, rc 0. WORKTREE задания использован только как адрес доставки, записи туда и push не выполнялись.

Прочитан frozen `016/5`, commit `f08d3bc9986684f97e71101e5c11649852b9603d`; `git diff --exit-code frozen/contracts/016/5^{commit} HEAD -- contracts/016-izoljacija-agenta.md` — пуст, rc 0. Н-39 соблюдается: связи стабов с входами оцениваются по коду проб, не объявляются новой прозой контракта. Применён `roles/critic.md §Быстрый-процесс`: один полный проход, суд чужих авторов, фиксированный OBJECT; никакого переноса accept на будущий семантический diff.

Первоисточник предыдущего суда получен обычным Git fetch и `git show origin/wip/016/adversary:verdicts/adversary/contracts-016-impl-v1.md`: commit вердикта `8ea3e8637`, первая строка `accept`, OBJECT совпадает. Это не собственная работа reviewer; совпадение семейства моделей не является отказом по 166. Назначенная модель reviewer — anthropic/claude-opus-5-5; привязка фактической трассы и дверь модели исполняются перед материализацией коммита.

## Область, авторы, атомарность, неизменность нормы

Собственный `git diff --name-only 023eff3da OBJECT`, rc 0:

```
fixtures/check_staged/probe_check_staged_krasnyj.sh
scripts/check_hooks.sh
scripts/pre_judge.sh
```

Ровно эти три файла. `git log --format` дал:

| Commit | author == committer | Предмет и разрешённая зона |
|---|---|---|
| 356f164ba | implementer / implementer | 016: три явные пары `-c user.*` в toy-коммитах check_hooks; ЗОНА implementer 016/5 |
| cc62b23a1 | architect / architect | 016: ремонт авторского канала и честной формы staged-пробы; ЗОНА architect 016/5 |
| 1fcf14e31 | implementer / implementer | `140: identity в ff-merge pre_judge (канарейка 016 И-5)`; `scripts/pre_judge.sh` входит в ЗОНА implementer frozen 140/8, проверено чтением заморозки |

Коммиты предметно разделены, не смешаны в один. `git diff --name-only 023eff3da HEAD -- contracts/ roles/ AGENTS.md` пуст: норма молча не изменена. Diff case-файлов staged, `_repo.sh`, `check_staged.sh`, `lib_zones.sh` также пуст. Implementer не менял проверяющие фикстуры; probe изменён отдельным автором architect, что само по себе ещё не доказывает неослабление — проверено ниже.

В check_hooks значения совпадают с уже установленным toy-конфигом; добавление `-c` не меняет прежнего приоритета GIT_AUTHOR/COMMITTER env. В pre_judge изменены только две config-опции вызова: ветка предварительно удостоверяет ancestor, операция `merge --ff-only` не создаёт коммит. Два запрошенных family-selftest реально зелёные; raw содержит `ff_sync ok (rc=0)` и `nonff_sync ok (rc=1)`.

## Сначала остатки и находки

У frozen 016/5 нет строк `НЕ ЗАЩИЩАЕТ` с ловцом reviewer. Отдельно оценены все три остатка adversary; они не исчезают от accept. Reslop-файл с `status: ready`: `.review/2026-12-07-0161.md` в собственной копии. По заданию в коммит включён только этот вердикт, поэтому полный перечень находок продублирован здесь.

- [ ] **Р-1 — ОСТАТОК, К-08, architect.** И-5 не видит git/commit на разных физических строках. Собственный соседний toy-вход `git -c color.ui=never` + backslash/newline + `commit -qm missing` дал rc 0, stdout пуст; однострочный `git -C "$toy" commit -qm missing` дал rc 1 и точную строку. Логи `tmp/j/I5-split-residual.raw.log`, `tmp/j/I5-literal-red.raw.log`. В четырёх изменённых вызовах `check_hooks.sh:349,362,388`, `pre_judge.sh:477` переносов нет, обе identity заданы. Production-нарушение не установлено.
- [ ] **Р-2 — ОСТАТОК, К-06, architect.** Ошибка grep 127 превращается точным pipeline И-5 в rc 0. Первоисточник — adversary-вердикт выше; собственный повтор подмены grep не выполнялся. Здесь штатный grep работал и никакая PATH-подмена не применялась. Это ограничение меры, а не наблюдавшийся отказ среды или доказанный дефект production.
- [ ] **Р-3 — ОСТАТОК, К-08, architect.** Recovery-проба проверяет живой checkout по ожидаемому адресу (`recovery_016.py:132-133`), но не различает удаление проверки живого зарегистрированного адреса в другом месте. Мутация/rc 0 — первоисточник adversary. Собственная полная recovery-проба rc 0; в настоящем `spawn_agent.sh:737` есть проверки `! -e` и `! -L` зарегистрированного `_rec_path` и именованный отказ `RECOVERY_LIVE`. Не воспроизводил альтернативный holder и не выдаю дефект теста за отсутствующий production-предикат.
- [ ] **Р-4 — ОСТАТОК, К-08/К-09, architect (свой).** Удаление DEL-предиката `or (ord(c) == 0x7f)` в `check_staged.sh:543` не красит новую пробу: rc 0, 33/33. Собственный поддерживаемый вход — staged-файл внутри `scripts/`, имя `bad` + U+007F + `.sh`: OBJECT даёт rc 1 с `имя с control-символом`, мутант даёт rc 0; чистый сосед в обоих случаях rc 0. Логи `tmp/j/DEL-production.raw.log`, `tmp/j/M3-no-DEL-new.raw.log`, `tmp/j/M3-no-DEL-manual.raw.log`. Настоящий production содержит обе ветви и прямой вход отвергает; это остаток теста, не доказанное ослабление этим diff.

ОСТАТОК: К-08 — укусил тестовую достаточность И-5 (Р-1), не production дельты; место `check_hooks.sh:349,362,388`, `pre_judge.sh:477` проверено.
ОСТАТОК: К-06 — не укусил текущий прогон штатного grep; ограничение Р-2 принято с ловцом architect, повтор не заявляется.
ОСТАТОК: К-08 — recovery-holder: не укусил production, предикат `spawn_agent.sh:737` сохранён; слабость пробы Р-3 остаётся у architect.
ОСТАТОК: К-08/К-09 — укусил тестовую достаточность DEL (Р-4), production И-2 на прямом входе честен.

`judges.policy.testFinding=residual` подтверждён `config/judges-policy.json` и station-профилем `harness.project.json`. Блокирующих production-нарушений или молчаливого расширения зоны не найдено. Все четыре остатка направлены architect по свойству; привязку новой клетки к ветви выбирает architect по коду, Н-39. Честность production — cognitive-only оценка reviewer, а не доказательство отсутствия всех возможных дефектов.

## Реально исполненная приёмка и сырые rc

Проектные проверки запускались через `reslop t -- <команда>`, последовательно. Полный вывод reslop не принят вместо raw: ниже имена `.log/*.raw.log` внутри собственной копии. Сводка reslop на некоторых красных мутациях писала `ok: true; failed: 0` при `exit: 1`; выводы здесь основаны на rc и raw, не на этом агрегате.

Окружение начальной серии: `GIT_CONFIG_GLOBAL=/dev/null`, `GIT_CONFIG_NOSYSTEM=1`, `TMPDIR=<копия>/tmp/j`, четыре GIT_AUTHOR/COMMITTER поля reviewer через env; локального `user.*` нет. Для check_zones потребовалось снять эти четыре env-поля (см. честно сохранённое первое красное ниже). Сами фикстуры раннеру объявляют судимого автора адресными заголовками.

| Команда после `reslop t --` | rc | Наблюдение / raw-log |
|---|---:|---|
| Дословный pipeline И-5 ниже | 0 | stdout пуст; `.log/2026-12-07-bash-01.raw.log` |
| `bash fixtures/spawn_agent/red_recovery_016.sh --repo .` | 0 | `.log/2026-12-07-bash-02.raw.log` |
| `bash fixtures/check_staged/probe_check_staged_krasnyj.sh` | 0 | честная форма 33/33, четыре декоя пойманы, живая фаза зелена; `bash-03.raw.log` |
| `bash fixtures/check_hooks/probe_check_hooks_krasnyj.sh` | 0 | честная форма 11 case, поимённые декои пойманы, живой механизм цел; `bash-04.raw.log` |
| `bash scripts/verify_antiplacebo.sh --scope check_staged` | 0 | 33/33; `bash-05.raw.log` |
| `bash scripts/verify_antiplacebo.sh --scope check_hooks` | 0 | 11/11; `bash-06.raw.log` |
| `bash scripts/verify_antiplacebo.sh --scope spawn_agent` | 0 | 2/2; `bash-07.raw.log` |
| `bash scripts/verify_antiplacebo.sh --scope land_agent` | 0 | 9/9; `bash-08.raw.log` |
| `bash scripts/verify_antiplacebo.sh --scope gc_agent_branches` | 0 | 8/8; `bash-09.raw.log` |
| `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_NOSYSTEM=1 TMPDIR=<копия>/tmp/j bash scripts/verify_antiplacebo.sh --scope check_zones` | 0 | 42/42; `.log/2026-12-07-env-01.raw.log` |
| `bash scripts/verify_antiplacebo.sh --scope check_contract_frozen` | 0 | 10/10; `bash-11.raw.log` |
| `npm run check:hooks` | 0 | `.log/2026-12-07-npm-01.raw.log` |
| `bash scripts/check_ceilings.sh .` | 0 | `потолки в порядке`; `bash-12.raw.log` |
| `bash scripts/run_ci_lane.sh check:pre_judge-172-family-selftest` | 0 | честная семья и стабы; `bash-13.raw.log` |
| `bash scripts/run_ci_lane.sh check:pre-judge-leak-185-family-selftest` | 0 | честная семья и стабы; `bash-14.raw.log` |

`bash-NN.raw.log` в таблице — сокращение `.log/2026-12-07-bash-NN.raw.log`. Дополнительно `git config --local user.name` и `user.email`: rc 1 каждого, stdout пуст — ключи отсутствуют, это не rc 0 выдуманного чтения. Копия не загрязнена launcher-identity в общем конфиге.

Дословная команда И-5 из frozen, запущенная через `bash -c`:

```bash
! grep -rnE '\bgit\b[^|<>]*[[:space:]](commit|merge)[[:space:]]' scripts/ | grep -vE ':[0-9]+:[[:space:]]*#' | grep -v merge-base | grep -vE 'user\.(name|email)=|GIT_(AUTHOR|COMMITTER)_(NAME|EMAIL)' | grep .
```

Её собственный красный сосед в одноразовом клоне (тот же pipeline), rc 1, raw:

```
scripts/reviewer016_canary_toy.sh:1:git -C "$toy" commit -qm missing
```

Recovery, rc 0, сырой вывод существенных наблюдений:

```
SPAWN_CONTROL rc=0 BRANCH=wip/761/architect tip=cc6b8721ee2ca107374231449f7ee3cad9901859 main=ef0bb29410046fa80aa6561c81e798d92e8a0f50
RECOVERY rc=0 WORKTREE=/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev016/tmp/recovery016-y_n8km0x/durable/dev-harness-worktrees/8235b87a/wip-761-architect BRANCH=wip/761/architect HEAD=cc6b8721ee2ca107374231449f7ee3cad9901859
DOUBLE_SPAWN[1] rc=1 уже существует
DOUBLE_SPAWN[2] rc=1 уже существует
LIVE_RECOVERY[1] rc=1 RECOVERY_LIVE
LIVE_RECOVERY[2] rc=1 RECOVERY_LIVE
MISSING_PACKET[1] rc=1 нет манифеста make_task
MISSING_PACKET[2] rc=1 нет манифеста make_task
DUAL_CONTROL[1] rc=1 не выдан авторитетом
DUAL_CONTROL[2] rc=1 не выдан авторитетом
RECOVERY_AFTER_REFUSALS rc=0 WORKTREE=/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev016/tmp/recovery016-y_n8km0x/durable/dev-harness-worktrees/8235b87a/wip-761-architect BRANCH=wip/761/architect HEAD=cc6b8721ee2ca107374231449f7ee3cad9901859
```

Первое собственное красное не скрыто: check_zones с четырьмя reviewer env-полями дал **rc 1**, raw `bash-10.raw.log`:

```
FAIL check_zones/case_kommit_vne_zony.sh: барьер остался зелёным на обманном дереве — красное не предъявлено
барьеров: 1 · фикстур: 42 · предъявлено красным повторным прогоном: 11
расхождений: 31
```

Причина собственной среды: `verify_antiplacebo.sh:698-700` запускает подготовку case через наследуемое окружение, тогда как barrier-вызовы изолирует `env -i`; `fixtures/check_zones/_repo.sh:commit_as` задаёт роли через `-c`, уступающий GIT_AUTHOR/COMMITTER env. Получались не те авторы fixture-коммитов. Только снятие четырёх env-полей, без изменения кода, дало приведённые 42/42 и rc 0. Это не приписано ни 016, ни отсутствию защиты production.

## Атака на ослабление и собственные мутации

Опыты выполнены последовательно в отдельном обычном SSH-клоне с собственной `.git`:
`<копия>/tmp/j/mutations-016a`, checkout OBJECT. Не использованы GIT_DIR/GIT_WORK_TREE на чужой репозиторий, SSH-подмены или push. Драйвер — `<копия>/tmp/j/mutations.py`; его rc 0. После опытов исходные production и новая probe восстановлены из Git-объектов. Изменения главной копии production не выполнялись.

Для сравнения в неизменённой семье case/helper по очереди установлены probe из 023eff3da и OBJECT. Каждая команда — `reslop t -- bash fixtures/check_staged/probe_check_staged_krasnyj.sh`. Ни одной новой expected-причины под мутант не вписано.

| Мир / мутация production | Старая probe: rc; предъявленные клетки | Новая probe: rc; предъявленные клетки | Что различено |
|---|---|---|---|
| Честный production OBJECT | 1; 0/33 | 0; 33/33 | Старый контроль уже недостоверен: автор local-only, текущие fixture-репо без user.name |
| **M1:** в чтении staged добавить `--diff-filter=AMDT`, потерять только R-форму | 1; 0/33 | 1; 32/33 | Только `case_staged_sentr_R.sh` краснеет как недостаточная фикстура: мутант оставил барьер зелёным |
| **M2:** вместо effective-author cascade читать только `config --local user.name`; отсутствие трактовать как незонированного `legacy-unregistered` | 1; 0/33 | 1; 1/33 | 32 именных FAIL «барьер остался зелёным»; `case_staged_ne_prochitan.sh` остаётся различающим. Это fail-open канала автора, не adversary all-red мутация |
| **M3:** удалить только `or (ord(c) == 0x7f)` из Python-предиката имени | не прогонялась | 0; 33/33 | НЕ различена; отдельный DEL-вход подтверждает дефект мутанта и честность OBJECT (Р-4) |

Сырые фрагменты M1 (rc 1) и M2 (rc 1):

```
FAIL check_staged/case_staged_sentr_R.sh: барьер остался зелёным на обманном дереве — красное не предъявлено
барьеров: 1 · фикстур: 33 · предъявлено красным повторным прогоном: 32
расхождений: 1

FAIL check_staged/case_vne_zon.sh: барьер остался зелёным на обманном дереве — красное не предъявлено
барьеров: 1 · фикстур: 33 · предъявлено красным повторным прогоном: 1
расхождений: 32
```

Прямой DEL-контроль, два успешных запуска измерительного helper (его rc 0 означает совпадение ожидаемого target-rc, а НЕ разрешение грязного имени):

```
# OBJECT
DEL_MANUAL green=0 target=1 expected=1
ОТКАЗ: имя с control-символом: $'scripts/bad\177.sh'
# M3
DEL_MANUAL green=0 target=0 expected=0
```

Полные raw — `tmp/j/control-{old,new}.raw.log`, `tmp/j/M1-no-R-{old,new}.raw.log`, `tmp/j/M2-local-only-{old,new}.raw.log`, `tmp/j/M3-no-DEL-new.raw.log` и DEL-логи из Р-4. Результаты всех запусков с кодами сохранены в `tmp/j/mutations.json`.

**Вывод по сравнению:** на двух запрошенных типах регрессии новая проба различает оба мутанта при зелёном контроле. У старой сырых красных rc тоже два, но честный контроль той же командой тоже красный — считать это двумя пойманными мутантами нельзя. Поэтому не заявляется численная «доля покрытия» старой батареи. На проверенной паре различительная сила не потеряна; DEL остаётся непокрытым, без утверждения о регрессии старой/новой probe на нём.

**Не тавтология expected = actual.** Новая «честная форма» действительно байтовая копия production, а не независимый reference: `probe:54` делает cp. Это не доказательство корректности production независимой моделью, и как такое не зачтено. Но ожидания остаются в неизменённых case-файлах и памяти раннера: сначала реальный зелёный вызов, затем именованный красный с повтором. M1 адресно ломает только R-клетку, M2 ломает авторский канал; ожидания не пересчитаны из stdout судьи. Четыре отдельные обманные формы во второй фазе также поимённо пойманы. Копирование DUT не сделало эти оракулы круговыми. Точная честная формулировка результата: runnable production-контроль + независимо заданные входы/причины и отрицательные стабы, не «второй независимо написанный судья».

## Независимый счёт и сверка обязательств

Не повторял авторский `find ... | wc -l` как свою меру. Собственные команды `git ls-files 'fixtures/<key>/case_*.sh' | wc -l` (rc 0 каждой) дали 33 staged, 11 hooks, 2 spawn, 9 land, 8 GC; общая выборка этих пяти ключей — **63**. Отдельные tracked-census: check_zones 42, check_contract_frozen 10. Это сверено с именованными raw-выходами, а не взято из сводки автора.

`git show 023eff3da:fixtures/check_staged/probe_check_staged_krasnyj.sh | wc -l` — 352; `wc -l` нового файла — 300. `git diff --numstat` — 33 добавления / 85 удалений в probe; весь diff — 37 / 89. Поэтому «118 → 36» из постановки не переношу как измеренную длину файла (118 — сумма изменённых строк probe). Frozen число клеток не закрепляет. Шесть consumer-TSV-файлов перечислены Git и прочитаны по одному: в каждом одна строка, суммарный census 6 подтверждён другой мерой.

- И-1/И-4: зелёные land-клетки используют `assert_landed` (`fixtures/land_agent/_repo.sh:83-113`): собственным чтением проверены четыре переходные сверки (main сдвинут; первый родитель прежний main; второй — tip; committer orchestrator), затем отсутствие ветки. Заранее готовый merge не служит оракулом.
- И-2: scoped 33/33; две собственные адресные порчи красны; граница DEL честно названа Р-4, настоящий DEL отвергнут.
- И-3: land 9/9 и check_contract_frozen 10/10; эти production/fixture-файлы не переписаны данным diff.
- И-5: точная мера пуста кодом; буквальный toy красен; построчная граница Р-1 не спрятана.
- И-6: GC 8/8; собственным чтением `case_zavisshaja_peredvinuta.sh` проверено снятие OID до вызова, сравнение после и поимённый список, не только имя ветки.
- И-7/И-8/И-9: соответствующие именованные land-клетки предъявлены; shared config без user.name/user.email; author==committer всех трёх новых коммитов подтверждён журналом.
- Recovery v5: отдельная живая rc-команда, не scope spawn вместо неё; tip != main, HEAD/байты/reflog/пакет и отказы проверяются памятью `recovery_016.py`. Реализация восстановления — уже существующая 234/D; её перенос или новая база state не выдаются за результат этих трёх файлов.

ПРОВОДКА: пять guard-путей существуют и исполняемы по Git; package.json ведёт к staged/hooks/spawn/land/GC, pre-commit исполняет check_staged, CI содержит scoped-ключи и check:hooks. Это предметные барьеры 016, не случайные вызванные скрипты. Обоснование guard-only в frozen — механическая изоляция; новой поведенческой нормы role-класса этот diff не вводит.

## Паразитная сложность — пять вопросов по артефактам

| Артефакт | (1) Требуемое свойство / более простая форма | (2) Состояние и явность | (3) Совместно меняемые файлы | (4) Интерфейс против работы | (5) Потребитель / дублирование; класс |
|---|---|---|---|---|---|
| Три пары `-c user.*` в существующих toy-коммитах check_hooks | И-5 требует identity в той же строке; один лишь уже существующий локальный config меру не проходит | Нового сохраняемого состояния нет; значения видны прямо в argv | Для этого свойства check_hooks.sh; новых связанных файлов нет | Ни CLI-флагов самого барьера, ни ветвей не добавлено; Git-операции прежние | Канарейка И-5, probe hooks и scoped hooks; второй реестр/парсер не создан. ESSENTIAL |
| Пара `-c user.*` в ff-only pre_judge | И-5 охватывает буквальный merge; предшествующая форма красна мерой, хотя ff не коммитит | Только config одного процесса, не запись общего конфига | pre_judge.sh; family-тесты не менялись | Публичный интерфейс не вырос; прежняя ff-only операция | И-5 и два названных family-selftest; нет альтернативного sync. ESSENTIAL |
| mk_root: копирование lib_zones, next_id, check_charter, lib_registry, lib_owner и production-контроля | Исполнимость текущей полной staged-семьи; старый урезанный reference даёт 0/33 | Дополнительные файлы в уже имеющемся удаляемом scratch, явные cp-аргументы, trap прежний | При изменении подключения — production и probe; парсеры библиотек не требуют ручного зеркала в честном стабе | CLI probe и функции прежние; пять существующих зависимостей обслуживают полный суд, не новые режимы | Фаза 1 probe и scope staged; source-зависимости подтверждены, новая грамматика не скопирована в честную модель. ESSENTIAL; независимость expected оценена выше |
| Два effective-author cascade в намеренно обманных стабах | Обман должен быть только зоны-/канарейка-слепым, а не одновременно слепым к реальному автору; old probe недостоверен | Локальные ident/author, env-канал виден в заголовках case и Git var; нового дискового состояния нет | Probe и production-канон канала автора; число файлов относительно прежнего ручного reference не выросло | Внешний CLI/rc не менялись; один известный Git identity-формат, не новый язык/реестр | Фаза 2: `case_vne_zon`, `case_imja_fake_python3_exit_1`; это контролируемые дефектные модели, не второй production-парсер зон. ESSENTIAL |

Новых постоянных каталогов состояния, режимов, флагов внешнего CLI или вторых production-реестров нет. ACCIDENTAL с доказанной более простой формой, проходящей ту же приёмку, не установлено. Диагностическая печать всей фазы 1 не принимается за самостоятельное доказательство.

СВЕРКА-СТАНДАРТОВ: AGENTS.md §«Воркфлоу майлстоуна» (границы, авторы, неослабление) и правила 2–4, 8–9, 16 — соответствует с явно названными тестовыми остатками и сырыми rc. AGENTS.md станции не объявляет docs/ARCHITECTURE.md или docs/CODING-STANDARDS.md; продуктовый стандарт бэкенда к этой станции не приписывается.

СВЕРКА-АРХИТЕКТУРЫ: станционный предмет; продуктовая модель 188 не объявлена (также SDACHA_016, К-17). Размещение в существующих scripts/ и fixture-семье соответствует; новые зависимости пробы — существующие библиотеки судьи; новые production writers/операции состояния/bindings.json не вводятся, долг модели не расширен. Diff модели пуст, уровень L2/L3 не заявлен. sourceCanon в профиле станции не объявлен, поэтому чужой gate/SHA не подставляется вместо сверки.

## НЕ проверено и предел результата

Не запускались live GitHub/ярлыки CI, полный репозиторный CI, семантика 140/8 или 234 за пределами названного совместимого узла, WT-071-234. Известный `_krasnye_080.sh` 8/9 при глобальной identity не воспроизводился: это данное задания Н-899, не новый результат reviewer. Не повторялись grep exit-127 и альтернативный зарегистрированный holder (Р-2/Р-3); не заявляется поклеточное различение одного только fallback при работающем Git var. Для DEL не прогонялась старая probe. Вывод о неослаблении ограничен названными порчами и чтением всего предъявленного diff, не обещает полноты всех будущих мутаций.

После реальных проб и собственных опытов glob `/tmp/probe016-*` пуст. Продукт не исправлялся; в коммит по заданию входит один вердикт reviewer. Сырые логи и reslop-находки остаются в собственной копии; все классы находок и существенные наблюдения сохранены этим вердиктом.
