accept
OBJECT=8895a80f0ddcf5e46d6d1669a0102a4f978bbd6e
СУД: repo=dev-harness; предмет=242; фаза=реализация v1 (носитель от main 43fe6fffe); роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary242; SHA=8895a80f0ddcf5e46d6d1669a0102a4f978bbd6e; предыдущий=critic accept verdicts/critic/contracts-242-v1.md ea6772e0f; исключение=нет

## Итог и границы

Блокирующего нарушения production на проверенных входах не найдено. Есть воспроизведённый остаток батареи для architect ниже. `python3 -B scripts/judges_policy.py resolve --repo <копия>` rc0: `testFinding=residual`; честность production оценена когнитивно, ловец reviewer. Сверена дельта с frozen/contracts/242/1 и предыдущим critic: изменены только три файла зоны implementer, автор и коммиттер `implementer <implementer@dev-harness.local>`. В проверенной копии `pwd=/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Adversary242`, HEAD OBJECT, ветка wip/242/adversary; `pre_judge.sh setup --repo <копия> --object <OBJECT> --subject 242 --role adversary` rc0. Модельный trace: `adversary openai-codex/gpt-6.1-terra allowed Adversary242 8895a80f0ddcf5e46d6d1669a0102a4f978bbd6e`; `check_sud_model.sh --verdict adversary --trace <копия>/tmp/j/trace.tsv --object <OBJECT> --session Adversary242 --assigned-model openai-codex/gpt-6.1-terra` rc0.

## Проверки

B = `bash fixtures/workshop_project/sh7_a_check_staged_242/red_sh7_a_242.sh`, TMPDIR=<копия>/tmp/j. На OBJECT последовательно:

```
B --repo .       rc=0  KLETKI 33 KRASNYH 0
B --model        rc=0  KLETKI 33 KRASNYH 0
B --stabs        rc=0  STABY 13 ZHIVYH 0
B --catalog      rc=0  KLETKI 33 STABY 13
B --sintaksis    rc=0  (VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck)
python3 -B fixtures/workshop_project/sh7_a_check_staged_242/context.py  rc=0  FROZEN_SOURCES 139 INTERSECTIONS 320
```

В --repo все 33 клетки напечатали OK и EFFECT=True; включая main/detached/non-wip, ошибки symbolic-ref, 9 форм и 9 outside, empty-identity, control и три mint. Все 13 стабов --stabs: NAMED_RED True HONEST_NEIGHBOR True. В отдельном SSH-клоне OBJECT внутри <копия>/.adv242-scratch, scratch за пределами этого клона, `VERIFY_ANTIPLACEBO_SCRATCH=<копия>/tmp/j/ap bash scripts/verify_antiplacebo.sh --scope check_staged` rc0, `SCOPED: барьеров 1 из выборки — не для приёмки`, `барьеров: 1 · фикстур: 33 · предъявлено красным повторным прогоном: 33`. В том числе `case_vetka_detached` и `case_vetka_rabochij_na_main` отдельно напечатали `повторный прогон красный кодом 1 — «вне своей ветки wip/»`.

Сравнение legacy 080 — один и тот же одноразовый SSH-клон, последовательно checkout базы и OBJECT, TMPDIR внутри <копия>/tmp/j; `bash fixtures/dver_bugfiks_080/red_dver_bugfiks_080.sh` на каждом rc1, одинаковые строки:

```
клетка стаб-s1: stab_rc=0 clean_rc=0 (ожидалось РАЗЛИЧИЕ)
стаб-пак: 8/9 поймано, диффпроба 9/9
честная часть: 31/31 зелёная
080-батарея ОТКАЗ: батарея красная: стабы=8/9 дифф=9/9 честные=31/31
```

`stub_s9.sh:190–265`: env-bot без frozen-зоны выходит «не судится» до веточного блока; сам s9 не менялся, его собственные строки выше `stab-s9: caught (s_rc=0 c_rc=1)` и `diff-s9: green (clean stub на чистом входе rc=0)` на обоих объектах. Это не доказывает отсутствие других исторических дефектов.

## Мутации

Исполнял каждую отдельно в одноразовом SSH-клоне OBJECT с восстановлением исходного файла после набора; команда `TMPDIR=<копия>/tmp/j python3 -B <копия>/tmp/j/mutations.py` rc0, каждая строка ниже — отдельный запуск `B --repo .`. Краснота означает сравнение полных труб/rc/эффекта, не обязательно различие rc. Дополнил адресный зонный вариант командой `<копия>/tmp/j/zone_probe.py` rc0.

