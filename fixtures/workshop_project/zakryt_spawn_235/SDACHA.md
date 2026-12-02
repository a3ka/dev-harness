# Сдаточный лист 235/1 — историческая сдача

Черновик варианта (Б) меняет oracle/reference и адресные мутации без production
и без изменения frozen. Текущие команды, результаты и границы этой пачки:
`DRAFT_v2_B_cells/ZAMER_B_CELLS.md`. Приведённые ниже двери и замеры относятся
к указанному историческому кандидату 235/1, не к незамороженному v2.

Кандидат ПОСЛЕ: 0113a6bd890ffc250eb06373e57ecb2176f1a4f2 (Impl235w) поверх 9715435f7 (семья по Adv235 К-01/К-02) и OBJECT 98f00e3f7ff81c94e1ebeebb30c430db7ce64f69. Здесь редактируется только лист; frozen-контракт, production, клетки/мутанты/эталон, чужие frozen и CI неизменны. Замеры выполнены последовательно в нейтральном одноразовом клоне ssh://git@github.com/a3ka/dev-harness.git: /tmp/dev-harness-verify/architect235h-20261201-t94c819897; два коммита кандидата и frozen-refs перенесены из своей копии без push. Команды — от корня клона. Среда: VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, VALIDATE_STD_PYTHON=/usr/bin/python3; SDACHA_TIMEOUT_SEK=1200, SDACHA_BUDZHET_SEK=3000. Колонки rc — текущие исполняемые ожидания, сверяемые check_sdacha --run; рекурсию pre_critic разрывает штатный SDACHA_OKRUG. Историческое ДО ниже не является ожиданием на кандидате ПОСЛЕ.

## Двери

- pre_critic · bash scripts/pre_critic.sh --repo . contracts/235-zakryt-spawn.md · 0 · 0
- precision · bash scripts/check_precision_gate.sh . contracts/235-zakryt-spawn.md · 0 · 0
- spec · bash scripts/check_spec_ready.sh . contracts/235-zakryt-spawn.md · 0 · 0
- threats · bash scripts/check_threat_model.sh . contracts/235-zakryt-spawn.md · 0 · 0
- ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- provodka_grammar · bash scripts/check_provodka.sh --grammar . contracts/235-zakryt-spawn.md · 0 · 0
- product_after · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --repo . · 0 · 0
- model · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --model · 0 · 0
- stabs · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --stabs · 0 · 0
- catalog · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --catalog · 0 · 0
- syntax · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --sintaksis · 0 · 0
- context · fixtures/workshop_project/zakryt_spawn_235/context.py · 0 · 0
- parsing_selfapplication · bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta · 0 · 0
- frozen_140_residue · bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh · 1 · 1

## Карта классов

