accept
OBJECT=3e667fe34619fc0d111df89b553bf28cf5001fc3
СУД: repo=dev-harness; предмет=257; фаза=реализация v1 (дельта Ф-1); роль=reviewer; вызов=2; сессия=Reviewer257b; модель-план=audit → @opus (config/agent_models.json roles.reviewer=audit, фолбек @gpt-sol); модель-факт=anthropic/claude-opus-5-5 (models_actual --bind, allowed); SHA=3e667fe34619fc0d111df89b553bf28cf5001fc3; предыдущий=verdicts/review/contracts-257-impl-v1-vyzov1.md (FAIL, OBJECT 4d61e0b06784706f6a8dce8db8cbc8bac9fa351e)

# Вердикт reviewer: 257 STEND-AGENT, дельта исправления Ф-1, вызов 2 (адресный, норма 246)

Итог: **accept**. Ф-1 вызова 1 (И7, К-13) закрыта на обоих швах. Это HTTP-шов live (sign-in/create/submit/listTurns)
и файловый шов prepare (`service.env`). Мои репро вызова 1 на OBJECT дают одну закрытую строку и пустой stderr.
Те же репро на прежнем production 4d61e0b06 по-прежнему дают трейсбек. 43 собственные дополнительные формы
совпали с ожиданием все (43/43). Перехват `main()` не расширен, подгонки под клетки нет. Зона дельты чистая.
Все регрессии зелёные с числами вызова 2. Блокирующих находок нет. Остатки Р-4/Р-5 и мои О-1…О-6 идут с ловцами.

Область вызова — адресная, только дельта `4d61e0b06..3e667fe34` (норма 246). Зона, авторы, проводка, B4, AGENT-HOST
и adapter проверены в вызове 1 и дельтой не тронуты. Здесь повторно они не проверялись, кроме регрессных дверей ниже.

Среда: копия `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tb3304f718/m`.
Исходный HEAD = 6435e249a (≠ OBJECT): origin не было, добавлен `ssh://git@github.com/a3ka/dev-harness.git`,
выполнены `git fetch origin refs/heads/wip/257/reviewer` и `git checkout -B wip/257/reviewer FETCH_HEAD`, после чего
HEAD = 3e667fe34619fc0d111df89b553bf28cf5001fc3. Тег `frozen/contracts/257/1` локально и на origin
(`git ls-remote`) разрешается в один коммит b9c0eff7ed070809bc448f556a85444147747fb3. Fetch тега дал
«would clobber», значит локальный тег уже был, и он совпадает. origin/main = 6435e249a.
`bash scripts/pre_judge.sh setup --repo <копия> --object 3e667fe34… --subject 257 --role reviewer` → rc0
(JUDGE_SCRATCH=<копия>/tmp/j, JUDGE_BRANCH=wip/257/reviewer). Тяжёлые прогоны шли последовательно, по одному,
каждый с `TMPDIR=$(mktemp -d)`, `PYTHONDONTWRITEBYTECODE=1` и `VALIDATE_STD_SHELLCHECK=…/0.11.0/shellcheck`.

## 1. Ф-1 закрыта — сырой вывод

Репро вызова 1 перезапущены байт-в-байт по тексту из вердикта 1. `repro_i7.py` — дословно,
`repro_i7_service_env.py` — по сохранённым ключевым строкам того же устройства.

```
$ python3 -B tmp/j/repro_i7.py .                       # OBJECT 3e667fe34, rc=0
CASE turns-top-array rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_lines=0 stderr_last=[]
CASE turns-null-item rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_lines=0 stderr_last=[]
CASE turns-string-items rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_lines=0 stderr_last=[]
CASE turns-null-body rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_lines=0 stderr_last=[]
CASE signin-null-body rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_lines=0 stderr_last=[]
CASE honest rc=0 stdout='MEASURED: AI_REPLY\n' stderr_lines=0 stderr_last=[]
$ python3 -B tmp/j/repro_i7_service_env.py .           # rc=0
CASE service-env-honest rc=0 stdout='AGENT: PREPARED\n' stderr_lines=0 stderr_last=[]
CASE service-env-empty rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_lines=0 stderr_last=[]
```

Контроль различимости. Тот же `repro_i7.py` против прежнего production (`git show 4d61e0b06:…/stend_agent.py` →
`tmp/j/old/`, рядом schema и stand-entry) даёт прежние 4× `AttributeError`, stderr_lines=14.
Значит, репро меряет именно дефект, а не стенд.

