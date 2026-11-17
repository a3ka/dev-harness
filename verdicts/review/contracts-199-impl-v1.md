FAIL
OBJECT=e2ee8d8b3d7d8b2f03d3602338acd2616196a20e
КЛАСС=код; КЛАСС РИСКА=рисковый — подтверждён (строка контракта: дверь спавна и привязка сдачи — периметр записи станции, «безопасность/авторизация»; адверсарий до ревьюера соблюдён: Adv199N4 accept)
СУД: repo=a3ka/dev-harness; предмет=199; фаза=реализация (рисковый); роль=reviewer; вызов=1 (полный; предел 1 полный + 1 scoped); модель-план=config/agent_models.json reviewer; сессия=Rev199Impl; модель-факт=anthropic/claude-opus-5-5; SHA=e2ee8d8b3d7d8b2f03d3602338acd2616196a20e; предыдущие=Adv199Impl FAIL, Adv199Narrow FAIL, Adv199Narrow2 FAIL, Arb199Impl resolved, Adv199N4 accept; исключение=нет

# Вердикт reviewer — 199 «Sol в изоляции», реализация, вызов 1 (полный)

**FAIL — ровно один блок, Б-1, упаковка кандидата.** Код реализации судим по всем обязательствам контракта 199/1, блоков по содержимому нет. Дверь, страж, привязка, блоки роли, документация, батарея и соседи соответствуют контракту. Советы и наблюдения — в `.review/2026-11-17-99.md` (`status: ready`).

| Находка | Класс | Адресат | Суть |
|---|---|---|---|
| Б-1 | **блок** (атомарность/зоны, п.5 нормы ревьюера) | orchestrator | `1236812f08` — один коммит identity `orchestrator`, в нём 4 коммита implementer и 1 коммит architect. `check_zones.sh` на OBJECT: rc 1, 75× `FAIL коммит вне зоны: orchestrator 1236812f` (5 путей × 15 окон), других FAIL нет. Ремонт несемантический: пересборка cherry-pick исходных коммитов с авторами даёт дерево `05757dde…`, побайтово равное дереву OBJECT. |
| С-1 | совет, К ВЛАДЕЛЬЦУ | owner / architect+implementer | Привязка ищет owner.json в `dirname(--source)` без проверки «source = корень копии». Чужая копия с подложенным в СВОЙ подкаталог owner.json принимается (rc 0, проба R1). Это остаток НЕ ЗАЩИЩАЕТ п.3. Сужение `--show-toplevel` дешёвое, но класс оно не закрывает: scratch пишется всеми. |
| С-2 | совет | architect+implementer | `privjazka_sdachi.sh:130` читает `isolated` лаксом `// false` + текстом: START с `"true"` строкой принимается (R2). Дверь строку не пишет, поэтому обхода нет; рассинхрон с дверью. |
| С-3 | совет | orchestrator / 037 v+1 | `ROOT` блока `199-nositel` ничем не связан с `root=` привязки, связь только в прозе. |
| С-4 | совет | implementer | Комментарий `zamok_predmeta.sh:636-639` «для судьи — false» расходится с кодом и контрактом: судья пишет факт события. |
| Н-1…Н-3 | наблюдения | — | Кросс-репо START даёт fail-closed `REPO_RASHODITSJA` (R3); ovnfs-ветка `auto` для owner.json не измерена (живая проба); пустой учёт `: >>` унаследован от 140. |

**Что снимает Б-1 (scoped-повтор, второй и последний вызов).** Оркестратор публикует кандидат, где исходные коммиты сохранены с авторами (`implementer` ×4, `architect` d15, далее неизменная цепочка architect/implementer). Ревьюер сверяет: (а) `git rev-parse <tip>^{tree}` = `05757dde9f27e19e5f443a57e6ec4b7d43f84f95`, это доказательство несемантичности: дерево OBJECT, и accept адверсария переносится; (б) `bash scripts/check_zones.sh .` на новом tip — rc 0. Повтор батарей не нужен: дерево то же.

## Клон и объект

`ssh://git@github.com/a3ka/dev-harness.git` → `/tmp/dev-harness-verify/Rev199Impl`. Клон свой, со своим `.git`; worktree не создавался, push не выполнялся. Основной checkout `/home/harness/dev-harness` только читался (`git log/show/rev-parse`, плюс fetch исходных коммитов ИЗ него в клон). Все git-команды и проверки шли без `GIT_AUTHOR_*/GIT_COMMITTER_*` (`env -u …`). Вердикт закоммичен на `wip/199/reviewer-impl1` от `origin/main` под identity `reviewer`.

