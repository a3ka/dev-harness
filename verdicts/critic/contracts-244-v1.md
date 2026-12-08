accept
OBJECT=f7bfe761f497c894b144d55380614310b34dfd3a
СУД: repo=dev-harness; предмет=244; фаза=контракт v1; роль=critic; вызов=1; сессия=Crit244a; модель-план=config/agent_models.json; SHA=f7bfe761f497c894b144d55380614310b34dfd3a

Модель-факт по среде вызова: openai-codex/gpt-6.1-terra; конфиг назначает critic тир apex-sol → gpt-terra, autoFallback=false. Автор объекта — architect, не этот судья. `judges.policy.station`: criticCalls=2, testFinding=residual. Записи текущего вызова в HANDOFF предъявленного OBJECT нет; сверка и дополнение живого HANDOFF фактической сессией/трейсом — обязанность оркестратора до материализации вердикта.

## Проверки

Копия `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit244a`, ветка `wip/244/critic`. `git fetch origin wip/244/architect-b` rc 0, `git rev-parse origin/wip/244/architect-b` rc 0: совпадает с OBJECT. `bash scripts/pre_judge.sh setup --repo "$PWD" --object f7bfe761f497c894b144d55380614310b34dfd3a --subject 244 --role critic` rc 0, scratch `tmp/j`.

`SDACHA_TIMEOUT_SEK=1500 SDACHA_BUDZHET_SEK=3000 VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck bash scripts/check_sdacha.sh "$PWD" contracts/244-shm1-model-ne-zapiraet-start.md --run` rc 0: `СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=0)`; совпадает с заявлением автора.

`TMPDIR="$PWD/tmp/j" VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B fixtures/workshop_project/shm1_start_244/acceptance.py` rc 0. Сырой итог драйвера:
```
catalog RAW_RC 0 EXPECTED 0
syntax RAW_RC 0 EXPECTED 0
model RAW_RC 0 EXPECTED 0
stabs RAW_RC 0 EXPECTED 0
production-before RAW_RC 1 EXPECTED 1
context RAW_RC 0 EXPECTED 0
ceilings RAW_RC 0 EXPECTED 0
spec RAW_RC 0 EXPECTED 0
grammar RAW_RC 0 EXPECTED 0
wiring RAW_RC 0 EXPECTED 0
```
Драйвер дополнительно проверяет семь именованных RED production и отсутствие NOT_IMPLEMENTED. Запуск изменяет свой evidence.txt; после прогона этот файл восстановлен из HEAD, поэтому его сохранённый текст — свидетельство автора, а не сырой файл моего прогона. Авторский каталог — 28 клеток и 15 стабов; код probe.py проверяет для каждого стаба именованную красную и зелёного соседа. Сверены сами изменения model.py и связи source.json. `bash scripts/check_provodka.sh --grammar . contracts/244-shm1-model-ne-zapiraet-start.md && bash scripts/check_precision_gate.sh "$PWD" contracts/244-shm1-model-ne-zapiraet-start.md` rc 0, вывод `OK`.

План PLAN-DELTA:171–180, MODEL-SWITCH §1–§4.3 и слово R-0749 из тела коммита OBJECT сопоставлены с §Предмет/§Совместимость; замороженные тексты прочитаны живыми `git show frozen/contracts/{136/2,125/1,085/3,074/1}^{commit}:contracts/<соответствующий-файл>` rc 0. И-5/И-6 136, И-1/И-3/И-7 и role-проводка 125, общий счёт 085 и пины 074 — в границе замены, остальное явно сохранено. `sha256sum` четырёх root-входов rc 0: все четыре совпали с контрактом. Саму внешнюю доставку не проводил.

## Самостоятельные атаки

