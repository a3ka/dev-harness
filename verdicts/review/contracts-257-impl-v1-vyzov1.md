FAIL
OBJECT=4d61e0b06784706f6a8dce8db8cbc8bac9fa351e
СУД: repo=dev-harness; предмет=257; фаза=реализация v1; роль=reviewer; вызов=1; сессия=Reviewer257; модель-план=audit → @opus (config/agent_models.json roles.reviewer=audit); модель-факт=anthropic/claude-opus-5-5 (models_actual --bind, allowed); SHA=4d61e0b06784706f6a8dce8db8cbc8bac9fa351e; предыдущий=нет

# Вердикт reviewer: 257 STEND-AGENT, реализация v1, вызов 1

Итог: **FAIL**. Одна блокирующая находка — Ф-1, production `stend_agent.py`, И7 (К-13).
Её воспроизводит команда ниже на достижимом состоянии HTTP-шва live. Всё остальное
(зона, авторы, двери, CI-проводка, B4-переходник, поставка AGENT-HOST, adapter opt-in)
проверено и без блоков; остатки Р-1…Р-3 адверсария и мои О-1…О-4 идут с ловцами.

Среда: копия `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tbe32448c4/m`.
Исходный HEAD = 6435e249a (≠ OBJECT): origin не было, добавлен
`ssh://git@github.com/a3ka/dev-harness.git`, выполнены `git fetch origin refs/heads/wip/257/reviewer` и
`git checkout -B wip/257/reviewer FETCH_HEAD`, после чего HEAD = 4d61e0b06784706f6a8dce8db8cbc8bac9fa351e.
Тег `frozen/contracts/257/1` локальный и удалённый указывают на один коммит
b9c0eff7ed070809bc448f556a85444147747fb3 (тег-объект 397d7176…). origin/main = 6435e249a.
Оба коммита — предки OBJECT (`merge-base --is-ancestor` rc0).
`bash scripts/pre_judge.sh setup --repo <копия> --object 4d61e0b06… --subject 257 --role reviewer` → rc0
(JUDGE_SCRATCH=<копия>/tmp/j, JUDGE_BRANCH=wip/257/reviewer). Все тяжёлые прогоны шли последовательно, по одному,
с `TMPDIR=$(mktemp -d)`, `PYTHONDONTWRITEBYTECODE=1` и `VALIDATE_STD_SHELLCHECK=…/0.11.0/shellcheck`.

## Ф-1 (БЛОК) — И7: на HTTP-шве live и файловом шве prepare исключения выходят трейсбеком

- [ ] **Ф-1.** Обязательство frozen 257/1, И7: «Наружный stdout — ровно одна из строк … stderr пуст.
  Ни … repr/cause/traceback исключений … не выводятся. Проверка: B --model/--repo . на всех
  исключительных процессных/HTTP швах». Модель угроз, ЗАЩИЩАЕТ: «запрет внешнего stderr/argv/исключений наружу».
  Нарушение — `ops/server/stend/agent/stend_agent.py:514`. `main()` закрывает только
  `(OSError, ValueError, KeyError, TypeError, jsonschema.ValidationError)`. Любой другой тип исключения
  на достижимом входе уходит наружу трейсбеком: stdout пуст, в stderr 14–17 строк, rc=1.
  - (а) HTTP-шов live, `stend_agent.py:453–454`: `page.get('items', [])` / `turn.get(...)`. Бэк кандидата
    отвечает 200 с валидным JSON, который не является объектом (`[]`, `null`) или содержит не-объект
    в `items` (`[null]`, `"x"`). Возникает AttributeError, и он не перехвачен. Состояние достижимо: listTurns
    wire по контракту — «внешняя предпосылка бэка» и ещё не опубликован. Форму тела ответа задаёт
    внешний сервер на `backendUrl`, стенд её не контролирует. Не-JSON тело (клетка http-malformed) закрыто
    `http()` → CHAT_FAILED. Валидный JSON другой формы — тот же класс отказа HTTP, и он не закрыт.
  - (б) Файловый шов prepare, `stend_agent.py:175`: `path.read_text().split('=', 1)[1]`. Если `service.env`
    существует, но пуст, возникает IndexError, и он не перехвачен. Такое состояние оставляет
    `private()` (`:88`, `O_CREAT|O_TRUNC`), когда запись прервана (ENOSPC/kill) между созданием файла и записью.
    Повтор prepare после этого уже не восстановится.
  - Через adapter (`invoke_agent`: capture_output → PhaseFailed) нарушение снаружи не видно. Через B --live
    (`live.py` ловит Exception → `RED: LIVE_MEASUREMENT_FAILED`) — тоже. Нарушена именно публичная CLI контракта
    `python3 ops/server/stend/agent/stend_agent.py prepare|probe|live --config ABS_JSON`.
  - Пробел батареи (К-13): в cases.py есть HTTP malformed только как не-JSON. Валидного JSON другой формы
    и битого собственного файла кандидата там нет, поэтому `--repo .` зелёный (CELLS 208 FAILURES 0).
  - Закрытие (решает implementer, способ не проектирую): любой отказ на этих швах даёт ровно одну строку
    закрытого алфавита И7 и пустой stderr. Клетку на форму JSON ответа и на пустой/битый service.env
    добавляет architect.

