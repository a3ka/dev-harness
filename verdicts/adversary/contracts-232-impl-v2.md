accept
OBJECT=b5b22db54cbdd8938bcaa06ad8b20c93eb9ef350
СУД: repo=dev-harness; предмет=232; фаза=реализация; роль=adversary; вызов=2 (узкий; слово владельца R-0240; adversary/reviewer=1+1); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv232b; предыдущий=verdicts/adversary/contracts-232-impl-v1.md

## Область и решение

Узкий повтор ремонта Б-1/Б-2, новых привязок, зависимого регресса и проводки; нового полного суда не проводил. Блоков по измеренным состояниям не обнаружено. sourceCanon и модель 188 контрактом не объявлены; строк остатка с ловцом adversary нет. Исторический accept Adv232 относится к 57eda4e29, не к OBJECT; этот вердикт не заменяет последующий независимый reviewer на OBJECT. Независимость: коммиты ремонта имеют авторов implementer и architect, не adversary. Фактическая модель и её трасса подлежат сверке оркестратором. CI на OBJECT самостоятельно не подтверждён; известные отдельные красные причины среды/charter не объявляются зелёными.

## Честные контроли и зависимый регресс

B = `bash fixtures/workshop_project/karta_krome_232/red_karta_krome_232.sh`; TMPDIR — `tmp/adv232b` внутри копии. Команды CI запускались последовательно в одной цепочке `B --repo . && B --model && B --stabs`:

```text
B --repo .     rc=0 KLETKI 86 KRASNYH 0
B --model      rc=0 KLETKI 86 KRASNYH 0
B --stabs      rc=0 STABY 33 SVJAZI 57 ZHIVYH 0
bash fixtures/workshop_project/sdacha_193/red_sdacha_193.sh --repo .  rc=0 ИТОГ 193: rc=0 KLETKI=152 ZELENYE=152 KRASNYE=0
bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo . rc=0 KLETKI 100 KRASNYH 0
bash scripts/check_provodka.sh . 232  rc=2 NOT_IMPLEMENTED: контракта нет: <корень>/232
bash scripts/check_provodka.sh . contracts/232-gramm-karta-krome.md  rc=0 (вывод пуст)
```

Точный вызов из задания с `232` не принимает номер: второй аргумент этого инструмента — путь контракта. Зелёным назван только реально выполненный вызов с путём; первая команда и итог всей первоначальной цепочки — rc 2, не rc 0. Шаг `check:karta-krome-232-family-selftest` на OBJECT присутствует в `registry/ci-steps.tsv` и вызывает три режима B выше.

Дверь `bash scripts/check_verdict_karta.sh <корень> verdicts/critic/contracts-229-v1.md` rc 0, stdout `КАРТА: 17/17 зелёный`, stderr пуст, 112.81 с (на фоне параллельных проб, поэтому с 9.88/78.66 с из прежнего суда непосредственно не сравнивается). Тот же живой 178 в реальном тестовом Git-мире: `--file` rc 0 `КАРТА: 17/17 зелёный`; полный регресс 193 проверяет индекс/последний FAIL, 224 — done-путь. Честный Git blob `git hash-object fixtures/workshop_project/karta_krome_232/live178.md` = `0c079b17b3d1a3fee5cf58c5daf19ea9c156d713`.

## Б-1: реальные байты и сосед

На OBJECT использован `probe.py` с настоящими временными Git-мирами, установленными копиями scripts/registry, одной конфигурационной записью по полному blob, а не подменой production. В карту добавлена скрытая последовательность из 17 чистых классов перед реальными К-02/03/07 блок; у LF-соседа 17 реальных LF-строк чисты. Измерение через `suite`/`observe`: 24 пробы, число расхождений с ожидаемым rc/каналами в каждой = 0:

```text
разделитель  HEAD/API+CLI  --file  pre_judge
LF           rc=0          rc=0    rc=0
CR           rc=1          rc=1    rc=1
CRLF         rc=1          rc=1    rc=1
NEL          rc=1          rc=1    rc=1
U+2028       rc=1          rc=1    rc=1
U+2029       rc=1          rc=1    rc=1
FF           rc=1          rc=1    rc=1
VT           rc=1          rc=1    rc=1
```

