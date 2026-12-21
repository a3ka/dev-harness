accept
OBJECT=f1da0091b599e17ed2f6ce7d8b52e71eaf961aee
СУД: repo=dev-harness; предмет=265; фаза=контракт v1; роль=critic; вызов=1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit265a; SHA=f1da0091b599e17ed2f6ce7d8b52e71eaf961aee

Полный проход. Автор Architect265a, судья Crit265a. `bash scripts/models_actual.sh --tsv --bind --session Crit265a` → rc0, полный вывод:
```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit265a	f1da0091b599e17ed2f6ce7d8b52e71eaf961aee
critic	openai-codex/gpt-6.1-terra	allowed	Crit265a	f1da0091b599e17ed2f6ce7d8b52e71eaf961aee
```

Сдаточный лист: `nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=1800 bash scripts/check_sdacha.sh . contracts/265-arh-model-registry-root.md --run` → rc0 `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)`. Setup на ветке wip/265/critic → rc0, OBJECT совпадает. `check_ceilings.sh .` rc0; `check_spec_ready.sh . contracts/265-arh-model-registry-root.md`, `check_provodka.sh --grammar . contracts/265-arh-model-registry-root.md`, `check_threat_model.sh . contracts/265-arh-model-registry-root.md`, `check_precision_gate.sh . contracts/265-arh-model-registry-root.md` вызваны через bash/nice последовательно, каждая rc0. Threat: 3/3 буллета.

`nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --repo .` → rc1: ровно RED project-accept, project-renamed-accept, static-no-judge-root; `CELLS 20 FAILURES 3`. В одноразовом локальном clone удалена только пара `, '--root', a.repo`; та же команда → rc0 `CELLS 20 FAILURES 0`. Назначение по умолчанию в `scripts/check_sud_model.sh:228` — SELF_DIR/.., резолвер вызывается из SELF_DIR; недоверенный реестр продукта не выбирает назначение. Компрометация самой установки вне заявленной границы.

`nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --stabs` → rc0; контроль 20 зелёных, адресные результаты:
```text
RED project-accept {"rc": 1, "stdout": "CRITIC_TRACE_REJECTED\n", "stderr": "", "unchanged": true}
GREEN station-accept {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", "stderr": "", "unchanged": true}
STAB return-judge-root CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED project-wrong-pr {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", "stderr": "", "unchanged": true}
GREEN project-accept {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", "stderr": "", "unchanged": true}
STAB always-accept CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED project-other-object {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", "stderr": "", "unchanged": true}
GREEN project-accept {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", "stderr": "", "unchanged": true}
STAB skip-trace-gate CONTROL True NAMED_RED True HONEST_NEIGHBOR True
RED project-other-model {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", "stderr": "", "unchanged": true}
GREEN project-accept {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", "stderr": "", "unchanged": true}
STAB model-from-trace CONTROL True NAMED_RED True HONEST_NEIGHBOR True
STABS 4 ZHIVYH 0
```

Собственные мутации в одноразовом clone с отдельным .git: после удаления пары root заменить аргументы существующего gate на session/OBJECT из самой TSV. `nice -n 10 python3 -B tmp/critic_mutations.py` → rc0, сырой вывод:
```text
MUTATION session-not-verified COMMAND nice -n 10 bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --repo . --case project-foreign-session RC 1
RED project-foreign-session {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", "stderr": "", "unchanged": true}
CELLS 1 FAILURES 1
MUTATION object-not-verified COMMAND nice -n 10 bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --repo . --case project-other-object RC 1
RED project-other-object {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", "stderr": "", "unchanged": true}
CELLS 1 FAILURES 1
```
На исправленном adapter замена удаления root на `, '--' + 'root', a.repo`: `nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --repo . --case static-preserved-260` → rc1:
```text
RED static-preserved-260
CELLS 1 FAILURES 1
```

Мир frozen refs: `nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 bash fixtures/workshop_project/arh_root_265/check_context.sh --future-refs` → rc0, сырой вывод:
```text
FROZEN_SOURCES 152 INTERSECTIONS 363 PINNED_TAGS 457
SOURCE frozen/contracts/260/2 d1c88553fbde423b66c23dc2ee8e78cc5850da2d contracts/260-dver-arhitektury-l2-vneshnij-objekt.md 0dc2d8dbe3b2fa6e5f147a2ee3c08700c5e5828d354756e0d01ab1e48acb87cf
ЗОНА implementer: scripts/merge_architecture_pr.sh scripts/architecture_l2.py scripts/architecture_l2.schema.json config/architecture_l2.schema.json scripts/architecture_object.py scripts/pre_judge.sh scripts/zamok_predmeta.sh
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
LATER_OWN_VERSION 3905f70e7a770f844c5b47578417440602d1e59c FOREIGN_FROZEN frozen/contracts/777/99
FUTURE_TAG_INVARIANCE True BEFORE_RC 0 AFTER_RC 0
```
Отдельный `check_context.sh` rc0 с теми же census и зоной. `git show frozen/contracts/260/2^{commit}:contracts/260-dver-arhitektury-l2-vneshnij-objekt.md` rc0; И2 сохраняется. Будущие теги созданы в отдельном Git-мире с закреплёнными объектами; основной репозиторий не изменён.

## Карта классов
К-01: чисто — сдаточный лист rc0, grammar и precision rc0.
К-02: чисто — вход задания 265, R-0843 и предмет contracts/265-arh-model-registry-root.md:9-22.
К-03: чисто — `git show frozen/contracts/260/2^{commit}:contracts/260-dver-arhitektury-l2-vneshnij-objekt.md` rc0, И2 и зона implementer.
К-04: чисто — `check_context.sh` rc0, 152 источника и 363 пересечения; зоны контракта.
К-05: чисто — критерий contracts/265-arh-model-registry-root.md:41-51, команды листа rc0.
К-06: чисто — `--stabs` rc0, контроль native-empty rc2 DOOR_INFRA_ERROR, не предметная краснота.
К-07: чисто — --repo в исправленном одноразовом clone rc0, 20/20.
К-08: чисто — --stabs rc0 и собственные мутации session/OBJECT выше.
К-09: чисто — catalog в листе rc0; входы project/station и указанные ветви cases.py.
К-10: чисто — probe.py:55-58, 150-164 и вывод --stabs: полный исход и состояние до/после.
К-11: чисто — cases.py буквальные ожидаемые исходы, probe.py снимок до вызова.
К-12: чисто — scripts/check_sud_model.sh и scripts/roles.ts настоящие в pinned установке, probe.py:102-129.
К-13: н/п — синтетические данные трасс; секреты не предмет, probe.py:61-67.
К-14: чисто — --stabs rc0, HONEST_NEIGHBOR True; исправленная полная батарея rc0.
К-15: чисто — --repo до 20/3, после 20/0; --stabs 4/0; check_context 152/363.
К-16: чисто — contracts/265-arh-model-registry-root.md:5 и 53-64, threat gate rc0.
К-17: н/п — станционный адаптер, не продуктовая операция или схема; contracts/265-arh-model-registry-root.md:6.

Остатки: foreign-session и empty TSV — явно обозначенная инъекция на источнике, а не утверждение о естественном scanner; ловец reviewer и действующие батареи трасс. CI и старые семейства после реализации проверяют исполнители по контракту. Полноценный live PR census в доставленной копии не утверждается; ловец orchestrator.
