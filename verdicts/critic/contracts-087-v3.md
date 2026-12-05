accept
OBJECT=023d658833b2c2ba4c911994d358b49793791de4
СУД: repo=dev-harness; предмет=087; фаза=контракт v3; роль=critic; вызов=1; сессия=Crit087; модель-план=config/agent_models.json; SHA=023d658833b2c2ba4c911994d358b49793791de4

Модель-факт: openai-codex/gpt-6.1-terra (контекст сессии); назначение config/agent_models.json: critic → apex-sol → gpt-terra, autoFallback=false. Факт по внешней трассе и запись учёта сверяет оркестратор до материализации; внешняя трасса в задании не приложена. Автор OBJECT — architect, не эта сессия.

## Результат

Блокирующих нарушений контракта не установлено. Проверены дельта к 087/2, И-3, приёмка, риск, зоны, неизменность остальных инвариантов по diff и frozen 071/3 И8 (локальный API-шов сохраняется); текущий production намеренно ещё не исправлен. Тело коммита содержит РАЗРЕШИЛ-ВЛАДЕЛЕЦ. Привязка стабов к входам — в коде батареи, не в прозе контракта. Эффективная станционная policy: testFinding=residual.

СОВЕТ contracts/087-ci-b-klassy-izmenenij-hesh-koda.md:135-139 — остаток теста для architect: батарея не различает предикат, принимающий слева приписанный к точному имени текст. В одноразовом клоне с отдельным .git заменено существующее сравнение модели `u.hostname == 'api.github.com'` на `u.hostname.endswith('api.github.com')`. Вход — явно установленный CI_KLASS_API `https://evilapi.github.com/repos/toy/repo`, предусмотренный И-3 как иная база. Команда `bash fixtures/ci_b_087/red_ci_b_087.sh --tokens <клон-мутант>` rc 0:
```
ИТОГ 087: клеток ok=20 КРАСНО=0; стаб-пак: поймано 5/5 (subject)
```
Полная команда `TMPDIR="$PWD/tmp/j" bash fixtures/ci_b_087/red_ci_b_087.sh "$PWD/tmp/j/mutant"` rc 0:
```
ИТОГ 087: клеток ok=130 КРАСНО=0; стаб-пак: поймано 36/36 (subject)
```
Адресная проба того же мутанта с изменённой только строкой входа `_token_probe.py` и ожидаемым отсутствием Authorization: `python3 tmp/j/attack.py` rc 0 оболочки, вывод:
```
evilapi.github.com probe rc=1
token:suffix: AUTHORIZATION_BOUNDARY
```
Это слабость батареи, не установленный дефект честной модели: station policy `testFinding=residual` направляет её architect, не в FAIL; ловец — architect и adversary/reviewer реализации. Новая production-реализация ещё не предъявлена.

## Исполненные команды

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 023d658833b2c2ba4c911994d358b49793791de4 --subject 087 --role critic` → rc 0.
- `SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/087-ci-b-klassy-izmenenij-hesh-koda.md --run` → rc 0: `СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=4)`.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/087-ci-b-klassy-izmenenij-hesh-koda.md` → rc 0, `OK`.
- `bash fixtures/ci_b_087/red_ci_b_087.sh --model` → rc 0: `ИТОГ 087: клеток ok=130 КРАСНО=0; стаб-пак: поймано 36/36 (model)`; отдельного --stabs нет, стабы запускаются внутри --model.
- `bash fixtures/ci_b_087/red_ci_b_087.sh --tokens` на текущем production → rc 1: `ИТОГ 087: клеток ok=7 КРАСНО=13; стаб-пак: поймано 5/5 (subject)`; в том числе `AUTHORIZATION_BOUNDARY`, `AUTHORIZATION_TO_OTHER_ORIGIN`. Авторский красный контроль подтверждён.
- `git show frozen/contracts/071/3^{commit}:contracts/071-predpolet-gitw-push-main.md` → rc 0; `git diff 3f78f343d 023d65883` для контракта и модели → rc 0.

Не проверены живые GitHub/CI, настоящий секрет, послеимплементационные А6–А8 и не написанные отдельно собственные мутации иных типов; авторские стабы token-any, token-suffix, token-http, token-never и token-redirect реально исполнены в --model и --tokens. API-проба использует синтетический токен, заголовок и отдельные реальные HTTP-серверы для loopback/redirect.

## Карта классов

К-01: чисто — сдаточный лист rc 0; precision-gate rc 0.
К-02: чисто — вход R-0569/V-0157 из задания, diff контракта И-3.
К-03: чисто — frozen 087/2 и 071/3 И8; git show rc 0.
К-04: чисто — зоны контракта и diff: production не изменён.
К-05: чисто — приёмка А3/А4/А9 содержит команды и rc.
К-06: чисто — вход loopback-net/json/api в _token_probe.py, --model rc 0.
К-07: чисто — --model rc 0; адресная --tokens на production rc 1 ожидаемо.
К-08: чисто — --model rc 0; остаток теста на prefix-host описан выше, policy residual.
К-09: чисто — входы BASES в _token_probe.py; остаток prefix-host выше, policy residual.
К-10: чисто — вход _token_probe.py: rc, stdout, заголовки и запрос Location.
К-11: чисто — вход _token_probe.py: литеральные ожидания до вызова субъекта.
К-12: чисто — модель urllib.parse; проверка эффекта curl и HTTP-наблюдатель.
К-13: чисто — вход синтетического токена, отрицательные и положительные базы.
К-14: чисто — входы canonical, port443, case, empty-token; --model rc 0.
К-15: чисто — --model 130 клеток/36 стабов и production --tokens 7/13/5 совпадают со сдачей.
К-16: чисто — класс безопасность и раздел Модель угроз, вход И-3.
К-17: н/п — архитектурная схема и writers данной дельтой не меняются.
