accept
OBJECT=6af267a1371d41ef4b115103fa1d54385a324a81
СУД: repo=dev-harness; предмет=248; фаза=реализация; роль=adversary; вызов=1; сессия=Adv248a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=6af267a1371d41ef4b115103fa1d54385a324a81

## Область и контроль

Суд именно указанного OBJECT; доказанного нарушения production в проверенных состояниях не обнаружено. `pre_judge.sh setup --repo "$PWD" --object 6af267a1371d41ef4b115103fa1d54385a324a81 --subject 248 --role adversary` rc 0. `git ls-remote origin refs/heads/wip/int-248/impl/orchestrator` rc 0: фактический tip `f668b660d0368586ca4b0dc5b846074aa1258e0c`, не OBJECT; `git log OBJECT..origin/wip/int-248/impl/orchestrator` rc 0: один более поздний commit architect 235, меняющий только census 235. Носитель не подменялся; расхождение передать оркестратору. SourceCanon не объявлен.

Прогоны последовательно в `env -i` с PATH, HOME=$PWD/tmp/h, TMPDIR=$PWD/tmp/t, LANG=C.UTF-8, GIT_CEILING_DIRECTORIES=$PWD/tmp и VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck. B = `bash fixtures/workshop_project/done_perenos_248/red_done_perenos_248.sh`.

- `B --repo .` rc 0: `CELLS 43 FAILURES 0 RED_CELLS`. Честный hit rc 0; same-object и same-object-broken-registry rc 0; неправильные blob/from/to, чужой предмет, пустой реестр, рабочее дерево/неопубликованный HEAD установки, HEAD проекта, no-origin, дубли ключа/пары, лишние и битые поля, отсутствующая/битая схема и FAIL/отсутствующий OBJECT — поимённо GREEN с RAW_RC 1. CRLF, эквивалентный JSON, длинный owner и future-installation-tags — GREEN RAW_RC 0. Батарея проверяет полные трубы и annotated tag/HEAD.
- Пять независимых мутаций в tmp-копиях production, по одному запуску `B --repo <копия> --case <case>`: удаление сравнения blob / same-text-new-blob, from / wrong-from, to / wrong-to и чтение рабочего файла вместо опубликованного blob / installation-worktree — каждый rc 1, `RED RC,TRANSFER_DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0`. Подмена `print(row["owner_ref"])` константой R-9999 / long-owner: rc 1 `RED TRANSFER_DIAGNOSIS RAW_RC 0`. Честные соседние клетки и hit зелёные в полном контроле. Мутации — в копиях, не предмет.
- Дополнительные миры из `probe.make_world`/`probe.install`, настоящий CLI: BOM перед JSON — rc 1, stdout пуст, прежняя диагностика «требуется тот же объект», тега нет, HEAD не меняется. Git-обёртка возвращает пустой stdout и rc 0 только для `origin/main^{commit}` — такой же отказ rc 1 без тега, HEAD прежний. Удаление `validate_std.sh` из одноразовой установки — rc 1 `done: DONE_FORMS_CONFIG`, stdout пуст, тега нет, HEAD прежний: отказ происходит на более ранней проверке форм, не заявляю, что отдельно испытано отсутствие jsonschema именно при переносе. В честном обычном классе, с валидной записью для разных объектов, rc 0, stdout/stderr пусты, done-тег создан, HEAD прежний: перенос не объявлен.

## Остаток проверки — architect

СОВЕТ, К-09: `НЕ ЗАЩИЩАЕТ` контракта не назначает adversary ловцом ни одной строки; обязательных строк остатка с таким ловцом нет. Отдельно обнаружена ограниченность батареи: её конструктор `probe.py:make_world` создаёт только рисковый класс. В tmp-копии изменил единственное `if [ "$risk_class" = "рисковый" ]; then` на условие, допускающее также `обычный`. `B --repo <копия> --case hit` rc 0:
```
REPO hit GREEN  RAW_RC 0
CELLS 1 FAILURES 0 RED_CELLS
```
В собственном обычном мире, построенном тем же конструктором с `contract_text('обычный', 'станция')`, эта мутация дала rc 0 и сообщение переноса с R-9999 и тег done; честный обычный сосед выше сообщения не даёт. Источник входа — поддерживаемый обычный класс, ошибочный механизм — расширение существующего предиката риска. Полную батарею против этой мутации не запускал; заключение о ней по исполнению ограничено адресной клеткой, но все 43 клетки конструктора имеют один и тот же рисковый класс. По policy testFinding=residual это совет о проверке, не дефект честного production. Ловец — architect: добавить различающую обычную клетку и честного соседа.

## Непроверенное

Не запускались весь `--stabs`/старые 201/224/231 и отдельные регрессы duplicate round, ПРОВОДКА, tagger; не построены отдельные случаи отсутствия jq/jsonschema, индекс установки, не-потомок from/to, работа валидатора с кодом 127 на стадии переноса и from==to в записи при разных объектах. Само равенство OBJECT проверено полной батареей. Точечные мутации не заменяют полный поиск. Подлинность слова владельца и компрометация установки/PATH — объявленная доверенная граница, не блок.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Adv248a` rc 0, полный stdout:
```
adversary	openai-codex/gpt-6.1-terra	allowed	Adv248a	6af267a1371d41ef4b115103fa1d54385a324a81
adversary	openai-codex/gpt-6.1-terra	allowed	Adv248a	6af267a1371d41ef4b115103fa1d54385a324a81
```
