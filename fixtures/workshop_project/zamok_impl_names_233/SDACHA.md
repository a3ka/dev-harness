# Сдаточный лист 233

Кандидат — база 369ab0e1e84f14a6b510d7aadbde468b66900756 плюс только contracts/233 и своя семья; production не изменён. Команды исполняются из корня копии. Среда: VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, VALIDATE_STD_PYTHON=/usr/bin/python3; TMPDIR внутри копии. Порядок и форма — scripts/check_sdacha.sh, карта — roles/critic.md §Связка с автором.

## Двери

- pre_critic · bash scripts/pre_critic.sh --repo . contracts/233-zamok-verdikt-impl-v.md · 0 · 0
- precision · bash scripts/check_precision_gate.sh . contracts/233-zamok-verdikt-impl-v.md · 0 · 0
- spec · bash scripts/check_spec_ready.sh . contracts/233-zamok-verdikt-impl-v.md · 0 · 0
- threats · bash scripts/check_threat_model.sh . contracts/233-zamok-verdikt-impl-v.md · 0 · 0
- ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- provodka_grammar · bash scripts/check_provodka.sh --grammar . contracts/233-zamok-verdikt-impl-v.md · 0 · 0
- model · bash fixtures/workshop_project/zamok_impl_names_233/red_zamok_impl_names_233.sh --model · 0 · 0
- stabs · bash fixtures/workshop_project/zamok_impl_names_233/red_zamok_impl_names_233.sh --stabs · 0 · 0
- catalog · bash fixtures/workshop_project/zamok_impl_names_233/red_zamok_impl_names_233.sh --catalog · 0 · 0
- syntax · bash fixtures/workshop_project/zamok_impl_names_233/red_zamok_impl_names_233.sh --sintaksis · 0 · 0

## Карта классов

- К-01 · чисто · bash scripts/pre_critic.sh --repo . contracts/233-zamok-verdikt-impl-v.md · 0 · 0
- К-02 · чисто · вход: затравка/R-0237 полностью заменена; недоступность живых осечек названа, синтетические миры не выданы за них; sourceCanon не объявлен · - · -
- К-03 · чисто · вход: context.json — git show высших frozen с sha256/коммитами/исходными зонами; раздел Существующее отдельно сохраняет 229 и остальные обязательства двери · - · -
- К-04 · чисто · bash scripts/check_precision_gate.sh . contracts/233-zamok-verdikt-impl-v.md · 0 · 0
- К-05 · чисто · вход: все строки приёмки названы командами с rc, будущая проводка и регресс явно исполняются после реализации · - · -
- К-06 · чисто · вход: Unavailable, ошибка синтаксиса/якоря/таймаут — rc 2; заранее недоступный origin — отдельная ожидаемая клетка rc 2 без изменения состояния · - · -
- К-07 · чисто · вход: --stabs сначала запускает честный reference на том же настоящем CLI; Git-миры автономны, чужие файлы не пишутся · - · -
- К-08 · чисто · вход: mutations() — адресные исполняемые изменения; каждая LINK запускается отдельно, синтаксис мутанта проверяется до предметного предъявления · - · -
- К-09 · чисто · вход: cases() перечисляет обе фазы, роли, исходы, версии и независимые отклонения; remote-only доказывает отсутствие объекта локально до двери · - · -
- К-10 · чисто · вход: exercise() сравнивает полный rc/stdout/stderr, старые байты ledger, форму нового RELEASE, снятие занятия и мьютекса; отказ сохраняет holder · - · -
- К-11 · чисто · вход: oracle — immutable Case в памяти родителя до вызова; before ledger/holder захвачены заранее; actual после субъекта не становится ожиданием · - · -
- К-12 · чисто · вход: bash -n, pinned shellcheck, ast.parse, json.loads и Git plumbing; новый формат или свой валидатор production не вводится · - · -
- К-13 · н/п · секретов и секретного вывода в предмете нет; наружные строки CLI сравниваются целиком · - · -
- К-14 · чисто · вход: запреты аутентичности имеют честные парные legacy/impl accept/FAIL, точное имя с точкой в holder, локальный/remote-only и yield/normal_exit · - · -
- К-15 · чисто · вход: каталог печатает CELL/LINK отдельно и суммарно; сверка independent wc -l каталога; counts в контракте не заморожены · - · -
- К-16 · чисто · вход: рисковый — ложная причина освобождения меняет право на повтор; модель угроз не обещает полномочия Git при общем uid · - · -
- К-17 · н/п · станционная дверь без закреплённой продуктовой модели 188; АРХИТЕКТУРА и граница указаны в контракте · - · -

## Дельта

Первый вызов 233; предыдущего вердикта и блоков исправительного круга нет.

## Измерения и граница сдачи

Первый честный --stabs: rc 0, CELLS=80 KRASNYE=0, MUTANTS=16 LINKS=34 ZHIVYH=0. До-реализационный --repo .: rc 1, CELLS=80 KRASNYE=21; все красные — положительные impl-вердикты, остальные клетки зелёные. --sintaksis: rc 0. Числа получены из прогона, не критерий достаточности. Сдаточная дверь исполняет каждый ряд и сверяет фактический rc; stdout платного субъекта не маскируется обёрткой.

Полная check_provodka без --grammar до CI ожидаемо не готова: orchestrator ещё не создал свой step. CI и production вне зоны architect и не менялись. Регрессы 167/208/211/140/парсинг после реализации не выдаются здесь за уже пройденные.

## Рефлексия процесса

Образец 231 и main HANDOFF данного среза отстают от выданного контекста; дерево важнее ожидаемого названия. Первый вызов zones_load с унаследованным PATH дал иной набор владельцев CI, чем precision-гейт с PATH=/usr/bin:/bin; сверка передана на прямые git show всех высших frozen, окончательный допуск — каноническому precision. Цена: один дополнительный цикл формы, без изменения предмета. Запись общего А-журнала здесь не коммитится: задание разрешает только контракт/семью, журнал должен писаться в main; факт передаётся оркестратору в докладе.
