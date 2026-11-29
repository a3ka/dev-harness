# СДАЧА 234 — конфигурационные источники станции

База reference: 369ab0e1e84f14a6b510d7aadbde468b66900756. Исправление OBJECT fca81edd15db6958ed00316f3cbf05222fe6dd8a по FAIL critic, вызов 1/2: вход /tmp/dev-harness-verify/s2-crit234-v1.md, sha256 9d4cc5dabf3e8ef90e7af403f9b4d836a544e9f2e8af67e7277f4a451eb41ecb. Вердикт предоставлен вне дерева, не выдаётся за закоммиченный артефакт этой ветки. Production, чужие frozen-тексты, реестры и CI не изменены.

Полный первоисточник audit-station.md включён побайтно (sha256 4b9b96b58ef6b5209ebd152ba6d0f943545399f44d8af7f49d9610c52f750147). audit_source.py связывает каждую непустую строку с пятью пунктами либо обоснованным остатком; source.json хранит карту и потребителей/клетки. audit.json — отдельно повторная локализация литералов кода, не источник полноты. frozen.json и intersections.txt получены живым git show высших frozen-тегов; секция контракта генерируется context.py --write.

Reference build.py накладывает узкие изменения на настоящие двери базы в одноразовой установке, не предписывает побайтный перенос implementation. make_task/spawn и замок вызываются целыми CLI; screen — функция специального решения с настоящими Git/session. Табло исполняет настоящий Python с Git и контролируемым gh; glob вне частного мира отсекается. Маркер сначала судится безопасной shell-инициализацией, затем полными restart/peak/loop с реальным I/O и toy-процессом мира 997. Штатный ORCH_PEAK_TEST подменяет только внешние сигналы/tmux, не транзакцию маркера. Это не остановка станции.

Оракул хранит значения, MANIFEST и branch tip в памяти до вызова субъекта. Частные Git-миры под tmp этой копии удаляются TemporaryDirectory. Ключи, живые ops.env, сетевые ответы и журналы станции не используются. Каталог мутаций/связей порождается из MUTANTS в probe.py: каждая связь отдельно после полного честного контроля. Исключение/timeout/битый stdout/неприменимый якорь — rc 2, не поимка. До реализации --repo . остаётся красным.

## Двери

- Model · bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --stabs · 0 · 0
- Catalog · bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --catalog · 0 · 0
- Format · bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --sintaksis · 0 · 0
- Corrections · fixtures/workshop_project/vynos_znachenij_234/corrections.py · 0 · 0
- Back-attack · fixtures/workshop_project/vynos_znachenij_234/corrections.py --back-attack · 1 · 1
- Repo-before · bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --repo . · 1 · 1
- Precision · bash scripts/check_precision_gate.sh . contracts/234-vynos-zashityh-znachenij.md · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/234-vynos-zashityh-znachenij.md · 0 · 0
- Wiring-grammar · bash scripts/check_provodka.sh --grammar . contracts/234-vynos-zashityh-znachenij.md · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh --repo . contracts/234-vynos-zashityh-znachenij.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: строки дверей; сырые rc pre_critic и check_sdacha в results.json, не доказательство реализации · - · -
- К-02 · чисто · вход: audit-station.md, audit_source.py, source.json; полный пинованный источник и построчная карта выбранного/остатка · - · -
- К-03 · чисто · вход: frozen.json и Совместимость; полномочные v+1 140/016/085/090 требуются до freeze, санкция не сочинена · - · -
- К-04 · чисто · вход: implementer владеет миграцией шести семейств вызывающих клеток и перепином 074; последовательность после freeze/ленда 231/228; live census 161 объявление · - · -
- К-05 · чисто · вход: шесть rc-правил приёмки и полный регресс после разрешённой миграции · - · -
- К-06 · чисто · вход: probe.run/execute; ошибки подготовки/среды не поимка, rc 2; отказ субъекта отдельный boolean · - · -
- К-07 · чисто · вход: реальные CLI/Git, reference поверх базы, одна команда --repo до/после реализации; marker I/O и эффект loop · - · -
- К-08 · чисто · вход: MUTANTS/stabs.tsv; fixed-dashboard-back и fixed-dashboard-probe-back исполняются на собственных различающих входах · - · -
- К-09 · чисто · вход: dashboard-back-tokens/back-renamed/back-legacy-negative судят классификацию потока, не всегда печатаемую строку back; остальные объявленные оси сохранены · - · -
- К-10 · чисто · вход: gate, GRP/START/warn, MANIFEST/worktree tip, stdout/argv gh, файлы маркера и перезапуск toy-сессии · - · -
- К-11 · чисто · вход: ожидания и MANIFEST/tip в памяти до субъекта; live-журналы за пределами мира не читаются · - · -
- К-12 · чисто · вход: jsonschema, bash -n, shellcheck, node --check, Python compile; SCHEMA_LEVELS существующего resolver · - · -
- К-13 · н/п · секреты не читаются/не выводятся, новый протокол секретов не вводится · - · -
- К-14 · чисто · вход: эквивалентный JSON в corrections.py/Format; model до мутаций; переименованный back и прежний признак-приманка; прежние отрицательные пары сохранены · - · -
- К-15 · чисто · вход: inventory.py: AUDIT 92 FOUND 92 DRIFT []; CELLS 37 STABS 16 LINKS 21 INTERSECTIONS 161; audit_source.py: LINES 45 POINTS 5 · - · -
- К-16 · чисто · вход: рисковый допуск; доверенный install-профиль, не самосанкционирование cwd; остатки и ловцы названы · - · -
- К-17 · н/п · станция не объявляет продуктовую архитектурную модель 188 или sourceCanon · - · -

