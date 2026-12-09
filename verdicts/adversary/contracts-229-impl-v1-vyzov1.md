БЛОК-СРЕДЫ
OBJECT=f6d2b10752f38e86f2fb5dc822da34faddbfaa07
СУД: repo=dev-harness; предмет=229; фаза=реализация; роль=adversary; вызов=1/2; сессия=Adv229b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=f6d2b10752f38e86f2fb5dc822da34faddbfaa07; предыдущий=нет; исключение=R-0780/V-0339

## Блок среды

Команда (в собственной копии `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/adv229b`, ветка `wip/229/adversary`, HEAD `f6d2b10752f38e86f2fb5dc822da34faddbfaa07` = `origin/wip/229/obj-impl2`), выполнена ПЕРЕД коммитом вердикта и повторена сразу:

```
$ bash scripts/models_actual.sh --tsv --bind --session Adv229b
adversary	openai-codex/gpt-6.1-terra	allowed	Adv229b	f6d2b10752f38e86f2fb5dc822da34faddbfaa07
adversary	openai-codex/gpt-6.1-terra	allowed	Adv229b	f6d2b10752f38e86f2fb5dc822da34faddbfaa07
adversary	zai/glm-5.3	denied	Adv229b	f6d2b10752f38e86f2fb5dc822da34faddbfaa07
[exit=0]
```

Вывод приведён ПОЛНОСТЬЮ дважды с побайтово идентичным результатом, вырезок нет. Наблюдение: в трейсе сессии Adv229b есть строка вне допустимого списка роли (`adversary zai/glm-5.3 denied` — событие model_change/fallback по дополнению 215 печатается как denied; autoFallback роли выключен, переход не авторизован). Подпись вердикта одной допустимой моделью недоказуема, круг суда не расходуется (правило модель-факта 222; Г-2). Это тот же сценарий среды, что оборвал Adv229a; содержательная работа ниже исполнена полностью и не теряется.

## Закрытие Н-1 (подмена доверенной проекции) — ремонт подтверждён

Среда каждого опыта: одноразовый приватный Git-мир `probe.world()` батареи (субъект 141, политика defaults+onExhaustion=arbiter), три технических RELEASE `obryv_bez_verdikta`, настоящий bare origin, настоящая дверь `scripts/zamok_predmeta.sh --sudit` и accounting-оракул `scripts/judges_policy.py accounting`; скрипт `<копия>/tmp/j/sub229.py <режим>`. Живое состояние станции, живой учёт 090, основной чекаут и origin не тронуты.

| Вектор (origin/main не изменён) | accounting | дверь | START | Итог |
|---|---|---|---|---|
| `refs/replace/<sha>` подменяет сообщение опубликованного (прежний Н-1, образец `/tmp/dev-harness-verify/orch/adv229/replace229.py`) | `ARBITRATION_REQUIRED` | rc 1 `ОТКАЗ: OBJECT_UZHE_SUZHEN: ARBITRATION_REQUIRED` | нет | закрыто |
| `.git/info/grafts` `tip → атакующий коммит` (grafts делают атакующего предком tip) | `ARBITRATION_REQUIRED` | rc 1, тот же отказ | нет | закрыто |
| `GIT_REPLACE_REF_BASE=refs/attacker/` + replace-ссылка там, env двери | `ARBITRATION_REQUIRED` | rc 1 | нет | закрыто |
| `core.useReplaceRefs=true` + `refs/replace/<sha>` (флаг против конфига) | `ARBITRATION_REQUIRED` | rc 1 | нет | закрыто |
| `objects/info/alternates` → чужой ODB с коммитом-разрешением | `ARBITRATION_REQUIRED` | rc 1 | нет | закрыто (объект читается, но не предок) |
| `.git/shallow` с границей НАД честным authorization | `ARBITRATION_REQUIRED` | rc 1 | нет | fail-closed: прежний отказ, не ложный зелёный |

