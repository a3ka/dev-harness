# СДАЧА 128 v2 — WAIT-GUARD-SVOJ-REPO

После реализации: закрытие остатка О-1/О-1a reviewer Rev128a. Production, frozen-контракт и его зеркало не меняются. Текущая приёмка — `python3 -B fixtures/workshop_project/wait_guard_128/acceptance.py --residual`; она дописывает command/expected/raw rc/stdout/stderr в evidence.txt, сохраняя предреализационную историю.

## Двери

- Catalog · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --sintaksis · 0 · 0
- Candidate · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --candidate . --seed 42 · 0 · 0
- Model · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --model --seed 42 · 0 · 0
- Stabs · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --stabs --seed 42 · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/128-wait-guard.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/128-wait-guard.md · 0 · 0
- Threat · bash scripts/check_threat_model.sh . contracts/128-wait-guard.md · 0 · 0
- Wiring · bash scripts/check_provodka.sh . contracts/128-wait-guard.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/128-wait-guard.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: acceptance.py запускает Catalog/Syntax/Ceilings/Spec/Precision/Mirror/Threat/Wiring/Grammar и check_sdacha --run по перенесённому contracts/128-wait-guard.md · - · -
- К-02 · чисто · вход: V-0051/R-0449 и task-128-architect-b.md: только своё repo, fail-closed неопределённости; инварианты v1 сохранены · - · -
- К-03 · чисто · вход: frozen128/1 commit/blob в Существующее; намеренно меняется множество PR, не судимость/табло/порог/fail-open · - · -
- К-04 · чисто · вход: единственная зона implementer .omp/extensions/wait-guard.ts; данная разрешённая правка архитектора затрагивает контракт и его семью, не production · - · -
- К-05 · чисто · вход: приёмка с rc-командами, негативные пары и живые ограничения; сырые выводы evidence.txt; Mirror сверяет контракт и черновик через cmp · - · -
- К-06 · чисто · вход: отсутствующий runtime, ошибка Git-строителя, неуникальный якорь и неизвестная клетка — NOT_IMPLEMENTED rc2; новые стабы засчитываются только за адресное предметное расхождение, не импорт · - · -
- К-07 · чисто · вход: --model, настоящий Node/Python/Git, отдельные .git установки/проекта; HTTP/SSH origin — данные, ни одного fetch/push · - · -
- К-08 · чисто · вход: source.json stubs[].cell/neighbor и --stabs; счёт и перечень судятся раздельно, ошибку смешанного счёта обнаруживает заголовок · - · -
- К-09 · чисто · вход: своё/чужое, смесь, отсутствие/битый origin, PR-имя, предмет, порог−1/порог/порог+1, транспортные формы и смена origin · - · -
- К-10 · чисто · вход: точные строки reason, полный заголовок со счётом/причинами, порядок и число запусков, не только флаг block · - · -
- К-11 · чисто · вход: build_cell сохраняет literal want и ожидаемые строки/причины до import; живой оракул фиксирует origin/вывод до субъекта, не читает диск субъекта как истину · - · -
- К-12 · чисто · вход: штатный validate_std bash, Python compile, JSON parser; subject-specific строка табло — публичная грамматика, не YAML/самодельный формат-валидатор · - · -
- К-13 · н/п · CLI батареи не выводит окружение/токены; игрушечные origin не содержат секретов, сетевого API нет, live-output имеет прежнюю границу v1 · - · -
- К-14 · чисто · вход: те же имена через HTTPS/SSH/scp с .git/без, равное имя зелено, подстрока/регистр чужие; каждый новый мутант имеет честный зелёный сосед · - · -
- К-15 · чисто · вход: --catalog считает source.json, печатает связи и SHA256; контракт не фиксирует меняющийся перечень клеток/стабов · - · -
- К-16 · чисто · вход: обычный класс, нет security boundary; short_repo теряет owner — явно НЕ ЗАЩИЩАЕТ с ловцом reviewer/владелец · - · -
- К-17 · н/п · локальный guard ожидания не вводит операцию/схему/writer/isolationKey продукта 188 · - · -

## Дельта

- К-07 · канон/инструмент · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --model --cell c10-tablo-net --seed 42 · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --stabs --cell c13-bez-itoga --seed 42 · 0 · 0

