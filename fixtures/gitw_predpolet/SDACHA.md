# WT-071-234 — путь А, 2026-12-07

Добавлены только клетки, модель и обманные стабы; frozen 071/3 и production не изменены.
База — `scripts/lib_agent_state.sh` (source), не вторая формула. Оба toy-потребителя
копируют этот sibling. Ключ размещения — SHA-256 canonical ROOT без LF, первые восемь
hex-символов, как `spawn_agent.sh:687–691`; это не hash общего `.git` манифеста.

Демаркация: linked-WT строятся настоящим Git. Новая нога допускает только canonical
`<agent_state_base>/dev-harness-worktrees/<hash ROOT>/wip-NNN-автор` с совпадающей
`refs/heads/wip/NNN/автор`, собственным toplevel и общим git-common-dir push-репозитория.
Старый TMPDIR-допуск и runtime/isolated не заменены. Негативные клетки портят только
адресный факт; получатель, HEAD и ожидаемая причина зафиксированы до push.
Разрешённый symlink самой базы имеет зелёного соседа; symlink/`..`, уводящие кандидата
наружу, отказаны. Отсутствие HOME и относительная база не дают нового допуска.

Новые входы — `STATE_CASES` в `provenance_071.py`, привязки — `MUTANTS` там же.
До: адресный production `CELLS=28 GREEN=28 RED=0`; GC scope — восемь из восьми.
После: модель допуска `CELLS=47 GREEN=47 RED=0`, rc 0; мутации допуска
`STABS=20 CAUGHT=20 RED=0`, rc 0, каждый neighbour=True.
Полный `bash fixtures/_krasnye_071.sh`: rc 1, 1259.12 с; адресный production
`CELLS=47 GREEN=43 RED=4`, красны только четыре STATE_GREEN:
state-override-live, state-xdg-live, state-home-live, state-base-alias-live.
Все прежние адресные входы зелены. Старый shell-пакет не прекращается из-за новой
адресной красноты: `честные клетки: 41/41 зелёные; стаб-пак 21/21 + дифф 21/21`.
Прямой `red_predpolet_071.sh --model`: rc 0, `CELLS=47 GREEN=47 RED=0`, 27.42 с.
`bash -n` обоих изменённых shell-файлов и `python3 -B -m py_compile` обоих Python:
rc 0, вывод пуст. `bash scripts/check_ceilings.sh .`: rc 0, «потолки в порядке».
Флагов `--catalog`/`--sintaksis` эта семья не имеет; отдельного hash-каталога нет.

GC — только census, не уборка: fifo/битая ссылка новой и прежней базы должны быть
напечатаны самостоятельными строками; живой зарегистрированный linked-WT,
непустой и пустой каталоги не печатаются, типы/содержимое/цели ссылок/HEAD сохраняются.
Пустые каталоги не добавлены в предмет census. Helper
`fixtures/gc_agent_branches/_state_census_071.py` строит собственные `.git`, модель
меняет только SWEEP закреплённого GC blob `158b3d1adfe673e1cca32409c0bbc0ec9831a09d`.
Измерено: модель `CELLS=18 GREEN=18 RED=0`, rc 0; две мутации пойманы с честными
соседями, `STABS=2 CAUGHT=2 RED=0`, rc 0. Production: `CELLS=18 GREEN=15 RED=3`,
rc 1, красны только `gc-{override,xdg,home}-new-census`.

Постоянный потребитель helper — `case_state_census_071.sh` семьи GC (CI ap1);
он исполняет модель/мутации и production через настоящий `$BARRIER`.
Протокольный отказ `--expect-kept` выдаётся только ПОСЛЕ всех census-assertions:
anti-placebo судит вызовы барьера, а не rc самой фикстуры, поэтому без этого порядка
провал census мог маскироваться чужим отрицательным контролем. После исправления
порядка scope rc 1, девять фикстур, восемь предъявлены красным; единственный FAIL —
`case_state_census_071.sh`. Новый gc helper напрямую показывает предметную причину.
После реализации ожидаются rc 0 и девять из девяти — это ожидание, не результат.