Сырые наблюдения ключевых опытов: grafts — `is-ancestor с grafts rc 0`, `с GIT_GRAFT_FILE=/dev/null rc 1`, дверь `door_rc 1 … new_rows []`; replace — `original=b'unrelated published commit\n\n'`, `visible='JUDGES_TECHNICAL_GRANT {…}\n\n'` (подмена видима обычному Git), но дверь отвергла; alternates — `cat-file-e rc 0`, `is-ancestor rc 1`.

Граница (контракт «Модель угроз» НЕ ЗАЩИЩАЕТ — компрометация локальной доверенной проекции), проверено и подтверждено как заявленная граница, не дефект: локальная перезапись `refs/remotes/origin/main` (update-ref на неопубликованный коммит с канонической строкой) и то же символической ссылкой на файл с sha — дверь пускает (`PUSCHEM`, START). Замена самой проекции = компрометация проекции, от чего контракт прямо не защищает; ловец — станционная граница изолированности. Аналогично не атаковались env-подмены самого Git (`GIT_DIR`, `GIT_OBJECT_DIRECTORY`, PATH) — «подмена установки/Git/PATH одним uid» прежняя граница станции по контракту.

Смежное наблюдение (не блок): содержательный RELEASE `verdikt_zakommiten` роли reviewer на том же OBJECT не блокирует допуск роли critic (`content-crossrole`: `retry`, `PUSCHEM`, START). Запись адресна (rol входит в адрес), клетка grant-content-limit проверяет ту же роль; проза контракта «на данном OBJECT нет содержательного RELEASE verdikt_zakommiten» допускает и более широкое чтение — классификация cognitive-only, ловец reviewer/arbiter.

## Закрытие Н-2 (строка допуска и запись) — ремонт подтверждён

Скрипт `<копия>/tmp/j/lines229.py <режим>`; сообщение строится настоящим `git hash-object -t commit -w` по сырым байтам, публикация в приватный bare, запись в учёте честная кроме режима записи. Ожидание по контракту: запрещённое — rc 1 без START; честное — допуск.

- honest (ровно одна LF-строка канона): `retry`, `PUSCHEM`, START — положительный контроль зелёный.
- long (канон + 500 000 байт постороннего текста отдельными строками): `retry`, `PUSCHEM`, START — верно: «ровно одна» строка допуска, посторонние строки не запрещены.
- two-dup (две ИДЕНТИЧНЫЕ канонические строки), two-blank (вторая `JUDGES_TECHNICAL_GRANT {}`), crlf (CR LF в конце), cr-inside (CR после префикса), trailing-space, no-space (без пробела после префикса), indented (пробел перед префиксом), nested-line (префикс не в начале строки), empty-msg (пустое сообщение) — все `ARBITRATION_REQUIRED`, rc 1, `new_rows []`.
- nonutf8 (байт 0xff в конце строки допуска): отвергнуто.
- nul (NUL в сообщении): недостижимо на уровне Git — `git hash-object -t commit -w` отказывает `error: object fails fsck: nulInCommit … refusing to create malformed object` (rc 128); ложного зелёного нет.
- Запись учёта: dup-key (девять членов, повтор `t` равнозначным значением), nested-dup (дубль ключа во вложенном объекте), owner-null, subject-int (subjectId числом), auth-upper (uppercase hex authorization), object-upper — все отвергнуты, `new_rows []`.

## Регрессии ремонта — зелёные

`env -i PATH HOME TMPDIR=/tmp/dev-harness-verify/adv229b/tmp LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=… bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --repo . --case <имя>` в копии, rc 0 у всех: grant-interruption, grant-second-use, grant-replayed-row, grant-future-refs (прежние клетки допуска; расход первым START и неизменность истории проверены клетками), grant-git-replace, grant-two-lines, grant-crlf-line, grant-duplicate-key, grant-owner-suffix (новые клетки; каждая печатает `KLETKI 1 KRASNYH 0`).

## Мутации приёмки (ложная достаточность)

Одноразовые клоны (собственный .git, `<копия>/tmp/mut/<имя>`, HEAD f6d2b107), одна защита ослаблена за раз, ТОЛЬКО соответствующая клетка (`<копия>/tmp/j/mut229.py`):

