accept
OBJECT=2f02e02e1f672279808964367c163d1ef8e8c681
СУД: repo=dev-harness; предмет=256; фаза=реализация v1; роль=adversary; вызов=5; сессия=Adversary256h; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=2f02e02e1f672279808964367c163d1ef8e8c681; предыдущий=verdicts/adversary/contracts-256-impl-v1-vyzov4.md

Повтор по 246 ограничен блоком reviewer Б1 и последствиями дельты. `git diff ef56bf2d5 2f02e02e1 -- scripts/check_architecture_contract.sh`: единственное изменение поведения — перед `cd --` к относительному пути добавляется `./`; абсолютный путь не меняется. Остальная дельта — fixture, evidence, лист. sourceCanon не объявлен. Фактическая модель: `bash scripts/models_actual.sh --tsv --bind --session Adversary256h` rc 0: adversary, openai-codex/gpt-6.1-terra, allowed и указанный OBJECT.

## Закрытие Б1 и последствия

`TMPDIR=$(mktemp -d) PYTHONDONTWRITEBYTECODE=1 python3 -B /tmp/dev-harness-verify/rev256n/minus2.py "$PWD"` rc 0: все 19 наблюдений — RC 0 CHECK 1 SAME True TMP_LEFT []; современный pin TRUST_FLAG True, legacy False; три формы донора и обе формы продукта с OLDPWD и без него. `minus.py "$PWD"` rc 0: для несуществующего продукта RC 2, CHECK 0, текст заканчивается пустым `корень проекта не найден:`; mismatch/no-modules RC 2 и исходная форма root присутствует в stderr.

Отдельная проба `arch187_abs_dir` через `ARCH187_LIB=1 source` в синтетическом каталоге: `--`, `a b`, `~`, symlink, `child//..`, `.`, `..`, абсолютный путь — rc 0 и совпадают с физическим путём; пустой и отсутствующий — rc 1. Проба priority: ENV=существующий донор/lock.clone=отсутствующий — rc 0 ARCH_187A_OK; ENV=отсутствующий/lock.clone=существующий — rc 2 ARCH_PIN. Поиск потребителей путей в `scripts/check_architecture_contract.sh` и чтение потока: пользовательские donor/repo нормализуются до использования git -C/cmp/ln/cd, node_modules добавляется к абсолютному root; пути временного дерева порождены mktemp. Нового оставшегося достижения того же класса в исследованном потоке не обнаружено.

## Мутации

Пусть `B=bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh`, каждый тяжёлый прогон в отдельном системном `TMPDIR=$(mktemp -d)` и с `PYTHONDONTWRITEBYTECODE=1`.

- `B --stabs` rc 0 STABS 19 ZHIVYH 0: адресные minus-donor-oldpwd, minus-legacy-oldpwd, minus-repo-oldpwd — NAMED_RED True HONEST_NEIGHBOR True. Нейтрализация OLDPWD поймана и соседи остались зелёными.
- В собственной копии `git checkout ef56bf2d5 -- scripts/check_architecture_contract.sh`, затем `B --repo .`: rc 1 CELLS 51 FAILURES 5. RED ровно minus-root, minus-lock-clone, legacy-minus-root, legacy-minus-lock-clone, minus-product; все пять dotted-соседей GREEN. В первых четырёх literal `-` — SUBJECT_RC 2 ARCH_PIN; для продукта при decoy — SUBJECT_RC 0, но RESULT/CHECK_NOT_CALLED_ONCE. Это также проверка снятия единственной строки case. Затем production восстановлен из HEAD.
- Замена строки `case $dir in /*) ;; *) dir="./$dir" ;; esac` на `dir=${dir#-}`: `B --repo . --case minus-root` rc 1, CELLS 1 FAILURES 1, literal `-` SUBJECT_RC 2; `--case minus-root-dotted` rc 0, CELLS 1 FAILURES 0. Production восстановлен из HEAD.

## Батареи на OBJECT

- `B --repo .`: rc 0 CELLS 51 FAILURES 0; `B --model`: rc 0 CELLS 51 FAILURES 0; положительный контроль есть.
- `B --catalog`: rc 0 CELLS 51 STABS 19; `B --sintaksis` с заданным shellcheck 0.11.0: rc 0; `python3 -B fixtures/workshop_project/approval_trust_256/context.py`: rc 0 FROZEN 231 SOURCES 142 INTERSECTIONS 338 MISSING 0 EXTRA 0.
- Каждая из `B --repo . --case dash-root`, `dash-lock-clone`, `dash-root-deps`, `dash-lock-clone-deps`, `dash-product`, `pinned`: rc 0 CELLS 1 FAILURES 0.
- `B --pinned /tmp/dev-harness-verify/kit24`: rc 0, REAL_PIN 0609cecf3417a7b66cdc3d4597e5ab56271a40ca RC 0, ARCH_187A_OK.
- `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo .`: rc 0 CELLS=161 STABS=0 FAILURES=0. `bash fixtures/workshop_project/arch_door_profile_key_226/red_arch_door_profile_key_226.sh --repo .`: rc 0 KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0.
- `SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 bash scripts/check_sdacha.sh . contracts/256-door-187a-approval-trust.md --run`: rc 0, лист зелёный двери=13 карта=17/17 дельта=21. `python3 -B fixtures/workshop_project/approval_trust_256/verify.py`: rc 0, все 14 дверей RC 0 EXPECTED 0, AUTHOR_FAILURES []; изменённые evidence восстановлены из HEAD.

## Остатки

ОСТАТОК: К-10 — принят ранее: cleanup до check на source-hash не полностью наблюдается батареей; ловец architect. ОСТАТОК: С4 — CDPATH отдельной клеткой не закреплён; ловец reviewer. ОСТАТОК: С6 — доступный вход `--repo ./no such product` даёт rc 2 и корректную причину, но исходный путь утрачен присваиванием; старое поведение, ловец reviewer. ОСТАТОК: В5/С5 — на реально испытанных dependency-отказах исходный root есть, отдельный предикат присутствия формы отсутствует; ловец reviewer.

NOT_RUN: сеть внутри двери, продуктовые репозитории и живой merge_architecture_pr.sh: вне синтетического суда. Предыдущий файл вердикта в этой копии отсутствует; `git fetch origin wip/256/adversary-vyzov4done` rc 128, remote ref отсутствует; строка СУД составлена по предоставленному заданием образцу.
