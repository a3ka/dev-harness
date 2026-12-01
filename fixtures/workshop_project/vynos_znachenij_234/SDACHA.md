# СДАЧА 234 — impl-v4 scoped: короткое профильное имя

OBJECT: `05723f926053e481ed7e3baccf04af7175db04e8`. Решение m3352 (a): в fact-строке — часть профильного repo после последнего `/`; переименование repo меняет строку. Production этой пачкой не меняется. Для зелёного контроля в одноразовом клоне использован только `ops/server/user/orch-tablo` принятого implementer-коммита `50f3707909c2bb72106571b854298a55b61bb5a8`; это композиция байтов, не заявление о проверенном merge-коммите.

## Существующее и дельта impl-v4

Предварительный grep семьи: `dashboard-project-session` проверяет наличие fact-строки, `back-sessions-absent` допускает basename внутри полного owner/repo, `fixed-back-label` ловит другое имя, но не запрещает owner. Полный контроль на OBJECT подтвердил: все прежние клетки зелены при печати полного имени. Отдельной клетки на короткое имя не было.

- `short-profile-name`: настоящая дверь табло, частные свежие station/mob/back-журналы, пустые Git/gh, glob только внутри мира. В первой фазе repo — `some-owner/Renamed-mob` и `some-owner/Renamed-back`; ожидаемые поля fact-строк — ровно `Renamed-mob`/`Renamed-back`, без владельца. Во второй фазе меняются только repo: `another-owner/Retitled-mob` и `another-owner/Retitled-back`; проверяются новые поля и изменение обеих строк. Обе фазы и оба потока предъявляются независимо, без раннего выхода на первом красном.
- Оракул — литеральные имена в памяти до вызова. Сравнение полного поля своей строки секции ПОТОКИ, не поиск имени где-нибудь в stdout. Ошибка CLI/timeout — rc 2, не поимка.
- `full-profile-name`, `owner-profile-name`, `literal-profile-name` → только `short-profile-name`: соответственно полный repo, первый сегмент owner, литерал `Complior-mob`. Каждая ловушка красна в обеих фазах на обоих потоках; литерал дополнительно краснит наблюдение переименования.
- `build.py` меняет только reference в одноразовых установках. Новый честный эквивалент — `split('/')[-1]` вместо `short_repo`, зелёный на этой же клетке.
- `inventory.py --catalog-only`: `CELLS 40 STABS 22 LINKS 27`. Дельта +1/+3/+3. `verify.py --scoped-v4` структурно сверил все прежние записи source.json на OBJECT: неизменны 39 клеток, 19 стабов и 24 связи; прежние функции/предъявления не ослаблены.

## Измерение impl-v4

Команда: `TMPDIR=<своя-копия>/tmp VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck python3 -B fixtures/workshop_project/vynos_znachenij_234/verify.py --scoped-v4` → rc 0, `SCOPED_V4_MISMATCHES 0`.

Полные argv/cwd/stdout/stderr/rc — [results-v4.json](results-v4.json). Все двери последовательно в одном одноразовом клоне OBJECT внутри tmp собственной копии; TMPDIR, ORCH_RESTART_MARKER и ORCH_MARK — в scratch клона. Живая станция/живые loop и peak не затрагиваются.

| Дверь | rc | Наблюдаемый вывод |
|---|---:|---|
| W --repo . на OBJECT | 1 | KLETKI 40 KRASNYH 1; красна ровно short-profile-name |
| W --model | 0 | KLETKI 40 KRASNYH 0 |
| W --stabs | 0 | STABY 22 SVJAZI 27 ZHIVYH 0; все три новые LINK … RED |
| W --catalog | 0 | полный каталог в results-v4.json |
| W --sintaksis | 0 | FORMAT 0 CATALOG 0 CELLS 40 STABS 22 LINKS 27 |
| corrections.py --sessions-equivalent | 0 | EQUIVALENT_CONTROLS 4 KRASNYH 0 |
| W --repo . с принятыми байтами табло 50f370790 | 0 | KLETKI 40 KRASNYH 0 |

| Блок | Способ | Доказательство по классу |
|---|---|---|
| m3352 (a), К-09/К-10 | клетка | разные repo обоих потоков и повторное repo-only переименование; полный owner/repo, owner и литерал различены собственным выводом |
| К-08 | клетка | три адресные ловушки, все LINK красны; не исключение процесса |
| К-14 | канон/инструмент | честное альтернативное извлечение split зелено на том же входе |
| К-15 | генерация из единого источника | код → source.json/stabs.tsv; 39/19/24 прежних записей неизменны, итог 40/22/27 |

Наблюдение процесса для main, без записи общего А-журнала в wip: первая попытка новой фикстуры создавала только проектные журналы; reference требует также station-журнал и честно вернул rc 2 `нет журналов сессий оркестратора`, не ложную поимку стаба. Цена — один scoped-прогон; источник — verify.py --scoped-v4, Model/Stabs/Equivalent-controls. Класс — конструкция мира проверки. Закрыто добавлением свежего station/Lead.jsonl, как в существующей dashboard_sessions; окончательный полный прогон выше зелён.

