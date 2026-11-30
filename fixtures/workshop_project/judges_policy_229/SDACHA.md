# СДАЧА 229 — собственная политика судей после R-0152

База этой дельты: 1489ef63418102bd618337736121652875f712d1. Полномочное основание: слово владельца R-0152 через консультанта m2546 п.2: «154 ЗАКРЫТ-ЗАМЕНЁН→229: счёт запусков судей ведёт 229 (Г-4) как предупреждение с записью по ADR 21.11 п.1; ссылки на позиции 154 из 229 убрать; frozen 154/2 не правим». Согласование с 154 v+1 больше не предусловие. Frozen-тексты, production, роли, производные, registry и CI этой пачкой не меняются.

Обещание и наблюдение: настоящие CLI проверяют Git-привязку БЛОК-СРЕДЫ, собственные START/RELEASE каждого фактического запуска, отдельный технический предел Г-3, scope, setup/hook и предупреждающий содержательный предел Г-4. При превышении Г-4 spawn возвращает rc 0 и пишет в тот же журнал JUDGES_POLICY_WARNING с action=ARBITRATION_REQUIRED; повторное accounting-наблюдение freeze по тому же журналу независимо предупреждает и дописывает запись, не создаёт START/accept/тег. Полный lifecycle freeze не имитируется. Прежние адресная SANKCIJA/OBJECT/accept и остальные двери не отменяются. Модель отдельных разделов ролей — структурная доставка, не доказательство поведения LLM и не эталон перезаписи production-ролей.

Н-39: единый исполняемый реестр MUTATIONS в build.py; source.json генерирует связи и sha256. Каждый стаб предъявляется на каждой собственной связи после честного контроля; ошибка инструмента/носителя/таймаут — rc 2, не поимка. Литералы ожиданий и исходные байты учёта снимаются в память до вызова субъекта. Сверка предупреждения структурная: точная самостоятельная строка stderr, полный объект записи в суффиксе неизменного журнала, собственный START и отсутствие START на freeze/техническом отказе.

Грамматика judges.policy и значения defaults не изменены. onExhaustion=stop продолжает задавать технический отказ Г-3; как и arbiter, он не превращает собственное предупреждение Г-4 в отказ. Г-4 всегда переводит к арбитру по §Остановка; реальный модельный вызов cognitive-only, ловцы task/СУД, reviewer и rollout. Бюджетное предупреждение не выдаёт адресную санкцию повторного суда того же OBJECT.

Каталог после 229f/Rev229b: 139 клеток, 41 стаб, 55 связей; до ремонта — 136/39/52, до R-0152 — 154/39/65. Независимая мера числа клеток/связей — --catalog; список — CASES и MUTATIONS, а не обещание frozen-числа. Исходная мера кодов 28 имён/45 мест и карта слияния диагнозов остаются в source.json/catalog.py; цель ≤20 не достигается снятием защит.

## Двери

Среда: TMPDIR текущего запуска, при отсутствии/пустоте — tmp внутри копии. До клеток проверяется запись в scratch; недоступное хранилище даёт NOT_IMPLEMENTED TMPDIR_UNWRITABLE rc 2. Миры, old140 и resolver используют этот же runtime TMPDIR. VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. Двери исполняются последовательно только на закоммиченном SHA в чистом origin-клоне. Общая проверка этого листа не является его собственной командой.

- Model · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --stabs · 0 · 0
- Sintaksis · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --sintaksis · 0 · 0
- Catalog · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --catalog · 0 · 0
- Red-before · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --repo . · 1 · 1
- Frozen-overlaps · fixtures/workshop_project/judges_policy_229/context.py · 0 · 0

## Карта классов

