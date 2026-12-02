accept

OBJECT=b8720b582d1da7afcc7a5851a5fe37580102895f

СУД: repo=dev-harness; предмет=087; фаза=контракт v+1 (v2: отдельная быстрая проба 036, КОНТЕКСТ/ПРЕДПОСЫЛКИ, лист СДАЧА, числа А3/А4 по модели; слово владельца V-0078/R-0476 через консультанта m3679); роль=critic; вызов=1/3 по v+1 (предмет заведён 2026-10-06, до 2026-10-24: прежний порядок «три круга по предмету с созывом арбитра»; нумерация относится к версии v2; прежние круги — по frozen/contracts/087/1); модель-план=openai-codex/gpt-6.1-terra (назначение реестра critic); сессия=Crit087y; модель-факт=openai-codex/gpt-6.1-terra (по назначению реестра critic; подтверждается трассой models_actual --bind --session Crit087y — сверка ведущей сессии после старта); SHA=b8720b582d1da7afcc7a5851a5fe37580102895f; предыдущий=нет (первый круг по v2); исключение=нет.

## Находки

Блокирующих находок в предъявленной дельте нет. СУД сверён с HANDOFF-S2; `bash scripts/models_actual.sh --tsv --bind --session Crit087y` rc 0: critic, openai-codex/gpt-6.1-terra, allowed, Crit087y, OBJECT b8720b582d1da7afcc7a5851a5fe37580102895f. Автор OBJECT — architect, не судья; назначение critic — apex-sol → Terra в config/agent_models.json.

СОВЕТ contracts/087-ci-b-klassy-izmenenij-hesh-koda.md:49 — основание классификации legacy не найдено в registry/risk-legacy.tsv для frozen blob ef4108a5b5bfaed5344de00189c70210e11b5d37; не считать отсутствие записи назначением обычного класса. Ловец — оркестратор при выборе судей реализации, дефолт без записи — рисковый.

## Карта классов

К-01: чисто — `bash scripts/check_sdacha.sh . contracts/087-ci-b-klassy-izmenenij-hesh-koda.md --run` rc 0, «СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=4)»; predposylki и provodka --grammar rc 0.
К-02: чисто — вход V-0078/R-0476 и diff 77860f2d..OBJECT: контракт и SDACHA, четыре заявленные группы дельты; строки потребителей ранее добавлены 33ae4d04f и 77860f2d7.
К-03: чисто — вход diff frozen/contracts/087/1..OBJECT: секции инвариантов, зон, ПРОВОДКА и А5–А8 не изменены; А4 сохраняет команду, обновлены числа; реализация и CI внесены после frozen, но не изменены коммитом b8720b582.
К-04: чисто — вход ЗОНА architect включает контракт и fixtures/ci_b_087/SDACHA.md; diff 77860f2d..OBJECT содержит только эти два файла.
К-05: чисто — вход приёмки: быстрая проба rc 0, А1–А8 имеют исполняемые команды и ожидаемые rc.
К-06: н/п — новых ветвей отказа среды и кодов реализацией дельты не вводится.
К-07: чисто — вход profile ci_klass вызывает настоящий scripts/ci_klass.sh; положительные и отрицательные входы наблюдаются в исполненных мутациях; A4 требует TMPDIR вне субъекта.
К-08: чисто — вход 5 мутаций в одноразовом клоне: быстрая и полная пробы краснят каждую; полный стаб-пак исполняется в --model и пойман 31/31.
К-09: н/п — дельта не изменяет грамматику конформных входов и инварианты frozen.
К-10: чисто — вход profile сравнивает конкретные uchet/kod, коды dokaz и возвращённый sha; full сверяет также эффекты strip и oracle hash.
К-11: чисто — вход профиль и toy-мир задают ожидаемые результаты до вызова scripts/ci_klass.sh, субъекта отдельно подменяли.
К-12: н/п — новых оракулов или валидаторов дельта не вводит.
К-13: н/п — дельта не вводит обработку и вывод секретов; штатный токен остаётся предпосылкой.
К-14: чисто — вход профиль содержит положительные uchet/kod и допустимое последнее доказательство; новых запрещающих предикатов дельта не добавляет.
К-15: чисто — `bash fixtures/ci_b_087/red_ci_b_087.sh --model` rc 0, «ИТОГ 087: клеток ok=110 КРАСНО=0; стаб-пак: поймано 31/31 (model)»; 26/26 помечено историческим замером, 26 в ci.yml:26-28 — ссылка на строки, не число стабов.
К-16: чисто — вход модель угроз frozen не меняется; отсутствие legacy-записи отмечено советом, дефолт рисковый.
К-17: н/п — архитектурная модель 188 не является предметом этой документной дельты.

