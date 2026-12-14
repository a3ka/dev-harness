# Контракт 255 — числовая метка противоречит имени: адресный допуск

КЛАСС ЗАДАЧИ: смешанный-кодовый.
КЛАСС РИСКА: рисковый — ослабление финального гейта приёмки: расширенная или подменённая запись даёт ложный done; adversary обязателен.
ПРОДУКТ: станция
АРХИТЕКТУРА: н/п — станционная дверь, продуктовая модель не объявлена.
КОНТЕКСТ: m4812, письмо /tmp/dev-harness-verify/consultant/inbox-back-1345-done263-call-blobs.txt прочитано полностью. Complior-back 263 на c14b1d4c: четыре adversary impl-3…6 несут вызов=1 с пояснением «по учёту задания»; done отказывает VERDICT_ROUND_CONFLICT. Пользовательский факт не перепроверяется. BASE=230fe1d33ca97be500be5edb95d88c6297a0cbe6; HANDOFF старее дерева. Н-запись по этой боли ещё не заведена.
СДАЧА: fixtures/workshop_project/done_chislovaja_metka_255/SDACHA.md

## Существующее

- Frozen 247/3, registry/karta-exceptions.json и .schema.json, scripts/karta_registry.py уже дают полный blob→call, JSON Schema, отказ дублей и mapless-записи. scripts/done_contract.sh _load_registry читает реестр и схему из одного commit origin/main установки; _select_round_verdict пока применяет его лишь к нечисловому токену. Переиспользуются загрузчик, реестр, проверка и публичный CLI, не второй механизм.
- Frozen 247/3 §Граница/И1, 224/4 И4 и 231/3 И4 уже согласованы по слову владельца R-0934: числовой конфликт допускается только по И1–И4 255 (полный blob, kind=numeric-conflict, буквальные carrier/role, call=номеру explicit/legacy имени). 255 реализует эту норму в done-двери, а не меняет frozen; совпадающие числа, нечисловое исключение 247 и 181/1 Д1 неизменны.
- config/done_forms.json (231) уже определяет формы explicit/legacy и номер имени. Формы, порядок, Gregorian дата, повторы полей, первая строка, F/CID/OBJECT/same-OBJECT остаются прежними. karta_registry.py пропускает mapless-записи; новый вид не даёт карту.
- done_metki_247 содержит полный CLI-оракул (rc/раздельные трубы/annotated tag/HEAD), установщик и собственные Git-миры через 224/201; они переиспользуются. done_round_compat_231 и svezhest_verdikta_done_224 уже несут регрессы числового порядка и нечислового допуска, не заменяются новой семьёй.
- Красная база модели закреплена BASE=230fe1d33ca97be500be5edb95d88c6297a0cbe6 до реализации 255; действующие нормативные источники и пересечения отдельно закреплены в context.json. Чужие зоны не правятся.

## Frontier и решение

Безусловное применение blob→call отвергнуто: старая запись 247 молча изменит смысл числового вердикта. Второй TSV отвергнут: дублирует действующий реестр. Выбран opt-in kind=numeric-conflict в существующей записи; дополнительные carrier и role не дают переносить полномочие на другой путь/роль. Цена — три поля данных, оправданная риском ложного done; для записей без kind смысл 247/232 неизменен.

## Полномочие и переход

Форк forks/land-255-done-chislovaja-metka.md — воля-владельца, норма; ОТВЕЧЕНО: да, слово R-0934 в разделе «Ответ владельца». Свидетельство класса — verdicts/consultant/land-255-done-chislovaja-metka-klass-v1.md. Согласованные v+1 уже заморожены: frozen/contracts/247/3, frozen/contracts/224/4, frozen/contracts/231/3. Их адресное исключение реализуется только по И1–И4 255, остальное сохраняется. Architect не записывает разрешение и не меняет чужие контракты.

## Предмет и инварианты

Обещание: тот же CLI `bash scripts/done_contract.sh <контракт> <причина> [корень]` принимает исторический числовой конфликт только по адресной опубликованной записи. Наблюдение: rc, обе трубы, единственный annotated done на исходном HEAD либо отсутствие тега; исходные вердикты не переписываются.

