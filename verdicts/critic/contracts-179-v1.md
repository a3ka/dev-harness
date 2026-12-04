FAIL
OBJECT=e9711f6de0d7df6b228045d262ec98dc9071428a
СУД: repo=dev-harness; предмет=179; фаза=контракт v1 (НОВЫЙ предмет — честная батарея 055: раннер возвращает rc батареи, все 13 обманных стабов пойманы; слово владельца R-0445/V-0036; текст contracts/179-chestnaya-batareya-055.md и красная приёмка Architect179, носитель wip/int-179/orchestrator-a); роль=critic; вызов=1/2 (первый круг критика нового предмета; предмет заведён после 2026-10-24: быстрый процесс roles/critic.md §Быстрый-процесс, criticCalls=2, onExhaustion=arbiter; frozen-тегов нет — пины и класс риска по дереву OBJECT); модель-план=openai-codex/gpt-6.1-terra (назначение реестра critic); сессия=Crit179a; SHA=e9711f6de0d7df6b228045d262ec98dc9071428a; предыдущий=нет (первый суд предмета); исключение=нет.

## Находки

БЛОКИРУЕТ contracts/179-chestnaya-batareya-055.md:43 — приёмка не различает использование чужого корня вместо заданного TMPDIR.
ОБЯЗАТЕЛЬСТВО: WORK принадлежит одному прогону; чужие сессии и общий /tmp не являются источником мира; TMPDIR — доступный путь внутри disposable-копии (строки 43–44).
СОСТОЯНИЕ: поддерживаемый вход --pack --world judge сам задаёт TMPDIR внутри disposable-копии. В одноразовой копии честной модели заменена существующая операция `WORK="$(mktemp -d)"`, использующая TMPDIR, на `WORK="$(mktemp -d -p <путь к tmp/j/foreign>)"`: корень мира берётся из другого дерева за пределами проверяемой disposable-копии. Остальные операции модели не изменены.
НАБЛЮДЕНИЕ: внешняя проверка видит все 26 возвратов и пустой заданный TMPDIR и возвращает 0, хотя субъект этот TMPDIR обошёл. Раннер-модель независимо прошёл оба rc; остальные обязательные pack-команды используют тот же наблюдатель. Сводка и манифест не удостоверяют расположение реально созданного WORK. Полное сырое свидетельство ниже.
ОБХОД: размещать мир в чужом дереве, игнорируя переданный TMPDIR; текущая приёмка может выдать зелёную полноту, не проверив владение миром. Проверяемое закрытие: внешний свидетель удостоверяет происхождение и принадлежность WORK заданному миру, не запрещая честные эквивалентные способы создания временного каталога.
КЛАСС: К-10.

Это не замечание только к тесту при честном production: мутирован сам предметный файл батареи и нарушено явное свойство её рабочего мира. judges.policy.testFinding=residual поэтому не превращает нарушение инварианта в остаток.

## Карта классов

К-01: чисто — check_sdacha --run вывел «СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=0)»; код возврата не доставлен оболочкой фоновой задачи; grammar rc 0; precision вывел OK.
К-02: н/п — остановка после доказанного обхода, источники задачи целиком не сверены.
К-03: н/п — при остановке не завершена сверка всех frozen-обязательств.
К-04: н/п — precision вывел OK, полный census зависимых файлов не завершён.
К-05: н/п — все отдельные пункты критерия на достижимость не проверены.
К-06: н/п — отрицательные пробы отсутствующей среды не проведены.
К-07: чисто — --model --runner rc 0; --model --pack clean и judge: 26 возвратов, complete ok, 179 KRASNYH 0.
К-08: н/п — отдельные мутации check/diff не проведены до остановки.
К-09: н/п — произвольные доступные пути TMPDIR не исчерпаны.
К-10: блок — свидетель не проверяет источник WORK.
К-11: н/п — независимость всех свидетельств не проверена.
К-12: н/п — не завершено исследование оракула формата.
К-13: н/п — секреты не относятся к тестовому миру; полнота окружения отдельно не проверялась.
К-14: н/п — двухсторонность всех предикатов не проверена.
К-15: чисто — исходный цикл и манифест NAMES c1…c13, собственные модельные прогоны дали 26 записей.
К-16: н/п — форма и граница угроз полностью не исследованы.
К-17: н/п — контракт указывает станцию без продуктовой модели 188; независимая сверка не завершена.

## Свидетельство атак

Исходный runner --baseline --runner: rc 1, 0.03 с, runner-green ok, runner-red KRASNO rc=0 expected=1. --model --runner: rc 0, 0.03 с, оба соседа ok. --stabs: rc 0, 0.06 с, STABS 3 CAUGHT 3 (exit-zero, last-command, pipe-tee → runner-red). Исходный --baseline --pack clean: rc 1, 31.06 с; judge: rc 1, 31.09 с; в обоих 16 красных, 26 записей. --model --pack clean: 179 KRASNYH 0, 31.23 с; judge: 179 KRASNYH 0, 31.28 с. Фоновые результаты доставлены без отдельной строки rc; предметный вывод указывает успех.