Собственные дополнительные формы — `tmp/j/repro_i7_ext.py`, настоящий `__main__` в отдельном процессе.
Подмена — только `cases.World` HTTP/process и часы. Честные заголовки ответа (ETag) сохранены. Проверяются:
точный stdout ∈ алфавит И7, stderr 0 байт, rc, отсутствие в stdout/stderr пароля/сессии/маркера мира,
факт достижения шва. На честных и около-честных путях ещё и `world.errors` пуст. Сырой вывод, rc=0:

```
CASE live-honest rc=0 stdout='MEASURED: AI_REPLY\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE signin-token-empty rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE signin-token-int rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE signin-token-bool rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE signin-token-null rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE signin-token-list rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE signin-token-object rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE signin-empty-object rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE signin-raw-deep rc=1 stdout='RED: CHAT_FAILED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE signin-raw-bigint rc=1 stdout='RED: CHAT_FAILED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE signin-raw-nan rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-id-empty rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-id-int rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-id-bool rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-id-null rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-gen-bool rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-gen-float rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-gen-string rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-gen-empty-string rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-gen-missing rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-gen-null rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-honest-shape rc=0 stdout='MEASURED: AI_REPLY\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE create-id-long rc=1 stdout='RED: CHAT_FAILED\n' stderr_bytes=0 leak=False reached=True obs_errors=['UNEXPECTED_HTTP_OPERATION'] OK
CASE submit-id-empty rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE submit-id-int rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE submit-id-bool rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE submit-missing-id rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE submit-foreign-id rc=1 stdout='RED: LLM_FAILED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE turns-empty-object rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE turns-items-object rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE turns-items-null rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE turns-items-empty rc=1 stdout='RED: LLM_FAILED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE turns-item-weird-fields rc=1 stdout='RED: LLM_FAILED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE turns-long-body rc=1 stdout='RED: LLM_FAILED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE turns-raw-deep rc=1 stdout='RED: CHAT_FAILED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE prepare-honest rc=0 stdout='AGENT: PREPARED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE service-other-key rc=0 stdout='AGENT: PREPARED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE service-newline rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE service-equals-only rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE service-double-equals rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE service-binary rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE service-directory rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
CASE service-long rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_bytes=0 leak=False reached=True obs_errors=[] OK
EXT_CASES 43 MISMATCHES 0
```

Пояснения к формам:
- «Очень длинное тело»: id 10 МБ, токен service.env 10 МБ, 100 000 элементов items.
- `raw-deep`: 200 000 открывающих скобок, RecursionError внутри `http()` → CHAT_FAILED.
- `raw-bigint`: 5000 цифр, ValueError лимита int → CHAT_FAILED.
- `create-id-long` и `submit-foreign-id` закрываются через несовпадение адреса/операции в мире.
- `service-other-key` подтверждает наблюдение адверсария: имя ключа не сверяется, значение валидно, утечки нет.

Те же 43 формы против прежнего production 4d61e0b06: 13 расхождений. Среди них `service-newline` даёт трейсбек
(stderr 1183 байта), `signin-token-empty` и `create-gen-*` — ложный `MEASURED: AI_REPLY` rc0 в разрешающем мире.
Ложное «измерено» на прежнем коде возможно лишь в синтетике: мир не отказывает пустому токену и не сверяет тип
generation. Настоящий бэк ответил бы отказом, а `http()` дал бы CHAT_FAILED. Исправленный production закрывает и эти формы.

## 2. Дельта production глазами

`git diff 4d61e0b06..3e667fe34 -- ops/` = `stend_agent.py` +54/−8 и одна строка README.
- `service_credential` (`stend_agent.py:178–181`): `split('=', 1)` и `len(parts) != 2` → `Refusal('FORMAT_CHANGED')`.
  Прежняя проверка `len(token) != 43` сохранена. Пустой файл, файл без `=` и файл без значения закрыты.
- `response_object`/`response_field` (`:422–441`). Не-dict → FORMAT_CHANGED. Для поля — `type(field) is not kind`:
  bool не проходит как int, float не проходит как int. Для `str` дополнительно требуется непустое значение.
  Применены ко всем четырём швам live (`:465`, `:473–475`, `:484`, `:488–490`). Элемент items, не являющийся
  объектом, → FORMAT_CHANGED. `receipt['id']` заменён проверенным `operation`.
