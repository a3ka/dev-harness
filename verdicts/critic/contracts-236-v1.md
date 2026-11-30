FAIL
OBJECT=b454a7541f677fa4f041c176f41e1e5b6b13ef15
СУД: репо=dev-harness; предмет=236; фаза=контракт; роль=critic; вызов=1 (полный); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit236

## Находки

БЛОКИРУЕТ contracts/236-okna-istorii.md:54,112,114 — диагностика split не является доказанным критерием.
ОБЯЗАТЕЛЬСТВО: В1 требует ref, полный SHA, author и committer в отказе каждого нового split, включая annotated tag.
СОСТОЯНИЕ: реально построенный push/split из батареи, коммит implementer/orchestrator; источник ошибочной операции — printf в install_model, probe.py:315–321. Уже честный контроль не печатает ref. Замена этой операции печатью только `identity ` сохраняет rc и убирает все четыре обязательных поля; вход явно заявлен в В1 и создаётся существующей клеткой.
НАБЛЮДЕНИЕ: вся батарея на такой модели зелёная. Валидатор probe.py:390–393 смотрит лишь rc и подстроку `identity `, а не ref и данные коммита. Следовательно она допускает неверную диагностику и уже принимает не соответствующий В1 контроль.
ОБХОД: на модели заменить точный printf из probe.py:318 на `printf "identity \\n" >&2`, затем вызвать `probe.suite(target)` на построенной install_model модели: 48/0. Свойство исправления — реальный отказ на ветке и теге сравнивается с заранее снятыми конкретными ref, полным SHA и обеими identity, а не с одним маркером.

Воспроизведение в одноразовом клоне: `python3 -B tmp/critic_attack.py` rc 0. Скрипт импортирует probe из семьи, вызывает `probe.install_model(root,target)`, заменяет в target/.githooks/pre-push единственную строку `printf "ОТКАЗ: pre-push: identity расщеплена: %s author=%s committer=%s\\n" "$c" "$identity_an" "$identity_cn" >&2` на приведённую выше и запускает `probe.suite(target)`. Сырой итог:
```
push/split ЗЕЛЁНЫЙ СЫРОЙ_RC 1
push/split-tag ЗЕЛЁНЫЙ СЫРОЙ_RC 1
push/stale-tracking ЗЕЛЁНЫЙ СЫРОЙ_RC 1
КЛЕТКИ 48 КРАСНЫХ 0
ATTACK identity-diagnostic cells 48 failures 0
```
Отдельно `python3 -B tmp/critic_split.py` rc 0, без мутации; скрипт создаёт модель, seed и clone и вызывает `probe.push_world(repo,'split')`. Сырой вывод (байты UTF-8 показаны Python):
```
baseline rc= 1 expected= 1 stderr= b'\xd0\x9e\xd0\xa2\xd0\x9a\xd0\x90\xd0\x97: pre-push: identity \xd1\x80\xd0\xb0\xd1\x81\xd1\x89\xd0\xb5\xd0\xbf\xd0\xbb\xd0\xb5\xd0\xbd\xd0\xb0: 10768150d435778a00a26cf88df9dcfa9531fb64 author=implementer committer=orchestrator\n' unchanged= True
```

БЛОКИРУЕТ contracts/236-okna-istorii.md:46,48,114 — обязательная модель обходит единый шов устава.
ОБЯЗАТЕЛЬСТВО: Б5/Б6 требуют, чтобы оба режима check_charter использовали тот же delivery_import в scripts/lib_zones.sh, что и check_zones; --model объявлен честным контролем всех проверок.
СОСТОЯНИЕ: существующий в integration.py:42–49 механизм модели вызывает `_reference236.py import` непосредственно, а не delivery_import. Достижимый вход — предусмотренные owner-path и owner-new-local в обоих режимах настоящего check_charter.
НАБЛЮДЕНИЕ: при замене существующей функции delivery_import модели на `return 1` пять уставных клеток остаются зелёными: они проходят независимо от шва. Это именно имеющийся обход модели, не новая специально добавленная ветвь. Требуется общий вызов и различающая проверка использования шва обоими режимами без самоудостоверения маркером.
ОБХОД: `python3 -B tmp/critic_seam.py` rc 0: install_model; в target/scripts/lib_zones.sh замена единственной строки `delivery_import() { python3 -B "$(dirname "${BASH_SOURCE[0]}")/_reference236.py" import "$@"; }` на `delivery_import() { return 1; }`; `probe.suite(target,{x for x in probe.integration.CASES if x.startswith('charter/')})`. Сырой вывод:
```
charter/owner-path ЗЕЛЁНЫЙ СЫРОЙ_RC 0
charter/owner-new-local ЗЕЛЁНЫЙ СЫРОЙ_RC 1
charter/owner-offmain ЗЕЛЁНЫЙ СЫРОЙ_RC 1
charter/owner-path-oracle ЗЕЛЁНЫЙ СЫРОЙ_RC 0
charter/owner-new-local-oracle ЗЕЛЁНЫЙ СЫРОЙ_RC 1
КЛЕТКИ 5 КРАСНЫХ 0
ATTACK charter-seam cells 5 failures 0
```

