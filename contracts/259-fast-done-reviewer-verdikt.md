# Контракт 259 v2 — FAST-DONE: lane, job/шаг и опубликованный reviewer-носитель

ПРОДУКТ: станция
КЛАСС ЗАДАЧИ: смешанный — контракт и красный канон; production после freeze пишет implementer.
КЛАСС РИСКА: рисковый — безопасность двери закрытия и независимость суда.
АРХИТЕКТУРА: н/п — станционная дверь, не продуктовая операция.
СДАЧА: fixtures/workshop_project/fast_done_reviewer_259/SDACHA.md
КОНТЕКСТ: R-1079/R-1136; вариант (А) согласован консультантом, подпись владельца — в строке РАЗРЕШИЛ (V-0634). До неё это черновик v+1. База production /37 — d6d67eb96, HANDOFF старее дерева. Три адресные замены: frozen 258 И10б (команда и исполнение) и frozen 259/1 И2/И4/И5 (носитель после merge); остальные обязательства сохраняются.

## Существующее

- scripts/lib_fast_track.py:680–810 required_test/execution_witness происходят из 258 (git blame: 4db35cd14a); сейчас допускают только прямой двухэлементный argv и требуют success всего run. Complior-back@184a9a413e15cf7305ae7eb88d0716de184972f0:tests/tools/run_backend_ci.py:103,449–450 содержит LANES/postgres с literal `['node', '--test', '--test-concurrency=1', 'tests/e2e/271-agent-owner-channels.test.js']`; workflow ci.yml вызывает python3 runner --lane postgres --out evidence/ci/postgres, job имеет динамический if. registry/ci-steps.tsv в этом продукте отсутствует; harness-каталог и gen_ci_steps не являются его источником.
- Ревью-нога :985–1030 происходит из 259 (45f8855850, исправление OBJECT 7c33a5c948). Она читает blob только на H и требует author reviewer последнего изменения файла. mob279: main-коммит 065606f3334fc12a742da32a6bf0cd17cc72e544 author=committer=orchestrator; blob 4bb16059470ddc9b822caedb40c266d47a131814 совпадает с тем же путём на origin/wip/279/reviewer; последний коммит файла 5b28b804a04dff0ffd393e642d4d4ec623713674 имеет author=reviewer, committer=orchestrator. OBJECT=1ac7b33553a0263ac7e7e94d8d7b54d26dca4ff6 — потомок head 69b2f5beab6a6043eb7bd2a72bfdfb2b2febe8d2 только с verdicts-дельтой. Одного равенства O=H для этого вида недостаточно.
- Неизменные публичные CLI — done_contract.sh и lib_fast_track.py done. Переиспользуются настоящий scope, check_ci_gate, профиль, config/done_forms.json, Git plumbing и прежние materialization/check_sud_model; второй реестр/логин/источник доверия не вводится. Семьи 258/259 уже имеют собственные Git-миры, curl-transport, model/stabs/catalog, числовой selector, before-снимки в памяти и побайтный full-path guard.
- Два дополнительных живых препятствия переданы оркестратору, а не исправляются молча: mob279 СУД не содержит обязательного `вызов=`, а check_ci_gate.sh:298–300 отказывает любому красному check-run, в том числе реальному f0-gates на H. Снятие success всего run не меняет этот независимый gate. Эти факты требуют отдельного решения до обещания достижимости всех шести старых PR.

Обещание: при сохранённых предпосылках scope/CI/формы один и тот же fast head закрывается с доказанным lane-вызовом, успешным нужным job/шагом и reviewer-носителем по И2–И5. Наблюдение — rc/whitelist, Git-эффекты и аннотированный тег на H. Статика связывает committed команды, API доказывает исполнение шага, blob/ref/author доказывают заданный минимум происхождения вердикта.


## Инварианты

И1. Адресно заменяются frozen 258 И10б в части прямого run и success всего Actions run и frozen 259/1 И2/И4/И5 в части источника/OBJECT/identity после merge. Однократно фиксируемый H=HEAD=head.sha слитого authoritative PR, canonical repo/main, B≤H≤origin/main, scope(B,H), неизменный check_ci_gate и check-runs на H, committed карточка/класс, изменённый regular тест и аннотированный done-тег сохраняются. Полный путь done_contract.sh побайтно неизменен.

