# СДАЧА 254 — красная пачка Б2 Reviewer254c

Только fixtures; frozen-контракт и production не меняются. Production OBJECT=14810ec1b355debcb70af6dbf77df2a1a669a508: ошибочный other-x при source 0744/0645 обязан краснить только новые клетки 45/46; прежние 1–44 и канонический сосед 47 зелёные. Это ДО-состояние Б2, не accept продукта. verify.py сохраняет сырой вывод в evidence.txt, включая режим каждого адресата; check_sdacha — evidence-sdacha.txt. Разделы прежних сдач ниже исторические, не текущие счётчики.

## Двери

- Model · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --stabs · 0 · 0
- Production-before-B2 · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . · 1 · 1
- Installation-before-B2 · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --installation · 1 · 1
- Catalog · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --sintaksis · 0 · 0
- LiveWithoutEnv · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --live · 2 · 2
- Ceilings · bash scripts/check_ceilings.sh · 0 · 0
- Hygiene041 · bash fixtures/workshop_project/stend_avto_254/hygiene.sh · 0 · 0
- Context · fixtures/workshop_project/stend_avto_254/context.py · 0 · 0
- Consumer · bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md · 0 · 0
- Production-slot-mutant · fixtures/workshop_project/stend_avto_254/regressions.py . · 0 · 0

## Карта классов

- К-01 · чисто · вход: исполняемые двери выше, полные трубы evidence.txt/evidence-sdacha.txt · - · -
- К-02 · чисто · вход: только два блока задания, R-0890/R-0893/R-0905, продукт/станция не правятся · - · -
- К-03 · чисто · вход: Существующее; повторное использование browser live.cjs, шва И7, Docker inspect/pg_dump/inotifywait · - · -
- К-04 · чисто · вход: прежние зоны/frozen пересечения context.json/context.py без расширения · - · -
- К-05 · чисто · вход: --live ведёт в promotion.cjs, два reconcile, до/после deployment/DB/preview, независимый счётчик; без среды rc2 · - · -
- К-06 · чисто · вход: rc2 без live-среды не выдаётся за измерение; NEEDS_ENV отдельная предметная ветвь модели · - · -
- К-07 · чисто · вход: source-failed требует attempt, прочие state пути побайтно прежние; skip остаётся зелёным · - · -
- К-08 · чисто · вход: MUTATIONS, включая save attempt → pass на success и каждом фазовом RED/NEEDS_ENV; SOURCE_FAILED без attempt и с checkpoint/preview изменениями · - · -
- К-09 · чисто · вход: исходные Git main/first-parent/backlog/concurrent/retry клетки сохранены · - · -
- К-10 · чисто · вход: счёт/порядок внешних атомарных публикаций, точная пара, Docker inspect/DB digest до/после; promotion_test.cjs · - · -
- К-11 · чисто · вход: before-state в памяти до reconcile; inotify живёт в родителе, flush-fence дренирует события · - · -
- К-12 · чисто · вход: --sintaksis проверяет все cjs, Python AST, validate_std, JSON Schema, systemd-analyze; hygiene041 · - · -
- К-13 · чисто · вход: секрет-канарейка в state/output; live закрытые строки, pg_dump только в памяти, evidence содержит digest вместо DB/upstream содержимого · - · -
- К-14 · чисто · вход: equivalent-json/duplicate-key/newline сохранены; live oracle принимает перестановку ключей/атомарную запись gate · - · -
- К-15 · чисто · вход: --catalog считает CASES/MUTATIONS из кода, live oracle печатает собственные связи · - · -
- К-16 · чисто · вход: отдельный операторский disposable candidate, не legacy :18080, без воздействия на F0; согласование до enable · - · -
- К-17 · н/п · вход: host automation вне продуктовой модели; frozen контекст не меняется · - · -

## Дельта

- К-07 · клетка · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --stabs · 0 · 0
- К-05 · канон/инструмент · fixtures/workshop_project/stend_avto_254/promotion_test.cjs · 0 · 0
- К-10 · канон/инструмент · fixtures/workshop_project/stend_avto_254/promotion_test.cjs · 0 · 0

## Закрытие блоков и демаркация

