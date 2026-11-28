FAIL
OBJECT=81be45ff8293a0045727d726b92bf6213e41fef3
СУД: repo=dev-harness; предмет=231; фаза=реализация; роль=adversary; вызов=2 (scoped); сессия=Adv231b; модель-факт=openai-codex/gpt-6.1-terra; автор=implementer (81be45ff8)

## БЛОКИРУЕТ

**К-09/К-10 — другой вариант той же потери HEAD-носителя.** ПРОИСХОЖДЕНИЕ: узкое-закрытие. КЛАСС: К-09. ОБЯЗАТЕЛЬСТВО: frozen 231, инвариант 1, все непосредственные HEAD-кандидаты `contracts-NNN-*.md`; неизвестный suffix среди нескольких — `VERDICT_ROUND_MISSING`, тег не создаётся. СОСТОЯНИЕ: независимый Git-мир `probe.make_world`, два параллельных review-носителя с одинаковым действительным OBJECT и accept: `contracts-777-impl-v1.md` и `contracts-777-impl-v١\nx.md` (здесь `\n` — реальный LF в имени). Оба закоммичены и слиты до вызова реального CLI. НАБЛЮДЕНИЕ: `probe.suite` с этим входом: `newline review-attacknewline RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''`; создан аннотированный done-тег, хотя второй носитель требует отказа. Причина: `scripts/done_contract.sh` `_git_names_z` вновь переводит имена в разделённые LF строки до grep и селектора, поэтому Git-путь распадается и обе части не попадают в фильтр. Достижимое состояние создаётся обычным Git commit файла; это не компрометация Git или PATH. Закрывающее свойство: каждый полный Git-путь должен участвовать в выборе либо вызвать именованный отказ без тега, независимо от байтов имени.

Отдельная соседняя атака тем же способом: имя `contracts-777-impl-v\xff.md` (реальный байт FF) — `nonutf8 review-attacknonutf8 RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''`, создан тег. Эта потеря возникает при дальнейшей фильтрации строк в локали, а не от Git-цитирования. Батарея OBJECT при этом проходит прежние клетки: пропущен тот же класс ложного done. Второй FAIL по классу потери носителя: необходим арбитраж конечной границы по §Быстрый-процесс, после позиции автора.

## Проверки дельты

Адресные атаки выполнялись по одному разу через `python3 -B` и существующий `probe.suite`: задавались `REVIEW_WORLDS[имя]=([('v1','accept',None),(суффикс,'accept',None)],1,'VERDICT_ROUND_MISSING')`, кандидат — байты `scripts/done_contract.sh` на OBJECT; настоящий CLI, HEAD и тег проверяет probe. Табуляция, пробел, обратная косая черта, дополнительный дефис и длинный суффикс (220 x): каждый `GREEN RAW_RC 1`. NFC/NFD суффиксы после `v1-` дали rc 1 `VERDICT_ROUND_INVALID`; оракул с ожидаемым MISSING пометил DIAGNOSIS, но INVALID соответствует резервированному префиксу, не ложный done. Непосредственный тест подкаталога: `NESTED RAW_RC 0 ERR b'' TAGS 'done/contracts/777/1'`; вложенный файл не входит в непосредственную маску инварианта. Политика: повтор в объекте правила, в объекте массива и экранированный `vers\u0069on` — каждый `RAW_RC 1`, `done: DONE_FORMS_CONFIG`, тегов нет. Значения version `NaN`, `Infinity`, `1e999`, длинное целое — каждый rc 1, тот же отказ, тегов нет.

Независимые мутации production в одноразовой установке и адресный `probe.suite`: убрать `-z` и вернуться к построчному `ls-tree` — `review-unicode-digit-second RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0`, `review-cr-name RED DIAGNOSIS RAW_RC 1`; убрать `object_pairs_hook=unique` — `config-duplicate-key RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0`. Эти мутации пойманы. Стабы architect `quoted-carriers` и `config-duplicate-accepted` на тех же трёх клетках дали соответственно те же RED; по одному прогону каждой связи. Полный `--stabs` не запускался. `git diff bf342bc17 81be45ff8 --stat` rc 0: 33 файла, остальные в fixtures, production только `scripts/done_contract.sh`.

ОСТАТОК: К-16 — не укусил: на вызове 1 отсутствие PATH дало rc 1, не success; компрометация PATH исключена. На повторе новый путь скрытия использует работающий Git и входит в обязательство.
ОСТАТОК: К-17 — не укусил: `git diff bf342bc17 81be45ff8 --stat` rc 0, архитектурный API и sourceCanon не заявлены, остаются отдельным ловцам.

## Карта классов
К-01: без изменений с вызова 1.
К-02: без изменений с вызова 1; sourceCanon не объявлен.
К-03: регресс 224 указан ниже.
К-04: чисто — `git diff bf342bc17 81be45ff8 --stat` rc 0.
К-05: без изменений с вызова 1.
К-06: без изменений с вызова 1.
К-07: честный контроль указан ниже.
К-08: блок — пропущена потеря LF/не-UTF-8 носителя, батарея не различает её от корректного списка.
К-09: блок — потеря кандидата при LF и не-UTF-8.
К-10: блок — создаётся done-тег при пропущенном носителе.
К-11: чисто — ожидание и HEAD снимает probe до настоящего CLI.
К-12: чисто — повторы nested/array/escaped отказаны через DONE_FORMS_CONFIG.
К-13: без изменений с вызова 1.
К-14: чисто — таб, пробел, обратная косая, дефис и длинное имя: ожидаемый отказ rc 1.
К-15: числа и rc контролей указаны ниже.
К-16: без изменений с вызова 1; атака вне исключения PATH.
К-17: без изменений с вызова 1; модель 188 не заявлена.

Команды одноразовых харнессов: `python3 -B "$PWD/tmp/attack-adv231b.py"` (rc 0), `python3 -B "$PWD/tmp/mutate-adv231b.py"` (rc 0), `python3 -B "$PWD/tmp/policy-adv231b.py"` (rc 0), `python3 -B "$PWD/tmp/nested-adv231b.py"` (rc 0). Они создавали миры через штатные `probe.prior.install`, `probe.make_world`, `probe.prepare_policy` и `probe.suite`, не правили SUBJECT или батарею; scratch удалён после прогонов. Для воспроизведения LF установить суффикс `v١\nx`, для FF — `v\udcff` в Python; обе записи соседствуют с `v1` в `REVIEW_WORLDS`.

Положительный контроль: `TMPDIR="$PWD/tmp/scratch-adv231b" bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --repo .` rc 0, `KLETKI 102 KRASNYH 0`. Включая `review-unicode-digit-second GREEN RAW_RC 1`, `review-cr-name GREEN RAW_RC 1`, `config-duplicate-key GREEN RAW_RC 1`, и `review-bare GREEN RAW_RC 0`. Прежние два конкретных блока закрыты, но класс потери не закрыт.

Регресс: `TMPDIR="$PWD/tmp/scratch-adv231b-224" bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .` rc 0, `KLETKI 100 KRASNYH 0`, включая old-object, same-object, late-fail и оба conflict.
