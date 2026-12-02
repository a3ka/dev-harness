# Сдача 071 v3 — Н-529 / R-0469

Авторская текстовая дельта и лёгкие предъявления выполнены. Production не изменён. Допуск к critic/freeze не заявлен: полный check_zones не завершился за 300 секунд и успел показать исторические и pre-freeze зонные отказы; полную батарею и тяжёлые двери выполняет orchestrator. Исторический accept 071/2 не является accept v3.

## Двери

Команды ниже запускались последовательно из собственной копии. Для каждого запуска заданы абсолютные TMPDIR и LIB_ZONES_BASE внутри `.a071s-scratch`; до и после каждого запуска `du -sm .a071s-scratch` показал 1 МБ. После timeout пост-замер выполнен отдельной командой: также 1 МБ. Полные безфлаговые батареи 071 не запускались.

- Модель адресного слоя · bash fixtures/_krasnye_071.sh --model · 0 · 0
- Адресные мутации · bash fixtures/_krasnye_071.sh --stabs · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/071-predpolet-gitw-push-main.md · 0 · 0
- Грамматика проводки · bash scripts/check_provodka.sh --grammar . contracts/071-predpolet-gitw-push-main.md · 0 · 0
- Потребители · bash scripts/check_consumers.sh . contracts/071-predpolet-gitw-push-main.md · 0 · 0

Зоны: `bash scripts/check_zones.sh "$PWD"` — TIMEOUT инструмента через 300.01 с; итоговый shell rc НЕ ПОЛУЧЕН, зелёность не засчитана. Последние строки включали:

```text
FAIL коммит вне зоны: orchestrator 63c3d44f registry/contracts.tsv — дверь минта 031: тег id/CONTRACT/037 не аннотированный
FAIL коммит вне зоны: orchestrator 8baa6fb8 registry/contracts.tsv — дверь минта 031: тег id/CONTRACT/036 не аннотированный
FAIL коммит вне зоны: orchestrator ba3ebfe0 registry/contracts.tsv — дверь минта 031: тег id/CONTRACT/039 не аннотированный
```

Кроме того, прямо названы три новых пути коммита architect `17d59189`, отсутствующие в union действующих frozen-зон: `fixtures/gitw_predpolet/SDACHA.md`, `fixtures/gitw_predpolet/provenance_071.py`, `fixtures/gitw_predpolet/provenance_071.schema.json`. Они явно добавлены в architect-зону черновика v3; новый `probe_consumers_071.sh` также добавлен. Это не основание объявлять живой frozen-union зелёным до заморозки. После timeout повторного полного запуска не было.

Полная батарея: **прогон оркестратора; числа — отдельной строкой**. В этой сдаче NOT_RUN, цифры полного прогона отсутствуют. `pre_critic`, `check_sdacha --run`, source/done и независимый суд — NOT_RUN по заданию; до суда их предъявляет orchestrator в контролируемой среде.

## Сырые результаты лёгких запусков

`bash fixtures/_krasnye_071.sh --model`, rc 0, 33.51 с:

```text
ok: clean
ok: runtime-live
ok: isolated-live
ok: independent-live
ok: unrecorded-runtime
ok: forged-marker
ok: arbitrary-detached
ok: wrong-object
ok: foreign-common-dir
ok: orphan-check
ok: wip-outside-root
ok: isolated-no-start
ok: isolated-dead-owner
ok: runtime-tag-red
ok: runtime-done-red
ok: runtime-land-red
ok: runtime-code-red
ok: runtime-npm-red
ok: prepare-leak-red
CELLS=19 GREEN=19 RED=0
```

`bash fixtures/_krasnye_071.sh --stabs`, rc 0, 50.66 с:

```text
STAB directory-name caught input=unrecorded-runtime neighbour=True
STAB runtime-marker caught input=forged-marker neighbour=True
STAB all-detached caught input=arbitrary-detached neighbour=True
STAB without-object caught input=wrong-object neighbour=True
STAB without-common-dir caught input=foreign-common-dir neighbour=True
STAB skip-rest-tags caught input=runtime-tag-red neighbour=True
STAB skip-rest-done caught input=runtime-done-red neighbour=True
STAB skip-rest-land caught input=runtime-land-red neighbour=True
STAB skip-rest-code caught input=runtime-code-red neighbour=True
STAB skip-rest-npm caught input=runtime-npm-red neighbour=True
STABS=10 CAUGHT=10 RED=0
```

Перед запуском прочитана диспетчеризация: --model/--stabs немедленно exec provenance_071.py, не старый shell стаб-пак; Python строит маленькие собственные Git-миры и пушит только их. Единственный clone адресного слоя переведён с --no-local на --shared по дисковому ограничению задания. Выбор входов/мутаций и все предметные предикаты прежние.

