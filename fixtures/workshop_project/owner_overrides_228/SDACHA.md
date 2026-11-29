# СДАЧА 228 — owner-overrides

Лист architect; прежние до-реализационные замеры сохранены как история, актуальная красная пачка первого родителя — дельта 228j ниже. Машинные ряды задают ожидаемые rc, check_sdacha перепроверяет их исполнением. Production, CI и реестры не изменены. SHA базы и актуальный census — source.json; адресная привязка — stabs/mutations.json; историческая — код historical_checks.py/historical_snapshot_checks.py.

## Двери

- честная-модель · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --model · 0 · 0
- адресные-стабы · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --stabs · 0 · 0
- синтаксис · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --sintaksis · 0 · 0
- census · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --catalog · 0 · 0
- гигиена-парсинга · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --parsing · 0 · 0
- пре-критик · bash scripts/pre_critic.sh contracts/228-sh3-owner-overrides.md · 0 · 0
- спецификация · bash scripts/check_spec_ready.sh . contracts/228-sh3-owner-overrides.md · 0 · 0
- пересечения · bash scripts/check_precision_gate.sh . contracts/228-sh3-owner-overrides.md · 0 · 0
- модель-угроз · bash scripts/check_threat_model.sh . contracts/228-sh3-owner-overrides.md · 0 · 0
- предпосылки · bash scripts/check_predposylki.sh . contracts/228-sh3-owner-overrides.md · 0 · 0
- грамматика-проводки · bash scripts/check_provodka.sh --grammar . contracts/228-sh3-owner-overrides.md · 0 · 0
- потолки · bash scripts/check_ceilings.sh . · 0 · 0

## Карта классов

- К-01 · чисто · вход: все двери формы перечислены выше; check_sdacha --run исполняет лист, SDACHA_OKRUG разрывает рекурсию · - · -
- К-02 · чисто · вход: R-0114/R-0102, FABLE-RECOMMENDATIONS-1121 §в/Ш-3/Б-6, PLAN-V9 §1/4 и ADR 21.11; фактические четыре двери установлены по census 237 · - · -
- К-03 · чисто · вход: context.py читает высшие frozen и canonical zones_load; регрессы 065/083/200/207/210/217/218/992/071 сохранены; 218 интегрируется прежде cutover · - · -
- К-04 · чисто · вход: зоны architect/implementer/orchestrator раздельны; precision-гейт проверяет пересечения; production/CI здесь не пишутся · - · -
- К-05 · чисто · вход: приёмка задаёт команды и rc; исторический живой пересъём явно ручной, не обязательная дверь · - · -
- К-06 · чисто · вход: historical-missing-tools запускает настоящий historical.py с PATH=/nonexistent и требует rc 2; timeout/SIGPIPE ручного check_zones явно записываются, не объявляются полным доказательством · - · -
- К-07 · чисто · вход: настоящие Bash API, Git и четыре CLI; parsing — runner 041; baseline-identity сравнивает материализованные двери с pinned git show, не двойник инструмента · - · -
- К-08 · чисто · вход: прежние клетки и стабы сохранены; actor-name проверяет буквальный actor; ошибки чтения TSV неизменны; carrier-log-rc-1/rc-127 и carrier-log-junk/crlf/nonhex различают две ветви a2227996c, каждая своим стабом и полным --repo на production-мутанте; см. дельту 228i · - · -
- К-09 · чисто · вход: все 148 строк/586 старых предикатных ответов и живые allow/deny миры сохранены; snapshot требует все 312 пар четырёх CLI на 78 SHA · - · -
- К-10 · чисто · вход: snapshot сверяет rc и хеши обеих труб, покрытие, закрытый перечень четырёх исключений и complete=false; реальный live replay вынесен в ручной --historical · - · -
- К-11 · чисто · вход: все oracle-байты снимаются до субъекта; equality-log и хеши закоммичены; реконструкция reference из измеренного равенства указана явно, не выдана за отдельно сохранённые actual-трубы · - · -
- К-12 · чисто · вход: Bash — bash -n и pinned shellcheck через validate_std; Python — ast; snapshot — JSON Schema Draft 2020-12 через jsonschema; git-факты — plumbing · - · -
- К-13 · н/п · секреты в выводе не предмет; новых secrets/variables/environments нет · - · -
- К-14 · чисто · вход: actor-name содержит равенство/'*' и честные имена с точкой/дефисом/подчёркиванием/цифрой/разным регистром; каждый положительный вход имеет отрицательный no-grant контроль того же CLI/автора/пути; новые стабы привязаны только к различимым неравным именам · - · -
- К-15 · чисто · вход: --catalog сверяет прежние числа с source.json; schema задаёт 78/4/312, snapshot независимо сверяет лог, исходные 532 ответа и точное декартово покрытие · - · -
- К-16 · чисто · вход: рисковая авторизация; граница исторического доказательства — cognitive-only с reviewer, literal-матрицей, живыми мирами и ручным replay перед ленд-ревью · - · -
- К-17 · н/п · станционный предмет, продуктовой модели 188 нет; общий reader и TSV вместо ветвей в дверях · - · -

## Дельта

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-228-v1.md

- К-08 · клетка · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --stabs · 0 · 0
- К-14 · клетка · bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --model · 0 · 0

## Соответствие блоков

| Блок Crit228/1 | Клетки | Стаб (код-якорь в mutations.json) | Ловит --repo |
| --- | --- | --- | --- |
| И3: потеря автора CLI | actor:process:match/other/wildcard, actor:prefix:match/other/wildcard, actor:mint:match/other/wildcard | critic-literal-author; соседний prefix-ignores-actor; существующий ignore-actor дополнительно привязан к process:other/mint:other | Да: эти же живые CLI-миры исполняются без патча production |
| И1: ошибка чтения стала допуском | unreadable:api:eacces/directory/eloop, unreadable:cli:eacces/directory/eloop | critic-oserror-allow; соседний oserror-empty-registry | Да: те же API и check_charter с читаемым контролем |

Способ «клетка»: снять обещание/сузить границу нельзя без изменения И1/И3; канон формата не доказывает передачу автора и fail-closed реальной ошибки чтения. Используются настоящие Git/Bash и системные OSError, а не двойник инструмента. При EACCES проверяется реальное открытие: root, способный читать chmod 000, получает именованный rc 2 батареи, не фиктивный зелёный; EISDIR/ELOOP наблюдаемы и для root.

