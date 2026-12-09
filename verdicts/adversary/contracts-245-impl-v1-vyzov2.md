FAIL
OBJECT=0331193a57cfa82ef18fe387e3b65d2615c55940
СУД: repo=dev-harness; предмет=245; фаза=реализация; роль=adversary; вызов=2/2; сессия=Adv245b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=0331193a57cfa82ef18fe387e3b65d2615c55940; предыдущий=verdicts/adversary/contracts-245-impl-v1-vyzov1.md; исключение=R-0805/V-0372

## Как судил

Узкий вызов по ночной санкции R-0805/V-0372: только закрытие блока 1 вызова 1, достаточность новых клеток и регрессии ремонта. Широкие обходы И2–И5 не повторялись — новых оснований (изменение семантики GC/кеша/spawn в ремонтной дельте) нет; дельта ремонта = scripts/models_actual.sh (NUL-безопасный список трасс), клетки bind-newline-basename/bind-multi-bad-basename, стабы newline-splice/tab-warning-suppressed, SDACHA.

Клон судьи: /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Adv245b, ветка wip/245/adversary, OBJECT выше; `bash scripts/pre_judge.sh setup --repo "$PWD" --object … --subject 245 --role adversary` → rc 0 (OBJECT/JUDGE_SCRATCH/JUDGE_BRANCH). Модель-план: config/agent_models.json roles.adversary=advisor, tiers.advisor.model=@gpt-terra → openai-codex/gpt-6.1-terra. Модель-факт: `bash scripts/models_actual.sh --tsv --bind --session Adv245b` rc 0 → `adversary	openai-codex/gpt-6.1-terra	allowed	Adv245b	0331193a…` (две строки — два события model_change). Мутации кода — только в одноразовых клонах с собственным .git (mutation-newline/tab/nonascii/once) под своей копией; TMPDIR раннеров — /tmp/dev-harness-verify/Adv245b/tmp вне копии. Прогоны батареи — последовательные, кроме оговорённого параллельного пакета (см. Совет 1).

## Позитивный контроль (всё зелёное, rc 0)

- `B --repo .` → CELLS 29 FAILURES 0 (126 с).
- `B --model` → CELLS 29 FAILURES 0.
- `B --stabs` (последовательный прогон) → STABS 26 ЖИВЫХ 0, у всех NAMED_RED True и HONEST_NEIGHBOR True, включая новые newline-splice (BIND_NEWLINE: явный и массовый вызовы дают rc 0 с подделанной строкой `critic	test/model-A	allowed	Forged	aaaa…`) и tab-warning-suppressed (BIND_WARNINGS без TAB-строки).
- `B --catalog` → rc 0 CELLS 29 STABS 26, FROZEN_SOURCES 142 INTERSECTIONS 113.
- `B --sintaksis` (VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck) → rc 0; `python3 -B …/context.py` → rc 0.
- `bash scripts/check_sdacha.sh . contracts/245-odin-klass-dyry-sessii.md --run` (SDACHA_TIMEOUT_SEK=3300 SDACHA_BUDZHET_SEK=3300, тот же shellcheck) → rc 0 «СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=3)» — остаток SDACHA вызова 1 закрыт, строка 11 актуализирована честно.
- Соседние scoped семьи: `_krasnye_104.sh` rc 0 (стаб-пак 17/17 поймано); `red_session_174.sh` rc 0 (KLETKI=15 KRASNYH=0); `red_otkaz_po_soderzhaniyu_215.sh` rc 0 (все клетки ok, followup-content ok); `red_lyubaja_model_222.sh` rc 0 (SUBJEKT 222: KLETKI 83 KRASNYH 0).
- Регрессия выхода на нормальных именах против предшественника 52a08da5 (клон, та же зона Beta/Alfa, по два model_change): `--tsv`, `--tsv --bind`, `--tsv --bind --session Alfa`, `--all` — rc и stdout/stderr побайтно идентичны; порядок «новые первыми» сохранён (Beta mtime 2000 раньше Alfa 1000); 2 события → 2 строки TSV.

## Закрытие блока 1 вызова 1 — заявленный сценарий закрыт

Воспроизведён прежний мир (зона `bad\nForged.jsonl` с `{}`, в cwd — `Forged.jsonl` с полной трассой critic/test/model-A и OBJECT=aaaa…):

- `--tsv --bind --session Forged` → rc 2, stdout '', stderr `NOT_IMPLEMENTED: сессия не найдена: Forged` — файл из cwd не читается.
- массовый `--tsv --bind` → rc 2, stdout '', stderr `ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED bad\nForged\nNOT_IMPLEMENTED: model_change событий в зоне нет` — чужой basename пропущен с предупреждением, пустого успеха нет.
- человекочитаемый `--all` → прежняя семантика (rc 1, заголовок, гейт по последней).

