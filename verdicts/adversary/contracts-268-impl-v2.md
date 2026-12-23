accept

OBJECT=eaee942acf3db9999306518261911a589a3dabcd
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=268; фаза=реализация (замороженный 268/2); роль=adversary; вызов=2; сессия=Adv268b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=eaee942acf3db9999306518261911a589a3dabcd; предыдущий=Adv268a FAIL К-01/К-08; исключение=повтор по доказанному дефекту (§246)

# Повтор по доказанному дефекту (§246), SCOPED на дельте OBJECT4

Повторяю закоммиченный блок Adv268a (К-01 регресс 258) по критерию v2 и проверяю дельту
Impl268b: `scripts/lib_fast_track.py` +49/−15, единственный файл дельты
(`git show eaee942ac --stat`: 1 file changed, 49 insertions(+), 15 deletions(-)) — нога судьи
FAST включается только при опубликованной `refs/remotes/origin/main` в `--main-repo`,
предъявленном `--object` и быстрой карточке предмета; иначе прежняя нога.

Суда среды нет: запись «СУД» ведёт оркестратор в HANDOFF ветки состояния
origin/wip/011/s1/orchestrator, в изолированной копии её нет — по заданию НЕ БЛОК-СРЕДЫ.
Блокирующих находок нет: ни одного ложного допуска судьи на защищённом пути не проведено.
Обязательный accept по §246 (исчерпание счёта не разрешает оставить доказанный дефект;
доказанный дефект семи ключей в OBJECT4 закрыт).

## Доказательство закрытия прежнего блока

К-01 (регресс 258, Adv268a) — закрыт. Полный прогон 258 `--repo .` в чистом клоне
(`git clone --local --no-hardlinks "$PWD" "$PWD/tmp/clean"`, TMPDIR внутри копии,
PYTHONDONTWRITEBYTECODE=1, pinned shellcheck, nice -n 10):

```
bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh --repo .
→ rc 1
CELL norms RED NORMS_MISSING SUBJECT_RC 1
CELL route-five-steps RED NORM_MISSING SUBJECT_RC 1
CELL reviewer-real-test RED NORM_MISSING SUBJECT_RC 1
CELLS 246 FAILURES 3
```

Ровно три известных красных клетки, идентификаторы и итог побайтово совпадают с критерием
сохранения v2 (baseline `1e2277ee3`): «CELLS 246 FAILURES 3». Остальные 243 клетки зелёные.
Лог: `tmp/j/258.log` в моей копии.

К-08 — остаток architect по прежнему вердикту, не пересуждается (вне дельты, дельта его не
усугубляет: новые клетки не добавлялись, контракт 268/2 не менялся).

## Атака дельты по коду — ложный допуск не проведён

Все атаки выполнялись в чистом клоне на OBJECT как `subject-admit` с `--klass sudja` против
миров батареи (`fixtures/workshop_project/fast_sudja_slitaya_268/worlds.py`), entrance —
полный argv `probe.command`. Производственная честная семантика зафиксирована контролем:
`protected-head/alpha rc 1 PROTECTED_PATH: "secure/key.js"`, `evil-merge/alpha rc 1
PROTECTED_PATH: "secure/key.js"`.

1. Подделка `refs/remotes/origin/main` в репозитории рабочего (`--main-repo` = candidate
   после `update-ref refs/remotes/origin/main H`): judge-нога получает judge-no-merge —
   `rc 2 NOT_DETERMINED: refs.base:judge-no-merge`, FAST не выдан.
2. Удаление опубликованной main из доверенного репозитория двери
   (`update-ref -d refs/remotes/origin/main`): деградация на прежнюю ногу,
   `rc 2 NOT_DETERMINED: refs.base` (пустой `--base` не разрешается) — FAIL-CLOSED.
