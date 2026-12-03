FAIL
OBJECT=da8e25bcd5e74fdc84df62582d6d0f93280b1ef7
СУД: repo=dev-harness; предмет=177; фаза=реализация (impl-v1; ремонт блока вызова 3: Implementer177b da8e25bcd); роль=adversary; вызов=4 (по нумерации материализованных вердиктов фазы impl-v1: вызов 3 FAIL Adversary177c 201405202; новый OBJECT — собственный счёт judges.policy; scoped по дельте ремонта); модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv177d; SHA=da8e25bcd5e74fdc84df62582d6d0f93280b1ef7; предыдущий=verdicts/adversary/contracts-177-impl-v1.md (FAIL, Adversary177c); исключение=нет.

## Область и блок

Узкий повтор по ремонту и вызову 3, плюс явно назначенный регресс. SourceCanon не объявлен. `git diff --stat 0c8285a9f..da8e25bcd` rc 0: один файл scripts/lib_owner.sh, 15 insertions, 2 deletions. `git diff --name-only` rc 0: scripts/lib_owner.sh; frozen 177/1 относит его к зоне implementer. Фикстуры ремонта не менялись.

БЛОКИРУЕТ К-07 — обязательный регресс 218 не проходит на предъявленном OBJECT. ПРОИСХОЖДЕНИЕ: пропущен-ранее. КЛАСС: К-07. ОБЯЗАТЕЛЬСТВО frozen 177/1, инвариант 6 и критерий после cutover: неизменная батарея okno_frozen_v_pr_218 с `--repo .` возвращает rc 0, окна PR сохраняются. СОСТОЯНИЕ: чистый одноразовый SSH-клон, checkout --detach OBJECT, реальные scripts и реальная батарея из него. НАБЛЮДЕНИЕ: `bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo .` rc 1, `KLETKI=71 ZELENYE=8 KRASNYE=63`; например `charter-pr-cache-green RED rc=0 PR_MODE,UNBOUNDED_HISTORY`, `frozen-renamed-values RED rc=1 PR_MODE,RC`, `charter-renamed-values RED rc=1 PR_MODE,UNBOUNDED_HISTORY`. Это именно назначенная проверка регресса, а не новый исследовательский предмет. Связь с ремонтом не утверждается: repair diff не меняет check_charter.sh, check_contract_frozen.sh или батарею 218. В OBJECT поиск PR_ACTIVE, --pr и GITHUB_EVENT_NAME в двух production-файлах не нашёл совпадений; `git diff --stat da8e25bcd origin/main -- scripts/check_charter.sh scripts/check_contract_frozen.sh` rc 0: 486 insertions, 5 deletions. Это наблюдение согласуется с отсутствием PR-режима на старой ветке, но само по себе не доказывает конкретный способ исправления. ЗАКРЫВАЮЩЕЕ СВОЙСТВО: проверять кандидат, в котором настоящие двери сохраняют предусмотренное frozen 218 поведение PR, и его неизменная батарея реально возвращает rc 0. Вопреки ожидаемому зелёному регрессу принять этот OBJECT нельзя; сырое несоответствие не объясняется дельтой ремонта.

## Наблюдения по ремонту

В одноразовом SSH-клоне на OBJECT создано реальное Git-дерево через probe.world, две установки через probe.materialize, разные реестры и символическая ссылка linked/scripts/lib_owner.sh на install/scripts/lib_owner.sh, как в вызове 3. `probe.cli(linked, project)` и `probe.cli(install, project)` дали rc 1 и по 7 FAIL: linked-реестр не импортирован. После записи разрешений в install, `cd install; source scripts/lib_owner.sh; cd project; ROOT=project; owner_override_project_init; owner_override_has …` дал init=0 и has=0. Двухзвенная ссылка и путь `./-linked path/scripts/lib_owner.sh` после смены cwd также дали правильный физический install и has=0. Контрпример можно повторить теми же probe.world/materialize/cli/put/row, что приведены в предыдущем вердикте.

Контрольная замена readlink -f на исходное ${BASH_SOURCE[0]}: W --repo <мутант> rc 1, KLETKI=41 KRASNYE=2, адресные cli-library-link и api-library-relative. Замена на readlink без -f: rc 1, KLETKI=41 KRASNYE=20, в том числе api-library-relative; цепочка ссылок отдельно: честный has=0, мутант has=1. Честная батарея ниже — позитивный контроль. Использованы неизменённый W из клона и отдельные копии scripts/ и registry/ как субъект; замены независимы.

`source /proc/self/fd/3` для открытого реального файла: init=0, станция=install, has=0. `source <(cat "$install/scripts/lib_owner.sh")`: init=0, source=/proc/.../fd/pipe:[...], станция пуста, has=1; ненастоящее имя физической библиотеки молча переключает на локальный режим, а не диагностику. При функции readlink, возвращающей 1 или 127, init=0, station пусто, has=1. Это не доказано достижимым штатным check_zones: он подключает реальный файл по SELF_DIR, а не process substitution; доверенный PATH указан в модели. СОВЕТ implementer: явно отказывать при неразрешимом источнике вместо успеха с пустой станцией. Не заявляется проверка отсутствия программы в реальном PATH.

## Контекст ROOT