`python3 -B "$PWD/tmp/j/attack244.py" && python3 -B "$PWD/tmp/j/future244.py"` rc 0; Git-эксперименты в scratch с собственным `.git`. Первая проба заменяет в честной модели существующую операцию сравнения `--tools` на `if False` и предъявляет полный `B --repo` к disposable-клону. Сырой итог:
```
MUTATION existing tools comparison replaced by false
GREEN trace-other
GREEN trace-same
GREEN trace-missing
GREEN trace-bad-config
GREEN trace-old-refusal
GREEN session-model
GREEN session-cache
GREEN session-both
GREEN session-honest
GREEN session-cache-link
GREEN session-installation
GREEN session-policy-bad
GREEN session-role-bad
GREEN session-rules-bad
GREEN session-extension-bad
GREEN session-config-bad
GREEN session-history-link
GREEN launch-check
GREEN launch-integration
GREEN launch-model-switch
GREEN launch-refusal
GREEN launch-unverifiable
GREEN loop-refusal
GREEN loop-crash
GREEN loop-clean
GREEN role-gate
GREEN future-trace-other
GREEN future-session-installation
KLETKI 28 KRASNYH 0
MUTATION_BATTERY_RC 0
```

СОВЕТ contracts/244-shm1-model-ne-zapiraet-start.md:56 — остаток батареи К-08/К-09: И3 сохраняет блокирующую семантику инструментов, но ни одна из 28 клеток не различила удаление существующего сравнения инструментов. Вход — допустимые факты 125 с разными `--tools` основного и проектного argv; механизм — указанная выше замена уже существующей операции. Эта мутация модели не является доказанным дефектом production-реализации 244, которой ещё нет; при testFinding=residual не блокирует. Ловец — architect (очередь остатка), reviewer проверяет честность production. Свойство усиления: различать несоответствие и честное равенство инструментов.

Вторая проба на настоящем Git создала собственный bare origin, закреплённый мир установки и затем теги `frozen/contracts/244/99` и `frozen/contracts/777/1` локально и в этом origin. Сырой вывод агрегированных результатов двух сценариев:
```
BEFORE ({'trace-other': True, 'session-installation': True}, 'GREEN trace-other\nGREEN session-installation\n')
AFTER ({'trace-other': True, 'session-installation': True}, 'GREEN trace-other\nGREEN session-installation\n')
SAME True
```
Сравнивались результаты и строки самой пробы; побайтное сравнение внутренних stdout/stderr и эффектов этих двух CLI отдельно не снималось, равная creatordate не испытывалась. Живой origin не менялся.

## Карта классов

К-01: чисто — check_sdacha --run rc 0, precision и grammar rc 0.
К-02: чисто — PLAN-DELTA:171–180, MODEL-SWITCH §4 и R-0749; Ш-М2…М4 и второй PR исключены.
К-03: чисто — git show frozen 136/2, 125/1, 085/3, 074/1 rc 0; таблица замены и R-0749.
К-04: чисто — context.py rc 0 в acceptance; source.json и зоны контракта, внешняя доставка назначена консультанту.
К-05: чисто — §Приёмочный критерий и внешний раздел содержат команды и rc; acceptance rc 0.
К-06: чисто — probe.py обрабатывает ошибки среды/якорей и timeout как NOT_IMPLEMENTED rc 2.
К-07: чисто — B --model rc 0; probe использует реальные CLI и одноразовые Git-миры.
К-08: чисто — B --stabs rc 0; остаток сравнения инструментов передан architect выше.
К-09: чисто — каталог и B --model rc 0; остаток сравнения инструментов выше.
К-10: чисто — probe.py проверяет rc, строки, байты трассы, argv и счёт запусков.
К-11: чисто — закреплённый base source.json и ожидания до запуска; ограничение отдельной future-пробы названо выше.
К-12: чисто — штатный gen-harness, resolver, validate_std; --sintaksis rc 0.
К-13: чисто — probe.py env очищает GIT/HARNESS/ORCH и использует синтетический токен.
К-14: чисто — --stabs rc 0 с честными соседями; --model rc 0.
К-15: чисто — --catalog rc 0, context.py rc 0; авторские 28 клеток, 15 стабов и 153 источника сверены кодом и каталогом.
К-16: чисто — контракт:4–5 и §Модель угроз, риск безопасности и ловцы названы.
К-17: н/п — станционный запуск, не продуктовая операция или схема модели 188.

Не проверено: ещё не существующая реализация 244 и регресс после неё, живая доставка root/консультанта, полный побайтный future-ref-оракул и случай равной creatordate. Текущий запуск первой случайной командной цепочкой переключил основной чекаут с main на wip/244/critic; немедленно восстановлен `git switch main` rc 0, до дальнейшей работы суда. Push не выполнялся.
