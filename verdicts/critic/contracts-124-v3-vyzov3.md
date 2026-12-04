accept
OBJECT=1bb01a5a8b82b23da75a393851bf1704eae50d02

СУД: repo=dev-harness; предмет=124; фаза=контракт v+1 (v3: единственный открытый PR реализации на ключ K; ремонт К-07 по решению арбитража verdicts/arbitration/contracts-124-b1.md — коммит architect 1bb01a5a8 поверх 85fb4e66c: identity-зависимости после канонического preflight, недоступность schema/jsonschema субъекта → И7, 8 сочетаний, 3 мутации, соседи); роль=critic; вызов=3 по v3 (ЕДИНСТВЕННЫЙ дополнительный узкий сверх criticCalls=2 по слову владельца 2026-12-04 R-0523: «124: разрешаю один дополнительный узкий вызов critic3 по v3 на новом OBJECT после ремонта Architect124s (исполнение решения арбитража, без нового полного суда); при FAIL — стоп и доклад»; прежние: Crit124v3 FAIL на 95e7cbc23, Crit124v3b FAIL на 85fb4e66c; арбитраж Arb124a 3d44c2cf0); модель-план=openai-codex/gpt-6.1-terra (назначение реестра critic); сессия=Crit124v3c; SHA=1bb01a5a8b82b23da75a393851bf1704eae50d02; предыдущий=verdicts/critic/contracts-124-v3-vyzov2.md (FAIL, Crit124v3b, OBJECT 85fb4e66c); исключение=нет.

Повтор после БЛОК-СРЕДЫ Crit124v3c, техническая сессия Crit124v3d; сохранённый прежний файл — contracts-124-v3-vyzov3-blok-sredy.md. По заданию фактическую модель и привязку трейса устанавливает оркестратор до материализации; доступный git log называет автора OBJECT architect, этого не выдаю за проверку трассы. config/agent_models.json назначает critic apex-sol → gpt-6.1-terra, autoFallback=false.

## Находки

Блокирующих нарушений в разрешённой узкой области не установлено. К-07 закрыт на измеренных входах и по структурной границе: `reference.py` исполняет реальный preflight, проверяет его rc и лишь затем вызывает `load_identity_validator`; импорт build не загружает validator или schema. Обработка ImportError/OSError/ValueError после границы даёт И7. Контракт и production дельтой не менялись. Восемь сочетаний отсутствующей schema/jsonschema с г1/г2/г6/после проходят; отдельные клетки нечитаемой и битой schema и внутреннего ImportError также проходят. Заявленные мутации и здоровые соседи реально исполнены ниже. Это не суд реализации и не доказательство установки.

## Карта классов

К-01: чисто — check_sdacha --run rc 0; grammar, precision и spec_ready rc 0.
К-02: н/п — полная сверка источников не входит в узкую санкцию; текст контракта не менялся.
К-03: н/п — полная сверка frozen-обязательств не проводилась; legacy и историческая модель 70/70.
К-04: чисто — git diff --name-only 85fb4e66c 1bb01a5a8 rc 0, только семья fixtures в зоне architect.
К-05: чисто — contracts/124-push-produkta.md:98-107, неизменённые команды и rc.
К-06: н/п — полный класс сред не досужен; --environment-checks rc 0 и атакованная инъекция различены ниже.
К-07: чисто — предыдущие входы rc 1 с прежней причиной; --model rc 0, 63/0; структурная граница и соседи проверены.
К-08: н/п — полный класс не досужен; --stabs rc 0, 24/24 включая три адресные мутации ремонта.
К-09: н/п — полная конформная грамматика вне санкции; восемь пар ремонта и дополнительные соседи --model rc 0.
К-10: чисто — probe.exercise сравнивает stdout/stderr и эффекты; собственная мутация stderr отвергнута.
К-11: чисто — probe.exercise снимает before и refs_before до запуска субъекта; код и diff 85fb4e66c..1bb01a5a8.
К-12: чисто — reference.load_identity_validator использует настоящий Draft202012Validator после preflight.
К-13: н/п — полнота белого списка секретов вне узкой дельты; legacy rc 0 не объявляет её доказанной.
К-14: н/п — все прежние предикаты двусторонне не проверены; честные соседи новых мутаций --stabs rc 0.
К-15: чисто — каталог 63/24/24, --repo 63/36, --model 63/0, --stabs 24/0, legacy и историческая модель 70/70; сохранены все 31 прежние красные.
К-16: чисто — contracts/124-push-produkta.md:4 и модель угроз неизменны; основание обычного риска не изменено ремонтом fixture.
К-17: н/п — продуктовая sourceCanon/архитектурная модель не объявлена, полная сверка не проводилась.

## Свидетельство атак

Связь поиска с дельтой — исполнение решения Arb124a по приоритету preflight и отграничению отказов identity-зависимостей; нового полного поиска нет. `git diff --stat` и `--name-only` rc 0: 11 файлов внутри fixtures/workshop_project/push_produkta_124, контракт/production/роли/CI не менялись. Изменения probe включают механику классификации, поэтому неизменность старых свойств не выводится только из количества строк.

