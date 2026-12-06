accept
OBJECT=586f15d250f7033b5b7ff2858c49bba260eaedd7
СУД: repo=dev-harness; предмет=201; фаза=реализация frozen/contracts/201/2; роль=adversary; вызов=6 (адресный по слову владельца R-0528; восстановление блоков Adv201V5b); сессия=Adv201g; модель-план=config/agent_models.json; SHA=586f15d250f7033b5b7ff2858c49bba260eaedd7

## Исход суда

РАЗРЕШИЛ-ВЛАДЕЛЕЦ (R-0620, R-0631, R-0644 / V-0222 вариант б): 1-я строка переведена ESCALATE->accept для штатной постановки done/contracts/201/2 (6 вызовов adversary без production-блоков, Rev201b ACCEPT на 586f15d250f7033b5b7ff2858c49bba260eaedd7).

К-08 восстановленного списка закрыт в двух названных атаках. Полное подтверждение каждого обязательства v2 и приёмки 187 не получено; accept не объявляется. Это не утверждение о дефекте production и не FAIL продукта. При judges.policy.testFinding=residual замечание только к тесту при честном production не блокирует. Синтетические проверки, перечисленные ниже, не подменяют проверку остальных требований.

Свой repo на `wip/201/adversary`, исходный HEAD — OBJECT. `pre_judge.sh setup --repo "$PWD" --object 586f15d250f7033b5b7ff2858c49bba260eaedd7 --subject 201 --role adversary` → rc 0. Блоб frozen/201/2 и HEAD: оба `ba628aff3e4649e90e6b686bdedc899b5adb546d`. Мутации — только в одноразовых клонах с собственным .git, без push.

## К-08: пропуск census и сравнение M1

Источник входа: замер контракта 201, `cat scripts/consumers.d/*.tsv | wc -l` = 6, и конформные соседние миры новых case-файлов. Источник механизма: существующие цикл В2 и сравнение M1 с n в scripts/check_spec_ready.sh. На неизменном объекте `timeout 60 bash scripts/verify_antiplacebo.sh --scope check_spec_ready` → rc 0, фикстур 11, предъявлено 11. Три новых кейса дают нужные причины, честные контроли проходят:
```
ok check_spec_ready/case_v5_census_sravnenie_konstanta.sh: ... «спек-гейт 036: замер расходится: заявлено 6, команда даёт 7»
ok check_spec_ready/case_v5_census_vetv_propushchena.sh: ... «спек-гейт 036: замер расходится: заявлено 7, команда даёт 6»
ok check_spec_ready/case_v5_regression_census_chestnyj.sh: ... «спек-гейт 036: замер расходится: заявлено 6, дерево даёт 7»
барьеров: 1 · фикстур: 11 · предъявлено красным повторным прогоном: 11
```

В одноразовых клонах заменено по одному исходному выражению; выполнялась та же команда. Пропуск: `done < <(printf '%s\n' "$DRAFT_FULL" | grep '^замер: ' || true)` → `done < /dev/null`: rc 1, сырой существенный вывод:
```
FAIL check_spec_ready/case_v5_census_sravnenie_konstanta.sh: барьер остался зелёным на обманном дереве — красное не предъявлено
FAIL check_spec_ready/case_v5_census_vetv_propushchena.sh: барьер остался зелёным на обманном дереве — красное не предъявлено
FAIL check_spec_ready/case_v5_regression_census_chestnyj.sh: барьер остался зелёным на обманном дереве — красное не предъявлено
барьеров: 1 · фикстур: 11 · предъявлено красным повторным прогоном: 8
расхождений: 3
```
Константа: `if [ "$M1" -ne "$n" ]; then` → `if [ "$n" -ne 6 ]; then`: rc 1:
```
FAIL check_spec_ready/case_v5_census_sravnenie_konstanta.sh: барьер остался зелёным на обманном дереве — красное не предъявлено
ok   check_spec_ready/case_v5_census_vetv_propushchena.sh: зелёный контроль есть, повторный прогон красный кодом 1 — «спек-гейт 036: замер расходится: заявлено 7, команда даёт 6»
FAIL check_spec_ready/case_v5_regression_census_chestnyj.sh: нет положительного контроля — фикстура обязана предъявить барьер ЗЕЛЁНЫМ до порчи, иначе вечно-красный барьер неотличим от работающего
барьеров: 1 · фикстур: 11 · предъявлено красным повторным прогоном: 9
расхождений: 2
```

Грубые контроли: в отдельном клоне подменён вход в check_spec_ready на `exit 127`, `exit 1`, `exit 0`; для каждого `timeout 60 bash scripts/verify_antiplacebo.sh --scope check_spec_ready/case_v5_census_vetv_propushchena` → rc 1. Сырые причины соответственно: «барьер вышел кодом 127 ... это неудача запуска, а не отказ по предмету»; «нет положительного контроля»; «барьер остался зелёным на обманном дереве». Ранее предъявленные два обхода К-08 пойманы; это не доказывает покрытие всех обязательств.