```
$ git log --oneline 4113367bb8..e2ee8d8b3d
e2ee8d8b3d 199: К-10 по арбитражу Arb199Impl — d18 судит учёт побайтовым снимком (cmp до/после каждой отрицательной формы), а не счётчиком строк
7c726f8e5c 199: закрытие К-08 Adv199Narrow — s20 с РОВНО ОДНИМ дефектом (число), d18 с независимыми прогонами форм
56b1976364 199: правка по красным клеткам d18/p14 — строгий тип isolated в двери и rc 2 для флага без значения
8030206b00 199: census-перенос стабов s19-s22 в stabs_adv1 — замер контракта 18 цел
483b179b58 199: замыкание по вердикту Adv199Impl — клетки d18/h4/p14, стабы s19-s22, строгие модели-эталоны
1236812f08 199: объект суда — реализация Impl199 (e43f0a0315) и правка d15 (810f963c51) одним коммитом от main 4113367bb8
$ for c in $(git rev-list --reverse 4113367bb8..e2ee8d8b3d); do git log -1 --format='%h an=%an <%ae> cn=%cn' $c; done
1236812f an=orchestrator <orchestrator@dev-harness.local> cn=orchestrator
483b179b an=architect <architect@dev-harness.local> cn=architect
8030206b an=architect <architect@dev-harness.local> cn=architect
56b19763 an=implementer <implementer@dev-harness.local> cn=implementer
7c726f8e an=architect <architect@dev-harness.local> cn=architect
e2ee8d8b an=architect <architect@dev-harness.local> cn=architect
$ git diff --numstat 4113367bb8 e2ee8d8b3d
61	0	.omp/agents/orchestrator.md
20	4	.omp/extensions/spawn-guard.ts
8	0	fixtures/workshop_project/sol_v_izolyacii_199/model/privjazka_sdachi.sh
5	2	fixtures/workshop_project/sol_v_izolyacii_199/model/zamok_predmeta_199.sh
150	8	fixtures/workshop_project/sol_v_izolyacii_199/red_sol_v_izolyacii_199.sh
179	0	fixtures/workshop_project/sol_v_izolyacii_199/stabs_adv1/s19_dver_iso_strokoj.sh
180	0	fixtures/workshop_project/sol_v_izolyacii_199/stabs_adv1/s20_dver_iso_chislom.sh
153	0	fixtures/workshop_project/sol_v_izolyacii_199/stabs_adv1/s21_huk_truthy.ts
106	0	fixtures/workshop_project/sol_v_izolyacii_199/stabs_adv1/s22_priv_bez_znachenija.sh
18	0	ops/server/README.md
61	0	roles/orchestrator.md
178	0	scripts/privjazka_sdachi.sh
8	0	scripts/spawn_agent.sh
44	6	scripts/zamok_predmeta.sh
$ git diff --stat 'frozen/contracts/199/1^{commit}' e2ee8d8b3d -- contracts/199-sol-v-izolyacii.md
(пусто — контракт на OBJECT равен тегу)
```

## 1. Область правки (зоны frozen-блоба)

Пути implementer — ровно 7 путей `ЗОНА implementer` (`scripts/zamok_predmeta.sh scripts/privjazka_sdachi.sh .omp/extensions/spawn-guard.ts scripts/spawn_agent.sh roles/orchestrator.md ops/server/README.md .omp/agents/orchestrator.md`). Пути architect — только `fixtures/workshop_project/sol_v_izolyacii_199/`. Вне зон ничего нет. ПЕРЕСЕЧЕНИЯ соблюдены:
- `spawn_agent.sh` — только шапка: `git diff … -- scripts/spawn_agent.sh | grep -E '^[+-][^+-]' | grep -v '^+#' | wc -l` → `0`. stdout-контракт 016 не тронут.
- `ops/server/README.md` — +18/−0, новый раздел «Жизненный цикл изолированных копий (контракт 199)» перед «Включение/выключение». Прежние разделы не тронуты.
- `roles/orchestrator.md` — +61/−0 внутри §«Изолированный спавн»: `diff <(git show 4113367bb8:roles/orchestrator.md) roles/orchestrator.md | grep -c '^<'` → `0`.
- `spawn-guard.ts` — комментарии, поле `isolated: boolean` типа и одна строка `isolated: o.isolated === true`. Алфавит 104, корни состояний и вызов двери не тронуты (`writeFileSync(eventFile, JSON.stringify({ tasks: taskItems(call.input) }))`, :280 — без изменений).
- `zamok_predmeta.sh` против 140/3 — дельта: чтение `iso` (:443-447), гейт `NE_IZOLIROVAN` в ветви рабочего (:477-483), столбец `iso` в `GATED` и трёх `read` и поле `isolated` в START (:643-644). Мьютексы, лимиты, ПАУЗЫ, грамматика SUBJECT/OBJECT/пина, судейские ворота, `holder.json` и RELEASE не тронуты: в hunks diff их строк нет.

