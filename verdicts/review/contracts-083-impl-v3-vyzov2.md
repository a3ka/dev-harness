accept
OBJECT=e0fde159b699df53765e57af1b56265dfad6b5b0
СУД: repo=dev-harness; предмет=083; фаза=реализация v3 (хотфикс scripts/check_ids.sh, SIGPIPE под pipefail); вызов=2; роль=reviewer; вызов=2/2 (политика судей reviewerCalls=2; класс кодовый); модель-план=anthropic/claude-opus-5-5; сессия=Reviewer083h; модель-факт=anthropic/claude-opus-5-5 (models_actual --bind: 2 строки `reviewer anthropic/claude-opus-5-5 allowed Reviewer083h e0fde159b699df53765e57af1b56265dfad6b5b0`); SHA=e0fde159b699df53765e57af1b56265dfad6b5b0; предыдущий=verdicts/review/contracts-083-impl-v3-vyzov1.md; исключение=нет. Независимость: автор правки — implementer (e0fde159b, cherry-pick 03650d4a0 с wip/083/implementer-ids), регрессионный кейс — architect (523023815, вне OBJECT), адверсарий Adversary083i accept fd96cfb56 на wip/083/adversary; судья — reviewer, в правке не участвовал.

## Среда и привязка

- `pwd` → `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t8a704f205/m`.
- На старте копия стояла detached на `01b4a3f07` (родитель OBJECT), не на OBJECT, вопреки предпосылке задания; `git rev-parse wip/083/reviewer` = e0fde159b…, `git switch wip/083/reviewer` rc 0 → `git rev-parse HEAD` = OBJECT. Все измерения ниже — на OBJECT.
- `git remote add origin ssh://git@github.com/a3ka/dev-harness.git` rc 0; `git fetch /home/harness/dev-harness refs/heads/wip/083/architect-ids refs/heads/wip/083/adversary refs/heads/main` rc 0 (architect-ids = 523023815, adversary = fd96cfb56).
- `export TMPDIR=$(mktemp -d) PYTHONDONTWRITEBYTECODE=1` → `/tmp/tmp.zeZpxwHdoE`. Базовая и объектная копии `scripts/` извлечены `git archive ab026251b scripts | tar -x` / `git archive HEAD scripts | tar -x` в `$TMPDIR/{base,obj}`; `diff -r $TMPDIR/obj/scripts scripts` → 0 строк.

## (а) Объём, автор, зона, атомарность

