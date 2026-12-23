accept
OBJECT=b686c783c3a5086375863f1e5d0b66de5f578dd3
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=270; фаза=реализация (замороженный 270/1); роль=adversary; вызов=1; сессия=Adv270a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=b686c783c3a5086375863f1e5d0b66de5f578dd3

`bash scripts/models_actual.sh --tsv --bind --session Adv270a` rc0, две одинаковые строки: `adversary openai-codex/gpt-6.1-terra allowed Adv270a b686c783c3a5086375863f1e5d0b66de5f578dd3`. Setup `bash scripts/pre_judge.sh setup --repo "$PWD" --object b686c783c3a5086375863f1e5d0b66de5f578dd3 --subject 270 --role adversary` rc0, OBJECT и ветка совпали. `judges.policy.testFinding=residual`. Судья не автор объекта. Сравнение `git diff 724f96128 b686c783c3a5086375863f1e5d0b66de5f578dd3 -- scripts/gitw_teg_130.sh`: только два заявленных изменения, селектор и проверка двух статусов.

## Проверки и живые двери

Все предметные батареи запущены последовательно с nice -n 10 в `git clone --local --no-hardlinks` от OBJECT, TMPDIR внутри своей копии, PYTHONDONTWRITEBYTECODE=1, pinned shellcheck. B = `bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh`.

- B `--repo .`: rc0 `CELLS 52 FAILURES 0`; `--model`: rc0 `CELLS 52 FAILURES 0`; `--stabs`: rc0 `ZHIVYH 0 LIVE []`, все 20 строк CONTROL/NAMED_RED/HONEST_NEIGHBOR True; `--catalog`: rc0 `CELLS 52 STABS 10`; `--sintaksis`: rc0 `SYNTAX_VALIDATED`.
- В тех же независимых bare-origin мирах настоящий hold/publish: `sibling-product-dir/contracts` rc0, `* [new tag] frozen/contracts/172/1 -> frozen/contracts/172/1`; сравнение полного объекта/ref, рабочих файлов и index зелёное. `ls-tree-station-first-fail/both-layouts/contracts` rc1: `gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: дерево под тегом не читается: ls-tree contracts/ упал`; refs/hold соответствуют отказу. Обе раскладки и оба dir проверены батареей.
- Собственная инъекция: настоящий `git ls-tree` сначала выводит свои NUL-записи, затем wrapper возвращает 127; при станционном чтении обеих раскладок и при проектном чтении возвращены соответственно rc1 с `ls-tree contracts/ упал` и `ls-tree .harness/contracts/ упал`, сравнение refs/hold и index True. Отдельно имя `172-имя\nnext.md` в станционной и проектной раскладках: rc0, полный исходный tag-object на цели, сравнение эффектов True. NUL — разделитель Git, не допустимый байт имени файла.
- На базовом guard из `724f96128`, остальные файлы батареи OBJECT: B `--repo . --before-implementation` rc0 `CELLS 52 FAILURES 16`, `BEFORE_EXACT True` (все восемь клеток sibling и восемь fault). Это не приписывается объекту.
- Семья 130 с `--repo . --seed 7` rc0, 83/83; штатная безфлаговая нога rc0, 83/83. `check_context.sh` rc0 `FROZEN_SOURCES 158 INTERSECTIONS 378 PINNED_TAGS 463`; `--future-refs` rc0 `FUTURE_REFS_UNCHANGED PINNED_SOURCE_CONTROL_RED`. `gen_ci_steps.sh --check` rc0; `verify_ci_parity.sh` rc0, расхождений 0; `check_ci_weights.sh` rc0, 183 ключа.
- `bash scripts/check_provodka.sh . contracts/270-gitw-teg-130-sibling-dir.md` на OBJECT rc1: `проводка: guard не подключён: scripts/gitw_teg_130.sh не вызывается в .githooks/ или .github/workflows/`. Отдельный checkout 724f96128, та же команда: rc1 и точно тот же вывод. Это доказанный прежний регресс проводки, не блок дельты по заданию; ловец orchestrator/владелец проводки. Не утверждаю, что приёмочная команда зелёная.

## Атаки на проверку

Ниже замены только во временном клоне `scripts/gitw_teg_130.sh`, каждая по отдельности; B запускается против клона. После каждой исходные байты guard восстановлены. Здесь rc — батареи; RED и фактический rc субъекта различаются.