**Б-1 — атрибуция зон.** Зоны по путям соблюдены, по авторам — нет. Барьер дерева:
```
$ env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL bash scripts/check_zones.sh . 2>&1 | grep -v '^  ok '   # на OBJECT, 768 s
  FAIL коммит вне зоны: orchestrator 1236812f fixtures/workshop_project/sol_v_izolyacii_199/red_sol_v_izolyacii_199.sh — зона автора (объединение всех замороженных): (v3: (Б5: .github/workflows/ci.yml … roles/orchestrator.md roles/reviewer.md …
  FAIL коммит вне зоны: orchestrator 1236812f ops/server/README.md — …
  FAIL коммит вне зоны: orchestrator 1236812f scripts/privjazka_sdachi.sh — …
  FAIL коммит вне зоны: orchestrator 1236812f scripts/spawn_agent.sh — …
  FAIL коммит вне зоны: orchestrator 1236812f scripts/zamok_predmeta.sh — …
  … (те же 5 строк ещё 14 раз)
замороженных контрактов: 177 · объявленных авторов: 5 · коммитов в диапазонах: 63903 · проверено по зонам: 20524
rc=1
$ grep -o -E 'FAIL коммит вне зоны: [a-z]+ [0-9a-f]{8} [^ ]+' artifact | sort | uniq -c   # своя мера
     15 … orchestrator 1236812f fixtures/workshop_project/sol_v_izolyacii_199/red_sol_v_izolyacii_199.sh
     15 … orchestrator 1236812f ops/server/README.md
     15 … orchestrator 1236812f scripts/privjazka_sdachi.sh
     15 … orchestrator 1236812f scripts/spawn_agent.sh
     15 … orchestrator 1236812f scripts/zamok_predmeta.sh
$ grep -c FAIL artifact ; grep -v '^  FAIL коммит вне зоны: orchestrator 1236812f' artifact | grep -c FAIL
75
0
```
Происхождение упаковки и её несемантичность (основной checkout — только чтение):
```
$ git log --format='%h an=%an cn=%cn %s' 4113367bb8..e43f0a0315      # /home/harness/dev-harness
e43f0a0315 an=implementer cn=implementer 199: шапка spawn_agent и жизненный цикл изолированных копий
38d2ed9fe4 an=implementer cn=implementer 199: канонические блоки синхробазы и приёма — в роли оркестратора
95ec6ab32d an=implementer cn=implementer 199: привязка сдачи — сверка с фактом START рабочего до приёма
ce8353cf14 an=implementer cn=implementer 199: дверь — реальный флаг isolated рабочего (NE_IZOLIROVAN) и факт isolated в START
$ git log -1 --format='%h an=%an parents=%p %s' 810f963c51
810f963c51 an=architect parents=4113367bb8 199: клетка d15 — журнал сдачи holder-а судей (мир под слой замка 140)
$ git diff --stat e43f0a0315 1236812f08 -- <7 путей implementer>   → (пусто)
$ git diff --stat 810f963c51 1236812f08 -- fixtures/workshop_project/sol_v_izolyacii_199/   → (пусто)
# пересборка в /tmp/dev-harness-verify/Rev199Impl-rebuild (одноразовый клон):
$ git checkout --detach 4113367bb8 && git cherry-pick ce8353cf14 95ec6ab32d 38d2ed9fe4 e43f0a0315 810f963c51 483b179b58 8030206b00 56b1976364 7c726f8e5c e2ee8d8b3d
$ git log --format='%h an=%an %s' 4113367bb8..HEAD
b7f290f4 an=architect 199: К-10 по арбитражу Arb199Impl — …
8d183cb0 an=architect 199: закрытие К-08 Adv199Narrow — …
db983061 an=implementer 199: правка по красным клеткам d18/p14 — …
9584d4ce an=architect 199: census-перенос стабов s19-s22 в stabs_adv1 — …
1df8d12d an=architect 199: замыкание по вердикту Adv199Impl — …
f8bd2972 an=architect 199: клетка d15 — журнал сдачи holder-а судей …
07b37b52 an=implementer 199: шапка spawn_agent и жизненный цикл изолированных …
a48d9df5 an=implementer 199: канонические блоки синхробазы и приёма — …
fccc9ec6 an=implementer 199: привязка сдачи — сверка с фактом START …
8c615fc9 an=implementer 199: дверь — реальный флаг isolated рабочего …
$ git rev-parse HEAD^{tree} e2ee8d8b3d^{tree}
05757dde9f27e19e5f443a57e6ec4b7d43f84f95
05757dde9f27e19e5f443a57e6ec4b7d43f84f95
```
Барьер зон на пересборке с авторами (тот же клон `Rev199Impl-rebuild`, HEAD `b7f290f4`, дерево `05757dde…`) — ремонт Б-1 рабочий:
```
$ env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL bash scripts/check_zones.sh . 2>&1 | grep -v '^  ok '   # 847 s

процессных вне суда:

замороженных контрактов: 177 · объявленных авторов: 5 · коммитов в диапазонах: 64019 · проверено по зонам: 20650
rc=0
```