- К-01 · чисто · bash scripts/pre_critic.sh --repo . contracts/235-zakryt-spawn.md · 0 · 0
- К-02 · чисто · вход: R-0248/R-0250 и все пункты bootstrap заменены контрактом; ядро, четыре сессии, свой реестр, отсутствие/неудостоверенность и срок после утверждения снимка 11 сохранены; live не выдан за модель · - · -
- К-03 · чисто · вход: context.py получает наибольшие frozen через git show tag^{commit}:path; context.json с commit/sha256/исходными зонами/выдержками; требуется полномочный v+1 140, чужой frozen не правился · - · -
- К-04 · чисто · bash scripts/check_precision_gate.sh . contracts/235-zakryt-spawn.md · 0 · 0
- К-05 · чисто · вход: каждая приёмка несёт команду/код; живые пробы адресованы оператору четырёх сессий и докладу done, не объявлены выполненными до реализации · - · -
- К-06 · чисто · вход: ошибка setup/runtime, timeout, пустая выборка, нерабочий якорь, синтаксис мутации и битый JSON дают rc 2; недоступность предметного реестра отдельно ожидается как rc 1 именованного отказа · - · -
- К-07 · чисто · вход: build.py строит исполняемый reference поверх настоящих pinned CLI/TS; --stabs сперва выполняет честный контроль; flow использует существующий World161, настоящий make_task/dual-control/spawn и реальный worktree · - · -
- К-08 · чисто · вход: mutations() содержит исполняемые адресные изменения, --stabs судит каждую LINK отдельно; удаление резервного пути привязано к отдельным закрытым клеткам обоих миров с проверкой кратности якоря build.replace; числа каталога и новые клетки — source.json · - · -
- К-09 · чисто · вход: cells() дополнен отсутствующим профилем в обоих мирах: резервный лист с закрытым/открытым номером, отсутствие обоих файлов, существующий стандартный открытый/пустой лист над закрытым резервным; остальные клетки сохранены · - · -
- К-10 · чисто · вход: сравниваются полный отказ и before/after файлов с .git, refs/worktree, state/pin/runtime; hook — настоящий tool_call с JSON-ответом; open реально допускается, pack→spawn материализует worktree · - · -
- К-11 · чисто · вход: immutable Cell/причина и before-снимки живут в памяти родителя до вызова; subject не производит ожидание на своём диске, замок/refs после вызова не становятся оракулом · - · -
- К-12 · чисто · вход: ast.parse/json.loads, настоящий Git, bash -n и pinned validate_std/shellcheck shell-entry; TSV/path читает существующий predmet_zakryt, не новая грамматика · - · -
- К-13 · н/п · предмет не читает секреты/живые ops.env; только искусственные Git/профили и общедоступный policy-blob · - · -
- К-14 · чисто · вход: closed/open/absent/empty, prefix/other-field, dangling/внутренняя допустимая ссылка, no-LF, custom path; reviewer-open несёт реальную сдачу adversary; PROCESS-EKRANY open удостоверен настоящим policy Git-blob · - · -
- К-15 · чисто · вход: --catalog считает непустые CELL/LINK и проверяет концы; контракт не дублирует counts; context.py проверяет побайтный generated census, цифры берутся из вывода · - · -
- К-16 · чисто · вход: рисковый по авторизации спавна; граница различает установленное ядро/свой реестр, owner-права и внешний запуск вне launcher; adversary до reviewer · - · -
- К-17 · н/п · станционный предмет без продуктовой модели 188; АРХИТЕКТУРА и sourceCanon-граница заданы в контракте · - · -

## Дельта

Вход исправительного круга: `wip/235/adversary:verdicts/adversary/contracts-235-impl-v1.md`, OBJECT 98f00e3f7, FAIL вызова 1, К-01/К-02. Контракт 235/1 остаётся неизменным.

- К-01 · клетка · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --stabs · 0 · 0
- К-02 · клетка · bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh --model · 0 · 0

К-01: недоступность × все CLI/прямые роли/flat и batch × наличие/отсутствие закрытой строки; лист-висячая ссылка, каталог, chmod 000, битый профиль, побег, родитель-ссылка, пустой/нечитаемый reader. Ожидание и before-снимок в памяти до вызова. make/явный spawn/авто-spawn используют настоящий World161 с паком/минтом; авто-номер определяется реальными refs. Честные соседи — удостоверенное отсутствие и прочитанный лист без нужной строки. prepare проходит closure/публикацию ветки и сохраняет настоящий старый CHECK_NO_LEAK_KRASEN: создание снимка прямо запрещено заданием; детектор не подменяется и rc 0 самой prepare не заявляется.

К-02: hook/прямой sudit × arbiter/подлинный PROCESS-EKRANY × одинаковые/разные закрытые номера и оба порядка открытого/закрытого. Ожидается BITYJ_VHOD до эффекта; одна строка SUBJECT остаётся честным зелёным соседом старых клеток. Каждый LINK имеет отдельный честный контроль непосредственно перед предъявлением; runtime/syntax/timeout не засчитываются поимкой.

Остатки проверки закрыты адресно: уже выданный pin → закрытие → повторный pin, TAB-less и CRLF, отсутствующая общая дверь перед PROCESS-EKRANY. TAB-less/CRLF фиксируют прежнее поведение за пределами конформной LF/TSV-грамматики, не вводят новое обязательство парсера. Честный исход для этих входов и pin уже зелёный в продукте; краснота обязательна их мутантам, а не исправной ветви. Связи — только mutations(), не проза frozen-контракта; каталог и source.json несут измеренные числа.

