accept
OBJECT=77688865fe0293fbe02d4d87d1b550f0478a9842
СУД: repo=dev-harness; предмет=262; фаза=контракт v2; роль=critic; вызов=2; сессия=Crit262v2b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=77688865fe0293fbe02d4d87d1b550f0478a9842; предыдущий=Crit262v2 FAIL 2d96ca09a (К-08, К-09, К-03; повтор исправления, 246); исключение=нет.

## Область и решение

Scoped-повтор исправления трёх доказанных классов вызова 1, не новый полный поиск. К-08, К-09 и К-03 закрыты; блоков не найдено. Предмет суда — HEAD указанного OBJECT. Мутации из вызова 1 теперь являются кодовыми стабами, привязанными к различающим клеткам в `fixtures/workshop_project/restart_project_262/handoff_v2.py:24`; проза контракта не содержит требования пары стаб↔ветвь (Н-39).

## Атаки

`nice -n 10 bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh --stabs` rc0; `CELLS 89 FAILURES 0`, `STABS 40 ZHIVYH 0`. Ниже точные начальные поля строк вывода; JSON после них сокращён:

```
STAB no-pathspec-author NAMED_RED True CONTROL True HONEST_NEIGHBOR True {"cell": "profile-tip-author", "ok": false, "errors": ["RESULT", "MARKER", "TRACE_ON_DENIAL"], "rc": 0
STAB no-pathspec-date NAMED_RED True CONTROL True HONEST_NEIGHBOR True {"cell": "profile-tip-date", "ok": false, "errors": ["RESULT", "MARKER", "TRACE_ON_DENIAL"], "rc": 0
STAB no-pathspec-both NAMED_RED True CONTROL True HONEST_NEIGHBOR True {"cell": "profile-tip-foreign", "ok": false, "errors": ["RESULT", "MARKER", "DELEGATION_ROOT"], "rc": 1
STAB strip-glob NAMED_RED True CONTROL True HONEST_NEIGHBOR True {"cell": "profile-path-characters", "ok": false, "errors": ["RESULT", "MARKER", "DELEGATION_ROOT"], "rc": 2
STAB strip-raw-root NAMED_RED True CONTROL True HONEST_NEIGHBOR True {"cell": "profile-alias", "ok": false, "errors": ["RESULT", "MARKER", "DELEGATION_ROOT"], "rc": 2
STAB resolver-cwd NAMED_RED True CONTROL True HONEST_NEIGHBOR True {"cell": "profile-foreign-cwd", "ok": false, "errors": ["RESULT", "MARKER", "DELEGATION_ROOT", "SOURCE_RESOLVER"], "rc": 2
STAB gate-cwd NAMED_RED True CONTROL True HONEST_NEIGHBOR True {"cell": "profile-foreign-cwd", "ok": false, "errors": ["RESULT", "MARKER", "DELEGATION_ROOT", "SOURCE_RESOLVER"], "rc": 2
STAB raw-resolve NAMED_RED True CONTROL True HONEST_NEIGHBOR True {"cell": "profile-remote-ref", "ok": false, "errors": ["RESULT", "MARKER", "TRACE_ON_DENIAL"], "rc": 0
STAB explicit-profile NAMED_RED True CONTROL True HONEST_NEIGHBOR True {"cell": "station-explicit-profile", "ok": false, "errors": ["RESULT", "MARKER", "DELEGATION_ROOT", "SOURCE_RESOLVER"], "rc": 2
```

Дополнительный `nice -n 10 python3 -B tmp/j/neighbors262.py`, rc0; сырой вывод:

```
no-pathspec-author profile-tip-foreign honest True honest_rc 0 mutant False mutant_rc 1 errors ['RESULT', 'MARKER', 'DELEGATION_ROOT'] stderr 'ОТКАЗ: HANDOFF.md изменён не этой сессией\n'
strip-raw-root profile-trailing-slash honest True honest_rc 0 mutant False mutant_rc 2 errors ['RESULT', 'MARKER', 'DELEGATION_ROOT'] stderr 'NOT_IMPLEMENTED: handoff: нет refs/heads/main:/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t6bb57a2da/m/tmp/262-09kbvj5e/project/.harness/HANDOFF.md\n'
raw-resolve profile-sha-ref honest True honest_rc 2 mutant False mutant_rc 0 errors ['RESULT', 'MARKER', 'TRACE_ON_DENIAL'] stderr ''
raw-resolve profile-head-ref honest True honest_rc 2 mutant False mutant_rc 0 errors ['RESULT', 'MARKER', 'TRACE_ON_DENIAL'] stderr ''
explicit-profile station-explicit-profile-alias honest True honest_rc 0 mutant False mutant_rc 2 errors ['RESULT', 'MARKER', 'DELEGATION_ROOT', 'SOURCE_RESOLVER'] stderr 'NOT_IMPLEMENTED: ORCH_STATE_BRANCH: не объявлена ветка состояния\n'
```

Физическая канонизация, `nice -n 10 python3 -B tmp/j/canon262.py`, rc0:

```
station-dotdot ok= True rc= 0 errors= [] stdout= 'ПЕРЕЗАПУСК: маркер поставлен\n' stderr= ''
station-trailing ok= True rc= 0 errors= [] stdout= 'ПЕРЕЗАПУСК: маркер поставлен\n' stderr= ''
station-project-alias ok= True rc= 0 errors= [] stdout= 'ПЕРЕЗАПУСК: маркер поставлен\n' stderr= ''
project-via-install-dotdot ok= True rc= 0 errors= [] stdout= 'ПЕРЕЗАПУСК: маркер поставлен\n' stderr= ''
```

