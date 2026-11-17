accept
OBJECT=512e822676d78dd4af9705c141d7815c6a633f72
КЛАСС=код; КЛАСС РИСКА=рисковый (подтверждён вызовом 1: дверь спавна и привязка сдачи — периметр записи станции)
СУД: repo=a3ka/dev-harness; предмет=199; фаза=реализация (рисковый); роль=reviewer; вызов=2 (scoped-повтор, последний; предел 1 полный + 1 scoped); модель-план=config/agent_models.json reviewer (anthropic/claude-opus-5-5); сессия=Rev199Scoped; модель-факт=anthropic/claude-opus-5-5; SHA=512e822676d78dd4af9705c141d7815c6a633f72; предыдущие=Rev199Impl FAIL (`77391e874a`, Б-1), Adv199N4 accept на дереве `05757dde9f27e19e5f443a57e6ec4b7d43f84f95`; исключение=нет

# Вердикт reviewer — 199 «Sol в изоляции», реализация, вызов 2 (scoped-повтор по Б-1)

**accept: Б-1 снят, все пять пунктов повестки выполнены.** Повестка — только Б-1 вердикта `contracts-199-impl-v1.md` и то, что от него зависит; полного прохода нет. Б-1 был так сформулирован: один коммит `1236812f08` identity `orchestrator` нёс 4 коммита implementer и 1 коммит architect, `check_zones` на OBJECT `e2ee8d8b3d` давал rc 1. Его исполнение (пересборка цепочки из 10 коммитов поверх `4113367bb8` с исходными авторами) проверено по пяти пунктам повестки. Ниже по каждому пункту — сырой вывод и своя мера. Пункт 2 сверен второй независимой мерой: patch-id и метаданные каждого коммита против исходного.

| Пункт повестки | Итог | Мера |
|---|---|---|
| (1) дерево tip = `05757dde…` | да | `git rev-parse 512e822676^{tree}` |
| (2) линейность; author == committer; пути ⊂ зона автора | да: 0 merge, 10/10 an=cn, 29 путей, 0 вне зоны | `rev-list --merges`; свой цикл по ЗОНА-строкам тега `frozen/contracts/199/1`, его красный контроль на старом OBJECT — 8 нарушений; patch-id 10/10 равны исходным |
| (3) `check_zones.sh .` на tip | rc 0, FAIL 0; «коммитов в диапазонах: 64019 · проверено по зонам: 20650» | полный скан истории в одноразовом клоне на detached `512e822676` |
| (4) батарея bare / `--stabs` | rc 0 «клеток 47, красных 0» / rc 0 22/22/0 | прогон на tip; своя мера — 47 строк `ok`, 22 строки `ПОЙМАН`, 22 файла стабов |
| (5) С-1..С-4 | остаются советами, не пересматривались | — |

Новых находок нет. Советы С-1..С-4 и наблюдения Н-1..Н-3 вызова 1 (`.review/2026-11-17-99.md` на `wip/199/reviewer-impl1` `77391e874a`) остаются в силе как советы. Одно наблюдение этого вызова, Н-4, касается ленда, а не кандидата — см. конец.

## Клон и объект

`gh repo clone a3ka/dev-harness` → `/tmp/dev-harness-verify/Rev199Scoped` (батарея на detached tip, затем вердикт на `wip/199/reviewer-impl2` от `origin/main` `174be3b44c`). Отдельный одноразовый клон `/tmp/dev-harness-verify/Rev199Scoped-zones` (detached `512e822676`) нужен только для скана `check_zones`. Оба клона — свои, со своим `.git`; worktree не создавался, push не выполнялся. Основной checkout `/home/harness/dev-harness` только читался: `git rev-parse` пяти сокращённых SHA и `git fetch` исходных `e43f0a0315…` и `810f963c51…` ИЗ него в клон. Все прогоны шли через `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL` (в окружении сессии `GIT_*` — только EDITOR/PAGER/SEQUENCE_EDITOR/TERMINAL_PROMPT).