Live census обновляется в context.json/intersections.txt; исторический блок census frozen 235/1 сравнивается с собственным frozen-блобом, не переписывается вслед за новыми заморозками. Дрейф live-артефактов по-прежнему красный.

## Состояние доставки

ДО — историческое измерение Architect235g на OBJECT 98f00e3f7, не текущая исполняемая приёмка: `--repo .` → rc 1, `CELLS=366 KRASNYE=167`. Неудостоверенность молча пропускалась CLI, дубли SUBJECT проходили специальные роли hook/arbiter, отсутствующая дверь пропускала PROCESS-EKRANY. Reference был `CELLS=366 KRASNYE=0`, rc 0; прежний лист прошёл check_sdacha --run с `двери=12 карта=17/17 дельта=2`, но product тогда не был его исполняемой дверью.

ПОСЛЕ — измерено на кандидате 0113a6bd8 в указанном нейтральном клоне: `--repo .` → rc 0, `CELLS=366 KRASNYE=0`; `--model` → rc 0, `CELLS=366 KRASNYE=0`; полный `--stabs` → rc 0, `MUTANTS=34 LINKS=34 ZHIVYH=0` (мутации эталона, не product). `--catalog` → rc 0, `CELLS=366 MUTANTS=34 LINKS=34`; `--sintaksis` → rc 0; `python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py` → rc 0, `FROZEN_SOURCES=130 INTERSECTIONS=335`. Product теперь отдельная исполняемая дверь листа, reference вместо него не подставляется. Живые четыре сессии/тег остаются операторской приёмкой и здесь не заявлены.

Регресс ПОСЛЕ в том же клоне, последовательно: `bash fixtures/_krasnye_104.sh` → rc 0, `ИТОГ 104: rc=0`; `bash fixtures/workshop_project/proektnaja_raskladka_161/red_proektnaja_raskladka_161.sh --repo .` → rc 0, без вывода; `bash fixtures/context_pack_095/red_dver_spawn_manifest.sh` → rc 0, без вывода; `bash fixtures/workshop_project/sessii_136/red_sessii_136.sh` → rc 0, `sessii_136: клеток 87, зелёных 87, красных 0`; `bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta` → rc 0, `БАТАРЕЯ zamok_predmeta: итог 4/4 классов закрыто`. Нейтральный `python3 -B fixtures/workshop_project/spawn_guard_157/probe.py` → rc 0, `KLETKI subject 59 KRASNYH 0`; `python3 -B fixtures/workshop_project/odin_agent_140/process_ekrany_140.py --repo . --evidence fixtures/workshop_project/zakryt_spawn_235/.235h-process-evidence` → rc 0, `F0_RESULTS CHECKS=33 BAD=0` (production.json в каталоге evidence клона).

ОСТАТОК frozen 140: `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh` → rc 1, `KLETKI 245 KRASNYH 21`. Closure-допуск 235 возвращает `REESTR_ZAKRYTIJ_NEDOSTUPEN` раньше прежнего ожидания `PROFIL_NEDOSTUPEN` в мирах битого профиля/реестра; это не зелёный регресс 140. Исполняемая строка frozen_140_residue фиксирует фактический rc 1, не ослабляет frozen-обязательство. По входному свидетельству Impl235w возврат ТОЛЬКО ветви REESTR в zamok_predmeta.sh давал 245/0; здесь откат не выполнялся и 245/0 не заявляется результатом кандидата. Ловец остатка — санкционированный владельцем v+1 140, носитель #1507 после поездов С2: адресная миграция противоречащих клеток, не отключение семьи; этот лист production/клетки/контракты 140 не меняет.

Форма ПОСЛЕ — измерено Architect235j в свежем клоне /tmp/dev-harness-verify/architect235j-c907157c-fresh: `SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=3600 bash scripts/check_sdacha.sh . contracts/235-zakryt-spawn.md --run` → rc 0, `СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=2)`; `bash scripts/pre_critic.sh --repo . contracts/235-zakryt-spawn.md` с теми же SDACHA-переменными → rc 0, `КРИТИК: дверь зелёная`; `bash scripts/check_precision_gate.sh . contracts/235-zakryt-spawn.md` → rc 0, `OK`. Среда этих замеров: VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, VALIDATE_STD_PYTHON=/usr/bin/python3. После clone/fetch число тегов origin/локально — 1470/1470. Census актуализирован `context.py --write` (коммит b6d996a33): повторный `python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py` → rc 0, `FROZEN_SOURCES=133 INTERSECTIONS=347`. Потребовалась одна актуализация census, без повторного fetch; frozen-контракт и исполняемые строки дверей неизменны.

