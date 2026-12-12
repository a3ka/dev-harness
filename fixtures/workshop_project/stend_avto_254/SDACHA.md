# СДАЧА 254 — красные регрессии Adversary254a

Авторская пачка: только fixtures; frozen-контракт, production/установка/enable/сеть/F0 не меняются. Основание: FAIL Adversary254a на d801046cc11b0645ad33883025e09e36f0c378b1. verify.py сохраняет stdout/stderr/rc в evidence.txt; check_sdacha — evidence-sdacha.txt. Красный production — состояние до ремонта implementer, не выполненная приёмка продукта.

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

`VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B fixtures/workshop_project/stend_avto_254/verify.py` сохраняет evidence.txt. Та же ENV и `verify.py --sdacha` сохраняют evidence-sdacha.txt. После исправления production ожидается rc0; --installation проверяет одноразовые адресаты, не живую установку. --live без среды остаётся rc2; реальный Docker/browser и включение не выдаются за выполненные. --grammar требуется rc0; полный done-гейт не заявлен этим листом.

## Рефлексия процесса

Наблюдение для общего main-журнала без самовольной нумерации/правки в wip: локальная копия стартовала detached не на назначенном tip, хотя прежний tip был доступен объектом. Раздача явно дала недеструктивный switch -C и разрешила абсолютные пути в pwd. Цена: переключение локальной ветки, отказ относительной записи и отказы невидимых якорей. Класс: инструменты/изоляция. Закрыто явной веткой wip/254/architect-c, абсолютными путями своей копии и чтением точных диапазонов перед edit. WORKTREE доставки и другие деревья не менялись. Запись А-NNN — только через Main в main.

## Дельта Adversary254a

Блок 1: checkpoint-failed вызывает настоящий CLI с pending back и checkpoint.tmp-каталогом; ожидает rc1 PROMOTE_FAILED и побайтно прежние active/preview/checkpoint, прежнюю БД и обязательный attempt. Честный сосед back продвигает всю тройку; checkpoint-no-reservation отличим именно на checkpoint-failed.

Блок 2: adapter-reload-failed импортирует настоящий adapter и вводит PhaseFailed на внешней команде reload, не заменяя promote. Проверяет прежний upstream; adapter-promote-success — успешная публикация. Доступность реального контура при отказе reload остаётся обязательной live-приёмкой: fake runner не доказывает HTTP/Caddy. reload-no-rollback связан только с отказом; promote-no-publication — только с успехом.

Блок 3: candidate-identity сравнивает два выпуска через compose_values и реальный stage-план; PROJECT/NETWORK/VOLUME/оба порта/WEB_DIR разделены. candidate-discard исполняет stage двух выпусков и discard нового через журнал доверенного внешнего runner: down адресован проекту и plan нового, не активного. candidate-repeat проверяет определённость первого выпуска/повтора той же пары. Fake runner не выдаётся за Docker-изоляцию. Поддержаны текущий discard(deploy) и target-aware discard(deploy,target); старый общий проект красен в обоих случаях.

Остатки: side-parent — достижимый HEAD^2 не является first-parent checkpoint, CLI обязан отказать SOURCE_FAILED без эффектов кроме attempt. preview-write-failed исполняет настоящий save с отказом rename либо прерыванием прямой записи конечного файла; прежние байты сохраняются. preview-write-success — честный сосед без FS-отказа. accept-side-parent и direct-preview-write привязаны к этим входам.

Снятие/граница не закрывают И1/И3/И5; JSON Schema не доказывает эффекты, поэтому добавлены адресные клетки на существующих швах. Счёт CASES/MUTATIONS/ADAPTER_MUTATIONS выводится --catalog из кода; live oracle не расширялся и остаётся отдельной синтетической оценкой, не live-доказательством.

Рефлексия для main-журнала без самовольного А-номера: прежние --repo клетки исполняли fixture adapter, поэтому зелёный полный контроль не проверял production promote/discard. Закрыто отдельными импортируемыми adapter-швами с наблюдением реальных команд и upstream; live-эффекты остаются у обязательного станционного прогона. Цена — один adversary FAIL и ремонт батареи. Общий журнал в wip не меняется.

## История до исправления — Architect254f

Следующие результаты относятся к production до исправления implementer 6fd850a; это не текущие ожидания дверей. Тогда команды выполнялись последовательно в env -i: PATH станции, HOME=<pwd>/tmp/h, TMPDIR=<pwd>/tmp/t, LANG=C.UTF-8, pinned shellcheck 0.11.0, SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=2700. Исторические трубы сохранены в Git-снимке 6fd850a:fixtures/workshop_project/stend_avto_254/evidence.txt и evidence-sdacha.txt того же снимка. Текущие полные stdout/stderr/rc в рабочих evidence.txt и evidence-sdacha.txt обновлены штатным verify.py после исправления.

