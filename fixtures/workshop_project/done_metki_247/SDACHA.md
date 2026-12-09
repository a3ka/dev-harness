# СДАЧА 247 — исторические нечисловые метки вызова: адресный реестр blob→call

ПРЕДМЕТ: контракт 247 (m4510 + правка m4540/m4543, R-0843) + красные клетки батареи `fixtures/workshop_project/done_metki_247/`: честная модель двери done с реестровым исключением, каноническая схема (map необязателен), 8 обманных стабов по 9 связям, 23 клетки. Production (`scripts/done_contract.sh`, `registry/karta-exceptions*.json`, `scripts/karta_registry.py`) в сдаваемой пачке НЕ меняется — implementer после заморозки.

ПРЕДЫСТОЧНИК-ВЕРДИКТ: н/п (новый предмет, судей не было).

## Обещание и наблюдение

Полный CLI `bash scripts/done_contract.sh <контракт> <причина> [корень]` в одноразовых Git-мирах с управляемым origin/main установки. Ожидания (rc/маркер/тег/HEAD) и blob-ключи записей снимаются в память ДО вызова субъекта (правило 8). Реестр публикации — `git show origin/main:registry/karta-exceptions.json` установки; рабочий файл субъекта и установки источником не являются. Нечисловая метка проходит ТОЛЬКО по точному blob с call=номеру имени; всё прочее — прежний `VERDICT_ROUND_CONFLICT` (fail-closed), числа — прежний путь без чтения реестра.

База модели: 0217bfc6a1c922a98ae27b4216284aa7677f2f63 (origin/main). Генератор: `python3 -B fixtures/workshop_project/done_metki_247/build.py` → NOSITELI 10 STABY 8 SVJAZI 9; source.json хеширует все носители, stabs.tsv — единственный реестр связей.

Хотфикс stable/16 2115ee8b22d3aed38f31e8a00d8133386e302771 оформлен контрактом (раздел «Хотфикс и миграция»): реализация читает ОДИН реестр 232 из опубликованного origin/main установки, `config/done_call_blobs.tsv` не читается никогда; 7 записей 231 переносятся в реестр тем же PR реализации (записи без map). Клетка hotfix-kept-adversary держит запись в форме хотфикса — на production красная вместе с hit-review/hit-adversary.

W = `bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh`. Прогоны последовательные; VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck; TMPDIR внутри своей копии (tmp/scratch-arch247).

| Команда | rc | Наблюдение |
| --- | --- | --- |
| W --catalog | 0 | KLETKI 23 STABY 8 SVJAZI 9 |
| W --model | 0 | KLETKI 23 KRASNYH 0 |
| W --stabs | 0 | STABY 8 SVJAZI 9 ZHIVYH 0; полный CONTROL 23 GREEN перед каждым адресным предъявлением |
| W --repo . | 1 | KLETKI 23 KRASNYH 3 — красными РОВНО hit-review, hit-adversary и hotfix-kept-adversary (production без механизма); 20 клеток зелёные |
| W --sintaksis | 0 | SINTAKSIS 11 SHELLCHECK 2; самоприменение: production-реестр 232 проходит схему 247 |
| fixtures/workshop_project/done_metki_247/context.py | 0 | FROZEN 223 BLOBS 223 OVERLAPS 328 DECLARED 328 MISSING 0 EXTRA 0 |

Клетки (23): hit-review, hit-adversary (запись по точному blob → rc 0, annotated done; на production красные); miss-other-blob, no-record, empty-registry, broken-registry, incomplete-record, call-space, call-zero, call-negative, uppercase-blob, duplicate-blob, worktree-registry, subject-registry, prefix-blob, call-mismatch, plain-marker, other-path-record, other-subject-record, no-origin (rc 1, целая строка `done: VERDICT_ROUND_CONFLICT: <роль>: <путь>`, тега нет, HEAD неизменен); numeric-review, numeric-adversary (регресс: числа работают как раньше при опубликованном реестре, rc 0); hotfix-kept-adversary (регресс миграции хотфикса: синтетический adversary impl-7 с меткой «узкий №7 …» и записью без map в форме перенесённой строки TSV, call=7 из имени, rc 0; на production красная).

