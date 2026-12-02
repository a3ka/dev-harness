accept
OBJECT=d163dbe15a1e0b91787e4711c8182e34862ccca8
СУД: repo=dev-harness; предмет=228; фаза=impl-v6; роль=adversary; вызов=1/1 (узкий, единственный сверх R-0431); модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adversary228f; предыдущий=verdicts/adversary/contracts-228-impl-v5.md; исключение=нет. Независимость: owner-правка консультанта; клетки architect; судья adversary. Проверка дописки фактической модели в учёт оркестратора — за оркестратором.

## Результат и граница

К-09 прежнего FAIL закрыт на предъявленном OBJECT. Доказанного обхода честного предиката или допуска несанкционированных байтов в проверенных мирах не нашёл. Нашёл зелёного мутанта на отказе Git; это ОСТАТОК проверки, а не доказанный дефект честного production и не свидетельство достижимости через непрокомпрометированный Git. Синк несёт собственную строку для ROADMAP; PR-окно исключает импорт main combined-правилом, а не проверяет в нём строку второй раз.

Суд в собственной копии `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/t937f04475/m`, ветка `wip/228/adversary`; scratch — SSH-клон внутри копии, двери последовательно. `git fetch origin wip/228/adversary main --tags --force`, `git switch -C wip/228/adversary origin/wip/228/adversary`, `git rev-parse HEAD` → OBJECT. На origin не пушил.

## К-09 и честные миры

Репро Python из `/tmp/dev-harness-verify/adv228-prev-verdict.md` в клоне OBJECT: `PRODUCTION_RC=1`, `MODEL_RC=1`; shell rc 0. `W --repo ../old --cell inherit:carrier-library-empty-set` (old=dd7e33739) rc 1, `library (0,b'',b'')`, `KLETKI=1 ZELENYE=0 KRASNYE=1`; на OBJECT та же клетка rc 0, 1/1; `inherit:carrier-library-nested-inner-noline` rc 0, 1/1. Положительный контроль всей проверки `W --repo .` rc 0, `KLETKI=198 ZELENYE=198 KRASNYE=0`. Здесь и ниже W=`bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh`.

Дополнительно вызваны реальные `inheritance.world`/Git и библиотека OBJECT, полный CLI и `--incr` (кеш = первый родитель), результаты lib/full/incr:

| мир | rc |
|---|---|
| carrier не меняется нигде; отсутствует у обоих родителей и merge | 1/0/0; 1/0/0 |
| честные несколько side carrier; кавычки; rename; delete; mode; symlink; удалён и создан заново | 0/0/0 каждый |
| без строки; отсутствует первая, средняя или последняя из нескольких; неверный путь; пустая причина; отступ в колонке | 1/1/1 каждый |
| inner merge без собственной строки; inner со своей строкой, но несанкционированный внутренний carrier | 1/1/1 каждый |
| inner merge и все carrier с собственными строками | 0/0/0 |
| octopus | 1/1/1 |
| criss-cross с двумя merge-base, без carrier-дельты | 1/0/0 |
| shallow с недоступной базой | 1/1/1 |

Пустой merge не требует санкции в CLI: rc 0 на неизменённом carrier не является наследованием. Для criss-cross CLI также не видит carrier-дельты. Полная батарея отдельно предъявляет конфликты, плохие байты, non-carrier и PR-library. Не выдаю её случаи за отдельно построенные миры; отдельно не испытаны строка в чужом поле и каждая комбинация отсутствия/rename с criss-cross.

## Собственные мутации

Шесть отдельных замен только в scratch `scripts/check_charter.sh`; после каждой полная `W --repo .`, перед следующей восстановлен оригинал. Мутации по действующему Bash-коду, а не записи стаба для pinned-модели:

| Замена | rc, наблюдение |
|---|---|
| финал `[ "$nositeli" -gt 0 ]` → `-eq 0` | 1, 185/198, в т.ч. `merge-branch-only-carrier` и `inherit:carrier-library` красные |
| `[ -n "$p1" ]` → `[ -z "$p1" ]` | 1, 185/198, в т.ч. `inherit:carrier-library` |
| `g rev-list "$mb..$p2"` → `g rev-list "$p2"` | 1, 185/198, в т.ч. `merge-branch-only-carrier` |
| `g rev-list "$mb..$p2"` → `g rev-list --first-parent "$mb..$p2"` | 1, 197/198: ровно `inherit:carrier-library-nested-inner-noline`, library `(0,b'',b'')` |
| `razreshil "$sc" "$n" || return 1` → `|| :` | 1, 191/198, в т.ч. `inherit:carrier-no-approval`, first/last-missing и nested-inner-noline |
| после side-diff `[ "$rc" -eq 1 ] || return 1` → `|| :` | 0, 198/198; батарея не замечает |

