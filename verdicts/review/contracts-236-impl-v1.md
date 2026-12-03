accept
OBJECT=51a9cd6391fb02c31b023adc224690d185ff0e9c
СУД: repo=dev-harness; предмет=236; фаза=реализация; роль=reviewer; вызов=1/2 (полный; «1 полный + ≤1 scoped»; adversary проведён 3 вызова, остаток К-06′ принят владельцем R-0457 — новый adversary не требуется); модель-план=anthropic/claude-opus-5-5 (назначение audit=@opus); модель-факт=anthropic/claude-opus-5-5 (среда судьи; сверка по трассе — оркестратор); сессия=Rev236b; SHA=51a9cd6391fb02c31b023adc224690d185ff0e9c; предыдущий=verdicts/adversary/contracts-236-impl-v3.md; исключение=слово владельца R-0457 (reviewer без нового adversary)
архивная строка трассы моделей — не назначение; факт сверяется с назначением реестра audit=@opus

# 236 OKNA-ISTORII — суд реализации, reviewer, вызов 1 (полный)

Кандидат: OBJECT 51a9cd639 — голова PR #1585 (`wip/int-236/orchestrator-g`): плоский носитель на main 7cb74f15f, 14 коммитов, merge-коммитов 0. Контракт `contracts/236-okna-istorii.md` прочитан целиком; на OBJECT он побайтно равен frozen/contracts/236/1 (`git diff frozen/contracts/236/1^{commit} 51a9cd639 -- contracts/236-okna-istorii.md` — пусто). Лист `fixtures/workshop_project/okna_istorii_236/SDACHA.md`, вердикты critic v1 (accept), adversary v1/v2/v3 (FAIL), арбитраж `verdicts/arbitration/contracts-236-b1.md` прочитаны.

Итог: блоков нет. Окно поставок, owner-импорт и И-9 в pre-push реализованы одним читателем в `scripts/lib_zones.sh`; потребители его не копируют. Кеши MAIN и разрешимости C изолированы по ROOT. Батарея 236 даёт 70/0, мутации 30/0, регресс 224 — 100/0; зависимые батареи зелёные; CI PR — success. Остаток К-06′ проверен: в production корень либо абсолютный, либо не меняется внутри процесса. Это допущение владельца не опровергнуто. Восемь неблокирующих находок (С-1…С-8) перечислены ниже. Главная из них — С-1, вопрос владельцу о букве Б1 для двери без origin.

## Среда

- Копия судьи: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t542509fb8/m`. `git switch -c wip/236/reviewer 51a9cd6391fb02c31b023adc224690d185ff0e9c` → rc 0, `Switched to a new branch 'wip/236/reviewer'`. `git rev-parse HEAD` = OBJECT.
- `bash scripts/pre_judge.sh setup --repo <копия> --object 51a9cd6391fb02c31b023adc224690d185ff0e9c --subject 236 --role reviewer` → rc 0: `OBJECT=51a9cd63…`, `JUDGE_BRANCH=wip/236/reviewer`.
- Воспроизведения выполнялись в одноразовом SSH-клоне `<копия>/.rev236-scratch/clone`: `git clone ssh://git@github.com/a3ka/dev-harness.git`, `git fetch origin wip/int-236/orchestrator-g wip/236/adversary-f wip/236/adversary-d wip/236/arbiter-b wip/236/adversary-v1 main`, `git checkout --detach 51a9cd63…`. В клоне HEAD = FETCH_HEAD = OBJECT, origin/main = 9189f2a0d. `git ls-remote origin wip/int-236/orchestrator-g` = OBJECT. TMPDIR = `<копия>/.rev236-scratch/tmp`, VALIDATE_STD_SHELLCHECK = pinned v0.11.0, VALIDATE_STD_PYTHON=/usr/bin/python3, SDACHA_TIMEOUT_SEK=1200, SDACHA_BUDZHET_SEK=3000. Тяжёлые прогоны шли последовательно; машина загружена, поэтому секунды выше авторских.
- Production, контракт, батареи и клетки не правились. Коммит — только этот вердикт. `.review/`-файл reslop не создан: задание запрещает файлы вне вердикта. Находки с классами записаны ниже.

## Проверки (сырой вывод, rc)

### A. Область, авторство, атомарность

`git log --format='%h %an <%ae> | %cn <%ce>' 7cb74f15f..51a9cd639` → 14 строк, у каждой author == committer, включая email. `git rev-list --merges --count` → 0. Пути по коммитам (`git diff-tree --name-only -r`):

