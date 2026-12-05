# СДАЧА 241 — историческая вне зоны, дверь B

ПРЕДМЕТ: R-0589, только тяжесть исторического «коммит вне зоны». Production, старые клетки, дверь A и кап C не изменены автором. Контрольный CLI и библиотеки закреплены на probe.BASE; Git-миры имеют собственные .git и bare origin. Свежесть = непринятость живым origin/main, не c!=HEAD.

## Двери

- Catalog · bash fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh --stabs · 0 · 0
- Context · fixtures/workshop_project/sh7_b_check_zones_241/context.py · 0 · 0
- Wiring · bash scripts/check_provodka.sh . contracts/241-sh7-b-check-zones-istorija.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/241-sh7-b-check-zones-istorija.md · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/241-sh7-b-check-zones-istorija.md · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0

## Карта классов

- К-01 · чисто · вход: Syntax, Catalog, Context, Wiring, Precision, Spec, Ceilings; pre_critic запускает orchestrator · - · -
- К-02 · чисто · вход: дословное R-0589, ADR §2–3, только дверь B, И1–И5 · - · -
- К-03 · чисто · вход: раздел Существующее и перечень заменяемых frozen-строк/старых клеток; источники source.json · - · -
- К-04 · чисто · вход: context.py, source.json, канон intersections.txt; production и legacy-клетки отданы implementer, CI orchestrator · - · -
- К-05 · чисто · вход: --repo . до реализации rc1 адресным RED, --model rc0, --stabs rc0; после реализации --repo . rc0 · - · -
- К-06 · чисто · вход: пропавший snapshot, неоднозначный якорь, runtime/timeout и пустой каталог дают NOT_IMPLEMENTED rc2, не зачёт стаба · - · -
- К-07 · чисто · вход: настоящий bash check_zones и bare origin; --origin-transition проверяет полный→неполный реестр на истории и свежем соседе, с полными трубами и эффектом · - · -
- К-08 · чисто · вход: model.LINKS; история-отказ, свежий-warn, предупреждение без записи, пусто-зелёный и соседи · - · -
- К-09 · чисто · вход: full/--incr, смешанное окно, свежий не-HEAD, неизвестный origin, ложный tracking-ref, mint; значения автора/пути/номера варьируются · - · -
- К-10 · чисто · вход: полные stdout/stderr/rc и HEAD/refs/индекс/файлы, отдельно эффект кеша --incr · - · -
- К-11 · чисто · вход: oracle и ожидаемый эффект снимаются в память до кандидата; installation BASE, собственные Git-миры · - · -
- К-12 · чисто · вход: Python compile, validate_std bash, immutable git archive и побайтный канон; штатный формат workflow-аннотации, не новый parser · - · -
- К-13 · н/п · секреты не читаются и не выводятся; доверенные программные трубы, без нового ввода полномочий · - · -
- К-14 · чисто · вход: свежий внутри зоны, законное пустое окно, другая identity/путь/номер; у каждого стаба адресный честный сосед · - · -
- К-15 · чисто · вход: --catalog считает CASES/LINKS; context.py считает frozen-источники и пересечения; числа не выведены вручную · - · -
- К-16 · чисто · вход: Модель угроз; только повторный аудит принятой истории, свежий отказ и полномочие origin сохранены · - · -
- К-17 · н/п · станционный Git-аудит, продуктовая операция/модель 188 не объявлена · - · -

## Дельта

- К-07 · снятие · bash fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh --origin-transition · 0 · 0

Предыдущий FAIL: origin/wip/241/critic@0823934dd, verdicts/critic/contracts-241-v1.md. Снято только ложное обещание неизменности при изменённом origin, противоречившее сохранённому И3; выбран разрешённый заданием путь Б. Инварианты И1–И5, source.json, пересечения и граница R-0589 не меняются.

ДО правки текста воспроизведено на неизменной честной модели: history FIRST 0 SECOND 1, fresh FIRST 1 SECOND 1, SECOND missing-remote, EFFECT=True; прежнее требование SECOND 0 для истории ложно. ПОСЛЕ та же переходная проба требует прежний отказ неполного реестра, а installation-only клетки сохраняют неизменность результата.

Способ снятие выбран вместо границы/нового валидатора: существующий И3 уже требует fail-closed, а его реальный CLI даёт канон полных труб. Клетки — адресные свидетели К-07 на собственном bare origin, не новый парсер. model.LINKS связывает игнорирование неполноты и rc0 после диагноза с двумя переходными входами; их честные соседи имеют полный реестр. Новые предикаты сравнивают канон rc/stdout/stderr и Git-эффект в обоих состояниях; оба стаба меняют только SECOND, а честные варианты «история»/«свежий» зелены. Числа каталога берутся из --catalog; иных дверей и обязательств не добавлено.


