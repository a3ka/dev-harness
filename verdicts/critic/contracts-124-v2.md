accept
OBJECT=ffd6d091cff202a99e2cfe492c4abab8af3beb86

СУД: repo=dev-harness; предмет=124; фаза=контракт v+1 (v2: исполнитель merge продуктового PR — ведущая сессия сама по §Автономия, слово владельца R-0455 через консультанта m3638; круг v2c: числа и перечень клеток приёмки по прогону батареи, слово владельца R-0484 через консультанта m3685); роль=critic; вызов=1/3 по v+1 на НОВОМ sha (ВТОРОЙ запуск роли на этом sha: Crit124c прервана 19:49Z без вердикта по БЛОКУ СРЕДЫ за 27 с — в копии судьи локальная ветка wip/124/critic стояла на старом диагностическом коммите 61f1628cd, git switch -c отказал rc 128; задание исправлено на git switch -C, release obryv_bez_verdikta 19:53Z, круг D11 не потрачен; предмет заведён до 2026-10-24: прежний порядок «три круга по предмету с созывом арбитра»; нумерация относится к версии v2; на прежнем sha ac021c604 три запуска критика закончились без вердикта по существу — обрыв по учёту, БЛОК-СРЕДЫ от стража Н-85, отказ ветки NE_SUDJSKAJA_VETKA — и техническим пределом обрывов ARBITRATION_REQUIRED; круги D11 не потрачены; новый sha — исправительный круг по тексту двери; черновик третьего критика восстановлен в crit124x-draft-fail.md, его блок К-04 признан следствием слишком жёсткого п.(г) моего задания, правило пары ПЕРЕСЕЧЕНИЙ установлено по коду check_precision_gate.sh и доказано Architect124z); ветка публикации wip/124/critic4, в копии судьи локальная ветка wip/124/critic; модель-план=openai-codex/gpt-6.1-terra (назначение реестра critic); сессия=Crit124d; модель-факт=openai-codex/gpt-6.1-terra (по назначению реестра critic; подтверждается трассой models_actual --bind --session Crit124d — сверка ведущей сессии после старта); SHA=ffd6d091cff202a99e2cfe492c4abab8af3beb86; предыдущий=нет вердикта по существу (обрывы и БЛОК-СРЕДЫ на ac021c604); исключение=нет. Независимость (роли): авторы — Architect124v2, Architect124x и Architect124z (architect, openai-codex/gpt-6.1-sol); судья — роль critic; fallback не объявлен; совпадение модели отказа не даёт (контракт 166). Дальше (класс обычный): ТЫ → freeze 124/2 (окно заморозок — решение консультанта; зона 124 CI-путей не содержит) → implementer (роль + регенерация; MiniMax после сброса квоты) → reviewer.

`bash scripts/models_actual.sh --tsv --bind --session Crit124d` rc 0: две одинаковые строки `critic openai-codex/gpt-6.1-terra allowed Crit124d ffd6d091cff202a99e2cfe492c4abab8af3beb86`. Сверена строка HANDOFF-S2; судья не автор.

## Находки

СОВЕТ contracts/124-push-produkta.md:295 — добавленная отдельно старая норма не обнаруживается побайтовой проверкой новой нормы и последующей генерацией. Это запрещённое добавление, а не сохранение исходной операции; ловец — reviewer по полному diff роли и производной, включая поиск `консультант или владелец`.

СОВЕТ contracts/124-push-produkta.md:284 — слова «историческая база v1» неоднозначны: замороженная батарея v1 в `frozen/contracts/124/1` содержит 26 t и 30 стабов, тогда как 70 относится к современной батарее без двери. Лист сдачи прямо фиксирует, что исторический снимок не запускали; желательно назвать вход «современная батарея без двери». Ловец — architect при следующей редакции.

## Карта классов

К-01: чисто — `bash scripts/check_sdacha.sh . contracts/124-push-produkta.md --run` rc 0; `check_provodka --grammar` и `check_precision_gate` rc 0.
К-02: чисто — вход R-0455 и R-0484 в задании и коммитах; исторический контекст отделён от новой нормы.
К-03: чисто — вход diff frozen/124/1..OBJECT; v2 не расширяет интерфейс двери и сохраняет §Автономия.
К-04: чисто — вход `scripts/check_precision_gate.sh:125–145,223–252`, отдельная проверка `bash scripts/check_precision_gate.sh . contracts/124-push-produkta.md` rc 0.
К-05: чисто — вход §Приёмочный критерий: role-проверка и генератор именуют команды и rc обеих сторон.
К-06: н/п — новых механизмов или ветвей среды нет.
К-07: чисто — вход настоящий check_provodka и генератор в одноразовом клоне: старая роль rc 1, новая rc 0, после генерации check:gen rc 0.
К-08: чисто — вход старая и новая норма, проверка побайтового совпадения исходной операции; см. атаки.
К-09: н/п — грамматика и конформные входы двери этой дельтой не меняются.
К-10: чисто — вход проверяемый эффект дельты: доставка строки и её производной, не исполнение живого merge.
К-11: чисто — вход норму задаёт контракт, отдельный существующий check_provodka сравнивает роль.
К-12: чисто — вход штатные check_provodka и gen-harness, новый оракул не вводится.
К-13: н/п — токены и сетевой транспорт не меняются.
К-14: чисто — вход честная замена хвоста даёт rc 0, а без замены rc 1; нового запрещающего предиката нет.
К-15: чисто — `bash fixtures/workshop_project/push_produkta_124/red_124.sh --model` rc 0, 70/70; вход `red_124.sh:320,357–396`: 30 t и 39 стабов, плюс Д1.
К-16: чисто — вход обычный риск дельты, роль и автономия; граница угроз и ловец названы.
К-17: н/п — вход текстовая дельта, схемы, writers и архитектурная модель не меняются.

