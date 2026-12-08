FAIL
OBJECT=52a08da5e1dca4132150fdde3ff36da5aac39fa7
СУД: repo=dev-harness; предмет=245; фаза=реализация; роль=adversary; вызов=1/2; сессия=Adv245a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=52a08da5e1dca4132150fdde3ff36da5aac39fa7; предыдущий=нет; исключение=нет

## Как судил

Клон судьи: /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Adv245a, ветка wip/245/adversary, OBJECT выше; setup pre_judge rc 0 (JUDGE_SCRATCH=<копия>/tmp/j). Модель-план: config/agent_models.json roles.adversary=advisor, tiers.advisor.model=@gpt-terra → openai-codex/gpt-6.1-terra. Модель-факт: `bash scripts/models_actual.sh --tsv --bind --session Adv245a` rc 0 → `adversary	openai-codex/gpt-6.1-terra	allowed	Adv245a	52a08da5…` (двойная строка — два события model_change одной сессии). Мутации кода — только в одноразовых клонах с собственным .git (`mutation-*`, `doorprobe-clone`, `predecessor`) вне своей копии git-метаданных; TMPDIR раннеров — /tmp/dev-harness-verify/Adv245a/tmp вне копии.

Позитивный контроль: B --repo . → CELLS 27 FAILURES 0 (rc 0); B --model → rc 0; B --stabs → rc 0 (24/24, ЖИВЫХ 0); B --catalog → CELLS 27 STABS 24; B --sintaksis rc 0 (VALIDATE_STD_SHELLCHECK= pinned 0.11.0); context.py rc 0. SDACHA авторская строка 11 («Before … --repo . · 1») устарела после приземления реализации: check_sdacha --run → ОТКАЗ строка 11 rc=0 ≠ заявленного 1 (свидетельство было честным до реализации, но SDACHA не обновлена при ленде — остаток теста, не production).

## Блок 1 (БЛОКИРУЕТ): И1 — перевод строки в basename выносит чужой файл за зону молча

ОБЯЗАТЕЛЬСТВО: contracts/245-odin-klass-dyry-sessii.md И1 — «каждый basename вне [A-Za-z0-9._-]+ пропускается со строкой stderr ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED <basename>; остальные строки побайтно прежние»; отказ явного неконформного --session сохранён (174).

СОСТОЯНИЕ: зона HARNESS_SESSION_HOME с журналом `bad\nForged.jsonl` (только заголовок `{}\n`, модель-событий НЕТ) и в РАБОЧЕМ КАТАЛОGE запуска файл `Forged.jsonl` с валидной трассой critic/test/model-A и OBJECT=aaaa…; вызов `bash scripts/models_actual.sh --tsv --bind --session Forged` (и массовый `--tsv --bind`) из этого cwd.

НАБЛЮДЕНИЕ (сырой вывод, воспроизводимо дважды): rc 0, stdout `critic\ttest/model-A\tallowed\tForged\taaaa…aaa\n`, stderr ''. Дверь `--session Forged` возвращает «найденную» сессию, которой в зоне НЕТ; SESSION_ID_SKIPPED не печатается; содержимое взято из файла вне зоны. Тот же эффект без --session: `bad\nForged.jsonl` + `Forged.jsonl` в cwd → строка TSV `…allowed\tForged…`. Воспроизведения: tmp/forged.py, tmp/forged_explicit.py, tmp/forged_bound.py (все rc 0 с подделанной строкой). Для воспроизведения без сохранения scratch-скриптов:

```bash
python3 -B -c 'import pathlib,tempfile,subprocess,os,json; r=pathlib.Path.cwd(); b=pathlib.Path(tempfile.mkdtemp(dir=r/"tmp")); z=b/"zone"; z.mkdir(); (z/"bad\\nForged.jsonl".replace("\\n", "\n")).write_text("{}\n"); d="{\"agent\":\"critic\"}\n{\"type\":\"model_change\",\"model\":\"test/model-A\",\"resolvedModelIsFallback\":false}\n"+json.dumps({"type":"message","message":{"role":"user","content":[{"text":"OBJECT="+"a"*40}]}})+"\n"; (b/"Forged.jsonl").write_text(d); p=subprocess.run(["bash",str(r/"scripts/models_actual.sh"),"--tsv","--bind","--session","Forged"],cwd=b,env={**os.environ,"HARNESS_SESSION_HOME":str(z)},capture_output=True,text=True); print(p.returncode,repr(p.stdout),repr(p.stderr))'
```

КЛАСС: К-09/К-10 — путь-склейка `find -printf '%T@ %p' | sort | cut -d' ' -f2` режет пути по `\n`, и осиротевший хвост `Forged` резолвится относительно cwd (`$f` = `Forged.jsonl`, jq читает `./Forged.jsonl`); неконформный basename исчезает без предупреждения, а допустимым именем становится любой файл в cwd. Граничная матрица tmp/boundaries.py: `..`, `\r`, TAB, ссылка, вложенные каталоги, NFC/NFD, CR и TAB: неконформные файлы пропускаются с предупреждением; `..` и ссылка допускаются. Символ NUL не может быть частью имени файла на Linux. Ошибка наблюдена для `\n`.

