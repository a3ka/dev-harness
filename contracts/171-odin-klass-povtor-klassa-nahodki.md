# Контракт 171 — ODIN-KLASS, v3

КЛАСС ЗАДАЧИ: кодовый — контракт и красная батарея; production после заморозки.
КЛАСС РИСКА: обычный — процессный учёт; права БД, авторизация продукта, деньги, ПД/health, согласия и юридические действия не затронуты.
ПРОДУКТ: станция
АРХИТЕКТУРА: н/п — продуктовой модели нет.
КОНТЕКСТ: R-0308/R-0310, затравка из wip-234-architect: «второй предмет с тем же классом — стоп и арбитраж» и сигнал отставания, без большой стройки. Измерение консультанта в затравке: К-06 в 232/233/234, четыре вариации в трёх предметах; отставание 120 → 167. Это измерение источника, не собственный пересъём проектов. База aaf59bc7b64e9016a60bee0dc04877386c5dca72.
КОНТЕКСТ: обещание — отказ следующего суда после записанного повтора, не предсказание будущих дефектов. Наблюдение — rc/полный вывод CLI, неизменность HEAD/ledger; табло — число Git и порог профиля. Frozen 192/193/208 и бюджет 229 сохраняются: новый отказ между предметами не ужесточает кап кругов.
КОНТЕКСТ: v2 — слово владельца R-0480/V-0082: политика исторических карт без смены грамматики 193/204. Н-1 reviewer 171 (`verdicts/review/contracts-171-impl-v1.md`, accept fee44c613) и разбор `/tmp/dev-harness-verify/consult171r-report.md`: на TOP171' 814e38750c06035de5c7ca020b002066a4226e69 обе копии ledger останавливают новые суды rc 2 KARTA_INVALID. Обещание v2 — пропуск целой карты с адресным предупреждением, не сброс state/истории и не угадывание классов. Наблюдение — rc, оба потока, HEAD/ledger; карта новых вердиктов по-прежнему судится 193/204.
КОНТЕКСТ: v3 — слово владельца R-0528: три недостающих ПЕРЕСЕЧЕНИЕ implementer (124, 071, 180); обязательства соседей, алгоритм и бюджет судов не меняются.
СДАЧА: fixtures/workshop_project/klass_nahodki_171/SDACHA.md

## Существующее

| Найдено в дереве | Использование / почему недостаточно |
| --- | --- |
| `roles/critic.md` §Быстрый-процесс, кап и §Остановка; 192/1 | Бюджет одного предмета, не повтор класса между предметами; раздел не правится. |
| `scripts/lib_karta_sdachi.sh`, 193/3 | Готовые `karta_proverit`, раскрытие ссылок по committed-фазе; ключи действительно К-01…К-17, статусы чисто/блок/н/п. Второго разбора карты нет. |
| `scripts/lib_klass_nahodki.py` на TOP171' | Реализованный общий helper и три подключённые двери v1; ошибка карты пока поднимается как KARTA_INVALID. Меняется только политика этой ошибки, не источники START/committed FAIL и не остальные отказы. |
| `scripts/pre_critic.sh`, `scripts/pre_judge.sh prepare` | Ранние двери; prepare уже получает repo/state. Добавить вызов единого расчёта. |
| `scripts/zamok_predmeta.sh`, 208/1 | Обязательный вход ядра --sudit; START уже несёт repoId/subjectId/holder/rol/OBJECT, `verdict_sessii` доказывает committed-вердикт. D11/SANKCIJA разрешают повтор роли/OBJECT, SLOVO — лимит группы, не класс. |
| `ops/server/user/orch-tablo`, `scripts/profile_resolver.sh` | Табло refs/PR есть, порога отставания нет; существующий resolver доставляет repoId/workflowPaths и новый числовой ключ через проектный слой. |
| `registry/contracts.tsv`, `registry/plan.tsv`, `registry/*.tsv` | Резерв 171 есть; очередь/паузы/санкции — не учёт классов. Нового реестра не нужно. В closed-without-done.tsv осталась старая 171 R-0206: согласовать с новым поручением должен orchestrator/владелец; architect её не удаляет. |

