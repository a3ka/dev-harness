accept
OBJECT=f528856d479f518a9b627155b01827867f80cf4a
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=186; фаза=реализация v3 (рисковая; adversary до reviewer); роль=adversary; вызов=1; сессия=Adv186v3; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=f528856d479f518a9b627155b01827867f80cf4a; предыдущий=verdicts/review/contracts-186-impl-v3.md

## Карта классов

- К-01: чисто — `check_provodka.sh --grammar . contracts/186-hranitel-arhitektury.md`, rc=0; `check_precision_gate.sh . contracts/186-hranitel-arhitektury.md`, rc=0, OK.
- К-02: чисто — frozen/contracts/186/3, R-0841, SDACHA.md и задание.
- К-03: чисто — 198 `--repo .` rc=0, `--model` rc=0, `--stabs` rc=0.
- К-04: чисто — ЗОНА frozen v3; diff --stat по указанным implementer-путям от frozen v2.
- К-05: чисто — команды в SDACHA.md и приёмке frozen v3.
- К-06: чисто — отказы --catalog и --sintaksis rc=2, USAGE; это неподдерживаемые режимы, а не предметные тесты.
- К-07: чисто — независимый клон с .git; 198 положительный контроль rc=0.
- К-08: чисто — мутации status_cli exit 127, exit 1, чужой файл и всегда 0: каждая rc=1, `status_cli KRASNO`.
- К-09: чисто — регистровые мутации несуществующей модели и fallback, пустой версии и расхождения агента: rc=1, именованные клетки ниже; отдельный остаток К-12.
- К-10: чисто — status_cli проверяет точный вывод имени, наблюдаемый rc и позитивный контроль; неверное имя и пустой ответ отсекаются.
- К-11: чисто — оракул probe.py строит ссылку из собственного JSON, а не из вывода проверяемого резолвера; ограничение этой конструкции названо ниже.
- К-12: чисто — 198 `--model` rc=0, 32 клетки; обнаружен остаток к независимой проверке перестановок 186, не нарушение честного кода.
- К-13: н/п — секреты и сетевые credentials не предмет синтетических миров.
- К-14: чисто — честный реестр с `steward-arch.model=@opus`: канонический резолвер rc=0, фактическое разрешение ниже.
- К-15: чисто — счёт 198: `CELLS=32 FAILURES=0`, `STABS=21 CAUGHT=21`, фактический вывод ниже.
- К-16: чисто — класс рисковый; judges.policy.testFinding=residual.
- К-17: н/п — собственная модель проекта и её writers/consumes не вводились 186.

## Остаток к architect: перестановки не исполняют резолвер

ОСТАТОК К-12 (cognitive-only, ловец reviewer; не FAIL по judges.policy.testFinding=residual). В `fixtures/workshop_project/architecture_steward_186/probe.py` клетки `tier` и `fallback` для каждого семейства строят переставленный словарь, затем вызывают собственную `_resolvable`, но не выполняют настоящий `scripts/roles.ts --resolve-model` на переставленном реестре. Это свидетельство слабости конкретной проверки; честный резолвер на данном конформном входе работает, поэтому не утверждаю дефект production 186.

В одноразовом клоне добавлена ОДНА строка после штатного resolveTierModel в `resolveRoleModel`: `if (role === "architecture-steward" && spec.model === "@opus") throw new RoleModelError("ALIAS_UNRESOLVED", "mutant rejects opus")`. Остальная реализация прежняя. При конформной перестановке `tiers.steward-arch.model=@opus`:

```
$ node scripts/roles.ts --resolve-model architecture-steward
ОТКАЗ: ALIAS_UNRESOLVED: mutant rejects opus
rc=1
```

С исходным назначением реестра, но тем же мутантом, клеточная батарея:

```
$ python3 fixtures/workshop_project/architecture_steward_186/probe.py --repo .
186 routing ok: routing
186 tier ok: tier
186 fallback ok: fallback
186 live_preserved ok: наследование назначения реестра
186 critic_assigned ok: critic_assigned
186 generated ok: генерация
rc=0
```

Контроль в отдельном неизменённом клоне при том же `@opus`:

```
$ node scripts/roles.ts --resolve-model architecture-steward
steward-arch	anthropic/claude-opus-5-5	zai/glm-5.3	true
rc=0
```

Полный wrapper на том же мутанте и исходном реестре также зелёный:

```
$ bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo .
186 tier ok: tier
186 fallback ok: fallback
186 live_preserved ok: наследование назначения реестра
186 generated ok: генерация
186 door l1_merge ok: rc=0 output=СЛИТО: a3ka/CompliorOS-architecture PR 42 head 9298c0ec5eb9524160daabeb0499b545fddd776c
186 pin pin_merged ok: rc=0 output=ПИН ВЕРЕН: a3ka/CompliorOS-architecture merge 45c1ee625ee448fb38a1383f1608ec0d128490b0 ← COMPLIOR-186
rc=0
```

