# Контракт 256 — дверь 187а: доверие из закреплённой модели

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: кодовый — контракт и красный канон architect; production после freeze реализует implementer.
КЛАСС РИСКА: рисковый — безопасность/авторизация: происхождение свидетельства утверждения архитектурного решения.
АРХИТЕКТУРА: н/п — станционная дверь, не новая операция продуктовой модели.
СДАЧА: fixtures/workshop_project/approval_trust_256/SDACHA.md
КОНТЕКСТ: R-0990 через оркестратора, task-256-architect.md. BASE=c0fdb4b2d6b9b837282af245bc41fd1188aefa57. HANDOFF описывает более старое состояние; истинны дерево и kontrol. sourceCanon не объявляется.

## Существующее

- `scripts/check_architecture_contract.sh:arch187_model_prepare` уже выгружает точный полный SHA40 из architecture.lock.json через git archive, проверяет зависимости 203 и очищает временное дерево. `arch187_snapshot_digest` читает snapshotDigest СЛОВОМ из lock. `arch187_model_check` уже различает rc/gate/unresolved, но его check --base не передаёт approval-trust. Не создаём вторую архитектурную дверь, новый lock или профильный ключ.
- Frozen 187/4 сохраняет L3-решение владельца на предмет проекта, членство, зоны, схемы, digest, check/CI/reviewer; 226 — профильную применимость и clone; 252 — акторов L1 и committed critic. Это РАЗНЫЕ свидетельства: trust модели не заменяет L3-разрешение контракта, а 256 не меняет merge_architecture_pr.sh. Выбран отдельный ремонт 256 с пересечениями, а не переопределение frozen-обязательств.
- Прочитаны contracts/, registry/plan.tsv, scripts/, fixtures/, список wip refs и открытые PR станции: второго approval-trust/approval-channel/decision-journal механизма не найдено; открытые PR 1782/1779/1528 относятся к другим предметам. Результат поиска — отсутствие реализации транспорта, не утверждение об отсутствии будущих работ.
- Закреплённая модель №24: 0609cecf3417a7b66cdc3d4597e5ab56271a40ca, snapshotDigest d8244ee592a334b0046ade418fe4b451a0e27ad52605ecf7d90f5e595ded18df. Прочитаны её tooling/checks/{cli,approval-channel,approvals}.js, test/approval-channel.test.js, governance/decisions/approval-trust-source.json и package.json через checkout kit24-git; HEAD сверён с pin. Карта файлов/commit/blob/sha256 — source.json этой семьи. Образец consultant channel.log прочитан; 10-МБ approval-trust.json в дерево не копируется.
- У модели УЖЕ есть `prepareApprovalTrust(out, repository)` из tooling/checks/approval-channel.js; CLI этого файла — `--out FILE`, check принимает `--approval-trust FILE`. Модуль читает не worktree, а refs/remotes/origin/main и blob исходного manifest; проверяет regular blob, ancestry, sha256, документы/journal/releases. Manifest №24 ссылается на публикацию 75c6b4707cacf6923c45d66bc0af87dbc6ff779d и оригиналы 5b28f58d32a094897e790cc2f952cbe4b82e8dba, 010c2e43c240136ddec8527f8eac2408e686d10e, e7745c468bb75b269a7efa874f59b91b2a40aec4. Результат — format complior.decision-journal/1, journal и releases; это вычисляемый канал, не поле lock и не готовый файл кандидата.
- `approvals.js:loadApprovalTrust` дополнительно читает historicalAuthority через git show относительно корня модели. Поэтому одного JSON и git archive без Git-объектов недостаточно: тот же приватный Git-контекст нужен channel И check. Клон установки предоставляет закреплённые объекты/зависимости; сеть/npm ci дверь не запускает. Семья использует побайтный канон approval-channel.js из №24, не собственный валидатор публикаций; минимальный CLI-дубль судит только transport/rc, настоящий pin проверяется отдельной станционной пробой.
- Паттерны 187/226/252 переиспользуются: публичная дверь --model-only, собственные .git, исторический BASE, generated reference, адресные стабы, immutable source/context и SDACHA. Учтены А-59 (TMPDIR явный), А-75 (демаркация, не обещание полноты против таблицы значений), А-76 (ошибка инструмента не поимка), А-111 (capture вместо раннего grep в pipeline). Новый класс процессного наблюдения записывается в SDACHA без А-номера для main-журнала, не в общий журнал wip.