## Живые клетки и стабы двери

Команда `bash fixtures/workshop_project/done_dver_soderzhatelnaja_201/red_done_dver_201.sh --repo .` → rc 0, `CELLS=62 STABS=0 FAILURES=0`; `--model` → rc 0, `CELLS=62 STABS=0 FAILURES=0`; `--stabs` → rc 0, `CELLS=62 STABS=27 FAILURES=0`. Стабы исполняют модель, а не изменённый production. Выборка:
```
GREEN a-verdict-posle-zamorozki: rc=0 expected=0
GREEN a-accept-staroj-versii: rc=1 expected=1 reason=предшествует последней заморозке
STAB s-a-prinimaet-ljubuju-versiju caught @ a-accept-staroj-versii
STAB s-a-object-bez-svjazi caught @ a-object-do-zamorozki
STAB s-a-staraja-zamorozka caught @ a-dve-zamorozki
STAB s-a-tolko-rodoslovnaja caught @ a-drevo-object-do-realizacii
GREEN b-produkt-vlito: rc=0 expected=0
STAB s-b-vlitost-ne-proverjaetsja caught @ b-produkt-object-mimo-main
STAB s-b-api-vsegda-vlito caught @ b-vneshnij-ne-vlit
STAB s-b-mesto-po-umolchaniju-stancija caught @ b-mesto-neizvestno
STAB s-b-mesto-iz-rabochego-fajla caught @ b-legacy-rabochaja-zapis
GREEN v-riskovyi-sopostavimyj-object: rc=0 expected=0
STAB s-v-adversarij-ne-trebuetsja caught @ v-riskovyi-bez-adversarii
STAB s-v-risk-iz-rabochego-fajla caught @ v-legacy-rabochaja-zapis
STAB s-v-object-adversarija-ignoriruetsja caught @ v-riskovyi-drugoj-object
GREEN g-arch-v-skobkah: rc=0 expected=0
STAB s-g-arch-kak-podstroka caught @ g-archive
STAB s-g-arch-tolko-literalno caught @ g-arch-v-skobkah
```

Карта по обязательствам: инв. 1 vmax/свежесть/OBJECT/тождество — живые клетки + мутации модели, команды и rc выше; инв. 2 продукт/станция/API/реестр — живые клетки + мутации модели; инв. 3 класс и same-OBJECT — живые клетки + мутации модели; инв. 4 arch — живые клетки + мутации модели. Это свидетельство перечисленных ветвей, не отдельная мутация каждого подпункта.

Инв. 0 и пересечения 038, 094, 168, 184, 187, 992, 996 — полного отдельного различающего исполнения каждого обязательства нет. ПЕРЕСЕЧЕНИЯ orchestrator CI/реестров и architect 187 — полного отдельного различающего исполнения каждого пересечения нет. Миграция всех 13 blob и подстановок — независимого полного перемера нет. Дополнительные режимы пустого входа, инструмент вне PATH и ответ из соседнего поля — отдельно не исполнены. Старый accept v4 относится к frozen/201/1 и не переносится на v2; независимость всех ранее доказанных ветвей здесь не утверждается.

## 187 и rc-команды

Команда `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo .` в последовательности с `--model`, `--stabs`, `rezhim_996/probe.py --matrix` начата с ограничением инструмента 300 секунд. Вывод обрывается до итоговой строки CELLS и до напечатанного rc; инструмент сообщил wall time 997.38 s, не предоставив rc первой команды. Последующие команды и их rc не наблюдались. Последняя строка: `GREEN path-unresolved-zero-present: rc=0 expected=0 reason=вне модели: provenance.json`. Это не зелёная приёмка 187 и не предметный отказ; аномалия таймаута сообщена инструменту QA. Приёмка 187/996 здесь остаётся непроверенной.

`bash scripts/check_spec_ready.sh . contracts/201-done-dver-soderzhatelnaja-sverka.md` → OK rc 0; `bash scripts/check_provodka.sh . contracts/201-done-dver-soderzhatelnaja-sverka.md` → rc 0; `bash scripts/check_precision_gate.sh . contracts/201-done-dver-soderzhatelnaja-sverka.md` → OK rc 0; `bash scripts/check_threat_model.sh . contracts/201-done-dver-soderzhatelnaja-sverka.md` → «секция валидна (ЗАЩИЩАЕТ 9 буллет(ов), НЕ ЗАЩИЩАЕТ 9 буллет(ов))» rc 0; `bash scripts/check_ceilings.sh .` → «потолки в порядке» rc 0; `cat scripts/consumers.d/*.tsv | wc -l` → 6. Для этих декларативных проверок отдельные мутации не предъявлялись. `check_sdacha --run` не повторялся по прямому запрету задания; `gen_ci_steps.sh --write` не выполнялся в судейской копии.

## Остатки

В разделе НЕ ЗАЩИЩАЕТ нет строк с идентификатором К-NN и ловцом adversary; обязательных строк ОСТАТОК: К-NN нет.
