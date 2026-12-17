# СДАЧА 259 — committed reviewer accept

BASE=884dc49f00527c15e74b4eddf28ef9f6485a4ffa. Начальная копия detached на этой базе, без заявленной заданием заглушки; адрес доставки не редактировался. Production и уставные пути не изменялись.

Швы: bash scripts/done_contract.sh CARD REASON R и python3 scripts/lib_fast_track.py done --repo R --card CARD --reason REASON. Настоящие одноразовые Git-репозитории, origin/main и штатный CI gate. API — ровно внешний curl-shim из 258, не живой GitHub и не выдуманный второй механизм суда. Ожидания rc/вывода/refs/index/файлов фиксируются в памяти до субъекта; tag обязан быть annotated и на H. Полный путь сравнивается побайтно с BASE.

## Двери

- Model · bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --stabs · 0 · 0
- Repo-before · bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --repo . · 1 · 1
- Catalog · bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --sintaksis · 0 · 0
- Installation · bash fixtures/workshop_project/fast_done_reviewer_259/red_fast_done_reviewer_259.sh --installation · 0 · 0
- Census · fixtures/workshop_project/fast_done_reviewer_259/context.py · 0 · 0
- Census-regression · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door census-regression · 0 · 0
- Hygiene · bash fixtures/workshop_project/fast_done_reviewer_259/hygiene.sh · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/259-fast-done-reviewer-verdikt.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/259-fast-done-reviewer-verdikt.md · 0 · 0
- Model-258 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door model-258 · 0 · 0
- Stabs-258 · fixtures/workshop_project/fast_done_reviewer_259/verify.py --door stabs-258 · 0 · 0

Лист авторской формы ДО production: Repo-before ожидает rc1, но verify.py --b4 (как и явный --b4 --before-implementation) требует ровно cases.BEFORE_CELLS, не произвольное падение. После реализации orchestrator переводит эту строку в Repo-after с 0/0 и запускает verify.py --b4 --after-implementation. Обычный verify.py без --b4/--before-implementation требует полного зелёного production и не определяет автоматически, что считать красным.

## Каталог и измеренный исход

CELLS 113 STABS 11. Census: `FROZEN 447 INTERSECTIONS 372 CELLS 113 STABS 11`; source@sha256 committed снимка 258: `5605a6fc0f20cef5416bf7a1d125a311fbd361f5b66f0989361a18dd07b8520b`. Токен двери: `CELLS 113 FAILURES 0`; `ZHIVYH 0`; каждая строка стабов — NAMED_RED True HONEST_NEIGHBOR True CONTROL True. На BASE `CELLS 113 FAILURES 72`, ровно 72 новых красных и 41 зелёный контроль. Авторская команда verify.py --b4 --before-implementation вернула rc0. Сырые команды/rc/stdout/stderr, ожидаемые и наблюдённые множества — evidence.json/evidence.txt, не переписанный вручную результат.

Перечень всех имён клеток, ожидаемых rc/причин и связей стабов печатает B --catalog; нормативный источник — cases.CASES, раздельные shell/lib клетки и full-path-unchanged. Модель не устанавливается в scripts и не исполняется вместо production в --repo. Независимый счёт — verify.py --counts: AST литерального каталога/связей против фактических множеств GREEN/RED и пойманных стабов.

Предъявления: пустые reviews и verdict-only потомок, две verdict-only записи, LF/CRLF, APPROVED без вердикта, FAIL/поздний FAIL/поздний accept/круг 10/дубли/конфликты, critic/adversary/чужой предмет, nonancestor/неизвестный/пустой/двойной OBJECT, отдельные код/тест/карточка/иной путь/похожий префикс/rename в хвосте, dirty/untracked/work-symlink/Git-symlink, первая строка/проза/BOM/CR/пробелы/accept-with, два направления identity-конфликта, CHANGES_REQUESTED/COMMENTED/DISMISSED, API 5xx/невалидный JSON/неполнота/дубликаты, прежние PR/CI/scope/test/class-ноги, own/foreign будущие теги, корневая и проектная раскладки, исторические формы config/done_forms. Связи обманок — только stabs.LINKS.

