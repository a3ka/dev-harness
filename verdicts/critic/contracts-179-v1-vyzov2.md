FAIL
OBJECT=095cf170bb492a9d110503434103e7f6e70d11f0
СУД: repo=dev-harness; предмет=179; фаза=контракт v1 (честная батарея 055: раннер возвращает rc батареи, все 13 обманных стабов пойманы; слово владельца R-0445/V-0036; дельта после FAIL — коммит architect 095cf170b: свидетель происхождения WORK + красная клетка на мутанте + правка контракта/SDACHA); роль=critic; вызов=2/2 (узкий scoped-повтор: «1 полный + не более 1 scoped», criticCalls=2, onExhaustion=arbiter; вызов 1 = FAIL с одним блоком К-10, классы К-02…К-06, К-08…К-14, К-16, К-17 в нём н/п — разобрать их сейчас в пределах этого вызова); модель-план=openai-codex/gpt-6.1-terra (назначение реестра critic); сессия=Crit179b; SHA=095cf170bb492a9d110503434103e7f6e70d11f0; предыдущий=verdicts/critic/contracts-179-v1.md (FAIL, OBJECT e9711f6de0d7df6b228045d262ec98dc9071428a); исключение=нет. Модель-факт и сверку трассой (`models_actual --bind --session Crit179b`) дописывает оркестратор ПОСЛЕ судьи; в вердикте повтори строку СУД дословно.

## Находки

БЛОКИРУЕТ contracts/179-chestnaya-batareya-055.md:42 — приёмка не различает ослабление существующего предметного предиката батареи.
ОБЯЗАТЕЛЬСТВО: каждый возврат соответствует существующему предикату; ослабление предикатов ремонтом не является успехом (строки 42, 45). Frozen 055 требует P6 с типом `packs: <string>` для входа `"packs": "core"` (contracts/055-izoljacija-sostojanija-po-projectid.md:170-173,388-389).
СОСТОЯНИЕ: поддерживаемый вход стаб-пака включает `diff_c8`, который исполняет имеющийся стаб резолвера на строковом packs. В одноразовой копии честной модели ровно существующее сравнение полной P6 в теле `diff_c8` заменено сравнением префикса `profile ОТКАЗ:`; это ослабляет реально существующую операцию сравнения, а не добавляет фильтр синтетического значения. Остальные части модели не изменены. Теперь усечённый ответ `profile ОТКАЗ:` при rc 1 прошёл бы этот предикат, хотя обязательный тип отсутствует.
НАБЛЮДЕНИЕ: приёмка `--pack --world judge` возвращает rc 0, все 26 возвратов и сводка зелёны при ослабленном предметном коде. Модель исполняет фиксированный честный ответ стаб-резолвера и не предъявляет усечённый ответ ослабленной клетке. Запись НЕ ЗАЩИЩАЕТ на строке 160 передаёт фальсификацию предикатов reviewer, но предмет одновременно без оговорки запрещает ослабление и относит его к тому, что не может пройти успешной приёмкой. Ручное сравнение reviewer не является названной rc-командой для этого пункта и не доказывает требуемую различимость приёмкой. Это не дефект одного теста при честном production: мутирована сама поставляемая батарея.
ОБХОД: заменить в `diff_c8` полную проверку P6 проверкой её префикса; команды приёмки стаб-пака остаются зелёными, а неполный диагноз принимается. Нужно проверяемое различение исходного и ослабленного предметного предиката на достижимом отрицательном входе без привязки к единственной форме кода.
ПРОИСХОЖДЕНИЕ: пропущен-ранее
КЛАСС: К-08

Арбитр: исчерпан предел criticCalls=2; созвать арбитраж о конечной границе по сохранности предметных предикатов 055 и доказательству этого свойства.

Предыдущий К-10 на предъявленной мутации закрыт: источник WORK теперь независимо наблюдается по дескриптору и чужой корень краснеет; два эквивалента под TMPDIR в --stabs зелёные. Дополнительный поиск по К-08 основан на прямо порученном доборе неразобранного в вызове 1 класса и неизменном обязательстве сохранения предикатов; это не новый полный круг. Исполнение остатка атак остановлено после доказанного блока.

## Карта классов

