# СДАЧА 231 v2 — адресное исключение И4 (R-0891 п.6)

Обещание: остальные обязательства 231/1 и 181/1 Д1 неизменны. Только нечисловая метка explicit/legacy с точным ПОЛНЫМ blob в опубликованном реестре 232 и call=номеру вызова имени получает номер из реестра (247); numbered/plain, иной blob и несовпадающий call — CONFLICT без тега, также при поколении фазы.

§Существующее: прежние 130 клеток, 33 стаба/86 связей source.json сохраняются; установки этих миров не публикуют origin/main реестра и их blob незарегистрированы. Общий exception247.py семьи 224 переиспользует готовые конструктор/оракул/стабы 247 из e85b8e4ad87f7e3fba0978fd9d47555604a60522. Локальная honest_model исправляет только допуск режима explicit/legacy, исходный снимок — адресный мутант numbered-allowed; файлы 247 не меняются. Новые входы добавлены к прежнему конструктору, registered-мир здесь не дублируется. STAB_BIND — код общего адаптера; каталог печатает EXCEPTION247 census. Прежняя reference 231 судится регрессом 224 с --legacy-only: исключаются только делегированные предъявления 247, все прежние клетки 224 остаются. Новый И4 судится отдельно обеими батареями, не выдается за свойство старой reference.

Наблюдение: реальный CLI, rc/раздельные трубы/annotated done на исходном HEAD; отказ без тега, HEAD неизменен. Ожидания/ключи blob фиксирует 247 в памяти до субъекта; immutable snapshot независим от будущих frozen/refs, отсутствие объекта — rc2 NOT_IMPLEMENTED. Честный контроль precedes адресные стабы: исходный снимок numbered-allowed предъявляется отдельно numbered-marker-review и numbered-phase-marker-review; положительные соседи — legacy hit, explicit hit и числовые numbered. Литералы предметных ожиданий не вычисляются из результата субъекта.

Production / Exception247: до приземления 247 красны EXCEPTION247 hit-review и explicit-marker-review (RAW_RC 1 при ожидании rc0/annotated done). После done 247 зелёные — подтверждено прогоном `bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --repo .` и той же команды с `--exception247-only`, каждая rc 0 на базе 7498c3e5ae44008e331c659dc99f6818ef83dc53 (HEAD 64bcc45b349f4fa2f50dad651f154c0ca4fb0386). Историческая граница: 105f3fa40088166b1ab4250da87d9e6736bc0a37 — родитель реализации 247, коммита 2a83a2a4e4f083d78a1bae4b14397d28993ccfee; на историческом дереве в этой сдаче не воспроизводилось. Остальные клетки и их ожидания неизменны. Измерения каждой двери — [EVIDENCE.md](EVIDENCE.md).

Среда текущей сдачи: TMPDIR=/tmp/dev-harness-verify/arch231k/t (вне дерева), PYTHONDONTWRITEBYTECODE=1, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400. Каждая дверь отдельно исполнена с `timeout 1300`; полный check_sdacha --run — отдельно и последовательно. Саморекурсии листа нет.

## Двери