Граничная матрица (та же зона + 7 имен): пробел, TAB, не-ASCII `Тест` → пропущены с поимённым предупреждением, порядок вывода — новые первыми; `..`, ведущий `-dash`, имя в 240 символов → штатные строки TSV (алфавит допускает, прежняя семантика 174); симлинк из зоны на файл вне зоны → допускается (прежняя same-uid граница, НЕ ЗАЩИЩАЕТ). Оба места построения списка (`--tsv` и человекочитаемый) теперь NUL-разделены — корневой splice basename не воспроизводится.

## БЛОК (БЛОКИРУЕТ): узкое закрытие не завершено — splice выжил в отборе `--session` через `\n` в имени КАТАЛОГА зоны

ПРОИСХОЖДЕНИЕ: узкое-закрытие.
ОБЯЗАТЕЛЬСТВО: свойство закрытия блока 1 из verdicts/adversary/contracts-245-impl-v1-vyzov1.md — «массовому отбору и явному `--session` запрещено склеивать пути через перевод строки… файл вне HARNESS_SESSION_HOME не может стать источником строки TSV»; контракт 174 (сохранён 245): входные JSONL ограничиваются зоной ДО разбора, отбор по basename буквально. Потребитель `--tsv --bind --session` — сверка модель-факт строки СУД оркестратором и check_sud_model --verdict: подделка модельного следа именованной сессии — в точности класс риска предмета.

СОСТОЯНИЕ: зона HARNESS_SESSION_HOME содержит вложенный каталог `bad\nfake` (штатная структура: субагентские сессии лежат в подкаталоге по имени родителя; имя каталога наследует basename родительской сессии — тот же измеренный входной класс «чужой непредставимый basename», что породил предмет) с файлом `Good.jsonl` = `{}`; в рабочем каталоге запуска — `fake/Good.jsonl` с трассой `{"agent":"critic"}` + model_change FORGED/model-X. Ремонт сделал списки NUL-безопасными, но `_select_session_traces` печатает совпавшие пути строкой `printf '%s\n'` и читает их `mapfile -t`: элемент `<zone>/bad\nfake/Good.jsonl` режется на `<zone>/bad` и `fake/Good.jsonl`, вторая половина резолвится ОТНОСИТЕЛЬНО cwd.

НАБЛЮДЕНИЕ (сырой вывод, tmp/splice245.py и tmp/splice245b.py, воспроизводимо):
- `--tsv --bind --session Good` → rc 0, stdout `critic\tFORGED/model-X\tallowed\tGood\t-\n`, stderr '' — строка TSV произведена из файла ВНЕ зоны; сессии Good в зоне нет (её файл без событий).
- `--tsv --session Good` → rc 0, stdout `critic\tFORGED/model-X\tallowed\n` — та же подделка без bind.
- без двойника в cwd → rc 2 `NOT_IMPLEMENTED: model_change событий в зоне нет` (fail-closed, но по неверной причине); массовому отбору (`--tsv --bind` без --session) подделка НЕ доступна — NUL-безопасный список работает.
- человекочитаемый `--session Good` / `--all` в этом мире → rc 2 после заголовка с пустым stderr (grep по несуществующему `<zone>/bad` гасит цикл через set -e) — отказа с именем нет.

Для воспроизведения без сохранения scratch-скриптов:

```bash
python3 -B -c 'import os,pathlib,subprocess,tempfile; r=pathlib.Path("<копия>"); b=pathlib.Path(tempfile.mkdtemp()); z=b/"zone"; z.mkdir(); (z/"bad\nfake").mkdir(); (z/"bad\nfake"/"Good.jsonl").write_text("{}\n"); (b/"fake").mkdir(); (b/"fake"/"Good.jsonl").write_text("{\"agent\":\"critic\"}\n{\"type\":\"model_change\",\"model\":\"FORGED/model-X\",\"resolvedModelIsFallback\":false}\n"); p=subprocess.run(["bash",str(r/"scripts/models_actual.sh"),"--tsv","--bind","--session","Good"],cwd=b,env={**os.environ,"HARNESS_SESSION_HOME":str(z)},capture_output=True,text=True); print(p.returncode,repr(p.stdout),repr(p.stderr))'
```

КЛАСС: К-09/К-10 — вид входа «`\n` в пути зоны, не в basename» не покрыт ремонтом (закрыт ровно корневой basename-случай клетки bind-newline-basename); наблюдаемый эффект — подделанная строка TSV rc 0 из-за зоны молча.

СВОЙСТВО ЗАКРЫТИЯ: отбор `--session` не делит пути по переводам строки ни в одном режиме; файл вне HARNESS_SESSION_HOME не может стать источником строки TSV и для явного отбора; клетка батареи обязана включать `\n` в имени вложенного каталога зоны и файл-двойник в cwd (обе двери: --tsv и человекочитаемый режим).

## Достаточность новых клеток (назначенные ослабления — все пойманы)

Одноразовые клоны с собственным .git, полный прогон `B --repo <клон>`:

- (а) возвращён строковый конвейер `-printf '%T@ %p\n' | sort -rn | cut -d' ' -f2` + `mapfile -t` → rc 1, RED bind-newline-basename (явный и массовый вызовы дают rc 0 с подделанной строкой Forged).
- (б) подавление предупреждения только для имён с TAB → rc 1, RED bind-multi-bad-basename BIND_WARNINGS (мультимножество без TAB-строки).
- (в) подавление предупреждения для не-ASCII → rc 1, RED trace-mixed (TRACE_WARNING '') + RED trace-only-bad (EMPTY_DIAG) + RED bind-multi-bad-basename.
- (г) предупреждение один раз вместо одного на имя → rc 1, RED bind-multi-bad-basename BIND_WARNINGS (одно предупреждение вместо трёх).

Ложной достаточности по вариантам (а)–(г) нет. Блок выше — не мутация, а честный production-обход соседней грани того же класса, клетками не покрытый; его блокирующая сила — нарушение инварианта на production, а не зелёная мутация (testFinding=residual не применяется).

## Советы (едут с вердиктом, не блокируют)

1. Нагрузочная хрупкость стаба early-reader: в ПАРАЛЛЕЛЬНОМ пакете из 6 батарей (--repo/--model/--stabs/sdacha/семьи/мутации одновременно) `--stabs` дал `STAB early-reader NAMED_RED False` → STABS 26 ЖИВЫХ 1, rc 1; последовательный прогон на том же OBJECT → `STAB early-reader NAMED_RED True … "GC_SIGPIPE (141, '')"`, ЖИВЫХ 0, rc 0. Гонка producer/читателя: под нагрузкой git-продюсер успевает дописать до раннего выхода читателя, SIGPIPE не возникает. Станция по собственным измерениям предмета работает под load 25–35 — CI-шаг selftest может зафлейкить. Ловец — orchestrator/CI; детерминизация (объём реестра, повтор, синхронизация) за автором.
2. Человекочитаемый режим в splice-мире (и вообще при несуществующем первом элементе отбора) молча гаснет rc 2 с пустым stderr после заголовка — закрывается той же починкой отбора; отдельного обязательства не нарушает.

## Непроверенное

- Живой станционный --sudit-замер под нагрузкой — обязанность оркестратора по контракту.
- И2–И5 (GC-дочитка, кеш, spawn-guard) повторно не атаковались: без нового основания по §Контракт; их клетки в текущих прогонах зелёные, стабы пойманы.

## Карта классов

К-01: чисто — check_sdacha --run rc 0 (двери=10 карта=17/17 дельта=3); форма вердикта -impl-v1-vyzov2.md по done_forms v1.
К-02: чисто — вход: задание оркестратора + санкция R-0805/V-0372; область — закрытие блока 1, клетки, регрессии; лишнего поиска не велось.
К-03: чисто — замены 104/174/215/239 не тронуты ремонтной дельтой; scoped семьи 104/174/215/222 зелёные (rc 0).
К-04: чисто — вердикт в verdicts/adversary/ своей копии, коммит identity adversary; scratch и TMPDIR вне git-дерева копии.
К-05: чисто — каждый проверенный пункт закрыт командой с rc (список в «Позитивный контроль» и «Достаточность»).
К-06: чисто — отказа среды нет: setup rc 0; jq/shellcheck/git на месте.
К-07: чисто — B --repo . rc 0 CELLS 29 FAILURES 0; проверка идёт против настоящего scripts/models_actual.sh кандидата.
К-08: ссылка — клетка bind-newline-basename покрывает ровно корневой basename+двойник; вложенный dirname-случай клетками не покрыт, но блокирующая сила — production-дефект К-09/К-10, не зелёная мутация.
К-09: блок — Блок: вид входа `\n` в имени вложенного каталога зоны режет _select_session_traces; отбор --session читает путь относительно cwd.
К-10: блок — Блок: наблюдаемый эффект — подделанная строка TSV (`critic\tFORGED/model-X\tallowed\tGood\t-`) rc 0 из файла вне HARNESS_SESSION_HOME; предупреждения нет.
К-11: чисто — ожидания вычислены до вызова субъекта; диск субъекта как оракул не читается.
К-12: чисто — штатные find/sort/cut/mapfile/jq; нового парсера нет.
К-13: н/п — секретов в предмете нет.
К-14: чисто — мутации (а)–(г) красные на своих клетках; каждая уже покрыта адресным стабом батареи (newline-splice, tab-warning-suppressed) либо более ранними клетками (trace-mixed/trace-only-bad).
К-15: чисто — CELLS 29 STABS 26 из source.json; context.py: FROZEN_SOURCES 142 INTERSECTIONS 113 CELLS 29.
К-16: чисто — рисковый класс подтверждён находкой: подделка модельного следа судьи — безопасность допуска.
К-17: н/п — инструмент станции, модели 188 нет.