| Команда | rc | Наблюдение |
|---|---:|---|
| B --model | 0 | CELLS 31 FAILURES 0 |
| B --stabs | 0 | STABS 35 ZHIVYH 0; каждый NAMED_RED/HONEST_NEIGHBOR true; LIVE_ORACLE_STABS 13 ZHIVYH 0 |
| B --catalog | 0 | CELLS 31 STABS 35 |
| B --sintaksis | 0 | SYNTAX 0 |
| B --installation | 0 | INSTALL_FILES 15 FAILURES 0 |
| context.py | 0 | FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0 |
| B --repo . | 1 | CELLS 31 FAILURES 4 — только новые checkpoint-failed, adapter-reload-failed, candidate-identity, candidate-discard |
| B --live | 2 | NEEDS_ENV: CANDIDATE_MEASUREMENT |
| check_sdacha.sh . contracts/254-stend-avto.md --run | 0 | двери=11 карта=17/17 дельта=3 |
| check_threat_model.sh . contracts/254-stend-avto.md | 0 | секция валидна |
| check_spec_ready.sh . contracts/254-stend-avto.md | 0 | OK |

Каждая красная production-клетка дополнительно прогнана отдельно командой B --repo . --case NAME: checkpoint-failed → rc1 PROMOTE_FAILED_CHANGED_RELEASE; adapter-reload-failed → rc1 RELOAD_CHANGED_UPSTREAM; candidate-identity → rc1 SHARED_PROJECT/NETWORK/VOLUME/API_PORT/PREVIEW_PORT/WEB_DIR; candidate-discard → rc1 DISCARD_ACTIVE_PROJECT/DISCARD_ACTIVE_PLAN. Все честные соседи зелёные в полном production-прогоне. Сохранившиеся ранее мутации адресованы accept-side-parent и direct-preview-write; их именованные ошибки и честные соседи записаны в evidence.txt.

Успешная публикация upstream теперь наблюдается через настоящий os.replace: ровно один rename конечного upstream, не просто изменённые байты. promote-direct-write красен PROMOTE_NOT_ATOMIC, честный candidate-repeat зелён. Разделение кандидатов проверяет также back-only и mob-only изменения, а не только одновременную смену обоих SHA. За пределами fixtures изменений нет; production-ремонт — зона implementer.

## После исправления — Architect254g

База — implementer 6fd850a. Изменены только ожидаемый production rc в двери и verify.py, разграничение истории и текущего результата, сгенерированные свидетельства. Контракт, клетки и стабы не изменены.

Соло, последовательно в указанном выше env -i выполнены `verify.py --sdacha` и `verify.py`: оба rc0; `AUTHOR_CHECK_FAILURES 0`. Полные сырые трубы — evidence-sdacha.txt и evidence.txt.

| Команда | rc | Наблюдение |
|---|---:|---|
| check_sdacha.sh . contracts/254-stend-avto.md --run | 0 | двери=11 карта=17/17 дельта=3 |
| check_spec_ready.sh . contracts/254-stend-avto.md | 0 | OK |
| check_provodka.sh --grammar . contracts/254-stend-avto.md | 0 | без диагностик |
| check_threat_model.sh . contracts/254-stend-avto.md | 0 | секция валидна |
| B --repo . | 0 | CELLS 31 FAILURES 0 |
| B --model | 0 | CELLS 31 FAILURES 0 |
| B --stabs | 0 | STABS 35 ZHIVYH 0; LIVE_ORACLE_STABS 13 ZHIVYH 0 |
| B --catalog | 0 | CELLS 31 STABS 35 |
| B --sintaksis | 0 | SYNTAX 0 |
| B --installation | 0 | INSTALL_FILES 15 FAILURES 0 |
| python3 -B fixtures/workshop_project/stend_avto_254/context.py | 0 | MISSING 0 EXTRA 0 |

--live без config вернул ожидаемый rc2 NEEDS_ENV: CANDIDATE_MEASUREMENT; это не live-приёмка и не разрешение включения.

Рефлексия для main-журнала без А-нумерации в wip: после ремонта production исторический rc1 оставался одновременно в исполняемой двери и генераторе evidence. Цена — отказ check_sdacha на уже исправленном субъекте; класс — процедура перехода красное→зелёное. Закрыто совместным обновлением обоих ожиданий до rc0 с сохранением прежнего результата как истории и последовательным повтором штатных проверок. Общий журнал вне зоны не менялся.
