# СДАЧА 122 v7 — command-witness, не GHA success

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-122-v6.md

Исправительный круг v7 по FAIL Crit122v7, OBJECT 6b7a8e82a4d5a6a7706de7ad35c2a0b0c6945f60. Вход: /tmp/dev-harness-verify/s2-crit122-v7.md, sha256 00d0660749e597f1b679a4854e9aa224a240cd86c6afc17576641672959399e3 (внешняя копия, не коммитится). Машинная ссылка выше сохраняет последний доступный HEAD-вердикт v6; дельта ниже также закрывает классы нового внешнего FAIL. Production, контракт, реестры и CI не меняются. Пакет m2713/m2721 d50882a7d5f881ac20171b51130c2dcaa10bc4e7b187e8796189d7098b754056 и обязательства frozen122/6 сохраняются.

Исторический замер после реализации 8d2b3c4a6cf579dd6e07bcc2c03aadc4cc75dc83: `--repo .` и `--repo . --cell w7` дали rc 0 на прежней батарее. После добавления клеток Б-1 обе repo-двери намеренно rc 1 на OBJECT 877c6c339bb92e2f6ba10da10e6ef2d88077e3bd; после production-правки Implementer122R 74767caa38ccda03c9a0a8284c56cf210681ed4f обе двери измерены с rc 0. Замеры ДО и ПОСЛЕ — в разделе «Исправление по Б-1».

Текущий каталог: прежние 74 клетки; ROOTS122 CASES=43 STABS=36 (без правок); WITNESS122 CASES=62 STABS=20 (Б-1 добавляет шесть usage-клеток и один адресный мутант); AGGREGATE122 CASES=11 STABS=1 (без правок). Источник чисел — --catalog; полная --model проверяет прежние 74/ROOTS122 и все WITNESS122, --stabs также потребляет агрегаторную матрицу. Полный truth table сохранён на дешёвом --stabs, второй call site проверяется обоими порядками rc2/rc1 без повышения таймаута.

## Двери

- pre_critic · bash scripts/pre_critic.sh --repo . contracts/122-ci-proekta.md · 0 · 0
- spec_ready · bash scripts/check_spec_ready.sh . contracts/122-ci-proekta.md · 0 · 0
- precision-gate · bash scripts/check_precision_gate.sh . contracts/122-ci-proekta.md · 0 · 0
- provodka-grammar · bash scripts/check_provodka.sh --grammar . contracts/122-ci-proekta.md · 0 · 0
- threat-model · bash scripts/check_threat_model.sh . contracts/122-ci-proekta.md · 0 · 0
- батарея model · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model · 0 · 0
- батарея stabs · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --stabs · 0 · 0
- батарея repo production · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . · 0 · 0
- witness model · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell w7 · 0 · 0
- witness repo production · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . --cell w7 · 0 · 0
- корни repo production · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . --cell r12 · 0 · 0
- каталог · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --catalog · 0 · 0
- синтаксис · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --sintaksis · 0 · 0

## Карта классов