Новые предикаты: actor match/other/wildcard и ожидаемый rc (мутанты literal-author/ignore-actor, честные равный/'*'); errno подтверждает именно созданную ошибку (реальные chmod 000, каталог и self-symlink, читаемый файл — контроль); rc API/CLI и самостоятельная диагностика (OSError→allow/empty, читаемый grandfather — контроль). Неизменность HEAD проверяется прежним Git-оракулом. Новых дверей/обязательств сверх двух блоков нет; историческая граница не менялась.

## Дельта 228e — Crit228/2 К-08 (тот же класс К-14)

Способ — клетка: обязательство И3/И4 не сужается; канон формата не доказывает буквальность сравнения. Новый самописный разбор не вводится: настоящая check_zones получает реальные Git-автора/SHA/путь и TSV. Процессные exact/prefix и mint — все существующие CLI-вызовы, передающие actor-контекст; mint сохраняет прежнее ограничение автора orchestrator, а process проверяет остальные допустимые авторские имена.

| Блок/мутация | Клетки actor-name (каждая отдельно) | Стаб в stabs/mutations.json | Ловит --repo |
| --- | --- | --- | --- |
| К-08/К-14: author.startswith(actor) | process/prefix/mint: prefix | critic-actor-prefix | Да, те же настоящие CLI без reference-патчей |
| К-08/К-14: lower(actor)==lower(author) | process/prefix/mint: title-case, upper-case; process/prefix: case-reversed | critic-actor-casefold | Да |
| К-08/К-14: actor in author | process/prefix/mint: prefix, infix, suffix | critic-actor-substring | Да |
| К-08/К-14: игнорирование разделителей | process/prefix/mint: trailing-dash, trailing-dot, separator-swap, separator-insert | actor-ignore-separators | Да |
| К-08/К-14: срез до первой точки/дефиса | process/prefix/mint: trailing-dash, trailing-dot; process/prefix: dot-components, dash-components | actor-first-component | Да |

Предикаты новых клеток: no-grant требует rc 1 и сообщение о точных авторе/SHA/пути, чтобы неизвестный автор не прошёл клетку молчаливым skip; grant требует rc 0 для равенства/'*' либо rc 1 с тем же сообщением и без OWNER_OVERRIDES_INVALID для близкого неравного имени. Мутации выше красят каждый свой адресный вход; честные эквиваленты — equal/wildcard для всех трёх видов, equal-dot/equal-dash/equal-underscore/equal-digit/equal-title-case/equal-upper-case для process exact/prefix. Новые авторы объявлены в настоящей frozen-зоне allowed.txt до проверяемого коммита; их outside-путь сначала реально красен без grant. SHA и автор проверены Git plumbing; HEAD сравнивается с памятью до вызова. Новый предмет, двери или обязательства сверх буквального сравнения не добавлены.



## Исторический снимок: происхождение и граница

Решение оркестратора task-architect228c.md: обязательная приёмка включает литеральную матрицу 148/586, живые API/CLI миры и закоммиченный снимок паритета. Живой пересъём 133 SHA × четыре CLI в обязательную приёмку и CI НЕ входит.

Исходный historical.json — 532 ранее снятых ответа неизменённого baseline. Предыдущий прогон 228b длился 6421.70 с и завершился rc 2: timeout baseline/check_zones 60 с. Завершены 82 SHA: 78 с точным паритетом всех четырёх CLI и четыре исключённых из-за SIGPIPE. Полные actual-трубы reference не сохранялись. reproducibility.json поэтому явно имеет provenance.kind=reconstructed-from-equality-log: значения reference восстановлены из historical.json только для строк сохранённого stdout HISTORICAL_SHA <sha> doors=4, которые runner печатал после полного сравнения; это НЕ новый измеренный вывод и НЕ отдельный снимок сырых труб. Источник — прогон версии 247e39679b059dfb8d823e77bfbc95c25152004c, stdout сохранён побайтово в historical-parity.log, его hash включён в манифест/lock. Исключения сохраняют реально снятые saved/rechecked и причину BASELINE_SIGPIPE. complete=false сохраняется; оставшиеся SHA не объявлены доказанными.

Снимок проходит JSON Schema и проверки хешей, точного покрытия, обоих ответов каждой пары, списка исключений и равенства состава с equality-log. Подмена, усечение, скрытый complete=true и рост unreproducible — красные входы. Новые адресные мутанты: игнорирование паритета снимка, тихий рост исключений, игнорирование хеша, замена неизменённого baseline reference и включение live replay в --model. Прежние клетки/мутации не ослаблены; изменения probe.py — только добавления.

## НЕ ЗАЩИЩАЕТ

Живой пересъём исторического CLI-паритета по всем 133 SHA не входит в обязательную приёмку: baseline check_zones нестабилен (наследуемый SIGPIPE/timeout 60 с под нагрузкой); паритет на невоспроизведённых SHA не доказывается. Остаточный риск cognitive-only (AGENTS правило 1). Ловцы — reviewer (полный diff production), литеральная матрица 148/586, живые API/CLI миры, ручной --historical перед ленд-ревью. Пересмотр границы — консультант/владелец, не автор батареи.

Ручная команда: bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --historical. Для production: python3 fixtures/workshop_project/owner_overrides_228/historical.py --historical --repo .; ограничение --seconds 1..2400 (по умолчанию 2400). Она НЕ строка раздела «Двери» и НЕ CI. rc 0 означает только отсутствие расхождений на воспроизведённых; rc 1 — расхождение, rc 2 — недоступный инструмент. complete=false допустим при time budget/timeout/SIGPIPE check_zones, причины/расхождения печатаются и записываются в tmp/scratch-arch228/historical-manual.json; закоммиченные ожидания не перезаписываются.

## Рефлексия процесса

Измеренный дефект 228b — checkpoint сохранял baseline-наблюдения лишь при исключении и вообще не сохранял actual reference. Число 78 в манифесте само по себе не является снимком ответов: для переноса потребовался подлинный equality-log с явной provenance реконструкции. Новый ручной runner сохраняет отдельный scratch-отчёт, а неполный результат не маскируется complete=true. Это наблюдение конструкции стенда; А-NN может быть внесена только оркестратором в main, не в этой wip-ветке.