```
$ git ls-remote origin 'refs/heads/wip/199/*' 'refs/heads/archive/199/*'
e2ee8d8b3d7d8b2f03d3602338acd2616196a20e	refs/heads/archive/199/object-e2ee8d8b3d
512e822676d78dd4af9705c141d7815c6a633f72	refs/heads/wip/199/architect
fe0b7b76793f8dd737ff6b1bf51e0044e169cd4e	refs/heads/wip/199/critic-v1
726f6d2f0e1d1da5a1c3963899189174b3061fd9	refs/heads/wip/199/critic-v2
512e822676d78dd4af9705c141d7815c6a633f72	refs/heads/wip/199/implementer
```

## (1) Дерево

```
$ git rev-parse '512e822676^{tree}'
05757dde9f27e19e5f443a57e6ec4b7d43f84f95
$ git rev-parse 'e2ee8d8b3d^{tree}'
05757dde9f27e19e5f443a57e6ec4b7d43f84f95
$ git diff --stat 'frozen/contracts/199/1^{commit}' 512e822676 -- contracts/199-sol-v-izolyacii.md
(пусто)
```
Дерево побайтово равно дереву OBJECT вызова 1 и дереву accept Adv199N4. Ремонт несемантический по всем трём свойствам — поведению, критерию и границе риска: суд содержимого вызова 1 и accept адверсария переносятся без изменений.

## (2) Линейность, авторы, зоны

```
$ git rev-list --merges 4113367bb8..512e822676
(пусто)
$ git rev-list --count 4113367bb8..512e822676
10
$ git merge-base --is-ancestor 4113367bb8 512e822676; echo anc=$?
anc=0
$ git log --format='%H %an <%ae> | %cn <%ce> | %P' 4113367bb8..512e822676
512e822676d78dd4af9705c141d7815c6a633f72 architect <architect@dev-harness.local> | architect <architect@dev-harness.local> | 7cf8b3ac4a0a216ef450651154e025e0c2c5feb4
7cf8b3ac4a0a216ef450651154e025e0c2c5feb4 architect <architect@dev-harness.local> | architect <architect@dev-harness.local> | b811c4f0cbfd8113f051ecd8e8c6b818f3e46df4
b811c4f0cbfd8113f051ecd8e8c6b818f3e46df4 implementer <implementer@dev-harness.local> | implementer <implementer@dev-harness.local> | 1f68cdc3670f0eb05b77abf349a77fc3d309ee66
1f68cdc3670f0eb05b77abf349a77fc3d309ee66 architect <architect@dev-harness.local> | architect <architect@dev-harness.local> | 342782f7a7bf972daf6d016cf1b5fcf1ccade216
342782f7a7bf972daf6d016cf1b5fcf1ccade216 architect <architect@dev-harness.local> | architect <architect@dev-harness.local> | cecf4328f20376aadae6ff914f528ede029be6b7
cecf4328f20376aadae6ff914f528ede029be6b7 architect <architect@dev-harness.local> | architect <architect@dev-harness.local> | 60e537f03b39fe0007c5974ec7fb63880db82c4d
60e537f03b39fe0007c5974ec7fb63880db82c4d implementer <implementer@dev-harness.local> | implementer <implementer@dev-harness.local> | de241c9c6ef77bbf106798891332e3092f50a7da
de241c9c6ef77bbf106798891332e3092f50a7da implementer <implementer@dev-harness.local> | implementer <implementer@dev-harness.local> | d24c331948e61b8f585da6a60335507594af4163
d24c331948e61b8f585da6a60335507594af4163 implementer <implementer@dev-harness.local> | implementer <implementer@dev-harness.local> | 5374ce338cd10166f88d7e6ace4f68d18ad14617
5374ce338cd10166f88d7e6ace4f68d18ad14617 implementer <implementer@dev-harness.local> | implementer <implementer@dev-harness.local> | 4113367bb885b92873fa1877f0d4101703828fd9
```
У каждого коммита ровно один родитель, цепочка идёт от `4113367bb8` без ветвлений.

