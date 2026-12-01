ESCALATE
OBJECT=877c6c339bb92e2f6ba10da10e6ef2d88077e3bd

СУД: repo=dev-harness; предмет=122; фаза=impl-v1; роль=adversary; вызов=1 (полный, повтор после внешнего обрыва предыдущего захода); модель-план=openai-codex/gpt-6.1-terra (advisor); модель-факт=openai-codex/gpt-6.1-terra; сессия=Adversary122b.

## Не завершено

Отдельный обязательный `bash scripts/pre_critic.sh --repo . contracts/122-ci-proekta.md` в чистом SSH-клоне OBJECT прерван с rc=143 через 785.73 с, без итогового маркера. Последний вывод: гейт предпосылок и трека ok, архитектура 187а SKIP, модель угроз/потолки/проводка красны (это подписи внутренних проб, не итог двери). Источник SIGTERM не установлен. Это не доказанный дефект production; не объявляется ни FAIL, ни accept, ни БЛОК-СРЕДЫ всего суда. В соответствии с заданием при препятствии суд остановлен и передан оркестратору, а не переименован в зелёный. Полный суд и нижеперечисленный регресс не завершены.

До этого `bash scripts/check_sdacha.sh . contracts/122-ci-proekta.md --run` rc=0 за 764.58 с: `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=9)`. Это не заменяет отдельный прерванный pre_critic: в листе он выполняется с SDACHA_OKRUG=1.

## Проведено

- Настоящий `bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . --cell w7` rc=0, `WITNESS122 TOTAL=56 GREEN=56 RED=0`; честный контроль в том же прогоне зелён.
- Старый production `git show 27cfc28aea860dd1eb4546772ef9daf39eb742d8:scripts/ci_preflight.sh` в scratch при актуальной батарее: та же команда rc=1, `TOTAL=56 GREEN=1 RED=55`; у 55 клеток субъект rc=2 `неизвестный ключ: --witness-plan`.
- Лист `check_sdacha --run` отдельно исполнил свои 13 дверей, включая model, stabs, catalog, sintaksis, полный repo и w7, и подтвердил заявленные rc=0. Индивидуальные счётчики этой агрегированной дверью не выводятся; самостоятельных замеров их счётчиков здесь не заявляю.
- `bash fixtures/workshop_project/push_produkta_124/red_124.sh` rc=0, `клеток 70, зелёных 70, красных 0`.
- `gh pr view 1559 --repo a3ka/dev-harness --json headRefOid,state`: OPEN, headRefOid=OBJECT; `gh run view 46738355243 --repo a3ka/dev-harness --json headSha,status,conclusion`: headSha=OBJECT, completed/success.
- `process_ekrany_140` судьёй не выполнен: среда `/zones/` запрещена его проверкой UNSAFE_SESSION_ROOT. Внешнее свидетельство оркестратора `/tmp/dev-harness-verify/evidence-122/ekrany.log`: на OBJECT `F0_RESULTS CHECKS=33 BAD=0`, rc=0; там же 185 --repo rc=0 и 172 rc=0. Это не собственные прогоны судьи.

## Пять собственных мутаций production

Все замены — отдельно в scratch-клоне поверх неизменённого `git show HEAD:scripts/ci_preflight.sh`; после каждой вызвана одна и та же команда `bash fixtures/workshop_project/ci_proekta_122/red_ci_proekta_122.sh --repo . --cell w7`. Это не мутации из STABS модели; контроль честного production выше.

1. `if proc.returncode:` → `if proc.returncode == 1:` в обработке локальной команды: rc=1, 55/56, ровно `local-rc2` RED: субъект rc0 `CIPREFLIGHT_WITNESS_OK`, вместо отказа.
2. Сравнение `git(root, 'rev-parse', 'refs/remotes/origin/main') != BASE` → `False`: rc=0, 56/56; имеющаяся `base-drift` не замечает эту замену. ОСТАТОК К-08, ловец architect: отдельное достижимое состояние, где PLAN.base=--base совпадают между собой, но отличаются от origin/main. Честный production сравнение содержит; это замечание к тесту, не доказанный production-дефект.
3. `proc.stdout.strip() != b'18'` → `not proc.stdout.strip()` в проверке PG: rc=1, 55/56, ровно `pg-wrong-version` RED: субъект rc0 вместо отказа.
4. Удалено сравнение `git(sandbox, 'rev-parse', 'HEAD') != HEAD` после local-команды: rc=0, 56/56; ни одна клетка не замечает. ОСТАТОК К-08, ловец architect: наблюдение изменения HEAD внутреннего checkout между local-командами; действительная обязанность и достижимость входа требуют отдельной оценки.
5. Удалено `(common / 'objects/info/alternates').exists()` из изоляционной проверки: rc=0, 56/56; ни одна клетка не замечает. ОСТАТОК К-08, ловец architect: положительный собственный clone и отдельный clone с alternates; честный production эту проверку содержит.

## Границы

Не выполнены самостоятельные отдельные прогоны 140 --stabs, 172, 185 --repo/--stabs и всех оставшихся реестровых 195/196/197/207; также не перемерена отдельно известная красная k187a. Их нельзя считать зелёными по этому вердикту. Известный предел листа 900 с на pre_critic не подменяется утверждением о причине наблюдавшегося rc143. Архитектурные остатки `НЕ ЗАЩИЩАЕТ v7` не атакованы отдельными сценариями; исследование неполно. Склонность к трём зелёным мутациям выше классифицирована как остаток проверки при честном production, а не как блокирующее нарушение кандидата.

Копия судьи: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/tf3b2c7a3f/m`, ветка `wip/122/adversary`; scratch-клон внутри копии. WORKTREE задания — только адрес доставки.
