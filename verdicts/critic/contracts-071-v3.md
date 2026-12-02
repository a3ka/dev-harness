FAIL
OBJECT=4efa321267b73c5c9611ac160f31ec58b2de6c04
СУД: repo=dev-harness; предмет=071; фаза=v3 (суд v+1 frozen-текста по слову владельца R-0469/R-0478: Н-529, вариант В); роль=critic; вызов=1/2 (полный; новая версия контракта — собственный фазовый бюджет «1 полный + ≤1 исправительный»; повтор того же OBJECT после БЛОК-СРЕДЫ предыдущего запуска Crit071a без accept/FAIL: Н-85 отклонил инструмент, obryv_bez_verdikta, круг содержательного суда не потрачен); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit071b; модель-факт=openai-codex/gpt-6.1-terra; SHA=4efa321267b73c5c9611ac160f31ec58b2de6c04; предыдущий=verdicts/critic/contracts-071-v2.md (accept на frozen 071/2, фаза v2; к кандидату v3 не применяется); исключение=нет

## Область и счёт

Полный суд v3 о новом допуске WT и обязательной модели на OBJECT. Исторический accept v2 не переносится. Независимость авторов по заданию: architect Sol, судья Terra. `bash scripts/models_actual.sh --tsv --bind --session Crit071b` rc 0, две одинаковые строки: `critic openai-codex/gpt-6.1-terra allowed Crit071b 4efa321267b73c5c9611ac160f31ec58b2de6c04`; материализация и сверка записи в HANDOFF — оркестратор. Политика OBJECT: `criticCalls=2`, `testFinding=residual`. Ниже блокируются противоречия обязательной модели и самого предиката и области штатного prepare, а не только недостаток теста при честном production. Старый production не считается реализацией v3.

## Блоки

БЛОКИРУЕТ contracts/071-predpolet-gitw-push-main.md:181 — К-09: обязательная схема отрезает штатную опубликованную ветку, принимаемую prepare.
ОБЯЗАТЕЛЬСТВО: строки 59–65 и 181–190 требуют допуск штатного настоящего prepare, прежних проверок 172 и единой обязательной schema без сужения 172; схема `fixtures/gitw_predpolet/provenance_071.schema.json:15` задаёт поле branch.
СОСТОЯНИЕ: валидный Git ref `wip/071/architect+proof`, локальный и опубликованный в собственном bare-origin, с внешним state и обычным snapshot. `scripts/pre_judge.sh:239` принимает непустую последнюю компоненту без `/`; frozen 172/2 допускает авторскую ветку. Это не подделка учёта. Контрольный запуск настоящего prepare выполнен до проверки схемы.
НАБЛЮДЕНИЕ: prepare rc 0, вывод `OBJECT=53045de151aa368dea5626daafb931f221ccdb1e` и `RUNTIME_WORKTREE=…/state/runtime/071/wip_071_architect_proof`; та же запись со всеми обязательными полями даёт `schema= False`, затем `provenance= False`. Символ `+` допустим Git и 172, но исключён обязательным шаблоном `[A-Za-z0-9._-]+`. Producer обязан записать этот branch, а resolver обязан проверять schema: выполнение обеих частей контракта отказывает штатному runtime.
ЗАКРЫВАЮЩЕЕ СВОЙСТВО: все ветки, принимаемые настоящим prepare в границе 172, представимы в каноне и допускаются при совпадении остальных фактов; недопустимые Git/prepare ветви не становятся санкцией.

БЛОКИРУЕТ contracts/071-predpolet-gitw-push-main.md:186 — К-08: факт привязан к пути и OBJECT, но не к экземпляру созданной регистрации.
ОБЯЗАТЕЛЬСТВО: строки 104–105, 121–123, 177–190 и модель угроз обещают допуск фактически созданного успешным prepare runtime, а не любого WT, появившегося на похожем пути; неполное происхождение отказывается. Задание явно включает повторное использование пути и отрицательные входы созданием/подменой WT через Git; подделка внешнего state не требуется.
СОСТОЯНИЕ: настоящий `prepare` в собственном Git-мире успешно создаёт detached runtime и модель записывает его настоящий факт. Затем штатными `git worktree remove --force <runtime>` и `git worktree add --detach <тот же runtime> <тот же OBJECT>` первая регистрация заменена другой. Учёт, owner и HEAD не подделаны и не менялись. Первая регистрация уже не существует; новый WT не создавался prepare.
НАБЛЮДЕНИЕ: обязательная честная модель `provenance()` возвращает `True`; реальный push через модельную WT-ногу возвращает rc 0 и двигает bare-получателя (`receiver_advanced=True`). Последняя запись точного пути, остальные буквальные поля и HEAD по-прежнему совпадают. Предписанный набор фактов не отличает новый неподтверждённый экземпляр от прежнего и зелёные клетки не доказывают заявленное происхождение.
ОБХОД: выполнить указанные remove/add после успешного prepare; путь и OBJECT повторяются, запись не подделывается, однако именованного отказа нет и получатель продвигается.
ЗАКРЫВАЮЩЕЕ СВОЙСТВО: допуск различает актуальную Git-регистрацию, созданную успешным prepare, и её последующую замену при неизменных пути/HEAD; сохраняются штатный допуск и честный сосед. Решение не предписывает конкретный носитель идентичности.

