# Контракт 264 — FAST done: sync main после accept

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красный канон; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — приёмка вердикта и merge судьи, безопасность процесса.
АРХИТЕКТУРА: н/п — станционная Git-дверь, не продуктовая операция.
СДАЧА: fixtures/workshop_project/fast_done_sync_264/SDACHA.md
КОНТЕКСТ: R-1204, Unaided 151, сообщение консультанта m5576: PR #35 уже слит, reviewer-носитель на H есть, но чистый sync main после accept отвергается. Цена — FAST done недостижим без новой двери; время не измерено.
ЗАВИСИТ: production 264 начинается только ПОСЛЕ done 259/2; общая зона scripts/lib_fast_track.py сейчас занята реализацией 259 v2. Architect не меняет production и старые семьи.

## Существующее

- frozen/contracts/258/2: scripts/lib_fast_track.py — общий FAST scope/PR/CI/test/review; scripts/done_contract.sh вызывает его до неизменного полного пути. B=base.sha подтверждается одинаково list/detail authoritative merged PR, H=HEAD=head.sha, H≤M=origin/main; тег аннотированный, ровно на H.
- frozen/contracts/259/2 И4 допускает ТОЛЬКО конечные verdicts/.review дельты O..H, H..O и O..S. Импорт продуктового файла main нарушает И4: scripts/lib_fast_track.py:1015–1018 на исходном HEAD 781fd8febc772e3565e47684d73870bf66bf0560 даёт FAST_TRACK_REVIEW tail. Ветка уже проверила O≤H; чистый merge main там не распознаётся. Post-merge источник И2/И5 покрыт 259 v2, sync-main НЕ покрыт; это отдельный 264, не v+1 259.
- Семьи fast_track_258 и fast_done_reviewer_259 уже несут настоящие одноразовые Git-миры, transport GitHub, обе публичные CLI, config/done_forms.json selector, model/stabs и наблюдатель rc/stdout/stderr/refs/файлов. 264 переиспользует их без изменения. Старый verdict-only путь сохраняется буквально; отрицательный review-сигнал, выбор позднего FAIL, источник/identity и материальность accept не заменяются merge-доказательством.
- Census 235/context.py — существующий разбор frozen-ЗОНА и пересечений. context.py этой семьи переиспользует его функцию census с зонами 264; context.json фиксирует исторические commit/path/sha256 и исходные строки. Первичное чтение каждого frozen текста — настоящий git show tag^{commit}:path. Истинные аннотированные теги 235 проверяются в отдельном SSH-клоне; облегчённые теги доставленной копии не выдаются за подлинные tag-object.

Обещание: при прежних scope/PR/CI/test/accept-фактах чистая синхронизация main после O не требует повторного accept. Наблюдение — обе публичные CLI, rc0/v1 и ровно один аннотированный done-тег на неизменном H; отказ оставляет refs/index/config/worktree и продуктовую object DB неизменными. Затронут frozen 259/2 И4, только прямая O..H нога; И2/И3/И5–И10 и post-merge H..O/O..S остаются прежними.

## Frontier и решение

1. Буквально сравнить git diff M..O и M..H. Дёшево, но честный main-only файл присутствует только в первом diff; после sync они НЕ равны. Отвергнуто: повторяет ложный отказ Unaided 151. Не защищает корректный перенос main, ловец честный sync-main.
2. Разрешить любой двухродительский merge, Q≤M, или объединение изменений двух родителей. Дёшево, но после ленда H≤M любой чужой Q уже предок M; diff по одному родителю также не отделяет злое разрешение/удаление от честного импорта. Отвергнуто: evil merge и foreign-parent проходят; ловцы адресные негативы.
3. ВЫБРАНО: first-parent цепочка от H к O, для линейных шагов прежние учётные пути; для каждого sync C=(P,Q) Q≤B≤M и чистый canonical merge P,Q, полное дерево C равно результату Git. Цена — traversal и replay каждого merge во временной собственной .git; без текстового diff-парсера, без запуска кода продукта. Не защищает истинность canonical Git/GitHub или семантический конфликт без Git-конфликта; ловцы доверенная среда и продуктовый CI/reviewer. Q≤B использует уже подтверждённый main base.sha, не самоподписанную достижимость через H в позднем M. Это строгое доказательство происхождения main без нового API/registry.

«Побайтно та же продуктовая дельта после учёта merge» означает результат переноса от O к B, а НЕ равенство сырых diff M..O/M..H. В выбранной двери каждый merge равен canonical результату по обоим родителям: сохраняются reviewed-изменения и main-изменения, включая непересекающиеся hunks одного файла, бинарные bytes, удаления, режимы и пути. Даже значение, существовавшее у одного родителя, нельзя вернуть вместо canonical результата. Конфликтные ручные разрешения НЕ принимаются.