## 2. Дверь `scripts/zamok_predmeta.sh` (инвариант 1)

- Тип: `jq -e "(.tasks // [.])[$i].isolated == true"` (:443) — истина только у булева `true`. Строка `"true"`, `1`, `[true]`, `{x:true}`, `null`, `false` и отсутствие поля дают `false` (d18 — семь форм, каждая со своим побайтовым снимком учёта).
- Непозиционность: гейт стоит в проходе 1, в цикле по КАЖДОМУ item до любых записей (:477-483). Отказ `otp` = `exit 1` до цикла занятий и START (:625-650). Позиции первый/середина/последний — d9-d12.
- До записей: в проходе 1 записей нет. Единственная запись до `sudit` — унаследованное `: >> "$LEDGER"` (:143) — Н-3.
- Факт в START: `--argjson iso …` и `isolated:$iso` (:643-644), всегда булево. Судьи пишут факт события, требование к ним не применяется (d5, d15). Комментарий :636-639 говорит иначе — С-4.
- Только ветвь `in_w` (WORKERS 140) — классы судей и PROPUST не тронуты (d15: critic/critic-sol/adversary/reviewer rc 0 при `isolated:false`).

## 3. Страж `.omp/extensions/spawn-guard.ts`

`isolated: o.isolated === true` (:202). Flat-форма (`[input]`) читает поле верхнего уровня, batch — поле item; это совпадает с omp://tools/task.md:37,41,59 (`isolated` — поле item; во flat-форме item и есть вход). Truthy-мутант ловят h4/s21.

## 4. `scripts/privjazka_sdachi.sh` (инвариант 2)