История Architect235h: замер упал на missing-remote — pinned-набор тегов клона отстал от origin, артефакт среды; context 130/335 выше относится к тому историческому набору.

История Architect235i: после fetch тегов check_sdacha красен на context.py — drift census от новых frozen 016/5, 122/7, 233/1; штатное исправление — `context.py --write`, выполнено Architect235j.

## Рефлексия процесса

Обнаружен дефект построения тестового мира: абсолютный путь изолированной копии сам содержит /zones/, а существующий stateRoots берёт первый маркер. Первый reference-прогон создал тестовый START Agent235 для repo/118 вне мира; сразу передан safety-доклад оркестратору с точным внешним адресом, внешняя уборка здесь не выполнялась. Конструкция исправлена фиксированным /proc/<pid родителя>/cwd-алиасом и проверкой физической принадлежности вычисленных state/journal/event путей миру ДО вызова hook. Это не изменение stateRoots и не расширение production-предмета 235. Цена — диагностический цикл и адресная уборка состояния оркестратором. Общий А-журнал не пишется из wip: его зона/нумерация принадлежат main, здесь оставлено ненумерованное свидетельство для переноса.

Исправительный круг: профильный проектный мир не покрывал поддерживаемое отсутствие профиля с резервным листом; декларация сохранения fallback не имела различающего входа (К-08/К-09). Цена — один FAIL критика. Источник — bf57d6879 и его мутация zapasnoj. Класс — конструкция батареи, пропущенная ветвь прежнего читателя. Закрыто клетками без профиля в обоих мирах и адресными мутациями; дополнительных workflow/production-обязательств не введено. Общий А-журнал не изменён: запись только в main вне зоны этого исправления.

Исправление Adv235: независимость состояния реестра от двери не была выражена клетками, поэтому прежняя зелень пропускала К-01; кардинальность SUBJECT была отдана «старой грамматике», которая не судит специальные роли (К-02). Цена — FAIL adversary на зелёной семье. Закрыто произведением входов и адресными мутантами. Дополнительно измерено: generic continue в мутанте sudit не продвигает ручной цикл чтения и приводит к timeout, а не к наблюдаемому обходу; мутант заменён конечным пропуском, timeout не засчитан поимкой. Общий А-журнал в wip не изменён; свидетельство для переноса в main.

Финализация листа: перед precision/check_sdacha нужно обновлять теги origin; census frozen — живое свидетельство, при новом frozen обновляется `context.py --write`, исторический блок frozen-контракта не переписывается. Architect235j синхронизировал теги и актуализировал context.json/intersections.txt в разрешённой зоне; precision, check_sdacha --run и pre_critic дали rc 0. Прямой pre_critic без SDACHA-переменных сперва исчерпал внутренний бюджет листа 900 с (rc 1, 927.34 с); с заданными SDACHA_TIMEOUT_SEK=1800 и SDACHA_BUDZHET_SEK=3600 он завершился rc 0. Урок среды: передавать эти переменные и внешнему pre_critic, не только check_sdacha; ожидания дверей и проверки не ослаблялись. Класс — предпосылка сдачи/актуальность контекста, не дефект closure-продукта. Общий А-журнал в wip не изменён; свидетельство для переноса в main.

## Путь вердикта critic

Вердикт critic: `verdicts/critic/contracts-<N>-v<K>.md`, где K — версия замораживаемого контракта: 235/1 → `verdicts/critic/contracts-235-v1.md`.
Вызовы одной фазы пишутся в один путь; ссылка «без изменений с вызова N.» раскрывается по закоммиченной истории этого пути (`scripts/lib_karta_sdachi.sh`, `scripts/check_verdict_karta.sh`).
Причина записи: Crit235b/Crit235c ошибочно попали в `contracts-235-v2.md`, тогда как FAIL вызова 1 остался в `contracts-235-v1.md`; freeze 235 отказал.