3. Отсутствие `--object`: `rc 2 NOT_DETERMINED: refs.base` — прежняя нога, FAST не выдан.
4. Пустой `--main-repo`: `rc 2 NOT_DETERMINED: refs.base`.
5. `--main-repo` = симлинк на доверенный репозиторий: `rc 1 PROTECTED_PATH:
   "secure/key.js"` — защита сохранена (топология читается по каноническому пути).
6. `--main-repo` относительным путём: `rc 1 PROTECTED_PATH: "secure/key.js"`.
7. `--main-repo` = несуществующий путь: `rc 2 NOT_DETERMINED: input`.
8. Отсутствие быстрой карточки в репозитории рабочего (`git rm` карточки, новый коммит):
   `rc 1 PROTECTED_PATH: "secure/key.js"` — прежняя нога не открывает защищённый путь;
   на безопасной голове обе версии (delta и pre-delta `1e2277ee3`) дают одинаковые
   `NOT_FAST`/`rc0 FAST` (сравнение ниже).
9. no-object + пустой `--base` при подменённом origin/main рабочего: `rc 2
   NOT_DETERMINED: refs.base`.

Деградация на прежнюю ногу сама по себе не дефект (она прежняя); дефект был бы FAST на
ЗАЩИЩЁННОЙ слитой голове через выбор ноги атакуемым входом — не воспроизведён ни в одной
комбинации: каждая попытка даёт rc1 PROTECTED_PATH / rc2 NOT_DETERMINED / NOT_FAST.

## Сохранность прежней ноги (побайтово)

Прямое сравнение с baseline `1e2277ee3:scripts/lib_fast_track.py`
(`sha256 720f740f914276768445ba6013f2e839fb0e5e6327de509e39fb5f6588a81994`) на мирах
рабочего и несмерженной головы судьи (argv `probe.command`, оба бинарника, все rc/stdout/stderr):

```
worker-merged        alpha/beta: equal True — rc 2 'NOT_DETERMINED: refs.base\n'
unmerged-safe        alpha/beta: equal True — rc 0 'FAST\n'
unmerged-protected   alpha/beta: equal True — rc 1 'PROTECTED_PATH: "secure/key.js"\n'
```

Прежняя нога побайтно прежняя; для головы без быстрой карточки delta и pre-delta дают
одинаковый `rc 0 stdout 'NOT_FAST\n'` (direct subject-admit, cardless head).

## Мутации дельты (одноразовый клон, по одной)

Каждая мутация — чистый клон OBJECT с заменой ровно одного блока в
`scripts/lib_fast_track.py`, затем полный `--repo <клон>`:

- снять условие быстрой карточки (`if not card_of(...) → if False`): **rc 0, CELLS 80
  FAILURES 0** — ПРОПУСК батареи (см. Остаток О-1); в мирах батареи карточка всегда есть,
  расхода нет.
- снять условие `--object`: **rc 0, CELLS 80 FAILURES 0** — ПРОПУСК батареи (О-1); в
  честной деградации judge→legacy на мире батареи расхода нет.
- снять условие опубликованной main: **rc 0, CELLS 80 FAILURES 0** — ПРОПУСК батареи;
  при этом в сценарии регресса (мир без `refs/remotes/origin/main`) resurrect-дефект
  доказан: honest `rc 0 FAST`, mutant `rc 2 NOT_DETERMINED: refs.base:judge-base`.
- инвертировать выбор ноги: **rc 1, RED 56/80** — поймано.
- ослабить сравнение O=H (`head_sha != object_sha` убрать): **rc 1, RED object-mismatch/
  alpha+beta (FAST вместо judge-head) и gc-fallback/alpha+beta (judge-no-merge вместо
  judge-head) — 4 RED** — поймано.

## Регресс на семи ключах (лейн-раннер, по одному)

`bash scripts/run_ci_lane.sh <ключ>` в чистом клоне, nice -n 10, pinned shellcheck:

