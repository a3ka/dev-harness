FAIL
OBJECT=add0f09d18d679a336e64405b1215327241aede9
СУД: repo=dev-harness; предмет=234; фаза=реализация v2 (носитель от main 1698933af); роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary234p; SHA=add0f09d18d679a336e64405b1215327241aede9; предыдущий=wip/234/adversary2 (ESCALATE БЛОК-СРЕДЫ, OBJECT 0e78e748c; круг не потрачен); исключение=нет.

## БЛОКИРУЕТ — разные владельцы репозиториев смешиваются по basename

ОБЯЗАТЕЛЬСТВО: frozen 234/2, пункт 2 — адреса stationRepo и обоих projects задаются профилем, PR выбираются по ним, профильные паузы сохраняются, переименование репозитория не требует правки Python. Конформный контрпример — два `owner/repo` с одинаковым basename: уникальность basename здесь не требуется (в отличие от групп замка).

СОСТОЯНИЕ: в штатном `ORCH_TABLO_CONFIG` заданы станция `a3ka/dev-harness`, mob `one/shared`, back `two/shared`, `pr=true` у обоих, отсутствующие журналы; контролируемый gh отвечает на запросы двух разных репозиториев их настоящей формы PR. У обоих зелёный CI и branch `wip/741/implementer`, номера соответственно 41 и 42. `gh api repos/one/shared/contents/harness.project.json?ref=main` возвращает registry=`registry`, его pauzy.tsv содержит `741\t2026-01-01\towner\treturn`; у `two/shared` файл пауз пуст. Это допустимая конфигурация из данных, не подмена доверенной установки агентом.