Обещание: современный pin получает проверенное доверие того же pin и проходит check при остальных зелёных ногах; плохое доверие не даёт разрешения. Наблюдение: реальная публичная дверь, argv/cwd/байты trust закреплённого CLI, rc/причина, неизменность продукта/донора и удаление временного мира. Статика фиксирует источники, поведение доказывает передачу; происхождение доказывают различные pin/HEAD/worktree плюс отдельный свидетель argv. Затронутые frozen-обязательства сохраняются, смысл L3-допуска не меняется.

## Предмет и конструкция

Один результат: `arch187_model_check` доставляет в check --base канал доверия, полученный штатным модулем закреплённой модели, а не из проверяемого проекта или головы клона. Production-изменение только в check_architecture_contract.sh вместе с его шапкой. Содержимое публикаций и их авторизация остаются за моделью, новые ключи/форматы/сети/обходы не вводятся.

Приватный Git-контекст у выгрузки модели содержит объекты выбранного pin и его предков; его refs/remotes/origin/main установлен РОВНО на SHA lock. Контекст не меняет refs/файлы донора. Штатный pinned prepareApprovalTrust формирует приватный временный JSON. В том же контексте вызывается pinned CLI с прежними --base/--base-digest и новым --approval-trust. Существующий cleanup удаляет весь мир и канал. Не допускается вызывать channel на живом donor origin/main: модуль штатно читает protectedRef, который может уже уйти вперёд относительно lock. Реализация может выбирать эквивалентный способ материализации Git-объектов, но не второй алгоритм доверия.

## Инварианты

И1. Единственные источники — полный commit и snapshotDigest существующего lock, исходники/публикации Git этого pin. Channel-модуль и CLI — из одной выгрузки. При современном pin с tooling/checks/approval-channel.js передаётся ровно одна пара --approval-trust FILE; JSON строит его prepareApprovalTrust, не станционный jq/копия из продукта. Значения путей/репозиториев/SHA не специальные случаи. Непушенные файлы модели, HEAD/более поздний origin/main, candidate approval-trust.json и COMPLIOR_APPROVAL_TRUST не источники. Clone из lock и ARCHITECTURE_ROOT сохраняют прежний смысл.

И2. Публикации проверяются штатным channel по Git pin, оригинальным байтам/sha256/ancestry и связи с journal/releases. Ошибка подготовки/чтения/пустой либо повреждённый инструмент → rc2 ARCH_NOT_EVALUATED, check не зовётся, зелень не выдаётся. Отсутствие manifest у современного pin даёт штатный пустой канал, а НЕ разрешение: если модель требует новое утверждение, check отвергает его rc1 ARCH_CHECK. Исторический pin без channel-модуля сохраняет прежний вызов БЕЗ неизвестной ему опции; это совместимость закреплённого ABI, не fallback после ошибки современного channel.

И3. Snapshot — прежний governance/baseline/approved.json, --base-digest — точное значение lock, не пересчитанный digest. После доверия выполняется check: rc1 → ARCH_CHECK, rc2/не-PASS gate при rc0 → ARCH_NOT_EVALUATED; ошибки входа инструмента не выдаются за модельный вердикт. rc0 с requiredModelGate PASS и unresolved latency остаётся зелёным. Доверие не заменяет check и не ослабляет остальные двери 187/203/226/252.

И4. Ни продукт, ни donor refs/индекс/файлы не изменяются; исходный protectedRef донора не передвигается. Временные Git/JSON удаляются после успешного и отказного исхода существующим cleanup. Синтетическая батарея независима от живых refs/tags установки: BASE/source/context фиксированы до субъекта, будущие собственная версия и чужой frozen не меняют результат. Недоступный исторический источник → rc2 NOT_IMPLEMENTED, не пусто-зелёное.

