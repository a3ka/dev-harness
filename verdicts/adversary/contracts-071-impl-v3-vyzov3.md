accept
OBJECT=0f6bf5e1f1c3dee50ecbe408412f4d480e6626b9
СУД: repo=dev-harness; предмет=071; фаза=реализация frozen/contracts/071/3 (WT-071-234, путь А, слово владельца R-0701 п.5); роль=adversary; вызов=3 (первый по новому OBJECT; нумерация сквозная по предмету); модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary071; SHA=0f6bf5e1f1c3dee50ecbe408412f4d480e6626b9; предыдущий=verdicts/adversary/contracts-071-impl-v3-vyzov2.md (другой OBJECT); исключение=нет

## Находки

ОСТАТОК, К-09, ловец architect: `fixtures/gitw_predpolet/provenance_071.py` не проверяет вызов gitw из подкаталога. В одноразовом клоне заменено только `canon_root="$(git rev-parse --show-toplevel 2>/dev/null)" || return 0` на `canon_root="$PWD"`; `python3 -B fixtures/gitw_predpolet/provenance_071.py --repo .` → rc 0, `CELLS=47 GREEN=47 RED=0`. Независимый сосед: тот же World, живой state worktree и запуск `bash <tools>/gitw push origin main` из `<repo>/scripts`: честный код rc 0, `advanced=True`; мутант rc 1, `advanced=False`, «посторонний worktree». Источник входа — поддерживаемый запуск Git из подкаталога; механизм — замена существующего вычисления корня. Это дефект проверки, не доказанный дефект production; `config/judges-policy.json` station.testFinding=residual. Исправление батареи — очередь architect, честность production оценивает reviewer.

СОВЕТ: в задании названо восемь файлов diff, но `git diff --name-only d7ee3db27 OBJECT` rc 0 перечислил семь: пять файлов fixtures и два scripts. История: `6569b9ed7 architect`, `0f6bf5e1f implementer`; frozen 071/3 diff пуст. Не обнаружено выхода за перечисленные зоны.

## Остатки границы

ОСТАТОК: К-16 — укусил. На одноразовом toy Git без prepare: `python3 -B tmp/j/metadata.py` rc 0; без подделки rc=1 advanced=False, «нет записи RUNTIME_PREPARE_071»; с записью в доверенный ledger и совпадающим nonce в Git admin-dir общим uid rc=0 advanced=True live=True. Это явно исключённая контрактом подделка доверенных metadata, не sandbox. Ловцы: страж записи, adversary/reviewer и CI.

ОСТАТОК: К-08 — н/п повторно: ранее измеренное окно после скана и до exec рассмотрено арбитражем и предыдущим вердиктом; новой атомарности объект не обещает. Подмена каталога в самом новом state_lane отдельно не моделировалась.

## Мутации production

Все замены — отдельно в копии инструмента одноразового World, кроме cwd-мутации, применённой к изолированному SSH-клону и затем восстановленной. `python3 -B tmp/j/mutations.py` rc 0; `fixture_ok=False` означает, что именованная клетка обнаружила нарушения. Честный сосед `state-override-live` каждого мутанта: `fixture_ok=True`, push rc=0, receiver_advanced=True.

| Изменение | Клетка | Результат |
|---|---|---|
| принять любую ветку при отсутствии wip-префикса | state-main | обнаружен: rc=0 вместо отказа, receiver_advanced=True |
| убрать сверку common-dir | state-foreign-common-dir | обнаружен: rc=0 вместо отказа, receiver_advanced=True |
| убрать сверку каталога с веткой | state-other-author | обнаружен: rc=0 вместо отказа, receiver_advanced=True |
| убрать `pwd -P` у кандидата | state-symlink-outside | НЕ краснеет: rc=1, receiver_advanced=False; последующая проверка canonical toplevel независимо отсекает этот вход |
| отказ селектора допускает worktree | state-missing-home | обнаружен: rc=0 вместо отказа, receiver_advanced=True |
| hash от cwd | все 47 текущих клеток | НЕ краснеют; отдельный вход из подкаталога выше красен |

`python3 -B tmp/j/substring.py` rc 0: на `state-substring-outside` мутант по подстроке не вызван: отсутствует сама выбранная база, push rc=1; честный сосед зелён. Это не доказательство защищённости этого входа при существующей базе. `python3 -B tmp/j/substring-populated.py` rc 0: тот же мир, но выбранный каталог base предварительно существует; честный код rc=1 receiver_advanced=False, мутант rc=0 receiver_advanced=True. Адресная модельная привязка ловит собственный стаб, но этот production-предикат при штатном setup входом не достигается. ОСТАТОК К-08, ловец architect: предусловие различающей клетки; в полном `python3 -B fixtures/gitw_predpolet/provenance_071.py --repo .` против substring-мутанта rc=1 `CELLS=47 GREEN=36 RED=11`, например state-main и state-symlink-outside красны, но `state-substring-outside` зелена. Следовательно этот мутант в целом пойман соседними клетками, приписывать ловлю собственно данной клетке нельзя. `bash fixtures/gitw_predpolet/red_predpolet_071.sh --stabs` rc 0: `STABS=20 CAUGHT=20 RED=0`, все neighbour=True; стабы модели и реальные точечные мутации не тождественны.

`python3 -B tmp/j/gc_mutations.py` rc 0: omit-state → `old-census=True, new-census=False, gc-success=True`; print-live → `new-census=True, live-not-census=False, gc-success=True`; delete-fifo после печати → `census-preserves-all=False, gc-success=True`. Другие показанные поля во всех трёх случаях True. То есть свидетели различают не только вывод, но и фактическое удаление.

