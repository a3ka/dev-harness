accept
OBJECT=3ce1b3652e6c8fcaa4fe1803186e75c6828ca7ae

Суд: предмет 249; critic; вызов 2/2; сессия Crit249b. Оркестратор подтвердит запись СУД и независимость. Повтор ограничен закрытием блока К-07/К-09 и последствиями дельты; новых обязательств за пределами дельты не искал.

## Закрытие

К-07/К-09 закрыт: проверка модели перешла от родительского каталога к рекурсивному дереву critic с сопоставлением blob-OID; сценарий перемещения и честный сосед различаются. Собственный Git-мир под tmp, с независимой установкой на закреплённом BASE и настоящим CLI; команда `env -i ... python3 -B "$PWD/tmp/critic249b.py"` rc0. Сырые результаты:

```text
CASE honest oid 0ebd30a9747557a38f629c4f731251d5931253f3 rc 1 stdout '' stderr "ОТКАЗ: verdicts/critic/sub/contracts-249-v1-vyzov2.md: KARTA_REGISTRY_INVALID: 'utf-8' codec can't decode byte 0xd1 in position 8191: unexpected end of data\n"
CASE absent oid 0ebd30a9747557a38f629c4f731251d5931253f3 rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"22084a82926f026c3305a229cb4a9d198a64bdfa","path":"verdicts/critic/sub/contracts-249-v1-broken.md","blob":"0ebd30a9747557a38f629c4f731251d5931253f3","reason":"blob не UTF-8: \'utf-8\' codec can\'t decode byte 0xd1 in position 8191: unexpected end of data"}\n'
CASE parent oid 0ebd30a9747557a38f629c4f731251d5931253f3 rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"22084a82926f026c3305a229cb4a9d198a64bdfa","path":"verdicts/critic/sub/contracts-249-v1-broken.md","blob":"0ebd30a9747557a38f629c4f731251d5931253f3","reason":"blob не UTF-8: \'utf-8\' codec can\'t decode byte 0xd1 in position 8191: unexpected end of data"}\n'
CASE name oid 0ebd30a9747557a38f629c4f731251d5931253f3 rc 0 stdout 'КАРТА: 17/17 зелёный\n' stderr 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":"475b537ef1b1813b9d32ba0051a3e6ad3d4d0ac1","path":"verdicts/critic/sub/contracts-249-v1-broken.md","blob":"0ebd30a9747557a38f629c4f731251d5931253f3","reason":"blob не UTF-8: \'utf-8\' codec can\'t decode byte 0xd1 in position 8191: unexpected end of data"}\n'
```

parent — самостоятельная мутация возвращения поиска в родительский каталог; name — замена сравнения OID сравнением пути. Обе ошибочно допускают перемещённый blob, в отличие от честной модели.

## Карта классов

К-01: чисто — `check_sdacha.sh --run` rc0, карта 17/17, дельта 2.
К-02: чисто — без изменений с вызова 1; основание: сохранённый вердикт Crit249a.
К-03: чисто — без изменений с вызова 1; основание: сохранённый вердикт Crit249a.
К-04: чисто — без изменений с вызова 1; основание: сохранённый вердикт Crit249a.
К-05: чисто — без изменений с вызова 1; основание: сохранённый вердикт Crit249a.
К-06: чисто — без изменений с вызова 1; основание: сохранённый вердикт Crit249a.
К-07: чисто — самостоятельный Git-мир и CLI, перемещённый OID rc1 KARTA_REGISTRY_INVALID.
К-08: чисто — две собственные мутации parent и name на переносе.
К-09: чисто — самостоятельный перенос и отсутствие во всём дереве; честный сосед rc0 с предупреждением.
К-10: чисто — без изменений с вызова 1; основание: сохранённый вердикт Crit249a.
К-11: чисто — без изменений с вызова 1; основание: сохранённый вердикт Crit249a.
К-12: чисто — без изменений с вызова 1; основание: сохранённый вердикт Crit249a.
К-13: н/п — секреты не входят в область дельты; без изменений с вызова 1.
К-14: чисто — сосед absent rc0 с предупреждением.
К-15: чисто — лист сдачи rc0, дельта 2.
К-16: чисто — без изменений с вызова 1; основание: сохранённый вердикт Crit249a.
К-17: н/п — продуктовая модель не объявлена; без изменений с вызова 1.

## Непроверенное и пределы

СОВЕТ contracts/249-karta-nedekodiruemyj-blob.md:34-40 — отдельные независимые опыты BOM, overlong, суррогатов и симлинков не проведены; ловец reviewer при проверке реализации. Будущие теги рассматриваются отдельной клеткой, но независимая расширенная атака за её пределом не заявляется. Прежний FAIL сохранён побайтно из 5126b3ba6740c3fdbe20790d22c4cfcbad0b0672: в OBJECT и origin/wip/249/critic этого файла нет, хотя задание утверждает обратное.

