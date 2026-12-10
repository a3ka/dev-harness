FAIL
OBJECT=782401e933c3ef4630e03f19c1e8baac6be1bd3d

Суд: предмет 249, critic, вызов 1/2, сессия Crit249a, фактическая модель openai-codex/gpt-6.1-terra. Полная запись СУД находится у оркестратора на origin/wip/011/s1/orchestrator; сверку записи и независимости по заданию выполняет оркестратор, в этой копии её не наблюдал.

## Блок

БЛОКИРУЕТ contracts/249-karta-nedekodiruemyj-blob.md:26,34-36,48 — обязательная честная модель пропускает текущий blob при перемещении между каталогами critic.
ОБЯЗАТЕЛЬСТВО: И1/И2 запрещают исторический пропуск blob, имеющегося в текущем critic-каталоге HEAD, в том числе по другому пути; предъявленная как честная модель должна удовлетворять этому обязательству.
СОСТОЯНИЕ: доступный поддерживаемой CLI операции путь вердикта `verdicts/critic/sub/contracts-249-v1-vyzov2.md` ссылается на корректный вызов 1. В истории того же подкаталога был недекодируемый blob; он перемещён в `verdicts/critic/moved.md` и остаётся на HEAD в critic-каталоге. Источник ошибочного механизма — операция проверки HEAD в `fixtures/workshop_project/karta_utf8_249/build.py`: она ограничивает `git ls-tree` значением `Path(path).parent`, то есть подкаталогом исторического имени, а не всем critic-каталогом.
НАБЛЮДЕНИЕ: обязательная модель с настоящими Git и CLI возвращает rc0, зелёную карту и предупреждение о пропуске текущего blob вместо rc1 KARTA_REGISTRY_INVALID. При этом её штатный `--model` выдаёт 14/14 зелёных. Это нарушение самой обязательной модели, а не только предположение об отсутствии теста в честном production.
ОБХОД: реализация, повторяющая операцию модели, проходит существующие клетки, но принимает приведённое состояние с пропущенным текущим blob. Источник входа — поддерживаемый путь CLI и реальное перемещение Git-файла; механизм — уже имеющаяся проверка только родительского каталога.
КЛАСС: К-07, К-09.
СВОЙСТВО ЗАКРЫТИЯ: модель и приёмка различают отсутствие blob во всём текущем critic-каталоге от отсутствия только в каталоге его исторического пути; адресный пример должен отказывать с KARTA_REGISTRY_INVALID, а исторический blob, отсутствующий во всём каталоге, по-прежнему допустим с предупреждением. Исправление не требует конкретного алгоритма.

Атака выполнена в одноразовом Git-мире под tmp, с установкой честной модели BASE через `build.install`, независимым `.git`, исторической записью и перемещением того же blob; `python3 -B tmp/attack249.py` в чистом env, rc0. Сырой вывод:
```text
cmd= bash $TMP/inst/scripts/check_verdict_karta.sh $REPO verdicts/critic/sub/contracts-249-v1-vyzov2.md
introducing d5a14af582397ffc4289249c3d55267226a630c3 blob 0ebd30a9747557a38f629c4f731251d5931253f3 HEAD copy verdicts/critic/moved.md
rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"d5a14af582397ffc4289249c3d55267226a630c3","path":"verdicts/critic/sub/contracts-249-v1-broken.md","blob":"0ebd30a9747557a38f629c4f731251d5931253f3","reason":"blob не UTF-8: \'utf-8\' codec can\'t decode byte 0xd1 in position 8191: unexpected end of data"}\n'
```

## Проверки

