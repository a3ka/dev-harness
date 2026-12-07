accept
OBJECT=f529ce924d94b76d30cf2f678ccaaf18facd9db7
СУД: repo=dev-harness; предмет=140; фаза=реализация v8; роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary140; SHA=f529ce924d94b76d30cf2f678ccaaf18facd9db7; предыдущий=verdicts/adversary/contracts-140-impl-v7.md (accept на прежней версии); исключение=нет

## Приёмка

Копия `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Adversary140`, HEAD до суда равен OBJECT. W = `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh`.

- W `--model`: rc 0, `MODEL_KLETKI 244 KRASNYH 0`; `--sintaksis`: rc 0, `SINTAKSIS FILES 117`; без флага: rc 0, `KLETKI 245 KRASNYH 0`, `CLOSURE_SVJAZI 6 ZHIVYH 0`. В чистой среде `env -i PATH=/usr/bin:/bin HOME=<копия>/tmp/j TMPDIR=<копия>/tmp/j W --model`: rc 0, 244/0.
- W `--closure-stabs`: rc 0, `CLOSURE_CONTROL CELLS=3 COPIES=2 KRASNYH=0`, `CLOSURE_SVJAZI 6 ZHIVYH 0`.
- `python3 fixtures/workshop_project/odin_agent_140/object_140.py --prepare`: rc 0, `PREPARE published ok`, `PREPARE leak ok`, `PREPARE unpublished ok`.
- `bash fixtures/workshop_project/odin_agent_140/stancija_odin_agent_140.sh`: rc 0, `PROB VSEGO 45 KRASNYH 0`, включая p08 гонка, p15–p20 isolated.
- F `process_ekrany_140.py --preflight --repo . --evidence <копия>/tmp/ev`: rc 0; `--model`: rc 0, `F0_RESULTS CHECKS=33 BAD=0`; `--stabs`: rc 0, 58/0; `--repo .`: rc 0, 33/0.
- `bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta`: rc 0, 4/4. `bash scripts/check_provodka.sh . contracts/140-odin-agent-na-predmet.md`: rc 0. `bash -n scripts/pre_judge.sh` и shellcheck 0.11.0: rc 0, без сообщений.
- `bash scripts/run_ci_lane.sh check:pre_judge-172-family-selftest`: rc 0, опубликованный prepare и ff_sync зелёные, nonff_sync отказал; `check:pre-judge-leak-185-family-selftest`: rc 0, все семь перечисленных стабов caught.
- `git diff --name-only 023eff3da f529ce924d94b76d30cf2f678ccaaf18facd9db7`: восемь файлов architect в `fixtures/workshop_project/odin_agent_140/` и `scripts/pre_judge.sh`; `git log --format=%h:%an:%s 023eff3da..f529ce924d94b76d30cf2f678ccaaf18facd9db7`: f529ce924 и 18fd4b1fc — architect, 8d040eb75 — implementer; всё в соответствующих frozen-зонах.

## Атаки

Эксперименты выполнялись в одноразовых мирах под копией, без правки OBJECT. Для каждой адресной мутации сначала прогнана идентичная дверь с теми же соседями; `[]` означает, что клетка не нашла расхождений. Вызовы ниже — `env TMPDIR=<копия>/tmp/j PYTHONDONTWRITEBYTECODE=1 python3 <копия>/tmp/j/<имя>.py`; scratch не входит в коммит.

