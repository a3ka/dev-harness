accept
OBJECT=73dc53453d38158a048d92504d6075712b8d9017
СУД: repo=dev-harness; предмет=229; фаза=реализация v2 (текст v2, строки ПОТРЕБИТЕЛЬ, слово владельца R-0474; frozen/contracts/229/2 локально); роль=adversary; вызов=2 фазы v2 (ОДИН дополнительный узкий по D24-праву консультанта: ADR 2026-11-24, запись SANKCIJA 15:24:18Z; счёт предыдущих START не обнуляется: adversary 5, reviewer 3 по обоим журналам; второго D24 по 229 нет); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv229e; SHA=73dc53453d38158a048d92504d6075712b8d9017; предыдущий=verdicts/adversary/contracts-229-impl-v2-vyzov1.md (FAIL К-02, Adv229c, OBJECT 4b687ec3, коммит 4ac583aa1; origin/wip/229/adversary-b); исключение=D24 SANKCIJA 15:24:18Z

## Область и среда

Самостоятельный узкий повтор К-02, К-07 и К-08 по исправленной рамке; прежний FAIL относится к другому OBJECT и не переименован. Н-39: стабы к ветвям привязывает architect по коду, не проза контракта; контракт несёт инварианты и rc-команды. Контракт sourceCanon не объявляет, архитектура 188 не применима к станции. В НЕ ЗАЩИЩАЕТ нет остатка с ловцом adversary. Порог: блокируется доказанное достижимое нарушение обязательства production; testFinding=residual оставляет замечание только к тесту при честном production в очереди architect, с содержательным reviewer. Объявление честности не следует из одного зелёного теста.

Собственная копия `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tcc618809d/m`, ветка `wip/229/adversary`; WORKTREE задания — адрес доставки. `git rev-parse HEAD` сначала 895f9ee; `git remote add origin ssh://git@github.com/a3ka/dev-harness.git && git fetch origin wip/229/adversary-d && git switch -C wip/229/adversary FETCH_HEAD && git rev-parse HEAD` → rc 0, HEAD=OBJECT. `bash scripts/pre_judge.sh setup --repo "$PWD" --object 73dc53453d38158a048d92504d6075712b8d9017 --subject 229 --role adversary` → rc 0, JUDGE_SCRATCH=tmp/j. Испытания — отдельный SSH-клон внутри `.adv229-scratch/clone`, checkout OBJECT, TMPDIR внутри `.adv229-scratch/tmp`. Оригинальные production и проверки не редактировались. Фактическую модель и независимость по трассе дописывает orchestrator; автор и судья — разные роли и сессии, не утверждаю проверку недоступной здесь трассы.

## Сырой вывод и замеры

* `git diff --name-status 1824232cab8a3ed14c02334eca967d04c9ba2ad8 4b687ec36795862dc53b72dca7d061a24b394b6e` → rc 0: M контракт, M SDACHA, A probe_consumers, A verdict critic. `git diff --name-status 895f9ee 73dc53453` → rc 0: те же четыре пути и A предыдущий adversary FAIL. `git diff 895f9ee 73dc53453 -- scripts config roles harness.project.json` → rc 0, пусто.
* `git diff b454cbd0c49844664920b8d96255456f3bff8440 9dfd1241380a6a294eafe0ea7d249e678f597626` → rc 0: только три строки ПОТРЕБИТЕЛЬ и census плюс пустая строка, без удалений. `git rev-parse 895f9ee:contracts/229-g1-g9-judges-policy.md` → b454cbd0c49844664920b8d96255456f3bff8440; `git rev-parse 73dc53453:contracts/229-g1-g9-judges-policy.md` → 9dfd1241380a6a294eafe0ea7d249e678f597626. `git show -s --format=%P 73dc53453` → 895f9ee025ee8f5e1e4b28e011dd7ef6090f8d01 4ac583aa1caa9797846c924c66f074de9af8909a; текст merge содержит РАЗРЕШИЛ-ВЛАДЕЛЕЦ на перенос разрешённого текста.
* `git log --oneline 10fd810ca..4b687ec36 -- roles/architect.md roles/critic.md roles/orchestrator.md scripts/zamok_predmeta.sh` → rc 0: a89e2d350 merge 238, ba83ea2e5 нормы карантина 237, 1ababc84d замок 233. `git merge-base --is-ancestor <коммит> 895f9ee` для каждого из трёх → rc 0. Прежний диапазон действительно менял production, но его изменения унаследованы из main; прежний блок опирался на условие задания прежнего вызова, не на текст frozen-контракта. Новое предъявление производственной дельты 229 пусто; в новой рамке К-02 не блокирует.
* Прямые положительные контроли, каждый отдельно, `/usr/bin/time`: `bash fixtures/check_check_contract_ready/doc_048/probe_zhivoy_vyzov_048.sh` → rc 0, 0.17 с, хвост `check_check_contract_ready: ветви «all» зелены`; `bash fixtures/workshop_project/judges_policy_229/probe_consumers_229.sh drill_contract_change` → rc 0, 3.49 с, `барьеров: 1 · фикстур: 1 · предъявлено красным повторным прогоном: 1`; аналогичная команда с `spawn_agent` → rc 0, 3.38 с, `барьеров: 1 · фикстур: 2 · предъявлено красным повторным прогоном: 2`. Все выполнялись против настоящих скриптов и фикстур в клоне OBJECT.
* Справочно `bash scripts/check_consumers.sh . contracts/229-g1-g9-judges-policy.md` → rc 0, 29.41 с, без вывода; не доказательство исполнения проб.
* Замена тела каждого скрипта с сохранением исходного комментарного заголовка на `exit 0`, затем `exit 127`, с запуском соответствующей прямой пробы: ready → rc 1 за 0.02/0.02 с, `контракт без зон принят RC=0` / `не назван «зон»`; drill → rc 1 за 2.03/2.07 с, `барьер остался зелёным` / `барьер вышел кодом 127 ... это неудача запуска`; spawn → rc 1 за 2.84/2.84 с, те же соответствующие диагнозы обеих фикстур. Наивный предварительный контроль без заголовков также вернул rc 1, но для drill/spawn лишь из-за нераспознанной классификации и потому не считается предметным доказательством; после него заголовки сохранены.
* Нейтрализация в ready условия `if ! grep -qE '^ЗОНА ...' ...; then` заменой на `if false; then`; прямая ready-проба → rc 1, 0.10 с, `зонаформ ... принята RC=0`. Нейтрализация в drill вызова `if ! bash "$FROZEN" "$W" ...; then` заменой на `if false; then`; прямая drill-проба → rc 1, 2.53 с, `FAIL drill_contract_change/case_procedura_ne_prinjata.sh: нет положительного контроля`. Исходные байты восстанавливались после каждого опыта.
* Нейтрализация membership: в `scripts/spawn_agent.sh` единственное вхождение `if [ "$found" -eq 0 ]; then` перед `printf "MISMATCH|%s|%s\n"` заменено на `if false; then`, затем `bash fixtures/workshop_project/judges_policy_229/probe_consumers_229.sh spawn_agent` → rc 0, 3.52 с, обе фикстуры зелёного контроля и красного повтора проходят. Восстановлены исходные байты.
* К-07: в клоне скрипт `scripts/check_contract_ready.sh` временно заменён на `exit 0`; `bash scripts/check_consumers.sh . contracts/229-g1-g9-judges-policy.md` до локального тега → rc 0, 28.08 с, без вывода; после `git tag -a frozen/contracts/229/2 73dc53453 -m 'local judge control'` → rc 0, 24.04 с, без вывода. Тег создан только в одноразовом клоне и не предъявляется подлинным опубликованным tag-object. В отличие от прошлого суда, rc 1 до тега не воспроизвёлся; живое окно зависит от доставки и refs. Из исходника `check_consumers.sh` пустое множество тронутых писателей даёт rc 0 до запуска проб. Конкретный зелёный результат здесь сам не подтверждает, исполнялись ли пробы; прямая ready-проба на этой подмене отдельно дала rc 1.

