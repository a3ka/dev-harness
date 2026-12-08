# СДАЧА 209 — засев трассы нового проекта

Исправление батареи по Adv209, вызов 1 FAIL, OBJECT
0928b71976bec8b70f05aaac46a301e349dab8cd (archive/209/adversary-v1-fail-2f635444c3).
Предмет — bootstrap архива назначения, не производство фактов сессии.
Frozen-контроль workshop — 204/1; production и frozen-контракт не меняются.

## Миграция toy-установки под 244 — 2026-12-08

База d9e0804e6 уже вызывает настоящий check_project_session.sh перед exec omp.
World создаёт в station/.omp/profiles/dev/agent обычные пустые config.yml,
models.db, skill-descriptions.db и agent.db. Штатный workshop сам копирует
перечень сева и создаёт W8-ссылку agent.db; сверщик не подменяется.
Ни одна клетка 209/stabs.tsv не задаёт отсутствие этих файлов.
Отрицательные source-* продолжают проверять bootstrapTrace, а не config.yml.
Ожидания rc/stdout/stderr, клетки, канон модели и привязки стабов неизменны.
Зона подтверждена живым frozen/contracts/209/1:contracts/209-zasev-trassy-proekta.md.

W — bash fixtures/workshop_project/zasev_trassy_209/red_zasev_trassy_209.sh.
Прогоны с TMPDIR=<копия>/tmp/j и PYTHONDONTWRITEBYTECODE=1:

- W --repo . → rc 0, KLETKI=27 ZELENYE=27 KRASNYE=0.
- W --model → rc 0, KLETKI=27 ZELENYE=27 KRASNYE=0.
- W --stabs → rc 0, MUTACII=17 SVJAZI=17 POIMANY=17 ZHIVYH=0.
- --catalog/--sintaksis у раннера 209 отсутствуют; дополнительные двери не вводились.

Поиск workshop в fixtures/**/*.sh и fixtures/**/*.py отличает следующие
реальные запуски от статических ссылок. Чужие файлы не исправлялись.
Пути таблицы относительны fixtures/, команды — bash <путь>, кроме указанного Python.
Это факты данного scratch-окружения, не приписывание всех отказов реализации 244.

| Батарея | Исполнение | rc / наблюдение |
| --- | --- | --- |
| workshop_project/red_profil_dva_sloja.sh (054) | настоящий --probe, через к11 семьи 058 | 1, честная b5 красная |
| workshop_project/red_izoljacija_projectid.sh (055) | живой launcher и --probe | 1, диффконтроли стабов сломаны ещё до честной части |
| workshop_project/red_sharing_agentdb.sh (058) | живой launcher и --probe | 1, красные честные клетки; к11: 054=1, 055=0 |
| workshop_project/red_sverka_puti_profylja.sh (059) | настоящий --probe и ранний live-отказ | 1, к9/к17 |
| workshop_project/red_samodostatochnost_repo_060.sh | живой launcher и --probe | 1, к7/к8 |
| workshop_project/red_github_token_070.sh | живой launcher и --probe | 1, ZONE внутри стерегомого дерева |
| _krasnye_105.sh | пять клеток настоящего launcher, включая live | 1; стаб-пак 0, все пять реальных клеток 1 |
| workshop_project/sessii_125/_gruppa_b.sh | настоящий launcher | 0; полный runner не запускался: жёсткий внешний /tmp/dev-harness-verify/s125 |
| workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --repo . | настоящий --fable (dev) и сверщик | 1, repo_pravila_live: НЕЧЕМ-ПРОВЕРИТЬ tools-root-otsutstvuet |
| workshop_project/lyubaja_model_222/red_lyubaja_model_222.sh --repo . | настоящий dev-launcher через World209 | 1, только sosed-198-door-cells, правила |
| workshop_project/shm1_start_244/red_shm1_start_244.sh --repo . | настоящий project-launcher, включая реальный checker | 0, KLETKI 28 KRASNYH 0 |
| workshop_project/rezhim_996/probe.py (python3 -B) | настоящий --print-context/--probe, не exec omp | 1, examined=111 mismatches=7, ROLE_CONTEXT_LEAKS_INSTALLATION |
| check_judge_gate/red_izoljacija_projectid_055.sh | историческая батарея настоящего launcher | 1, диффпроба c1 сломана |
| workshop_project/_verify_055_r3.sh | настоящий launcher, race-проба | 1, первый раунд succ=0/64 |
| workshop_inventory/red_inventar_hub.sh | копии настоящего launcher и мини-модели | общий запуск остановлен tool-timeout 3600 с без rc субъекта: tar включает собственный TMPDIR внутри дерева; рекурсивный мир удалён |

