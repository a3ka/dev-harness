FAIL
OBJECT=062319fd1a7f211458cfdebad7e3c5678773152d
СУД: repo=dev-harness; предмет=180; фаза=реализация (frozen/contracts/180/1); роль=reviewer; вызов=1 (полный, замещающий); сессия=Reviewer180f; модель-план=назначение реестра роли reviewer (config/agent_models.json); SHA=062319fd1a7f211458cfdebad7e3c5678773152d
Находки: .review/2026-12-05-1802.md (status: ready)

# 180 VERDICT-SESSII-PROFIL — суд реализации, вызов 1 (полный, замещающий)

Замещает accept Reviewer180 (aebf06eca, тот же OBJECT; модель по автоподмене тира
audit). Его вердикт прочитан, но доказательством не служит: ключевые команды
перепрогнаны в собственной копии.

Итог: на батарее семьи реализация зелёная, все 35 применимых стабов пойманы на
самой production-двери. Но инвариант И1/И3 нарушен на входе из грамматики
резолвера: хвостовой `/` в `workflowPaths.verdicts` превращает доказанный вердикт
в `obryv_bez_verdikta` — ровно боль контракта (Б-1). Закрытие — одна строка
в зоне implementer.

## Область

- `git show --format='author=%an <%ae>%ncommitter=%cn <%ce>' --stat 062319fd1` (rc 0):
  `author=implementer <implementer@dev-harness.local>`,
  `committer=implementer <implementer@dev-harness.local>`, один путь
  `scripts/zamok_predmeta.sh | 35 +++++++++++++++++++++++++++++++----` (+31/−4).
- ЗОНА implementer во frozen-блобе
  (`git show frozen/contracts/180/1^{commit}:contracts/180-verdict-sessii-profil.md`):
  `scripts/zamok_predmeta.sh`. Пути дельты ⊆ ЗОНА.
- `git diff --stat frozen/contracts/180/1 062319fd1 -- contracts/180-verdict-sessii-profil.md fixtures/workshop_project/verdict_sessii_profil_180/`
  → пусто, rc 0. Контракт и семья не тронуты, подгонки проверки под код нет.
- `git log frozen/contracts/180/1^{commit}..062319fd1`: 3 коммита. Из них
  implementer — только 062319fd1. Остальные два — orchestrator: b88c78cd0 (реестр,
  `registry/contracts.tsv`) и bce67961f (land-merge без собственных путей).
- Норм, ролей и документов дифф не трогает. Атомарность: один предмет — один коммит
  со ссылкой «180:» в теме.
- Полный check_zones не гонялся (ПРИЁМКА-СУДЬИ v2). Область проверена дифф-командами выше.

## Сырые команды (корень = моя копия; VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck)

W = `bash fixtures/workshop_project/verdict_sessii_profil_180/red_verdict_sessii_profil_180.sh`

