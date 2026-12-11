accept
OBJECT=e85b8e4ad87f7e3fba0978fd9d47555604a60522

СУД: repo=dev-harness; предмет=247; фаза=контракт v1; роль=critic; вызов=2/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit247c; модель-факт=openai-codex/gpt-6.1-terra; SHA=e85b8e4ad87f7e3fba0978fd9d47555604a60522; предыдущий=Crit247b-2 FAIL 96c785851; исключение=нет.

## Повтор и граница

Проверены прежние блоки и последствия исправления, а не новый полный суд. К-03 закрыт: contracts/247-done-nechislovye-metki-vyzova.md:30–38 адресует 224/1 И4, 224/2 И4 и 231/1 И4 и запрещает freeze и раздачу несовместимого поведения до адресного разрешения и согласованных v+1; 181/1 Д1 сохраняется. По заданию слово владельца получено R-0891 п.6: одобрена строка из OWNER_QUESTION.md. Это не заменяет её надлежащую запись и заморозку v+1. К-16 закрыт: :97 прямо называет раздельные ref и существующего ловца reviewer; согласованность политик не обещается.

Прежние советы учтены: контекст называет семь переносимых записей, CONTROL описан один раз; добавлены клетка повторного JSON-ключа и адресная мутация отключения существующей проверки. Для исправления предметных блоков дополнительных новых предикатов не введено; честный сосед — hit-review с единственным version. Проверены изменения снимка census: --snapshot фиксирует источники на 1ca782d75 и отклоняет изменения зон; он не доказывает отсутствие будущих пересечений, для них нужен живой precision-гейт перед freeze.

Хотфикс: contracts/247-done-nechislovye-metki-vyzova.md:20–28 явно оформляет stable/16 и миграцию семи записей. Новый режим строже на совпадении: опубликованный источник, проверка всего реестра, дублей, call=имени и plain-формы; при отсутствии записи сохраняет отказ. Сам перенос и историческую истинность call синтетический тест не доказывает: названные ловцы — review миграционного PR и запуск done 231. Это не утверждение, что реализация уже существует.

## До freeze

Необходимо материализовать решение R-0891 в строке РАЗРЕШИЛ-ВЛАДЕЛЕЦ по 224/231 в надлежащем изменяющем коммите/REASON; оформить и заморозить согласованные v+1 действующих 224/231 с critic до freeze 247; строка плана 247 и остальные штатные условия freeze. Оркестратору также сверить/дополнить текущий HANDOFF фактической моделью и независимостью: в доступном на OBJECT HANDOFF запись Crit247c не установлена. Для нового контракта 247 отдельная строка разрешения сама по себе не требуется; здесь она нужна для адресного изменения прежних frozen. До done — публикация семи мигрированных записей и реальный done 231.

## Проверки