У 070 наблюдается прямой конфликт предписанного TMPDIR внутри launcher-root
с гардом 028; для 059/060 это также возможная причина, не отдельное доказательство.
У 105 _mir_105.sh не создаёт профиль сева, необходимый 244; наблюдение —
live rc1 до omp, но точный stdout сверщика клетка не выводит.
Абсолютный адрес копии содержит dev-harness-sessions: строковые проверки
055/996 могут реагировать на предка scratch, а не на утечку; это остаток среды.

Не исполнялись check_judge_gate/red_{scratch_vnutri_dereva,xdg_vnutri_dereva,
zony_net_v_dereve,migratsija_sohrannost}.sh: настоящие dev-запуски,
но жёсткие внешние /tmp/red028-* вне разрешённого scratch.
check_approval/case_*.sh через scripts/check_approval.sh исполняют настоящий
dev-launcher, но пишут tmp/check_approval вместо предписанного tmp/j; не запускались.
Статические/двойниковые ссылки не доказывают запуск настоящего launcher:
sessii_136, skaner_sekretov_142, ops_server/ops_granica, mutation_matrix_105.py
и model/stabs; context.py читает исходники, а не запускает workshop.
Внешний scratch запрошен у orchestrator, разрешение на момент записи не получено.
Новые процессные наблюдения для main-журнала: расположенный внутри дерева
scratch ломает 028/строковые path-оракулы и вызывает рекурсивный tar семьи 030;
журнал NABLIUDENIA_ARCHITECT.md вне зоны этой ветки, здесь не менялся.

Нижние разделы содержат историческую сдачу предыдущего ремонта 209.

## Двери

- честная-модель · bash fixtures/workshop_project/zasev_trassy_209/red_zasev_trassy_209.sh --model · 0 · 0
- адресные-стабы · bash fixtures/workshop_project/zasev_trassy_209/red_zasev_trassy_209.sh --stabs · 0 · 0
- грамматика-проводки · bash scripts/check_provodka.sh --grammar . contracts/209-zasev-trassy-proekta.md · 0 · 0
- готовность-спеки · bash scripts/check_spec_ready.sh . contracts/209-zasev-trassy-proekta.md · 0 · 0
- идентификаторы · bash scripts/check_ids.sh . · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери модели, стабов, грамматики, spec-ready и IDs выше; полный pre_critic и check_sdacha запускаются отдельно, CI-строка принадлежит orchestrator · - · -
- К-02 · чисто · вход: задание 209, owner-затравка и восемь свойств в инвариантах; состав, источник, метка, вытеснение, непустота, реестр, судебный отказ и повтор имеют наблюдаемые эффекты · - · -
- К-03 · чисто · вход: 095 три поля, 104 пять полей только из JSONL, 166 без сравнения с автором, 169 явный путь, 174 --session и 996 пути сохраняются; меняется только workshop · - · -
- К-04 · чисто · вход: architect пишет контракт и свою fixture-семью; workshop отдан implementer; CI-реестр, замер и ci.yml отданы orchestrator с отдельными ПЕРЕСЕЧЕНИЕ-строками · - · -
- К-05 · чисто · вход: каждый пункт приёмки содержит настоящую bash-команду и rc, красное-до отделено от стабильных машинных рядов листа · - · -
- К-06 · чисто · вход: отсутствие зависимости/субъекта, отказ контроля, таймаут, неединичный якорь, ошибка синтаксиса и пустая выборка дают rc 2 NOT_IMPLEMENTED, не пойманную мутацию · - · -
- К-07 · чисто · вход: копия настоящей цепочки запуска 198; не --probe, а путь до exec транспортного omp; make_task всех не-orchestrator ролей, models_actual и обе судейские двери настоящие · - · -
- К-08 · чисто · вход: адресные исполняемые порчи источника, точного фильтра ролей, режима архива, метки (включая пустую), вытеснения, непустого архива, повторного старта, допуска make_task и обеих ступеней судебной проверки; 17 стабов судятся только собственной привязкой stabs.tsv · - · -
- К-09 · чисто · вход: отсутствие/явная station, путь, пусто/NUL/CRLF/регистр/не-UTF8/null/array/object; фактический и прежний сохранённый архивы с отсутствующей/пустой меткой; неизвестные outsider и префикс implementer-g рядом с допустимыми ролями; модель allowed/denied, старая повторная роль; короткий/длинный и разнорегистровый hex OBJECT · - · -
- К-10 · чисто · вход: точное сравнение rc и полного stdout/stderr байтами без text=True, decode/strip/splitlines перед сравнением; архив, метка и журнал судятся целиком, а не наличием подстроки · - · -
- К-11 · чисто · вход: ожидаемые строки трассы — литералы памяти до запуска, неизменный frozen workshop снимает полный вывод в память до субъекта, make_task получает независимый контрольный TSV; основной чекаут не является миром исполнения · - · -
- К-12 · чисто · вход: JSON разбирает jq; форматы трасс — реальные models_actual/make_task/check_sud_model/judge_gate; синтаксис каждого мутанта судит bash -n; своего парсера JSON, привязки суда или профилей нет · - · -
- К-13 · н/п · секреты не предмет; окружение мира явно содержит только stub-ключи, HOME и launch-chain копия не несут станционного .env или дома секретов · - · -
- К-14 · чисто · вход: outsider и implementer-g соседствуют со всеми разрешёнными; пустая метка сопоставлена с отсутствующей, отказ make_task critic проверяется до/после; содержательные архив и метка имеют 0600; путь/битое значение — с отсутствием и явной station; засев отвергается судом, собственная пяти-полевая JSONL проходит; перед каждой порчей её честный контроль зелён · - · -
- К-15 · чисто · вход: KLETKI/ZELENYE/KRASNYE и MUTACII/SVJAZI/POIMANY/ZHIVYH вычисляются из исполненных непустых наборов; stabs.tsv сверяется с ключами исполняемого словаря, якорь каждой порчи имеет кратность один · - · -
- К-16 · чисто · вход: риск поднят до рискового из-за допуска паков ролей; --sud по-прежнему требует фактические session/OBJECT; доверие станционной ZONE и конкурентная запись названы границами с ловцами · - · -
- К-17 · н/п · проектная архитектурная модель 188 не меняется; расширяется существующий станционный launcher, единственный writer подготовки архива остаётся prepare_model_trace, живую строку orchestrator по-прежнему пишет session-trace · - · -