- К-01 · чисто · вход: перечисленные двери на committed SHA чистого origin-клона; общие двери исполняются отдельно · - · -
- К-02 · чисто · вход: R-0152, ADR 21.11 п.1 и таблица всех Г в контракте; прочие Г и грамматика policy сохранены · - · -
- К-03 · чисто · вход: 154 закрыт-заменён R-0152; зависимости/совместной нормы нет, frozen 154 не меняется; прежние остальные frozen и самостоятельные Г-3/Г-4 сохранены · - · -
- К-04 · чисто · вход: architect только контракт/семья; context.py читает высшие frozen-блобы, мёртвый 154 объявлен лишь для census путей · - · -
- К-05 · чисто · вход: инварианты и rc-команды в приёмке; cognitive-only исполнение роли отделено от механических проверок · - · -
- К-06 · чисто · вход: ошибка инструмента/таймаут rc 2; успешный субъект с неверным учётом — предметный RED; tmpdir_229.py · - · -
- К-07 · чисто · вход: --model с настоящими Git/resolver/JSON Schema/hook; собственный accounting CLI 229, без model154_warn и fallback на модель вместо production · - · -
- К-08 · чисто · вход: MUTATIONS по коду; отказ spawn/freeze по Г-4, потеря записи/арбитра, расход технического как содержательного и повтор без START имеют отдельные наблюдаемые связи · - · -
- К-09 · чисто · вход: station/полный объект/отсутствие/слой/неверная policy, enum_229c.py, фазовые границы и технические исходы · - · -
- К-10 · чисто · вход: точный объект предупреждения и строка stderr, append-only суффикс того же журнала, START/RELEASE и setup stdout/hook · - · -
- К-11 · чисто · вход: ожидания и исходная история в памяти до субъекта; диск субъекта не источник истины · - · -
- К-12 · чисто · вход: JSON Schema Draft202012Validator, настоящий jq/Git, bash -n и pinned shellcheck обёртки; формат не судится новым парсером · - · -
- К-13 · н/п · новых секретов/сетевых учётных данных нет; bare remote только автономный мир · - · -
- К-14 · чисто · вход: N−1 без предупреждения, оба onExhaustion, чужая роль/scope, технический исход, третья попытка и честные HEAD/ветка/FAIL · - · -
- К-15 · чисто · вход: catalog и генератор независимо считают каталог/связи; enum-драйвер получает число клеток из CASES, без зашитого 154 · - · -
- К-16 · чисто · вход: рисковый допуск судей; модель-факт/свежесть/самосуд/публикация не заменены политикой; role-канал требует адресного слова · - · -
- К-17 · н/п · станционный предмет без продуктовой модели и новых writers/scope_id продукта · - · -

## Дельта

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-229-v1.md

- К-03 · снятие · fixtures/workshop_project/judges_policy_229/context.py · 0 · 0
- К-03 · клетка · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --model --case own229-warning-journal · 0 · 0
- К-03 · клетка · bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --stabs · 0 · 0

Снято по R-0152: совместимость с действующей нормой 154, позиционный счёт/receipt/санкции 154 и ожидание 154 v+1. Удалены joint_cells.py и model/model154_warn.py, их носители/хеши и клетки: joint154-retries; warn154-i2-spawn; warn154-i2-freeze; warn154-i3-spawn; warn154-i3-freeze; warn154-i4-missing-spawn; warn154-i4-missing-freeze; warn154-i4-ambiguous-spawn; warn154-i4-ambiguous-freeze; warn154-i4-consultant-spawn; warn154-i4-consultant-freeze; warn154-i5-sanction-spawn; warn154-i5-sanction-freeze; warn154-i5-arbitration-spawn; warn154-i5-arbitration-freeze; warn154-i6-spawn; warn154-i6-freeze; warn154-below-spawn; warn154-below-freeze; warn154-scope-spawn; warn154-scope-freeze. Сняты стабы warn154-refuses и retry-without-154-account: чужого счётчика больше нет. Обязательство собственного START, его роли и адреса НЕ снято: retry-without-start, retry-counts-substantive и retry-renames-position сохранены, перепривязаны по коду к обоим собственным техническим сценариям.

Снято по R-0152: содержательный отказ Г-4 вместо предупреждения. Заменены отказные ожидания phase-{critic,adversary,reviewer}-{stop,arbiter}-{one,at,above,other-object} (те же имена клеток, rc 0 + предупреждение/запись/арбитр вместо rc 1). Их входы используют иной прошлый OBJECT, чтобы независимый D11 не скрывал результат Г-4. Стабы phase-stop-is-arbiter, phase-arbiter-is-stop и phase-old-diagnosis удалены: соответствующие отказные действия Г-4 сняты, а не переносимы на warning-only норму. Технический stop и его ignore-exhaustion-action остаются. Все остальные старые клетки probe.py без ослабления; в самом probe.py только замена доставки снятого JOINT_CASES на OWN_CASES. Отрицательные unsanctioned/OBJECT/SANKCIJA и валидация enum остались отказными.

