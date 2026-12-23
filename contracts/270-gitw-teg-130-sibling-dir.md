# Контракт 270 — gitw: посторонний продуктовый каталог не скрывает .harness

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красная батарея; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — безопасность двери публикации frozen-тегов.
АРХИТЕКТУРА: н/п — существующий станционный Git-гард, новых продуктовых операций нет.
КОНТЕКСТ: R-0843, карточка консультанта m5799: Unaided-mob contracts/unaided скрывал .harness/contracts/172-*.md; publish frozen/contracts/172/1 давал «файлов 0». Номер выдан id/CONTRACT/270, BASE=b52e7cb4bf30eefda85f77166a91923da0ea9422. HANDOFF старее дерева; строку плана доставляет консультант до freeze, эта пачка её не меняет.
СДАЧА: fixtures/workshop_project/gitw_teg_sibling_dir_270/SDACHA.md

ПРЕДПОСЫЛКИ:
- setting Git, Bash, Python 3, npm, jq, curl для прежней батареи 130; pinned shellcheck 0.11.0 из ops/server/validators.tsv для validate_std.sh.
- setting Полная объектная база BASE и frozen-снимка context.json; локальные disposable Git-репозитории, без сети и новых secrets, variables, environments или permissions.

## Предмет

В main перенести селектор stable-хотфикса 6c88ecc0cc456099ccf0ebb9caba756799ed9afc и обеспечить fail-closed обязательных чтений дерева. judge_tag выбирает проектную раскладку, если успешное чтение непосредственных станционных путей не нашло ни одного `<dir>/<NNN>-*.md`, а не только если весь `<dir>/` пуст. Ошибка станционного ls-tree либо проектного ls-tree, когда он требуется, запрещает публикацию с диагнозом «дерево под тегом не читается»; ошибка не равна пустому множеству и не разрешает fallback. `<dir>` — прежние contracts|plans, NNN и версия — грамматика 130. Префикс выбирается до прежнего исключения точного draft. Done/id-теги, читатели frozen, предполёт 071 и полномочия публикации не меняются.

## Существующее

- contracts/130-teg-posle-teksta.md, scripts/gitw_teg_130.sh:59–131: NUL ls-tree, выбор раскладки, исключение draft, ровно один текст, равенство blob того же пути в main цели и accept v1…v; publish/hold и крюк scripts/gitw уже существуют. Исправляются селектор и передача ошибки ls-tree, не вводится второй гард.
- fixtures/workshop_project/teg_posle_teksta_130/ — действующая семья с собственным bare-origin и настоящими hold/publish; registry/ci-steps.tsv ключ check:teg-posle-teksta-130-family-selftest вызывает её без флагов. Искомого старого fixtures/teg_posle_teksta_130/ в дереве нет. Носитель 130 v2 охватывает draft, NUL-имена, blob/accept и смешанные раскладки; станционный draft сохраняет приоритет даже после фильтрации в ноль.
- Stable-хотфикс 6c88ecc0c реализует только селектор: вместо пустоты массива проверяет `^<dir>/<NNN>-[^/]+\.md$`. Обработка статуса процесса ls-tree им не исправлена: mapfile с process substitution может дать пустой массив при ошибке дочернего процесса. Fail-closed — дополнительная правка этого предмета, не свойство хотфикса. Сохранение живых 259/3 и 268/1 здесь не объявляется собственным прогоном.
- Поиск выполнен в contracts/, registry/plan.tsv, scripts/, fixtures/. Предмет 130 решает прежнюю публикацию, 268 — иной допуск FAST; реализации sibling-dir на BASE нет. Новая семья переиспользует способ вызова 130, а не его ожидаемые результаты. Census235 по immutable BASE: context.json закрепляет commit:path, sha256 и исходные зоны, будущие refs не исторический оракул.

Обещание: доступный проектный текст с посторонним продуктовым каталогом публикуется по прежним требованиям 130, а отказ любого требуемого чтения дерева не публикует тег и не обходит станционный приоритет. Наблюдение: rc, полные stdout/stderr hold/publish, тот же tag-object на цели, hold/local tag, неизменность main/index/рабочих файлов. Frozen 130 сохраняет blob/accept/draft и станционный приоритет; 045/071 неизменны. Маршрут пересечений до production удостоверяет orchestrator.

## Frontier

Выбрана локальная правка существующего judge_tag: селектор хотфикса плюс явная проверка статуса каждого требуемого ls-tree. Один селектор недостаточен по воспроизведению Crit270a; переход к другой раскладке после ошибки запрещён И3. Новый гард или изменение полномочий не нужны.

## Инварианты