Это выдержка, а не весь вывод прогона. Для воспроизведения см. строку мутации выше; отдельные клоны, исходный `.git`, после пробы значения реестра не менялись в SUBJECT.

## Остаток к architect: пустой набор находок

ОСТАТОК К-09 (testFinding=residual, ловец reviewer). В отдельном клоне в `scripts/findings_status.py` непосредственно после чтения списка `names` вставлено `if not names: return 1`. Конформный Git toy с одним обычным файлом и нулём файлов `governance/findings`:

```
$ python3 <OBJECT>/scripts/findings_status.py <empty-world> HEAD
rc=0
$ python3 <empty-mutant>/scripts/findings_status.py <empty-world> HEAD
rc=1
$ python3 fixtures/workshop_project/architecture_steward_186/probe.py --repo .
186 status_cli ok: старый/свежий/разобранный/неконформный статус
rc=0
```

Последняя команда — из клона мутанта. Честный production на этом входе дал rc=0; это недостаточность клеточной батареи, не production-блок. Полный wrapper для этого мутанта не запускался.

## Остаток строгого сравнения

ОСТАТОК: К-09 — не укусил. Вызвана реальная L1-дверь в toy-мире `door_probe.run_once`, подмена только входного значения `модель-факт` в генераторе мира: ведущий U+00A0 отдельно от хвостового U+200B. Ожидался отказ без merge. Сырой вывод `python3 -B tmp/adv186.ADmlkh/unicode_probe.py`:

```
nbsp expected refusal? True rc= 1 stdout= CRITIC_MODEL_MISMATCH stderr=  merged= None
zwsp expected refusal? True rc= 1 stdout= CRITIC_MODEL_MISMATCH stderr=  merged= None
```

Это два свидетеля, не доказательство универсального сравнения; неизменённый остаток модели угроз остаётся cognitive-only.

## Дополнительное наблюдение по сопряжению 198

На неизменённом резолвере отдельного клона заменена версия `models` семейства текущей модели хранителя на три пробела. `node scripts/roles.ts --resolve-model architecture-steward` дал rc=0 и TSV с пробельным полем модели; `python3 fixtures/workshop_project/architecture_steward_186/probe.py --repo .` дал rc=1, `186 tier KRASNO: неверный tier`. То есть проверка 186 дефектную конфигурацию обнаруживает, но резолвер 198 сам её выдаёт как успех. Это наблюдение передать владельцу 198; оно не маскируется как ложная зелёность 186.

## Мутации — сырой существенный вывод

Каждый вход ниже — отдельный клон на OBJECT, команда `python3 fixtures/workshop_project/architecture_steward_186/probe.py --repo .`:

```
missing_model (@missing-family): rc=1
186 tier KRASNO: неверный tier
186 generated KRASNO: генерация расходится rc=1
empty_model (models[model] = ""): rc=1
186 tier KRASNO: неверный tier
186 critic_assigned KRASNO: неверный critic_assigned
186 generated KRASNO: генерация расходится rc=1
missing_fallback (@missing-family): rc=1
186 fallback KRASNO: неверный fallback
186 generated KRASNO: генерация расходится rc=1
stale_generated (агент с @plan): rc=1
186 tier KRASNO: неверный tier
186 generated KRASNO: генерация расходится rc=1
```

Для `scripts/findings_status.py` в четырёх отдельных клонах: `sys.exit(127)`, `sys.exit(1)`, вывод имени другого файла и rc=1, всегда rc=0. В каждом случае тот же `probe.py --repo .` → rc=1, ровно `186 status_cli KRASNO: просрочка без именованной строки и rc 1`; остальные клетки печатают `ok`. Это проверяет отказ как успех, не тот файл, безусловный отказ и нейтрализацию. Выход 127 моделирует отсутствующий инструмент; фактическое удаление инструмента из PATH отдельно не выполнялось.

## Двери OBJECT: выдержка сырого вывода

Все три режима выполнялись в независимом клоне на OBJECT с TMPDIR внутри копии. Контроль `--model` — честная независимая минимальная реализация; `--repo .` — настоящая дверь. Выдержки ниже не выдают себя за полный построчный лог.