Поиск Н-470/OKNA-ISTORII в доступном NABLIUDENIA.md базы пуст: строки не выдаются за прочитанные. Открыт PR #1509 `owner/zatravka-236` (OKNA-ISTORII), также #1508 по 231 и носители 140/016/122. Найдены refs wip/229/* и wip/234/*; wip/171/* на origin при старте нет. Чужие ветки не реализация 171. Проверка путей — grep/ls-tree; зоны — канонический zones_load из высших живых frozen-блобов, не рабочей прозы. Прочитаны `git show frozen/contracts/192/1^{commit}:contracts/192-normy-roley-svyazki.md`, аналогично 193/3, 208/1, 229/1. Воспроизводимая сверка: `python3 fixtures/workshop_project/klass_nahodki_171/context.py`.

## Frontier и граница

Один вариант: **два механизма**, общий class-check существующих дверей и расчёт отставания существующего табло. `scripts/lib_klass_nahodki.py` — общий helper, не daemon/индекс/подсистема. Источник — существующие START и committed-карты, не новая БД. Запрет всех новых содержательных судов при незакрытом повторе нужен потому, что класс будущей находки без классификатора неизвестен.

**Одна строка учёта класса:** `ОДИН-КЛАСС: <JSON>` в committed-вердикте arbiter под профильным `workflowPaths.verdicts/arbitration/`. Только поля scope/repoId/class/verdicts, схема RECORD reference. Это единственная новая запись, не дублируется в ledger/реестре. scope = SHA256 UTF-8 realpath SOST из живого контекста замка; новое имя holder/OBJECT его не меняет. Отдельная ведущая сессия имеет свой SOST. JSON содержит два SHA учитываемых FAIL разных предметов. Арбитраж снимает только этот отказ, не даёт accept/санкцию D11.

Вне объёма: классификатор/ИИ-сопоставление, новые реестры, переделка судейских ролей/§Быстрый-процесс, экранная обвязка моба, OKNA-ISTORII. Production не меняется architect-пачкой. Порядок: critic → freeze → implementer → подключение/rollout orchestrator → reviewer → done.

## Инварианты

1. Повтор = класс `блок` раскрытой карты committed FAIL судьи в **двух различных subjectId** одного SOST/repoId. Коммит автора роли совпадает с START holder/rol/subjectId/OBJECT; пути берутся через resolver. Рабочий текст, accept, чисто/н/п, упоминание вне секции, чужой repo/state и два вызова/две фазы одного предмета не создают повтор. Отсутствующая карта не классифицируется догадкой; её обязательность остаётся у 192/193.
2. Незакрытый повтор → helper, pre_critic с `--sostojanie`, prepare и --sudit отказывают новым critic/adversary/reviewer во всех предметах scope **до START/замков**, rc 1, точная самостоятельная строка `ОТКАЗ: ODIN_KLASS К-06` (несколько ключей — сортировка, запятая). Ledger/HEAD неизменны. Arbiter и рабочие роли не блокируются. В prepare новый `--role` (штатный алфавит, default critic) открывает arbiter. Standalone pre_critic без state проверяет форму, не разрешает живой спавн: обязательный --sudit остаётся последней дверью.
3. Одна committed-запись **автора arbiter** с буквальными scope/repoId/class и двумя SHA действительных FAIL разных subjectId снимает отказ этого класса до конца scope. Порядок SHA неважен. Чужие автор/класс/scope/доказательства, незакоммиченный текст, SANKCIJA/SLOVO не снимают его. Новый FAIL того же предмета не стирает старые доказательства. Содержание устранения причины cognitive-only, ловцы arbiter/reviewer.
4. Ошибка Git/профиля/state/ledger/арбитражной записи → rc 2 `NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE …`, не обвинение в повторе. В частности: недоступный Git/нечитаемый объект или история; отказ резолвера/невалидный JSON профиля/отсутствие требуемого поля; несуществующий или нечитаемый state; ошибка чтения/JSON ledger; ошибка JSON или JSON Schema committed-записи арбитра; недоступность/таймаут инструмента карты. Удостоверенное отсутствие ledger в существующем state = нет START. В батарее crash/таймаут/ошибка носителя → rc 2, не поимка мутанта.
5. `git.behindWarningCommits` — необязательное целое ≥0, boolean запрещён; repo-поле перекрывает defaults проекта, отсутствие обоих отключает только сигнал. Стартовое станционное 50 — в registry/harness-project.json, не в коде. Прочие неизвестные ключи сохраняют М-0. Git считает `rev-list --count B..origin/main`, не ahead/возраст: fact > limit → `ОТСТАВАНИЕ B: fact > limit`, равенство/ниже → строки нет; недоступность не становится нулём. Расчёт не fetch/rebase/merge.
6. `python3 ops/server/user/orch-tablo --behind --repo R --branch B` и обычный показ станционных refs используют один расчёт. Проекты вызывают шов установленного ядра на своём репо/профиле; копий правила нет. Обновление рабочей линии после done до следующей пачки — role-норма, не автоматический рестэк/frozen-retag.
7. **Политика исторических карт.** «Карта вне грамматики» — отказ штатного `karta_proverit` по содержимому committed-карты, включая карту с нулём строк (`- К-…`), ссылку на отсутствующий вызов, расширенный статус `чисто по …` и фразу вместо статуса. Такая карта пропускается **целиком**, ни один её класс не угадывается и не учитывается (в том числе строки `блок` до ошибки). На месте пропуска, до обработки следующей карты и до итогового ODIN_KLASS, helper пишет в stderr самостоятельную строку `ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED <JSON>\n`. JSON — UTF-8, ровно поля `commit`, `path`, `reason` в этом порядке, компактные разделители `,`/`:`, без ASCII-экранирования Unicode; значения — полный SHA коммита, repo-relative путь и stdout штатного парсера после `strip()`. Переводы строк/кавычки в значениях экранируются JSON, запись остаётся одной строкой. На каждую пропущенную пару коммит/путь — своё предупреждение. Из-за пропуска stdout и итоговый rc не меняются: без иного повтора rc 0/stdout пуст; при действительном повторе по остальным картам rc 1 и прежняя строка `ОТКАЗ: ODIN_KLASS …` после предупреждений. Это не амнистия ошибок И4 и не изменение грамматики 193/204; arbiter по-прежнему rc 0 без обхода карт и предупреждений.

