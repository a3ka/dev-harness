accept
OBJECT=a3cab4f69375ce26d9cc387635ead30a8baeb985
СУД: repo=dev-harness; предмет=254; фаза=реализация v4; роль=reviewer; вызов=3 (перепривязка к потомку заморозки, норма 246); сессия=Reviewer254z; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=a3cab4f69375ce26d9cc387635ead30a8baeb985; предыдущий=verdicts/review/contracts-254-impl-v4-vyzov2.md (accept Reviewer254g на OBJECT 15d680ef190675e65b9e3c3ebd79f19c556513d8)

# 254 STEND-AVTO v4 — reviewer, вызов 3: перепривязка accept

Это процедурный вызов по норме 246. Новый поиск не проводился. Accept вызова 2 стоит на OBJECT 15d680ef1. Этот коммит построен по ветке критика до заморозки и не содержит F = `frozen/contracts/254/4^{commit}` = f59d29f3362ec23a56d54998494fabfa3defb1dc. Новый OBJECT a3cab4f69 — последний кодовый коммит носителя PR #1796 в main. Ниже доказано, что судимое содержимое на нём то же, и accept подтверждён по существу целевыми клетками.

Все команды выполнены в собственной копии `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t74e9e0469/m` на ветке `wip/254/reviewer`, `git rev-parse HEAD` = a3cab4f69375ce26d9cc387635ead30a8baeb985. Перед тяжёлыми прогонами: `export TMPDIR=$(mktemp -d) PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.

## 1. Идентичность содержимого (P=15d680ef1…, O=a3cab4f69…)

- `git diff P O -- ops/server/stend ops/server/user/stend-avto ops/server/install.sh ops/server/README.md fixtures/workshop_project/stend_avto_254 contracts/254-stend-avto.md | wc -l` → `0`, rc 0. Дифф ПУСТ.
- `git merge-base --is-ancestor 'frozen/contracts/254/4^{commit}' O` → rc 0. F является предком O. Тег в копии лёгкий, на origin аннотированный 67888b775; оба указывают на f59d29f33.
- `git diff 'frozen/contracts/254/4^{commit}' O -- contracts/254-stend-avto.md | wc -l` → `0`. Контракт байт-в-байт равен заморозке.
- CI-шаг вне путей задания сверен своей мерой: `git show {P,O}:registry/ci-steps.tsv | grep -a -P '^step\tcheck:stend-avto-254' | sha256sum` → в обоих `c4840cd91f6fb77bb59fd802cb3573680c9a58cfe8388a5028b2104f8534c40a`. Строка шага идентична, в ней полный `--repo .`. Коммит orchestrator лишь переносит её в main и снимает карантинный комментарий v3.
- `git log --format='%h %an|%cn %s' O~3..O`:
  - `b4edec69b implementer|implementer` — реализация v4 (И8–И12, Б1 маска 0077)
  - `495ce5532 architect|architect` — красные клетки, стабы, evidence v4
  - `a3cab4f69 orchestrator|orchestrator` — возврат полного `--repo .` в CI-шаг
- Committer == author во всех трёх; почта `<роль>@dev-harness.local`.
- После O идут `2b63482b8 adversary|adversary` и `846da2b58 reviewer|reviewer`. `git diff --name-only O 846da2b58` → только `verdicts/adversary/contracts-254-impl-v4-vyzov3.md` и `verdicts/review/contracts-254-impl-v4-vyzov2.md`. Это вердикты, кода нет. `git merge-base --is-ancestor O 846da2b58` → rc 0.

### Зоны (ЗОНА frozen v4, `git show F:contracts/254-stend-avto.md | grep -a ЗОНА`)

| Коммит | Файлы (`git diff-tree --name-only -r`) | Зона | Итог |
|---|---|---|---|
| b4edec69b implementer | ops/server/README.md, ops/server/install.sh, ops/server/stend/{adapter/deploy.schema.json, adapter/stend_adapter.py, compose/docker-compose.candidate.yml, config/deploy.json.example, probe/login_home.cjs, stend-avto-tunnel.service, tunnel/stend-avto-tunnel} | `ops/server/stend/ ops/server/user/stend-avto ops/server/install.sh ops/server/README.md` | в зоне |
| 495ce5532 architect | 13 файлов `fixtures/workshop_project/stend_avto_254/*` | `contracts/254-stend-avto.md fixtures/workshop_project/stend_avto_254/` | в зоне |
| a3cab4f69 orchestrator | registry/ci-steps.tsv | `registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml` | в зоне |

Атомарность соблюдена: одна роль на коммит, каждый коммит ссылается на предмет 254.

## 2. Батареи на O (B=`bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh`)

| Команда | rc | Итоговая строка |
|---|---|---|
| `B --repo .` | 0 | `CELLS 125 FAILURES 0`; tunnel-token-other-read/other-write/mode-matrix/mode-parity GREEN |
| `B --installation` | 0 | `INSTALL_FILES 18 CELLS 5 FAILURES 0` (`сверка stend-avto: 18/18`) |
| `B --stabs` | 0 | `STABS 44 ZHIVYH 0`; `AUTH_STABS 25 ZHIVYH 0`; `TUNNEL_STABS 4 ZHIVYH 0`; `LIVE_ORACLE_STABS 13 ZHIVYH 0`; `PROMOTION_RESULT_CONTROLS 13 STABS 6 FAILURES 0`; `IMAGE_CLOSURE_FAILURES 0`; `ENVIRONMENT_FAILURES 0` |
| `B --catalog` | 0 | `CELLS 125 STABS 44`, `IMAGE_STABS 2`, `ENVIRONMENT_STABS 14`, `AUTH_STABS 25`, `TUNNEL_STABS 4` |
| `B --sintaksis` (shellcheck 0.11.0) | 0 | `SYNTAX 0` |
| `python3 -B fixtures/workshop_project/stend_avto_254/context.py` | 0 | `FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0` |
| `bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md` | 0 | `OK` |
| `bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md` | 0 | (пусто) |
| `bash scripts/check_threat_model.sh . contracts/254-stend-avto.md` | 0 | `секция валидна (ЗАЩИЩАЕТ 3, НЕ ЗАЩИЩАЕТ 5)` |
| `bash scripts/gen_ci_steps.sh --check` | 0 | (пусто) |
| `B --live` (без конфига) | 2 | `UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT` — честный NEEDS_ENV, не измерение |

Счёт сверен своей мерой: я брал итоговые строки батареи, а не evidence автора. Числа совпадают с заявленными в задании и в вердикте вызова 2.

## 3. Красное: мутация маски токена (Б1, граница И10/R-1000)

Мутант в копии: `ops/server/stend/tunnel/stend-avto-tunnel:46` `(( (8#$mode & 8#077) != 0 ))` → `(( (8#$mode & 8#022) != 0 ))`. Правка сделана заменой через python по абсолютному пути. `git diff -U0` показал ровно одну строку.

`B --repo .` на мутанте → rc 1, `CELLS 125 FAILURES 3`:
- `CELL tunnel-token-other-read RED` — TUNNEL_TOKEN_MODE_0604/0640/0644 _NEEDS_ENV_REQUIRED, _CLOUDFLARED_STARTED
- `CELL tunnel-token-mode-matrix RED` — режимы 0001/0004/0005/0010/0011… пропущены до cloudflared
- `CELL tunnel-token-mode-parity RED` — те же режимы плюс `_ADAPTER_TUNNEL_PARITY_REQUIRED`
- `CELL tunnel-token-other-write GREEN` — ожидаемо: маска 022 по-прежнему режет запись group/other

Откат: `git checkout -- .`. После него `git status --short | wc -l` → 0, HEAD = O.

Б1 закрыт на O, и барьер на нём краснеет против ослабленной маски.

## 4. Остатки прошлых вызовов

Код и клетки на O байт-в-байт равны P (п.1), поэтому остатки вызова 2 переносятся без изменений. Повторно они не блокируют.
- ОСТАТОК: К-08 (secretFile mode, не-opt-in install, image_closure/host-symlink, preflight/verify-install) — не укусил. Места в диффе те же, что в вызове 2: `stend_adapter.py` read_secret `& 0o077`; install.sh, только режим `stend-avto`, без enable/start; verify сверяет sha256 и режим. image_closure на реальном checkout — ловец live.
- ОСТАТОК: К-13 (argv браузера) — не укусил: пароль читается из secretFile внутри `login_home.cjs`. Ловец: оператор на live.
- ОСТАТОК: К-16 (seed R-1000; публикация И3) — не укусил писанное; клетки robot-cleanup-* GREEN в `--repo .`. Ловец: live/консультант.
- ОСТАТОК: К-10 (повтор seed на той же БД, публичное подтверждение, возврат provider) — только live. Ловец: оператор до enable.
- ОСТАТОК: К-12 (приватные deploy URL) — не переиспытывался. Ловец: reviewer/live.
- Советы С1–С3 вызова 2 (невидимая оператору отметка двойного отказа, паритет tunnel/adapter на symlink, бюджет таймаутов) — приняты как советы, повторно не блокируют.

`.review/` по предмету 254 на 846da2b58 проверен так: `git grep -l -a -E 'stend.avto|STEND-AVTO|Reviewer254|Adversary254' 846da2b58 -- .review`. Нашёлся единственный файл `.review/2026-12-12-2542.md`, `status: done`. На текущем main (ea45e7aca) результат тот же. Открытых ready/partial нет.

## NOT_RUN (честно)

- `B --live --config ABS_JSON` на одноразовом candidate-контуре: Docker/PG, Chromium, Brevo, Cloudflare. Без конфига rc 2 NEEDS_ENV.
- Установка и включение на станции оператором.
- CI на GitHub по O мной не смотрелся. Шаг локально тот же (sha строки совпадает).

## Паразитная сложность (050)

В этом вызове новых и раздутых артефактов нет. Дифф P→O по путям предмета пуст, строка CI-шага идентична. Ответы на пять вопросов по артефактам v4 остаются в вызове 2.

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md` — н/п. Содержимое равно P, где станционная обвязка сверена с `ops/server/README.md` §STEND-AVTO (вызов 2) — соответствует. Неточность README из совета С1 сохраняется как совет.

СВЕРКА-АРХИТЕКТУРЫ: дифф P→O по предмету пуст. Размещение (ops/server/stend и fixture-семья), зависимости, писатели и операции не изменились. `bindings.json` не затронут, долг не расширен, diff модели отсутствует, L2/L3 нет.

ПРОВОДКА: guard `fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh` — барьер этого предмета: клетки исполняют ops/server/stend, а мутант маски их краснит (п.3). В CI guard подключён шагом `check:stend-avto-254-family-selftest` с полным `--repo .` (`registry/ci-steps.tsv` на O, коммит a3cab4f69).

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Reviewer254z`, rc 0:

```
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer254z	a3cab4f69375ce26d9cc387635ead30a8baeb985
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer254z	a3cab4f69375ce26d9cc387635ead30a8baeb985
```

План anthropic/claude-opus-5-5, факт совпадает.

## Итог

accept. Accept ревьюера вызова 2 перепривязан к OBJECT a3cab4f69375ce26d9cc387635ead30a8baeb985 — потомку заморозки f59d29f33. Содержимое предмета идентично 15d680ef1, батареи зелёные, мутант Б1 красный, зоны и атомарность соблюдены. Нового нарушения нет.