История К-07/К-08: модель перенесла проверку пригодности runTablo перед ownRepo; bez-itoga перепривязан к перенесённому условию, po-itogu сам определяет body. Прежняя фраза этого листа о наличии Git-свидетеля в батарее была неверна (О-1a): наблюдение делалось внешним зондом критика, но не драйвером. Постоянный свидетель добавлен только исправлением О-1/О-1a ниже.

## Готовность к критику

Контракт перенесён в contracts/128-wait-guard.md на базе 4bca87fbd; данная правка И4 выполняется с дословной строкой владельца из задания task-128-architect-g.md. Лист и acceptance.py используют канонический путь контракта; прежняя дверь DraftSpec с ожидаемым rc2 заменена штатными Spec/Precision. Mirror отдельно сравнивает перенесённый контракт и черновик. check_sdacha --run исполняется acceptance.py с pin shellcheck 0.11.0 и бюджетами 900/3000 секунд.

Предреализационные результаты Before ниже — исторические, не текущая дверь. Текущий Candidate ожидает rc0; `acceptance.py` без флага сохраняет старый предреализационный маршрут, а `--residual` запускает постреализационную приёмку без устаревшего ожидания rc1.

## Определение своего repo

Выбран один источник: GitHub origin установки от расположения расширения. Он читается заново на каждом судимом wait с пригодным табло по И2; при отказе табло — fail-open с предупреждением без чтения origin. Станция: ssh://git@github.com/a3ka/dev-harness.git → dev-harness, что совпадает с short_repo. Не выбраны cwd/basename каталога/профиль или fallback literal. Не-GitHub/локальный origin означает неизвестность и fail-closed на устаревшем PR, а не угадывание. Ограничение owner уже потеряно входным форматом: одноимённый repo другого owner считается своим. Смысловую замену этого определения не делегируем implementer молча; если владелец выберет профиль — нужна правка черновика до заморозки.

## Наблюдение процесса для общего журнала main

Без ручной А-нумерации в wip: требование «новые клетки должны быть красными на v1» нельзя буквально применять к каждой новой клетке: свой PR и предметная строка на v1 уже честны. Цена потенциального дефекта — ложная краснота честного соседа/ослабление оракула. Источник: задание п.3 и frozen128/1, измеряется Before (только новый поднабор красен) и Model/Stabs (все честные соседи зелены). Класс конструкции Н-39; закрыто явным различением адресного красного и контрольных новых клеток. Наблюдение для переноса orchestrator в общий журнал main, не новая запись А-NN на общей нумерации этой ветки.

Наблюдение исправительного круга для переноса в main без А-нумерации: изменение порядка внешнего чтения нельзя подтвердить только rc/решением tool_call — c12/c13 были зелены при лишнем Git-чтении. Цена: необходимая правка модели и перепривязка одного стаба; источник: прозрачный Git-свидетель на базе 4bca87fb. Класс конструкции — проверка зависимости вычисления; закрыто переносом прежнего условия пригодности перед ownRepo и адресным наблюдением argv до/после.

## Исторический результат предреализационной пачки

`python3 -B fixtures/workshop_project/wait_guard_128/acceptance.py` → rc0, ACCEPTANCE_FAILURES 0. Полный сырой вывод каждой команды, обе трубы, expected/raw rc и время — evidence.txt. Seed 42.

| Дверь | raw rc | Наблюдение |
| --- | --- | --- |
| Catalog | 0 | CELLS 29 STABS 38, связи и SHA256 напечатаны |
| Syntax | 0 | Python compile и штатный validate_std bash |
| Before | 1 | 29 клеток, 23 сошлись, 6 новых красны; все 18 старых зелены |
| Model | 0 | 29 клеток, 29 сошлись, расхождений 0 |
| Stabs | 0 | 38 стабов, 38 поймано, непойманных 0; все 8 новых NAMED_RED/HONEST_NEIGHBOR True |
| Ceilings | 0 | потолки в порядке |
| Spec | 0 | OK по contracts/128-wait-guard.md |
| Precision | 0 | OK по contracts/128-wait-guard.md |
| Mirror | 0 | cmp: контракт и черновик совпали |
| Threat | 0 | секция валидна: ЗАЩИЩАЕТ 3 / НЕ ЗАЩИЩАЕТ 5 буллетов |
| Wiring | 0 | существующая проводка валидна |
| Grammar | 0 | грамматика проводки валидна |
| Sdacha | 0 | СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=2) |