## Батарея и приёмка

W = `bash fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh`.
Reference материализует pinned-двери с минимальной дельтой build.py/reference.py; не эталон перезаписи свежих production-файлов. --repo не патчит субъект. Связи мутант/вход/точная причина утверждения — MUTATIONS build.py, не frozen-проза.

Конформные миры: настоящий Git, committed-судьи, START, профильные пути, грамматика существующей карты. Контрпример валиден при инвариантности к значениям и расхождении на таком входе. Форматные негативы отдельны. Ожидания rc/обоих потоков/HEAD/ledger снимаются в память до субъекта. Каждый мутант обязан красить свою клетку именно своей причиной; чужой отказ не засчитывается.

- На TOP171' `W --repo .` → rc 1: только новые несовпадения политики исторических карт; все прежние клетки зелёные. После реализации v2 → rc 0, KRASNYE=0. Ошибки И4 остаются ожидаемым rc 2, не пропускаются.
- Честный контроль `W --model` → rc 0, KRASNYE=0: повтор/неповтор, роли, repo/session, профильный путь проекта, верный/ложный арбитраж, три настоящих входа, Git-порог. prepare-arbiter доказывает продолжение до прежней VETKA_NET_LOKALNO, не полный lifecycle prepare.
- Обманные операции `W --stabs` → rc 0, ZHIVYH=0, отдельное предъявление каждой связи и точная RESULT_RC/RESULT_DIAG/RESULT_STDOUT. Честные пары: один предмет/чисто/accept/другая сессия/arbiter/верная запись/равенство порогу.
- Каталог `W --catalog` → rc 0, непустые уникальные клетки/связи; `W --sintaksis` → rc 0, Python AST, bash -n, pinned shellcheck обёртки; bash -n материализованных shell-дверей. Унаследованный lint не переписывается.
- Форма: `bash scripts/check_spec_ready.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md`, `bash scripts/check_provodka.sh --grammar . contracts/171-odin-klass-povtor-klassa-nahodki.md`, `SDACHA_OKRUG=1 bash scripts/pre_critic.sh --repo . contracts/171-odin-klass-povtor-klassa-nahodki.md`, `bash scripts/check_precision_gate.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md`, `bash scripts/check_sdacha.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md --run`, `python3 fixtures/workshop_project/klass_nahodki_171/context.py` → rc 0 при доступном полном реестре.
- После реализации собственные действующие батареи 193/208/229 --repo → rc 0 без переписывания чужих клеток; D9/D11/accept/карта и предупреждающий бюджет сохраняются.
- Orchestrator подключает CI selftest: --model/--stabs/--catalog/--sintaksis, после реализации также --repo .; `bash scripts/gen_ci_steps.sh --check`, `bash scripts/check_provodka.sh . contracts/171-odin-klass-povtor-klassa-nahodki.md` → rc 0 после подключения.
- До done: установленное ядро в станции/mob/back/agent; повтор двух одноразовых предметов → отказ critic/reviewer; arbiter → одна committed-запись → снят только ODIN_KLASS; свой порог табло и обновление после done. Orchestrator прикладывает команды/rc/START/commit к review. Локальная модель не выдаётся за этот rollout.
- Кандидат v2 перед установкой: на копиях ledger обеих станций выполнить команды ниже; итоговая готовность — helper всех ролей rc 0 на обеих копиях, адресные предупреждения вместо KARTA_INVALID. Промежуточный rc 1 `ODIN_KLASS` допустим, требует одного arbiter по двум committed FAIL, а не нового critic; rc 2 недопустим. Копия имеет другой realpath/scope: её результат не доказывает снятие отказа записью для живой станции. Перед cutover orchestrator отдельно сверяет кандидата readonly на настоящем scope, без ротации/редактирования ledger.