Первый собственный --stabs выявил двух живых hash-мутантов: вспомогательный rejected ошибочно считал успешный tuple загрузчика ненулевым rc. Исправлен тип наблюдаемого результата (только rc 1 либо именованное исключение), добавлен честный положительный контроль самого загрузчика. Это дефект проверки, не production и не основание ослабить hash-обязательство.

## Проводка исполнения

CI подключает orchestrator; до этого предъявляется только --grammar ПРОВОДКА, не done. Реализация production и регрессы после cutover остаются implementer согласно контракту. Исходный до-реализационный контроль 228b: --repo . rc 1, KLETKI=52 ZELENYE=6 KRASNYE=46; это не результат нового прогона 228c.

## Замер 228c

Последовательный прогон в собственном чистом SSH-origin-клоне с дельтой кандидата: --model rc 0 за 17.67 с; --stabs rc 0 за 35.33 с; --sintaksis rc 0; --catalog rc 0; --repo . rc 1, KLETKI=52 ZELENYE=6 KRASNYE=46. Старые стабы: 35/43, историческая политика: 4/4, снимок: 6/6; во всех группах ZHIVYH=0. Census клеток по группам: 52, 5, 9. Снимок: REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312, complete=false.

pre_critic rc 0 (136.36 с); SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400 check_sdacha --run rc 0 (167.72 с, двери=12 карта=17/17 дельта=0); check_precision_gate rc 0 (21.78 с). Настоящий parsing 041 исполнен в листе, не подменён проверкой профиля.

Ровно одна фоновая ручная проба W --historical --seconds 120: rc 2 за 0.68 с, именованный GIT/tool failure при восстановлении refs.json — в чистом origin-клоне нет объекта ca425084bad2090fbb38535a33d9a5a0ae6445e1 (refs/tags/archive/wip-140-impl-v2-ca425084b). Проба не объявлена зелёной, исключения/ожидания ради неё не изменены; это недоступная предпосылка полного исторического мира, не обязательная дверь. Для живого replay перед ленд-ревью нужна полная объектная база сохранённых тегов.

## Рефлексия 228d

Первая адресная проба нового unreadable:cli:directory нашла дефект самой клетки: честный check_charter пишет штатные ok-строки в stderr. Положительный CLI-контроль теперь требует rc 0 и пустой stdout, не запрещает штатную диагностику; API-контроль остаётся без вывода. Отказ на OSError по-прежнему требует самостоятельную строку OWNER_OVERRIDES_INVALID. Журнал А-NN в wip не пишется; запись при необходимости делает orchestrator в main.

## Замер 228d

Чистый SSH-origin-клон внутри собственной копии, база 1af3cd3c9dbd4e99b1fbc89efc49f10a04c20f10; команды исполнены последовательно. И1/И3 и историческое доказательство не менялись. Все прежние строки probe.py сохранены; новые клетки добавлены. Числа ниже — stdout собственных прогонов, не обещание количества в инвариантах.

```text
--model: RAW_RC=0 SECONDS=32.23
KLETKI=67 ZELENYE=67 KRASNYE=0
--stabs: RAW_RC=0 SECONDS=61.52
STABS=39 BINDINGS=62 ZHIVYH=0
HISTORICAL_STABS=4 BINDINGS=4 ZHIVYH=0
SNAPSHOT_CELLS=9 SNAPSHOT_STABS=6 ZHIVYH=0
--sintaksis: RAW_RC=0 SECONDS=0.32
--catalog: RAW_RC=0 SECONDS=0.08
CELLS=67 STABS=39 BINDINGS=62 ROWS=148 MATRIX=586
--repo .: RAW_RC=1 SECONDS=9.66
KLETKI=67 ZELENYE=9 KRASNYE=58
pre_critic: RAW_RC=0 SECONDS=263.12
check_sdacha --run: RAW_RC=0 SECONDS=304.46
СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=2)
check_precision_gate: RAW_RC=0 SECONDS=23.89
```

Оба мутанта критика проверены полным --model до/после добавления клеток, не только адресным --stabs. Для --repo материализована та же честная/мутантная реализация: байты четырёх дверей и библиотеки копируются обычным --repo, без reference-патчей на этом пути.

| Блок | Способ | Команда/вход | До: rc, секунды | После: rc, секунды, красных |
| --- | --- | --- | --- | --- |
| И3, К-08/К-14 | клетка | --model; build.py process/mint: "$an" → orchestrator | 0, 30.10; 52/52 зелёных | 1, 27.47; 4 |
| И3, К-08/К-14 | клетка | --repo; честный контроль / тот же мутант | н/п | 0, 23.68; 0 / 1, 31.39; 4 |
| И1, К-08/К-14 | клетка | --model; except OSError: sys.exit(0) | 0, 19.96; 52/52 зелёных | 1, 31.52; 6 |
| И1, К-08/К-14 | клетка | --repo; честный контроль / тот же мутант | н/п | 0, 32.51; 0 / 1, 31.15; 6 |

Адресный --stabs отдельно поймал prefix-ignores-actor на actor:prefix:other и oserror-empty-registry на каждой из шести API/CLI ошибок; ignore-actor дополнительно пойман на actor:process:other и actor:mint:other. Все 62 привязки красны своим предъявлением после честного контроля. Сырой полный stdout/stderr прогона хранится в tmp/evidence-228d/ собственной копии. Печать KRASNO snapshot в --model/--stabs — существующий намеренный отрицательный контроль снимка, не новый провал: итог MISMATCHES=0, ZHIVYH=0, rc 0.

## Рефлексия 228e

Предыдущая пара «fixture/orchestrator» различала потерю автора, но не более слабый предикат равенства. Нужны близкие неравные значения и положительные допустимые написания; одной пробы на regex-грамматику недостаточно. No-grant контроль в каждом новом мире дополнительно исключает пустую зелень от необъявленного автора. Журнал А-NN в wip не меняется.

## Замер 228e

Чистый SSH-origin-клон внутри собственной копии, исходный HEAD f60f16ef54496924aaca30070be3dba73970ed6f; наложены только файлы зоны кандидата. Прогоны последовательны. Историческая граница, И1…И3, существующие клетки и стабы не менялись; И4 только уточняет буквальность actor. В probe.py только добавления. Независимый счёт литеральных таблиц через AST: NEW_ACTOR_CASES=57; новых связей в JSON — 42, новых стабов — 5. --catalog независимо получил следующие итоговые числа.