## Наблюдения и выполненные команды

Все предметные миры были в `.crit071-scratch` собственной копии; записи в живой state не производились. Команды ниже из корня собственной копии, TMPDIR внутри scratch; контрольные скрипты воспроизводимы по приведённым операциям и использовали напрямую `World`, `git`, `append`, `provenance`, `push` из `fixtures/gitw_predpolet/provenance_071.py` OBJECT.

1. `git switch -c wip/071/critic 4efa321267b73c5c9611ac160f31ec58b2de6c04`, `git rev-parse HEAD`, `bash scripts/pre_judge.sh setup --repo "$PWD" --object 4efa321267b73c5c9611ac160f31ec58b2de6c04 --subject 071 --role critic` — rc 0; OBJECT совпал, `JUDGE_BRANCH=wip/071/critic`. `git diff --stat 9189f2a0d..HEAD` — 7 файлов, 850 insertions, 11 deletions; для текста — 206/9. `git log … -- contracts/071-predpolet-gitw-push-main.md` — один текстовый коммит 4efa321, author и committer architect, одна строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ. Построчный diff прочитан; полного автоматического побайтового сравнения frozen-строк не проводил.
2. Контроль формы: `git check-ref-format refs/heads/wip/071/architect+proof` rc 0; `env TMPDIR=… python3 .crit071-scratch/branch_probe.py` rc 0: `prepare rc= 0`, `schema= False`, `provenance= False`. Скрипт создал `World(...,'model')`, опубликовал указанную ветку, вызвал настоящий check_no_leak snapshot и pre_judge prepare, сформировал факт из выданного OBJECT, `common(w.repo)` и выданного WT и вызвал `valid('prepare',fact)` и `provenance(w.repo,wt,'detached')`.
3. Контроль повторного пути: `env TMPDIR=… python3 .crit071-scratch/reuse_probe.py` rc 0, сырой существенный вывод: `prepare-created runtime replaced by git worktree remove/add; provenance= True`; `push rc= 0 receiver_advanced= True`; stderr содержит `gitw ПРЕДПОЛЁТ: чисто` и обновление main. Скрипт вызвал `World(...,'model').runtime()`, корректно завершил observer, удалил WT настоящим Git, вновь добавил detached на том же пути и OBJECT, после чего вызвал `provenance` и `World.push`. Это контроль обязательной модели, не утверждение о будущем production.
4. `bash scripts/check_sdacha.sh <scratch/clone> contracts/071-predpolet-gitw-push-main.md --run` rc 0: `СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=0)`; scratch до/после 250 МБ. Заявленный автором rc совпадает.
5. `bash fixtures/_krasnye_071.sh --model` в клоне rc 0: все 19 имён `ok`, `CELLS=19 GREEN=19 RED=0`. `--stabs` rc 0: все 10 (`directory-name`, `runtime-marker`, `all-detached`, `without-object`, `without-common-dir`, `skip-rest-tags`, `skip-rest-done`, `skip-rest-land`, `skip-rest-code`, `skip-rest-npm`) caught, у каждого `neighbour=True`; `STABS=10 CAUGHT=10 RED=0`. До/после каждого scratch 250 МБ. Дополнительные контрольные случаи выше показывают, что зелень не устраняет противоречий обязательной модели.

   Собственная контрольная мутация в одноразовом клоне: `python3 .crit071-scratch/mutate.py` заменил `return defect == 'without-object' or fact.get('object') == head` на `return True`; затем `bash fixtures/_krasnye_071.sh --model` rc 1, сырой вывод: `RED: wrong-object`, `rc=0 receiver=False live=True`, `gitw ПРЕДПОЛЁТ: чисто`, `CELLS=19 GREEN=18 RED=1`; остальные 18 клеток `ok`. Это удаление существующего сравнения записанного OBJECT, а не специально добавленный фильтр; сосед runtime-live зелёный.
