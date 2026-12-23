accept
OBJECT=5e39406d8efa2ec2da55ced7a8861e9d4ed32327
КЛАСС=рисковый
СУД: repo=dev-harness; предмет=270; фаза=реализация (замороженный 270/1); роль=adversary; вызов=2; сессия=Adv270b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=5e39406d8efa2ec2da55ced7a8861e9d4ed32327; предыдущий=Adv270a accept; исключение=перенос объекта после правки CI-шага

`bash scripts/models_actual.sh --tsv --bind --session Adv270b` rc0, две одинаковые строки: `adversary openai-codex/gpt-6.1-terra allowed Adv270b 5e39406d8efa2ec2da55ced7a8861e9d4ed32327`. Судья не автор объекта. `bash scripts/pre_judge.sh setup --repo "$PWD" --object 5e39406d8efa2ec2da55ced7a8861e9d4ed32327 --subject 270 --role adversary` rc0, ветка `wip/270/adversary`.

## Перенос и дельта

`git diff b686c783c 5e39406d8efa2ec2da55ced7a8861e9d4ed32327 --stat` rc0: кроме registry/ci-steps.tsv есть восемь файловой дельты, включая семь файлов предмета 269 (.review, NABLIUDENIA, две фикстуры, evidence и два вердикта); условие задания «ТОЛЬКО CI-файлы» буквально не выполнено: OBJECT2 дополнительно включает приземлённый main 269. `git log --left-right b686c783c...5e39406d8efa2ec2da55ced7a8861e9d4ed32327` показывает разошедшиеся ветви на фоне добавленного main. Однако `git diff b686c783c 5e39406d8efa2ec2da55ced7a8861e9d4ed32327 -- scripts/gitw_teg_130.sh fixtures/workshop_project/gitw_teg_sibling_dir_270 .github/workflows/ci.yml registry/ci-zamery.tsv` пуст, rc0. Единственная предметная разница строки CI — замена финальной проверки чужого context.py 268 на собственный check_context.sh 270 и синтаксическую проверку guard. Идентичность production и батареи позволяет перенести вывод Adv270a по ним; прочая дельта 269 не является новым поиском по 270.

Строка `check:gitw-teg-sibling-dir-270-family-selftest`: подготовка `gen_ci_steps.sh --check`, mktemp, shellcheck 0.11.0 и TMPDIR; далее `red_gitw_teg_sibling_dir_270.sh --repo .`, `--model`, `--stabs`, `--catalog`, `--sintaksis`; затем `bash fixtures/workshop_project/gitw_teg_sibling_dir_270/check_context.sh` и `bash -n scripts/gitw_teg_130.sh`. Все пять прежних предметных ног сохранены, новая проверка принадлежит 270, `bash -n` только разбирает синтаксис без исполнения, ссылки на другие предметы в строке нет. Генератор и инфраструктура shellcheck общие, не чужая предметная батарея.

Мутация в чистом клоне: в `context.json` первый пин `9a821fb31b9205a5d58a78006dabbbad0e440576` заменён на `0a821fb31b9205a5d58a78006dabbbad0e440576`, затем `bash fixtures/workshop_project/gitw_teg_sibling_dir_270/check_context.sh` rc2: `fatal: ambiguous argument '0a821fb31b9205a5d58a78006dabbbad0e440576^{commit}'` и `NOT_IMPLEMENTED ... rev-parse ... returned non-zero exit status 128`. Проверка не сочла битый hex успехом. Файл восстановлен; положительный контроль ниже.

## Проверки

Чистый клон `git clone --local --no-hardlinks . tmp/clean`; TMPDIR внутри своей копии, PYTHONDONTWRITEBYTECODE=1, shellcheck 0.11.0 по пути из задания, тяжёлые батареи через `nice -n 10`. B = `bash fixtures/workshop_project/gitw_teg_sibling_dir_270/red_gitw_teg_sibling_dir_270.sh`.

