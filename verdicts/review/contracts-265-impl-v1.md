accept
OBJECT=de6d888249f3c6539b972c1c38b1c0bf2a851173
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=265; фаза=реализация; роль=reviewer; вызов=1; сессия=Rev265a; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=de6d888249f3c6539b972c1c38b1c0bf2a851173.

Судья Rev265a не автор: автор OBJECT — implementer (Impl265a), батареи — architect (Architect265a).
`bash scripts/models_actual.sh --tsv --bind --session Rev265a` → rc 0:
```text
reviewer	anthropic/claude-opus-5-5	allowed	Rev265a	de6d888249f3c6539b972c1c38b1c0bf2a851173
reviewer	anthropic/claude-opus-5-5	allowed	Rev265a	de6d888249f3c6539b972c1c38b1c0bf2a851173
```
`node scripts/roles.ts --resolve-model reviewer` → rc 0 `audit	anthropic/claude-opus-5-5	openai-codex/gpt-6.1-sol	true`.

Контракт: `frozen/contracts/265/1` → 1a9310a93. Замечания — `.review/2026-12-21-265.md` (status: done; блокирующих нет; один ОСТАТОК architect).

## 1. Область правки — соответствует

- `git diff --stat 783bc3b65 de6d888249f3c6539b972c1c38b1c0bf2a851173` → `scripts/architecture_object.py | 2 +-`, `1 file changed, 1 insertion(+), 1 deletion(-)`.
- Полный diff: в вызове `check_sud_model.sh` удалена только пара `, '--root', a.repo` (строка 143). Других веток нет.
- `783bc3b65..OBJECT` — один коммит de6d88824. Автор implementer <implementer@dev-harness.local>, коммиттер implementer. Он ссылается на предмет и дефект 260.
- Файл входит в `ЗОНА implementer: scripts/architecture_object.py` frozen 265/1.
- `git diff --stat frozen/contracts/265/1^{commit} OBJECT -- fixtures/workshop_project/arh_root_265/ contracts/265-…md` → пусто, rc 0. Батарея и контракт после freeze не тронуты. Их последний автор — architect (f1da0091b).
- Нормативные документы не тронуты.

## 2. Предмет и безопасность источника реестра — закрыт

Текст:
- `scripts/check_sud_model.sh:94` — `SELF_DIR` берётся из `BASH_SOURCE`.
- `:183` — `root=""`; `:209` — root задаётся только через argv `--root`.
- `:228` — `[ -n "$root" ] || root="$SELF_DIR/.."`.
- `:236` — `node "$SELF_DIR/roles.ts" --resolve-model … --root "$root"`.

Переменные окружения, которые читает скрипт (мой подсчёт регэкспом `\$\{?[A-Z]…`): только `BASH_SOURCE`, `FM`, `SELF_DIR`. В `scripts/roles.ts` нет обращений к `process.env`. Корень по умолчанию — `import.meta.dirname/..`. cwd=a.repo на выбор не влияет.

BASE 48760092f против OBJECT по `check_sud_model.sh`, `roles.ts`, `pre_judge.sh`, `models_actual.sh`, `judge_gate.sh` и `config/agent_models.json` — diff пуст. Отличается только subject. Значит, сборка батареи из pinned BASE и настоящий OBJECT дают одинаковые инструменты.

Живая проба — моя мера, другая команда, не батарея. Скрипт `tmp/j/probe_rev265.py` строит установку как `git archive OBJECT scripts config registry` и вызывает настоящий `pre_judge.sh architecture-verdict`. Вспомогательные функции берутся из `probe.py`. В проектной копии судьи (`--repo` = a.repo) закоммичен `config/agent_models.json`: в нём тир critic перенаправлен на чужую модель `anthropic/claude-opus-5-5` без фолбэка. Установка назначает `openai-codex/gpt-6.1-terra`.

На OBJECT → rc 0:
```text
P1-product-reassigns+trace-install-model {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", "stderr": "", "unchanged": true}
P2-product-reassigns+trace-product-model {"rc": 1, "stdout": "CRITIC_TRACE_REJECTED\n", "stderr": "", "unchanged": true}
P3-P2+hostile-env {"rc": 1, "stdout": "CRITIC_TRACE_REJECTED\n", "stderr": "", "unchanged": true}
P4-no-product-registry+trace-install-model {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", "stderr": "", "unchanged": true}
```
В P3 переменные ROOT/HARNESS_ROOT/DEV_HARNESS_ROOT/REPO_ROOT/AGENT_MODELS/AGENT_MODELS_ROOT/SELF_DIR указывают на копию судьи.

