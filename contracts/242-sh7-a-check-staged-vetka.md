# Контракт 242 — SH-7 дверь A: страж «своя ветка wip/<NNN>/<автор>» в предупреждение

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый — контракт и красная батарея; production и замена старых клеток этой двери идут одним PR после заморозки.
КЛАСС РИСКА: рисковый — меняется проверка изоляции записи в ветку (авторизация); после реализации adversary → reviewer на итоговый OBJECT.
АРХИТЕКТУРА: не применимо — станционный Git-guard, продуктовая модель 188 не объявлена.
СДАЧА: fixtures/workshop_project/sh7_a_check_staged_242/SDACHA.md
КОНТЕКСТ: fixtures/workshop_project/sh7_a_check_staged_242/source.json — закреплённые commit/blob/sha256 и дословные ЗОНА-строки высших живых frozen-соседей на момент проектирования.

## Предмет и основание

Слово владельца V-0175, R-0589 (05.12.2026) дословно: «одобряю понижение дверей B и A (в порядке B → A, с удалением их старых батарей по одному PR на дверь); вариант C не трогаем — жёсткий кап кругов остаётся за владельцем».

Измеренная боль из owner-затравки R-0647, не повторный замер автора: страж 018 по последнему компоненту имени ветки дал ≥15 инцидентов на wip/NNN/implementer-b, wip/NNN/architect-h и групповых ветках; HANDOFF — 15 строк, NABLIUDENIA — 4, NABLIUDENIA_ARCHITECT — 4, dver_brifa_203 и forks/140 — по одному свидетельству; потери ~40/20/5 минут, две подмены identity owner. 06.12 отказ остановил Architect239h, Implementer181b/180b/235w и merge-коммиты оркестратора. Это исходные свидетельства, а не утверждение, что всякая групповая ветка сейчас отвергается: последний компонент orchestrator уже совпадает и пропускается старым предикатом.

Номер 242 выдан станцией: id/CONTRACT/242 и строка registry/contracts.tsv уже существуют; база конструкции 93a6a3d47584daa0562fba04724525761d4e14e2. Дверь B закрыта done/contracts/241/1. Предел Ш-7 по замеру 25.11: коды отказов замка 28→≤20, scripts 53 756→≤51 252 строк, fixtures 1 160 115→≤799 671. Этот предмет не добавляет кодов отказа замка и не расширяет иные двери.

Граница — тяжесть существующего «вне своей ветки wip/» при текущей именованной wip-ветке. На main, detached и не-wip сохраняется отказ при прежней премисе живой собственной wip-ветки. Не меняются зона staged-автора, identity, control-символы, mint 031, дверь B и кап C. Frozen-тексты не правятся. По ADR docs/owner/adr/2026-11-21-plan-fable.md §2–3 production и замена старых клеток идут одним PR; перечень заменяемых обязательств переносится в его описание.

## Существующее

| Уже существует | Переиспользование и граница |
| --- | --- |
| scripts/check_staged.sh:449–497, 018 | has_own_wip читает refs/heads/wip/, сравнивает последний компонент буквально; own при любом NNN молчит. Меняется только тяжесть ветки несовпадения на wip, а не синтаксис разрешений. |
| scripts/check_staged.sh:960–963; scripts/lib_zones.sh | Зона автора судится после ветки; union зон из frozen-блобов остаётся единственным источником. Предупреждение не завершает проверку успехом. |
| 031/049, manifest-door внутри check_staged | Существующий mint-путь orchestrator не блокируется преждевременно стражем 018; main и dual-control остаются требованиями самой двери минта. |
| 080, fixtures/dver_bugfiks_080/stub_s9.sh | Общий file-config identity запрещён; stub_s9 различает только user.email и заканчивает на «не судится» env-bot без frozen-зон. Его копия старого стража недостижима на этом входе; менять стаб не требуется. |
| fixtures/check_staged/case_vetka_* и known_residual_vetka_sudja_i_vladelec.sh | Заменяются только Р2/Р4; Р1/Р3 сохраняются. Known-red 080 Б-1 не возвращается в раннер и не чинится этим предметом. |
| 071 gitw_preflight_071, 140 zamok_predmeta, pre-push, land_agent | Реальные worktree/пара доставки, NE_IZOLIROVAN, сторонний WT, identity И-9 и запрет merge main→ветка — независимые механизмы изоляции, не понижаются. |
| 241; существующий журнал CI | Повторяем стандартную workflow-команду ::warning:: для записи в журнал без нового файла/сервиса; check_staged остаётся в шарде ap3, новая selftest-семья добавляется отдельно. |
| 203 dver_brifa; 087 и пересечения 094/095/098/122/187/193/218 | Это потребители/совладельцы staged-guard, не альтернативная реализация нового допуска; полный снимок живых frozen-зон производит context.py. |