И5. Конформный контрпример: реальные Git-объекты, документированный manifest/CLI pin, корректный профиль 226, lock 167 и строка кодового предмета. Валидность = инвариантность к значениям SHA/путей/номеров при сохранении отношений И расхождение на таком входе. Негативы вне грамматики проверяются отдельно. Ожидаемые rc/причины/trust/digest и before-снимки — в памяти проверяющего ДО субъекта; диск субъекта не перечитывается как истина. Стаб различим своей клеткой и имеет честного зелёного соседа; привязка только в build.LINKS, не frozen-перечень примеров.

## Приёмочный критерий

B = `bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh`. Окружение: TMPDIR=/tmp/dev-harness-verify/arch256/t вне /home/harness, PYTHONDONTWRITEBYTECODE=1, пин shellcheck из VALIDATE_STD_SHELLCHECK. Команды исполняются последовательно.

- Дано честный контроль; когда B --model; тогда rc0 FAILURES 0: exact pin при ином HEAD/published ref/грязном donor и файле кандидата, переименование значений, clone из lock и старый ABI зелены; каждый отказ имеет собственный rc/причину и наблюдаемый вызов/отсутствие check.
- Дано адресные мутации после полного контроля; когда B --stabs; тогда rc0 ZHIVYH 0, каждое NAMED_RED true и HONEST_NEIGHBOR true; отсутствие флага, кандидатный/чужой/пустой канал, проигнорированный отказ channel и ослабление digest/check/rc различимы. SyntaxError/сбой инструмента не поимка.
- Дано текущая дверь без ремонта; когда B --repo .; тогда rc1 RED из-за недоставленного trust на современном pin. После implementer та же команда → rc0 FAILURES 0. `bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh --repo . --case pinned` → красная: RED
- Правило формы: B --catalog; B --sintaksis; python3 -B fixtures/workshop_project/approval_trust_256/context.py — каждый rc0, непустой каталог, immutable источники и пересечения совпадают, canonical channel побайтно совпадает с закреплённым исходником, bash -n/shellcheck/ast зелены.
- Правило реальной среды до freeze: B --pinned ABS_INSTALLED_MODEL → rc0 REAL_PIN 0609cecf3417a7b66cdc3d4597e5ab56271a40ca RC 0 на честном контроле с настоящим CLI/channel/историческим anchor №24. Модель/зависимости недоступны → rc2 NOT_IMPLEMENTED. Это обязательная станционная проба автора, не зависимость постоянного CI от внешнего checkout и не повтор известного красного живого pre_critic.
- Правило авторских дверей: bash scripts/check_spec_ready.sh . contracts/256-door-187a-approval-trust.md; bash scripts/check_provodka.sh --grammar . contracts/256-door-187a-approval-trust.md; bash scripts/check_threat_model.sh . contracts/256-door-187a-approval-trust.md; bash scripts/check_precision_gate.sh . contracts/256-door-187a-approval-trust.md; bash scripts/check_sdacha.sh . contracts/256-door-187a-approval-trust.md --run — каждый rc0. Швы листа SDACHA_TIMEOUT_SEK=1500 SDACHA_BUDZHET_SEK=3000. pre_critic проводит orchestrator на закоммиченном кандидате.
- Правило сохранения: после реализации `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo .` и `bash fixtures/workshop_project/arch_door_profile_key_226/red_arch_door_profile_key_226.sh --repo .` → rc0 без правки их входов/предикатов/ожиданий. 252/merge_architecture_pr.sh не меняется и новых вызовов ему не добавляется.
- Дано CI orchestrator; когда step check:approval-trust-256-family-selftest исполняет B --repo ., --model, --stabs, --catalog, --sintaksis и context.py; тогда каждый rc0, gen_ci_steps.sh --check и полный check_provodka → rc0. До реализации --repo . в этом шаге карантинится orchestrator по прецеденту 187/224, --model/--stabs остаются обязательными; карантин снимается до done. Чужие шаги не меняются, замер фактический.
ПОТРЕБИТЕЛЬ fixtures/check_check_contract_ready/: bash fixtures/check_check_contract_ready/doc_048/probe_zhivoy_vyzov_048.sh
ПОТРЕБИТЕЛЬ fixtures/drill_contract_change/: bash scripts/verify_antiplacebo.sh --scope drill_contract_change
ПОТРЕБИТЕЛЬ scripts/spawn_agent.sh: bash scripts/verify_antiplacebo.sh --scope spawn_agent
ПОТРЕБИТЕЛЬ scripts/check_spec_ready.sh: bash scripts/check_spec_ready.sh . contracts/256-door-187a-approval-trust.md
замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv

## Модель угроз

ЗАЩИЩАЕТ:
- От подмены происхождения trust продуктовым файлом, ENV или новой головой donor: код/данные pin, приватный protectedRef=pin, различающие миры и наблюдение пути/байтов argv.
- От выдачи доверия несуществующей/неполной/изменённой публикации: штатный pinned channel проверяет manifest, sha256 и ancestry; отказ подготовки останавливает check.
- От превращения trust в обход digest/check/rc/gate, и от загрязнения продукта/донора/оставления временного trust: прежний check и адресные негативы с before-снимками/cleanup.

НЕ ЗАЩИЩАЕТ:
- От компрометации установленного харнесса, Git/Node/PATH, закреплённого кода модели или доверенного lock/доставки пина: прежняя граница 187/203/226, ловцы CI, reviewer и защищённая публикация модели.
- От лжи доверенного издателя об авторизации оригинального решения либо семантического дефекта модели: штатный model gate/суд модели и reviewer; 256 передаёт доверие, не сам выдаёт полномочия.
- От произвольного вредоносного субъекта, узнающего конечные значения fixture, и same-uid TOCTOU внешней подмены: cognitive-only граница, ловцы adversary/reviewer и изоляция; батарея судит класс инвариантных мутаций, не песочницу.

## Зоны и исполнение

ЗОНА architect: contracts/256-door-187a-approval-trust.md fixtures/workshop_project/approval_trust_256/
ЗОНА implementer: scripts/check_architecture_contract.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → freeze → implementer → CI orchestrator → adversary → reviewer → land/done. Шапка двери документирует источник/cleanup/старый ABI одновременно с реализацией. Внешние репозитории и установка stable в этой пачке не меняются; доставку готового ремонта станции ведёт orchestrator. Источник truth/ABI уже выбран, новых вопросов исполнителю нет.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/256-door-187a-approval-trust.md — 993 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/approval_trust_256/ — 054 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/approval_trust_256/ — 055 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/approval_trust_256/ — 105 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_architecture_contract.sh — 187 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_architecture_contract.sh — 203 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/check_architecture_contract.sh — 226 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только транспорт доверия 256; чужие строки и обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только транспорт доверия 256; чужие строки и обязательства сохраняются
<!-- END FROZEN CENSUS -->

## Проводка

ПРЕДПОСЫЛКИ:
- setting Существующие bash, git, node (среда модели №24), jq, python3, tar, cmp и установленный shellcheck; новых secrets/variables/environments/repo settings нет.
- setting Для станционной пробы до freeze доступен установленный клон №24 с его Git-предками и node_modules/package-lock, без сети в двери. Постоянная батарея автономна.

ПРОВОДКА:
- guard=scripts/check_architecture_contract.sh

ПРОВОДКА-ЭНФОРСМЕНТ: ремонт транспорта в существующем страже, не новая поведенческая норма роли. Новая семья — потребитель CI step orchestrator и команд листа, каждый файл семьи потребляется runner/context/verify. Общие роли и старые батареи не редактируются.

## Потолки

Правка production ограничена одним скриптом, штатным модулем доверия и его приватным Git/JSON-контекстом; никаких retry/сети/нового реестра/формата. `bash scripts/check_ceilings.sh .` → rc0. Канон source/context генерируется единым context.py; не пишется второй валидатор manifest/approval semantics.

## Незаполненные требования:
нет
