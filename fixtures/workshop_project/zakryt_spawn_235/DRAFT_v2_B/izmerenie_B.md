# Замер черновика 235 v+1 (Б)

**(Б): клеток 235 красных 26 из 366; 16 чужих: позеленело 7, остаются 211:9 (095:0, 226:0, 103:0); 140: позеленело 18 из 21; небезопасных миров: нет в измеренной выборке; И1–И6: противоречит И1 (профильный диагноз), И4 — унаследованная буквальная граница placeholder; И2/И3/И5/И6 держатся в предъявленных мирах.**

## Носитель и границы

- pwd: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/teccc1eada/m`.
- Ветка: `wip/235/n8/architect`; проверенный исходный sha `04a1d60c1bd38051d1e507fdfee61588986fd374`. `git switch` выполнен без создания ветки.
- Доставка: `/tmp/dev-harness-verify/dev-harness-worktrees/235a1b4e/wip-235-n8-architect` — не рабочая копия агента.
- Одноразовый SSH-клон: `$PWD/.b235-scratch/clone`, checkout detached на той же базе. TMPDIR: `$PWD/.b235-scratch/tmp`, вне клона, но внутри своей копии.
- В коммит входят только новые файлы DRAFT_v2_B. Production существует только в одноразовом клоне; `prototype_B.patch` — его diff, не production-коммит. Frozen 235 и все чужие клетки неизменны, миграция 140 не применялась. Заморозки/публикации нет.
- До — числа и диагнозы задания Diag235 на 04a1d60c1, **не повторный прогон** известных ошибок. После — собственные сырые логи в `logs/`, финальный повтор полной собственной семьи после ремонта прототипа — `logs-repaired/`.

## Что именно измерено

Минимальный прототип меняет два production-файла:

1. `make_task.sh`: прежние проверки профиля/слоя и строгая workflowPaths перемещаются перед closure; проверка трассы остаётся после closure, до пака/манифеста. Старые тела проверок не заменены двойниками.
2. `check_closed_subject.sh`: перед `predmet_zakryt` выполняются существующие `profil_sostoyanie`/`profile_paths`. Повреждённый профиль даёт полный `PROFIL_NEDOSTUPEN`; при валидном профиле недоступный лист по-прежнему даёт `REESTR_ZAKRYTIJ_NEDOSTUPEN`. Отсутствие профиля сохраняет fallback. Общий preflight применяется ко всем потребителям, включая spawn_agent (явный/авто), prepare, прямой zamok, hook и pin-helper; их closure-ветви не отключаются.

`lib_closed_subject.sh`, zamok, spawn_agent, prepare и TS-hook прочитаны; их production-тела не нуждались в отдельной правке для общего preflight. Нет обходного флага/ENV и нет новой трактовки недоступности как отсутствия.

Первый полный замер дал 28 красных 235: помимо 26 ожидаемых смен диагноза, новый preflight на пустой библиотеке печатал `profil_sostoyanie: command not found`. CLI брал последнюю строку, hook — первую: две hook/lib-empty клетки оказались красными хотя отказ оставался fail-closed. Исправлена причина: профильный preflight вызывается только при наличии обеих функций; без них прежний closure-проход остаётся fail-closed и сохраняет старую диагностику. Полный повтор 366 клеток дал **26** красных; обе lib-empty снова зелёные. Oracle и клетки не правились. Логи первого результата сохранены, а не переписаны.

Чужие семьи измерены до этого адресного ремонта только для пустой библиотеки. После ремонта повторена вся собственная семья; чужие семьи повторно не объявляются прогнанными. Ветка обычного исправного читателя не менялась.

## Таблица команд

Обозначения: W = `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh`. Для чужих семейств ключи берутся буквально из `registry/ci-steps.tsv`; точные shell-команды, время и rc сохранены в `logs/results.json`.

| Ключ / форма | До: rc / красных | После: rc / красных | Позеленело без изменения клеток | Лог |
|---|---:|---:|---:|---|
| 235, W --repo . | не измерялось: собственная база не запускалась | 1 / **26 из 366** | н/п: меняется frozen-диагноз | logs-repaired/00-235-repo.stdout |
| 235, W --model | не перемерялось | 0 / 0 из 366 | н/п | logs/01-235-model.stdout |
| 235, W --stabs | не перемерялось | 0 / 0; LINKS=34, ZHIVYH=0 | н/п | logs/02-235-stabs.stdout |
| 235, W --catalog | не перемерялось | 0; CELLS=366, MUTANTS=34, LINKS=34 | н/п | logs/03-235-catalog.stdout |
| 235, W --sintaksis | не перемерялось | 0 | н/п | logs/04-235-sintaksis.* |
| check:context-pack-095-family-selftest | 1 / 2 | **0 / 0** | **2** | logs/05-*.stdout |
| check:arch-door-profile-key-226-family-selftest | 1 / 4 из 954 | **0 / 0 из 954** | **4** | logs/06-*.stdout |
| check:odin-agent-140-family-selftest, только plain | 1 / 21 из 245 | **1 / 3 из 245** | **18** | logs/07-*.stdout |
| check:d52-bootstrap-sudej-211-family-selftest | 1 / 9 из 91 | **1 / 9 из 91** | **0** | logs/08-*.stdout, *.stderr |
| check:project-paths-103-family-selftest | 1 / 1 (3 подпроверки) | **0 / 0** | **1** (все 3 подпроверки) | logs/09-*.stdout |

235 `--model` и `--stabs` исполняют **старую закреплённую reference**, не накладку (Б). Их зелень подтверждает работоспособность неизменённого канона/стабов, но не соответствие прототипа новому oracle. В 226 полный `&&`-шаг дошёл до model, stabs, catalog и sintaksis: rc 0. В 211 `&&` остановился после красного `--repo .`: `--model`/`--stabs` этим CI-вызовом **не исполнялись**. В 140 `process_ekrany_140.py` намеренно не запускался: запрет UNSAFE_SESSION_ROOT в `/zones/` не обходился.

Независимый пересчёт строк итогового собственного лога: `observed_cells 366 red 26 green 340`; `red_classes {'profile-broken': 25, 'make-station-closed': 1}`; `side_effect_errors 0`. Это другой счёт, чем итоговый счётчик самой батареи `CELLS=366 KRASNYE=26`.

## Какие чужие клетки изменились

095: остатков нет. `red_pack_maxbytes_values.sh` снова видит причину `pack.maxBytes`; `red_profil_dva_sloja.sh` — прежнее «пин слоя проекта расходится». Оба настоящих файла имеют rc 0; полный стаб-пак тоже rc 0 (`CAUGHT=40 LIVE=0`).

226: остатков нет. `bad-json`, `layer-cannot-enable`, `layer-conflict`, `layer-false` — GREEN на настоящем `--repo .`: «файл не JSON» и `ARCH_PROFILE_LAYER`, не closure-подмена.

103: остатков нет. `red_puti_vne_repo.sh` rc 0, отдельно напечатаны `i5/dotdot`, `i5/absolut`, `i5/symlink` — все прогнаны.

140: остались ровно:

- `n01-registry-dangling`;
- `n10-registry-dir-chmod000`;
- `n21-registry-regular-file`.

Это не повреждение JSON/слоя, а недоступность источника при допустимом профильном пути. Новая closure-дверь по-прежнему обязана сказать REESTR_ZAKRYTIJ_NEDOSTUPEN, старые клетки требуют PROFIL_NEDOSTUPEN. Полный plain-итог `KLETKI 245 KRASNYH 3`; миграцией или отключением клетки не зеленились.

211: остались все девять, у каждой реальный отказ rc 1, но stderr отличается от старого на байте 12:

- `b69-zakryt-katalog-otkaz`;
- `b70-zakryt-bitaja-ssylka-otkaz`;
- `b71-zakryt-pobeg-otkaz`;
- `b72-zakryt-proektnyj-katalog-otkaz`;
- `b81-zakryt-otkaz-snimaet-mutex`;
- `b82-zakryt-bitaja-ssylka-snimaet-mutex`;
- `b83-zakryt-pobeg-snimaet-mutex`;
- `b84-zakryt-proektnyj-otkaz-snimaet-mutex`;
- `b85-zakryt-roditel-snimaet-mutex`.

Факт: `ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 211\n`; старый oracle: `ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра закрытия предмета 211 не удостоверен\n`. Профильный приоритет этого расхождения не устраняет. Ожидание консультанта «211 и 140 уходят, 095/103/226 остаются» измерением **не подтвердилось**: восстановилась как раз make_task-группа; повреждения самих closure-листов остались.

## Адресные новые ожидания 235

Это предложение миграции oracle v+1, **не выполненная правка клеток**. Для каждого CLI ниже: rc 1, stdout пустой, stderr — полная названная строка + LF; для hook — ровно `{block:true, reason:<полная строка>}`, а не просто nonzero/block. Before/after остаются равными. Замена исключительно ожидаемого диагноза, не снятие проверки эффекта.

P118 = `ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра паузы предмета 118 не удостоверен`.

P761 = та же полная строка с 761; это окончательный номер автономного flow, а не константа из имени клетки.

P910 = та же полная строка с 910; это первый item batch, при испорченном общем профиле решение всего batch принимается на нём.

M = `ОТКАЗ: профиль репо не найден: harness.project.json`.

| Клетка | Новое ожидание |
|---|---|
| check-profile-broken | P118 |
| make-station-closed | M (у этой make-двери отсутствует обязательный профиль) |
| unknown-make-architect-profile-broken-row | M |
| unknown-make-architect-profile-broken-no-row | M |
| unknown-spawn-architect-profile-broken-row | P761 |
| unknown-spawn-architect-profile-broken-no-row | P761 |
| unknown-spawn-auto-architect-profile-broken-row | P761 |
| unknown-spawn-auto-architect-profile-broken-no-row | P761 |
| unknown-prepare-critic-profile-broken-row | P118 (прежняя двухстрочная форма также допустима контрактом) |
| unknown-prepare-critic-profile-broken-no-row | P118 (то же) |
| unknown-sudit-architect-profile-broken-row | P118 |
| unknown-sudit-architect-profile-broken-no-row | P118 |
| unknown-sudit-implementer-profile-broken-row | P118 |
| unknown-sudit-implementer-profile-broken-no-row | P118 |
| unknown-sudit-critic-profile-broken-row | P118 |
| unknown-sudit-critic-profile-broken-no-row | P118 |
| unknown-sudit-adversary-profile-broken-row | P118 |
| unknown-sudit-adversary-profile-broken-no-row | P118 |
| unknown-sudit-reviewer-profile-broken-row | P118 |
| unknown-sudit-reviewer-profile-broken-no-row | P118 |
| unknown-sudit-arbiter-profile-broken-row | P118 |
| unknown-sudit-arbiter-profile-broken-no-row | P118 |
| unknown-hook-architect-batch-profile-broken-row | block с P910 |
| unknown-hook-architect-batch-profile-broken-no-row | block с P910 |
| unknown-sudit-architect-batch-profile-broken-row | P910 |
| unknown-sudit-architect-batch-profile-broken-no-row | P910 |

Остальные клетки, в частности `unknown-hook-architect-batch-lib-empty-row/no-row`, остаются с прежними ожиданиями. Канон/stabs нужно будет перевести на (Б) вместе с новым oracle, а не объявить нынешние зелёные model/stabs его проверкой. Привязка мутант→ветвь остаётся в `probe.py:mutations()`; здесь нет нового нормативного перечня LINK.

## И1–И6 по буквальному frozen 235

| Пункт | Результат | Свидетельство / граница |
|---|---|---|
| И1 | **противоречит диагнозу**, основной запрет держится | `check-profile-broken`, 24 unknown/profile-broken и `make-station-closed`: вместо REESTR/PREDMET профильный отказ; всё ещё rc 1/block, без эффекта |
| И2 | **держится** в предъявленных мирах | reader не менялся; `check-project-dangling`, `check-project-absent`, fallback/standard-priority, все варианты недоступного листа остаются зелёными |
| И3 | **держится** | закрытые station/project по всем шести ролям, arbiter, batch-позиции, PROCESS-EKRANY зелёные; профильный arbiter также отказывает |
| И4 | **противоречит буквальному «до placeholder» уже в базе**, границы branch/pack/manifest/runtime/pin держатся в клетках | собственные `make-project-closed`, `spawn-project-closed`, `prepare-project-closed`, `pin-project-existing-then-closed` зелёные. Однако make_task на базе создаёт временный ci.workflow до closure (`:327–341`), и (Б) использует тот же bootstrap. Отдельной клетки «нет ci.workflow + закрыт» в измерении нет: не выдаю эти клетки за доказательство буквальной части. В v+1 оговорка временного placeholder названа явно |
| И5 | **держится** | hook-override/закрытый PROCESS, duplicate subject и закрытие существующего pin зелёные; обходных флагов/ENV не введено |
| И6 | **держится в измеренной выборке** | итоговая семья: нет SIDE_EFFECT_BEFORE_DENIAL; профильные 26 клеток отличаются только полным диагнозом, не rc/block или побочным эффектом; настоящий project-pack-spawn-open зелёный |

Из И6 НЕ следует требование читать closure раньше профиля: оба отказа стоят до производственного эффекта. Но И1 прямо замораживает профильную ошибку под именем REESTR: без v+1 235 новая диагностика противоречит тексту, даже если fail-closed сохранён.

## Безопасность и остаток решения

В прогнанных мирах прототипа нет начала закрытого предмета, pass вместо обязательного block либо ошибки before/after. Это конечная выборка, не универсальная теорема.

[INFERENCE] Наивный вариант «при ошибке профиля просто не звать closure, положиться на старый замок» небезопасен для arbiter и аутентифицированного PROCESS-EKRANY: их прежние специальные пропуски не обязаны доходить до профильных проверок обычного замка. В прототипе такого поведения нет: общий preflight сам отказывает и выполняется перед специальными проходами. Нельзя реализовать (Б) как снятие closure-барьера на этих маршрутах.

Вариант (Б) сам по себе **не делает всё совместимым**: 211:9 и 140:3 требуют отдельного адресного решения по обязательствам диагноза недоступного листа. Переименовать ошибку листа в ошибку профиля только ради этих клеток — не реализация описанного (Б). Побайтное сохранение всех исторических профильных диагнозов каждого CLI не выводится из ограниченного набора проверок: точные сообщения make_task в названных 095/103/226 мирах восстановлены; общий preflight прочих потребителей использует замковое PROFIL_NEDOSTUPEN. Эксперимент не выдаётся за готовую production-поставку/accept.

Блокеров выполнения замера/создания черновика нет. Предпосылки будущего freeze: решение по v+1 235, точная адресная совместимость оставшихся 211/140 и oracle/reference (Б). Защита PROCESS-EKRANY не обходилась, полномочное слово не добавлялось.

## Воспроизведение

Из своей копии, после создания нового свободного `.b235-scratch/clone`:

```bash
git clone ssh://git@github.com/a3ka/dev-harness.git "$PWD/.b235-scratch/clone"
bash "$PWD/scripts/gitw" -C "$PWD/.b235-scratch/clone" fetch origin wip/int-235/orchestrator-d
git -C "$PWD/.b235-scratch/clone" checkout --detach 04a1d60c1bd38051d1e507fdfee61588986fd374
git -C "$PWD/.b235-scratch/clone" apply "$PWD/fixtures/workshop_project/zakryt_spawn_235/DRAFT_v2_B/prototype_B.patch"
python3 -B "$PWD/fixtures/workshop_project/zakryt_spawn_235/DRAFT_v2_B/measure.py" \
  --repo "$PWD/.b235-scratch/clone" \
  --output "$PWD/fixtures/workshop_project/zakryt_spawn_235/DRAFT_v2_B/reproduced" \
  --tmpdir "$PWD/.b235-scratch/tmp"
```

SSH clone/fetch/checkout исходного замера дали rc 0. Driver возвращает rc 0 при успешной записи измерений, **не при зелени тестов**; предметные rc лежат в results.json, таблице выше и stdout/stderr. `--only 235-repo` воспроизводит только финальный повтор собственной семьи, rc предмета 1. Для исходного полного набора ожидаются rc соответственно `1,0,0,0,0,0,0,1,1,0`; при нынешнем старом oracle краснота 235 закономерна.

## Рефлексия процесса (к переносу оркестратором в main)

Ненумерованное наблюдение: добавленный профильный preflight вызвал необязательную функцию из пустого reader до прежнего fail-closed. Hook и CLI выбирают разные строки stderr, поэтому полнота общей диагностики потерялась только у hook. Цена: первый замер 28 вместо 26 и полный повтор 366 клеток; источник — logs/00-235-repo.stdout, строки lib-empty, и logs-repaired. Класс: конструкция общей read-only двери/разные потребители stderr. Закрыто проверкой наличия профильных функций и полным повтором, без изменения oracle. Общий NABLIUDENIA_ARCHITECT.md не правился: текущая зона разрешает только новые DRAFT-файлы, а А-номер выдаётся записью в main, не в wip.
