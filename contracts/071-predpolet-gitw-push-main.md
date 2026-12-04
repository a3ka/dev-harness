# Контракт 071 v3 — предполёт gitw push main: допуск судейских worktree по происхождению

## Предмет

Боль дня 2026-10-01, измерена владельцем: **4+ потерянных CI-прогона** (грамматика
015 ×3, parity ×2, ceilings от задержанного frozen-тега) — все пушатся в main и
красятся уже НА GitHub, где rerun недоступен (403 без Actions:write), а новый
законный прогон = следующий пуш. Трижды пуш проходил при красном pre-check из-за
`;`-цепочек (самонарушение дня, HANDOFF день-3). До сих пор все предполётные чеки
— руками по чеклисту; руки ошибаются, Prologue-дисциплина «строгие &&-цепочки»
не механизм.

Предмет — крюк предполёта в scripts/gitw: push СТАНДАРТНОЙ формы argv,
покрывающий refs/heads/main на канонической цели, ДО исполнения обмена
проходит четыре именованных отказа (слово владельца 2026-10-01 дословно).
Стандартная форма argv (граница v2, слово владельца 2026-10-03):
`gitw push origin main` — подкоманда push, позиционная цель-remote, refspec
покрытия main по грамматике инварианта 2 (`main`, `src:main`, `HEAD:main`,
`:main`, отсутствие refspec при текущей ветке main, `--all`/`--mirror`;
уточнения грамматики по арбитражу 071-кап п.3 — ПЕРЕСЕЧЕНИЕ-ЗАПИСИ (а)/(б)),
плюс глобальные флаги gitw и флаги push, не несущие ЗНАЧЕНИЙ, относящихся к
remote (ни один флаг не занимает и не съедает токеном-значением позицию
remote):

1. **чеки дерева**: check:nabludenia, check:ci-parity, check:ceilings, check:ids
   на ОТПРАВЛЯЕМОМ дереве (~3 с; живой замер пачки на полном дереве: 2.8 с);
