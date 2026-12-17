# Контракт 259 — fast_done: committed reviewer accept вместо второго GitHub-логина

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красный канон; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — безопасность двери закрытия и независимость суда.
АРХИТЕКТУРА: н/п — станционная дверь, не продуктовая операция.
СДАЧА: fixtures/workshop_project/fast_done_reviewer_259/SDACHA.md
КОНТЕКСТ: слово владельца R-1060 п.1 (kontrol, передано консультантом 17.12.2026 03:53Z), после done 257. BASE=884dc49f00527c15e74b4eddf28ef9f6485a4ffa; HANDOFF старее дерева, done/contracts/257/1 уже существует. Замена только ревью-ноги fast_done; сам 259 проходит действующий рисковый маршрут.

## Существующее

- scripts/lib_fast_track.py fast_done фиксирует H, проверяет карточку, слитый PR canonicalRemote, scope(B,H), origin/main, реальный check_ci_gate.sh и тестовую ногу required_test R-1018. Блок reviews требует чужой APPROVED на H; именно он препятствует fast-done продуктовых задач без второго GitHub-логина. Остальные ноги переиспользуются без изменения.
- done_contract.sh:659–689 уже делегирует быстрый путь lib_fast_track.py done и сохраняет rc0/1/2. Обвязка не нуждается в изменении. Полный путь :690–729 выбирает reviewer по committed именам/номеру круга; грамматика имён — config/done_forms.json, не новый список имён. Дверь 6б связывает OBJECT с HEAD, коммит носителя с frozen; последняя часть неприменима fast: frozen и adversary у него отсутствуют. Переиспользуются тот же канал verdicts/review, config/done_forms.json, числовая координата круга, Git blob/log/ancestry, не второй механизм суда и не новый реестр.
- judge_gate.sh материализует решение первой строки только после check_sud_model.sh по привязанной трассе роли/сессии/OBJECT. Fast_done не пишет judge journal, не запускает суд заново и не требует отсутствующую локальную трассу продуктовой установки. Механический минимум независимости — существующая Git identity reviewer; происхождение модели продолжает контролировать прежняя дверь материализации. Строка СУД/модель-факт сама по себе трассу не доказывает.
- roles/orchestrator.md §Порядок судей и класс риска содержит пятишаговый маршрут R-1018; AGENTS.md §5 требует одного независимого reviewer того же PR/HEAD, а не второго GitHub-логина. Однако роли orchestrator/reviewer действительно содержат прямые фразы APPROVED. Их точная замена запрашивается ниже; роли этой пачкой не меняются.
- Поиск contracts/, registry/plan.tsv, scripts/, fixtures/ и локальных wip: готовой замены нет, 259 выдан id/CONTRACT/259. Открытые PR #1798 (083), #1786 (254), #1528 (168) не реализуют предмет. Исходная копия detached на BASE без заявленной заданием заглушки; это расхождение состояния, не новая база.
- Семья fixtures/workshop_project/fast_track_258/ предоставляет настоящий одноразовый Git, внешний curl-transport API, модель прочих ног, fence/CI/test/launch-клетки и исторический census 235. Это транспортный shim, не локальный HTTP-сокет: переиспользуется фактический механизм 258, второй транспорт не вводится. Требование живого GitHub/CI этим не доказывается.
- Старую ногу пинят probe.py (done-no-review, done-stale-review, done-self-review, done-dismissed, done-other-pr-review, done-duplicate-review, done-reviews-truncated; генерация API approvals и обязательный запрос reviews), model.py (approved/blocked), stabs.py (no-review, stale-review), test_requirement.py (сравнение целого старого role-канона). before_review.py/before_fences.py запускают исторические субъекты и наследуют мир probe, но сами старое одобрение не определяют: исторические слепки и их ожидаемые fence/pathspec-отказы не переписываются.
- Миграция 258 по R-1060 п.1: no-review/other-pr-review получают отсутствие своего committed reviewer; stale-review — устаревший OBJECT с кодовой дельтой; self-review — автор кода вместо reviewer; dismissed — файловый FAIL вместо исчезнувшего APPROVED. Дубликат API становится rc2 NOT_DETERMINED (неполное отрицательное свидетельство); truncated сохраняет rc2. Положительные done-миры получают отдельный reviewer-коммит, API H обновляется до субъекта. Сохраняются прежние scope/CI/test/fence/launch входы и полярности. Две адресные обманки остаются, но мутируют новую ногу. Нормативное сравнение меняет только две замещаемые APPROVED-фразы, остальной канон побайтно прежний. Каждый снятый положительный GitHub-факт заменён committed-фактом и различающим негативом; полный каталог/связи — код, не проза контракта.
- Применены Н-39, А-38/А-62 (связи мутаций только в коде), Н-71 (раздача только из frozen-зон), А-101/А-103 (конверсия требует миграции положительных миров старой семьи), А-56/А-64 (каждая клетка и фактический rc отдельно). Ожидания/снимки в памяти до субъекта; исторические refs закреплены, будущий frozen не оракул.