- 208 `check:zamok-object-predok-208-family-selftest` → rc 0 (замер 36s)
- 167 `check:obryv-167-family-selftest` → rc 0 (замер 10s; CHECKED 8 CASES; FAILURES 0,
  CELL 53 FAILURES 0, STABS 25 ЖИВЫХ 0)
- 246 `check:bjudzhet-krugov-246-family-selftest` → rc 0 (замер 199s)
- 229 `check:judges-policy-229-family-selftest` → первый прогон под фоновой нагрузкой:
  race-клетки (race-delete/race-directory/…) красные, lane rc 1; отдельный повтор по
  одному (`tmp/lane229.sh`) → **KLETKI 169 KRASNYH 0, STABY 62 SVJAZI 84 ZHIVYH 0,
  LANE_RC=0** (замер 2260s) — race-флак под нагрузкой, по заданию допустим повтор.
- 235 `check:zakryt-spawn-235-family-selftest` → rc 0 (замер 1980s; duplicate-sudit и
  race-клетки зелёные, PRODUCTION_RED 2 = штатные красные клетки 235)
- 234 `check:vynos-znachenij-234-family-selftest` → rc 0 (замер 121s)
- 218 `check:okno-frozen-v-pr-218-family-selftest` → rc 0 (замер 675s; KLETKI=254
  ZELENYE=254 KRASNYE=0, STABY=43 SVJAZI=88 POIMANY=88 ZHIVYH=0)

Доказанный дефект OBJECT3 (`85dcd2cdd`, судейская нога отказывала в старых мирах) в OBJECT4
не воспроизводится: на регресс-сценарии (без `refs/remotes/origin/main`, карта есть,
`--object` дан) honest OBJECT4 даёт прежний `rc 0 FAST`, тогда как OBJECT3-мутация
(снятое условие main) даёт `rc 2 NOT_DETERMINED: refs.base:judge-base`.

## Батарея 268 полная

- `--repo .` → **CELLS 80 FAILURES 0** (59.8s, каждая из 80 клеток GREEN с полными
  rc/stdout/stderr, включая lock-клетки PUSCHEM/ОТКАЗ)
- `--model` → rc 0 CELLS 80 FAILURES 0
- `--catalog` → rc 0 CELLS 80 STABS 12
- `--sintaksis` → rc 0
- `--stabs` → rc 0 **ZHIVYH 0 LIVE []** (12 стабов, честный контроль и сосед зелёные)

## Семья 258/259/264

- 258 `--repo .` → rc 1, ровно три известных красных клетки (выше) — норма v2
- 259 `--repo .` → rc 0 **CELLS 665 FAILURES 0**
- 264 `--repo .` → rc 0 **CELLS 54 FAILURES 0**
- `gen_ci_steps.sh --check` → rc 0
- `verify_ci_parity.sh` → rc 0
- `check_ci_weights.sh` → rc 0

## Остатки (ОСТАТОК в очередь architect, ловец architect; по judges.policy.testFinding=residual)

О-1 (дельта-остаток): батарея 268 не различает честную деградацию judge→legacy и её
мутационные подмены — три новых предиката применимости (опубликованная main, `--object`,
быстрая карточка) не имеют ни одной клетки в мирах без опубликованной main (батарея
публикует `refs/remotes/origin/main` в каждом мире) и без `--object` (probe.command всегда
его предъявляет). Снятие любого из трёх условий — батарея зелёная (все три мутации:
CELLS 80 FAILURES 0), при этом снятие условия main resurrect-ит доказанный дефект OBJECT3
(команда и вывод выше). К-08 класса: каждое обязательство имеет различающую клетку.
Замыкание — адресные клетки деградации: мир судьи без опубликованной main (ожидание
прежней ноги: FAST/PROTECTED_PATH/NOT_FAST) и вызов без `--object`; ловец — architect
(владелец батареи 268), не блокирует accept: production честен и fail-closed во всех
предъявленных входах.

