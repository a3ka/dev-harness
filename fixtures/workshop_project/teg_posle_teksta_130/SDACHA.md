# Сдача 130 v2 — полные Git-пути без потерь

База: 58bad704eb178a9f1579cda9cf690f8c3307a3f7. Адресное усиление батареи
по FAIL adversary на этой базе (wip/130/adversary, contracts-130-impl-v2.md).
Изменяются только fixtures/workshop_project/teg_posle_teksta_130/;
production и замороженный контракт не меняются.

Ожидаемые rc таблицы — критерии, не утверждение о проведённом прогоне.
Production ДО исправления намеренно красен: построчный ls-tree теряет
цитируемые имена, нарушая прежний инвариант ровно одного настоящего файла.
После implementer та же команда обязана дать rc 0; architect ПОСЛЕДНИМ
коммитом переводит строку «Production до исправления» и ожидание полного
--repo в check_v2.sh на rc 0. --model не подменяет итоговый --repo.
Pre-critic не запускается ни прямо, ни через лист (запрет задания).

## Существующее и граница доказательства

Публичный шов — прежние hold/publish и gitw push в собственном bare-origin.
Прежние клетки и их семантика сохранены. Модель меняет только перенос
списка имён: ls-tree -z, массив полных путей и NUL-разбор. Приоритет корня
определяется до draft-фильтра, проектные blob/accept остаются прежними.
Нормализация для draft убирает только выбранный константный префикс;
для blob сохраняется исходный полный путь. Ожидаемые rc, полная причина,
объект тега и main записаны в память до hold/publish. Полный stderr
сравнивается целиком: LF внутри имени не превращается в две причины.

Новое покрытие: LF, кавычка, обратная косая, кириллица и é как второй
настоящий файл; кириллица/é как единственный настоящий плюс точный draft;
проектные LF и Unicode; draft с LF/й — настоящий файл; единственный
LF/кавычка/косая; отрицательные blob/accept на единственном цитируемом пути.
core.quotepath=true задан явно в собственном мире, значения от seed.
Связи стаб → различающий вход → честный сосед заданы кодом podmena.py;
сосед обязан сходиться и на модели, и на той же мутации.

Точные числа 48/29 находятся только в историческом замере v1 контракта;
приёмка v2 замораживает инварианты и rc-команды, не новый каталог.
Live origin, другие читатели NNN-*.md и сквозной done не проверяются.

## Двери

- Синтаксис · bash fixtures/workshop_project/teg_posle_teksta_130/check_v2.sh --syntax · 0 · 0
- Модель · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --model --seed 7 · 0 · 0
- Мутации · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --stabs --seed 7 · 0 · 0
- Каталог · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --catalog · 0 · 0
- Сохранение v1 · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --repo . --legacy --seed 7 · 0 · 0
- Production до исправления · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --repo . --seed 7 · 1 · 1
- Потолки · bash scripts/check_ceilings.sh . · 0 · 0
- Спецификация · bash scripts/check_spec_ready.sh . contracts/130-teg-posle-teksta.md · 0 · 0
- ПРОВОДКА грамматика · bash scripts/check_provodka.sh --grammar . contracts/130-teg-posle-teksta.md · 0 · 0
- Модель угроз · bash scripts/check_threat_model.sh . contracts/130-teg-posle-teksta.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/130-teg-posle-teksta.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: исполнимые двери выше, собственный TMPDIR, нагрузка <24, полная сдача check_sdacha --run · - · -
- К-02 · чисто · вход: адресный FAIL подсчёта полных путей; production и контракт не меняются · - · -
- К-03 · чисто · вход: приоритет корня до исключения draft, тот же blob и accept, проектный fallback сохранены · - · -
- К-04 · чисто · вход: только fixtures/workshop_project/teg_posle_teksta_130/, без CI/реестров/судейских путей · - · -
- К-05 · чисто · вход: production до исправления ожидает rc1, после implementer переводится на rc0 последним коммитом architect · - · -
- К-06 · чисто · вход: неизвестная клетка rc2, новый отказ проверяет полную причину и отсутствие эффекта · - · -
- К-07 · чисто · вход: настоящий Git/Bash CLI, hold/publish в собственном bare-origin без сети · - · -
- К-08 · чисто · вход: восемь адресных мутаций, по каждой честный контроль и не ломающийся на мутации сосед · - · -
- К-09 · чисто · вход: NUL-пути, LF/кавычка/косая/Unicode, корень и проект, единственный и два, точный и похожий draft · - · -
- К-10 · чисто · вход: полный stderr, n=2, blob/accept; main/remote tag/local tag/hold сверены с ожиданиями · - · -
- К-11 · чисто · вход: expected/expected_line/tag_before/main_before в памяти до субъекта · - · -
- К-12 · чисто · вход: bash -n и pinned shellcheck через validate_std, настоящий Git plumbing для объектов · - · -
- К-13 · н/п · вход: синтетические данные собственного Git-мира без секретов · - · -
- К-14 · чисто · вход: точный draft и прежние честные соседи остаются зелёными; NEIGHBORS исполняется на самой мутации · - · -
- К-15 · чисто · вход: --catalog считает массивы кода, run_cells считает реально исполненное, нулевая выборка красна · - · -
- К-16 · чисто · вход: прежний инвариант публикации и модель угроз не ослаблены, новый продуктовый код не пишется · - · -
- К-17 · н/п · вход: станционный скрипт, продуктовые writers/isolationKeys не меняются · - · -

