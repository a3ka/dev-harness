# Сдаточный лист 235/v2 — вариант (Б)

Кандидат текста: 925fcd1d3 поверх 4a873052555fa1ceadae5908e352d15454ea814e. Слово владельца R-0445 исполнено механическим применением `DRAFT_v2_B_cells/contract_v2_B.patch`; сообщение коммита взято без изменений из готового файла оркестратора. Production (Б) в поставке отсутствует; frozen 235/1 не изменён и v2 ещё не заморожен.

## Воспроизведение и существующее

Измерения этого листа выполнены последовательно в SSH-клоне `ssh://git@github.com/a3ka/dev-harness.git`, detached на 925fcd1d3: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t0b50e19cf/m/.n235-scratch/clone`. Локальные объекты доступны через `git clone --reference`, origin остаётся каноническим SSH, публикации не было. TMPDIR: `.n235-scratch/tmp` своей копии. Среда: VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, VALIDATE_STD_PYTHON=/usr/bin/python3; для дверей формы SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=3600.

Используются готовые клетки, reference, mutations(), полный отказ и снимки до/после; новых клеток нет. Материал конструкции: `DRAFT_v2_B_cells/ZAMER_B_CELLS.md`, patch текста и `c518fdea7:fixtures/workshop_project/zakryt_spawn_235/DRAFT_v2_B/DRAFT_v2_B.md` (в текущей базе сам каталог DRAFT_v2_B отсутствует). Полные команды, rc, времена и stdout/stderr собственного замера: `SDACHA_v2_B/logs/results.json` и соседние файлы. Формы чужих шагов взяты из действующего `registry/ci-steps.tsv`; 140 ограничен plain по контракту, не полным PROCESS-EKRANY/live-ключом.

Колонки машинных рядов — два одинаковых исполняемых ожидания текущего дерева, как требует check_sdacha.sh, НЕ две фазы эксперимента. После production (Б) двери product_B и 140_plain_B переведены по предписанию раздела «Границы и путь вердикта»: на ca4763cbf2819f3f4c746ae92b40389572322dd6 одиночные прогоны дали соответственно rc 0 (411.45 с, CELLS=366 KRASNYE=0) и rc 0 (87.86 с, KLETKI=245 KRASNYH=0). Красное ДО сохранено в разделе «Собственный замер ДО / ПОСЛЕ»: на дереве 925fcd1d3 без production (Б) `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo .` → rc 1 и `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh` → rc 1. Исторические измерения и ожидания клеток не изменены; остальные двери и прежние два адресных предъявления сохранены.

## Двери

- pre_critic · bash scripts/pre_critic.sh --repo . contracts/235-zakryt-spawn.md · 0 · 0
- precision · bash scripts/check_precision_gate.sh . contracts/235-zakryt-spawn.md · 0 · 0
- spec · bash scripts/check_spec_ready.sh . contracts/235-zakryt-spawn.md · 0 · 0
- threats · bash scripts/check_threat_model.sh . contracts/235-zakryt-spawn.md · 0 · 0
- ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- provodka_grammar · bash scripts/check_provodka.sh --grammar . contracts/235-zakryt-spawn.md · 0 · 0
- product_B · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo . · 0 · 0
- model · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --model · 0 · 0
- stabs · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --stabs · 0 · 0
- catalog · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --catalog · 0 · 0
- syntax · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --sintaksis · 0 · 0
- context · fixtures/workshop_project/zakryt_spawn_235/context.py · 0 · 0
- parsing_selfapplication · bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta · 0 · 0
- 140_plain_B · bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh · 0 · 0

## Карта классов

- К-01 · чисто · bash scripts/pre_critic.sh --repo . contracts/235-zakryt-spawn.md · 0 · 0
- К-02 · чисто · вход: R-0445 задаёт адресный v+1 (Б); запрет начала закрытого предмета, четыре сессии, свой реестр, установка тега и прежние обязательства 235 сохранены; live не выдан за модель · - · -
- К-03 · чисто · вход: context.py получает наибольшие frozen через git show tag^{commit}:path; context.json несёт commit/sha256/зоны/выдержки; оговорка 140/7 сохраняется, меняется только 235/1 по R-0445 · - · -
- К-04 · чисто · bash scripts/check_precision_gate.sh . contracts/235-zakryt-spawn.md · 0 · 0
- К-05 · чисто · вход: приёмка несёт команды/rc; профильный отказ и closure-отказ различаются полным диагнозом, без эффекта; живые пробы четырёх сессий остаются операторской приёмкой после реализации · - · -
- К-06 · чисто · вход: setup/runtime, timeout, пустая выборка, неприменимый якорь, синтаксис мутации и битый JSON дают rc 2; предметный именованный отказ ожидается отдельно как rc 1 · - · -
- К-07 · чисто · вход: build.py строит reference (Б) поверх настоящих pinned CLI/TS; --stabs исполняет честный контроль; World161 использует настоящие make_task/dual-control/spawn/worktree; product проверен отдельно · - · -
- К-08 · чисто · вход: связи задаются mutations()/BINDINGS/STAB_VHOD в коде; --stabs судит каждую LINK отдельно; closure-first и небезопасный пропуск битого профиля предъявляются раздельно, не списком в контракте · - · -
- К-09 · чисто · вход: сохранены все прежние клетки и fallback без профиля в обоих мирах; oracle (Б) различает повреждённый профиль и недоступный лист при валидном профиле, а не только ненулевой rc · - · -
- К-10 · чисто · вход: полный отказ и before/after файлов, .git, refs/worktree, state/pin/runtime; настоящий tool_call и точный JSON; честный open допускается и pack→spawn материализует worktree · - · -
- К-11 · чисто · вход: immutable Cell/причина и before-снимки в памяти родителя до вызова; subject не производит ожидание на своём диске, диск после вызова не становится оракулом · - · -
- К-12 · чисто · вход: ast.parse/json.loads, настоящий Git, bash -n и pinned validate_std/shellcheck; TSV/path читает существующий predmet_zakryt, новый парсер не введён · - · -
- К-13 · н/п · предмет не читает секреты/живые ops.env; искусственные Git/профили и общедоступный policy-blob · - · -
- К-14 · чисто · вход: closed/open/absent/empty, prefix/other-field, dangling/допустимая внутренняя ссылка, no-LF, custom path; reviewer-open имеет настоящий adversary, PROCESS-EKRANY удостоверен policy Git-blob · - · -
- К-15 · чисто · вход: --catalog считает непустые CELL/LINK и существование концов; числа ниже взяты из собственного stdout, контракт не заводит нормативных counts; context.py судит generated census побайтно · - · -
- К-16 · чисто · вход: рисковый спавн; различаются доверенная установка, свой реестр, owner-права и внешний запуск вне launcher; adversary до reviewer, установка и live не доказаны синтетической семьёй · - · -
- К-17 · н/п · станционный предмет без продуктовой модели 188; АРХИТЕКТУРА и sourceCanon-граница заданы контрактом · - · -

## Дельта

Сохранены адресные предъявления исторического Adv235 К-01/К-02: независимая недоступность реестра × двери и кардинальность SUBJECT × специальные роли. Oracle (Б) меняет только санкционированный диагноз/приоритет, не no-effect и не запрет начала работы.

К-01 · клетка · ссылка на дверь stabs: полный прогон всех адресных предъявлений с rc 0; команда исполняется единожды в «Дверях».
К-02 · клетка · ссылка на дверь model: полный честный контроль всех клеток с rc 0; команда исполняется единожды в «Дверях».

К-01: ошибки профиля и недоступность листа разделены; полный отказ и снимки остаются обязательными. К-02: hook/прямой sudit × arbiter/подлинный PROCESS-EKRANY × одинаковые/разные SUBJECT и порядки batch; прежний BITYJ_VHOD до эффекта сохранён, одна строка SUBJECT — честный сосед. Привязки стабов к входам находятся только в коде. Новых предикатов проверяющего кода в этой пачке нет.

## Собственный замер ДО / ПОСЛЕ

ДО: дерево 925fcd1d3 с готовым oracle (Б), без изменений production. ПОСЛЕ: то же дерево плюс только `DRAFT_v2_B_cells/prototype_B_on_base.patch` (git apply --check → rc 0). Прототип применён исключительно в scratch-клоне, не коммитится как реализация.

| Ключ / форма | ДО: rc / красных | ПОСЛЕ: rc / красных |
|---|---:|---:|
| 235 --repo . | 1 / 26 из 366 | 0 / 0 из 366 |
| check:odin-agent-140-family-selftest, plain | 1 / 18 из 245 | 0 / 0 из 245 |
| check:d52-bootstrap-sudej-211-family-selftest, --repo | 0 / 0 из 91 | 0 / 0 из 91 |
| 235 --model | не повторялось отдельно | 0 / 0 из 366 |
| 235 --stabs | не повторялось отдельно | 0 / MUTANTS=70 LINKS=70 ZHIVYH=0 |
| 235 --catalog | не требуется | 0 / CELLS=366 MUTANTS=70 LINKS=70 |
| 235 --sintaksis | не требуется | 0 |
| check:context-pack-095-family-selftest, полный CI-ключ | не повторялось | 0 / CAUGHT=40 LIVE=0 |
| check:arch-door-profile-key-226-family-selftest, полный CI-ключ | не повторялось | 0 / KLETKI=954 KRASNYH=0 ZHIVYH=0 |
| check:d52-bootstrap-sudej-211-family-selftest, полный --repo/--model/--stabs | --repo указан выше | 0 |
| check:project-paths-103-family-selftest, полный CI-ключ | не повторялось | 0 |

211 на базе уже выдаёт REESTR_ZAKRYTIJ_NEDOSTUPEN для мигрированных девяти входов: он зелёный ДО и ПОСЛЕ, не объявляется девятью красными. 140 plain ПОСЛЕ имеет CLOSURE_CONTROL CELLS=3 COPIES=2 KRASNYH=0. Строгость полного отказа и before/after сохранена готовыми клетками; старый текст и усечение проверяются адресными стабами, не ослаблением oracle.

## Границы и путь вердикта

Не входят production, registry/CI, заморозка, push, установка тега и живые четыре сессии. PROCESS-EKRANY live-процесс 140 не запускался: plain-green не выдаётся за полный live/CI-green. Чужие frozen-контракты и клетки не менялись этой пачкой. После production (Б) исполняемые product_before_B/140_plain_before_B должны быть приведены к rc 0 по фактическому замеру, не сохранены как разрешение на product-red.

Вердикт critic для этой версии: `verdicts/critic/contracts-235-v2.md`; история 235/1 остаётся в своём пути, версия контракта не равна номеру вызова. Историческая сдача 235/1 доступна через Git до 4a873052555fa1ceadae5908e352d15454ea814e, не смешивается с текущим замером.

## Рефлексия процесса

Ненумерованное свидетельство для переноса оркестратором в main: указанный в задании DRAFT_v2_B.md отсутствует в базе 4a8730525, но доступен в названном c518fdea7; использован Git-объект без восстановления чужого каталога. Цена — дополнительный поиск и чтение исторического объекта; класс — полнота входного пакета. Общий А-журнал в wip не изменён, номер не присваивался. Ранее измеренные риски reference/состояния и дрейфа census остаются в истории листа и ZAMER_B_CELLS.md; новых workflow-обязательств эта пачка не вводит.

## Исправление Crit235f К-01 — живая перепись, 2026-12-02

База исправления: d1a86a5c12b8fcbeeedc22542b72e580ee63ae0a. Исторические результаты выше не переписаны: Crit235f остановил новый суд на дрейфе frozen; прежние rc 0 не являются повторной полной сдачей этого исправления. Контракт, его исторический FROZEN CENSUS, production, клетки и 17 строк карты классов не изменены.

В собственной копии origin отсутствует (fetch rc 128); использован разрешённый заданием одноразовый SSH-клон внутри `.a235o-scratch/clone` на той же базе и с тем же context.py. После fetch сохранённая перепись имела 133 источника и 347 пересечений (jq length / wc -l); проверка дала rc 1 `AssertionError: frozen context drift`, без строки счётчиков. `context.py --write` дал `FROZEN_SOURCES=135 INTERSECTIONS=353` и изменил только context.json/intersections.txt; оба файла перенесены в свою ветку. Повторный context.py после нового fetch дал rc 0 с теми же счётчиками.

Изменены 140/7→140/8 и 234/1→234/2; добавлены 178/1 и также появившийся 238/1. Содержательная сверка frozen-блобов, точные пересечения, сырой вывод и быстрые двери находятся в `SDACHA_v2_B/DOORS.md`, разделе исправления К-01. Противоречий с v2 235 не обнаружено; оговорка 140/7 сохранена и в 140/8. Быстрые context/precision/provodka --grammar дали rc 0 последовательно; новые pre_critic и check_sdacha --run НЕ выполнялись, их исполняет оркестратор независимо.

Живого frozen-реестра требуют строки дверей context, precision, spec, ceilings и транзитивно pre_critic; в карте — команды К-01/К-04, а К-03/К-15 ссылаются на живой census. Полный check_sdacha --run повторяет эти строки и также требует актуальных тегов/origin. provodka --grammar не доказывает актуальность frozen и не заменяет эти двери. Новых предикатов, обязательств и нумерованной записи общего А-журнала нет; наблюдаемый дрейф census уже назван в Crit235f, отдельный новый класс процесса не заявляется.

## Арбитраж Arb235a — symlink-срез, 2026-12-05

База исторической красной сдачи: 6a160e576bd0a5112ef4254562f329bf000181f2. Это сдача красной клетки ДО исправления production, не accept реализации. Дверь product_B тогда ожидала rc 1; после production-исправления c855d51543019feaef01695fc13e1d730018abbe обе исполняемые колонки возвращены к 0. Сырой ДО ниже сохраняется как исторический; актуальный product-green предъявляется отдельным разделом в конце. Контракт 235 не изменён. Production, CI и чужие семьи этой пачкой не меняются.

Существующий admission_race используется без второго механизма синхронизации: одноразовая библиотека останавливается после list_sheet, родитель удаляет только лист-ссылку на registry/closed-target.tsv, затем снимает паузу. Ожидаемое дерево зафиксировано до старта: удаляется запись link носителя, цель остаётся прежней. Оракул не перечитывает дерево субъекта как истину. Стаб carrier-check-removed привязан к race-link-delete в mutations(); reference (Б) сохраняет проверку цели и дополнительно сверяет читаемый носитель с удостоверенной целью.

Сырой ДО (`W --repo . --cell race-link-delete`, rc 1):

```text
ADMISSION race-link-delete rc=0 stdout='' stderr=''
CELL race-link-delete KRASNO want=(1, '', 'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118\n'); got=(0, '', '')
CELLS=1 KRASNYE=1
```

Честный контроль (`W --model --cell race-link-delete`, rc 0):

```text
ADMISSION race-link-delete rc=1 stdout='' stderr='ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118\n'
CELL race-link-delete rc=0
CELLS=1 KRASNYE=0
```

Нетронутая закрытая ссылка на модели даёт rc 1 с полной исходной причиной PREDMET_ZAKRYT (клетка rc 0), открытая — rc 0 с пустыми stdout/stderr (клетка rc 0). Адресный --stabs --cell race-link-delete: MUTANTS=1 LINKS=1 ZHIVYH=0. Дополнительный остаток критика закрыт отдельным стабом profile-disjunction-as-conjunction: --stabs --cell check-profile-broken даёт MUTANTS=2 LINKS=2 ZHIVYH=0, честная клетка зелена. Каталог: CELLS=374 MUTANTS=74 LINKS=74.

После последней правки исполняемой батареи context.py --write и context.py дали rc 0: FROZEN_SOURCES=137 INTERSECTIONS=359. Живые frozen получены с канонического origin через scripts/gitw; исторический блок контракта не переписывался. check_ceilings, check_spec_ready, полный check_provodka и check_precision_gate дали rc 0; git diff --exit-code базы по contracts/235-zakryt-spawn.md — rc 0.

Полный `W --repo .` на неисправленном production: rc 1, 409.10 с, `CELLS=374 KRASNYE=1`. КРАСНЫХ 1 — только race-link-delete. Все прежние race-delete/race-directory/race-rewrite/closed-control/open-control и обе новые честные link-пары дали клеточный rc 0.

Полный `W --model`: rc 0 (948.04 с). Асинхронный инструмент вернул только начало stdout без финального счётчика; число клеток выше взято из отдельно исполненного --catalog, не восстановлено из обрезанного вывода. Дефект выдачи результата отправлен в xd://report_issue.

Полный `W --stabs`: rc 0 (502.85 с), сырой итог `MUTANTS=74 LINKS=74 ZHIVYH=0`. Последние адресные строки: `LINK carrier-check-removed race-link-delete rc=1`, `LINK profile-disjunction-as-conjunction check-profile-broken rc=1`. `W --sintaksis` с VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck — rc 0, stdout/stderr пусты.

Обязательный `SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh . contracts/235-zakryt-spawn.md --run` выполнен один раз: rc 1, 2164.64 с; stdout пуст, stderr: `ОТКАЗ: строка 55: бюджет листа 1800 исчерпан на команде: bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --model`. Строка 55 повторяет уже имеющуюся дверь model в исторической дельте; независимые полные model/stabs зелёные выше. Бюджет/обязательства не ослаблены, повтор для случайной зелени не выполнялся. Сдача всего листа не объявляется зелёной; этот результат передан orchestrator как блокер полной формы.

Frozen 239/1: commit de3359ba620caab751c9cf0c7e917d086b642e64, sha256 текста 9190a32277821ae24617133dd6c2f9af606eee2371c1ca0f99178d8c4685c673. Пересечения — scripts/zamok_predmeta.sh и три orchestrator CI-пути. И1 сохраняет порядок существующих отказов и arbiter-escape; это кеш разбора карты, не исключение closure-допуска. Нового конфликта с 235 не обнаружено; строки/выдержки сохранены в context.json.

Остаток testFinding=residual (не блок accept по арбитражу): резервный путь symlink-среза и замена носителя-ссылки каталогом. Живые четыре сессии, публикация удержанного frozen и production-проверка носителя остаются у назначенных исполнителей.

Рефлексия процесса для main без номера А-журнала: входной файл задания предписывает /tmp-клон, но фактическая изолированная копия назначена harness по другому абсолютному адресу; использована только назначенная копия, вне неё файлы не менялись. Цена — сверка приоритета путей; класс — согласованность пакета доставки. Общий журнал в wip не изменён.

Наблюдение для main: один лист повторно запускает полную семью model в секции «Дельта» после той же команды в «Дверях»; фиксированный суммарный бюджет исчерпан на повторе (цена текущего прогона 2164.64 с). Класс — стоимость/дублирование механической сдачи; ОТКРЫТО, порог и проверяющий механизм этой пачкой не менялись.

## Product-green после production-исправления Arb235a

Кандидат: c855d51543019feaef01695fc13e1d730018abbe, ветка wip/235/architect-y3. Собственная изолированная копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t8c6f4a263/m`; WORKTREE из задания — адрес доставки, не место записи этой сессии. Production, frozen-текст, клетки, mutations() и привязки LINK не меняются.