Воспроизведение (настоящий CLI-процесс, `runpy … run_name='__main__'`). Подмены — штатные `cases.World`
батареи (`subprocess.run`/`urlopen`), меняется только форма тела одной HTTP-операции или содержимое
service.env. Сырой вывод, rc обоих скриптов 0:

```
$ python3 -B tmp/j/repro_i7.py .
CASE turns-top-array rc=1 stdout='' stderr_lines=14 stderr_last=["AttributeError: 'list' object has no attribute 'get'"]
CASE turns-null-item rc=1 stdout='' stderr_lines=14 stderr_last=["AttributeError: 'NoneType' object has no attribute 'get'"]
CASE turns-string-items rc=1 stdout='' stderr_lines=14 stderr_last=["AttributeError: 'str' object has no attribute 'get'"]
CASE turns-null-body rc=1 stdout='' stderr_lines=14 stderr_last=["AttributeError: 'NoneType' object has no attribute 'get'"]
CASE signin-null-body rc=1 stdout='RED: FORMAT_CHANGED\n' stderr_lines=0 stderr_last=[]
CASE honest rc=0 stdout='MEASURED: AI_REPLY\n' stderr_lines=0 stderr_last=[]
$ python3 -B tmp/j/repro_i7_service_env.py .
CASE service-env-honest rc=0 stdout='AGENT: PREPARED\n' stderr_lines=0 stderr_last=[]
CASE service-env-empty rc=1 stdout='' stderr_lines=17 stderr_last=['IndexError: list index out of range']
```

Трейсбек (turns-top-array) начинается в `stend_agent.py, line 520 … raise SystemExit(main())` →
`line 508, in main → live(document)` → `page.get`. Честные соседи зелёные (honest, service-env-honest).
Контроль различимости: в копии `tmp/j/fixed/stend_agent.py` (вне дерева, production не тронут)
кортеж `:514` расширен до `LookupError, AttributeError`. На той же команде все восемь случаев дают
одну закрытую строку и stderr_lines=0. Значит, репро меряет именно этот дефект, а не стенд.

Скрипт `tmp/j/repro_i7.py` (тот, что прогнан; `tmp/` в .gitignore, поэтому текст сохранён здесь):

