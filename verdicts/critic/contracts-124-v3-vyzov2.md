FAIL
OBJECT=85fb4e66ca51cc32d8fc3bf4162f6db61b16859d

СУД: repo=dev-harness; предмет=124; фаза=контракт v+1 (v3: единственный открытый PR реализации на ключ K = (repo, subject, действующий frozen, phase); дельта после FAIL — коммит architect 85fb4e66c (приоритет прежних отказов г1–г6 над identity: модель, красные клетки, мутация, сдача)); роль=critic; вызов=2 (узкий scoped-повтор по v3: «1 полный + не более 1 scoped», criticCalls=2; предыдущий вызов 1 по v3 = FAIL с одним блоком К-07, остальные классы в нём н/п — разобрать их сейчас в пределах этого вызова; старый accept v2 на v3 НЕ переносится); модель-план=openai-codex/gpt-6.1-terra (назначение реестра critic); сессия=Crit124v3b; SHA=85fb4e66ca51cc32d8fc3bf4162f6db61b16859d; предыдущий=verdicts/critic/contracts-124-v3.md (FAIL, OBJECT 95e7cbc23de4629d76e2b2ce33c76292ec61d885, коммит 40c78d12e в ветке wip/124/critic); исключение=нет. Модель-факт и сверку трассой дописывает оркестратор ПОСЛЕ судьи; в вердикте повтори строку СУД дословно.

## Находки

БЛОКИРУЕТ contracts/124-push-produkta.md:64,76,100 — приоритет г1–г6 в обязательной модели по-прежнему нарушается, если schema или её runtime недоступны.
КЛАСС: К-07
ПРОИСХОЖДЕНИЕ: узкое-закрытие
ОБЯЗАТЕЛЬСТВО: И1 требует, чтобы ошибки г1–г6 побеждали новую ступень; И7 прямо включает отсутствующую schema/runtime в identity-отказ. Защищённая ветка main должна давать прежнюю причину до новой ступени. Отсутствие schema — явно объявленный отрицательный случай, хотя штатная поставка предусматривает её наличие.
СОСТОЯНИЕ: тот же поддерживаемый вход `--branch main` без body-file, что и в предыдущем блоке, но установленная рядом с копией модели schema недоступна. Новый `preflight` вызывается внутри main; существующее чтение schema на уровне модуля выполняется раньше него. Аналогично импорт jsonschema происходит до main.
НАБЛЮДЕНИЕ: копия неизменённого reference.py без соседнего publication.schema.json завершается rc 1 с Python traceback FileNotFoundError вместо `push_product ОТКАЗ: ветка защищена: main`. При недоступном jsonschema (`python3 -S`) получается traceback ModuleNotFoundError вместо прежнего отказа. Это нарушение самой обязательной модели, а не лишь зелёная специально добавленная мутация. Исправление должно обеспечивать прежний отказ до загрузки/валидации identity-зависимостей, а при пройденных г1–г6 и недоступной зависимости — точный отказ И7; требуется различающая красная клетка и честный сосед.

АРБИТР: созывается арбитраж о конечной границе: повторный К-07, приоритет транспортного отказа над недоступной schema/runtime. Бюджет critic 2/2 исчерпан; оркестратор фиксирует позицию автора. Арбитраж не заменяет accept.

## Карта классов

К-01: чисто — check_sdacha --run rc 0; precision rc 0; grammar rc 0; spec_ready rc 0.
К-02: н/п — после доказанного повторного блока задана немедленная остановка; полнота источников не досужена.
К-03: н/п — после блока полная сверка всех чужих frozen-обязательств не окончена; legacy и старая модель 70/70.
К-04: чисто — contracts/124-push-produkta.md раздел исполнителей и зон; precision rc 0.
К-05: чисто — contracts/124-push-produkta.md раздел «Батарея и приёмка», rc-команды и отдельная живая приёмка.
К-06: н/п — after-proof досрочная остановка; не все ошибки окружения отдельно воспроизведены.
К-07: блок — schema/runtime загружаются до прежней двери.
К-08: н/п — 21 штатный стаб пойман, но не все предписанные собственные мутации выполнены до остановки.
К-09: н/п — полное покрытие объявленных входов не досужено после блока.
К-10: чисто — probe.py exercise сравнивает rc, stdout/stderr, refs, PR и историю; атака порядка замены красна.
К-11: чисто — probe.py exercise снимает ожидание, PR и refs до вызова субъекта.
К-12: чисто — reference.py identity использует Draft202012Validator и publication.schema.json.
К-13: н/п — legacy 70/70 включает прежние token-сверки, полнота белого списка не проверена до остановки.
К-14: н/п — canonical-json-equivalent и сосед identity-before-preflight зелёные; не все предикаты проверены двусторонне.
К-15: чисто — --catalog rc 0: 47/21/21; --repo rc 1: 47/31; --model rc 0: 47/0; --stabs rc 0: 21/0; legacy и red --model по 70/70.
К-16: чисто — contracts/124-push-produkta.md:4 и раздел модели угроз: штатный доверенный контур и локальная граница с ловцами.
К-17: н/п — контракт: АРХИТЕКТУРА н/п, продуктовая модель/sourceCanon не объявлены.

## Свидетельство атак