## Наблюдение процесса

Для записи orchestrator в общий журнал main без самовольной А-нумерации: разведка задания назвала check_zones.sh:1389–1391 свежей проверкой, но это ветка профильного mint-признания; отдельного механизма свежести в исходном CLI нет. Конструкция должна назвать границу свежего/истории до тестов; выбран существующий удостоверенный origin/main из 236, чтобы новый разрешённый HEAD не скрывал прежний непринятый коммит. Цена — сверка источника вместо доверия номерам строк. Закрыто явным И1 и адресным head-only-fresh стабом; общий журнал из wip не редактируется.

Первый honest-control обнаружил, что --incr разбирается до позиционного ROOT и берёт текущую директорию: запуск из installation-parent сравнивал toy cache с HEAD авторской копии. Закрыто штатным cwd=ROOT обоих настоящих CLI-вызовов и проверкой байтов кеша; это дефект построителя, не production-свежести. Приёмка фиксирует поддерживаемую форму вызова, не ослабляет результат.

Новая находка вне предмета: в закреплённом check_zones строка zones_violations проходит через pipeline while → bad() в subshell; invalid-prefix-only мир с frozen «ЗОНА agent-x: ../escape» печатал FAIL при rc0. Этот отказ не чинился и не узаконивается 241; передать orchestrator отдельно. Вместо него честный контроль сохранности иных отказов использует отсутствие обязательного объявления (штатный rc1). Нового номера/контракта автор не резервировал.

Первый обязательный spec-прогон: rc1 «зелёный контроль семьи не предъявлен: staged» при уже зелёных model/stabs. Причина — выбор клетки в смешанной fixtures/check_staged/ требовал отдельной канонической staged-пробы по В4, хотя предмет только check_zones. Исправлена граница конструкции: выбрана существующая однопредметная case_dver_minta_priznanie.sh той же двери B, а не добавлена проверка чужой двери и не отключён spec-гейт. Полная сдача до этого отказа не запускалась.

Предварительная попытка check_sdacha --run вернула rc1 ДО исполнения дверей: алфавит команды листа — bash <файл> либо <файл>, а Context был записан как python3 -B <файл>. Исправлено на прямой исполняемый context.py с настоящим shebang. Эта попытка не исполнила ни одной Model-команды листа; единственный полный прогон листа выполняется после исправления формы.

Исправительный круг К-07: создание будущих тегов только в installation не затрагивало remote-реестр мира, хотя прежняя проза обещала более сильное. Цена — один доказанный блок критика. Закрыто отдельным изменением bare origin без изменения локального снимка и явным fail-closed; общий А-журнал в wip не редактируется.

## Свидетельства

Полный вывод обязательных команд и raw rc сохраняет acceptance.py в evidence.txt рядом с листом. Эта команда не запускает pre_critic. В листе ровно одна полная Model-команда; --stabs сам проверяет свой честный контроль, как требуется анти-плацебо. Двухнедельное эксплуатационное наблюдение не выдаётся за прогнанный тест.

## Фактический результат

| Команда | raw rc | Наблюдение |
| --- | --- | --- |
| B --catalog | 0 | KLETKI 18 STABY 10 |
| B --sintaksis | 0 | Python compile, bash -n модели/мутаций и validate_std bash раннера |
| B --model | 0 | KLETKI 18 KRASNYH 0 |
| B --stabs | 0 | STABY 10 ZHIVYH 0; каждый NAMED_RED True и HONEST_NEIGHBOR True |
| B --repo . | 1 | KLETKI 18 KRASNYH 7; адресные исторические RED, не runtime |
| B --origin-transition | 0 | history FIRST 0 SECOND 1; fresh FIRST 1 SECOND 1; missing-remote, EFFECT=True |
| context.py | 0 | Frozen-источники, их байты и производный канон совпали |
| check_ceilings.sh . | 0 | потолки в порядке |
| check_spec_ready.sh . CONTRACT | 0 | OK; zones — объявленная изменяемая семья |
| check_provodka.sh . CONTRACT | 0 | без отказов |
| check_precision_gate.sh . CONTRACT | 0 | OK |
| check_sdacha.sh . CONTRACT --run | 0 | СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=1) |

B — red_sh7_b_241.sh этой семьи, CONTRACT — contracts/241-sh7-b-check-zones-istorija.md. Полные текущие stdout/stderr и raw rc каждой команды — evidence.txt; весь последовательный acceptance.py завершился rc0 за 149.37 с (bg_256). pre_critic не исполнялся. Production и старые клетки ещё не менялись.