## Дополнительные реальные пробы

`python3 -B tmp/j/empty.py` rc 0: настоящий Git при чужом detached WT: rc=1 advanced=False; подставной git из PATH возвращает rc=0 и пустой `worktree list` — push rc=0 advanced=True; тот же подставной инструмент с exit 127 — rc=1 advanced=False, «список worktree не читается ... rc=127». Это атака полномочного оператора на PATH, не обычный пустой вывод настоящего Git в существующем репозитории и не доказанное нарушение защищённой границы. Ловец — CI/контроль среды; отдельно повторять как штатное состояние нельзя.

`python3 -B tmp/j/unicode.py` rc 0: автор `author` и `авторλ` — каждый push rc=0 advanced=True live=True, соответствующая ветка и каталог в Git porcelain. `python3 -B tmp/j/attack.py` rc 0: штатный state rc=0 advanced=True live=True; промежуточный симлинк базы, выводящий реальный каталог за заявленную каноническую базу, rc=1 advanced=False live=True. Это отказ выхода за границу, не свидетельство запрета симлинка самой базы.

`python3 -B tmp/j/missing.py` rc 0: живой WT rc=0 advanced=True; при физически отсутствующем зарегистрированном WT porcelain сообщает `prunable gitdir file points to non-existent location`, push rc=1 advanced=False, назван посторонний WT. `python3 -B tmp/j/multiple.py` rc 0: один допустимый rc=0 advanced=True; допустимый и detached вне базы — rc=1 advanced=False live=True, назван именно `stranger`.

`python3 -B tmp/j/branches.py` rc 0: совпадающий `Author` rc=0 advanced=True; каталог `author` при ветке `Author` rc=1 advanced=False; вложенный автор `author/sub` rc=1 advanced=False; живые деревья сохранены. `git check-ref-format refs/heads/wip/071/author..name` и `git check-ref-format 'refs/heads/wip/071/author name'` каждый rc=1 без вывода: настоящий Git эти ветки не создаёт.

Рецепт входа cwd независимо от временного файла: импортировать `provenance_071.py` через importlib, создать `World(base, 'repo')`, выполнить `world.agent('state-override-live')`, затем вызвать `run(['bash', world.tools / 'gitw', 'push', 'origin', 'main'], cwd=world.repo / 'scripts', env=world.env, check=False)`; получателя сравнить до/после через `git(world.origin, 'rev-parse', 'main')`. Повторить в отдельном World после указанной в таблице единственной замены.

`python3 -B tmp/j/alias.py` rc 0: canonical и внешний симлинк Git-регистрации на тот же canonical WT внутри разрешённой базы — оба rc=0 advanced=True live=True; различие с симлинком наружу зафиксировано выше.

## Исполненные двери

- `bash fixtures/_krasnye_071.sh` rc 0: `CELLS=47 GREEN=47 RED=0`; `честные клетки: 41/41 зелёные; стаб-пак 21/21 + дифф 21/21`. Вывод фоновой задачи обрезался до окончания: повтор с `set -o pipefail` и `tee tmp/j/full-071.log` rc 0, конец полного файла содержит именно указанный итог. Первый вывод не считался доказательством результата до получения полного транскрипта.

- `bash fixtures/gitw_predpolet/red_predpolet_071.sh --model` rc 0: `CELLS=47 GREEN=47 RED=0`.
- `python3 -B fixtures/gitw_predpolet/provenance_071.py --repo .` rc 0: `CELLS=47 GREEN=47 RED=0`.
- `python3 -B fixtures/gc_agent_branches/_state_census_071.py --repo .` rc 0: `CELLS=18 GREEN=18 RED=0`; `--stabs` rc 0: `STABS=2 CAUGHT=2 RED=0`.
- `bash scripts/verify_antiplacebo.sh --scope gc_agent_branches` первый запуск rc 1, 9/9, `FAIL дерево изменилось вне $WORK — файлы: ./tmp/j/path.py`: я одновременно создал probe, прогон недостоверен. Повтор без одновременных записей rc 0, `фикстур: 9 · предъявлено красным повторным прогоном: 9`.
- `python3 -B tmp/j/path.py` rc 0: честный SHA-инструмент push rc=0 advanced=True, подменённый `sha256sum` с exit 127 — push rc=1 advanced=False, живой WT сохранён.

- `bash fixtures/_krasnye_045.sh scripts/gitw` rc 0: `gitw/red_gitw_obmen.sh rc=0`, `итог: 1 файлов, провалов 0`.
- Канарейка И-5 ровно из frozen 016/5 rc 0, вывод пуст.
- `bash -n scripts/gitw_preflight_071.sh scripts/gc_agent_branches.sh` rc 0.
- shellcheck 0.11.0 на обоих файлах rc 1: SC2181 и SC2329 в preflight; тот же shellcheck на исходниках d7ee3db27 rc 1, те же два замечания.
- `bash scripts/check_ceilings.sh .` rc 0, `потолки в порядке`.
- `bash scripts/models_actual.sh --tsv --bind --session Adversary071` rc 0; `bash scripts/check_sud_model.sh --verdict adversary --trace tmp/j/trace.tsv --object 0f6bf5e1f1c3dee50ecbe408412f4d480e6626b9 --session Adversary071 --assigned-model openai-codex/gpt-6.1-terra` rc 0, «СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт adversary материализуется».

## Непроверенное

Полная атомарность проверки против параллельной подмены, другие инструменты вне PATH и дополнительные произвольные формы веток отдельно не испытывались; живой GitHub и CI вне предмета. Выше не утверждается зелёность непредъявленных проб.