- `main()` (`:551–555`): кортеж перехвата НЕ изменён — тот же
  `(OSError, ValueError, KeyError, TypeError, jsonschema.ValidationError)`, добавлен только комментарий.
  BaseException не глотается. Клетки `i7-*-systemexit`/`keyboardinterrupt` зелёные: rc 73/130, stdout пуст.
- Ослабления других швов нет. Честный путь live — тот же порядок вызовов и тех же заголовков:
  `live-honest`, `create-honest-shape`, `i7-live-honest` и 208 прежних клеток зелёные.
- Изменение семантики (совет, О-6): ответ listTurns без ключа `items` раньше означал «пустая страница, ждать до
  таймаута → LLM_FAILED», теперь это сразу `RED: FORMAT_CHANGED`. Оба исхода закрыты. Реальный wire listTurns
  не опубликован (frozen 257/1 §Предмет: «критерий … после его публикации бэком»), обязательство не нарушено.
- Подгонки под клетки нет: grep `fixture|workshop_project|stend_agent_257|I7_DEFECT|i7-|cli_cases|DEFECT` по
  `ops/server/stend` — 0 совпадений. Литералов клеток в production нет. Проверки — по типу формы, а не по значениям.
- README `:1116`: «приватный `passwordFile` профиля агента (0600)». Это соответствует CLI
  (`PRIVATE_FILES`, `:463 c['passwordFile']`) и `profile.schema.json:9,15`. Оговорка «тот же файл, что `secretFile`
  прежней настройки 254» верна по смыслу И6: учётка — тестовый аккаунт 254. Adapter её не материализует,
  поле задаёт оператор в профиле. О-4 вызова 1 закрыт.

## 3. Клетки architect

- Состав: 23 клетки `cli_cases.CASES` = turns 6 + signin 3 + create 2 + submit 2 + service.env 3 + честные 3 +
  сигнальные 4. Плюс 10 стабов `cli_cases.STABS`. Пересчитано дверью `--catalog` (см. п.4) и своей мерой:
  `grep -c '^CASE i7-'` = 23, `grep -c '^BINDING i7-'` = 10.
- Красное до исправления, своя мера: `tmp/j/cli_cells_on.py` прогоняет `cli_cases.check` по произвольному субъекту.
  Прежний production 4d61e0b06 → `CLI_CELLS 23 RED 8`: ровно `BEFORE_RED` (6 turns с `CLI_ATTRIBUTEERROR`,
  2 service с `CLI_INDEXERROR`, плюс `CLI_STDERR_NOT_EMPTY,CLI_CLOSED_OUTPUT`). OBJECT → `CLI_CELLS 23 RED 0`.
  Это совпадает с закоммиченным `evidence-i7.txt` (`CELLS 231 FAILURES 8`, те же восемь строк).
- `verify.py --b4 --before-i7` на ИСПРАВЛЕННОМ OBJECT → **rc1**: `DOOR repo-i7-red RC 0 EXPECTED 1 MATCH False`,
  `B4_AUTHOR_CHECK_FAILURES 1`. Режим по умолчанию → rc0. Полярность двери настоящая.
- `test_verify_b4.py` → rc0, `Ran 7 tests … OK`. Тесты проверяют, что `--before-i7` принимает только наблюдённое
  множество (fixed/extra/missing/duplicate/wrong-diagnosis → 1), а режим по умолчанию требует исправленного продукта.
- SHA256 восьми файлов из `evidence-i7-checks.txt` пересчитаны `sha256sum` в копии. Все 8 совпадают
  (cli_cases dc11675e…, cli_runner e307e39d…, probe fcfee363…, reference 25025ee1…, verify_b4 2d58ae5e…,
  test_verify_b4 b96e3977…, SDACHA d6a6d380…, evidence-i7 e88c47fb…).
- Прежние 208 клеток не ослаблены. `git diff --numstat 4d61e0b06..3e667fe34 -- fixtures/`:
  `cases.py`, `bridge*.py`, `proxy_cases.py`, `host_cases.py` и прочие прежние файлы клеток не тронуты.
  Изменены probe.py (+15/−3), reference.py (+25/−5), verify_b4.py (+28/−7), SDACHA.md (+79/−3).
  - probe.py: только подключение `cli_cases` в ALL_CASES/STABS/run_cells/stabs/catalog.
  - verify_b4.py: взаимоисключающий режим `--before-i7`. Для режима по умолчанию `expected_red = set()`, как раньше.
  - reference.py: эталон получил `DEFECT = globals().get('I7_DEFECT')` и расширенный перехват с мутантными ветвями.
    Прежние мутанты задаются `module.DEFECT = …` (`probe.py:136,149`), все 226 стабов именованно красные.
  - SDACHA.md: удалены 3 строки, это прежние счётчики 208/216, заменены новыми.