```python
#!/usr/bin/env python3
import json
from pathlib import Path
import subprocess
import sys
import tempfile

REPO = Path(sys.argv[1]).resolve()
FAM = REPO / 'fixtures/workshop_project/stend_agent_257'
SUBJECT = Path(sys.argv[2]).resolve() if sys.argv[2:] else REPO / 'ops/server/stend/agent/stend_agent.py'

SHAPES = {
    'turns-top-array': ('turns-get', []),
    'turns-null-item': ('turns-get', {'items': [None]}),
    'turns-string-items': ('turns-get', {'items': 'x'}),
    'turns-null-body': ('turns-get', None),
    'signin-null-body': ('signin', None),
    'honest': (None, None),
}

RUNNER = r'''
import contextlib, io, json, subprocess, sys
from pathlib import Path
from unittest.mock import patch
sys.path.insert(0, sys.argv[1])
import cases
from cases import World, Response
folder, where, shape = Path(sys.argv[2]), sys.argv[3], json.loads(sys.argv[4])
world = World(folder, None)
honest = world.http
def http(request, **kw):
    path = request.full_url.split('19081', 1)[1]
    if where == 'turns-get' and path.endswith('/turns') and request.data is None:
        honest(request, **kw)
        return Response(json.dumps(shape).encode())
    if where == 'signin' and path == '/api/auth/sign-in/email':
        honest(request, **kw)
        return Response(json.dumps(shape).encode())
    return honest(request, **kw)
import runpy
sys.argv = ['stend_agent.py', 'live', '--config', str(world.path)]
with patch.object(subprocess, 'run', world.process), patch('urllib.request.urlopen', http):
    runpy.run_path(sys.argv_subject if False else SUBJECT, run_name='__main__')
'''

for name, (where, shape) in SHAPES.items():
    with tempfile.TemporaryDirectory() as tmp:
        folder = Path(tmp) / 'w'
        folder.mkdir()
        code = RUNNER.replace('SUBJECT', repr(str(SUBJECT)))
        result = subprocess.run([sys.executable, '-B', '-c', code, str(FAM), str(folder), str(where), json.dumps(shape)],
                                capture_output=True, text=True, timeout=60)
        last = result.stderr.strip().splitlines()[-1:] if result.stderr else []
        print('CASE', name, 'rc=' + str(result.returncode), 'stdout=' + repr(result.stdout),
              'stderr_lines=' + str(len(result.stderr.splitlines())), 'stderr_last=' + repr(last))
```

`tmp/j/repro_i7_service_env.py` устроен так же, но `RUNNER` другой: он создаёт `candidateDir` (0700)
и пустой `service.env` (0600), затем запускает `prepare`. Ключевые строки:

```python
world = World(Path(sys.argv[2]), None)
folder = Path(world.config['candidateDir'])
if sys.argv[3] == 'empty':
    folder.mkdir(mode=0o700)
    (folder / 'service.env').write_text('')
    (folder / 'service.env').chmod(0o600)
sys.argv = ['stend_agent.py', 'prepare', '--config', str(world.path)]
with patch.object(subprocess, 'run', world.process), patch('urllib.request.urlopen', world.http):
    runpy.run_path(SUBJECT, run_name='__main__')
```

## Что проверено (команда → rc, сырой итог)

Порядок последовательный, соло; B=`bash fixtures/workshop_project/stend_agent_257/red_stend_agent_257.sh`.

| команда | rc | итог |
|---|---|---|
| `$B --repo .` | 0 | `CELLS 208 FAILURES 0` |
| `$B --model` | 0 | `CELLS 208 FAILURES 0` |
| `$B --stabs` | 0 | `STABS 216 ZHIVYH 0` |
| `$B --catalog` | 0 | своей мерой: `awk '{print $1}' \| sort \| uniq -c` → `208 CASE`, `216 BINDING`, `1 CELLS` |
| `$B --sintaksis` | 0 | `SYNTAX 0` |
| `$B --installation` | 0 | `INSTALL_FILES 18 FAILURES 0` |
| `$B --live` (без config) | 2 | stdout байтово `NOT_RUN: NEEDS_ENV: AGENT_ENV\n` (od -c), stderr 0 байт |
| своя мера `$B --repo . \| grep '^CELL ' \| awk '{print $NF}' \| sort \| uniq -c` | — | `208 GREEN` |
| своя мера `$B --stabs \| grep -c 'NAMED_RED True HONEST_NEIGHBOR True$'` | — | `216` |
| `python3 -B …/verify.py --b4` | 0 | в хвосте вывода (tail -n 8) 6 дверей MATCH True: installation/stabs/context/hygiene/spec/grammar; остальные строки дверей не сохранены, итог rc0 и `CELLS 208 NEW 58 STABS 216`, `B4_AUTHOR_CHECK_FAILURES 0`; после прогона `evidence-b4-after.txt` убран `git checkout -- fixtures/ && git clean -fd fixtures/workshop_project/stend_agent_257/` (только в копии) |
| `python3 -B …/context.py` | 0 | — |
| `bash …/hygiene.sh` | 0 | `итог 4/4 классов закрыто` |
| `bash scripts/check_spec_ready.sh . contracts/257-stend-agent.md` | 0 | `OK` |
| `bash scripts/check_provodka.sh --grammar . contracts/257-stend-agent.md` | 0 | — |
| `bash scripts/check_threat_model.sh . contracts/257-stend-agent.md` | 0 | `ЗАЩИЩАЕТ 4, НЕ ЗАЩИЩАЕТ 6` |
| `bash scripts/check_precision_gate.sh . contracts/257-stend-agent.md` | 0 | `OK` |
| `bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh --repo .` | 0 | `CELLS 125 FAILURES 0` |
| `… 254 --installation` | 0 | `INSTALL_FILES 22 CELLS 5 FAILURES 0` |
| `… 254 --stabs` | 0 | `AUTH_STABS 25 ZHIVYH 0`, `TUNNEL_STABS 4 ZHIVYH 0` |
| `bash scripts/gen_ci_steps.sh --check` | 0 | — |
| `python3 -B tmp/j/repro_i7.py .` / `…repro_i7_service_env.py .` | 0 / 0 | Ф-1, вывод выше |