| Команда | rc | с | хвост |
|---|---|---|---|
| `bash scripts/pre_judge.sh setup --repo $PWD --object 062319fd1… --subject 180 --role reviewer` | 0 | — | `JUDGE_BRANCH=wip/180/reviewer` |
| `W --repo .` (OBJECT) | 0 | 70 | 53× ZELENO, `CELLS=53 KRASNYE=0` |
| `W --repo tmp/j/pre` (одноразовый клон @ b88c78cd0 = OBJECT~1) | 1 | 45 | `CELLS=53 KRASNYE=19` |
| `W --repo . --case project-accept` | 0 | 3 | `ZELENO project-accept` |
| `W --repo tmp/j/pre --case project-accept` | 1 | — | `KRASNO project-accept RELEASE … prichina=obryv_bez_verdikta … expected=verdikt_zakommiten` |
| `W --model` | 0 | 75 | `CELLS=53 KRASNYE=0` |
| `W --stabs` | 0 | 147 | `CELLS=53 KRASNYE=0`; `STABS=19 LINKS=37 ZHIVYH=0` (все LINK POJMAN) |
| `W --catalog` | 0 | — | `CATALOG CELLS=53 STABS=19 LINKS=37`; моя мера: `awk '{print $1}' \| sort \| uniq -c` → 53 CELL / 37 LINK / 1 CATALOG, дублей строк 0 |
| `W --sintaksis` | 0 | — | — |
| `bash scripts/check_spec_ready.sh . contracts/180-verdict-sessii-profil.md` | 0 | 5 | `OK` |
| `bash scripts/check_provodka.sh --grammar . contracts/180-verdict-sessii-profil.md` | 0 | 0 | — |
| `bash scripts/check_provodka.sh . contracts/180-verdict-sessii-profil.md` (полная, done-фаза) | 0 | 0 | — |
| `bash scripts/check_consumers.sh . contracts/180-verdict-sessii-profil.md` | 0 | 28 | — |
| `cat scripts/consumers.d/*.tsv \| wc -l` (замер контракта = 6) | 0 | — | `6` |
| `bash scripts/gen_ci_steps.sh --check` | 0 | — | — |
| `bash scripts/scope_select.sh . --scope zamok_predmeta` | 1 | — | `неизвестный ключ zamok_predmeta` — scoped-ключа у двери нет, scoped-регресс заменён соседними батареями ниже |
| `bash fixtures/workshop_project/zamok_impl_names_233/red_zamok_impl_names_233.sh --repo .` | 0 | 13 | `CELLS=80 KRASNYE=0` |
| `bash fixtures/workshop_project/obryv_167/red_obryv_167.sh --repo .` | 0 | 4 | `MERGE other_ref ok` |
| `bash fixtures/workshop_project/zamok_object_predok_208/red_zamok_object_predok_208.sh --repo .` | 0 | 13 | `SUBJEKT 208: KLETKI 35 KRASNYH 0` |
| `bash fixtures/workshop_project/judges_policy_229/red_judges_policy_229.sh --repo .` | 0 | 413 | `KLETKI 139 KRASNYH 0` |
| `python3 tmp/j/mut_prod.py` (моя мера, ниже) | 0 | 88 | `PROD_MUT caught=35 live=0 skipped=1` |
| `RV180_VERDICTS=<написание> python3 fixtures/workshop_project/_rv180f_probe/rv_probe.py --repo . …` (Б-1, ниже; scratch удалён, исходник — в .review/2026-12-05-1802.md) | 1 | 57 | `CELLS=53 KRASNYE=12` |

Красное-до на OBJECT~1 — 19 клеток. Набор совпадает с заявленным в СДАЧЕ:
project-accept/-impl-fail/-vyzov/-critic-sol/-reviewer/-adversary/-environment/
-round-spent/-root-decoy, profile-broken/-directory/-dangling/-layer-missing/
-unreadable, project-custom-path/-defaults-path/-alternate-subject/
-environment-round/-remote-only. Все station-* и неподлинности зелёные и до, и после.

## Проверки не подогнаны под код (своя мера)

`--stabs` мутирует честный контроль (reference.py), а не production. Поэтому я
применил те же `reference.mutations()` к САМОЙ двери OBJECT. Скрипт
`tmp/j/mut_prod.py`: копия `scripts/`+`config/` на каждый стаб, затем
`W --repo <копия> --case <сосед>` и каждая LINK отдельно.
- 18 из 19 стабов применимы к production. Сосед каждого зелёный (rc 0).
  Все 35 LINK — `POJMAN`, живых 0.
- `root-only` к production не применим: `ANCHOR_COUNT` — production пишет
  `printf '%s\n' "$paths" | jq …`, контроль — `jq … <<< "$paths"`. Его семантику
  («только корневой verdicts») покрывает красное-до на OBJECT~1: 19 красных клеток.
- Клетки различают честную и обманную дверь. Ожидания и исходные байты строятся
  в памяти родителя до CLI. Семья побайтово равна frozen.

## Б-1 — блок (production, И1/И3): хвостовой `/` в workflowPaths.verdicts → ложный обрыв

- Вход: профиль мира семьи, отличие только в `"verdicts": ".harness/verdicts/"`.
  Резолвер его принимает: `_dotdot_segment` и `readlink -f` в
  next_id.sh:445-457 проходят, и в :483 выдаётся `"$REPO_ABS/$VERDICTS"` без
  нормализации. Отказа резолвера нет: иначе дверь вернула бы rc 2, а зонд —
  UNEXPECTED_ENV.