Блок 1: И5, reference и judge согласованы. SOURCE_FAILED обязательно пишет приватный attempt; запрещённые state пути сравниваются отдельно, active/DB/публикации — независимо. Фазовые attempt проверяются на закрытые поля/причину/rc/UTC/0600. Стабы удаления attempt умирают на своих входах, не на skip. `source-no-attempt`, `source-checkpoint-write`, `source-preview-write` адресуют класс шире единственного примера критика. Снятие/граница непригодны: обязательство И5 сохраняется. Канон JSON даёт формат, но не факт записи/неизменности; минимальная клетка эффекта необходима.

Блок 2: новая команда --live запускает promotion.cjs, а не один browser. Использованы настоящие инструменты Docker inspect, PG18 pg_dump, inotifywait и настоящий reconcile И7; browser live.cjs сохранён и вызывается перед передачей успешного home реальному сборщику. Оракул хранит прежнее состояние в памяти. promotion_test.cjs проверяет только логику оценки свидетельств, не симулирует Docker/browser и не объявляется live-доказательством. Удалённый reconcile/отсутствующие события/отсутствующее DB-свидетельство не могут дать зелёный результат оценки; разные publication count либо red DB state различимы при тех же browser ответах. Честный сосед меняет порядок ключей и способ атомарной записи gate. Без реального контура сама --live обязана вернуть rc2.

Конформная live-среда: доверенный приватный операторский config, отдельный quiescent synthetic PG18/Docker/Caddy контур, operator-owned main checkout histories, два валидных config И7 с одним stateDir и publication URL, реальные adapters (не fixtures), отдельные upstream/candidate адреса. RED target действительно ломает выбранную фазу, green target действительно pending; оба происходят из first-parent main. Значения SHA/путей/аккаунта произвольны в этой грамматике. Нарушение предпосылки — не честный контроль и не разрешение на F0.

## Живой шов

`B --live --config ABS_JSON` принимает отдельный приватный операторский JSON (не production schema И7):

```
{
  "candidate": true, "disposable": true,
  "reconcile": "/absolute/repo/ops/server/user/stend-avto",
  "redConfig": "/private/red.json", "greenConfig": "/private/green.json",
  "redReason": "HOME_FAILED",
  "back": "<green back SHA40>", "mob": "<green mob SHA40>",
  "previewUrl": "https://candidate-web.example.test",
  "apiUrl": "https://candidate-api.example.test",
  "oldPreviewUrl": "https://disposable-active.example.test",
  "oldApiUrl": "https://disposable-active-api.example.test",
  "upstreamFile": "/private/caddy/upstream.caddy",
  "oldContainers": ["disposable-old-api", "disposable-old-pg"],
  "greenContainers": ["disposable-new-api", "disposable-new-pg"],
  "oldDbContainer": "disposable-old-pg", "greenDbContainer": "disposable-new-pg",
  "oldDbUser": "synthetic", "oldDbName": "synthetic",
  "email": "synthetic@example.test", "secretFile": "/private/password",
  "mobileRoot": "/absolute/mobile", "chromium": "/absolute/chromium",
  "evidenceDir": "/private/measurement"
}
```

Оператор готовит оба main/origin и принятый checkpoint вне живого F0; redConfig/greenConfig отличаются checkout/adapter выбранных реальных целей, не фиктивным failure-switch. Нельзя использовать общий со старым F0 volume/network/порт или его юниты. Старый и новый PG имеют одинаковые имя БД/роль в отдельных контейнерах. Контур на время пробы не получает посторонних записей: pg_dump с фиксированным --restrict-key даёт сравнимые логические байты. PostgreSQL/health/version/Docker недоступны — измерение невозможно, не успех.

upstreamFile — окончательный файл upstream именно проверяемого disposable Caddy. Promotion публикует его атомарным rename; preview.json — также атомарно. Это наблюдаемая граница публикации, а не число CLI reload-вызовов без изменения upstream. inotifywait наблюдает окончательные пути до reconcile. MOVED_TO разных rename несут разные kernel cookies и не схлопываются; прямые записи конечных файлов отвергаются, поскольку CLOSE_WRITE может схлопываться и не доказывает точный счёт. Ошибка/overflow watcher или недостижимый flush-fence → rc2. Порядок: успешный независимый browser → gate → ровно один upstream rename → ровно один preview rename; прочие операции над этими путями не принимаются.