И2. Прежний источник — regular blob 100644/100755 в workflowPaths.verdicts/review на H, с равным regular рабочим файлом. Если своего носителя на H нет, для уже влитого PR допускается regular blob того же предмета на однократно закреплённом M=refs/remotes/origin/main. Detail PR подтверждает merged=true и merge_commit_sha=G; требуются H≤G≤M и последнее изменение выбранного файла на M строго после G. Рабочий checkout остаётся H; отсутствующий там post-merge файл не требуется материализовать и untracked файл его не заменяет. Имена/числовые координаты/конфликты/поздний FAIL выбираются прежним config/done_forms.json на выбранном источнике; fallback не скрывает найденный на H невалидный/отрицательный вердикт.

И3. Первая физическая строка — ровно ASCII accept; LF/CRLF эквивалентны. BOM, CR внутри строки, пробелы, проза, accept на следующей строке и accept-with… не допускаются. Ровно одна самостоятельная строка OBJECT=<40 lowercase hex>; дубли, включая невалидное второе значение, отказаны. Единственная самостоятельная СУД содержит по одному непустому роль=reviewer, фаза=, вызов= и модель-факт=. Прежние N, N/M, SANKCIJA N, порядок полей/пояснения сохраняются; отсутствие/повтор поля — rc1 FAST_TRACK_REVIEW. Отдельная историческая форма mob279 без вызов= этим черновиком не легализуется.