Поиск: contracts/, registry/plan.tsv, scripts/, fixtures/; собственная ветка 242 есть, отдельного открытого PR по 242 на срезе gh pr list нет. Найденный готовый предшественник 241 переиспользован по структуре батареи, не скопирован как второй production-механизм. Постоянная проверка контекста читает immutable commit/blob, не будущие refs установки. Появление последующих frozen-тегов в installation не изменяет собственный Git-мир батареи; изменение origin самого мира меняет условия его реестра, неизменность результата тогда не обещается (К-07 по 241).

Обещание: различие последнего компонента wip-ветки больше не блокирует staged в зоне, но остаётся видимым; наблюдение — rc, обе полные трубы и Git/файловый эффект настоящего CLI. Н-39: стабы к ветвям привязывает architect по коду model.LINKS, НЕ проза контракта; контракт несёт инварианты и rc-команды.

## Замена frozen-обязательств и старых клеток

Источник — frozen/contracts/018/1, contracts/018-vetka-na-agenta.md:31–45,90–117,169–177. Заменяется только обязанность отвергать чужую/похожую текущую wip-ветку и требование красноты Р2/Р4. Собственная wip при любом NNN, премиса живой собственной ветки, main/non-wip/detached, суд путей и механизмы спавна/ленда не меняются. Запрет редактирования старых клеток заменён R-0589 только для следующих файлов; байты frozen-источников остаются нетронуты.

| Путь:строки базы | Замена и сохранённый сосед |
| --- | --- |
| fixtures/check_staged/case_vetka_chuzhaja_wip.sh:1,5–15,25,27–34 | Шапка и прежний Р2 становятся явным rc0 с точной строкой предупреждения и ::warning::; own-контроль rc0 остаётся. Финальный отдельный staged-путь вне зоны в чужой wip даёт rc1 «ОТКАЗ: вне зоны: …», не старый веточный отказ. |
| fixtures/check_staged/case_vetka_pohozhaja_wip.sh:1,5–17,27,29–36 | Аналогичная замена Р4: implementerXyz даёт rc0 + предупреждение/запись; own остаётся rc0, финальный чужой staged-путь — rc1 вне зоны. |

Причина финального красного вызова старого case — именно «ОТКАЗ: вне зоны:», отсутствующая в зелёном предупреждении; голое подавление через || true не считается проверкой реальных rc. Старые кейсы не удаляются целиком, не превращаются в вечнозелёные. Р1 case_vetka_rabochij_na_main и Р3 case_vetka_detached остаются hard. Stub_s9:214–261 — недостижимый на его env-bot входе блок; правка не нужна и путь не раздаётся. Прочие обязательства живых соседей из source.json сохраняются; ссылки на дверь A в 241 означают границу того предмета, не запрет нового санкционированного 242.

## Frontier и выбор

А. Сохранить премису стража; при несовпадении последнего компонента именованной wip-ветки предупреждать с записью в существующем журнале CI; main/detached/non-wip оставить hard. Выбрано: снимает измеренные ложные отказы без новой грамматики имён, исключений по суффиксам, автору либо номеру и без снятия staged-зоны.

Б. Закрытый regex-список разрешённых форм с предупреждением вне списка. Не выбран: добавляет вторую грамматику веток и будущую поддержку новых суффиксов/групп, а измеренная боль — сама блокирующая тяжесть несовпадения.

В. Убрать страж целиком. Не выбран: теряется сохранённая владельцем hard-граница main/detached и различение ошибки чтения ветки. Удаляются ставшие ненужными строки отказной wip-ветви, не весь страж.

## Инварианты

И1. Прежняя область стража: зонированный автор, непустой staged-набор и живая refs/heads/wip/ с последним компонентом, буквально равным автору. Прежние выходы «не судится», пустой staged и отсутствие своей живой ветки сохраняются. Собственная текущая wip-ветка (последний компонент == автор) при любом NNN, включая групповой путь, проходит молча к суду путей. Новый список допустимых имён/ролей не вводится.

И2. При этой премисе и успешно прочитанной текущей wip-ветке с иным последним компонентом прежний отказ меняет только тяжесть. В stderr самостоятельная строка: «ПРЕДУПРЕЖДЕНИЕ: » + дословное тело прежнего диагноза после «ОТКАЗ: » (автор, живая форма, текущая ветка и пояснение сохраняются). Тот же текст записывается стандартной workflow-командой ::warning:: в stdout; %, CR, LF экранируются по грамматике GitHub workflow commands. Продолжается полный суд каждого staged-пути; rc0 только при отсутствии иных отказов. Нет отдельных журналов и новых форматов учёта.