Для отрицательных контроль проверял `KARTA_REGISTRY_INVALID:` и пустой stdout двери; у pre_judge — `ОТКАЗ: KARTA_NE_SHTATNA` и вложенную причину. Для LF проверял раскрытую карту и `VERDICT_BRANCH=wip/178/critic`. Реальный 178 на `--file` и изменения его сырых байтов в том же мире:

```text
live         rc=0 stdout=КАРТА: 17/17 зелёный
empty-lines  rc=1 stderr=ОТКАЗ: ... К-05: ссылка вне грамматики
BOM          rc=1 stderr=ОТКАЗ: ... К-05: ссылка вне грамматики
non-UTF-8    rc=1 stderr=ОТКАЗ: ... KARTA_REGISTRY_INVALID: 'utf-8' codec can't decode byte 0xff ...
empty        rc=1 stderr=ОТКАЗ: вердикт без раздела «## Карта классов»: ...
```

У отрицательных stdout пуст. Non-UTF-8 отказ — наблюдаемое поведение, не заявление, что такой ввод обязан приниматься. Полная батарея также содержит пары `config-add-only`, `config-remove-only`, `live-registered`, `live-empty`.

## Б-2 и адресные мутации

`probe.py` на настоящих мирах: `foreign-sha-prefix`, `foreign-sha-last-hex`, `prefix-sha`, `uppercase-sha`, `live-registered`, `live-empty`, `config-add-only`, `config-remove-only` — по каждой 0 расхождений; точный 40-символьный ключ допускает историческую карту, чужой полный ключ и схемно-короткий/верхний регистр не наследуют её.

Мутации по одной только в `git clone --no-hardlinks . tmp/adv232b/mut`, в фактическом `scripts/karta_registry.py`, с восстановлением исходника между опытами; каждый раз полная команда `B --repo <абсолютный путь к tmp/adv232b/mut>`. Сравнивается наблюдаемый предметный RED, а не один лишь ненулевой rc:

```text
text.split('\\n') -> text.splitlines(): rc=1 KLETKI 86 KRASNYH 9
  RED registry-{cr,crlf,u2028}-{head,file,pj}; дефектный CLI rc=0 либо pj rc=0
x['blob'] == blob -> x['blob'][:8] == blob[:8]: rc=1 KLETKI 86 KRASNYH 2
  RED foreign-sha-prefix, foreign-sha-last-hex; дефектный CLI rc=0
x['blob'] == blob -> x['blob'][:12] == blob[:12]: rc=1 KLETKI 86 KRASNYH 1
  RED foreign-sha-last-hex; дефектный CLI rc=0
x['blob'] == blob -> x['blob'][:39] == blob[:39]: rc=1 KLETKI 86 KRASNYH 1
  RED foreign-sha-last-hex; дефектный CLI rc=0
```

Все 4/4 самостоятельных мутанта пойманы, 0 прошли; каждый из новых стабов st31/st32/st33 в полном `--stabs` также отдельно пойман: st31 — все 9 заявленных сочетаний CR/CRLF/U+2028 × HEAD/file/pj, st32 и st33 — `foreign-sha-last-hex` каждый. Это реальные входы, не синтаксический отказ: мутант возвращал успешный CLI или pre_judge вместо ожидаемого отказа. 57/57 всех адресных связей семейства пойманы; 33 стаба, живых 0.

## Советы и ограничения

СОВЕТ: относительный номер `232` не является поддерживаемым аргументом `check_provodka.sh`; заданиям следует передавать путь контракта. Медленное повторное чтение реестра при длинной истории остаётся советом Rev232b С-1; измерение выше загружено параллельной работой и не доказывает изменения производительности относительно предыдущего OBJECT. Прежний совет Rev232b С-5 (независимое удаление проверок RAZDELITELY зелено при остальных отказах) в рамках настоящего вызова не переобъявляется блоком: без достижимого нарушения И5 одна зелёная мутация недостаточна по §Порог.