## Красное-до и проводка

W = bash fixtures/workshop_project/zasev_trassy_209/red_zasev_trassy_209.sh.
W --repo . до ремонта production даёт rc 1 и именованную красную клетку
empty-mark; после ремонта — rc 0, KRASNYE=0. Это наблюдение до/после,
не машинный ряд с фиксированным rc. На OBJECT остальные клетки зелёные.
CI self-test, замер и производный workflow принадлежат orchestrator.

## Дельта

1. Б-1 → клетка empty-mark. До запуска литералы previous и точный отказ
make_task critic (rc 1, «ОТКАЗ: свидетельство не той роли: critic») фиксируются
в памяти. После запуска требуются тот же архив, пустая метка и тот же отказ.
Честный сосед existing-archive без файла метки остаётся зелёным.
Модель исправляет только условие сохранения архива: ! -e seed → ! -s seed.
EMPTY-MARK обращает его обратно (якорь кратности 1) и красит empty-mark.
Production этой пачкой не ремонтируется.

2. Б-2 → клетка archive-mode. На заполненном засеве проверяются полные байты
архива и метки и mode 0600 каждого файла. ARCHIVE-MODE меняет только
chmod 600 "$HARNESS_MODEL_TRACE.new" на chmod 644 (якорь кратности 1),
красит archive-mode, тогда как содержимое и mode метки остаются честными.

3. Б-3 → клетка partial-role. JSONL роли implementer-g (не ключ реестра,
префикс implementer-glm) соседствует со всеми разрешёнными строками.
Требуются точные SEED в обоих файлах и самостоятельная строка диагностики
TRACE_SEED_ROLE_UNKNOWN: implementer-g в полном stderr.
PARTIAL-ROLE меняет grep -Fx на grep -F (якорь кратности 1), красит partial-role.
Соседняя rejestr с outsider и честный список разрешённых ролей остаются зелёными.

Все три привязки — исполняемые mutations(model) + stabs.tsv.
Команда доказательства для каждого блока — W --stabs, rc 0:
честный контроль собственной клетки зелёный, адресный мутант красный.
Это новые наблюдения существующих И1/И2/И4/И5, без нового обязательства.

## Измерения

1. W --repo . на OBJECT: rc 1, KLETKI=27 ZELENYE=26 KRASNYE=1;
единственная красная — empty-mark; archive-mode и partial-role зелёные.
real 125.93 s, user 57.85 s, sys 57.98 s.
2. W --model: rc 0, KLETKI=27 ZELENYE=27 KRASNYE=0.
real 81.82 s, user 44.62 s, sys 45.01 s.
3. W --stabs: rc 0, MUTACII=17 SVJAZI=17 POIMANY=17 ZHIVYH=0.
real 184.84 s, user 97.35 s, sys 98.97 s.
4. bash scripts/pre_critic.sh contracts/209-zasev-trassy-proekta.md:
rc 0, «КРИТИК: дверь зелёная»; real 374.23 s, user 178.34 s, sys 179.96 s.
5. bash scripts/check_sdacha.sh "$PWD" contracts/209-zasev-trassy-proekta.md --run:
rc 0, «СДАЧА: лист зелёный (двери=5 карта=17/17 дельта=0)»;
real 259.38 s, user 147.84 s, sys 141.66 s.

Миры приёмки создаются по одному под абсолютным TMPDIR=.scratch-209c
в собственной копии и удаляются после предъявления. Пинованный shellcheck
0.11.0 задаётся через VALIDATE_STD_SHELLCHECK без смены пина.

