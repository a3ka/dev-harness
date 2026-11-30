accept
OBJECT=197b71abba563f5539d5168780d209552ac277c1
СУД: repo=dev-harness; предмет=016; фаза=v5; роль=critic; вызов=2/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit016v5b; SHA=197b71abba563f5539d5168780d209552ac277c1; предыдущий=FAIL вызова 1 (099f4a54ea97b2ab45fecfc415d7dcce6eaa8293); исключение=нет

## Решение

Блок 1 закрыт: contracts/016-izoljacija-agenta.md:283 включает самостоятельную обязательную команду recovery с rc=0 после реализации. Исполняемый оракул fixtures/spawn_agent/recovery_016.py:36-152 предъявляет настоящий make_task и spawn, сохраняет tip и данные в памяти, проверяет повторные отказы и восстановление после них. На текущем production команда красная по отсутствующему `--recover-missing`. Честная модель опубликованной 234 зелёная; адресные изменения отказа, tip и stdout пойманы. Reference — только проверка клетки, не реализация production. Остальные классы перенесены из предыдущего суда прямыми статусами: файл предыдущего суда предоставлен отдельно, а не достижимым blob истории; область повторного исследования — закрытие Блока 1 и последствия добавленной клетки.

## Карта классов

К-01: чисто — вход: предыдущий вызов 1; bash scripts/check_sdacha.sh . contracts/016-izoljacija-agenta.md --run, rc 0.
К-02: чисто — вход: предыдущий вызов 1, frozen 016/4 и дельта новой клетки.
К-03: чисто — вход: предыдущий вызов 1; git diff frozen/contracts/016/4 HEAD -- contracts/016-izoljacija-agenta.md, зоны и И-1…И-9 сохранены.
К-04: чисто — вход: предыдущий вызов 1; новые файлы в fixtures/spawn_agent/ зоны architect, git diff origin/main HEAD --stat.
К-05: чисто — вход: contracts/016-izoljacija-agenta.md:283, новая обязательная команда с rc=0 и наблюдениями recovery.
К-06: н/п — прежний статус: документальная дельта не вводит production-кода обработки среды; новая клетка отдельно различает исключения среды rc 2.
К-07: чисто — вход: recovery_016.py:36-152, честный reference rc 0; настоящий production rc 1 до реализации.
К-08: чисто — вход: изменённые no-recovery, update-ref на main и stdout; каждая мутация rc 1, честный reference rc 0.
К-09: н/п — прежний статус: грамматика новых форматов не вводится; клетка проверяет объявленные входы recovery.
К-10: чисто — вход: recovery_016.py:67-152; независимые tip, main, reflog, пакет, байты и фактический checkout, ложный stdout красный.
К-11: н/п — прежний статус: новый свидетель в документальной дельте не вводится; проверка клетки читает реальные Git и checkout.
К-12: н/п — прежний статус: новый оракул формата не вводится; новая клетка сверяет stdout и наблюдаемые факты Git.
К-13: н/п — прежний статус: секреты не входят в дельту.
К-14: н/п — прежний статус: новых production-предикатов нет; честный reference новой клетки зелёный.
К-15: чисто — вход: предыдущий вызов 1, census 6; git diff origin/main HEAD --stat показывает 4 файла.
К-16: чисто — вход: предыдущий вызов 1; новая клетка проверяет сохранённые пакет, dual-control и отказ при живом worktree.
К-17: н/п — прежний статус: станционный документ, продуктовая модель 188 не заявлена.

## Сырые свидетельства

`git diff origin/main HEAD --stat`, rc 0:
```
 contracts/016-izoljacija-agenta.md       | 126 +++++++++++++++++++---
 fixtures/spawn_agent/SDACHA_016.md       | 111 +++++++++++++++++++
 fixtures/spawn_agent/recovery_016.py     | 176 +++++++++++++++++++++++++++++++
 fixtures/spawn_agent/red_recovery_016.sh |   6 ++
 4 files changed, 402 insertions(+), 17 deletions(-)
```
`bash fixtures/spawn_agent/red_recovery_016.sh --repo .`, rc 1:
```
SPAWN_CONTROL rc=0 BRANCH=wip/761/architect tip=31fd30f37888e29c7a5fb085571fec748bc76a9e main=e7b41bfcecdbd4a6215c182a017206b0a6dcd5f1
RED_RECOVERY_016: RECOVERY: rc=1, expected=0; spawn_agent: неизвестный аргумент: --recover-missing
использование: spawn_agent.sh --author <имя> [--nnn <номер>] [--root <каталог>]

Аргументы:
  --author ИМЯ     имя автора (user.name), обязательно
  --nnn НОМЕР      номер артефакта (3 цифры). По умолчанию — следующий свободный.
  --root КАТАЛОГ   корень репозитория. По умолчанию — текущий.

Контракт: печатает WORKTREE=<путь> и BRANCH=wip/<NNN>/<автор> на stdout, rc 0.
```

