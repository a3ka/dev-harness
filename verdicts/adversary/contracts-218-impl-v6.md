ESCALATE
OBJECT=8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc
СУД: repo=dev-harness; предмет=218; фаза=реализация v5; роль=adversary; вызов=6 (узкий по слову владельца R-0645 [V-0226 б] + SANKCIJA: проверка закрытия К-03 на текущем main после done 181/1); модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary218g; SHA=8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc; предыдущий=wip/218/adversary-f dae835968 (FAIL, К-03/К-07); исключение=R-0645

## Основание остановки — БЛОК-СРЕДЫ, не FAIL

Обязательное подтверждение success живых lane на текущем main пока недоступно: `gh run view 47649499788 --json status,conclusion,headSha,jobs` rc 0, HEAD `93a6a3d47584daa0562fba04724525761d4e14e2`, `ci (l3, ...)` и `ci (l5, ...)` и их шаги Lane l3/l5 — `in_progress`, conclusion пустой. Текущий main-run ещё выполняется, его success нельзя утверждать. Отдельно `vorota` этого run уже `failure`; его причина и связь с предметом не исследованы в узком вызове. Нужна повторная проверка завершённых jobs того же HEAD; до неё accept не объявляется. Это не утверждение о производственном дефекте 218.

## К-03 и позитивные контроли

В одноразовом ssh-клоне `git rev-parse HEAD` → `93a6a3d47584daa0562fba04724525761d4e14e2`, rc 0; `git merge-base --is-ancestor 8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc origin/main` rc 0. Кандидат влит.

В этом клоне с настоящим origin, закреплённым shellcheck 0.11.0 и TMPDIR внутри клона: `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL GITHUB_EVENT_NAME=pull_request TMPDIR=<клон>/tmp VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/run_ci_lane.sh check:ci-family-selftest` rc 0: `ok И0/check_charter`, `ok И0б/check_charter: непустое окно: маркер с истинным N=2, кеш перезаписан HEAD`, `083-батарея: ok=142 FAIL=0`, `083-Г11-стабы: поймано=8 пропущено=0`. Предыдущая красная И0б здесь закрыта; отрицательные FAIL внутри вывода Г11 — намеренно атакованные стабы, пойманные батареей. Push-контроль по условию задания не требовался: PR-прогон зелёный.

`bash scripts/gen_ci_steps.sh --check` rc 0; `bash scripts/check_charter.sh` rc 0; `TMPDIR=<клон>/tmp bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo .` rc 0, `KLETKI=254 ZELENYE=254 KRASNYE=0`.

`gh run list --branch main --limit 3` и `gh run list --event pull_request --limit 3` rc 0. PR-run 47646032024, HEAD 20507d481518f7a9a6d161fca6f4c283871c23bb: `gh run view 47646032024 --json jobs,headSha,status,conclusion` rc 0, lane l3 success, шаг Lane l3 success; в текущей раскладке `.github/workflows/ci.yml` ключ 083 находится в l3, а не l5. Самый свежий PR-run 47646038647 success, но не содержит выполненных matrix-ci jobs, поэтому не подменяет положительный PR-контроль.

## Мутации — отдельный одноразовый ssh-клон, откат каждой

| Мутация | Наблюдение |
|---|---|
| `registry/ci-steps.tsv`: для `check:ci-family-selftest` заменить `bash fixtures/_krasnye_083.sh` на `bash fixtures/_krasnye_083_missing.sh` | `GITHUB_EVENT_NAME=pull_request bash scripts/run_ci_lane.sh check:ci-family-selftest` rc 127: `No such file or directory`, `lane: отказ ключа check:ci-family-selftest (rc=127)`. Отказ пойман. |
| `.github/workflows/ci.yml`: перед `run` шага `Lane ${{ matrix.lane }}` добавить `if: github.event_name != 'pull_request' || matrix.lane != 'l3'`, исключив содержащую 083 lane на PR, оставив её на push | `bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo .` rc 0, `KLETKI=254 ZELENYE=254 KRASNYE=0`; `bash scripts/gen_ci_steps.sh --check` rc 0. Оба не краснеют. Честный сосед и та же батарея до мутации зелёные выше. |

ОСТАТОК: К-08 — мутация PR-условия не ловится батареей 218 и generator check. Это недостаточность проверки на специально изменённой CI-проводке, а не доказанный дефект честного main; по `config/judges-policy.json` `testFinding=residual` — очередь architect, ловец reviewer оценки честности. Мутация явно изменяет существующий исполняемый workflow; источник риска — предусмотренный заданием сценарий потери запуска 083 на PR. Отдельно не утверждаю, что все прочие CI-гейты пропустят мутацию.
ОСТАТОК: К-16 — вне узкого вызова; ловец reviewer/CI согласно заданию, не переоценивался.
ОСТАТОК: К-03 — не укусил в локальном PR-контроле (команда выше rc 0); живой текущий main ещё не подтвердил success.

## Границы

Не проверены завершённые результаты текущих main l3/l5; полный verify_antiplacebo, прочие классы стабов, остальные обязательства 218 и соседние предметы не входят в этот вызов. SourceCanon не объявлен (`contracts/218-okno-frozen-v-pr.md:8`); архитектура 188 не применима. Предыдущее решение прочитано: `git show origin/wip/218/adversary-f:verdicts/adversary/contracts-218-impl-v5-vyzov5.md` rc 0. Фактическая модель: `scripts/models_actual.sh --tsv --bind --session Adversary218g` rc 0, `adversary openai-codex/gpt-6.1-terra allowed` с OBJECT; `scripts/check_sud_model.sh --verdict adversary --trace <копия>/tmp/j/trace.tsv --object 8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc --session Adversary218g --assigned-model openai-codex/gpt-6.1-terra` rc 0.