## Карта классов

- К-01 · чисто · вход: verify.py — свежий системный TMPDIR перед каждой командой, полный транскрипт; окончательный pre_critic запускает orchestrator на committed кандидате · - · -
- К-02 · чисто · вход: R-1060 п.1, §Существующее, BASE/source@sha256 и исходные Git/API CLI; норму APPROVED не объявляем отсутствующей в ролях · - · -
- К-03 · чисто · вход: full-path-unchanged побайтно, ordinary/risky не получают fast, регрессы PR/CI/scope/test независимы от валидного accept · - · -
- К-04 · чисто · вход: context.py генерирует пересечения по историческим frozen tags; production/roles/registry вне изменения architect · - · -
- К-05 · чисто · вход: rc-команды контракта, verify.py --b4 --before-implementation; после реализации default либо --b4 --after-implementation требует все клетки зелёными · - · -
- К-06 · чисто · вход: unknown-object и reviews malformed/truncated/duplicate — rc2; swallow-unknown различим, авария инструмента не считается поимкой · - · -
- К-07 · чисто · вход: публичные done CLI в настоящем Git; модель повторно использует только неизменённые ноги 258, synthetic API не живое свидетельство · - · -
- К-08 · чисто · вход: stabs.LINKS даёт поимку своего дефекта и честного соседа; запись intermediate registry красит SIDE_EFFECT, не посторонний rc · - · -
- К-09 · чисто · вход: каждый хвост code/test/card/other/prefix/rename, тип носителя, грамматика решения, round 2/10 и формы r/plain/legacy предъявлены отдельно · - · -
- К-10 · чисто · вход: before-снимок в памяти, полный контроль файлов/index/HEAD/refs и annotated tag на H, точное множество 72 новых красных на BASE · - · -
- К-11 · чисто · вход: cases.py — литеральные ожидания до субъекта; фактический диск/вывод не определяет ожидаемый результат · - · -
- К-12 · чисто · вход: Git NUL/plumbing, config/done_forms.json, канонические нормативные замены генерируются, bash validate_std/shellcheck и hygiene 041 · - · -
- К-13 · чисто · вход: замкнутый whitelist наружного исхода ревью-ноги; только синтетические значения, Git/curl stderr не принимается · - · -
- К-14 · чисто · вход: LF/CRLF и verdict-only хвост зелены, API empty/5xx не требуют второго login, честный сосед каждой мутации остаётся зелёным · - · -
- К-15 · чисто · вход: --catalog считает живые имена, --counts независимо AST против результатов, нулевая выборка отказана · - · -
- К-16 · чисто · вход: безопасность done; Git identity не доказывает личность/смысл ревью, прежний check_sud_model и владелец остаются ловцами · - · -
- К-17 · н/п · вход: станционная дверь, не продуктовая операция/новый writer/isolationKey, sourceCanon станции не объявлен · - · -

## Миграция 258 — только замещаемая нога

probe.py: добавлен адаптер committed review после исходного мира, обновлён H всех API до субъекта; done-no-review/other-pr-review → нет своего reviewer, stale-review → OBJECT с кодовой дельтой, self-review → автор кода, dismissed → файловый FAIL, duplicate-review → rc2. Остальные входы/ожидания не менялись. Модель model.py заменяет ровно reviews-блок на общий фикстурный reference259. stabs.py не меняется: no-review/stale-review теперь проверяют новую ногу. test_requirement.py меняет только две устаревшие APPROVED-фразы целого нормативного сравнения, без изменения R-1018. reviewer_259.py — тонкий импорт адаптера, source.json пересчитан; этот лист — адресное дополнение. norms.json, замороженный контракт 258, исторические before_review/before_fences и все production-файлы не редактируются.

