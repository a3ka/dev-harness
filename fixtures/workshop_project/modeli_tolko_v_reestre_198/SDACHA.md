# СДАЧА 198 — ремонт Crit198d (К-09, К-03, literal-сосед)

Обещание и наблюдение: сам барьер на конформном односемейном реестре
возвращает именованный N/A с непустой причиной и собственным счётчиком,
не ложную красноту и не молчаливое зелёное. При доступном другом семействе
положительная клетка остаётся различающей. Эквивалентные alias/literal
сохраняют результат; literal не превращается в @literal. Р1–Р4,
замороженные интерфейсы 104/173/186/222 и граница риска не меняются.
Привязки стабов к входам находятся только в исполняемом STAB_BIND.

Существующее: foreign_of, na_reestr и клетка door_foreign_from_registry
в probe.py; режимы --model/--stabs/--repo и матрица четырёх Git-миров.
Новые регрессии исполняют настоящую клетку в дочернем Python-процессе и
судят rc, stdout, stderr, FAILED и NAREESTR. Ожидания заданы до субъекта;
контроль не перечитывает изменённый субъектом реестр как оракул.
Новый самописный код — клетка: снятие/граница ослабили бы обязательство
самого стража, стандартного валидатора семантики N/A нет; запуск настоящей
клетки и сравнение наблюдения предпочтены второй реализации селектора.

## Свидетельства исправительного круга

Чистое окружение: env -i, PATH станции, HOME=$PWD/tmp/h,
TMPDIR=$PWD/tmp/t, LANG=C.UTF-8,
VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck,
SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=2700; тяжёлые прогоны — соло.

ДО: собственное воспроизведение Crit198d на одноразовом клоне:
  одно семейство models, все tiers model/fallback → это семейство;
  --model → CELLS=30 FAILURES=1, NA-РЕЕСТР=6, rc 1.
Новые регрессии ДО ремонта: две клетки, три красных предъявления
  (односемейные alias/literal и многосемейный literal), rc 1.
ПОСЛЕ: тот же односемейный вход → CELLS=32 FAILURES=0,
  NA-РЕЕСТР=8, rc 0; исходный реестр с literal вместо alias критика →
  CELLS=32 FAILURES=0, NA-РЕЕСТР=0, rc 0. Toy-переименование сохраняет
  эквивалентность literal с соответствующим семейством; соседние клетки
  строят свою alias-перестановку явно, не используют literal как ключ models.
Живое дерево: --model → CELLS=32 FAILURES=0, NA-РЕЕСТР=0;
  --stabs → STABS=21 CAUGHT=21 (живых 0); --repo . →
  REPO_CELLS=12 FAILURES=0, NA-РЕЕСТР=0; каждый rc 0.
Положительная клетка с доступным другим семейством: отключённый выбор
  чужой модели → rc 1; разрешающий чужой denied-вердикт двойник → rc 1;
  честный сосед → rc 0. Односемейные ложный отказ и молчаливое зелёное,
  а также оборачивание literal в alias пойманы адресными стабами.
AST/FS: мир-клеток 32, REPO_CELLS 12, STAB_BIND 21,
  decoy-файлов 22 (один компонент), верхний census 5.

Матрица клонирует committed HEAD, а не незакоммиченные правки. Дверь
Matrix ниже и полный лист запускаются на коммите кандидата. Граница
Git-discovery сохраняется: GIT_CEILING_DIRECTORIES указывает на scratch
матрицы; HOME/TMPDIR остаются внутри копии. Ожидание матрицы —
MATRIX_WORLDS=4 MATRIX_RUNS=20 FAILURES=0, rc 0.

CI-проводка остаётся зоной orchestrator (чужие строки не менялись):

    step	check:matrix-reestra-198-family-selftest	0	bash fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh

Вес и ci-zamery — за orchestrator. Запуск листа:
`SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 bash scripts/check_sdacha.sh "$PWD" contracts/198-modeli-tolko-v-reestre.md --run`.

## Двери

- Model · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --stabs · 0 · 0
- Repo · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --repo . · 0 · 0
- Matrix · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/matrix_reestra_198.sh · 0 · 0
- Spec-ready · bash scripts/check_spec_ready.sh . contracts/198-modeli-tolko-v-reestre.md · 0 · 0
- Provodka-grammar · bash scripts/check_provodka.sh --grammar . contracts/198-modeli-tolko-v-reestre.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: шесть дверей листа, ПРОВОДКА guard-каналом, штатная форма итоговой строки сохранена · - · -
- К-02 · чисто · вход: R-0841 из тела 229e37ace; исправительный круг Crit198d, без смены обязательства · - · -
- К-03 · чисто · вход: удалено прозаическое назначение стаба клетке; контракт несёт инварианты, счёты и rc-команды, STAB_BIND — единственный источник привязок · - · -
- К-04 · чисто · вход: только контракт и семья батареи 198, architect-identity · - · -
- К-05 · чисто · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --model · 0 · 0
- К-06 · чисто · вход: N/A не маскирует красноту при доступной чужой модели; нулевая выборка матрицы остаётся отказом · - · -
- К-07 · чисто · вход: настоящая клетка и настоящие roles.ts/check_sud_model.sh; матрица committed HEAD со своим Git-миром · - · -
- К-08 · чисто · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --stabs · 0 · 0
- К-09 · чисто · вход: воспроизведение односемейного реестра до/после; дочерние прогоны проверяют именованную причину и счётчик N/A для alias и literal · - · -
- К-10 · чисто · вход: отдельный процесс, rc/stdout/stderr и собственные FAILED/NAREESTR субъекта; строка OK не заменяет N/A · - · -
- К-11 · чисто · вход: ожидаемые форма и счётчики зафиксированы до вызова; семейства и toy-иды — из живого реестра, исторические refs матрицы не менялись · - · -
- К-12 · чисто · вход: настоящие Python/Git/Node/Bash; без собственного разбора формата внешнего инструмента · - · -
- К-13 · н/п · новых секретов, сетевых разрешений и вывода секретов нет · - · -
- К-14 · чисто · вход: честные alias/literal зелены; ложный отказ, молчаливое зелёное и @literal красны, реальная чужая модель остаётся различимой · - · -
- К-15 · чисто · вход: CELLS=32/STABS=21/REPO_CELLS=12; AST/FS 32/21/12 и census 5/22, прозаические назначения удалены · - · -
- К-16 · чисто · вход: прежний рисковый класс и Р1–Р4, N/A не разрешает неверную модель · - · -
- К-17 · н/п · ремонт батареи и текста, продуктовая архитектурная модель не меняется · - · -

## Дельта

- К-09 · клетка · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --model · 0 · 0
- К-03 · канон/инструмент · bash scripts/check_spec_ready.sh . contracts/198-modeli-tolko-v-reestre.md · 0 · 0
- К-14 · клетка · bash fixtures/workshop_project/modeli_tolko_v_reestre_198/red_modeli_reestra_198.sh --stabs · 0 · 0