| Мутация | rc батареи | Наблюдение |
|---|---:|---|
| все ветки warning | 1 | RED main, detached, non-wip, branch-error, branch-error-output; KRASNYH 5 |
| зона отключена только на wip/018/architect | 1 | RED foreign, foreign-outside (rc0 вместо 1), future-foreign; KRASNYH 3 |
| убрать ::warning:: | 1 | RED foreign и прочие warning/outside, KRASNYH 14 |
| убрать stderr warning | 1 | RED foreign и прочие warning/outside, KRASNYH 14 |
| ошибка symbolic-ref допускается | 1 | RED detached, branch-error, branch-error-output; KRASNYH 3 |
| снять страж ветки | 1 | RED main, detached, non-wip, warning и др.; KRASNYH 19 |
| warning только групповым веткам | 1 | RED foreign, similar, suffix, outside и др.; KRASNYH 12 |
| регистронезависимое сравнение текущей ветки | 0 | KLETKI 33 KRASNYH 0 — не поймана |

Самостоятельный реальный Git-контроль `<копия>/tmp/j/case_probe.py` rc0: живая `wip/018/implementer`, текущая `wip/018/IMPLEMENTER`, автор implementer, staged `src/allowed.txt` в зоне. OBJECT: rc0, stderr `ПРЕДУПРЕЖДЕНИЕ: вне своей ветки wip/…`, stdout начинается с `::warning::`. Та же проверка с одной подменой буквального сравнения на регистронезависимое: rc0, stderr пустой, stdout только `judged: src/allowed.txt`, `src/`, `ok: staged…`. Различие не искусственный запрет: Git реально создаёт этот ref, а контракт И1–И2 требует буквального сравнения и записи предупреждения. Производственный OBJECT на этом соседе корректен.

ОСТАТОК: К-09 — укусил. Батарея не различает регистронезависимую подмену существующего сравнения, хотя честный сосед предъявлен выше; очередь architect, ловец reviewer. По эффективной политике это замечание к тесту при честном production, не блок реализации.

`<копия>/tmp/j/failure_probe.py` rc0: подставной git `symbolic-ref` печатает непустой собственный wip и выходит 1 либо 127; OBJECT в обоих случаях rc1 `ОТКАЗ: вне своей ветки wip/ … detached HEAD`. Пустой индекс: rc0 `нечего судить: staged пуст`. Это отдельные от модели попытки ошибки, отсутствующего инструмента в PATH и пустого входа; запертый вывод не принят за успешное определение ветки.

## Остатки границы угроз

- ОСТАТОК: К-16 — укусил: `B --repo .` rc0, `OK foreign rc=0 expected=0 EFFECT=True` при настоящей чужой wip и разрешённом staged. Это сознательно пониженная R-0589 граница, не обход staged-зоны; ловцы журнал/reviewer и независимые механизмы перечислены контрактом.
- ОСТАТОК: К-16 — укусил: `B --repo .` rc0, `OK no-spawn-main rc=0 expected=0 EFFECT=True` и `OK suffix-only rc=0 expected=0 EFFECT=True`; при отсутствии живой собственной ветки прежняя премиса отсутствует. Подмена identity/обход хука/враждебная среда отдельно не атакованы; ловцы spawn/доставка, доверенная CI и reviewer.
- ОСТАТОК: К-03 — не укусил в пределах дельты: `git diff --name-only 43fe6fffeb5295a0087e4bea12a34e72b2479559 8895a80f0ddcf5e46d6d1669a0102a4f978bbd6e` rc0, только два case и scripts/check_staged.sh, без check_zones/freeze_contract. Иные исторические отказы B и кап C не исследованы; ловцы check_zones/freeze_contract.

## Не проверено

Реальный GitHub CI/журнал, hostile Git/runtime при общем uid, identity owner, работоспособность внешних ловцов доставки и хука. Невозможные по Git-грамматике NUL/control, пробел и пустые компоненты имени ref не выдаются за проверенные ветки; staged control проверен батареей. CR/LF в допустимых настоящих именах веток Git не создаются; % проверен escaped-branch. Независимая атака будущими тегами на origin мира не проводилась; клетки future-* изменяют refs installation, и предыдущий critic отдельно предъявил изменение refs мира. Продолжение staged-zone для остальных не перечисленных допустимых имён не исчерпывающе проверено.
