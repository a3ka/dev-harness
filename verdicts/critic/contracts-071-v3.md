accept
OBJECT=bb026501f9e1047a73fea921f8ba7b3c8b942dab
СУД: repo=dev-harness; предмет=071; фаза=v3 (суд v+1 frozen-текста по слову владельца R-0469/R-0478: Н-529, вариант В); роль=critic; вызов=2/2 (исправительный scoped: ремонт К-08/К-09 вердикта Crit071b; фазовый бюджет «1 полный + ≤1 исправительный»); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit071c; модель-факт=openai-codex/gpt-6.1-terra; SHA=bb026501f9e1047a73fea921f8ba7b3c8b942dab; предыдущий=verdicts/critic/contracts-071-v3.md (FAIL, Crit071b, OBJECT 4efa32126; копия: /tmp/dev-harness-verify/crit071b-verdict.md); исключение=нет

## Область и счёт

Исправительный scoped-суд дельты 4efa32126..bb026501f, закрытие К-08/К-09 и зависимый регресс. Четыре изменённых файла: контракт, лист сдачи, модель и схема; production и потребитель учёта не изменены. Прежний полный суд — Crit071b; ранее чистые неизменённые поверхности заново полным проходом не исследованы. `models_actual.sh --tsv --bind --session Crit071c` rc 0: две строки `critic openai-codex/gpt-6.1-terra allowed Crit071c bb026501f9e1047a73fea921f8ba7b3c8b942dab`. Сверка записи HANDOFF и независимости фактического автора — оркестратор. Effective policy: criticCalls=2, testFinding=residual.

## Проверки

Все предметные миры — в scratch собственной копии, SSH-клон на OBJECT; исходные ветки и state не менялись. `git switch -c ... bb026501f` rc 0; `git rev-parse HEAD` совпал с OBJECT; `bash scripts/pre_judge.sh setup --repo <своя копия> --object bb026501f9e1047a73fea921f8ba7b3c8b942dab --subject 071 --role critic` rc 0, `JUDGE_BRANCH=wip/071/critic`.

Сдаточный лист `bash scripts/check_sdacha.sh . contracts/071-predpolet-gitw-push-main.md --run` в SSH-клоне, TMPDIR внутри scratch, лимиты 1800/3600: первый rc 1, `ОТКАЗ: строка 13: фактический rc=1 ≠ заявленного 0: bash scripts/check_precision_gate.sh . contracts/071-predpolet-gitw-push-main.md`. Прямая диагностика precision rc 1: `precision-гейт 043: реестр заморозок не читается: missing-remote`. Причина среды подтверждена `git fetch origin --tags --force` rc 0: между начальным fetch и дверью появились `frozen/contracts/087/2`, `124/2`, `171/2`. Повтор листа после обновления реестра rc 0: `СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=2)`. Лист выполнил модель, стабы, precision, grammar и consumers; результат относится к обновлённому живому реестру, не к изменению OBJECT.

`bash fixtures/_krasnye_071.sh --stabs` rc 0, сырой вывод:
```
STAB directory-name caught input=unrecorded-runtime neighbour=True
STAB runtime-marker caught input=forged-marker neighbour=True
STAB all-detached caught input=arbitrary-detached neighbour=True
STAB without-object caught input=wrong-object neighbour=True
STAB without-common-dir caught input=foreign-common-dir neighbour=True
STAB branch-template caught input=branch-unrecorded neighbour=True
STAB branch-ascii-only caught input=branch-plus-live neighbour=True
STAB without-git-branch-check caught input=branch-invalid-git neighbour=True
STAB without-registration caught input=registration-replaced neighbour=True
STAB nonce-unchecked caught input=registration-nonce-mismatch neighbour=True
STAB runtime-root-nonce caught input=registration-root-marker neighbour=True
STAB skip-rest-tags caught input=runtime-tag-red neighbour=True
STAB skip-rest-done caught input=runtime-done-red neighbour=True
STAB skip-rest-land caught input=runtime-land-red neighbour=True
STAB skip-rest-code caught input=runtime-code-red neighbour=True
STAB skip-rest-npm caught input=runtime-npm-red neighbour=True
STABS=16 CAUGHT=16 RED=0
```

