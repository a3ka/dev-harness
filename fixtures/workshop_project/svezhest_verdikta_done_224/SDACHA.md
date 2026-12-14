# СДАЧА 224 v3 — адресное исключение И4 (R-0891 п.6)

Обещание: остальные обязательства 224/2 и 181/1 Д1 неизменны; нечисловая метка получает call только для explicit/legacy по точному полному blob опубликованного реестра 232 с call=номеру вызова имени (247). Numbered/plain, иной blob, нет записи или несовпадающий call — CONFLICT без тега, также при поколении фазы.

§Существующее: прежние 100 клеток и 23 стаба/62 связи source.json не переписываются. Их установки не публикуют origin/main реестра, поэтому их носители незарегистрированы. exception247.py переиспользует конструктор и оракул 247 из неизменяемого e85b8e4ad87f7e3fba0978fd9d47555604a60522. Обёртка honest_model меняет только предикат допуска режима на explicit/legacy, не числовые правила/lookup/оракул; исходный снимок остаётся адресным мутантом. Правка файлов 247 не нужна: дефект устраним локально в собственной семье. Новый production-код не написан.

Наблюдение: реальный CLI, rc, раздельные трубы, annotated done на исходном HEAD; отказ без тега, HEAD неизменен. Ожидания/ключи blob снимаются 247 в память до субъекта. Пин не зависит от будущих собственных/чужих frozen; отсутствие объекта — rc2 NOT_IMPLEMENTED. Получение снимка: штатный fetch ветки 247, а не чтение живого ref при проверке.

STAB_BIND задан только кодом exception247.py: полный честный контроль предшествует адресным предъявлениям. Исходные no-registry-lookup и prefix-match сохраняются; исходная модель 247 — numbered-allowed. --stabs --exception247-only rc0: обе numbered-клетки у мутанта RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0, честная модель на них GREEN RAW_RC 1. Hit-review (impl-3, call=3), explicit-marker-review и числовые numbered-соседи честной модели GREEN RAW_RC 0 с annotated done; legacy-phase-mismatch-review GREEN RAW_RC 1 без тега. --catalog дополняет прежний каталог, не изменяя его идентификаторы.

Production: до приземления 247 в листе были красны EXCEPTION247 hit-review и explicit-marker-review (обе RAW_RC 1 при ожидании rc0/annotated done). После done 247 зелёные — подтверждено отдельными прогонами `bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .` rc 0 и `bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo . --exception247-only` rc 0 на 90db940e966b019bd40aa1174e852c84d0b8581e (база 7498c3e5ae44008e331c659dc99f6818ef83dc53). Остальные клетки также зелёные. Исторический снимок до реализации: 105f3fa40088166b1ab4250da87d9e6736bc0a37 — родитель implementer-коммита 247 2a83a2a4e4f083d78a1bae4b14397d28993ccfee; предыдущее изменение scripts/done_contract.sh — 8f3bc774436f8198155d99a470c4659f2cc4a1cd. Историческая краснота в этом вызове не воспроизводилась; прежняя запись не выдаётся за новый прогон.

Среда текущих прогонов: TMPDIR=/tmp/dev-harness-verify/arch224k/t (вне дерева), PYTHONDONTWRITEBYTECODE=1, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400. Каждая дверь, включая обе команды дельты, прогнана отдельно и последовательно с timeout 1300. Итоги — SDACHA-EVIDENCE.md рядом с листом. Проверки листа выполняются отдельно и не вызывают себя из листа.

## Двери