Дубли полных model/stabs-команд из исторической «Дельты» заменены прозаическими ссылками на одноимённые двери. Полные исполняемые команды остаются в «Дверях» без ограничения --cell. Грамматика scripts/check_sdacha.sh:176–202 собирает только строки с `- `, :272–308 требует машинную дельту для блоков явно заданного ПРЕДЫДУЩИЙ ВЕРДИКТ; в этом листе такого поля нет. Ссылки не выдаются за новый машинный синтаксис дельты; это пояснение прежних закрытых блоков. scripts/lib_karta_sdachi.sh описывает ссылки карты вердикта, не ссылки команд листа, и для дедупликации не менялся.

Сырые stdout/stderr и измеренные rc/seconds сохраняются рядом в `SDACHA_v2_B/product_green_y3/`; `product-results.json`, `context-results.json`, `gates-results.json`, `sheet-results.json` относятся к соответствующим отдельным прогонам. Исторический ДО symlink-среза выше не заменён новым ожиданием. Швы полного листа остаются SDACHA_TIMEOUT_SEK=900, SDACHA_BUDZHET_SEK=1800; pinned shellcheck — `/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.

Остатки Arb235a не расширяются и не объявляются проверенными: резервный путь symlink-среза и замена носителя-ссылки каталогом — testFinding=residual, ловец reviewer. Сдача батареи не заменяет установку и живую приёмку четырёх сессий.

Собственные полные измерения после исправления (не пересказ замеров implementer):

| Команда W | rc | seconds | Сырой итог stdout |
|---|---:|---:|---|
| --repo . | 0 | 471.763 | CELLS=374 KRASNYE=0 |
| --model | 0 | 422.641 | CELLS=374 KRASNYE=0 |
| --stabs | 0 | 562.133 | MUTANTS=74 LINKS=74 ZHIVYH=0 |
| --catalog | 0 | 0.054 | CELLS=374 MUTANTS=74 LINKS=74 |
| --sintaksis | 0 | 0.147 | пусто |

Адресные последние строки стаба: `LINK carrier-check-removed race-link-delete rc=1` и `LINK profile-disjunction-as-conjunction check-profile-broken rc=1`. Product race-link-delete теперь даёт клеточный rc 0; закрытая link-пара сохраняет полный PREDMET_ZAKRYT, открытая — пустой rc 0.

Живые frozen получены каноническим SSH-origin через `scripts/gitw fetch origin '+refs/tags/frozen/contracts/*:refs/tags/frozen/contracts/*'` (rc 0). Последовательные context.py --write (1.865 с) и context.py (1.812 с) — оба rc 0, stdout каждого: `FROZEN_SOURCES=137 INTERSECTIONS=359`. Исторический frozen census контракта не переписан.

Рефлексия для переноса в main без номера А-журнала: асинхронный bash/wait вновь доставил только первую строку stdout завершённого прогона (1456.77 с); все последующие rc, времена и полные stdout/stderr сохранены самим измерителем в product_green_y3 и прочитаны из файлов, не восстановлены из обрезанного сообщения. Дефект инструмента отправлен в xd://report_issue. Наблюдение о дублировании model/stabs закрыто дедупликацией исполнения в этом листе без изменения бюджета или полного набора клеток; общий журнал wip-веткой не менялся.

Быстрые двери после исправления листа: check_ceilings rc 0 (0.580 с), check_spec_ready rc 0 (1.580 с), полный check_provodka rc 0 (0.106 с), check_precision_gate rc 0 (17.819 с). Аргументы и полные stdout/stderr — gates-results.json и одноимённые файлы evidence.

Полный check_sdacha --run выполнен ОДИН раз после дедупликации, с неизменёнными швами 900/1800: rc 1, собственное wall-время процесса 1800.379 с (sheet-results.json). stdout пуст. Сырой stderr:

```text
ОТКАЗ: строка 28: бюджет листа 1800 исчерпан на команде: bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh
```

Это дверь 140_plain_B, а не повтор model/stabs из «Дельты»: до карты классов и дельты прогон не дошёл. Точные покомандные времена внутри check_sdacha не публикуются этим инструментом (вывод дочерних команд подавлен); они не выдумываются. Отдельные времена полных product/model/stabs выше измерены независимо. Инструмент bash/wait сообщил 2429.00 с для своей оболочки; время непосредственного subprocess в измерителе — 1800.379 с, бюджет диагностирован самой дверью как 1800. Лист целиком НЕ зелёный. По заданию это блокер передачи полной формы: бюджет не увеличен, команды/клетки не ослаблены, повтор для случайной зелени не выполнялся.

## Reviewer Б-1 — окно после сверки носителя, Architect235z4

База production: 863e606dd96ee9326031ca79b1fcb79a1f840639; вердикт `verdicts/review/contracts-235-impl-v2.md`, Б-1. Собственная копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tfb17067b6/m`; WORKTREE задания — адрес доставки. Записи только в своей копии, TMPDIR=`<копия>/tmp/j`. Контракт/frozen-текст, production, CI, verdicts и census не меняются. Результаты прежних разделов — исторические, не зелень новой production-клетки.

