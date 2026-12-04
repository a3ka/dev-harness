accept
OBJECT=18933e3b49c4bb8e2a84cd21ba4e23972a810429

СУД: repo=dev-harness; предмет=175; фаза=контракт v+1 (v3: строка потока «бэкенд» в табло по живому журналу сессии проекта; слово владельца V-0090; исполнение арбитража verdicts/arbitration/contracts-175-b1.md по слову владельца SLOVO-20261204-11: граница документного доказательства — лексический канон + reviewer по отображённому README, остаток автоматики принят владельцем); роль=critic; вызов=3 по v3 (ЕДИНСТВЕННЫЙ дополнительный узкий вызов сверх критик-кап по слову владельца; Crit175e FAIL f8689ba2f на 1e0e11496, Crit175f FAIL f3fdbd30a на 53e8208fa; арбитраж Arb175a 78676b18b; полного нового бюджета нет); модель-план=openai-codex/gpt-6.1-terra (назначение реестра critic); сессия=Crit175g; SHA=18933e3b49c4bb8e2a84cd21ba4e23972a810429; предыдущий=verdicts/critic/contracts-175-v3.md (FAIL, Crit175f, OBJECT 53e8208fa); исключение=нет. Модель-факт и сверку трассой (`models_actual --bind --session Crit175g`) дописывает оркестратор ПОСЛЕ судьи; в вердикте повтори строку СУД дословно.

Фактическая модель: `bash scripts/models_actual.sh --tsv --bind --session Crit175g` rc 0: дважды `critic openai-codex/gpt-6.1-terra allowed Crit175g 18933e3b49c4bb8e2a84cd21ba4e23972a810429`. Финальная сверка независимости и запись HANDOFF — оркестратору, как в задании.

## Находки

Блокирующих находок в разрешённой узкой области нет. `contracts/175-tablo-bez-demo.md:44` и `:74`: машинная гарантия ограничена лексическим каноном, свойство доступного и непротиворечивого описания сохранено, reviewer проверяет исходник и отображённый README того же SHA до accept; остаток cognitive-only назван в точном списке НЕ ЗАЩИЩАЕТ. `SDACHA.md` не выдаёт результат rc за проверку отображения. Арбитраж §3(г), §4 исполнен в проверенной области. Разрешение границы приведено в `git log -1 --format=%B 18933e3b4`, строка `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:`; санкция данного вызова — в задании SLOVO-20261204-11. Смысловая дельта ограничена этими двумя файлами; производственные файлы, клетки и стабы не менялись (`git diff --name-only 53e8208fa 18933e3b4` и проверка diff трёх документных файлов; rc 0).

Контекст поиска: документная дельта реализует арбитраж по прежнему К-05, потому проверены лексический регресс, принятая граница и связанные двери, не новый полный суд. Стабы к ветвям привязаны кодом, не прозой контракта.

## Карта классов

К-01: чисто — spec rc 0, grammar rc 0, precision rc 0; полный pre_critic не повторялся по узкому заданию.
К-02: чисто — слово владельца в сообщении коммита, арбитраж §3(г), §4 и дельта двух файлов.
К-03: н/п — вне узкого исполнения документного арбитража.
К-04: чисто — git diff --name-only 53e8208fa 18933e3b4, только два разрешённых файла.
К-05: чисто — тест 33/33 rc 0, документные мутации и лексическая граница ниже; рендер ловит reviewer.
К-06: чисто — test_readme.py rc 0 включает контроль отсутствия файла с ожидаемым rc 2.
К-07: чисто — честная копия README с каноном: четыре команды rc 0.
К-08: чисто — test_readme.py 33/33, --stabs 57 caught, документные пропуск и перенос красны.
К-09: н/п — новый полный поиск входов вне разрешённого объёма.
К-10: чисто — четыре реальные CLI с полными строками, не маркерами; отображение остаётся reviewer.
К-11: н/п — независимость оракула вне документной дельты; исходные файлы неизменны.
К-12: н/п — новый формат или парсер дельтой не вводился.
К-13: н/п — секреты не входят в документную дельту.
К-14: чисто — честный канон и контекстные формы проходят, удаление и перенос не проходят.
К-15: чисто — test_readme.py 33/33, --model 4×53/53, --stabs 57/57, все rc 0.
К-16: чисто — риск обычный, затронуты отображение и документация; остаток видимости назван, ловец reviewer.
К-17: н/п — архитектурная модель продуктовых операций в документной дельте не менялась.

## Свидетельство атак

Рабочая копия — текущая изолированная зона; scratch `tmp/j` внутри неё. `git diff --stat 53e8208fa 18933e3b4` rc 0: 2 файла, 65 insertions, 13 deletions. `git diff 53e8208fa 18933e3b4 -- fixtures/workshop_project/tablo_demo_175/check_readme.py fixtures/workshop_project/tablo_demo_175/test_readme.py fixtures/workshop_project/tablo_demo_175/readme_canon.json` rc 0, пусто.

`python3 fixtures/workshop_project/tablo_demo_175/test_readme.py` rc 0, 1.124 с: `175 README_CASES cells=33 matched=33`. Для каждого из flows/source/absent/pr: honest и unrelated-section rc 0, missing-property, foreign-section, substring, duplicate-line, duplicate-heading, critic-literal-only rc 1; отсутствие файла rc 2. `bash fixtures/workshop_project/tablo_demo_175/red_tablo_demo_175.sh --model` rc 0, 0.970 с: glob/fullpath/find/walk каждый 53/53. `bash fixtures/workshop_project/tablo_demo_175/red_tablo_demo_175.sh --stabs` rc 0, 1.172 с: те же честные контроли и `175 STABS 57 caught=57`.

