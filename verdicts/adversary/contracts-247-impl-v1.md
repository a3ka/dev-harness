accept
OBJECT=7bfe434d4c616de20d68341f86036cb377cd9921
СУД: repo=dev-harness; предмет=247; фаза=реализация; роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary247a; SHA=7bfe434d4c616de20d68341f86036cb377cd9921; предыдущий=нет

## Проверки

`B` ниже — `bash fixtures/workshop_project/done_metki_247/red_done_metki_247.sh`. Тяжёлые команды исполнялись последовательно с чистым окружением, своим HOME/TMPDIR и pinned shellcheck.

| Пункт | Результат |
|---|---|
| а | Частично: `B --repo .`, rc 0, `KLETKI 24 KRASNYH 0`: совпадение, отсутствие, другой blob, неверный call, префикс, uppercase, plain, чужие путь и предмет. Обе положительные роли и хотфикс ставят тег, отказы — CONFLICT без тега. Клетки регресса 231 дополнительно проверили numbered, explicit и legacy. |
| б | Частично: клетки worktree, subject, no-origin зелёные; чтение пары из одного commit проверено по коду. Собственные мутанты чтения рабочего дерева и проекта обнаружены. |
| в | Частично: свой `registry_attacks.py` построил Git-миры `make_world(..., 'hit-review')`: контроль с валидной записью rc 0 с annotated tag; nested duplicate key, два документа, NaN, BOM, NUL, лишнее поле, плохой map, длинный и Unicode call — каждый rc 1, stderr ровно `done: VERDICT_ROUND_CONFLICT: review: verdicts/review/contracts-777-impl-3.md`, тегов нет. |
| г | Частично: numeric-review/adversary rc 0; невалидный реестр и прочие отказные клетки rc 1, точный CONFLICT. Мутант с отсутствующей командой вместо jq для извлечения реестра отвергается положительной клеткой, см. ниже. Отсутствие каждого инструмента независимо не проверено. |
| д | `git show origin/owner/stable-16-done-call-blobs:config/done_call_blobs.tsv` и Python-сравнение: `TSV 7 REGISTRY 7 MATCH True` (blob, call, основание, author, date, owner_ref и отсутствие map). Поиск `done_call_blobs` в scripts/config не обнаружил чтения TSV. |
| е | Восемь независимых мутаций production, у всех `bash -n` rc 0. Адресное исполнение `probe.suite` краснит prefix, worktree, duplicate blob, call из имени, subject, duplicate JSON key и отсутствующую команду. Отключение schema validation пережило все 24 клетки; см. остаток. Штатные модель и стабы зелёные в сдаточном листе. |
| ж | `git log` и diff: implementer, architect и orchestrator меняли свои зоны. `gen_ci_steps.sh --check`, `check_ci_weights.sh`, `check_spec_ready.sh`, `check_provodka.sh --grammar`, `check_threat_model.sh`: цепочка rc 0. Сравнение CI-строк с 105f3fa40: добавлены только возвраты 224/231/236 `--repo .` и 236 `--regression`. `check_sdacha.sh . contracts/247-done-nechislovye-metki-vyzova.md --run` rc 0: `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=2)`. |

Регрессии: `bash fixtures/workshop_project/done_round_compat_231/red_done_round_compat_231.sh --repo .` rc 0, `KLETKI 130 KRASNYH 0`; `bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .` rc 0, `KLETKI 100 KRASNYH 0`; `bash fixtures/workshop_project/okna_istorii_236/red_okna_istorii_236.sh --repo .` rc 0, `КЛЕТКИ 70 КРАСНЫХ 0`, `--regression` rc 0. Эти команды запускались в цепочке `&&`.

Мутации с адресным результатом: prefix / prefix-blob-review, worktree / worktree-registry-review, duplicate / duplicate-blob-review, call из имени / call-mismatch-review, subject / subject-registry-review, duplicate-key / duplicate-key-registry — каждая RED `RC,DIAGNOSIS,TAG_ON_REFUSAL`, raw rc 0 вместо ожидаемого 1. Замена jq на несуществующую команду в ветви чтения записей: hit-review RED `RC,PIPES,ANNOTATED_TAG`, raw rc 1 с CONFLICT вместо ожидаемого 0. Каждая мутация проверена отдельно, чистый production до этого прошёл все 24 клетки. Синтаксический отказ не считался поимкой.

## ОСТАТОК К-08 — проверка схемы не защищена батареей

`config/judges-policy.json` задаёт `testFinding=residual`: замечание к тесту при честном production, не блок реализации. Ловец — architect, оценка честности — reviewer.

В исходном production заменить единственную строку `VALIDATE_STD_PINS="$__root/ops/server/validators.tsv" bash "$SELF_DIR/validate_std.sh" json "$__schema" "$__file" >/dev/null 2>&1 || return 0` на `: # schema validation removed`. `bash -n` мутанта rc 0. Вызов `probe.suite` из `fixtures/workshop_project/done_metki_247/probe.py` с байтами этого мутанта и всем `CASES` дал rc 0, `SCHEMA_MUTANT KLETKI 24 KRASNYH 0`. Это тот же оракул, что `B --repo .`; production файл и батарея не менялись.

Различающий вход — опубликованный реестр с обычной корректной адресной записью и лишним ключом `"alien": 1` у неё: контракт 247 И5 и схема запрещают лишние поля. Независимый синтетический мир использует `probe.make_world(home, 'hit-review')`, добавляет `json.loads(facts['registry'])['exceptions'][-1]['alien'] = 1`, сериализует JSON и устанавливает его через `probe.install247`. Честный production: rc 1, stderr `done: VERDICT_ROUND_CONFLICT: review: verdicts/review/contracts-777-impl-3.md`, тега нет. Мутант: rc 0, stderr пуст, тег `done/contracts/777/1`. Контроль без лишнего поля: rc 0 и annotated tag. Сам по себе зелёный мутант не доказывает дефекта честного production.

## Границы

Не утверждается исчерпывающая проверка всех значений blob, git-окружения, TOCTOU, симлинков, submodule, будущих refs и всех регрессов других семейств. Модель угроз явно выводит компрометацию Git/PATH и полномочного писателя за границу. `НЕ ЗАЩИЩАЕТ` не содержит адресованных adversary строк `К-NN`; соответственно обязательных строк остатка с таким ловцом нет.
