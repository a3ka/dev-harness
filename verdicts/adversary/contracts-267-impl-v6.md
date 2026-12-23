accept
OBJECT=11ad3640309ddd988fb2d7cf9ec713c088d1eadd
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=267; фаза=реализация (замороженный 267/1); роль=adversary; вызов=6; сессия=Adv267f; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=11ad3640309ddd988fb2d7cf9ec713c088d1eadd; предыдущий=Adv267e accept; исключение=scoped-дельта (регресс С-4 Rev267b)

Область — дельта `git diff d417e2a58 11ad36403 -- scripts/run_ci_lane.sh fixtures/workshop_project/incr_merge_base_267`. Не новый полный поиск; К-02 и прежние блоки не пересуждались. Независимость: три верхних коммита — architect, implementer, architect; `bash scripts/models_actual.sh --session Adv267f --tsv --bind` rc0: adversary, terra, allowed, OBJECT совпадает. Политика `config/judges-policy.json`: testFinding=residual. Блокирующих находок в дельте нет.

## Проверки и положительный контроль

Чистый клон `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/clean"`; далее cwd — клон, validator `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`, тяжёлые прогоны последовательно под nice -n 10. B=`bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh`.

- `B --repo .` rc0: `CELLS 75 FAILURES 0`; `timeout-kill` GREEN, rc124, TERM и KILL, `LEGKIJ_TIMEOUT`; `lane-success` GREEN rc0; `lane-own-rc124-not-escalation` GREEN.
- `B --model` rc0: `CELLS 75 FAILURES 0` — положительный контроль независимой эталонной модели.
- `B --stabs` rc0: `STABS 37 ZHIVYH 0`. В частности `STAB lane-locale-c-all-keys CONTROL True NAMED_RED True HONEST_NEIGHBOR True REDS ('lane-key-locale-unset-preserved', 'lane-key-locale-set-preserved') GREENS ('lane-timer-still-english', 'lane-success')`.
- `B --catalog` rc0: `CELLS 75 STABS 37`; `B --sintaksis` с указанным валидатором rc0: `SYNTAX`. Без переменной валидатора первичный совместный запуск catalog/sintaksis вернул rc2 `VALIDATOR_MISSING: shellcheck`; после указания штатного валидатора исправлен именно недостаток среды.
- `nice -n 10 bash scripts/run_ci_lane.sh check:vynos-znachenij-234-family-selftest` rc0: `OK marker-restart`, `KLETKI 48 KRASNYH 0`, `STABY 26 SVJAZI 32 ZHIVYH 0`, `замер: check:vynos-znachenij-234-family-selftest 97`. Реальный registry-ключ, включая штатную загрузку валидатора.
- `nice -n 10 bash fixtures/_krasnye_083.sh` rc0: `083-батарея: ok=142 FAIL=0`, `083-Г11-стабы: поймано=8 пропущено=0`; отказные ключи rc127 и fail-fast пойманы.

## Адресные мутации и соседи

В одноразовом клоне по одной замене production-раннера, с восстановлением байтов между мутациями; для каждой выполнялся `B --repo . --case <клетка>` для обеих locale-клеток и двух соседей. Значения ниже — rc отдельных запусков в порядке unset / set / timer / success:

| Замена | rc | Наблюдение |
|---|---|---|
| `"${KEY_LOCALE[@]}" bash` → `env LC_ALL=C bash` | 1/1/0/0 | обе locale RED KEY_LOCALE, ключ выводит `C`; соседи зелёные |
| `KEY_LOCALE=(env -u LC_ALL)` → `KEY_LOCALE=(env)` | 1/0/0/0 | unset RED KEY_LOCALE: унаследовано `C`; set и соседи зелёные |
| `KEY_LOCALE=(env "LC_ALL=$LC_ALL")` → `KEY_LOCALE=(env LC_ALL=C)` | 0/1/0/0 | set RED KEY_LOCALE, unset и соседи зелёные |
| `timer=(env LC_ALL=C timeout` → `timer=(timeout` | 0/0/1/0 | timer RED TIMER_LANGUAGE: `timeout: sending signal TERM to command ‘env’` с типографскими кавычками вместо ASCII; локальные клетки и успех зелёные |

У каждого запуска клеток есть реальный rc, не только маркер. Последний случай пойман даже без русского перевода: `C.UTF-8` меняет кавычки GNU timeout, из-за чего точный английский канал перестаёт распознаваться.

Дополнительно синтетический registry c настоящим раннером и процессами (step и legkij, команда печатает LC_ALL; отдельно sleep 3 при лимите 1) под `nice -n 10 python3 tmp/locales267.py`: unset с LANG=C.UTF-8, C.UTF-8, ru_RU.UTF-8, POSIX, заданное пустое и `a b=;$(touch INJECT)\nq`. Для всех шести обоих видов: rc0, значение совпало, `injected False`; таймер во всех шести rc124, английская TERM-строка и именованный отказ найдены. Установленные локали `locale -a`: C, C.utf8, POSIX, en_US.utf8; ru_RU.UTF-8 отсутствует: это проверка передачи строки и принудительного C у таймера, не живой русский перевод. Аргументы передаются массивом, нормализованный предел содержит только цифры и суффикс s; новый текст локали не интерполируется в `bash -c`.

## Советы и остатки

СОВЕТ architect: добавить не-C локаль с реально установленным переводом coreutils в контролируемую среду CI, если нужна проверка именно русской строки; текущая мутация уже поймана различием кавычек, но перевод не наблюдался. Ловец — architect, проверка батареи; production-дефекта из этого не следует.

Остатки с ловцом adversary в `НЕ ЗАЩИЩАЕТ` контракта отсутствуют; остальные ловцы reviewer, CI и orchestrator, не переатакуются в scoped-вызове.

## Карта классов

К-01: чисто — catalog rc0 и синтаксис rc0 с validator; отсутствие origin для fetch отмечено ниже.
К-02: н/п — прежняя принятая область вне scoped-дельты.
К-03: чисто — реальный ключ 234 rc0, marker-restart OK; регрессия 083 rc0.
К-04: н/п — зоны и CI-производные вне дельты суда.
К-05: чисто — B --repo, --model, --stabs, --catalog, --sintaksis имеют rc.
К-06: чисто — отсутствие валидатора проявилось rc2 VALIDATOR_MISSING.
К-07: чисто — B --repo . rc0 и модель rc0 в чистом клоне.
К-08: чисто — четыре адресных мутации пойманы собственной клеткой, честные соседи зелёные.
К-09: чисто — unset, set, пусто, спецсимволы и перенос, step/legkij через настоящий раннер.
К-10: чисто — наблюдались rc, выход, TERM, именованный отказ и отсутствие INJECT.
К-11: чисто — производство и независимая модель в разных контролях; B --model rc0.
К-12: н/п — новый разбор канонического формата дельтой не введён.
К-13: н/п — секретные входы вне дельты локали.
К-14: чисто — позитивный контроль модели и соседние клетки мутаций rc0.
К-15: чисто — catalog CELLS 75 STABS 37, stabs ZHIVYH 0.
К-16: чисто — контракт 267 объявляет риск безопасность; scoped судит изменение раннера.
К-17: н/п — архитектурная модель приложений не предмет станционного раннера.

`git fetch --no-tags origin wip/267/adversary` rc128: `fatal: 'origin' does not appear to be a git repository`; удалённый remote не настроен в изолированной копии. Доступный локальный tracking ref `refs/remotes/origin/wip/267/adversary` указывает непосредственно на OBJECT; новая судейская ветка создана от OBJECT. Push не выполнялся.
