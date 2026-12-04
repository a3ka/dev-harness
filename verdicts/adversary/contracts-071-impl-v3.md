FAIL
OBJECT=f94c689afbace9b113641c420fa531896300658a
СУД: repo=dev-harness; предмет=071; фаза=реализация frozen/contracts/071/3 (допуск штатных runtime/isolated WT по происхождению; слово владельца R-0469/R-0478, Н-529 вариант В); роль=adversary; вызов=1/2 (новая фаза v3: 1 полный + не более 1 scoped; adversaryCalls=2, onExhaustion=arbiter); модель-план=openai-codex/gpt-6.1-terra (назначение реестра adversary); сессия=Adv071; SHA=f94c689afbace9b113641c420fa531896300658a; предыдущий=нет по фазе v3 (accept critic v3: verdicts/critic/contracts-071-v3.md на OBJECT bb026501f; для v2 — verdicts/adversary/contracts-071-r1.md, не переносится); исключение=нет.

## Находки

БЛОКИРУЕТ `contracts/071-predpolet-gitw-push-main.md:18`, `:177` — чужой detached WT, созданный после единственной проверки WT и до сетевого exec, не препятствует публикации. КЛАСС: К-08, К-10. ПРОИСХОЖДЕНИЕ: пропущен-ранее.

ОБЯЗАТЕЛЬСТВО: инвариант 6 и предмет: прочие WT дают именованный отказ до отправки, получатель не двинут; задание отдельно требует проверить гонку создания WT между проверкой и exec.
СОСТОЯНИЕ: реальный локальный Git, локальный bare получатель, истинные gitw и предполёт из OBJECT, чистый мир, параллельный настоящий `git worktree add --detach` чужого WT. Только в одноразовой копии предполёта вставлена синхронизирующая пауза сразу после завершения WT-скана перед чеком (2); существующие проверки не изменены. Это делает достижимый порядок детерминированным, не подменяя результат.
НАБЛЮДЕНИЕ: предполёт сообщил «чисто», push rc=0, получатель продвинут, чужой WT существует. В 28 CASES и 16 MUTANTS нет клетки или стаба на этот порядок. Закрывающее свойство: согласованность состава WT с решением об обмене на интервале до exec; отсутствие санкции по одному пути сохраняется. Классификация зависит от того, относится ли обещание отказа ко WT, возникшему после самого скана; это подлежит проверке reviewer/architect, но поведение показано исполнением и сценарий задан прямо.

## Карта классов

К-01: чисто — `check_sdacha.sh . contracts/071-predpolet-gitw-push-main.md --run` rc 0; grammar и consumers rc 0.
К-02: блок — сценарий гонки задан явно, отказ не исполнен.
К-03: н/п — полный регресс frozen-контрактов не исполнялся; после воспроизводимого блока задан немедленный доклад.
К-04: чисто — `git diff --name-only a8d8a6f51 f94c689af` показал три файла, все в зоне implementer.
К-05: чисто — прямые rc-команды v3 в контракте, model/stabs/production исполнены.
К-06: чисто — пустой ledger, битый JSON, отсутствие nonce и resolver дают rc 1, не успех.
К-07: чисто — production и модель: CELLS=28 GREEN=28 RED=0, runtime-live продвинул получателя при живом наблюдателе.
К-08: блок — чужой WT создаётся после WT-скана и до exec.
К-09: чисто — production branch-plus/unicode/punctuation зелёны, invalid/outside отвергнуты.
К-10: блок — наблюдён продвинутый получатель и существующий чужой WT.
К-11: чисто — World.push сохраняет before и HEAD до запуска субъекта; эффект читается из bare Git.
К-12: чисто — resolver использует Draft202012Validator и git check-ref-format.
К-13: н/п — задача не вводит секреты или их наружную печать.
К-14: чисто — 16 стабов caught, каждый neighbour=True; отдельные production-мутации и чистый сосед ниже.
К-15: чисто — production/model 28/28, stabs 16/16 по собственным прогонам.
К-16: чисто — класс риска указан; single-uid forge наблюдён и назван остатком.
К-17: н/п — инфраструктурный Git-предполёт не изменяет продуктовую архитектурную модель 188.

## Свидетельство атак

`TMPDIR="$PWD/tmp/j" python3 fixtures/gitw_predpolet/provenance_071.py --repo .`: rc 0, 17.56 с: `CELLS=28 GREEN=28 RED=0`; `runtime-live`, `branch-plus-live`, `branch-unicode-live`, `branch-punctuation-live`: `rc=0 receiver_advanced=True live=True`; replacement/mismatch/root-marker: `rc=1 receiver_advanced=False live=True`.