Красное до реализации (п.4 роли) проверено своей мерой: `git show 550feb9ac:…/evidence-b4.txt` даёт
`CELLS 208 FAILURES 58` до коммитов implementer-B4. Состав: 43 PROXY_COMPONENT_MISSING, 11 HOST_LITERAL_REQUIRED,
7 HOST_ENDPOINT_INVALID, 5 HOST_TLS_REQUIRED, 4 AGENT_HOST_FILE_NOT_WIRED, 2 DAILY_LIMIT_CLAIM_CHANGED
(диагнозы одной клетки пересекаются). 58 = 43 proxy-клетки (14 базовых + 6 status + 5 redirect + 4 path + 9 method + 5 origin)
+ 15 host-клеток (10 + 4 env + documentation). Пересчитано по `CASES` в proxy_cases.py и host_cases.py.

## Область правки и зона (п.1, п.5–6 роли)

`git diff --name-only origin/main OBJECT` = 26 файлов, все в ЗОНАХ frozen 257/1:
14 в `fixtures/workshop_project/stend_agent_257/` (architect); `ops/server/stend/agent/{model_proxy.py,profile.schema.json,stand-entry.js,stend_agent.py}`,
`ops/server/stend/adapter/{stend_adapter.py,deploy.schema.json}`, `ops/server/stend/config/deploy.json.example`,
`ops/server/{install.sh,README.md}` (implementer); `registry/{ci-steps.tsv,ci-zamery.tsv}`, `.github/workflows/ci.yml` (orchestrator).
`git diff origin/main OBJECT -- contracts/257-stend-agent.md | wc -l` = 0. Base Compose, protocol.schema.json, stend_avto.py,
юниты и фикстуры 254 не тронуты.

Сверка коммитов по авторам (`git diff-tree` каждого из 16): implementer (d33102b33, 849ea0c86, ea4852891, 2f526351f, a3d1e90f8,
97f453400, fe18a6cfa, 5460b3386, 013ee21c4, 29dc33144) — только файлы implementer-зоны. architect (c5d7b0299, 561aed539,
550feb9ac, d5e39062a) — только `fixtures/…/stend_agent_257/`. orchestrator (4d61e0b06) — только три CI-файла.
Implementer фикстур не касался, B4-клетки architect закоммичены раньше реализации B4. Каждый коммит ссылается на 257.
Нормативные документы не правлены.

## Код глазами (п.2)

- `model_proxy.py`: только stdlib. Маршрут — точная пара `POST /chat/completions`, upstream-путь зашит
  `/api/v1/chat/completions`. Тело читается байт-в-байт (Content-Length/chunked). Hop-by-hop и названные в Connection
  заголовки удаляются в обе стороны, Host/Content-Length формирует клиент, Server/Date — переходник.
  3xx → 502 без Location, таймаут → 504, прочие ошибки → 502. В журнале только `MODEL_PROXY: <статус>`.
  Origin: только https без userinfo/path/query/fragment; http — лишь при `--test-http-upstream` на 127.0.0.1.
  Listen — только 127.0.0.1. Таймаут конечный, положительный, по умолчанию 30. Handler `timeout=120` ограничивает
  чтение одного recv. TLS: `:212 context=ssl.create_default_context()` с host из origin — обычная верификация
  и проверка имени. Совпадений с `proxy_reference.py` нет: difflib ratio 0.108, общих нетривиальных строк 8,
  все — шаблон argparse/import. Чтения fixtures и особых случаев по именам клеток в production нет
  (grep `fixture|workshop_project|stend_agent_257|proxy-|host-root|_case` по `ops/server/stend/agent`
  и `stend_adapter.py` — совпадений нет).
