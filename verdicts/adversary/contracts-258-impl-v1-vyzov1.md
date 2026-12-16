FAIL
OBJECT=135798746ca5461dbdf4c52fe668be2bcbf6b39b
СУД: repo=dev-harness; предмет=258; фаза=реализация v1; роль=adversary; вызов=1; сессия=Adversary258a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=135798746ca5461dbdf4c52fe668be2bcbf6b39b; предыдущий=нет

## БЛОКИРУЕТ — объявление внутри незакрытого fenced-блока включает fast

ОБЯЗАТЕЛЬСТВО: И1 contracts/258-fast-track.md: классификация fast только по самостоятельной строке вне fence, иначе прежний путь. И5: только fast может получать fast-тег.

СОСТОЯНИЕ: обычный синтетический Git-мир `done-green` батареи, committed карточка, единственное изменение входа — заменить строку класса на четыре строки: три backtick, три тильды, `КЛАСС РИСКА: быстрый`, три backtick. Открытый backtick-fence закрывается только backtick, поэтому класс внутри него. Остальные поля, 15–30 физических строк, B/H, профиль, CI и PR/reviews честного мира сохранены.

НАБЛЮДЕНИЕ: на неизменённом OBJECT команда ниже возвращает `True`, `{'rc': 0, 'stdout': 'v1\n', 'stderr': ''}`. `evaluate` для done-green дополнительно проверяет создание аннотированного done-тега на H; значит фактически пройден быстрый путь вместо полного. Причина: `scripts/lib_fast_track.py` функция `preamble` переключает один boolean и на ``` и на ~~~, не сопоставляя открывающий и закрывающий символ. Проверяемое свойство исправления: содержимое незакрытого fence не может стать декларацией даже при встрече другого типа fence; честная декларация вне блока остаётся допустимой.

Воспроизведение из корня OBJECT (Python-код только в памяти, world создаёт штатная батарея в TMPDIR):

```sh
export TMPDIR=$(mktemp -d) PYTHONDONTWRITEBYTECODE=1
python3 -B -c 'import sys,pathlib; r=pathlib.Path.cwd(); sys.path.insert(0,str(r/"fixtures/workshop_project/fast_track_258")); import probe; orig=probe.card; probe.card=lambda c: orig(c).replace("КЛАСС РИСКА: быстрый\n","```\n~~~\nКЛАСС РИСКА: быстрый\n```\n"); print(probe.evaluate("done-green",r,None))'
```

Дополнительно минимальный committed blob с тем же фрагментом через `python3 -B scripts/lib_fast_track.py classify --repo R --card card.md`: rc0, stdout `fast`, хотя декларация внутри fence. Это нарушение production, не только остаток теста. Штатная батарея `done-fenced-class` проверяет одинаковые разделители и не различает этот случай.

## Проверка обязательств

| Инвариант | Проверка | Результат |
|---|---|---|
| И1 | baseline done-fenced/prose/quoted; отдельная атака смешанных fence | БЛОК выше |
| И2 | baseline scope, committed профиль и предок, rename, glob, symlink | клетки GREEN |
| И3 | baseline grammar и glob-zero | клетки GREEN; грамматика реализована в lib_fast_track.py, отдельный schema-файл зоной разрешён, но И3 не требует его наличия |
| И4 | baseline short/long/duplicate/unit/CRLF | клетки GREEN |
| И5 | baseline синтетические PR/CI/review и done-green | клетки GREEN, но И1 открывает ошибочную ветку |
| И6 | baseline protected/charter, ordinary/risky | клетки GREEN |
| И7 | baseline отдельные Git-миры и контроль done-green | 164/164 GREEN |
| И8 | snapshot батареи для scope и приватного вывода | клетки GREEN; слабость stderr ниже |
| И9 | baseline make/spawn/lock и flow-fast | клетки GREEN |
| И10 | route, changed test, workflow/check-run | клетки GREEN |

## Исполнение и мутации

Среда каждого тяжёлого прогона: новый системный `TMPDIR=$(mktemp -d)`, `PYTHONDONTWRITEBYTECODE=1`, `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`, `SDACHA_TIMEOUT_SEK=1800`, `SDACHA_BUDZHET_SEK=3500`. `bash fixtures/workshop_project/fast_track_258/red_fast_track_258.sh`:

- `--repo .`: rc0 `CELLS 164 FAILURES 0`; `--model`: rc0 `CELLS 164 FAILURES 0`; `--stabs`: rc0, все 35 `NAMED_RED True HONEST_NEIGHBOR True CONTROL True`, `ZHIVYH 0`.
- `--catalog`: rc0 `CELLS 164 STABS 35`; `--sintaksis`: rc0; `--compat --repo .`: rc0 `COMPAT_FILES 125`. Первый compat был недостоверен rc1 из-за созданного мною во время прогона временного файла; после его удаления повтор дал rc0.
- `bash fixtures/workshop_project/fast_track_258/hygiene.sh`: rc0, 4/4; `python3 -B fixtures/workshop_project/fast_track_258/context.py`: rc0 `FROZEN 444 INTERSECTIONS 464 CELLS 164 STABS 35`.
- `python3 -B fixtures/workshop_project/fast_track_258/verify.py --after`: rc0; `ceilings`, `context`, `catalog`, `sintaksis`, `model`, `stabs`, `production-after`, `hygiene`, `spec`, `grammar`, `threat`, `precision`, `sdacha` — все RC 0; `AST_CELLS 164 RUN_GREEN 164 AST_STABS 35 RUN_CAUGHT 35`, `AUTHOR_FAILURES []`. Он исполнил `bash scripts/check_sdacha.sh . contracts/258-fast-track.md --run` rc0. Его временно перезаписанные evidence восстановлены в байты OBJECT.
- `bash scripts/check_spec_ready.sh . contracts/258-fast-track.md`, `bash scripts/check_provodka.sh --grammar . contracts/258-fast-track.md`, `bash scripts/check_threat_model.sh . contracts/258-fast-track.md`, `bash scripts/check_precision_gate.sh . contracts/258-fast-track.md`, `bash scripts/check_ceilings.sh .`: rc0. `bash scripts/check_provodka.sh . contracts/258-fast-track.md`: rc0.
- `bash scripts/check_charter.sh`: rc1, среди сообщений старые изменения без разрешения в `contracts/242-sh7-a-check-staged-vetka.md` (9a5b7620) и `contracts/180-verdict-sessii-profil.md` (bce67961); не приписываю историческую проблему дельте 258. Первоначальный `--sintaksis` без переменной валидатора rc2 VALIDATOR_MISSING; повтор с требуемой переменной rc0.

Собственные мутации: в отдельной временной подкопии `scripts/` внутри своей копии, после каждой замены исходные байты восстанавливались; вызов `probe.evaluate(<клетка>, <подкопия>, None)` на синтетическом world, затем честный сосед. `False` означает красную клетку; весь вывод приведён в существенных полях:

| Замена существующего механизма | Клетка: наблюдение | Сосед |
|---|---|---|
| `class_is_fast`: поиск в тексте и отключение `class_conflict` | done-prose-class False `RC,TAG_BEFORE_DENIAL,REFS_CHANGED`, subject rc0 | done-green True rc0 |
| при PROTECTED_PATH не отказывать | scope-protected False `RC,REASON,NAMED_PATH`, subject rc0 | scope-safe True rc0 |
| профиль `Path(repo)/harness.project.json` вместо `git show` | scope-worktree-policy False `RC,REASON,NAMED_PATH`, rc0 | scope-safe True rc0 |
| удалить вызов scope в fast_done | done-protected False `RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED`, rc0 | done-green True rc0 |
| `if gate.returncode` заменить на `if False` | done-ci-red False `RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED`, rc0 | done-green True rc0 |
| убрать `x['commit_id'] == head` из approve | done-stale-review False `RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED`, rc0 | done-green True rc0 |
| `if risky_semantics(text)` заменить на `if False` | make-semantic-risk False `RC,REASON,DENIAL_EFFECT`, rc0 | make-fast True rc0 |
| удалить вызов `i15_gate "$nnn_padded_gate"` | spawn-no-manifest False `RC,REASON,DENIAL_EFFECT`, rc0, создан worktree | spawn-fast True rc0 |
| безусловно записать `unwanted` в repo из scope | scope-protected False `SIDE_EFFECT`, rc1 | scope-safe тоже False `SIDE_EFFECT`: нейтрализация без честного соседа не избирательна |
| подменить reviews статическим APPROVED | done-no-review False `RC,REASON,TAG_BEFORE_DENIAL,REFS_CHANGED`, rc0 | done-green False `REVIEW_NOT_QUERIED`: нейтрализация не избирательна |
| scope-команда только `exit 127` | scope-protected False `RC,REASON,NAMED_PATH`, rc127 | scope-safe тоже False `RC` |
| scope-команда вызывает отсутствующий инструмент | scope-protected False `RC,REASON,TOOL_FAILURE,NAMED_PATH`, rc127 | scope-safe тоже False `RC,TOOL_FAILURE` |
| в `resolve` заменить `capture_output=True` на `stdout=subprocess.PIPE` | scope-absolute-ref True rc2, stderr `fatal: Needed a single revision\nNOT_DETERMINED: refs.base\n` | scope-safe True rc0 |

ОСТАТОК архитектору, не самостоятельный FAIL: последний мутант удаляет существующее подавление stderr Git, что нарушает И8, но клетка зелёная и честный сосед зелёный. Вход — штатная клетка `scope-absolute-ref`; ожидаемый rc и именованная причина сохраняются, а лишний stderr не содержит заранее зашитого PRIVATE_SECRET_PATH. Команда для повторения: скопировать `scripts/` в отдельную подкопию, в `lib_fast_track.py` заменить аргумент `capture_output=True` у subprocess в `resolve` на `stdout=subprocess.PIPE`; затем `python3 -B fixtures/workshop_project/fast_track_258/probe.py --repo <подкопия> --case scope-absolute-ref` и `--case scope-safe`. И8 требует whitelist всего вывода, не только отсутствия маркера секрета. При честном OBJECT нарушение не предъявлено; политика 229 testFinding=residual.

## Остатки и пределы

Контракт `НЕ ЗАЩИЩАЕТ` не называет строк с ловцом adversary; продуктовое покрытие protectedPaths и содержательный смысл теста — reviewer, компрометация Git/PATH и same-uid TOCTOU вне модели, живые окружения — consultant/reviewer.

`git diff --name-only origin/main OBJECT`: production-файлы в указанной зоне; `.omp/agents/orchestrator.md` и `reviewer.md` — производные нормы, не отдельная production-логика.

NOT_RUN: живой GitHub API, продуктовые репозитории и релиз harness-stable; собственные отдельные мутации merge-коммита, NUL/BOM и TOCTOU HEAD не предъявлены. Синтетический мир и замена transport не доказывают живые интеграции.