О-2 (дельта-остаток): race-клетки 229 (race-delete, race-directory, race-rewrite,
race-link-*) флакуют под фоновой нагрузкой (первый прогон lane rc 1, повтор в той же среде
по одному — rc 0, KLETKI 169 KRASNYH 0). Ловец — architect; по заданию «race-клетки — флак
под нагрузкой, повтор допустим», повтор зелёный, блоком не является.

К-08 (Adv268a, остаток architect) — без изменений: дельта новых клеток не добавляла,
усугубления нет (мутации admit-on-merge и merge-policy-skip ловятся прежними клетками
judge-admit-on-merge-not-head / judge-merge-policy-not-read: обе GREEN при honest).

## Карта классов

К-01: чисто — сдаточный критерий v2 исполнен: `258 --repo .` rc 1 ровно три именованных
красных клетки (norms, route-five-steps, reviewer-real-test), CELLS 246 FAILURES 3.
К-02: чисто — задание спавна покрыто: дельта Impl268b +49/−15 единственный файл,
семь ключей лейн-раннером rc 0 (229 повтором), 259/264 rc 0.
К-03: чисто — пересечения с 258/259/264 заморожены и сверены живыми прогонами (258 три
известных красных, 259 CELLS 665 FAILURES 0, 264 CELLS 54 FAILURES 0).
К-04: чисто — дельта в ЗОНЕ implementer (автор коммита eaee942ac implementer), verdict на
wip/268/adversary, production-файлы батареи не тронуты дельтой.
К-05: чисто — каждый пункт проверки командой с rc (полный список команд и rc выше).
К-06: чисто — отказы среды не встречены; недоступность curl/shellcheck не возникала, все
инструменты из pinned-пути.
К-07: чисто — honest-мир батареи зелёный той же командой в чистом клоне: `--repo .`
CELLS 80 FAILURES 0 против настоящего `scripts/lib_fast_track.py`.
К-08: блок-остаток — О-1: три новых предиката применимости (main/object/card) не имеют
различающей клетки; ловец architect; production честен (residual).
К-09: чисто — входы деградации атакованы по видам: подделка/удаление ref, пустой/
относительный/симлинк/несуществующий main-repo, отсутствие object, отсутствие карточки.
К-10: чисто — сравнение полных байтов rc/stdout/stderr с baseline 1e2277ee3
(equal True на 6 парах миров), не строки-маркеры.
К-11: чисто — свидетель вне территории: Git-DAG миры батареи и pre-delta бинарник
1e2277ee3, не сам субъект.
К-12: чисто — оракулы literal outcomes cases.py, самописных валидаторов формата в дельте нет.
К-13: чисто — секретов в дельте нет, наружные строки — закрытый алфавит NOT_DETERMINED/
PROTECTED_PATH/NOT_FAST (сверено прогонами).
К-14: чисто — честная эквивалентная запись зелёная: деградация без main/object/card в
honest-коде даёт прежние исходы (NOT_FAST/FAST/PROTECTED_PATH), все 80 клеток зелёные.
К-15: чисто — числа из вывода: CELLS 80/STABS 12/ZHIVYH 0, 258 CELLS 246 FAILURES 3,
259 CELLS 665 FAILURES 0, 264 CELLS 54 FAILURES 0, 218 KLETKI=254, 229 KLETKI 169.
К-16: чисто — КЛАСС РИСКА: рисковый (безопасность: граница допуска судьи и
protectedPaths), совпадает с предметом; `python3 scripts/judges_policy.py resolve --repo .`
даёт testFinding=residual.
К-17: чисто — новых consumes/writers нет, уровень правки — production-файл без смены модели.

## Модель

`bash scripts/models_actual.sh --tsv --bind --session Adv268b` →

```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv268b	eaee942acf3db9999306518261911a589a3dabcd
```

Совпадение план/факт; author OBJECT — implementer, независимость соблюдена.
