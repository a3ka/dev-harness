accept
OBJECT=f14c4e88ec95fe678f3d802562a361b53b84b22c
СУД: repo=dev-harness; предмет=229; фаза=v2; роль=critic; вызов=1/1 полный; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit229c; предыдущий=accept v1 серия; исключение=нет.

Суд ограничен механическими строками потребителей по R-0383, а не новым судом поведения v1. Дословное разрешение проверено в теле коммита f14c4e88; diff frozen/229/1..OBJECT текста контракта добавляет только три строки потребителей и census. Автор Architect229g и судья — разные сессии: `models_actual.sh --bind --session Architect229g` rc 0 (architect, openai-codex/gpt-6.1-sol, allowed), `--session Crit229c` rc 0 (critic, openai-codex/gpt-6.1-terra, allowed). Назначение critic → apex-sol → gpt-terra — config/agent_models.json. Фактическую модель в строку СУД добавляет orchestrator.

Контракт `contracts/229-g1-g9-judges-policy.md:88-90,302`: все три зарегистрированных потребителя freeze_contract.sh получили исполнимые пробы, census — последняя строка; `cat scripts/consumers.d/*.tsv | wc -l` rc 0: `6`. Обёртка копирует настоящие scripts и выбранную семью и вызывает настоящий verify_antiplacebo, не меняя его. Команды прогона ниже исполнены на свежем локальном клоне ровно OBJECT; TMPDIR и scratch внутри моей копии. В основной судейской копии при старте были посторонние staged-изменения 218, они не включаются в коммит вердикта; повторные потребительские двери выполнены также на чистом клоне.

## Карта классов

К-01: чисто — check_sdacha --run и pre_critic на чистом OBJECT-клоне rc 0; precision-gate rc 0.
К-02: чисто — R-0383 в задании Architect229g и буквальная строка владельца в commit f14c4e88; diff frozen/229/1..OBJECT.
К-03: чисто — context.py на живых frozen-тегах rc 0, 209 blobs, 150 пересечений, MISSING 0; замороженные инварианты не изменены.
К-04: чисто — diff 7acf83eed..OBJECT: только контракт и семья architect; контракты 116/140/234 входят в census живых frozen, реализаторские зоны не менялись.
К-05: чисто — три добавленные команды contracts/229-g1-g9-judges-policy.md:88-90 исполнены на чистом клоне с rc 0.
К-06: чисто — удаление копирования scripts даёт rc 127, а не зелёную пробу; см. сырой вывод мутации.
К-07: чисто — все три пробы и check_consumers на свежем OBJECT-клоне rc 0; check_sdacha и pre_critic rc 0.
К-08: чисто — существующий выбор scope заменён на другой, честный drill rc 0, мутант rc 1 с отсутствием фикстур; сырые выводы ниже.
К-09: чисто — поддерживаемые входы drill_contract_change и spawn_agent проверены по отдельности, иной scope отвергается case в обёртке.
К-10: чисто — сырой вывод называет конкретные case, зелёный контроль и повторный красный прогон, не только декларацию.
К-11: чисто — сравнение выполнено в новом Git-клоне OBJECT; antiplacebo запускает реальные скопированные скрипты и фикстуры.
К-12: чисто — использован существующий scripts/verify_antiplacebo.sh и прежняя ready-проба, нового валидатора нет.
К-13: н/п — механическая дельта не вводит секреты или сетевые учётные данные.
К-14: чисто — оба честных scope зелёны на независимом клоне; не добавлены предикаты фильтра входа.
К-15: чисто — census `cat scripts/consumers.d/*.tsv | wc -l` rc 0, вывод 6; --model и --stabs rc 0: 139 клеток, 41 стаб, 55 связей.
К-16: чисто — контракт:4 сохраняет рисковый класс; модель угроз и поведенческая граница diff не изменены.
К-17: н/п — контракт станции, новой продуктовой модели, consumes/writers архитектуры 188 нет.

## Двери и исполнение

Перед каждой из дверей с реестром выполнялся `git fetch origin --tags --force`; precision/census/consumers/sdacha/pre_critic выполнялись последовательно с паузой не менее 10 с. Повторов из-за красной сдачи не было. Выводы и rc:

```text
check_precision_gate.sh . contracts/229-g1-g9-judges-policy.md: rc 0
OK
python3 fixtures/workshop_project/judges_policy_229/context.py: rc 0
FROZEN 210 BLOBS 209 OVERLAPS 150 MISSING 0
check_consumers.sh . contracts/229-g1-g9-judges-policy.md: rc 0
(нет вывода)
check_sdacha.sh . contracts/229-g1-g9-judges-policy.md --run: rc 0
СДАЧА: лист зелёный (двери=4 карта=17/17 дельта=2)
SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/229-g1-g9-judges-policy.md: rc 0
  ok   гейт предпосылок: PREDPOSYLKI_OK secrets=0 variables=0 environments=0 settings=2
  ok   гейт трека:
  ok   дверь архитектуры 187а: ARCH_187A_SKIP: проект не в режиме 187а (repoId/пин модели)
  ok   модель угроз красна
  ok   потолки красны
  ok   проводка красна
КРИТИК: дверь зелёная
```

Сдаточная дверь также прошла в основной копии с тем же результатом; pre_critic также rc 0. На клоне три последовательные пробы, все rc 0 (полный вывод):

```text
bash fixtures/check_check_contract_ready/doc_048/probe_zhivoy_vyzov_048.sh
  ok   (зоны) без зон → RC≠0, названо «зон»
  ok   (зонаформ) малформед «ЗОН» → RC≠0, названо «зон»
  ok   (проба) зелёная проба → RC≠0, названо «проб»
  ok   (пробаф) проба на несуществующий файл → RC≠0, названо «проб»
  ok   (счёт) рассогласованный счёт → RC≠0, названо «счёт»
  ok   (арбитраж) несуществующий арбитражный пункт → RC≠0, названо «арбитраж»
  ok   (готов) готовый контракт → RC=0 + «OK» в выводе
check_check_contract_ready: ветви «all» зелены
bash fixtures/workshop_project/judges_policy_229/probe_consumers_229.sh drill_contract_change
SCOPED: барьеров 1 из выборки — не для приёмки
  ok   drill_contract_change/case_procedura_ne_prinjata.sh: зелёный контроль есть, повторный прогон красный кодом 1 — «по процедуре не принято»

барьеров: 1 · фикстур: 1 · предъявлено красным повторным прогоном: 1
bash fixtures/workshop_project/judges_policy_229/probe_consumers_229.sh spawn_agent
SCOPED: барьеров 1 из выборки — не для приёмки
  ok   spawn_agent/case_bez_identichnosti.sh: зелёный контроль есть, повторный прогон красный кодом 1 — «HEAD не main»
  ok   spawn_agent/case_octal_sdvig_znachenija.sh: зелёный контроль есть, повторный прогон красный кодом 1 — «уже существует»

барьеров: 1 · фикстур: 2 · предъявлено красным повторным прогоном: 2
```

Дополнительный прогон неизменённой батареи на чистом клоне, не пересуд поведения:
```text
bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --model: rc 0
KLETKI 139 STABY 41 SVJAZI 55
KLETKI 139 KRASNYH 0
bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --stabs: rc 0
KLETKI 139 KRASNYH 0
STABY 41 SVJAZI 55 ZHIVYH 0
```

## Независимые мутации обёртки

На одноразовом клоне OBJECT удалена существующая операция `cp -a "$ROOT/scripts" "$WORK/repo/scripts"`; команда `bash fixtures/workshop_project/judges_policy_229/probe_consumers_229.sh drill_contract_change` вернула rc 127. Это отказ отсутствующего инструмента, не выдаётся за предметную красную клетку:

```text
bash: /home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/t9cd43e15a/m/tmp/critic229/mutant/fixtures/workshop_project/judges_policy_229/tmp/consumer229.D0Wrjz/repo/scripts/verify_antiplacebo.sh: No such file or directory
```

Во второй мутации восстановлено копирование, а существующий аргумент `--scope "$scope"` заменён на `--scope spawn_agent`; тот же поддерживаемый вход drill_contract_change, команда и rc 1:

```text
SCOPED: барьеров 1 из выборки — не для приёмки
  FAIL spawn_agent.sh: нет фикстур — ожидается fixtures/spawn_agent/case_*.sh

барьеров: 1 · фикстур: 0 · предъявлено красным повторным прогоном: 0
расхождений: 1 · прогон оставлен в /home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/t9cd43e15a/m/tmp/critic229/mutant/fixtures/workshop_project/judges_policy_229/tmp/consumer229.q4afCT/scratch/run-2070369
```
