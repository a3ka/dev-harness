# Сдача 177 — контрпримеры подключения библиотеки

Кандидат: wip/177/n6/architect, база bfff47b157d04f0f25f64156f136c0450dccee93 (int-носитель PR #1632).
Прочитаны полный вердикт Reviewer177c и .review/2026-12-04-01.md
из origin/wip/177/reviewer-c; закрываются К-01/К-05 и совет С-1.
Дельта этой правки — только SDACHA.md. Production реализован implementer-ом
в 57cd85e26 и исправлен в 6981f46a4; контракт и rc-команды сохранены.
W = bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh.
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.
Миры — tmp/zony177 внутри собственной копии, удаляются TemporaryDirectory.

## Двери

- Модель · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --model · 0 · 0
- Стабы · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --stabs · 0 · 0
- Каталог · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --catalog · 0 · 0
- Синтаксис · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --sintaksis · 0 · 0
- Репо после реализации · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --repo . · 0 · 0
- Спецификация · bash scripts/check_spec_ready.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Проводка-грамматика · bash scripts/check_provodka.sh --grammar . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Потребители · bash scripts/check_consumers.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Census · fixtures/workshop_project/zony_proektnyj_reestr_177/reference.py --context-missing · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh --repo . contracts/177-zones-proektnyj-reestr.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери выше на базе bfff47b15; реализованное production, ожидаемый и фактический rc 0 · - · -
- К-02 · чисто · вход: задание 177 и полный вердикт Adversary177c; инварианты frozen/177/1 сохранены · - · -
- К-03 · чисто · вход: прежние клетки и исторические объекты сохранены; соседние батареи неизменны · - · -
- К-04 · чисто · вход: дельта этой правки — только fixtures/workshop_project/zony_proektnyj_reestr_177/SDACHA.md · - · -
- К-05 · чисто · вход: production исправлен implementer-ом в 6981f46a4; неизменные rc-команды контракта зелёные на доставленном дереве · - · -
- К-06 · чисто · вход: прежний run отличает timeout/синтаксис/отказ инструмента от RESULT_RC; относительное имя разрешимо в обоих cwd · - · -
- К-07 · чисто · вход: --model запускает настоящий CLI/Bash API/Git/jq, включая все новые клетки · - · -
- К-08 · чисто · вход: build.py MUTATIONS связывает каждый новый мутант с различающей клеткой и RESULT_RC · - · -
- К-09 · чисто · вход: K1/K2 и допустимые срок 2099-12-31, области * и dir/*; ROOT/init отдельно для другого repoId и недоступного SHA · - · -
- К-10 · чисто · вход: K1 сверяет rc 1, пустой stdout и все семь точных FAIL-пар; API сверяет rc и потоки; кеши — снимки trace2/jq · - · -
- К-11 · чисто · вход: ожидания и снимки реестров/HEAD в памяти до вызова; K1 снимает оба разных реестра · - · -
- К-12 · чисто · вход: TSV судит прежний читатель 228, Git/jq настоящие; AST/bash -n/pinned shellcheck · - · -
- К-13 · н/п · только синтетические профильные данные · - · -
- К-14 · чисто · вход: reference, HONEST_DOUBLE_JQ и HONEST_CONTEXT_KEY проходят все клетки до мутантов · - · -
- К-15 · чисто · вход: --catalog и независимый AST-подсчёт дали 41/24/24; source.json сверяется раннером · - · -
- К-16 · чисто · вход: рисковый класс и граница доверенной среды не изменены · - · -
- К-17 · н/п · станционный предмет без продуктовой модели 188 · - · -

## Дельта

- К-08 · клетка · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --stabs · 0 · 0
- К-14 · клетка · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --model · 0 · 0

Способ — клетка: снятие/сужение инвариантов не разрешено, форматный канон
не доказывает выбор реестра и применение действительных строк.
Пары задаются build.py, не контрактом:

| Клетка | Мутант | Наблюдение |
|---|---|---|
| cli-library-link (K1) | library-link-name | Дом по имени ссылки вместо физической библиотеки; пустой install, разрешающий linked; нужны все семь отказов CLI |
| api-library-relative (K2) | library-relative-init | Относительное имя разрешено при init из нового cwd вместо фиксации абсолютного имени при source |
| api-cache-root-repo (K3 с init) | cache-root-sha-only | Тот же доступный SHA, другой ROOT/repoId; сохранённое разрешение не должно пережить init |
| api-until-future (K4) | dated-row-skipped | Действительная строка со сроком 2099-12-31 должна разрешать |
| api-scope-star (K5) | star-scope-skipped | Область * должна разрешать file |
| api-scope-directory (K6) | directory-scope-skipped | Область dir/* должна разрешать dir/file |

## Решение по ROOT

Выбран контракт повторного init после задания нового ROOT. Цитата frozen/177/1,
строка 29: «Новый opt-in API owner_override_project_init без аргументов после
задания ROOT включает дополнительный источник только для check_zones».
Строка 39 называет шов «настоящий Bash API lib_owner.sh», строка 43 требует
конформного входа. Поэтому новая клетка api-cache-root-repo сохраняет SHA,
меняет корень и текущий repoId, затем вызывает init; прежняя api-cache-root
меняет Git-корень с тем же repoId и недоступным SHA, также с init. Обе требуют
[0,1,1] и нулевую дельту процессов на повторном запросе в новом контексте.
Смена ROOT без повторного init не объявлена новым обязательством: это остаток
протокола вызова, ловец — проверка качества/reviewer при изменении API.

## Измерения

Свои измерения Architect177s на базе bfff47b157d04f0f25f64156f136c0450dccee93
в собственной копии. Команды запускались последовательно, каждая фоном;
rc и секунды сняты /usr/bin/time. Результаты заменяют числа прежней базы.

| Команда | rc | Секунды | Результат |
|---|---:|---:|---|
| W --repo . | 0 | 10.61 | KLETKI=41 KRASNYE=0 |
| W --stabs | 0 | 40.49 | STABS=24 ZHIVYH=0 |
| bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --repo . | 0 | 76.05 | KLETKI=198 ZELENYE=198 KRASNYE=0 |
| bash fixtures/workshop_project/check_zones_incr_207/red_check_zones_incr_207.sh --repo . | 0 | 77.82 | KLETKI=50 ZELENYE=50 KRASNYE=0 |
| bash fixtures/workshop_project/incr_pustoe_okno_217/red_incr_pustoe_okno_217.sh --repo . | 0 | 15.17 | KLETKI=41 ZELENYE=41 KRASNYE=0 |
| bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo . | 0 | 90.56 | KLETKI=254 ZELENYE=254 KRASNYE=0 |

Расхождений с числами Reviewer177c на том же OBJECT нет; различается время.
В --stabs reference, HONEST_DOUBLE_JQ и HONEST_CONTEXT_KEY прошли 41/0.
library-relative-init пойман своей api-library-relative: expected=0 actual=1,
stdout/stderr пустые. Мутант library-link-name пойман своей cli-library-link.
Сопоставление мутантов клеткам осталось в build.py; контракт не менялся.

## Граница и наблюдение процесса

Production после implementer проверен на базе bfff47b15: W --repo . дал
rc 0, KLETKI=41 KRASNYE=0. Живая приёмка Complior-agent, CI/done и тег ядра
этой пачкой не проверялись. Push не выполняется.
Процессное наблюдение: после ремонта production лист сдачи должен описывать
доставленное дерево, а не оставлять ожидаемое красное предыдущей базы.
Закрытие К-01/К-05/С-1 — актуализация только листа и один check_sdacha --run;
общая А-NN-запись возможна только в main, не в этой wip.

## Последовательная дверь сдачи

Команда на доставленном дереве с pinned shellcheck из заголовка:
`bash scripts/check_sdacha.sh . contracts/177-zones-proektnyj-reestr.md --run`.
Бюджеты/таймауты и обязательства не менялись.
Единственный прогон Architect177s на базе bfff47b15 с актуализированным листом:
rc 0, 236.89 с (/usr/bin/time), итог дословно:
«СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=2)».
Модель, стабы, каталог, синтаксис и остальные команды дверей/дельты выполнены
этим прогоном с заявленными rc; отдельные времена этих вложенных команд
не измерялись. После прогона добавлена только эта запись результата.