И4. Для носителя на H прежнее O≤H и итоговая дельта O..H только внутри workflowPaths.verdicts/** сохраняются. Для post-merge носителя требуется H≤O≤S, где S — закреплённый опубликованный tip reviewer-ветки по И5; обе итоговые дельты H..O и O..S содержат только потомков workflowPaths.verdicts с границей `/`. Так допускается O=H и реальный вид O>H с verdict-only хвостом; другой/предшествующий H объект, код/карточка/тест/похожий префикс/оба конца rename запрещены. Неизвестный объект/ошибка Git — rc2 NOT_DETERMINED; определённое нарушение — rc1 FAST_TRACK_REVIEW. Проверяется конечная дельта, не история полного отката.

И5. На H прежний последний автор файла — ровно reviewer. Для post-merge варианта (А) main-author/committer носителя не источник identity: выбранный raw blob на M побайтно равен regular blob ТОГО ЖЕ ПУТИ на S=origin/wip/<NNN>/reviewer* своего предмета; допустимые имена reviewer и reviewer с непустым десятичным суффиксом (reviewer2, reviewer12), не reviewer-x/другая роль/чужой NNN. Достаточен один подходящий S, не первый перечисленный ref. Последнее изменение этого пути на S имеет author name ровно reviewer. Старый совпавший blob в истории перед последующей правкой/подмена author=orchestrator не засчитываются. Публикация подтверждается GitHub git/ref/heads/<выбранная ветка> canonical repo: ref, type=commit и sha совпадают с локальным remote-tracking ref; отсутствующая/удалённая/неопубликованная ветка или расхождение — отказ. Нечитаемая публикация — rc2. Ни один кодовый коммит B..H не имеет author reviewer; чужой код нельзя легализовать равенством blob. Сравнения строк литеральные; криптографическая подлинность identity и смысл суда остаются за check_sud_model/materialization, reviewer и владельцем.

И6. GitHub reviews остаются только прежним отрицательным сигналом: последнее решающее состояние каждого login по уникальному целочисленному id; COMMENTED/PENDING не меняет состояние, DISMISSED снимает прежнее; актуальный CHANGES_REQUESTED запрещает тег. Пустой/транспортно недоступный endpoint не заменяет и не запрещает независимый committed accept. Невалидный/неполный ответ, дубликат id — rc2 NOT_DETERMINED. Иные API/CI-отказы не ослабляются.

И7. ТЕСТ integration|e2e и прежний changed regular blob обязательны. Прямой активный одиночный run с тем же shlex argv сохраняется. Дополнительно допустим одиночный argv `python3 tests/tools/run_backend_ci.py --lane X [--out P]`: X непустой ASCII [A-Za-z0-9_-]+, P относительный POSIX без пустых/`.`/`..` сегментов, glob, shell-операторов и control. Committed regular runner на H разбирается только AST, не импортируется/исполняется. Ровно одно top-level присваивание LANES=dict с единственной целью LANES и уникальными строковыми ключами; другие связывания/удаления LANES, записи/удаления его элементов (включая вложенные и augmented assignment) и мутирующие вызовы на LANES/его элементах запрещены во всём AST, включая условные блоки и функции. Чтение каталога допустимо. В списке нужного X ищется тройка (static|runtime, непустой literal title, literal argv list<string>). Динамические/чужие записи не свидетельство. Для node сравнение удаляет только самостоятельный --test и --test-concurrency=<положительное десятичное N>; весь остаток argv карточки/записи равен, не prefix/substring. Другой флаг, похожий тест, комментарий, другая lane или один лишь каталог — отказ.

И8. Workflow — committed ci.workflow на H, trigger push|pull_request. Job if может быть динамическим: его истинность не угадывается, а подтверждается исполнением по И9; literal false/«false»/«${{ false }}» исключены. Step if отсутствует либо true/«${{ true }}»; shell bash/sh, effective working-directory отсутствует либо «.» с прежним наследованием defaults. На нужном job и шаге continue-on-error отсутствует либо явно boolean false; true, выражение, строка и любое другое значение не свидетельство успеха. Shell-обёртки/многострочные run/echo/комментарии не подменяют совпадение. Статика сама по себе исполнение не доказывает.

И9. Положительное свидетельство на H: полный Actions run заданных path/name/event с head_sha=H и status=completed → нужный job на H с status=completed/conclusion=success → связанный check-run нужного имени/id на H success → найденный нужный шаг completed/success, без подавления провала continue-on-error по И8. Success всего run не требуется: посторонний красный job не делает это свидетельство отрицательным, но независимый check_ci_gate остаётся обязательным. Другой head, cancelled/pending/skipped job, missing/hidden/skipped/cancelled шаг, чужие job/workflow/check и неполный ответ не разрешают done. Определённый отказ тестовой ноги — rc1 FAST_TRACK_TEST_CI.

И10. Публичные CLI/rc0 v1/аннотированный тег на H остаются прежними. До всех фактов записей в репозиторий нет; снаружи только whitelist без stderr Git/curl/секретов/приватных путей. Исторический полный путь и классификатор не меняются; старые 165 клеток и стабы сохраняют смысл. Конформный контрпример инвариантен к значениям имён/SHA при сохранении отношений и документированной грамматики; нулевая выборка/ошибка инструмента не зелёная проверка.


## Приёмочный критерий

B = `bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh`. Перед каждой тяжёлой командой новый системный TMPDIR из mktemp, PYTHONDONTWRITEBYTECODE=1; shellcheck задан VALIDATE_STD_SHELLCHECK. Ожидания в cases.py/stabs.py, полный каталог и числа генерируются, не замораживаются перечнем примеров.

- Дано честный эталон; когда B --model; тогда rc0 FAILURES 0. Дано адресные мутации и честные соседи; когда B --stabs; тогда rc0 ZHIVYH 0, каждое NAMED_RED True HONEST_NEIGHBOR True CONTROL True.
- Дано production /37 до реализации v2; когда B --repo .; тогда rc1 с точным новым красным множеством cases.BEFORE_CELLS, все старые клетки зелены. Когда `python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --b4 --before-implementation`; тогда rc0 только при полном совпадении множеств. После реализации та же команда с --after-implementation и B --repo . → rc0, все клетки зелены; фаза не угадывается по выводу.
- Дано свой слитый PR/H, зелёный CI/scope/test, committed независимый accept с verdict-only хвостом и reviews=[]; когда обе публичные CLI; тогда rc0 v1 и ровно один аннотированный done/contracts/NNN/1 на H. Дано APPROVED без своего committed accept, поздний FAIL/чужая роль/NNN, неподтверждённый OBJECT/кодовый хвост, грязный/untracked носитель или автор кода; когда те же CLI; тогда отказ без тега по И2–И7.
- Правило: B --catalog; B --sintaksis; B --installation; `python3 -B fixtures/workshop_project/fast_done_reviewer_259/context.py`; `bash fixtures/workshop_project/fast_done_reviewer_259/hygiene.sh`; `bash scripts/check_spec_ready.sh . contracts/259-fast-done-reviewer-verdikt.md`; `bash scripts/check_provodka.sh --grammar . contracts/259-fast-done-reviewer-verdikt.md` — каждый rc0.
- Правило сохранения: `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --model` и `--stabs` → rc0 с конвертированной ревью-ногой; B --repo . --case full-path-unchanged → rc0 (побайтный guard), обычный/рисковый не получают fast-допуска; остальные ноги прежних семей не переписываются.
- Правило бюджета листа: `python3 -B fixtures/workshop_project/fast_done_reviewer_259/verify.py --partitions` и `--partition-regression` → rc0; разбиение сохраняет полные множества клеток и адресных мутаций обеих семей без потери/дубля. `SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=600 bash scripts/check_sdacha.sh . contracts/259-fast-done-reviewer-verdikt.md --run` → rc0 через существующий ENV-шов 193 И3/R-0102; дверь и станционные умолчания 300/900 не меняются.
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

Порядок: architect → critic → слово владельца v+1/пересечения → freeze → implementer → adversary → reviewer → main/done → consultant harness-stable. Продуктовые репозитории и чужие frozen/fixtures не редактируются; исходные 258-клетки остаются регрессом. Два дополнительных живых блокера §Существующее требуют решения оркестратора/владельца до обещания закрытия всех шести старых PR.
Историческая зона миграции 258 сохраняется без переноса: v2 меняет только contracts/259-fast-done-reviewer-verdikt.md и fast_done_reviewer_259/, прежние файлы fast_track_258 не редактируются.

<!-- BEGIN FROZEN CENSUS -->
ПЕРЕСЕЧЕНИЕ architect: contracts/259-fast-done-reviewer-verdikt.md — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: contracts/259-fast-done-reviewer-verdikt.md — 993 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_reviewer_259/ — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_reviewer_259/ — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_reviewer_259/ — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_done_reviewer_259/ — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/SDACHA.md — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/model.py — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/probe.py — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/reviewer_259.py — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/source.json — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 054 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 055 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 105 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/fast_track_258/test_requirement.py — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 258 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ implementer: scripts/lib_fast_track.py — 259 только 259; остальное неизменно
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
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 260 только 259; остальное неизменно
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
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 260 только 259; остальное неизменно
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
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 259 только 259; остальное неизменно
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 260 только 259; остальное неизменно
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

FAST-TRACK R-1012: при занижении класса отказываю FAIL: КЛАСС-ЗАНИЖЕН; accept даю на точный HEAD того же PR после реального integration/E2E. Проверяю не только protectedPaths, но смысл изменений против обязательного рискового перечня AGENTS.md §5; пересечение защищённых путей или рисковая семантика исключают быстрый класс независимо от карточки. Закоммиченный вердикт reviewer с первой строкой accept закрывает быстрый маршрут; OBJECT и происхождение reviewer-носителя связаны с HEAD по контракту 259. APPROVED на GitHub сам по себе done не открывает. Уставные правки без действующего РАЗРЕШИЛ-ВЛАДЕЛЕЦ не принимаю; CI, аудит и тег done не отменяются.

FAST-TRACK R-1018: в PR обязателен добавленный/изменённый тест, исполняемый CI; проверяю, что он реально исполняет сценарий карточки, а не является пустышкой; при отсутствии теста или пустышке отказываю FAIL: FAST_TRACK_TEST. До done требуется положительное свидетельство исполнения соответствующего CI-шага на точном HEAD этого PR; текст workflow и успешный check-run другого workflow/job его не заменяют.
<!-- END ROLE REQUESTS -->

ПРЕДПОСЫЛКИ:
- setting CI: прежние bash/git/python3/jq/curl/PyYAML/jsonschema/pinned shellcheck и GitHub read PR/CI; новый секрет/второй GitHub-логин не требуется. Владелец CI-проводки — orchestrator.
- setting Материализация reviewer прежним маршрутом с check_sud_model; для post-merge варианта (А) опубликованная reviewer-ветка сохраняется, тот же blob переносится в main. CI исполняется на неизменном H.
- setting Уставные две фразы проводит owner-канал по R-1060 п.1 до итогового done; consultant выпускает harness-stable для продуктов.

## Незаполненные требования:
нет