Связь поиска с дельтой: проверялось закрытие того же К-07 на другом явно оговорённом состоянии identity-зависимости; schema импортировалась до нового preflight. Старый accept v2 не переносится. Commit 85fb4e66c содержит строку РАЗРЕШИЛ-ВЛАДЕЛЕЦ со словом от 2026-12-03; дифф контракта добавляет одну строку о уже обещанном приоритете. Фактическая модель и независимость по трейсу — обязанность оркестратора до материализации.

Прежний вход, неизменённое дерево:
```
python3 -B fixtures/workshop_project/push_produkta_124/reference.py scripts/push_product.sh --repo . --branch main --sha 0000000000000000000000000000000000000000 --title test
push_product ОТКАЗ: ветка защищена: main
rc=1; real 0.07
```
--model и --stabs: все 47 честных входов зелёные, включая priority-g1/g2/g6 и priority-identity-after-g6; новый сосед мутанта зелёный, identity-before-preflight пойман. --repo: три г1/г2/г6 зелёные, priority-identity-after-g6 красна; всего 31 красная. Предыдущая старая модель: V3-priority-before.json, три прежних входа rc 1 батареи с субъектом rc 2 вместо rc 1, сосед зелёный.

Независимая атака отсутствующей schema: внутри одноразового scratch скопирован reference.py побайтно без соседней schema, затем он вызван с абсолютным путём к неизменённому scripts/push_product.sh и argv прежнего входа. Команда `python3 -B tmp/j/schema124.py` rc 0 (обвязка), real 0.12; сырой вывод обвязки:
```
rc= 1 stdout= '' stderr= 'Traceback (most recent call last):\n  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t6a0a81d52/m/tmp/j/missing-schema-rrb7zyjk/reference.py", line 18, in <module>\n    SCHEMA = json.loads((HERE / \'publication.schema.json\').read_text())\n                        ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File "/usr/lib/python3.12/pathlib.py", line 1029, in read_text\n    with self.open(mode=\'r\', encoding=encoding, errors=errors) as f:\n         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File "/usr/lib/python3.12/pathlib.py", line 1015, in open\n    return io.open(self, mode, buffering, encoding, errors, newline)\n           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\nFileNotFoundError: [Errno 2] No such file or directory: \'/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t6a0a81d52/m/tmp/j/missing-schema-rrb7zyjk/publication.schema.json\'\n'
```
Воспроизведение обвязки: создать каталог внутри копии, скопировать в него только reference.py, вызвать `python3 -B <каталог>/reference.py <абсолютный-корень>/scripts/push_product.sh --repo <абсолютный-корень> --branch main --sha 0000000000000000000000000000000000000000 --title test`. Схема не копируется. Проверена также соседняя недоступность runtime:
```
python3 -S -B fixtures/workshop_project/push_produkta_124/reference.py scripts/push_product.sh --repo . --branch main --sha 0000000000000000000000000000000000000000 --title test
Traceback (most recent call last):
  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t6a0a81d52/m/fixtures/workshop_project/push_produkta_124/reference.py", line 15, in <module>
    import jsonschema
ModuleNotFoundError: No module named 'jsonschema'
rc=1; real 0.02
```

Собственная мутация порядка: в копии модели переставлены существующие вызовы `gh pr close` и `gh pr comment`, только один дефект; `python3 -B tmp/j/attack124.py` rc 1, real 80.47: `CELL replacement-comment-down RED ('PR_CHANGED_ON_REFUSAL', ... 'state': 'closed', ... 'comments': [] ...)`, `CELL replacement-close-down RED`, `KLETKI= 47 KRASNYE= 2`. Остальные 45 клеток этой атаки зелёные. Ошибка comment доступна через предусмотренный сетью сценарий И6; батарея действительно её различает.

Теги на настоящем Git в одном мире (не снимок транспорта): `python3 -B tmp/j/tag124.py`, rc 0, real 4.29. Сырая предметная часть:
```
baseline rc= 1 stdout= '' stderr= 'push_product ОТКАЗ: PUBLICATION_DUPLICATE\n' effects_unchanged= True
foreign rc= 1 stdout= '' stderr= 'push_product ОТКАЗ: PUBLICATION_DUPLICATE\n' effects_unchanged= True
own-future rc= 2 stdout= '' stderr= 'push_product NEEDS_ENV: PUBLICATION_REVISION_DIVERGED\n' effects_unchanged= True
```
Собственный будущий тег при неизменном реестре по контракту меняет результат на DIVERGED; чужой тег — нет. Атака не доказывает неизменность закреплённого транспортного снимка при изменении refs origin.

Наблюдавшиеся команды: `check_sdacha.sh . contracts/124-push-produkta.md --run` rc 0 / 57.18с; `check_precision_gate.sh . contracts/124-push-produkta.md` rc 0 / 13.40с; `check_provodka.sh --grammar . contracts/124-push-produkta.md` rc 0 / 0.05с; `check_spec_ready.sh . contracts/124-push-produkta.md` rc 0 / 1.90с. W --catalog rc 0 / 0.07с, W --repo . rc 1 / 53.15с, W --model rc 0 / 81.77с, W --stabs rc 0 / 128.29с; `legacy.py --repo .` rc 0 / 128.85с; `red_124.sh --model` rc 0 / 110.05с. TMPDIR — tmp/j внутри копии. `check_consumers` отдельно не запускался; выполнен в сдаточном листе. Дополнительные самостоятельные атаки на все остальные перечисленные в задании механизмы и полноценная проверка внешних refs снимка не выполнены: остановка после воспроизводимого блока.
