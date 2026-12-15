accept
OBJECT=15d680ef190675e65b9e3c3ebd79f19c556513d8
СУД: repo=dev-harness; предмет=254; фаза=реализация v4; роль=adversary; вызов=3; сессия=Adversary254x; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=15d680ef190675e65b9e3c3ebd79f19c556513d8; предыдущий=verdicts/adversary/contracts-254-impl-v4-vyzov2.md

Повтор по норме 246: Б1 закрыт на предъявленном OBJECT. Это не полный новый суд неизменённой реализации и не приёмка live.

## Б1 и соседние входы

Независимая Python-проба создавала синтетические deploy.json, token и исполняемый cloudflared в PATH, вызывала настоящий tunnel и отдельно adapter.check_tunnel. Собственный оракул: mode % 64 == 0; проверялся не только код возврата, но и argv процесса. `python3 -B adversary254_probe.py` (одноразовая проба, удалена после суда), rc 0:

```
MODE 0o4 RC 2 LAUNCH False ADAPTER False
MODE 0o6 RC 2 LAUNCH False ADAPTER False
MODE 0o400 RC 0 LAUNCH True ADAPTER True
MODE 0o600 RC 0 LAUNCH True ADAPTER True
MODE 0o601 RC 2 LAUNCH False ADAPTER False
MODE 0o602 RC 2 LAUNCH False ADAPTER False
MODE 0o604 RC 2 LAUNCH False ADAPTER False
MODE 0o606 RC 2 LAUNCH False ADAPTER False
MODE 0o607 RC 2 LAUNCH False ADAPTER False
MODE 0o640 RC 2 LAUNCH False ADAPTER False
MODE 0o644 RC 2 LAUNCH False ADAPTER False
MODE 0o660 RC 2 LAUNCH False ADAPTER False
MODE 0o670 RC 2 LAUNCH False ADAPTER False
MODE 0o677 RC 2 LAUNCH False ADAPTER False
MODE 0o700 RC 0 LAUNCH True ADAPTER True
MODE 0o4600 RC 0 LAUNCH True ADAPTER True
MODE 0o2600 RC 0 LAUNCH True ADAPTER True
MODE 0o1600 RC 0 LAUNCH True ADAPTER True
MATRIX 512 SPECIAL 3 ERRORS []
STAT '' RC 2 LAUNCH False
STAT '0' RC 0 LAUNCH True
STAT '7' RC 2 LAUNCH False
STAT '70' RC 2 LAUNCH False
STAT '4000' RC 0 LAUNCH True
STAT 'bad' RC 2 LAUNCH False
MISSING TOKEN 2 ОТКАЗ: нет приватного файла токена tunnel
MISSING CLOUDFLARED 2 ОТКАЗ: нет cloudflared на станции
```

Настоящий stat специальных битов отдельно сверялся с chmod. При приватном режиме fake cloudflared получил точные аргументы `tunnel --no-autoupdate --token-file <token> run synthetic-id`. Special bits не дают group/other доступ сами по себе; оба модуля их игнорируют одинаково. Реальный ACL/компрометация host здесь не моделировались.

Поиск `stat|chmod|-perm|st_uid|st_mode|0o077` в `ops/server/stend`, `ops/server/user/stend-avto`, `ops/server/install.sh`: tunnel использует 0077, adapter:check_tunnel, check_email_file, read_secret используют 077; install.sh проверяет точные установочные режимы, а не приватность операторского токена. Иных предикатов режима секретов этим поиском не обнаружено. Независимая матрица выше проверяет паритет именно tunnel/adapter, а не прочие внешние механизмы доступа.

## Мутации

`python3 -B adversary254_mutations.py`, rc 0: каждая замена применена по отдельности к tunnel в копии, клетки `tunnel_mode_cases.check` исполнены с настоящим скриптом, затем исходные байты восстановлены. Ниже rc клетки, не код всей программы. Честный сосед — tunnel-token-private-modes (0400/0600/0700):

```
old-pattern: other-read rc1 (0604 NEEDS_ENV_REQUIRED,CLOUDFLARED_STARTED); other-write rc1 (0602,0606); private rc0
mask-07: other-read rc1 (0640); other-write rc1 (0620,0660); private rc0
mask-070: other-read rc1 (0604); other-write rc1 (0602,0606); private rc0
inverted: other-read rc1, other-write rc1, private rc1 (отвергает 0400/0600/0700)
removed: other-read rc1, other-write rc1, private rc0
string-equality 600: other-read rc1, other-write rc1, private rc1 (отвергает 0400/0700)
```

Инверсия и строковая константа закономерно ломают положительный контроль; это не ложно-зелёные мутации. Стандартные четыре стаба также пойманы с зелёными соседями.

## Регрессия (последовательно)

B=`bash fixtures/workshop_project/stend_avto_254/red_stend_avto_254.sh`; каждый запуск со свежим TMPDIR и PYTHONDONTWRITEBYTECODE=1, shellcheck закреплённый из задания. Ключевые строки сырого вывода и rc:

```
B --repo .          rc 0  CELLS 125 FAILURES 0
B --model           rc 0  CELLS 125 FAILURES 0
B --stabs           rc 0  STABS 44 ZHIVYH 0; AUTH_STABS 25 ZHIVYH 0; TUNNEL_STABS 4 ZHIVYH 0
B --catalog         rc 0  CELLS 125 STABS 44; TUNNEL_MODES 512 DOMAIN 0000..0777 MASK 0077
B --installation    rc 0  INSTALL_FILES 18 CELLS 5 FAILURES 0
B --sintaksis       rc 0  SYNTAX 0
python3 -B fixtures/workshop_project/stend_avto_254/environment_cases.py --repo . rc 0 (12 CELL GREEN)
python3 -B fixtures/workshop_project/stend_avto_254/environment_cases.py --selftest rc 0 ENVIRONMENT_FAILURES 0
python3 -B fixtures/workshop_project/stend_avto_254/context.py rc 0 FROZEN 227 SOURCES 141 INTERSECTIONS 344 MISSING 0 EXTRA 0
bash scripts/gen_ci_steps.sh --check rc 0 (нет вывода)
/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck ops/server/stend/tunnel/stend-avto-tunnel rc 0 (нет вывода)
```

Зона: `git diff --name-only 3e6772bcf 15d680ef190675e65b9e3c3ebd79f19c556513d8` rc 0: единственный production-файл `ops/server/stend/tunnel/stend-avto-tunnel`; остальные 10 файлов — fixtures/workshop_project/stend_avto_254/. Замороженная ЗОНА implementer включает ops/server/stend/. Контракт, реестр, CI в дельте отсутствуют.

ОСТАТОК: компенсация после отказа публикации и неудачного возврата; К-16; ловец live/консультант — не предмет адресного повтора.
ОСТАТОК: отказ восстановления provider после seed; К-16; ловец reviewer и оператор обязательной live-приёмки — не предмет адресного повтора.

NOT_RUN: `B --live` (не предъявлена согласованная живая среда); реальные Docker/PG/Chromium/Brevo/Cloudflare, установка/enable, полный check_zones. Полный verify.py не запускался. Первичная независимая матрица вернула неполный вывод; повтор с TMPDIR от /tmp завершился приведённым полным `MATRIX 512 ... ERRORS []`.

МОДЕЛЬНЫЙ СЛЕД (`bash scripts/models_actual.sh --tsv --bind --session Adversary254x`, rc 0):
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary254x	15267fbaff45acc55757e3420490723488849240
adversary	openai-codex/gpt-6.1-terra	allowed	Adversary254x	15267fbaff45acc55757e3420490723488849240
```