- К-01 · чисто · вход: исправляется только fixture-семья; контракт остаётся HEAD-блобом OBJECT; синтаксис и каталог — двери выше · - · -
- К-02 · чисто · вход: критерии 1–8 пакета, таблица CASES witness_probe.py; sourceHead не выдан за GHA execution checkout; полный real workflow прочитан gh api на c5f6a522 · - · -
- К-03 · чисто · вход: прежние 74/ROOTS122 и поздние origin/repeated-context когорты не изменены; 083/124/195/196/197/207 не правятся; Frontier Ж сохранён · - · -
- К-04 · чисто · вход: только contracts/122-ci-proekta.md и fixtures/workshop_project/ci_proekta_122/; канон/схема потребляются моделью и публичной батареей; production только ci_preflight.sh · - · -
- К-05 · чисто · вход: Приёмка v7, CLI w7/model/stabs/repo/pre_critic/check_sdacha с ожидаемыми rc · - · -
- К-06 · чисто · вход: aggregate_probe.py — публичные --stabs/полный --model с экспортированной функцией python3; ошибка дочернего контроля rc2 доминирует над rc1 в обоих порядках; булевое сведение — адресный стаб · - · -
- К-07 · чисто · вход: w7 --model реально исполняет bash/python/git в собственном checkout, production вызывается без достройки моделью; schema/canon — данные формата, не код-оракул · - · -
- К-08 · чисто · вход: STABS в witness_probe.py, удаление/замена существующих операций модели; control и мутация исполняются отдельно для каждого входа · - · -
- К-09 · чисто · вход: CASES покрывает strict JSON/typed sources/coverage/drift/isolation/checkout/local failure/whole-source declarations; station допускается точным каноном, не именем job · - · -
- К-10 · чисто · вход: stdout/stderr fixture-команд заданы байтами до вызова; независимые ожидания в памяти не читаются из модели/RESULT/checkout субъекта; сверяется каждый executed evidence по паре job/index · - · -
- К-11 · чисто · вход: expected_steps/source bytes/refs/obligation pointers/rc снимаются до subprocess, код модели не импортируется как ожидание · - · -
- К-12 · чисто · вход: стандартные PyYAML/jsonschema и побайтовый канон run; формат не судится набором самописных предикатов; profile_resolver настоящий · - · -
- К-13 · чисто · вход: полный stdout/stderr допускает только самостоятельную строку маркера/причины; PLAN запрещает inline values; auth/PG credentials не argv, evidence — только digest · - · -
- К-14 · чисто · вход: прежние honest/relocated/explicit-head/publisher-require/arch-context/variable/read-auth/pg18 и пустой вывод сохранены; добавлены честные непустые stdout, stderr и оба потока с UTF-8/NUL/CRLF/не-UTF8 · - · -
- К-15 · чисто · вход: --census и независимый AST-подсчёт CASES/STABS; исторические числа v6 не присваиваются v7 · - · -
- К-16 · чисто · вход: обычный механизм CI как frozen122/6, не механизм авторизации; доверие поставщику среды и реальные required/PR checkout вынесены в НЕ ЗАЩИЩАЕТ v7 · - · -
- К-17 · н/п · инфраструктурный 122, продуктовая модель 188 не меняется · - · -

## Дельта

- К-02 · канон/инструмент · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell r13 · 0 · 0
- К-07 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell w7 · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --stabs · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell r13 · 0 · 0
- К-10 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell w7 · 0 · 0
- К-11 · канон/инструмент · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell r13 · 0 · 0
- К-16 · канон/инструмент · bash scripts/check_threat_model.sh . contracts/122-ci-proekta.md · 0 · 0
- К-06 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --stabs · 0 · 0
- К-14 · клетка · bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --model --cell w7 · 0 · 0

## Граница доказательства

Батарея не моделирует содержательную верность ci_scope.py или run_backend_ci.py: toy-команды проверяют происхождение локального исполнения и env, provider недоступен/усечён — полный набор остаётся обязательным. Настоящий продукт, PostgreSQL/Docker, GitHub required, action execution и публикация НЕ прогоняются. gh/psql в мирах — явные fixture-провайдеры. Дескриптор disposable-среды не доказывает право собственности сам на себя: поставщик уполномочен, psql проверяет actual version. Точное совпадение station-run — намеренно узкий канон увиденного workflow, не обещание вычислять произвольные GHA/runner команды. Канон arch precheck — NOT_RUN; сам lane arch не разрешено пропустить.

Новые числа и сырой вывод прогонов — в докладе архитектора. До реализации полная repo-дверь намеренно rc1 только по w7; после реализации implementer обязан перевести repo honest-red строки в production rc0 и предъявить весь регресс. Маркер не даёт freeze/merge/done, consumer124 не правится. Общий NABLIUDENIA_ARCHITECT.md вне зоны и не дописывается в wip; процессные наблюдения передаются Main для отдельной записи в main.

## Дельта к FAIL v7

Блок 1 (К-08/К-10/К-14) — клетка: ожидание digest пустого вывода заменено ожиданиями известных фактических байтов fixture-команд, снятыми до subprocess. Канон предмета и честная модель не меняются: модель уже вычисляла sha256(proc.stdout/proc.stderr). Причина выбора клетки: канон формата не доказывает происхождение digest; снять/сузить обещание контракта нельзя. Адресные стабы fixed-output-digests, empty-stdout-digest, empty-stderr-digest, swapped-output-digests различаются на output-both/output-stdout/output-stderr/output-both соответственно (STABS в коде). Честные эквиваленты — непустой только stdout, только stderr, разные бинарные потоки и прежний пустой honest; stderr не означает отказ шага.

