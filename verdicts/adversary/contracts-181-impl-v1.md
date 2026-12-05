accept
OBJECT=137667d4b68f3105955e99658d4eb073e8e4daa6
СУД: repo=dev-harness; предмет=181; фаза=реализация (frozen/contracts/181/1); роль=adversary; вызов=1; сессия=Adv181b; модель-план=config/agent_models.json; SHA=137667d4b68f3105955e99658d4eb073e8e4daa6

Суд повторяет прерванный средой вызов 1; рассматривается неизменный OBJECT. Блокирующего нарушения production на испытанных входах не обнаружено. Ниже отдельно сохранены тестовые остатки; эффективная политика testFinding=residual. Честность production — предмет reviewer.

## Карта классов
К-01: чисто — setup OBJECT rc 0; полный сдаточный лист по запрету задания не запускался.
К-02: ссылка — sourceCanon не объявлен; слово владельца и М1–М3, Д1, А1–А2 сопоставлены с контрактом 181.
К-03: чисто — регресс 193: 156/156 rc 0; 204: 29/29 rc 0.
К-04: чисто — git diff --stat ba92e6ed0 3e24c2668 показал только три scripts из зоны implementer; frozen контракт и батарея 181 не менялись.
К-05: ссылка — все три команды --stabs дали rc 0, оговорка о нефильтрации двери ниже.
К-06: чисто — 193 s13 отсутствующий git: rc 2; exit 127 субъекта: батарея rc 2 NOT_IMPLEMENTED.
К-07: чисто — честная модель внутри каждого --stabs дала 51 зелёную клетку; честный implementer-9 rc 0.
К-08: ссылка — адресные мутации и остатки ниже; 15 стабов NAMED_RED True HONEST_NEIGHBOR True.
К-09: ссылка — расширенные суффиксы и остаток implementer-9 ниже; остальные возможные входы не исчерпаны.
К-10: чисто — в проверенных consumer и map клетках сравниваются rc, stdout, stderr, HEAD/refs/index/файлы; done проверяет annotated tag.
К-11: чисто — disposable Git-миры батареи 181, отдельные ожидаемые трубы до запуска субъекта.
К-12: н/п — новый форматный оракул не предмет дельты implementation.
К-13: н/п — секреты и их вывод не предмет 181.
К-14: чисто — честные соседи адресных мутаций зелёные; CRLF=CRLF и implementer-b приняты.
К-15: чисто — STABY 15 ZHIVYH 0; регрессы 193 KLETKI=156 и 204 KLETKI=29.
К-16: чисто — риск авторизации объявлен в контракте 181, остатки разделены с production.
К-17: н/п — контракт 181 явно исключает продуктовую архитектуру 188.

## Измерения

`bash scripts/pre_judge.sh setup --repo "$PWD" --object 137667d4b68f3105955e99658d4eb073e8e4daa6 --subject 181 --role adversary` → rc 0, JUDGE_BRANCH=wip/181/adversary. origin/wip/181/architect-e равен OBJECT.

Поочерёдно, асинхронно: `bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh --stabs --door map`, затем `--door done`, затем `--door consumer`: каждая rc 0, `STABY 15 ZHIVYH 0`. В каждом запуске сначала зелёный честный контроль всех 51 клетки; все 15 мутаций имеют NAMED_RED True и HONEST_NEIGHBOR True. Вопреки имени двери каждый запуск фактически исполнил всю батарею, см. остаток ниже.

`bash fixtures/workshop_project/sdacha_193/red_sdacha_193.sh --repo .` → rc 0, `ИТОГ 193: rc=0 KLETKI=156 ZELENYE=156 KRASNYE=0`. Важно: этот запуск ошибочно сделан без TMPDIR; батарея сама создала временный каталог `/tmp/batareja-193-lbeurnfs`, т.е. вне разрешённой копии. Внешние файлы намеренно не тронуты; оркестратору сообщается нарушение изоляции. Для 204 TMPDIR задан внутри копии.

`env TMPDIR=<копия>/tmp/j bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --repo .` → rc 0, `ИТОГ 204: rc=0 KLETKI=29 ZELENYE=29 KRASNYE=0`. Дельта frozen: `git diff --stat ba92e6ed0 137667d4b -- fixtures/workshop_project/remont_dverej_181 contracts/181-remont-dverej-sdachi-done.md` → rc 0, пусто.

`git log` и `rev-list` в scripts/lib_karta_sdachi.sh:310–316 — ровно два обхода; merge-base точечный на строках 367, 369, ls-tree на каждый коммит отсутствует.

## Атаки