6. Лёгкая production-форма `python3 fixtures/gitw_predpolet/provenance_071.py --repo <scratch/clone>` rc 1, `CELLS=19 GREEN=11 RED=8`: красные runtime-live, isolated-live, independent-live и пять runtime-{tag,done,land,code,npm}-red. Первая причина во всех восьми — старый предполёт именованно отвергает посторонний worktree, получатель не двинут. Это предметная дореализационная краснота, не rc 2 среды. Полный безфлаговый раннер не запускался по дисковому запрету; его `red_predpolet_071.sh:156–164` перед старым пакетом вызывает именно этот адресный слой, а `--model/--stabs` сразу передаются Python. Старая батарея по коду сохранена; полную старую батарею отдельно не исполнял.
7. `git show` живых frozen 140/8, 172/2, 185/1, 235/1 — зоны implementer соответствуют указанным в контракте, в том числе pre_judge; 045/3 — scripts/gitw; 087/1 — scripts/gitw_preflight_071.sh. `git show` frozen 024/6, 031/4, 044/1, 056/1, 045/3, 087/1 прочитаны как доступные объекты, счёт строк соответственно 459/350/470/361/352/260; это не является полным доказательством совместимости всех их положений. 236/1: чужая принятая поставка не создаёт новый долг неизменному предмету. Полный check_zones не запускался и зелёным не объявляется; лист автора сообщил timeout и исторические отказы.
8. `git grep -n -e uchet.jsonl -- scripts .omp/extensions ':!scripts/zamok_predmeta.sh'` rc 0: прямой дополнительный читатель scripts/freeze_contract.sh:599. `scripts/judges_policy.py:97–120` выбирает START/RELEASE после repoId/subjectId; новый факт с `t=RUNTIME_PREPARE_071` не является START или RELEASE. Исчерпывающий динамический прогон всех потребителей учёта не заявляется. `probe_consumers_071.sh` запускает настоящий check_spec_ready и scoped verify_antiplacebo других потребителей. Риск помечен рисковым по безопасности main.
9. Отдельно в собственном клоне: `bash scripts/check_precision_gate.sh <clone> contracts/071-predpolet-gitw-push-main.md` rc 0, stdout `OK`; `bash scripts/check_provodka.sh --grammar <clone> contracts/071-predpolet-gitw-push-main.md` rc 0, вывод пуст; `bash scripts/check_consumers.sh <clone> contracts/071-predpolet-gitw-push-main.md` rc 0, вывод пуст. До/после последовательного прогона scratch 250 МБ. Полный pre_critic отдельно не запускался; лист перед судом повторён по норме.

## Советы и остатки

СОВЕТ contracts/071-predpolet-gitw-push-main.md:463 — факт лёгкой production-красноты через `provenance_071.py --repo` полезно отразить в листе вместо утверждения К-06, что безфлаговый прогон обязан осуществить оркестратор. Это не замена требуемого полного прогона до реализации.
ОСТАТОК: полный `check_zones` и полный старый пакет не испытаны в этом суде; ловец — orchestrator/CI в среде с достаточным дисковым бюджетом. Не засчитываются зелёными.

## Карта классов

К-01: чисто — check_sdacha --run rc 0; setup, precision, grammar, consumers rc 0
К-02: блок — границы R-0469 и штатного prepare нарушены обязательной схемой
К-03: блок — frozen 172/2 и фактический prepare принимают ветку, запрещённую обязательной schema
К-04: чисто — git show frozen 140/8, 172/2, 185/1, 235/1 и 045/3, 087/1; полная дверь зон не заявлена зелёной
К-05: чисто — вход: секция приёмки v3, команда для каждой добавленной группы
К-06: чисто — адресный production --repo rc 1, восемь предметных красных; model rc 0
К-07: блок — честный runtime ветки architect+proof не может пройти обязательную схему
К-08: блок — повторная регистрация WT на старом пути проходит обязательную модель и двигает получателя
К-09: блок — конформная ветка prepare с плюсом не представима в schema
К-10: блок — контроль повторной регистрации: настоящий receiver продвинут при недоказанном происхождении
К-11: чисто — вход: World.push снимает receiver и WT heads перед вызовом субъекта
К-12: чисто — вход: единая JSON Schema и Draft202012Validator; дефект области указан отдельно
К-13: н/п — предмет не вводит секреты или их наружную печать
К-14: чисто — --stabs rc 0, 10 соседей neighbour=True; полнота домена отдельно блокирована
К-15: чисто — --model CELLS=19 GREEN=19 RED=0; --stabs STABS=10 CAUGHT=10 RED=0
К-16: блок — подмена Git WT тем же путём проходит без подделки внешнего state
К-17: н/п — продуктовая архитектурная модель данным инфраструктурным предметом не меняется
