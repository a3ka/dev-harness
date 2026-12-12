# СДАЧА 254 — после исправления регрессий Adversary254b

Авторская пачка: только fixtures; frozen-контракт, production/установка/enable/сеть/F0 не меняются. Основание: FAIL Adversary254b на af5de61dd2cacd26ff259698286ff032163d725e, исправленный production — 217a0750f061fcdc9ea21bbd2257382ffa12d1fc. verify.py сохраняет stdout/stderr/rc в evidence.txt; check_sdacha — evidence-sdacha.txt. Красный production ниже отмечен как история до исправления, не текущая приёмка продукта.

## Двери

- Model · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --stabs · 0 · 0
- Production-after · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . · 0 · 0
- Catalog · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --sintaksis · 0 · 0
- LiveWithoutEnv · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --live · 2 · 2
- Ceilings · bash scripts/check_ceilings.sh · 0 · 0
- Hygiene041 · bash fixtures/workshop_project/stend_avto_254/hygiene.sh · 0 · 0
- Context · fixtures/workshop_project/stend_avto_254/context.py · 0 · 0
- Consumer · bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md · 0 · 0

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

Исторические результаты Architect254f (CELLS/STABS до расширения) остаются в 6fd850a:fixtures/workshop_project/stend_avto_254/SDACHA.md и evidence.txt; Architect254g — в af5de61dd тех же путей. До исправления: Architect254h на af5de61dd получил B --repo . rc1, CELLS 40 FAILURES 7; полные причины и отдельные rc сохранены в 8446d26d0:fixtures/workshop_project/stend_avto_254/evidence.txt. Ниже текущая батарея после исправления production 217a0750f.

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