- Production · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo . · 0 · 0
- Exception247 · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo . --exception247-only · 0 · 0
- Model · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --stabs · 0 · 0
- Catalog · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --catalog · 0 · 0
- Sintaksis · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --sintaksis · 0 · 0
- Compatibility · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --compatibility · 0 · 0
- IndependentMutants · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --independent-mutants · 0 · 0
- Consumer · bash scripts/check_spec_ready.sh . contracts/224-svezhest-verdikta-done.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери выше, check_sdacha --run и pre_critic в заданной чистой среде · - · -
- К-02 · чисто · вход: task-224-architect-vplus.md, только И4 по R-0891 п.6 · - · -
- К-03 · чисто · вход: закреплённая 247, прежние 224/2 и 181/1 Д1 сохраняются · - · -
- К-04 · чисто · вход: только контракт/собственная семья, production и реестры не меняются · - · -
- К-05 · чисто · вход: полный CLI, трубы/annotated tag/HEAD в 247 suite · - · -
- К-06 · чисто · вход: отсутствие снимка/ошибка инструмента — rc2, не поимка · - · -
- К-07 · чисто · вход: --model, зарегистрированный hit и прежние исторические соседи · - · -
- К-08 · чисто · вход: --stabs, адресные STAB_BIND и прежние связи · - · -
- К-09 · чисто · вход: numbered-marker-review/numbered-phase-marker-review, legacy-phase-mismatch-review и все запрошенные готовые границы 247 · - · -
- К-10 · чисто · вход: отказ CONFLICT целой строкой и отсутствие эффекта в 247 · - · -
- К-11 · чисто · вход: ожидания и blob-ключи в памяти до субъекта; immutable Git snapshot · - · -
- К-12 · чисто · вход: готовая 247 suite/схема/стабы, не новый парсер или оракул · - · -
- К-13 · н/п · новые секреты/наружные каналы не вводятся · - · -
- К-14 · чисто · вход: hit-review GREEN и исторический compatibility контроль · - · -
- К-15 · чисто · вход: --catalog, отдельный EXCEPTION247 census и source.json прежней семьи · - · -
- К-16 · чисто · вход: единственное полномочное исключение И4; прочие поля и F/CID/OBJECT неизменны · - · -
- К-17 · н/п · станционный предмет, продуктовых writer/scope_id нет · - · -

## Дельта

Вердикт: origin/wip/224/critic:verdicts/critic/contracts-224-v3.md, OBJECT af00d876ff8cac049c3cd1b4e5810458d9f4c309, вызов 1/2 FAIL. Б-1 закрыт клеткой: готовый инструмент 247 не защищал границу explicit/legacy, поэтому добавлены только входы к его конструктору, не второй оракул. Honest-модель исправлена локальной заменой единственного предиката режима; его мутация — исходный снимок 247, честные соседи — hit-review/explicit-marker-review и numbered с числовыми вызовами.

- К-08 · клетка · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --stabs --exception247-only · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --model --exception247-only · 0 · 0

Дельта для вызова 2/2:
Б-1, contracts/224 И4/приёмка/модель угроз: режимы explicit/legacy названы явно, numbered/plain не получают исключение, наличие поколения не отменяет сверку call.

Б-1, exception247.py: numbered-marker-review воспроизводит ATTACK-NUMBERED (impl-a3, точный blob, call=3); numbered-phase-marker-review — сосед ATTACK-NUMBERED-PHASE (фаза v2, call=4). Оба честно CONFLICT без тега; STAB_BIND numbered-allowed предъявляет исходную модель каждой клетке отдельно.

Двусторонность: hit-review legacy call=3, explicit-marker-review с фазой v2 и числовые numbered-соседи ставят annotated done; legacy-phase-mismatch-review отвергает call=4 при имени impl-3.

Совет о переиспользовании: добавлены все названные готовые call-mismatch-review, plain-marker-review, no-origin-review, worktree-registry-review, subject-registry-review, duplicate-key-registry, numeric-review.

Исторический совет о ProductionBefore: до реализации 247 explicit-marker-review был записан красным RAW_RC 1; текущие Production/Exception247 подтверждены зелёными отдельными прогонами выше, без изменения клеток и стабов.

## Наблюдение процесса

Текущий исправительный вызов выявил рассогласование задания с CLI: check_sdacha.sh без --run возвращает rc 1 с использованием; отдельного режима проверки только формы у этой базы нет (scripts/check_sdacha.sh:48–51). Это не замаскировано изменением production: форма проверяется в начале полного --run. Origin настроен разрешённой командой, main и wip/224/architect-g получены fetch; push не выполнялся. Новая запись А-NN в wip не создаётся: журнал допускает запись только коммитом main; наблюдение передаётся orchestrator через этот лист.

## Канон после 255

Общий адаптер 224/231 использует immutable c924d2aeb1dd88b985cafada3f1398344f4bdbf1 вместо e85b8e4ad87f7e3fba0978fd9d47555604a60522 (выше — история). Первый коммит копирует канон 255/1 побайтно и добавляет отказные schema-соседи; второй меняет пин адаптера, подключает эти входы/skip-numeric-schema и сохраняет свидетельства. Оба остаются в истории без squash/rebase. Прежние CASES/STAB_BIND/ожидания и эффектный оракул сохранены; numeric-conflict не расширяет нечисловое исключение. Добавлены только valid-сосед и три malformed-соседа канона 255; каждая новая связь исполняется отдельно.

Фактические команды и rc post-255 регенерирует ../done_metki_247/acceptance255.py в evidence-post255.txt; CI-run выполняется из registry/ci-steps.tsv без изменения, кроме замены скачивания shellcheck установленным пином. Исторический SDACHA-EVIDENCE.md не выдаётся за текущий прогон.