- `stend_agent.py`: закрытый алфавит `RESULTS`/`Refusal`. Профиль проверяется через strict_pairs, reject_constant
  и Draft202012 по `profile.schema.json` (побайтно канон семьи: `cmp` rc0). Приватные файлы — is_file, не symlink, 0600.
  `host_manifest` вызывается до любого внешнего эффекта, отказ → rc2. `host.json` создаётся через `private()` (0600),
  монтируется `:ro` как `AGENT_HOST_FILE`, а `profileFile` оператора не меняется. service credential:
  `urandom(32)` base64url43 один раз, в API уходят только SHA256 и окно. Ключ провайдера передаётся лишь путём
  `env_file`; эффективное Compose-окружение проверяется до `run`/`up`. Cleanup — адресный `stop agent`,
  первичный Refusal сохраняется. Probe: health → анонимный контроль обязан отказать → credential-bound check.
  Live: identity-bound ANSWERED/GENERAL с непустым answer. Исключение — Ф-1.
- adapter: вызов только при `deploy.get('agentConfigFile')` (build/candidate_image/stage/ready). Без поля
  `ready` считает те же `compose_values` и `wait_ready`, `image` прежний, stage прежний — ветвь 254 побайтно та же,
  bridge- и 254-клетки зелёные. `invoke_agent`: capture_output, timeout 1800, rc2 → NeedsEnv, иное → PhaseFailed,
  вывод потомка наружу не идёт.
- `install.sh`: правка — только комментарий. Инвентарь `agent/` — общее правило копирования всего `stend/`
  (`--installation` INSTALL_FILES 18 зелёный, включая model_proxy.py).
- README §Агент стенда: профиль, источники секретов, адресаты, включение/выключение, логи, проверка, откат.
  Каноническая секция «### Суточный лимит AGENT-HOST» прямо говорит, что агентского суточного счётчика нет.
  README не обещает того, чего нет. Одна неточность — О-4.

## Проводка и CI (п.5)

ПРОВОДКА контракта — `guard=…/red_stend_agent_257.sh` + ПРОВОДКА-ЭНФОРСМЕНТ (новых ролевых норм нет).
Guard — барьер именно этого предмета (`check_provodka --grammar` rc0). Энфорсмент-только честен: это поведение стендового
продукта, не норма роли. CI: строка `step check:stend-agent-257-family-selftest` в `registry/ci-steps.tsv:376`
+ `registry/ci-zamery.tsv:177` + ключ в ci.yml (1 вхождение). `gen_ci_steps.sh --check` rc0, то есть ci.yml
сгенерирован, а не написан руками. Подкоманды шага (своя мера, разбор поля 4): `--repo .`, `--model`, `--stabs`,
`--catalog`, `--sintaksis`, `--installation`, `context.py` — полный набор приёмки. CI-зелень на OBJECT
(run 49907352604) взята из задания, сам я её не проверял (сети нет).

## Решение по остаткам адверсария

- **Р-1 → ОСТАТОК.** Production честен: `model_proxy.py:212` использует `ssl.create_default_context()`, и это видно в коде.
  Батарея не различает unverified-мутанта — пробел клеток, а не нарушение обязательства production. Ловец architect
  (клетка proxy-tls-selfsigned).
- **Р-2(а) → ОСТАТОК.** CPython 3.12.3 `BaseHTTPRequestHandler.parse_request` (gh-87389) сводит `//…` к `/…`
  до `dispatch`, это видно в исходнике. И4 обязывает «точный /api/v1, неизменённые body/Authorization»:
  upstream-путь зашит и точен, origin фиксирован, слушатель — loopback. Обязательство не нарушено, прироста
  возможностей нет. Закрытая грамматика пути — из SDACHA (architect), а не из frozen-текста. Ловец architect
  (клетка `//`) + implementer.