Та же проба на мутанте с возвращённым `'--root', a.repo` (`--mutant`):
```text
P1 … {"rc": 1, "stdout": "CRITIC_TRACE_REJECTED\n", …}
P2 … {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", …}
P3 … {"rc": 0, "stdout": "EXTERNAL_VERDICT_READY\n", …}
P4 … {"rc": 1, "stdout": "CRITIC_TRACE_REJECTED\n", …}
```
Вывод. Код до исправления давал не только ложный отказ (P4 — заявленный дефект 260: REGISTRY_MISSING → CRITIC_TRACE_REJECTED). Содержимое PR могло назначить модель критика (P2/P3 rc 0). OBJECT закрывает оба случая, назначение определяет установка.

## 3. Неподгонка — соответствует

Батарея closed-world. Поведенческие клетки (18) прогоняют настоящие `pre_judge.sh`/`models_actual.sh`/`check_sud_model.sh`/`roles.ts` из pinned BASE на синтетических Git-мирах. Они сравнивают полный rc/stdout/stderr и снимки обоих репозиториев. Ожидания — литералы `cases.py`, зафиксированные до subject.

Статические клетки две:
- `static-no-judge-root` — AST-поиск литерала `--root` в единственном вызове;
- `static-preserved-260` — AST-равенство с BASE после repair.

Это И1/И5 статикой. Контракт требует статику отдельно, и она не заменяет project-accept.

Стабы (`reference.LINKS`, мутации `reference.mutant` по якорям кода) привязаны к наблюдаемым ветвям, а не к прозе контракта (Н-39). Каждый стаб красен своим именованным исходом, честный сосед зелёный — сырой вывод в §4.

## 4. Контроли (из корня, по одному)