## Инварианты

И1. Все прежние frozen 258/2 и 259/2 факты обязательны кроме адресно заменяемого tail И4. Для валидного выбранного accept на H при O≤H любой merge после O обязан пройти И2–И3, даже если его конечная дельта выглядит verdict-only: потеря всех main-only изменений не должна скрыть evil merge. Линейный прежний verdict-only tail сохраняет frozen 259/2 семантику. Пост-merge fallback 259/2 не расширяется. Карточка/PR/CI/test/negative reviews/независимость судьи и целевой H неизменны; полный done_contract.sh побайтно не меняется.

И2. O лежит на first-parent цепочке H. Каждый одно-родительский шаг после O меняет только пути, разрешённые frozen 259/2 И4/И5: workflowPaths.verdicts/** либо regular root .review/<YYYY-MM-DD-NN…>.md (та же грамматика). Нет новых исключений для «учётных» каталогов. Каждый merge ровно двухродительский, P — предыдущий first-parent, Q — предок либо сам B, независимо подтверждённый base.sha main authoritative PR. Наличие Q в позднем M через H НЕ доказательство. Цепочка может нести несколько таких sync; неизвестный O/ошибка Git — rc2 NOT_DETERMINED; определённый nonancestor/foreign/reversed/octopus/кодовый линейный шаг — rc1 FAST_TRACK_REVIEW.

И3. Каждый merge проверяется настоящим Git canonical merge P,Q (git merge-tree --write-tree с обычными безопасными Git defaults, без внешнего merge-driver/выполнения кода продукта). Только rc0 и полное равенство результирующего дерева, включая mode/type/blob/path, разрешают шаг. Конфликт rc1 — rc1 FAST_TRACK_REVIEW; недоступный инструмент/нечитаемый объект/другой сбой — rc2 NOT_DETERMINED. Replay только в одноразовой собственной .git/object DB, исходные объекты доступны read-only; продуктовые refs, objects, index/config/worktree не изменяются. Внешние drivers/config не наследуются. Автор sync не reviewer; identity выбранного файла и запрет продуктового кода reviewer остаются frozen 259/2 И5. Проверяется каждый шаг, не только общий diff с конечным полным откатом.

И4. Определённое нарушение новой ноги — rc1 FAST_TRACK_REVIEW (допустим прежний suffix tail/object/identity), отсутствие факта — rc2 NOT_DETERMINED: git. До всех фактов нет done-тега и побочных записей в продукт. Наружный вывод — прежний whitelist 259, сырой merge-tree/stderr не выходит наружу. После всех фактов — ровно один аннотированный тег done/contracts/NNN/1 на H, rc0 v1. Никакой новый доверенный runner, статус суда, GitHub APPROVED или legacy fast-допуск этим не вводится.

Конформность: настоящий Git DAG и documented карточка/профиль/accept/API 258/259, в том числе определённо невалидный кандидат; значения SHA/имён не оракул. Валидный контрпример = расхождение на таком входе, инвариантное к переименованиям при сохранении отношений и грамматик. Сбой раннера/пустая выборка — rc2 NOT_IMPLEMENTED, не поимка стаба.

## Приёмочный критерий

B264 = bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh. Команды исполняются из корня; новый TMPDIR под pwd/tmp на каждый прогон, PYTHONDONTWRITEBYTECODE=1. Числа и привязки — --catalog/catalog.py, не frozen-перечень примеров.

- Дано честный канон на обоих публичных швах; когда B264 --model; тогда rc0 FAILURES 0. Дано удалённые обязательства и честные соседи; когда B264 --stabs; тогда rc0 ZHIVYH 0, каждый CONTROL/NAMED_RED/HONEST_NEIGHBOR True. Нулевая выборка не зелена.
- Дано исходный production; когда B264 --repo .; тогда rc1, новое красное множество ровно BEFORE_RED в catalog.py. Когда B264 --repo . --before-implementation; тогда rc0 только при полном совпадении множеств. Дано реализация после done 259/2; когда B264 --repo .; тогда rc0, все клетки зелены. Before — историческое свидетельство, не CI done.
- Дано честные sync текущего/предкового main, повторный sync, непересекающиеся hunks одного файла, binary/delete/mode/space и учётный хвост; когда обе CLI; тогда rc0/v1 и единственный аннотированный тег на H. Дано evil merge, потеря reviewed/main изменения, foreign second parent, неправильный порядок/число родителей, конфликтное разрешение, чужой O, линейный продуктовый код до/после sync, reviewer merge/самоавтор/поздний FAIL; когда те же CLI; тогда rc1 FAST_TRACK_REVIEW без тега/записей. Неизвестный O — отдельный rc2 без тега. Старый verdict-only tail остаётся rc0.
- Правило: B264 --catalog; B264 --sintaksis; python3 -B fixtures/workshop_project/fast_done_sync_264/context.py; bash scripts/check_spec_ready.sh . contracts/264-fast-done-sync-main-posle-accept.md; bash scripts/check_provodka.sh --grammar . contracts/264-fast-done-sync-main-posle-accept.md; bash scripts/check_threat_model.sh . contracts/264-fast-done-sync-main-posle-accept.md — каждый rc0.
- Правило сдачи: bash scripts/check_sdacha.sh . contracts/264-fast-done-sync-main-posle-accept.md --run — rc0, реальные rc/выходы в evidence.json. pre_critic выполняет orchestrator. До реализации --repo . красен честно; к done все команды CI и full check_provodka обязаны стать rc0.
- Правило сохранения: bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --repo . и bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --repo . — rc0 после реализации, исторические каталоги/полный путь не переписываются; прямой продуктовый линейный хвост всё ещё отказан. Проверяет implementer/orchestrator после done 259/2, до того не выдать старую красноту v2 за регресс 264.
- Дано CI-проводка; когда step check:fast-done-sync-264-family-selftest запускает B264 --repo ., --model, --stabs, --catalog, --sintaksis и context.py; тогда каждый rc0; gen_ci_steps.sh --check rc0. Orchestrator вносит свою строку step/замер, генерирует CI; до реализации --repo . карантинится, до done карантин снимается.

## Модель угроз

ЗАЩИЩАЕТ:
- От незасчитанного чистого sync main после accept и ложного допуска evil merge: first-parent цепочка, main base.sha и canonical full-tree equality, наблюдение обеих CLI.
- От подмены merge-parent происхождением через поздний main, потери отрицательного вердикта или снятия независимости: отдельный Q≤B и неизменные проверки 259, парные негативы/честные соседи.
- От превращения конфликта/нечитаемости в accept и скрытых Git-записей: rc1/rc2, собственная replay .git, whitelist и сохранение состояния до тега.

НЕ ЗАЩИЩАЕТ:
- От скомпрометированного Git/GitHub/PATH/same-uid и подделки Git author: прежняя доверенная среда, check_sud_model/materialization; ловец reviewer/владелец и CI станции.
- От семантической несовместимости чисто сливаемых изменений и бессодержательного теста/accept: продуктовый integration/e2e и предмет-сверка reviewer на H.
- От необходимости ручного разрешения конфликтов или допуска Q, не доказанного через B: закрытый отказ; повторный accept на новом H/обычный маршрут — ловец orchestrator, не ослабление проверки.
- От промежуточного отката на старой verdict-only ноге: сохранён frozen 259/2 И4; ловец аудит reviewer. Новая sync-нога линейные кодовые шаги не допускает даже при полном откате.

## Зоны и исполнение

ЗОНА architect: contracts/264-fast-done-sync-main-posle-accept.md fixtures/workshop_project/fast_done_sync_264/
ЗОНА implementer: scripts/lib_fast_track.py
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → freeze → done 259/2 → implementer → adversary → reviewer → main/done → consultant harness-stable. Одна вертикальная новая дверь; source 258/259, product repositories и журнал main не меняются. Пересечения ниже сгенерированы существующим census из живых frozen-текстов; scripts/lib_fast_track.py меняет только новую альтернативу И4 259/2, CI — только шаг 264, старые обязательства сохраняются.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/264-fast-done-sync-main-posle-accept.md — 993 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_sync_264/ — 054 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_sync_264/ — 055 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_sync_264/ — 105 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 258 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 259 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 261 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 261 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 261 только 264; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только 264; остальное неизменно
<!-- END FROZEN CENSUS -->

## Проводка

ПРОВОДКА:
- guard=scripts/lib_fast_track.py

ПРОВОДКА-ЭНФОРСМЕНТ: чистое расширение существующей механической двери, поведенческая норма ролей 258/259 не меняется. Неизменная scripts/done_contract.sh вызывает guard; orchestrator подключает B264 своим шагом check:fast-done-sync-264-family-selftest. Полный check_provodka на done требует реальную CI-проводку.

## Предпосылки

ПРЕДПОСЫЛКИ:
- setting CI: прежние Git с merge-tree --write-tree, bash/python3/jq/curl/PyYAML/jsonschema/pinned shellcheck и GitHub read PR/CI. Новый секрет/identity не требуется.
- setting Production 264 только после done 259/2; B authoritative PR main base.sha должен доказывать второй родитель sync. Неподтверждённое — отказ, не догадка по позднему M.

## Незаполненные требования:
нет
