FAIL
OBJECT=cde2cb9329ed6f064940f7a059712c63e86bf9e5
СУД: repo=dev-harness; предмет=241; фаза=контракт v1; роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit241a; модель-факт=openai-codex/gpt-6.1-terra; SHA=cde2cb9329ed6f064940f7a059712c63e86bf9e5; предыдущий=нет; исключение=нет

## Блок

БЛОКИРУЕТ contracts/241-sh7-b-check-zones-istorija.md:85 — обязательная честная модель не выполняет объявленную неизменность результата закреплённого мира при будущих frozen-тегах на origin. КЛАСС: К-07.
ОБЯЗАТЕЛЬСТВО: будущие собственный и чужой frozen-теги вокруг installation не меняют результат прежнего мира; `--model` должен быть честным контролем, а не только зелёной проверкой.
СОСТОЯНИЕ: настоящий отдельный Git-мир `probe.world(..., 'history-zone')` с собственным bare origin и честным `model.honest`, штатный BASE; до запуска кандидата сохранён результат BASE и рассчитана ожидаемая дельта. Затем в отдельном Git installation созданы annotated `frozen/contracts/001/2` и `frozen/contracts/777/1`, и те же будущие теги созданы на bare origin; дерево, refs и индекс судимого мира не менялись.
НАБЛЮДЕНИЕ: команда `python3 -B /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit241a/tmp/j/future.py` завершилась rc0 и напечатала:
```
FIRST 0 SECOND 1 EXPECTED 0
FIRST_EXPECTED True
SAME_RC_STDOUT_STDERR False
SAME_EFFECT True
STDOUT b''
STDERR b'\xd0\x9e\xd0\xa2\xd0\x9a\xd0\x90\xd0\x97: ... missing-remote ...'
```
Вторая stderr декодируется в `ОТКАЗ: реестр заморозок (refs/tags/frozen/*) недоступен: missing-remote`. Источник механизма — уже существующая проверка полноты remote frozen-реестра в закреплённых библиотеках, а не искусственный запрет значения; источник входа — добавление будущих тегов на настоящий origin, прямо названный нормой 237. Проверка батареи создаёт теги лишь в installation (`probe.py:194–201`), а origin мира не меняет, поэтому существующие `history-future-tags`/`fresh-future-tags` не обнаруживают отказ модели. Это нарушение самой обязательной модели, не только замечание к тесту; `testFinding=residual` его не снимает. Закрывающее свойство: честный контроль сохраняет rc, полные трубы и эффект при будущих тегах origin и installation, а настоящая батарея проверяет этот мир, не подавляя исходный отказ реестра без корректной закреплённой границы.

## Проверено до остановки

- `bash scripts/pre_judge.sh setup --repo <копия> --object cde2cb9329ed6f064940f7a059712c63e86bf9e5 --subject 241 --role critic` — rc0.
- `SDACHA_TIMEOUT_SEK=900 SDACHA_BUDZHET_SEK=1800 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh <копия> contracts/241-sh7-b-check-zones-istorija.md --run` — rc0, `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)`.
- `B --repo .` — rc1, `KLETKI 16 KRASNYH 6` (исторические входы); `B --stabs` — rc0, `STABY 8 ZHIVYH 0`, все `NAMED_RED True HONEST_NEIGHBOR True`; честный контроль в выводе `--stabs`: 16 OK. Здесь B — `bash fixtures/workshop_project/sh7_b_check_zones_241/red_sh7_b_241.sh`.
- `B --catalog`, `bash scripts/check_provodka.sh . contracts/241-sh7-b-check-zones-istorija.md`, `bash scripts/check_precision_gate.sh . contracts/241-sh7-b-check-zones-istorija.md` — совместно rc0; каталог 16/8.
- Независимая атака `python3 -B <копия>/tmp/j/attack.py` в одноразовом клоне с собственной .git: замена ancestry на `c != HEAD` — rc1, `RED fresh-parent-zone rc=0 expected=1`, `KLETKI 16 KRASNYH 6`; добавление отказа для пути `plans/outside.md` — rc1, `RED history-zone rc=1 expected=0`, `KLETKI 16 KRASNYH 4`. Второе — синтетический фильтр, не самостоятельный блок. Остальные атаки и отдельные прогоны не выполнены после доказанного блока.

## Карта классов

К-01: чисто — сдаточный лист rc0, проводка и precision rc0.
К-02: чисто — R-0589 цитируется в contracts/241-sh7-b-check-zones-istorija.md:12; внешний источник в дереве поиском не найден.
К-03: н/п — полный анализ прерван по первому доказанному блоку.
К-04: н/п — полный анализ прерван по первому доказанному блоку.
К-05: чисто — приёмочные команды contracts/241-sh7-b-check-zones-istorija.md:91–102.
К-06: н/п — дополнительная атака среды не выполнена.
К-07: блок — честная модель меняет результат при будущих тегах origin.
К-08: чисто — `B --stabs` rc0, 8/8 пойманы.
К-09: н/п — merge и rename не атакованы.
К-10: чисто — наблюдение полных труб и Git-состояния в атаке будущих тегов выше.
К-11: чисто — оракул сохранён до кандидата в `probe.expected` и атаке выше.
К-12: н/п — полный анализ прерван по первому доказанному блоку.
К-13: н/п — предмет не вводит обработку секретов.
К-14: чисто — `--stabs` rc0, все 8 честных соседей зелёные.
К-15: чисто — `--catalog` rc0, KLETKI 16 STABY 8; `--repo` 6 RED.
К-16: чисто — contracts/241-sh7-b-check-zones-istorija.md:5,124–132.
К-17: н/п — продуктовая модель 188 не объявлена, станционный Git-аудит.