- **Р-2(б) → ОСТАТОК, недостижим в модели угроз.** Кто может писать в candidateDir: candidateDir =
  `deploy.buildDir/<sha256(back+mob)>` (`stend_adapter.py` compose_values). В example buildDir =
  `/home/harness/.local/state/dev-harness/stend/build` — каталог оператора. adapter.stage делает
  `mkdir` + `os.chmod(folder, 0o700)` (`stend_adapter.py:439–440`), CLI ещё раз `folder.chmod(0o700)`
  (`stend_agent.py:358`). chmod чужого каталога не-root оператором даёт EPERM → OSError → `RED: FORMAT_CHANGED`,
  то есть каталог фактически подтверждён своим. Все bind-mount кандидата `:ro` (compose :47, :63, :92, :93;
  overlay profile/host `:ro`): контейнеры записать туда не могут. Подсадить симлинк может только UID оператора
  или root. Это НЕ ЗАЩИЩАЕТ «Компрометация доверенных host/root/PATH/профиля/image», ловец reviewer — не укусил.
  `O_NOFOLLOW` остаётся упрочнением. Ловец implementer.
- **Р-3 → ОСТАТОК (эквивалентный мутант).** На конформных входах ветвь взаимно исключена: providerEndpoint —
  const schema, native-prefix требует равенства с ним, а manifest — корневых origin. Ловец architect, по желанию.

## Мои остатки (не блок)

- **О-1.** R-1036-ветви: `stand_policy`/`standChatPolicy`, `stand-entry.js` (заменяет command сервиса api кандидата
  обёрткой над `/app/server/main.js` с политикой допуска), `build_chat_layer` и тег `-chatm1`. В тексте
  frozen 257/1 их нет, клеток семьи тоже (grep `standChatPolicy|stand-entry|chatm1|chat-layer` по семьям 257 и 254 —
  0 совпадений). Опираются на R-1036; запись R-1036 в дереве не найдена (grep по репо — только комментарии
  production), вход принят по заданию оркестратора. Ветвь только opt-in, ветвь 254 при отсутствии поля прежняя.
  Ловец architect (клетки) + консультант (запись R-1036 и соответствие формуле «не создаём новую авторизацию»).
- **О-2.** На HTTP-шве часть отказов формы закрывается как `RED: FORMAT_CHANGED`
  (signin-null-body → TypeError в `main`), а не CHAT_FAILED. Алфавит закрыт, но причина смещена.
  Ловец implementer/architect — решить вместе с Ф-1.
- **О-3.** Ошибочный argv (`stend_agent.py bogus`) печатает usage argparse в stderr, а `--config` не проверяется
  на абсолютность. Вход вне публичной грамматики CLI, оператор доверен — совет. Ловец implementer.
- **О-4.** В README «пароль учётки стенда … приватный `secretFile`», а CLI читает поле профиля `passwordFile`.
  Расхождение имени в документации — совет. Ловец implementer.
- **О-5.** `live` опрашивает список ходов каждые 10 мс до `timeoutSeconds`: нагрузка на бэк кандидата. Совет.
  Ловец implementer.

ОСТАТОК: 257; К-13; architect — клетка TLS self-signed upstream (Р-1)
ОСТАТОК: 257; К-13; architect+implementer — закрытая грамматика `//chat/completions` (Р-2а)
ОСТАТОК: 257; К-13; implementer — O_NOFOLLOW в private() (Р-2б, недостижим вне доверенного UID/root)
ОСТАТОК: 257; К-09; architect — эквивалентный мутант native-prefix+standHost (Р-3)
ОСТАТОК: 257; К-13; architect — клетки «валидный JSON иной формы на HTTP-шве» и «битый service.env» (часть закрытия Ф-1)
ОСТАТОК: 257; К-03; architect+consultant — R-1036-ветви без клеток и без записи решения в дереве (О-1)
ОСТАТОК: 257; К-07; implementer — причина отказа формы HTTP (О-2), argv/ABS (О-3), README passwordFile (О-4), частота опроса (О-5)

Строки остатка контракта (контракт 192, ловец reviewer, НЕ ЗАЩИЩАЕТ):
ОСТАТОК: К-13 «Компрометация доверенных host/root/PATH/профиля/image» — не укусил: `stend_adapter.py:439–440`,
`stend_agent.py:358` (0700 + chmod-проверка владельца), `compose :47,:63,:92,:93` (`:ro`), `invoke_agent` (`python3` из PATH доверенного хоста).
ОСТАТОК: К-13 B4 «Граница доказательства — ловец implementer, reviewer, operator --live» — не укусил по переходнику
(`model_proxy.py:212` обычная TLS-верификация), укусил по CLI (Ф-1, `stend_agent.py:514`).

