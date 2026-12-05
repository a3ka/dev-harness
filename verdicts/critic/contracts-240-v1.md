FAIL
OBJECT=a135bd3b4cad37233bb73e2585dde8a8888e412c
СУД: repo=dev-harness; предмет=240; фаза=контракт v1; роль=critic; вызов=1; сессия=Crit240b; модель-план=config/agent_models.json; SHA=a135bd3b4cad37233bb73e2585dde8a8888e412c

БЛОКИРУЕТ contracts/240-token-api-vne-argv.md:18,37-39,90 — новое ограничение противоречит сохранённому frozen-обязательству 087/2.
КЛАСС: К-03
ОБЯЗАТЕЛЬСТВО: frozen/contracts/087/2, И-3: `dokaz` выбирает базу `CI_KLASS_API`, при заданном `GITHUB_TOKEN` отправляет его заголовком; найденный подходящий артефакт даёт `dokaz <head_sha>`, rc 0. Кандидат утверждает сохранение этих обещаний и отсутствие разрешения на изменение frozen.
СОСТОЯНИЕ: поддерживаемый вход — действительный Git-мир с артефактом и `CI_KLASS_API=http://127.0.0.1:<port>/repos/toy/subject`, непустой синтетический `GITHUB_TOKEN`; API отвечает подходящим JSON. Источник механизма — существующая операция формирования curl-запроса и Authorization в `scripts/ci_klass.sh:175-180`, а также безусловная формулировка frozen И-3. Кандидат заменяет её отказом до сети для любого foreign origin с токеном; снятие токена не сохраняет этот вход.
НАБЛЮДЕНИЕ: на этом входе frozen требует запрос с заголовком и rc 0 при подходящем ответе; И3/И4 кандидата требуют TOKEN_API_HOST до запуска curl и не допускают успех. Команда чтения источника `git show 'frozen/contracts/087/2^{commit}:contracts/087-ci-b-klassy-izmenenij-hesh-koda.md'`, rc 0, дословно: «База API — `CI_KLASS_API`, иначе `GITHUB_REPOSITORY` (+`GITHUB_API_URL`), иначе origin github-формы; `GITHUB_TOKEN`, если задан, — заголовком.» Норма не ограничивает этот шов tokenless-входами. Применение allowlist не только меняет транспорт: оно сужает прежнее поведение. Необходимо согласовать противоречие полномочным маршрутом, сохранив заявленную безопасность и явно разрешив изменение frozen-обязательства; судья не выбирает разрешённый риск за владельца.

СОВЕТ contracts/240-token-api-vne-argv.md:41,65 — ОСТАТОК теста, ловец architect/reviewer: в одноразовом клоне удалена существующая операция `--proto-redir =https` из второго curl честной fixture-модели. `bash fixtures/workshop_project/token_api_240/red_token_api_240.sh --model` вернул rc 0, `КЛЕТКИ 30 КРАСНЫХ 0`: текущие redirect-клетки не предъявляют HTTPS→HTTPS→HTTP цепь. Это не утверждение о production (его ещё нет); по judges.policy.testFinding=residual замечание к проверке не является дополнительным FAIL. Исходный вход — явно заявленные И5 редиректы только HTTPS; различающая операция — удалённый curl-ограничитель. Остаётся проверить честного соседа с цепью HTTPS и конечный HTTP-отказ на настоящем curl.

## Свидетельства

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object a135bd3b4cad37233bb73e2585dde8a8888e412c --subject 240 --role critic`: rc 0; OBJECT и ветка совпали.
- `SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/240-token-api-vne-argv.md --run`: rc 0, `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=0)`; двери включают model, stabs, repo-red и форму.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/240-token-api-vne-argv.md`: rc 0, `OK`.
- `git show frozen/contracts/071/3^{commit}:contracts/071-predpolet-gitw-push-main.md` и аналогичная команда 087/2: rc 0; проверены живые соседние обязательства, не только source.json.
- Мутация выполнена только в одноразовом clone со своим .git под `tmp/j/attack`; команда model и сырой итог приведены выше. Другие собственные мутации и полная проверка произвольных цепей редиректов не выполнены.
- Ветка и OBJECT сверены с `origin/wip/240/architect`; fetch rc 0. `config/judges-policy.json`: criticCalls=2, testFinding=residual. Предыдущий Crit240a — БЛОК-СРЕДЫ, не содержательный вызов; подробная запись и независимость фактических моделей требуют сверки оркестратором по trace.

## Карта классов

К-01: чисто — сдаточный лист rc 0; precision-gate rc 0.
К-02: чисто — вход контекста R-0160/R-0538 и предмет, sourceCanon не объявлен.
К-03: блок — противоречие frozen 087/2 выше.
К-04: чисто — вход зоны contracts/240:82-84 и выборочная сверка frozen 071/087.
К-05: чисто — вход contracts/240:61-73 и двери листа сдачи.
К-06: чисто — вход probe.py:527-553 и сдаточный лист rc 0.
К-07: чисто — вход --model в листе сдачи, реальный curl и CLI в probe.py.
К-08: чисто — --stabs rc 0; цепь редиректов отдельно названа остатком.
К-09: чисто — вход probe.py DIRECT и SEAMS; цепь редиректов отдельно названа остатком.
К-10: чисто — вход probe.py:405-458, независимые wire/argv и эффекты.
К-11: чисто — вход probe.py:277-281 и Witness, ожидания до вызова.
К-12: чисто — вход model_transport.py: urllib.parse и реальный curl.
К-13: чисто — вход probe.py:414-430, сравнение stdout/stderr транспорта.
К-14: чисто — вход origin-equivalent и tokenless-seam в probe.py.
К-15: чисто — вход catalog и лист сдачи: 30 клеток и 14 мутаций.
К-16: чисто — вход contracts/240:5,45-57, риск и явно названная граница.
К-17: н/п — станционный транспорт, продуктовая модель 188 не объявлена.

## Дополнительные прогоны

`bash fixtures/workshop_project/token_api_240/red_token_api_240.sh --stabs` rc 0: исходный вывод по существу: ПОЙМАН legacy-gate, legacy-writer, legacy-diag, legacy-logs, legacy-klass, legacy-compare, legacy-arch, legacy-preflight, argv — ARGV_LEAK; no-auth, wrong-token, redirect-auth — WIRE_AUTH; any-host — POLICY_EXEC на пяти входах; no-seam — ROUTE_NOT_REACHED. Все заявленные соседи зелёные; `МУТАЦИИ 14 КРАСНЫХ 0`.

`bash .../red_token_api_240.sh --model --case preflight-seam` rc 0: `ЗЕЛЕНО preflight-seam наблюдено subject_rc=0`, `КЛЕТКИ 1 КРАСНЫХ 0`; `bash .../red_token_api_240.sh --model --case future-refs` rc 0: `ЗЕЛЕНО future-refs наблюдено subject_rc=0`, `КЛЕТКИ 1 КРАСНЫХ 0`. Они используют отдельные миры; добавление тегов в неизменный мир и сосед с равной creatordate отдельно не проверены, это не доказательство полного требования 237.
