# СДАЧА 229 v3 — однократный адресный технический допуск

Основание: R-0780/V-0339, 08.12.2026; арбитраж 090 на 6f8b0c552 прочитан полностью. Эта пачка меняет только контракт и его семью, не production, общий config, роли, CI или живой учёт. Прежние Г-1…Г-9 и их клетки сохранены. Колонки дверей — проверяемые утверждения о rc; фактическое исполнение подтверждает check_sdacha --run, сырые команды/rc передаются отдельно на SHA кандидата.

## Существующее и выбор

Используются accounting/rounds, subject-mutex и обычная запись START, D11 sankcija_ucheta и существующий runner. Т-А: типизированная SANKCIJA + каноническое разрешение в предке защищённого origin/main, расход следующим START. Т-Б: криптографический токен + отдельный журнал расходов — не выбран из-за нового ключа/доставки/атомарности при адресной боли одного 090 запуска. Самодельный JSON без опубликованного канона не удостоверяет право. Git-author не удостоверяет слово владельца: публикационный канал доверенный, человеческое основание ownerDecision сверяют orchestrator/reviewer, это явно cognitive-only с остаточным риском лжи уполномоченного издателя.

Грамматика/канон v3 находятся в контракте; JSON разбирает стандартная библиотека, канон сравнивается целой самостоятельной строкой. Никаких regex из значений адреса. Ровно прежний mutex охраняет решение и обычный START. Проверка не расходует право, RELEASE/любой исход не восстанавливает его, дубли строк допуска также не восстанавливают. Допуск не является санкцией содержательного D11 и не повышает лимиты Г-3/Г-4.

## Двери

Среда: TMPDIR=<своя копия>/tmp/j; VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck; внешние GIT_AUTHOR_*/GIT_COMMITTER_* сняты. SDACHA_TIMEOUT_SEK=1500, SDACHA_BUDZHET_SEK=3000. Полный check_sdacha и pre_critic запускаются снаружи листа, без рекурсии.

- Model · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --stabs · 0 · 0
- Production-red-v3 · python3 fixtures/workshop_project/judges_policy_229/production_red_v3.py · 0 · 0
- Catalog · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --sintaksis · 0 · 0
- Context · python3 fixtures/workshop_project/judges_policy_229/context.py · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/229-g1-g9-judges-policy.md · 0 · 0
- Spec-ready · bash scripts/check_spec_ready.sh . contracts/229-g1-g9-judges-policy.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Provodka · bash scripts/check_provodka.sh . contracts/229-g1-g9-judges-policy.md · 0 · 0
- Profile-seed · python3 fixtures/workshop_project/judges_policy_229/profile_seed_229f.py · 0 · 0
- Consumers · bash scripts/check_consumers.sh . contracts/229-g1-g9-judges-policy.md · 0 · 0

Production-red-v3 — только приёмка ДО реализации: требует rc 1 настоящего полного W --repo . и точного множества новых положительных красных клеток, не подавляет произвольные падения. После реализации потребитель — W --repo . с rc 0; этот предреализационный адаптер не является rollout-гейтом.

## Карта классов

- К-01 · чисто · вход: все двери листа и check_sdacha --run на кандидате, без рекурсивных команд · - · -
- К-02 · чисто · вход: прямое слово R-0780/V-0339 и дословная переданная РАЗРЕШИЛ-ВЛАДЕЛЕЦ строка тела коммита; v3 добавляет только технический адресный допуск · - · -
- К-03 · чисто · вход: context.py и precision по живым frozen-блобам; Г-1…Г-9, D11/208, модель-факт/222, свежесть/224 сохранены · - · -
- К-04 · чисто · вход: зоны architect из frozen/229/2; production/registry/CI не меняются · - · -
- К-05 · чисто · вход: дополнение v3 содержит наблюдаемые инварианты и rc-команды, не замороженный перечень клеток · - · -
- К-06 · чисто · вход: отсутствие инструмента/таймаут runner → rc 2; предметный отказ различается по rc/диагнозу/нулю START · - · -
- К-07 · чисто · вход: настоящий --sudit/--osvobodit, Git plumbing, resolver; honest model и старые production-клетки; Git/resolver не двойники · - · -
- К-08 · чисто · вход: MUTATIONS в build.py и source.json; каждая связь исполняется отдельно после честного контроля · - · -
- К-09 · чисто · вход: оба технических счётчика, stop/arbiter, каждый компонент адреса, отсутствие/битая запись, неподтверждённая публикация, расход/повтор строки, содержательный круг · - · -
- К-10 · чисто · вход: ровно один обычный адресный START в append-only суффиксе, прежний отказ без START, неизменные config/профиль; не подстрока в произвольном поле · - · -
- К-11 · чисто · вход: ожидания/история/config сняты в память до субъекта; приватный bare origin; grant-future-refs сравнивает accounting до/после более позднего своего и чужого frozen-тега · - · -
- К-12 · чисто · вход: стандартные JSON/Git, canonical json.dumps и полнострочная сверка; bash -n/Python ast/pinned shellcheck; нового самописного парсера нет · - · -
- К-13 · чисто · вход: канал подлинности — защищённый origin/main, не author/причина SANKCIJA; недоказуемое человеческое намерение отдельно cognitive-only с ловцом reviewer/владелец · - · -
- К-14 · чисто · вход: честный технический допуск остаётся зелёным при иных исходах/stop, повторный accounting без START не расходует право; обычные санкции содержательного повтора остались в phase-cells · - · -
- К-15 · чисто · вход: --catalog считает CASES/MUTATIONS, build.py считает материальные носители/связи; source.json генерируется, а не правится вручную · - · -
- К-16 · чисто · вход: риск безопасности допуска объявлен; техническое право не даёт содержательного полномочия; модель угроз называет публикационную/человеческую границы · - · -
- К-17 · н/п · станционные двери без продуктовой модели/writers/isolationKeys · - · -

## Дельта

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-229-v2.md

- К-03 · канон/инструмент · python3 fixtures/workshop_project/judges_policy_229/context.py · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --stabs · 0 · 0

Это новый v3 по слову владельца, не исправление блоков accept v2. Новые адресные мутации реализованы кодом build.py; связи и хеши генерирует source.json. Старые клетки не ослаблены. Модель не предназначена для переноса целиком поверх production: реализатор меняет только accounting и исключение технического kind из D11. Живую запись допуска 090 и rollout исполняет orchestrator после заморозки/реализации, не эта копия.

## Процессное наблюдение

Без А-номера: общий журнал пишется только в main, вне зоны этой ветки. Выбор канала подлинности нельзя заменить Git-author или словами в reason: учёт доступен тому же uid, а имя автора подделывается git -c. Цена ошибки — самодельный допуск через технический предел. Источник — арбитраж 090 §4 и исследование rounds/SANKCIJA. Класс — конструкция доверия. Закрыто разделением защищённой публикации и cognitive-only сверки исходного слова; криптографическое отделение издателя от uid не обещается.