ЗОНА-строки тега `frozen/contracts/199/1` (`git show 'frozen/contracts/199/1^{commit}:contracts/199-sol-v-izolyacii.md'`):
```
74:ЗОНА architect: contracts/199-sol-v-izolyacii.md fixtures/workshop_project/sol_v_izolyacii_199/
75:ЗОНА implementer: scripts/zamok_predmeta.sh scripts/privjazka_sdachi.sh .omp/extensions/spawn-guard.ts scripts/spawn_agent.sh roles/orchestrator.md ops/server/README.md .omp/agents/orchestrator.md
76:ЗОНА critic: verdicts/critic/
77:ЗОНА adversary: verdicts/adversary/
78:ЗОНА reviewer: verdicts/review/
79:ЗОНА orchestrator: registry/ci-steps.tsv registry/ci-zamery.tsv .github/workflows/ci.yml
```
Пути по коммитам (`git diff-tree --no-commit-id -r --name-status`):
```
== 5374ce33 an=implementer cn=implementer P=4113367b | 199: дверь — реальный флаг isolated рабочего (NE_IZOLIROVAN) и факт isolated в START
M	.omp/extensions/spawn-guard.ts
M	scripts/zamok_predmeta.sh
== d24c3319 an=implementer cn=implementer P=5374ce33 | 199: привязка сдачи — сверка с фактом START рабочего до приёма
A	scripts/privjazka_sdachi.sh
== de241c9c an=implementer cn=implementer P=d24c3319 | 199: канонические блоки синхробазы и приёма — в роли оркестратора
M	.omp/agents/orchestrator.md
M	roles/orchestrator.md
== 60e537f0 an=implementer cn=implementer P=de241c9c | 199: шапка spawn_agent и жизненный цикл изолированных копий
M	ops/server/README.md
M	scripts/spawn_agent.sh
== cecf4328 an=architect cn=architect P=60e537f0 | 199: клетка d15 — журнал сдачи holder-а судей (мир под слой замка 140)
M	fixtures/workshop_project/sol_v_izolyacii_199/red_sol_v_izolyacii_199.sh
== 342782f7 an=architect cn=architect P=cecf4328 | 199: замыкание по вердикту Adv199Impl — клетки d18/h4/p14, стабы s19-s22, строгие модели-эталоны
M	fixtures/workshop_project/sol_v_izolyacii_199/model/privjazka_sdachi.sh
M	fixtures/workshop_project/sol_v_izolyacii_199/model/zamok_predmeta_199.sh
M	fixtures/workshop_project/sol_v_izolyacii_199/red_sol_v_izolyacii_199.sh
A	fixtures/workshop_project/sol_v_izolyacii_199/stabs/s19_dver_iso_strokoj.sh
A	fixtures/workshop_project/sol_v_izolyacii_199/stabs/s20_dver_iso_chislom.sh
A	fixtures/workshop_project/sol_v_izolyacii_199/stabs/s21_huk_truthy.ts
A	fixtures/workshop_project/sol_v_izolyacii_199/stabs/s22_priv_bez_znachenija.sh
== 1f68cdc3 an=architect cn=architect P=342782f7 | 199: census-перенос стабов s19-s22 в stabs_adv1 — замер контракта 18 цел
M	fixtures/workshop_project/sol_v_izolyacii_199/red_sol_v_izolyacii_199.sh
D	fixtures/workshop_project/sol_v_izolyacii_199/stabs/s19_dver_iso_strokoj.sh
D	fixtures/workshop_project/sol_v_izolyacii_199/stabs/s20_dver_iso_chislom.sh
D	fixtures/workshop_project/sol_v_izolyacii_199/stabs/s21_huk_truthy.ts
D	fixtures/workshop_project/sol_v_izolyacii_199/stabs/s22_priv_bez_znachenija.sh
A	fixtures/workshop_project/sol_v_izolyacii_199/stabs_adv1/s19_dver_iso_strokoj.sh
A	fixtures/workshop_project/sol_v_izolyacii_199/stabs_adv1/s20_dver_iso_chislom.sh
A	fixtures/workshop_project/sol_v_izolyacii_199/stabs_adv1/s21_huk_truthy.ts
A	fixtures/workshop_project/sol_v_izolyacii_199/stabs_adv1/s22_priv_bez_znachenija.sh
== b811c4f0 an=implementer cn=implementer P=1f68cdc3 | 199: правка по красным клеткам d18/p14 — строгий тип isolated в двери и rc 2 для флага без значения
M	scripts/privjazka_sdachi.sh
M	scripts/zamok_predmeta.sh
== 7cf8b3ac an=architect cn=architect P=b811c4f0 | 199: закрытие К-08 Adv199Narrow — s20 с РОВНО ОДНИМ дефектом (число), d18 с независимыми прогонами форм
M	fixtures/workshop_project/sol_v_izolyacii_199/red_sol_v_izolyacii_199.sh
M	fixtures/workshop_project/sol_v_izolyacii_199/stabs_adv1/s20_dver_iso_chislom.sh
== 512e8226 an=architect cn=architect P=7cf8b3ac | 199: К-10 по арбитражу Arb199Impl — d18 судит учёт побайтовым снимком (cmp до/после каждой отрицательной формы), а не счётчиком строк
M	fixtures/workshop_project/sol_v_izolyacii_199/red_sol_v_izolyacii_199.sh
```
Своя мера — цикл по коммитам, который сравнивает (имя, почта) автора и коммиттера и проверяет каждый путь по ЗОНА-строке автора из тега: точное имя файла или префикс каталога `…/`; автор без ЗОНА-строки считается нарушением:
```
5374ce338c implementer=implementer путей=2
d24c331948 implementer=implementer путей=1
de241c9c6e implementer=implementer путей=2
60e537f03b implementer=implementer путей=2
cecf4328f2 architect=architect путей=1
342782f7a7 architect=architect путей=7
1f68cdc367 architect=architect путей=9
b811c4f0cb implementer=implementer путей=2
7cf8b3ac4a architect=architect путей=2
512e822676 architect=architect путей=1
коммитов=10 путей-всего=29 нарушений=0
```
Красный контроль этой меры — тот же цикл на старом объекте `4113367bb8..e2ee8d8b3d` (`archive/199/object-e2ee8d8b3d`) с ЗОНА orchestrator из того же тега:
```
OUT orchestrator 1236812f08 .omp/agents/orchestrator.md
OUT orchestrator 1236812f08 .omp/extensions/spawn-guard.ts
OUT orchestrator 1236812f08 fixtures/workshop_project/sol_v_izolyacii_199/red_sol_v_izolyacii_199.sh
OUT orchestrator 1236812f08 ops/server/README.md
OUT orchestrator 1236812f08 roles/orchestrator.md
OUT orchestrator 1236812f08 scripts/privjazka_sdachi.sh
OUT orchestrator 1236812f08 scripts/spawn_agent.sh
OUT orchestrator 1236812f08 scripts/zamok_predmeta.sh
коммитов=6 путей-всего=29 нарушений=8
```
Мера строже `check_zones`: она сверяет зону контракта 199, а `check_zones` — объединение всех замороженных зон автора. Поэтому на старом объекте она даёт 8 нарушений против 5 у `check_zones`.

