accept
OBJECT=a3cab4f69375ce26d9cc387635ead30a8baeb985
СУД: repo=dev-harness; предмет=254; фаза=реализация v4; роль=adversary; вызов=4 (перепривязка к потомку заморозки, норма 246); сессия=Adversary254y; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=a3cab4f69375ce26d9cc387635ead30a8baeb985; предыдущий=verdicts/adversary/contracts-254-impl-v4-vyzov3.md (accept на 15d680ef190675e65b9e3c3ebd79f19c556513d8)

## Область и идентичность

Процедурная перепривязка прежнего accept, не новый полный поиск и не live-приёмка. Изначально копия была в detached HEAD 846da2b58, а не на заявленном OBJECT; чистое дерево переключено `git switch wip/254/adversary`, rc 0, HEAD стал a3cab4f69375ce26d9cc387635ead30a8baeb985.

- `git diff 15d680ef190675e65b9e3c3ebd79f19c556513d8 a3cab4f69375ce26d9cc387635ead30a8baeb985 -- ops/server/stend ops/server/user/stend-avto ops/server/install.sh ops/server/README.md fixtures/workshop_project/stend_avto_254 contracts/254-stend-avto.md` — rc 0, вывод пуст.
- `git merge-base --is-ancestor 'frozen/contracts/254/4^{commit}' a3cab4f69375ce26d9cc387635ead30a8baeb985` — rc 0.
- `git diff 'frozen/contracts/254/4^{commit}' a3cab4f69375ce26d9cc387635ead30a8baeb985 -- contracts/254-stend-avto.md` — rc 0, вывод пуст.
- `git log --format='%h %an|%cn %s' a3cab4f69375ce26d9cc387635ead30a8baeb985~3..a3cab4f69375ce26d9cc387635ead30a8baeb985` — rc 0: a3cab4f69 orchestrator|orchestrator, 495ce5532 architect|architect, b4edec69b implementer|implementer. `git show --format=fuller --stat b4edec69b 495ce5532 a3cab4f69` rc 0: соответственно ops/server, fixtures/workshop_project/stend_avto_254 и registry/ci-steps.tsv; области соответствуют ЗОНА frozen-контракта. `git diff --name-status a3cab4f69375ce26d9cc387635ead30a8baeb985 846da2b58a3fd58a742671fdf5229f2739fb0264` rc 0: добавлены только прежние вердикты adversary и reviewer.

## Целевые проверки

B = `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh`. Перед каждым тяжёлым прогоном свежий системный `TMPDIR=$(mktemp -d)` и `PYTHONDONTWRITEBYTECODE=1`.

| Команда | rc | Наблюдение |
|---|---:|---|
| `B --repo .` | 0 | CELLS 125 FAILURES 0; tunnel-token-other-read, other-write, mode-matrix, mode-parity и robot-cleanup-* GREEN |
| `B --installation` | 0 | INSTALL_FILES 18 CELLS 5 FAILURES 0 |
| `B --stabs` | 0 | STABS 44 ZHIVYH 0; AUTH_STABS 25 ZHIVYH 0; TUNNEL_STABS 4 ZHIVYH 0; честные соседи зелёные |
| `B --catalog` | 0 | CELLS 125 STABS 44; TUNNEL_MODES 512 DOMAIN 0000..0777 MASK 0077 |
| `B --sintaksis` с `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck` | 0 | SYNTAX 0 |
| `python3 -B fixtures/workshop_project/stend_avto_254/context.py` | 0 | FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0 |
| `bash scripts/check_spec_ready.sh . contracts/254-stend-avto.md` | 0 | OK |
| `bash scripts/check_provodka.sh --grammar . contracts/254-stend-avto.md` | 0 | пусто |
| `bash scripts/check_threat_model.sh . contracts/254-stend-avto.md` | 0 | секция валидна: ЗАЩИЩАЕТ 3, НЕ ЗАЩИЩАЕТ 5 |

Для Б1 отдельно ослаблена в собственной копии маска tunnel с `8#$mode & 8#077` до `8#$mode & 8#022`, затем `B --repo . --case tunnel-token-other-read` rc 1: `CELL tunnel-token-other-read RED TUNNEL_TOKEN_MODE_0604_NEEDS_ENV_REQUIRED,TUNNEL_TOKEN_MODE_0604_CLOUDFLARED_STARTED,TUNNEL_TOKEN_MODE_0640_NEEDS_ENV_REQUIRED,TUNNEL_TOKEN_MODE_0640_CLOUDFLARED_STARTED,TUNNEL_TOKEN_MODE_0644_NEEDS_ENV_REQUIRED,TUNNEL_TOKEN_MODE_0644_CLOUDFLARED_STARTED`, `CELLS 1 FAILURES 1`. Честная реализация до мутации дала эту клетку GREEN в `B --repo .`; честный сосед в tunnel-стабах тоже зелёный. Мутация отменена `git checkout -- .` rc 0. На первой попытке записи мутации guard Н-85 отказал из-за отсутствия явного cwd; та же операция с абсолютным cwd своей копии прошла rc 0.

И10/R-1000: целевые robot-cleanup клетки зелёные, включая частичное переключение, сохранение первичной ошибки и закрытую диагностику; соответствующие auth-стабы пойманы. Предыдущий независимый суд и его подробные пробы не выдаются за новые прогоны.

## Принятые остатки

Прежние остатки не переоткрываются в процедурной перепривязке; наблюдения ниже относятся к прежнему суду, кроме названных выше прогонов:

- ОСТАТОК: К-08 — не укусил в прежнем суде: secretFile/preflight/verify-install; ловец reviewer/architect, live. `B --installation`, rc 0.
- ОСТАТОК: К-08 — не-opt-in install: ранее не обнаружен; установка и enable на станции не проводились; ловец reviewer/оператор.
- ОСТАТОК: К-08 — image_closure следует host-symlink; реальный checkout не измерен, ловец live. `B --stabs` rc 0, IMAGE_CLOSURE_FAILURES 0 не является live-доказательством.
- ОСТАТОК: К-13 — argv браузера не укусил в прежнем суде; ловец оператор на live.
- ОСТАТОК: К-16 — двойной отказ публикации и возврата provider остаётся границей, ловцы live/консультант/оператор. `B --repo .` rc 0; настоящий внешний отказ не моделировался.
- ОСТАТОК: К-10 — повтор seed на реальной БД, публичное подтверждение и возврат provider требуют live; ловец оператор до enable.
- ОСТАТОК: С1–С3 прежнего reviewer: доставка вторичной диагностики оператору, symlink token, бюджеты таймаутов; прежние советы приняты, повторного самостоятельного исследования нет, ловцы architect/оператор/live.

## NOT_RUN и модель

`B --live` без конфигурации вызван, rc 2 `UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT`: это не live-приёмка. NOT_RUN: установка/включение на станции, реальные Docker/PG/Chromium/Brevo/Cloudflare, полноценный live с согласованным config и полный новый поиск.

`bash scripts/models_actual.sh --tsv --bind --session Adversary254y` rc 0, две одинаковые строки: `adversary openai-codex/gpt-6.1-terra allowed Adversary254y 99bb3dacb87362f148b6b279e7dd627c952611da`. Последний идентификатор приведён без подмены на OBJECT.