- Выборка: `[ .[] | select(.t == "START" and .subjectId == $n and .klass == "rabochij") ] | last` (:123-125) — последний РАБОЧИЙ START (p8, p9, p11).
- Корень выводится из носителя факта: `git -C "$s_wt" rev-parse --path-format=absolute --git-common-dir` (:169-176). `--root` во входе нет, неизвестный флаг даёт `usage` rc 2.
- rc 2 до сверок: флаг без значения → `flag_no_value` (p14). Обязательные аргументы, `[ -r LEDGER ]`, `cd`/`rev-parse` для `--repo` (:105-110) проверяются раньше выборки START (:123).
- stdout — ровно одна строка `root=` (:177); остальные git/jq-вызовы идут в `/dev/null` или в переменные. Проба K0: `stdout=[root=…/main]`.
- Имена отказов — все 10 по контракту, сравнения строковые литеральные. Исключение — лакс-чтение `isolated` (С-2).
- Своя проба (сырой вывод; скрипт `/tmp/dev-harness-verify/Rev199Impl-probe/probe_priv.sh`, субъект OBJECT):
```
$ bash /tmp/dev-harness-verify/Rev199Impl-probe/probe_priv.sh /tmp/dev-harness-verify/Rev199Impl/scripts/privjazka_sdachi.sh
K0 честная копия A                 rc=0 stdout=[root=/tmp/rev199-probe/w.JrfpHf/main] stderr=[]
K1 чужая копия B (контроль)  rc=1 stdout=[] stderr=[ОТКАЗ: KOPIJA_CHUZHAYA: копия принадлежит HolderB, держатель START HolderA]
R1 подкаталог копии B + owner внутри rc=0 stdout=[root=/tmp/rev199-probe/w.JrfpHf/main] stderr=[]
   R1 HEAD источника = 03e2a1194bbec9b73c34d8c1aa89295d7c723ac9 (последний коммит: B-work)
R2 START isolated="true" (строка)        rc=0 stdout=[root=/tmp/rev199-probe/w.JrfpHf/main] stderr=[]
R2b START isolated=1 (контроль)        rc=1 stdout=[] stderr=[ОТКАЗ: NE_IZOLIROVAN: START предмета 199 без isolated:true — приём из копии не связан]
R3 START 199 другого репо позже rc=1 stdout=[] stderr=[ОТКАЗ: REPO_RASHODITSJA: репо сдающего dev-harness ≠ repoId START Complior-mob]
мир: /tmp/rev199-probe/w.JrfpHf
probe rc=0
$ bash …/probe_priv.sh …/model/privjazka_sdachi.sh | grep -E '^(R1|R2 )'      # модель-эталон ведёт себя так же
R1 подкаталог копии B + owner внутри rc=0 stdout=[root=/tmp/rev199-probe/w.WGzUfq/main] stderr=[]
R2 START isolated="true" (строка)        rc=0 stdout=[root=/tmp/rev199-probe/w.WGzUfq/main] stderr=[]
```
R1/R2 — С-1/С-2. Почему это не блок, сказано там: R1 — злонамеренное присвоение держателя, остаток НЕ ЗАЩИЩАЕТ п.3, и простая форма класс не закрывает. Для R2 нет писателя учёта, способного записать строку.

## 5. Канонические блоки, роль, регенерация, документация

```
$ for m in baza nositel; do cmp <(sed -n "/^# 199-$m-nachalo\$/,/^# 199-$m-konec\$/p" roles/orchestrator.md) <(sed -n "/^# 199-$m-nachalo\$/,/^# 199-$m-konec\$/p" fixtures/…/model/orchestrator_vstavka_199.md) && echo "$m IDENTICAL …"; done
baza IDENTICAL aef48326f30896c4
nositel IDENTICAL 49216463649fbaec
$ grep -c -E '^# 199-(baza|nositel)-(nachalo|konec)$' roles/orchestrator.md
4
$ cmp <(git show 'frozen/contracts/199/1^{commit}:contracts/199-sol-v-izolyacii.md' | sed -n 's/^- role=roles\/orchestrator.md «\(.*\)»$/\1/p') <(grep -F 'Изолированный работник пишет и коммитит только в своей копии; перед работой' roles/orchestrator.md) && echo ROLE_LINE_IDENTICAL
ROLE_LINE_IDENTICAL
$ node scripts/gen-harness.ts --check        # = npm run check:gen
харнес соответствует roles/ (13 ролей)
rc=0
```
Якоря шапки `spawn_agent.sh` («адрес доставки», «не повторное создание») и раздел README с retention на месте: t1/t2 зелёные. Проза вокруг блоков отличается от модели только заголовком `####` и абзацем implementer о привязке (С-3).

## 6. Батарея 199 на OBJECT (своя мера — другие команды)