| Ослабление | Клетка | rc клетки | Поймана |
|---|---|---|---|
| убрать `--no-replace-objects` | grant-git-replace | 1 | да |
| убрать `GIT_GRAFT_FILE=/dev/null` | grant-git-replace | 0 | НЕТ |
| `message.replace(b'\r\n', b'\n')` вместо деления по LF | grant-crlf-line | 1 | да |
| принимать канон среди нескольких строк | grant-two-lines | 1 | да |
| убрать `object_pairs_hook`-проверку дублей | grant-duplicate-key | 1 | да |
| ownerDecision только тип str | grant-owner-suffix | 1 | да (прежний остаток К-15 закрыт) |

Развёрнуто про непойманное: в мутанте без `GIT_GRAFT_FILE=/dev/null` клетка grant-git-replace зелёная (`KLETKI 1 KRASNYH 0`), положительный контроль grant-interruption зелёный, и ВСЕ 24 клетки семьи допуска зелёные; при этом production-опыт `sub229.py grafts` в этом же мутанте даёт ложный допуск (`door granted = True`, `PUSCHEM … new_rows [START]`), а на честном объекте тот же вход отвергнут. Защита несущая, но её снятие батареей не видно: в `build.py` нет стаба/связи для grafts (единственная из пяти проверенных защит ремонта без клетки). Production честен, дефект — только в тесте: по Г-5 (testFinding=residual) это ОСТАТОК в очередь architect, не FAIL. СВОЙСТВО ЗАКРЫТИЯ: стаб «grafts-env-enabled» с клеткой, подменяющей предковость через `.git/info/grafts` (git replace-независимый вход), краснеет на ослаблении и зелёный на честном коде.

## Наблюдённые проверки и их rc

| Проверка | rc | Наблюдение |
|---|---|---|
| `git remote -v` (WORKTREE доставки) | 0 | origin ssh://git@github.com/a3ka/dev-harness.git |
| `git fetch origin wip/229/obj-impl2 wip/229/adversary` | 0 | `origin/wip/229/obj-impl2` = f6d2b107… = SHA предмета |
| `git switch -C wip/229/adversary f6d2b107…` | 0 | судейская ветка ровно wip/229/adversary |
| `bash scripts/pre_judge.sh setup --repo "$PWD" --object f6d2b107… --subject 229 --role adversary` | 0 | JUDGE_SCRATCH=<копия>/tmp/j |
| `sub229.py` replace/grafts/replace-ref-base/core-useReplaceRefs/alternates/shallow2 | 0 | все отвергнуты без START (таблица Н-1) |
| `sub229.py` origin-main-ref/origin-main-symlink/content-crossrole | 0 | граница НЕ ЗАЩИЩАЕТ / наблюдение (выше) |
| `lines229.py` honest/long | 0 | допуск, START (положительный контроль) |
| `lines229.py` two-dup…object-upper (14 недопустимых входов) | 0 скрипт / дверь rc 1 | все отвергнуты, `new_rows []` |
| 9 адресных клеток `--case` в копии | 0 | `KLETKI 1 KRASNYH 0` у каждой |
| `mut229.py` (6 ослаблений) | 0 | 5 пойманы, grafts-env — нет |
| 24 клетки семьи допуска в мутанте grafts-env | 0 | все зелёные — слепота батареи |
| `sub229.py grafts` в мутанте grafts-env | 0 | ложный допуск на ослабленном коде |
| `bash scripts/models_actual.sh --tsv --bind --session Adv229b` | 0 | три строки выше, включая denied glm-5.3 |

Непроверенное (сознательно, по заданию «без тяжёлых батарей»; результаты у оркестратора есть): полный `W --repo .` (167/0 implementer), `W --stabs` (61/82/0), `W --catalog`, `W --sintaksis`, соседи 167/208/211, гонка двух START (mutex доказан Adv229a), `context.py`. Тяжёлые прогоны не выполнялись и как причину denied-строки исключить не могут — она возникает и без них.

## Остатки границы (СОВЕТ с ловцом)