Реальный adapter прозрачно вызывается временным executable-wrapper. На RED wrapper ничего не подменяет: ожидается реальный фазовый отказ. На GREEN после успешного home реального adapter wrapper запускает прежний live.cjs против candidate URL, проверяет version.json/anonymous/wrong-password/login→f0-w01, затем разрешает продолжение. Пропущенный home не даёт gate и отвергается счётчиком. Version export несёт /__stend/version.json с выбранной парой. Проверяется затем версия уже опубликованного URL из greenConfig, checkpoint и preview. Browser storage свежий; пароль не передаётся argv. В evidence — screenshots, browser measurement.json и promotion.json с rc, точной парой, вызовами, порядком событий, deployment metadata и DB/preview/upstream fingerprints.

## Команды автора и граница результата

`VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B fixtures/workshop_project/stend_avto_254/verify.py` сохраняет evidence.txt. `verify.py --red-cases` дописывает отдельные rc прежних красных production-клеток (после исправления ожидается rc0); `verify.py --sdacha` сохраняет evidence-sdacha.txt. Исторический production af5de61dd до исправления давал rc1; на 217a0750f ожидается rc0. --installation проверяет одноразовые адресаты, не живую установку. --live без среды остаётся rc2; реальный Docker/browser и включение не выдаются за выполненные. --grammar требуется rc0; полный done-гейт не заявлен этим листом.

## Рефлексия процесса

Наблюдение для общего main-журнала без самовольной нумерации/правки в wip: локальная копия стартовала detached не на назначенном tip, хотя прежний tip был доступен объектом. Раздача явно дала недеструктивный switch -C и разрешила абсолютные пути в pwd. Цена: переключение локальной ветки, отказ относительной записи и отказы невидимых якорей. Класс: инструменты/изоляция. Закрыто явной веткой wip/254/architect-c, абсолютными путями своей копии и чтением точных диапазонов перед edit. WORKTREE доставки и другие деревья не менялись. Запись А-NNN — только через Main в main.

## Дельта Adversary254b

Существующее: World/fixture adapter уже наблюдали active и отдельную БД; regressions.py исполнял save, production adapter и CLI. Прежняя checkpoint-failed создавала checkpoint.tmp ДО запуска и после preflight уже не измеряла откат после promote. Frozen И3/И5 сохраняются побайтно; обещание — прежние release-байты при отказе любой последующей записи, наблюдение — CLI rc/закрытая причина, active/preview/checkpoint/upstream в памяти до субъекта.

Точки записи production после promote: save(preview.json), save(checkpoint.json), write_attempt(attempt.json) при успехе; обработчики отказов также пишут attempt и могут восстанавливать preview. WRITE_FAILURES задаёт три места записи. Для каждого есть постоянный tmp-каталог до CLI и динамический tmp-каталог, создаваемый fixture adapter ТОЛЬКО после успешного promote; последнее обходит любой предварительный доступ к пути. Ошибка обязана вернуть rc1 PROMOTE_FAILED и сохранить все четыре свидетеля побайтно. Статический checkpoint-failed сохранён, а не переименован. Если заблокирована запись attempt, невозможный receipt не требуется; причины и release-неизменность по-прежнему проверяются. publication-success без отказа продвигает active/preview/checkpoint на выбранную пару и upstream.

Референс — только синтетический контроль: preflight трёх временных путей, компенсационный promote принятой пары через тот же доверенный протокол, restore_bytes приватных файлов. Fixture adapter хранит старые байты при первом promote и восстанавливает их при promote старой пары; это свидетель эффекта, не implementation Docker/Caddy. Единственный способ production-компенсации не предписан. Удалён checkpoint-no-reservation: отсутствие preflight при работающей компенсации само по себе больше не дефект. Вместо него no-restore-preview красен именно на позднем checkpoint-отказе (PROMOTE_FAILED_CHANGED_PREVIEW), no-restore-checkpoint — на позднем attempt-отказе, no-promote-compensation — на позднем preview-отказе. Их общий честный сосед publication-success зелён.

candidate-slot-collision предъявляет обе пары back=format(i,'040x'), mob='b'*40 при i=113/184: оба порта должны различаться, либо выдача явно отказывает с непустой именованной причиной. Молчаливое совпадение не принимается. colliding-slots адресован только этому входу; candidate-repeat остаётся зелёным. Это адресная проверка найденной коллизии, не доказательство инъективности конечного диапазона портов для всех SHA.