## Историческая сдача impl-v2 (не текущая приёмка)

OBJECT: `4049723533017e014730c82ee2ac57c15c884e8c`. Основание: `origin/wip/234/adversary:verdicts/adversary/contracts-234-impl-v1.md`, FAIL К-10/К-09 и остаток К-08. Контракт и production не меняются; реализацию исправляет implementer.

## Существующее и граница

Сохраняются настоящие двери, reference-накладка build.py на базу `369ab0e1e84f14a6b510d7aadbde468b66900756`, полный audit-station.md и его source-карта, замок/Mir 140, state/World 161 и маркерный мир 997. Новая проверка вызывает настоящий CLI orch-tablo; Git и gh возвращают пустой ответ, сеть и история исключены. Glob разрешён только внутри частного мира. Ожидания заданы в памяти до субъекта; его JSON после исполнения как оракул не читается. Ошибка исполнения табло — rc 2, не поимка стаба.

## Дельта клеток и связей

Исходный контроль в одноразовом клоне OBJECT: W --repo <клон> → rc 0, `KLETKI 37 KRASNYH 0`.

`inventory.py --catalog-only` генерирует source.json/stabs.tsv, не переиздавая исторические audit/frozen/intersections: `CELLS 39 STABS 19 LINKS 24`. Дельта: +2 клетки, +3 стаба, +3 связи.

- `back-sessions-absent`: существующий stationSessions/Lead.jsonl без номера предмета; отсутствующие projects.mob.sessions и projects.back.sessions. Затем актуальный back-журнал, устаревший back-журнал, другой repo **и** glob с актуальным журналом, удаление последнего журнала. Каждая фаза исполняется независимо и печатает собственный результат. Нет журнала/журнал устарел — отсутствует утверждение о ведущей сессии, поток честно неактивен, итог включает его; актуальный журнал — ведущая сессия с профильным именем, итог уменьшается. Неподвижный текст СТОИТ целиком не сравнивается.
- `cap-zero`: все три группы имеют правильные уникальные repo и целые cap; только mob.cap=0. Требуется rc 1, первая строка stderr `ОТКАЗ: GROUP_CONFIG_INVALID`, пустой stdout. Это не отсутствие групп и не прежняя groups-bad.
- `phantom-back-session` → `back-sessions-absent`: только back всегда объявляется ведущим, остальные потоки не меняются. Различают absent/stale/removed.
- `fixed-back-label` → `back-sessions-absent`: имя проекта возвращается к Complior-back. Различают present/renamed.
- `zero-cap` → `cap-zero`: удаляется ровно `and .cap>=1 ` из настоящего jq-предиката. Различает полный конфиг с нулевым cap.

Старые dashboard-back-* продолжают судить классификацию harness/mob. Удалено требование дословно повторять ложное постоянное утверждение о backend и основанный на нём итог: этот эффект теперь принадлежит адресной клетке, а не разрешён как UI-факт. Старые различающие входы и связи сохранены. Reference исправлен только в одноразовых установках: актуальность и имя ведущего берутся из профиля каждого проекта.

`corrections.py --sessions-equivalent` предъявляет честные эквиваленты: другой текст неактивности; basename профильного repo вместо полного owner/repo; `.cap>0` вместо `.cap>=1` для целого cap. Обход production этими контролями не выполняется.

## Измерение

`python3 -B fixtures/workshop_project/vynos_znachenij_234/verify.py --scoped-v2` сохраняет полный argv/cwd/stdout/stderr/rc/секунды и проверяемые наблюдения в results.json. Он создаёт одноразовый клон внутри tmp этой копии, накладывает текущую ревизию только собственной fixture-семьи и запускает батарею вместе с субъектом в этом клоне. TMPDIR, ORCH_RESTART_MARKER и ORCH_MARK указывают в его scratch; GIT_* не наследуются. Регрессы исполняются последовательно. Только cap-мутант временно меняет production клона; finally восстанавливает исходные байты, затем повторяется честный контроль. Исходная копия production не меняется.

Числа и rc окончательного прогона — results.json; исторические результаты прежнего critic-круга не выдаются за новую приёмку. Двери precision/census/consumers/sdacha/pre_critic в эту scoped-пачку не добавлены; 103 недоступна, 085/090/093 не запускались.

При подготовке стаба обнаружена ошибка самой проверки: принудительный boolean ведущего без журналов приводил к `max([])` при печати возраста. Строгий контроль CLI вернул rc 2, а не засчитал это как поимку. Стаб заменён на самостоятельную постоянную строку back с **правильным профильным именем** и исключением back из счётного цикла: на present/renamed он честен, absent/stale/removed различают дефект без исключений. `verify.py --repair-stabs` сохраняет прежний отказ в results.json и дописывает отдельные окончательные Stabs-repaired/Catalog-repaired/Format-repaired; production-регрессы не повторяются, поскольку изменены только стаб/каталог/измеритель.


## Двери и итоговые rc

Все команды W ниже исполнены в одноразовом клоне, не на живой станции. W = `bash fixtures/workshop_project/vynos_znachenij_234/red_vynos_znachenij_234.sh`. Полные выводы и прежний rc 2 дефектного стаба сохранены в results.json; окончательные строки имеют суффикс `-repaired`.