## Дельта

Предыдущий critic FAIL: 7b69c1748 wip/130/critic, OBJECT aca759537b98ee17264645b96b9ae58676c44856.
Прежние закрывающие проектные клетки и мутации сохранены; дополнение —
адресный FAIL adversary OBJECT 58bad704e о цитируемых полных путях.

- К-03 · клетка · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --model --seed 7 · 0 · 0
- К-07 · клетка · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --model --seed 42 · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --stabs --seed 7 · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --stabs --seed 42 · 0 · 0

## Обоснование и наблюдение процесса

Снятие/граница не подходят: ровно один файл — сохранённое frozen-обязательство.
Канон — стандартный NUL-вывод Git, не самописное декодирование C-quoting.
Синтаксический валидатор не доказывает подсчёт и эффект публикации: это
предъявляют клетки через прежний CLI с независимыми ожиданиями.

Предыдущий лист сохранял исполнимый pre_critic при запрете его запуска,
что делало запрещённым и check_sdacha --run. Здесь нет этой двери, а
отсутствие прогона pre_critic названо явно; прочие штатные двери сохранены.
Общий А-журнал в wip не меняется: запись с номером допустима только на main.

## Фактические измерения этой пачки

check_v2.sh --batteries → rc 0, CHECK_V2 mismatches 0 (146.53 с).
Каталог до: CELLS 67 / STABS 48; после: CELLS 83 / STABS 56.
Независимая мера — реально исполненные моделью клетки 83/83 и мутации
56/56 на seed 7 и 42, каждый rc 0. Все восемь честных соседей сходятся
также на соответствующих мутациях при обоих seed.
Production --repo . --seed 7 → rc 1, 83 клетки, сошлось 67,
расхождений 16: РОВНО c68–c83. Прежние c01–c67 сошлись.
Из них c68–c72/c75/c77/c78 ошибочно публикуют два настоящих файла;
c73/c74/c76/c79–c81 отказывают n=0 вместо допуска единственного файла;
c82/c83 отказывают счётчиком вместо ожидаемой причины blob/accept.
--repo . --legacy --seed 7 → rc 0, 48/48;
--stabs --legacy --seed 7 → rc 0, 29/29; неизвестная клетка → rc 2.

check_v2.sh --syntax → rc 0 (1.08 с): три стандартных bash-валидатора
для раннера, модели и wrapper, каждый rc 0.
check_spec_ready, check_ceilings, check_provodka --grammar,
check_threat_model и check_precision_gate → каждый rc 0
(последовательная цепочка с &&, суммарно 16.14 с).

Один полный LF/кавычка/косая путь допускается моделью (c79–c81);
LF с другим blob и кавычка без accept дают точную ожидаемую причину
(c82/c83). Сама сверка rev-parse/blob и accept в модели не менялась.
Production до этих сверок не доходит: теряет единственный путь и даёт n=0.
Независимый дефект blob-сверки после восстановления пути не наблюдён.

NOT_RUN: pre_critic (прямо и косвенно), live push в origin установки,
исправленная production-реализация (следующая пачка implementer), чужие
батареи, сквозной done и другие читатели. В этой ветке нет push в origin.

SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=600 check_v2.sh --sdacha
→ rc 0 (171.66 с); внутри выполнен штатный
bash scripts/check_sdacha.sh . contracts/130-teg-posle-teksta.md --run:
«СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=4)».
Ни одна дверь листа не вызывает pre_critic.
