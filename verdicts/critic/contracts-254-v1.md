accept
OBJECT=3429a0f67191b2a11a9b6f9463f74291f7d4982b
СУД: repo=dev-harness; предмет=254; фаза=контракт; роль=critic; вызов=2/2; сессия=Crit254b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=3429a0f67191b2a11a9b6f9463f74291f7d4982b; предыдущий=Crit254a FAIL d424208fe; исключение=нет

## Решение

Scoped-повтор: проверены два прежних класса и последствия исправления; новый полный поиск не проводился. Прошлый FAIL сохранён рядом как contracts-254-v1-vyzov1-fail.md. Первый блок закрыт: честный SOURCE_FAILED пишет attempt, не изменяя прочие защищённые состояния, честный skip зелён; удаление attempt и запись checkpoint/preview ловятся. Второй блок закрыт в заявленной модели испытания: новая live-команда запускает два reconcile, снимает реальные Docker/PG/HTTP snapshots и независимые файловые события, оборачивает home вызовом браузера до promotion, сравнивает пары и эффекты. Отсутствие среды — rc2, не доказательство live-приёмки. Оракул promotion_test сам по себе не является live-доказательством.

СОВЕТ contracts/254-stend-avto.md:52 — в новой проверке browser использует отдельные `previewUrl`/`apiUrl` из операторского live-конфига, а опубликованная пара проверяется на URL greenConfig; код promotion.cjs не сверяет эти адреса между собой. Это риск ошибочно направленного операторского контроля, не доказанное нарушение production при доверенном операторском контуре. Ловец: reviewer при настоящей candidate-приёмке проверяет, что browser URL и API относятся именно к candidate проверяемого reconcile, а не другому контуру с той же парой SHA.

## Проверено

Все тяжёлые прогоны — последовательно, `env -i`, PATH, HOME и TMPDIR внутри своей копии, LANG=C.UTF-8, GIT_CEILING_DIRECTORIES, назначенный shellcheck и лимиты SDACHA по заданию.

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 3429a0f67191b2a11a9b6f9463f74291f7d4982b --subject 254 --role critic` — rc0, wip/254/critic.
- `bash scripts/check_sdacha.sh "$PWD" contracts/254-stend-avto.md --run` — rc0: `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=3)`, соответствует заявленному. Лист исполнил модель, стаб-батарею, production-before, catalog, syntax, live без среды и остальные двери. Отдельно live-контур не запускался.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/254-stend-avto.md` — rc0, `OK`.
- `python3 -B "$PWD/tmp/j/critic_attack.py"` — rc0. На временной копии модели операция save attempt заменена на pass на входах вызова 1; отдельно воспроизведены записи запрещённых SOURCE_FAILED checkpoint/preview и честные соседи. Сырой вывод:
```
source-no-attempt source-failed ['ATTEMPT_MISSING_OR_FORMAT'] neighbor skip []
no-attempt-back back ['ATTEMPT_MISSING_OR_FORMAT'] neighbor skip []
no-attempt-home home-failed ['ATTEMPT_MISSING_OR_FORMAT'] neighbor skip []
no-attempt-env needs-env ['ATTEMPT_MISSING_OR_FORMAT'] neighbor skip []
source-checkpoint-write source-failed ['SIDE_EFFECT_WITHOUT_TARGET'] neighbor skip []
source-preview-write source-failed ['FAILED_PREVIEW_BYTES', 'SIDE_EFFECT_WITHOUT_TARGET'] neighbor skip []
HONEST source-failed []
HONEST skip []
HONEST future-tags []
```
Эти мутации теперь также адресные стабы автора, привязка прочитана в probe.py MUTATIONS и judge. Честный SOURCE_FAILED в reference.py теперь содержит требуемый save.
- `python3 -B "$PWD/tmp/j/tag_attack.py"` — rc0. Реальные одноразовые Git-репозитории, собственный и чужой будущие frozen-теги добавлены в оба origin между вызовами, остальной мир неизменен. Сырой вывод:
```
BEFORE (0, 'SKIP\n', '', [])
AFTER (0, 'SKIP\n', '', [])
UNCHANGED True
```
Кроме того штатный future-tags с pending backlog прошёл в адресной атаке выше; отдельное сравнение до/после для pending backlog не проводилось.
- `git fetch --no-tags origin main wip/254/critic wip/254/architect-c` и `git fetch --no-tags origin wip/011/s1/orchestrator` — rc0 после добавления origin по инструкции. В HANDOFF запись Crit254b, вызов 2, OBJECT и предыдущее решение совпадают; фактическая модель ниже. Первая попытка fetch до добавления origin дала rc128, затем исправлена.

## Карта классов

К-01: чисто — check_sdacha --run rc0, precision rc0.
К-02: чисто — вход контракт §Существующее и R-0905; без изменений с вызова 1.
К-03: чисто — вход context.py и прежний вердикт вызова 1; без изменений с вызова 1.
К-04: чисто — вход зоны и пересечения контракта, precision rc0; без изменений с вызова 1.
К-05: чисто — вход promotion.cjs measure/snapshot/watch и contract --live; реальный контур не предоставлен.
К-06: чисто — дверь LiveWithoutEnv в check_sdacha --run rc0 при ожидаемом rc2.
К-07: чисто — адресные мутации и честные соседи выше.
К-08: чисто — вход MUTATIONS probe.py и результат --stabs в сдаточном листе; адресные мутации выше.
К-09: чисто — вход future-tags проверен выше и probe.py CASES.
К-10: чисто — вход promotion.cjs assess/measure, promotion_test.cjs и результат сдаточного листа; см. совет о привязке URL.
К-11: чисто — вход snapshot до вызова и watcher до обоих reconcile в promotion.cjs.
К-12: чисто — вход syntax в сдаточном листе; без изменений с вызова 1.
К-13: чисто — вход проверка секрета в probe.py и прежний вердикт вызова 1; без изменений с вызова 1.
К-14: чисто — вход честного соседа promotion_test.cjs, переставленные ключи и атомарный gate.
К-15: чисто — вход catalog и стабы в check_sdacha --run rc0.
К-16: чисто — вход модель угроз и класс риска контракта; без изменений с вызова 1.
К-17: чисто — вход станционная обвязка, прежний вердикт вызова 1; без изменений с вызова 1.

## Непроверенное и чего недостаёт для freeze

Реальные production, Docker/PG/browser и установка не запускались: production и отдельный candidate-контур не предоставлены. До включения/done необходимы реальная candidate-приёмка и согласование консультанта. До freeze нужна строка плана 254 по запросу владельцу в контракте; слово владельца R-0905 уже есть. Отдельная ручная сверка каждого frozen-пересечения и каждого канала проводки в scoped-повтор не входила; прежний вердикт также этого не утверждал. Источник независимости фактической модели — след ниже; проверка материализации записи HANDOFF и доставки — оркестратору.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit254b` — rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit254b	3429a0f67191b2a11a9b6f9463f74291f7d4982b
critic	openai-codex/gpt-6.1-terra	allowed	Crit254b	3429a0f67191b2a11a9b6f9463f74291f7d4982b
```
