FAIL
OBJECT=36fea14f3dd156848273ac89ce42763864762be2
СУД: репо=dev-harness; предмет=208; роль=critic; вызов=2/2 (scoped); фаза=v1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; предыдущий=verdicts/critic/contracts-208-v1.md FAIL 9770601092 (архив archive/208/critic-v1-fail-9770601092); класс риска=рисковый

Сессия Crit208V2; факт модели приведён по доступному контексту запуска, отдельный трейс fallback и запись счёта оркестратора в доступном HEAD не обнаружены: оркестратор обязан сверить их до материализации вердикта. Автор OBJECT — architect, критик — другая сессия. Scoped-поиск привязан к изменению дельты: вместо прежнего префиксного контроля субъекта заявлена побайтовая проверка полного вывода; соседняя мутация проверяет именно её.

## Карта классов
К-01: чисто — check_sdacha --run rc 0, pre_critic rc 0, precision rc 0.
К-02: чисто — вход: задание task-crit208v2.md и контракт 208, разделы «Предмет» и «Пересечение 140↔208».
К-03: чисто — git merge-base --is-ancestor 378e45782e HEAD rc 0; diff двери с A2 пуст; регресс 140/167 зелёный.
К-04: чисто — вход: раздел зон контракта и check_precision_gate rc 0.
К-05: чисто — вход: разделы приёмки и СДАЧА, команды с rc.
К-06: чисто — вход: probe208.py и оболочка объявляют rc 2 для недоступных зависимостей и дрейфа носителей.
К-07: чисто — --repo . rc 1, 23/18 на двери A2; --model rc 0, 23/0; разрешённый риск ожидает решения владельца.
К-08: чисто — st13/st14/st15 краснят r19/r20/r21; --stabs rc 0, 24 связи, 0 живых.
К-09: чисто — st16 краснит r22; честные r22/r23, octopus и цепочка merge проходят на модели.
К-10: блок — побайтовая проверка вывода нормализует CRLF до LF.
К-11: чисто — вход: probe208.py, отдельные временные миры и ожидания до чтения выхода субъекта.
К-12: чисто — вход: git merge-base и jq в модели, source.json и probe208.py.
К-13: н/п — вход: предмет и локальные миры не вводят секретных данных.
К-14: чисто — честные санкция r11 и оба порядка родителей r22/r23 зелёны на модели; octopus и цепочка merge допущены.
К-15: чисто — --repo 23/18 rc 1; --model 23/0 rc 0; --stabs 24/0 rc 0; 140 244/0 rc 0; check_ids rc 0.
К-16: чисто — вход: contracts/208-zamok-object-predok.md:3,39-48,164-180; риск и незащищённая смена риска названы.
К-17: н/п — вход: режим sourceCanon и архитектурная модель 187а для этого предмета не объявлены.

## Блок

БЛОКИРУЕТ contracts/208-zamok-object-predok.md:31 — приёмка не различает полный побайтовый вывод отказов, хотя эта проверка обязательна для исправления предыдущего блока; обязательная модель и лист сдачи fixtures/workshop_project/zamok_object_predok_208/SDACHA.md:18-20,96 прямо обещают байт-в-байт во всех режимах.
КЛАСС: К-10
ПРОИСХОЖДЕНИЕ: узкое-закрытие
ОБХОД: достижимый вход — существующая клетка r04: опубликованного предка нет, требуется отказ с причиной и выходом; аналогично r06 и r07. В копии существующей модели изменена именно существующая операция `otp` (`model/zamok_predmeta.sh:233`): формат `printf 'ОТКАЗ: %s: %s\n'` заменён на `printf 'ОТКАЗ: %s: %s\r\n'`; ветви, rc и остальной текст не менялись. Дверь реально выводит CRLF, а `probe208.py:67-69` запускает субъект с `text=True`, поэтому Python преобразует CRLF в LF до `k_text`/`k_stdout`. Настоящая команда батареи `--repo <корень-с-мутантом>` возвращает rc 0 и 23/0, несмотря на отличие байтов. Та же проверка нужна для обеих выходных труб во всех режимах; CRLF-мутант должен быть адресным стабом с красной клеткой, а честная модель — зелёной. Это соседняя форма того же прежнего класса полного вывода, а не новый поиск вне дельты.

АРБИТР: повтор FAIL по классу К-10 — созвать арбитра по вопросу, как обеспечить проверку полного вывода без нормализации байтов, соблюдая бюджет §Остановка. Разрешение владельца на смену риска 140↔208 арбитражем не заменяется.

## Закрытие остальных блоков

`git merge-base --is-ancestor 378e45782e HEAD` → rc 0; `git diff --stat 378e45782e HEAD -- scripts/zamok_predmeta.sh` → пусто. Контракт :39-48 и :174 честно фиксирует предупреждения A2 и отличающиеся отказы 208, ловца и запрет раздачи до ответа владельца. Вопрос выбора риска остаётся владельцу, сам по себе здесь не маскируется и не добавляется отдельным блоком.

Три удалённых сравнения полного адреса санкции и замена merge-base на first-parent воспроизведены в своей копии модели через `STAB_MUTACII` и `prognot_kletku`: st13/r19, st14/r20, st15/r21 и st16/r22 все красные. Мутации выхода st17/r04, st18/r06, st19/r07 также красные; все семь внесены адресно в source.json, и `--stabs` даёт 24/0. Честные соседние варианты в собственных мирах — пустой/изменённый subjectId, регистр роли и repoId, пустой repoId, короткий и uppercase object — отвергнуты; опубликованные octopus-merge с третьим родителем и цепочка трёх merge допущены. Это не утверждение, что произвольная реализация доказана эквивалентной.