`python3 tmp/attack181.py` строил отдельный настоящий Git-мир на каждое имя и вызывал публичный check_consumers. `implementer-b`, `implementer-9` → rc 0; `implementer-`, `implementerX-b`, `implementer-b/evil`, `implementer-.`, `Implementer-b`, `implementer--b`, `implementer-*`, `implementer-.*`, `implementer-[a]`, `implementer-b c`, `implementer-é`, `reviewer-b`, `orchestrator-x` → rc 1 с `нет ПОТРЕБИТЕЛЬ-пробы`. Отказы ожидаемы; диагностический RED в этом вспомогательном вызове означает несовпадение с неизменённым положительным оракулом исходной клетки. Приоритет своего покрытия, проба своего писателя и vacuous no-change также зелёные в честном контроле 181. Git санирует авторство с LF: отдельный `python3 tmp/identity181.py` напечатал `PERSISTED_GIT_AUTHOR 'implementer-bc'`, rc 0; это не доказательство приёма LF в сохранённой identity. NUL в argv: Python subprocess → `ValueError: embedded null byte`, rc 1; Git-объект с сырым NUL не испытывался.

`python3 tmp/mutate181.py` в disposable клоне со своим .git: удалить проверку %an, нормализовать CR, убрать ancestry, ослабить проверку suffix — каждая дала адресной клетке ERRORS 1, соседу ERRORS 0. Пример: `map-other-judge RED RAW_RC 0`, `map-linear-karta GREEN RAW_RC 0`. Мутант с `suffix != 9*` прошёл обе соседние клетки и полную consumer-батарею: `python3 tmp/fullmut181.py` → `KLETKI 14 KRASNYH 0`, `MUTANT_REJECT_NINE_RC 0`; честный production на implementer-9 rc 0. Это дефект покрытия, не продемонстрированный production-дефект.

`python3 tmp/zero181.py` с расширением regex до начального 0: стандартная `review-zero GREEN RAW_RC 1`, сосед `review-sankcija GREEN RAW_RC 0`: отказ обусловлен и сравнением с именем вызова 5. Первый вызов без TMPDIR завершился rc 1 KeyError TMPDIR; повтор с TMPDIR дал вышеприведённый результат. В отдельном мире `v5`, `SANKCIJA 0`, `python3 tmp/zeroworld181.py`: честный `GREEN RAW_RC 1`, мутант `RED DIAGNOSIS RAW_RC 1` с `done: вердикт вне грамматики:` вместо VERDICT_ROUND_CONFLICT. Это тестовый остаток, не приём нулевого номера на production.

`python3 tmp/exit181.py`: заглушка exit 0 → батарея rc 1 `KLETKI 14 KRASNYH 9`; exit 1 → rc 1 `KLETKI 14 KRASNYH 14`. Сам скрипт затем упал IndexError на пустом stdout exit 127, поэтому отдельно `python3 tmp/exit127.py` → `STUB_RC=127 BATTERY_RC= 2 STDOUT= '' STDERR= "NOT_IMPLEMENTED: SUBJECT_ENV consumer-foreign-suffixb''\n"`. Пустой лист 193 s16 → штатный rc 1; нетронутый писатель — предметный vacuous rc 0.

## Остатки

ОСТАТОК: К-09 — укусил: `python3 tmp/fullmut181.py` → `KLETKI 14 KRASNYH 0`, rc 0 для неверного отказа implementer-9. Ловец: architect — адресная положительная клетка, reviewer — когнитивная честность production.
ОСТАТОК: К-08 — укусил: `env TMPDIR=<копия>/tmp/j python3 tmp/zero181.py` → `review-zero GREEN RAW_RC 1` для снятия нулевого ограничения; сосед зелёный. Ловец: architect — клетка, отделяющая грамматику от конфликта имени; reviewer — честность production.
ОСТАТОК: К-05 — укусил: `--stabs --door map` → в начале также `181 review-sankcija GREEN`, а итог `STABY 15 ZHIVYH 0` включает все двери. В `probe.py:370–410` для --stabs используются CASES и все LINKS вместо выбранных cases; так же для done и consumer. Ловец: architect — scoped исполнение; это дефект инструмента проверки, не production отказ.

Строки НЕ ЗАЩИЩАЕТ не содержат остатка с назначенным ловцом adversary в смысле 192: подделка Git — изоляция/независимые судьи; честность вердикта — несколько cognitive-only судей; чужие done — orchestrator. Проверка содержательной честности и взлом общего uid вне проверяемого инварианта.

Не запускались live done 179/218/087, check_sdacha --run, прочие регрессы 232/231/224 и future-tag атака; предыдущий судья сообщил `--model` и `--repo .` 51/51, независимо здесь полный production `--repo .` не повторялся. Идентичность модели взята из среды назначения, независимость модели и полная проверка изменённого diff остаются reviewer/orchestrator.
