accept
OBJECT=b81017c3cd3fb723bbf62bad1959b70a18d08b1d
СУД: репо=dev-harness; предмет=236; фаза=контракт; роль=critic; вызов=2 (узкий; исправление двух блоков вызова 1); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit236b; предыдущий=FAIL вызова 1 (7e75eb709, тот же путь)

## Результат исправления

Б-1 закрыт: в probe.py ref, полный SHA коммита (не tag-object), author и committer фиксируются до pre-push и проверяются в stderr как отдельные токены. Б-2 закрыт: оба режима модели check_charter используют delivery_import; клетками наблюдается потеря импорта при отключении шва и обход шва прямым вызовом эталона. Обязательства и граница не сужены. Остальное не пересуждалось без нового свидетельства риска.

В одноразовом клоне с отдельной .git `python3 -B fixtures/workshop_project/okna_istorii_236/critic_attacks.py --baseline` rc 0: исходные обходы дают 48/0 и 5/0. Та же команда без `--baseline` rc 0, сырой результат:
```
push/split КРАСНЫЙ СЫРОЙ_RC 1
push/split-tag КРАСНЫЙ СЫРОЙ_RC 1
push/stale-tracking КРАСНЫЙ СЫРОЙ_RC 1
КЛЕТКИ 50 КРАСНЫХ 3
ATTACK identity-diagnostic BASELINE False CELLS 50 FAILURES 3
charter/owner-path КРАСНЫЙ СЫРОЙ_RC 1
charter/owner-new-local ЗЕЛЁНЫЙ СЫРОЙ_RC 1
charter/owner-offmain ЗЕЛЁНЫЙ СЫРОЙ_RC 1
charter/owner-path-oracle КРАСНЫЙ СЫРОЙ_RC 1
charter/owner-new-local-oracle ЗЕЛЁНЫЙ СЫРОЙ_RC 1
charter/seam-fast ЗЕЛЁНЫЙ СЫРОЙ_RC 1
charter/seam-oracle ЗЕЛЁНЫЙ СЫРОЙ_RC 1
КЛЕТКИ 7 КРАСНЫХ 2
ATTACK charter-seam BASELINE False CELLS 7 FAILURES 2
```

`--stabs` rc 0: контроль 50/0, переставленные поля 3/0, 20 мутаций, живых 0. Код MUTATIONS/LINKS адресует отсутствующие ref, author, committer, укороченный SHA и маркер всем трём split-клеткам; disabled-import — обоим owner-path, bypass-charter-import — обоим seam. Контрольные отрицательные входы сохраняют полярность. `--catalog` rc 0: AST и runtime 50 клеток, 20 мутаций, 44 связи. Сопоставление diff с вызовом 1: прежние 13 мутаций и 22 связи сохранены; все 20 пойманы.

Соседние атаки выполнялись только во временном клоне: `python3 -B tmp/scope_attack.py` rc 0, замена существующего printf на ref с префиксом X и отдельно SHA с суффиксом X:
```
КЛЕТКИ 3 КРАСНЫХ 3
ATTACK ref-substring ['push/split', 'push/split-tag', 'push/stale-tracking']
КЛЕТКИ 3 КРАСНЫХ 3
ATTACK sha-suffix ['push/split', 'push/split-tag', 'push/stale-tracking']
```
Имя роли внутри ref не удовлетворяет отдельному author: это проверено стабом identity-no-author. В первой версии этого временного скрипта попытка подменить причину seam через lib была неэффективной: сама seam-клетка переопределяет функцию; её зелёные результаты не являются свидетельством проверки причины.

`python3 -B tmp/cause_attack.py` rc 0: заменена операция delivery_window на отказ `DELIVERY_BASIS_INVALID: unrelated` с rc 2 в достижимом consumer/no-land; сырой результат:
```
consumer/no-land КРАСНЫЙ СЫРОЙ_RC 1
ВЫХОД b'' b'DELIVERY_BASIS_INVALID: unrelated\n\xd0\xbf\xd0\xbe\xd1\x82\xd1\x80\xd0\xb5\xd0\xb1\xd0\xb8\xd1\x82\xd0\xb5\xd0\xbb\xd0\xb8 116: \xd1\x81\xd0\xbf\xd0\xb8\xd1\x81\xd0\xbe\xd0\xba \xd1\x81\xd1\x83\xd0\xb4\xd0\xb8\xd0\xbc\xd1\x8b\xd1\x85 \xd0\xba\xd0\xbe\xd0\xbc\xd0\xbc\xd0\xb8\xd1\x82\xd0\xbe\xd0\xb2 \xd0\xbe\xd0\xba\xd0\xbd\xd0\xb0 \xd0\xbd\xd0\xb5\xd0\xb4\xd0\xbe\xd1\x81\xd1\x82\xd1\x83\xd0\xbf\xd0\xb5\xd0\xbd\n'
КЛЕТКИ 1 КРАСНЫХ 1
ATTACK wrong-cause ['consumer/no-land']
```
Посторонний отказ не засчитан как отсутствие ПОТРЕБИТЕЛЬ-пробы.

## Двери

В одноразовом клоне при pinned shellcheck/Python и бюджетах задания: `--repo .` rc 1, 50/30; `--model` rc 0, 50/0; `--stabs` rc 0, 20/0; `--catalog` rc 0, 50/20/44; `--sintaksis` rc 0; `--regression` rc 0, KLETKI 100 KRASNYH 0. `bash scripts/check_sdacha.sh . contracts/236-okna-istorii.md --run` rc 0: СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=4).

`bash scripts/pre_critic.sh --repo . contracts/236-okna-istorii.md` rc 0: КРИТИК: дверь зелёная.

## Совет вызова 1

СОВЕТ contracts/236-okna-istorii.md:116 — live/declared-overlap проверяет существующий precision, а не изменение любого из семи раздаваемых production-файлов; это отдельный ловец заявленной границы Д, не самостоятельное свидетельство реализации Б/В.

## Карта классов
К-01: без изменений с вызова 1.
К-02: без изменений с вызова 1.
К-03: без изменений с вызова 1.
К-04: без изменений с вызова 1.
К-05: без изменений с вызова 1.
К-06: чисто — вход: независимая подмена delivery_window в consumer/no-land выше, неправильная причина красная.
К-07: чисто — вход: оба режима модели используют delivery_import, charter/owner-path и charter/owner-path-oracle красны на disabled-import.
К-08: чисто — вход: --stabs rc 0, 20 мутаций живых 0, адресные связи в коде.
К-09: без изменений с вызова 1.
К-10: чисто — вход: три split-клетки красны на identity-only и на отсутствии каждого поля, SHA-prefix и ref-substring; перестановка зелена.
К-11: без изменений с вызова 1.
К-12: без изменений с вызова 1.
К-13: без изменений с вызова 1.
К-14: чисто — вход: --stabs rc 0, эквивалентная перестановка 3/0 и контрольные входы мутантов зелёные.
К-15: чисто — вход: --catalog rc 0, 50/20/44; --repo rc 1, 50/30.
К-16: без изменений с вызова 1.
К-17: без изменений с вызова 1.
