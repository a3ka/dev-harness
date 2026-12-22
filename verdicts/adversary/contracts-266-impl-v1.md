FAIL
OBJECT=374de29bbed97bce7b805bf23e9d2d5ca9018ac9
СУД: repo=dev-harness; предмет=266; фаза=реализация (замороженный 266/1); роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv266a; SHA=374de29bbed97bce7b805bf23e9d2d5ca9018ac9; предыдущий=-

## К-01 — БЛОКИРУЕТ: обязательная проводка не подтверждена

Класс причины: недоставленная интеграция / отсутствие обязательного доказательства. ОБЯЗАТЕЛЬСТВО: frozen 266/1 §Приёмочный критерий требует после реализации полного `check_provodka` rc0; задание судьи отдельно требует проверить это на OBJECT. СОСТОЯНИЕ: ровно предъявленный OBJECT, без изменения предмета или проверки. НАБЛЮДЕНИЕ:

```
bash scripts/check_provodka.sh . contracts/266-sudi-kvota-imenovannyj-otkaz.md
проводка: guard не подключён: fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh не вызывается в .githooks/ или .github/workflows/
rc=1
```

Это не производственный сбой квотного маршрутизатора и не дефект среды. По заданию CI-шаг и реестры намеренно вынесены в носитель после судов, вне предъявленного OBJECT; именно из-за этой границы нельзя выполнить одновременно требование о полном зелёном `check_provodka` на OBJECT. Не считать красную дверь зелёной и не приписывать дефект implementer. Нужен носитель с необходимой проводкой и адресный повтор двери либо разрешение полномочной роли на другую последовательность доказательства. Первоначальный вызов без двух аргументов также вернул rc1 с usage; приведён результат правильной формы, а не он.

## ОСТАТОК: К-02 — укусил: константа вместо времени провайдера

Класс — недостаточность батареи, не обнаруженный дефект честного production; эффективная политика `testFinding=residual`, адрес architect. В отдельном клоне `git clone --local --no-hardlinks "$PWD" "$PWD/tmp/mut"` изменено только выражение расширения `wait !== null && Number(wait[1]) > 0 ? wait[1] : 'unknown'` на `wait !== null && Number(wait[1]) > 0 ? '31561000' : 'unknown'`. `bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh --repo "$PWD/tmp/mut"` → rc0, `CELLS 38 FAILURES 0`: все известные сроки стенда совпадают с константой.

Независимый контроль на настоящем loopback omp: копия провайдера только для эксперимента заменяет заголовки `retry-after-ms=31561000`, `retry-after=31561` на `620000` и `620`; ожидание квитка `620000`. `python3 tmp/delay.py` → rc0: честный OBJECT `ERRORS []`, `retryAfterMs='620000'`; мутант `ERRORS ['NAMED_REFUSAL']`, `retryAfterMs='31561000'`. Закрывающее свойство: как минимум два разных положительных срока, включая различные сроки первого и последнего ответа. Не трактовать зелёную батарею как доказательство корректности мутации.

## ОСТАТОК: К-03 — укусил: очистка сессионного состояния

Из клона убрано только `judgeSessions.delete(key);`: `B266 --repo "$PWD/tmp/mut"` → rc0, `CELLS 38 FAILURES 0`. Дополнительный синтетический контроль документированных событий (`node tmp/session-control.mjs`): одна session_start adversary, 429 primary, session_start architect с повторённым идентификатором, 429 fallback. Честный код: `receipts=[]`, `aborts=0`; мутант: квиток `role=adversary`, `aborts=1` в соседнем контексте. Достижимость повторного ID в реальном omp здесь не установлена; это остаток и ограничение выборки, не доказанный production-дефект. В `quota_guard.ts` стаб с именем `no-reset` удаляет поле квитка, а не сброс сессионной карты.

## ОСТАТОК: К-04 — укусил: граница порога 129

В отдельном клоне только `EXHAUSTION_WAIT_MS = 300_000` заменён на `400_000`. `B266 --repo "$PWD/tmp/legacy"` → rc0, `CELLS 38 FAILURES 0`; `python3 fixtures/workshop_project/fallback_subagent_129/battery.py --subject "$PWD/tmp/legacy"` → rc0, `cells=6 red=0`. Синтетический контроль `node tmp/threshold-control.mjs` с изоляцией общей процессной карты: 429 и `retry-after-ms=350000`, затем before_subagent_spawn advisor. Честный OBJECT возвращает `[zai/glm-5.3, openai-codex/gpt-6.1-terra]`; мутант возвращает `undefined`. Это остаток покрытия, а не дефект честного production; отдельный runtime-контрпример этой границы не проводился. Мутация удаления маркера `cyber_policy` наоборот поймана регрессом 215: rc1, `KLETKI=15 KRASNYH=2` (cyber и exhausted).