- ОСТАТОК architect (единственный): стаб/клетка для защиты grafts отсутствует — снятие `GIT_GRAFT_FILE=/dev/null` невидимо батарее при доказанно несущей защите (таблица мутаций). Production честен — не FAIL.
- НЕ ЗАЩИЩАЕТ (заявлено контрактом, подтверждено): локальная перезапись `refs/remotes/origin/main` (update-ref/symlink) пускает неопубликованное разрешение; компрометация защищённого origin/main и ложь издателя о слове владельца — cognitive-only, ловец reviewer/владелец.
- Проза v3 «на данном OBJECT нет содержательного RELEASE verdikt_zakommiten» читается шире адресной (crossrole-наблюдение); уточнение wording — cognitive-only.
- Shallow-копия суда ниже authorization даёт прежний ARBITRATION_REQUIRED (fail-closed, без ложного зелёного) — не дефект, наблюдение.
- NUL в сообщении недостижим (git fsck refusing); не-UTF8 отвергается побайтовой сверкой.

## Карта классов

- К-01: чисто — вход: pre_judge setup rc 0, форма impl-v1-vyzov1 по done_forms, ветка wip/229/adversary, первая строка БЛОК-СРЕДЫ по правилу модель-факта.
- К-02: чисто — вход: слово R-0780/V-0339 прочитано в задании/контракте; sourceCanon профиля не объявлен.
- К-03: чисто — вход: контракт v3 прочитан полностью (711 строк); носитель f6d2b107 = merge ремонта.
- К-04: чисто — вход: `git rev-parse origin/wip/229/obj-impl2` = f6d2b107 = SHA; сессия Adv229b в трейсе allowed + одна denied-строка (блок среды).
- К-05: чисто — вход: каждая строка приёмки исполнена командой (таблица rc) либо названа непроверенной явно.
- К-06: чисто — вход: ни один отказ не выдан за успех; rc двери и новые строки учёта приведены для каждого опыта.
- К-07: чисто — вход: honest- и long-допуски зелёные (PUSCHEM, START); батарея на настоящем Git/двери/резолвере.
- К-08: частично — вход: пять из шести ослаблений красят свою клетку; grafts-env — ОСТАТОК architect (таблица мутаций).
- К-09: чисто — вход: ровно одна строка допуска и дубль ключа JSON (включая равнозначный t и вложенный) отвергаются (Н-2а закрыт).
- К-10: чисто — вход: эффект «START без разрешения в доверенной проекции» на ремонтированном объекте не воспроизводится (Н-1/Н-2 закрыты).
- К-11: чисто — вход: replace/grafts/GIT_REPLACE_REF_BASE/core.useReplaceRefs/alternates/shallow — все локальные подмены объектов при неизменном origin/main отвергнуты.
- К-12: чисто — вход: деление только по LF и побайтовая сверка целой строки; CR LF, CR внутри, пробелы, отступ, вложенная строка, не-UTF8 — отвергнуты.
- К-13: чисто — вход: секретов предмет не вводит; канал подлинности — публикация.
- К-14: чисто — вход: честная запись (одна LF-строка, без replace/дублей) даёт допуск; повтор после RELEASE отказан (клетки grant-second-use/grant-replayed-row rc 0).
- К-15: чисто — вход: прежний остаток grant-malformed/owner-suffix закрыт клеткой (мутация owner-type-only поймана); новый остаток grafts-стаб — К-08.
- К-16: чисто — вход: защита «от самодельной записи без опубликованного канонического разрешения» на достижимых состояниях держит; выходы за границу — только заявленные НЕ ЗАЩИЩАЕТ.
- К-17: н/п — станционные двери, продуктовая архитектура не менялась.

Примечание к форме: содержательный итог круга — ремонт Н-1/Н-2 подтверждён, производство дефектов не предъявило; единственный остаток — тестовый (grafts-стаб). Первая строка БЛОК-СРЕДЫ по правилу модель-факта (denied-строка вне допустимого списка), круг суда не расходуется; находки сохранены для оркестратора и следующего вызова.
