FAIL
OBJECT=7048b4732ebf2e057377e3a3f9c1a09d43404013
СУД: repo=dev-harness; предмет=236; фаза=реализация; роль=adversary; вызов=1 (полный); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv236

## Область

Предмет — контракт frozen/contracts/236/1 (Б1–Б6, В1–В2, Г, «Ловец»); кандидат — OBJECT 7048b4732 (PR #1552, tip wip/int-236/orchestrator-d), плоский носитель поверх main 14c6d1d82. Приоритет по заданию: свежий фикс кеша MAIN (7048b4732, класс Н-126) и точность допуска. Клон: git clone ssh://git@github.com/a3ka/dev-harness.git → одноразовая копия `…/wt/t5dcdd86e3/m/tmp/adv236-clone`, checkout --detach 7048b4732; все правки только в ней; production/батарей/контрактов не касался; push не делался; scratch-скрипты и миры удалены после замеров. Атака — исполнением против живых CLI кандидата.

## Сырой вывод по пунктам (команда → rc → наблюдение)

1. Фикс, батч-разрешимость (scripts/lib_zones.sh:696–732, 738–761). Одноразовые скрипты против `. scripts/lib_zones.sh`:
   - вход commit/missing/tag-объект/tree/blob, дубликаты: rc 0, DELIVERY_COMMIT_OK: commit=1 missing=0 tag=0 tree=0;
   - пустой файл: rc 0 (no-op); 100000 дубликатов одного SHA: rc 0, один батч `git cat-file --batch-check`;
   - uppercase/сокращённый/окружённый пробелами в файле: rc 0, в кеш не попадают (resolved_entries=1 — только валидная строка); NUL-разделённые строки: rc 0, та же семантика;
   - delivery_import со сокращённым/uppercase C: «DELIVERY_BASIS_INVALID: коммит не полный Git SHA: …», rc 2. Семантика прежнего `rev-parse --verify "${c}^{commit}"` сохранена.
2. Кеш MAIN в текущем шелле — ДЕФЕКТ (К-01/К-02, см. блоки). Сырые строки воспроизведений:
   - main-кеш: `origin A: 7048b4732… / origin B: 14c6d1d82… / cached A: 7048b4732… / cached B: 7048b4732… / fresh B: 14c6d1d82…`;
   - импорт: `A pair rc=0 / B pair cached rc=0 / B pair fresh rc=1`;
   - отказная семантика: `A inaccessible rc=2 / B cached after failure rc=2 / B fresh rc=0`.
   - Порядок «prepare → pair» и pair без prepare: работают (pair сам добывает основание; prepare батчит разрешимость).
3. Б1–Б6: `bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --repo <клон>` → rc 0, КЛЕТКИ 50 КРАСНЫХ 0; rc-грамматика DELIVERY_BASIS_INVALID наблюдается в basis/missing-main, basis/missing-freeze (rc 2, не пустое окно). Позитив owner-импорта на НАСТОЯЩЕЙ истории станции: `delivery_import <клон> eec120d6b24b4cdba1504afce5485d6f30dcc3dd contracts/161-revizija-mekhanizmov-proektnaja-raskladka.md f022cb47c360d73f439f6caf696c2b0112c8ffe8` → rc 0; с MAIN ДО merge (8b8fadeaf33cfd04346e98df082008c7e78c6705) → rc 1 — место в MAIN проверяется. frozen-блоб/p2/M равенство и merge-tree дерево поставки f022cb47c выдержаны (сам кандидат — прямой потомок M, blobs идентичны).
4. В1/В2: split/split-tag/stale-tracking → сырой rc 1 ДО обмена, origin/HEAD/refs неизменны; merge-live rc 0; merge-ours/reversed/stale rc 1 — допуск 167 не ослаблен. Диагностика identity несёт ref, полный SHA коммита (не tag-object), author, committer — мутации identity-* (no-ref, short-sha, no-author, no-committer) красят все три клетки push/*.
5. Мутации/плацебо: --model → rc 0 (50/0); --stabs → rc 0, МУТАЦИИ 20 ЖИВЫХ 0; --catalog → rc 0, КЛЕТКИ 50 МУТАЦИИ 20 СВЯЗИ 44; --sintaksis (VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck, VALIDATE_STD_PYTHON=/usr/bin/python3) → rc 0. krasnye_062.sh → честных 8/8, стабов 6/6, диффпроб 6/6, rc 0. red_predel_git_vyzovov.sh → «toy LOW … git-вызовов=154 … toy HIGH … git-вызовов=154 … дифференциал 0 - граница S = 15 … ПРЕДЕЛ ДЕРЖИТСЯ», rc 0. 226: `…arch_door_profile_key_226/red_arch_door_profile_key_226.sh --repo <клон>` → KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0, rc 0. --regression (224) → KLETKI 100 KRASNYH 0, rc 0. check_sdacha: `env VALIDATE_STD_SHELLCHECK=… SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=3000 bash scripts/check_sdacha.sh <клон> contracts/236-okna-istorii.md --run` → «СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=4)», rc 0. verify_antiplacebo.sh --scope check_zones/check_charter/check_consumers → rc 0 (барьеров 1·фикстур 42 / 13 / 1, все предъявлены красным повторным прогоном).
   - Свои обманные мутанты (классы роли) против батареи --repo — ВСЕ пойманы (rc 1 батареи, отрицательные клетки красные):
     - «отказ, который выглядит успехом»: delivery_import(){return 127;} → сырые rc 127 в 5 клетках + 4 зависимые красные;
     - «зашитая константа»: delivery_import(){return 0;} → 9 красных (все отрицательные owner-клетки);
     - «пустой вход»: delivery_window(){return 0;} (пустое окно всегда) → 18 красных;
     - «правильный ответ не на тот вопрос»: delivery_import с путём AGENTS.md вместо PATH → 5 красных;
     - «нейтрализация»: delivery_import(){return 1;} → позитив-клетки красные (5);
     - «инструмент мимо PATH»: вызов несуществующего инструмента → rc 127 в 5 клетках + push/merge-charter красный.
     Положительный контроль: сам кандидат — 50/0.
6. И-9 land_agent: `delivery_identity_exempt_sha` — ровно 11 SHA задания (8 исторических 105-х + 217/226/231-ядро) входят; соседний не входящий SHA (последний hex изменён) → rc 1. Список один, второй не размножен.

## Блоки

- **К-01: утечка кеша MAIN между корнями в одном процессе (блокирует).**
  - Команда: в ОДНОМ shell-процессе `. scripts/lib_zones.sh`, затем `delivery_import_pair <корень-A> <c> <path>` (успех) и `delivery_import_pair <корень-B> <c> <path>`.
  - Вход: корень A — origin/main = f022cb47c (owner-поставка в first-parent main); корень B — origin/main = 8b8fadeaf (поставка отсутствует); c=eec120d6b24b4cdba1504afce5485d6f30dcc3dd; path=contracts/161-revizija-mekhanizmov-proektnaja-raskladka.md. Всё — настоящие SHA1 Git-DAG живой истории станции, воспроизведённые в одноразовом клоне.
  - Наблюдаемое: второй вызов → rc 0 («B pair cached rc=0»); после сброса DELIVERY_MAIN → rc 1 («B pair fresh rc=1»).
  - Обещанное: Б5 — «delivery_import … → 1 без основания»; Б1 — «удостоверенный ЖИВЫМ origin/main коммит MAIN … локальный tracking-ref, КЕШ и время коммита не полномочны». Кеш, населённый ДРУГИМ корнем, не может быть полномочием для B. Задание прямо называет этот вход: «утечка кеша между разными ROOT/MAIN/окнами в одном процессе (два вызова с разными корнями/разным удостоверенным MAIN)».
  - Достижимость: library-шов предназначен для загрузки в общий shell (так его читают check_zones/check_charter); любой потребитель, судящий два корня (два чекаута, main+worktree, рабочая копия+bare-origin батареи) в одном процессе, получает чужое основание. Класс риска предмета — «ошибочное исключение скрывает несанкционированную правку»: ошибочное исключение воспроизведено.
- **К-02: кеш отказа DELIVERY_MAIN_RC не привязан к корню (блокирует, меньший вес).**
  - Команда: `delivery_main_cached <корень-B>` (успех, DELIVERY_MAIN populated) → затем `delivery_import_pair <корень-A> …`, где origin корня A недоступен.
  - Вход: корень A с битым remote; корень B с живым origin.
  - Наблюдаемое: rc 1; при этом `DELIVERY_MAIN` хранит SHA корня B, а `delivery_main_sha A` даже не вызывается.
  - Обещанное: Б5 — «2 при неизвестном основании»: для A основание неизвестно (remote недоступен), а не «нет основания». rc-различие 1/2 на этом входе потеряно. Направление безопасное (не освобождает), но грамматика rc нарушена на достижимом входе; та же первопричина, что К-01 — ключ кеша без ROOT.

## Остатки с ловцом (ОСТАТОК: К-NN — укусил|не укусил)

- Компрометация origin/Git/PATH/CI, общий uid, подделка обоих имён (НЕ ЗАЩИЩАЕТ; ловцы — изоляция, правило 11, независимые судьи): ОСТАТОК: не укусил — по построению вне судимой поверхности.
- Семантически ошибочное действующее owner-решение (ловцы — владелец и независимый суд поставки): ОСТАТОК: не укусил — честная поставка f022cb47c распознана rc 0, подмена пути ловится (мутация wrong-path красная).
- Восстановление потерянного OBJECT без суда; ловцы 201/224/231, 071/087, 140/208: ОСТАТОК: не укусил — 224 --regression 100/0, 226 954/0, И-9 11 SHA.

## Советы

- Ключ кеша сделать составным по корню (по образцу DELIVERY_SUPPLIES_KEY=`$root|$main|$mode`): `DELIVERY_MAIN_KEY="$root"` при записи и сверке в delivery_main_cached — однострочная правка закрывает К-01 и К-02 одновременно, не меняя число git-вызовов (дифференциал остаётся 0).
- delivery_commits_resolve молча игнорирует строки не по грамматике (uppercase/сокращённые) — безвредно (delivery_import отвергает их по полному SHA), но диагностическая строка в stderr упростила бы разбор окна.
- delivery_main_cached не различает «remote недоступен» и «main не опубликован» — оба дают один rc без причины; назвать причину в stderr, как это делает delivery_error.

## Заключение

Все объявленные батареи, допуски и регрессы зелёны (50/0; 20 мутаций ЖИВЫХ 0; 154=154 при S=15; 954/0; 100/0; 8/8-6/6-6/6; sdacha 11 дверей 17/17), собственные обманные мутанты всех классов ловятся, Н-126 закрыт. Но свежий фикс внёс однопроцессный кеш MAIN без привязки к корню: на достижимом без компрометации входе (два корня в одном процессе) delivery_import_pair возвращает rc 0 по чужому основанию — прямое нарушение Б1/Б5 («кеш не полномочен», «1 без основания»). Предмет рисковый именно этим классом («ошибочное исключение скрывает несанкционированную правку»). FAIL.