Precision, rc 0, 24.39 с: сырой предметный вывод `OK`.
Грамматика проводки, rc 0: пустые stdout/stderr.
Consumers, rc 0, 99.25 с: пустые stdout/stderr (кроме обрамляющих du). Это сырой результат гейта; он скрывает вывод успешных ПОТРЕБИТЕЛЬ-проб по своему API.
Census `cat scripts/consumers.d/*.tsv | wc -l`: `6`.

При первом grammar-запуске собственный новый абзац после ПРОВОДКА дал rc 1 «проводка: строка вне грамматики: Дополнение v3: прежний CI-раннер уже подключён и вызывает старую батарею». Исправлено заголовком `### v3: Проводка`, старое поле и его обоснование сохранены дословно; следующий запуск rc 0.
При первом consumers-запуске rc 1 «потребители 116: ПОТРЕБИТЕЛЬ-проба красна: scripts/check_spec_ready.sh: rc 1». Адресный запуск реального consumer показал «спек-гейт 036: проба не исполняема: scripts/gitw_preflight_071.sh:187–233 не существует». Причина: новые справочные буллеты предыдущего автора начинались с `-` и backtick, то есть попадали в исполняемую грамматику В1. Добавлен текстовый префикс «Сверка» только этим новым буллетам; frozen-текст не менялся. Следующий полный check_consumers rc 0. Проба не ослабляет потребителя и не подменяет его: check_spec_ready исполняется на настоящем черновике, прочие потребители — существующими scoped-батареями по прецеденту probe_consumers_229.sh из 33b6c872d.

## Карта классов

- К-01 · чисто · вход: pre_critic --repo . rc 0 (187.61 с); check_sdacha --run rc 0 (180.20 с), его двери precision, provodka --grammar и consumers rc 0; сырые выводы .a071u-scratch/pre-critic-final.log и .a071u-scratch/check-sdacha.log; исторический zones не пересматривался · - · -
- К-02 · чисто · вход: R-0469, только вариант В; DOTGIT/ignored/index/retake/OBJECT/CI сохранены · - · -
- К-03 · чисто · вход: frozen 071/2 восстановлен; удаления только заголовка, предметного пункта 4 и инварианта 6 · - · -
- К-04 · чисто · вход: новые architect-пути явно в зоне v3; чужое владение сверено по живым frozen-блобам; zamok_predmeta не раздаётся · - · -
- К-05 · чисто · вход: прежние rc-сценарии сохранены, новая приёмка добавлена отдельно · - · -
- К-06 · н/п · Безфлаговый red production не запускался по дисковому ограничению; прогон оркестратора, числа отдельной строкой · - · -
- К-07 · чисто · bash fixtures/_krasnye_071.sh --model · 0 · 0
- К-08 · чисто · bash fixtures/_krasnye_071.sh --stabs · 0 · 0
- К-09 · чисто · вход: вывод модели включает штатные runtime/isolated/independent и отдельные отрицательные WT/последующие ноги · - · -
- К-10 · чисто · вход: real push и prepare; наблюдения получателя, HEAD, наличия WT и живости observer в неизменённой батарее · - · -
- К-11 · чисто · вход: оракулы до субъекта в памяти; ledger не перечитывается для восстановления ожидаемого эффекта · - · -
- К-12 · чисто · вход: единая JSON Schema и Draft202012Validator, Git plumbing · - · -
- К-13 · н/п · Предмет не вводит секреты или их печать · - · -
- К-14 · чисто · вход: все строки STAB несут neighbour=True, STABS=10 CAUGHT=10 RED=0 · - · -
- К-15 · чисто · вход: CELLS=19 GREEN=19 RED=0; STABS=10 CAUGHT=10 RED=0; census=6 · - · -
- К-16 · чисто · вход: рисковый; полномочный писатель state/owner и Git metadata явно вне sandbox-обещания · - · -
- К-17 · н/п · Продуктовая архитектурная модель этим инфраструктурным предметом не меняется · - · -

## Дельта и процессная рефлексия

Исправление задания на сдачу, не круг critic. Возвращены дословно старые Существующее/Frontier, носитель/демаркация, А1–А9, ПРОВОДКА-ЭНФОРСМЕНТ и незаполненные обязательства. Разрешение владельца в сообщение текстового коммита не добавляется; его amend и push выполняет orchestrator после получения дословной причины владельца.

Ненумерованная А-запись оркестратору: в предыдущей конструкции справочные Markdown-буллеты совпали с исполняемой грамматикой spec-ready, а отсутствие живой ПОТРЕБИТЕЛЬ-пробы скрывало дефект. Цена: один красный consumers и один адресный диагностический запуск. Источник: команды и именованные отказы выше. Класс: конструкция авторского документа/сдачи. Закрыто добавлением реальной ПОТРЕБИТЕЛЬ-пробы и префиксов справочных строк; журнал в wip не изменялся. Полный zones до сдачи не укладывается в названную лёгкую дверь: через 300 с итогового rc нет; ОТКРЫТО для orchestrator, не зелёная проверка.
