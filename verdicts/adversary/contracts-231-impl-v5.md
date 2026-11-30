accept
OBJECT=5cadeea2fa715c58f66cb20afc4c0fe8ae345de8
СУД: repo=dev-harness; предмет=231; фаза=реализация; роль=adversary; вызов=5 (узкий; SANKCIJA 00:06:47Z, R-0303; только дельта клеток Б-1 и неизменность production); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv231e; предыдущий=accept verdicts/adversary/contracts-231-impl-v4.md (вызов 4, OBJECT 10250ffd9, `149082814`); класс риска=рисковый

## Граница и НАХОДКИ

Блокирующих находок в санкционированной дельте нет. Это не повторный полный суд: К-08, Б-2, рестэк и советы С-7…С-9 не пересуживались. Отдельные две клетки ловят каждый заявленный настоящий дефект без ложного покраснения другой клетки; соседний обход обеих новых клеток пойман прежними. Доказательства ниже не заявляют, что конечный каталог различает любую программу. SourceCanon и архитектурная модель 188 в контракте 231 не объявлены. Независимость и модель-факт сверяет оркестратор по трассе.

Первое действие в собственной копии: `git switch -C wip/231/adversary 5cadeea2fa715c58f66cb20afc4c0fe8ae345de8 && git rev-parse HEAD`, rc 0, вывод `5cadeea2fa715c58f66cb20afc4c0fe8ae345de8`. `git diff --exit-code 10250ffd9 5cadeea2f -- scripts/done_contract.sh` — rc 0, вывод пуст. Production с предыдущего accept неизменён. Сравнение относится к закоммиченным объектам, не к рабочим мутантам.

## ПОПЫТКИ: настоящая дверь и отдельные мутанты

W = `bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh`. Каждый мутант создан в отдельном `git clone --no-hardlinks . tmp/adv231e-{mP,mN,neighbor}` со своим `.git`, без GIT_DIR/GIT_WORK_TREE и без push. Для всех команд заданы `TMPDIR="$PWD/tmp/adv231e-scratch"`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_PYTHON=/usr/bin/python3`, `VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck`. Запуск — из собственной копии; W вызывает настоящий полный CLI с настоящими Git-мирами. `ANCHORS=1` для каждого изменения. Код production в собственной копии не менялся.

mP: в явной ветке после существующей проверки поколения добавлено `declared=''`; mN: `numbered) : ;;` заменено на `numbered) declared='' ;;`. Результаты `W --repo <адрес>` (строки RAW_RC — код самого CLI, не код батареи):

```
W --repo .                                      RAW_RC 0
REPO review-gen-explicit-conflict GREEN RAW_RC 1
REPO review-numbered-conflict GREEN RAW_RC 1
KLETKI 112 KRASNYH 0

W --repo "$PWD/tmp/adv231e-mP"                  RAW_RC 1
REPO review-gen-explicit-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
REPO review-numbered-conflict GREEN RAW_RC 1
KLETKI 112 KRASNYH 1