И1. Токен по прежней грамматике N или N/M (включая SANKCIJA и свободное пояснение) при N=номеру имени идёт прежним путём без реестра. Только канонический числовой N≠номеру explicit/legacy имени может получить замену: kind=numeric-conflict, точный полный lowercase 40-hex blob исходных байтов HEAD, carrier буквально равен полному относительному пути выбранного носителя, role буквально равна роли селектора, call буквально равен номеру имени. Нет любого совпадения → rc1 `done: VERDICT_ROUND_CONFLICT: <роль>: <путь>`, без тега. Никаких шаблонов/диапазонов/префиксов/нормализации.

И2. Расширение канона registry/karta-exceptions.schema.json задаёт единственный новый kind numeric-conflict; при нём обязательны carrier и role, map запрещён. carrier — непустой относительный ASCII-путь из [A-Za-z0-9_./-], без сегментов . или ..; role — review|adversary. Эти поля запрещены без kind. Прежние обязательные blob/call/reason/author/date/owner_ref сохраняются. Новая запись не подменяет нечисловую метку. Схема семьи — единый канон дельты; production получает его побайтную копию. Сравнения untrusted строк литеральные; структурный JSON и исключение TAB/CR/LF из полей не дают данных-разделителей. Повторы JSON-ключей и blob запрещены целиком.

И3. Реестр и схема — из одного разрешённого commit опубликованного origin/main установки. Dirty/index/HEAD установки, HEAD/дерево проверяемого и env не источники исключений. Нет ref, битый/неполный/дублированный реестр, лишнее поле, неизвестный kind, нет owner_ref → прежний CONFLICT. Старые map и mapless-записи, нечисловой режим 247 сохраняются. Совпадающий числовой токен не зависит от исправности реестра.

И4. Подмена меняет только call конфликтного токена. Повтор поля (даже равного), неверная грамматика/длина, denominator, поколение/дата, plain/numbered без номера вызова, дубли кругов, свежий FAIL, F/CID/OBJECT/same-OBJECT и отсутствие тега при отказе сохраняются. Запись не разрешает сверхкаповые вызовы сама по себе и не переписывает решение или OBJECT.

И5. Реализация одним срезом добавляет четыре mapless numeric-conflict записи Complior-back 263 с carrier=.harness/verdicts/adversary/contracts-263-impl-K.md, role=adversary и парами blob→call:
- b1708313e8f3ff35baa22ef36344b558444c4797 → 3
- 7879c3718e6a8f63394b57f77a1da4481fed0572 → 4
- 3fbea5486c7c23b77bdc453c372fbfd7195977ee → 5
- f1d8f8fb96e2be6cfea8a96a9bdc51ef119a12e8 → 6

owner_ref четырёх записей — R-0934, фактически выданное решение на этот переход в разделе «Ответ владельца» форка forks/land-255-done-chislovaja-metka.md; R-0922 санкционирует шестой вызов, но не изменение двери. Историческая точность данных проверяется review миграции и реальным done 263 после публикации, не синтетической батареей.

## Приёмочный критерий

B = `bash fixtures/workshop_project/done_chislovaja_metka_255/red_done_chislovaja_metka_255.sh`. Постоянная батарея создаёт свои Git-миры с отдельной .git и управляемым origin; ожидания rc/диагноза/HEAD/тега и blob снимаются в память до субъекта. Конформный контрпример: валидный Git-мир/прежний формат СУД/новая схема и инвариантность к значениям SHA/пути/предмета. Сломанная среда — rc2 NOT_IMPLEMENTED, не продуктовый дефект.

- Дано честная модель; когда B --model; тогда rc0 KRASNYH 0: адресные explicit/legacy обеих ролей приняты, запрещённые расширения отказывают своей причиной без тега.
- Дано адресные мутации; когда B --stabs; тогда rc0 ZHIVYH 0, полный честный контроль зелён. Каталог и связи — исполняемый источник build.py, не перечень frozen-клеток.
- Дано BASE без 255; когда B --repo .; тогда rc1, положительные числовые конфликты красны реальным CLI. После реализации та же команда → rc0 KRASNYH 0. Прежние нечисловые и совпадающие числа зелёные в обоих состояниях.
- Правило: B --catalog и B --sintaksis → каждый rc0; стандартные bash -n/shellcheck и JSON Schema, compile Python без pycache. Будущие собственные/чужие frozen-теги не меняют результат автономного мира.
- Правило: python3 -B fixtures/workshop_project/done_chislovaja_metka_255/context.py; bash scripts/check_spec_ready.sh . contracts/255-done-chislovaja-metka-protivorechit-imeni.md; bash scripts/check_provodka.sh --grammar . contracts/255-done-chislovaja-metka-protivorechit-imeni.md; bash scripts/check_threat_model.sh . contracts/255-done-chislovaja-metka-protivorechit-imeni.md; bash scripts/check_sdacha.sh . contracts/255-done-chislovaja-metka-protivorechit-imeni.md --run → каждый rc0. Полный --run исполняется до critic; pre_critic запускает orchestrator.
- После реализации: прежние B247 --repo ., B231 --repo ., B224 --repo . → rc0 без изменения их обязательств, кроме полномочного перехода выше. CI check:done-chislovaja-metka-255-family-selftest исполняет B --repo ., --stabs, --catalog, --sintaksis и context.py; каждый rc0. Живой done Complior-back 263 проверяет orchestrator после публикации реестра; до того end-to-end не заявляется.