station-ports-mismatch проверяет неявные 443/80 и явные эквивалентные URL с объявленными 1234/1235; station-ports-match принимает те же URL с объявленными 443/80. ignore-default-url-ports красен на первом и зелён на втором. Оракул ожидаемых портов — фиксированный HTTP/HTTPS канон, не повтор production-вычисления.

JSON Schema не доказывает транзакционный эффект, коллизию вычисленных портов и согласование URL с отдельными полями; снятие/граница не закрывают названные обязательства. Поэтому ремонт сделан клетками существующих швов. Новых live-стабов нет. catalog и red_stend_avto_254.sh получают счёт непосредственно из CASES/MUTATIONS/ADAPTER_MUTATIONS; context.py не хранит числа клеток и повторно подтверждает прежний frozen census.

Исторические результаты Architect254f (CELLS/STABS до расширения) остаются в 6fd850a:fixtures/workshop_project/stend_avto_254/SDACHA.md и evidence.txt; Architect254g — в af5de61dd тех же путей. До исправления: Architect254h на af5de61dd получил B --repo . rc1, CELLS 40 FAILURES 7; полные причины и отдельные rc сохранены в 8446d26d0:fixtures/workshop_project/stend_avto_254/evidence.txt. Ниже ИСТОРИЧЕСКАЯ батарея после исправления production 217a0750f; текущий Б1 — в следующем разделе.

| Команда | rc | Наблюдение |
|---|---:|---|
| B --model | 0 | CELLS 40 FAILURES 0 |
| B --stabs | 0 | STABS 39 ZHIVYH 0; каждый NAMED_RED/HONEST_NEIGHBOR true; LIVE_ORACLE_STABS 13 ZHIVYH 0 |
| B --catalog | 0 | CELLS 40 STABS 39 |
| B --sintaksis | 0 | SYNTAX 0 |
| B --installation | 0 | INSTALL_FILES 15 FAILURES 0 |
| context.py | 0 | FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0 |
| B --repo . | 0 | CELLS 40 FAILURES 0 |
| B --live | 2 | NEEDS_ENV: CANDIDATE_MEASUREMENT |
| check_threat_model.sh . contracts/254-stend-avto.md | 0 | секция валидна |
| check_spec_ready.sh . contracts/254-stend-avto.md | 0 | OK |

До исправления красными были production-клетки: promote-preview-failed; promote-attempt-failed; post-promote-preview-failed; post-promote-checkpoint-failed; post-promote-attempt-failed; candidate-slot-collision; station-ports-mismatch. После исправления все они зелёные; текущие отдельные rc и честные соседи — evidence.txt. checkpoint-failed, publication-success, candidate-repeat, station-ports-match и остальные прежние клетки production также зелёные. Клетки и стабы сохранены без ослабления.

Проверки исполняются последовательно, соло, в env -i: PATH станции, HOME=<pwd>/tmp/h, TMPDIR=<pwd>/tmp/t, LANG=C.UTF-8, pinned shellcheck 0.11.0, SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=2700. Синтетика не разрешает включение и не доказывает живой Caddy/HTTP. Изменений вне зоны fixtures нет.

Рефлексия для общего main-журнала, без А-номера/записи в wip: предполётная проверка одного tmp-пути сделала прежнюю клетку отката пусто-зелёной, и mutate «убрать restore» выжил. Цена — второй adversary FAIL и повторный ремонт батареи. Класс — конструкция проверки (ошибка внедрялась до эффекта вместо после него). Закрыто параметризацией всех найденных post-promote записей, динамическим отказом только после внешнего promote и отдельными мутациями локального/внешнего восстановления; поздние клетки требуют свидетель promote, поэтому preflight не маскирует проверку. Общий журнал вне зоны не меняется.

Рефлексия Architect254i для общего main-журнала, без А-номера/записи в wip: после ремонта production исторический rc1 в исполняемой двери и генераторе evidence стал ложным отказом сдачи. Цена — отдельный исправительный вызов. Класс — процедура актуализации свидетельств после red→green. Закрыто восстановлением post-fix rc0 в листе и генераторе при сохранении всех клеток/стабов; прежние красные результаты закреплены историческим commit, текущие evidence пересняты штатным verify.py. Общий журнал вне зоны не меняется.

## Дельта Reviewer254b — историческая красная пачка Б1