| Мутация → вход | Наблюдение |
|---|---|
| `prepare_mutations.py`: дополнительный START либо EXTRA в успешном prepare | оба раза `PREPARE published BAD ... ledger_ok=False`, `MUTATION_RC 1`; leak/unpublished по-прежнему ok. Честный исходный prepare 3/3 ok. |
| `refusal_probe.py`: молчаливый rc 1, rc 127, другая причина, rc 0 | каждую из четырёх обманных дверей отвергли все n01/n10/n21: точный stderr обязателен, а для 127/0 также неверен rc. Контроль настоящей двери: W и closure control выше. |
| `mutation_probe.py`: s100, s105 → n01 | оба текста изменены; честная копия `[]`; мутант rc 0 вместо 1, пустой stderr и лишний START, n01 красна по всем наблюдаемым эффектам. |
| s110 → n08 | текст изменён; контроль `[]`; rc 0, пустая причина и лишний START вместо PROFIL_NEDOSTUPEN. |
| s111 → n08 | текст изменён; контроль `[]`; rc 1, но `PAUZA_VLADELTSA` вместо `PROFIL_NEDOSTUPEN`, n08 красна именно по причине. |
| s113 → n22 | текст изменён; контроль `[]`; rc 0 и лишний START вместо отказа по внешнему файлу. |
| `lock_probe.py`: снять mutex → b04 | контроль `[]`; мутант: `гонка: исходы [0, 0] ≠ [0, 1]`. |
| убрать проверку дубля → b02 | контроль `[]`; мутант rc 0, нет DUBL_V_PAKETE, два START и занятие. |
| пустой items разрешён → g04 | контроль `[]`; мутант rc 0 вместо 1 и нет BITYJ_VHOD. |
| `rollback_probe.py`: преждевременный START в цикле решения | честная дверь на пакете из свободного 141 и занятого 142: rc 1 RABOCHIJ_ZHIV, ledger_unchanged True; мутант rc 1 с той же причиной, ledger_unchanged False. b03 красна `START-строк 3 ≠ 2`; b07 не красна, поскольку отказ изоляции случается раньше мутации. |
| отказную функцию `otp` заменить return → b03 | b03 остаётся зелёной: сценарий b03 выдаёт предупреждение RABOCHEGO_NET и пропускает пакет, а не вызывает otp; эта мутация не доказывает проверку отката b03. |

Отдельный прогон клеток на поставленной двери через `probe.progon` с closure=True: `o02-neotmenjaemyj-zanyato_resheniem` → `[]` и stderr `ОТКАЗ: ZANYATO_RESHENIEM ...`; q20 пустой merge, q29 и q30 frozen-риск → `[]`; q30 выдаёт ADVERSARIJ_DO_REVJUERA. Это не независимая новая реализация этих оракулов.

## Находки и границы

БЛОК: доказанного нарушения production на OBJECT не обнаружено. Зелёная b03 на возврате `otp` выше не выдаётся за проверку мутации: этот вход не достигает изменённого отказа. ОСТАТОК, ловец architect: дополнить отдельным сценарием отката пакета после принятия первого item и отказа последнего; имеющаяся b07 проверяет другую точку отказа, b03 в текущей семантике проверяет предупреждение и последующий успех. Честный сценарий с занятым последним item и мутант наблюдались выше, но отдельный полный W против этого синтетического мутанта не запускался.

ОСТАТОК: К-09 — пронос isolated и изоляция настоящего omp; на станционном синтетическом tool_call p15–p20 зелёные (`PROB VSEGO 45 KRASNYH 0`), живой omp не запускался, поэтому фактическая изоляция не доказана. ОСТАТОК: К-10 — намеренное чтение полномочным процессом другого checkout вне sandbox; q21–q23 в W зелёные, целенаправленный полномочный выход за границу не испытывался. Обе границы и ловцы названы в `НЕ ЗАЩИЩАЕТ` frozen 140/8.

Не проверены: полномочная подмена внешних refs/журналов и настоящее окно гонки ref после решения; живой GitHub и 016 вне предмета; исчерпывающий анализ всех 446 добавленных строк source.json и все 18 переназначенных связей на независимом свидетельстве; остальные классы обманных заглушек сверх предъявленных; отдельный эксперимент с fast-forward под глобальной Git identity в чистом клоне. Тестовые миры и synthetic hook не являются живым запуском omp.

## Итог мутаций и свидетельство модели

W --stabs: rc 0; SVJAZI 212, MODEL_ZHIVYH 0, SUBJEKT_TOZHDESTVO 148 POJMANO 0, SUBJEKT_SVJAZI 212. Слой тождественной копии отвергает ложное красное из-за общей поломки копии; это не доказывает каждого из 212 причинно без отдельного прогона.

models_actual.sh --tsv --bind --session Adversary140: rc 0, две одинаковые строки adversary / openai-codex/gpt-6.1-terra / allowed / Adversary140 / f529ce924d94b76d30cf2f678ccaaf18facd9db7. check_sud_model.sh с этим trace, OBJECT, session и assigned-model: rc 0, СУДЬЯ СВОЕЙ МОДЕЛИ: вердикт adversary материализуется.

Первый запуск rollback_probe.py: rc 1, AssertionError из-за неоднозначного текстового якоря; после уточнения якоря повтор rc 0, результаты приведены выше. Попытка дописать этот раздел shell-командой с неэкранированными кавычками: rc 1, SyntaxError; байты вердикта не изменились, раздел записан исправленной командой.