### Существующее и граница доказательства

Использован существующий `admission_race`: автономный Git-мир, одноразовая копия настоящей CLI/библиотеки, before-оракул в памяти, маркер observed/resume и сверка полного отказа/дерева. Нового production-хука нет. Для новых входов тот же маркер вставляется сразу ПОСЛЕ полного `build.CARRIER_CHECK` (строка 240 базы), перед выбором ветви (241). Мультипликативность якоря судит существующий `build.replace`; пропуск синхронизации, синтаксическая ошибка или иной runtime-сбой — NOT_IMPLEMENTED/rc 2, не поимка.

`race-link-admitted-delete` читает закрытый лист через внутреннюю ссылку; после успешной сверки носителя родитель удаляет только ссылку. Цель остаётся живой с прежними байтами. `race-link-admitted-closed-control` останавливает дверь в той же точке, но ссылку не удаляет. До старта двери зафиксированы разрешённые ответы — полный PREDMET_ZAKRYT с исходной причиной либо полный REESTR_ZAKRYTIJ_NEDOSTUPEN; оба — rc 1 общей CLI (второй соответствует rc 2 читателя), stdout пуст. Открытый ответ rc 0/пусто и произвольный отказ не проходят. Честный сосед без удаления сохраняет ровно PREDMET_ZAKRYT. Разрешённая дельта дерева вычислена ДО запуска: исчезает только запись ссылки, не цель/refs/.git/state/sessions.