Каждому снятому approval-предъявлению дана эквивалентная проверка committed свидетельства: отсутствие, свежесть, независимость, отказ вместо разрешения, свой предмет/канал; дубликат и неполнота API остаются fail-closed. Право этой конкретной конверсии — R-1060 п.1; это не право ослаблять соседние ноги.

## ЧТО НЕ ДОКАЗАНО

Самоссылочный committed OBJECT=H не строится: это SHA-фиксированная точка. Равенство допускается отношением, живой честный пример имеет O<H с verdict-only хвостом; Git replace/фальшивый Git не используются. Содержание независимого суда/подлинность author, полнота protectedPaths и реальность сценария продукта — reviewer/владелец и прежняя materialization/check_sud_model. Транспорт 258 — curl shim, а не HTTP-сокет/настоящий GitHub. Net-diff не ловит изменение с полным откатом; ловец reviewer аудитом истории. Snapshot .git/objects не sandbox против произвольного вредоносного субъекта. Полный путь доказан неизменностью байтов и отказом не-быстрого, не повторным выполнением всех исторических done-тегов. Выпуск harness-stable проводит consultant.

## Процессное наблюдение для main-журнала

Без номера А: условие «committed OBJECT=H» и одновременно HEAD включает этот вердикт создаёт криптографическую самоссылку; слепая имитация через фальшивый Git дала бы ложный честный контроль. Цена — предотвращённый фиктивный позитив; источник — правило Git commit→tree→blob и фактический порядок reviewer commit после OBJECT. Класс конструкции; закрыто отношением O≤H/verdict-only и явной границей, согласование передано orchestrator. Общий NABLIUDENIA_ARCHITECT.md в wip не правится.

Первый модельный прогон выявил ошибки самой проверки: whitelist не включал прежний scope-отказ с относительным symlink-путём; r1 носитель объявлял конфликтующее поколение v1 при default_version=0; эталон direct-lib ошибочно делегировал обычный класс полному CLI. Исправлены причина и честные контроли, обязательства не ослаблялись; повторный --b4 подтвердил весь модельный каталог и адресные мутации. Цена/источник — первый model rc1, его сырой транскрипт сохранён в evidence.

Итоговая сдача: `verify.py --b4` rc0; `check_provodka.sh . contracts/259-fast-done-reviewer-verdikt.md` rc0; `check_sdacha.sh . contracts/259-fast-done-reviewer-verdikt.md --run` rc0, сырой итог `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=0)`. Прогоны 258 внутри сдаточного листа вызываются через существующий recorder verify.py, поэтому их полный stdout/stderr/rc остаётся в evidence, а перед каждым создаётся свежий TMPDIR. После реализации обязательна замена Repo-before на Repo-after и отдельный --after-implementation; до неё 72 красных не выдаются за зелёный production.

При конверсии 258 сначала выяснилось, что добавление accept к не-быстрым test-ordinary/test-risky меняло прежнюю именованную причину отказа, а отсутствие независимой ревью-предпосылки у quoted-class маскировало старую мутацию free-text-class новым отказом ревью-ноги. Исправлен мир: обычные/рисковые карточки сохраняют отсутствие review, quoted-class получает независимую предпосылку, чтобы дефект классификации оставался наблюдаем. Полярности клеток и связи stabs.py не менялись. Финальные сырые итоги: `CELLS 246 FAILURES 0`, `ZHIVYH 0`, оба rc0. Конверсионный раздел SDACHA 258 размещён до BEGIN I9 SUBMISSION, чтобы его сохранял существующий генератор submission().

Полный check_zones.sh не запускался; выполнена только сверка ЗОНА-строк. CI/уставные замены и pre_critic на итоговом кандидате проводит orchestrator. Источник проверки счёта: `AST_CELLS 113 RUN_GREEN 113 AST_STABS 11 RUN_CAUGHT 11`, rc0. Процессный журнал main в этой ветке не менялся.
