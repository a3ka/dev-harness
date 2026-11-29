# Контракт 233 — замок узнаёт закоммиченные вердикты реализации

КЛАСС ЗАДАЧИ: кодовый — контракт и красная батарея; production меняет implementer после freeze.
КЛАСС РИСКА: рисковый — безопасность/авторизация судейского потока: ложный обрыв исключает состоявшийся суд из D11 и открывает лишний повтор; adversary → reviewer.
ПРОДУКТ: станция
АРХИТЕКТУРА: н/п — ремонт станционной двери, продуктовая модель 188 не объявлена.
КОНТЕКСТ: R-0237, слово владельца 29.11 ~12:23 UTC через консультанта m2906 («1, 2, 3, 4, 5, 6, 7 — да»); затравка 233 и задание SUBJECT=233. Закрывается Н-469; sourceCanon не объявлен.
КОНТЕКСТ: обещание — оба имени вердикта при одинаковом доказательстве коммита дают одинаковую причину RELEASE. Наблюдение — полный rc/stdout/stderr настоящего --osvobodit, append-only RELEASE и снятие занятия. Это поведенческое доказательство, не поиск строки в production. Frozen 140/154/167/199/208/211/229 сохраняют прочие обязательства.
СДАЧА: fixtures/workshop_project/zamok_impl_names_233/SDACHA.md

## Существующее

База копии — 369ab0e1e84f14a6b510d7aadbde468b66900756. Поставленная дверь scripts/zamok_predmeta.sh имеет sha256 106f0c1b38ac4ee0633a9f5180ede842fdece2f957df17104b8188b3189231c5. verdict_sessii (:1826–1846 базы) уже проверяет автора Git-коммита, каталог роли (reviewer → review, critic-sol → critic), первую строку accept|FAIL, самостоятельную OBJECT-строку и буквальные поля роль/сессия в СУД. Единственное предметное изменение — case имени (:1833). --osvobodit сначала проверяет живость, затем синхронизирует судейские refs и пишет причину (:1888–1916); повторный механизм не создаётся.

Семья obryv_167 уже проверяет отсутствие/подлинность коммита и недоступный origin; её Mir берётся из fixtures/workshop_project/odin_agent_140/probe.py. Семьи zamok_object_predok_208 и d52_bootstrap_sudej_211 покрывают D9/D11 и риск; judges_policy_229 — политика судей. Новая семья переиспользует Mir, но судит только классификацию освобождения. Чужие батареи, модели и ожидания не переписываются.

Сверка frozen выполнена context.py через живые git show frozen/contracts/<NNN>/<vmax>^{commit}:contracts/…; происхождения, sha256, исходные ЗОНА и выдержки обязательств — context.json; канонический precision-гейт отдельно сверяет зоны. Для двери прочитаны 140/6, 154/2, 167/2, 199/1, 208/1, 211/1, 229/1. 167 требует доказательства коммита, а не наличия файла; 208 сохраняет санкционированный повтор и подсчёт кругов; 211 не меняет RELEASE. 229/1 вводит отдельный исход БЛОК-СРЕДЫ и политику повторов, но на данной базе его реализация ещё не в scripts/zamok_predmeta.sh. 233 не отменяет и не переопределяет этот исход: при интеграции поверх 229 сохраняются его дополнительные исходы; тест UNKNOWN не является тестом БЛОК-СРЕДЫ. Переносить pinned reference целиком поверх более нового production запрещено смыслом предмета: он лишь свидетельство достижимости узкой дельты.

Поиск готового исправления: contracts/233-… — только bootstrap; registry/plan.tsv и scripts/fixtures не дают второго механизма 233; git log --all -- contracts/233-… показывает затравку d151f8040. Локальный wip/233/architect-n1 указывает на базу, иных носителей реализации 233 в предоставленных refs нет. Сетевого origin у копии нет; живой список открытых PR недоступен, утверждения об отсутствии внешних PR не делаются. Образец 231 в этой базе ещё затравка, поэтому форма берётся из полного 228 и семей замка, а не из ожидаемого состояния 231.

Обязательная проверка осечек ДО клеток: git log --all --format=… -G 'Adversary148C2|Reviewer149|Reviewer225d' -- verdicts/ не дал совпадений; grep этих сессий по main verdicts/HANDOFF также пуст. git show cb4d6a27 — rc 128, объекта нет. Поэтому живые тексты трёх продуктовых вердиктов в данной копии недоступны и утверждение «glob — единственная причина КАЖДОЙ осечки» НЕ доказано. Из кода названы остальные необходимые причины непризнания: commit не достижим по синхронизированным refs, %an не равен роли, иной каталог/номер, первая строка не accept|FAIL, нет точной OBJECT-строки, нет СУД с буквальными ролью/сессией; при недоступном origin сама дверь даёт rc 2 до классификации. Это не диагностированные дефекты тех трёх вердиктов. Отдельные параметризованные миры 148/149/225 — контроль инвариантности, НЕ подмена живого разбора синтетическим доказательством.

## Предмет и инварианты

