accept
OBJECT=4be0ffdea6e6a1d128dec9476b8d014e9c30a9e9
СУД: repo=dev-harness; предмет=171; фаза=контракт v3 (узкий v+1: три недостающих ПЕРЕСЕЧЕНИЕ implementer — .omp/agents/orchestrator.md/124, scripts/pre_judge.sh/071, scripts/zamok_predmeta.sh/180 — и SDACHA после production; R-0528); роль=critic; вызов=1/2 фазы v3; модель-план=config/agent_models.json roles.critic → apex-sol → @gpt-terra; сессия=Crit171v3b; модель-факт=сверяется оркестратором по трассе; SHA=4be0ffdea6e6a1d128dec9476b8d014e9c30a9e9; предыдущий=verdicts/critic/contracts-171-v2.md (accept, frozen 171/2); исключение=нет.

## Находки

Блокирующих нарушений в пределах санкционированной дельты не установлено. Суд scoped: R-0528 разрешает только три пересечения и не меняет обязательства соседей, алгоритм или бюджет; дополнительные атаки направлены на удаление и подмену этих новых пересечений, не на повторный полный суд v2. Сверка модели-факта и независимости и материализация — оркестратор по трассе.

## Карта классов

К-01: чисто — вход: precision rc 0, provodka --grammar rc 0; прежний запуск этого задания сообщил check_sdacha --run rc 0 за 285.7 с, повтор запрещён заданием.
К-02: чисто — вход: R-0528 в телах 63637c6a и 4be0ffde; diff контракта от frozen 171/2.
К-03: чисто — вход: frozen 124/2, 071/3, 180/1; новые записи не меняют соседние контракты.
К-04: чисто — вход: context.py rc 0, 2565 строк, 176 пересечений, 0 отсутствует; две адресные мутации ниже.
К-05: чисто — вход: diff текста контракта от frozen 171/2; приёмочные rc-команды не изменены.
К-06: н/п — обработка ошибок среды вне неизменённой дельты.
К-07: чисто — вход: post-production лист требует --repo rc 0; прежний запуск задания сообщает rc 0 для полного листа.
К-08: чисто — вход: две адресные мутации новых пересечений, обе rc 1 с адресной диагностикой.
К-09: н/п — грамматика предметных входов батареи не менялась.
К-10: чисто — вход: context.py использует zones_load и печатает отсутствующие тройки; вывод двух мутаций ниже.
К-11: н/п — источник оракула предметной батареи дельтой не менялся.
К-12: чисто — вход: context.py вызывает штатный zones_load; его код не менялся относительно main.
К-13: н/п — секреты и их вывод не предмет этой дельты.
К-14: н/п — новые запрещающие предикаты дельтой не введены.
К-15: чисто — вход: собственный context.py 2565/176/0; прежний запуск задания сообщил --catalog 70/30/58.
К-16: чисто — вход: contracts/171 строка 4, обычный класс, процессный учёт; дельта только декларации существующих зон.
К-17: н/п — архитектурная продуктовая модель не объявлена и дельтой не вводится.

## Основание и проверки

`git diff --stat frozen/contracts/171/2^{commit} HEAD -- contracts/171-odin-klass-povtor-klassa-nahodki.md fixtures/workshop_project/klass_nahodki_171/` rc 0: относительно frozen также изменены build.py, probe.py, reference.py и добавлен committed.py. Это НЕ изменения v3: `git diff --stat de15a1e4b HEAD -- ...` rc 0 называет только контракт и SDACHA; эти файлы батареи уже были в main. В тексте контракта относительно frozen: заголовок v2→v3, один КОНТЕКСТ и ровно три строки ПЕРЕСЕЧЕНИЕ; критерии, инварианты, ПРОВОДКА и ЗОНА не изменены. Построчный diff SDACHA относительно de15a1e4b сохраняет исторические результаты под явно указанным OBJECT и переводит текущую дверь --repo на rc 0; клетки и код батареи эта дельта не изменяет.

`git show -s --format=full 63637c6a7` и аналогично HEAD rc 0: оба тела содержат строку РАЗРЕШИЛ-ВЛАДЕЛЕЦ для 171 и R-0528. `bash scripts/check_charter.sh .` rc 1, 20.33 с: две строки 171 для 63637c6a и 4be0ffde — ok; 19 неразрешённых изменений иных контрактов. К-01: charter rc 1 ранее существовал на main: отдельный stash-свободный клон на de15a1e4b, `bash tmp/j/maincheck/scripts/check_charter.sh tmp/j/maincheck` rc 1, 14.44 с, 553 изменений / 534 разрешено; первый отказ 180/bce67961 тот же. На кандидате 555/536, т.е. добавились две разрешённые записи, число отказов не изменилось. Это не зелёная общая дверь и не нарушение дельты 171.

`python3 -B fixtures/workshop_project/klass_nahodki_171/context.py` rc 0, 11.76 с: `FROZEN_ZONE_ROWS=2565 OVERLAPS=176 MISSING=0`. Три зоны сверены по `git show frozen/contracts/124/2^{commit}:contracts/124-push-produkta.md`, 071/3 и 180/1: implementer владеет соответственно .omp/agents/orchestrator.md, scripts/pre_judge.sh, scripts/zamok_predmeta.sh. context.py вызывает `zones_load`, берёт зоны из высших frozen blobs и сравнивает множество троек с объявлениями; `check_consumers` не заменяет этот census.

С заданным VALIDATE_STD_SHELLCHECK: `bash scripts/check_precision_gate.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md` rc 0, 15.90 с, `OK`; `bash scripts/check_provodka.sh --grammar . contracts/171-odin-klass-povtor-klassa-nahodki.md` rc 0, 0.05 с. Сведения из дополнения к заданию о предыдущем оборванном запуске, не заново выполненные здесь: context до правки 2565/176/MISSING=3 и после MISSING=0, check_consumers rc 0, spec_ready rc 0, --repo и --model 70/70, --stabs 30/58 ZHIVYH=0, --catalog 70/30/58, --sintaksis rc 0, check_sdacha --run rc 0 за 285.7 с. `pre_critic` rc 0 — сообщение оркестратора в задании, не мой прогон.

## Свидетельство атак

Одноразовый локальный клон `tmp/j/attack` на OBJECT, те же frozen refs; `python3 -B tmp/j/mutate171.py tmp/j/attack` rc 0, 17.56 с. Скрипт поочерёдно удаляет новую строку 124 и заменяет номер 071 на 072 в новой строке pre_judge, каждый раз запускает настоящую `python3 -B fixtures/workshop_project/klass_nahodki_171/context.py` внутри клона и восстанавливает исходный файл. Сырой вывод:

```text
remove_124 rc= 1
FROZEN_ZONE_ROWS=2565 OVERLAPS=176 MISSING=1
MISSING implementer .omp/agents/orchestrator.md 124
wrong_071 rc= 1
FROZEN_ZONE_ROWS=2565 OVERLAPS=176 MISSING=1
MISSING implementer scripts/pre_judge.sh 071
```

Эти атаки проверяют именно census дельты, а не все инварианты старой предметной батареи. Прежняя refs-атака и полная предметная батарея повторно не проводились: неизменённая поверхность вне узкой санкции. Rollout, CI/done, живые ledger и соседние батареи здесь не проверялись.