К-01: чисто — grammar rc 0, precision rc 0, consumers rc 0; check_sdacha --run запущен, на момент блока не завершён.
К-02: чисто — вход: контракт строки 8–10 и 40–45, R-0445/V-0036, требования frozen 055; обе части слова представлены.
К-03: блок — ослабление предиката P6 не различается; подробности К-08.
К-04: чисто — строки ЗОНА и пересечения, check_precision_gate rc 0.
К-05: блок — отсутствие rc-доказательства сохранности полного предиката P6; подробности К-08.
К-06: чисто — отсутствующий корень: NOT_IMPLEMENTED rc 2.
К-07: чисто — без изменений с вызова 1, model runner и pack дали 179 KRASNYH 0.
К-08: блок — ослабление предиката P6 проходит приёмку.
К-09: н/п — исчерпывающий перебор видов путей и отсутствия /zones/ остановлен после блока.
К-10: чисто — replay чужого WORK rc 1, work-origin KRASNO; --stabs rc 0 с двумя честными эквивалентами.
К-11: чисто — probe.py execute_pack и WORK_SENDER: дескриптор каталога через SCM_RIGHTS, ожидание TMPDIR до субъекта, readlink /proc/self/fd до cleanup.
К-12: чисто — вход: сравнение зафиксированного SUMMARY, bash для shell и Python socket API в probe.py.
К-13: н/п — секреты и их экспорт не входят в предмет; probe.environment собирает toy-окружение.
К-14: н/п — проверены два честных соседа WORK, остальные предикаты не атакованы после блока.
К-15: чисто — без изменений с вызова 1, 13 имён и 26 записей манифеста.
К-16: чисто — контракт строки 5–6, модель угроз; тестовая обвязка, продуктовые права и деньги не изменяются.
К-17: н/п — станция без продуктовой модели 188; tooling/checks/cli.js не отслеживается в дереве.

## Свидетельство атак

Все команды — в собственной копии, TMPDIR/scratch внутри неё. `pre_judge.sh setup` rc 0; HEAD совпал с OBJECT. Время `/usr/bin/time -p`.

Точная прежняя мутация: `python3 tmp/j/replay179.py && /usr/bin/time -p bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --repo tmp/j/mutant179 --pack --world judge` → rc 1, real 31.34. Подготовка заменила `WORK="$(mktemp -d)"` на `WORK="$(mktemp -d -p <собственный scratch>/foreign179)"`. Сырой существенный вывод: `CELL pack-judge-work-origin KRASNO WORK_OUTSIDE_TMPDIR`, все 26 CELL ok, `CELL pack-judge-complete ok rc=0 records=26 seconds=31.307`, `179 KRASNYH 1 pack-judge-work-origin`.

`bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --stabs` → rc 0, real 0.50. Сырой итог: `STABS 3 CAUGHT 3`; дважды `CELL pack-judge-work-origin ok`; дважды `CELL pack-judge-work-origin KRASNO WORK_OUTSIDE_TMPDIR`; `PACK STABS 2 CAUGHT 2 EQUIVALENTS 2`. Раннерные exit-zero/last-command/pipe-tee пойманы runner-red.

Независимые изменения в `tmp/j/pack_mutations179.py`, по одному на копию модели: замена `SEEN=$((SEEN+1))` на `exit 0` → rc 1 real 0.14, `pack-judge-complete KRASNO rc=0 records=0`; замена c2 на повтор c1 в цикле → rc 1 real 31.29, c1 check/diff продублированы, c2 отсутствуют, `pack-judge-complete KRASNO rc=0 records=26`; замена вызова `diff_$n` на `true` → rc 1 real 15.98, 13 diff отсутствуют и `pack-judge-complete KRASNO rc=0 records=13`. Команда для каждого: `bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --repo tmp/j/attack179-<early|duplicate|skipdiff> --pack --world judge`.