Обещание: fast_done закрывается по committed независимому reviewer accept, связанному с тем же влитым H; GitHub APPROVED недостаточен и не обязателен. Наблюдение — rc, whitelist исхода, Git-эффекты и аннотированный тег. Frozen-обязательства полного пути и все ноги 258 кроме указанной ревью-ноги сохраняются.

## Инварианты

И1. Этот контракт заменяет четвёртый факт И5 контракта 258 в части требования `pulls/N/reviews` APPROVED не от автора PR: вместо него требуется committed reviewer accept по И2–И5 ниже. Неизменны: однократно фиксируемый H=HEAD=head.sha слитого PR, единственность authoritative PR и его detail/B/canonical repo/main; B≤H и H на origin/main; scope(B,H); check_ci_gate и check-runs на H; required_test R-1018; форма/класс/committed карточка; аннотированный done/contracts/NNN/1 после всех фактов. Порядок перечисления «четвёртый факт» в задании обозначает замещаемое APPROVED-условие, не тег. И10 258 не меняется.

И2. Источник — регулярный Git blob 100644/100755 на фиксированном H в workflowPaths.verdicts/review, предмет NNN из той же карточки. Другой NNN, critic/adversary не заменяют reviewer. Рабочий файл — regular, не symlink, байты равны committed blob; untracked/грязный/неправильный тип не открывает done. Имена/координаты круга читаются из committed config/done_forms.json установки: порядок числовой (поколение, вызов), не mtime, лексикографический порядок или ancestry. Поздний FAIL перекрывает ранний accept; дубликат координаты, конфликт имени и СУД-вызова, неоднозначность/неправильное имя → rc1 FAST_TRACK_REVIEW. Конвенция исторического полного селектора не расширяется и его файл не меняется.

И3. Первая физическая строка — ровно ASCII `accept`; LF и CRLF эквивалентны. BOM, внутренний/одинокий CR, пробелы, проза, accept на следующей строке, accept-with…/FAIL/ESCALATE не являются accept. Это точное событие judge_gate; permissive trim/case-fold исторического полного пути не расширяет быстрый допуск. Ровно одна самостоятельная строка `OBJECT=<40 lowercase hex>` обязательна; повтор/проза вместо поля → отказ. Единственная самостоятельная строка СУД несёт по одному непустому обязательному полю роль, фаза, вызов, модель-факт; роль строго `reviewer`, подмена роли именем каталога недопустима. Порядок полей, пояснения после номера вызова/модель-факта, прежние N, N/M и SANKCIJA N сохраняются; координаты имени — config/done_forms.json. Отсутствие/пустота/повтор обязательного поля или чужая роль → rc1 FAST_TRACK_REVIEW без тега; строка модель-факт не заменяет проверку происхождения И5.

И4. OBJECT=O разрешается в локальный commit и O≤H. Допускаются O=H и O<H, если `git diff --no-renames --ignore-submodules=none --name-only -z O H` содержит ТОЛЬКО потомков committed workflowPaths.verdicts (граница каталога `/`, не сходный префикс). Оба конца rename/delete участвуют; код/тест/карточка/любой иной путь → rc1 FAST_TRACK_REVIEW. Это проверка итоговой дельты; история скрытого изменения с полным откатом не обещана. Не-предок → rc1; отсутствующий/нечитаемый объект или ошибка Git → rc2 NOT_DETERMINED. Вердикт можно внести отдельным коммитом внутри того же PR до его окончательного H, не отдельным PR после merge: неизменное H=head.sha остаётся обязательным.