И1. Один результат: в verdict_sessii распознаются оба Bash-шаблона verdicts/<каталог роли>/contracts-<NNN>-v[0-9]*.md и verdicts/<каталог роли>/contracts-<NNN>-impl-v[0-9]*.md. Добавляется второй альтернативный шаблон к существующему, без переименования старых вердиктов и без ужесточения прежнего glob. Входы положительного канона используют целые версии; весь прежний язык первого шаблона сохраняется.

И2. Расширение имени не расширяет доказательство: коммит автора-роли, достижимый по refs, blob соответствующего пути, первая строка accept или FAIL, точная самостоятельная OBJECT=<sha>, СУД с буквальными полями роль=<роль> и сессия=<holder> требуются как прежде. Изменение любого отдельного условия, неизвестное имя, чужой номер/каталог, незакоммиченный либо только staged файл не являются вердиктом этой сессии. Грязная правка поверх чужого OBJECT в коммите не подменяет blob.

И3. После завершения судьи --osvobodit при доказанном accept/FAIL пишет verdikt_zakommiten для обеих форм имени; при отсутствии такого доказательства — obryv_bez_verdikta. Rc 0, stdout — одна прежняя строка OSVOBOZHDEN с той же причиной, stderr пуст; к ledger добавляется один RELEASE с полным прежним адресом, предыдущие байты сохраняются, занятие и мьютекс сняты. Yield и нормальный session_exit эквивалентны для этой классификации.

И4. Недоступные судейские refs не доказывают обрыв: прежний NOT_IMPLEMENTED rc 2 без RELEASE/снятия занятия; живой holder — прежний ZAMOK_ZHIV rc 1, также без изменения учёта/занятия. Опубликованный только на origin коммит после синхронизации признаётся наравне с локальным.

И5. Прочее поведение двери не меняется: мьютексы, TTL, START, D11-счёт и санкции повторов, D9/208, D52/D64, профиль/паузы, изоляция 199, политика 229. Новые настройки, общий парсер вердиктов и пересмотр иных форм имён вне предмета.

## Батарея и демаркация

W = bash fixtures/workshop_project/zamok_impl_names_233/red_zamok_impl_names_233.sh.

Шов задан заданием: настоящий CLI --osvobodit. Mir/START и журналы из существующей семьи 140 задают начальное состояние; Git, init, commit, refs, bare-origin и fetch настоящие. Все Git-миры имеют собственный .git в удаляемом scratch внутри семьи. Нет GIT_DIR/GIT_WORK_TREE на основном репозитории, реального сетевого обмена и изменений production. Reference строится в scratch из pinned Git-блоба базы плюс одна замена шаблона; хеш и кратность якоря проверяются до запуска. Ожидания, перечень клеток и адресных связей находятся в памяти родителя до вызова субъекта; disk мира после вызова — только actual, не оракул.

Конформный вход — прежние START/holder/журнал/CLI по 140 и читаемый Git; версия, номер, holder, SHA и исход могут меняться в пределах прежних алфавитов. Отрицательные предъявления меняют одно условие аутентичности. Валидный контрпример = расхождение на конформном состоянии при инвариантности к значениям; распознавание конкретного номера или имени фикстуры не считается реализацией. Битый инструмент, якорь, синтаксис, таймаут — rc 2, не пойманная мутация. Включён контроль реально отсутствующего локально коммита на origin, не только remote-ref на уже имеющийся объект.

Н-39 дословно: стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды. Реестр адресных предъявлений — mutations() в probe.py; --catalog печатает каждую связь, --stabs запускает каждую отдельно после честного контроля. Количества — вывод батареи/сдаточный лист, не второй нормативный перечень в контракте.

## Приёмочный критерий

- Дано дверь базы до реализации; когда W --repo .; тогда rc 1, именованные красные клетки положительных impl-вердиктов. После реализации та же команда — rc 0, KRASNYE=0; контрольные legacy и отрицательные клетки остаются зелёными. Отсутствующий субъект даёт rc 1 SUBJECT_ABSENT.
- Дано pinned reference; когда W --model; тогда rc 0, KRASNYE=0: обе формы имени × роли critic/critic-sol/adversary/reviewer × accept/FAIL × одно- и многозначная версия; парные отрицательные аутентичности, staged/untracked/отсутствие/грязная подмена, удалённый коммит, normal_exit, живой holder и недоступный origin дают свои коды/эффекты И2–И4.
- Дано честный контроль и адресные обманные двери; когда W --stabs; тогда rc 0, ZHIVYH=0 и отдельная строка LINK на каждое предъявление; неразличимая связь — rc 1 STAB_ZHIV, ошибка среды — rc 2. Когда W --catalog; тогда rc 0 с непустым множеством CELL/LINK и существующими концами каждой связи.
- Правило стандартной проверки синтаксиса; W --sintaksis — rc 0: ast.parse Python, bash -n reference и pinned shellcheck/bash -n оболочки через scripts/validate_std.sh. Синтаксически негодная мутация не засчитывается за предметную красноту.
- Правило формы; bash scripts/check_sdacha.sh . contracts/233-zamok-verdikt-impl-v.md --run и bash scripts/pre_critic.sh --repo . contracts/233-zamok-verdikt-impl-v.md — каждый rc 0 до критика. context.py — rc 0 с непустыми frozen-источниками; context.json — сохранённое происхождение начальной сверки, не переписываемая истина субъекта.
- Правило регресса после реализации (оркестратор/судьи): bash fixtures/workshop_project/obryv_167/red_obryv_167.sh --repo; bash fixtures/workshop_project/zamok_object_predok_208/red_zamok_object_predok_208.sh --repo .; bash fixtures/workshop_project/d52_bootstrap_sudej_211/red_d52_bootstrap_sudej_211.sh --repo .; bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta — каждый rc 0. Семья odin_agent_140 проверяется штатным шагом CI; чужие ожидания не ослабляются ради 233.
- Правило доставки: orchestrator добавляет только свой шаг/замер, gen_ci_steps.sh --write и --check — rc 0. Шаг check:zamok-impl-names-233-family-selftest выполняет W --repo ., W --model, W --stabs и W --catalog (последовательно с &&); до реализации допускается только --model/--stabs/--catalog. До done bash scripts/check_provodka.sh . contracts/233-zamok-verdikt-impl-v.md — rc 0 после подключения; до него проверяется --grammar, отсутствие CI-строки не выдаётся за done.

