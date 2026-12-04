# СДАЧА 181 — один носитель ремонта трёх дверей

ПРЕДМЕТ: R-0532; production не входит в пачку architect. Ожидания до вызова, публичные CLI, настоящий Git; зафиксированная база контрольных байтов — probe.BASE. Реальные live check_sdacha 179 и done 218/087 выполняются orchestrator после ремонта на их собственных носителях; R-0543 про PR #1646 не заменён новым исключением.

## Двери

- Catalog · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --stabs · 0 · 0
- Context · fixtures/workshop_project/remont_dverej_181/context.py · 0 · 0
- Wiring · bash scripts/check_provodka.sh . contracts/181-remont-dverej-sdachi-done.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/181-remont-dverej-sdachi-done.md · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/181-remont-dverej-sdachi-done.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0

## Карта классов

- К-01 · чисто · вход: Syntax, Catalog, настоящий validate_std bash, генерация контекстного канона · - · -
- К-02 · чисто · вход: R-0532 дословно и R-0543; только три переданных отказа · - · -
- К-03 · чисто · вход: отдельный контракт в трёх frozen-цепочках по слову владельца; frozen-тексты не правятся · - · -
- К-04 · чисто · вход: source.json и context.py читают LIVE vmax, ПЕРЕСЕЧЕНИЕ из их байтов · - · -
- К-05 · чисто · вход: --repo три двери, --model; полный CLI done с annotated tag на исходном HEAD · - · -
- К-06 · чисто · вход: отсутствующий BASE/якорь/runtime, timeout и пустой каталог дают NOT_IMPLEMENTED rc2, не зачёт стаба · - · -
- К-07 · чисто · вход: установка с собственным Git/committed policy/validators.tsv; повторное использование suite 231/224 · - · -
- К-08 · чисто · вход: --stabs, model.LINKS; named red с точным наблюдением плюс зелёный сосед, не arbitrary rc · - · -
- К-09 · чисто · вход: раздельные map/done/consumer; обе роли done, четыре условия коллизии и приоритет своей зоны · - · -
- К-10 · чисто · вход: ожидаемые rc/трубы/refs/index/HEAD/файлы в памяти; origin consumers — отдельный bare Git · - · -
- К-11 · чисто · вход: BASE контрольных носителей и source.json хешируют прочитанные frozen-объекты; snapshot не команда CI · - · -
- К-12 · чисто · вход: --sintaksis и стандартный валидатор, compile Python без pycache; собственный parser форм не вводится · - · -
- К-13 · чисто · вход: буквальные identity и пути, замкнутый алфавит суффикса; owner identity не используется · - · -
- К-14 · чисто · вход: один blob, чужая фаза, N и N/M, точное имя роли, собственная живая проба · - · -
- К-15 · чисто · вход: --catalog считает данные кода; context.py пересчитывает декларации из source.json · - · -
- К-16 · чисто · вход: Модель угроз; живое закрытие не обещает готовности чужого суда, новый отказ только отчётом · - · -
- К-17 · н/п · продуктовая модель 188 не объявлена; операция продукта не вводится · - · -

## Дельта

Первый сдаточный лист, предыдущего вердикта критика 181 нет.

## Наблюдение процесса

Кандидат main-журнала без самовольной нумерации: копирование scripts/config/registry в disposable установку недостаточно для настоящего читателя исторических карт 232 — требуется ops/server/validators.tsv. Первый honest control обнаружил KARTA_REGISTRY_INVALID до предмета, при этом done/consumers были зелёными; карта после добавления установочных пинов зелена. Цена — один исправленный локальный контроль; класс конструкции installation, родственник 231 scripts-only. Закрыто копированием действительного pinned файла. Общий журнал из wip не редактируется; передать orchestrator для main.

## Свидетельства

Сырые stdout/stderr и rc первичного последовательного прогона acceptance.py лежат в tmp/evidence181. Там сохранён также первый отказ Wiring; финальные wiring/precision, check_sdacha и pre_critic/source предъявлены отдельными командами после исправления формы контракта, а не переписыванием старого лога.

## Фактический замер авторской пачки

База 3b86400f232c57892f9be537f1aef5d93ff28566; production не изменён. Catalog: KLETKI 45 STABY 13. Собственная карта frozen: FROZEN_SOURCES 128 INTERSECTIONS 312 (живые vmax при генерации).

| Команда | raw rc | Наблюдение |
| --- | --- | --- |
| B --repo . --door map | 1 | KLETKI 11 KRASNYH 3; обе CLI-ветви линейной правки и тот же author при другом email |
| B --repo . --door done | 1 | KLETKI 20 KRASNYH 6; SANKCIJA/общая v-форма/диагноз позднего FAIL, отдельно review и adversary |
| B --repo . --door consumer | 1 | KLETKI 14 KRASNYH 1; implementer-b ошибочно получает долг чужой зоны |
| B --stabs | 0 | весь честный контроль зелён; STABY 13 ZHIVYH 0, каждый NAMED_RED True и HONEST_NEIGHBOR True |
| B --sintaksis | 0 | настоящий pinned shellcheck и bash -n; Python compile |
| B --catalog | 0 | 45 клеток, 13 обманок из данных кода |
| check_ceilings.sh . | 0 | потолки в порядке |
| check_spec_ready.sh . CONTRACT | 0 | OK; три предметных red предъявления исполнены |
| check_provodka.sh . CONTRACT | 0 | существующие role-входы сдачи/done; guard-призрак не оставлен |
| check_precision_gate.sh . CONTRACT | 0 | OK на текущем live union |
| check_sdacha.sh . CONTRACT --run | 0 | СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0) |
| pre_critic.sh CONTRACT | 0 | КРИТИК: дверь зелёная |
| check_project_sources.sh --repo . --contract CONTRACT --stage done | 0 | sourceCanon не объявлен; не выдаётся за содержательную сверку канона |

Здесь B — команда из контракта, CONTRACT — contracts/181-remont-dverej-sdachi-done.md. Пин VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.

Полные импортированные носители done содержат старые диагностические классы SC2034/SC2295/SC1010; для их lint-контроля используется прежнее исключение модели 231, только в syntax-scratch. В consumers точечно отмечены существующий межбиблиотечный LIB_ZONES_ROOT (SC2034) и буквальная shell-грамматика census (SC2016). Проверки нового предиката/runner и product-скрипты не отключены; production не правился ради линтера.

Первый локальный wiring-прогон выявил отсутствие границы секции, затем отсутствие прямого hook/CI-вызова выбранных guard-имён. Исправление — штатные существующие role-каналы; pre_critic дополнительно потребовал отдельное поле КОНТЕКСТ: вместо одного markdown-заголовка. Это исправления формы до суда, не новые обязательства продукта.