И3. При прежней премисе main, другая не-wip ветка и detached сохраняют прежние rc1 и диагноз «ОТКАЗ: вне своей ветки wip/ …». Ненулевой rc git symbolic-ref не удостоверяет ветку даже при непустом stdout: допуск/предупреждение по таким байтам запрещены, применяется прежний отказ неустановленной ветки (detached HEAD). Отсутствие собственной живой ветки не объявляется ошибкой этим предметом.

И4. Зона staged-автора не понижается ни на одной форме ветки: own, foreign, похожая, suffix и nested. Чужой путь даёт прежний rc1 «ОТКАЗ: вне зоны: …» даже после предупреждения. Identity, file-config, control-символы, charter/draft и mint 031/049 сохраняются. Штатный mint orchestrator на main с собственным живым wip проходит своей дверью; тот же mint на wip по-прежнему rc1 «дверь минта 031: дверь не на main», а неполный mint — прежняя причина тега. Нельзя разрешить весь staged-набор из-за наличия manifest-пути.

И5. CLI не меняет HEAD, refs, индекс, config и рабочие файлы судимого Git-мира; прежний scratch библиотек не считается продуктовой записью. Production и Р2/Р4 заменяются одним носителем implementer, сохраняя Р1/Р3 и known-residual. Orchestrator сохраняет шард ap3/check_staged и добавляет check:sh7-a-staged-242-family-selftest с замером. Ни кап C, ни check_zones, ни frozen-тексты не меняются.

## Проверяемый шов и демаркация

Публичный bash scripts/check_staged.sh ROOT, cwd=ROOT, с настоящим индексом, annotated frozen-тегом и штатными ЗОНА-строками. Identity — адресный env контекста хука, общий file-config не несёт user.name/email; технические Git-коммиты используют -c, не owner. Mint строит собственный bare origin. Только ветвь отказа symbolic-ref инъецируется узкой обёрткой настоящего Git в PATH; прочие операции делегируются реальному бинарю. Это свидетельство fail-closed, не доказательство доверенности адверсариальному Git.

Конформный контрпример = расхождение на таком входе, инвариантное к значениям автора, NNN, пути и ветки в пределах документированной Git-грамматики. Одно значение вне грамматики не доказывает предмет. Ожидания rc/полных stdout/stderr и Git/файлового эффекта снимаются в память ДО кандидата: прежний CLI даёт канон неизменяемой части; для И2 канон продолжения снимается на собственном чекауте с тем же staged-набором, затем ветка восстанавливается. Модель меняет только disposable installation; production автором не правится. Закреплённая база — probe.BASE; установка не подменяет .git мира. Будущая собственная версия и чужой frozen-тег только installation проверяются со старым миром и честным own-соседом; неполнота remote-реестра не амнистируется. Ошибка runtime/снимка, неоднозначный якорь и пустой каталог — NOT_IMPLEMENTED rc2, не предметная краснота и не убийство стаба.

## Приёмочный критерий

B = bash fixtures/workshop_project/sh7_a_check_staged_242/red_sh7_a_242.sh. Ниже сценарии/правила, не заявление уже прогнанной зелени.

Дано production до 242; когда B --repo .; тогда rc1 с адресными RED чужих/похожих wip, а не runtime. Дано честный контроль; когда B --model; тогда rc0, KRASNYH 0: wip-несовпадение предупреждает, main/detached/non-wip и ошибка определения ветки отказывают, own молчит; разрешённому staged в каждой форме противопоставлен чужой путь с прежним зонным отказом. Пустая identity и control-имя отказывают; штатному mint на main противопоставлены wip и отсутствие тега.

Дано адресные обманки; когда B --stabs; тогда rc0, ZHIVYH 0; каждая различается своей клеткой и не краснит привязанного честного соседа. Дано более поздняя собственная версия и чужой frozen-тег installation, Git-мир неизменен; когда B --model; тогда прежние warning/own результаты и Git-эффект сохраняются.

- `bash fixtures/workshop_project/sh7_a_check_staged_242/red_sh7_a_242.sh --repo .` → красная: RED

Дано реализованный носитель; когда B --repo .; тогда rc0, KRASNYH 0. Правила формы: B --catalog и B --sintaksis → rc0, непустой уникальный каталог и настоящий validate_std bash. Правило контекста: python3 -B fixtures/workshop_project/sh7_a_check_staged_242/context.py → rc0, immutable источники и производный канон ПЕРЕСЕЧЕНИЕ совпадают. --snapshot/--write — авторская генерация, не обход live precision.

