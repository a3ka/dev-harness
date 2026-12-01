# СДАЧА 178 — SIGPIPE в census check_consumers

B = d77bdea2e0ac2ed612d7e80da853e90624b768e1. Production не изменён. W = bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh. Все двери строго последовательно. TMPDIR назначен абсолютным путём собственной копии, GIT_AUTHOR/COMMITTER_* сняты. Для синтаксиса VALIDATE_STD_SHELLCHECK указывает на shellcheck 0.11.0, sha256 сверяет scripts/validate_std.sh. Таблица ниже — исполняемая декларация ожидаемых rc; статус полного листа даёт только check_sdacha --run.

## Исправление Crit178a — фактическая сдача

Добавлена только large-start: census буквально первая строка крупного тела, живая ПОТРЕБИТЕЛЬ-проба после тела; 20 повторов. Прежние десять клеток и четыре LINKS сохранены. Теперь каталог: large-start, large-middle, short-middle, large-end, missing, malformed, tree-required, tree-valid, empty-window, registrar, window-unavailable.

Исполнено последовательно в собственной копии, pinned shellcheck sha256 совпал с validators.tsv:

```text
RC Catalog=0 expected=0 elapsed=0.04s
RC Syntax=0 expected=0 elapsed=0.08s
FIRST_LINE_MUTANT --repo rc=1 red=large-start
FIRST_LINE_NEIGHBOR red=large-start
RC First-line=0 expected=0 elapsed=105.19s
RC Model=0 expected=0 elapsed=57.36s
RC Stabs=0 expected=0 elapsed=142.51s
RC Red-before=1 expected=1 elapsed=55.44s
RC Regression=0 expected=0 elapsed=5.87s
RC Precritic=0 expected=0 elapsed=615.06s
СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=2)
RC Sdacha=0 expected=0 elapsed=575.44s
```

На мутанте критика настоящий W --repo: 11 клеток, красна ровно large-start, rc1 в 20/20; large-middle 20/20 rc0, large-end 1/1 rc0. Соседний tail со второй строки: начало 20/20 rc1, середина 20/20 rc0, конец 1/1 rc0. W --model: 11 клеток, 0 красных; начало и середина по 20/20 rc0, calls_delta=20 у каждой, конец 1/1 rc0. W --stabs: 4 стаба, живых 0; оба честных эквивалента дали по 7 клеток без красных, в том числе начало/середину/конец. Исходный production: 11 клеток, 3 красные (large-start, large-middle, tree-required); это ожидаемая краснота до реализации, не исправление production архитектором.

Полный ряд исполненного листа: Syntax=0 Catalog=0 Diagnostic=0 Red-before=1 Model=0 Stabs=0 First-line=0 Regression=0 Regression-model=0 Context=0 Precision=0 Spec=0 Provodka=0 Precritic=0; дельта К-08=0 К-09=0. Отдельно полный pre_critic без SDACHA_OKRUG=1 вернул rc0; check_sdacha --run также исполнен отдельно, rc0. Их вложенные команды использовали только штатный разрыв рекурсии. Живые orch-loop/orch-peak не запускались.


## Предыдущая сдача OBJECT 5b55a6da8 (до исправления Crit178a)

Исполнено до модели: W --diagnose → rc0, 26.08 с. Тело 1 056 857 байт, census в середине. Точные исходные producer/reader-операции извлечены из B; PIPESTATUS немедленно снимается в память проверяющего.

```text
body pipeline: runs=20 PIPESTATUS="141 0"=20
ls-tree pipeline: runs=20 PIPESTATUS="141 0"=20
full CLI large-middle: runs=20 rc1=20 calls_delta=20 expected_rc=0
full CLI tree-required: runs=1 rc0=1 calls_delta=1 expected_rc=1
ACTUAL 168 bytes=28359 PIPESTATUS="0 1"=20
ACTUAL 229 bytes=54478 PIPESTATUS="0 1"=20
```

Это доказательство SIGPIPE-класса на конформных крупных входах; НЕ доказательство причины конкретного Crit168b на 33 026 байтах. Неизменённые тела 168/229 на B не несут совпадающей census-строки: PIPESTATUS 0 1 означает отсутствие совпадения, не 141. Исходный кандидат судьи здесь не воспроизведён; новая общая гарантия о его окружении не заявлена.

