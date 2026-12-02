FAIL
OBJECT=b0a43bdf2963be9ec945cf6890e8778b509df310

СУД: repo=dev-harness; предмет=234; фаза=контракт v+1 (v2: граница миграции миров батарей 140/172/185; слово владельца R-0445 (V-0024) через консультанта m3563); роль=critic; вызов=1/3 по v+1 (v1: FAIL fca81edd1, accept fdc41792f); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit234-2; модель-факт=openai-codex/gpt-6.1-terra (контекст запуска; сверка с трассой оркестратором обязательна); SHA=b0a43bdf2963be9ec945cf6890e8778b509df310; предыдущий=critic accept v1 (verdicts/critic/contracts-234-v1.md, OBJECT fdc41792f; frozen/contracts/234/1); исключение=нет.

Суд ограничен дельтой v2 и новым листом, а не повторным полным судом v1. Прежние блоки v1 не переоткрыты. Дополнительная проверка старых батарей вызвана разрешением править именно их миры. Авторы — architect, судья не автор; фактическая независимость и отсутствие fallback подлежат сверке по трассе до материализации.

## Находки

БЛОКИРУЕТ fixtures/workshop_project/vynos_znachenij_234/SDACHA.md:31 — отсутствует обязательное свидетельство исходного состояния и полная адресная разбивка дельты.
ОБЯЗАТЕЛЬСТВО: задание суда п. (г) требует привести в листе команды и rc состояний батарей 140/172/185 до миграции; п. (д) требует ряд на каждое из четырёх изменений дельты. Свидетельство не заменяется зелёными формальными дверями.
СОСТОЯНИЕ: в разделе «Дельта» лист даёт три машинных ряда, объединяя совместимость и границу зон, и прямо исключает поведенческий регресс; наблюдённых команд и rc 140/172/185 до миграции там нет.
НАБЛЮДЕНИЕ: check_sdacha --run возвращает 0 и «дельта=3» при отсутствии требуемых исходных измерений и четвёртого ряда. Причина — форма листа проверяется вместо наличия названного свидетельства. Нужны четыре адресных ряда и воспроизводимые измерения с точным объектом, командами, rc и причиной красного либо честно названный отказ среды; не выдавать ожидаемое красное за наблюдённое.
ПРОИСХОЖДЕНИЕ: дельта
КЛАСС: К-01

СОВЕТ contracts/234-vynos-zashityh-znachenij.md:75,99 — ОСТАТОК architect; ловец reviewer: запрет изменения проверок и CASES проверяется содержательным сравнением diff, а не названной командой, которая сама различает нарушение. При честном production это риск тестовой проверки, не production-FAIL по judges.policy.testFinding=residual. Адресная мутация в одноразовом клоне удалила существующий вход `dirty` только из списка --repo пробы 185; --stabs остался rc 0 (сырой вывод ниже). До реализации 234 нельзя утверждать, что весь будущий регресс на таком кандидате зелёный. Reviewer обязан сравнить три diff с базой и проверить сохранение клеток, ожиданий, проверок и CASES; отдельно убедиться в настоящей поимке старых мутантов, а не отказе среды.

СОВЕТ fixtures/workshop_project/vynos_znachenij_234/SDACHA.md:6 — ожидаемое заданием `git diff -M --stat` не показало rename: выведены два изменённых пути (архив +124, лист +143/-107). При этом blob архива `a57c5c897ff114692f3894c99fe962b960a06dd2` совпадает с заданным; само несовпадение эвристики rename не доказывает потерю байтов. Ловец reviewer.

## Карта классов

К-01: блок — отсутствие исходных замеров и четвёртого ряда листа.
К-02: чисто — вход R-0445 из задания и git diff frozen/contracts/234/1^{commit} HEAD по контракту: область копирования, три пересечения и три команды регресса объявлены.
К-03: чисто — git show frozen/contracts/140/7^{commit}:contracts/140-odin-agent-na-predmet.md, 172/2 и 185/1: соответствующие семейства в зонах architect; новые пересечения ограничены миграцией мира.
К-04: чисто — diff зон: добавлены только process_ekrany_140.py, red_predverie_172.py, probe.py; precision rc 0.
К-05: чисто — вход: пункт 5 контракта, команды и rc 0 после реализации; bash -n всех названных shell-путей rc 0.
К-06: чисто — вход F --repo: отказ UNSAFE_SESSION_ROOT rc 2, не красная клетка; мигрированный кандидат не предъявлен.
К-07: н/п — реализованный общий кандидат ещё не существует; достижимость после миграции остаётся приёмкой реализации.
К-08: чисто — прежние обязательства v1 сохранены diff; слабость проверки сохранности батареи отдельно в остатке.
К-09: чисто — вход diff v1/v2: новых видов конформного входа нет; прежний вердикт contracts-234-v1.md.
К-10: чисто — вход: добавленные регрессы ссылаются на полные команды из registry/ci-steps.tsv:283,296,302.
К-11: чисто — вход diff v1/v2: расположение оракулов не изменено.
К-12: чисто — вход diff v1/v2: новые валидаторы не введены.
К-13: н/п — секретные входы дельтой не вводятся.
К-14: н/п — новый запрещающий исполняемый предикат дельтой не введён.
К-15: блок — отсутствуют обязательные исходные rc и четвёртый ряд; дверь показывает 3 ряда, а не четыре.
К-16: чисто — вход: модель угроз и класс риска не изменены diff, рисковый класс сохранён.
К-17: н/п — продуктовая архитектура 188 не объявлена, новых writers в дельте нет.