- Контракт не менялся: `git diff --name-only origin/main 3e667fe34 -- contracts/` пусто.

## 4. Регрессии (последовательно, соло; сырой итог)

B=`bash fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh`.

| команда | rc | итог |
|---|---|---|
| `$B --repo .` | 0 | `CELLS 231 FAILURES 0`; своя мера `grep '^CELL ' \| awk '{print $3}' \| sort \| uniq -c` → `231 GREEN`; `^CELL i7-` = 23 |
| `$B --model` | 0 | `CELLS 231 FAILURES 0` |
| `$B --stabs` | 0 | `STABS 226 ZHIVYH 0`; своя мера `grep -c 'NAMED_RED True HONEST_NEIGHBOR True$'` = 226; 10 строк `STAB i7-*` все True/True |
| `$B --catalog` | 0 | своя мера `awk '{print $1}' \| sort \| uniq -c` → `231 CASE`, `226 BINDING`, `1 CELLS` |
| `$B --sintaksis` | 0 | `SYNTAX 0` |
| `$B --installation` | 0 | `INSTALL_FILES 18 FAILURES 0` |
| `$B --live` (без config) | 2 | stdout байтово (`od -c`) `NOT_RUN: NEEDS_ENV: AGENT_ENV\n`, stderr 0 байт |
| `python3 -B …/verify.py --b4` | 0 | 10 дверей `MATCH True`; `CELLS 231 NEW 58 STABS 226`; `B4_AUTHOR_CHECK_FAILURES 0` |
| `python3 -B …/verify.py --b4 --before-i7` (на исправленном) | 1 | `DOOR repo-i7-red RC 0 EXPECTED 1 MATCH False`, остальные 9 MATCH True; `I7_EXPECTED_RED 8` — ожидаемая краснота |
| `python3 -B …/test_verify_b4.py` | 0 | `Ran 7 tests … OK` |
| `python3 -B …/context.py` | 0 | — |
| `bash …/hygiene.sh` | 0 | `итог 4/4 классов закрыто` |
| `bash scripts/check_spec_ready.sh . contracts/257-stend-agent.md` | 0 | `OK` |
| `bash scripts/check_provodka.sh --grammar . contracts/257-stend-agent.md` | 0 | — |
| `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo .` | 0 | `CELLS 125 FAILURES 0` |
| `… 254 --installation` | 0 | `INSTALL_FILES 22 CELLS 5 FAILURES 0` |
| `… 254 --stabs` | 0 | `LIVE_ORACLE_STABS 13`, `STABS 44`, `AUTH_STABS 25`, `TUNNEL_STABS 4` — все `ZHIVYH 0`; `PROMOTION_RESULT_CONTROLS 13 STABS 6 FAILURES 0` |
| `bash scripts/gen_ci_steps.sh --check` | 0 | — |
| `python3 -B tmp/j/repro_i7.py .` / `…repro_i7_service_env.py .` / `…repro_i7_ext.py .` | 0/0/0 | п.1 |

После `verify.py --b4`/`--before-i7` в копии выполнены `git checkout -- fixtures/` и
`git clean -fd fixtures/workshop_project/stend_agent_257/`: убраны evidence-b4-after.txt и перезаписанный
evidence-i7.txt. После этого `git status --short` пуст.

Зона дельты (`git diff-tree` каждого коммита):
- 1f3566605 architect — cli_cases.py, cli_runner.py, probe.py, reference.py, test_verify_b4.py, verify_b4.py;
- 4054caf40 architect — SDACHA.md, evidence-i7-checks.txt, evidence-i7.txt (всё в `fixtures/workshop_project/stend_agent_257/`);
- 515791067 implementer — только `ops/server/stend/agent/stend_agent.py`;
- 3e667fe34 implementer — только `ops/server/README.md`.

Чужих зон нет. Нормативные документы не тронуты. Порядок коммитов «красные клетки → исправление» соблюдён.
Каждый коммит ссылается на 257 и Ф-1/И7/О-4, по задаче на коммит.

