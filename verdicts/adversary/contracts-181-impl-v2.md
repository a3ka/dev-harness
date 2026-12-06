accept
OBJECT=b8c56f4eae90773a1ad65d3ccf2c4c0101a9d72e
СУД: repo=dev-harness; предмет=181; фаза=реализация (frozen/contracts/181/1); роль=adversary; вызов=2; сессия=Adv181d; модель-план=config/agent_models.json; SHA=b8c56f4eae90773a1ad65d3ccf2c4c0101a9d72e

Scoped-повтор Б-1 и дельты 137667d4b..b8c56f4ea. На испытанных состояниях нарушения production не обнаружено; обнаружен остаток теста, эффективная политика testFinding=residual, ловец architect. Это не переоценка полного вызова Adv181b. С-3 закрыт словом владельца R-0613.

## Объект, среда и границы

Копия `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Adv181d` с собственным .git; fetch четырёх веток rc 0; `origin/wip/181/architect-h` равен OBJECT. `git log --format='%h %an/%cn %s' 137667d4b..b8c56f4ea` rc 0: ровно e78defb44 implementer и b8c56f4ea architect. `git diff --stat` rc 0: только scripts/lib_karta_sdachi.sh и пять файлов fixtures/workshop_project/remont_dverej_181/. `git diff --stat 137667d4b b8c56f4ea -- contracts verdicts registry fixtures/workshop_project/sdacha_193 fixtures/workshop_project/karta_vyzova_204 .github` rc 0, пусто; `git diff --quiet frozen/contracts/181/1 b8c56f4ea -- contracts/181-remont-dverej-sdachi-done.md` rc 0.

`pre_judge.sh setup` на wip/181/adversary-c rc 1: `ОТКАЗ: JUDGE_BRANCH_MISMATCH: ветка wip/181/adversary-c ≠ wip/181/adversary`. Повтор той же операции на временной ветке wip/181/adversary, тот же HEAD и та же копия — rc 0. Аналогичная вынужденная временная ветка для pre_judge verdict; коммит на заданной wip/181/adversary-c. Это дефект инструмента, не обход изоляции.

М3: поиск `ls-tree|rev-list|git log|merge-base` в scripts/lib_karta_sdachi.sh и diff правки: два обхода git log --raw и rev-list --objects, точечный merge-base, дополнительных git-вызовов дельта не вносит; ls-tree только в комментарии.

## Остаток проверки: мутант с нулевым blob

В одноразовом клоне tmp/j/mut0 с собственным .git заменено условие `if [ "$ka" = "$kb" ]; then` на `if [ "$ka" = "$kb" ] && [[ "$a" != 0* ]]; then`. Собственный Git-мир: два разных blob одного вызова вводятся одним коммитом; хэши 0cacc1418c543ea264342808c3dc48d726b02086 и 037989646dcc6b56e8c55b7a536f319726d38ef7. `TMPDIR=<копия>/tmp/j python3 -B <копия>/tmp/j/control.py` rc 0: честная карта rc 1 stderr `ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n`; мутант rc 0 stdout `КАРТА: 17/17 зелёный\n`. Это искусственная мутация, не утверждение о production.

`B --repo <копия>/tmp/j/mut0 --door map` (B и TMPDIR ниже) вывел все 21 клетку GREEN, `KLETKI 21 KRASNYH 0`, включая четыре same-commit и линейные соседи; rc асинхронного процесса не доставлен, итог по stdout. Следовательно, батарея не ловит зависимость от значения blob. ОСТАТОК: К-08 — укусил; ловец architect: добавить различающий настоящий Git-мир с 0-prefix; reviewer — честность production. Это остаток теста, не блок М1.

## Остатки контракта (192)

ОСТАТОК: К-16 — не укусил: `git diff 137667d4b b8c56f4ea -- scripts/lib_karta_sdachi.sh` rc 0, дельта проверяет идентичность introducing-коммитов, не проверяет подделку identity при общем uid; граница — изоляция и независимые судьи.
ОСТАТОК: К-16 — не укусил: тот же diff rc 0, содержательную честность вердикта проверка происхождения не доказывает; ловцы critic/adversary/reviewer cognitive-only.
ОСТАТОК: К-16 — не укусил: `git diff --stat 137667d4b b8c56f4ea -- scripts/done_contract.sh` rc 0, пусто; чужие основания done 218/087 не меняются, ловец orchestrator.

## Позитив и независимое свидетельство

B = `bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh`; все батареи с TMPDIR=<копия>/tmp/j, по одной. `B --catalog` rc 0: `KLETKI 56 STABY 17`. `B --model` асинхронно: итог `KLETKI 56 KRASNYH 0`, rc не доставлен, итог по stdout; map-linear обеих дверей RAW_RC 0, same-commit обеих дверей и обоих порядков RAW_RC 1, parallel RAW_RC 1, identical-blob и merged-copy RAW_RC 0.

Reviewer Rev181b на этом же OBJECT самостоятельно испытал обычный и evil-merge оба порядка на обеих дверях, linear и side; same/merge и side rc 1, linear rc 0. Его `B --stabs` rc 0 `STABY 17 ZHIVYH 0`; это его измерение, не собственный прогон. Adv181c отдельно сообщил `B --repo .`: `KLETKI 56 KRASNYH 0`, rc не доставлен, итог по stdout.