## Свидетельство атак

Исполнение: `bash scratch087/attack.sh` rc 0; одноразовый локальный git clone на OBJECT, TMPDIR — сосед клона, не внутри субъекта. Для каждого варианта заново копировался настоящий субъект, затем запускались из клона `TMPDIR=<scratch>/tmp bash fixtures/parsing_hygiene_battery/run_battery.sh ci_klass` и `TMPDIR=<scratch>/tmp bash fixtures/_krasnye_087.sh`. Мутации только в клоне:
1. весь субъект заменён `printf 'uchet\n'`;
2. весь субъект заменён `exit 0`;
3. выражение сравнения кодовых хешей в c_klass заменено классификацией по расширению изменённых путей (`git diff --name-only`, `.md` → uchet);
4. в dokaz равенство имени заменено startswith (принимается суффикс);
5. в dokaz сравнение `kod_hash(hs,pats) != H` заменено `False` (принимается sha из ответа без пересчёта).

Сырой итог атак (FAST_RC/FULL_RC — фактические rc соответствующих команд):
```
one-class: БАТАРЕЯ ci_klass: итог 0/4 классов закрыто
FAST_RC=1
ИТОГ 087: клеток ok=53 КРАСНО=57; стаб-пак: поймано 31/31 (subject)
FULL_RC=1
zero: БАТАРЕЯ ci_klass: итог 0/4 классов закрыто
FAST_RC=1
ИТОГ 087: клеток ok=40 КРАСНО=70; стаб-пак: поймано 31/31 (subject)
FULL_RC=1
extension: БАТАРЕЯ ci_klass: итог 3/4 классов закрыто
FAST_RC=1
ИТОГ 087: клеток ok=103 КРАСНО=7; стаб-пак: поймано 31/31 (subject)
FULL_RC=1
suffix: имя артефакта с суффиксом принято: rc 0, dokaz 0241a7093c69803898a67683799ac33bd9dc3aa8
БАТАРЕЯ ci_klass: итог 3/4 классов закрыто
FAST_RC=1
КРАСНО: А3 dokaz:imja: dokaz (imja): rc 0 ≠ 1; out «dokaz 0241a7093c69803898a67683799ac33bd9dc3aa8»;
ИТОГ 087: клеток ok=109 КРАСНО=1; стаб-пак: поймано 31/31 (subject)
FULL_RC=1
no-rehash: доказательство последним потеряно: rc 0, dokaz 6357e66fa0c2aaea11a4f42e8efe4677faa0d078
БАТАРЕЯ ci_klass: итог 3/4 классов закрыто
FAST_RC=1
КРАСНО: А3 dokaz:chuzhoj: dokaz (chuzhoj): rc 0 ≠ 1; out «dokaz 6357e66fa0c2aaea11a4f42e8efe4677faa0d078»;
ИТОГ 087: клеток ok=107 КРАСНО=3; стаб-пак: поймано 31/31 (subject)
FULL_RC=1
```

Полная А4 сохранена в contracts/087-ci-b-klassy-izmenenij-hesh-koda.md:227 и в .github/workflows/ci.yml:215 (obshchij). `git diff --stat 77860f2d71f6c8d4ce476bed88eaf57bb15adba7 b8720b582d1da7afcc7a5851a5fe37580102895f -- fixtures/_krasnye_087.sh fixtures/ci_b_087/red_ci_b_087.sh fixtures/parsing_hygiene_battery/profiles/ci_klass.sh registry/ci-steps.tsv .github/workflows/ci.yml` пуст, rc 0. Отдельная форма `bash fixtures/ci_b_087/red_ci_b_087.sh --stabs` rc 2: `NOT_IMPLEMENTED: корня нет: --stabs`; пакет непосредственно исполняется в --model, его 31/31 показано выше, не выдаётся неподдерживаемый флаг за зелёный.

Двери: `bash scripts/check_predposylki.sh . contracts/087-ci-b-klassy-izmenenij-hesh-koda.md` rc 0, `PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=3`; `bash scripts/check_provodka.sh --grammar . contracts/087-ci-b-klassy-izmenenij-hesh-koda.md` rc 0. Содержимое предпосылок сверено с ci.yml: ubuntu-24.04, fetch-depth 0, permissions contents/actions/checks read, github.token. Нога КОНТЕКСТ проверена в составе успешного check_sdacha --run, который вызывает pre_critic. Живые API и A7 не исполнялись.