W --repo "$PWD/tmp/adv231e-mN"                  RAW_RC 1
REPO review-gen-explicit-conflict GREEN RAW_RC 1
REPO review-numbered-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
KLETKI 112 KRASNYH 1
```

Соседняя обманная мутация: непосредственно перед итоговой сверкой объявленного вызова вставлено `if [ "$explicit" -eq 1 ] && [ -z "$phase_version" ]; then declared=''; fi`. Она сохраняет проверку вызова для явной формы с поколением, но выключает её без поколения. Это другая ветвь того же существующего механизма, не распознавание стенда. Обе новые клетки зелёные, но полный каталог обнаружил нарушение в обеих ролях:

```
W --repo "$PWD/tmp/adv231e-neighbor"            RAW_RC 1
REPO review-explicit-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
REPO review-gen-explicit-conflict GREEN RAW_RC 1
REPO review-numbered-conflict GREEN RAW_RC 1
REPO adversary-explicit-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
KLETKI 112 KRASNYH 2
```

Независимый соседний контроль на том же шве: `python3 -B tmp/adv231e-control.py`, rc 0; он добавляет в память запись WORLDS `neighbor-explicit-conflict = ([('v1-vyzov2','accept','3')], 1, 'VERDICT_ROUND_CONFLICT')` и вызывает `probe.suite` отдельно на честном и мутировавшем production:

```
HONEST review-neighbor-explicit-conflict GREEN RAW_RC 1
RED_COUNT HONEST 0
NEIGHBOR review-neighbor-explicit-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
RED_COUNT NEIGHBOR 1
```

Драйвер эксперимента `python3 -B tmp/adv231e-run.py` запускал W последовательно и сохранял сырые stdout/stderr по режимам в `tmp/adv231e-scratch/`. Перед запуском соседней батареи его однооперационная начальная мутация была заменена указанной выше условной вставкой, в том же клоне; два якоря замены подтверждены `ANCHORS 1 1`. Scratch не является поставляемым артефактом; рецепт мутаций и команды воспроизведения приведены выше.

## Контроли и аддитивность

```
W --model          RAW_RC 0    KLETKI 112 KRASNYH 0
MODEL review-gen-explicit-conflict GREEN RAW_RC 1
MODEL review-numbered-conflict GREEN RAW_RC 1
W --stabs          RAW_RC 0    STABY 32 SVJAZI 84 ZHIVYH 0
mutations/mP/done_contract.sh review-gen-explicit-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
mutations/mN/done_contract.sh review-numbered-conflict RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
W --catalog        RAW_RC 0    KLETKI 112 STABY 32 SVJAZI 84
W --sintaksis      RAW_RC 0    SINTAKSIS 34 SHELLCHECK 2
W --regression224  RAW_RC 0    KLETKI 100 KRASNYH 0; REGRESSION224_RAW_RC 0
```

`python3 -B tmp/adv231e-census.py` загрузил прежний probe из `git show 10250ffd9:fixtures/workshop_project/done_round_compat_231/probe.py` и текущий в одном окружении, сравнил старые значения и JSON/TSV; rc 0:

```
WORLDS OLD_PRESERVED True
REVIEW_WORLDS OLD_PRESERVED True
ADVERSARY_WORLDS OLD_PRESERVED True
PRODUCTS OLD_PRESERVED True
CONFIG_REFUSALS OLD_PRESERVED True
CONFIG_CASES OLD_PRESERVED True
BYTE_NAME_CASES OLD_PRESERVED True
OLD_CASES 110 NEW_CASES 112 REMOVED [] ADDED ['review-gen-explicit-conflict', 'review-numbered-conflict']
OLD_LINKS 82 NEW_LINKS 84 PREFIX True
OLD_CARRIER_HASHES_SAME True
TSV_PREFIX True
```

Дополнительно просмотрен `git diff 10250ffd9 5cadeea2f -- fixtures/workshop_project/done_round_compat_231/{probe.py,build.py,stabs.tsv}`: новые миры, адресные связи и материализация стабов добавлены; прежний CLI-оракул suite не изменён. Проверка префикса ссылок относится к порядку stabs.tsv/source.json, а не к расположению CASES (новые review-клетки включены внутрь перечисления ролей).

## ОСТАТОК

ОСТАТОК: К-16 — не укусил в узкой области: `W --repo` на честном production и трёх отдельных клонах, rc и вывод выше; компрометация Git/PATH/установки и согласованная ложь суда не включены в санкцию этого вызова, прежние ловцы не переоцениваются.

ОСТАТОК: К-17 — не укусил: `git diff --exit-code 10250ffd9 5cadeea2f -- scripts/done_contract.sh`, rc 0, пустой вывод; архитектурная модель 188/sourceCanon для 231 не объявлены, независимые дефекты API/профиля и frozen-переход вне узкой санкции.

Предварительная граница записи: `bash scripts/pre_judge.sh verdict --repo <своя-копия> --file <абсолютный-путь-этого-вердикта>` — rc 0, `VERDICT_BRANCH=wip/231/adversary`. Советов нет.