## 5. Остатки

- **Р-4 → ОСТАТОК (testFinding=residual, Г-5).** Своя мера: мутант `response_field` → `return value.get(name)`
  (`tmp/j/mut/`, production не тронут) даёт на 23 CLI-клетках `CLI_CELLS 23 RED 0`, то есть выживает.
  На моих формах тот же мутант даёт 14 расхождений. Адверсарий показал выживание и на полной батарее.
  Пробел шире пустого `token`: нет ни одной клетки «объект с полем неверного типа» — `token` ''/не-строка,
  `id` ''/не-строка на create/submit, `generation` bool/float/str/null. Честный production эти формы закрывает
  (п.1, 22 формы OK). Значит, это пробел гейта, а не нарушение обязательства production. Ловец architect.
- **Р-5 → ОСТАТОК (эквивалентный мутант).** Без проверки `items` как массива строка/объект/null дают
  итерацию по символам или ключам (не dict → FORMAT_CHANGED) либо TypeError, который закрыт перехватом `main`.
  Наружу выходит та же закрытая строка, то есть мутант эквивалентен на JSON-достижимых значениях.
  Ловец architect, по желанию.
- Р-1/Р-2(а)/Р-2(б)/Р-3 — решения вызова 1 в силе, дельта их не касается (model_proxy.py, `private()` и
  host_manifest не тронуты).
- О-4 вызова 1 закрыт (п.2). О-2 (смещённая причина signin-null через TypeError) снят: теперь отказ формы
  на шве — `Refusal('FORMAT_CHANGED')`. Для формы JSON это правильная причина, для не-JSON — CHAT_FAILED.
- Наблюдение, не остаток. Вне дельты остаются `facts.get` в `engine_audit` (`:157–159`) и цепочка
  `effective.get(...)` в prepare (`:375`). Их вход — вывод `psql` с `json_build_object` своего PG и
  `docker compose config --format json` доверенного хоста. На честных инструментах это всегда объект
  (или пустой вывод → ValueError → закрыто). Не-объект возможен только при подмене хоста/PATH, а это НЕ ЗАЩИЩАЕТ
  «Компрометация доверенных host/root/PATH». Новый полный поиск по норме 246 не открывался.

ОСТАТОК: 257; К-09; architect — клетки «объект с полем неверного типа/пустой строкой» на sign-in/create/submit (Р-4, расширено)
ОСТАТОК: 257; К-09; architect — эквивалентный мутант «items не проверяется как массив» (Р-5, по желанию)
ОСТАТОК: 257; К-13; architect — клетка TLS self-signed upstream (Р-1, из вызова 1)
ОСТАТОК: 257; К-13; architect+implementer — закрытая грамматика `//chat/completions` (Р-2а, из вызова 1)
ОСТАТОК: 257; К-13; implementer — O_NOFOLLOW в private() (Р-2б, недостижим вне доверенного UID/root; из вызова 1)
ОСТАТОК: 257; К-09; architect — эквивалентный мутант native-prefix+standHost (Р-3, из вызова 1)
ОСТАТОК: 257; К-03; architect+consultant — R-1036-ветви без клеток и без записи решения в дереве (О-1, из вызова 1)
ОСТАТОК: 257; К-07; implementer — argv вне грамматики печатает usage в stderr, `--config` не проверяется на абсолютность (О-3, из вызова 1)
ОСТАТОК: 257; К-07; implementer — частота опроса listTurns 10 мс (О-5, из вызова 1)
ОСТАТОК: 257; К-07; implementer — ответ listTurns без `items`: теперь FORMAT_CHANGED вместо ожидания; сверить при публикации wire (О-6, совет)

Строки остатка контракта (контракт 192, ловец reviewer, НЕ ЗАЩИЩАЕТ), только по дельте:
ОСТАТОК: К-13 «Компрометация доверенных host/root/PATH/профиля/image» — не укусил: дельта `stend_agent.py:178–181,422–490`
не расширяет доверие к хосту. Не-объектный вывод psql/compose (`:157`, `:375`) достижим только при подмене доверенного хоста.
ОСТАТОК: К-13 B4 «Граница доказательства — ловец implementer, reviewer, operator --live» — не укусил: Ф-1 закрыта на CLI
(`stend_agent.py:465–490` швы live, `:178–181` service.env), перехват `:551` прежний.

## Паразитная сложность (контракт 050), артефакты дельты