Дополнительный замер `time python3 tmp/j/measure175.py`, rc 0, 1.731 с. Скрипт берёт копию `ops/server/README.md`, заменяет диапазон от точного H до следующего `## ` на H и содержимое каждого случая (для comment-heading и fence-heading оборачивает H), сохраняет в scratch и вызывает настоящую `python3 fixtures/workshop_project/tablo_demo_175/check_readme.py --property P --readme <scratch/NAME.md>` отдельно для каждого P. B — четыре значения JSON через пустую строку; J — через LF. Варианты honest=H+B; missing=H; foreign=H+`## Чужой раздел`+B; literal=H+`ведёт сессия проекта Complior-mob`; comment=H+HTML-комментарий с B; comment-heading=комментарий вокруг H+B; fence-backtick и fence-tilde=H+ограждённый B; details и summary=соответствующие HTML-обёртки B/J; display-none=H+div с B; reference-title-multiline=H+многострочный title с J; zero-width-separate и bom-separate=H+отдельный U+200B/U+FEFF+B; fence-heading=fence вокруг H+B. Сырой вывод, порядок свойств flows/source/absent/pr:

```text
honest flows rc=0 175 README flows ok
honest source rc=0 175 README source ok
honest absent rc=0 175 README absent ok
honest pr rc=0 175 README pr ok
missing flows rc=1 175 README flows CANON_MISMATCH
missing source rc=1 175 README source CANON_MISMATCH
missing absent rc=1 175 README absent CANON_MISMATCH
missing pr rc=1 175 README pr CANON_MISMATCH
foreign flows rc=1 175 README flows CANON_MISMATCH
foreign source rc=1 175 README source CANON_MISMATCH
foreign absent rc=1 175 README absent CANON_MISMATCH
foreign pr rc=1 175 README pr CANON_MISMATCH
literal flows rc=1 175 README flows CANON_MISMATCH
literal source rc=1 175 README source CANON_MISMATCH
literal absent rc=1 175 README absent CANON_MISMATCH
literal pr rc=1 175 README pr CANON_MISMATCH
comment flows rc=0 175 README flows ok
comment source rc=0 175 README source ok
comment absent rc=0 175 README absent ok
comment pr rc=0 175 README pr ok
comment-heading flows rc=0 175 README flows ok
comment-heading source rc=0 175 README source ok
comment-heading absent rc=0 175 README absent ok
comment-heading pr rc=0 175 README pr ok
fence-backtick flows rc=0 175 README flows ok
fence-backtick source rc=0 175 README source ok
fence-backtick absent rc=0 175 README absent ok
fence-backtick pr rc=0 175 README pr ok
fence-tilde flows rc=0 175 README flows ok
fence-tilde source rc=0 175 README source ok
fence-tilde absent rc=0 175 README absent ok
fence-tilde pr rc=0 175 README pr ok
details flows rc=0 175 README flows ok
details source rc=0 175 README source ok
details absent rc=0 175 README absent ok
details pr rc=0 175 README pr ok
summary flows rc=0 175 README flows ok
summary source rc=0 175 README source ok
summary absent rc=0 175 README absent ok
summary pr rc=0 175 README pr ok
display-none flows rc=0 175 README flows ok
display-none source rc=0 175 README source ok
display-none absent rc=0 175 README absent ok
display-none pr rc=0 175 README pr ok
reference-title-multiline flows rc=0 175 README flows ok
reference-title-multiline source rc=0 175 README source ok
reference-title-multiline absent rc=0 175 README absent ok
reference-title-multiline pr rc=0 175 README pr ok
zero-width-separate flows rc=0 175 README flows ok
zero-width-separate source rc=0 175 README source ok
zero-width-separate absent rc=0 175 README absent ok
zero-width-separate pr rc=0 175 README pr ok
bom-separate flows rc=0 175 README flows ok
bom-separate source rc=0 175 README source ok
bom-separate absent rc=0 175 README absent ok
bom-separate pr rc=0 175 README pr ok
fence-heading flows rc=0 175 README flows ok
fence-heading source rc=0 175 README source ok
fence-heading absent rc=0 175 README absent ok
fence-heading pr rc=0 175 README pr ok
all 15 x 4 expected results
```

Контекстные формы — свидетельство принятого остатка, не доказательство видимости. Рендер, DOM, CSS и доступность не запускались. Не все 21 формы таблицы SDACHA отдельно воспроизведены: отрицательные формы, кроме перечисленных выше, подтверждены лишь исходной таблицей автора, не собственным замером.

Двери: `bash scripts/check_spec_ready.sh . contracts/175-tablo-bez-demo.md` rc 0, 2.120 с, `OK`; `bash scripts/check_provodka.sh --grammar . contracts/175-tablo-bez-demo.md` rc 0, 0.042 с; `bash scripts/check_precision_gate.sh . contracts/175-tablo-bez-demo.md` rc 0, 14.247 с, `OK`. Полный pre_critic, повтор сдаточного листа, CI, freeze, production-мутации, браузер и регрессы других предметов не запускались: новый полный суд не заказан.