## Сырые результаты атак

Все мутации выполнялись на одноразовых копиях модели в `$TMPDIR`, дерево OBJECT не правилось. `python3 .scratch-crit208v2/replay.py` применил `STAB_MUTACII` st13…st19 по одному к тексту модели и прогнал только соответствующий вход из `STAB_VHOD`: все семь напечатали `KRASNO`, `replay_rc=0`; подробные причины — неверный rc/вывод/учёт для st13–16 и несовпадение stderr для st17–19. `python3 .scratch-crit208v2/attack.py` прогнал все 23 клетки отдельно на трёх заменах существующего формата `otp`: CRLF, пробел перед LF, двойной LF. Сырой итог:
```
crlf KLETKI 23 KRASNYH 0 []
space KLETKI 23 KRASNYH 12 ['r04-predok-ne-opublikovan', 'r06-vperjod-verdikt-hvost', 'r07-vperjod-ne-opublikovan', 'r10-mimo-novoj-raboty', 'r12-sankcija-chuzhoj-object', 'r13-sankcija-iscerpana', 'r14-povtor-stroka-ne-dejstvuet', 'r15-povtor-bez-razreshenija', 'r16-pauza-vladelca', 'r19-sankcija-chuzhoj-predmet', 'r20-sankcija-chuzhaja-rol', 'r21-sankcija-chuzhoj-repo']
doublelf KLETKI 23 KRASNYH 12 ['r04-predok-ne-opublikovan', 'r06-vperjod-verdikt-hvost', 'r07-vperjod-ne-opublikovan', 'r10-mimo-novoj-raboty', 'r12-sankcija-chuzhoj-object', 'r13-sankcija-iscerpana', 'r14-povtor-stroka-ne-dejstvuet', 'r15-povtor-bez-razreshenija', 'r16-pauza-vladelca', 'r19-sankcija-chuzhoj-predmet', 'r20-sankcija-chuzhaja-rol', 'r21-sankcija-chuzhoj-repo']
attack_rc=0
```
`python3 .scratch-crit208v2/bytes.py` повторно вызвал мутированную дверь на мире r04 с `subprocess.run(..., capture_output=True)` без text mode; сырой вывод:
```
r04 rc= 1 stdout= b'' stderr_end= b'\xb8\xd0\xb1\xd0\xbe \xd0\xbe\xd0\xbf\xd1\x83\xd0\xb1\xd0\xbb\xd0\xb8\xd0\xba\xd0\xbe\xd0\xb2\xd0\xb0\xd1\x82\xd1\x8c \xd1\x80\xd0\xb0\xd0\xb1\xd0\xbe\xd1\x82\xd1\x83\r\n'
bytes_rc=0
```
`python3 .scratch-crit208v2/subject.py` разместил тот же мутант в одноразовом `<root>/scripts/zamok_predmeta.sh` и вызвал `bash fixtures/workshop_project/zamok_object_predok_208/red_zamok_object_predok_208.sh --repo <root>`; сырой вывод:
```
mutated --repo rc= 0
stdout= b'SUBJEKT 208: KLETKI 23 KRASNYH 0\n'
stderr= b''
subject_attack_rc=0
```
`python3 .scratch-crit208v2/neighbors.py` построил отдельный учёт и отдельные git-истории; сырой вывод:
```
sanction subjectId  rc 1 code OBJECT_UZHE_SUZHEN
sanction subjectId 0208 rc 1 code OBJECT_UZHE_SUZHEN
sanction rol Critic rc 1 code OBJECT_UZHE_SUZHEN
sanction repoId DEV-HARNESS rc 1 code OBJECT_UZHE_SUZHEN
sanction repoId  rc 1 code OBJECT_UZHE_SUZHEN
sanction object short rc 1 code OBJECT_UZHE_SUZHEN
sanction object upper rc 1 code OBJECT_UZHE_SUZHEN
octopus-third rc 0 stdout 'PUSCHEM Crit208 dev-harness/208 (sudja/critic)\n' stderr ''
merge-chain-three rc 0 stdout 'PUSCHEM Crit208 dev-harness/208 (sudja/critic)\n' stderr ''
neighbors_rc=0
```

## Прогоны

`bash scripts/check_sdacha.sh "$PWD" contracts/208-zamok-object-predok.md --run` → rc 0, `СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=6)`, совпадает с заявлением автора. Отдельные последовательные прогоны: `red_zamok_object_predok_208.sh --repo .` rc 1, `SUBJEKT 208: KLETKI 23 KRASNYH 18` (ожидаемое красное на A2 до реализации); `--model` rc 0, `MODEL 208: KLETKI 23 KRASNYH 0`; `--stabs` rc 0, `STABY 208: SVJAZI 24 ZHIVYH 0`; `--sintaksis` rc 0. `pre_critic --repo .`, `check_spec_ready`, `check_ids`, `check_ceilings`, `check_provodka --grammar`, `check_precision_gate`, `check_threat_model`, `check_predposylki` — каждый rc 0. `odin_agent_140 --model` rc 0, `MODEL_KLETKI 244 KRASNYH 0`; `obryv_167 --repo .` rc 0; `run_battery.sh zamok_predmeta` rc 0, 4/4. Стабы выполнялись последовательно, `check:antiplacebo` не запускался.
