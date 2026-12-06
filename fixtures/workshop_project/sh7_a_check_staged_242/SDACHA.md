# СДАЧА 242 — SH-7 дверь A, staged-ветка

ПРЕДМЕТ: R-0589 и owner-затравка R-0647. Только тяжесть «вне своей ветки wip/» при именованной чужой wip; main/detached/non-wip и staged-зона остаются hard. Production, прежние клетки, CI и frozen-тексты архитектором не изменены. Рисковый предмет: после implementer — adversary → reviewer.

## Двери

- Catalog · bash fixtures/workshop_project/sh7_a_check_staged_242/red_sh7_a_242.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/sh7_a_check_staged_242/red_sh7_a_242.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/sh7_a_check_staged_242/red_sh7_a_242.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/sh7_a_check_staged_242/red_sh7_a_242.sh --stabs · 0 · 0
- Context · fixtures/workshop_project/sh7_a_check_staged_242/context.py · 0 · 0
- Wiring · bash scripts/check_provodka.sh . contracts/242-sh7-a-check-staged-vetka.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/242-sh7-a-check-staged-vetka.md · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/242-sh7-a-check-staged-vetka.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0

## Карта классов

- К-01 · чисто · вход: Catalog, Syntax, Wiring, Precision, Spec, Ceilings; pre_critic запускает только orchestrator · - · -
- К-02 · чисто · вход: дословное R-0589, owner-затравка R-0647, граница A после done 241; И1–И5 · - · -
- К-03 · чисто · вход: frozen 018/1:31–45,90–117,169–177, замена Р2/Р4; 080 Б-1 остаётся known-red; immutable source.json · - · -
- К-04 · чисто · вход: context.py и канон intersections.txt; каждому production/legacy/CI пути назван исполнитель · - · -
- К-05 · чисто · вход: --repo . до реализации rc1 адресными RED, после rc0; --model/--stabs и двери формы rc0 · - · -
- К-06 · чисто · вход: snapshot/runtime/timeout/неуникальный якорь дают NOT_IMPLEMENTED rc2; первичная ошибка якоря реально дала rc2, не смерть стаба · - · -
- К-07 · чисто · вход: --model запускает настоящий CLI в отдельной installation, пустой file-config, identity env; warning и hard клетки зелены · - · -
- К-08 · чисто · вход: model.LINKS, --stabs; main/detached/non-wip, потеря записи/предупреждения, зона, ошибка Git и mint различаются адресно · - · -
- К-09 · чисто · вход: own/иной NNN/foreign/похожая/suffix/nested с парными outside, control, empty identity, mint, пустой и непустой stdout ошибки ветки · - · -
- К-10 · чисто · вход: сравниваются rc, полные stdout/stderr и HEAD/refs/индекс/config/рабочие файлы до и после кандидата · - · -
- К-11 · чисто · вход: baseline и ожидаемый результат снимаются в память до кандидата; installation BASE, собственные .git мира и mint-origin · - · -
- К-12 · чисто · вход: git plumbing, tar archive BASE, compile Python без pycache, bash -n моделей/мутаций и validate_std bash; frozen-зоны и пересечения генерируются одним context.py · - · -
- К-13 · н/п · секреты не читаются, новых credentials и профилей нет · - · -
- К-14 · чисто · вход: каждый стаб сохраняет свой честный сосед; own другого номера, nested-own и suffix-only без собственной ветки остаются зелёными · - · -
- К-15 · чисто · вход: --catalog: KLETKI 33 STABY 13; context: FROZEN_SOURCES 139 INTERSECTIONS 320; списки генерируются из исходных структур · - · -
- К-16 · чисто · вход: рисковый класс по изоляции записи; НЕ ЗАЩИЩАЕТ называет сознательно пониженное ограничение и замещающие механизмы · - · -
- К-17 · н/п · станционный Git-guard, продуктовая модель 188 не объявлена · - · -

## Фактический результат

B — bash fixtures/workshop_project/sh7_a_check_staged_242/red_sh7_a_242.sh; CONTRACT — contracts/242-sh7-a-check-staged-vetka.md.