```
===== red_sol_v_izolyacii_199.sh
ИТОГ 199 (субъекты дерева): клеток 47, красных 0, зелёных 47
ЗЕЛЕНОЕ 199
rc=0
===== red_sol_v_izolyacii_199.sh --repo .
ИТОГ 199 (субъекты дерева): клеток 47, красных 0, зелёных 47
ЗЕЛЕНОЕ 199
rc=0
===== red_sol_v_izolyacii_199.sh --model
ИТОГ 199 (модели-эталоны): клеток 47, красных 0, зелёных 47
ЗЕЛЕНОЕ 199-model
rc=0
===== red_sol_v_izolyacii_199.sh --stabs
СТАБ 199: s21 ПОЙМАН (клеток 1, красных 1)
СТАБ 199: s22 ПОЙМАН (клеток 1, красных 1)
СТАБЫ 199: всего 22, поймано 22, живых 0
ЗЕЛЕНОЕ 199-stabs
rc=0
== census (ls|wc против find — две меры)
stabs ls|wc=18 find=18
model ls|wc=5 find=5
stabs_adv1 ls|wc=4 find=4
cells ALL_KLETKI=47 stabi=22          # слова ALL_KLETKI и ветви stab_fajl — мера по тексту движка
== spec_ready
OK
rc=0
== pre_critic
КРИТИК: дверь зелёная
  ok   проводка красна
rc=0
```
**Красное предъявлено своей мерой.** Батарея OBJECT на субъектах базы `4113367bb8`, снятых через `git archive` в `/tmp/dev-harness-verify/Rev199Impl-probe/base`:
```
$ bash fixtures/…/red_sol_v_izolyacii_199.sh --repo /tmp/dev-harness-verify/Rev199Impl-probe/base | grep -E '^(FAIL|ИТОГ|КРАСНОЕ|ЗЕЛЕНОЕ)'
FAIL d1 — d1: START без isolated:true
FAIL d2 — d2: rc=0 (нужен 1)
FAIL d3 — d3: rc=0 (нужен 1)
FAIL d4 — d4: rc=0 — слово в task перевесило поле события
FAIL d9 … d12 — rc=0 (нужен 1: рабочий item … пакета без isolated)
FAIL d14 — d14: факт START несёт неверные поля: …
FAIL d15 — d15: architect iso:false rc=0 (нужен 1: гейт накрывает ВСЕ классы рабочих)
FAIL d18 — d18: формы-не-изоляции не отвергнуты (нужен rc1+NE_IZOLIROVAN и побайтово неизменный …
FAIL h1 h2 h3 — isolated в событии ≠ …;  FAIL h4 — нормализация ≠ === true …: [null,null,null,null,null,null,null]
FAIL p1 … p14 — rc=127 (privjazka_sdachi.sh нет)
FAIL w1 w2 c1 c2 g1 — канонический блок … отсутствует;  FAIL t1 t2 — якоря/раздел отсутствуют
ИТОГ 199 (субъекты дерева): клеток 47, красных 36, зелёных 11
КРАСНОЕ 199: красных 36 из 47 (до реализации ожидаемо; после — дефект)
rc=1
```
(Строки d9-d12, h1-h3, p1-p14 здесь сжаты по одной на группу; каждая клетка в выводе была отдельной строкой FAIL.)

**Правки architect не ослабляют прежние клетки.** 8 удалённых строк диффа батареи: 2 строки заголовка РЕЖИМЫ, `cp "$ev" "$S199_RECORD"` (заменено на `cat >>`: в h1-h3 одно событие на мир, и утверждение `jq -e '.tasks[0].isolated == $want'` видит то же значение), `ALL_KLETKI`, `STABI`, 3 строки `stub_sreda`. Ни одно утверждение клеток не удалено. Правка d15 (журнал `yield` для `SudjaT`) приводит мир к слою замка 140 (`SUDJA_ZHIV`) и требование «судьи не отказаны из-за isolated» не меняет. **Неподгонка:** стабы привязаны кодом (`stab_kletki`: s19→d18, s20→d18, s21→h4, s22→p14), контракт не правился (diff с тегом пуст); Н-39 соблюдён. Автор кода implementer файлов проверок не трогал: коммиты `1236812f` (в части фикстуры — `810f963c51` architect), `483b179b`, `8030206b`, `7c726f8e`, `e2ee8d8b` — architect; `56b19763` (implementer) меняет только `scripts/`.

## 7. Соседи