## Модель угроз

ЗАЩИЩАЕТ:
- От ложного обрыва состоявшегося accept/FAIL только из-за impl-имени: настоящий CLI наблюдает причину в обеих трубах и ledger.
- От признания чужого/незакоммиченного/неподлинного вердикта вследствие расширения имени: независимые отрицательные аутентичности с честными парными формами.
- От признания недоступного origin доказательством отсутствия коммита и от освобождения живого судьи: сохранены прежние отказы и отсутствие побочных эффектов.

НЕ ЗАЩИЩАЕТ:
- От подделки Git-author/refs или памяти проверяющего при общем uid и компрометации Git/PATH: прежний доверенный периметр; ловцы — изоляция, origin/CI, независимые adversary/reviewer.
- От иных уже существующих дефектов поиска (например, история merge-коммитов), содержательной оценки суда, иных имён проектов и политики БЛОК-СРЕДЫ: это не изменение 233; ловцы — существующие 167/208/229 и reviewer, новый отказ требует отдельного предмета.
- От недоступности исходных трёх продуктовых вердиктов в данной копии: полная историческая атрибуция остаётся недоказанной, ловец — сверка оркестратора с продуктовой историей; синтетические миры не объявляются живыми осечками.

## Зоны и порядок

ЗОНА architect: contracts/233-zamok-verdikt-impl-v.md fixtures/workshop_project/zamok_impl_names_233/
ЗОНА implementer: scripts/zamok_predmeta.sh
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml

ПЕРЕСЕЧЕНИЕ architect: contracts/233-zamok-verdikt-impl-v.md — 993 только новый контракт станции
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/zamok_impl_names_233/ — 054 только новая семья 233
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/zamok_impl_names_233/ — 055 только новая семья 233
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 140 только альтернативный шаблон в verdict_sessii; мьютексы, TTL, START и прочие режимы неизменны
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 154 только распознавание имени; счёт START и санкции не переписываются
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 167 оба имени используют прежнее доказательство коммита; причины и порядок освобождения прежние
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 199 только имя вердикта; isolated и привязка сдачи прежние
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 208 только имя вердикта; D9, санкционирование и krugov_suda прежние
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 211 только имя вердикта; bootstrap и источник риска прежние
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 229 только оба шаблона для прежних accept/FAIL; БЛОК-СРЕДЫ и политика 229 не отменяются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только производный шаг семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только строка семьи 233
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только собственный замер 233

Порядок: architect сдаёт контракт/reference/красные → pre_critic → critic → freeze → implementer делает узкую правку в текущей двери → orchestrator подключает CI/замер → adversary → reviewer → done. Тот же production-файл не редактируется одновременно с 229/234; оркестратор сериализует истинное пересечение, не откатывая уже принятые изменения. Зоны судей дают только собственные вердикты, не право чинить production.

ПРЕДПОСЫЛКИ:
- setting bash, git, jq, Python 3 и локальный file:// bare-origin для автономных Git-миров; внешняя сеть/новые secrets/variables/environments не нужны.
- setting pinned shellcheck v0.11.0 через VALIDATE_STD_SHELLCHECK и Python через VALIDATE_STD_PYTHON для validate_std; действующие пины ops/server/validators.tsv.
- setting orchestrator подключает только свою строку CI/замер и производный workflow; до done выполняет полный гейт проводки.

ПРОВОДКА-ЭНФОРСМЕНТ: поведенческая норма 167 уже требует учитывать закоммиченный вердикт; 233 чинит её исполнение для второго имени, новой нормы ролей нет.
ПРОВОДКА:
- guard=fixtures/workshop_project/zamok_impl_names_233/red_zamok_impl_names_233.sh

## Незаполненные требования:
нет
