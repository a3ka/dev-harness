accept
OBJECT=b62906f78d367579caf0cdeed3627d55a1931047

СУД: repo=dev-harness; предмет=198; фаза=контракт v2 после ремонта Architect198e; роль=critic; вызов=3/2 (дополнительный узкий по санкции R-0850 п.2); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit198e; модель-факт=openai-codex/gpt-6.1-terra; SHA=b62906f78d367579caf0cdeed3627d55a1931047; предыдущий=Crit198d FAIL ab8b23e5d; исключение=R-0850 п.2. Запись санкции: origin/wip/011/s1/orchestrator:HANDOFF.md, СУД 04:20Z. Фактическую дописку в HANDOFF и независимость материализует оркестратор.

## Решение

Узкий повтор по закрытию К-09, К-03 и последствиям дельты 83bdab378..b62906f78. К-09 закрыт: воспроизведённый односемейный вход сам даёт именованный N/A и rc 0; многосемейная ветвь различает удаление выбора чужой модели. Эквивалентный literal тоже зелёный. К-03 закрыт: запрещённая прозаическая привязка удалена, исполняемые привязки остались в STAB_BIND. Собственный лист и адресные атаки ниже. Не проводился новый полный суд неизменённых поверхностей.

## Карта классов

К-01: чисто — сдаточный лист в чистом окружении rc 0.
К-02: чисто — вход: в изменившем контракт коммите b62906f78 повторена строка R-0841.
К-03: чисто — `git grep -n -E 'пойман клеткой|decoy_[a-z_]+.*клетк' b62906f78 -- contracts/198-modeli-tolko-v-reestre.md` rc 1, совпадений нет; STAB_BIND probe.py:1732 и `--stabs` rc 0.
К-04: чисто — вход: без изменений с вызова 2, предыдущая карта Crit198d; новый полный поиск не проводился.
К-05: чисто — команды в contracts/198-modeli-tolko-v-reestre.md:545–557; лист rc 0.
К-06: чисто — вход: без изменений с вызова 2, предыдущая карта Crit198d; новый полный поиск не проводился.
К-07: чисто — лист выполнил шесть настоящих дверей rc 0; отдельные прогоны входов ниже.
К-08: чисто — удаление выбора чужого семейства даёт красную клетку; честный многосемейный сосед зелён; `--stabs` 21/21.
К-09: чисто — прежний односемейный вход rc 0, N/A=8; мутация молчаливого успеха красна.
К-10: чисто — дочерняя клетка проверяет rc, stdout, stderr и счётчики; собственные наблюдения ниже.
К-11: чисто — вход: без изменений с вызова 2, предыдущая карта Crit198d; новый полный поиск не проводился.
К-12: чисто — вход: без изменений с вызова 2, предыдущая карта Crit198d; новый полный поиск не проводился.
К-13: чисто — вход: без изменений с вызова 2, предыдущая карта Crit198d; новый полный поиск не проводился.
К-14: чисто — честные alias и literal зелены; подмена literal алиасом даёт красное.
К-15: чисто — независимый AST/FS-счёт 32/21/12/22/5 совпадает с contracts/198-modeli-tolko-v-reestre.md:558–564, спецификация в листе rc 0.
К-16: чисто — вход: без изменений с вызова 2, предыдущая карта Crit198d; новый полный поиск не проводился.
К-17: чисто — вход: без изменений с вызова 2, предыдущая карта Crit198d; новый полный поиск не проводился.

## Проверки

- `git fetch origin main wip/198/critic wip/198/architect`, `git switch -C wip/198/critic b62906f78d367579caf0cdeed3627d55a1931047` и `git rev-parse origin/wip/198/critic origin/wip/198/architect` — rc 0, обе ссылки на OBJECT. `bash scripts/pre_judge.sh setup --repo "$PWD" --object b62906f78d367579caf0cdeed3627d55a1931047 --subject 198 --role critic` — rc 0.
- В `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700` команда `bash scripts/check_sdacha.sh "$PWD" contracts/198-modeli-tolko-v-reestre.md --run` — rc 0: `СДАЧА: лист зелёный (двери=6 карта=17/17 дельта=3)`. Лист исполняет model, stabs, repo, matrix, spec-ready 036 и grammar; отдельный stdout этих дверей листом не показывается.
- В том же окружении `bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --stabs` — rc 0, `STABS=21 CAUGHT=21`; в том числе пойманы `decoy_foreign_na_red.py`, `decoy_foreign_na_silent.py`, `decoy_foreign_literal_alias.py`, `decoy_door_verdict_foreign_ok.sh`.
- `git log -1 --format=%B b62906f78` — rc 0: есть дословная строка `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: contracts/198-modeli-tolko-v-reestre.md R-0841 «да V-0402: а — станции первым после паузы, РАЗРЕШИЛ-ВЛАДЕЛЕЦ на 186 v+1 и правку барьера 198»: правка барьера 198 — синтетическая чужая модель в c_door_verdict_foreign_fb`.
- Python AST и файловый glob по probe.py и семье 198 — rc 0: `CELLS 32 STAB_BIND 21 REPO_CELLS 12 DECOY 22 CENSUS 5`; раньше было 30 клеток и 18 привязок.