И1. По успешному чтению дерева источника тега: существует непосредственный станционный путь точной формы `<dir>/<NNN>-[^/]+.md` — выбирается станционная раскладка; нет такого пути — читается `.harness/<dir>/`. Текст и verdicts используют один выбранный префикс. Подкаталог, чужой номер, вложенный файл и иное расширение сами по себе не мешают проектной раскладке. NUL-имена не превращаются в построчные записи.

И2. Присутствие станционного кандидата запрещает fallback даже при n=0 после draft-фильтра, n>1, неверном blob или verdict, включая станционный FAIL при проектном accept. Точный draft исключается прежним правилом 130 v2 только ПОСЛЕ выбора; похожие записи не получают нового исключения. Ошибка чтения не меняет этот приоритет.

И3. Отказ ЛЮБОГО требуемого ls-tree — станционного всегда, проектного при отсутствии станционного кандидата после успешного чтения — даёт publish rc1, stderr `gitw ТЕГ-ОТКАЗ: <тег>: дерево под тегом не читается: ls-tree <путь>/ упал`, без локального/удалённого frozen-тега, с сохранением hold. Ошибка станционного чтения НЕ делает проектную раскладку кандидатом. Несовместимый/пустой выбранный набор, нечитаемый main и прежние blob/verdict-отказы сохраняют прежние классы и rc. Ровно один текст имеет тот же blob по тому же полному пути в main цели; все verdicts v1…v — accept. Main цели неизменен.

И4. Остальные ветви judge_tag, грамматика frozen/(contracts|plans)/NNN/v, hold/publish, push-проба, done/id и предполёт 071 неизменны. Миры батареи имеют собственные .git и управляемую bare-цель; оракул полных каналов/rc/refs фиксируется в памяти до субъекта. Пустая выборка/недоступный anchor/сбой инструмента — rc2 NOT_IMPLEMENTED, не поимка стаба.

Конформность: настоящий Git-репозиторий с тегом прежней грамматики и локально доступными объектами, contracts либо plans, корень либо .harness; отказ требуемого чтения — конформный ошибочный вход. Валидный контрпример — расхождение на таком входе, инвариантное к номеру, версии, имени и SHA при сохранении отношений и документированной формы. PATH-fault адресно воспроизводит отказ чтения, все остальные операции — настоящий Git; это не обещание доверенности PATH. Связи обманок и входов — только в исполняемом каталоге.

## Приёмочный критерий

B = bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh. Команды из корня последовательно через nice -n 10, TMPDIR=$PWD/tmp/j, PYTHONDONTWRITEBYTECODE=1.

- Дано проект с contracts/unaided и доступным проектным текстом/accept; когда B --repo . --case sibling-product-dir; ДО rc1 RED sibling-product-dir, SUBJECT rc1 «под тегом файлов contracts/NNN-*.md: 0»; ПОСЛЕ rc0, SUBJECT rc0 и исходный tag-object на цели.
- `bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh --repo . --case sibling-product-dir` → красная: RED sibling-product-dir
- Дано станционная раскладка без .harness, проект без постороннего каталога, обе раскладки вместе, либо оба набора пусты; когда B --model и после реализации B --repo .; тогда rc0: первые два публикуются, обе раскладки судятся только по станционной, пустые отказывают n=0. Чужой номер/вложенный путь/расширение образуют тот же целевой класс, а не новый отказ.
- Дано неправильный blob, отсутствующий либо поздний не-accept verdict, два текста, только станционный draft при честном проекте либо недоступный main; когда B --model и после реализации B --repo .; тогда rc0 при собственной прежней причине отказа, без публикации и изменения main. Парные честные записи публикуются; draft рядом с настоящим не мешает.
- Дано ошибка только первого станционного ls-tree при обеих раскладках (станционный FAIL, проектный accept) либо только проектном тексте, ошибка требуемого проектного чтения либо всех ls-tree; когда B --model и после реализации B --repo .; тогда rc0: каждый субъект отказывает rc1 с диагнозом И3 и без frozen-тегов. Без fault станционный FAIL отказывает прежним verdict-диагнозом, честные станционный/проектный тексты публикуются.
- Правило: B --model → rc0 FAILURES 0.
- Правило: B --stabs → rc0 ZHIVYH 0, каждое предъявление несёт CONTROL, NAMED_RED и HONEST_NEIGHBOR.
- Правило: B --catalog → rc0, непустой каталог клеток/обманок.
- Правило: B --sintaksis → rc0, Python ast.parse и стандартный validate_std.sh bash.
- Правило: B --repo . ДО → rc1, красны ровно BEFORE_RED: селектор и чтения дерева; B --repo . --before-implementation ДО → rc0 BEFORE_EXACT True. На одном stable-хотфиксе B --repo . → rc1 ровно FAULT_RED, включая прежнюю ls-tree-error с уточнённым диагнозом И3. На хотфиксе плюс reference-правке чтений и ПОСЛЕ реализации B --repo . → rc0 FAILURES 0. Before-дверь не done-проводка.
- Правило сохранения: bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --repo . --seed 7 → rc0 на хотфиксе плюс reference-правке; штатная безфлаговая нога ключа 130 → rc0. Семья 130 не правится.
- Правило формы: bash fixtures/workshop_project/gitw_teg_sibling_dir_270/check_context.sh → rc0; та же команда --future-refs → rc0 с неизменностью снимка после своей поздней версии и чужого frozen-тега.
- Правило формы: bash scripts/check_spec_ready.sh . contracts/270-gitw-teg-130-sibling-dir.md → rc0.
- Правило формы: bash scripts/check_provodka.sh --grammar . contracts/270-gitw-teg-130-sibling-dir.md → rc0.
- Правило формы: bash scripts/check_threat_model.sh . contracts/270-gitw-teg-130-sibling-dir.md → rc0.
- Правило формы: bash scripts/check_precision_gate.sh . contracts/270-gitw-teg-130-sibling-dir.md → rc0.
- Правило формы: bash scripts/check_predposylki.sh . contracts/270-gitw-teg-130-sibling-dir.md → rc0.
- Правило формы: bash scripts/check_ceilings.sh . → rc0.
- Правило сдачи: bash scripts/check_sdacha.sh . contracts/270-gitw-teg-130-sibling-dir.md --run → rc0 при SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=900. Сырые каналы/rc — evidence.json; pre_critic запускает orchestrator.
- Правило CI: шаг check:gitw-teg-sibling-dir-270-family-selftest запускает B --repo ., --model, --stabs, --catalog, --sintaksis и check_context.sh; gen_ci_steps.sh --check, verify_ci_parity.sh и полный check_provodka до done → rc0 после подключения orchestrator. Только свой шаг и замер, чужие строки не меняются.