Окружение: `nice -n 10`, `TMPDIR=$PWD/tmp/j`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck`. `B=bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh`.

- `$B --model` → rc 0, `CELLS 20 FAILURES 0`. Все 20 GREEN, `unchanged: true`. project-accept: rc 0 `EXTERNAL_VERDICT_READY\n`, stderr пуст.
- `$B --stabs` → rc 0. Контроль: 20 GREEN, затем:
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
- `$B --catalog` → rc 0, `CELLS 20 STABS 4` и 20 имён (18 поведенческих + 2 static). Счёт сверен с `cases.py`: 9 сценариев × 2 режима + 2 = 20.
- `$B --sintaksis` → rc 0, `SYNTAX`.
- `$B --repo .` (HEAD = OBJECT) → rc 0, `CELLS 20 FAILURES 0`.
- `bash fixtures/workshop_project/arh_root_265/check_context.sh` → rc 0, `FROZEN_SOURCES 152 INTERSECTIONS 363 PINNED_TAGS 457`.
- Регресс 260: `bash fixtures/workshop_project/architecture_door_260/red_architecture_260.sh --model` → rc 0, `FAILURES 0`.
  - Своя мера: `awk '/^CELL/'` насчитал 53 строки CELL, 53 уникальных имени, NOT_OK 0.
  - Задание ожидало 51/0. Расхождение в счёте клеток относится к тексту задания, не к OBJECT: семья 260 росла коммитами architect, последний e15516ac2 от 2026-12-19 «красные клетки схемы…». Красных нет.

## 5. Собственные мутации — одноразовый клон `tmp/mut` (`git clone --local --no-hardlinks`, HEAD = OBJECT)

Скрипт мутаций — `tmp/j/mutate_rev265.py`.

- М1 `return-root`: возвращена пара `'--root', a.repo`. `git diff 783bc3b65 -- scripts/architecture_object.py` → пусто: это побайтно код до исправления. `$B --repo .` → rc 1, `CELLS 20 FAILURES 3`. Красные `project-accept` (rc 1 `CRITIC_TRACE_REJECTED\n`), `project-renamed-accept` (то же) и `static-no-judge-root` — ровно `BEFORE_RED`. Станционные клетки зелёные.
- М2 `fallback-product`: `'--root', a.repo if (a.repo / 'config/agent_models.json').is_file() else scripts.parent` — реестр продукта выигрывает, если PR его несёт. `$B --repo .` → rc 1, `CELLS 20 FAILURES 2`. Красны только `static-no-judge-root` и `static-preserved-260`, все 18 поведенческих клеток зелёные. Мутант пойман, но только статикой → ОСТАТОК Р-1 (см. ниже).

## Находки

- **Р-1 — ОСТАТОК, не FAIL** (класс: пробел батареи при честном production; `judges.policy.testFinding=residual`, очередь architect).
  - Чего нет: поведенческой клетки, где реестр копии судьи расходится с установкой (И4, второе предложение: «Проект не должен получать право назначать модель реестром продукта»).
  - Чем держится сейчас: только AST-пином `static-preserved-260`/`static-no-judge-root`.
  - Production честен: живая проба P1–P3 на OBJECT.
  - Подробно и закрывающее свойство — `.review/2026-12-21-265.md`.

FAIL нет. ESCALATE нет.

## Строки норм

ОСТАТОК: К-16/НЗ-1 (карта СДАЧИ К-16; НЕ ЗАЩИЩАЕТ п.1: скомпрометированная установка, same-uid/PATH/Git/Node, подложный журнал; ловец reviewer) — не укусил. Дифф не расширяет доверие к среде: только удаление аргумента, корень = установка. Под PATH/env проба P3 исход не меняет.

ОСТАТОК: К-06/НЗ-3 (карта СДАЧИ К-06; НЕ ЗАЩИЩАЕТ п.3: новые семантики scanner/models_actual, подмена транспорта; ловец reviewer) — не укусил. `models_actual.sh`/`check_sud_model.sh` диффом не тронуты (BASE..OBJECT пусто). native-empty остаётся rc 2 `DOOR_INFRA_ERROR` (клетки project/station-native-empty).

СВЕРКА-СТАНДАРТОВ: dev-harness AGENTS.md не объявляет docs/ARCHITECTURE.md / docs/CODING-STANDARDS.md (`grep` пуст) — н/п. Внутри файла правка следует существующему образцу `scripts/judge_gate.sh`: вызов check_sud_model без `--root`. Второй резолвер не появился.

СВЕРКА-АРХИТЕКТУРЫ: контракт «АРХИТЕКТУРА: н/п — адресный ремонт станционного адаптера».
- Размещение, зависимости, писатели, операции не менялись.
- `bindings.json` не тронут.
- Долг не расширен: удалён аргумент, новых путей нет.
- Diff модели — L0 (нет). Находок 188 не заводил.

ПАРАЗИТНАЯ СЛОЖНОСТЬ (050): нового или раздутого артефакта у implementer нет, дифф −1 пара аргументов.
1. Свойство — И1.
2. Состояния не вводит.
3. Число файлов при следующей правке — 1, не выросло.
4. Интерфейс модуля сузился.
5. Потребитель — клетки project-accept/static-no-judge-root.

ESSENTIAL.

ПРОВОДКА (038): guard `fixtures/workshop_project/arh_root_265/red_arh_root_265.sh` — барьер именно этого предмета. Он исполняет настоящий adapter на BASE+subject. Это ПРОВОДКА-ЭНФОРСМЕНТ без поведенческой нормы роли — обоснование честное. CI-шаг `check:arh-root-265-family-selftest` строит оркестратор на носителе PR #1844; носитель я не судил.

FAST-TRACK: н/п — класс рисковый, не быстрый.

## NOT_RUN

- Живой merge в защищённый архитектурный репозиторий.
- Продуктовые PR 288/292.
- `zamok_predmeta.sh --sudit` — запрещён заданием.
- Полный `verify_antiplacebo` — scoped-приёмка v2.
- `check_sdacha.sh --run` и гейты spec_ready/provodka/threat/precision — вне пунктов 1–5 задания; у critic они rc 0 на f1da0091b, контракт не менялся.
- `architecture_actors_252 --repo .` и `red_architecture_260.sh --repo .` — за implementer/orchestrator по критерию.
- CI на носителе.
- `git fetch` недоступен (origin без сети), OBJECT взят из объектной базы копии.
