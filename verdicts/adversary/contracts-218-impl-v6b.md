accept
OBJECT=8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc
СУД: repo=dev-harness; предмет=218; фаза=реализация v5; роль=adversary; вызов=6 (повтор после БЛОК-СРЕДЫ, узкий по слову владельца R-0645 [V-0226 б] + SANKCIJA: проверка закрытия К-03 на текущем main после done 181/1; прошлый вердикт wip/218/adversary-g ESCALATE БЛОК-СРЕДЫ не спрашивался как вердикт-кап); модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adversary218h; SHA=8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc; предыдущий=wip/218/adversary-f dae835968 (FAIL, К-03/К-07); исключение=R-0645

## Основание и позитивные контроли

Суд ограничен закрытием К-03 на текущем main, а не новым полным судом OBJECT. Одноразовые клоны имеют собственный .git и настоящий origin `ssh://git@github.com/a3ka/dev-harness.git`. `git rev-parse HEAD` и `git rev-parse origin/main` — каждый rc 0, `93a6a3d47584daa0562fba04724525761d4e14e2`; `git merge-base --is-ancestor 8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc origin/main` rc 0. Кандидат в main.

В чистом одноразовом клоне main: `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL GITHUB_EVENT_NAME=pull_request TMPDIR=<клон>/tmp VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/run_ci_lane.sh check:ci-family-selftest` rc 0, 194 с. Вывод: `ok И0/check_charter`, `ok И0б/check_charter: непустое окно: маркер с истинным N=2, кеш перезаписан HEAD`, `083-батарея: ok=142 FAIL=0`, `083-Г11-стабы: поймано=8 пропущено=0`. Строки FAIL внутри намеренных стабов Г11 — ожидаемые срабатывания; итог основной батареи зелёный. Предыдущий блок К-03/К-07 в данном состоянии не воспроизводится.

В отдельном чистом клоне main `bash scripts/gen_ci_steps.sh --check && bash scripts/check_charter.sh` rc 0 (обе команды rc 0, поскольку выполнена вторая и вся цепочка успешна); устав: `уставных документов: 220 · изменений в них: 573 · с разрешения: 573`. `TMPDIR=<клон>/tmp bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo .` rc 0: `KLETKI=254 ZELENYE=254 KRASNYE=0`.

`gh run list --branch main --limit 3 --json databaseId,status,conclusion,headSha` rc 0: run 47649499788, completed/success, HEAD 93a6a3d47584daa0562fba04724525761d4e14e2. `gh run view 47649499788 --json jobs` rc 0: job 146097902254 `ci (l3, ...)`, шаг `Lane l3` success; job 146097869815 `ci (l5, ...)`, шаг `Lane l5` success. В текущем workflow ключ `check:ci-family-selftest` относится к l3, не l5; l5 дополнительно подтверждён как запрошено. `gh run list --event pull_request --limit 3 --json databaseId,status,conclusion,headSha` rc 0; `gh run view 47646032024 --json jobs` rc 0: PR HEAD 20507d481518f7a9a6d161fca6f4c283871c23bb, job 146071138082 `ci (l3, ...)` и шаг `Lane l3` success. Более свежий PR run 47646038647 пропустил matrix-ci и потому не является этим контролем.

## Мутации — отдельный ssh-клон, по одной, затем откат

| Мутация | Команда и результат |
|---|---|
| `registry/ci-steps.tsv`: только для `check:ci-family-selftest` заменить `bash fixtures/_krasnye_083.sh` на `bash fixtures/_krasnye_083_missing.sh` | `GITHUB_EVENT_NAME=pull_request bash scripts/run_ci_lane.sh check:ci-family-selftest` rc 127: `bash: fixtures/_krasnye_083_missing.sh: No such file or directory`, `lane: отказ ключа check:ci-family-selftest (rc=127)`. Отказ не принимается за успех. `git restore registry/ci-steps.tsv` rc 0. |
| `.github/workflows/ci.yml`: перед `run` шага `Lane ${{ matrix.lane }}` добавить `if: github.event_name != 'pull_request' || matrix.lane != 'l3'`, исключая исполнение 083 на PR, но не на push | `bash scripts/gen_ci_steps.sh --check` rc 0 и `TMPDIR=<клон>/tmp bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo .` rc 0: `KLETKI=254 ZELENYE=254 KRASNYE=0`. Ни генератор, ни батарея 218 эту мутацию не красят. `git restore .github/workflows/ci.yml` rc 0. |

ОСТАТОК: К-08 — укусил: мутация PR-условия исполняемого существующего workflow выше не ловится батареей 218 и generator check при зелёном честном соседе. Источник входа — заданная потеря выполнения 083 на PR; механизм — добавление условия к реальному шагу. Это недостаточность проверки, не доказанный дефект честного main; `config/judges-policy.json` station `testFinding=residual`: очередь architect, ловец reviewer оценки честности. Не утверждается, что прочие гейты CI мутацию также пропускают.
ОСТАТОК: К-03 — не укусил: указанный PR-вызов 083 rc 0 и живой main l3 success.
ОСТАТОК: К-16 — вне узкого вызова; атака не проводилась, прежние ловцы reviewer/CI.

## Границы

Блокирующих нарушений в заданном узком срезе не обнаружено; иных советов нет. Полный verify_antiplacebo, полный повтор всех стабов 218 и прочие классы атак, соседние предметы и остальные обязательства 218 не исследовались. SourceCanon не объявлен; архитектура 188 не применима. Предыдущие вердикты f/g прочитаны через `git show`, rc 0. Модель: `bash scripts/models_actual.sh --tsv --bind --session Adversary218h | tee <копия>/tmp/j/trace.tsv` rc 0: `adversary openai-codex/gpt-6.1-terra allowed Adversary218h 8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc`; `bash scripts/check_sud_model.sh --verdict adversary --trace <копия>/tmp/j/trace.tsv --object 8fc7944b3fe348ed3a3a47b9b312c4eb8b1228dc --session Adversary218h --assigned-model openai-codex/gpt-6.1-terra` rc 0, `СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт adversary материализуется`.
