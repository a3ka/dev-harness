accept
OBJECT=259069ecd4d881286eaa386833443f299b01f830

СУД: repo=dev-harness; предмет=248; фаза=контракт; роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit248a; модель-факт=openai-codex/gpt-6.1-terra; SHA=259069ecd4d881286eaa386833443f299b01f830; предыдущий=нет; исключение=нет. История Main фиксирует запись до вызова, но её полный текст и последующую дописку в state из этой копии прочитать не удалось; сверка учёта оркестратором обязательна до материализации.

СОВЕТ contracts/248-done-perenos-obekta-sudej.md:25 — вопреки заданию на суд, требовавшему отсутствия ссылок на 247, историческая справка прямо называет 247, а fixtures/workshop_project/done_perenos_248/build.py:3 ссылается на ветку wip/247/architect. `git grep -n 247 HEAD -- contracts/248-done-perenos-obekta-sudej.md fixtures/workshop_project/done_perenos_248` rc 0; цифровые совпадения в хешах не являются ссылками. Историческая справка вне судимых разделов предмета, приёмки и раздачи; исполняемая зависимость от ветки не установлена.

СОВЕТ contracts/248-done-perenos-obekta-sudej.md:66 — задание суда ожидало census 335, но `python3 -B fixtures/workshop_project/done_perenos_248/context.py` rc 0 вывел `FROZEN 223 SOURCES 135 INTERSECTIONS 331 MISSING 0 EXTRA 0`; лист сдачи также заявляет 331. Ловец — architect/orchestrator: уточнить источник числа 335. Контракт собственного числа не заявляет.

Проверено: `pre_judge.sh setup` rc 0; `git rev-parse HEAD origin/wip/248/architect origin/wip/248/critic` rc 0, все три OBJECT; `bash scripts/check_precision_gate.sh . contracts/248-done-perenos-obekta-sudej.md` rc 0 (`OK`). `env -i PATH=… HOME=<cwd>/tmp/h TMPDIR=<cwd>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 bash scripts/check_sdacha.sh . contracts/248-done-perenos-obekta-sudej.md --run` rc 0: `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)`. Лист последовательно исполняет model, stabs, production, catalog, syntax и census; индивидуальные результаты его дочерних команд сдатчик не выводит. Сверены diff stable/17 rc 0 и migration.json, буквальная цитата R-0849, frozen 201/1 и 224/1, источники census и зоны; собственный census rc 0 показал владельцев done в 201/2 и 224/2 implementer. Заморозка нового текста требует accept на HEAD и прочие двери; строка владельца для изменения frozen-текста не требуется при отсутствии правки frozen-текста. Непроверено: live done Complior-back и production после реализации; подлинность слова владельца — cognitive-only. Числа 43/17/20 и пять красных production исходят из авторского evidence и успешного сдаточного листа, не из отдельно выведенных дочерних логов этого вызова.

Независимые атаки на модель (одноразовые миры Git внутри TMPDIR; перенос в installation с собственным origin): `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B "$PWD/tmp/critic248_attacks.py"` rc 0. Замены соответственно: равенство from на сравнение первых восьми символов; чтение данных опубликованного ref на чтение рабочего файла; сравнение to на True. Вывод (байтовые диагностические строки сокращены):
```
prefix-from-independent prefix-from RED RC,TRANSFER_DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0
prefix-from-independent same-object GREEN  RAW_RC 0
ATTACK prefix-from-independent NAMED_RED True HONEST_NEIGHBOR True
worktree-independent installation-worktree RED RC,TRANSFER_DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0
worktree-independent same-object GREEN  RAW_RC 0
ATTACK worktree-independent NAMED_RED True HONEST_NEIGHBOR True
to-ignored-independent wrong-to RED RC,TRANSFER_DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0
to-ignored-independent same-object GREEN  RAW_RC 0
ATTACK to-ignored-independent NAMED_RED True HONEST_NEIGHBOR True
```
Атака future refs: `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B "$PWD/tmp/critic248_refs.py"` rc 0. Один и тот же мир hit, между вызовами удалён только созданный done-тег и к установке/origin добавлены annotated frozen/contracts/248/99 и frozen/contracts/998/99. Вывод: `IDENTICAL True EXPECTED_HEAD 5178a2754039cb69df51727747a6c5758fcc037a`; оба вызова rc 0, stdout пустой, одинаковые stderr, annotated tag и peeled HEAD. Честный сосед same-object зелён в трёх атакующих пробах. Скрипты — временные средства суда, не часть контракта.

Модельный след: `bash scripts/models_actual.sh --tsv --bind --session Crit248a` rc 0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit248a	259069ecd4d881286eaa386833443f299b01f830
critic	openai-codex/gpt-6.1-terra	allowed	Crit248a	259069ecd4d881286eaa386833443f299b01f830
```

## Карта классов
К-01: чисто — сдаточный лист rc 0; precision rc 0.
К-02: чисто — вход слово R-0849, diff stable/17, migration.json; историческая ссылка отмечена советом.
К-03: чисто — вход frozen 201/1 и 224/1, слово R-0849, diff stable/17.
К-04: чисто — context.py rc 0 и владельцы 201/2, 224/2.
К-05: чисто — вход приёмочный критерий контракта и сдаточный лист rc 0.
К-06: чисто — вход probe.py обрабатывает исключения как rc 2.
К-07: чисто — вход модель в полном сдаточном листе rc 0 и собственные Git-миры.
К-08: чисто — три собственные мутации пойманы с честными соседями; сдаточный лист rc 0.
К-09: чисто — вход CASES и грамматика schema.json.
К-10: чисто — вход probe.py suite сравнивает rc, обе трубы, тег и HEAD.
К-11: чисто — вход probe.py make_world снимает ожидания до вызова.
К-12: чисто — вход schema.json и validate_std в build.py.
К-13: н/п — секретные входы не входят в предмет.
К-14: чисто — вход положительные JSON-эквиваленты в CASES и model в листе rc 0.
К-15: чисто — context.py rc 0; расхождение числа задания отмечено советом.
К-16: чисто — вход раздел модели угроз, класс риска и замороженный 201.
К-17: н/п — станционная дверь, продуктовая модель 188 не объявлена.