## Модель угроз

ЗАЩИЩАЕТ:
- От неадресного разрешения конфликтов: полные blob/carrier/role/call/kind и прежний селектор; ошибка любого поля оставляет CONFLICT.
- От самовыдачи исключения субъектом и испорченного формата: опубликованный ref установки и полная стандартная схема до использования, отказ дублей.
- От потери прежних отказов/выбора старого accept: замена только токена, без обхода остальных проверок.

НЕ ЗАЩИЩАЕТ:
- От ложного исторического номера и несанкционированной публикации реестра; ловцы — owner-решение, review данных и реальный done 263.
- От компрометации Git/PATH/установки; ловцы — изоляция и независимые adversary/reviewer.
- От рассогласования HEAD форм 231 с origin/main реестра 247; ловец reviewer установки, единый ref политик вне предмета.
- От новых ошибок судейских заданий; ловец check-sud-call проекта, не расширение грамматики этой двери.

ПОТРЕБИТЕЛЬ scripts/check_spec_ready.sh: bash scripts/check_spec_ready.sh . contracts/255-done-chislovaja-metka-protivorechit-imeni.md
замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv

## Зоны и проводка

ЗОНА architect: contracts/255-done-chislovaja-metka-protivorechit-imeni.md fixtures/workshop_project/done_chislovaja_metka_255/
ЗОНА implementer: scripts/done_contract.sh registry/karta-exceptions.json registry/karta-exceptions.schema.json scripts/karta_registry.py
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml forks/land-255-done-chislovaja-metka.md
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/
<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/255-done-chislovaja-metka-protivorechit-imeni.md — 993 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/done_chislovaja_metka_255/ — 054 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/done_chislovaja_metka_255/ — 055 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/done_chislovaja_metka_255/ — 105 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: registry/karta-exceptions.json — 232 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: registry/karta-exceptions.json — 247 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: registry/karta-exceptions.schema.json — 232 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: registry/karta-exceptions.schema.json — 247 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 038 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 094 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 168 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 181 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 184 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 187 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 201 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 223 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 224 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 226 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 231 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 236 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 247 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 248 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 992 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 996 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/karta_registry.py — 232 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/karta_registry.py — 247 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ implementer: scripts/karta_registry.py — 249 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: forks/land-255-done-chislovaja-metka.md — 029 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только адресный режим 255; прочие обязательства сохраняются
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только адресный режим 255; прочие обязательства сохраняются
<!-- END FROZEN CENSUS -->

ПРЕДПОСЫЛКИ:
- setting CI: bash/git/jq/date/python3 с jsonschema и pinned shellcheck уже доступны; новых secrets/variables/environments/settings нет.
- setting Записи и схема опубликованы на origin/main установки одним review PR после полномочного решения владельца; до того исключения нет.

ПРОВОДКА:
- guard=fixtures/workshop_project/done_chislovaja_metka_255/red_done_chislovaja_metka_255.sh

ПРОВОДКА-ЭНФОРСМЕНТ: адресное расширение существующего done-гейта; новых поведенческих норм ролей нет. Собственный шаг и замер подключает orchestrator через gen_ci_steps.sh --write/--check.

## Порядок

Слово R-0934 и согласованные frozen 247/3, 224/4, 231/3 получены → architect → critic → freeze → implementer (механизм, схема, четыре записи одним срезом) → публикация origin/main/CI orchestrator → adversary → reviewer → done 263 проекта.

## Незаполненные требования:
- До freeze: строка плана и accept critic. До done: production, четыре опубликованные записи, CI, независимые суды и живой done 263. Эта пачка сдаёт конструкцию и красный канон, не объявляет эти этапы выполненными.