- Вернуть условие пустоты всего массива: B `--repo . --case sibling-product-dir` rc1 `CELLS 2 FAILURES 2`, субъект rc1 файлов 0. Удалить `$` из нового регэкспа: `--case sibling-extension` rc1, 2 RED; удалить `\.md`: тот же результат.
- Оставить `wait`, но нейтрализовать обработку станционного отказа: `--case ls-tree-station-first-fail/project-only` rc1, 2 RED, субъект rc0 и публикует; проектного — `--case ls-tree-project-fail` rc1, 2 RED с ошибочным диагнозом файлов 0. На станционном отказе заменить отказ очисткой массива (fallback): `--case ls-tree-station-first-fail/both-layouts` rc1, 2 RED, субъект rc0 публикует при станционном FAIL.
- Исключить draft при выборе префикса: `--case station-draft-priority` rc1, 2 RED, субъект rc0 публикует. Первая синтаксически неверная попытка этой мутации отдельно дала rc2 `NOT_IMPLEMENTED ... conditional binary operator expected`; выше — исправленная исполняемая мутация, не записана как поимка первой.
- Заменить станционный NUL mapfile на построчный: весь B `--repo .` rc1 `CELLS 52 FAILURES 5`, в том числе station-invalid-no-fallback и station-duplicate публикуют. Частичная `--case project-layout` была зелёной, поэтому использован полный прогон. Константа номера 172 в станционном селекторе: `--case station-layout` rc1, contracts GREEN, plans RED.
- `judge_tag` немедленно `return 1`: `--case project-layout` rc1, 2 RED с пустым stderr; немедленно `return 0`: `--case station-fail-no-fallback` rc1, 2 RED, субъект публикует. Пустой вход `--case empty-both` на честном guard: обе клетки GREEN, субъект rc1 файлов 0. В PATH только python3 и dirname, без git: B `--repo . --case empty-both` rc2 `NOT_IMPLEMENTED: [Errno 2] No such file or directory: 'None'`, не фиктивный успех. Чужой verdict/ответ и отдельные нейтрализации blob/verdict/duplicate проверены полным `--stabs`, каждый с честным соседом.
- Замена `[^/]+` на `.*` только в селекторе: полный B `--repo .` rc0 `CELLS 52 FAILURES 0`. Это не доказанный дефект production и не доказанный обход: настоящий не-рекурсивный `git ls-tree` возвращает непосредственные записи, а существующая nested-клетка имеет имя `nested/NNN-note.md` и не предъявляет селектору путь с внутренней косой после номера. Остаток К-09 для architect: зафиксировать этот инвариант источника либо добавить различающий достижимый вход, если такой существует; ловец reviewer. Считать зелёную мутацию доказательством опасной публикации нельзя.

## Остатки границы

В разделе НЕ ЗАЩИЩАЕТ нет строк с ловцом adversary: их обязательных К-NN-атак нет. Подмена PATH как компрометация установки, сырой push и расширение frozen 130 не заявлены защищаемыми; адресный fault выше — проверка И3, не обещание доверенного PATH. Другие непроверенные редкие формы (включая gitlink/симлинк и SIGPIPE) не объявляются проверенными.

## Карта классов

К-01: чисто — setup rc0; форма и требуемые двери описаны выше; исключение check_provodka воспроизведено на main.
К-02: чисто — вход задания и замороженный 270/1; sourceCanon не объявлен.
К-03: чисто — две ноги 130 rc0, context rc0.
К-04: чисто — git diff guard и CI проверки rc0; зоны перечислены в контракте.
К-05: чисто — вход §Приёмочный критерий, измеренные команды и исключение проводки выше.
К-06: чисто — отсутствие Git PATH, rc2 NOT_IMPLEMENTED.
К-07: чисто — B --repo и --model rc0, живые bare-origin hold/publish.
К-08: чисто — --stabs rc0 ZHIVYH 0 и независимые мутации выше.
К-09: остаток — `[^/]+` → `.*`, полный B rc0; граница непосредственных путей и ловец architect/reviewer выше.
К-10: чисто — worlds.evaluate сравнивает полный stdout/stderr/rc, refs, index и файлы; partial-fault True.
К-11: чисто — буквальные expectations cases/worlds до вызова субъекта, настоящий Git.
К-12: чисто — git ls-tree/hold/publish и системный Git; context rc0.
К-13: н/п — новых секретов и сетевых credentials нет, bare-origin локален.
К-14: чисто — честные соседи --stabs True; имена с LF rc0.
К-15: чисто — --catalog 52/10, --repo 52/0, --stabs 0 живых.
К-16: чисто — адресные отказы station/project и частичный вывод rc1, tags отсутствуют.
К-17: н/п — операция существующего shell-гарда, новой модели writers/consumes/SQL нет.