Команды текущей пачки (последующие результаты полного раннера/синтаксиса/потолков —
в докладе автора):
- `bash fixtures/_krasnye_071.sh --model`
- `bash fixtures/_krasnye_071.sh --stabs`
- `bash fixtures/_krasnye_071.sh`
- `python3 -B fixtures/gc_agent_branches/_state_census_071.py --repo .`
- `python3 -B fixtures/gc_agent_branches/_state_census_071.py --model`
- `python3 -B fixtures/gc_agent_branches/_state_census_071.py --stabs`
- `bash scripts/verify_antiplacebo.sh --scope gc_agent_branches`

Процессное наблюдение оркестратору, без номера/записи в общий журнал:
несовпадение exit-статуса фикстуры и вердикта anti-placebo позволяет ложную зелень
при безусловном чужом rc=1 sentinel. Цена — один собственный ложнозелёный scoped-прогон.
Источник — текущий GC case; класс — конструкция батареи. Закрыто порядком
«все предметные assertions → отрицательный sentinel», повтор показал адресный FAIL.

---

# Сдача 071 v3 — ремонт Crit071b К-08/К-09

Исторический блокер Architect071v: отдельный check_sdacha --run отказал на consumers (rc 1, 87.47 с); диагностические consumers дали rc 0 без изменений кандидата. Причина того отказа не установлена, проверки не ослаблены. Текущие отдельные check_sdacha до/после коммитов и pre_critic предъявляет Architect071x по исправленному заданию; их сырые rc и время — в докладе, не в исторических результатах ниже.

Предмет Н-529 / R-0469 / R-0478. Production не изменён; сдаётся текст, модель, адресные клетки и мутации. Исторический accept 071/2 не переносится на v3. Предыдущий суд: Crit071b, OBJECT 4efa321267b73c5c9611ac160f31ec58b2de6c04, FAIL 1/2; вход — полный вердикт /tmp/dev-harness-verify/crit071b-verdict.md. В данной копии этот внешний вердикт не выдаётся за закоммиченный.

## Двери

Команды с заявленными rc для живого повтора check_sdacha --run; тяжёлые формы без флагов исключены по дисковому запрету задания.

- Модель адресного слоя · bash fixtures/_krasnye_071.sh --model · 0 · 0
- Адресные мутации · bash fixtures/_krasnye_071.sh --stabs · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/071-predpolet-gitw-push-main.md · 0 · 0
- Грамматика проводки · bash scripts/check_provodka.sh --grammar . contracts/071-predpolet-gitw-push-main.md · 0 · 0
- Потребители · bash scripts/check_consumers.sh . contracts/071-predpolet-gitw-push-main.md · 0 · 0

## Измеренные адресные результаты

До ремонта (данные Crit071b на выданном OBJECT, не повторялись): model rc 0, CELLS=19 GREEN=19 RED=0; stabs rc 0, STABS=10 CAUGHT=10 RED=0; лёгкий production rc 1, CELLS=19 GREEN=11 RED=8.

После ремонта в предыдущей копии Architect071v, последовательные запуски с TMPDIR внутри `.a071v-scratch/tmp` (исторические результаты, не текущая копия):

`bash fixtures/_krasnye_071.sh --model` → rc 0, 29.04 с, CELLS=28 GREEN=28 RED=0.
`bash fixtures/_krasnye_071.sh --stabs` → rc 0, 46.41 с, STABS=16 CAUGHT=16 RED=0; все 16 строк neighbour=True.
`python3 fixtures/gitw_predpolet/provenance_071.py --repo .` → rc 1, 16.86 с, CELLS=28 GREEN=17 RED=11. Восемь прежних предметных красных и три честные ветки (+, Unicode, пунктуация) отвергнуты старым production по WT-ноге. Это предметная дореализационная краснота, не отказ среды и не свидетельство реализации.