```text
--model: RAW_RC=0 SECONDS=47.27
KLETKI=124 ZELENYE=124 KRASNYE=0
--stabs: RAW_RC=0 SECONDS=72.22
STABS=44 BINDINGS=104 ZHIVYH=0
SNAPSHOT_CELLS=9 SNAPSHOT_STABS=6 ZHIVYH=0
HISTORICAL_STABS=4 BINDINGS=4 ZHIVYH=0
--sintaksis: RAW_RC=0 SECONDS=0.21
--catalog: RAW_RC=0 SECONDS=0.06
CELLS=124 STABS=44 BINDINGS=104 ROWS=148 MATRIX=586
--repo .: RAW_RC=1 SECONDS=23.47
KLETKI=124 ZELENYE=48 KRASNYE=76
pre_critic: RAW_RC=0 SECONDS=331.62
check_sdacha --run: RAW_RC=0 SECONDS=369.67
СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=2)
check_precision_gate: RAW_RC=0 SECONDS=22.08
check_verdict_karta: RAW_RC=0 SECONDS=19.25
КАРТА: 17/17 зелёный
```

SDACHA_TIMEOUT_SEK=1200, SDACHA_BUDZHET_SEK=2400. --repo . намеренно красен: production ещё не реализован; отрицательные клетки, которые baseline уже отвергает, не считаются свидетельством нового reader. Честный материализованный reference предъявлен отдельно через --repo: RAW_RC=0 SECONDS=44.96, KLETKI=124 ZELENYE=124 KRASNYE=0.

Операция actor != author в model/lib_owner.sh заменялась буквально и отдельно; после каждого полного --model модель восстановлена. «До» — самостоятельно исполненный --model на базе f60f16ef5 без новых клеток, не пересказ вердикта. --repo — отдельная материализованная реализация с тем же единственным мутантным сравнением, без патча четырёх CLI на пути --repo.

| Блок | Способ | Операция/стаб | --model ДО: rc / зелёных / с | --model ПОСЛЕ: rc / красных / с | --repo: rc / красных / с |
| --- | --- | --- | --- | --- | --- |
| К-08/К-14 | клетка | critic-actor-prefix | 0 / 67 / 25.24 | 1 / 3 / 48.29 | 1 / 3 / 44.73 |
| К-08/К-14 | клетка | critic-actor-casefold | 0 / 67 / 26.27 | 1 / 8 / 43.87 | 1 / 8 / 43.34 |
| К-08/К-14 | клетка | critic-actor-substring | 0 / 67 / 23.29 | 1 / 9 / 43.35 | 1 / 9 / 44.85 |
| К-08/К-14 | клетка | actor-ignore-separators | н/п | 1 / 12 / 47.04 | 1 / 12 / 47.42 |
| К-08/К-14 | клетка | actor-first-component | н/п | 1 / 10 / 44.52 | 1 / 10 / 44.49 |

Все красные после мутаций — адресные actor-name, равные/'*' и честные имена остались зелёными. --stabs поймал каждую из 42 новых связей отдельно после честного контроля; прежние 62 связи сохранены. Полные сырые stdout/stderr, argv, cwd, rc и секунды — tmp/evidence-228e/ собственной копии. Существующая строка KRASNO snapshot — отрицательный контроль самого снимка с итогом MISMATCHES=0, не провал команды. Ручной --historical не запускался заново: историческое доказательство вне дельты задания 228e.

## Дельта 228g — Adv228: БЛОК 1 (самоамнистия носителя) и БЛОК 2 (staged-единообразие)

Вердикт: verdicts/adversary/contracts-228-impl-v1.md (OBJECT 3173222ac, FAIL). Предмет дельты — выразить оба блока красными клетками и стабами ДО исправления production; production, CI и реестры не тронуты (зона architect). Контракт не менялся: это усиление батареи по вердикту судьи, не ослабление.

БЛОК 1, живой обход воспроизведён на носителе 3173222ac до написания клетки (tmp/repro-adv228.py, scratch): мир `check_charter/permit TAB <sha A> TAB registry/owner-overrides.tsv TAB * TAB R-0114 TAB never` рядом с неавторизованным коммитом A даёт `check_charter.sh <мир>` rc 0 и `--oracle` rc 0 — амнистия носителя собственной строкой данных; grandfather-ключ так не пробивается (guard носителя стоит только у grandfather-ветви).

БЛОК 2, обоснование по тексту И5: «registry/owner-overrides.tsv — уставной источник полномочия… Все пути staged и истории используют is_charter_path, единственный источник» — носитель объявлен уставным документом первой фразой, вторая фраза требует единый предикат для staged и истории. Замороженный reference (build.py) уже несёт ветвь `registry/owner-overrides.tsv)` в is_charter_path; production её не имеет, и staged-правка носителя отвергается зонной дверью «вне зоны», а не уставной санцией. Это нарушение И5 в staged-двери — клетка добавлена.

Честный референс обновлён: permit-ветвь razreshil в build.py::reference() несёт тот же guard носителя, что и grandfather-ветвь (quoted-написание — якорь стаба отличим от grandfather-ветви); model/lib_owner.sh не менялся.

| Блок Adv228 | Клетки | Стаб (якорь по коду) | Красна на --repo |
| --- | --- | --- | --- |
| БЛОК 1: permit-ветвь без guard носителя | authority-self-permit, authority-self-permit-star, authority-self-permit-prefix | authority-self-permit-amnesty — снятие guard у permit-ветви razreshil | Да: rc 0 вместо 1 (живой обход) |
| БЛОК 1: та же амнистия в истории | authority-self-permit-committed, authority-self-permit-delete, authority-self-permit-rename, authority-self-permit-merge | authority-self-permit-amnesty | Да |
| БЛОК 1: guard по судимому пути, не по scope строки | authority-self-grandfather-star, authority-self-grandfather-prefix | authority-self-amnesty (расширен на обе клетки) | Нет: контроли зелёны и на production |
| БЛОК 1: весь замкнутый алфавит И2 | authority-self-key-delete, -mint, -process, -zones-skip, -frozen-skip | authority-self-key-* (guard снят + ключ решения подменён) | Нет: razreshil эти ключи не спрашивает |
| БЛОК 1: положительный контроль | authority-self-permit-allowed (тот же коммит С РАЗРЕШИЛ-ВЛАДЕЛЕЦ → rc 0) | authority-body-off | Нет: rc 0 и на production |
| БЛОК 2: staged-делегирование носителя уставу | check_staged:carrier | carrier-out-of-charter-predicate — удаление ветви носителя из is_charter_path | Да: «вне зоны» rc 1 вместо делегирования |
| БЛОК 2: контроль шва делегирования | check_staged:charter-control (staged AGENTS.md) | staged-charter-predicate-off | Нет: AGENTS.md делегируется и на production |