Блок 2 (К-06) — клетка: один aggregate_rc используется --stabs и полным запуском. aggregate_probe.py подставляет только rc дочерних probe в настоящем shell CLI; полный запуск оставляет прежние клетки реальными. Мутация rc-collapse убирает приоритет rc2 и краснит оба порядка rc2/rc1 и соседние rc2/rc0; честные 0/0, 0/1, 1/0, 1/1 остаются зелёными. Это клетка, потому что стандартный синтаксический валидатор не доказывает семантику exit status; снятие/граница меняли бы обязательство контракта.

До правки повтор критика дал fixed-output-digests 53/53 зелёных; добавленный actual-output краснил честный digest и оставлял мутанта зелёным; экспортированный python3 с rc2 давал aggregate_rc=1. После правки непустой честный stdout принимается, та же подмена пустым digest даёт execution-evidence с job/index, а агрегатор возвращает 2. --sintaksis проверяет bash -n всех shell-носителей и ast.parse всех Python-носителей; это не заявление о shellcheck старых носителей.

## Исправление по Б-1

Вход: FAIL reviewer, `verdicts/review/contracts-122-impl-v1.md`, коммит c73cc40ea, OBJECT 877c6c339bb92e2f6ba10da10e6ef2d88077e3bd. Исправляется только батарея; production и frozen/contracts/122/7 не меняются. Обязательства v7: нет обязательного аргумента → rc 2; `CIPREFLIGHT_OK` в witness-вызове запрещён. Строгая форма usage-сообщения не задана: проверяются rc 2, отсутствие обоих success-маркеров в stdout и упоминание `--witness-plan` в диагностике.

| Новая клетка | Переданные witness-ключи |
|---|---|
| no-plan-all-witness-keys | --base, --head, --evidence; без плана |
| empty-plan-all-witness-keys | те же три плюс --witness-plan '' |
| no-plan-base-only | только --base |
| no-plan-head-only | только --head |
| no-plan-evidence-only | только --evidence |
| empty-plan-only | только --witness-plan '' |

Каждая клетка вызывает публичный CLI дважды: OUT отсутствует, затем OUT содержит caller-owned sentinel. Ожидание байтов OUT, workflow и refs снимается в память до вызова. OUT не создаётся/не меняется; workflow/refs неизменны. Мир — собственный git с одним job и `run: "true"`; ложные BASE/HEAD (`0`×40/`1`×40) не нужны старому Г2. Поэтому падение в старую ветвь наблюдаемо как rc 0, а не скрыто посторонним отказом выражений. Модель теперь отвергает пустое значение стандартным argparse type до чтения PLAN; отсутствие ключа по-прежнему отвергает argparse.

Мутант `missing-plan-falls-through` воспроизводит production-переход в Г2: при отсутствующем/пустом плане возвращает rc 0 с `CIPREFLIGHT_OK jobs=1 station=0`. Привязка ко всем новым входам — только STABS в witness_probe.py; каждый вход имеет отдельный честный контроль и отдельный улов, сводный улов требует их всех. Новых обязательств предмета нет: выбрана клетка, поскольку синтаксический валидатор не доказывает CLI dispatch, а снятие/граница меняли бы v7.

Исторические замеры ДО production-правки Б-1 (production родителя 74767caa38ccda03c9a0a8284c56cf210681ed4f) выполнены 2026-12-02 последовательно в одноразовом SSH-клоне `.arch122r-scratch` внутри копии architect. Production клона — ровно OBJECT; поверх него скопированы только witness_probe.py и witness_model.py из коммита клеток. Каждый bash имел cwd копии architect; поэтому вместо `--repo .` передан абсолютный путь клона, скрипт батареи также выбран из клона. Ни production, ни скрипты при замере не мутировались.

| Режим red_ci_proekta_122.sh | rc | Наблюдение |
|---|---:|---|
| --repo S --cell w7 | 1 | WITNESS122 TOTAL=62 GREEN=56 RED=6 |
| --model --cell w7 | 0 | WITNESS122 TOTAL=62 GREEN=62 RED=0 |
| --model | 0 | прежние 74/74/0; ROOTS122 43/43/0; WITNESS122 62/62/0 |
| --repo S | 1 | прежние 74/74/0; ROOTS122 43/43/0; WITNESS122 62/56/6 |
| --stabs | 0 | ROOTS122 STABS=36 CAUGHT=36; WITNESS122 STABS=20 CAUGHT=20; AGGREGATE122 STABS=1 CAUGHT=1 |
| --catalog | 0 | ROOTS122 43/36; WITNESS122 62/20; AGGREGATE122 11/1 |
| --sintaksis | 0 | SINTAKSIS122 PYTHON=5 |