СВОЙСТВО ЗАКРЫТИЯ: массовому отбору и явному `--session` запрещено склеивать пути через перевод строки: пути с `\n` обязаны либо пропускаться с `SESSION_ID_SKIPPED <полный basename>`, ; файл вне HARNESS_SESSION_HOME не может стать источником строки TSV; красная клетка батареи обязана включать `\n` в basename и файл-двойник в cwd.

Проверка регрессии на предшественнике: та же пара на ab33301a0 (клон predecessor) даёт идентичный rc 0 и ту же подделанную строку — дефект НЕ внесён реализацией 245, он существовал до неё. Но контракт 245 объявил И1 своим инвариантом на всём алфавите «вне [A-Za-z0-9._-]+»: перевод строки входит в отрицание, а предупреждение для него не выдаётся никогда. Это незакрытое обязательство ИМЕННО 245, а не только давний дефект.

## ОСТАТОК (СОВЕТ, ловец architect): тихий пропуск TAB-named сессий даёт зелёную батарею

ОБЯЗАТЕЛЬСТВО: И1 «каждый basename вне алфавита пропускается СО СТРОКОЙ stderr ПРЕДУПРЕЖДЕНИЕНИЕ: SESSION_ID_SKIPPED»; мутация проверяет достаточность приёмки, а не утверждает дефект честного production-кода для TAB.

СОСТОЯНИЕ: одноразовый клон mutation-selective (собственный .git; замена в scripts/models_actual.sh блока печати предупреждения на `case "$_session" in *$'\t'*) ;; *) printf 'ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED…' ;; esac; continue` — т.е. для basename с TAB предупреждение ПОДАВЛЕНО, остальные печатаются).

