accept
OBJECT=a053caa958d23f7b72fa8b36a8a11219ae7d313d
СУД: repo=dev-harness; предмет=187; фаза=контракт v4, узкое продолжение вызова 2/2 по R-0833 после арбитража; роль=critic; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit187d; модель-факт=openai-codex/gpt-6.1-terra; SHA=a053caa958d23f7b72fa8b36a8a11219ae7d313d; предыдущий=verdicts/critic/contracts-187-v4-vyzov2-fail.md; исключение=R-0833.

Сужу только К-03/К-05/К-08/К-09 и И5 по решению `verdicts/arbitration/187-k01-shvy-sdachi.md`; это не новый полный проход. К-01 закрыт арбитром, его решение не заменяет проверку остальных классов. Сдаточный лист целиком не перезапускал: принимаю заявленный автором прогон исправленного листа под 1800/2700 rc 0 (1540 с), а также решение арбитра о допустимости швов; собственным измерением его не называю.

К-03/К-05: `git diff frozen/contracts/187/3 a053caa95 -- contracts/187-arhitektura-v-processe.md` rc 0; пункт о двух командах 170 и критерий черновика восстановлены, остальные обязательства сохранены, кроме L3, адресно заменённого словом владельца R-0830/V-0391. Обе команды 170 лично прошли rc 0. Прежние исторические количества клеток не используются как константы новой батареи.

К-08/К-09: `--model` rc 0, CELLS=161 FAILURES=0: valid/reused/equivalent-body зелёные; owner-{task,freeze}-{merge-record,no-refs} дают ожидаемый rc 1 ARCH_OWNER. `--stabs` rc 0, CELLS=161 STABS=151 FAILURES=0: оба firstparent-blind и оба norefs-green пойманы на соответствующих клетках. `owner_decision.py:108-125,163-166` строит настоящий merge и удаляет ref, а ожидаемые rc независимы от субъекта.

Собственная атака в `tmp/mut187` (одноразовая локальная копия OBJECT): заменил в честном `authorized` операцию `git log --first-parent` на `git log`, не меняя вход или ожидание. `env -i ... bash tmp/mut187/fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --model` rc 1; сырой существенный вывод:
```text
RuntimeError: broken fixture: owner-task-merge-record expected 1/ARCH_OWNER, got 0/PINNED_BRIEF_187 api.identity\nRULES_FROM_PIN_187 semanticInvariant: no second writer; scope_id fixed
STRUCTURE.md
```
Батарея останавливается на первой такой клетке, поэтому отдельно результат этой мутации для freeze не утверждаю; адресный стаб freeze пойман живым `--stabs`.

И5: `git diff 42a5c55c9 a053caa95` rc 0: единственная правка — исправление маркера на `ПРЕДЫДУЩИЙ ВЕРДИКТ`. `check_sdacha.sh:185-188,291-308` распознаёт его и вызывает `karta_proverit`/`karta_poslednij_fail`, затем требует дельту для каждого блока. Собственный вызов этих функций по закоммиченному прежнему вердикту rc 0: оба списка содержат блоки К-01, К-03, К-05, К-08, К-09; все пять есть в листе. Это проверка разборщика и карты, не собственный полный прогон листа. Побаитные копии обоих прежних FAIL сохранены отдельными файлами для истории.

СОВЕТ contracts/187-arhitektura-v-processe.md:25 — при реализации явно оформить `ХОТФИКС stable/17 f852a24ec280927e748140209f81c13b81421f59 (часть 1)` и миграцию записей 106, не теряя их действие; ловец reviewer проверяет интеграцию и сохранение действующего разрешения. Это не блок критика по условию R-0843: stable/17 читает blob из `config/arch_l3_owner.tsv`, stable/18 (c5c771e09630b82cec7ef7880551983096586329) содержит оба blob `5a9c79c8729985bc83e2eabc0d6d90f7852e288d` и `7b3a5ddfdca2b7be905e6ae262e9960fd89191ac` с R-0830. На OBJECT этот хотфикс отсутствует; речь о cutover на этапе implementer, не о внедрённом сейчас механизме.

## Проверено и что ещё нужно до freeze

- `bash scripts/pre_judge.sh setup --repo "$PWD" --object a053caa958d23f7b72fa8b36a8a11219ae7d313d --subject 187 --role critic` на временной канонической ветке — rc 0.
- В чистом `env -i PATH=... HOME=<cwd>/tmp/h TMPDIR=<cwd>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700`: `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --model` rc 0; `--stabs` rc 0; последовательно `bash fixtures/workshop_project/arch_component_170/red_arch_component_170.sh --model` и `--repo .` — оба rc 0.
- `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --catalog` rc 0, CELLS=161 STABS=151 DANGLING=[]; `python3 fixtures/workshop_project/architecture_process_187/context.py` rc 0, FROZEN_BLOBS=222 OVERLAPS=366 MISSING=0.
- `git log --format='%H%n%B' frozen/contracts/187/3..a053caa95 -- contracts/187-arhitektura-v-processe.md` rc 0: оба изменяющих коммита 47f6bacb5 и 42a5c55c9 несут дословно одинаковое слово R-0830/V-0391. `bash scripts/check_charter.sh "$PWD"` rc 1: обе правки 187 отмечены разрешёнными, но полный гейт красный по чужим историческим контрактам, в том числе 242 в 9a5b7620 и 180 в bce67961. Это не дефект предъявленной дельты; до freeze оркестратору требуется разрешить глобальный отказ штатным путём, не объявляя команду зелёной.
- До freeze сохраняются обычные механические двери и интеграция; совет выше о хотфиксе и двух записях передать implementer/reviewer. Собственно `--repo .` 187, полный pre_critic и полный лист на этом вызове не запускались; полный поиск и живой origin проекта не проводились.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit187d` rc 0, полный вывод по OBJECT:
```text
critic	openai-codex/gpt-6.1-terra	allowed	Crit187d	a053caa958d23f7b72fa8b36a8a11219ae7d313d
critic	openai-codex/gpt-6.1-terra	allowed	Crit187d	a053caa958d23f7b72fa8b36a8a11219ae7d313d
```

## Карта классов

К-01: чисто — вход: решение арбитра 187 и исправленный маркер И5, разбор карты rc 0.
К-02: без изменений с вызова 1
К-03: чисто — вход: diff frozen/187/3 и две команды батареи 170 rc 0.
К-04: без изменений с вызова 1
К-05: чисто — вход: две восстановленные команды 170, обе rc 0.
К-06: без изменений с вызова 1
К-07: без изменений с вызова 1
К-08: чисто — вход: собственная мутация rc 1 и --stabs rc 0.
К-09: чисто — вход: --model rc 0, обе клетки merge и no-refs, честные соседи.
К-10: без изменений с вызова 1
К-11: без изменений с вызова 1
К-12: без изменений с вызова 1
К-13: без изменений с вызова 1
К-14: без изменений с вызова 1
К-15: без изменений с вызова 1
К-16: без изменений с вызова 1
К-17: без изменений с вызова 1
