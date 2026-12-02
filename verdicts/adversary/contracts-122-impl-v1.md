accept
OBJECT=877c6c339bb92e2f6ba10da10e6ef2d88077e3bd

СУД: репо=dev-harness; предмет=122; фаза=impl-v1; роль=adversary; вызов=1 (полный, повтор после внешнего обрыва предыдущего захода; круг не потрачен); модель-план=advisor → openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adversary122c. Кандидат неизменяемый OBJECT; судейская ветка wip/122/adversary. Предыдущий независимый заход Adversary122b прерван внешним SIGTERM и его ESCALATE не принят, но ниже явно использованы его измеренные результаты, которые задание разрешает не повторять.

Блокирующего нарушения production на достижимом входе не установлено. Эффективная станционная judges.policy.testFinding=residual: недостаточность теста при честном production — остаток architect, не FAIL. Мутация сама по себе не доказывает ошибку поставленной реализации.

## Проверка и контроль

- Прочитаны v7, его схема и канон, production, наблюдатель и CASES/STABS. Сравнение diff от 27cfc28aea860dd1eb4546772ef9daf39eb742d8: ровно scripts/ci_preflight.sh и sdacha_122.md; старый путь Г2 остаётся после отдельной ветви v7, разбор CLI расширен новыми ключами. Выход, strict JSON и соответствие схеме, профиль/origin/ревизии/изоляция до команды, получение run до исполнения, одноразовый checkout, typed env, station и RESULT проверены по коду и имеющимся клеткам. Область остатка контракта: правильность продуктовых lane и доверенного поставщика — за пределами witness; ловцы — product lanes, изоляция станции, reviewer и actual required на точном HEAD. Строк НЕ ЗАЩИЩАЕТ с адресным ловцом adversary и номерами К-NN в тексте 122 не найдено.
- Предыдущий судья: `bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . --cell w7` на OBJECT rc=0, WITNESS122 TOTAL=56 GREEN=56 RED=0; положительный контроль честного production. С тем же тестом и только старым `scripts/ci_preflight.sh` из 27cfc28ae: rc=1, GREEN=1 RED=55. Это подтверждает красное→зелёное, не является отдельным повтором текущего судьи.
- Предыдущий судья: `bash scripts/check_sdacha.sh . contracts/122-ci-proekta.md --run` rc=0, «СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=9)», 764.58 с. Лист исполнил model, stabs, catalog, sintaksis, полный repo и w7; индивидуальные счётчики этим агрегированным выводом не заявляются.
- Отдельный текущий прогон в SSH-клоне: `bash scripts/pre_critic.sh --repo . contracts/122-ci-proekta.md` rc=0, «КРИТИК: дверь зелёная», 531.50 с. Красные подписи внутренних проб — ожидаемые отрицательные контроли. Предыдущий rc143 объяснён внешним SIGTERM оркестратора и не есть результат двери; в этом замере потолок 900 с не сработал.
- PR #1559 OPEN, head=OBJECT; run 46738355243 head=OBJECT, completed/success (gh pr view/gh run view). Предыдущий судья: `bash fixtures/workshop_project/push_produkta_124/red_124.sh` rc=0, 70/70.

## Пять отдельно выполненных мутаций (измерения Adversary122b)

Каждая правка отдельно к свежему `git show HEAD:scripts/ci_preflight.sh` внутри scratch, затем `bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . --cell w7`. Это не адресные STABS witness_probe.py; честный контроль выше.

1. `if proc.returncode:` → `if proc.returncode == 1:` при local run: rc=1, 55/56, ровно local-rc2 красная (мутант вместо отказа дал успех). Поймана.
2. Сравнение `git(root, 'rev-parse', 'refs/remotes/origin/main') != BASE` → `False`: rc=0, 56/56; base-drift не различает. ОСТАТОК: К-08 — укусил; ловец architect. Достижимое различающее состояние: PLAN.base=--base и обе существуют, но локальный origin/main указывает другой существующий commit. Контракт v7 CLI требует равенства origin/main=base до команды; честный production эту проверку имеет. Нужна отдельная клетка с таким состоянием, а не только уже имеющаяся base-drift, где разнятся PLAN.base и argv.
3. Проверка PG `proc.stdout.strip() != b'18'` → `not proc.stdout.strip()`: rc=1, 55/56, ровно pg-wrong-version красная. Поймана.
4. Удалено сравнение `git(sandbox, 'rev-parse', 'HEAD') != HEAD` после local run: rc=0, 56/56. ОСТАТОК: К-08 — укусил; ловец architect. Достижимый случай — первая локальная команда меняет HEAD внутренней копии без изменения workflow, следующая команда наблюдает HEAD: покрытие текущей source-mutates проверяет именно workflow. Контракт требует исполнение в копии sourceHead, а не подмену checkout; честный production после каждой команды сверяет HEAD. Замечание только к проверке; команды с враждебным доступом за пределы копии отдельно исключены моделью угроз.
5. Удалён `(common / 'objects/info/alternates').exists()` из изоляционной проверки: rc=0, 56/56. ОСТАТОК: К-08 — укусил; ловец architect. Достижим собственный .git с objects/info/alternates; текущая shared-git проверяет gitfile, не alternates. Контракт v7 CLI прямо запрещает alternates до команды; честный production проверку содержит.

## Регресс

В текущем SSH-клоне, последовательно с `&&`, rc=0 у всех: `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh --stabs`; `bash fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.sh`; `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo` и `--stabs`; `bash fixtures/workshop_project/ops_ci_artifacts_196/red_ops_ci_artifacts_196.sh --stabs`; `bash fixtures/workshop_project/mob_ci_artifacts_local_197/red_mob_ci_artifacts_local_197.sh --stabs`; `bash fixtures/workshop_project/check_zones_incr_207/red_check_zones_incr_207.sh --repo .` (50/50). Отдельно 140 без флага rc=0, KLETKI 245 KRASNYH 0. В registry/ci-steps.tsv нет ключа *-195-*; ключи 122 и 124 измерены предыдущим судьёй, 196/197/207 — текущим.

Известный остаток 195 перемерен: `bash fixtures/workshop_project/potrebiteli_116_195/red_potrebiteli_116_195.sh` rc=1, 13/14; k187a: «замер маппинга отсутствует (контракт правит писателя scripts/freeze_contract.sh scripts/done_contract.sh)», k187b зелена. Это не CI-ключ 195 и не дельта production 122; ловец — владелец семейства 195 / architect. Назван отдельно, не записан как зелёный регресс.

`process_ekrany_140` не выполнен судьёй: среда /zones/ даёт UNSAFE_SESSION_ROOT, как указано в задании. Внешнее свидетельство оркестратора `/tmp/dev-harness-verify/evidence-122/ekrany.log`: на OBJECT process rc=0, F0_RESULTS CHECKS=33 BAD=0; это не собственный прогон судьи. Суд не блокирован средой целиком.

Копия судьи: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/t988dc5302/m`; WORKTREE задания — только адрес доставки. Scratch-клон оставляется до появления коммита вердикта в основном репозитории согласно roles/adversary.md; push запрещён.