Reference меняет только выбор ветви после сверки: использует LISTA_PRESENT из единственного чтения вместо нового `-e/-L`. Мутация `carrier-filesystem-query-restored` возвращает исходный запрос к ФС в этой ветви; адресный вход закреплён в `probe.py:mutations()` как `race-link-admitted-delete`, не в frozen-контракте. --stabs запускает полный честный контроль и повторяет честный адресный вход перед мутацией: NAMED_RED и HONEST_NEIGHBOR наблюдаются по реальному поведению. Производство остаётся красным до отдельной правки implementer.

### ДО

`W --repo . --cell race-link-admitted-delete` → rc 1; stdout полностью в `SDACHA_v2_B/reviewer_b1_z4/before-cell.stdout`, stderr пуст:

```text
ADMISSION race-link-admitted-delete rc=0 stdout='' stderr=''
CELL race-link-admitted-delete KRASNO … got=(0, '', '')
CELLS=1 KRASNYE=1
```

Это краснота по предмету (дверь действительно разрешила закрытый снимок), не по непоставленному хуку. Допустимость полного REESTR-отказа сохранена по Arb235a; сужения обязательства нет. Предмет не расширен: резервный symlink-срез, замена ссылки каталогом и неконформный SUBJECT=0118 остаются прежними residual, не новыми обязательствами этой пачки.

