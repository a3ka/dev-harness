# Сдача 087 v3 — токен только доверенному HTTPS origin

База: `3f78f343d8d8bdb780f2a17b249427af2d16c18f`, frozen/contracts/087/2. Основание: R-0569/V-0157, задание `/tmp/dev-harness-verify/orch/task-087-architect-c.md`. Дельта: И-3 и непосредственно связанный контекст/модель угроз/приёмка, модель и адресные клетки токена. Production, потребители, зоны, профиль 036, CI и И-1/И-2, И-4…И-10 не меняются.

## Двери

- спецификация · bash scripts/check_spec_ready.sh . contracts/087-ci-b-klassy-izmenenij-hesh-koda.md · 0 · 0
- грамматика-проводки · bash scripts/check_provodka.sh --grammar . contracts/087-ci-b-klassy-izmenenij-hesh-koda.md · 0 · 0
- потребители · bash scripts/check_consumers.sh . contracts/087-ci-b-klassy-izmenenij-hesh-koda.md · 0 · 0
- предпосылки · bash scripts/check_predposylki.sh . contracts/087-ci-b-klassy-izmenenij-hesh-koda.md · 0 · 0
- пре-критик · bash scripts/pre_critic.sh --repo . contracts/087-ci-b-klassy-izmenenij-hesh-koda.md · 0 · 0

Ряды — ожидаемые rc, фактическое исполнение — в докладе. SDACHA_OKRUG=1 разрывает обратный вызов из pre_critic. Полная А4 не включена в двери формы: scratch должен быть вне субъекта. Полная model-команда исполнена отдельно один раз, не повторяется листом.

## Карта классов

- К-01 · чисто · вход: существующие СДАЧА/ПРЕДПОСЫЛКИ, контекст v3 и настоящие двери формы сохранены · - · -
- К-02 · чисто · вход: R-0569/V-0157 разрешает только границу токена И-3, реализация после freeze · - · -
- К-03 · чисто · вход: frozen 087/2 и 071/3 И8; тестовая база остаётся доступной без Authorization, остальные инварианты не изменены · - · -
- К-04 · чисто · вход: контракт, модель, runner, _token_probe.py и лист лежат в прежней ЗОНА architect; CI/production не тронуты · - · -
- К-05 · чисто · вход: полная А3/А4 сохранена, адресный --tokens имеет rc 0 после реализации и rc 1 на production v2 · - · -
- К-06 · чисто · вход: настоящий curl на loopback сохраняет доказательство/отсутствие/не-JSON/отказ транспорта с rc 0/1/2 · - · -
- К-07 · чисто · вход: вызов настоящей подкоманды dokaz; loopback и редирект наблюдаются HTTP-серверами, Git-мир имеет собственный .git и origin · - · -
- К-08 · чисто · вход: новые стабы привязаны к различающим клеткам и честной диффпробе в коде runner; все пойманы · - · -
- К-09 · чисто · вход: URL — абсолютная база; доверенный HTTPS origin без userinfo, с точным ASCII host и портом по умолчанию/443; остальные базы запрашиваются анонимно · - · -
- К-10 · чисто · вход: проверяются rc, stdout dokaz sha, Authorization, URL и отсутствие запроса к Location, не только успех процесса · - · -
- К-11 · чисто · вход: ожидания URL/заголовков — литералы таблицы до субъекта; JSON и sha сняты из собственного Git-мира до вызова · - · -
- К-12 · чисто · вход: модель использует urllib.parse.urlsplit; проверка не повторяет этот предикат, а предъявляет заданные URL; транспортный двойник — существующий PATH-curl seam · - · -
- К-13 · чисто · вход: только синтетический токен; live GITHUB_TOKEN не наследуется субъектом А10; новый запрет токена в argv не придуман (production использует -H, не -K) · - · -
- К-14 · чисто · вход: canonical, порт 443 и верхний регистр — честные зелёные соседи отрицательных authority; empty-token и разрешённые fallback базы проверяются отдельно · - · -
- К-15 · чисто · вход: собственный --model: rc 0, ok=130 КРАСНО=0, стаб-пак 36/36; --tokens production: rc 1, ok=7 КРАСНО=13, стаб-пак 5/5 · - · -
- К-16 · чисто · вход: риск безопасности объявлен; НЕ ЗАЩИЩАЕТ локальные argv/env и подмену доверенной среды; HTTPS-canonical проверен через транспортный seam, не live GitHub · - · -
- К-17 · н/п · схема продуктовых операций 188, writers/isolationKeys не меняются · - · -

## Дельта

Нового исправительного вердикта нет. Канон URL-разбора — urllib.parse в модели; самописный код только клетка наблюдения HTTP и аргументов транспорта. Снятие или граница вместо клетки не доказывают предписанный эффект передачи токена, готового валидатора этого эффекта в семье нет. Новые предикаты клетки красятся token-any, token-suffix, token-http, token-never, token-redirect; каждому задана честная диффпроба в коде. Остальные запреты/клетки семьи сохранены.

- К-01 · канон/инструмент · bash scripts/check_provodka.sh --grammar . contracts/087-ci-b-klassy-izmenenij-hesh-koda.md · 0 · 0
- К-02 · канон/инструмент · bash scripts/check_predposylki.sh . contracts/087-ci-b-klassy-izmenenij-hesh-koda.md · 0 · 0
- К-07 · канон/инструмент · bash fixtures/parsing_hygiene_battery/run_battery.sh ci_klass · 0 · 0
- К-15 · канон/инструмент · fixtures/ci_b_087/_token_probe.py --cases · 0 · 0

## Измерено 2026-12-05

Полная `bash fixtures/ci_b_087/red_ci_b_087.sh --model`, один запуск: rc 0, 52.39 с.

```text
ИТОГ 087: клеток ok=130 КРАСНО=0; стаб-пак: поймано 36/36 (model)
```

Адресная `bash fixtures/ci_b_087/red_ci_b_087.sh --tokens` на неизменённом production: rc 1, 13.69 с.

```text
КРАСНО: А10 token:suffix: token:suffix: AUTHORIZATION_BOUNDARY
КРАСНО: А10 token:http: token:http: AUTHORIZATION_BOUNDARY
КРАСНО: А10 token:loopback-ok: token:loopback-ok: AUTHORIZATION_TO_OTHER_ORIGIN
КРАСНО: А10 token:loopback-net: token:loopback-net: AUTHORIZATION_TO_OTHER_ORIGIN
КРАСНО: А10 token:loopback-json: token:loopback-json: AUTHORIZATION_TO_OTHER_ORIGIN
КРАСНО: А10 token:redirect: token:redirect: AUTHORIZATION_TO_OTHER_ORIGIN
ИТОГ 087: клеток ok=7 КРАСНО=13; стаб-пак: поймано 5/5 (subject)
```

Это не полный production-прогон А4. Отдельного --stabs у runner нет: стаб-пак исполняется внутри --model (полный) и --tokens (адресный). Редиректный стаб на честной модели краснеет с REDIRECT_FOLLOWED, не за чужой отказ; production без -L не вызывает Location, но красен за токен на первом loopback-запросе.

## Не проверено этой пачкой

Живые GitHub API/CI и настоящий токен, А6–А8, freeze/done, платные судьи; production остаётся для implementer после freeze v3. Размещение токена вне argv не существовало и не введено как новое обязательство.

## Наблюдение процесса для main

Нового дефекта процесса не обнаружено. Общий NABLIUDENIA_ARCHITECT.md в wip не изменяется: записи допустимы только в main. Сдаточная форма использует существующие двери; полный model не повторяется ни дверями, ни дельта-строкой.
