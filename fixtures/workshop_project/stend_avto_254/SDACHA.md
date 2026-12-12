# СДАЧА 254 — исправление Crit254a/v1

Авторская пачка: только контракт и fixtures; production/установка/enable/сеть/F0 не затрагиваются. Основание: вердикт Crit254a/v1 на f387ba139bb43d90fa9ddd43f651f6c1822ba024, переданный в задании. Команды verify.py сохраняют полные stdout/stderr/rc в evidence.txt; check_sdacha — evidence-sdacha.txt. pre_critic запускает orchestrator на закоммиченном кандидате.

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

`VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B fixtures/workshop_project/stend_avto_254/verify.py` сохраняет evidence.txt. Та же ENV и `verify.py --sdacha` сохраняют evidence-sdacha.txt. До реализации --repo красен SUBJECT_MISSING, --live без среды rc2; installation и реальный Docker/browser не выдаются за выполненные. Полный done-provodka до CI остаётся ожидаемо rc1, --grammar требуется rc0. Незаполненные требования контракта сохранены.

## Рефлексия процесса

Наблюдение для общего main-журнала без самовольной нумерации/правки в wip: локальная копия стартовала detached не на назначенном tip, хотя прежний tip был доступен объектом. Раздача явно дала недеструктивный switch -C и разрешила абсолютные пути в pwd. Цена: переключение локальной ветки, отказ относительной записи и отказы невидимых якорей. Класс: инструменты/изоляция. Закрыто явной веткой wip/254/architect-c, абсолютными путями своей копии и чтением точных диапазонов перед edit. WORKTREE доставки и другие деревья не менялись. Запись А-NNN — только через Main в main.

## Измерено в исправительном круге до реализации

verify.py → rc0, `AUTHOR_CHECK_FAILURES 0`; полные трубы — evidence.txt. Модель: `CELLS 22 FAILURES 0`; предметные мутации: `STABS 27 ZHIVYH 0`; оценка live-свидетельств: `LIVE_ORACLE_STABS 13 ZHIVYH 0`. В evidence.txt честные source-failed и skip зелёные; source без attempt, source с записью checkpoint/preview и save attempt → pass на back/home-failed/needs-env (также остальных фазах отказа) красные, каждый честный сосед зелёный. --repo → rc1 `RED: SUBJECT_MISSING`; --live без среды → rc2 `UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT`. --catalog/--sintaksis/check_ceilings → rc0.

check_sdacha --run до реализации → rc0: `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=3)`; полные трубы/rc — evidence-sdacha.txt. Первый запуск отверг строку `node <файл>`: алфавит двери допускает `bash <файл>` либо executable `<файл>`. Строки дельты исправлены на исполняемый promotion_test.cjs; повтор измерил указанный rc0, без изменения обязательства. Настоящий candidate-контур здесь не предоставлен и не запускался; live-приёмка и production на том этапе оставались незаполненными требованиями, не заявленным успехом.

## Переход листа к состоянию после реализации

База production: 0df4e6922c36af1544378dd19dcd771ada08f308. Текущая дверь Production-after требует rc0 той же команды --repo ., как предписывает замороженная приёмка 254. Прежний rc1 SUBJECT_MISSING и evidence выше — история до реализации, не ожидаемый результат текущей двери. Остальные двери, карта классов, дельта, клетки и стабы сохранены; frozen-контракт, production и CI не меняются.

Рефлексия для main-журнала без А-номера: машинная дверь ProductionBefore сохранила ожидание отсутствующего production после его реализации. Цена — отказ check_sdacha на строке 9; закрыто переходом к уже предписанному frozen-контрактом этапу Production-after, не ослаблением проверки. Общий NABLIUDENIA_ARCHITECT.md в wip не меняется.

### Измерено Architect254e после реализации

Прогоны последовательные, env -i с PATH станции, HOME=<pwd>/tmp/h, TMPDIR=<pwd>/tmp/t, LANG=C.UTF-8; для check_sdacha — pinned shellcheck 0.11.0, SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=2700. Текущие результаты ниже не заменяют исторические evidence.txt/evidence-sdacha.txt.

| Команда | rc | Наблюдение |
|---|---:|---|
| bash scripts/check_sdacha.sh . contracts/254-stend-avto.md --run | 0 | двери=11 карта=17/17 дельта=3 |
| bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md | 0 | OK |
| bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . | 0 | CELLS 22 FAILURES 0 |
| bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --stabs | 0 | STABS 27 ZHIVYH 0; LIVE_ORACLE_STABS 13 ZHIVYH 0 |
| python3 -B fixtures/workshop_project/stend_avto_254/context.py | 0 | FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0 |

Полный check_provodka не запускался: подключение guard в CI остаётся зоной orchestrator. Настоящая candidate live-приёмка и включение стенда не выполнялись и не объявляются доказанными этой синтетической сдачей.