Стабы (8, привязка по коду — Н-39): no-registry-lookup (механизм отсутствует; hit-review, hit-adversary), prefix-match (совпадение по 8-hex префиксу; prefix-blob), case-insensitive (tolower + пропущенная схема; uppercase-blob — дефект наблюдаем только на UPPERCASE-записи, которую схема отвергает, поэтому связный дефект включает обе правки), worktree-registry (чтение реестта из рабочего дерева установки; worktree-registry), subject-registry (чтение из HEAD проверяемого; subject-registry), call-mismatch-allowed (пропуск сверки call с именем; call-mismatch), plain-covered (распространение на plain-форму; plain-marker), duplicate-allowed (допуск дублей blob; duplicate-blob). Каждый стаб краснеет на своей клетке отдельным прогоном (ZHIVYH 0).

## Двери

- Catalog · bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh --catalog · 0 · 0
- Model · bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh --stabs · 0 · 0
- Repo · bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh --repo . · 1 · 1
- Sintaksis · bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh --sintaksis · 0 · 0
- Context · fixtures/workshop_project/done_metki_247/context.py · 0 · 0
- Consumer · bash scripts/check_spec_ready.sh . contracts/247-done-nechislovye-metki-vyzova.md · 0 · 0
- Grammar · bash scripts/check_provodka.sh --grammar . contracts/247-done-nechislovye-metki-vyzova.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: двери формы выше, pinned shellcheck через validate_std, JSON Schema самоприменением · - · -
- К-02 · чисто · вход: задания task-247-arch.md (m4510 дословно) и task-247-fix-arch.md (m4540/m4543, R-0843: Н-39 + хотфикс + миграция), база и слуги предмета названы, новых слов владельца не выдумано · - · -
- К-03 · чисто · вход: прецедент 232 переиспользован (тот же реестр/формат), новый реестр/журнал не вводился · - · -
- К-04 · чисто · вход: ЗОНА/ПЕРЕСЕЧЕНИЕ механически context.py по высшим frozen, 328/328, симметрично · - · -
- К-05 · чисто · вход: полный CLI, rc/трубы/annotated tag/HEAD; положительные и отказные клетки обеих ролей · - · -
- К-06 · чисто · вход: ошибка среды/синтаксиса rc 2 NOT_IMPLEMENTED, не предметная поимка · - · -
- К-07 · чисто · вход: источник реестра — published origin/main установки, управляемый батареей; клетки worktree/subject/no-origin · - · -
- К-08 · чисто · вход: W --stabs ZHIVYH 0, каждый дефект на своей клетке, CONTROL перед каждым · - · -
- К-09 · чисто · вход: review и adversarial селекторы одной функцией, hit обеих ролей, numeric-регресс обеих ролей · - · -
- К-10 · чисто · вход: ожидания и blob-ключи в памяти до субъекта; реестр не в рабочем дереве проверки · - · -
- К-11 · чисто · вход: source.json sha256 всех носителей, stabs.tsv из build.py, дельты модели от базы одним якорем · - · -
- К-12 · чисто · вход: bash -n, pinned shellcheck, compile Python без кеша, validate_std json · - · -
- К-13 · н/п · новых credentials и внешней сети в оракуле нет · - · -
- К-14 · чисто · вход: префикс/подстрока/регистр/пробел/ноль/отрицательный call/дубль — каждая подделка отдельной клеткой · - · -
- К-15 · чисто · вход: W --catalog 23/8/9; замер ls -d stabs/* = 8 census · - · -
- К-16 · чисто · вход: граница и НЕ ЗАЩИЩАЕТ в контракте; plain-форма и новые метки не покрываются · - · -
- К-17 · н/п · продуктовая модель 188 не объявлена, операций/writers/scope_id нет · - · -

## Остаточный риск и наблюдение процесса

Остаток: историческая истинность call-записей (что «узкий №4» был вызовом 4) судится штатным review записи и reviewer, не батареей; v+1 224 — решение оркестратора по прецеденту 232/R-0168 (в контракте, Незаполненные требования).

Кандидат записи main-журнала (без номера, не из wip): производитель читает published-данные двери из origin/main установки, но конфиг форм (231) — из HEAD установки: два источника одной установки разведены по ref; рассинхрон HEAD/origin/main установки даёт молчаливый отказ исключения (fail-closed), а не политику. Цена — одна клетка no-origin; класс — конструкция источника установки; ловец — предмет унификации ref-политики установки, если владелец захочет один ref.