## Свидетельство атак

Одноразовый клон от OBJECT внутри копии судьи, настоящий `check_provodka.sh` и настоящий генератор. Сценарий: `sed` заменяет в `roles/orchestrator.md` хвост `merge продуктового PR — консультант или владелец` на `merge продуктового PR — ведущая сессия сама по §Автономия`; отдельно меняются `ручной git push или gh pr create` на `ручной git push и gh pr create`, добавляется отдельная старая строка, либо восстанавливается роль и меняется только производная. Сырой вывод выполненной команды сценария `bash .critic124-attack.sh` (временный сценарий и клон удалены):

```text
COMMAND: bash scripts/check_provodka.sh . contracts/124-push-produkta.md
проводка: норма-строка не найдена в role-файле: roles/orchestrator.md
RC=1
CASE role-only
COMMAND: bash scripts/check_provodka.sh . contracts/124-push-produkta.md
RC=0
COMMAND: npm run check:gen
> dev-harness@0.0.0 check:gen
> node scripts/gen-harness.ts --check
  FAIL расходится с roles/orchestrator.md: orchestrator.md
Перегенерируйте: node scripts/gen-harness.ts
RC=1
COMMAND: npm run gen:harness
> dev-harness@0.0.0 gen:harness
> node scripts/gen-harness.ts
сгенерировано: 13 ролей, обновлено файлов: 1
RC=0
COMMAND: npm run check:gen
> dev-harness@0.0.0 check:gen
> node scripts/gen-harness.ts --check
харнес соответствует roles/ (13 ролей)
RC=0
CASE extra change
COMMAND: bash scripts/check_provodka.sh . contracts/124-push-produkta.md
проводка: норма-строка не найдена в role-файле: roles/orchestrator.md
RC=1
CASE duplicate old
COMMAND: bash scripts/check_provodka.sh . contracts/124-push-produkta.md
RC=0
COMMAND: npm run gen:harness
> dev-harness@0.0.0 gen:harness
> node scripts/gen-harness.ts
сгенерировано: 13 ролей, обновлено файлов: 1
RC=0
COMMAND: npm run check:gen
> dev-harness@0.0.0 check:gen
> node scripts/gen-harness.ts --check
харнес соответствует roles/ (13 ролей)
RC=0
COMMAND: grep -n консультант или владелец roles/orchestrator.md
485:merge продуктового PR — консультант или владелец
RC=0
CASE derived-only
COMMAND: bash scripts/check_provodka.sh . contracts/124-push-produkta.md
проводка: норма-строка не найдена в role-файле: roles/orchestrator.md
RC=1
COMMAND: npm run check:gen
> dev-harness@0.0.0 check:gen
> node scripts/gen-harness.ts --check
  FAIL расходится с roles/orchestrator.md: orchestrator.md
Перегенерируйте: node scripts/gen-harness.ts
RC=1
```

Сдаточный лист, до атаки: `bash scripts/check_sdacha.sh . contracts/124-push-produkta.md --run` rc 0, `СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=13)`. Две отдельные двери формы: `bash scripts/check_precision_gate.sh . contracts/124-push-produkta.md` rc 0 (`OK`), `bash scripts/check_provodka.sh --grammar . contracts/124-push-produkta.md` rc 0 (без вывода).

`bash fixtures/workshop_project/push_produkta_124/red_124.sh --model` rc 0: `red_124: клеток 70, зелёных 70, красных 0`; в том же прогоне С01–С39 помечены ПОЙМАН. `bash fixtures/workshop_project/push_produkta_124/red_124.sh --stabs` rc 2, сырой вывод `red_124: неизвестный аргумент: --stabs`; этот интерфейс не предусмотрен, стабовые клетки входят в полный прогон.

`git show ffd6d091cff202a99e2cfe492c4abab8af3beb86 -- contracts/124-push-produkta.md fixtures/workshop_project/push_produkta_124/SDACHA.md`: по контракту изменены только числа, перечень клеток и дата замера; команды, зоны, инварианты и ПРОВОДКА неизменны. Лист добавляет измерения и объяснение зон; 2 файла, +51/−13. Пересечения проверены по коду: своя существующая пара пропускается, конфликт требует другого NNN и другой identity; перечисление всех одноимённых зон не требуется.

Не проверено: живой push/PR/merge продуктов, самостоятельный прогон production и базы без двери, общий CI, freeze/done. Авторские прогоны этих двух батарей описаны в листе, не выдаются за свои; соблюдение автономии живой сессией — ловец reviewer и ведущая сессия.