- B `--repo .`: rc0 `CELLS 52 FAILURES 0`; `--model`: rc0 `CELLS 52 FAILURES 0`.
- B `--stabs`: rc0 `ZHIVYH 0 LIVE []`, все 20 предъявлений `CONTROL True NAMED_RED True HONEST_NEIGHBOR True`; в частности адресные swallow-first-read и swallow-second-read пойманы и честный сосед зелёный. B `--catalog`: rc0 `CELLS 52 STABS 10`; `--sintaksis`: rc0 `SYNTAX_VALIDATED`.
- `check_context.sh`: rc0 `FROZEN_SOURCES 158 INTERSECTIONS 378 PINNED_TAGS 463`. `bash scripts/gen_ci_steps.sh --check`: rc0; `bash scripts/verify_ci_parity.sh`: rc0, `расхождений: 0`; `bash scripts/check_ci_weights.sh`: rc0 `ok: веса по замеру: 183 ключей`; `bash scripts/check_provodka.sh . contracts/270-gitw-teg-130-sibling-dir.md`: rc0. Все запущены последовательной цепью, последняя вернула rc0. На отдельном клоне c5372a272 проверка проводки rc1: `проводка: guard не подключён: scripts/gitw_teg_130.sh не вызывается в .githooks/ или .github/workflows/`.
- Независимая живая дверь: в созданном с нуля одноразовом репозитории и bare-origin созданы `.harness/contracts/172-text.md`, принимающий verdict и `contracts/unaided/readme.md`; commit и annotated frozen-тег, затем `bash scripts/gitw_teg_130.sh hold frozen/contracts/172/1` rc0 и `publish` rc0, stdout пуст, stderr содержит `[new tag] frozen/contracts/172/1 -> frozen/contracts/172/1`; remote tag-object совпал с исходным `8e2aa3ae13f28b1f5120e0d4a4274833201f5ea2`, hold исчез. В другом таком мире после hold включён PATH-fault только на ls-tree через fixture git_fault.sh: publish rc1, stderr `gitw ТЕГ-ОТКАЗ: frozen/contracts/172/1: дерево под тегом не читается: ls-tree contracts/ упал`; show-ref local/remote rc1 без тегов, hold rc0 с исходным объектом. Временный скрипт запуска `python3 tmp/live.py`, rc0; bare-origin локален, сетевой push не выполнялся.

## Находки и остатки

Блоков Б-N и новых советов нет. Остатки из Adv270a не пересуждены: К-09, тест не различает `[^/]+` и `.*` в селекторе; ловец architect/reviewer, достижимый опасный вход прежним судом не установлен. В разделе НЕ ЗАЩИЩАЕТ frozen 270/1 нет строки с ловцом adversary; обязательных атак на такие строки нет. Подмена PATH как компрометация установки, сырой push и расширение смысла frozen 130 остаются за указанными контрактом ловцами; адресный PATH-fault здесь — предусмотренный ошибочный вход, а не утверждение о доверенности PATH.

## Карта классов

К-01: чисто — pre_judge setup rc0; команда проводки OBJECT rc0.
К-02: чисто — frozen 270/1 и задание; sourceCanon не объявлен.
К-03: чисто в области дельты — context rc0, guard и батарея байт-идентичны OBJECT1.
К-04: чисто в области 270 — diff подтверждает единственную CI-строку, паритет и веса rc0; дополнительные файлы 269 названы выше.
К-05: чисто в области повтора — команды и rc выше.
К-06: чисто — испорченный пин context rc2 NOT_IMPLEMENTED, не успех.
К-07: чисто — subject и модель 52/0, отдельный настоящий publish rc0.
К-08: чисто — полные stabs rc0, 0 живых и честные соседи.
К-09: остаток — унаследованная граница теста, ловец architect/reviewer выше.
К-10: чисто — живая дверь проверила rc, полный вывод и tag-object/hold.
К-11: чисто — живой bare-origin и собственные условия до запуска субъекта.
К-12: чисто — настоящий Git, положительный context rc0 и отрицательный rc2.
К-13: н/п — новых полномочий, secrets и сети в прогоне нет.
К-14: чисто — положительный context и контроль честных соседей stabs.
К-15: чисто — каталог 52/10, subject 52/0, stabs 0 живых.
К-16: чисто — отдельный ls-tree fault rc1, тега нет, hold сохранён.
К-17: н/п — CI-дельта без новой архитектурной модели writers/consumes/SQL.