| Команда | raw rc | Сырой итог |
| --- | --- | --- |
| B --catalog | 0 | KLETKI 33 STABY 13 |
| B --sintaksis | 0 | compile Python, bash -n моделей/мутаций, validate_std bash |
| B --model | 0 | KLETKI 33 KRASNYH 0 |
| B --stabs | 0 | STABY 13 ZHIVYH 0; все NAMED_RED True HONEST_NEIGHBOR True |
| B --repo . | 1 | KLETKI 33 KRASNYH 15; адресные foreign/similar/suffix/nested-foreign, их outside/control, future-foreign и branch-error-output |
| context.py | 0 | FROZEN_SOURCES 139 INTERSECTIONS 320 |
| check_ceilings.sh . | 0 | потолки в порядке |
| check_spec_ready.sh . CONTRACT | 0 | OK; семья staged в правке, В4 судит critic |
| check_provodka.sh . CONTRACT | 0 | отказов нет |
| check_precision_gate.sh . CONTRACT | 0 | OK; staged в правке, задача (б) пропущена штатным гейтом |

Полный вывод обеих труб и raw rc сохраняет acceptance.py в evidence.txt. Приёмка исполнялась последовательно с TMPDIR=<копия>/tmp/j и pinned shellcheck 0.11.0. Полный первый успешный acceptance.py: rc0, 84.11 с. После него уточнено только имя существующей CI-проводки: не несуществующий check:staged, а check_staged в шарде ap3 (registry/ci-steps.tsv:276); смысл И1–И5 и батарея не менялись. Финальный check_sdacha --run повторяет двери листа на этом тексте; его сырой результат дописывается acceptance.py --submission в evidence.txt. pre_critic не исполнялся.

## Замена прежних клеток

Implementer получает только case_vetka_chuzhaja_wip.sh:1,5–15,25,27–34 и case_vetka_pohozhaja_wip.sh:1,5–17,27,29–36: явная проверка rc0/предупреждения/аннотации вместо старого Р2/Р4 и финальный красный outside с причиной «ОТКАЗ: вне зоны:». Р1/Р3 и known_residual_vetka_sudja_i_vladelec.sh не меняются. Stub_s9:214–261 не требует миграции: sandbox д'2 (red_dver_bugfiks_080.sh:806–849,876–900) не создаёт frozen-зон, env-bot уходит в «не судится» до веточного блока; дефект стаба — только file-config email, а не дверь A.

## Наблюдение процесса

Для orchestrator в общий журнал main, без самовольной А-нумерации из wip: задание приписывало отказ форме wip/NNN/group/orchestrator, но фактический предикат 018 сравнивает последний компонент и уже пропускает её. Цена — сверка одной ветви до конструирования модели, без платного суда. Класс конструкции: классы боли надо сопоставлять с фактическим входом, не переносить диагноз на все примеры. Закрыто отдельными nested-own и nested-foreign с парными outside-клетками; «каждая групповая ветка предупреждает» не обещается.

Первый syntax-прогон rc2 ANCHOR_NOT_UNIQUE для условия main внутри mint: строка с 12 пробелами как подстрока совпала и со строкой с 16. Исправлен адресный якорь мутации добавлением начала строки и полной нужной indentation ADD-ветви. Честный контроль был зелёным до этого; все мутации после исправления проходят bash -n и различаются --stabs. Это ремонт проверяющего, не новый отказ продукта.

Отдельно сохранён урок 241: будущие frozen-теги installation не меняют Git-мир; будущие теги на его настоящем origin меняют полноту реестра, поэтому неизменности тогда не обещаем. При ошибке symbolic-ref с непустым stdout старый production допускает own-строку (адресный RED branch-error-output); требуемая заданием fail-closed граница предъявлена явно, а не скрыта rc0. Других найденных классов отказа в предмет не добавлено.

Итог финальной сдачи: acceptance.py --submission → raw rc0, 80.44 с; `bash scripts/check_sdacha.sh . contracts/242-sh7-a-check-staged-vetka.md --run` → rc0, «СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)». Все двери листа выполнены на окончательном тексте контракта; полный stdout/stderr — evidence.txt:293–300. Критик и production-прогоны после реализации не подменялись этим результатом.