Вторая мера — несемантичность каждого коммита пересборки: `git patch-id --stable` и (автор, почта, дата автора, тема) нового коммита против исходного. Исходные SHA получены `git rev-parse` в основном checkout, `e43f0a0315…`/`810f963c51…` fetch-нуты из него, хвост `483b…e2ee` — из `origin archive/199/object-e2ee8d8b3d`:
```
ce8353cf14→5374ce338c 6fc0cfa14b56 6fc0cfa14b56 PATCH_EQ META_EQ implementer
95ec6ab32d→d24c331948 332256069fc5 332256069fc5 PATCH_EQ META_EQ implementer
38d2ed9fe4→de241c9c6e ed4437428c8d ed4437428c8d PATCH_EQ META_EQ implementer
e43f0a0315→60e537f03b 8784a3110555 8784a3110555 PATCH_EQ META_EQ implementer
810f963c51→cecf4328f2 72f731dc08b2 72f731dc08b2 PATCH_EQ META_EQ architect
483b179b58→342782f7a7 a79f04f81e44 a79f04f81e44 PATCH_EQ META_EQ architect
8030206b00→1f68cdc367 a6c8f18658d7 a6c8f18658d7 PATCH_EQ META_EQ architect
56b1976364→b811c4f0cb 80373432d5c5 80373432d5c5 PATCH_EQ META_EQ implementer
7c726f8e5c→7cf8b3ac4a 17c6a55e091f 17c6a55e091f PATCH_EQ META_EQ architect
e2ee8d8b3d→512e822676 fac2724177c2 fac2724177c2 PATCH_EQ META_EQ architect
```
Соответствие old→new из задания подтверждено 10/10. Каждый коммит пересборки несёт патч и авторство своего исходного коммита, поэтому атомарность восстановлена: одна задача — один коммит автора (п.5 нормы). Проверки (`fixtures/…`) меняет только architect, `scripts/` — только implementer. Вывод вызова 1 о неподгонке относится к той же цепочке.

