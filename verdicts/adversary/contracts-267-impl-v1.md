FAIL
OBJECT=a02805b619521d0c131b1f7c1df98a993460bc93
СУД: repo=dev-harness; предмет=267; фаза=реализация (замороженный 267/1); роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv267a; SHA=a02805b619521d0c131b1f7c1df98a993460bc93; предыдущий=-

## К-01 — БЛОКИРУЕТ: чужой stderr принимается за эскалацию внешнего таймера

ОБЯЗАТЕЛЬСТВО: frozen 267/1 И5: обычный ненулевой rc проксируется; обычный 137 не выдаётся за эскалацию таймера legkij. Сообщение `LEGKIJ_TIMEOUT` и rc124 означают истечение лимита именно данного ключа.

СОСТОЯНИЕ: в обычной записи `legkij` допустима команда, сама вызывающая GNU timeout для своего подшага. Её внутренний timeout завершается SIGKILL с rc137 и пишет собственное диагностическое сообщение; внешний лимит ещё далеко не истёк. Это независимый от имён ключей и значений пример вложенного вызова, не подмена PATH или программы таймера. `scripts/run_ci_lane.sh:134-156` объединяет stderr команды и внешнего timeout и делает вывод об эскалации по текстовой строке без установления её источника.

ВОСПРОИЗВЕДЕНИЕ: в отдельном пустом рабочем каталоге `tmp/j`, содержащем `registry/ci-steps.tsv` с двумя строками (разделители — TAB):

```
legkij\tnested\t1\ttimeout --verbose --kill-after=0.2s 0.2s bash -c 'trap "" TERM; sleep 4'
legkij\tcontrol\t1\texit 137
```

`CI_LEGKIJ_TIMEOUT_SECONDS=5 bash ../../scripts/run_ci_lane.sh nested` → rc124, за 0 секунд (замер раннера):

```
timeout: sending signal TERM to command ‘bash’
timeout: sending signal KILL to command ‘bash’
lane: LEGKIJ_TIMEOUT nested (5s)
замер: nested 0
lane: отказ ключа nested (rc=124)
```

Положительный контроль: `CI_LEGKIJ_TIMEOUT_SECONDS=5 bash ../../scripts/run_ci_lane.sh control` → rc137, `lane: отказ ключа control (rc=137)`. Дополнительно команда `printf 'timeout: sending signal KILL to command example\n' >&2; exit 137` под тем же лимитом также дала rc124 и ложную строку `LEGKIJ_TIMEOUT`. Это не истечение внешнего лимита: сообщение принадлежит исполняемой команде. Достаточное закрывающее свойство: источник факта эскалации внешнего таймера не может смешиваться со stderr исполняемого ключа; собственный 137 всегда сохраняется.

## Выполненные проверки

- `nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh --repo .` → rc0, `CELLS 62 FAILURES 0`. В том числе зелёные парные проверки чужого кеша zones/ids/protected, PR, настоящего timeout/KILL, собственного 137 и положительный контроль. Этот зелёный результат не различает описанный дефект.
- `bash scripts/gen_ci_steps.sh --check && bash scripts/verify_ci_parity.sh && bash scripts/check_ci_weights.sh && bash scripts/check_provodka.sh . contracts/267-incr-okno-merge-base.md` → rc0, `расхождений: 0`, `ok: веса по замеру: 182 ключей`.
- `git diff --stat fd8200cfd a02805b619521d0c131b1f7c1df98a993460bc93` → шесть файлов; implementer изменил только `scripts/check_charter.sh`, `scripts/lib_incr.sh`, `scripts/run_ci_lane.sh`; orchestrator только `.github/workflows/ci.yml`, `registry/ci-steps.tsv`, `registry/ci-zamery.tsv`.

## Остаточные риски и предел суда

Полный дополнительный adversarial-поиск и побайтовое сравнение исторических 083/113/087 здесь не заявлены выполненными; батарея сама по себе не доказывает отсутствия других пропусков. Строки НЕ ЗАЩИЩАЕТ контракта адресованы reviewer, CI и orchestrator, а не adversary. Сначала назначенный каталог оказался detached HEAD fd8200cfd, setup в нём → rc1 `JUDGE_OBJECT_MISMATCH`; создана отдельная собственная копия внутри разрешённого дерева, checkout ветки от OBJECT и setup в ней → rc0.

## Испытание стабов

- `nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh --stabs` → rc0, `STABS 28 ZHIVYH 0`. Например, `normalize-any-137 CONTROL True NAMED_RED True HONEST_NEIGHBOR True`; это не проверяет подделку происхождения строки stderr.
- Собственная нейтрализация в одноразовом клоне: в `run_ci_lane.sh` заменить условие `rc=137 && grep ...` на `rc=137`; `nice -n 10 env TMPDIR="$PWD/tmp/j" PYTHONDONTWRITEBYTECODE=1 bash fixtures/workshop_project/incr_merge_base_267/red_incr_merge_base_267.sh --repo tmp/mut --case lane-status-137` → rc1, `RED lane-status-137`, `CELLS 1 FAILURES 1`, наблюдаемый rc124 вместо 137. Это контроль чувствительности, а не самостоятельный production-дефект.