- Механизм: scripts/zamok_predmeta.sh:1910-1911 оставляет `vbase=".harness/verdicts/"`.
  Шаблон имени становится `.harness/verdicts//critic/contracts-180-v*.md`, а путь
  из `git diff-tree` нормализован. Совпадения нет никогда, и verdict_sessii даёт 1.
- Сырой вывод (OBJECT):
  ```
  KRASNO project-accept RELEASE rc=0 out=b'OSVOBOZHDEN dev-harness/180 holder=Judge.project-accept prichina=obryv_bez_verdikta\n' err=b'' expected=verdikt_zakommiten
  KRASNO project-environment RELEASE rc=0 out=b'OSVOBOZHDEN dev-harness/180 holder=Judge.project-environment prichina=obryv_bez_verdikta\n' err=b'' expected=blok_sredy
  KRASNO project-round-spent RELEASE rc=0 out=b'OSVOBOZHDEN dev-harness/180 holder=Judge.project-round-spent prichina=obryv_bez_verdikta\n' err=b'' expected=verdikt_zakommiten
  CELLS=53 KRASNYE=12
  ```
  Красны все 12 положительных проектных клеток с этим каталогом: accept,
  impl-fail, vyzov, critic-sol, reviewer, adversary, environment, round-spent,
  defaults-path, alternate-subject, environment-round, remote-only.
  Контрольное написание `.harness/verdicts` в том же зонде → `ZELENO`, rc 0.
- Последствие: оплаченный содержательный суд не расходует D11, повтор
  разрешается, доказанный БЛОК-СРЕДЫ не распознаётся. Это ЗАЩИЩАЕТ п.1 контракта.
- Порог: состояние достижимо — значение лежит в грамматике существующего
  резолвера, а контракт берёт её как домен входа («Конформность»). И2 требует
  покомпонентной точности, а `.harness/verdicts/` даёт те же компоненты, что
  `.harness/verdicts`.
- Прецедент дерева: соседние читатели того же вывода снимают хвостовой `/`.
  Это freeze_contract.sh:144, done_contract.sh:475 и check_verdict_karta.sh:90 —
  закрытие Б-1 193 того же класса, `.review/2026-11-18-118.md`.
- Более простая форма, проходящая те же строки приёмки: одна строка
  `vbase="${vbase%/}"` после :1911. Замер на копии двери `tmp/j/fix`:
  `.harness/verdicts/` → 53/53 зелёные (rc 0, 75 с); штатный `W --repo tmp/j/fix`
  → rc 0, `CELLS=53 KRASNYE=0` (83 с).
- Свойство закрытия: для любого написания `workflowPaths.verdicts`, которое
  принимает резолвер, исход `--osvobodit` совпадает с исходом канонического
  написания. Как минимум хвостовой `/` (тот же приём `%/`, что у соседних читателей).
- Остаток теста (Р-1, architect): батарея и её честный контроль не несут этого
  написания. Мой зонд `--model --case project-accept` с `.harness/verdicts/` даёт
  KRASNO, rc 1, то есть RESOLVE контроля несёт ту же ошибку. Нужна клетка в новой
  версии семьи.

Совет С-1 (тот же класс): `./.harness/verdicts` и `.harness//verdicts` резолвер
тоже принимает, и они тоже дают `prichina=obryv_bez_verdikta` на project-accept
(rc 1 зонда у обоих). Соседние читатели дерева этих форм не нормализуют. Поэтому
это совет, а не блок.

## Прочее по пунктам задания

- ПРОВОДКА (038): `guard=scripts/zamok_predmeta.sh` существует и является дверью
  именно этого предмета (поведенческий шов --osvobodit/--sudit). Role-канал:
  строка «БЛОК-СРЕДЫ и обрыв без закоммиченного вердикта освобождай штатным
  --osvobodit; …» дословно стоит в roles/orchestrator.md:410. ПРОВОДКА-ЭНФОРСМЕНТ
  обоснован честно: ремонт исполнения нормы 167/229 на профильном пути, новой
  поведенческой нормы нет. `check_provodka.sh` (грамматика и полная) → rc 0.