Честный committed вердикт с буквальным OBJECT=H потребовал бы SHA-фиксированной точки: H включает blob с самим H. Канон не подделывает это через replace/ENV/фальшивый Git. Живой положительный CLI-путь — O<H с коммитом вердикта-потомком; равенство остаётся математически допустимым граничным отношением, а не заявленным выполненным Git-примером.

И5. Коммит последнего изменения выбранного носителя на линии H имеет author name ровно `reviewer`, как существующая identity роли. Ни один коммит B..H, меняющий что-либо вне workflowPaths.verdicts/**, не имеет author name `reviewer` (включая код/тест/карточку и родителей merge). Сравнение литеральное, не regex/glob и не GitHub-login против Git author. Автор кода не может быть автором засчитываемого вердикта. Подлинность Git identity и содержание независимого размышления этим минимумом не доказаны; их ловят прежняя materialization/check_sud_model, reviewer предмет-сверкой и владелец.

И6. GitHub reviews остаются только отрицательным сигналом: последнее решающее состояние каждого login по уникальному целочисленному id; COMMENTED/PENDING не меняет решающее состояние, DISMISSED снимает прежнее. Актуальный CHANGES_REQUESTED → rc1 FAST_TRACK_REVIEW. Пустой список или транспортная недоступность endpoint (включая 5xx) не запрещают committed accept; APPROVED сам по себе ничего не открывает. Полученный невалидный JSON/тип/состояние/дубликат id, неполный результат (100 и более строк) → rc2 NOT_DETERMINED: reviews, а не разрешение. Другие API/CI-отказы остаются прежними.

И7. Публичные CLI неизменны: `bash scripts/done_contract.sh CARD REASON R` и `python3 scripts/lib_fast_track.py done --repo R --card CARD --reason REASON`. Определённый отказ ревью-ноги → rc1 с прежним именем FAST_TRACK_REVIEW (допустим символический суффикс причины); нечем прочитать факт → rc2 NOT_DETERMINED, никогда молчаливый accept. Защитная scope-нога может раньше отвергнуть новый symlink/gitlink своим прежним rc2 — её ослаблять ради более поздней причины нельзя. Наружу только whitelist исхода, без stderr Git/curl, токенов и абсолютных приватных путей. Репозиторий не пишется, кроме штатного тега после всех проверок (И8 258).

И8. scripts/done_contract.sh не меняется ни на байт: полный обычный/рисковый путь, дверь 6б, freeze/судьи не переустраиваются. Быстрый не требует frozen. Исторические fast/done 250–258 и их смысл не переопределяются; фикстуры 258 меняются только указанной конверсией ревью-ноги. Собственные Git-миры и закреплённый BASE не зависят от будущих own/foreign frozen-тегов. Конформный контрпример: документированная карточка/профиль/API и настоящая история B≤O≤H, инвариантные к смене имён/SHA при сохранении отношений; грамматические негативы судятся отдельно. Нулевая выборка/сбой инструмента не зелёная проверка.

## Приёмочный критерий

B = `bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh`. Перед каждой тяжёлой командой новый системный TMPDIR из mktemp, PYTHONDONTWRITEBYTECODE=1; shellcheck задан VALIDATE_STD_SHELLCHECK. Ожидания в cases.py/stabs.py, полный каталог и числа генерируются, не замораживаются перечнем примеров.

- Дано честный эталон; когда B --model; тогда rc0 FAILURES 0. Дано адресные мутации и честные соседи; когда B --stabs; тогда rc0 ZHIVYH 0, каждое NAMED_RED True HONEST_NEIGHBOR True CONTROL True.
- Дано BASE без production 259; когда B --repo .; тогда rc1 с точным множеством новых красных из cases.BEFORE_CELLS; сохранившиеся ноги зелены. Когда `python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --b4` (эквивалентно явному --b4 --before-implementation); тогда rc0 только при полном совпадении множеств. После реализации `verify.py --b4 --after-implementation` и B --repo . → rc0, все клетки зелены. Обычный verify.py без --b4/--before-implementation требует зелёный production; фаза не угадывается по его выводу.
- Дано свой слитый PR/H, зелёный CI/scope/test, committed независимый accept с verdict-only хвостом и reviews=[]; когда обе публичные CLI; тогда rc0 v1 и ровно один аннотированный done/contracts/NNN/1 на H. Дано APPROVED без своего committed accept, поздний FAIL/чужая роль/NNN, неподтверждённый OBJECT/кодовый хвост, грязный/untracked носитель или автор кода; когда те же CLI; тогда отказ без тега по И2–И7.
- Правило: B --catalog; B --sintaksis; B --installation; `python3 -B fixtures/workshop_project/fast_done_reviewer_259/context.py`; `bash fixtures/workshop_project/fast_done_reviewer_259/hygiene.sh`; `bash scripts/check_spec_ready.sh . contracts/259-fast-done-reviewer-verdikt.md`; `bash scripts/check_provodka.sh --grammar . contracts/259-fast-done-reviewer-verdikt.md` — каждый rc0.
- Правило сохранения: `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --model` и `--stabs` → rc0 с конвертированной ревью-ногой; B --repo . --case full-path-unchanged → rc0 (побайтный guard), обычный/рисковый не получают fast-допуска; остальные ноги прежних семей не переписываются.
- Правило бюджета листа: `python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --partitions` и `--partition-regression` → rc0; разбиение сохраняет полные множества клеток и адресных мутаций обеих семей без потери/дубля. `bash scripts/check_sdacha.sh . contracts/259-fast-done-reviewer-verdikt.md --run` → rc0 при станционных лимитах 300 с/команду и 900 с/лист без ENV-повышения.
- Дано CI-проводка orchestrator; когда step check:fast-done-reviewer-259-family-selftest запускает B --repo ., --model, --stabs, --catalog, --sintaksis, --installation и context.py; тогда каждый rc0, gen_ci_steps.sh --check rc0. До реализации --repo . карантинится, до done карантин снимается. Полный check_provodka/check_sdacha/pre_critic на закоммиченном кандидате выполняет orchestrator, после уставных замен и проводки.

## Модель угроз

ЗАЩИЩАЕТ:
- От done по одному GitHub APPROVED, старому/чужому/грязному accept или неотсмотренному итоговому коду: committed blob, числовой круг, OBJECT/ancestry/verdict-only diff и identity до тега.
- От потери отрицательного review-сигнала, fail-open при нечитаемом локальном факте и утечки stderr: закрытый исход rc1/rc2 и whitelist, отдельные негативы CLI.
- От обхода scope/CI/тестовой ноги/PR или изменения полного пути: прежние ноги и побайтный guard.

НЕ ЗАЩИЩАЕТ:
- От подделки Git author/PATH/Git/GitHub, скомпрометированного reviewer и same-uid TOCTOU: доверенная среда и прежняя check_sud_model/materialization; ловец владелец/архитектурный обзор.
- От бессодержательного accept, ошибочного protectedPaths или пустого теста: предмет-сверка reviewer и реальный продуктовый CI, не synthetic транспорт.
- От изменений с полным откатом между O и H при совпадающем конечном дереве: И4 судит итоговую дельту; аудит истории reviewer/владельцем.
- От криптографического построения committed самоссылочного OBJECT=H и отсутствия релиза harness-stable: первый не предъявляется фикстурным обманом; релиз проводит consultant.

## Зоны и исполнение

ЗОНА architect: contracts/259-fast-done-reviewer-verdikt.md fixtures/workshop_project/fast_done_reviewer_259/ fixtures/workshop_project/fast_track_258/probe.py fixtures/workshop_project/fast_track_258/model.py fixtures/workshop_project/fast_track_258/test_requirement.py fixtures/workshop_project/fast_track_258/reviewer_259.py fixtures/workshop_project/fast_track_258/source.json fixtures/workshop_project/fast_track_258/SDACHA.md
ЗОНА implementer: scripts/lib_fast_track.py
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА adversary: verdicts/adversary/
ЗОНА reviewer: verdicts/review/

Порядок: architect → critic → freeze → implementer → adversary → reviewer → main/done → consultant harness-stable. Продуктовые репозитории и уставные пути не редактируются; уставные запросы ниже проводит owner-канал. stabs.py 258 не меняется: его две связи остаются, меняется только реализация адресной мутации в новом эталоне. before_review.py/before_fences.py, norms.json и замороженный текст 258 не правятся.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/259-fast-done-reviewer-verdikt.md — 993 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_reviewer_259/ — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_reviewer_259/ — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_reviewer_259/ — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 140 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 141 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 142 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 145 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 146 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 147 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 148 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 149 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 153 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 154 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 157 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 158 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 159 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 163 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 166 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 167 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 168 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 169 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 170 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 171 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 172 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 173 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 174 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 175 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 177 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 178 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 181 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 182 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 184 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 185 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 186 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 187 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 188 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 189 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 190 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 191 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 192 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 193 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 195 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 196 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 197 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 198 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 199 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 200 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 201 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 203 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 204 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 205 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 206 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 207 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 208 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 209 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 210 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 211 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 212 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 217 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 218 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 219 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 221 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 222 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 223 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 224 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 226 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 227 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 228 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 229 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 231 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 232 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 233 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 234 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 235 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 236 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 238 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 239 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 241 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 242 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 243 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 244 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 245 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 246 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 247 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 248 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 249 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 250 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 251 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 252 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 254 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 255 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 256 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 257 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 994 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 995 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 997 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 998 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 140 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 141 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 142 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 143 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 145 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 146 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 147 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 148 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 149 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 153 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 154 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 157 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 158 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 159 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 163 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 166 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 167 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 168 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 169 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 170 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 171 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 172 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 173 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 174 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 175 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 177 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 178 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 181 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 182 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 184 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 185 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 186 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 187 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 188 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 189 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 190 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 191 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 192 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 193 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 195 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 196 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 197 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 198 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 199 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 200 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 201 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 203 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 204 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 205 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 206 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 207 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 208 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 209 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 210 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 211 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 212 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 217 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 218 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 219 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 221 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 222 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 223 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 224 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 226 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 227 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 228 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 229 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 231 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 232 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 233 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 234 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 235 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 236 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 238 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 239 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 241 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 242 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 243 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 244 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 245 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 246 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 247 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 248 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 249 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 250 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 251 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 252 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 254 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 255 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 256 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 257 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 995 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 140 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 141 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 142 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 143 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 145 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 146 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 147 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 148 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 149 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 153 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 154 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 157 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 158 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 159 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 163 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 166 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 167 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 168 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 169 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 170 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 171 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 172 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 173 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 174 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 175 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 177 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 178 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 181 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 182 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 184 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 185 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 186 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 187 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 188 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 189 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 190 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 191 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 192 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 193 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 195 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 196 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 197 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 198 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 199 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 200 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 201 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 203 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 204 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 205 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 206 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 207 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 208 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 209 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 210 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 211 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 212 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 217 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 218 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 219 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 221 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 222 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 223 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 224 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 226 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 227 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 228 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 229 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 231 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 232 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 233 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 234 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 235 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 236 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 238 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 239 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 241 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 242 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 243 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 244 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 245 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 246 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 247 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 248 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 249 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 250 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 251 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 252 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 254 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 255 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 256 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 257 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 995 только 259; остальное неизменно
<!-- END FROZEN CENSUS -->

## Проводка

ПРОВОДКА:
- guard=scripts/lib_fast_track.py
- role=roles/orchestrator.md «FAST-TRACK R-1012: явный класс быстрый закрывается по scope, CI и независимому reviewer одного PR/HEAD; полный путь обычный/рисковый сохраняется.»
- role=roles/reviewer.md «FAST-TRACK R-1012: при занижении класса отказываю FAIL: КЛАСС-ЗАНИЖЕН; accept даю на точный HEAD того же PR после реального integration/E2E.»

ПРОВОДКА-ЭНФОРСМЕНТ: изменяемая проверка scripts/lib_fast_track.py вызывается неизменной публичной обвязкой scripts/done_contract.sh; orchestrator подключает прямой guard-канал в registry/ci-steps.tsv своим шагом check:fast-done-reviewer-259-family-selftest до done. Ловцы: check_provodka.sh на done (наличие и подключение), B --repo . и reviewer (предмет проверки); нормы поведения остаются role-каналами. Полный done_contract.sh не меняется.

## Запрос строки плана

Owner-каналу: строка 259 «fast_done: committed независимый reviewer accept на HEAD вместо второго GitHub APPROVED», основание R-1060 п.1; зависимость done 257 соблюдена; выпуск harness-stable после done 259. registry/plan.tsv здесь не меняется.

### Уставные запросы

AGENTS.md §5 и таблица пяти шагов не требуют изменения. Две устаревшие фразы ролей требуют owner-замены, готовый текст генерирует context.py из adapter.migrated_norm и исторического norms.json 258:

<!-- BEGIN ROLE REQUESTS -->
### roles/orchestrator.md §Порядок судей и класс риска

Заменить весь блок FAST-TRACK R-1012 на первый абзац следующего канона; R-1018/таблица остаются прежними:

FAST-TRACK R-1012: явный класс быстрый закрывается по scope, CI и независимому reviewer одного PR/HEAD; полный путь обычный/рисковый сохраняется. Класс берётся из самостоятельной декларации committed карточки, не прозы; обязательные рисковые области перечислены в AGENTS.md §5. Карточка 15–30 строк содержит ЦЕЛЬ, КОД, ТЕСТ integration|e2e и SCOPE. Для быстрого предмета make_task строит манифест с путём и sha committed карточки вместо frozen-контракта, spawn_agent строит по нему пин-worktree, zamok_predmeta учитывает предмет и сохраняет штатные лимиты, --sudit и --osvobodit. check_fast_track_scope.sh --repo R --base B --head H сверяет protectedPaths; rc1 запрещает быстрый, rc2 NOT_DETERMINED останавливает закрытие с названным местом. После зелёного CI и закоммиченного независимого reviewer accept, связанного с HEAD по контракту 259, merge/done допускается только установленным FAST-TRACK из harness-stable; отдельный PR вердикта не нужен. При отсутствии явного быстрого класса действует прежний порядок, отсутствие legacy-записи означает рисковый.

FAST-TRACK R-1018: маршрут КЛАСС РИСКА: быстрый выполняется строго по следующей таблице из пяти шагов.

| Шаг | Маршрут «быстрый» |
| --- | --- |
| 1 | короткая карточка оркестратора без architect/critic/freeze |
| 2 | implementer: код + тест |
| 3 | быстрый CI |
| 4 | 1 reviewer в тот же PR |
| 5 | merge + done_contract.sh |

### roles/reviewer.md §Предмет-сверка

Заменить весь блок FAST-TRACK R-1012 на первый абзац следующего канона; R-1018/таблица остаются прежними:

FAST-TRACK R-1012: при занижении класса отказываю FAIL: КЛАСС-ЗАНИЖЕН; accept даю на точный HEAD того же PR после реального integration/E2E. Проверяю не только protectedPaths, но смысл изменений против обязательного рискового перечня AGENTS.md §5; пересечение защищённых путей или рисковая семантика исключают быстрый класс независимо от карточки. Закоммиченный вердикт reviewer с первой строкой accept закрывает быстрый маршрут; OBJECT равен HEAD либо предшествует ему с хвостом только workflowPaths.verdicts/**. APPROVED на GitHub сам по себе done не открывает. Уставные правки без действующего РАЗРЕШИЛ-ВЛАДЕЛЕЦ не принимаю; CI, аудит и тег done не отменяются.

FAST-TRACK R-1018: в PR обязателен добавленный/изменённый тест, исполняемый CI; проверяю, что он реально исполняет сценарий карточки, а не является пустышкой; при отсутствии теста или пустышке отказываю FAIL: FAST_TRACK_TEST. До done требуется положительное свидетельство исполнения соответствующего CI-шага на точном HEAD этого PR; текст workflow и успешный check-run другого workflow/job его не заменяют.
<!-- END ROLE REQUESTS -->

ПРЕДПОСЫЛКИ:
- setting CI: прежние bash/git/python3/jq/curl/PyYAML/jsonschema/pinned shellcheck и GitHub read PR/CI; новый секрет/второй GitHub-логин не требуется. Владелец CI-проводки — orchestrator.
- setting Материализация reviewer прежним маршрутом с check_sud_model до merge; отдельный PR вердикта fast не требуется. Вердикт коммитится в той же PR-ветке до окончательного H, CI исполняется на H.
- setting Уставные две фразы проводит owner-канал по R-1060 п.1 до итогового done; consultant выпускает harness-stable для продуктов.

## Незаполненные требования:
нет
