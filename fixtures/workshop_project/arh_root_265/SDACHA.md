# СДАЧА 265 — источник реестра моделей внешнего суда

Публичный шов — настоящий pre_judge.sh architecture-verdict; установка/скрипты из pinned BASE=48760092f91179e7c6f4a754a5baafc170444986, judge repo и architecture repo имеют собственные .git. reference.py удаляет только пару argv на одноразовой установке; production не правится. Настоящие check_sud_model.sh и roles.ts никогда не заменяются. Gh — транспорт зафиксированного ответа PR, не реализация суда.

## Двери

- Model · bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --stabs · 0 · 0
- Catalog · bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --sintaksis · 0 · 0
- Before · bash fixtures/workshop_project/arh_root_265/red_arh_root_265.sh --repo . --before-implementation · 0 · 0
- Context · bash fixtures/workshop_project/arh_root_265/check_context.sh · 0 · 0
- Forward · bash fixtures/workshop_project/arh_root_265/check_context.sh --future-refs · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/265-arh-model-registry-root.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/265-arh-model-registry-root.md · 0 · 0
- Threat · bash scripts/check_threat_model.sh . contracts/265-arh-model-registry-root.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/265-arh-model-registry-root.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери выше, verify.py и сырые evidence.json; pre_critic запускает orchestrator · - · -
- К-02 · чисто · вход: R-0843/m5619, back2 Critic288M/Critic292M; задание 265 и BASE в контракте · - · -
- К-03 · чисто · вход: frozen 260/2 И2, 186/188/140/229; context.json фиксирует source@sha256 и исходные зоны · - · -
- К-04 · чисто · вход: census235 пересечений; production только implementer, CI только orchestrator · - · -
- К-05 · чисто · вход: rc-команды контракта, ДО и ПОСЛЕ раздельны · - · -
- К-06 · чисто · вход: native-empty rc2 DOOR_INFRA_ERROR, отсутствующий snapshot/якорь/runtime rc2 NOT_IMPLEMENTED · - · -
- К-07 · чисто · вход: project-accept без реестра, настоящие pre_judge/models_actual/check_sud_model/roles.ts, --model · - · -
- К-08 · чисто · вход: reference.LINKS, --stabs; CONTROL/NAMED_RED/HONEST_NEIGHBOR по каждой ветви · - · -
- К-09 · чисто · вход: project/station × accept/renamed/other-model/other-object/foreign-session/empty/wrong-pr/wrong-head/native-empty · - · -
- К-10 · чисто · вход: полный rc/stdout/stderr, refs/HEAD/index/config/файлы обоих Git-репозиториев; static-no-judge-root не заменяет поведение · - · -
- К-11 · чисто · вход: literals cases.py и state до run; TSV чужой session получена настоящим scanner до subject · - · -
- К-12 · чисто · вход: ast.parse и сравнение канонических AST, validate_std с bash -n/shellcheck, census235; gate не двойник · - · -
- К-13 · н/п · вход: synthetic сессии и Git-миры без секретов, полного живого журнала нет · - · -
- К-14 · чисто · вход: station-accept сосед return-root, project-accept соседи остальных; renamed-accept честная эквивалентная session · - · -
- К-15 · чисто · вход: --catalog считает cases.CELLS/reference.LINKS, verify.py независимо сопоставляет исполненные имена/цвета с каталогом · - · -
- К-16 · чисто · вход: рисковая авторизация, §Модель угроз, same-uid/установка/source журнала вне границы · - · -
- К-17 · н/п · вход: станционный argv-адаптер, продуктовая операция/схема 188 не добавляется · - · -

## Граница источника трассы

models_actual --session формирует session-id из того же basename; native-empty не доходит до gate и даёт rc2. Нельзя требовать CRITIC_TRACE_REJECTED от недостижимой естественной ветви. Для foreign-session проверяющий заранее запускает НАСТОЯЩИЙ scanner на другом conformant basename, сохраняет его TSV как транспорт и подаёт эти неизменные bytes в адаптер; empty-trace — отдельный пустой транспорт с rc0 источника. В двух этих случаях только models_actual.sh одноразовой установки временно заменён прозрачным cat, затем восстановлен finally; checker/resolver остаются настоящими. Это fault injection на явно названном шве, не свидетельство live-сканирования. Для остальных сценариев scanner тоже настоящий. Native-empty проверяется отдельно полным rc/stdout/stderr.

## До/после и остатки

--repo . до реализации должен иметь rc1 и ровно BEFORE_RED; --before-implementation служит лишь исторической формой листа автора. После implementer обязательны --repo . rc0 и удаление Before-строки из done-листа, не карантин ошибки. Полный check_provodka до подключения нового CI-шага ожидает rc1, после подключения rc0. Существующие семьи 260/252, production и live rollout проверяет implementer/orchestrator после freeze; авторский --model этого не заменяет.

PR-census в доставленной копии недоступен: gh pr list вернул «no git remotes found»; локальные refs и существующие frozen/scripts/fixtures изучены, удалённое отсутствие дубликата не утверждается. Ловец сверки перед раздачей — orchestrator.

Рефлексия для main, без записи общего журнала из wip: требование чужой session/пустой трассы смешало источник scanner с потребителем gate. Цена — дополнительное чтение обеих функций; класс конструкции — невозможный адрес естественного входа. Закрыто явной trace-source инъекцией и отдельным native-empty контролем, без ослабления gate. При хирургической правке неверно указан диапазон probe.py, edit обнаружил вырезанную suite; восстановлено по свежему чтению до первого исполнения. Ловец процесса — не угадывать номера строк после write.