- ПОТРЕБИТЕЛЬ roles/orchestrator.md `W --model --case project-round-spent` —
  клетка присутствует в каталоге. Census `consumers.d` = 6, совпадает.
- CI: семья 180, как и соседние 167/208/229/233, в package.json/ci.yml не
  проведена (grep пусто). Контракт относит приёмку к orchestrator — ПРОВОДКА-ЭНФОРСМЕНТ.
- `.review/` по 180 со status ready: в OBJECT их нет. На ветке
  origin/wip/180/reviewer лежит `.review/2026-12-03-1801.md` (замещаемый вызов):
  Р-1 — ось HARNESS_PROJECT_LAYER_ROOT; С-1 — строка «Красное-до» СДАЧИ после
  реализации; С-2 и С-3 — наблюдения по покрытию. Не закрыты. Перенесены и
  названы в `.review/2026-12-05-1802.md` (С-2, С-3); сам я их не перепроверял.
- Второй вызывающий verdict_sessii, `subekt_suzhen_sudej` (:1230), дифф не
  трогает. rc 2 там трактуется как «не БЛОК-СРЕДЫ» (только `= 3` → continue).
  Отдельный путь --sudit при битом профиле я не судил: он вне И4, который говорит
  о --osvobodit.

Паразитная сложность (050): новых артефактов нет — правка внутри существующей
функции плюс одна ветвь в существующем osvobodit. (1) Свойство — И1/И4.
(2) Состояние — три локальные переменные; rc 2 явно выходит в stderr
NOT_IMPLEMENTED. (3) Число файлов при следующей правке свойства — 1, дифф его не
увеличил. (4) Интерфейс (флаги, env, rc) не растёт. (5) Потребитель — строки
приёмки и orchestrator --osvobodit; резолвер переиспользован (profile_paths),
второго нет. ESSENTIAL.

ОСТАТОК (192): К-16 «злонамеренный Git/PATH/общий uid» — не укусил: дифф не
расширяет доверенный периметр, Git-аутентичность прежняя (стабы no-author/
no-session/no-role/no-object пойманы на production). Строка НЕ ЗАЩИЩАЕТ «иные
дефекты истории merge/языка имён/OBJECT» — не укусила: object_kandidata/
verdikt_put дифф не трогает, а 233/167/208/229 → rc 0. Строка «отсутствие
фактической проектной истории» — вне суда, ловец orchestrator на rollout.

СВЕРКА-СТАНДАРТОВ: AGENTS.md станции не объявляет docs/ARCHITECTURE.md /
docs/CODING-STANDARDS.md — строка неприменима. Образец дерева (нормализация `%/`
вывода резолвера у соседних читателей) сверён: расхождение
scripts/zamok_predmeta.sh:1911 — это Б-1.

СВЕРКА-АРХИТЕКТУРЫ: н/п — контракт объявляет «АРХИТЕКТУРА: н/п», продуктовая
модель 188 не задействована. Размещение (одна функция двери) и зависимость
(существующий profile_paths → next_id.sh) не расширены, новых писателей нет,
bindings.json не тронут. Находку 188 не заводил: расхождения модели нет.

## Не проверено

- `bash scripts/check_sdacha.sh … --run` и `bash scripts/pre_critic.sh --repo . …`
  на OBJECT не гонял (475/688 с по СДАЧЕ). Известное фазовое расхождение строки
  «Красное-до» записано в .review (С-2).
- `check_precision_gate.sh` и полный `check_zones.sh` не гонял — по ПРИЁМКЕ-СУДЬИ v2.
- Ось HARNESS_PROJECT_LAYER_ROOT (внешний слой) — не перепроверял.
- Живая история проекта (103 коммита письма) — вне копии.

## Вердикт

FAIL. Блок один: Б-1 (implementer, scripts/zamok_predmeta.sh:1911). Остаток Р-1
(architect, клетка написания каталога в новой версии семьи). Советы С-1..С-3 —
в `.review/2026-12-05-1802.md`.