Инвариант 5 frozen 177/1 дословно: «Кеши разобранных строк/индекса привязаны к обоим корням; проверка исторического repoId кешируется в памяти по SHA в пределах этого контекста. Повторный запрос не перечитывает файл и не запускает Git/jq заново для того же SHA. Никакого дискового индекса и дополнительных Git-команд для каждого пути.» При смене ROOT после init без повторного init сценарии вызова 3 воспроизведены: другой repoId — first=0 changed=0 reinit=1; тот же repoId и недоступный SHA — first=0 changed=0 reinit=1. Привязка кешей к обоим корням в дельту не вошла. По поиску вызовов scripts/ единственный проектный init — check_zones.sh:411; ROOT задаётся в нём один раз на :325, до init, и не меняется. check_charter, check_protected, check_contract_frozen используют owner_override_has без opt-in; свои ROOT также задают единожды. Поддерживаемого вызывающего, который меняет ROOT между запросами, не обнаружено; по заданному порогу это совет, а не доказанный блок реального вызова. СОВЕТ implementer: сбрасывать контекст при изменении корня или явно определить повторный init как условие API.

## Команды, rc и хвост

W = `bash fixtures/workshop_project/zony_proektnyj_reestr_177/red_zony_proektnyj_reestr_177.sh`; все выполнялись в клоне OBJECT с TMPDIR внутри scratch; синтаксис с VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck и VALIDATE_STD_PYTHON=/usr/bin/python3.

- W --repo .: rc 0, `KLETKI=41 KRASNYE=0`; api-cache-root-repo rcs=[0,1,1], api-library-relative rc=0, cli-library-link rc=1.
- W --model: rc 0, `HONEST_CONTEXT_KEY KLETKI=41 KRASNYE=0`.
- W --stabs: rc 0, `STABS=24 ZHIVYH=0`.
- W --catalog: rc 0, `KLETKI=41 STABS=24 BINDINGS=24`.
- W --sintaksis: rc 0, `SYNTAX rc=0`.
- red_owner_overrides_228.sh --repo .: rc 0, `KLETKI=153 ZELENYE=153 KRASNYE=0`.
- red_check_zones_incr_207.sh --repo .: rc 0, `KLETKI=50 ZELENYE=50 KRASNYE=0`.
- red_incr_pustoe_okno_217.sh --repo .: rc 0, `KLETKI=41 ZELENYE=41 KRASNYE=0`.
- red_okno_frozen_v_pr_218.sh --repo .: rc 1, `KLETKI=71 ZELENYE=8 KRASNYE=63`, подробности блока выше. Команда выполнялась один раз.
- `bash scripts/check_spec_ready.sh . contracts/177-zones-proektnyj-reestr.md`: rc 0, OK.
- `bash scripts/check_provodka.sh --grammar . contracts/177-zones-proektnyj-reestr.md`: rc 0.
- `bash scripts/check_consumers.sh . contracts/177-zones-proektnyj-reestr.md`: rc 0.
- `bash scripts/gen_ci_steps.sh --check`: rc 0.
- `SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/177-zones-proektnyj-reestr.md`: rc 0, `КРИТИК: дверь зелёная`.
- `bash scripts/pre_judge.sh setup --repo <своя копия> --object OBJECT --subject 177 --role adversary`: rc 0; `pre_judge.sh verdict --repo <своя копия> --file <абсолютный путь>` rc 0.

## Остатки и границы

Три мутанта вызова 3 теперь красные: W --repo <мутант> для пропуска ограниченного срока rc 1, `api-until-future RESULT_RC`, KRASNYE=1; для пропуска `*` rc 1, `api-scope-star RESULT_RC`, KRASNYE=1; для пропуска `dir/*` rc 1, `api-scope-directory RESULT_RC`, KRASNYE=1. Следовательно прежний остаток ловца architect по этим трём закрыт на текущей батарее, не объявляется зелёным по инерции. Контракт НЕ ЗАЩИЩАЕТ не перечисляет нумерованных строк К-NN с ловцом adversary; имеется ненумерованная граница доверенных Git/PATH/установки/памяти и намеренного совпадения repoId.

CI по заданию: run 46971165168, 16 SUCCESS + 1 SKIPPED; собственной проверки GitHub CI не заявляю. Мир 140 в зоне с /zones/ не запускался: граница UNSAFE_SESSION_ROOT, свидетельство — указанный CI lane l4; живая приёмка Complior-agent остаётся orchestrator. Проверка карты adversary-пути ожидаемо вне области critic-двери И8 арбитража 232 b2. Scratch до удаления: du -sm = 285 MiB.

## Карта классов
К-01: чисто — git diff 0c8285a9f..da8e25bcd rc 0
К-02: н/п — sourceCanon не объявлен
К-03: н/п — чужие frozen обязательства вне дельты; регресс 218 отдельно
К-04: чисто — git diff --name-only 0c8285a9f..da8e25bcd rc 0, scripts/lib_owner.sh в зоне
К-05: н/п — критерии не менялись после вызова 3
К-06: чисто — readlink rc 1/127, отдельно описана граница доверенной среды
К-07: блок — обязательный регресс 218 на OBJECT красный
К-08: чисто — контрольные мутации пути rc 1 в W
К-09: чисто — цепочка ссылок и путь с пробелом и дефисом
К-10: чисто — реальный CLI linked/actual, по 7 FAIL
К-11: чисто — отдельный Git-мир и независимые реестры
К-12: н/п — прочие классы без изменений с вызова 3
К-13: н/п — прочие классы без изменений с вызова 3
К-14: н/п — прочие классы без изменений с вызова 3
К-15: н/п — прочие классы без изменений с вызова 3
К-16: н/п — прочие классы без изменений с вызова 3
К-17: н/п — прочие классы без изменений с вызова 3