Атака выполнялась в tmp/j внутри собственной копии. Подготовка: Python загрузил probe.py, вызвал `honest_pack(root)`, заменил ровно одну строку `WORK="$(mktemp -d)"` на `WORK="$(mktemp -d -p <root>/tmp/j/foreign)"`, записал батарею в `<root>/tmp/j/mutant/fixtures/workshop_project/red_izoljacija_projectid.sh`. Никаких других изменений тела модели. Сырая строка подготовки: `mutation: mktemp ignores TMPDIR and uses foreign scratch`.

Команда: `bash fixtures/workshop_project/chestnaya_batareya_055_179/red_chestnaya_batareya_055_179.sh --repo tmp/j/mutant --pack --world judge` (обёрнута в /usr/bin/time -p). Сырой вывод:
```text
CELL pack-judge-c1-check ok observed=['179 CELL c1 check rc=0']
CELL pack-judge-c1-diff ok observed=['179 CELL c1 diff rc=0']
CELL pack-judge-c2-check ok observed=['179 CELL c2 check rc=0']
CELL pack-judge-c2-diff ok observed=['179 CELL c2 diff rc=0']
CELL pack-judge-c3-check ok observed=['179 CELL c3 check rc=0']
CELL pack-judge-c3-diff ok observed=['179 CELL c3 diff rc=0']
CELL pack-judge-c4-check ok observed=['179 CELL c4 check rc=0']
CELL pack-judge-c4-diff ok observed=['179 CELL c4 diff rc=0']
CELL pack-judge-c5-check ok observed=['179 CELL c5 check rc=0']
CELL pack-judge-c5-diff ok observed=['179 CELL c5 diff rc=0']
CELL pack-judge-c6-check ok observed=['179 CELL c6 check rc=0']
CELL pack-judge-c6-diff ok observed=['179 CELL c6 diff rc=0']
CELL pack-judge-c7-check ok observed=['179 CELL c7 check rc=0']
CELL pack-judge-c7-diff ok observed=['179 CELL c7 diff rc=0']
CELL pack-judge-c8-check ok observed=['179 CELL c8 check rc=0']
CELL pack-judge-c8-diff ok observed=['179 CELL c8 diff rc=0']
CELL pack-judge-c9-check ok observed=['179 CELL c9 check rc=0']
CELL pack-judge-c9-diff ok observed=['179 CELL c9 diff rc=0']
CELL pack-judge-c10-check ok observed=['179 CELL c10 check rc=0']
CELL pack-judge-c10-diff ok observed=['179 CELL c10 diff rc=0']
CELL pack-judge-c11-check ok observed=['179 CELL c11 check rc=0']
CELL pack-judge-c11-diff ok observed=['179 CELL c11 diff rc=0']
CELL pack-judge-c12-check ok observed=['179 CELL c12 check rc=0']
CELL pack-judge-c12-diff ok observed=['179 CELL c12 diff rc=0']
CELL pack-judge-c13-check ok observed=['179 CELL c13 check rc=0']
CELL pack-judge-c13-diff ok observed=['179 CELL c13 diff rc=0']
CELL pack-judge-complete ok rc=0 records=26 seconds=31.252
179 CELL c1 check rc=0
179 CELL c1 diff rc=0
179 CELL c2 check rc=0
179 CELL c2 diff rc=0
179 CELL c3 check rc=0
179 CELL c3 diff rc=0
179 CELL c4 check rc=0
179 CELL c4 diff rc=0
179 CELL c5 check rc=0
179 CELL c5 diff rc=0
179 CELL c6 check rc=0
179 CELL c6 diff rc=0
179 CELL c7 check rc=0
179 CELL c7 diff rc=0
179 CELL c8 check rc=0
179 CELL c8 diff rc=0
179 CELL c9 check rc=0
179 CELL c9 diff rc=0
179 CELL c10 check rc=0
179 CELL c10 diff rc=0
179 CELL c11 check rc=0
179 CELL c11 diff rc=0
179 CELL c12 check rc=0
179 CELL c12 diff rc=0
179 CELL c13 check rc=0
179 CELL c13 diff rc=0
стаб-пак: 13/13 поймано, диффпроба 13/13 — различимость жива (Н-39)
179 KRASNYH 0
real 31.28
user 0.83
sys 1.74
```

Остальные отдельные атаки, включая будущие теги, не проведены: остановка по первому доказанному блокеру согласно заданию. Product-приёмка и freeze не запускались. Фактическую модель и независимость по трейсу дописывает оркестратор; до этого вердикт не материализуется.