- `git remote -v` rc 0 (origin отсутствовал); `git remote add origin … && git fetch origin wip/247/critic wip/247/architect && git switch -C wip/247/critic e85b8e4ad87f7e3fba0978fd9d47555604a60522` rc 0. `git rev-parse origin/wip/247/critic origin/wip/247/architect` rc 0: соответственно OBJECT и 1ca782d753892177db60e917d45c92bf84377d17; последняя — предок OBJECT, а не его tip.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object e85b8e4ad87f7e3fba0978fd9d47555604a60522 --subject 247 --role critic` rc 0.
- `git diff db3b81eeb e85b8e4ad` по контракту, листу, probe, build и context; `git show` двух последующих коммитов; rc 0.
- `env -i PATH="$PATH" HOME="$PWD/tmp/j" TMPDIR="$PWD/tmp/j" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/247-done-nechislovye-metki-vyzova.md --run` rc 0: `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=2)`. Включает восемь последовательных дверей, отдельный сырой вывод каждой не наблюдался.
- `bash scripts/pre_judge.sh verdict --repo "$PWD" --file "$PWD/verdicts/critic/contracts-247-v1.md"` первый вызов rc 1, `KARTA_NE_SHTATNA`: ссылка К-01 вне грамматики; карта вердикта исправлена.
- `bash scripts/check_precision_gate.sh "$PWD" contracts/247-done-nechislovye-metki-vyzova.md` rc 0, `OK`.

Не проверены живой перенос, production-реализация, CI и фактический done 231; pre_critic не повторялся по заданию. Ранее выполненная атака и её сырой вывод сохранены побайтно в verdicts/critic/contracts-247-v1-vyzov1-fail.md.

## Карта классов

К-01: чисто — без изменений с вызова 1, кроме сдаточного argv и снимка context; precision rc 0.
К-02: чисто — без изменений с вызова 1; разрешение R-0891 сообщено заданием.
К-03: чисто — закрыт: контракт :30–38 и адресный переход до freeze.
К-04: чисто — изменён census: context.py --snapshot, неизменность зон; живой precision rc 0.
К-05: чисто — без изменений с вызова 1, кроме числа клеток в критерии :71–75.
К-06: чисто — без изменений с вызова 1; snapshot сообщает rc 2 при недоступном Git-объекте.
К-07: чисто — без изменений с вызова 1, кроме снимка census.
К-08: чисто — исправлен совет: probe.py duplicate-key-registry, build.py duplicate-key-allowed.
К-09: чисто — без изменений с вызова 1, кроме клетки повторного ключа.
К-10: чисто — без изменений с вызова 1; новая клетка использует прежний оракул.
К-11: чисто — без изменений с вызова 1.
К-12: чисто — без изменений с вызова 1; проверка JSON-ключей осталась существующей.
К-13: н/п — без изменений с вызова 1: секреты не предмет.
К-14: чисто — исправленный сосед: hit-review без повтора version; см. лист сдачи.
К-15: чисто — исправлены семь записей и один CONTROL; счёт 24/9/10 в листе.
К-16: чисто — закрыт: контракт :97, остаточный риск и reviewer.
К-17: н/п — без изменений с вызова 1: продуктовая модель 188 не объявлена.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit247c` rc 0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit247c	e85b8e4ad87f7e3fba0978fd9d47555604a60522
critic	openai-codex/gpt-6.1-terra	allowed	Crit247c	e85b8e4ad87f7e3fba0978fd9d47555604a60522
```

## Адресный прогон стабов

`env -i PATH="$PATH" HOME="$PWD/tmp/j" TMPDIR="$PWD/tmp/j" LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh --stabs` rc 0. Сырой вывод:
```
CONTROL hit-review GREEN  RAW_RC 0
CONTROL hit-adversary GREEN  RAW_RC 0
CONTROL miss-other-blob-review GREEN  RAW_RC 1
CONTROL no-record-review GREEN  RAW_RC 1
CONTROL empty-registry-review GREEN  RAW_RC 1
CONTROL broken-registry-review GREEN  RAW_RC 1
CONTROL incomplete-record-review GREEN  RAW_RC 1
CONTROL call-space-review GREEN  RAW_RC 1
CONTROL call-zero-review GREEN  RAW_RC 1
CONTROL call-negative-review GREEN  RAW_RC 1
CONTROL uppercase-blob-review GREEN  RAW_RC 1
CONTROL duplicate-blob-review GREEN  RAW_RC 1
CONTROL worktree-registry-review GREEN  RAW_RC 1
CONTROL subject-registry-review GREEN  RAW_RC 1
CONTROL duplicate-key-registry GREEN  RAW_RC 1
CONTROL prefix-blob-review GREEN  RAW_RC 1
CONTROL call-mismatch-review GREEN  RAW_RC 1
CONTROL plain-marker-review GREEN  RAW_RC 1
CONTROL other-path-record-review GREEN  RAW_RC 1
CONTROL other-subject-record-review GREEN  RAW_RC 1
CONTROL no-origin-review GREEN  RAW_RC 1
CONTROL numeric-review GREEN  RAW_RC 0
CONTROL numeric-adversary GREEN  RAW_RC 0
CONTROL hotfix-kept-adversary GREEN  RAW_RC 0
stabs/no-registry-lookup/done_contract.sh hit-review RED RC,PIPES,ANNOTATED_TAG RAW_RC 1 b'done: VERDICT_ROUND_CONFLICT: review: verdicts/review/contracts-777-impl-3.md\n'
stabs/no-registry-lookup/done_contract.sh hit-adversary RED RC,PIPES,ANNOTATED_TAG RAW_RC 1 b'done: VERDICT_ROUND_CONFLICT: adversary: verdicts/adversary/contracts-777-impl-3.md\n'
stabs/prefix-match/done_contract.sh prefix-blob-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/case-insensitive/done_contract.sh uppercase-blob-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/worktree-registry/done_contract.sh worktree-registry-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/subject-registry/done_contract.sh subject-registry-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/call-mismatch-allowed/done_contract.sh call-mismatch-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/plain-covered/done_contract.sh plain-marker-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/duplicate-allowed/done_contract.sh duplicate-blob-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
stabs/duplicate-key-allowed/done_contract.sh duplicate-key-registry RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
STABY 9 SVJAZI 10 ZHIVYH 0
```
