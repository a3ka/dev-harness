FAIL
OBJECT=9931be90636f48ce0924de423db4ba55c5a9d83b
СУД: repo=dev-harness; предмет=181; фаза=контракт v1; роль=critic; вызов=1; сессия=Crit181b; модель-план=config/agent_models.json; SHA=9931be90636f48ce0924de423db4ba55c5a9d83b

## Блоки

БЛОКИРУЕТ contracts/181-remont-dverej-sdachi-done.md:46,66 — К-08: критерий не различает удаление учёта последнего FAIL.
ОБХОД: в одноразовом клоне к честной модели применена замена существующей операции `if [ "${telo%%$'\n'*}" = FAIL ]; then` на `if false; then` в `karta_index`. Вся дверь `B --repo <клон> --door map` остаётся зелёной, хотя код больше не устанавливает `K193_POSLED_FAIL`. Источник входа — поддерживаемая операция сдачи с поздним вердиктом FAIL, незакрытым блоком К-03 и пустой дельтой; источник ошибочного механизма — удалённая операция установления последнего FAIL, существующая в базовой библиотеке и модели. На этом входе честная модель отказывает, мутант принимает и скрывает долг. Требуемое свойство: публичная команда сдачи обязана отличать незакрытый блок позднего FAIL от закрытого, включая соседний честный случай; не предписывается способ реализации.

Сырой вывод атаки (`python3 tmp/j/attack.py`, отдельный `.git` клона, rc 0; команда внутри — `bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --repo <клон> --door map`):
```
### map-ignore-last-fail rc 0
map-single GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-linear-sdacha GREEN RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
map-linear-karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
KLETKI 11 KRASNYH 0
```
Второй вход построен имеющимся `probe.map_cell` как `map-linear-sdacha`, но `probe.sheet` создаёт пустую дельту вместо закрытия К-03. Команда `python3 tmp/j/fail_attack.py`, rc 0, сырой вывод предметных дверей:
```
CASE honest late K-03 FAIL, empty delta
map-linear-sdacha RED RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-03 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
CASE deleted-last-fail late K-03 FAIL, empty delta
map-linear-sdacha RED RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=0)\n' stderr='' UNCHANGED True
```
Метка RED здесь принадлежит неизменённому ожиданию исходной клетки, не означает отказ мутанта: сырой rc мутанта равен 0. `tmp/j` — судейский scratch, не часть поставки.

БЛОКИРУЕТ contracts/181-remont-dverej-sdachi-done.md:44,66 — К-09: обязательная честная модель принимает несовпадающие побайтно первые строки.
ОБЯЗАТЕЛЬСТВО: М1 допускает два разных blob только при побайтно равных первых строках; иначе прежний отказ.
СОСТОЯНИЕ: настоящий Git-мир `map-linear-karta`, ранний blob начинается `FAIL\r\n`, поздний — `FAIL\n`; остальные условия штатного положительного сценария сохранены. Источник входа — поддерживаемая Git-операция записи и коммита вердикта; ограничение на LF в контракте не заявлено. Источник механизма — `model.py:77` сравнивает `group[a].splitlines()[0]` и `group[b].splitlines()[0]`, что удаляет `\r` и не сохраняет байтовую разницу.
НАБЛЮДЕНИЕ: команда `python3 tmp/j/line_attack.py` rc 0; сырой вывод:
```
INPUT earlier first-line bytes: FAIL\r\n; later first-line bytes: FAIL\n
map-linear-karta GREEN RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
RESULT accepted= True
```
Свойство закрытия: модель и публичные двери отказывают при различии байтов первой строки и принимают действительно равного соседа; `--model` остаётся честным контролем. Это нарушение самой обязательной модели, а не только отсутствие стаба.