### ПОСЛЕ — честная модель

`W --catalog` → rc 0, `CELLS=376 MUTANTS=75 LINKS=75`; полный stdout — `SDACHA_v2_B/reviewer_b1_z4/catalog.stdout`.

`W --model` → rc 0, 465.11 с, `CELLS=376 KRASNYE=0`; полный stdout — `SDACHA_v2_B/reviewer_b1_z4/model.stdout`, stderr пуст. Обе новые клетки зелёные; удаление носителя после сверки даёт полный PREDMET_ZAKRYT с исходной причиной. Все прежние клетки остались зелёными. Модель не выдаётся за исправленное production.

Рефлексия процесса для main без номера А-журнала: повторное задание требует суффиксную ветку architect-z4 и отдельно запрещает обход commit-hook, если его грамматика принимает только базовое имя; это уже названная reviewer несогласованность повторной ветки с дверями, не новая норма. Назначенная isolated-копия снова отличается от WORKTREE-доставки; соблюдён адрес собственной копии. Общий А-журнал в wip не изменён; новых независимых классов workflow-дефекта при построении этой клетки не найдено.

Полный `W --repo .` против неизменённого production базы → rc 1, 541.08 с, `CELLS=376 KRASNYE=1`. Красна ТОЛЬКО `race-link-admitted-delete`: `ADMISSION … rc=0 stdout='' stderr=''`; сосед `race-link-admitted-closed-control` зелён и сохраняет полный PREDMET_ZAKRYT. Все прежние клетки зелёные. Полный сырой stdout — `SDACHA_v2_B/reviewer_b1_z4/repo.stdout`, stderr пуст.