- База. `git log --format='%H %P' -1 e0fde159b` → родитель `01b4a3f073da…`, и `git merge-base --is-ancestor ab026251b e0fde159b` → rc 1: `ab026251b` НЕ предок OBJECT. `01b4a3f07` = `ab026251b^1` (main до слияния PR #1793). Поэтому `git diff --name-only ab026251b OBJECT` даёт три файла: `ROADMAP.md`, `registry/plan.tsv`, `scripts/check_ids.sh` — первые два суть обратная дельта владельческого `f85bdd49c` (`git diff ab026251b^1 ab026251b --stat` → 2 files, +4), а не правка implementer. Собственная дельта коммита: `git diff --name-only HEAD^ HEAD` → ровно `scripts/check_ids.sh`, `--stat` +11/−2. `git merge-tree --write-tree ab026251b HEAD` rc 0 (конфликтов при слиянии в текущий main нет). Не находка implementer; расхождение формулировки задания («main ab026251b + один коммит») с фактом — к сведению оркестратора.
- Автор/коммитер: `implementer <implementer@dev-harness.local>` / `implementer <implementer@dev-harness.local>` — совпадают.
- Зона: `git show frozen/contracts/083/3^{commit}:contracts/083-ci-a-parallelnye-dzhoby-generator-shagov.md | grep -n ЗОНА` → строка 403 `ЗОНА implementer: … scripts/check_ids.sh …`. В зоне.
- Атомарность: один коммит, сообщение ссылается на предмет («implementer 083: check_ids — …»).
- Дельта — один hunk `@@ -344,8 +344,17 @@ resolve_contract_ref()`; прочий код `check_ids.sh` не тронут.

## (б) Корректность production-дельты

Было: `if git … for-each-ref … refs/tags/id/CONTRACT/ 2>/dev/null | grep -qx "$p"; then`. Стало: `local tags` / `local tags_rc=0` отдельными строками; `tags="$(git … for-each-ref …)" || tags_rc=$?`; `if [ "$tags_rc" -eq 0 ] && grep -qx "$p" <<<"$tags"; then return 0`.

Разбор:
- Причина дефекта устранена: grep читает уже снятый текст, писателя на другом конце pipe нет — SIGPIPE не возникает.
- `local` отдельно от присваивания — rc подстановки не маскируется `local`; `|| tags_rc=$?` гасит `set -e` и сохраняет rc.
- Отказ for-each-ref (rc≠0) → тег не засчитывается даже при частичном совпадении в выводе → переход к `contracts/<NNN>-*.md` — та же семантика, что у прежнего конвейера под pipefail (rc≠0 конвейера → «не нашли»). Fail-closed сохранён.
- Пустой вывод: here-string даёт одну пустую строку, `-x` с непустым `$p` не совпадает → отказ. `set -u`: `tags` объявлена и присвоена (пустой строкой) — unbound нет.
- Here-string добавляет завершающий `\n` — на построчное `-x` не влияет.
- Ведущие нули: `n` в вызывающем коде (`scripts/check_ids.sh:433`) приходит из `parse_artifact_basename` (`scripts/next_id.sh:153`, `$((10#…))`) — уже десятичный; форма `printf '%03d'` не менялась.

Своя мера — юнит-проба `.scratch-083h/unit.sh` (в коммит не входит): извлекает `resolve_contract_ref` из проверяемого файла `sed -n '/^resolve_contract_ref() {$/,/^}$/p'`, вызывает под `set -euo pipefail` с git-двойником-функцией. `for v in base obj; do bash .scratch-083h/unit.sh $TMPDIR/$v/scripts/check_ids.sh; done` rc 0/0:

```
== base
big_slow_hit                 n=86 rc=1 want=0 MISMATCH
big_slow_miss                n=999 rc=1 want=1 PASS
fail_rc128_no_file           n=86 rc=1 want=1 PASS
rc141_no_file                n=86 rc=1 want=1 PASS
empty_out                    n=86 rc=1 want=1 PASS
superstring_no_x             n=86 rc=1 want=1 PASS
fail_rc128_with_file         n=86 rc=0 want=0 PASS
empty_with_file              n=86 rc=0 want=0 PASS
empty_other_file             n=87 rc=1 want=1 PASS
== obj
big_slow_hit                 n=86 rc=0 want=0 PASS
big_slow_miss                n=999 rc=1 want=1 PASS
fail_rc128_no_file           n=86 rc=1 want=1 PASS
rc141_no_file                n=86 rc=1 want=1 PASS
empty_out                    n=86 rc=1 want=1 PASS
superstring_no_x             n=86 rc=1 want=1 PASS
fail_rc128_with_file         n=86 rc=0 want=0 PASS
empty_with_file              n=86 rc=0 want=0 PASS
empty_other_file             n=87 rc=1 want=1 PASS
```

(`big_slow` — 300 тегов, пауза после 200-го; `superstring` — `id/CONTRACT/0860`, `xid/CONTRACT/086`, `id/CONTRACT/086x`.) База красна ровно на дефекте, OBJECT зелён; остальные 8 плеч совпадают — семантика отказа не изменилась. Первый прогон пробы дал ложный MISMATCH на обеих версиях из-за ошибки двойника (последняя команда цикла `[ … ] && sleep` возвращала 1) — двойник исправлен (`return 0`), результат выше — после исправления.

## (в) Красное предъявлено — кейс architect

`git show 523023815:fixtures/check_ids/case_contract_ref_sigpipe.sh | tee $TMPDIR/case.sh` (76 строк); запуск по шапке `WORK=$(mktemp -d) BARRIER=$TMPDIR/<v>/scripts/check_ids.sh bash $TMPDIR/case.sh`:

- base (`ab026251b:scripts/check_ids.sh`): rc 1 — `FAIL контракт-ссылка 86 не разрешается (нет id/CONTRACT/86 и нет contracts/86-*.md): verdicts/arbitration/086-test.md`, `fixture: existing contract tag 086 must resolve (expected rc 0, got 1)`.
- OBJECT: rc 0 — `ok номера уникальны и согласованы с регистром выдачи`, затем второе плечо `FAIL контракт-ссылка 999 не разрешается …: verdicts/arbitration/999-x.md` (ожидаемый красный отсутствующего контракта).

## (г) Регрессия

- `reslop t -- bash scripts/verify_antiplacebo.sh --scope check_ids` → `exit: 0`; `барьеров: 1 · фикстур: 11 · предъявлено красным повторным прогоном: 11`; все 11 `ok … зелёный контроль есть, повторный прогон красный кодом 1` (case_4cifry_otkaz, case_arbitration_contract_ref_ok, case_dubl_mezhdu_vetkami, case_duplicate, case_format_3cifry, case_kirillitsa_ok, case_kontrakt_dubl, case_nomer_vne_istorii, case_podkatalog, case_rol_vne_grammatiki, case_shallow_bez_tegov). Кейса architect в OBJECT нет — 11, как и ожидалось. Скрипт сам помечает `SCOPED … не для приёмки`.
- `bash scripts/check_ids.sh` rc 0: `ok номера уникальны и согласованы с регистром выдачи`.
- shellcheck 0.11.0 (`/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck --version` → `version: 0.11.0`), `-f gcc check_ids.sh` в `$TMPDIR/base/scripts` и `$TMPDIR/obj/scripts`, позиции срезаны, отсортировано: rc 1 у обеих версий, по 12 находок, наборы идентичны (`diff` отличается только строкой-меткой rc): SC1091×2, SC2329×3, SC2269×1, SC2034×6 (INCR_CACHE, INCR_GIT_ROOT, INCR_HEAD, INCR_N, INCR_NAME, NEXT_ID_LIB). Новых нет.

## (д) Проверки не переписаны под код

Коммит меняет только `scripts/check_ids.sh`; фикстуры `fixtures/check_ids/*` и раннер не тронуты (`git diff --name-only HEAD^ HEAD`).

## (е) .review

`ls .review | grep 083` → `2026-11-27-0831.md`, frontmatter `status: done`. Открытых ready/partial по 083 нет.

## (ж) Находки

Блокирующих нет. `.review/` не заводится. Остатки (не блок):

- ОСТАТОК-1 (полнота кейса architect, testFinding=residual): мутант `grep -qx` → `grep -q` в `resolve_contract_ref` кейсом `case_contract_ref_sigpipe.sh` не ловится. Своя мера: `sed 's/grep -qx "$p" <<<"$tags"/grep -q "$p" <<<"$tags"/' scripts/check_ids.sh | tee $TMPDIR/mut/scripts/check_ids.sh` (строка 357), кейс на мутанте → rc 0; моя юнит-проба на мутанте → `superstring_no_x n=86 rc=0 want=1 MISMATCH`. Production-код честен (`-qx` на месте; поведение подтверждено (б)). Совпадает с К-09 вердикта Adversary083i (`git show fd96cfb56:verdicts/adversary/contracts-083-impl-v3-vyzov1.md`). Ловец — architect (плечо «надстрока тега не разрешает»: `id/CONTRACT/0860` / `id/CONTRACT/086-x` при отсутствии 086) в очередь architect.
- ОСТАТОК-2 (тот же шаблон вне правки): `scripts/check_ceilings.sh:78-79` — `git for-each-ref "refs/tags/frozen/contracts/$nnn/" 2>/dev/null | grep -q .` под `set -uo pipefail` (`:19`). Ветка достигается только при отсутствии `frozen/contracts/$nnn/1`; ложный отказ направлен в «не заморожено → судить как черновик» (ложный красный, не ложный зелёный); для >4096 байт нужно порядка 50 версий одного номера (строка вывода ~80 байт). Достижимое состояние не предъявлено. Ловец — architect/implementer той же формы правкой при следующем касании `check_ceilings.sh`.
- `scripts/check_ids.sh:362-364` `find … -print -quit | grep -q .` — не более одной строки вывода, SIGPIPE-окна нет; не остаток.
- Наблюдение по процессу (не к OBJECT): вердикт Adversary083i записан правкой существующего файла `verdicts/adversary/contracts-083-impl-v3-vyzov1.md` (−49/+26 на fd96cfb56), а не новым файлом вызова — прежний вердикт Adversary083f по `1bef0616d` на ветке wip/083/adversary перезаписан. К оркестратору.

## Остатки контракта (НЕ ЗАЩИЩАЕТ с ловцом reviewer)

- ОСТАТОК: НЕ-ЗАЩИЩАЕТ-1 (строка 187: подмена носителя actions/cache валидным sha-предком) — не укусил: дифф не трогает кеш-шаги `ci.yml`, `scripts/lib_incr.sh`, `*.sha`.
- ОСТАТОК: НЕ-ЗАЩИЩАЕТ-3 (строка 189: выбор граничного прогона А3) — не укусил: `timing_083.sh`/окно А3 не тронуты.
- НЕ-ЗАЩИЩАЕТ-2 (гонка push) и -4 (компрометация `lib_incr.sh`/кеш-файла) — вне диффа (`resolve_contract_ref` их не касается).

## Норма 050 (паразитная сложность)

Новых артефактов: 0 скриптов/флагов/env/файлов состояния/ветвей барьера; одна функция переписана, введены две локальные переменные. (1) Свойство — контракт-ссылка ARBITRATION разрешается по `id/CONTRACT/NNN` без ложного отказа под `pipefail`; (2) состояние — `tags`/`tags_rc`, локальны, видны в коде; (3) правка того же свойства — 1 файл, число не выросло; (4) интерфейс функции не изменился (аргумент `n`, rc 0/1); (5) потребитель — `check:ids` в CI (l6 через `check:gitw-predpolet-family-selftest`), логика не дублирует существующую. ESSENTIAL: более простая форма (`grep -qx` с конвейером) и есть дефект; `git rev-parse --verify` по одному тегу была бы короче, но меняет форму источника (отказ for-each-ref → иначе трактуется) — совет не выносится, текущая форма проходит те же строки.

## Сверки

- СВЕРКА-АРХИТЕКТУРЫ: н/п. Строки `АРХИТЕКТУРА:` в контракте 083 нет (`grep -c '^АРХИТЕКТУРА:'` → 0); размещение/зависимости/писатели/операции/`bindings.json` в диффе не затронуты; долг не расширен; диффа модели нет; `tooling/checks/cli.js` отсутствует (`ls` → No such file) — находок к заведению нет.
- СВЕРКА-СТАНДАРТОВ: н/п. `grep -c -E 'docs/ARCHITECTURE.md|docs/CODING-STANDARDS.md' AGENTS.md` → 0.
- Режим проекта 996: sourceCanon не объявлен. Мобильного экрана нет.
- ПРОВОДКА (038): новых каналов дельта не вводит; потребитель `check:ids` существующий.

## Не проверено (NOT_RUN)

- CI на OBJECT (l6, PR #1794/#1796/#1797/#1798) — не прогонялся и не читался; push запрещён заданием. Детерминированность красного CI на базе принята из задания, не воспроизведена.
- Нагрузочный `orch/sigpipe-test.sh` — не запускался (по заданию не нужен); SIGPIPE воспроизведён детерминированно паузой (кейс architect, юнит-проба).
- Полная батарея `verify_antiplacebo.sh` без `--scope` и полный CI-набор — не запускались.
- Мутант `-q` против 11 фикстур батареи `check_ids` — не запускался (оценён только против кейса architect и своей пробы).
- Реальный отказ for-each-ref (повреждённый репозиторий, git вне PATH) — смоделирован двойником rc 128/141, не настоящим git.