Прежний обход merge-шума снят по Б-1 Rev228/1: `authority-self-permit-merge` требует только именованного отказа на offender, без patch/fatal-мусора; штатный MD-проход вправе повторить тот же отказ. Санкционированный merge обязан допускаться. Новые адресные контроли и исправление reference описаны в дельте 228h ниже.

## Замер 228g

Собственная копия, носитель 3173222ac + дельта зоны architect; TMPDIR внутри копии; VALIDATE_STD_SHELLCHECK=pinned 0.11.0.

```text
--catalog: rc=0  CELLS=141 STABS=53 BINDINGS=121 ROWS=148 MATRIX=586
--model: rc=0  KLETKI=141 ZELENYE=141 KRASNYE=0  (46.42 c)
--stabs: rc=0  STABS=53 BINDINGS=121 ZHIVYH=0  (77.38 c; каждая новая связь POIMAN отдельно)
--repo .: rc=1  KLETKI=141 ZELENYE=133 KRASNYE=8  (49.81 c)
  красные ровно: authority-self-permit, authority-self-permit-star, authority-self-permit-prefix,
  authority-self-permit-committed, authority-self-permit-delete, authority-self-permit-rename,
  authority-self-permit-merge, check_staged:carrier
--sintaksis: rc=0; --parsing: rc=0 (4/4)
charter_tekst_do_tega_210 --repo .: rc=0  KLETKI=342 ZELENYE=342 KRASNYE=0
```

Исправление production (implementer, по этим красным клеткам): guard носителя до обеих ветвей razreshil() — permit-ветвь получает тот же предикат `p != registry/owner-overrides.tsv`, что grandfather-ветвь; для БЛОК 2 — ветвь `registry/owner-overrides.tsv)` в is_charter_path (как в замороженном reference build.py), чтобы staged-дверь делегировала носитель уставу. Ожидаемый результат: W --repo . → rc 0, KRASNYE=0 при неизменных --model/--stabs.

## Дельта 228h — Rev228/1 Б-1: merge-дельта носителя

§Существующее: `probe.py` строит настоящие Git-миры и вызывает обе формы `check_charter`; `build.py::reference` вводит отдельный цикл носителя; `stabs/mutations.json` — единственный реестр связей. Frozen 228/2 И5 допускает санкционированную merge-дельту и требует строку в теле ТОГО ЖЕ коммита; И7 сохраняет допуск валидного входа. Контракт, production и baseline не меняются.

До правки reference на 732e9db9a собственные адресные `W --repo . --cell merge-sanctioned-carrier` и `--cell merge-branch-only-carrier` дали rc 1 батареи: оба CLI-режима дали rc 1, ложные FAIL по patch-строкам и `fatal: ambiguous argument`. `--cell linear-sanctioned-carrier` дал rc 0. Это тот же класс входа 1 судьи: `ustav/1`, санкционированное добавление в side, расходящийся main и настоящий `git merge --no-ff`, с собственным `.git`.

| Клетка | Обязательство / ожидаемый CLI-результат в обоих режимах | Различимый стаб |
| --- | --- | --- |
| linear-sanctioned-carrier | Та же side-ветка без merge: rc 0, без FAIL/мусора | authority-body-off |
| merge-sanctioned-carrier | Санкция в side и merge: rc 0, без FAIL/мусора | carrier-log-patch; authority-body-off |
| merge-branch-only-carrier | Санкция только в side: rc 1, ровно один FAIL с SHA8 merge-коммита | carrier-log-patch; authority-skip |
| authority-self-permit-merge (усилена) | Самоамнистия не действует; только отказ с SHA8 offender, без patch/fatal | carrier-log-patch; прежний authority-self-permit-amnesty |

Негативный контроль следует И5 буквально: строка side не разрешает merge, даже если деревья side и merge равны. В положительных контролях разрешены штатные ok/итоговые записи, stdout пуст; в отрицательном новом контроле перечень FAIL побайтово равен одной ожидаемой строке, снятой в память до вызова. Усиленные прежние history-клетки требуют точный перечень: один отказ на offender, а в прежнем merge-мире — два канонических отказа на того же offender (отдельный цикл носителя и обычный MD-проход с прежним пояснением грамматики). Внешние строки stderr, включая fatal, запрещены; ожидаемые строки не считываются из мира после вызова.

Способ Б-1 — клетка плюс штатный Git-канон: reference добавляет `--no-patch` к единственному перечислению SHA носителя, сохраняя `--diff-merges=first-parent`. Новый стаб `carrier-log-patch` удаляет только `--no-patch` из этого вызова, восстанавливая дефект production; все три связи предъявляются отдельно после честного контроля. Существующие `authority-body-off` и `authority-skip` расширены только на различимые входы. Каталог встроен в `probe.py`; отдельного catalog.py в семье нет. `model/lib_owner.sh` не меняется: дефект в протоколе обхода Git, не в TSV-reader.

Другие production-двери проверены адресным поиском: `check_zones.sh:505` использует `--format=%H -s --diff-merges=first-parent`, `check_contract_frozen.sh:219` — `-s --format=%H --diff-merges=first-parent`; `-s` уже подавляет patch. В `check_protected.sh` есть `--format=%H -m`, но нет `--diff-merges=first-parent`; `-m` без `-p` patch не включает. В `lib_owner.sh` такого Git-прохода нет. Достижимого второго места данного дефекта в этих четырёх файлах нет, новых клеток для них не добавлено.

С-3 закрыт в production a2227996c: захват rc и именованный FAIL чтения, затем SHA-case до razreshil. Прежнее утверждение о set -e больше неприменимо: удаление if при сохранённом захвате rc даёт fail-open. Rev228b С-5 (`d339bb4de:verdicts/review/contracts-228-impl-v2.md`) отметил отсутствие клеток; Adv228c К-08 (`wip/228/adversary:verdicts/adversary/contracts-228-impl-v3.md`) показал живой обход rc-ветви и ложный диагноз SHA-мутанта. Arb228 (`wip/228/arbiter:verdicts/arbitration/predmet-228-232-granica-obekta.md`, §Исполнение/1) требует две адресные клетки; их исполнение и свидетельства — в дельте 228i ниже. Ленд-merge с изменением носителя по-прежнему сам обязан нести санкцию, не только side-коммит.