Правила сдачи: bash scripts/check_ceilings.sh .; bash scripts/check_spec_ready.sh . contracts/242-sh7-a-check-staged-vetka.md; bash scripts/check_provodka.sh . contracts/242-sh7-a-check-staged-vetka.md; bash scripts/check_precision_gate.sh . contracts/242-sh7-a-check-staged-vetka.md; bash scripts/check_sdacha.sh . contracts/242-sh7-a-check-staged-vetka.md --run → каждый rc0. pre_critic запускает только orchestrator.

После реализации implementer предъявляет bash scripts/verify_antiplacebo.sh . --scope check_staged → rc0 с заменёнными Р2/Р4 и сохранёнными Р1/Р3. Orchestrator добавляет CI check:sh7-a-staged-242-family-selftest: B --repo ., B --stabs, B --catalog, B --sintaksis и context.py → все rc0; gen_ci_steps.sh --write/--check, замер и старый шард ap3/check_staged остаются его зоной. Двухнедельное наблюдение предупреждений — cognitive-only: orchestrator предъявляет владельцу зафиксированный вред либо отсутствие записанного вреда, ловец reviewer; отсутствие записей не доказывает отсутствие вреда.

## Зоны и проводка

ЗОНА architect: contracts/242-sh7-a-check-staged-vetka.md fixtures/workshop_project/sh7_a_check_staged_242/
ЗОНА implementer: scripts/check_staged.sh fixtures/check_staged/case_vetka_chuzhaja_wip.sh fixtures/check_staged/case_vetka_pohozhaja_wip.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/
ЗОНА arbiter: verdicts/arbitration/

ПРОВОДКА:
- guard=scripts/check_staged.sh

ПРОВОДКА-ЭНФОРСМЕНТ: меняется тяжесть существующего pre-commit решения, не поведенческая норма роли. Вывод предупреждения и журнал CI используют существующие трубы; новая selftest-семья подключается orchestrator в том же PR.

## Предпосылки

ПРЕДПОСЫЛКИ:
- setting Git, bash, Python3 с tarfile extraction filter, jq и стандартные Linux-утилиты доступны в station CI.
- setting VALIDATE_STD_SHELLCHECK указывает pinned shellcheck 0.11.0 из ops/server/validators.tsv.
- setting Для mint-клеток есть собственный bare origin; настоящие secrets, variables, environments и новые GitHub settings не требуются.

## Модель угроз

ЗАЩИЩАЕТ:
- От блокирования staged в зоне только из-за несовпадения последнего компонента wip-ветки и от молчаливого допуска без предупреждения/записи.
- От расширения понижения на main, detached, non-wip, ошибку определения ветки, staged-зону и mint-ограничения.

НЕ ЗАЩИЩАЕТ:
- От записи в чужую wip-ветку как самостоятельного нарушения: сознательно понижено R-0589; ловцы — журнал предупреждений и reviewer, зона staged в check_staged, check_zones по автору, zamok NE_IZOLIROVAN, gitw_preflight постороннего WT, pre-push И-9/merge-main и land_agent.
- От отсутствия живой собственной wip, подмены identity, обхода хука либо адверсариального Git/runtime при общем uid; прежняя граница 016/018, ловцы — spawn/доставка замка, доверенная среда CI и reviewer по диффу.
- От иных исторических отказов двери B и превышения капа C; ловцы — check_zones и freeze_contract, ни один из этих механизмов здесь не меняется.

## Пересечения

ПЕРЕСЕЧЕНИЕ architect: contracts/242-sh7-a-check-staged-vetka.md — 993 дверь A 242
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/sh7_a_check_staged_242/ — 054 дверь A 242
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/sh7_a_check_staged_242/ — 055 дверь A 242
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/sh7_a_check_staged_242/ — 105 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_staged/case_vetka_chuzhaja_wip.sh — 016 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_staged/case_vetka_chuzhaja_wip.sh — 018 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_staged/case_vetka_chuzhaja_wip.sh — 019 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_staged/case_vetka_chuzhaja_wip.sh — 023 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_staged/case_vetka_chuzhaja_wip.sh — 080 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_staged/case_vetka_pohozhaja_wip.sh — 016 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_staged/case_vetka_pohozhaja_wip.sh — 018 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_staged/case_vetka_pohozhaja_wip.sh — 019 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_staged/case_vetka_pohozhaja_wip.sh — 023 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: fixtures/check_staged/case_vetka_pohozhaja_wip.sh — 080 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_staged.sh — 016 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_staged.sh — 018 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_staged.sh — 019 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_staged.sh — 023 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_staged.sh — 031 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_staged.sh — 049 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_staged.sh — 080 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_staged.sh — 088 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_staged.sh — 099 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_staged.sh — 184 дверь A 242
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_staged.sh — 996 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 дверь A 242
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 дверь A 242

## Незаполненные требования:
нет