`K` — абсолютный корень кандидата, `T` — новый scratch внутри его изолированной копии; команды выполняет orchestrator после реализации (не постоянная батарея, не пустой SOST):

```bash
mkdir "$T"
cp -R /tmp/dev-harness-verify/Consult171r/tmp/state-original "$T/state-station2"
cp -R /tmp/dev-harness-verify/Consult171r/tmp/state-station1 "$T/state-station1"
python3 "$K/scripts/lib_klass_nahodki.py" --repo "$K" --sostojanie "$T/state-station2" --role critic
python3 "$K/scripts/lib_klass_nahodki.py" --repo "$K" --sostojanie "$T/state-station2" --role adversary
python3 "$K/scripts/lib_klass_nahodki.py" --repo "$K" --sostojanie "$T/state-station2" --role reviewer
python3 "$K/scripts/lib_klass_nahodki.py" --repo "$K" --sostojanie "$T/state-station2" --role arbiter
python3 "$K/scripts/lib_klass_nahodki.py" --repo "$K" --sostojanie "$T/state-station1" --role critic
python3 "$K/scripts/lib_klass_nahodki.py" --repo "$K" --sostojanie "$T/state-station1" --role adversary
python3 "$K/scripts/lib_klass_nahodki.py" --repo "$K" --sostojanie "$T/state-station1" --role reviewer
python3 "$K/scripts/lib_klass_nahodki.py" --repo "$K" --sostojanie "$T/state-station1" --role arbiter
```


## Модель угроз

ЗАЩИЩАЕТ:
- От нового содержательного суда после второго записанного предмета класса: один расчёт и обязательный вход --sudit.
- От смешения субъектов/scope и прозы с картой: штатная грамматика, Git-привязка, профильные пути.
- От случайной амнистии чужой строкой: JSON Schema и committed-запись arbiter с доказательствами.
- От невидимого отставания/зашитого порога: Git и единый проектный resolver.

НЕ ЗАЩИЩАЕТ:
- От неверной классификации судьёй/необязательной отсутствующей карты: cognitive-only; ловцы 192/193, reviewer/arbiter.
- От потери классификации пропущенной исторической карты: разрешённая R-0480/V-0082 граница; ловцы orchestrator/reviewer по адресным предупреждениям и 193/204 на новых вердиктах.
- От внешнего запуска LLM мимо ядра/подмены доверенных Git/PATH/state/авторства одним uid: прежняя граница, ловцы стражи/изоляция/reviewer.
- От двух уже начавшихся судов до второго committed FAIL: ловцы замок/оркестратор, не отмена запущенных.
- От непослушания роли обновлению/решению арбитра: cognitive-only, ловцы журнал обменов/reviewer. Окна истории/экраны — другие предметы.

