accept
OBJECT=39b9455089d4cedbfe48fa19ee6bf556589799c5
СУД: repo=dev-harness; предмет=260; фаза=контракт v2; роль=critic; вызов=1; сессия=Crit260v2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=39b9455089d4cedbfe48fa19ee6bf556589799c5; предыдущий=нет

## Вывод

Вызов 1 новой фазы, область — разрешённые Д1/Д2 и их последствия, не повторный полный поиск по frozen v1. Блокирующих нарушений этой дельты не установлено. `git diff frozen/contracts/260/1 OBJECT` показывает: в контракте изменены путь схемы, объединение зоны, два пересечения и вводная строка; в коде фикстур — только доставка и загрузка по новому пути; лист сдачи дополнен. Названные инварианты не изменены. В теле коммита одна строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ совпадает с `/tmp/dev-harness-verify/orch/razreshil-260-v2.txt`. Против origin/main изменены только контракт, SDACHA.md, build.py, l2_model.py.

`contracts/260-dver-arhitektury-l2-vneshnij-objekt.md:36,96`: оба пути в зоне implementer, старый путь предназначен для удаления, схема должна быть побайтовой копией и не дублироваться. `build.py:58` и `l2_model.py:13` согласованы на config/. Ссылки на старый production-путь — указание удаления, зона и история листа. Путь попадает в широкие зоны config/ замороженных 002 и 003; пересечения 260:109–110 подтверждены `context.py`. area-scan `scripts/verify_antiplacebo.sh:181-219` обходит scripts/, в том числе при --scope, не config/.

`contracts/260-dver-arhitektury-l2-vneshnij-objekt.md:70` сохраняет `B --repo .` → rc0 FAILURES 0 после implementer; `fixtures/workshop_project/architecture_door_260/SDACHA.md:41` назначает отдельный прогон orchestrator после ленда и независимому reviewer. Лист не выдаёт зелёную модель за production: `check_sdacha.sh:230-270,311-342` исполняет ровно перечисленные двери и команды карты, не сверяет их с полным набором приёмки. Девять дверей: Model, Stabs, Catalog, Syntax, Context, Regression252, Spec, Provodka-grammar, Threat; карта 17/17 — 16 свидетельств-входов и одно н/п, а не 17 выполненных production-проверок.

ОСТАТОК: после ленда обязательно независимо предъявить production `B --repo .`, живые START/RELEASE и правила CI; К-07; ловцы orchestrator, adversary и reviewer. Локальный HANDOFF на OBJECT старый: записи Crit260v2 в нём нет; актуальный state и дописку счёта/независимости до материализации должен сверить orchestrator. Попытка сообщения `agent://Main` отклонена стражем Н-85, иной адрес не использован.

## Карта классов

К-01: чисто — `check_sdacha --run` rc0, 9 дверей, карта 17/17.
К-02: чисто — вход: слово владельца в коммите и файл разрешения совпадают.
К-03: чисто — вход: diff frozen v1, прежние инварианты не изменены.
К-04: чисто — `check_spec_ready.sh` rc0; `context.py` rc0, 378 пересечений, MISSING 0 EXTRA 0.
К-05: чисто — вход: rc-команды критерия, отдельный прогон production после реализации.
К-06: чисто — вход: traceback старого пути не засчитан предметной краснотой; указанный листом исторический замер не выдаётся за прогон здесь.
К-07: чисто — `--model` rc0; реальный post-implementation остаётся отдельной приёмкой.
К-08: чисто — `--stabs` rc0; собственное удаление валидации поймано клеткой при зелёном соседе.
К-09: чисто — вход: схема и каталог не изменены против frozen v1.
К-10: чисто — вход: probe.py:186-205 проверяет rc, причину, точный merge argv и родителей Git.
К-11: чисто — вход: pinned.py читает BASE по SHA; ожидания CELLS до вызова субъекта; атака refs ниже.
К-12: чисто — вход: `l2_model.py` применяет Draft202012Validator к схеме.
К-13: н/п — дельта не вводит секретные данные; сеть toy заменена адаптерами.
К-14: чисто — `--stabs` rc0, все 15 HONEST_NEIGHBOR True.
К-15: чисто — собственный AST-подсчёт frozen и HEAD: 43/15 и 43/15; каталог 43/15.
К-16: чисто — вход: рисковая авторизация, модель угроз и остатки присутствуют; `check_threat_model` rc0.
К-17: н/п — станционная дверь, продуктовая модель не меняется.

## Проверено

B = `bash fixtures/workshop_project/architecture_door_260/red_architecture_260.sh`; TMPDIR каждого тяжёлого прогона — отдельный mktemp вне /home/harness, PYTHONDONTWRITEBYTECODE=1, pinned shellcheck 0.11.0. Перед прогонами наблюдались load1 6.89 и диск 75%; сами модель/stabs сообщили LOAD 7.6 / 11.87.