Контроль К-08: собственный Python-вход создал `World(..., 'model')`, настоящий prepare с опубликованной длинной веткой (`180` букв и `+unicodeλ`), записал модельный nonce, затем штатный Git remove/add того же WT/OBJECT. `python3 ../probe.py` rc 0, сырой существенный вывод:
```
honest long True
replaced honest False
replaced without-registration True
push replaced rc 1 receiver_advanced False live True
gitw ПРЕДПОЛЁТ-ОТКАЗ: посторонний worktree: ... (ветка detached)
```
Контрольный дефект удаляет существующее сравнение регистрации; честный сосед допущен, модельный push после замены не двинул настоящего bare-получателя. `python3 ../nonce_probe.py` rc 0:
```
unicode honest True
nonce mismatch False mutant True
nonce symlink False
ledger symlink False
```
Здесь контролируемый дефект выключает существующее сравнение nonce; штатный сосед с Unicode допускается. Сравнение и симлинки проверены на обязательной модели, а не представлены как выполненный production.

Контроль К-09: `scripts/pre_judge.sh:239` требует ровно одну последнюю компоненту, а не вложенную ветку; Git дополнительно проверяется `git check-ref-format`. `python3 ../branch_probe.py` rc 0: schema=True/git_rc=0 для `a+b`, `автор`, пунктуации `a=1,semi;quote'` и компоненты длиной 180; schema=True/git_rc=1 для пробела, `..`, `@{`, `.lock`; для `wip/071/a/b` schema=False/git_rc=0. Схема формы и настоящий Git validator действуют совместно, поэтому допустимый Git ref с дополнительным сегментом вне границы prepare не допускается. Модель сравнивает Git и форму, а не только schema.

`git log -2 --format=... -- contracts/071-predpolet-gitw-push-main.md` rc 0: два текстовых коммита 4efa32126 и bb026501f, author и committer architect, по одной строке `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:`. `git diff --name-only 4efa32126 bb026501f` rc 0 — четыре названных выше файла; `git diff ... -- scripts/gitw scripts/gitw_preflight_071.sh scripts/zamok_predmeta.sh` rc 0 и пустой. `git grep -n uchet.jsonl -- scripts .omp/extensions` rc 0: прямые места — freeze_contract и zamok_predmeta; изменение их поведения динамически не заявляется. Другие ноги и зоны вне дельты опираются на полный суд Crit071b, не на повторную полную проверку.

## Блоки, советы и остатки

Блоков не обнаружено. К-08 закрыт привязкой к nonce актуальной регистрации и отказом воспроизведённой замены; К-09 — сочетанием канона формы prepare с живым Git validator и честным соседом. СОВЕТ contracts/071-predpolet-gitw-push-main.md:188 — явно отличать границу имени prepare от языка Git refs: вложенный `/` допустим Git, но не prepare.

ОСТАТОК: подделка доверенного внешнего state/owner или Git metadata процессом с общим uid вне заявленной модели угроз; ловцы — страж записи, adversary/reviewer и CI (контракт:244). Полный check_zones, безфлаговая батарея и production после реализации не исполнялись в этом суде; ловец — orchestrator/CI и reviewer. Это не объявляется зелёным.

## Карта классов

К-01: чисто — check_sdacha --run rc 0 после fetch новых frozen-тегов; setup rc 0
К-02: чисто — вход: дельта R-0469/R-0478 и граница prepare 172; соседние ветви допускаются
К-03: чисто — вход: pre_judge.sh:239 и проверка валидных имён Git, соседи К-09
К-04: чисто — без изменений с вызова 1; git diff четырёх путей и отсутствия production-дельты
К-05: чисто — без изменений с вызова 1; вход: инвариант 6 и rc-команды приёмки
К-06: чисто — без изменений с вызова 1; вход: адресный слой сохранён, полный пакет не запускался
К-07: чисто — вход: настоящий prepare длинной Unicode/plus ветки и честная модель допускают runtime
К-08: чисто — собственные входы remove/add, nonce mismatch и симлинки; честные соседи допущены
К-09: чисто — проверка schema и живого Git по валидным и невалидным именам; prepare ограничивает сегменты
К-10: чисто — модельный push после remove/add rc 1, receiver_advanced False
К-11: чисто — без изменений с вызова 1; вход: World.push снимает before и heads до субъекта
К-12: чисто — вход: JSON Schema и настоящий git check-ref-format
К-13: н/п — предмет не вводит секреты или их наружную печать
К-14: чисто — --stabs rc 0, 16 соседей neighbour=True; собственные длинное имя и Unicode
К-15: чисто — --stabs STABS=16 CAUGHT=16 RED=0; check_sdacha rc 0, карта 17/17 и дельта 2
К-16: чисто — вход: remove/add отказан, внешний state и Git metadata одноимённого uid оговорены в НЕ ЗАЩИЩАЕТ
К-17: н/п — продуктовая архитектурная модель инфраструктурным предметом не меняется