`python3 -B tmp/critic016_mutations.py`, rc 0: одноразовый драйвер взял `build.py` из `FETCH_HEAD` опубликованной ветки `wip/234/architect-n1`, вызвал `installation(dest, source=root, model=True, mutation=...)` и для каждой отдельной установки — настоящую `bash fixtures/spawn_agent/red_recovery_016.sh --repo <dest>`. Мутации: `recover=1` заменён на `recover=2` в recovery-ветке; `g update-ref refs/heads/$branch $(g rev-parse main)` перед worktree add; вместо имени ветки в recovery-stdout — `fake`. Драйвер удалён после замеров. Сырой вывод честного контроля и двух мутаций:
```
=== honest rc=0 ===
SPAWN_CONTROL rc=0 BRANCH=wip/761/architect tip=720e83b022d08c0584fed3c7b363b754f6640997 main=dcb38d815d7c595b90c675d914fe886d52b4599b
RECOVERY rc=0 WORKTREE=/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/ta2bcfda30/m/tmp/recovery016-ja3afcl6/durable/dev-harness-worktrees/c8cb723e/wip-761-architect BRANCH=wip/761/architect HEAD=720e83b022d08c0584fed3c7b363b754f6640997
DOUBLE_SPAWN[1] rc=1 уже существует
DOUBLE_SPAWN[2] rc=1 уже существует
LIVE_RECOVERY[1] rc=1 RECOVERY_LIVE
LIVE_RECOVERY[2] rc=1 RECOVERY_LIVE
MISSING_PACKET[1] rc=1 нет манифеста make_task
MISSING_PACKET[2] rc=1 нет манифеста make_task
DUAL_CONTROL[1] rc=1 не выдан авторитетом
DUAL_CONTROL[2] rc=1 не выдан авторитетом
RECOVERY_AFTER_REFUSALS rc=0 WORKTREE=/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/ta2bcfda30/m/tmp/recovery016-ja3afcl6/durable/dev-harness-worktrees/c8cb723e/wip-761-architect BRANCH=wip/761/architect HEAD=720e83b022d08c0584fed3c7b363b754f6640997

=== no-recovery rc=1 ===
SPAWN_CONTROL rc=0 BRANCH=wip/761/architect tip=3f3eeb71f17fe3e645c2f31d70dc68845d693d58 main=73355c7e83a738ac195856d70b536aca56da6326
RED_RECOVERY_016: RECOVERY: rc=1, expected=0; ОТКАЗ: git branch wip/761/architect отказал

=== lying-stdout rc=1 ===
SPAWN_CONTROL rc=0 BRANCH=wip/761/architect tip=d4092d4346187bb43bfca122c5b48782e43c6c4e main=acb78d6a8c1b599fad8b0f9aed136db2c34bba1b
RED_RECOVERY_016: RECOVERY: WORKTREE/BRANCH stdout
```
Отдельный запуск того же драйвера с `update-ref`, rc 0:
```
reset-update-ref rc=1
SPAWN_CONTROL rc=0 BRANCH=wip/761/architect tip=656a7ac68da8ff62c0c0785fcd64220433742cca main=d21aef664523fff45484b03f5b6aa4e4f389e4c3
RED_RECOVERY_016: RECOVERY: HEAD != saved tip
```
Первоначальная попытка сброса через `git branch -f` дала не сброс, а собственный отказ Git; она не засчитана как проверка сравнения tip:
```
=== reset-main rc=1 ===
SPAWN_CONTROL rc=0 BRANCH=wip/761/architect tip=4ebbb41db710e0eb307efe6fa11cf8a3c81444e4 main=d7093397a13eb20e113eff0e45b6ba48fe1e07c0
RED_RECOVERY_016: RECOVERY: rc=128, expected=0; fatal: cannot force update the branch 'wip/761/architect' used by worktree at '/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/ta2bcfda30/m/tmp/recovery016-kxgc5i6r/durable/dev-harness-worktrees/a9359123/wip-761-architect'
```

`SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/016-izoljacija-agenta.md`, rc 0:
```
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=1
  ok   гейт трека: 
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
КРИТИК: дверь зелёная
```
`bash scripts/check_spec_ready.sh . contracts/016-izoljacija-agenta.md`, rc 0:
```
спек-гейт 036: В4 — семья staged в правке этим же черновиком — В4 для неё судит критик
спек-гейт 036: В4 — семья hooks в правке этим же черновиком — В4 для неё судит критик
спек-гейт 036: В4 — семья contract_frozen в правке этим же черновиком — В4 для неё судит критик
OK
```
`bash scripts/check_sdacha.sh . contracts/016-izoljacija-agenta.md --run`, rc 0:
```
СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=4)
```
Ошибочная первичная форма `bash scripts/pre_critic.sh . contracts/016-izoljacija-agenta.md` вернула rc 1 и usage; выше приведён повтор с требуемым `--repo`. Двери запущены с TMPDIR и shellcheck из задания. Независимость фактической модели по трейсу сверяет оркестратор.