Рефлексия: прежний reference воспроизводил дефект production, а отрицательный merge-контроль принимал любой rc 1; это скрыло ложный отказ на санкционированном входе. Положительный merge и точная именованная отрицательная пара закрывают данный класс. Запись А-NN в wip запрещена; журнал main в этой копии не меняется.

## Замер 228h

Собственная изолированная копия на базе 732e9db9a; TMPDIR внутри неё; pinned shellcheck 0.11.0. Команды исполнены последовательно одной цепью `&&`, итоговый rc 0 за 193.84 с:

```text
W --model       rc=0 KLETKI=144 ZELENYE=144 KRASNYE=0
W --stabs       rc=0 STABS=54 BINDINGS=127 ZHIVYH=0
W --catalog     rc=0 CELLS=144 STABS=54 BINDINGS=127 ROWS=148 MATRIX=586
W --parsing     rc=0 итог 4/4 классов закрыто
W --sintaksis   rc=0 SYNTAX rc=0
bash fixtures/workshop_project/charter_tekst_do_tega_210/red_charter_tekst_do_tega_210.sh --repo .
                rc=0 KLETKI=342 ZELENYE=342 KRASNYE=0
```

Все шесть новых связей предъявлены отдельно: три `carrier-log-patch`, две `authority-body-off`, одна `authority-skip`; каждая POIMAN. Снимок: 78 SHA / 4 исключения / 312 решений / MISMATCHES=0; snapshot-стабы 6/6 и historical-стабы 4/4 пойманы. Намеренная строка KRASNO snapshot — прежний негативный контроль снимка, не красная клетка мира.

Первый собственный полный --model выявил неточность нового оракула: штатный MD-отказ несёт пояснение грамматики после SHA8; короткая и полная формы не побайтово равны. Исправлен только ожидаемый канонический перечень для прежнего merge-мира, без ослабления до подстроки или произвольного отказа. Повторный полный прогон выше зелён. Финальный `W --repo .` выполняется на коммите этой пачки; ожидаемые красные Б-1: merge-sanctioned-carrier, merge-branch-only-carrier, усиленная authority-self-permit-merge; остальные 141 (включая новый линейный контроль) должны быть зелёными. Его фактический rc и SHA — в докладе оркестратору.

## Дельта 228i — Arb228 §Исполнение/1, Adv228c К-08

§Существующее: build.py::reference строит цикл носителя на pinned baseline; probe.py вызывает настоящие Bash CLI в независимых Git-мирах, stabs/mutations.json задаёт адресные связи с проверкой единственного якоря. Production a2227996c уже несёт rc-capture/if и SHA-case. Ремонт только в семье 228; frozen 228/2, production, baseline.json, historical/reproducibility и семья 210 не менялись.

Обещание и наблюдение: оба режима CLI на ошибке перечисления возвращают rc 1 с причиной чтения, на не-SHA — rc 1 с причиной протокола ДО razreshil, не ложное обвинение в отсутствии санкции. Это существующие И5/И7 и решение Arb228, не новый суд формата Git. Reference теперь выражает тот же протокол; --no-patch остаётся честным эквивалентом production -s.

| Клетка (обычный CLI и --oracle отдельно) | Инъекция только перечисления | Ожидаемая причина / стаб |
| --- | --- | --- |
| carrier-log-rc-1 | stdout пуст, rc 1 | перечисление коммитов носителя не читается (git log rc=1) / carrier-log-rc-off |
| carrier-log-rc-127 | stdout пуст, rc 127 | перечисление коммитов носителя не читается (git log rc=127) / carrier-log-rc-off |
| carrier-log-junk | rc 0, not-a-sha-line + LF | неверный коммит git log носителя / carrier-log-sha-off |
| carrier-log-crlf | rc 0, 40 lowercase a + CRLF | та же причина; неверная длина с сохранённым CR / carrier-log-sha-off |
| carrier-log-nonhex | rc 0, ABCDEF0123456789ABCDEF0123456789ABCDEF01 + LF | та же причина; допустимая длина, неверный символ / carrier-log-sha-off |

Связи назначены по коду, не новой таблицей frozen-контракта. Первый стаб удаляет только if owner_log_rc…fi; второй — только SHA-case. Захват rc сохранён у обоих. Старые authority-skip/carrier-log-patch перенесены на присваивание с подавлением stderr, их операции/связи сохранены.

carrier_git.py — измерительный shim, не подмена Git как источника истины: точное равенство полного argv единственной команды перечисления (включая -C конкретного мира, диапазон и путь); прочие вызовы exec настоящего Git. До инъекции настоящий Git подтверждает перечень [merge, side] и родителей merge. Трасса каждого режима обязана содержать ровно одно совпадение с ожидаемыми rc/stdout; непопадание — rc 2 батареи CARRIER_INJECTION_NOT_TARGETED, не поимка. Вызов log -1 --format=%B с malformed-аргументом отдельно наблюдается; у честного субъекта таких вызовов нет. FAIL сравнивается побайтово самостоятельной строкой, CR не нормализуется; fatal/посторонние строки недопустимы. Ожидания сняты до субъекта. HEAD и байты реестра сравниваются с памятью после КАЖДОГО режима. Shim не изменяет ни историю, ни реестр.

Каждый новый мир — реальный diverged --no-ff merge с санкцией только side. Честные соседи linear-sanctioned-carrier/merge-sanctioned-carrier дают CLI rc 0; merge-branch-only-carrier — прежний точный отказ на настоящий SHA8 merge. Самоамнистия и все старые клетки сохранены. Компрометация доверенного Git/PATH не принимается в модель угроз: shim доставляет операционный отказ, а не полномочия атакующего.

## Замер 228i

Собственная изолированная копия на базе ccf5a7df2, TMPDIR/SCRATCH внутри копии. Все команды последовательно одной цепью; полный сырой вывод — artifact://699 текущего вызова. Один прогон всей цепи: 404.70 с, итоговый rc 0; это НЕ новый вес шести режимов CI (включает клонирование, две мутантные батареи и 210).

