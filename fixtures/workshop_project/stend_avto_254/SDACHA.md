# СДАЧА 254 — main → измеренный F0

Авторская пачка: только контракт и fixtures; production/установка/enable/сеть не выполняются. Команды ниже исполняются последовательно verify.py, полные stdout/stderr/rc — evidence.txt. Ожидаемая production-краснота до реализации НЕ включается в CI. pre_critic запускает orchestrator. Режимы installation/live подготовлены для последующей реализации и не выдаются за уже выполненную приёмку.

## Двери

- Model · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --stabs · 0 · 0
- ProductionBefore · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo . · 1 · 1
- Catalog · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --sintaksis · 0 · 0
- Hygiene041 · bash fixtures/workshop_project/stend_avto_254/hygiene.sh · 0 · 0
- Context · fixtures/workshop_project/stend_avto_254/context.py · 0 · 0
- Consumer · bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: исполняемые двери формы выше; полные трубы evidence.txt · - · -
- К-02 · чисто · вход: R-0890/R-0893/R-0905 в задании, только ops/server и собственные fixtures, продукт не правится · - · -
- К-03 · чисто · вход: Существующее; 109/261/248/252, Docker Compose/Git/flock/Caddy и reuse plan §1/3 · - · -
- К-04 · чисто · вход: context.json/context.py, pinned frozen-блобы; install.sh и README адресно, CI orchestrator после реализации · - · -
- К-05 · чисто · вход: настоящий CLI модели; rc, полные release-события, checkpoint/active/preview/DB, browser отдельно · - · -
- К-06 · чисто · вход: NOT_IMPLEMENTED rc2 среды не поимка; NEEDS_ENV отдельная предметная ветвь · - · -
- К-07 · чисто · вход: отдельные .git/bare origin обоих repo, временный HOME/state, никакой сети/живого F0 · - · -
- К-08 · чисто · вход: --stabs полный honest control, код MUTATIONS связывает свой вход и зелёного соседа · - · -
- К-09 · чисто · вход: back/mob и диапазон first-parent, backlog с двумя side-parent commits, SKIP/повтор/неancestor · - · -
- К-10 · чисто · вход: полные stdout/stderr/rc, опубликованный closed key set, ключи по своим полям · - · -
- К-11 · чисто · вход: оракул в памяти до субъекта, before-home snapshot не становится ожиданием, future-tags независимы · - · -
- К-12 · чисто · вход: --sintaksis (validate_std bash, ast, node --check, JSON Schema); 041 self-application · - · -
- К-13 · чисто · вход: synthetic secret canary только в private world; poisoned adapter stderr не публикуется; --live без логов пароля · - · -
- К-14 · чисто · вход: equivalent-json (CRLF/key order/regex-looking value), newline/duplicate-key/unknown response закрыты · - · -
- К-15 · чисто · вход: --catalog считает CASES/MUTATIONS из кода; context.py считает frozen/sources/intersections · - · -
- К-16 · чисто · вход: рисковый класс authorization/deployment; консультант до enable, live F0 не меняется · - · -
- К-17 · н/п · вход: host automation вне продуктовой модели; pin snapshot21 и reuse проверены, L3 не открывается · - · -

## Граница доказательства

Модель — честный контроль протокола сборщика, не production и не HTTP backend. Она работает с настоящими Git first-parent диапазонами и subprocess adapter; adapter наблюдает внешние эффекты и старую публикацию до home. Живой вход требует отдельного Chromium, собранного mobile export, реального API/PG18 и тестового аккаунта. --live не запускался: запрещена сеть/воздействие на F0 в авторской работе. Нет ложного PASS.

Запрос строки плана и согласование консультанта — внешние этапы до freeze/enable соответственно. Полный check_provodka до done прогоняется сухо verify.py с честным rc в evidence; это не утверждение о состоявшемся done.

## Швы последующей реализации

Install адресаты: OPS_SERVER_BIN_DST (обычно ~/bin), OPS_SERVER_STEND_DST (обычно ~/.local/lib/dev-harness/stend), OPS_SERVER_STEND_UNIT_DST (обычно ~/.config/systemd/user). --installation требует побайтные ops/server/stend/{protocol.schema.json,stend-avto.service,stend-avto.timer} по канону этой семьи; все stend-файлы ставятся в lib, unit-файлы также в unit-dir, CLI — в bin. Проверяется весь инвентарь, затем отдельная порча каждого адресата. Fake systemctl/Docker/Caddy/network tools отказывают до внешнего эффекта; установка не enable/start/reload. Реальный enable — оператор после консультанта. Формат юнитов судится systemd-analyze verify; опрос 60s/boot задан каноном, не самописным INI-парсером.

--live принимает ОТДЕЛЬНЫЙ приватный JSON: candidate=true, back,mob (SHA40), previewUrl,apiUrl (только новый candidate, не :18080), email,secretFile (файл пароля), mobileRoot (каталог mobile/package.json для настоящего puppeteer-core), chromium (executable), evidenceDir. Export должен содержать /__stend/version.json с выбранной парой SHA, генерируемый сборкой. Каждый browser context свежий, пароль читается только файлом, наружу идут закрытые MEASURED/RED/UNMEASURABLE строки. Сохранены screenshot отказа/входа и measurement.json. Native не заменяется wire или моделью.

Авторская команда: VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B fixtures/workshop_project/stend_avto_254/verify.py. Отдельный полный лист: та же ENV-переменная и verify.py --sdacha, трубы — evidence-sdacha.txt. До включения CI полный check_provodka закономерно rc1 «guard не подключён»; --grammar rc0. Это явная отсроченная проводка, не зелёный done.

## Измерено

verify.py → rc0, AUTHOR_CHECK_FAILURES 0 (model/stabs/catalog/syntax/hygiene/context/consumer/grammar rc0; production-before rc1 RED: SUBJECT_MISSING; сухой done-provodka rc1, guard ещё не подключён). Полные трубы — evidence.txt. После добавления канона service/timer verify.py --sdacha → rc0: `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)`; трубы — evidence-sdacha.txt. Native --live и install --installation не запускались: production ещё отсутствует, любые записи в живой F0 запрещены заданием.

## Рефлексия процесса

Наблюдение для main-журнала без самовольной нумерации/правки общего файла в wip: задача указала WORKTREE доставки, реальный isolated cwd был detached на BASE без 252; ref wip/252/architect содержал образец, а wip/252/architect-a — нет. Один относительный write отклонён Н-85, текст инструмента потребовал абсолютный путь внутри pwd; дальнейшие записи только туда. Цена: локализация разных ref/путей, один отказ write. Класс: раздача/изоляция. Закрыто явной веткой wip/254/architect-a и абсолютными путями своей копии; внешние деревья только читались. Журнал А-NNN допускает запись только в main, поэтому передаётся Main этим листом.