Замена: own229-retries-interruption и own229-retries-environment наблюдают два технических исхода → третий собственный START без расхода содержательного предела 1 → реальный RELEASE → следующий отказ без START/изменения истории. own229-warning-journal предъявляет содержательный вызов сверх 1 → rc 0 spawn + точная запись/диагностика → тот же журнал accounting freeze rc 0 + запись без START. Каждая фазовая клетка дополняется независимой accounting-проверкой freeze, включая честные N−1/технические/чужую роль. БЛОК-СРЕДЫ закрывается настоящим committed вердиктом, не переписыванием результата RELEASE проверяющим.

Новые мутанты g4-refuses-spawn/g4-no-account/g4-no-arbiter/g4-refuses-freeze/g4-freeze-skips-open бьют операции настоящего reference-CLI. Существующие phase-counts-technical/phase-ignores-role/phase-off-by-one/phase-no-limit/phase-resets-on-object остаются адресными. Для новых сверок записи/диагностики/START честный эквивалент — другой role/OBJECT/значение лимита в фазовой матрице; для запрещения лишнего warning честный предел N−1 остаётся зелёным. Замены чисел и списков воспроизводимы build.py/--catalog и enum_229c.py.

До этой дельты исполнены на предыдущих кандидатах: 229c --model rc 0 (133 клетки), --stabs rc 0 (34 стаба/44 связи), enum-драйвер выделил ровно восемь неверных onExhaustion, tmpdir-драйвер дал пять ожидаемых исходов. Это история, не доказательство нового кандидата. Новые результаты передаются сырыми rc в докладе на полном SHA; лист не объявляет старые прогоны проверкой новой нормы.

### Ремонт 229f по Rev229b Б-1/Б-2 (Г-6, без v+1)

`profile()` очищает judges в обоих скопированных слоях до задания входа клетки. `policy-absent` по-прежнему требует null, `policy-layer` — полный объект слоя с interruptionRetries=4. Команда `python3 fixtures/workshop_project/judges_policy_229/profile_seed_229f.py` требует rc 0: обе клетки остаются зелёными с judges.policy=station в исходном repo-профиле и иной политикой в исходных defaults; настоящий production-resolver не заменяется.

`station-policy` читает профиль проверяемого корня и вызывает его `scripts/judges_policy.py resolve --repo <корень>`: для `--repo .` это реальный станционный harness.project.json, не мир `profile()`. Требует явно station и раскрытый объект; модель несёт отдельный честный станционный профиль. `setup-hook-missing` и `setup-hook-not-executable` требуют rc 2, самостоятельную строку БЛОК-СРЕДЫ с rc=127/126 соответственно, пустой stdout и отсутствие POLICY_INVALID. Честная эквивалентная ошибка hook — прежняя setup-hook-fails (rc=7); успешный hook и неверные HEAD/ветка сохраняют свои исходы.

Два адресных стаба: station-policy-absent и hook-launch-policy-invalid; последний предъявляется отдельно на обоих входах запуска. `--stabs` сверяет не только красноту новых связей, но и собственную причину: STATION_POLICY_NOT_EXPLICIT либо RC 1!=2 вместе с POLICY_INVALID. Reference-setup перехватывает только OSError непосредственно запуска hook; внешние ошибки профиля/политики не перекрашиваются.

Наблюдение процесса 229f (без А-номера/записи журнала из wip): исходный seed фикстуры не должен неявно задавать станционную политику. Б-1 Rev229b показал, что отсутствие очистки превращает разрешённое включение production-профиля в ложный дефект. Закрыто очисткой обоих слоёв и отдельной seed-пробой; общий журнал main остаётся за orchestrator.

229f, production-база c353d45fd8642984c36fc973cbbc840c1011a5ae, наблюдённые результаты:

```text
--catalog (rc 0):
KLETKI 139 STABY 41 SVJAZI 55
--sintaksis (rc 0):
SINTAKSIS 0
--repo . (rc 1; остальные 136 клеток ok):
setup-hook-missing KRASNO RC 1!=2 b'' b"POLICY_INVALID: [Errno 2] No such file or directory: '/tmp/dev-harness-verify/jp229-d6escq7s/repo/nonexistent-229-hook'\n"
setup-hook-not-executable KRASNO RC 1!=2 b'' b"POLICY_INVALID: [Errno 13] Permission denied: '/tmp/dev-harness-verify/jp229-t5muve1m/repo/setup.py'\n"
station-policy KRASNO STATION_POLICY_NOT_EXPLICIT {}
KLETKI 139 KRASNYH 3
--model --case station-policy (rc 0):
station-policy ok
KLETKI 1 KRASNYH 0
--model --case setup-hook-missing (rc 0):
setup-hook-missing ok
KLETKI 1 KRASNYH 0
--model --case setup-hook-not-executable (rc 0):
setup-hook-not-executable ok
KLETKI 1 KRASNYH 0
profile_seed_229f.py (rc 0, production-resolver):
STATION_SEED policy-absent ok
STATION_SEED policy-layer ok
Независимый census:
PHYSICAL_STABS 41 MANIFEST_LINKS 55 CARRIERS 55
```

Это зелёный честный контроль модели/seed, не «production после правки»: harness.project.json и scripts/judges_policy.py этой пачкой не меняются. Production-green остаётся приёмкой implementer после двух названных правок.

Полный `--stabs` выполнен после ремонта, rc 0: `KLETKI 139 KRASNYH 0`, `STABY 41 SVJAZI 55 ZHIVYH 0`. Адресные новые связи:

```text
STAB station-policy-absent station-policy RED STATION_POLICY_NOT_EXPLICIT {}
STAB hook-launch-policy-invalid setup-hook-missing RED RC 1!=2 b'' b"POLICY_INVALID: [Errno 2] No such file or directory: '/tmp/dev-harness-verify/jp229-l2ck6qw0/repo/nonexistent-229-hook'\n"
STAB hook-launch-policy-invalid setup-hook-not-executable RED RC 1!=2 b'' b"POLICY_INVALID: [Errno 13] Permission denied: '/tmp/dev-harness-verify/jp229-b3u6eumu/repo/setup.py'\n"
```


## Наблюдение процесса

Без А-номера для main-журнала, не запись общего журнала из wip: промежуточное «согласование ещё действующего 154» оказалось устаревшим после адресного закрытия предшественника. Сохранение условной модели-переходника продлевало бы старый контракт вместо новой воли владельца. Цена — новая авторская дельта после арбитража; источник — Arb229, R-0152 и задания 229d/229e. Класс — конструкция нормативной зависимости. Закрыто удалением совместной модели/клеток и самостоятельной приёмкой 229; census старых путей не выдаётся за действующую норму.

## Границы и источники

Адресное разрешение role-канала и живая rollout-приёмка остаются за orchestrator; строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ не сочиняется. 227 владеет hooks.judgeSetup, общий resolver/make_task интегрируется одним потоком. Достоверность сообщения о среде, честность production и реальный вызов арбитра не следуют из строк; ловцы reviewer/arbiter, реальные task/СУД/START/RELEASE-трассы. Самостоятельная CLI accounting-точка freeze не подменяет полный freeze/accept.

FABLE-RECOMMENDATIONS-1121.md@sha256=a3608f4f2ed4bff20d7fc56035b6bce806213debaea06f72a03a47ccd5facec6: §(г)/Ш-6 → все Г, отдельные технические исходы → CLI/role-клетки и rollout.

PLAN-V9.md@sha256=c58422a683e1613796034c8315cc8eb624162a657bc2088e215ffd94e2d0c344: §4.1/§4.2/§7.2 → один поток общих файлов и среда собственной копии.

docs/owner/adr/2026-11-21-plan-fable.md@sha256=5ffd1eb63a63df22f672260f9b262d9fb2d8431e859cdfc8325f891f88c368e8: принятые правила политики. ADR 2026-11-21-plan-v9.md п.1 и R-0152 → предупреждение + учёт без отказа spawn/freeze → собственные Г-3/Г-4 и матрица фаз.