Модель: runtime-live и три branch-*-live → rc=0 receiver_advanced=True live=True. registration-replaced, registration-nonce-mismatch, registration-root-marker → rc=1 receiver_advanced=False live=True. Штатный remove/add не правит ledger/owner/HEAD; marker-клетка сохраняет nonce только в записываемом runtime-корне. Git-invalid сосед использует ту же safe-форму пути, поэтому проверку настоящего Git нельзя заменить совпадением пути. Не-ASCII safe-branch проверен реальным prepare: tr заменяет каждый UTF-8 байт.

Новые мутации наблюдаемы только на своих входах, привязки — MUTANTS в коде. Все старые мутации сохранены. Для foreign-common-dir клетка сохраняет совпадающий nonce в чужой регистрации, чтобы отдельно различать обязательный common-dir, а не случайно краснеть только от нового nonce-предиката.

Сырые выводы — `.a071v-scratch/model.log`, `stabs.log`, `production.log`. `bash scripts/pre_critic.sh --repo . contracts/071-predpolet-gitw-push-main.md` → rc 0, 386.60 с, «КРИТИК: дверь зелёная»; его лист исполнил пять дверей и две дельта-пробы. Лог — `.a071v-scratch/pre-critic.log`. Последующий отдельный check_sdacha --run и precision/grammar/consumers предъявляются последовательно перед коммитами; итоговые rc, время и хвост — в докладе. Полный check_zones, безфлаговый пакет, done и CI здесь не выполнялись и не объявлены зелёными. Исторический check_zones timeout 300.01 с и отказы прежнего листа не отменяются.
Отдельный `bash scripts/check_sdacha.sh . contracts/071-predpolet-gitw-push-main.md --run` → rc 1, 87.47 с: «ОТКАЗ: строка 13: фактический rc=1 ≠ заявленного 0: bash scripts/check_consumers.sh . contracts/071-predpolet-gitw-push-main.md». Лог — `.a071v-scratch/check-sdacha.log`. Сам consumers удаляет вывод своей пробы до именованного отказа, а check_sdacha подавляет его stdout/stderr, поэтому предметная причина исходного rc 1 не сохранена. Два диагностических входа не воспроизвели отказ: `.a071v-scratch/consumers-diagnostic.log` и `consumers-trace.log`; trace показал единственного затронутого потребителя check_spec_ready, его живую пробу rc 0. Причина исходного отказа не установлена; обязательство и проверки не ослаблены, повтор check_sdacha до зелени не делался.

Текущая копия Architect071x, последовательные запуски с TMPDIR внутри `.a071w-scratch/tmp`: `bash fixtures/gitw_predpolet/red_predpolet_071.sh --model` → rc 0, 27.76 с, CELLS=28 GREEN=28 RED=0; `--stabs` → rc 0, 47.62 с, STABS=16 CAUGHT=16 RED=0, каждый neighbour=True; `python3 fixtures/gitw_predpolet/provenance_071.py --repo .` → rc 1, 15.94 с, CELLS=28 GREEN=17 RED=11. Production остаётся прежним: все одиннадцать красных — именованные отказы WT-ноги, получатель неподвижен. У shell-раннера флага `--repo` нет: проба с ним дала rc 1 «корень без scripts/gitw: --repo» за 0.00 с; лёгкий предметный вход — Python напрямую, без запуска тяжёлого shell-пакета.


## Карта классов