`python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py` → rc 0, `FROZEN_SOURCES=138 INTERSECTIONS=362` (2.86 с); census неизменён. `bash scripts/check_ceilings.sh .` → rc 0, «потолки в порядке» (13 персон, один файл правил, 222 судимых черновика). Полный stdout context — `SDACHA_v2_B/reviewer_b1_z4/context.stdout`, stderr пуст. У ceilings stdout пуст (`ceilings.stdout`); вывод инструмента сохранён в `ceilings.stderr`. По заданию pre_critic и check_sdacha --run НЕ запускались; полный лист не объявляется заново зелёным.

Полный `W --stabs` выполнен последним из батарей → rc 0, 676.15 с, `MUTANTS=75 LINKS=75 ZHIVYH=0`; начальный полный честный контроль — `CELLS=376 KRASNYE=0`. Полный stdout — `SDACHA_v2_B/reviewer_b1_z4/stabs.stdout`, stderr пуст. Адресный честный повтор даёт полный PREDMET_ZAKRYT, а мутация — `ADMISSION race-link-admitted-delete rc=0 stdout='' stderr=''`; следующая строка: `LINK carrier-filesystem-query-restored race-link-admitted-delete rc=1`. Следовательно NAMED_RED=True, HONEST_NEIGHBOR=True, без ослабления общего оракула.