## Собственные атаки

В одноразовом локальном клоне `tmp/replica` на OBJECT, без изменения production. Использована команда `env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 python3 "$PWD/tmp/attack198.py"` — rc 0; скрипт восстанавливает конфиг и probe после каждого набора. Он запускал дочерние команды, чьи rc и предметные результаты указаны отдельно:

1. Выбрал первое семейство fable, оставил его единственным в models, всем tiers model/fallback присвоил `@fable`; `bash <clone>/fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --model` rc 0. Ключевой сырой вывод:
```
CELL door_foreign_from_registry N/A-РЕЕСТР: в реестре нет модели другого семейства — семейства назначенных роли (fable) исчерпывают models
CELL door_foreign_literal_parity N/A-РЕЕСТР: в реестре одно семейство — чужой модели для сравнения нет
CELL door_foreign_single_family_na OK
CELL door_foreign_single_family_na OK
CELLS=32 FAILURES=0
NA-РЕЕСТР=8
```
2. Исходный многосемейный реестр, только model тира critic заменён с alias на `models[alias]`; тот же `--model` rc 0: `CELLS=32 FAILURES=0`, `NA-РЕЕСТР=0`. Без мутации отдельная настоящая `door_foreign_from_registry` rc 0:
```
CELL door_foreign_from_registry OK
CELL door_foreign_from_registry OK
CELL door_foreign_from_registry OK
CELL door_foreign_from_registry OK
RESULT True FAILURES 0
```
3. Каждая следующая операция менялась в probe.py одноразового клона; отдельно через `python3 -c`/`runpy.run_path`, `build_ctx` и именованную клетку вызывалась настоящая батарея, rc 1 при False или FAILED. Сырой вывод:

Замена `return na_reestr('door_foreign_from_registry', why)` на `return True`, клетка `door_foreign_single_family_na`, rc 1:
```
CELL door_foreign_single_family_na КРАСНА: односемейный реестр обязан дать именованный N/A и счётчик 1, не FAIL/молчание: rc=0 stdout='CELL_RESULT=True FAILURES=0 NA=0\n' stderr=''
CELL door_foreign_single_family_na КРАСНА: односемейный реестр обязан дать именованный N/A и счётчик 1, не FAIL/молчание: rc=0 stdout='CELL_RESULT=True FAILURES=0 NA=0\n' stderr=''
RESULT False FAILURES 2
```
Удаление выбора чужого семейства (`if fam not in own_fams and mid not in own:` → `if False:`), клетка `door_foreign_from_registry`, rc 1:
```
CELL door_foreign_from_registry КРАСНА: чужая модель не выведена из реестра (в реестре нет модели другого семейства — семейства назначенных роли (gpt-terra) исчерпывают models) — вывод вернулся к primary судей либо литералу
RESULT False FAILURES 1
```
Принудительное превращение literal в alias (`ref = '@' + ... .lstrip('@')` вместо чтения ref), клетка `door_foreign_literal_parity`, rc 1. Сырой предметный результат:
```
CELL door_foreign_literal_parity КРАСНА: эквивалентные alias/literal обязаны быть зелены без N/A: alias=(0, 'CELL door_foreign_from_registry OK\nCELL door_foreign_from_registry OK\nCELL door_foreign_from_registry OK\nCELL door_foreign_from_registry OK\nCELL_RESULT=True FAILURES=0 NA=0\n', '') literal=(1, '', 'Traceback (most recent call last):\n  File "<string>", line 8, in <module>\n  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/ta2f4141f5/m/tmp/replica/fixtures/workshop_project/modeli_tolko_v_reestre_198/probe.py", line 722, in c_door_foreign_from_registry\n    m, why = foreign_of(reg2, \'critic\')\n             ^^^^^^^^^^^^^^^^^^^^^^^^^^\n  File "/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/ta2f4141f5/m/tmp/replica/fixtures/workshop_project/modeli_tolko_v_reestre_198/probe.py", line 307, in foreign_of\n    assert o[0] == 0, o\n           ^^^^^^^^^\nAssertionError: (1, \'ALIAS_UNRESOLVED\')\n')
RESULT False FAILURES 1
```

## Граница и freeze

Полный повтор старых неизменённых классов, отдельное считывание stdout матрицы и живую CI-проводку не выполнял; не утверждаю их по скрытым внутренним выводам листа. Для freeze нужны доставка этого коммита, материализация оркестратором фактической сессии и независимости и обычные машинные условия freeze; строка РАЗРЕШИЛ R-0841 в изменившем контракт коммите уже есть. После freeze проводка и замер CI-шага — зона оркестратора.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit198e` — rc 0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit198e	b62906f78d367579caf0cdeed3627d55a1931047
critic	openai-codex/gpt-6.1-terra	allowed	Crit198e	b62906f78d367579caf0cdeed3627d55a1931047
```