- К-01 · чисто · вход: pre_critic --repo . rc 0, 386.60 с, «КРИТИК: дверь зелёная»; его лист исполнил пять дверей и две дельта-пробы; отдельный check_sdacha --run — в докладе · - · -
- К-02 · чисто · вход: R-0469, только вариант В; допуск всех веток prepare 172 без ослабления DOTGIT/ignored/index/retake/OBJECT/CI · - · -
- К-03 · чисто · вход: существующий prepare принимает +, Unicode и пунктуацию; schema формы плюс настоящий git check-ref-format, без второго самописного Git-алфавита · - · -
- К-04 · чисто · вход: пути implementer не расширены; прежние дословные frozen-зоны сохранены; замок и snapshot не раздаются · - · -
- К-05 · чисто · вход: инварианты и rc-команды, А1–А9 сохранены; привязки мутаций только в коде · - · -
- К-06 · чисто · вход: python3 fixtures/gitw_predpolet/provenance_071.py --repo .; rc 1, 16.86 с, CELLS=28 GREEN=17 RED=11, предметные отказы WT-ноги старого production · - · -
- К-07 · чисто · вход: --model rc 0; штатные branch-plus-live, branch-unicode-live, branch-punctuation-live продвигают получателя · - · -
- К-08 · чисто · вход: --model/--stabs rc 0; реальный remove/add того же пути/OBJECT отказан, исходный runtime допущен · - · -
- К-09 · чисто · вход: schema формы prepare и настоящий Git validator; одинаковая safe-форма для допустимого + и недопустимого ?, сосед вне формы prepare · - · -
- К-10 · чисто · вход: World.push фиксирует before и HEAD до субъекта; положительные требуют before != after, отрицательные before == after · - · -
- К-11 · чисто · вход: оракулы эффекта в памяти до субъекта, ledger не перечитывается для восстановления ожидаемого эффекта · - · -
- К-12 · чисто · вход: единая JSON Schema, Draft202012Validator и настоящий git check-ref-format; Git admin-dir через rev-parse · - · -
- К-13 · н/п · Предмет не вводит секреты или их наружную печать · - · -
- К-14 · чисто · вход: STABS=16 CAUGHT=16 RED=0, все 16 честных соседей neighbour=True · - · -
- К-15 · чисто · вход: CELLS=28 GREEN=28 RED=0; STABS=16 CAUGHT=16 RED=0; production CELLS=28 GREEN=17 RED=11 · - · -
- К-16 · чисто · вход: штатная замена регистрации закрыта nonce; полномочный писатель внешнего state/owner/Git metadata — single-uid остаток с названными ловцами · - · -
- К-17 · н/п · Продуктовая архитектурная модель инфраструктурным предметом не меняется · - · -

## Дельта

- К-08 · канон/инструмент · bash fixtures/_krasnye_071.sh --model · 0 · 0
- К-09 · канон/инструмент · bash fixtures/_krasnye_071.sh --stabs · 0 · 0

## Закрытие по классу и граница

К-08: канон экземпляра — случайный nonce вне runtime в Git admin-регистрации, а не путь/OBJECT. Контроль критика — remove/add; соседняя мутация — несовпадающий nonce и повтор с nonce в runtime-корне. Снятие/граница не выбраны: отступили бы от разрешённого обязательства. Самописный оракул регистрации не вводится: Git rev-parse + буквальное сравнение канонических байтов. К-09: инструмент — Git check-ref-format вместе с прежней формой prepare; контроль критика +, соседи Unicode/пунктуация зелены, ? и лишний сегмент красны. Схема не пытается переписать язык Git регулярным выражением.

Новые предикаты различены адресными мутациями without-registration, nonce-unchecked, runtime-root-nonce, without-git-branch-check; честные эквивалентные записи с иными допустимыми символами ветки зелены. Прежняя ASCII-регрессия различена отдельной мутацией branch-ascii-only. Сужения обязательств и новых дверей сверх блоков нет.

Ненумерованная А-запись оркестратору: прежняя модель удостоверяла путь+OBJECT, но не экземпляр Git-регистрации, а собственный ASCII-алфавит схемы был уже языка настоящего prepare. Цена — один FAIL Crit071b; источник — два живых Git-контрпримера вердикта. Класс — конструкция канона и домена батареи. Закрыто nonce экземпляра, настоящим Git validator и адресными мутациями с честными соседями; журнал в wip не изменялся.