## Модель судьи

`bash scripts/models_actual.sh --tsv --bind --session Adv181d | tee <копия>/tmp/j/trace.tsv` и `bash scripts/check_sud_model.sh --verdict adversary --trace <копия>/tmp/j/trace.tsv --object b8c56f4eae90773a1ad65d3ccf2c4c0101a9d72e --session Adv181d --assigned-model openai-codex/gpt-6.1-terra` в цепочке rc 0; две строки `adversary openai-codex/gpt-6.1-terra allowed Adv181d b8c56f4eae90773a1ad65d3ccf2c4c0101a9d72e`, `СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт adversary материализуется`.

## Собственная независимая мутация

В отдельном клоне tmp/j/mut-inverse с собственным .git заменено `ka = kb` на `ka != kb`. `B --repo <копия>/tmp/j/mut-inverse --door map` rc 1: `KLETKI 21 KRASNYH 11`; все четыре map-same-commit-* RED, две map-linear-* RED, map-single, map-parallel и map-identical-blob GREEN. В частности карта same-commit ошибочно rc 0 вместо rc 1, линейная карта ошибочно rc 1 вместо rc 0. Мутация поймана; отличие от удаления защиты — проверены оба направления предиката и диагностические трубы.

## Свой production и настоящие DAG-миры

`B --repo .` async: `KLETKI 56 KRASNYH 0`, rc не доставлен, итог по stdout. Четыре same-commit GREEN RAW_RC 1, linear обеих дверей GREEN RAW_RC 0, parallel GREEN RAW_RC 1.

`TMPDIR=<копия>/tmp/j python3 -B <копия>/tmp/j/dag.py` rc 0: настоящий Git с публичной дверью check_verdict_karta; linear, rename, revert старого blob после второй редакции и вставленный пустой коммит — каждый rc 0 stdout `КАРТА: 17/17 зелёный\n`, stderr пуст. Для identical blob, merged-copy и боковой ветки также свидетельствуют собственные клетки B.

## Карта классов

К-01: чисто — setup rc 0 на временной ветке, catalog rc 0; check_sdacha --run по заданию не запускался.
К-02: ссылка — sourceCanon не объявлен; scoped Б-1 и М1 проверены на настоящих Git-мирах.
К-03: чисто — frozen contract diff --quiet rc 0, прежние семейства в diff отсутствуют; регрессы ниже.
К-04: чисто — git log и diff --stat rc 0, две зоны двух авторов.
К-05: ссылка — команды и доступность rc в измерениях выше, отдельный async итог без rc помечен.
К-06: ссылка — JUDGE_BRANCH_MISMATCH решён временной веткой той же копии и того же HEAD.
К-07: чисто — B --model 56/0, линейный контроль RAW_RC 0; итог stdout без rc.
К-08: ссылка — мутация inverse поймана; 0-prefix-мутант зелёный, остаток architect.
К-09: ссылка — same-commit, linear, parallel, identical, rename, revert, empty и merged-copy выше; все возможные миры не исчерпаны.
К-10: чисто — B --repo сравнивает rc, полные stdout/stderr и UNCHANGED; inverse отличается даже при одинаковом rc.
К-11: чисто — отдельные Git-миры и клоны мутантов со своими .git, ожидание определено до запуска.
К-12: н/п — новых форматных оракулов в дельте нет.
К-13: н/п — секреты вне предмета.
К-14: чисто — map-linear-karta и map-linear-sdacha RAW_RC 0 в B --repo; свой DAG linear rc 0.
К-15: чисто — B --catalog rc 0 56/17; B --repo и --model по stdout 56/0.
К-16: ссылка — три строки НЕ ЗАЩИЩАЕТ и тестовый остаток указаны выше.
К-17: н/п — контракт 181 явно исключает архитектуру 188.

## Не проверено

Полный --stabs самостоятельно не запускался: измерение Rev181b 17/0 приведено отдельно. Пустые ka/kb отдельно не созданы; исчерпывающий перебор DAG не заявляется. Live done 179/218/087, zamok_predmeta --sudit и check_sdacha --run запрещены заданием и не запускались. Не пересуживались неизменённые поверхности без нового риска; атаки exit 127, отсутствие инструмента и пустой ввод приводятся в Adv181b, не повторялись в scoped-дельте.

## Регрессы

`TMPDIR=<копия>/tmp/j bash fixtures/workshop_project/sdacha_193/red_sdacha_193.sh --repo .`: `ИТОГ 193: rc=0 KLETKI=156 ZELENYE=156 KRASNYE=0`; внешний rc async не доставлен, итог по stdout. s13 net-git: rc 2 `NOT_IMPLEMENTED: нет git`; s16 пустой листок: rc 1 `лист без секции «## Двери»`.

`TMPDIR=<копия>/tmp/j bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --repo .`: `ИТОГ 204: rc=0 KLETKI=29 ZELENYE=29 KRASNYE=0`; внешний rc async не доставлен, итог по stdout.

`bash scripts/pre_judge.sh verdict --repo <копия> --file <абсолютный-вердикт>` на временной ветке wip/181/adversary rc 0: `VERDICT_BRANCH=wip/181/adversary`.