Алиас внутри проекта указывает на установку; путь через `installation/../project` указывает на другой корень и проходит профильную ногу с ожидаемым resolver. Bind mount не проверялся. И4 в `contracts/262-dver-perezapuska-proektov.md:39` не дословно прежний: уточнены физическая канонизация и профиль/ветка; прежнее обязательство эквивалентности явно сохранено, не сужено.

## Двери и контекст

B = `bash fixtures/workshop_project/restart_project_262/red_restart_project_262.sh`; команды запускались с nice -n 10, TMPDIR внутри копии и закреплённым shellcheck. Нагрузка перед тяжёлыми: 8.67 (стабы), 13.23 (model), 10.86 (repo), 10.11 (compat), 19.09 (сдаточный лист).

- `B --model` rc0 `CELLS 89 FAILURES 0`; `B --stabs` rc0 `STABS 40 ZHIVYH 0`; `B --catalog` rc0 `CELLS 89 STABS 40`; `B --sintaksis` rc0 `SYNTAX`.
- `B --repo .` rc1 `CELLS 89 FAILURES 34`: все 50 клеток v1 и пять станционных v2 зелёные; красные профильные исходы связаны с отсутствием production-маршрута, например profile-main rc2 «нет HANDOFF.md», profile-root отличён отсутствующим SOURCE_RESOLVER. Это ожидаемый красный канон до реализации.
- `B --model --compat` rc0: 072, 080, 088 и verify_antiplacebo имеют `BEFORE_RC 0 AFTER_RC 0 BYTE_EQUAL True`; три станционных мира `station-explicit-profile`, `station-explicit-invalid-profile`, `station-explicit-profile-alias` — `BYTE_EQUAL True CONTROL True CANDIDATE True`.
- `bash scripts/check_sdacha.sh . contracts/262-dver-perezapuska-proektov.md --run` rc0: `СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=3)`.
- `check_context.sh` rc0: `FROZEN_SOURCES 169 INTERSECTIONS 436`; независимый вызов `load_census().census(load_census().frozen_tags())` rc0: `LIVE_FROZEN_SOURCES 169 INTERSECTIONS 436`; алгоритм читает `git show <tag>^{commit}:<path>` на живых максимальных версиях. Исторический census 235 красен по чужому 261/1 согласно заданию, не блок 262.
- `check_ceilings.sh .` rc0; `check_spec_ready.sh` rc0 `OK`; `check_provodka.sh --grammar` rc0; `check_threat_model.sh` rc0 (`ЗАЩИЩАЕТ 4`, `НЕ ЗАЩИЩАЕТ 6`); `check_precision_gate.sh` rc0 `OK`.

## Карта классов

К-01: чисто — сдаточный лист rc0 двери=14 карта=17/17 дельта=3; статические двери rc0.
К-02: чисто — без изменений с вызова 1; источник R-1215.
К-03: чисто — И4/И7/И8/И10 и station-explicit-profile; explicit-profile NAMED_RED True, сосед и контроль True.
К-04: чисто — живой census 169/436 rc0.
К-05: чисто — без изменений с вызова 1, вход: критерий контракта.
К-06: чисто — без изменений с вызова 1, вход: предпосылки раннера.
К-07: чисто — `--model` rc0 CELLS 89 FAILURES 0.
К-08: чисто — три no-pathspec стаба NAMED_RED True.
К-09: чисто — пять профильных форм стаба NAMED_RED True; соседние корни проверены отдельно.
К-10: чисто — без изменений с вызова 1, вход: проверка эффектов в World.execute.
К-11: чисто — без изменений с вызова 1, вход: свидетель resolver.
К-12: чисто — без изменений с вызова 1, вход: настоящий Git и resolver.
К-13: н/п — секретный канал не вводится.
К-14: чисто — девять HONEST_NEIGHBOR True, соседние пути rc0.
К-15: чисто — catalog 89/40, census 169/436.
К-16: чисто — без изменений с вызова 1; форма модели угроз rc0.
К-17: н/п — станционный Bash CLI, не продуктовая модель 188.

ОСТАТОК: 262 v2; К-03/К-09; bind mount и прочие непредъявленные физические алиасы отдельно не исполнялись; ловец reviewer и adversary.

## Среда и трасса

`pre_judge.sh setup --repo "$PWD" --object 77688865fe0293fbe02d4d87d1b550f0478a9842 --subject 262 --role critic` rc0: OBJECT совпадает, JUDGE_SCRATCH — `tmp/j`, JUDGE_BRANCH — `wip/262/critic`. Fetch `origin main wip/262/v3 wip/262/critic` rc128: `fatal: couldn't find remote ref wip/262/v3`; объект и прошлый вердикт доступны локально, HEAD переключён на OBJECT, поэтому исследование состоялось без fetch. Попытка сообщения `agent://Main` отвергнута стражем Н-85, отказ зарегистрирован через report_issue.

Первый `pre_judge.sh verdict` rc1: `ОТКАЗ: KARTA_NE_SHTATNA`, `карта не штатная: ОТКАЗ: verdicts/critic/contracts-262-v2.md: К-01: ссылка вне грамматики`; грамматика карты исправлена, повторный вызов rc0 `VERDICT_BRANCH=wip/262/critic`.

Полный вывод `bash scripts/models_actual.sh --tsv --bind --session Crit262v2b` rc0:

```
critic	openai-codex/gpt-6.1-terra	allowed	Crit262v2b	77688865fe0293fbe02d4d87d1b550f0478a9842
critic	openai-codex/gpt-6.1-terra	allowed	Crit262v2b	77688865fe0293fbe02d4d87d1b550f0478a9842
```