```
===== bash fixtures/self_contained_cwd/red_self_contained_cwd.sh .
ИТОГ 037 (self-contained-cwd): ветвей 11, красных 0, зелёных 11
rc=0
===== bash fixtures/accept_task_commit/red_accept_task_commit.sh .
ИТОГ 037 (accept_task_commit): ветвей объявлено 7, прогнано 7, красных 0, зелёных 7
rc=0
===== bash fixtures/accept_task_commit/red_porjadok_diapazona_068.sh .
ИТОГ 068a (порядок диапазона): ветвей 3, стабов 3, красных 0, зелёных 6, не построено 0
КРАСНОЕ 068a: в1: ЗЕЛЁНАЯ
КРАСНОЕ 068a: в2: ЗЕЛЁНАЯ
КРАСНОЕ 068a: в3: ЗЕЛЁНАЯ
КРАСНОЕ 068a: стА: мёртв
КРАСНОЕ 068a: стБ: мёртв
КРАСНОЕ 068a: стВ: мёртв
rc=0
===== bash fixtures/path_guard/red_own_copy_paket_b.sh .
ИТОГ ПАКЕТ-Б (path_guard): ветвей 13, красных 0, зелёных 13
rc=0
===== bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh
CASE b01-paket-dva-predmeta KRASNO: rc: rc 1 ≠ 0; stderr=ОТКАЗ: NE_IZOLIROVAN: item 0: рабочий спавн без реального isolated:true (поле события)
… (полный вывод: 26 красных CASE, у каждого первая причина — NE_IZOLIROVAN)
CASE s44-klass-otkaz-bez-starta KRASNO: причина: причины KLASS_RISKA_NET нет в stderr: ОТКАЗ: NE_IZOLIROVAN: item 1: рабочий спавн без реального isolated:true (поле события)
KLETKI 76 KRASNYH 26
rc=1
$ … | awk '/^CASE/{c[$2]=1; if($3=="KRASNO:"){r[$2]=1; if($0 ~ /NE_IZOLIROVAN/) n[$2]=1}} END{…}'   # своя мера
cases 76 red 26 red_s_NE_IZOLIROVAN 26
```
Все 26 красных CASE 140 — спавны рабочих без поля `isolated` (b01-b04, b06, g05, s44, w01-w05, w10, w13-w25), красных вне worker-спавнов 0. Это ожидаемо до mint 140 v+1, по §Заявки v+1. Ленд 199 — строго после mint 140 v+1 и 037 v+1 (слово владельца); якорь приёмки «140 зелёная после ленда» остаётся гейтом ленда.

## 8. Проводка

```
$ bash scripts/check_provodka.sh . contracts/199-sol-v-izolyacii.md
проводка: guard не подключён: scripts/privjazka_sdachi.sh не вызывается в .githooks/ или .github/workflows/
rc=1
# копия контракта без строки «- guard=scripts/privjazka_sdachi.sh» (временно contracts/zz-rev199-probe-bez-guard.md в клоне, удалена; git status пуст)
$ bash scripts/check_provodka.sh . contracts/zz-rev199-probe-bez-guard.md
rc=0
```
rc 1 ожидаем до CI-строки оркестратора (ЗОНА orchestrator, нога `bash -n scripts/privjazka_sdachi.sh` по ПРОВОДКА-ЭНФОРСМЕНТ). Role-канал и guard двери сходятся: rc 0 без этой строки. Norm-строка role-канала совпадает с контрактом побайтово (§5). ПРОВОДКА 038: оба guard — барьеры именно этого предмета. Поведенческая норма (ceremony-блоки) идёт role-каналом, энфорсмент двери и привязки — guard-каналом, обоснование в ПРОВОДКА-ЭНФОРСМЕНТ честное.

## ОСТАТОК (192)

Строк `НЕ ЗАЩИЩАЕТ` с ловцом reviewer по имени в контракте нет. Строки, чей ловец — «судьи», и остаток из РЕШЕНИЯ арбитража Arb199Impl (ловец reviewer — по писателям учёта и потоку отказа):
- ОСТАТОК: НЗ-1 (живой М1-канал не измерен) — не укусил: дифф его не трогает, закрывает живая проба шага 4.
- ОСТАТОК: НЗ-2 (не OS-песочница) — не укусил: path-guard дельтой не тронут.
- ОСТАТОК: НЗ-3 (identity — метаданные; привязка сужает) — **укусил**: `scripts/privjazka_sdachi.sh:155-160`, проба R1 (С-1, К ВЛАДЕЛЬЦУ).
- ОСТАТОК: НЗ-4 (приём не идемпотентен, лечить нельзя) — не укусил: `199-nositel` — грязный носитель → `exit 1` без лечения; повтора нет.
- ОСТАТОК: НЗ-5 (retention) — не укусил: README «автоматической уборки копий нет».
- ОСТАТОК: НЗ-6 (судьи вне требования) — не укусил: гейт только в ветви `in_w` (`zamok_predmeta.sh:477-483`), d5/d15.
- ОСТАТОК: Arb199Impl (писатели учёта и поток отказа) — не укусил: писателей учёта два, `zamok_predmeta.sh:645` (START, после решения по всему пакету) и `:745` (RELEASE, `--osvobodit`). Все `otp NE_IZOLIROVAN` стоят в проходе 1 до них; d18 сверяет учёт побайтово (`cmp`) после каждой отрицательной формы.

## Паразитная сложность (050)