| Коммит | Роль | Пути | Зона frozen 236 (сверена живьём `git show frozen/contracts/236/1^{commit}:contracts/236-okna-istorii.md`, строки 78–80) |
| --- | --- | --- | --- |
| b47fa0274, 620bc3e09, b279d5116, b20ac47c8, 264b75063 | implementer | .githooks/pre-push, scripts/{check_charter,check_consumers,check_zones,land_agent,lib_zones}.sh | ⊆ ЗОНА implementer; done_contract.sh не тронут |
| e0a35f026, f7c6de377, a5646ae86, 7ad68d2c1, 51a9cd639 | architect | fixtures/workshop_project/okna_istorii_236/{SDACHA.md,integration.py,probe.py,reference.py,critic_attacks.py} | ⊆ ЗОНА architect |
| 5d7872496 | architect | fixtures/check_consumers/red_atribucija_okna_062.sh | вне зоны 236, но ⊆ ЗОНА architect frozen 062 (`contracts/062-…:183`); отдельный предмет «062 к1» (R-0399) с собственным узким critic-accept 130cf12a6 |
| 130cf12a6 | critic | verdicts/critic/contracts-062-k1.md | свой каталог |
| f78920c50 | adversary | verdicts/adversary/contracts-236-impl-v2.md | свой каталог |
| ffa9b03d9 | arbiter | verdicts/arbitration/contracts-236-b1.md | свой каталог |

Атомарность соблюдена: один предмет — один коммит, в сообщении ссылка на свой предмет. Ремонт 062 к1 идёт отдельными коммитами со ссылкой «062 к1».

Расхождение с заданием. В задании сказано: «один коммит orchestrator — регенерация ci.yml». В носителе такого коммита нет: ни один из 14 коммитов не принадлежит orchestrator. `git grep -n okna_istorii_236 51a9cd639 -- registry .github` → пусто, rc 1. Шаг CI семьи 236 не заведён (см. С-4).