* `export VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck; bash scripts/check_sdacha.sh . contracts/229-g1-g9-judges-policy.md --run` в клоне → rc 0, 230.93 с, `СДАЧА: лист зелёный (двери=4 карта=17/17 дельта=2)`. Запускался один раз. `du -sm .adv229-scratch` → rc 0, 254 МБ. `pre_judge.sh verdict` до коммита → rc 0, `VERDICT_BRANCH=wip/229/adversary`.

## Находки

Блокирующих находок по предъявленному узкому срезу нет. К-02 снят только для новой рамки OBJECT и базы 895f9ee; изменения предыдущего диапазона не отрицаются. Замер mutation membership подтверждает дефект различимости теста, но не демонстрирует дефект честного production: Г-5 и effective testFinding=residual относят его в остатки, а не в FAIL. Не проверены живая приёмка rollout и достоверность model-fact по трассе; их нельзя заменять этим accept.

## Остатки и совет

ОСТАТОК: К-07 — укусил: `check_consumers` rc 0 при дефектном ready и локальном frozen/229/2, 24.04 с; ловец architect/reviewer. Отдельно до тега тоже rc 0 в текущем окружении, поэтому не утверждаю повтор прежней разницы rc до/после тега. Разделять исполнение трёх прямых проб и зелёную дверь окна.

ОСТАТОК: К-08 — укусил: мутация membership и прямая spawn-проба, rc 0 за 3.52 с, вывод двух успешных проверок выше; ловец architect и содержательный reviewer. Источник входа — документированная проверка SHA манифеста против множества SHA авторитета в spawn; механизм — удалён имеющийся отказ MISMATCH. Совет architect: предъявить различение этого условия и честного соседа; production-дефект по этому контрольному мутанту не установлен.

## Карта классов

К-01: ссылка — лист сдачи и setup; см. замеры этого суда и предшествующий вердикт.
К-02: чисто — diff production к 895f9ee rc 0 пустой; три ancestry rc 0.
К-03: чисто — diff blob rc 0, прежние обязательства неизменны.
К-04: н/п — зоны и производные вне исправленного узкого среза.
К-05: чисто — три прямые команды rc 0.
К-06: чисто — контрольные exit 127 трёх потребителей rc 1, не успех.
К-07: чисто — три честных прямых вызова rc 0; отдельный остаток по окну.
К-08: ссылка — контролируемые дефекты rc 1, membership rc 0 как остаток.
К-09: н/п — полный повтор ветвей не заказан.
К-10: чисто — пробы называют фикстуры и результаты, см. сырой вывод.
К-11: н/п — новый оракул в узкой дельте не вводится.
К-12: н/п — новый валидатор формата не вводится.
К-13: н/п — новые секреты не вводятся.
К-14: чисто — честные и отрицательные контроли прямых проб, см. замеры.
К-15: ссылка — прежний суд: STABY 41 SVJAZI 55 ZHIVYH 0, KLETKI 139 KRASNYH 0; не повторялись.
К-16: ссылка — риск и четыре остатка контракта, раздел Модель угроз; живой rollout не проверен.
К-17: н/п — станция, продуктовая архитектура не объявлена.