Последняя мутация: в настоящем чистом carrier-мире обёртка библиотечной функции `g` возвращает 127 ровно для `diff --quiet "$side^1" "$side"`, остальные операции — настоящий `git -C "$ROOT" "$@"`; `set +e` позволяет снять rc. Честный `razreshil` rc 1, мутант rc 0. Это инъекция в seam, не реальный отказ неповреждённого Git и не PATH-подмена: не предъявлена достижимость при границе угроз. Ловец architect, адресовать проверку ошибок side-diff; отдельно не утверждаю обход CLI или production. Для воспроизведения заменить указанную строку в scratch-клоне, выполнить `W --repo .`, а для fault-контроля построить `inheritance.world(probe, work, 'carrier-library')`, подставить в `g()` ошибку 127 только на side-diff и вызвать `razreshil <head> registry/owner-overrides.tsv` до и после замены.

ОСТАТОК: К-01 — не укусил: `W --repo .` rc 0, клетки `carrier-log-rc-1` и `carrier-log-rc-127` зелёные; подмена Git/PATH и подделка текста исключены, ловцы изоляция и независимый суд. Ошибка side-diff в мутанте выше — слепое место проверки, ловец architect.
ОСТАТОК: К-02 — не укусил: `W --repo .` rc 0 на формальных санкциях; смысл текста механически не удостоверяется, ловцы владелец и независимый суд.
ОСТАТОК: К-03 — не укусил: `W --catalog` rc 0, `CELLS=198 STABS=76 BINDINGS=181`; ловец прежний отказ и перенос санкции. Octopus библиотека rc 1 как выше.
ОСТАТОК: К-04 — не укусил: `W --model` rc 0, `KLETKI=198 ZELENYE=198 KRASNYE=0`; полную историческую часть прежнего снимка не заявляю, ловцы границы 228/2.

## Синк и CI

`git show --stat --format=%B OBJECT`: родители `33c6b576...`, `90d0db7e...`; тело несёт отдельные строки РАЗРЕШИЛ для `registry/plan.tsv` и `ROADMAP.md`. `git diff --stat OBJECT^1 OBJECT -- registry/owner-overrides.tsv` и то же к `^2`: rc 0, вывод пуст. Diff к первому родителю — только ROADMAP.md, registry/contracts.tsv, registry/plan.tsv; к main — пять путей фикстур и scripts/check_charter.sh. Полный `bash scripts/check_charter.sh` rc 0: 214 документов, 520 изменений, 520 с разрешения. Созданный через `git commit-tree` в scratch синк с теми же деревом и родителями, но без строк в теле: полный rc 1 и `--incr` (кеш первого родителя) rc 1, `FAIL ... ROADMAP.md`; 519/520 и 14/15 соответственно. Это положительный и отрицательный контроль И-10, не изменение OBJECT.

`GITHUB_EVENT_NAME=pull_request bash scripts/check_charter.sh` rc 0: `pr: check_charter main=90d0db7e... base=90d0db7e... head=d163dbe1...`, `уставных документов в окне PR: 0 · изменений в них: 0 · с разрешения: 0`. Это combined-окно, импортированный ROADMAP исключён; наличие текста в нём не доказывается этим нулём, доказывается полным судом и отрицательным контролем выше. `--incr` штатно rc 0 (в отсутствие исходного кеша полный прогон).

CI: `gh pr view 1580 --json headRefOid,state` rc 0, OPEN, head OBJECT. `gh api repos/a3ka/dev-harness/actions/runs/46887608169 --jq ...` rc 0: attempt 1, completed, success, head OBJECT; jobs legkij, ci l4, antiplacebo ap3 и tyazhelyj-itog success. `bash scripts/ci_klass.sh dokaz OBJECT` rc 0, `dokaz d163dbe15a1e0b91787e4711c8182e34862ccca8`.

## Остальные проверки

`W --model` rc 0, 198/198; `--stabs` rc 0, STABS=76 BINDINGS=181 ZHIVYH=0; `--catalog` rc 0 CELLS=198; `--parsing` rc 0; `--sintaksis` rc 0 SYNTAX rc=0 с pinned shellcheck из задания. Исторический snapshot печатает `KRASNO snapshot ... check_charter` как ожидаемый контроль, общий rc модели/stabs равен 0.

`check_protected.sh --incr ...` rc 0; `npm run check:contract-frozen` rc 0; семейство 207 rc 0 (50/50), 210 `--repo . && --model && --stabs` rc 0 (342/342, 60/60), 217 те же режимы rc 0 (41/41, 29/29), 218 `--repo .` rc 0 (254/254). `check_zones.sh --incr tmp/ci-incr/zones.sha` не завершился за 120 с, остановлен deadline; rc команды отсутствует, это не утверждение о дефекте. На CI lane legkij success; предыдущий суд сообщил timeout 3600 с.

`bash fixtures/_krasnye_083.sh` rc 1: И0б/check_charter ожидала rc 0 + маркер + кеш, при этом наблюдение rc 0 и `incr: check_charter судит 33c6b576..d163dbe1 (4 коммита)`; также И0/check_zones и И0б/check_zones, кроме выводов intentional Г11-мутаций. Это не приписывается дельте 228: причина в данном проходе не установлена, предмет 083 вне узкого вызова; CI legkij/obshchij success.

Удаление из scratch-реестра единственной строки grandfather для b2f1d380/ROADMAP: полный check_charter rc 1, `FAIL ... ROADMAP.md в b2f1d380`, 519/520. Синк OBJECT не добавлен в grandfather; отказ касается исторического b2f1, не carrier. Реестр восстановлен.