Проверка не переписана под реализацию. Implementer не трогал ни одного файла `fixtures/`. После реализации architect менял батарею трижды:
- f7c6de377 и 7ad68d2c1 добавляют клетки cache/*.
- 51a9cd639 чинит якорь critic_attacks.py.

В этих правках удалены только строки, заменённые более строгими:
- Модель устава теперь использует `delivery_main_cached`.
- В mutation-цикле контроль отделён от мутации, и проверяется `set(observed) == set(cases)`.
- critic_attacks.py перед каждой атакой выполняет честный контроль.

Ослаблений не найдено (`git diff 7cb74f15f 51a9cd639 -- <4 py>` | `grep '^-[^-]'`).

### B. Обязательства Б1–Б6 против кода и батарея

Код прочитан: `scripts/lib_zones.sh:359–866` целиком, дифф потребителей целиком.
- Б5 rc. `delivery_window` → 0 и NUL-терминированные полные SHA; ошибка грамматики, H, заморозки или MAIN → rc 2 и `DELIVERY_BASIS_INVALID:`. `delivery_import` → 0, 1 или 2: неразрешимый C и неразрешимый MAIN дают 2, отсутствие пары даёт 1.
- Объект проверяется в запрошенном ROOT: `delivery_commit_ok`/`delivery_commits_resolve` используют ключ `"$root|$c"` (`lib_zones.sh:712–760`).
- `delivery_import_pair` сохраняет rc 2: `delivery_main_cached … || return $?` (`:806`).
- Б3. Разрешения читает настоящий razreshil через `delivery_sanctioned` (`:488–498`, отдельный bash, `DELIVERY_IMPORT_INNER=1`). Кандидаты берутся только из строк `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:` тела M. Дальше проверяются: `c ∈ Reach(p2)∖Reach(p1)` и место M в `log --first-parent --merges MAIN`. Требуется равенство блобов tag/p2/M. Дерево M обязано совпасть с `merge-tree --write-tree p1 p2`.
- Б4. Своя поставка той же версии вычитает Reach(M). Чужая полномочная вычитает `rev-list p2 --not p1` и сам M. Другая версия не закрывает.
- Б6. Потребители и шов:
  - consumers: окно до атрибуции 195. Старый вычет по строке land удалён.
  - Шов один на четыре места: устав (оба режима через razreshil), его вызов в pre-push, а также zones full и incr (`check_zones.sh:1251,1287`).
  - land_agent: список И-9 перенесён в одну функцию `delivery_identity_exempt_sha`; 11 SHA сверены побайтно с прежним case. Окно main..tip не изменено.
  - done_contract.sh не менялся.

Батарея `B = bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh`:

| Команда | rc | Хвост | сек |
| --- | --- | --- | --- |
| B --repo . | 0 | `КЛЕТКИ 70 КРАСНЫХ 0` | 98 |
| B --model | 0 | `КЛЕТКИ 70 КРАСНЫХ 0` | 110 |
| B --stabs | 0 | `LINK bypass-charter-import charter/seam-fast charter/seam-oracle` / `МУТАЦИИ 30 ЖИВЫХ 0` | 251 |
| B --catalog | 0 | `АСТ_КЛЕТКИ 70 АСТ_МУТАЦИИ 30 АСТ_СВЯЗИ 59` / `КЛЕТКИ 70 МУТАЦИИ 30 СВЯЗИ 59` | <1 |
| B --sintaksis | 0 | (пусто; pinned shellcheck/Python) | <1 |
| B --regression | 0 | `KLETKI 100 KRASNYH 0` | 270 |
| python3 -B fixtures/workshop_project/okna_istorii_236/context.py | 0 | `ИСТОЧНИКИ 131 ДЕКЛАРАЦИИ 129` | 2 |
| fixtures/workshop_project/okna_istorii_236/critic_attacks.py | 0 | `КЛЕТКИ 7 КРАСНЫХ 2` / `ATTACK charter-seam BASELINE False CELLS 7 FAILURES 2` (ожидаемое множество красных) | 220 |

Счёт перепроверен своей мерой: импорт модулей Python, а не `--catalog`. integration.CASES 41 + WINDOWS 14 + PUSHES 10 + IMPORTS 5 = 70 клеток. MUTATIONS 30, пар связи 59, CONTROLS 30, мутаций без контроля — `[]`.

Красное предъявлено своей мерой. Рабочее дерево на 7ad68d2c1 содержит клетки ROOT+C и production до ремонта b20ac47c8. `python3 -B …/probe.py --repo . --case cache/commit-{cold-a,cold-b,point-a-b-a,point-b-a-b,batch-a-b-a,batch-b-a-b}` → rc 1, `КЛЕТКИ 6 КРАСНЫХ 4`: красные point-a-b-a, point-b-a-b, batch-a-b-a, batch-b-a-b; холодные зелёные. Та же команда на OBJECT → rc 0, `КЛЕТКИ 6 КРАСНЫХ 0`.

### C. Регресс и интеграция

| Команда (в клоне на OBJECT) | rc | Хвост | сек |
| --- | --- | --- | --- |
| bash scripts/verify_antiplacebo.sh . --scope check_zones | 0 | `барьеров: 1 · фикстур: 42 · предъявлено красным повторным прогоном: 42` | 131 |
| bash scripts/verify_antiplacebo.sh . --scope check_charter | 0 | `барьеров: 1 · фикстур: 13 · предъявлено красным повторным прогоном: 13` | 25 |
| bash scripts/verify_antiplacebo.sh . --scope check_consumers | 0 | `барьеров: 1 · фикстур: 1 · предъявлено красным повторным прогоном: 1` | 8 |
| bash fixtures/check_zones/red_predel_git_vyzovov.sh | 0 | `LOW=154<=452 (грубо) И дифференциал 0<=15 (решающе)`; LOW и HIGH по 154 git-вызова | 644 |
| bash fixtures/check_consumers/krasnye_062.sh | 0 | `честных клеток 8, зелёных 8` / `стабов 6, поймано 6` / `диффпроб … 6, зелёных 6` / `итог 062: rc=0` | 3 |
| bash fixtures/workshop_project/arch_door_profile_key_226/red_arch_door_profile_key_226.sh --repo . | 0 | `KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0` | 116 |
| bash scripts/check_sdacha.sh . contracts/236-okna-istorii.md --run | 0 | `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=4)` | 624 |
| bash scripts/check_provodka.sh --grammar . contracts/236-okna-istorii.md | 0 | (пусто) | <1 |
| bash scripts/check_provodka.sh . contracts/236-okna-istorii.md | 0 | (пусто) | 1 |

### D. Дефекты, найденные чтением, и их воспроизведение

1. Рассинхрон ключей кеша. Все читатели и писатели перечислены командой `grep -n 'DELIVERY_…' scripts/*.sh .githooks/*`:
   - DELIVERY_COMMIT_OK: один ключ `root|c` у читателя (`:714–716`), точечного писателя (`:719,722`) и батч-писателя (`:751–755`).
   - MAIN: ключ ROOT (`:842–863`); short-circuit `delivery_main_sha` работает только для своего ROOT (`:426`).
   - DELIVERY_SUPPLIES_KEY и OWNER_KEY: ключ `root|main|mode`.
   - Рассинхрона нет. Мёртвый кеш DELIVERY_TAG_PATH описан в С-2.
2. Потеря rc 2 в `delivery_import_pair` не обнаружена (`:806`). Регресс подтверждают клетки cache/k02-* в 70/0.
3. Подмена объекта в чужом репозитории. Прямой контроль в одном shell на двух независимых мирах (A и B с origin, E без origin), `DELIVERY_MAIN=$MA DELIVERY_MAIN_ROOT=$A`:

   ```text
   MA=b70529a6a17946a1189ed08b1a7c6cba033d0604 MB=867963ff169257e7eeb6e9b827e75b815043f5d0
   b70529a6a17946a1189ed08b1a7c6cba033d0604
   direct-A=0
   867963ff169257e7eeb6e9b827e75b815043f5d0
   direct-B=0
   direct-E-no-origin=2
   ```

   Чужой ROOT не получает MAIN корня A. `delivery_main_sha` не менялся после арбитража: `git diff fc0c9bff8 51a9cd639 -- scripts/lib_zones.sh` меняет только ключ DELIVERY_COMMIT_OK.
4. Совместимость с pre-push и done_contract.
   - pre-push: ROOT берётся из `git rev-parse --show-toplevel` (`:75`). При отсутствии origin hook отказывает (`:158–162`). DELIVERY_MAIN подставляется только из того же снимка `ls-remote origin` (`:191–194`).
   - done_contract: вызывает consumers отдельным процессом `bash … "$ROOT"` (`:803`); общего кеша двух корней нет.
   - Двух сетевых заходов на процесс нет.
5. Зависимость от cwd вне заявленной границы — проверено как ловец К-06′, раздел «Остатки».
6. Воспроизведения С-1, С-2, С-3 приведены в своих находках. Скрипты лежат в `.rev236-scratch/r{1,2,3}_*.py`, удалены вместе со scratch.

### E. CI

- `gh pr view 1585 --json headRefOid,state,baseRefName` → `{"baseRefName":"main","headRefOid":"51a9cd6391fb02c31b023adc224690d185ff0e9c","mergeable":"UNKNOWN","state":"OPEN"}`. Голова PR равна OBJECT.
- `gh pr checks 1585` → pass: antiplacebo ap1–ap5, ci l1–l7, obshchij, tyazhelyj-itog, klass, legkij. `vorota` — skipping. Ни одного fail или pending нет.
- `bash scripts/ci_klass.sh dokaz 51a9cd6391fb02c31b023adc224690d185ff0e9c` → rc 0, `dokaz 51a9cd63…`.

## Блоки

Нет.

## Находки (не блоки), с классом

**С-1. К ВЛАДЕЛЬЦУ / остаток покрытия architect: буква Б1 «ненулевой именованный отказ DELIVERY_BASIS_INVALID» на двери без origin.**

Воспроизведение: `.rev236-scratch/r1_basis.py`. Миры строятся настоящими строителями семьи (probe.seed/window_world/live_origin). Сырой вывод, rc 0:

```text
plain live-origin … delivery_main_sha rc=0
plain live-origin RC 0
plain broken-remote url=…/plain/nonexistent.git delivery_main_sha rc=2
plain broken-remote RC 1
  STDERR потребители 116: реестр заморозок не читается: unknown-remote
plain no-origin-remote RC 0
  STDERR потребители 116: ОКНО ПРИНЯТОЙ ИСТОРИИ не удостоверено (живой origin/main недоступен): судится вся история после заморозки без вычета поставок
  DELIVERY_BASIS_INVALID в выводе: False
foreign-owner live-origin RC 0
foreign-owner broken-remote RC 1
  STDERR потребители 116: реестр заморозок не читается: unknown-remote
foreign-owner no-origin-remote RC 1
  STDERR потребители 116: ОКНО ПРИНЯТОЙ ИСТОРИИ не удостоверено … | потребители 116: писатель scripts/done_contract.sh изменён, потребитель scripts/check_charter.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы
```

Наблюдение:
- Origin объявлен, но недоступен → дверь отказывает ненулевым именованным отказом. Отказ даёт прежний читатель реестра (`unknown-remote`) раньше кода 236, маркер не DELIVERY_BASIS_INVALID.
- Origin не настроен → `check_consumers.sh:209–226` не отказывает. Дверь печатает именованную деградацию и судит полное Reach(H)∖Reach(F); rc определяется судом и бывает 0.
- check_charter (razreshil, `:574–581`) и check_zones (`:1251` `|| :`, `:1287`) в том же состоянии молча судят без импорта.

Модель architect поступает иначе: `integration.py:38–41` — `|| die "DELIVERY_BASIS_INVALID"`, модель устава `return 2`, модель зон `exit 2`. Ни одна клетка батареи не исполняет дверь без origin. Значит, производство и честный контроль расходятся на непокрытом входе.

Собственный комментарий production (`lib_zones.sh` у `delivery_main_sha`) тоже расходится с потребителем: «rc 2 — remote недоступен (ошибка remote: origin не настроен …) — дверь обязана отказать ИМЕНОВАННО».

Почему не блок:
- Буквальное исполнение конфликтует с двумя другими замороженными обязательствами:
  - «Существующее» 236: «у основной копии origin нет».
  - Сохранённая батарея 062: клетки к2–к8 мира `red_atribucija_okna_062.sh` работают без origin (`grep -n origin` → origin только у к1, строки 141–142) и ждут дословных причин rc 1. Отказ DELIVERY_BASIS_INVALID окрасил бы их, а значит и главную копию для consumers/done.
- Цель поля Б1 — «не пустое окно»: ошибка основания не должна давать освобождение. Эта цель соблюдена. Деградированное окно — надмножество окна поставок: `delivery_window` поставки только вычитают (`unset sel`). foreign-owner без origin даёт rc 1 там, где живой origin даёт 0.
- Достижимого состояния, где деградация скрывает несанкционированную правку, нет.

Решение, сужать ли букву Б1 для «origin не настроен», принимает владелец: следующая версия контракта, если он выберет строгий отказ. Суд его не принимает. Остаток покрытия — клетки «дверь без origin / origin недоступен» для consumers, charter и zones; передаётся в очередь architect. Ловец до решения — reviewer любого изменения ветки `delivery_main_rc` в `check_consumers.sh`.

**С-2. Паразитная сложность (050), ACCIDENTAL — совет: мёртвый кеш DELIVERY_TAG_PATH.**
- Фрагмент: `scripts/lib_zones.sh:400,465–481`, массив и ветви кеша в `delivery_tag_contract_path`.
- Отсутствующее свойство: единственный вызов идёт через подстановку `path="$(delivery_tag_contract_path …)"` (`:601`). Запись кеша живёт в подоболочке и в процессе не сохраняется, хотя комментарий обещает «результат кэшируется на тег».
- Воспроизведение `.rev236-scratch/r2_tagpath.py`. Два независимых мира A и B, у каждого единственный, но разный contracts/777-*.md. Сырой вывод: `A=0`, `B-after-A=0`, `B=0`, `A-after-B=0`, после чего `DELIVERY_TAG_PATH[frozen/contracts/777/1]: unbound variable` — кеш пуст после двух импортов.
- Более простая форма — функция без массива. Она проходит те же строки приёмки, потому что кеш ни разу не срабатывает.
- Скрытый риск: если кто-то «починит» подстановку, ключ без ROOT (только имя тега) перенесёт путь чужого корня. Это тот же класс, что К-06: на конформном входе будет ложный rc 2 вместо 0. Удалять или ключевать по ROOT — очередь implementer/architect. Не блок: сегодня поведение верно, кеш недостижим.

**С-3. Остаток (существовал до 236), к владельцу и architect: эффект evil merge в писателе не судится consumers.**

Воспроизведение `.rev236-scratch/r3_evil_consumer.py`. Merge `land: wip/777/implementer`, дерево = полный merge-tree + правка `scripts/done_contract.sh`, которой нет ни в одном родителе. Сырой вывод на OBJECT:

```text
diff-tree m (как в check_consumers): ''
diff-tree --first-parent-эффект m: 'scripts/done_contract.sh'
эффект vs merge-tree: 'scripts/done_contract.sh'
evil-adds-writer window lines 4 rc 0
evil-adds-writer check_consumers RC 0
plain-commit-writer window lines 2 rc 0
plain-commit-writer check_consumers RC 1 потребители 116: писатель scripts/done_contract.sh изменён, потребитель scripts/check_charter.sh не верифицирован: нет ПОТРЕБИТЕЛЬ-пробы
```

Окно 236 верно оставляет M: 4 строки, evil merge не признан поставкой. Предикат тронутости 038/062 (`check_consumers.sh:345` `diff-tree` без `-m`) не видит эффекта merge. На базе 7cb74f15f (`git worktree` с исходными scripts) результат тот же: `evil-adds-writer check_consumers RC 0`, `plain-commit-writer … RC 1`. Значит, это не регресс 236.

Строка «Предмет и боль» («новый эффект merge остаются под судом») для consumers не выполнялась и до предмета. «Существующее» сохраняет покоммитную тронутость 038/062 без изменений. Ловец — владелец и architect: решить, нужна ли v+1 062/236.

**С-4. Условие ленда для orchestrator.** Шаг CI семьи 236 из «Заявки CI» листа не заведён: `git grep okna_istorii_236 -- registry .github` пусто, rc 1. До записи шага батарея 236 не исполняется в CI, хотя PR зелёный. Это действие orchestrator по контракту («CI-реестр добавляет orchestrator»), а не дефект реализации.

**С-5. Совет orchestrator.** origin/main ушёл на 70 коммитов вперёд (9189f2a0d). Пересечение по путям — `scripts/check_charter.sh`: main 33c6b5768, owner 228 К-09 меняет `chistyj_merge_nositelja`. `git merge-tree --write-tree --name-only origin/main HEAD` → rc 0, конфликтов нет. Семантику на merge-результате я не прогонял. Действует существующий CI-предполёт результата ленда.

**С-6. Совет implementer.** `delivery_main_cached` при попадании в кеш ничего не печатает (`:842–846`), хотя комментарий обещает stdout MAIN. Потребители берут переменную DELIVERY_MAIN, поэтому поведение верно. Комментарий или поведение стоит выровнять; то же отметил adversary v2.

**С-7. Совет.** Сетевой `git ls-remote origin` без таймаута теперь стоит на локальном пути pre-commit → check_staged → check_charter → razreshil, если в индексе есть уставной путь. Без сети получается rc 2 → импорта нет, то есть fail-closed. Но при подвисшем соединении зависнет и коммит.

**С-8. Учёт.** Задание называет «один коммит orchestrator — регенерация ci.yml». Фактически в 14 коммитах носителя orchestrator нет (раздел A). На вердикт это не влияет.

## К ВЛАДЕЛЬЦУ

Один вопрос, accept от ответа не зависит: С-1. Требует ли Б1 ненулевого отказа DELIVERY_BASIS_INVALID на двери, где remote origin не настроен (главная копия, миры 062 к2–к8)? Или достаточно нынешнего fail-closed: окно без вычета поставок с именованной деградацией? Если нужен строгий отказ — это v+1 контракта 236 вместе с мирами 062.

## Остатки

Строк `НЕ ЗАЩИЩАЕТ` с номером К-NN и ловцом reviewer во frozen 236 нет. Ниже — проверка трёх строк «НЕ ЗАЩИЩАЕТ», остатка В и остатков, переданных владельцем и арбитром.

ОСТАТОК: К-06′ — не укусил. Каждый вызов шва проверен по `git grep -n -E 'delivery_(import|import_pair|window|commit_ok|commits_resolve|main_sha)\b' -- scripts .githooks`, вместе с косвенными входами через razreshil и CHARTER_LIB=1:
- Абсолютный ROOT: check_charter.sh:1124 `ROOT="$(cd … && pwd)"`, check_zones.sh:322 (то же), check_contract_frozen.sh:97 (то же), check_staged.sh:142 `pwd -P`, .githooks/pre-push:75 `--show-toplevel`.
- check_consumers.sh:55 `ROOT="${1:?…}"` берёт корень как передан, но cwd в процессе не меняет. Единственный `cd` — `( cd "$ROOT" && sh -c … )` в подоболочке на :387, после швов на :211/:227.
- done_contract.sh:803 и freeze_contract.sh:411 зовут consumers отдельным процессом.
- `delivery_sanctioned` запускает дочерний bash с DELIVERY_IMPORT_INNER=1, швов в нём нет.
- `grep -n -E '(^|[;&|]|\s)(cd|pushd|popd)\s' scripts/lib_*.sh .githooks/pre-push` без форм `$( cd` / `( cd` → пусто, rc 1.

Пути, где один процесс меняет cwd между репозиториями при относительном корне, в production нет. Допущение владельца R-0457 подтверждено.

НЕ ЗАЩИЩАЕТ: К-06′ — относительный ROOT при смене cwd внутри одного процесса в кеше разрешимости DELIVERY_COMMIT_OK (scripts/lib_zones.sh, ключ "$root|$c" — буквальная строка корня); production передаёт абсолютный либо неизменный в процессе корень (места выше); принято словом владельца R-0457; ловец — reviewer при изменении любого из перечисленных присваиваний ROOT или появлении cd в процессе-потребителе швов.

ОСТАТОК: арбитраж contracts-236-b1, прямой `delivery_main_sha` без прогрева — не укусил. Шов не изменён после арбитража. Прямой контроль: чужой ROOT получил свой MAIN, мир без origin — rc 2 (D.3). Ловец по-прежнему reviewer при изменении шва.
ОСТАТОК: арбитраж contracts-236-b1 / adversary v3, ключ ROOT с завершающим `/` у читателя — не укусил: production не нормализует ROOT ни у читателя, ни у писателей, ключи совпадают буквально. Остаток охвата батареи — в очередь architect.
ОСТАТОК: НЗ-1 «компрометация origin/Git/PATH/CI и общего uid, подделка обоих имён» (ловцы — изоляция, правило 11, независимые судьи) — не укусил: 14 коммитов носителя author == committer по имени и email, CI PR зелёный на OBJECT.
ОСТАТОК: НЗ-2 «семантически ошибочное действительное owner-решение/accept» (ловцы — владелец и независимый суд поставки) — не укусил: дельта не содержит owner-поставок и owner-решений. R-0457 — принятие остатка, не поставка.
ОСТАТОК: НЗ-3 «восстановление потерянного OBJECT, изменение кодового хеша, исчерпанный бюджет суда» — не укусил: Г-ремонт не совершается, done_contract.sh и check_contract_frozen.sh дельтой не тронуты; бюджет — вызов 1/2 reviewer по R-0457.
ОСТАТОК: В «--no-verify / клон без хука; ловцы — И-9 land_agent, CI, правило 11, независимый reviewer» — не укусил: в носителе нет коммитов с расщеплённой identity, land_agent судит main..tip прежним предикатом через ту же функцию исключений.

## Паразитная сложность (050)

Ответы на пять вопросов по каждому новому или раздутому артефакту диффа:

| Артефакт | (1) свойство | (2) состояние | (3) файлов на правку | (4) глубина | (5) потребитель / повтор | Класс |
| --- | --- | --- | --- | --- | --- | --- |
| delivery_window / delivery_import / delivery_supplies / delivery_sanctioned / delivery_owner_paths / delivery_owner_nnn / delivery_tag_contract_path (lib_zones) | Б2–Б5 единый читатель | процессные массивы поставок; явно в rc, stdout и stderr | 1 (lib_zones) вместо копий в 3 дверях | 4–5 позиционных аргументов, rc 0/1/2 против полного DAG-суда — глубокий | consumers, charter, zones, pre-push; батарея 236; разбор санкций не копирует razreshil, а зовёт его | ESSENTIAL |
| Кеши MAIN, COMMIT_OK, SUPPLIES, OWNER_*; delivery_main_cached / delivery_import_prepare / delivery_commits_resolve | Н-126 / 040 (red_predel 154/154), Б1 «один снимок на дверь» | процессные, ключ ROOT (+C) — видны в аргументах | 1 | интерфейс 2 аргумента, работа — батч cat-file и снимок | check_zones:1251; red_predel; cache/* | ESSENTIAL |
| DELIVERY_TAG_PATH | нет (кеш недостижим) | массив, на деле пустой | 1 | ветвь без работы | нет | ACCIDENTAL — совет С-2 |
| env DELIVERY_IMPORT_INNER | запрет рекурсии razreshil → delivery_import в дочернем процессе | env дочернего bash; внешнее значение 1 лишь отключает импорт, то есть fail-closed | 2 (lib_zones, check_charter) | 1 флаг | delivery_sanctioned | ESSENTIAL |
| DELIVERY_MAIN, предзаданный pre-push | Б1 «один снимок» | переменная; явная | 1 | — | razreshil в hook | ESSENTIAL |
| delivery_identity_exempt_sha (перенос из land_agent) | В1 «не размножать второй список» | нет | 1 (было 1) — не выросло | — | land_agent, pre-push | ESSENTIAL |
| ветвь деградации check_consumers:209–226 | Б1 «не пустое окно» + сохранение 062/главной копии | явная, сообщение в stderr | 1 | — | krasnye_062 к2–к8 | ESSENTIAL (буква Б1 — С-1) |
| заглушки check_charter:404–409 без lib_zones | дрилл-копии барьера без библиотеки (прецедент lib_owner) | нет; fail-closed (импорт → 1) | 1 | — | antiplacebo check_charter 13/13 | ESSENTIAL |
| Семья клеток cache/* + reference.cache_shell / commit_cache_shell | арбитраж contracts-236-b1 (а) — адресные клетки ROOT+C | одноразовые миры в tmp семьи | 1 каталог семьи | — | --repo, --stabs (30 связей), CI-заявка листа | ESSENTIAL |

СВЕРКА-СТАНДАРТОВ: AGENTS.md не объявляет документ архитектуры и стандарт кода: `grep -n -E 'ARCHITECTURE|CODING-STANDARDS' AGENTS.md` → пусто, rc 1. Сверка по разделам н/п.
СВЕРКА-АРХИТЕКТУРЫ: в контракте «АРХИТЕКТУРА: не применимо — станционные Git-двери». Размещение: шов в существующем scripts/lib_zones.sh, потребители — существующие двери, нового guard-файла нет. Зависимости: lib_zones → дочерний check_charter (razreshil) без цикла благодаря DELIVERY_IMPORT_INNER. Писатели и операции продуктовой модели, а также `bindings.json` отсутствуют. Долг не расширен. diff модели — L0: модели 188 нет, `ls tooling/checks/cli.js` → No such file. Находок L1–L3 не заводил.
ПРОВОДКА: guard-каналы land_agent, check_consumers, check_charter, check_zones и done_contract существуют. Четыре из них изменены и подключены к шву. done_contract подключён транзитивно через вызов consumers на :803. ПРОВОДКА-ЭНФОРСМЕНТ честен: новой поведенческой нормы роли нет, hook и библиотека не выданы за guard. `check_provodka --grammar` и полная проводка → rc 0.

## Карта классов

К-01: чисто — check_provodka --grammar rc 0 и полная rc 0; check_sdacha --run rc 0 (двери=11 карта=17/17 дельта=4); батарея B --repo 70/0, --model 70/0, --stabs 30/0, --catalog, --sintaksis rc 0
К-02: чисто — контракт на OBJECT побайтно равен frozen/contracts/236/1; реализация не выходит за Б/В, Г-ремонт не совершается
К-03: чисто — 062 krasnye 8/8, 6/6, 6/6; red_predel 154/154 Δ0; antiplacebo zones 42/42, charter 13/13, consumers 1/1; регресс 224 100/0; 226 954/0; land_agent И-9 прежний
К-04: чисто — 14 коммитов author==committer; implementer, architect, critic, adversary и arbiter каждый в своей зоне/каталоге; 062 к1 в зоне frozen 062
К-05: чисто — все пункты «Приёмки» исполнены командами с rc в разделах B и C
К-06: чисто — неразрешимые C/MAIN/H/заморозка → rc 2 DELIVERY_BASIS_INVALID (клетки basis/*, commit-cold-b); буква Б1 для двери без origin — неблокирующая С-1
К-07: чисто — --model 70/0; критические атаки: контроль 7/0, атака 7/2 на ожидаемом множестве
К-08: чисто — 30 мутаций, 59 связей, у каждой мутации контроль (своя мера: импорт модулей); красное до ремонта 6/4 на 7ad68d2c1, на OBJECT 6/0
К-09: чисто — owner/GitHub, ленд, чужая версия, боковая работа, edit-revert, ветка/тег, live/ours/reversed/stale; С-3 evil merge в consumers — остаток, существовал до 236
К-10: чисто — rc, stdout/stderr и точные множества SHA; прямой контроль delivery_main_sha: чужой ROOT получает свой MAIN, мир без origin — rc 2
К-11: чисто — в моих воспроизведениях SHA сняты Git до вызова; батарея держит ожидания в памяти (probe.py, integration.py)
К-12: чисто — настоящие git init/merge-tree/razreshil и pinned shellcheck; двойника git нет
К-13: н/п — новых credentials и секретов нет; ls-remote только к локальным bare-origin миров и к origin клона
К-14: чисто — положительные import/owner-path, consumer/foreign-owner, cache/k01 зелёные; холодные commit-cold-a/b зелёные
К-15: чисто — 70 клеток, 30 мутаций, 59 связей подтверждены второй мерой; context 131/129
К-16: чисто — рисковый класс; adversary 3 вызова, арбитраж, остаток К-06′ принят владельцем и проверен ловцом
К-17: н/п — продуктовая модель 188 не объявлена, tooling/checks/cli.js отсутствует

## Что НЕ запускал

- `check_no_leak --snapshot` — запрещено заданием.
- Прогон батарей на merge-результате с origin/main 9189f2a0d — это CI-предполёт ленда (С-5).
- `pre_critic.sh` отдельно — входит дверью Precritic в `check_sdacha --run`.