Независимая сверка счёта: `cut -d ' ' -f1 …/catalog.stdout | sort | uniq -c` → 376 CELL, 75 LINK; тот же подсчёт записанного stabs.stdout → 376 CELL, 75 LINK (и 18 ADMISSION). Поиск `^CELL .* KRASNO` в repo.stdout дал только новую клетку; её честный сосед имеет rc=0. Числа каталога source.json взяты из этих наблюдений. Спорных новых обязательств нет; production-Б-1 остаётся задачей implementer, прежние residual/операторская live-приёмка не объявлены закрытыми.


## Миграция установочных данных 234

`build.install` переносит `harness.project.json` из кандидата рядом с установленным hook. `config/subject-groups.json` уже переносится существующим копированием всего `config/`. Это тот же установочный источник, что в `odin_agent_140/process_ekrany_140.py`; профиль проверяемого проекта не становится источником специального допуска. Клетки, ожидания, проверки, CASES и связи не меняются; source.json не пинует изменённый build.py.

На кандидате `71cda4b95`: `W --model` → rc 0, `CELLS=376 KRASNYE=0`; `W --repo .` → rc 1, `CELLS=376 KRASNYE=14`. `hook-project-process-open` зелён. Остались только `unknown-make-architect-{dangling,directory,unreadable,escape,parent-link,lib-empty,lib-unreadable}-{row,no-row}` с `SIDE_EFFECT_BEFORE_DENIAL`; их отказ и ожидания не ослаблялись. [INFERENCE по коду] `make_task.sh:_project_state_prepare` создаёт новую постоянную базу state до closure-допуска; прежний TMPDIR мира уже существовал. Это production-порядок побочного эффекта, не отсутствие установочных данных; ремонт за границей этой пачки, сообщён orchestrator.

