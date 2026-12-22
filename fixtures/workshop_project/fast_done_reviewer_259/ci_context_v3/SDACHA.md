# СДАЧА 259 v3 — квалификация CI и историческая 271

Швы: обе публичные done CLI; production не изменён. Наследованный черновик применён к c021522007fdca30c3f5b7563fec1821f4ecce3d. Прежняя семья и её ожидания не редактируются. Обычная приёмка offline: saved/271/history.pack содержит Git-мир на точных H/main/reviewer tips, saved-файлы — исходные API/лог/workflow/карточку. Никаких живых refs продукта или сети в приёмке. context.py --capture — отдельная read-only операция автора.

## Двери

- Historical · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --historical · 0 · 0
- Stabs · fixtures/workshop_project/fast_done_reviewer_259/ci_context_v3/verify.py --stabs · 0 · 0
- Forward · bash fixtures/workshop_project/fast_done_reviewer_259/check_context.sh --forward · 0 · 0

Historical проверяет только обязательную историческую карточку 271: обе CLI должны вернуть rc0/v1 и поставить аннотированный тег на исходном H=184a9a413e15cf7305ae7eb88d0716de184972f0 без изменений файлов/index. Полные --model/--repo включают эту проверку. Вторая карточка из 275–287 не является клеткой приёмки v3 и не порождает NOT_IMPLEMENTED/rc2.

Карточки 275, 276, 277, 278, 280, 283, 284, 287 и 291 имеют неконформный ТЕСТ: после пути стоят пояснение/«целые lanes … зелёные», required_test:1497–1498 отказывает TEST_ARGV_NOT_TWO. Для альтернатив исходные committed карточки и причины сохранены в saved/271/candidate-*.md/candidates.json; 275 сохранена отдельно, 291 измерена consultant/d271-report.md. Парсер ТЕСТ и карточки не меняются: дефект класса 291 вне v3. Минимум одна 275–287 — отдельное условие выпуска /42 по R-1254, держатель consultant, не check_sdacha v3.

## Доказательства

acceptance.py последовательно запускает команды с nice -n 10, TMPDIR внутри копии, PYTHONDONTWRITEBYTECODE и закреплённым shellcheck. Сырые rc/stdout/stderr — evidence/results.json и одноимённые файлы; итоговый доклад — report.json. Recorder сам не является зелёным барьером. Унаследованные результаты не считаются новыми прогонами.

Каталог и числа берутся из verify.py --catalog и report.json. Все прежние контекстные/checkout-клетки сохранены. Дополнительно явный честный отказ test-argv-not-two на обеих CLI проверяет пояснение после пути ТЕСТ; real-workflow-projection без пояснения — зелёный сосед. Отказ карточки не превращается в успех квалификацией CI.

verify.py --model проверяет структурный канон и checkout-негативы в собственных Git-мирах через реальные CLI, затем неизменённые исторические H/карточку/ci.yml, исходный API и полный исходный log job 153894206372. Файлы/index/refs/H и ожидаемые rc/вывод фиксируются в памяти ДО субъекта; immutable pack и source-hashes не зависят от поздних тегов/refs. Source — стандартное YAML structural comparison и существующий context_yaml_findings; лог имеет закрытую грамматику в reference.py, допускается только первая секция product checkout, без подбора второго architecture checkout.

Измерено: полный --model rc0/FAILURES 0, Historical rc0 по обеим CLI, --stabs rc0/ZHIVYH 0; каталог содержит 88 сохранённых контекстных/checkout-клеток и два явно требуемых parser-контроля, итого 90 синтетических и две исторические (92). Все шесть стабов: CONTROL/NAMED_RED/HONEST_NEIGHBOR True. --repo . rc1 с адресным списком в report.json. Прежняя B --repo .: rc0, CELLS 665 FAILURES 0. Catalog/syntax/context/spec/grammar/threat/precision/ceilings и check_context.sh: rc0. Первоначальный check_context.sh --forward дал rc2 (аргумент отсутствовал); по прецеденту семьи 266 добавлена локальная future-tag проба без изменения прежнего каталога/ожиданий. Исправленная команда: rc0, HISTORICAL_CONTROL/OWN_FUTURE_TAG/FOREIGN_FUTURE_TAG True. Сдаточная дверь до добавления Forward: rc0 («лист зелёный», двери=2); окончательный сырой результат всех дверей — evidence/sdacha.stdout и report.json.

Адреса стабов — только cases.py/LINKS. Каждый стаб предъявляется на различающем bad и честном neighbor через обе CLI; требуются честные controls, rc0/v1 неверного допуска у мутанта и зелёный сосед. Это барьер над поведением публичной двери, не падение фикстуры и не текстовая привязка контракта.

## Карта классов

- К-01 · чисто · вход: двери Historical/Stabs с ожидаемым rc0; сырые результаты acceptance.py и report.json · - · -
- К-02 · чисто · вход: R-1254/V-0728 и решение четвёртого задания; приёмка v3 по 271, вторая карточка отдельно у consultant · - · -
- К-03 · чисто · вход: прежние И1–И10 сохранены; дельта только И11–И12 и адресная историческая приёмка · - · -
- К-04 · чисто · вход: production не изменён; новая зона вложена в прежнюю scripts/qualified_runners_259/ · - · -
- К-05 · чисто · вход: Historical проверяет 271 обеими CLI; условие /42 не выдаётся за исполненную приёмку v3 · - · -
- К-06 · чисто · вход: именованные checkout-отказы rc1; test-argv-not-two сохраняет отказ FAST_TRACK_TEST_CI · - · -
- К-07 · чисто · вход: historical.py вызывает реальные shell/lib CLI на полном Git-замыкании исходного H · - · -
- К-08 · чисто · вход: cases.py LINKS; bad/control/neighbor на каждой CLI · - · -
- К-09 · чисто · вход: отдельные base-not-ancestor/log-other-step/log-other-job/log-other-run/split-run-proof · - · -
- К-10 · чисто · вход: snapshots файлов/index/refs и аннотированного тега на H до/после субъекта · - · -
- К-11 · чисто · вход: literal cases до субъекта; source SHA256 и immutable Git objects; обычная батарея offline · - · -
- К-12 · чисто · вход: yaml.safe_load и существующий context_yaml_findings; Python AST синтаксис без исполнения runner · - · -
- К-13 · чисто · вход: evaluate допускает только v1 и закрытые причины FAST_TRACK_TEST_CI · - · -
- К-14 · чисто · вход: yaml-equivalent/explicit-head-expression/push-only/foreign-job/after-target/pr-absent и real-workflow-projection · - · -
- К-15 · чисто · вход: непустые cases/LINKS; --catalog выводит полный состав · - · -
- К-16 · чисто · вход: §Модель угроз называет доверенную self-hosted среду и независимую квалификацию до регистрации · - · -
- К-17 · н/п · вход: станционная дверь, не новая операция продукта · - · -

## Рефлексия процесса

Ненумерованное наблюдение для оркестратора: вторую историческую карточку первоначально сделали клеткой v3, хотя R-1254 отдельно задаёт её условием выпуска /42. Цена — исправительные запуски при зелёной исторической 271. В четвёртом задании граница явно разведена: приёмку v3 механически проверяет Historical по 271, выпуск удерживает consultant; census TEST и исходные карточки сохранены без обхода parser. Нумерованный журнал А-NN только main-коммитом; запрет коммитов/общих файлов соблюдён, наблюдение передано здесь.