До freeze: получить слово владельца на замену frozen 193 И5/И7 и 232 И4 (`forks/249-istoricheskij-utf8.md`: ОТВЕЧЕНО нет), внести строку плана 249, выполнить обязательные двери и сверку СУД/независимости. Этот accept не заменяет решение владельца. Подключение CI — после реализации.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit249b` rc0, полный вывод:
```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit249b	3ce1b3652e6c8fcaa4fe1803186e75c6828ca7ae
critic	openai-codex/gpt-6.1-terra	allowed	Crit249b	3ce1b3652e6c8fcaa4fe1803186e75c6828ca7ae
```

## Проверенные команды

Все тяжёлые вызовы шли последовательно в `env -i` с PATH станции, HOME=`$PWD/tmp/h`, TMPDIR=`$PWD/tmp/t`, LANG=C.UTF-8, GIT_CEILING_DIRECTORIES=`$PWD/tmp`, VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1800 и SDACHA_BUDZHET_SEK=2700.

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 3ce1b3652e6c8fcaa4fe1803186e75c6828ca7ae --subject 249 --role critic` rc0.
- `bash scripts/check_sdacha.sh "$PWD" contracts/249-karta-nedekodiruemyj-blob.md --run` rc0: `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=2)`; автор заявил rc0.
- `bash fixtures/workshop_project/karta_utf8_249/red_karta_utf8_249.sh --model` rc0: CELLS 17 FAILURES 0. `--stabs` rc0: STABS 5 ЖИВЫХ 0, каждый NAMED_RED True HONEST_NEIGHBOR True, включая parent-dir-only.
- `python3 -B fixtures/workshop_project/karta_utf8_249/context.py` rc0: FROZEN 223 SOURCES 135 INTERSECTIONS 318 MISSING 0 EXTRA 0.
- `python3 -B fixtures/workshop_project/karta_utf8_249/verify.py --regressions` rc0 UNEXPECTED 0: 192 rc0 CELLS=46 GREEN=46; 232 rc0 KLETKI 136 KRASNYH 0; 171 rc0 KLETKI=71 ZELENYE=71 KRASNYE=0.
- `python3 -B "$PWD/tmp/mutations249b.py"` rc0: две независимые мутации, различающая клетка красная, честный сосед зелёный. Сырой вывод:
```text
MUTATION parent
RED moved-to-other-subdir RESULT,UNEXPECTED_SKIP,REFUSAL_REASON rc= 0 stdout= b'\xd0\x9a\xd0\x90\xd0\xa0\xd0\xa2\xd0\x90: 17/17 \xd0\xb7\xd0\xb5\xd0\xbb\xd1\x91\xd0\xbd\xd1\x8b\xd0\xb9\n' stderr= b'\xd0\x9f\xd0\xa0\xd0\x95\xd0\x94\xd0\xa3\xd0\x9f\xd0\xa0\xd0\x95\xd0\x96\xd0\x94\xd0\x95\xd0\x9d\xd0\x98\xd0\x95: ODIN_KLASS_KARTA_SKIPPED {"commit":"f7b4256c9ca49099723b9a34e0cf451830cadcf6","path":"verdicts/critic/sub/contracts-249-v1-broken.md","blob":"0ebd30a9747557a38f629c4f731251d5931253f3","reason":"blob \xd0\xbd\xd0\xb5 UTF-8: \'utf-8\' codec can\'t decode byte 0xd1 in position 8191: unexpected end of data"}\n'
OK history-subdir-absent rc= 0 reason= accepted
MUTATION name
RED moved-to-other-subdir RESULT,UNEXPECTED_SKIP,REFUSAL_REASON rc= 0 stdout= b'\xd0\x9a\xd0\x90\xd0\xa0\xd0\xa2\xd0\x90: 17/17 \xd0\xb7\xd0\xb5\xd0\xbb\xd1\x91\xd0\xbd\xd1\x8b\xd0\xb9\n' stderr= b'\xd0\x9f\xd0\xa0\xd0\x95\xd0\x94\xd0\xa3\xd0\x9f\xd0\xa0\xd0\x95\xd0\x96\xd0\x94\xd0\x95\xd0\x9d\xd0\x98\xd0\x95: ODIN_KLASS_KARTA_SKIPPED {"commit":"b8c3ca2b62fe531a2c80c33f899207f2164fcc77","path":"verdicts/critic/sub/contracts-249-v1-broken.md","blob":"0ebd30a9747557a38f629c4f731251d5931253f3","reason":"blob \xd0\xbd\xd0\xb5 UTF-8: \'utf-8\' codec can\'t decode byte 0xd1 in position 8191: unexpected end of data"}\n'
OK history-subdir-absent rc= 0 reason= accepted
```