НАБЛЮДЕНИЕ: полный прогон `bash fixtures/…/red_odin_klass_dyry_245.sh --repo <клон>` → rc 0, CELLS 27 FAILURES 0 (артефакт artifact://830). Прямой прогон скрипта клона (tmp/tabprobe.py): honest stderr `ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED bad\tname`, selective stderr '' — ослабление наблюдаемо, батарея его не видит. Источник входа: подмножество того же класса, что породил предмет (чужой непредставимый basename в массовой трассе — измерение оркестратора 07.12: не-ASCII уже рушил трассу; TAB-имя достижимо тем же механизмом порождения, что и `Judge245Б`). Источник ошибочного механизма: клетка trace-mixed проверяет ровно один неконформный литерал `Judge245Б` и одно предупреждение побайтно.

КЛАСС: К-08 — клетка не покрывает этот вход; по judges.policy.testFinding=residual замечание только к тесту при честном production для TAB не блокирует само по себе.

СВОЙСТВО ЗАКРЫТИЯ: батарея обязана содержать клетку, где в массовой зоне лежат ≥2 разных неконформных basename (например не-ASCII и управляющий символ) и stderr свертывается в МНОЖЕСТВО предупреждений, а не в один побайтный литерал; мутация, подавляющая предупреждение для любого подмножества алфавита, обязана краснеть.

Допустимый ID `..` с файлом `...jsonl` штатно возвращает ID `..`; сам по себе этот результат не является обходом. Утрата ограничения зоной доказана отдельно в Блоке 1.

## Что чисто

И2 (GC): gc-wide/gc-small/gc-error зелёные; ранний выход awk восстановлен мутацией early-reader → GC_SIGPIPE (141) пойман; gc-swallow (гашение предметного отказа) пойман с честным соседом; семейства 016/026/030-производные red_zhnets_* rc 0; не удаляет живое (t-жнец клетки зелёные). Побочные прогоны: red_zhnets_aktiv_vyzhivaet/red_zhnets_reap_stale/red_zhnets_tracked_netrogat — rc 0.

И3 (class-check/кеш): B --repo . зелёный по cache-*; отдельные прогоны на реальном модуле: повтор класса между двумя предметами одного scope без арбитра → `ОТКАЗ: ODIN_KLASS К-06` rc 1 стабильно (tmp/cacheworld2.py, run 0/1); тёплый negative-cache с ПОДМЕНЁННОЙ записью {'rc':1,'stdout':'forged',...} (digest честно пересчитан) восстанавливается как historical-invalid и НЕ меняет итог — предупреждение перепечатано, разрешение не выдано (tmp/cacheworld.py); повреждение negative-строки ('broken') → холодный пересчёт с прежним предупреждением (tmp/cachecorrupt.py); тёплый кеш не меняет результат от будущих frozen-тегов (cache-future: parser_exec 0, тождественный вывод), новый достижимый critic-вердикт добавляет ровно своё предупреждение (cache-future-verdict); инвалидации OBJECT/грамматики/HEAD живые (OBSERVED after=2).

И4/И5 (spawn-guard): ровно один вызов двери (hook-once; double-door/door-argv-changed пойманы); терминальная причина — первая `ОТКАЗ: `/`NOT_IMPLEMENTED: `, предупреждение не причина (warning-is-reason пойман); rc2 без терминальной строки → OTKAZ страж замка сломан; пустой stderr при rc1 → сломан; rc127 → сломан; rc1 'unexpected message' (голая строка без префикса) принимается причиной — развилка автора (157-семантика) задокументирована в коде и задании, отдельной клеткой не прикрыта, но И4-требование «первая строка ОТКАЗ:/NOT_IMPLEMENTED» выполняется, голая строка — 157-совместимость, СОВЕТ; таймаут бюджет/TERM→KILL/внук/event-file — клетки зелёные, 8 последовательных tool_call = 8 вызовов двери, residual events 0 (tmp/parallelhook.py); ODIN_KLASS_SPAWN_TIMEOUT_MS: 0/99/1/1800001/-5/2.5/1e3/' 500' → ODIN_KLASS_TIMEOUT_CONFIG, 100/'0001000' → допустимы (tmp/timeoutprobe.py — ведущие нули допускаются, это десятичное целое, СОВЕТ при желании); map timeout 1500 (old-map-budget пойман с '[180, 180]').

Инструмент мимо PATH: нет jq → rc 2 NOT_IMPLEMENTED (tmp/pathmissing.py) — отсутствующий инструмент не считается успехом.

Соседние scoped семьи: 104 (17/17 стабов, 6 барьеров rc 0), 174 (все клетки ok, стабы пойманы), 215, 222 (SUBJEKT 222: KLETKI 83 KRASNYH 0), 235 (все наблюдённые клетки rc 0, прогон срезан по таймауту судьи на ~250-й клетке из ~300+, красных не встречено; полная затратность — оркестраторская), 140 (rc 0), 171/239 — см. непроверенное.

## Остаток теста (СОВЕТ, ловец architect)

SDACHA.md строка 11 заявляет `B --repo . · 1` — после приземления реализации check_sdacha --run отказывает (rc 1, «строка 11: фактический rc=0 ≠ заявленного 1»). Форма листа не переведена в пост-ленд состояние; ловец — architect/orchestrator при обновлении SDACHA (остаток теста, testFinding=residual, production чист).

## Непроверенное

- 171/239 полные scoped-прогоны: попытка rc 2 «usage» (драйвер требует --repo), повтор с --repo <копия> ещё исполнялся к моменту коммита вердикта (bg_210); суд по И3 вёл на реальном модуле собственными мирами (выше), так что непроверенным остаётся только целостность соседних батарей, не семантика 245.
- Живой станционный --sudit-замер под нагрузкой — обязанность оркестратора по контракту.
- 235-хвост (~50 клеток после среза таймаута) — красных не наблюдалось, полный прогон не завершён в бюджете вызова.

## Карта классов

К-01: чисто — B --catalog/--sintaksis/context.py rc 0; SDACHA-остаток в «Остаток теста».
К-02: чисто — вход: задание + source.json (frozen census 142/113 при --catalog на HEAD).
К-03: чисто — замены 104/140/239 по таблице R-0756; 174-семья зелёная после изменений.
К-04: чисто — зоны контракта; вердикт в verdicts/adversary/, коммит identity adversary.
К-05: ссылка — SDACHA строка 11 относится к дореализационному миру; фактическое расхождение описано в остатке, не самостоятельный блок.
К-06: чисто — rc 2 NOT_IMPLEMENTED при отсутствии jq/снимка; budget-мутации не дают ложной красноты.
К-07: чисто — B --repo . и B --model: rc 0, CELLS 27 FAILURES 0.
К-08: ссылка — слабость теста для TAB: ОСТАТОК, ловец architect; production-дефект newline см. Блок 1.
К-09: блок — Блок 1: вид входа `\n` в basename и явный отбор вне ZONE не покрыты.
К-10: блок — Блок 1: наблюдаемый эффект (предупреждение) отсутствует, а stdout подделан файлом вне зоны.
К-11: чисто — ожидания TSV в памяти до вызова; оракул не читает диск субъекта.
К-12: чисто — штатный jq/grep/sed, самописного парсера нет.
К-13: н/п — секретов в предмете нет.
К-14: ссылка — TAB-мутация неправомерна, а не честная эквивалентная запись; замечание к тесту остаётся в очереди architect.
К-15: чисто — CELLS 27 STABS 24 из source.json; context.py: FROZEN_SOURCES 142 INTERSECTIONS 113 CELLS 27.
К-16: чисто — рисковый класс обоснован; same-uid граница названа в НЕ ЗАЩИЩАЕТ.
К-17: н/п — инструмент станции, модели 188 нет.