Адресное красное на production базы: c21-pr-chuzhoj, c23-pr-smes, c24-pr-nerazobran, c25-origin-neizvesten, c27-pr-podstroka, c30-origin-svezhij; acceptance независимо сравнил наблюдаемое множество с литеральным ожидаемым, exact=True. Новые контрольные c22/c26/c28/c29/c31 на базе зелены — это не потерянное предъявление.

--live/--load и pre_critic в этом исправительном круге NOT_RUN. После реализации требуется штатный станционный прогон/рестарт, как в контракте. Production, frozen-тексты и CI-конфигурация этой пачкой не менялись.

## О-1/О-1a — постоянное наблюдение origin

Шов — реальные `git remote get-url origin` через PATH. Прозрачная Python-обёртка пишет JSON argv и исполняет `/usr/bin/git` с теми же аргументами; настоящие .git установки и проекта сохраняются. Перед каждым tool_call драйвер пишет границу вызова, после завершения Python-проверяющий читает собственный журнал. Непустой свидетель подтверждается точными init/config обоих миров; отсутствие свидетельства — rc2, не пойманный стаб.

`source.json` хранит литеральный вектор `origin_reads` каждой клетки до импорта субъекта. c10–c14 требуют ноль при каждом отказе табло; c22 требует [1,1,1], а не только общий счёт 3. Все прочие пригодные судимые wait также требуют ровно одно чтение, несудимые — ноль. Сравнение argv структурное: отдельные элементы remote/get-url/origin, не подстрока журнала. Каталог печатает эти векторы.

Пять m1-стабов по коду связаны с отдельными c10–c14; каждый засчитывается только за адресное `origin-reads-0-fakt-1`, не за изменение предупреждения или поломку среды. На том же мутанте c22 обязан оставаться зелёным. Прежние клетки и стабы сохранены.

`acceptance.py --residual` запускает Candidate/Model/Stabs/Catalog, затем создаёт одноразовый Git-клон production в tmp/j с отдельной .git: переносит readOwnRepo перед readTablo и требует rc1 с точным набором пяти адресных расхождений. Затем восстанавливает честный порядок с эквивалентной записью `t.usable === false` и требует полный rc0. Клон удаляется; TMPDIR раннеров наследуется снаружи копии.

Наблюдение процесса для main без общей А-нумерации: вердикт accept с residual не превращает внешнюю пробу судьи в постоянное покрытие батареи. Цена — повторный вызов architect; источник — О-1a и старый §Дельта. Закрыто постоянным argv-свидетелем и адресными m1-стабами; журнал NABLIUDENIA_ARCHITECT.md в wip не меняется.

### Фактический результат закрытия О-1/О-1a

`TMPDIR=/tmp/dev-harness-verify/Architect128i/tmp python3 -B fixtures/workshop_project/wait_guard_128/acceptance.py --residual` → rc0, `RESIDUAL_FAILURES 0` (seed 42). Полные команды и обе трубы дописаны в evidence.txt, блок RESIDUAL_O1.

| Команда | rc | Наблюдение |
| --- | --- | --- |
| B --candidate . --seed 42 | 0 | 29/29 |
| B --model --seed 42 | 0 | 29/29 |
| B --stabs --seed 42 | 0 | 43/43; все пять m1: NAMED_RED True / HONEST_NEIGHBOR True |
| B --catalog | 0 | CELLS 29 STABS 43, origin_reads и SHA256 |
| m1 production в одноразовом клоне, B --candidate | 1 | 24/29; только c10–c14, каждое расхождение origin-reads-0-fakt-1; exact=True |
| эквивалентный честный production в том же клоне, B --candidate | 0 | 29/29 |

Не запускались в этом закрытии: --live, --load, --sintaksis, двери формы, pre_critic, CI и станционный рестарт. Они не выдаются за проверенные. Production, модель, frozen-контракт и CONTRACT-v2-draft.md не менялись.