Существующее: World даёт независимые main/origin и сохранённую пару; installation уже проверяет байты всех адресатов и порчу каждого отдельно. regressions.stage наблюдает команды настоящего adapter, но не предъявлял upstream опубликованной коллизии. Обещание frozen И6/И7 — поставленная дверь реально запускает доверенный executable с приватными параметрами; И3 — чужой опубликованный слот не занят до Compose up.

Новые клетки по порядку CASES:

| № | клетка | наблюдение |
|---:|---|---|
| 41 | published-slot-collision | два разных SHA-target с коллизией настоящего диапазона 20000; upstream старой identity; stage даёт STAGE_FAILED до любой внешней команды |
| 42 | published-slot-repeat | та же опубликованная identity разрешает повторный stage и Compose up; upstream побайтно прежний |
| 43 | installed-executables | свежая установка, x владельца у adapter из образца и service entry; публичный reconcile достигает внешней границы build |
| 44 | installed-deploy-environment | чистая среда службы, доставка из установленного unit/EnvironmentFile либо config; тот же шов достигает build, а не NEEDS_ENV |

Новые стабы: adapter-no-slot-check (№33 в каталоге стабов) → 41 красен / 42 зелён; installed-adapter-no-exec (№41) → 43 красен / 44 зелён; installed-no-deploy-delivery (№42) → 44 красен / 43 зелён. Привязка только в коде таблиц; числа клеток и стабов вычисляет --catalog. Production-мутация удаляет вызов check_published_slot в отдельной временной копии adapter, не в ops; краснит 41 причинами PUBLISHED_SLOT_COLLISION_ACCEPTED,COMPOSE_BEFORE_SLOT_REFUSAL, сосед 42 зелён.

В клетке 43 STEND_AVTO_DEPLOY задан явно, чтобы отсутствие доставки не маскировало x. Только в клетке 44 disposable adapter получает x, чтобы прежний дефект прав не маскировал доставку. Приватные файлы подготовлены по установленному deploy-образцу в синтетическом HOME; Environment=/EnvironmentFile= не предписаны как единственный способ (готовятся также stend/deploy.json и stend/config/deploy.json для config-based загрузки). EnvironmentFile берётся из поставленного *.example, его содержимое не выдумывается. Честные Environment= и EnvironmentFile= контролируются отдельно. $HOME в systemd Environment не раскрывается как shell-переменная.

Результат — именованный RED: BUILD_FAILED и независимый внешний свидетель первого build-checkout; все discovery/fetch/history остаются настоящим Git. Перехват checkout не даёт выполнить настоящую сборку или тронуть чужой checkout. Два production-отказа NEEDS_ENV считаются предметной краснотой новых клеток, не блокером среды батареи. Прежние release/DB/preview/checkpoint байты захвачены в памяти до субъекта и сравниваются отдельно. Node/Python-пробы, вызываемые через интерпретатор, не требуют x; adapter и service entry требуют. Это не --live и не доказательство Docker/browser.

Побайтный канон service сохраняет все прежние строки, допуская только дополнительные строки Environment=/EnvironmentFile=: их эффект проверяется исполнением установленного шва. Таймер, schema, инвентарь, порча каждого файла и прежние клетки/стабы сохранены. Синтаксис произвольных systemd-конструкций этим INI-reader не обещан; предмет — доверенный канонический юнит и поставленные env-примеры, не гард чужого формата.

| Команда | rc | текущие счётчики |
|---|---:|---|
| B --model | 0 | CELLS 44 FAILURES 0 |
| B --stabs | 0 | CELLS 44 FAILURES 0; STABS 42 ZHIVYH 0; LIVE_ORACLE_STABS 13 ZHIVYH 0 |
| B --catalog | 0 | CELLS 44 STABS 42 |
| B --sintaksis | 0 | SYNTAX 0 |
| B --repo . | 1 | CELLS 44 FAILURES 2: только 43,44 |
| B --installation | 1 | INSTALL_FILES 15 CELLS 2 FAILURES 2: только 43,44 |
| context.py | 0 | FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0 |
| regressions.py . | 0 | production adapter-no-slot-check: honest control true, named red true, honest neighbour true |