## Двери и прочие атаки

В одноразовом клоне с отдельным .git `check_sdacha.sh . contracts/236-okna-istorii.md --run` rc 0: `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)`. Выставлены pinned shellcheck, Python и бюджеты из задания. Независимый запуск семейной команды: --catalog rc 0 (48 клеток, 13 мутаций, 22 связи); --sintaksis rc 0; --model rc 0 (48/0); --stabs rc 0 (13 мутаций, 0 живых); --repo . rc 1 (48/30). Каталог привязок прочитан из исполняемых MUTATIONS/LINKS, не из прозы. Фактические production red-before отсутствующих швов не объявлены пойманными мутациями.

`python3 -B tmp/critic_basis.py` rc 0: в модели заменена операция delivery_window на `printf 'DELIVERY_BASIS_INVALID: перечисление\\n' >&2; return 2`, затем выполнена настоящая клетка consumer/no-land. Сырой вывод:
```
consumer/no-land rc= 1 stdout= b'' stderr= b'DELIVERY_BASIS_INVALID: \xd0\xbf\xd0\xb5\xd1\x80\xd0\xb5\xd1\x87\xd0\xb8\xd1\x81\xd0\xbb\xd0\xb5\xd0\xbd\xd0\xb8\xd0\xb5\n\xd0\xbf\xd0\xbe\xd1\x82\xd1\x80\xd0\xb5\xd0\xb1\xd0\xb8\xd1\x82\xd0\xb5\xd0\xbb\xd0\xb8 116: \xd1\x81\xd0\xbf\xd0\xb8\xd1\x81\xd0\xbe\xd0\xba \xd1\x81\xd1\x83\xd0\xb4\xd0\xb8\xd0\xbc\xd1\x8b\xd1\x85 \xd0\xba\xd0\xbe\xd0\xbc\xd0\xbc\xd0\xb8\xd1\x82\xd0\xbe\xd0\xb2 \xd0\xbe\xd0\xba\xd0\xbd\xd0\xb0 \xd0\xbd\xd0\xb5\xd0\xb4\xd0\xbe\xd1\x81\xd1\x82\xd1\x83\xd0\xbf\xd0\xb5\xd0\xbd\n' valid= False
```
Отказ не был ошибочно принят за предметную красную клетку: требуемый токен отсутствующей пробы отсутствует.

## Советы

СОВЕТ contracts/236-okna-istorii.md:114 — клетка live/declared-overlap проверяет существующий precision, а не изменение любого из семи раздаваемых production-файлов; сама по себе зелёная она не свидетельствует реализации Б/В. Это отдельный ловец заявленной границы Д, а не самостоятельный блок.

## Карта классов
К-01: чисто — вход: check_sdacha --run rc 0, 11 дверей и 17 классов.
К-02: чисто — вход: contracts/236-okna-istorii.md:9–16, выбор владельца и Н-470 в задании.
К-03: чисто — вход: контракты 167, 210, 224 и границы Б6, В2, Г в contracts/236-okna-istorii.md.
К-04: чисто — вход: ЗОНА и ПЕРЕСЕЧЕНИЕ contracts/236-okna-istorii.md, context.py и precision в сдаточном листе.
К-05: чисто — вход: команды приёмки contracts/236-okna-istorii.md:102–118.
К-06: чисто — вход: собственная атака consumer/no-land с отказом основания выше.
К-07: блок — обязательная модель обходит единый шов устава.
К-08: блок — обязательная модель обходит единый шов устава.
К-09: чисто — вход: каталог 48 клеток, 13 мутаций и 22 связи.
К-10: блок — диагностика split не является доказанным критерием.
К-11: чисто — вход: probe.py ожидаемые SHA, refs и HEAD снимает до вызова субъекта.
К-12: чисто — вход: reference.py использует настоящий Git и razreshil; --regression использует suite 224.
К-13: н/п — секреты и наружные credentials не предмет контракта.
К-14: чисто — вход: контрольные клетки CONTROLS в --stabs и --model 48/0.
К-15: чисто — вход: --catalog rc 0: 48 клеток, 13 мутаций, 22 связи; --repo 48/30.
К-16: чисто — вход: contracts/236-okna-istorii.md:7,120–130, класс рисковый и названные остатки.
К-17: н/п — модель продукта 188 не объявлена, предмет — станционные Git-двери.