`python3 witness_probe.py --census` → rc 0, `WITNESS122 CASES=62 STABS=20`. Счётчики было → стало: WITNESS122 клетки 56 → 62, стабы 19 → 20; прежние клетки 74 → 74, ROOTS122 43/36 → 43/36, AGGREGATE122 11/1 → 11/1. Новый стаб даёт шесть строк `caught=True`, все прочие стабы также пойманы; живых стабов 0.

В замере ДО красны ровно все шесть строк таблицы новых клеток, на каждом входе и в обоих состояниях OUT production даёт `subject_rc=0` вместо 2. Фрагмент:

```text
WITNESS122 no-plan-all-witness-keys subject_rc=0 RED absent-out:rc=0 want=2,absent-out:usage-produced-success-marker,absent-out:missing-plan-diagnostic,existing-out:rc=0 want=2,existing-out:usage-produced-success-marker,existing-out:missing-plan-diagnostic
WITNESS122 OUTPUT 'absent-out: CIPREFLIGHT_OK jobs=1 station=0\n\nexisting-out: CIPREFLIGHT_OK jobs=1 station=0\n'
WITNESS122 TOTAL=62 GREEN=56 RED=6
```

Честный эквивалент без witness-ключей уже существует: `k-preflight` и `k-preflight-contract` дали rc 0 с `CIPREFLIGHT_OK` и зелёные клетки на production и модели. Прежние 56 WITNESS122 также зелёные; новых неожиданных красных нет. После production-исправления Implementer122R 74767caa38ccda03c9a0a8284c56cf210681ed4f получено 62/62/0; обе repo-двери выше возвращены к 0.

Замер ПОСЛЕ 2026-12-02: scratch `.arch122f2-scratch/tree` внутри копии architect распакован из `git archive 74767caa38ccda03c9a0a8284c56cf210681ed4f`, без подмен production или батареи. Обозначения: `S=$PWD/.arch122f2-scratch/tree`, `B=$S/fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh`, `T=$PWD/.arch122f2-scratch/tmp`; каждый bash — с cwd копии architect, команды выполнены последовательно. `env TMPDIR="$T" bash "$B" --repo "$S" --cell w7` → rc 0, `WITNESS122 TOTAL=62 GREEN=62 RED=0`. `env TMPDIR="$T" bash "$B" --repo "$S"` → rc 0, `ИТОГ 122 (red): клеток 74, зелёных 74, красных 0`, `ROOTS122 TOTAL=43 GREEN=43 RED=0`, `WITNESS122 TOTAL=62 GREEN=62 RED=0`. Все новые usage-клетки дают `subject_rc=2 GREEN`; красный замер ДО выше сохранён как исторический.

`--sintaksis` запущен с `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`; существующий режим выполняет bash -n и ast.parse, не shellcheck — отдельный shellcheck не заявляется. pre_critic и check_sdacha --run не запускались по запрету задания. Живой продукт/сеть/Docker/PG/required CI не проверялись. Остатки С-1…С-9 не исправлялись; пять непойманных workflow-arg-vs-plan/out-preexisting/expr-in-local-run/missing-workdir/non-bash-shell остаются testFinding=residual (С-3), не новые клетки этой пачки. Проверка untouched OUT здесь относится только к ошибке вызова без плана, не закрывает С-3.

Процесс: новых наблюдений сверх входного Б-1 не выявлено; общий NABLIUDENIA_ARCHITECT.md вне зоны, в wip не дописывался.

Независимая статическая мера по AST: `AST WITNESS122 OLD=56 NEW=6 TOTAL=62 STABS=20` (rc 0); прямые ключи CASES плюс ключи OUTPUTS и PLAN_USAGE согласны с исполняемым --census. Первая попытка меры ошибочно применила ast.literal_eval к OUTPUTS с DictComp (`ValueError: malformed node or string on line 37`); исправлена сама мера на подсчёт AST-ключей, батарея не перезапускалась.