W --repo . → rc1, 32.26 с: КЛЕТКИ 10 КРАСНЫХ 2 (large-middle, tree-required). Для large-middle распределение rc={1:20}, calls_delta=20; остальные клетки исполнились, не оборвались после первой красной. W --model → rc0: КЛЕТКИ 10 КРАСНЫХ 0, large-middle rc={0:20}, calls_delta=20. Две независимые честные эквивалентные записи в --stabs дали по 20/20 rc0 на том же крупном серединном входе; никаких сравнений точного полного вывода субъекта.

W --stabs → rc0: СТАБЫ 4 ЖИВЫХ 0; каждый адресный вход красен, его контроль зелён. EXISTING_C5 rc=0 на честной модели / rc=1 при полном удалении census. Все связи — LINKS в probe.py. Объединённый model+stabs занял 125.40 с; это фактическая длительность команды, не замер отдельного CI-шага.

W --regression → rc0: четыре клетки 168-valid/168-missing/229-valid/229-missing, 0 красных; EXISTING_C5 rc=0. Положительные тексты сохраняют настоящий размер/состав B и получают каноническую строку в конце; отрицательные — без census. Тексты чужих контрактов в дереве не меняются.

W --sintaksis: первый rc2 VALIDATOR_MISSING: shellcheck (отсутствие инструмента не названо краснотой предмета); установлен pinned бинарь в scratch своей копии, повтор rc0. Скачивание сначала ошибочно раскрывалось tar -xJ, затем исправлено на gzip tar -xz. W --catalog → rc0, 10 клеток/4 адресные пары. context.py --live сначала нашёл несовпадение деклараций: исправлены по source.json; дополнительное наблюдение об отличии первоначального вывода инструмента отправлено xd://report_issue.

Первый полный check_sdacha --run: rc1, 283.02 с, все двери до Precritic совпали с заявленными rc; Precritic вернул 1. Адресная диагностика pre_critic (SDACHA_OKRUG=1) нашла потолки, а check_ceilings назвал единственный дефект: тело «Незаполненные требования» обязано быть ровно «нет», не предложением «Нет: …». Исправлена только форма. До этого check_provodka отказывал из-за попадания СДАЧА в поле проводки: добавлена отдельная секция; guard-канал указывает настоящий существующий scripts/check_consumers.sh (CI ap2), а не ещё не подключённую авторскую батарею. Новых обязательств или ослабления предмета нет.

Итог исправленного кандидата: check_ceilings rc0; полный pre_critic без SDACHA_OKRUG → rc0, 299.16 с вместе с предварительным check_ceilings. Встроенный check_sdacha --run принят с заявленными rc всех 13 дверей; Precritic внутри листа использует штатный разрыв рекурсии. Дополнительно устранена пустая строка ПЕРЕД «нет»: грамматика check_ceilings запрещает и её. Полный rc-ряд: Syntax=0 Catalog=0 Diagnostic=0 Red-before=1 Model=0 Stabs=0 Regression=0 Regression-model=0 Context=0 Precision=0 Spec=0 Provodka=0 Precritic=0.

```text
  ok   сдаточный лист красен
КРИТИК: дверь зелёная
exit=0
```

Фраза «сдаточный лист красен» — буквальный текст штатного успешного лога pre_critic; суждение даётся rc, не словом в строке. Production остаётся исходным красным B; green относится к честной модели и исправности авторской проверки, не к ещё не исполненной реализации.

## Двери

