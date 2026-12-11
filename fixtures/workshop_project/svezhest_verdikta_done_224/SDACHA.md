# СДАЧА 224 v3 — адресное исключение И4 (R-0891 п.6)

Обещание: остальные обязательства 224/2 и 181/1 Д1 неизменны; нечисловая метка получает call только по точному полному blob опубликованного реестра 232 с call=номеру имени (247). Иной blob/нет записи — прежний CONFLICT без тега.

§Существующее: прежние 100 клеток и 23 стаба/62 связи source.json не переписываются. Их установки не публикуют origin/main реестра, поэтому их носители незарегистрированы. Registered-мир и его оракул НЕ дублируются: exception247.py вызывает suite батареи 247 из неизменяемого e85b8e4ad87f7e3fba0978fd9d47555604a60522. Новый предметный код двери не написан.

Наблюдение: реальный CLI, rc, раздельные трубы, annotated done на исходном HEAD; отказ без тега, HEAD неизменен. Ожидания/ключи blob снимаются 247 в память до субъекта. Пин не зависит от будущих собственных/чужих frozen; отсутствие объекта — rc2 NOT_IMPLEMENTED. Получение снимка: штатный fetch ветки 247, а не чтение живого ref при проверке.

STAB_BIND задан только кодом exception247.py: полный честный контроль предшествует адресным предъявлениям. Используются исходные стабы/клетки 247, не второй lookup или парсер. Граница шире точного blob краснеет на prefix-blob-review; безусловный CONFLICT — на hit-review. В --catalog отдельный EXCEPTION247 census дополняет прежний каталог, не изменяя его идентификаторы.

ProductionBefore: --repo . красен только EXCEPTION247 hit-review (RAW_RC 1, ожидание rc0/annotated done). miss-other-blob-review, no-record-review и prefix-blob-review зелёные (RAW_RC 1, CONFLICT); все прежние клетки зелёные. После реализации обе production-команды должны дать rc0; до реализации их ожидаемый rc1 — свидетельство красноты, не зелёная production.

Среда: env -i, PATH станции, LANG=C.UTF-8, HOME=$PWD/tmp/h, TMPDIR=$PWD/tmp/t, GIT_CEILING_DIRECTORIES=$PWD/tmp, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700. Сырые результаты — tmp/vplus-evidence/224-*.stdout/stderr и results.json в рабочей копии. Проверки листа и pre_critic выполняются отдельно; они не вызывают себя из листа.

## Двери

- ProductionBefore · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo . · 1 · 1
- ExceptionBefore · bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo . --exception247-only · 1 · 1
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
- К-09 · чисто · вход: same-marker/different-blob, no-record, prefix-blob · - · -
- К-10 · чисто · вход: отказ CONFLICT целой строкой и отсутствие эффекта в 247 · - · -
- К-11 · чисто · вход: ожидания и blob-ключи в памяти до субъекта; immutable Git snapshot · - · -
- К-12 · чисто · вход: готовая 247 suite/схема/стабы, не новый парсер или оракул · - · -
- К-13 · н/п · новые секреты/наружные каналы не вводятся · - · -
- К-14 · чисто · вход: hit-review GREEN и исторический compatibility контроль · - · -
- К-15 · чисто · вход: --catalog, отдельный EXCEPTION247 census и source.json прежней семьи · - · -
- К-16 · чисто · вход: единственное полномочное исключение И4; прочие поля и F/CID/OBJECT неизменны · - · -
- К-17 · н/п · станционный предмет, продуктовых writer/scope_id нет · - · -

## Дельта

Новый согласованный v+1, не исправительный круг критика. Предыдущие измерения 224/2 сохранены в Git; их повторная проза не является новым листом.

## Наблюдение процесса

Новых дефектов конструкции сверх предмета не обнаружено. При fetch существующие локальные frozen tag-object отличаются от origin, но тексты обеих заданных frozen-версий совпали побайтно с main (обе diff rc0); теги не переставлялись. Журнал А-NN в wip не меняется: его запись допускается только коммитом main.