## Дельта

- К-02 · канон/инструмент · fixtures/workshop_project/vynos_znachenij_234/corrections.py · 0 · 0
- К-04 · канон/инструмент · bash scripts/check_precision_gate.sh . contracts/234-vynos-zashityh-znachenij.md · 0 · 0
- К-08 · клетка · fixtures/workshop_project/vynos_znachenij_234/corrections.py --back-attack · 1 · 1
- К-09 · клетка · bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --stabs · 0 · 0

## Доказательство исправлений

К-02: вместо списка выбранных литералов предъявлен исходный документ с sha256 и исчерпывающая карта строк. corrections.py оставляет эквивалентный JSON зелёным; изменённые байты источника, его пин, пропущенная выбранная строка и пропущенная строка остатка красны. Новый самостоятельный Markdown-парсер не нужен: сравнивается карта с каноническими байтами/данными.

К-04: контракт назначает одного implementer писателем миграции state/маркера, добавляет все вызывающие семьи и перепин 074 в его зону. context.py берёт пересечения непосредственно из git show <высший тег>^{commit}:<путь>; precision судит объявленные зоны. Порядок уточнён без снятия прежнего регресса: freeze 234 после полномочных переходов, затем ленд 231/228, реализация и миграция единым кандидатом. Architect этой пачкой чужие проверки не переписывает.

К-08/К-09: снятие/граница запрещены полным предметом обоих потоков; стандартный валидатор не наблюдает классификацию журнала, поэтому нужны поведенческие клетки. Мутация критика tokens('back', txt) → txt.count('Complior-back') стала адресным стабом fixed-dashboard-back; соседняя fixed-dashboard-probe-back возвращает литерал Service-Q и красна на переименованном Engine-Z. Честные конфигурации зелены на всех новых входах, включая прежний токен-приманку. Оракул наблюдает полные строки потоков/итога и отсутствие ложной активности harness, а не постоянный текст backend UI. В исходном вердикте ДО ремонта: KLETKI 34 KRASNYH 0, rc 0; ПОСЛЕ повторяет corrections.py --back-attack, сырой stdout/rc — results.json. Списки/числа каталога сверены inventory.py и check.py, не ручной перепривязкой в прозе.

## Измерения и передача

verify.py последовательно сохраняет argv/stdout/stderr/rc/секунды команд в results.json, включая corrections, исходную мутацию критика, --model/--stabs/--catalog/--sintaksis/--repo, precision/spec/grammar, pre_critic и check_sdacha. Pre-critic и Sdacha запускаются с конечным timeout; SDACHA_OKRUG=1 — штатный разрыв рекурсии лист↔дверь. Заявленные rc строк дверей проверяются исполняемой сдачей на текущем кандидате.

Полные production-регрессы 104/140/161/090/997/080/085/093/074 и реальная остановка/установка станции НЕ запускались в архитекторской пачке. Они обязательны на реализации после полномочной миграции, не заменяются reference и не объявляются зелёными. Обычный done-гейт CI-проводки до её подключения не объявляется зелёным.

Слово владельца требуется для v+1 140 (58,67–71,210: конфигурационные policy/models/caps), 016 (51–52: явный recovery отсутствующего worktree при сохранённой ветке), 090 (82,125: ORCH_MARK → ORCH_RESTART_MARKER), 085 (151–163: каноническая замена имени ENV для сверки исторических строк без переписывания снимков/пинов). Frozen 997 не закрепляет имя ENV, его текст по этой дельте не меняется; 095/161 также остаются неизменны. Все изменения production/чужих клеток и перепины принадлежат implementer после полномочного перехода.

## Наблюдение процесса

Новая запись общего А-журнала в wip не создаётся. Сохранён прежний кандидат наблюдения для main: HOME-изоляция теста не герметизирует абсолютный glob orch-tablo — старый субъект мог читать журналы станции и давать ложную зелень. Цена — один локальный прогон; источник — прежние results.json, production project-session; класс — конструкция проверки. Закрыто допуском glob только внутрь частного мира при сохранении настоящего чтения/сортировки журналов. Нового незакрытого дефекта процесса при этой доделке не выявлено.