- Syntax · bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --sintaksis · 0 · 0
- Catalog · bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --catalog · 0 · 0
- Diagnostic · bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --diagnose · 0 · 0
- Red-before · bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --repo . · 1 · 1
- Model · bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --stabs · 0 · 0
- First-line · bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --first-line · 0 · 0
- Regression · bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --regression · 0 · 0
- Regression-model · bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --regression --model · 0 · 0
- Context · fixtures/workshop_project/potreb_census_sigpipe_178/context.py --live · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/178-sigpipe-check-consumers.md · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/178-sigpipe-check-consumers.md · 0 · 0
- Provodka · bash scripts/check_provodka.sh . contracts/178-sigpipe-check-consumers.md · 0 · 0
- Precritic · bash scripts/pre_critic.sh --repo . contracts/178-sigpipe-check-consumers.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: исполняемые двери этого листа, ПРОВОДКА, непустая модель угроз и незаполненные требования · - · -
- К-02 · чисто · вход: R-0392 дословно; два указанных census-пайплайна исследованы; предел причинности Crit168b явно назван · - · -
- К-03 · чисто · вход: source.json и context.py --live; исходные 038/062/195, существующий C5, пустое окно и регистратор сохранены · - · -
- К-04 · чисто · вход: только контракт 178 и его семья; production/CI исполняют объявленные роли после freeze; frozen-снимок в собственной зоне · - · -
- К-05 · чисто · вход: все приёмочные команды и rc в контракте и таблице Двери · - · -
- К-06 · чисто · вход: потеря shellcheck реально дала rc2; ошибки инструмента/якоря/таймаута не засчитываются предметным отказом · - · -
- К-07 · чисто · вход: --model, две честные эквивалентные записи; настоящие Git/Bash/grep и настоящий CLI, никаких fakegit или fakegrep · - · -
- К-08 · чисто · вход: --stabs сохраняет четыре адресных дефекта; --first-line предъявляет мутант критика через --repo на всём каталоге и соседнюю мутацию; честные эквиваленты зелены · - · -
- К-09 · чисто · вход: --catalog: 11 клеток, large-start буквально с первой строки, начало/середина/конец; прежние 10 клеток сохранены · - · -
- К-10 · чисто · вход: rc каждого вызова плюс дельта выполненных проб, для отрицательных — именованная причина; не подстрока PASS · - · -
- К-11 · чисто · вход: ожидания и счётчик ДО вызова в памяти; pinned B не читается после субъекта как изменяемый оракул · - · -
- К-12 · чисто · вход: validate_std.sh bash с pinned shellcheck, Python compile, Git plumbing; новый парсер формата не введён · - · -
- К-13 · н/п · секреты не вводятся, предметные миры без сети, диагностика печатает только статусы/размеры/счётчики · - · -
- К-14 · чисто · вход: --stabs: here-string и full-drain эквиваленты зелены в начале/середине/конце; крупные начало и середина по 20 вызовов, calls_delta · - · -
- К-15 · чисто · вход: --catalog, --diagnose, context.py, данные CASES/LINKS; числа сняты с вывода · - · -
- К-16 · чисто · вход: обычный класс, threat model различает доказанный SIGPIPE и невоспроизведённый прежний отказ судьи · - · -
- К-17 · н/п · станционный скрипт, продуктовая модель 188 не объявлена, новых writers/scope_id нет · - · -

## Дельта

Crit178a: origin/wip/178/critic@f105a50c49c5812bc4d6b8c4b56194541ac86824, verdicts/critic/contracts-178-v1.md. Вердикт прочитан по Git; не копируется в чужую зону. Один блок, классы К-08/К-09. Способ — клетка: large-start добавлена, прежние десять и четыре LINKS не заменены. Мутация критика: sed с удалением первой строки; соседняя: tail со второй строки. Обе различимы только на large-start; честные here-string и полное дочитывание принимают начало/середину/конец. Новых обязательств продукта нет, самописный предикат продукта не вводится: штатные JSON-строки батареи разбирает json.loads.

- К-08 · клетка · bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --first-line · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --catalog · 0 · 0


## CI и исполнение после freeze

Оркестратор добавляет только check:potreb-census-sigpipe-178-family-selftest; шаг последовательно вызывает W --catalog, --sintaksis (pinned shellcheck по стандартному bootstrap 189), --repo ., --model, --stabs. Регресс потребляется отдельной приёмкой и ПОТРЕБИТЕЛЬ-пробой. Перед done в листе Red-before меняется на Repo с ожидаемым 0 и измеряется весь шаг; это состояние реализации, не ослабление инварианта. Вес и замер registry/ci-zamery.tsv выставляет orchestrator после C. Живые orch-loop/orch-peak/restart-батареи и 103 не запускались.

## Рефлексия для main-журнала

Ненумерованное наблюдение: старый совет А-111 о безопасности builtin printf после capture неверен на больших данных; получено 20/20 PIPESTATUS=141 0 и ложный отказ настоящего CLI. Цена — отдельная диагностика обоих направлений (false reject и fail-open). Закрытие конструкции в этой семье — прямой ввод или полное дочитывание плюс красный крупный серединный вход. Общий NABLIUDENIA_ARCHITECT.md вне зоны, на wip не изменён; запись А-NN возможна только коммитом main оркестратора.

Наблюдение по исправительному кругу: каталог называл положение census, но общий префикс ПОТРЕБИТЕЛЬ смещал каждую «начальную» строку на вторую. Ловец — Crit178a, цена — один исправительный круг. Закрыто literal-first входом при сохранённой живой пробе и адресным мутантом пропуска первой строки; main-журнал остаётся вне зоны и на wip не правится.