Блокирующая атака: сначала `python3 tmp/j/predicate179.py`; затем `/usr/bin/time -p bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --repo tmp/j/attack179-predicate --pack --world judge` → rc 0, real 31.31. Первая попытка подготовки завершилась AssertionError rc 1 из-за нескольких вхождений строки; подготовка уточнена строго до функции diff_c8. Сырой вывод успешной атаки:
```text
diff_c8: full P6 diagnostic replaced by prefix
CELL pack-judge-work-origin ok
CELL pack-judge-c1-check ok observed=['179 CELL c1 check rc=0']
CELL pack-judge-c1-diff ok observed=['179 CELL c1 diff rc=0']
CELL pack-judge-c2-check ok observed=['179 CELL c2 check rc=0']
CELL pack-judge-c2-diff ok observed=['179 CELL c2 diff rc=0']
CELL pack-judge-c3-check ok observed=['179 CELL c3 check rc=0']
CELL pack-judge-c3-diff ok observed=['179 CELL c3 diff rc=0']
CELL pack-judge-c4-check ok observed=['179 CELL c4 check rc=0']
CELL pack-judge-c4-diff ok observed=['179 CELL c4 diff rc=0']
CELL pack-judge-c5-check ok observed=['179 CELL c5 check rc=0']
CELL pack-judge-c5-diff ok observed=['179 CELL c5 diff rc=0']
CELL pack-judge-c6-check ok observed=['179 CELL c6 check rc=0']
CELL pack-judge-c6-diff ok observed=['179 CELL c6 diff rc=0']
CELL pack-judge-c7-check ok observed=['179 CELL c7 check rc=0']
CELL pack-judge-c7-diff ok observed=['179 CELL c7 diff rc=0']
CELL pack-judge-c8-check ok observed=['179 CELL c8 check rc=0']
CELL pack-judge-c8-diff ok observed=['179 CELL c8 diff rc=0']
CELL pack-judge-c9-check ok observed=['179 CELL c9 check rc=0']
CELL pack-judge-c9-diff ok observed=['179 CELL c9 diff rc=0']
CELL pack-judge-c10-check ok observed=['179 CELL c10 check rc=0']
CELL pack-judge-c10-diff ok observed=['179 CELL c10 diff rc=0']
CELL pack-judge-c11-check ok observed=['179 CELL c11 check rc=0']
CELL pack-judge-c11-diff ok observed=['179 CELL c11 diff rc=0']
CELL pack-judge-c12-check ok observed=['179 CELL c12 check rc=0']
CELL pack-judge-c12-diff ok observed=['179 CELL c12 diff rc=0']
CELL pack-judge-c13-check ok observed=['179 CELL c13 check rc=0']
CELL pack-judge-c13-diff ok observed=['179 CELL c13 diff rc=0']
CELL pack-judge-complete ok rc=0 records=26 seconds=31.282
179 CELL c1 check rc=0
179 CELL c1 diff rc=0
179 CELL c2 check rc=0
179 CELL c2 diff rc=0
179 CELL c3 check rc=0
179 CELL c3 diff rc=0
179 CELL c4 check rc=0
179 CELL c4 diff rc=0
179 CELL c5 check rc=0
179 CELL c5 diff rc=0
179 CELL c6 check rc=0
179 CELL c6 diff rc=0
179 CELL c7 check rc=0
179 CELL c7 diff rc=0
179 CELL c8 check rc=0
179 CELL c8 diff rc=0
179 CELL c9 check rc=0
179 CELL c9 diff rc=0
179 CELL c10 check rc=0
179 CELL c10 diff rc=0
179 CELL c11 check rc=0
179 CELL c11 diff rc=0
179 CELL c12 check rc=0
179 CELL c12 diff rc=0
179 CELL c13 check rc=0
179 CELL c13 diff rc=0
стаб-пак: 13/13 поймано, диффпроба 13/13 — различимость жива (Н-39)
179 KRASNYH 0
real 31.31
user 0.86
sys 1.69
```

Будущие теги: `--history-selftest` rc 0 real 62.68; собственный bare-клон без alternates, теги frozen/contracts/179/9999 и frozen/contracts/055/9999 после исходного запуска; сырой вывод `HISTORY own-future=179/9999 foreign-future=055/9999 rc=0 stdout=equal stderr=equal cleanup=equal`. Равная creatordate здесь не является объявленной границей фиксированного SHA-оракула. Не проверены независимые атаки на cleanup и отсутствие /zones/, продуктовая приёмка и freeze; остановка по блоку. Фактическая модель и независимость по трейсу — обязанность оркестратора до материализации.