| артефакт | (1) свойство | (2) состояние | (3) файлов на правку | (4) глубина | (5) потребитель | класс |
|---|---|---|---|---|---|---|
| `response_object`/`response_field` | И7: форма ответа на HTTP-шве → закрытая строка | нет | 1 | 2 функции по 3 строки на 4 шва; без флагов | i7-turns/signin/create/submit (`--repo .`, CI) | ESSENTIAL: проще — расширить перехват `main`; это отклонено, т.к. маскирует будущие исключения и нарушает «не глотать BaseException» |
| разбор `service.env` KEY=VALUE | И7: битый собственный файл | нет | 1 | 2 строки | i7-service-* | ESSENTIAL |
| `cli_cases.py` + `cli_runner.py` (семья 23 клеток + 10 стабов) | И7 «на всех исключительных процессных/HTTP швах» на настоящем `__main__` | tmp-каталог клетки, observation.json явен | 2 + probe.py | `check(path,name,folder,defect)` | `--repo .`, `--stabs`, `--catalog` (CI-шаг семьи) | ESSENTIAL: прежние in-process клетки не видят stderr ОС/трейсбек |
| флаг `verify_b4.py --before-i7` + `evidence-i7*.txt` | п.4 роли: красное предъявлено | evidence-файл (явен в выводе) | 1 | +1 взаимоисключающий флаг | авторская дверь/SDACHA; в CI не входит | ESSENTIAL (свидетельство красного до исправления), интерфейс не раздут |
| `reference.py` I7_DEFECT-ветви | стабы i7-* | нет | 1 | глобаль I7_DEFECT через runpy init_globals | `--stabs` | ESSENTIAL |

Блокирующих ACCIDENTAL нет.

СВЕРКА-СТАНДАРТОВ: н/п — AGENTS.md dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`
(grep `CODING-STANDARDS|ARCHITECTURE\.md` по AGENTS.md — 0 совпадений).
СВЕРКА-АРХИТЕКТУРЫ: н/п — контракт «АРХИТЕКТУРА: нет компонента», sourceCanon не объявлен. По дельте: размещение
прежнее (agent/ и семья 257), новых зависимостей нет (stdlib), писатели прежние (тот же `service.env` через
`private()`), операции CLI не добавлены, `bindings.json` не тронут, долг не расширен, диффа модели нет. Расхождения
модели и работы нет, `finding new` не требуется.

Reslop-форма: чекбокс Ф-1 вызова 1 закрыт этим вызовом — [x] Ф-1 (OBJECT 3e667fe34, п.1).
Отдельный `.review/…` не создан: задание разрешает коммитить ровно один файл вердикта.

## NOT_RUN

- `$B --live --config ABS_JSON`: NEEDS_ENV — отдельного стенда нет; дверь без config проверена, rc2.
- Реальные Docker/Compose/PG18, Chromium, Brevo, Cloudflare, OpenRouter, Node TLS/CA, AGENT-HOST.
  Поведение urllib на CR/LF в токене против настоящего сокета: в мире `urlopen` подменён, проверки заголовков
  http.client не исполняются. [INFERENCE] ValueError внутри `http()` → CHAT_FAILED; это видно в коде `:418–419`, не прогнано.
- Установка/enable на станции; суточный ledger (граница, агентом не исполняется).
- `scripts/check_zones.sh` по полной истории (фон >30 мин); `verify.py` без `--b4` (фон check_ceilings).
- CI-run 49941999875 на OBJECT — со слов задания, не проверен (сети к GitHub API нет, `gh` не вызывался).
- Мутации адверсария (а)–(з) не повторялись. Повторена только своя мера Р-4 (мутант `response_field`).
- Полный проход вызова 1 (зона/авторы/проводка/B4/AGENT-HOST/adapter) — не повторялся, дельтой не затронут.

## МОДЕЛЬНЫЙ СЛЕД

`bash scripts/models_actual.sh --tsv --bind --session Reviewer257b` (перед коммитом вердикта), rc0, полностью:

```
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer257b	3e667fe34619fc0d111df89b553bf28cf5001fc3
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer257b	3e667fe34619fc0d111df89b553bf28cf5001fc3
```

Назначение reviewer в `config/agent_models.json`: `roles.reviewer = audit` → `@opus` (фолбек `@gpt-sol`).
Фактическая модель — anthropic/claude-opus-5-5, allowed.