| Дверь | Наблюдаемый rc | Наблюдение |
|---|---:|---|
| W --repo . | 1 | KLETKI 39 KRASNYH 1; красна ровно back-sessions-absent, остальные 38 зелены |
| W --model | 0 | KLETKI 39 KRASNYH 0 |
| W --stabs (Stabs-repaired) | 0 | STABY 19 SVJAZI 24 ZHIVYH 0; полный честный контроль 39/39 |
| W --catalog (Catalog-repaired) | 0 | каталог совпадает с окончательным кодом |
| W --sintaksis (Format-repaired) | 0 | FORMAT 0 CATALOG 0 CELLS 39 STABS 19 LINKS 24 |
| W --repo . --cell cap-zero, честный | 0 | KLETKI 1 KRASNYH 0 |
| Та же команда после удаления `and .cap>=1 ` в клоне | 1 | RED cap-zero; KLETKI 1 KRASNYH 1 |
| Та же команда после восстановления байтов | 0 | OK cap-zero; KLETKI 1 KRASNYH 0 |
| python3 -B fixtures/workshop_project/vynos_znachenij_234/corrections.py --sessions-equivalent | 0 | EQUIVALENT_CONTROLS 3 KRASNYH 0 |
| bash fixtures/_krasnye_104.sh | 0 | ИТОГ 104: rc=0 |
| bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh | 0 | KLETKI 245 KRASNYH 0 |
| bash fixtures/workshop_project/proektnaja_raskladka_161/red_proektnaja_raskladka_161.sh --repo . | 0 | отказов нет |
| bash fixtures/ops_server/orch_loop_997/probe.sh --cases | 0 | observed=34 mismatches=0 |
| bash fixtures/_krasnye_080.sh | 0 | стабы 9/9, дифф 9/9, честные 31/31 |
| bash fixtures/_krasnye_074.sh | 0 | красных клеток=0 стабы=8/8 |
| git diff --exit-code OBJECT -- scripts/ ops/ | 0 | пустой diff production исходной копии |

| Блок | Способ | Доказательство |
|---|---|---|
| К-10/К-09 | клетка | OBJECT красен только back-sessions-absent; reference зелён на всех фазах; phantom-back-session красен на absent/stale/removed и зелён на present/renamed; fixed-back-label — противоположные различающие фазы |
| К-08 | клетка | cap-zero: честный 0 → мутант 1 → восстановленный 0; отдельная связь zero-cap |
| К-14 | канон/инструмент | три честных эквивалента зелены, точный текст неактивности и полный owner/repo не обязательны |

## Карта классов

- К-01 · чисто · вход: verify.py --scoped-v2, адресные команды и проверяемые rc/наблюдения в results.json · - · -
- К-02 · чисто · вход: неизменный полный audit-station.md и source-карта; --catalog · - · -
- К-03 · чисто · вход: production не меняется, scoped-регрессы 104/140/161/997/080/074 в одноразовом клоне · - · -
- К-04 · чисто · вход: только fixtures/workshop_project/vynos_znachenij_234/ · - · -
- К-05 · чисто · вход: --repo/--model/--stabs/--catalog/--sintaksis, мутант и честные эквиваленты · - · -
- К-06 · чисто · вход: ошибки подготовки/timeout/исключения не поимка; новый CLI-контроль rc 2 при ошибке исполнения · - · -
- К-07 · чисто · вход: настоящий orch-tablo и замок, изолированный reference, прежние реальные CLI-миры · - · -
- К-08 · чисто · вход: cap-zero отдельно от groups-bad; zero-cap и обе проверки до/после восстановления · - · -
- К-09 · чисто · вход: back-sessions-absent, профильные журналы/переименование/устаревание/удаление · - · -
- К-10 · чисто · вход: наблюдаемые строки потока и итог, отсутствие выдуманной активности · - · -
- К-11 · чисто · вход: ожидания в памяти, частные файлы и пустые git/gh · - · -
- К-12 · чисто · вход: --sintaksis: JSON Schema, compile, bash -n, shellcheck, node --check · - · -
- К-13 · н/п · секреты не читаются, новый протокол вывода секретов не вводится · - · -
- К-14 · чисто · вход: corrections.py --sessions-equivalent, три честные эквивалентные записи · - · -
- К-15 · чисто · вход: inventory.py --catalog-only и --sintaksis: 39/19/24; дельта +2/+3/+3 · - · -
- К-16 · чисто · вход: рисковый предмет; production и чужие зоны не изменены · - · -
- К-17 · н/п · станция не объявляет модель 188/sourceCanon · - · -

## Наблюдение процесса

Общий А-журнал в wip не меняется. Кандидат для main: старый оракул dashboard-back-* требовал постоянный backend-текст и тем самым закреплял дефект production; цена — остаток, выявленный Adversary234; класс — конструкция проверки. Закрыто отдельным поведенческим наблюдением наличия/актуальности профильного журнала и освобождением старых классификационных клеток от ложного UI-факта. Новых обязательств или ослаблений контракта нет.