- Production · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --repo . · 0 · 0
- Exception247 · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --repo . --exception247-only · 0 · 0
- Model · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --stabs · 0 · 0
- Catalog · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --catalog · 0 · 0
- Sintaksis · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --sintaksis · 0 · 0
- Regression224 · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --regression224 · 0 · 0
- Schema · bash scripts/validate_std.sh json config/done_forms.schema.json config/done_forms.json · 0 · 0
- Consumer · bash scripts/check_spec_ready.sh . contracts/231-sovmestimost-doski-224.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери выше, check_sdacha --run и pre_critic в заданной чистой среде · - · -
- К-02 · чисто · вход: task-224-architect-vplus.md, только И4 по R-0891 п.6 · - · -
- К-03 · чисто · вход: согласованные 224 v3/231 v2 до freeze 247, остальные frozen не меняются · - · -
- К-04 · чисто · вход: собственный контракт/семья; общий adapter в коммите 224, production нет · - · -
- К-05 · чисто · вход: полный CLI, трубы/annotated tag/HEAD в 247 suite · - · -
- К-06 · чисто · вход: отсутствие снимка/ошибка инструмента — rc2, не поимка · - · -
- К-07 · чисто · вход: --model, зарегистрированный hit и прежние legacy/215/227 соседи · - · -
- К-08 · чисто · вход: --stabs, адресные STAB_BIND и прежние связи · - · -
- К-09 · чисто · вход: numbered-marker-review/numbered-phase-marker-review, legacy-phase-mismatch-review и все запрошенные готовые границы 247 · - · -
- К-10 · чисто · вход: отказ CONFLICT целой строкой и отсутствие эффекта в 247 · - · -
- К-11 · чисто · вход: ожидания и blob-ключи в памяти до субъекта; immutable Git snapshot · - · -
- К-12 · чисто · вход: готовая 247 suite/схема/стабы, не новый парсер или оракул · - · -
- К-13 · н/п · новые секреты/наружные каналы не вводятся · - · -
- К-14 · чисто · вход: hit-review GREEN и исторический --regression224 контроль · - · -
- К-15 · чисто · вход: --catalog, отдельный EXCEPTION247 census и source.json прежней семьи · - · -
- К-16 · чисто · вход: единственное полномочное исключение И4; прочие поля и F/CID/OBJECT неизменны · - · -
- К-17 · н/п · станционный предмет, продуктовых writer/scope_id нет · - · -

## Дельта

Только общий дефект Б-1 вердикта 224 v3 (OBJECT af00d876ff8cac049c3cd1b4e5810458d9f4c309, вызов 1/2); вердикт 231 не предполагается. Приёмка, И4 и модель угроз уточняют границу explicit/legacy и равенство call номеру имени. Общий адаптер доставляется отдельным коммитом 224; эта батарея вызывает его без второго оракула.

- К-08 · клетка · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --stabs --exception247-only · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --model --exception247-only · 0 · 0

Б-1: numbered-marker-review (ATTACK-NUMBERED, impl-a3/call=3) и numbered-phase-marker-review (фаза v2/call=4) различают исходный snapshot-мутант и честный отказ; обе связи STAB_BIND исполняются отдельно. Двусторонность — hit-review impl-3/call=3, explicit-marker-review и числовые numbered-соседи; call≠номеру при поколении проверяет legacy-phase-mismatch-review. Причина новой клетки: готовый оракул переиспользован, но его каталог не содержал входов numbered/phase.

Оба совета 224 применены адресно: переиспользованы все перечисленные готовые границы 247; Production в листе/приёмке перечисляет legacy и explicit hit. Других обязательств, дверей и исправлений по невыданному вердикту 231 нет.

## Наблюдение процесса

Запрошенный формы-only вызов check_sdacha без --run отсутствует в CLI этой базы (usage, rc 1); факт сообщён orchestrator и записан в EVIDENCE.md, форма и все двери проверены полным --run с rc 0. Общий журнал А-NN в wip не меняется. Слово владельца и freeze выполняет orchestrator, строка разрешения здесь не присваивается.

## Канон после 255

Общий адаптер 224/231 использует immutable c924d2aeb1dd88b985cafada3f1398344f4bdbf1 вместо e85b8e4ad87f7e3fba0978fd9d47555604a60522 (выше — история). Первый коммит копирует канон 255/1 побайтно и добавляет отказные schema-соседи; второй меняет пин адаптера, подключает эти входы/skip-numeric-schema и сохраняет свидетельства. Оба остаются в истории без squash/rebase. Прежние CASES/STAB_BIND/ожидания и эффектный оракул сохранены; numeric-conflict не расширяет нечисловое исключение. Добавлены только valid-сосед и три malformed-соседа канона 255; каждая новая связь исполняется отдельно.

Фактические команды и rc post-255 регенерирует ../done_metki_247/acceptance255.py в evidence-post255.txt; CI-run выполняется из registry/ci-steps.tsv без изменения, кроме замены скачивания shellcheck установленным пином. Исторический EVIDENCE.md не выдаётся за текущий прогон.