## Контроли и адресные атаки

На настоящем `omp/18.18.8`, Node `v26.5.1`, synthetic HTTP loopback, `B266=bash fixtures/workshop_project/sudi_kvota_266/red_sudi_kvota_266.sh`:

- `B266 --model` → rc0, `CELLS 38 FAILURES 0`; это исполняемый позитивный контроль, не NOT_IMPLEMENTED.
- `B266 --repo .` → rc0, `CELLS 38 FAILURES 0`; среди прочего все пять судей, 429 fallback, чужие parent, unknown, manual/null и явное назначение. В назначении opus/429 — child failed, trace только opus, квитка нет; в `effort-exhausted` метаданные содержат `:high`, фактический trace terra→glm и квиток есть.
- `B266 --catalog` → rc0 `CELLS 38 STABS 11`; `--sintaksis` → rc0 `SYNTAX`; `--stabs` → rc0 `STABS 11 ZHIVYH 0`, все 11 `CONTROL True NAMED_RED True HONEST_NEIGHBOR True`.
- `python3 fixtures/workshop_project/fallback_subagent_129/battery.py` → rc0 `cells=6 red=0`.
- `bash fixtures/workshop_project/otkaz_po_soderzhaniyu_215/red_otkaz_po_soderzhaniyu_215.sh --repo .` → rc0 `KLETKI=15 KRASNYH=0`.
- `npm run gen:harness -- --check` → rc0 `харнес соответствует roles/`; `bash scripts/check_ceilings.sh` → rc0 `потолки в порядке`.
- `bash fixtures/workshop_project/sudi_kvota_266/check_context.sh` → rc0, `FROZEN_SOURCES 170 INTERSECTIONS 438 PINNED_TAGS 457`; с `--forward` → rc0, `HISTORICAL_CONTROL True OWN_FUTURE_TAG True FOREIGN_FUTURE_TAG True`.

На клоне по одной мутации и `B266 --repo <clone> --case <cell>`: удаление abort, неверные reason/tier/role, выдуманное время при unknown, счёт 400 как квоты и разрешение ручного fallback — каждая rc1, соответствующая клетка RED. Удаление abort дало `CHILD_RC,TRANSPORT_TRACE,MODEL_CHANGE_TRACE,YIELD_AFTER_REFUSAL` и реальный переход terra→glm→sonnet. При ошибочных полях и выдуманном времени — `NAMED_REFUSAL`; при 400→429 — дополнительно CHILD_RC/TRANSPORT_TRACE/MODEL_CHANGE_TRACE. Hardcode известного срока показан выше.

Пробы отказа инструмента и пустоты: `PATH=/usr/bin:/bin B266 --model` → rc2, `real omp unavailable`; подставной `omp` с exit 127 и `--case adversary/healthy` → rc2, `empty child transport sample`; пустой каталог `--repo` → rc2, нет config. Отказ не принят за успешный пустой тест.

Проверен OBJECT в собственной копии. Нормативный контракт прочитан из `frozen/contracts/266/1^{commit}`. `git diff --stat c02152200 OBJECT` — три пути: расширение и две формы роли orchestrator. Проверка неизменности защищённых конфигурации, генератора и дверей через `git diff --exit-code` — rc0. История авторов: `5cb201799` implementer — расширение, `374de29bb` orchestrator — две формы роли, пути внутри их зон. Буквальное сравнение нормы с ролью: `EXACT_ROLE_NORM True`.

Границы: чтение отсутствующего/повреждённого реестра возвращает undefined и открывает маршрут — явно НЕ ЗАЩИЩАЕТ, ловец reviewer; короткий 429 последней модели тоже исключён контрактом. Процессная `judgeSessions` не вытесняется при завершении сессий — потенциальный рост памяти за жизнь процесса, не измеренный ущерб. Не установлены исчерпывающие гарантии от второго процесса или вложенного task; это не наблюдение нарушения. Cognitive-only ожидание orchestrator — вне этого суда.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv266a` → rc0, полный вывод:

```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv266a	374de29bbed97bce7b805bf23e9d2d5ca9018ac9
adversary	openai-codex/gpt-6.1-terra	allowed	Adv266a	374de29bbed97bce7b805bf23e9d2d5ca9018ac9
```