`TMPDIR="$PWD/tmp/j" bash fixtures/_krasnye_071.sh --model`: rc 0, 18.95 с, `CELLS=28 GREEN=28 RED=0`.
`TMPDIR="$PWD/tmp/j" bash fixtures/_krasnye_071.sh --stabs`: rc 0, 30.26 с: `STABS=16 CAUGHT=16 RED=0`; directory-name, runtime-marker, all-detached, without-object, without-common-dir, branch-template, branch-ascii-only, without-git-branch-check, without-registration, nonce-unchecked, runtime-root-nonce, skip-rest-tags/done/land/code/npm — все `caught`, все `neighbour=True`.

Независимые изменения в копии production resolver, на входах из `World`: all-detached/arbitrary-detached, without-nonce/registration-replaced, without-common/foreign-common-dir, without-object/wrong-object → каждый `battery_accepts=False rc=0 receiver_advanced=True live=True`; сосед clean → `battery_accepts=True rc=0 receiver_advanced=True live=True`. Пустой результат поиска записей и симулированная ошибка команды на runtime-live → `battery_accepts=False rc=1 receiver_advanced=False live=True`, clean → `battery_accepts=True`. Это адресные вызовы `exercise`, не утверждение о полном прогоне батареи на каждом мутанте.

Реальный production, по одному дефекту входа после настоящего prepare: пустой ledger, невалидный JSON, отсутствующий nonce, отсутствующий resolver — во всех `rc=1 receiver_advanced=False live=True`, `gitw ПРЕДПОЛЁТ-ОТКАЗ: посторонний worktree`; первые два: `нет записи RUNTIME_PREPARE_071`, nonce: `nonce не читается`.

Гонка, исходный сырой результат (инструментированная одноразовая копия, не основное дерево):
```
race: worktree added after completed WT scan, rc= 0 receiver_advanced= True worktree_exists= True
ready
gitw ПРЕДПОЛЁТ: код-через-PR: учётный: H=a04c128d8a7265a2a0f424f102a81606002a1c5b99954334b3be8c980fffe8d2
gitw ПРЕДПОЛЁТ: чисто
To .../world/origin
   6c88af3..e833ba2  main -> main
```
Воспроизведение: импортировать `fixtures/gitw_predpolet/provenance_071.py`, создать `World(scratch/'world','repo')`, в его копии `tools/gitw_preflight_071.sh` перед единственным `# ── чек (2):` вставить запись маркера и ожидание файла release; начать `bash tools/gitw push origin main` в world.repo с world.env; после маркера исполнить `git -C world.repo worktree add --detach <world>/foreign-wt <world.object>` и создать release; сравнить `git -C world.origin rev-parse main` до/после и существование WT. Маркер и ожидание только синхронизируют порядок, сам WT и Git-обмен настоящие.

`bash scripts/check_provodka.sh --grammar . contracts/071-predpolet-gitw-push-main.md && bash scripts/check_consumers.sh . contracts/071-predpolet-gitw-push-main.md`: rc 0, 88.94 с. `check_sdacha --run`: rc 0, 190.14 с, `СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=2)`. CI: registry/ci-steps.tsv:86, package.json:73, workflow l2 включают существующий ключ.

`bash fixtures/gitw_predpolet/probe_consumers_071.sh` без scope: rc 2 `NOT_IMPLEMENTED: consumer scope required`; предусмотренные четыре scope последовательно rc 0, 14.04 с, включая 4/4, 1/1 и 2/2 красных повторных прогона. `red_predpolet_071.sh` в разрешённых лёгких формах `--model`, `--stabs` исполнялся через идентичный wrapper; тяжёлая безфлаговая форма исключена заданием.

## ОСТАТОК

ОСТАТОК: К-16 — укусил: `TMPDIR="$PWD/tmp/j" python3 tmp/j/adv071_residual.py`: одноимённый UID подделал внешний ledger и Git admin nonce для ненастоящего prepare; `single-uid forged metadata rc= 0 receiver_advanced= True live= True`. Это прямо названный остаток контракта, не второй блок; ловцы — страж записи, adversary/reviewer и CI. Неполномочный писатель не может изменить защищённые внешние state и admin metadata при корректных системных правах; криптографической защиты от общего UID нет.

ОСТАТОК: К-03 — н/п: F4, 045 и упавший cleanup не атакованы после обнаруженного блока; ловцы/границы перечислены в контракте. 0 ключей и подмена API — названные остатки, не исследованы отдельно. Снятие живого WT/HEAD, подмена isolated START, DOTGIT/index, подмена runtime из OBJECT и инструмент вне PATH не атакованы отдельно; полный старый тяжёлый пакет не запускался. Исследование остановлено по прямому указанию задания «Блокер — сразу доклад».