- `pre_judge.sh setup --repo "$PWD" --object 39b9455089d4cedbfe48fa19ee6bf556589799c5 --subject 260 --role critic` rc0; ветка wip/260/critic, HEAD совпал с OBJECT.
- `B --model` rc0, 43 OK, FAILURES 0; `B --stabs` rc0, 43 OK, 15 NAMED_RED True и HONEST_NEIGHBOR True, FAILURES 0.
- `B --catalog` rc0 CELLS 43 STABS 15; `B --sintaksis` rc0 SYNTAX 0. Независимый `ast.parse` словарей probe.py, judge_probe.py, build.py через git show frozen и HEAD: 36+7 клеток, 15 стабов на каждом.
- `python3 -B fixtures/workshop_project/architecture_door_260/context.py` rc0: FROZEN 236 SOURCES 148 INTERSECTIONS 378 MISSING 0 EXTRA 0, AST_CELLS 43 AST_STABS 15.
- `bash scripts/check_ceilings.sh .` rc0; `bash scripts/check_spec_ready.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md` rc0 `OK`; `check_provodka.sh --grammar . <контракт>` rc0; `check_threat_model.sh . <контракт>` rc0; `check_precision_gate.sh . <контракт>` rc0 `OK`.
- `bash scripts/check_sdacha.sh . contracts/260-dver-arhitektury-l2-vneshnij-objekt.md --run` rc0 `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)` без поднятия бюджета. В том числе Regression252 запущена листом; её самостоятельный stdout лист подавляет.
- `bash scripts/verify_antiplacebo.sh . --scope check_threat_model` rc0: SCOPED, 1 барьер, 11 фикстур, 11 красных повторных прогонов. Это не полный antiplacebo и не приёмка production.
- `git fetch origin refs/tags/frozen/contracts/260/1:refs/tags/frozen/contracts/260/1` rc1: would clobber existing tag. `git ls-remote origin 'refs/tags/frozen/contracts/260/1*'` rc0: удалённый annotated tag object 60f906f0fefe312e063408159239541b158230c9; его dereference a71adccdb020238569ebcdaa174921decfd703d3 совпадает с локальным dereference. Переопределения тега не делал.

## Собственные атаки

Одноразовые миры в отдельном системном TMPDIR; обе мутации заменяют существующую операцию модельного кода, не вводят специального фильтра. Команда `python3 -B "$PWD/tmp/j/critic260_mutations.py"` rc0: сначала честный l2-owner, затем возврат пути SCHEMA в scripts, затем удаление проверки Draft202012Validator и честный сосед. Сырой вывод (stdout/stderr результата сохранены Python repr):

```text
HONEST l2-owner OK True RC 0 STDOUT 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head 62545815ea265f6259c9161432921a596820d1be\n' STDERR ''
OLD_PATH l2-owner OK False RC 1 STDOUT '' STDERR 'Traceback (most recent call last):\n  File "/tmp/tmp.izqAxo3v0T/architecture-260-jhk6t3p8/harness/scripts/architecture_l2.py", line 105, in <module>\n    sys.exit(main())\n             ^^^^^^\n  File "/tmp/tmp.izqAxo3v0T/architecture-260-jhk6t3p8/harness/scripts/architecture_l2.py", line 41, in main\n    schema = json.loads(SCHEMA.read_text())\n                        ^^^^^^^^^^^^^^^^^^\n  File "/usr/lib/python3.12/pathlib.py", line 1029, in read_text\n    with self.open(mode=\'r\', encoding=encoding, errors=errors) as f:\n         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File "/usr/lib/python3.12/pathlib.py", line 1015, in open\n    return io.open(self, mode, buffering, encoding, errors, newline)\n           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^\nFileNotFoundError: [Errno 2] No such file or directory: \'/tmp/tmp.izqAxo3v0T/architecture-260-jhk6t3p8/harness/scripts/architecture_l2.schema.json\'\n'
NO_VALIDATION l2-invalid-record OK False RC 0 STDOUT 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head 53fe1b98eb0cf68f238ca769d183013944f33e55\n' STDERR ''
NEIGHBOR l2-owner OK True RC 0 STDOUT 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head a41b8e3df9ea513405f6761923f1ae66ebdbf885\n' STDERR ''
```

Первая краснота — именно отсутствие файла, не доказательство корректной авторизации. Вторая показывает, что после исправления пути предметная клетка различает удаление реальной схемной проверки. Генерируемые SHA отличаются между независимыми мирами.

Атака живыми refs: `python3 -B "$PWD/tmp/j/critic260_refs.py"` rc0. Один и тот же мир l2-owner и HEAD; после первого результата восстановлен исходный main, добавлены потомок protected main и теги frozen/contracts/260/99 и frozen/contracts/999/99, повторён тот же argv. Вывод:

```text
BEFORE 0 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head f81410302d40d5ef50aaaee15d22588c0597d826\n' '' PARENTS ['a6d5f48aca3eba8f6483fa4608bbb0abc0a8ecc5', 'f81410302d40d5ef50aaaee15d22588c0597d826']
AFTER 0 'СЛИТО: a3ka/CompliorOS-architecture PR 42 head f81410302d40d5ef50aaaee15d22588c0597d826\n' '' PARENTS ['a6d5f48aca3eba8f6483fa4608bbb0abc0a8ecc5', 'f81410302d40d5ef50aaaee15d22588c0597d826']
SAME True
```

Первый пробный запуск этого эксперимента ошибочно восстановил main на PR head вместо первого родителя, дав SAME False при одно-родительском HEAD; это дефект построения контрольного мира, не свидетельство дефекта субъекта. Выше — исправленный эксперимент. Честный сосед l2-source-ancestor также зелён в `--model`.

## Модельный след и непроверенное

Полный вывод `bash scripts/models_actual.sh --tsv --bind --session Crit260v2` rc0:
```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit260v2	39b9455089d4cedbfe48fa19ee6bf556589799c5
critic	openai-codex/gpt-6.1-terra	allowed	Crit260v2	39b9455089d4cedbfe48fa19ee6bf556589799c5
```

Живые owner-акт/GitHub/ruleset и production после миграции не проверялись; авторская модель не подменяет этот результат. Полный antiplacebo не запускался. Фактический state HANDOFF и авторская трасса находятся вне видимого исторического HEAD: учёт и независимость до материализации за orchestrator.