## (3) `check_zones.sh` на новом tip

Одноразовый клон `/tmp/dev-harness-verify/Rev199Scoped-zones`, `git checkout --detach 512e822676d78dd4af9705c141d7815c6a633f72` (HEAD `512e822676…`, дерево `05757dde…`, `git status --porcelain` пуст до и после). Исполнен полный скан, без подмены диапазоном:
```
$ env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL timeout 2400 bash scripts/check_zones.sh . 2>&1; echo "rc=$?"
  ok   contracts/055-izoljacija-sostojanija-po-projectid.md — предстоящее v2: ЗОНА-строки читаются из рабочего файла ветки (…)
  … (всего 104 строки вывода; строки 1–100 — `  ok …`: предстоящие версии, «работа не раздаётся», «СПАСЕНО, из суда зон выведен»)
  ok   контракт 045: коммит fc7c536a (implementer) — СПАСЕНО, из суда зон выведен

процессных вне суда:

замороженных контрактов: 177 · объявленных авторов: 5 · коммитов в диапазонах: 64019 · проверено по зонам: 20650
rc=0
# Wall time: 751.28 s
```
Своя мера по полному выводу (артефакт сессии): `wc -l` → 104. Поиск `FAIL|ОТКАЗ|5374ce33|d24c3319|de241c9c|60e537f0|cecf4328|342782f7|1f68cdc3|b811c4f0|7cf8b3ac|512e8226` → 0 совпадений. Ни одной строки `FAIL` нет, коммиты пересборки не упомянуты ни в отказах, ни в «СПАСЕНО». Значит, они прошли суд зон, а не выведены из него. Счётчики `64019 / 20650` побайтово совпадают с замером вызова 1 на пересборке `Rev199Impl-rebuild` (rc 0, `64019 / 20650`). На старом OBJECT `e2ee8d8b3d` было `63903 / 20524` при rc 1 и 75 FAIL `orchestrator 1236812f`. Это красный того же барьера против именно этого дефекта, предъявленный в вызове 1: тот же скрипт, та же история кроме цепочки 199. Новый tip ведёт себя как пересборка с авторами: Б-1 снят.

## (4) Целостность батареи на tip

Клон `Rev199Scoped`, `git checkout --detach 512e822676…`, дерево `05757dde…`:
```
$ bash fixtures/workshop_project/sol_v_izolyacii_199/red_sol_v_izolyacii_199.sh
ok   d1
… (по одной строке `ok` на клетку: d1…d18, h1…h4, p1…p14, w1 w2 c1 c2 g1 g2 f1 f2 f3 t1 t2)
ok   t2
ИТОГ 199 (субъекты дерева): клеток 47, красных 0, зелёных 47
ЗЕЛЕНОЕ 199
rc=0
$ bash fixtures/workshop_project/sol_v_izolyacii_199/red_sol_v_izolyacii_199.sh --stabs
СТАБ 199: s01 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s02 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s03 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s04 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s05 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s06 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s07 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s08 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s09 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s10 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s11 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s12 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s13 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s14 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s15 ПОЙМАН (клеток 2, красных 2)
СТАБ 199: s16 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s17 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s18 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s19 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s20 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s21 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s22 ПОЙМАН (клеток 1, красных 1)
СТАБЫ 199: всего 22, поймано 22, живых 0
ЗЕЛЕНОЕ 199-stabs
rc=0
$ git ls-files fixtures/workshop_project/sol_v_izolyacii_199/stabs fixtures/workshop_project/sol_v_izolyacii_199/stabs_adv1 | wc -l
22
$ git status --porcelain | wc -l
0
```
Своя мера: в выводе bare 47 отдельных строк `ok` — 18 d, 4 h, 14 p и 11 w/c/g/f/t, — что совпадает с итогом движка «клеток 47». В `--stabs` 22 строки `ПОЙМАН` (s01…s22), в дереве 22 файла стабов (18 в `stabs/` + 4 в `stabs_adv1/`), что совпадает с «всего 22, поймано 22, живых 0». После прогонов дерево чистое. Красное батареи на базе `4113367bb8` (36/47) предъявлено в вызове 1 на том же дереве и здесь не повторялось: дерево то же.