Три прямых запуска: исходный reference.py, копия reference.py без соседней schema и исходный через python3 -S -B, каждый с `scripts/push_product.sh --repo . --branch main --sha 0000000000000000000000000000000000000000 --title test`. Сырой предметный вывод каждого: `push_product ОТКАЗ: ветка защищена: main`, rc 1, traceback нет. Копия — tmp/j/no-schema/reference.py. Восемь сочетаний и соседние после г6 исполняет `--model`: все CELL OK; после г6 оракул требует именно rc 2, пустой stdout, точный stderr И7 и отсутствие изменений refs/PR/push/create.

`--stabs` rc 0, сырой существенный вывод:
```
LINK module-schema-load schema-missing-g2 POIMAN ('DEPENDENCY_BOUNDARY', FileNotFoundError, expected 1, 'ветка защищена: main')
LINK module-validator-import jsonschema-missing-g2 POIMAN ('DEPENDENCY_BOUNDARY', "ModuleNotFoundError: No module named 'jsonschema'", expected 1, 'ветка защищена: main')
LINK dependency-traceback schema-missing-after POIMAN ('DEPENDENCY_BOUNDARY', FileNotFoundError, expected 2, 'PUBLICATION_IDENTITY_UNAVAILABLE')
STABY=24 ZHIVYH=0 SEK=167.27
```
В этих трёх строках пути исключений сокращены; полный факт: для каждого мутанта все шесть соседей transport-g1/g2/g6, first, priority-identity-after-g6, canonical-json-equivalent выведены `OK neighbour=True`. Дополнительные свидетели schema-unreadable, schema-invalid-json и jsonschema-import-error также POIMAN. Это single-defect перестановка существующей загрузки или удаление существующего перевода исключения, заданные в build.py, а не требования ссылок в прозе контракта.

Собственная атака `python3 -B tmp/j/critic_attacks.py` rc 0: в одноразовой копии модели/мира подмена существующего `schema.unlink()` на `schema.touch()` проверяет неуспешную калибровку; отдельно субъект печатает неверный stderr при том же rc, а мутация проверки убирает сверку stderr. Сырой вывод:
```
BROKEN_INJECTION rc=2 DEPENDENCY_INJECTION_UNCONFIRMED: schema-missing
FULL_ORACLE rejected AssertionError(('REASON', '', 'push_product NEEDS_ENV: WRONG\n'))
RC_ONLY_ORACLE accepted wrong stderr; demonstration
```
Первая строка напечатана обвязкой после перехвата Unavailable, а не отдельным завершением процесса rc 2; mapping Unavailable → rc 2 предусмотрен probe.py и дополнительно измерен `--environment-checks` rc 0: `IMPORT_SAFE=0 ORACLE_UNAVAILABLE=2 GENERAL_CRASH=2 BROKEN_INJECTION=2`. Вторая пара показывает необходимость полной проверки stderr; честный оракул неправильный ответ отвергает.

Замеры последовательно, TMPDIR внутри своей копии. Время — разница секунд журнала либо внутренний SEK:
- `probe.py --catalog`: rc 0, <1 с, KLETKI=63 STABY=24 SVYAZI=24.
- `probe.py --repo .`: rc 1, 60 с, KLETKI=63 KRASNYE=36. Сверка собственным compare.py с production stdout V3-priority-after.json: `BASE 31 NOW 36 LOST [] ADDED ['jsonschema-import-error-after', 'jsonschema-missing-after', 'schema-invalid-json-after', 'schema-missing-after', 'schema-unreadable-after']`.
- `probe.py --model`: rc 0, 92 с, KLETKI=63 KRASNYE=0 SEK=91.64.
- `probe.py --stabs`: rc 0, 168 с, STABY=24 ZHIVYH=0 SEK=167.27.
- `legacy.py --repo .`: rc 0, 134 с, red_124: клеток 70, зелёных 70, красных 0.
- `bash fixtures/workshop_project/push_produkta_124/red_124.sh --model`: rc 0, 114 с, клеток 70, зелёных 70, красных 0. Первоначальный ошибочный путь без каталога push_produkta_124 дал rc 127 и не считается прогоном.
- `check_sdacha.sh . contracts/124-push-produkta.md --run` с VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck: rc 0, 59 с, `СДАЧА: лист зелёный (двери=6 карта=17/17 дельта=1)`; ровно один раз.
- `check_provodka.sh --grammar . contracts/124-push-produkta.md`, `check_precision_gate.sh . contracts/124-push-produkta.md`, `check_spec_ready.sh . contracts/124-push-produkta.md`: последовательная цепочка rc 0, суммарно 15.43 с.

Не проверены полные классы н/п, фактическая независимость по трейсам, production-реализация, freeze, живая публикация и установка; accept относится только к заявленному OBJECT и санкционированному узкому суду. Состояние дерева и выход батарей не заменяют эти доказательства.
