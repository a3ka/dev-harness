# СДАЧА 128 v2 — WAIT-GUARD-SVOJ-REPO

Предреализационная пачка. Production и contracts/** не меняются. Полный текст переноса: CONTRACT-v2-draft.md. Фактические rc и полные stdout/stderr каждой команды — evidence.txt, записывается acceptance.py. Поля дверей ниже — ожидаемые rc, не утверждение о проведённом суде.

## Двери

- Catalog · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --sintaksis · 0 · 0
- Before · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --candidate . --seed 42 · 1 · 1
- Model · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --model --seed 42 · 0 · 0
- Stabs · bash fixtures/workshop_project/wait_guard_128/red_wait_guard_128.sh --stabs --seed 42 · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- DraftSpec · bash scripts/check_spec_ready.sh . fixtures/workshop_project/wait_guard_128/CONTRACT-v2-draft.md · 2 · 2
- Threat · bash scripts/check_threat_model.sh . fixtures/workshop_project/wait_guard_128/CONTRACT-v2-draft.md · 0 · 0
- Wiring · bash scripts/check_provodka.sh . fixtures/workshop_project/wait_guard_128/CONTRACT-v2-draft.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: acceptance.py запускает Catalog/Syntax/Ceilings/Threat/Wiring; DraftSpec — именованный rc2, не зелёная готовность к суду; перенос и оставшиеся формы ниже · - · -
- К-02 · чисто · вход: V-0051/R-0449 и task-128-architect-b.md: только своё repo, fail-closed неопределённости; инварианты v1 сохранены · - · -
- К-03 · чисто · вход: frozen128/1 commit/blob в Существующее; намеренно меняется множество PR, не судимость/табло/порог/fail-open · - · -
- К-04 · чисто · вход: единственная зона implementer .omp/extensions/wait-guard.ts; все изменения архитектора в семье; перенос contracts делает orchestrator · - · -
- К-05 · чисто · вход: приёмка с rc-командами, негативные пары и живые ограничения; сырые выводы evidence.txt · - · -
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

## Готовность к критику

Нужен разрешённый перенос полного CONTRACT-v2-draft.md на contracts/128-wait-guard.md (строка владельца — только orchestrator из реального слова), затем формы check_spec_ready/check_threat_model/check_precision_gate/check_provodka/check_sdacha --run и pre_critic на перенесённом кандидате. Сейчас check_spec_ready получает basename CONTRACT-v2-draft.md и обязан вернуть именованный rc2 NNN-<slug>; обход копированием в contracts в этой пачке запрещён заданием. Нельзя выдавать старый frozen-текст за проверенный v2.

После переноса из листа убирается только дверь DraftSpec (предмет этой двери — неканоническое имя временного черновика), добавляются штатные Spec/Precision по contracts/128-wait-guard.md. Остальные двери и исходы предреализационной пачки не меняются. После реализации Before заменяется обычной продуктовой дверью с rc0 (старый baseline фиксируется историческим снимком при необходимости), без ослабления ожидаемых исходов клеток. До этого батарею отдельно от реализации в CI не лендить.

## Определение своего repo

Выбран один источник: GitHub origin установки от расположения расширения. Станция: ssh://git@github.com/a3ka/dev-harness.git → dev-harness, что совпадает с short_repo. Не выбраны cwd/basename каталога/профиль или fallback literal. Не-GitHub/локальный origin означает неизвестность и fail-closed на устаревшем PR, а не угадывание. Ограничение owner уже потеряно входным форматом: одноимённый repo другого owner считается своим. Смысловую замену этого определения не делегируем implementer молча; если владелец выберет профиль — нужна правка черновика до заморозки.

## Наблюдение процесса для общего журнала main

Без ручной А-нумерации в wip: требование «новые клетки должны быть красными на v1» нельзя буквально применять к каждой новой клетке: свой PR и предметная строка на v1 уже честны. Цена потенциального дефекта — ложная краснота честного соседа/ослабление оракула. Источник: задание п.3 и frozen128/1, измеряется Before (только новый поднабор красен) и Model/Stabs (все честные соседи зелены). Класс конструкции Н-39; закрыто явным различением адресного красного и контрольных новых клеток. Наблюдение для переноса orchestrator в общий журнал main, не новая запись А-NN на общей нумерации этой ветки.

## Фактический результат предреализационной пачки

`python3 -B fixtures/workshop_project/wait_guard_128/acceptance.py` → rc0, ACCEPTANCE_FAILURES 0. Полный сырой вывод каждой команды, обе трубы, expected/raw rc и время — evidence.txt. Seed 42.

| Дверь | raw rc | Наблюдение |
| --- | --- | --- |
| Catalog | 0 | CELLS 29 STABS 38, связи и SHA256 напечатаны |
| Syntax | 0 | Python compile и штатный validate_std bash |
| Before | 1 | 29 клеток, 23 сошлись, 6 новых красны; все 18 старых зелены |
| Model | 0 | 29 клеток, 29 сошлись, расхождений 0 |
| Stabs | 0 | 38 стабов, 38 поймано, непойманных 0; все 8 новых NAMED_RED/HONEST_NEIGHBOR True |
| Ceilings | 0 | потолки в порядке |
| DraftSpec | 2 | NOT_IMPLEMENTED: имя контракта вне грамматики NNN-<slug>.md |
| Threat | 0 | секция валидна: ЗАЩИЩАЕТ 3 / НЕ ЗАЩИЩАЕТ 5 буллетов |
| Wiring | 0 | существующая проводка валидна |

Адресное красное на production базы: c21-pr-chuzhoj, c23-pr-smes, c24-pr-nerazobran, c25-origin-neizvesten, c27-pr-podstroka, c30-origin-svezhij; acceptance независимо сравнил наблюдаемое множество с литеральным ожидаемым, exact=True. Новые контрольные c22/c26/c28/c29/c31 на базе зелены — это не потерянное предъявление.

--live/--load и формы перенесённого contracts/128-wait-guard.md в этой пачке NOT_RUN; это не уже пройденный pre_critic. После реализации требуется штатный станционный прогон/рестарт, как в черновике. Production, frozen-тексты и CI-конфигурация этой пачкой не менялись.