Все тяжёлые батареи после setup запускались последовательно в env -i с PATH, HOME/TMPDIR внутри копии, LANG=C.UTF-8, заданным pinned shellcheck и бюджетами задания. Команды и фактические rc:

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 782401e933c3ef4630e03f19c1e8baac6be1bd3d --subject 249 --role critic` — rc0.
- `bash scripts/check_sdacha.sh "$PWD" contracts/249-karta-nedekodiruemyj-blob.md --run` — rc0, `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=0)`, совпадает с заявленным автором.
- B=`bash fixtures/workshop_project/karta_utf8_249/red_karta_utf8_249.sh`: `B --model` rc0, CELLS 14 FAILURES 0; `B --stabs` rc0, STABS 4 ЖИВЫХ 0, каждое NAMED_RED True и HONEST_NEIGHBOR True; `B --repo .` rc1, ровно history-8191, history-8192, history-file, missing-reference, future-tags; `B --catalog` rc0, CELLS 14 STABS 4; `B --sintaksis` rc0 SYNTAX 0. `future-tags` в модели строит настоящий Git-мир и сравнивает результат до/после двух тегов; этой клеткой более широкая независимая атака на источники снимков не заявляется.
- `python3 -B fixtures/workshop_project/karta_utf8_249/context.py` rc0: FROZEN 223 SOURCES 135 INTERSECTIONS 318 MISSING 0 EXTRA 0. Выборка закреплена context.json, не утверждается полнота будущих refs.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/249-karta-nedekodiruemyj-blob.md` rc0, `OK`.
- `bash fixtures/workshop_project/normy_roley_svyazki_192/red_normy_roley_svyazki_192.sh --repo .` rc0 CELLS=46 GREEN=46; `bash fixtures/workshop_project/karta_krome_232/red_karta_krome_232.sh --repo .` rc0 KLETKI 136 KRASNYH 0; `bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh --repo .` rc0 KLETKI=71 ZELENYE=71 KRASNYE=0.
- Самостоятельно построены три мутации копии модели: удаление печати предупреждения, удаление проверки наличия blob на HEAD и замена строгого UTF-8 на ignore. `python3 -B tmp/mutations249.py` в чистом env rc0. Ниже сырой вывод; контрольные честные соседи проверены штатной командой `--stabs` выше, не этим отдельным вызовом.
```text
MUTATION no-warning CELL history-8192
RED history-8192 WARNING_ACCOUNTING rc= 0 stdout= b'\xd0\x9a\xd0\x90\xd0\xa0\xd0\xa2\xd0\x90: 17/17 \xd0\xb7\xd0\xb5\xd0\xbb\xd1\x91\xd0\xbd\xd1\x8b\xd0\xb9\n' stderr= b''
FAILURES ['history-8192']
MUTATION no-head-check CELL historical-still-head
RED historical-still-head RESULT,UNEXPECTED_SKIP,REFUSAL_REASON rc= 0 stdout= b'\xd0\x9a\xd0\x90\xd0\xa0\xd0\xa2\xd0\x90: 17/17 \xd0\xb7\xd0\xb5\xd0\xbb\xd1\x91\xd0\xbd\xd1\x8b\xd0\xb9\n' stderr= b'\xd0\x9f\xd0\xa0\xd0\x95\xd0\x94\xd0\xa3\xd0\x9f\xd0\xa0\xd0\x95\xd0\x96\xd0\x94\xd0\x95\xd0\x9d\xd0\x98\xd0\x95: ODIN_KLASS_KARTA_SKIPPED {"commit":"365f549049f3656d05dfc5f26bcc5cdbe8ef3b3d","path":"verdicts/critic/contracts-249-v1-broken.md","blob":"0ebd30a9747557a38f629c4f731251d5931253f3","reason":"blob \xd0\xbd\xd0\xb5 UTF-8: \'utf-8\' codec can\'t decode byte 0xd1 in position 8191: unexpected end of data"}\n'
FAILURES ['historical-still-head']
MUTATION decode-ignore CELL current-head
RED current-head RESULT,REFUSAL_REASON rc= 0 stdout= b'\xd0\x9a\xd0\x90\xd0\xa0\xd0\xa2\xd0\x90: 17/17 \xd0\xb7\xd0\xb5\xd0\xbb\xd1\x91\xd0\xbd\xd1\x8b\xd0\xb9\n' stderr= b''
FAILURES ['current-head']
```

Модельный след `bash scripts/models_actual.sh --tsv --bind --session Crit249a`, rc0, полный вывод:
```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit249a	782401e933c3ef4630e03f19c1e8baac6be1bd3d
critic	openai-codex/gpt-6.1-terra	allowed	Crit249a	782401e933c3ef4630e03f19c1e8baac6be1bd3d
```

## Карта классов

К-01: чисто — `check_sdacha.sh --run` rc0; `check_precision_gate.sh` rc0.
К-02: чисто — вход: письмо Б2, контракт и fork 249; sourceCanon не объявлен.
К-03: чисто — вход: адресная замена 193 И5/И7 и 232 И4 вынесена на решение владельца, ответа нет.
К-04: чисто — вход: объявленные зоны и закреплённый census, MISSING 0 EXTRA 0.
К-05: чисто — вход: приёмочные команды в contracts/249:44-54.
К-06: чисто — вход: probe.py обрабатывает ошибки построения и timeout как rc2; стаб-crash не считается поимкой.
К-07: блок — обязательная модель ошибочно пропускает присутствующий на HEAD blob.
К-08: чисто — вход: четыре стаба и три собственные мутации выше; это не доказывает полноту всех мутаций.
К-09: блок — обязательная модель ошибочно пропускает присутствующий на HEAD blob по другому пути.
К-10: чисто — вход: probe.py сверяет rc, каналы, карту API и снимки; исключение — блок К-07/К-09.
К-11: чисто — вход: probe.py вычисляет ожидаемые rc, карту и снимки до субъекта.
К-12: чисто — вход: реальный Git, штатные CLI и валидатор в build.py/probe.py.
К-13: н/п — секреты и их выдача не предмет изменения.
К-14: чисто — вход: `--stabs` rc0 с честными соседями четырёх стабов.
К-15: чисто — вход: --model, --stabs, --repo, --catalog и context.py, результаты выше.
К-16: чисто — вход: обычный класс риска и Модель угроз contracts/249:397-406, остаток восстановления с ловцами.
К-17: н/п — станционная библиотека, продуктовая операция 188 не объявлена.

## Не проверено и до freeze

Не утверждаю отдельные испытания BOM, overlong, суррогатов, симлинков и всех возможных форм путей, а также полную независимую проверку живых frozen refs и будущих тегов вне указанной клетки. Freeze требует исправления блока и нового применимого accept, ответа владельца на адресное ослабление frozen 193 И5/И7 и 232 И4, строки плана 249 и положительных обязательных дверей; ответ владельца и строка плана в предъявленном OBJECT отсутствуют. Подключение CI предусмотрено после реализации, не выполнено в этой ветке.