`W --stabs` → rc 0, `MUTANTS=75 LINKS=75 ZHIVYH=0`, полный честный контроль `CELLS=376 KRASNYE=0`; `W --catalog` и `W --sintaksis` → rc 0. Независимый `cut -d ' ' -f1 <catalog.stdout> | sort | uniq -c` дал 376 строк CELL и 75 LINK, как неизменённый source.json. Запреты/ожидания не переписывались ради оставшегося production-красного.

Рефлексия для main-журнала без А-нумерации в wip: смена TMPDIR на новую постоянную базу делает прежний ранний mkdir наблюдаемым в отрицательных соседних мирах. Перенос конфигурационных источников не закрывает порядок побочного эффекта; ловец — неизменённый полный production-прогон 235. Новый ремонт нельзя подменять предварительным созданием каталога в фикстуре. Сообщено orchestrator отдельно от миграции данных.

Регресс: `bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --repo .` → rc 0, `KLETKI 48 KRASNYH 0`; `python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py` → rc 0, `FROZEN_SOURCES=139 INTERSECTIONS=365`; `bash scripts/check_ceilings.sh .` → rc 0, «потолки в порядке». Frozen-контекст не перегенерировался: дрейфа нет.

Соседние CI-миры, копирующие hook: `bash fixtures/_krasnye_104.sh` → rc 0; `bash fixtures/workshop_project/lyubaja_model_222/red_lyubaja_model_222.sh --repo .` → rc 0, `KLETKI 83 KRASNYH 0`. `python3 -B fixtures/workshop_project/spawn_guard_157/probe.py` → rc 1, `KLETKI subject 59 KRASNYH 56`: аргумент `--sostojanie` указывает на живой корень сессии вместо корня синтетического мира; это не GROUP_CONFIG_INVALID/PROCESS_EKRANY_CONFIG, не исправлялось. У 104/157 нет режима `--repo`. Семьи 171/229 используют production прямо из кандидата (install в 229 не вызывается), 208/211 строят отрицательные установки из своих прежних моделей; 154/199 и normalizacija_140 в CI-steps не подключены. Новых случаев отсутствия источников 234 среди проверенных соседей не обнаружено.
