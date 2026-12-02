# Сдача 177 — контрпримеры подключения библиотеки

Кандидат: wip/177/architect, база b96dd114526449cf3b36752d1a6097c1f535dea9.
Прочитан полный вердикт Adversary177c из origin/wip/177/adversary,
commit 201405202, verdicts/adversary/contracts-177-impl-v1.md.
Production, контракт, реестры, CI и батареи 228/207/217/218 не менялись.
W = bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh.
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck.
Миры — tmp/zony177 внутри собственной копии, удаляются TemporaryDirectory.

## Двери

- Модель · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --model · 0 · 0
- Стабы · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --stabs · 0 · 0
- Каталог · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --catalog · 0 · 0
- Синтаксис · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --sintaksis · 0 · 0
- Красное production до исправления · bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --repo . · 1 · 1
- Спецификация · bash scripts/check_spec_ready.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Проводка-грамматика · bash scripts/check_provodka.sh --grammar . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Потребители · bash scripts/check_consumers.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/177-zones-proektnyj-reestr.md · 0 · 0
- Census · fixtures/workshop_project/zony_proektnyj_reestr_177/reference.py --context-missing · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh --repo . contracts/177-zones-proektnyj-reestr.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери выше; ожидаемое красное production записано как rc 1, не как завершённое исправление · - · -
- К-02 · чисто · вход: задание 177 и полный вердикт Adversary177c; инварианты frozen/177/1 сохранены · - · -
- К-03 · чисто · вход: прежние клетки и исторические объекты сохранены; соседние батареи неизменны · - · -
- К-04 · чисто · вход: дельта только fixtures/workshop_project/zony_proektnyj_reestr_177/ · - · -
- К-05 · чисто · вход: неизменённые rc-команды контракта; production остаётся красным до implementer · - · -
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

Все команды запускались последовательно. Секунды — /usr/bin/time.

| Команда | rc | Секунды | Результат |
|---|---:|---:|---|
| W --repo . | 1 | 33.76 | KLETKI=41 KRASNYE=2, ровно K1/K2 |
| W --model | 0 | 107.09 | 41/0 у reference и обоих честных вариантов |
| W --stabs | 0 | 108.57 | STABS=24 ZHIVYH=0 |
| W --catalog | 0 | 0.16 | KLETKI=41 STABS=24 BINDINGS=24 |
| W --sintaksis | 0 | 0.20 | SYNTAX rc=0 |
| bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --repo . | 0 | 118.61 | 153/153/0 |
| bash fixtures/workshop_project/check_zones_incr_207/red_check_zones_incr_207.sh --repo . | 0 | 253.42 | 50/50/0 |
| bash fixtures/workshop_project/incr_pustoe_okno_217/red_incr_pustoe_okno_217.sh --repo . | 0 | 45.99 | 41/41/0 |
| bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo . | 1 | 153.89 | 71/8/63; PR_MODE, RC, DIAGNOSIS, UNBOUNDED_HISTORY |

Регресс 218 на предписанной базе не зелёный: frozen-clean RED rc=0 PR_MODE;
charter-explicit-owner и frozen-explicit-late-tag сообщают PR_INTERFACE_ABSENT.
Это не таймаут. Чужие production-файлы/клетки не исправлялись; требуемый rc 0
не достигнут. Числа 153 у 228 и 71 у 218 относятся к дереву этой базы, не к
196/254 из вердикта на другом OBJECT.

Первый --stabs поймал library-relative-init с rc 2 (неразрешимое scripts/..).
После этого K2 получил существующий каталог scripts и во втором cwd, чтобы
наблюдать неверный реестр, а не несуществующий путь. Финальный прогон через
check_sdacha должен повторить модель/стабы/production на этом граничном входе.

Независимый AST-подсчёт без импорта cells/MUTATIONS: AST_CENSUS KLETKI=41
STABS=24 BINDINGS=24; rc 0. Исторические байты и SHA256 не менялись.

## Граница и наблюдение процесса

Production после implementer, живая приёмка Complior-agent, CI/done и тег ядра
не проверены этой пачкой. Push не выполняется.
Процессное наблюдение: клетка относительного подключения должна различать
выбранный реестр при разрешимом имени в обоих cwd, а не считать отсутствие
каталога свидетельством нужного дефекта. Закрыто существующим scripts в новом
cwd; общая А-NN-запись возможна только в main, не в этой wip.

## Последовательная дверь сдачи

Первый check_sdacha --run: rc 1, 702.89 с, отказ среды:
«ОТКАЗ: строка 49: таймаут 300 с команды: bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh --model».
Предшествующие строки, включая двери --model/--stabs и дельту К-09,
завершились с заявленными rc. Лишнее повторение той же команды в дельте К-09
удалено: К-09 остаётся в карте, те же клетки проверяются полным --model К-14.
Бюджеты/таймауты и обязательства не менялись.

Повтор check_sdacha --run с тем же pinned shellcheck: rc 0, 544.87 с:
«СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=2)».
Перед повтором выполнены финальные W --repo . (rc 1, 50.43 с,
KLETKI=41 KRASNYE=2) и W --stabs (rc 0, 220.59 с, STABS=24 ZHIVYH=0).
В финальном --stabs library-relative-init даёт ровно expected=0 actual=1,
с пустыми stdout/stderr; все три честных варианта проходят 41/0.
Предыдущие измерения в таблице сохранены как история отдельных запусков.

Финальные красные строки production дословно:

```
KRASNO cli-library-link RESULT_RC: expected=1 actual=0 stdout=b'' stderr=b'\n\xd0\xbf\xd1\x80\xd0\xbe\xd1\x86\xd0\xb5\xd1\x81\xd1\x81\xd0\xbd\xd1\x8b\xd1\x85 \xd0\xb2\xd0\xbd\xd0\xb5 \xd1\x81\xd1\x83\xd0\xb4\xd0\xb0:\n\n\xd0\xb7\xd0\xb0\xd0\xbc\xd0\xbe\xd1\x80\xd0\xbe\xd0\xb6\xd0\xb5\xd0\xbd\xd0\xbd\xd1\x8b\xd1\x85 \xd0\xba\xd0\xbe\xd0\xbd\xd1\x82\xd1\x80\xd0\xb0\xd0\xba\xd1\x82\xd0\xbe\xd0\xb2: 1 \xc2\xb7 \xd0\xbe\xd0\xb1\xd1\x8a\xd1\x8f\xd0\xb2\xd0\xbb\xd0\xb5\xd0\xbd\xd0\xbd\xd1\x8b\xd1\x85 \xd0\xb0\xd0\xb2\xd1\x82\xd0\xbe\xd1\x80\xd0\xbe\xd0\xb2: 1 \xc2\xb7 \xd0\xba\xd0\xbe\xd0\xbc\xd0\xbc\xd0\xb8\xd1\x82\xd0\xbe\xd0\xb2 \xd0\xb2 \xd0\xb4\xd0\xb8\xd0\xb0\xd0\xbf\xd0\xb0\xd0\xb7\xd0\xbe\xd0\xbd\xd0\xb0\xd1\x85: 7 \xc2\xb7 \xd0\xbf\xd1\x80\xd0\xbe\xd0\xb2\xd0\xb5\xd1\x80\xd0\xb5\xd0\xbd\xd0\xbe \xd0\xbf\xd0\xbe \xd0\xb7\xd0\xbe\xd0\xbd\xd0\xb0\xd0\xbc: 7\n'
KRASNO api-library-relative RESULT_RC: expected=0 actual=1 stdout=b'' stderr=b''
KLETKI=41 KRASNYE=2
```