```text
W = bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh
python3 fixtures/workshop_project/owner_overrides_228/production_mutations.py
  RAW_RC=0; внутри два отдельных W --repo <одноразовый-клон>:
  carrier-log-rc-off  ANCHORS=1 RAW_RC=1 KLETKI=149 ZELENYE=147 KRASNYE=2
    KRASNO carrier-log-rc-1; KRASNO carrier-log-rc-127
  carrier-log-sha-off ANCHORS=1 RAW_RC=1 KLETKI=149 ZELENYE=146 KRASNYE=3
    KRASNO carrier-log-junk; KRASNO carrier-log-crlf; KRASNO carrier-log-nonhex
W --repo .     RAW_RC=0 KLETKI=149 ZELENYE=149 KRASNYE=0
W --model      RAW_RC=0 KLETKI=149 ZELENYE=149 KRASNYE=0
W --stabs      RAW_RC=0 STABS=56 BINDINGS=132 ZHIVYH=0
W --catalog    RAW_RC=0 CELLS=149 STABS=56 BINDINGS=132 ROWS=148 MATRIX=586
W --parsing    RAW_RC=0 итог 4/4 классов закрыто
VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck W --sintaksis
               RAW_RC=0 SYNTAX rc=0
bash fixtures/workshop_project/charter_tekst_do_tega_210/red_charter_tekst_do_tega_210.sh --repo .
               RAW_RC=0 KLETKI=342 ZELENYE=342 KRASNYE=0
```

Оба production-мутанта — отдельные git clone --no-hardlinks с собственными .git, автоматически удалённые по завершении; production основной копии не менялся. production_mutations.py — воспроизводимая ручная команда этого доказательства, не новая дверь/CI-шаг. На rc-мутанте исходные CLI дали [0,0] на обоих сбоях; на SHA-мутанте CLI остались [1,1], но с fatal/ложным обвинением, а malformed_body_reads=1 в каждом режиме. Поэтому это разные доказательства: fail-open и утрата правильного протокольного отказа, НЕ два обхода допуска. Ни одного rc 2 за поимку не засчитано.

--stabs предъявил все пять новых связей отдельно (две carrier-log-rc-off и три carrier-log-sha-off), каждую POIMAN после честного контроля. Нормальный реальный SHA-список и все соседи зелёны на обоих мутантах. Независимая мера по AST ключам CARRIER_FAULTS и JSON связям (не запуск --catalog): AST_NEW_CELLS=5, JSON_NEW_STABS=2, JSON_STABS=56, JSON_BINDINGS=132; итог — прежние 144 + 5 клеток, 54 + 2 стаба, 127 + 5 связей. Снимок неизменён: 78 SHA / 4 исключения / 312 решений / MISMATCHES=0; намеренное KRASNO snapshot остаётся прежним негативным контролем.

Рефлексия: модель без новой production-операции не доказывает её сохранность, даже если общий --stabs зелён. Здесь обе операции внесены в reference и отдельно удалены в настоящих production-клонах. Первая независимая AST-мера через literal_eval дала rc 1 на выражении повторения строки; исправлен только способ счёта (число ключей AST), итоговая независимая мера rc 0, никаких порогов/ожиданий не менялось. Новых наблюдений для общего журнала сверх уже названного К-08 нет; NABLIUDENIA_ARCHITECT.md в wip не правится.

## Дельта 228j — фактическая merge-дельта относительно первого родителя

§Существующее: reference в build.py уже перечисляет carrier SHA с проверкой rc и грамматики; carrier_world/merge_carrier проверяют настоящие diverged merge, а stabs/mutations.json задаёт адресные связи с единственным якорем. База этой пачки — 7f56322e5b18d80ec46f9ffe8a80daecac88a580 (ccf5a7df2 + 228i). Frozen 228/2 И5 требует санкцию дельты, И7 сохраняет прежние решения; SHA/rc-протокол и все прежние клетки не менялись.

Обещание и наблюдение: merge с несколькими родителями, но пустым `git diff --quiet c^1 c -- registry/owner-overrides.tsv`, не carrier. Положительный мир: side ответвлена от ustav/1 до санкционированного введения реестра на main, меняет только README; обычный настоящий --no-ff merge не имеет санкции. Оба режима CLI обязаны дать rc 0. До субъекта настоящий Git подтверждает родителей, rc 0 первого diff, rc 1 второго и полный carrier-перечень, включая ложного кандидата merge.

| Клетка | Ожидание | Адресный стаб |
| --- | --- | --- |
| merge-second-parent-only | обычный CLI rc 0, без FAIL | carrier-first-parent-filter-off |
| merge-second-parent-only-oracle | --oracle rc 0, без FAIL | carrier-first-parent-filter-off |
| merge-branch-only-carrier (прежняя) | оба режима rc 1, SHA изменённого merge без санкции | carrier-first-parent-filter-all-merges |
| merge-second-parent-only-side-denied | обычный CLI rc 1, ровно один FAIL с SHA side | carrier-first-parent-history-only |
| merge-second-parent-only-side-denied-oracle | --oracle rc 1, тот же SHA side | carrier-first-parent-history-only |

Отрицательная side-пара сохраняет ту же топологию и пустой diff против ^1: side сама вводит другой валидный реестр без санкции; настоящий merge со стратегией ours сохраняет реестр main. Тело этого merge намеренно санкционировано, чтобы отказ относился ТОЛЬКО к side и не зависел от нового фильтра: разрешение merge не разрешает side. Прежние merge-sanctioned-carrier/merge-branch-only-carrier отдельно сохраняют суд настоящей merge-дельты по И5.

Ожидания SHA и байты реестра сняты до CLI; после вызова сверяются HEAD/реестр. FAIL проверяется структурно и побайтово carrier_diagnostics, без patch/fatal; положительные/отрицательные режимы — самостоятельные клетки. Предусловия графа не судят реализацию: Git-мир имеет собственный .git, Git не подменяется.

Reference добавляет только проверку числа родителей и канонический first-parent diff после прежнего SHA-case и до razreshil. Стаб удаления фильтра различим на двух положительных клетках; стаб отбрасывания всех merge — на прежней отрицательной merge-дельте; стаб отбрасывания истории вне предков HEAD^1 после перечисления — на двух side-отказах. --no-patch и -s остаются эквивалентными честными записями. Новые якоря — спецификация reference, не утверждение об их наличии в текущем production.