Полный сырой вывод режимов — evidence.txt. Среда: TMPDIR=/tmp/dev-harness-verify/arch254b1/t, PYTHONDONTWRITEBYTECODE=1, pinned shellcheck 0.11.0, абсолютный cwd своей копии; install-world сам создаёт чистый env и HOME. До/после здесь — production OBJECT против честной синтетической модели, НЕ исправленный production. После реализации нужно вернуть post-fix rc0 дверям Production/Installation и verify.py; не объявлять текущие ожидаемые rc1 зелёным продуктом.

С1/С2 не добавлены: Б1 и production-мутант адресованы исполняемыми швами; семантику свободной README-прозы не подменяем самописным ключесловным оракулом, продуктовый mobile build вне этой красной пачки. Настоящая --live без среды остаётся rc2, включение и станционные юниты не выполнялись.

Рефлексия Architect254k для общего main-журнала (без номера и правки журнала в wip): sha256-инвентарь установки принимал побайтно честный, но неисполняемый adapter; старый skip/fixture adapter не проходил через поставленный executable и среду службы. Цена — FAIL Reviewer254b и ремонт батареи после заморозки. Класс — конструкция приёмки (проверялись байты вместо runtime-доставки). Закрыто отдельными installed I7-клетками с ортогональными контролями x/ENV и мутантами. Дополнительно одна fact-команда с cwd=null была отклонена Н-85 до выполнения; маршрут абсолютного cwd уже предписан заданием, о срабатывании сообщено Main.

## Дельта Reviewer254c — Б2

Существующее: installed I7-клетки 43/44, независимые Git-миры World, перехват только build-checkout, opt-in адресаты и EnvironmentFile-сосед сохранены. Обещание И6/И7 — owner-x источника определяет 755/644, поставленный adapter действительно достигает build. Production и frozen-обязательства не меняются; доказательство поведенческое: stat каждого результата, байты и публичный reconcile, не поиск строки предиката.

| № | клетка | источник → результат честной модели |
|---:|---|---|
| 45 | installed-source-owner-only | adapter 0744 → 0755, образец 0644 → 0644; build достигнут |
| 46 | installed-source-other-only | adapter 0755 → 0755, образец 0645 → 0644; build достигнут |
| 47 | installed-source-canonical | adapter 0755 → 0755, образец 0644 → 0644; build достигнут |

Адресные стабы №43 installed-exec-predicate-other и №44 installed-exec-predicate-other-nonexec реализуют один дефект other-x и предъявлены отдельно клеткам 45/46; честный сосед — 47. Привязка живёт в installation_cases.MUTATIONS. Старые клетки/стабы не удалены и не ослаблены; EnvironmentFile проверяется также на новых входах.

OPS_SERVER_SRC — собственная disposable копия, изменяются только source-modes. Оракул bytes/owner-bit/mode/inventory захвачен в память до install, не перечитывается из проверяемого дерева. Для каждого поставленного файла сравниваются байты и точный режим; service/timer дополнительно ставятся 0644 в unit-адресат, entry всегда 0755. Затем И7 в чистой служебной среде обязан дать RED: BUILD_FAILED rc1 с независимым build-свидетелем и прежними release/DB/preview/checkpoint. verify-stend-avto rc0 сам по себе не доказывает верный режим.

Конформный контрпример: доверенный читаемый источник со свободными owner/group/other x, неизменными байтами и валидным И7. Значения путей/SHA/аккаунта не распознаются. Снятие или граница ослабили бы И6/И7; текстовый канон не доказывает файловый режим и исполнение, поэтому использованы клетки существующего install/reconcile-шва.

Текущие счётчики catalog: CELLS 47 STABS 44; live-оракул по-прежнему отдельный. Полный текущий прогон и отдельные rc — evidence.txt. verify.py дополнительно сравнивает точное множество красных клеток --repo/--installation с {45,46}, а не только общий rc1. После production-исправления implementer должен вернуть этим дверям/генератору post-fix rc0; нынешняя ожидаемая краснота не считается зелёным продуктом.

Рефлексия Architect254m для main-журнала, без А-номера и изменения общего журнала в wip: canonical mode-сосед не различал owner-x и other-x, хотя функция называлась owner_exec. Цена — отдельный FAIL Reviewer254c после закрытия Б1. Класс — конструкция приёмки. Закрыто ортогональными 0744/0645 входами, независимым mode-оракулом каждого файла и сохранённым 0755/0644 соседом. При переносе model delivery в отдельный source первый контроль поймал source-путь в adapter config; исправлен адрес установленного результата, красное не принято за дефект production.