## Паразитная сложность (контракт 050)

| артефакт | (1) свойство | (2) состояние | (3) файлов на правку | (4) глубина | (5) потребитель | класс |
|---|---|---|---|---|---|---|
| model_proxy.py | И4 root-path переходник | нет, только argv и stderr-лог | 1 + README | 5 флагов; `--describe`/`--test-http-upstream` — тестовые швы SDACHA | proxy-* в `--repo .` (CI) | ESSENTIAL |
| stend_agent.py (CLI) | И1–И7 | файлы кандидата 0600 (явны в README) | 1 + schema | 1 позиционный + `--config` | все клетки семьи | ESSENTIAL |
| host_manifest/host.json | И4 B4 поставка | host.json 0600 | 1 | без флагов | host-* | ESSENTIAL |
| stand_policy + stand-entry.js | R-1036 (вне текста 257/1) | stand-policy.json 0600 | 2 | без флагов | нет клетки | ESSENTIAL по R-1036, остаток О-1 |
| adapter invoke_agent/agent_profile | И1 stage/ready opt-in | agent-config.json 0600 | 1 + deploy.schema | одно поле | bridge-* | ESSENTIAL |
| build_chat_layer/candidate_image | R-1036 | контекст chat-layer, тег -chatm1 | 1 | без флагов | нет клетки | ESSENTIAL по R-1036, остаток О-1 |
| proxy_cases/host_cases/host_control/proxy_reference/verify_b4/test_verify_b4 | приёмка B4 | tmp | семья | — | `--repo .`, `verify.py --b4` | ESSENTIAL |
| CI-строка | приёмочный критерий CI | — | 3 (сгенерировано) | — | CI | ESSENTIAL |

Блокирующих ACCIDENTAL нет.

СВЕРКА-СТАНДАРТОВ: н/п — AGENTS.md dev-harness не объявляет `docs/ARCHITECTURE.md`/`docs/CODING-STANDARDS.md`
(grep — 0 совпадений); станционная обвязка.
СВЕРКА-АРХИТЕКТУРЫ: н/п — контракт «АРХИТЕКТУРА: нет компонента», sourceCanon не объявлен (SDACHA К-17).
Размещение (agent/ рядом с adapter), зависимости (stdlib/jsonschema/PyYAML существующие), писатели (только файлы
кандидата), bindings.json не затронуты, диффа модели нет. Расхождения модели и работы нет, `finding new` не требуется.

Reslop-форма находок: чекбокс Ф-1 выше. Отдельный `.review/…` не создан — задание разрешает коммитить ровно один
файл вердикта.

## NOT_RUN

- `$B --live --config ABS_JSON`: NEEDS_ENV (нет отдельного стенда; дверь без config — rc2 проверен).
- Реальные Docker/Compose/PG18 grants и идемпотентный повтор, Chromium, Brevo, Cloudflare, OpenRouter, Node24 TLS/CA,
  доступ из контейнера к переходнику, сборка/health/bootstrap AGENT-HOST, слой chat-m1 на реальном образе.
- Установка/enable на станции (синтетическая `--installation` зелёная).
- Суточный ledger — агентом не исполняется (граница, README-канон).
- `scripts/check_zones.sh` по полной истории (фон >30 мин), `verify.py` без `--b4` (фон check_ceilings),
  `check_sdacha.sh --run`.
- CI-run 49907352604 — со слов задания, не проверен (нет сети, `gh` не вызывался).
- Мутационный прогон адверсария (13 мутантов) я не повторял, принял его вердикт. Р-1 сверен чтением кода.

## МОДЕЛЬНЫЙ СЛЕД

`bash scripts/models_actual.sh --tsv --bind --session Reviewer257` (перед коммитом вердикта), rc0, полностью:

```
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer257	4d61e0b06784706f6a8dce8db8cbc8bac9fa351e
reviewer	anthropic/claude-opus-5-5	allowed	Reviewer257	4d61e0b06784706f6a8dce8db8cbc8bac9fa351e
```

Назначение reviewer в `config/agent_models.json`: `roles.reviewer = audit` → `@opus` (фолбек `@gpt-sol`).
Фактическая модель — anthropic/claude-opus-5-5, allowed.