2. **локальные frozen/*|done/* теги** обязаны быть на origin тем же объектом
   (боль: задержанный frozen-тег красит ceilings уже на CI);
3. **каждый merge «land: wip/<NNN>/<автор>»** в отправляемом диапазоне — второй
   родитель обязан иметь зелёный прогон CI event=pull_request conclusion=success
   (норма 069: слияние только после зелёного PR);
4. **worktree**-кладбище: прежние wip/<NNN>/<автор> под
   ${TMPDIR:-/tmp}/dev-harness-worktrees/<hash8>/ и адресный допуск v3
   штатных runtime/isolated worktree по инварианту 6; прочие — именованный отказ.

Каждый отказ — rc 1 ДО отправки, получатель не тронут; все мёртвые ветви
(сеть, npm, API) — тоже отказ (fail-closed), не пропуск.

Вне предмета v2 (сужение, слово владельца 2026-10-03): класс F4-1..F4-4 —
значение arity-2 опции push ДО remote (`push -o x origin`, `push
--receive-pack <v> origin`, `push -o --repo origin main`; арбитраж 071-кап
verdicts/arbitration/071-kap-krugov.md, замер 2: c19/c21/c36/c40). На этих
формах крюк 071 физически не вызывается: цикл цели И-4а 045 принимает значение
опции за имя remote, И-4б не находит его в конфиге и исполняет ранний exec
канарейки (scripts/gitw:395) ДО И-7 — «Точка раннего exec», замер 2 арбитража
071-кап. Корень — дефект замороженного 045, не 071 (арбитраж 071-кап, «Вопрос
владельцу» п.1); класс принят остаточным риском («Остаточный риск»),
реактивация — только по живому укусу.

Класс задачи: КОДОВЫЙ (поведение scripts/gitw судится прогонами; проза роли
ролью не трогается — roles/ в зоне 072).

КЛАСС РИСКА: рисковый — безопасность и целостность публикации main.
КОНТЕКСТ: R-0469 / Н-529 — разрешён только вариант В: проверяемый допуск штатных runtime/изолированных worktree судей без удаления при ленде. DOTGIT, ignored/index-контроль, запрет скрывать красную дельту переснятием, runtime из OBJECT и CI точного кодового хеша сохраняются.
КОНТЕКСТ: frozen/contracts/071/2 — неизменяемая база; v3 меняет только допуск инварианта 6 и необходимую фиксацию происхождения в существующем внешнем учёте.
КОНТЕКСТ: frozen/contracts/140/8 — И5б: отдельный detached runtime OBJECT, ветка носителя и исходный START не сдвигаются.
КОНТЕКСТ: frozen/contracts/172/2 и контракт 185 — опубликованный носитель, внешний S, manifests и установочный детектор перед prepare.

Наблюдаемый результат v3: push main при живом судейском runtime и isolated WT
продвигает получателя, не снимает WT, не меняет его HEAD и не завершает его процесс;
prepare другого предмета проходит до завершения первого. Отрицательные входы
не продвигают получателя. Область входов — штатные prepare 172 и omp isolation
с существующим owner-артефактом и судейским START 140, не любые detached.

## §Существующее (B2d)

- **scripts/gitw** (045, done): разбор argv → резолюция цели (И-4, включая
  pushRemote/pushDefault/--repo) → канон И-5 → живость И-7 (ls-remote) →
  прозрачный exec И-8. Крюк 071 встаёт ПОСЛЕ И-7, ДО И-8; суждения 045 не
  ослабляются (инвариант 9). Ручка тестов уже есть:
  GIT_EXCHANGE_GUARD_CANONICAL (ровно одна, граница-4) — 071 добавляет свою
  тем же прецедентом.
- **scripts/check_ci_gate.sh:56-79** — конвенция GitHub API: repo из remote URL
  (ssh/git@/https формы), Bearer-токен опционален, curl -fsS -m 20, jq-разбор,
  «не ответил» ≠ «молчание». Чек (3) переиспользует её дословно, добавляя
  фильтр event=pull_request.
- **scripts/land_agent.sh** (016/065) — слияние merge --no-ff с маркером
  «land: <ветка>» в subject: грамматика второго родителя = вершина слитой
  ветки на момент ленда.
- **Контракт 069** — норма «зелёный PR → land → gitw push батчем»: чек (3) —
  её механическое предъявление на стороне пуша.
- **Контракт 070** — ODELIX_GITHUB_TOKEN read-only в сессии: чек (3) читает
  его как опциональный Bearer (публичному репо хватает и без токена).
- **check_ceilings.sh:19-22** — замороженность черновика доказывается чтением
  ТЕГОВ git: поэтому чеки (1) обязаны исполняться в worktree того же репо
  (экспорт архива без .git слеп к тегам — измерено пачкой: parity в архиве
  без config/ даёт rc 2, ids без scripts/next_id.sh ломается).
- **mint 071 стоит** (тег id/CONTRACT/071, строка реестра registry/contracts.tsv).

## Frontier (по коду gitw и чеков)

- **В1 «всё в gitw»** — четыре чека инлайном в обёртку. ОТВЕРГНУТ: gitw уже
  586 строк; инлайн раздувает судимую 045 поверхность и заставляет замороженную
  батарею 045 перечитывать чужой код.
- **В2 «крюк + отдельный предполёт» (ВЫБРАН)** — gitw после И-7 зовёт
  scripts/gitw_preflight_071.sh (соседний файл, разрешение от каталога самой
  обёртки — НЕ PATH); rc≠0 → выход с этим кодом ДО exec. Предполёт несёт
  (4)→(2)→(3)→(1); суждение «покрывает ли refspec main» — грамматика крюка.
- **В3 «норма роли вместо кода»** — ОТВЕРГНУТ: боль ровно в том, что чеклист
  руками уже есть и ошибается; roles/ — зона 072.

Оправдание болью: В2 — единственный вариант, дающий именованный отказ ДО
отправки на каждом пуше в main без участия рук, не трогая замороженное
суждение 045 и не заводя второй конвенции GitHub API.

## Существующее v3

Сверка на базе 9189f2a0d04434f0b490ca1bc2bf7eff2f547e0c:

- Сверка `scripts/gitw_preflight_071.sh:187–233`: отвергает detached runtime и omp WT именно по форме; `453–528` создаёт собственный detached check-WT после проверки и удаляет до exec. Этот остаток не получает новый допуск.
- Сверка `scripts/pre_judge.sh:239,249–335`: принимает `wip/[0-9]{3}/[^/]+` при существующей опубликованной Git-ветке; автор не ограничен ASCII, `+` и другие допустимые Git-символы штатны. `safe-branch` — побайтовый `tr -c 'A-Za-z0-9._-' '_'`, не алфавит допуска. Уже проверяет публикацию, manifests и установочный leak-detector; вызывает общий resolver и `--snapshot`, при повторе снимает только свой прежний runtime.
- Сверка `scripts/zamok_predmeta.sh:494–504`: создаёт отдельный detached OBJECT; `1842–1848` пишет внешний START с holder/object/subject/isolated, но `--snapshot` факта создания runtime в учёт не пишет. Один START и похожий путь не удостоверяют экземпляр регистрации. Git при штатном remove/add повторно использует путь и имя admin-каталога, но удаляет содержимое прежней регистрации; нужен адресный факт успешного prepare в ТОМ ЖЕ `S/uchet.jsonl`, связанный с её экземпляром, не новый реестр.
- Сверка `scripts/judges_policy.py:168–220`: уже требует собственной копии судьи с HEAD=OBJECT и веткой wip/NNN/роль. Не менять эту политику, использовать её форму для isolated-ветви.
- Сверка `.omp-isolation-owner.json` вне m: несёт pid/id/startToken; 037 связывает id с sessionName, НЕ sessionId. М1 037 требует .git-каталог и единственный WT и потому НЕ является готовым допуском linked-WT: переиспользуется внешний owner-факт, не весь предикат 037.
- Учёт 140 — `S/uchet.jsonl`, замки — `S/zamki`; для omp сессии корень состояния выводится из раскладки `/zones/` (`spawn-guard.ts`), не из маркера внутри гостевого m. START сопоставляется литерально с owner.id, repoId, subject, ролью и OBJECT; pid/startToken сверяются с живым `/proc`.
- Сверка `scripts/check_no_leak.sh`: судит tracked-байты/индекс, ignored-untracked и DOTGIT hooks/info/config, не внешний WT и не Git worktree-регистрацию. Детектор и все условия переснятий 024/6, 031/4, 044/1, 056/1 остаются без изменений.
- Сверка `scripts/gitw`: сохраняет порядок 045: канон/живость → предполёт → exec; чек 5 087 вызывает настоящий `ci_klass.sh vorota` между (3) и (1). Новый WT-допуск не заменяет ни один из этих шагов.
- Существующая `fixtures/gitw_predpolet/red_predpolet_071.sh` несёт реальные push-миры и старый стаб-пак; расширяется, не заменяется. Строка `check:gitw-predpolet-family-selftest` в `registry/ci-steps.tsv` уже вызывает `bash fixtures/_krasnye_071.sh`.
- Просмотрены `contracts/`, `registry/plan.tsv`, `scripts/`, `fixtures/` и wip/071 refs; найденные старые линии 071 — предыдущие исправления предполёта, не допуск происхождения. `gh pr list` недоступен («no git remotes found»); fallback — `git branch -r` и `git log --all` по runtime/isolated/worktree. Новая форма не дублирует найденный механизм.

## v3: Frontier допуска

1. **Только существующие START, путь и OBJECT.** Минимальная цена; измеренный К-08: штатные remove/add того же пути/OBJECT проходят прежнюю модель и двигают получателя. Отклонено; ловец — адресная клетка замены регистрации.
2. **Nonce экземпляра в Git admin-каталоге + успешный prepare в прежнем внешнем учёте (выбрано).** После snapshot настоящий prepare генерирует случайные 32 байта, пишет 64 lowercase hex и LF в `runtime-prepare-071.nonce` в admin-каталоге именно этой linked-регистрации, затем атомарно добавляет JSONL-факт в существующий учёт. Цена — один файл регистрации, append и read-only resolver; нового реестра/lock lifecycle нет. Три основания: remove удаляет nonce даже при повторении admin-id; независимость от inode reuse/точности часов; `--snapshot`, START и носитель не меняются. Запись nonce или ledger не удалась — успех prepare не выдаётся. Остаток — single-uid подделка доверенных metadata; ловцы — страж записи, adversary/reviewer и CI.
3. **birth/ctime/inode `gitdir` регистрации.** Цена — stat вместо nonce; birthtime не везде доступен, inode переиспользуется, ctime зависит от ФС/точности и служебных изменений. Не даёт переносимого канона экземпляра после remove/add. Отклонено без изменения требования; ловец — реальная Git-клетка повторной регистрации, а не утверждение уникальности inode.

Land только читает происхождение и не убирает судейские WT. Prepare обслуживает
только свой прежний runtime; независимый prepare не ждёт завершения чужого.
«Завершённый убирается своим lifecycle» означает: runtime заменяется собственным
повторным prepare, isolated убирается его omp lifecycle. Это не обещание нового
сборщика мусора и не разрешение land удалять чужие каталоги.

## Инварианты

1. **Крюк**: push с покрытием refs/heads/main на канонической цели → предполёт
   ДО exec; rc 1 «gitw ПРЕДПОЛЁТ-ОТКАЗ: <именованная причина>», получатель не
   двинут; успех и каждый пропуск (пуши не-main, дерево без чек-ключей)
   печатаются именованной строкой «gitw ПРЕДПОЛЁТ: …» — молчания нет; push
   без покрытия — обмен прозрачен, семантика 045 неизменна.
2. **Грамматика покрытия main**: покрыт refspec с ЯВНЫМ dst ==
   main|refs/heads/main (`main`, `src:main`, `HEAD:main`; удаление `:main` —
   покрыт и кончается отказом «refspec не разбирается: удаление main»:
   отправляемого дерева нет); --all|--mirror; отсутствие refspec при текущей
   ветке main. Явный dst ≠ main → не покрыт (обмен прозрачен, семантика 045).
   Несудимое покрытие — механический именованный отказ fail-closed ДО
   отправки, а не вывод из защиты (критик к1 Б4): отсутствие refspec ИЛИ src
   без явного dst (токен `HEAD` и иные без `:dst`) при текущей ветке ≠ main —
   push.default (matching/upstream) может неявно отправить main; глоб `*` в
   refspec; неразбираемый флаг push → rc 1 «gitw ПРЕДПОЛЁТ-ОТКАЗ: несудимая
   конфигурация refspec: <деталь>», получатель не тронут.
3. **Чек (1)**: четыре npm-ключа исполняются на ОТПРАВЛЯЕМОМ дереве —
   временный detached worktree на tip ОТПРАВЛЯЕМОГО src (src берётся из
   refspec: `src:main` → src; без `:` — сам токен; `HEAD` → rev-parse HEAD;
   без refspec — текущая ветка; НЕ refs/heads/main и НЕ cwd чекаута —
   критик к1 Б5) под
   ${TMPDIR:-/tmp}/dev-harness-worktrees/<hash8>/, удаление до exec (порядок:
   worktree-чек (4) исполняется раньше создания собственного). rc≠0 любого
   чека → отказ с именем ключа и хвостом вывода чека. Дерево с 1–3 ключами из
   четырёх → отказ «чек-ключи не полностью»; 0 ключей → именованная строка
   пропуска (молчание запрещено), обмен продолжается. npm отсутствует →
   отказ «чек-раннер недоступен».
4. **Чек (2)**: каждый локальный тег frozen/*|done/* обязан существовать на
   цели обмена тем же объектом; отсутствует или иной sha → отказ с именем
   тега и обоими sha. ls-remote --tags не прошёл → отказ (сеть — не санкция).
5. **Чек (3)**: каждый merge subject «land: wip/<NNN>/<автор>» в диапазоне
   (вершина main на цели ls-remote … tip отправляемого src из инварианта 3): второй родитель
   обязан иметь ≥1 прогон event=pull_request, conclusion=success (GitHub API);
   прогонов нет / не success / API недоступен / цель не github без ручки →
   отказ с именем ветки и sha. Subject «land: …» вне грамматики
   wip/[0-9]{3}/ → отказ «land-субъект не разбирается».
6. **Чек (4), v3**: прежний допуск основного WT и
   refs/heads/wip/<NNN>/<автор> под ${TMPDIR:-/tmp}/dev-harness-worktrees/<hash8>/
   сохраняется без изменений. Для остальных WT допустимы только две ветви ниже.
   Неполное/нечитаемое/несогласованное происхождение → rc 1
   «gitw ПРЕДПОЛЁТ-ОТКАЗ: посторонний worktree: <путь> (ветка <ветка>)».
   Общие условия: реальный Git toplevel совпадает с WT; canonical git-common-dir
   WT буквально равен common-dir репозитория push. Путь/ветка/detached и файл
   внутри runtime сами по себе не доказательство.

   **Runtime:** успешный настоящий `pre_judge prepare` после прежних проверок
   и создания snapshot связывает факт с ЭКЗЕМПЛЯРОМ созданной Git-регистрации:
   записывает случайный nonce по выбранному Frontier и добавляет одну JSONL-запись
   `RUNTIME_PREPARE_071` в существующий внешний `S/uchet.jsonl` до успеха.
   Поля — t, repoCommonDir, subjectId, branch, object, worktree,
   registrationNonce; канон — `fixtures/gitw_predpolet/provenance_071.schema.json`
   ($defs.prepare). Branch имеет форму `wip/[0-9]{3}/[^/]+`, а допустимость
   Git проверяется настоящим `git check-ref-format "refs/heads/$branch"`:
   все ветки, принимаемые prepare в границе 172, представимы, включая не-ASCII
   и `+`; одно имя допуска не даёт. Запись — атомарный append одной строки,
   не START/RELEASE и не новый реестр; ошибка записи nonce/факта не выдаёт успех.
   Resolver проверяет последнюю запись точного canonical пути, common-dir,
   предмет, ветку, `S/runtime/NNN/safe-branch` (побайтовый tr prepare),
   detached и HEAD=записанный canonical OBJECT. Через настоящий Git
   `rev-parse --absolute-git-dir` находит актуальную linked-регистрацию
   непосредственно под `<common-dir>/worktrees/`; её файл
   `runtime-prepare-071.nonce` — не симлинк, содержит ровно 64 lowercase hex
   и LF и буквально равен registrationNonce + LF. Файл внутри runtime-корня
   не свидетельство. Отсутствие/несовпадение nonce, включая штатную замену
   регистрации remove/add на том же пути/OBJECT, даёт именованный отказ выше.
   S — locator, не санкция; он строго вне основного и проверяемого WT.
   Старый runtime без факта/nonce не усыновляется: отказ; собственный повторный
   prepare создаёт свой факт после обычных проверок без переснятия красной дельты.
   `--snapshot`, исходный START и ветка носителя не меняются.

   **Isolated omp:** внешний `<dirname(m)>/.omp-isolation-owner.json` сверяется
   с живым pid/startToken `/proc` и соответствующим START существующего
   `<session-root>/zamok/uchet.jsonl`. Алфавиты owner/start — тот же schema
   ($defs.owner/$defs.start). id owner буквально совпадает с holder,
   repoId — по конвенции 140 (basename origin без .git), предмет и роль —
   с веткой wip/NNN/{critic,adversary,reviewer,arbiter}, isolated===true,
   HEAD=OBJECT START. Раскладка `/zones/<z>/.omp/profiles/<p>/wt/<id>/m`
   только находит внешний state; одна маска пути допуска не даёт.
   Симлинк owner/ledger и state внутри гостевого или основного WT отвергаются.
   Сравнения untrusted-значений буквальные, JSON/JSONL без разделителя данных,
   каждая запись самостоятельная строка; schema проверяется стандартным
   JSON Schema engine, не вторым самописным форматом.
7. **Порядок**: (4) → (2) → (3) → (1), всё до exec; собственный временный
   worktree создаётся после (4), удаляется до exec (остаток на упавшем
   cleanup именован следующим пушем — остаточный риск).
8. **Ровно одна ручка тестов**: GITW_PREFLIGHT_071_API — полный base API
   включая owner/repo (фикстуры направляют её на локальный стаб-сервер);
   без ручки: https://api.github.com + repo из эффективной цели (конвенция
   check_ci_gate:56-62). Никаких других обходных ручек нет.
9. **Неослабление 045**: предполёт после И-5/И-7; отказы 045 (канон/живость)
   первичны; fetch/pull предполёта не несут.

## Модель угроз

ЗАЩИЩАЕТ:
- пуш красного дерева: каждый из четырёх чек-ключей — своя ветвь отказа с именем ключа, чеки идут на ОТПРАВЛЯЕМОМ дереве;
- пуш красного дерева не из main: refspec src:main и HEAD:main судятся по tip отправляемого src, а не по локальному main и не по cwd чекаута;
- задержанный или переписанный тег frozen/*|done/*: отсутствует на цели обмена или иной объект → отказ ДО отправки с именем тега и обоими sha;
- land без зелёного PR: нет прогона, не-success, зелёный прогон чужого event (push, workflow_dispatch), мёртвый API, не-github цель без ручки → отказ с именем ветки и sha;
- мусорный worktree: путь и ветка названы в отказе;
- точки с запятой и забытый ручной чеклист: отказ механический, до exec, получатель не тронут;
- деградацию чек-ключей в отправляемом дереве: один–три из четырёх → отказ «чек-ключи не полностью»;
- несудимое покрытие main: push без refspec, src без явного dst при текущей ветке ≠ main, глоб в refspec, неразбираемый флаг → именованный отказ fail-closed ДО отправки, а не вывод из защиты.
- неподтверждённое происхождение WT: внешние prepare/owner/START-факты сверяются с Git identity и OBJECT; runtime-факт связан nonce с экземпляром актуальной регистрации, штатный remove/add того же пути/OBJECT отказывается; один путь, имя ветки или runtime-маркер допуска не даёт.
НЕ ЗАЩИЩАЕТ:
- злонамеренный оператор: правка scripts/gitw, подмена env-ручек, удаление package.json из дерева (ноль ключей = именованный пропуск) — ловец check_zones/check_charter/CI пост-фактум;
- теги вне пространств frozen/*|done/* (id/*, иные) — вне слова владельца;
- push НЕ в main с явным dst ≠ main (ветки, теги): предполёт не несётся — семантика 045;
- зелёность PR-прогона по ЧУЖОМУ коммиту: спрашивается sha второго родителя из истории самого репо, подменить head_sha нельзя.
- подделку доверенного внешнего state/owner или Git metadata полномочным процессом с общим uid; ловцы — страж записи, adversary/reviewer и CI; допуск не является sandbox или криптографической подписью происхождения.

## Красные предъявления

Носитель — fixtures/gitw_predpolet/red_predpolet_071.sh (каталог ВНЕ fixtures/gitw/:
замороженный раннер 045 _krasnye_045.sh глобит fixtures/gitw/red_*.sh — новое
имя там сломало бы семью), раннер — fixtures/_krasnye_071.sh; каталог —
probe-only семья 034: маркер fixtures/gitw_predpolet/.probe-only + red_*-имя +
ни одного case_* (шард verify_antiplacebo исполняет только case_*, и его же
сверка «фикстура без барьера» требует маркер. Привязки
стабов к входам (Н-39: ручка → дефект → вход, где дефект наблюдаем) живут
ТОЛЬКО в коде батареи. Состав: честные клетки п0–п9 (п0 — предмет существует
и крюк звонит; fail-fast: отсутствие scripts/gitw_preflight_071.sh ИЛИ
молчащий крюк = rc 1 «предмет отсутствует», прочие честные клетки не
исполняются) + стаб-пак s1–s20 (батарейное мини-ядро предполёта с подсаженным
стаб обязан (а) пройти чистый мир rc 0 (диффпроба, А-308 — иначе он параноик)
и (б) ПРОЖИТЬ свой мир-нарушение — rc 0 либо отказ без именованной причины
класса: дефект наблюдаем ровно на входе, где честный код отказывается
(Н-39); отказ с правильной причиной = дефект мёртв = батарея красна
«стаб не обманут».
проверены мёртвые ветви: npm вне PATH (symlink-ферма без npm), мёртвый API
(закрытый порт), не-github цель без ручки.

Честные клетки строят toy-мир: bare-цель B1 (ручка CANONICAL), полный
harness-tree (git archive HEAD коммитится на toy-main — чеки зависимы:
scripts/next_id.sh, lib_roles.sh, config/ci_parity_exceptions.txt; живой
замер пачки: архив без них = ложная краснота), land-merge «land: wip/071/demo»
с вторым родителем P, API-стаб (python3 http.server: green/failure/empty по
head_sha), санкционированный и мусорный worktree под
${TMPDIR:-/tmp}/dev-harness-worktrees/<hash8>/.

Демаркация контрпримеров: конформное дерево = git archive HEAD (несёт все
четыре npm-ключа дословно из package.json); конформный refspec — по
git-push(1) (src[:dst], dst main|refs/heads/main); конформные теги —
refs/tags/(frozen|done)/** с sha из toy-истории; конформный worktree — ветка
wip/[0-9]{3}/[^/]+ под /dev-harness-worktrees/[0-9a-f]{8}/. Значения (имена
веток, sha, порты) случайны на прогон — инвариантность к значениям: стаб с
зашитым литералом пройти клетку не может. Валидный контрпример =
инвариантность к значениям ∧ расхождение честного и стаба на конформном входе.

### Дополнение v3

Существующий раннер и probe-only семья сохраняются; адресный слой v3 —
`fixtures/gitw_predpolet/provenance_071.py`. Старые клетки не заменяются новой
моделью. Привязки мутаций к различающим входам живут только в коде батареи.

Новые миры строятся с собственными .git и bare origin, отдельными state/TMPDIR,
настоящими gitw/preflight, pre_judge, snapshot/resolver, установочным
check_no_leak и ci_klass. Честная модель меняет только решение WT в preflight
из закреплённой базы; прочие ноги исполняются настоящими инструментами.
Модельный prepare-факт добавляется после успешного настоящего prepare;
поставленный субъект должен сам его произвести. Owner/START isolated —
управляемые внешние fixture-факты с настоящим живым pid/startToken.
Ожидаемые rc, получатель, HEAD и живость observer-процессов фиксируются
до вызова субъекта, не восстанавливаются перечитыванием его state после.

Демаркация: Git-деревья/refs по git(1), старые WT по v2, новые runtime/isolated
по инварианту 6 и единому JSON Schema; имена/OID/TMPDIR — значения мира, не
литералы разрешения. Поддерживаемые входы получаются реальным prepare и
изолированным спавном omp, отрицательные — созданием/подменой WT через Git.
Валидный контрпример = расхождение на таком входе и инвариантность к значениям.
Недоступный рантайм/закреплённая база — rc 2 NOT_IMPLEMENTED, не зелень.

## Зоны (check_zones)

ЗОНА architect: contracts/071-predpolet-gitw-push-main.md fixtures/gitw_predpolet/red_predpolet_071.sh fixtures/gitw_predpolet/.probe-only fixtures/_krasnye_071.sh
ЗОНА architect: fixtures/gitw_predpolet/provenance_071.py fixtures/gitw_predpolet/provenance_071.schema.json fixtures/gitw_predpolet/SDACHA.md fixtures/gitw_predpolet/probe_consumers_071.sh

ЗОНА implementer: scripts/gitw scripts/gitw_preflight_071.sh .github/workflows/ci.yml package.json
ЗОНА implementer: scripts/pre_judge.sh scripts/gitw_worktrees_071.py scripts/gitw_worktrees_071.schema.json

Зона implementer раздаётся ПОСЛЕ заморозки (слово владельца 2026-10-01:
реализация не в пачке архитектора).

ПЕРЕСЕЧЕНИЕ implementer: scripts/gitw — 045 implementer-зона (landed): дельта — только крюк после И-7 до И-8 (вызов соседнего gitw_preflight_071.sh, rc≠0 = выход до exec); разборы/отказы 045 байт-в-байт не трогаются, батарея fixtures/gitw/ и раннер _krasnye_045.sh остаются зелёными
ПЕРЕСЕЧЕНИЕ implementer: .github/workflows/ci.yml — 011 architect-зона (историческая заявка; прецедент 058/070): дельта — один прямой шаг `bash fixtures/_krasnye_071.sh`; новая джоба/шард-ключ не вводятся
ПЕРЕСЕЧЕНИЕ implementer: .github/workflows/ci.yml — 015 architect-зона (историческая заявка; прецедент 058/070): та же дельта одним шагом
ПЕРЕСЕЧЕНИЕ implementer: package.json — 011 architect-зона (историческая заявка; общий носитель ключей с ci.yml): дельта — один ключ check:gitw-predpolet-family-selftest, значение = команде шага (прецедент 070: check:github-token-family-selftest)
ПЕРЕСЕЧЕНИЕ implementer: package.json — 015 architect-зона (историческая заявка): та же дельта одним ключом
ПЕРЕСЕЧЕНИЕ implementer: scripts/gitw_preflight_071.sh — 087 меняется только WT-допуск; настоящий ci_klass vorota, порядок и отказы кодового хеша сохраняются.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 140 только фиксация успешного runtime prepare во внешнем учёте и nonce созданной Git-регистрации; общий resolver, detached OBJECT, исходный START и носитель не меняются.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 172 прежние публикация, внешний state, ожидание manifests, ff/verdict/archive и собственный runtime lifecycle сохраняются.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 185 установочный leak-detector сохраняется; его отказ не обходит новый producer.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 229 judgeSetup/политика и собственная judge-ветка сохраняются.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 235 ровно одно изменение: удостоверение успешного prepare (nonce регистрации + append RUNTIME_PREPARE_071); closure-допуск и его порядок не меняются.

Новые schema/helper в scripts — реализация после freeze, schema побайтово
из fixture-канона. Чужие роли и детектор не раздаются. Старые ЗОНА и
строки пересечений frozen 071/2 выше сохранены дословно; перечисленные новые пути —
единственное расширение раздачи v3. CI уже потребляет старый runner; новых
ключей/шагов нет, новый слой входит в тот же вызов.

Источники владения прочитаны из живых frozen-блобов; дословные строки:

- frozen/contracts/140/8^{commit}:contracts/140-odin-agent-na-predmet.md:
  `ЗОНА implementer: scripts/zamok_predmeta.sh scripts/pre_judge.sh .omp/extensions/spawn-guard.ts fixtures/parsing_hygiene_battery/profiles/zamok_predmeta.sh fixtures/workshop_project/odin_agent_140/process_ekrany_140.py`
- frozen/contracts/172/2^{commit}:contracts/172-predverie-sudejskoj-provodki.md:
  `ЗОНА implementer: scripts/pre_judge.sh roles/orchestrator.md .omp/agents/orchestrator.md`
- frozen/contracts/185/1^{commit}:contracts/185-pre-judge-proektnyj-rezhim.md:
  `ЗОНА implementer: scripts/pre_judge.sh`
- frozen/contracts/235/1^{commit}:contracts/235-zakryt-spawn.md:
  `ЗОНА implementer: scripts/check_closed_subject.sh scripts/lib_closed_subject.sh scripts/zamok_predmeta.sh scripts/make_task.sh scripts/spawn_agent.sh scripts/pre_judge.sh scripts/connect_project.sh .omp/extensions/spawn-guard.ts`
- frozen/contracts/229/1^{commit}:contracts/229-g1-g9-judges-policy.md:
  `ЗОНА implementer: scripts/zamok_predmeta.sh scripts/pre_judge.sh scripts/make_task.sh scripts/freeze_contract.sh scripts/profile_resolver.sh scripts/judges_policy.py config/judges-policy.json harness.project.json roles/critic.md roles/adversary.md roles/reviewer.md roles/architect.md roles/orchestrator.md .omp/agents/critic.md .omp/agents/adversary.md .omp/agents/reviewer.md .omp/agents/architect.md .omp/agents/orchestrator.md fixtures/workshop_project/odin_agent_140/ fixtures/parsing_hygiene_battery/profiles/zamok_predmeta.sh`
- frozen/contracts/087/1^{commit}:contracts/087-ci-b-klassy-izmenenij-hesh-koda.md:
  `ЗОНА implementer: scripts/ci_klass.sh scripts/ci_vesa.sh scripts/check_ci_gate.sh scripts/gitw_preflight_071.sh scripts/run_ci_lane.sh scripts/gen_ci_steps.sh scripts/verify_ci_parity.sh registry/ci-steps.tsv .github/workflows/ci.yml package.json config/ci_parity_exceptions.txt`

Это цитаты источников, не дополнительная раздача 071. Ровно такое изменение
pre_judge во всех пересечениях выше: nonce созданной регистрации и append
успешного prepare-факта по инварианту 6. scripts/zamok_predmeta.sh (140/235) не меняется и не раздаётся:
его существующие resolver/--snapshot и START остаются источниками фактов.

NABLIUDENIA_ARCHITECT.md — вне зон 071 начиная с v2.1, слово владельца 2026-10-01 (вечер) дословно: «NABLIUDENIA_ARCHITECT.md — НЕ в ЗОНА-строках architect новых контрактов, начиная с 071 v2 / 072 v2. check_staged (016) тогда сам откажет архитектору в записи — механизм уже есть. А-записи architect передаёт текстом в отчёте; номер и запись — оркестратор, учётным маршрутом, по живому дереву. Без нового кода.» Записи А-317 уже в дереве легально; прежняя заявка пересечения с 015 implementer-зоной двойного владения (landed-миграция заголовков) снята
ПЕРЕСЕЧЕНИЕ-ЗАПИСИ (арбитраж 071-кап п.3, слово владельца 2026-10-03): (а) remote.<r>.push — уточнение инварианта 2: несудимость покрытия = «effective refspec МОГ отправить main» (уточнение владельца, 9e56367): значения remote.<r>.push=…:refs/heads/main — внутри предмета по принципу инварианта 2 (несудимое покрытие — fail-closed отказ ДО отправки), хотя литерал v1 называл только push.default
ПЕРЕСЕЧЕНИЕ-ЗАПИСИ (арбитраж 071-кап п.3, слово владельца 2026-10-03): (б) heads/main — dwim-разрешимое имя (git резолвит в refs/heads/main) входит в грамматику покрытия main рядом с `main`/`refs/heads/main` (инвариант 2)
ПЕРЕСЕЧЕНИЕ-ЗАПИСИ (арбитраж 071-кап п.3, слово владельца 2026-10-03): (в) инвариант 2 «иные без :dst при текущей ветке ≠ main → отказ» согласован с уточнением владельца (9e56367): несудимость — только когда effective refspec МОГ отправить main, не любой push без :dst

РАБОТА НЕ РАЗДАЁТСЯ: fixtures/gitw/ (замороженная батарея 045 — потому семья 071 живёт в новом каталоге fixtures/gitw_predpolet/) scripts/orch_restart.sh scripts/gc_agent_branches.sh (072) roles/ (072) scripts/verify_antiplacebo.sh (030/044; новая батарея вне case_*-глоба) registry/contracts.tsv (минт 071 стоит; dual-control 023/031) .omp/ (005/002 frozen)

СДАЧА: fixtures/gitw_predpolet/SDACHA.md
ПОТРЕБИТЕЛЬ scripts/check_spec_ready.sh: bash fixtures/gitw_predpolet/probe_consumers_071.sh check_spec_ready
ПОТРЕБИТЕЛЬ fixtures/check_check_contract_ready/: bash fixtures/gitw_predpolet/probe_consumers_071.sh check_check_contract_ready
ПОТРЕБИТЕЛЬ fixtures/drill_contract_change/: bash fixtures/gitw_predpolet/probe_consumers_071.sh drill_contract_change
ПОТРЕБИТЕЛЬ scripts/spawn_agent.sh: bash fixtures/gitw_predpolet/probe_consumers_071.sh spawn_agent
замер: `cat scripts/consumers.d/*.tsv | wc -l` = 6 census scripts/consumers.d/*.tsv


## ПРОВОДКА

ПРОВОДКА:
- guard=fixtures/_krasnye_071.sh

ПРОВОДКА-ЭНФОРСМЕНТ: предмет — механический предполёт обёртки обмена, не
поведенческая норма роли; канал один — guard-РАННЕР семьи
fixtures/_krasnye_071.sh (замороженная конвенция 058:241 / 059 / 060; урок
А-313: отдельный scripts/-барьер плодил бы вторую конвенцию). Раннер создан
ЭТОЙ пачкой; его подключение — ci-шаг `bash fixtures/_krasnye_071.sh` плюс
npm-ключ check:gitw-predpolet-family-selftest (равен значению шага — четвёртая
форма правила 6 verify_ci_parity.sh), вносится РЕАЛИЗАЦИОННОЙ пачкой вместе
с крюком в scripts/gitw и scripts/gitw_preflight_071.sh; до этого г2
check_provodka («guard не подключён») красен ПО УМЫСЛУ до предмета —
прецедент 058:347 «красен по умыслу до предмета»; freeze_contract.sh
check_provodka не вызывает, связывающий прогон живёт в done_contract.sh
(шаг 6). Раннер — инструмент крёстной предъявки судьям каждого круга.
Норм-строк ролей контракт не вводит (roles/ — зона 072).

### v3: Проводка

Дополнение v3: прежний CI-раннер уже подключён и вызывает старую батарею
и новый поведенческий слой; production — прежний крюк gitw и его WT-ветвь.
Новых норм роли, CI-ключей/шагов и каналов нет.


## Приёмка (сценарии; грамматика 050)

- Прогон батареи целиком (долгий замер ~107 с — вне буллет-пробы гейта 036 с его таймаутом 60 с, дефуз А-312 по прецеденту 067: первый токен — слово, не команда): `bash fixtures/_krasnye_071.sh`
  - А1 (до реализации). дано: нечиненое дерево (gitw без крюка, файла
    gitw_preflight_071.sh нет); когда: команда; тогда: rc 1, stderr
    «ОТКАЗ: п0: предмет отсутствует …», stdout «стаб-пак: 20/20 поймано,
    диффпроба 20/20». Честные клетки после п0 не исполняются.
  - А2 (после реализации). дано: дерево с реализацией; когда: та же команда;
    тогда: rc 0, «честные клетки: N/N зелёные; стаб-пак 20/20 + дифф 20/20».
    Негативные пары — внутри батареи, обе стороны обязаны наблюдаться в каждом
    прогоне: «каждый стаб умирает на своей клетке (именованный отказ класса)»,
    тот же стаб проходит чистый мир.
- **А3 (сценарий; свойство: красный чек не уезжает).** дано: toy-main с
  roles/orchestrator.md 60000 байт (замер пачки: ceilings краснеет); когда:
  `GITW=<toy-gitw> gitw push origin main` из toy-чекаута; тогда: rc 1
  «gitw ПРЕДПОЛЁТ-ОТКАЗ: чек красный: check:ceilings», bare-цель НЕ двинулась.
  Паре: nabludenia (заголовок ОТКРЫТО без адреса — замер: FAIL Н-1), ids
  (plans/071-a.md + plans/071-b.md — замер: «номер 71 назначен рукой»),
  ci-parity (шаг в ci.yml без npm-ключа). Негативная пара «cwd ≠ отправляемое
  дерево» — внутри батареи.
- **А4 (сценарий; свойство: тег не на origin).** дано: локальный тег
  frozen/contracts/099/1, на цели его нет; когда: push origin main; тогда:
  rc 1 «локальный тег не на origin: frozen/contracts/099/1», цель не двинута.
  Пары: тот же тег на цели с ДРУГИМ sha → rc 1; done-тег
  отсутствует → rc 1; теги синхронны → push проходит (п1).
- **А5 (сценарий; свойство: land без зелёного PR).** дано: merge «land:
  wip/071/demo», P = ^2, API-стаб: прогонов 0 → rc 1 «land без зелёного
  PR-CI: wip/071/demo (<P>)»; conclusion=failure → rc 1; success → push
  проходит (п1); зелёный success с event ≠ pull_request (push) → rc 1 тот же
  отказ (п.3 слова владельца различим — критик к1 Б6); API-порт закрыт →
  rc 1 «PR-CI не сверяем»; цель не github и ручки нет → rc 1 «цель не github».
- **А6 (сценарий; свойство: мусорный worktree).** дано: worktree detached на
  пути вне санкционированного корня; когда: push origin main; тогда: rc 1
  «посторонний worktree: <путь> (ветка detached)», цель не двинута. Пары:
  ветка не-wip под санкционированным корнем → rc 1; санкционированный
  wip/<NNN>/<автор> под <hash8>/ → push проходит (п1); путь-подстрока
  «dev-harness-worktrees…» вне корня → rc 1.
- **А7 (сценарий; свойство: грамматика покрытия и мёртвые ветви).** дано:
  `push origin refs/heads/main` при мусорном worktree → rc 1; `push origin
  main:refs/heads/wip/x` → rc 0 и строк ПРЕДПОЛЁТ нет; refspec с глобом →
  rc 1 «refspec не разбирается»; npm вне PATH → rc 1 «чек-раннер
  недоступен: npm» (symlink-ферма); дерево с 2 ключами из 4 → rc 1
  «чек-ключи не полностью».
- **А7б (сценарий; свойство: несудимая конфигурация refspec = механический
  отказ, не вывод из защиты — критик к1 Б4).** дано: локальный main красный
  (жир 60000 байт) и впереди цели, текущая ветка wip/071/demo, в конфиге
  toy-репо push.default=matching (git отправил бы main без явного refspec);
  когда: `push origin` без refspec; тогда: rc 1 «несудимая конфигурация
  refspec», bare-цель НЕ двинулась (прозрачная реализация двинула бы —
  клетка ловит движением получателя). Паре: `push origin HEAD` при текущей
  ветке ≠ main → тот же отказ; `push origin` без refspec при текущей ветке
  main → предполёт несётся (п1 — покрытие не сужено).
- **А8 (правило; свойство: пачка архитектора на своих гейтах).** дано:
  дерево пачки; когда: npm run check:ceilings, check:ids, check:ci-parity,
  check:nabludenia, затем bash scripts/check_precision_gate.sh .
  contracts/071-predpolet-gitw-push-main.md и bash
  scripts/check_threat_model.sh . contracts/071-predpolet-gitw-push-main.md;
  тогда: все rc 0 (грамматики 043/041 судятся живым прогоном ДО круга
  критика — круг к1 Б2/Б3; контракт — черновик с разделом «Незаполненные
  требования», npm-ключей/шагов пачка не добавляет, А-запись несёт адрес).
- **А9 (сценарий; свойство: чеки идут по ОТПРАВЛЯЕМОМУ src, не по main —
  критик к1 Б5).** дано: main зелёный и синхронен с целью, ветка
  wip/071/cand = main + красный check:ceilings (жир 60000 байт); когда:
  `push origin wip/071/cand:main`; тогда: rc 1 «gitw ПРЕДПОЛЁТ-ОТКАЗ: чек
  красный: check:ceilings», bare-цель НЕ двинулась (реализация, проверяющая
  refs/heads/main, проходит и двигает цель — клетка различает). Паре:
  `push origin HEAD:main` при текущей ветке wip/071/cand → тот же отказ
  (src = HEAD); зелёная пара: wip/071/cand с зелёным деревом → rc 0 и цель
  на tip candidate.

## v3: Приёмка допуска

Исторические А1–А9 выше сохранены дословно; они описывают введение 071/2.
Ниже — добавочная дельта к уже поставленному предполёту, не замена его отказов.

- Дано: база v2 без нового допуска; когда: `bash fixtures/_krasnye_071.sh`;
  тогда: rc 1 по новым положительным runtime/isolated/overlap-входам;
  старые отказы не превращаются в разрешения. После реализации та же
  команда → rc 0: старый пакет и адресный слой зелёные.
- Дано: закреплённая честная модель; когда:
  `bash fixtures/_krasnye_071.sh --model`; тогда: rc 0, RED=0.
  Дано: адресные мутации; когда: `bash fixtures/_krasnye_071.sh --stabs`;
  тогда: rc 0, RED=0, каждая мутация различена собственным входом и
  честным соседом. Нулевая выборка — отказ.
- Дано: runtime настоящего prepare и isolated судьи с подтверждённым
  происхождением; когда: адресный слой
  `python3 fixtures/gitw_predpolet/provenance_071.py --repo .`;
  тогда после реализации rc 0: main опубликован, каждый WT и его OBJECT
  остаются, observer продолжает жить. Независимые prepare создают свои WT
  при уже живом observer другого предмета. Негативная пара той же команды:
  произвольный detached, чужой common-dir, неверный OBJECT, отсутствующее
  подтверждение, бесхозный check-WT и wip вне WTROOT дают rc 1 предполёта
  с именем WT и неподвижным получателем; сама батарея на честных отказах rc 0.
- Дано: настоящий prepare любой допустимой ветки в границе 172, включая
  `+`, Unicode и прочие Git-символы; когда: тот же адресный слой; тогда после
  реализации rc 0 с receiver_advanced=True. Пара: недопустимая Git-ветка
  или ветка вне формы prepare не даёт допуска, реальный prepare отказывает rc 1.
- Дано: успешный prepare; затем настоящий `git worktree remove --force`
  и `git worktree add --detach` того же пути/OBJECT без правки учёта;
  когда: тот же адресный слой; тогда rc 0 батареи с rc 1 предполёта,
  «посторонний worktree:», receiver_advanced=False. Честный сосед — исходный
  runtime того же prepare: rc 0 предполёта и receiver_advanced=True.
  Отдельно проверяются несовпадение nonce и маркер из записываемого runtime.
- Дано: допущенный runtime плюс нарушение отдельной оставшейся ноги;
  когда: тот же адресный слой; тогда после реализации rc 0 с наблюдённым
  отказом каждой ноги по отдельности: frozen/done-теги, land PR-CI,
  ci_klass vorota и npm-чеки не обходятся новым допуском.
- Дано: leak после первого snapshot при живом runtime; когда: тот же слой;
  тогда после реализации rc 0 с настоящим отказом prepare
  CHECK_NO_LEAK_KRASEN, без переснятия и удаления runtime.
- Дано: кандидат архитектора; когда:
  `bash scripts/check_precision_gate.sh . contracts/071-predpolet-gitw-push-main.md`,
  `bash scripts/check_provodka.sh --grammar . contracts/071-predpolet-gitw-push-main.md`,
  `bash scripts/check_consumers.sh . contracts/071-predpolet-gitw-push-main.md`;
  тогда rc 0 каждый. До critic автор последовательно предъявляет
  `bash scripts/pre_critic.sh --repo . contracts/071-predpolet-gitw-push-main.md`
  и `bash scripts/check_sdacha.sh . contracts/071-predpolet-gitw-push-main.md --run` rc 0.
- Дано: реализация и существующая CI-проводка; когда:
  `bash scripts/check_provodka.sh . contracts/071-predpolet-gitw-push-main.md`;
  тогда rc 0 до done; CI на точном кодовом дереве обязателен.

ПРЕДПОСЫЛКИ:
- setting Linux /proc и Python 3 с jsonschema 4.26.0 на станции и CI; git/bash/npm/node/jq/curl уже нужны семье 071. Новых secrets, variables, environments и настроек GitHub нет.

## Остаточный риск (назван прямо)

- Упавший cleanup временного worktree оставляет каталог под санкционированным
  корнем с detached-веткой — следующий push откажет именованно (ветка не
  wip) и назовёт путь; авто-чистка не заводится (tmp-reap по возрасту).
- 0 ключей check:* в дереве = именованный пропуск (045-toy-миры); злонамеренно
  деградировавшее дерево предполёт не судит — ловец check_zones/CI.
- Ручка GITW_PREFLIGHT_071_API — тестовый шов: оператор, подменивший её на
  свой «зелёный» сервер, обходит чек (3); вне угрозы «руки ошиблись», ловец —
  владелец (та же цена, что у GIT_EXCHANGE_GUARD_CANONICAL, граница-4 из 045).
- **F4-1..F4-4 — значение arity-2 опции push ДО remote: принятый остаточный
  риск (слово владельца 2026-10-03).** Формы `push -o x origin`, `push
  --receive-pack <v> origin`, `push -o --repo origin main` (арбитраж 071-кап
  verdicts/arbitration/071-kap-krugov.md, замер 2: c19/c21/c36/c40): цикл цели
  И-4а 045 читает значение опции как имя remote, И-4б exec'ает настоящий git
  (scripts/gitw:395) до И-7 — ни канон-суждение 045, ни крюк 071 не исполняются
  ни строкой; живой укус уже измерен арбитражем (замер 3): `gitw push -o x
  evil main` → rc 0, двинут НЕКАНОНИЧЕСКИЙ bare. Это дефект замороженного 045
  (арбитраж 071-кап, «Вопрос владельцу» п.1), не 071. Реактивация (045 v2 —
  arity опций со значением в цикле И-4а, ЛИБО 071 v+1 с ПЕРЕСЕЧЕНИЕМ,
  допускающим правку цикла) — только по живому укусу, не по выдуманной атаке;
  до того — принятый остаточный риск.

## Незаполненные требования:
- реализация ПОСЛЕ заморозки implementer'ом (слово владельца 2026-10-01: реализация не в пачке архитектора); красные предъявлены прогоном на нечиненом дереве ДО круга критика (транскрипт в докладе архитектора).
- до done 071 предпуш-чеки живых пушей остаются РУКАМИ: слово владельца (HANDOFF 2026-10-01) «ПЯТЬ ЧЕКОВ — руками до done 071»; батарея и вердикты не заменяют ручной чеклист и не разрешают пользоваться отсутствующим предполётом (совет критика к1 п2).

Реализация после заморозки implementer, независимый суд и CI точного кода —
не исполнены авторской моделью. До них новый допуск production не объявлен.

## v3: Остаточный риск

Полномочный писатель внешнего state/owner и Git metadata разделяет uid:
допуск не sandbox и не криптографическое свидетельство. Ловцы — страж записи,
adversary/reviewer и CI; DOTGIT, ignored/index и запреты переснятия сохранены.