БЛОКИРУЕТ contracts/181-remont-dverej-sdachi-done.md:31,57 — К-03: обязательная модель противоречит сохранённому frozen 204/1 И5.
ОБЯЗАТЕЛЬСТВО: `git show frozen/contracts/204/1^{commit}:contracts/204-karta-vyzova-po-faze.md` требует для истории два plumbing-обхода, «не ls-tree на каждом коммите»; 181 ограничивает разрешённые изменения 204 исключением М1 и прямо сохраняет остальное. R-0532 изменения этого ограничения не содержит.
СОСТОЯНИЕ: `model.py:34-35,46-49` вводит `files(c)` с `git ls-tree -rz` и вызывает его в цикле по каждому коммиту `rev-list ... HEAD`; модель подставляется при обязательном `B --model`.
НАБЛЮДЕНИЕ: текст модели содержит противоположный frozen алгоритм, несмотря на зелёный `--model`. Свойство закрытия: обязательная модель и контракт совместимы с неизменённым 204/1 либо полномочная роль явно решает изменение чужого frozen обязательства; зелёная батарея не является разрешением на его отмену.

## Проверки и атаки

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 9931be90636f48ce0924de423db4ba55c5a9d83b --subject 181 --role critic` → rc 0.
- `SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/181-remont-dverej-sdachi-done.md --run` → rc 0: `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)`. Лист включает `--model`, `--stabs`, context и precision; отдельный вывод каждого стаба этим судом не сохранён.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/181-remont-dverej-sdachi-done.md` → rc 0, `OK`. Проверены зоны и выборочно живые frozen 195/1, 204/1; риск авторизации, ПРОВОДКА, R-0532, frontier и границы зон прочитаны.
- `python3 tmp/j/attack.py` rc 0: в собственном Git-клоне `--repo ... --door consumer` после удаления приоритета собственной зоны → rc 1, `consumer-own-priority RED RAW_RC 0`; после удаления проверки author внешней зоны → rc 1, в том числе `consumer-other-role RED RAW_RC 0`; `--repo ... --door done` после удаления согласования номера → rc 1, `review-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0` и то же для adversary. Это пойманные мутации, не блоки.
- В том же клоне до и после добавления annotated `frozen/contracts/181/999` и `frozen/contracts/999/999` на HEAD, `B --model` → rc 0, `KLETKI 45 KRASNYH 0`; предметные строки результатов совпали. Это проверка тегов окружения установки, не полная атака на refs/origin внутри каждого мира и не проверка равной creatordate; последняя не выполнялась.
- `bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --repo "$PWD/tmp/j/mutant"` → rc 1, `ИТОГ 204: rc=1 KLETKI=23 ZELENYE=20 KRASNYE=3`; клетки b1/g1/f4 требуют прежнего безусловного отказа двух blob и затронуты явно разрешённым М1, поэтому без отдельного анализа не объявляются регрессом.
- Живые `zamok_predmeta.sh --sudit`, done 218/087 и check_sdacha 179 не запускались: это не область суда.

## Карта классов

К-01: чисто — сдаточный лист rc 0, precision rc 0; комплект и зоны предъявлены.
К-02: чисто — вход R-0532 и R-0543, граница трёх дверей и передача orchestrator.
К-03: блок — frozen 204/1 И5 против `ls-tree` на каждом коммите в модели.
К-04: чисто — precision rc 0, зоны implementer/orchestrator и выборочные frozen 195/204.
К-05: чисто — входы критериев содержат B --repo, --model, --stabs и rc-команды формы.
К-06: чисто — вход обработки исключений `probe.py` возвращает rc 2 NOT_IMPLEMENTED.
К-07: блок — модель, называемая честной, не удовлетворяет М1 побайтного сравнения.
К-08: блок — удаление установления последнего FAIL зелено на всей map-батарее.
К-09: блок — несовпадающие первые строки Git blob принимаются моделью.
К-10: чисто — входы `probe.py` сравнивают rc, stdout, stderr и состояние мира; done использует наблюдение тега 231.
К-11: чисто — вход BASE и предварительно заданные ожидания в probe, отдельные Git-миры.
К-12: чисто — вход публичные CLI, validate_std и существующий done 231.
К-13: н/п — секретные входы и публичный вывод секретов не предмет.
К-14: чисто — входы map-single, numeric/fraction, consumer-own-probed и exact; 45/45 в --model.
К-15: чисто — `--model` сообщил 45 клеток, карта SDACHA 17/17; 13 стабов заявлены в коде LINKS.
К-16: чисто — класс рисковый и модель угроз объявлены; не проверялся живой done.
К-17: н/п — станционные Git-двери, продуктовая модель 188 не объявлена.