production_mutations.py теперь несёт эти три спецификации вместе с прежними двумя; `--reference` явно материализует reference-кандидат в одноразовых git clone с собственным .git и запускает полные W --repo на мутантах. Без флага используется production-кандидат (после реализации фильтра; якорь обязан быть единственным). ROOT/scripts и другие production-файлы не меняются; мутантные клоны удаляются автоматически. Прежние rc/SHA-мутанты по-прежнему требуют точного прежнего перечня красных; у новых требуется каждая адресная красная связь, возможные дополнительные красные печатаются явно.

## Замер 228j

```text
W = bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh
W --model      RAW_RC=0 KLETKI=153 ZELENYE=153 KRASNYE=0
W --stabs      RAW_RC=0 STABS=59 BINDINGS=137 ZHIVYH=0
W --catalog    RAW_RC=0 CELLS=153 STABS=59 BINDINGS=137 ROWS=148 MATRIX=586
W --parsing    RAW_RC=0 итог 4/4 классов закрыто
VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck W --sintaksis
               RAW_RC=0 SYNTAX rc=0
W --repo .     RAW_RC=1 KLETKI=153 ZELENYE=151 KRASNYE=2
  KRASNO merge-second-parent-only
  KRASNO merge-second-parent-only-oracle
```

Все прежние 149 клеток зелёные; две новые отрицательные side-клетки тоже зелёные. Обе красные возвращают исходный CLI rc 1 вместо ожидаемого 0 с самостоятельной строкой:

```text
  FAIL уставной документ изменён без разрешения владельца: registry/owner-overrides.tsv в b1e079b7
```

merge SHA b1e079b75d646679500fd82f71148c2f20d3875e; side SHA c4e7fbf331239768c5ea236616f07e5b7f36cd60; first_parent_diff_rc=0, second_parent_diff_rc=1. В отрицательном соседе offender — side 2c8a38109106f92464a575f97fbf1002a4eff067, не merge 717b3ca0a4af4fb2b8d69bc7b853210140706f38. Сырой полный W --repo вывод: artifact://808; модель: artifact://793. Артефакты — свидетельства этого вызова, воспроизведение — командами выше.

Счёт --catalog сверяет source.json; пять новых связей --stabs предъявлены отдельно и каждая POIMAN. Исторический снимок неизменён: 78 SHA / 4 исключения / 312 решений / MISMATCHES=0; намеренный KRASNO snapshot остаётся прежним негативным контролем, не новой красной клеткой.

Рефлексия: перечисление git log с --diff-merges=first-parent не доказывает фактическую дельту первого родителя; положительный merge без дельты нужен отдельно от положительного санкционированного merge. Side-отказ изолирован санкцией merge, иначе текущий ложный merge-отказ скрывает, какой SHA действительно судится. Нового процессного наблюдения вне этой конструкции нет; общий журнал А-NN в wip не правится.

Независимая мера по AST словаря SECOND_PARENT_CASES и JSON реестру: AST_NEW_CELLS=4, JSON_NEW_STABS=3, JSON_NEW_BINDINGS=5, JSON_STABS=59, JSON_BINDINGS=137 (rc 0). Это прежние 149 + 4 клетки, 56 + 3 стаба, 132 + 5 связей; числа не выводятся из source.json.

Регресс 210: `TMPDIR=<своя-копия>/tmp/scratch-arch228 bash fixtures/workshop_project/charter_tekst_do_tega_210/red_charter_tekst_do_tega_210.sh --repo .` → RAW_RC=0, KLETKI=342 ZELENYE=342 KRASNYE=0.

Изолированные reference-кандидаты (`production_mutations.py --reference`, artifact://812):

```text
carrier-log-rc-off                  ANCHORS=1 RAW_RC=1 RED=[carrier-log-rc-1, carrier-log-rc-127] MATCH=1
carrier-log-sha-off                 ANCHORS=1 RAW_RC=1 RED=[carrier-log-junk, carrier-log-crlf, carrier-log-nonhex] MATCH=1
carrier-first-parent-filter-off     ANCHORS=1 RAW_RC=1 RED=[merge-second-parent-only, merge-second-parent-only-oracle] MATCH=1
carrier-first-parent-filter-all-merges ANCHORS=1 RAW_RC=1 RED=[merge-branch-only-carrier, authority-self-permit-merge] MATCH=1
```

Первый общий прогон runner дал RAW_RC=1: первоначальный пятый стаб добавлял --first-parent прямо в argv перечисления и сломал адресную инъекцию прежних protocol-клеток (W RAW_RC=2, CARRIER_INJECTION_NOT_TARGETED). Это дефект спецификации стаба, не поимка и не дефект production. Он заменён на carrier-first-parent-history-only: отбрасывание не-предков HEAD^1 ПОСЛЕ неизменённого перечисления/SHA-case. Тем самым тот же запрещённый пропуск side наблюдаем без изменения измерительного шва. Адресный `--mutation` runner позволяет предъявить исправленный кандидат отдельно, не повторять уже предъявленные четыре.

Исправленная пачка (artifact://819), одна последовательная цепь, итог RAW_RC=0:

```text
W --stabs  RAW_RC=0 STABS=59 BINDINGS=137 ZHIVYH=0
python3 fixtures/workshop_project/owner_overrides_228/production_mutations.py --reference --mutation carrier-first-parent-history-only
  RAW_RC=0; внутри полный W --repo <одноразовый reference-кандидат>:
  ANCHORS=1 RAW_RC=1 KLETKI=153 ZELENYE=149 KRASNYE=4 MATCH=1
  RED=[merge-branch-only-carrier, merge-second-parent-only-side-denied, merge-second-parent-only-side-denied-oracle, authority-self-permit-merge]
VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck W --sintaksis
  RAW_RC=0 SYNTAX rc=0
```

У исправленного мутанта обе side-клетки наблюдают CLI rc 0 вместо обязательного rc 1; все пять прежних protocol-клеток зелёны, NOT_IMPLEMENTED отсутствует. Честные positive-контроли зелёны. Весь актуальный --stabs повторно предъявил 137 связей после честного контроля, включая две связи нового history-стаба; ZHIVYH=0. Production исходной копии остаётся намеренно красным ровно на двух positive-клетках.