## Зоны

ЗОНА architect: contracts/171-odin-klass-povtor-klassa-nahodki.md fixtures/workshop_project/klass_nahodki_171/
ЗОНА implementer: scripts/lib_klass_nahodki.py scripts/pre_critic.sh scripts/pre_judge.sh scripts/zamok_predmeta.sh scripts/profile_resolver.sh ops/server/user/orch-tablo registry/harness-project.json roles/orchestrator.md .omp/agents/orchestrator.md
ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
ЗОНА critic: verdicts/critic/
ЗОНА reviewer: verdicts/review/

## Пересечения

ПЕРЕСЕЧЕНИЕ architect: contracts/171-odin-klass-povtor-klassa-nahodki.md — 993 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/klass_nahodki_171/ — 054 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ architect: fixtures/workshop_project/klass_nahodki_171/ — 055 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 002 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 003 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 005 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 010 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 011 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 037 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 050 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 061 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 068 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 069 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 124 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 166 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 167 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 169 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 172 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 186 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 188 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 192 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 199 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 215 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 222 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 229 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 998 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: ops/server/user/orch-tablo — 074 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: ops/server/user/orch-tablo — 175 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: registry/harness-project.json — 095 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 005 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 008 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 010 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 011 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 012 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 015 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 026 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 027 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 028 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 029 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 031 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 037 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 038 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 050 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 061 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 068 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 069 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 072 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 074 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 094 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 095 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 099 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 100 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 104 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 124 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 166 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 167 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 169 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 172 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 182 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 186 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 188 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 192 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 199 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 215 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 222 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 229 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 998 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 072 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 094 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 095 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 103 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 122 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 158 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 184 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 187 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 191 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 193 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_critic.sh — 996 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 071 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 140 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 172 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 185 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 206 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 229 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 232 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 054 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 055 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 057 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 059 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 094 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 095 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 097 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 112 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 184 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 226 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 229 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 992 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 996 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 140 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 154 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 167 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 180 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 199 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 208 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 211 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 229 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 002 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 003 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 004 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 005 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 006 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 007 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 008 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 011 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 015 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 016 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 020 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 021 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 027 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 036 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 038 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 039 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 040 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 043 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 045 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 057 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 058 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 059 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 060 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 062 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 063 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 070 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 071 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 072 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 078 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 083 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 084 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 087 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 090 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 092 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 093 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 094 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 095 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 099 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 100 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 109 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 110 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 112 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 114 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: .github/workflows/ci.yml — 996 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 083 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 084 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 087 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 090 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 092 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 093 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 094 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 095 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 103 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 110 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 112 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 113 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 114 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 994 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 996 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 997 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-steps.tsv — 998 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ orchestrator: registry/ci-zamery.tsv — 114 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: .omp/agents/orchestrator.md — 237 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: ops/server/user/orch-tablo — 234 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: roles/orchestrator.md — 237 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/pre_judge.sh — 235 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/profile_resolver.sh — 234 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 233 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 234 дельта 171, прочее сохранено.
ПЕРЕСЕЧЕНИЕ implementer: scripts/zamok_predmeta.sh — 235 дельта 171, прочее сохранено.

## Подключение

ПРЕДПОСЫЛКИ:
- setting Git/frozen refs, Bash, Python 3/jsonschema, jq, shellcheck 0.11.0 (VALIDATE_STD_SHELLCHECK); новых secrets/variables/environments/сервисов нет.
- setting Установка ядра/приёмка четырёх сессий и согласование старого закрытия 171 — orchestrator/владелец, не правка реестра этой копией.

ПРОВОДКА:
- guard=fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh
- role=roles/orchestrator.md «При ODIN_KLASS созови одного арбитра по классу вместо нового содержательного суда; передай два committed FAIL разных предметов и scope живого state. Его запись ОДИН-КЛАСС снимает только этот отказ. После done до следующей пачки обнови рабочую линию от origin/main штатным маршрутом, frozen-тег не двигай. В проектах используй двери/табло ядра со своим профилем/state, без копий правила.»

ПРОВОДКА-ЭНФОРСМЕНТ: class-check и табло — механика, role-канал — вызов арбитра/обновление после done. Доставка нормы штатной генерацией не доказывает поведение LLM.

## Незаполненные требования:
нет
