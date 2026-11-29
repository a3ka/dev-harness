accept
OBJECT=56810cde0e2e57355306bd87a341b4b1001c1d4f
СУД: repo=dev-harness; предмет=122; фаза=v7; роль=critic; вызов=3/2 (узкий по решению консультанта m3056, путь А); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit122v7d; SHA=56810cde0e2e57355306bd87a341b4b1001c1d4f; предыдущий=accept вызова 2 (49c4871b2); исключение=m3056 путь А. Фактическую модель и независимость сверяет оркестратор.

## Область и результат

Узкий вызов на изменённом OBJECT, прежний accept не пересуживается. `git diff 49c4871b2cfe73b163b22e7d6ef401af448c30f0 HEAD` показывает только contracts/122-ci-proekta.md: добавлена потребительская проба после spawn_agent и прежняя census-строка перенесена в конец. Обязательства и критерии не изменены, фикстуры не тронуты. Мутации не проводились: дельта только текста.

`bash scripts/check_consumers.sh . contracts/122-ci-proekta.md` — rc 0 после получения frozen-тегов 122. `bash scripts/check_spec_ready.sh . contracts/122-ci-proekta.md` — rc 0, `OK`. Строка пробы соответствует разбору `scripts/check_consumers.sh:355-390`: выделенная команда исполняется через `sh -c` из корня. `cat scripts/consumers.d/*.tsv | wc -l` — 6.

## Регресс

`B=fixtures/workshop_project/ci_proekta_122`; `TMPDIR=/tmp/dev-harness-verify`; `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`. Команды исполнены последовательно одним фоновым заданием:

- `bash $B/red_ci_proekta_122.sh --model` — rc 0: `ИТОГ 122 (model): клеток 74, зелёных 74, красных 0`, `ROOTS122 TOTAL=43 GREEN=43 RED=0`, `WITNESS122 TOTAL=56 GREEN=56 RED=0`.
- `bash $B/red_ci_proekta_122.sh --stabs` — rc 0: `ROOTS122 STABS=36 CAUGHT=36`, `WITNESS122 STABS=19 CAUGHT=19`, `AGGREGATE122 STABS=1 CAUGHT=1`.
- `bash $B/red_ci_proekta_122.sh --catalog` — rc 0: `ROOTS122 CASES=43 STABS=36`, `WITNESS122 CASES=56 STABS=19`, `AGGREGATE122 CASES=11 STABS=1`.
- `bash scripts/pre_critic.sh --repo . contracts/122-ci-proekta.md` — rc 0, `КРИТИК: дверь зелёная`.
- `bash scripts/check_sdacha.sh . contracts/122-ci-proekta.md --run` — rc 0, `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=9)`.

## Карта классов

К-01: чисто — check_consumers rc0, check_spec_ready rc0, pre_critic и check_sdacha --run rc0; вход: дифф OBJECT к вызову 2.
К-02: без изменений с вызова 2
К-03: без изменений с вызова 2
К-04: без изменений с вызова 2
К-05: без изменений с вызова 2
К-06: без изменений с вызова 2
К-07: чисто — check_spec_ready rc0, check_consumers rc0; model 74/74, ROOTS 43/43, WITNESS 56/56.
К-08: без изменений с вызова 2
К-09: без изменений с вызова 2
К-10: без изменений с вызова 2
К-11: без изменений с вызова 2
К-12: без изменений с вызова 2
К-13: без изменений с вызова 2
К-14: без изменений с вызова 2
К-15: чисто — census scripts/consumers.d/*.tsv: 6 строк; catalog rc0.
К-16: без изменений с вызова 2
К-17: без изменений с вызова 2
