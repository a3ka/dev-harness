# СДАЧА 231 v2 — адресное исключение И4 (R-0891 п.6)

Обещание: остальные обязательства 231/1 и 181/1 Д1 неизменны. Только нечисловая метка с точным ПОЛНЫМ blob в опубликованном реестре 232 и call=номеру имени получает номер из реестра (247); иной/незарегистрированный blob — CONFLICT без тега.

§Существующее: прежние 130 клеток, 33 стаба/86 связей source.json сохраняются; установки этих миров не публикуют origin/main реестра и их blob незарегистрированы. Общий exception247.py семьи 224 переиспользует готовые suite/клетки/оракул/стабы 247 из e85b8e4ad87f7e3fba0978fd9d47555604a60522. Registered-мир здесь не дублируется. STAB_BIND задан кодом общего адаптера; каталог печатает отдельный EXCEPTION247 census. Прежняя reference 231 судится регрессом 224 с --legacy-only: исключаются только новые делегированные предъявления 247, все прежние клетки 224 остаются. Новый И4 судится отдельно обеими батареями, не выдается за свойство старой reference.

Наблюдение: реальный CLI, rc/раздельные трубы/annotated done на исходном HEAD; отказ без тега, HEAD неизменен. Ожидания/ключи blob фиксирует 247 в памяти до субъекта; immutable snapshot независим от будущих frozen/refs, отсутствие объекта — rc2 NOT_IMPLEMENTED. Честный контроль precedes адресные стабы: безусловный CONFLICT красен на hit-review; более широкий prefix lookup — на prefix-blob-review. Литералы предметных ожиданий не вычисляются из результата субъекта.

ProductionBefore: --repo . красен только EXCEPTION247 hit-review (RAW_RC 1 при ожидании rc0/annotated done). miss-other-blob-review, no-record-review, prefix-blob-review зелёные (RAW_RC 1, CONFLICT); прежние клетки зелёные. После реализации обе production-команды должны дать rc0; до реализации rc1 является красным предъявлением.

Среда: env -i, PATH станции, LANG=C.UTF-8, HOME=$PWD/tmp/h, TMPDIR=$PWD/tmp/t, GIT_CEILING_DIRECTORIES=$PWD/tmp, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700. Сырые результаты — tmp/vplus-evidence/231-*.stdout/stderr и results.json в рабочей копии. check_sdacha --run и pre_critic запускаются отдельно; саморекурсии листа нет.

## Двери

- ProductionBefore · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --repo . · 1 · 1
- ExceptionBefore · bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --repo . --exception247-only · 1 · 1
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
- К-09 · чисто · вход: same-marker/different-blob, no-record, prefix-blob · - · -
- К-10 · чисто · вход: отказ CONFLICT целой строкой и отсутствие эффекта в 247 · - · -
- К-11 · чисто · вход: ожидания и blob-ключи в памяти до субъекта; immutable Git snapshot · - · -
- К-12 · чисто · вход: готовая 247 suite/схема/стабы, не новый парсер или оракул · - · -
- К-13 · н/п · новые секреты/наружные каналы не вводятся · - · -
- К-14 · чисто · вход: hit-review GREEN и исторический --regression224 контроль · - · -
- К-15 · чисто · вход: --catalog, отдельный EXCEPTION247 census и source.json прежней семьи · - · -
- К-16 · чисто · вход: единственное полномочное исключение И4; прочие поля и F/CID/OBJECT неизменны · - · -
- К-17 · н/п · станционный предмет, продуктовых writer/scope_id нет · - · -

## Дельта

Новый согласованный v+1, не исправительный круг критика. Предыдущие измерения 231/1 сохранены в Git; их повторная проза не является новым листом.

## Наблюдение процесса

Новых процессных дефектов сверх отмеченного в листе 224 не обнаружено; общий журнал А-NN в wip не меняется. Слово владельца и freeze выполняет orchestrator, строка разрешения здесь не присваивается.