```
$ bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --model
186 tier ok: tier
186 fallback ok: fallback
186 live_preserved ok: наследование назначения реестра
186 door l1_merge ok: rc=0 output=
186 door accept_fact_padded ok: rc=1 output=CRITIC_MODEL_MISMATCH
186 door l2_without_owner ok: rc=1 output=L2_OWNER_APPROVAL_REQUIRED
186 door l3_without_owner ok: rc=1 output=L3_OWNER_APPROVAL_REQUIRED
186 pin pin_merged ok: rc=0 output=
rc=0

$ bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --stabs
186 STAB tier_unresolvable caught @ tier: неверный tier
186 STAB fallback_family_missing caught @ fallback: неверный fallback
186 STAB zashito_value caught @ live_preserved: мир подменяет назначение реестра
186 door stub_hardcode_glm caught: rc=1 output=CRITIC_MODEL_MISMATCH
186 door stub_strip_fact caught: rc=0 output=
186 door skip_author caught: rc=1 output=ACTOR_TRACE_MISMATCH
186 pin skip_pin_check caught: rc=0 output=
rc=0

$ bash fixtures/workshop_project/architecture_steward_186/red_architecture_186.sh --repo .
186 tier ok: tier
186 fallback ok: fallback
186 live_preserved ok: наследование назначения реестра
186 door l1_merge ok: rc=0 output=СЛИТО: a3ka/CompliorOS-architecture PR 42 head 1ed4a9b9b2152ab979c4d6c243d5a7cc85a931cb
186 door accept_fact_foreign ok: rc=1 output=CRITIC_MODEL_MISMATCH
186 door author_merger ok: rc=1 output=ACTORS_NOT_INDEPENDENT
186 door l2_without_owner ok: rc=1 output=L2_OWNER_APPROVAL_REQUIRED
186 door l3_without_owner ok: rc=1 output=L3_OWNER_APPROVAL_REQUIRED
186 pin pin_wrong ok: rc=1 output=ARCHITECTURE_PIN_MISMATCH
rc=0

$ bash scripts/check_sdacha.sh . contracts/186-hranitel-arhitektury.md --run
СДАЧА: лист зелёный (двери=6 карта=17/17 дельта=3)
rc=0
```

## Проверенное

- Независимая копия `tmp/adv186.ADmlkh/repo`, `.git` собственный; рабочий каталог судьи — `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t267a92be3/m`; SHA OBJECT указан выше. Ветка судьи `wip/186/adversary`.
- Нагрузка непосредственно перед тяжёлым запуском: load1=22.92 (<24). `--catalog`, `--sintaksis` печатают `USAGE: red_architecture_186.sh --model|--stabs|--repo <root>`, rc=2; эти режимы wrapper не поддерживает.
- `npm run gen:harness -- --check` → rc=0, `харнес соответствует roles/ (13 ролей)`.
- `bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --repo .` → rc=0, `REPO_CELLS=12 FAILURES=0`, `NA-РЕЕСТР=0`; `--model` → rc=0, `CELLS=32 FAILURES=0`, `NA-РЕЕСТР=0`; `--stabs` → rc=0, `STABS=21 CAUGHT=21`.
- `bash scripts/verify_antiplacebo.sh --scope check_sud_model` → rc=1: `SCOPED: барьеров 1 из выборки — не для приёмки`, `FAIL check_sud_model.sh: нет фикстур — ожидается fixtures/check_sud_model/case_*.sh`, `барьеров: 1 · фикстур: 0 · предъявлено красным повторным прогоном: 0`. Другие запрошенные имена `merge_architecture_pr`, `check_architecture_pin` объявлены в своих шапках НЕ БАРЬЕР; scoped выбор с ними → rc=1 `FAIL scope_select отказал (код 1)`. Прямые семейные батареи 186/198 не являются ключами анти-плацебо. Это не замена полного CI.
- `check_provodka.sh --grammar . contracts/186-hranitel-arhitektury.md` → rc=0, без вывода; `check_precision_gate.sh . contracts/186-hranitel-arhitektury.md` → rc=0, `OK`.
- Frozen v3 перечисляет implementer-зону: `roles/architecture-steward.md`, `config/agent_models.json`, `.omp/agents/architecture-steward.md`, `.omp/config.yml`, `scripts/findings_status.py`, `scripts/architecture_review.py`, `scripts/merge_architecture_pr.sh`, `scripts/check_architecture_pin.sh`, `ops/server/root/systemd/orch-architecture.timer`, `ops/server/root/orch-peak`, `ops/server/install.sh`, `ops/server/README.md`, `roles/orchestrator.md`, `.omp/agents/orchestrator.md`. `git diff --stat frozen/contracts/186/2..HEAD -- <эти пути>`: 11 файлов, 1770 insertions, 189 deletions; широкий исторический diff содержит также чужие предметы и не является attributive diff 186.

## NOT_RUN

- Живые сервисы, реальный GitHub/PR, полный CI, push — запрещены заданием.
- Реальный GitHub ruleset, недоступность станции и все Unicode-представления — объявленные границы модели угроз; проверка не претендует на доказательство этих свойств.