## Модель угроз

ЗАЩИЩАЕТ:
- От ложного отказа проекта из-за постороннего каталога/файла: выбор по точному номерному пути, настоящий publish в самостоятельной Git-цели.
- От публикации при отказе любого требуемого чтения дерева и обхода станционного FAIL ошибкой чтения: явный отказ, единый префикс, прежние blob/accept, проверка полного диагноза и refs.
- От плацебо проверки: независимые литеральные ожидания в памяти, адресные мутации с честными соседями, настоящий Git и неизменяемый frozen-снимок.

НЕ ЗАЩИЩАЕТ:
- От подмены Git/PATH тем же uid, компрометации установки или подделки цели; ловцы изоляция станции, оператор и независимые судьи. Fault-инъекция батареи — конформный ошибочный вход чтения, а не доказательство доверенности PATH.
- От сырого push мимо gitw, недокументированной грамматики и новых видов тегов; ловцы прежние 045/130, hooks и reviewer. Done-теги не новый предмет публикации.
- От расширения смысла frozen 130 без полномочия; ловцы orchestrator до раздачи, precision-гейт и reviewer по маршруту пересечений.

## Проводка

ПРОВОДКА:
- guard=scripts/gitw_teg_130.sh

ПРОВОДКА-ЭНФОРСМЕНТ: локальная механическая поправка существующего гарда, уже вызываемого scripts/gitw; новых поведенческих норм нет. Батарея потребляется приёмкой и сдаточным листом до CI; orchestrator подключает CI-шаг до done.

## Зоны и пересечения

ЗОНА architect: contracts/270-gitw-teg-130-sibling-dir.md fixtures/workshop_project/gitw_teg_sibling_dir_270/
ЗОНА implementer: scripts/gitw_teg_130.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Production и старые семьи architect не меняет. Исполнение: critic → freeze → implementer → CI orchestrator → adversary → reviewer → land/done. Пересечения исходных frozen-текстов генерирует check_context.sh; обязательства вне селектора И1 и fail-closed И3 сохраняются.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/270-gitw-teg-130-sibling-dir.md — 993 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/gitw_teg_sibling_dir_270/ — 054 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/gitw_teg_sibling_dir_270/ — 055 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/gitw_teg_sibling_dir_270/ — 105 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ implementer: scripts/gitw_teg_130.sh — 130 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 261 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 262 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 263 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 264 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 265 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 266 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 267 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 268 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 261 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 262 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 263 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 264 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 265 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 266 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 267 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 268 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 261 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 262 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 263 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 264 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 265 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 266 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 267 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 268 только предмет 270; остальные обязательства сохранены
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только предмет 270; остальные обязательства сохранены
<!-- END FROZEN CENSUS -->

## Незаполненные требования:
нет