- `scripts/privjazka_sdachi.sh` (новый, 178 строк): (1) инвариант 2; (2) читает учёт, owner.json и git, ничего не пишет; результат явный — rc и `root=`; (3) при правке свойства меняются вместе скрипт, модель-эталон и p-клетки — 3 файла по конструкции контракта, диффом не выросло; (4) интерфейс — 7 флагов, rc 0/1/2, env не читает (снимает `GIT_*`), за ним 10 именованных отказов, модуль глубокий; (5) потребители — p1-p14, CI-нога `bash -n` (ожидается от оркестратора), ceremony 037 v+1. `repo_id_iz` повторяет формулу repoId двери (`zamok_predmeta.sh:147-150`); контракт требует ту же формулу, общая либа была бы новым артефактом, а не упрощением. ESSENTIAL.
- `zamok_predmeta.sh` дельта (переменная `iso`, гейт, поле START, столбец GATED): (1) инвариант 1; (2) факт `isolated` — явный, в строке учёта; (3) вместе меняются дверь, модель и страж — 3; (4) новых флагов и env нет, +1 имя отказа; (5) d1-d18, батарея 140, привязка. ESSENTIAL.
- `spawn-guard.ts` (одно поле): (1) инвариант 1 (пронос); (2)-(4) состояния нет, интерфейс события +1 поле; (5) h1-h4. ESSENTIAL.
- `roles/orchestrator.md` (блоки, норма-строка, подраздел «Требование изоляции рабочего») и регенерация `.omp/agents/orchestrator.md`: (1) инвариант 3 и ПРОВОДКА role; (2) нет; (3) роль, модель и генерат — по конструкции единого источника; (5) w1, w2, c1, c2, g1, `check:gen`. ESSENTIAL. Подраздел «Требование изоляции» — 6 строк прозы инварианта 1 внутри объявленного §, не дублирует механику.
- `spawn_agent.sh` (шапка), `ops/server/README.md` (раздел): (1) инвариант 4; (5) t1/t2. ESSENTIAL.
- Батарея — клетки d18/h4/p14 и семья `stabs_adv1/` (одним артефактом), правки моделей: (1) инварианты 1/2/5 по вердиктам Adv199Impl/Arb199Impl; (2) каталог `stabs_adv1/` — новое явное состояние: census в шапке батареи, движок гоняет 22 стаба; (3) новый стаб = файл + `stab_fajl`/`stub_sreda`/`stab_kletki`/`STABI` — прежний шаблон, диффом не вырос; (4) флагов нет; (5) режим `--stabs`, шаг CI. Отдельный каталог сохраняет замороженный census 18 (РЕШЕНИЕ 3 Arb199Impl: «4 дополнительных файла не прятать и не включать в старые каталоги»). ESSENTIAL.
- ACCIDENTAL-находок нет.

## Сверки

СВЕРКА-СТАНДАРТОВ: неприменима. `AGENTS.md` dev-harness не объявляет документ архитектуры или стандарт кода (`grep -n -i -E 'ARCHITECTURE\.md|CODING-STANDARDS|bindings\.json' AGENTS.md` → 0 строк); `docs/owner/ARCHITECTURE.md` — документ владельца, `AGENTS.md` его стандартом не объявляет.
СВЕРКА-АРХИТЕКТУРЫ: неприменима. Машинной модели 188 в дереве нет (`ls tooling` → «No such file or directory»; `bindings.json` харнеса нет, единственное совпадение `git ls-files` — toy-фикстура 315). Размещение: новые механизмы в `scripts/` рядом с дверью 140; зависимости — только bash/git/jq (ПРЕДПОСЫЛКИ контракта); писатели учёта — только дверь (`:645`, `:745`), привязка читает; долг не расширен; L2/L3 нет.
Режим проекта (996): не объявлен — предмет харнесса, sourceCanon нет. Мобильный экран: не затронут.

## Что прогнать оркестратору после ремонта Б-1

`git rev-parse <tip>^{tree}` (= `05757dde9f27e19e5f443a57e6ec4b7d43f84f95`), `bash scripts/check_zones.sh .` (rc 0). На ленде — `gen_ci_steps.sh --write/--check` со ступенью 199 и ногой `bash -n scripts/privjazka_sdachi.sh`, затем `check_provodka` rc 0. Ленд только после mint 140 v+1 и 037 v+1, затем батарея 140 76/0 и живая проба шага 4.