## (5) Советы

С-1…С-4 вызова 1 остаются советами (не блок) и не пересматривались — по повестке.

## ОСТАТОК (192)

По повестке scoped-повтора остаток не пересуживался: дерево то же. Записи вызова 1 НЗ-1…НЗ-6 и Arb199Impl остаются в силе (НЗ-3 — укусил, С-1, К ВЛАДЕЛЬЦУ; остальные — не укусил). Пересборка не добавила ни одного пути, поэтому новых мест в диффе нет.

## Паразитная сложность (050)

Новых или раздутых артефактов против вызова 1 нет: дерево побайтово то же. Таблица ESSENTIAL вызова 1 переносится. Ремонт добавил только ref `archive/199/object-e2ee8d8b3d` — сохранённый прежний объект, вне дерева. Состояние явное: имя ветки несёт SHA. Потребитель — сверка этого вердикта (красный контроль меры зон и patch-id). ACCIDENTAL нет.

## Сверки

СВЕРКА-СТАНДАРТОВ: неприменима, как в вызове 1: `AGENTS.md` dev-harness не объявляет документ архитектуры или стандарт кода. Дерево кандидата то же.
СВЕРКА-АРХИТЕКТУРЫ: неприменима: машинной модели 188 в дереве кандидата нет (`git ls-tree --name-only 512e822676 tooling` → пусто). Размещение, зависимости, писатели учёта (`zamok_predmeta.sh:645`, `:745`), операции, нерасширение долга — без изменений против вызова 1 (дерево то же). `bindings.json` нет, L2/L3 нет.
Режим проекта (996): не объявлен. Мобильный экран: не затронут.

## Н-4 (наблюдение, к ленду; не блок, не кандидат)

`origin/main` ушёл от `4113367bb8` на 25 коммитов. Три из них трогают пути ЗОНА implementer 199: `ops/server/README.md` +42 (`d824d528`, предмет 196), `roles/orchestrator.md` +6 и `.omp/agents/orchestrator.md` +6 (`b57628e8`, предмет 192); мера — `git log --format=%h 4113367bb8..origin/main -- <путь>` и `git diff --stat 4113367bb8 origin/main -- <пути>`. Слияние без конфликта:
```
$ git merge-tree --write-tree origin/main 512e822676
59f92cdc4c31de6d02bfcd2093d9d58df012341e
mt_rc=0
```
Интеграция в свежую базу даст новое дерево и `.omp/agents/orchestrator.md` из двух источников. На int-ветке нужны `node scripts/gen-harness.ts --check` rc 0 и батарея 199 bare 47/0 (w1/w2/c1/c2/g1 читают `roles/orchestrator.md`). Это гейт ленда, а не этого кандидата.

## Что прогнать оркестратору дальше

Ленд — по строке вызова 1. Сначала mint 140 v+1 и 037 v+1. Затем интеграция в свежий main (Н-4) с `gen-harness --check` и батареей 199. После неё `gen_ci_steps.sh --write/--check` со ступенью 199 и ногой `bash -n scripts/privjazka_sdachi.sh`, `check_provodka` rc 0, батарея 140 76/0 и живая проба шага 4.
