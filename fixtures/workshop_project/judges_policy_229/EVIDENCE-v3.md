# 229 v3 — фактические предъявления 08.12.2026

PWD: /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t21acba8b6/m
Ветка: wip/229/architect-f. База загружена ровно предписанным fetch 229f.bundle → arch-main и switch. Первый кодовый коммит: 92052c103; затем исправлены форма SDACHA, предреализационное множество красных клеток и дополнена совместимость/грамматика контракта. Указанные ниже финальные прогоны — на этом рабочем дереве перед коммитом настоящего evidence, не на одном лишь 92052c103. Production, общий конфиг, роли, CI, живой учёт и живой допуск 090 не менялись; push не выполнялся.

## Команды и наблюдения

W = bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh.
Окружение: TMPDIR=<PWD>/tmp/j; VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck; GIT_AUTHOR_*/GIT_COMMITTER_* сняты; для листа SDACHA_TIMEOUT_SEK=1500 и SDACHA_BUDZHET_SEK=3000.

| Команда | rc | Наблюдение |
| --- | --- | --- |
| python3 -B fixtures/workshop_project/judges_policy_229/build.py | 0 | CARRIERS 65 STABS 51 LINKS 71 |
| W --model --case grant-interruption | 0 | Один START, повтор отказан, история неизменна |
| W --repo . (через production_red_v3.py до исправления его census) | 1 | KLETKI 156 KRASNYH 7; все прежние клетки зелёные; точные новые красные ниже |
| W --catalog | 0 | KLETKI 156 STABY 51 SVJAZI 71 |
| W --sintaksis | 0 | SINTAKSIS 0 |
| python3 -B fixtures/workshop_project/judges_policy_229/context.py | 0 | FROZEN 222 BLOBS 221 OVERLAPS 150 MISSING 0 |
| bash scripts/check_precision_gate.sh . contracts/229-g1-g9-judges-policy.md | 0 | OK; область доступных frozen-тегов оговорена ниже |
| bash scripts/check_spec_ready.sh . contracts/229-g1-g9-judges-policy.md | 0 | OK |
| bash scripts/check_ceilings.sh . | 0 | 13 персон, 1 файл правил, 228 черновиков; потолки в порядке |
| bash scripts/check_provodka.sh . contracts/229-g1-g9-judges-policy.md | 0 | Без диагностики отказа |
| bash scripts/check_sdacha.sh . contracts/229-g1-g9-judges-policy.md --run | 0 | СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=2); 1895.49 с |
| SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/229-g1-g9-judges-policy.md | 0 | КРИТИК: дверь зелёная; 31.73 с |

Успешный полный check_sdacha действительно исполнил W --model, W --stabs, предреализационный adapter полного W --repo ., --catalog, --sintaksis, context, precision, spec-ready, ceilings, provodka, profile-seed, consumers и две дельта-команды. У каждой листовой команды фактический rc 0 (иначе дверь останавливается). Модель и все адресные stab-связи, таким образом, зелёные; это не утверждение о зелёном production. Исходные stdout/stderr листовых команд сама дверь выбрасывает: вывод модели/стабов не цитируется как сохранённый сырой лог. Отдельный сырой production-прогон установил:

```text
grant-interruption KRASNO RC 1!=0 ... OBJECT_UZHE_SUZHEN: ARBITRATION_REQUIRED
grant-environment KRASNO RC 1!=0 ... OBJECT_UZHE_SUZHEN: ARBITRATION_REQUIRED
grant-stop KRASNO RC 1!=0 ... OBJECT_UZHE_SUZHEN: BUDGET_EXHAUSTED
grant-second-use KRASNO RC 1!=0 ... OBJECT_UZHE_SUZHEN: ARBITRATION_REQUIRED
grant-replayed-row KRASNO RC 1!=0 ... OBJECT_UZHE_SUZHEN: ARBITRATION_REQUIRED
grant-future-refs KRASNO RC 1!=0 ... OBJECT_UZHE_SUZHEN: ARBITRATION_REQUIRED
grant-content-repeat KRASNO RC 0!=1 'PUSCHEM Extra229 dev-harness/141 (sudja/critic)\n' ''
KLETKI 156 KRASNYH 7
PRODUCTION_RC 1 NEW_RED 7
```

Многоточия в этом сокращённом предъявлении опускают динамические Git SHA, не означают побайтового сырого лога. Последняя красная — реальное прежнее чтение технического kind как обычной D11-SANKCIJA; модель исключает только этот kind и сохраняет старые содержательные санкции. Исправлен только census адаптера, не ожидание негативной клетки и не обязательство.

## Граница frozen-сверки

В копии непосредственно прочитаны frozen/229/2 и frozen/244/1 (проводки/зоны), арбитраж 090 на 6f8b0c552 целиком. Запрос for-each-ref вернул frozen/contracts/128/1 и frozen/contracts/244/1, но не frozen/contracts/245/* и не 128/2. Рабочий 245 — затравка. Поэтому context/precision rc 0 доказывают совместимость только доступной выборки, не отсутствующих версий. Main запрошен о bundle с недостающими тегами. Штатный gitw ls-remote origin отказал rc 128: fatal: 'origin' does not appear to be a git repository; fatal: Could not read from remote repository. Маршрут и remote не менялись. Пересечения с реально прочитанным 244 объявлены; несуществующие блобы не выдаются за прочитанные.

## Что не исполнялось

Новый --sudit/START на станции, запись допуска для реального 090, rollout, production-реализация, CI-доставка и paid judges не выполнялись. Подлинность человеческого слова не выводится из author: защищённая публикация плюс cognitive-only сверка ownerDecision reviewer-ом/владельцем; компрометация публикационного канала/локальных refs остаётся за границей модели угроз.