## Свидетельства

База: fetch origin wip/234/critic main --tags --force; switch -C wip/234/critic FETCH_HEAD; HEAD = OBJECT. `git diff frozen/contracts/234/1^{commit} HEAD -- contracts/234-vynos-zashityh-znachenij.md`: изменены совместимость, п.5 регресса, зона с границей и три пересечения; инварианты, модель угроз и остальные критерии неизменны. Коммит 7e9e583a5 содержит строку РАЗРЕШИЛ-ВЛАДЕЛЕЦ. `git show` 140/7, 172/2 и 185/1 подтвердил зоны семейства; 140/7 — высший доступный тег, 140/6 остаётся указанным в старой совместимости. Команды 140/172/185 совпадают с реестром; shell-файлы проходят bash -n rc 0.

Последовательно на OBJECT:
```
$ bash scripts/check_spec_ready.sh . contracts/234-vynos-zashityh-znachenij.md
OK
rc=0
$ bash scripts/check_provodka.sh --grammar . contracts/234-vynos-zashityh-znachenij.md
rc=0
$ bash scripts/pre_critic.sh --repo . contracts/234-vynos-zashityh-znachenij.md
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=3
  ok   гейт трека:
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
  ok   сдаточный лист красен
КРИТИК: дверь зелёная
rc=0
$ bash scripts/check_sdacha.sh . contracts/234-vynos-zashityh-znachenij.md --run
СДАЧА: лист зелёный (двери=3 карта=17/17 дельта=3)
rc=0
$ bash scripts/check_precision_gate.sh . contracts/234-vynos-zashityh-znachenij.md
OK
rc=0
```

В одноразовом SSH-клоне на OBJECT заменена единственная строка перечисления `('clean', 'dirty', 'local_fake', 'missing_harness',` на `('clean', 'local_fake', 'missing_harness',`, без изменения production. Команда `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --stabs` дала:
```
185 control_no_call ZELENO rc=1
185 mutant_no_call KRASNO rc=1 ... OBJECT_NE_KANONICHEN ... GROUP_CONFIG_INVALID
185 STAB no_call caught
185 control_ignore_rc ZELENO rc=1
185 mutant_ignore_rc KRASNO rc=1 ... OBJECT_NE_KANONICHEN ... GROUP_CONFIG_INVALID
185 STAB ignore_rc caught
185 control_copy_in_project ZELENO rc=1
185 mutant_copy_in_project KRASNO rc=1 ... OBJECT_NE_KANONICHEN ... GROUP_CONFIG_INVALID
185 STAB copy_in_project caught
185 control_wrong_root ZELENO rc=1
185 mutant_wrong_root KRASNO rc=1 ... OBJECT_NE_KANONICHEN ... GROUP_CONFIG_INVALID
185 STAB wrong_root caught
185 control_red_as_green ZELENO rc=1
185 mutant_red_as_green KRASNO rc=1 ... OBJECT_NE_KANONICHEN ... GROUP_CONFIG_INVALID
185 STAB red_as_green caught
185 control_missing_as_green ZELENO rc=2
185 mutant_missing_as_green KRASNO rc=0
185 STAB missing_as_green caught
185 control_fallback_to_local ZELENO rc=2
185 mutant_fallback_to_local KRASNO rc=1 ... OBJECT_NE_KANONICHEN ... GROUP_CONFIG_INVALID
185 STAB fallback_to_local caught
rc=0
```
Вывод выше сокращён по stdout/stderr и временным путям; существенный диагноз показан. Исходная проверка устанавливает замок без `config/subject-groups.json`: после обхода детектора resolver отказывает по другой причине, что не доказывает эффективность самого детектора. Эта мутация — свидетель слабости сохранения входа, не утверждение о дефекте честного production.

`timeout 180 python3 fixtures/workshop_project/odin_agent_140/process_ekrany_140.py --repo . --evidence .critic234-evidence` в клоне внутри зоны: rc 2, `NOT_IMPLEMENTED: UNSAFE_SESSION_ROOT: physical parent outside world: /home/harness/.local/state/dev-harness-sessions/32bcfd57/zamok -> /home/harness/.local/state/dev-harness-sessions/32bcfd57/zamok`. Поэтому исход F здесь не измерен как красный или зелёный; требуется безопасная среда согласно двери, не обход её проверки.

До миграции на OBJECT: bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh — rc 0; bash fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.sh — rc 1, published KRASNO; bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo — rc 1, clean KRASNO из-за OBJECT_NE_KANONICHEN/GROUP_CONFIG_INVALID; тот же скрипт --stabs — rc 0, хотя часть мутантов достигает другого отказа GROUP_CONFIG_INVALID. Эти результаты критика не заменяют обязательный лист автора.

Не проверены: реализованная миграция и её общий регресс, полномочные v+1 предпосылок, живой runtime и независимость по трассе. Заморозка запрещена до устранения блока и нового суда.