НАБЛЮДЕНИЕ: `ops/server/user/orch-tablo:315,333-342,367-376` обрезает полное имя до `split('/')[1]`, а `pauzy_pr` индексирует этим же общим basename. Последний проект стирает паузы первого. Выполнена реальная `python3 ops/server/user/orch-tablo` с `PATH=<своя-копия>/.adv234-scratch/bin:/usr/bin:/bin`, `ORCH_TABLO_CONFIG=<своя-копия>/.adv234-scratch/two-same.json`; rc 0, строки `СТОИТ … PR shared#41` и `СТОИТ … PR shared#42`, итог 5. Контроль с единственным изменением второго repo на `two/distinct` (`two-distinct.json`, тот же gh, его идентичный PR #42 и пустые паузы): rc 0, `ПАУЗА PR shared#41 … согласовал owner; вернуться: return`, `СТОИТ … PR distinct#42`, итог 4. То есть пауза одного проекта исчезает от имени другого. Другая наблюдавшаяся форма того же класса: stationRepo `a3ka/dev-harness`, проект `other/dev-harness` с реальным для тестового gh зелёным PR #42 на wip/741: rc 0, строка PR отсутствует; при переименовании только станции на `a3ka/station-other` появляется `СТОИТ … PR dev-harness#42`. Механизм — фильтр станционных PR после потери owner. Это production-дефект, а не только слабость батареи. Закрывающее свойство: сопоставление и паузы сохраняют полную идентичность репозитория, отдельно проверены одинаковые basename у двух проектов и станции/проекта.

## ОСТАТОК / неполный обязательный регресс

`config/judges-policy.json` задаёт `testFinding=residual`. Мутация только тестовой защиты при честном production не блокирует сама по себе:

- ОСТАТОК К-09, ловец architect, проверка reviewer: в отдельной копии `scripts/zamok_predmeta.sh:320` удалено только `and .cap==(.cap|floor)`. `bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh --repo .adv234-scratch/mutrepo` → rc 0, `KLETKI 40 KRASNYH 0`. Допустимый источник повреждённой конфигурации — `mob.cap=1.5`; на том же входе честный скрипт с `--help` → rc 1 `ОТКАЗ: GROUP_CONFIG_INVALID`, мутант → rc 2 usage, т.е. дошёл после пропущенной валидации. Не считать rc 2 успехом: это свидетель, что валидация была отключена, а не что предметный запуск прошёл. Модель и production здесь честны; адресная клетка должна различать дробный cap, не только ноль.
- Обязательная команда frozen 234/2 п.5 `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh` → rc 2, хотя основная часть сообщает `KLETKI 245 KRASNYH 0`: `CLOSURE_CONTROL /tmp/odin140-closure-…/scripts/zamok_predmeta.sh n01-registry-dangling: closure-235: нет точного отказа: 'ОТКАЗ: GROUP_CONFIG_INVALID\n'`. `fixtures/workshop_project/odin_agent_140/closure_235.py:59-68` копирует замок и зависимости, но не `config/subject-groups.json`, который замок 234 требует до closure. Следовательно контроль в новой совместной конфигурации судит отсутствие данных, не closure. Это не красная предметная клетка и не отказ ОС; обязательное доказательство полного регресса отсутствует. По политике residual дефект тестового мира — очередь architect/владелец 140/235, не отдельное утверждение о production-дефекте. Нужен замер полной команды после исправления мира без ослабления клеток. 140/235 после done сами по себе не пересуждались: замечание о связке с предметом 234 и его обязательном регрессе.
- В `НЕ ЗАЩИЩАЕТ` frozen 234/2 нет строк с ловцом adversary и именами К-NN; строк с обязательной формой `ОСТАТОК: К-NN — …` для этой роли нет. Отдельно внешний атакующий профиль и живые полномочные правки установки не выдаются за доверенные.

## Батареи и мутации

Команды исполнялись последовательно на собственной копии, без сети; `--repo .` относится к OBJECT. Положительный контроль обязателен и выполнен:

| Проверка / мутация | Наблюдение |
|---|---|
| `W --repo .` | rc 0, `KLETKI 40 KRASNYH 0`; не обнаруживает блок выше |
| `W --model` | rc 0, `KLETKI 40 KRASNYH 0` |
| `W --stabs` | rc 0, `STABY 22 SVJAZI 27 ZHIVYH 0` |
| 175 `red_tablo_demo_175.sh --repo .` | rc 0, `175 WORLDS cells=53 green=53 red=0`; не обнаруживает коллизию выше |
| 235 `python3 fixtures/workshop_project/zakryt_spawn_235/context.py` | rc 0 `FROZEN_SOURCES=139 INTERSECTIONS=365` |
| 172 `bash fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.sh` | rc 0, 16 честных клеток и адресные стабы caught |
| 185 `red_pre_judge_leak_185.sh --repo`, затем `--stabs` | оба rc 0; clean/dirty/missing зелены, семь стабов caught |
| 997 `bash fixtures/ops_server/orch_loop_997/probe.sh --cases` | rc 0 `997 observed=34 mismatches=0` |
| 140 `python3 fixtures/workshop_project/odin_agent_140/process_ekrany_140.py --repo . --evidence <копия>/.adv234-scratch/evidence` | rc 0, `F0_RESULTS CHECKS=33 BAD=0`; honest проходит, forged/mode/foreign/session/model отклонены, обычная дверь вызывается |
| `scripts/zamok_predmeta.sh:320`, в отдельной копии `if false && ! jq …` | `W --repo <копия-мутант> --cell groups-duplicate` rc 1 `RED groups-duplicate` |
| там же, `GRP_HARNESS_REPO=dev-harness` вместо jq | `--cell groups-harness` rc 1 `RED groups-harness` |
| config групп: cap=0, cap=1.5, лишний ключ, одинаковый repo; по одному в отдельной установке | каждый `bash <копия>/scripts/zamok_predmeta.sh --uchet …` rc 1, stdout пуст, stderr ровно `ОТКАЗ: GROUP_CONFIG_INVALID`; до разбора и START |
| мир 140 без установочного `harness.project.json` | процесс rc 1 `CHECKS=33 BAD=27`, честный special получает `PROCESS_EKRANY_CONFIG`, обычные клетки продолжают прежнюю дверь |
| мир 140 с профилем без `processEkrany.policyBlob` | rc 1 `CHECKS=33 BAD=27`, special получает `PROCESS_EKRANY_CONFIG` |
| мир 140 с `mob.cap=0` в установочном groups | rc 1 `CHECKS=33 BAD=2`; ordinary/prose-only получают `GROUP_CONFIG_INVALID`, honest special остаётся OK; проверялась граница обычной двери, а не выдуманный отказ специального прохода |
| `ops/server/user/orch-tablo:464`, безусловный backend вместо проверки журнала | 175 `--repo <копия-мутант>` rc 1 `cells=53 green=0 red=53`, включая `back_bez_sessii` |
| `orch-tablo:247`, заменить `matches(CONFIG['projects'][key]['sessions'])` на `matches([])` | W `--cell back-sessions-absent` rc 1: absent/stale/removed OK; present/renamed RED — адресная нейтрализация |
| `orch-tablo` заменить `raise SystemExit(127)` | W `--cell dashboard-tokens` rc 1 `RED dashboard-tokens`, отказ не засчитан успехом |
| Удаление проверки целочисленности cap | полный W rc 0, живой мутант — остаток выше |

Носитель изучен по `git log --oneline 1698933af..add0f09d1` и diff замка/табло; инициализация jq-групп идёт до чтения GRP/CAP, `klass171` остаётся отдельной функцией. `lib_agent_state.sh` выбирает общую постоянную базу; три участника используют `ORCH_RESTART_MARKER`. Это чтение не заменяет полные регрессы всех путей. Зоны: diff старого носителя просмотрен списком, полная механическая проверка включения каждого пути в frozen-зоны не выполнена.

## НЕ проверено

Стаб отсутствующего инструмента в PATH и пустого каталога источника отдельно не предъявлены; кириллица/пробел в именах, чужой repo в пустом профиле, подмена политики конкретно из рабочего checkout отдельным новым опытом, полный 161/104/090/080/085/093/074 и полный новый прогон миров 172/185 с собственными мутациями не исследованы. Предыдущий reviewer `verdicts/review/contracts-234-impl-v4.md` в доступном OBJECT и локальной истории клона не найден; его советы не удостоверены. Прогоны 140/185 сами создают временные настоящие Git-миры; штатная live-система и GitHub не затронуты. Модель-факт требует отдельной трассы и проверки оркестратором; строка запуска не заменяет трассу.
