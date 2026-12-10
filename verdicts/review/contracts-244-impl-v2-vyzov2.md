accept
OBJECT=e579e0b0c95861dc282ed3cd269c89907f2392ec
СУД: repo=dev-harness; предмет=244; фаза=реализация; роль=reviewer; вызов=2; сессия=Rev244c; модель-план=anthropic/claude-opus-5-5; модель-факт=anthropic/claude-opus-5-5; SHA=e579e0b0c95861dc282ed3cd269c89907f2392ec; предыдущий=contracts-244-impl-v1-vyzov1 (FAIL), Adv244c-2 accept; исключение=слово владельца R-0826/R-0827

# Вердикт reviewer 244 v2 (реализация Ш-М1, вызов 2/2)

Копия: изолированная копия сессии `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t282a9773c/m`,
ветка `wip/244/reviewer` = OBJECT (= tip `origin/wip/int-244/v2/orchestrator` = `origin/wip/244/reviewer`).
`pre_judge.sh setup --repo <копия> --object <OBJECT> --subject 244 --role reviewer` → rc 0.
Опыты (мутанты) лежали в `<копия>/tmp/` и удалены. После них `git status --short` пуст.

Frozen v2: на origin тега `frozen/contracts/244/2` нет (`git ls-remote origin 'refs/tags/frozen/contracts/244/*'` →
только `244/1`). Тег удержан оркестратором до ленда: `refs/frozen-hold/contracts/244/2` в основном чекауте, tag-object
`a1444955b`, peeled `e579e0b0c` = OBJECT. Сообщение тега: «244 v2: accept Crit244v2 (вызов 1/2) на OBJECT e5b77b6de;
слово владельца R-0827/V-0388 (РАЗРЕШИЛ-ВЛАДЕЛЕЦ)…». В копии поставлен lightweight `frozen/contracts/244/2` → OBJECT.
Публикация тега — обязанность оркестратора при ленде, к реализации это не относится.

## 1. Закрытие находок вызова 1

- **Б-1 (блок) — закрыт.** Код `df3681a5a` (implementer, уже в main) задаёт условие ветви:
  `rc=1 && life<MIN_LIFE && !MARK && !GO && !STOP` (`ops/server/user/orch-loop:323`). Порядок такой: receipt
  (:292–301), затем `reap_session` (:306), затем `GO→MARK` (:308), затем выбор ветви (:323), затем ожидание (:325–328).
  Если на выходе есть маркер, срабатывает прежняя ранняя ветвь 085 (а) (:349–356). STOP на выходе — останов со снятием
  (:333–334). Своя мера — мутант `tmp/j/mut_b1.py`: условие возвращено к форме v1, остальное production OBJECT не
  тронуто, прогон `B --repo <мутант> --case …`:
  `loop-early-marker-rc1` → rc 1 `RED`; `loop-stop-file-rc1` → rc 1 `RED`; честные соседи `loop-clean` → rc 0 и
  `loop-refusal` → rc 0. Это и есть свойство закрытия из вызова 1: оба примера держат красные клетки.
- **В-1 (вопрос владельцу) — закрыт словом R-0827/V-0388.** Контракт v2 добавляет строку 058/1 в таблицу замен и
  раздел «v2 (В-1, R-0827)». Батарея добавляет клетки `launch-w8`, `launch-sev-missing`, `launch-fresh-no-models`,
  `launch-w8-no-models`, `launch-empty-refusal`, `launch-fresh-no-agentdb` (rc 1, OMP 0) и честных соседей `launch-r0`,
  `launch-dev` (rc 0, OMP 1). Сырые строки этих клеток есть в моём прогоне (п.3).
- С-1…С-5 вызова 1 были советами и остаются ими. С-1 частично закрыт: появились `session-sev-missing`, `session-dom`,
  `session-agent-db`.

## 2. Область правки

`git diff origin/main...e579e0b0c --stat` → 14 путей. Авторы — по `git diff-tree` каждого коммита предмета:

| коммит | автор | пути | ЗОНА (frozen/244/2:112–117) |
|---|---|---|---|
| e19dbb78a, e5b77b6de | architect | fixtures/workshop_project/shm1_start_244/* (9 файлов) | architect ✓ |
| 30c07a5f1 | architect | contracts/244-shm1-model-ne-zapiraet-start.md | architect ✓ |
| 706040269 | implementer | ops/server/user/orch-loop, ops/server/README.md, fixtures/ops_server/red_server_obvjazka_074.sh | implementer ✓ |
| 445fe56be | critic | verdicts/critic/contracts-244-v2.md | critic ✓ |
| e579e0b0c | orchestrator | merge; `git diff-tree --cc` пуст, своих правок нет | — |

- Контракт против frozen v2: `git diff frozen/contracts/244/2 e579e0b0c -- contracts/244-…md | wc -l` → 0.
- Контракт v1→v2 (`git diff --word-diff frozen/contracts/244/1 e579e0b0c`): только добавления (строка 058/1, раздел v2,
  строка НЕ ЗАЩИЩАЕТ про agent.db/сев) и уточнение строки ПЕРЕСЕЧЕНИЕ `workshop — 058`. Удалённых обязательств нет.
- Implementer `706040269` меняет только комментарии orch-loop и README, перепин 074 `user/orch-loop` с `83ee20ee…` на
  `12ad294e…`. Коммит заявляет «исполняемые строки не менялись», и дифф это подтверждает: изменены только строки `#`.
  `sha256sum ops/server/user/orch-loop` = `12ad294e5342…` = новый пин 074 (:182). Других пинов `orch-loop` в дереве нет
  (`grep 83ee20ee|12ad294e|b0654be2` по fixtures/scripts/registry/ops → одна строка 074).
- Норма не тронута: roles/, AGENTS.md, docs/ вне диффа.
- Атомарность: тест architect, контракт v2, комментарии implementer и вердикт critic — отдельные коммиты, у каждого
  ссылка на предмет.
- `git diff --check` по коммитам: 706040269, 30c07a5f1, e19dbb78a, 445fe56be → rc 0. e5b77b6de → rc 2, все места в
  `evidence.txt` (хвостовые пробелы сырого вывода). Это совет С-3.

## 3. Сырой вывод (сам, соло, `env -i PATH HOME=<копия>/tmp/h TMPDIR=<копия>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=…/0.11.0/shellcheck`)

| команда | rc | вывод (хвост) |
|---|---|---|
| `bash fixtures/workshop_project/shm1_start_244/red_shm1_start_244.sh --repo .` | 0 | `KLETKI 45 KRASNYH 0`, 41.8 с; `LAUNCH launch-w8 RC 1 OMP 0 CHECK 1 REASON РАСХОЖДЕНИЕ agent-db`; `LAUNCH launch-fresh-no-models RC 1 OMP 0 CHECK 2 REASON НЕЧЕМ-ПРОВЕРИТЬ osnovnaya-bez-models-db`; `LAUNCH launch-r0 RC 0 OMP 1 CHECK 0`; `LAUNCH launch-dev RC 0 OMP 1 CHECK none`; `SCHEDULE loop-marker-in-window PHASES before 1,published 1,before 2,published 2,idle 2 CALLS 2 COUNTERS 2/2` |
| `B --stabs` | 0 | `STABY 23 ZHIVYH 0` |
| `B --catalog` | 0 | список, последний `future-session-installation` |
| `B --sintaksis` | 0 | — |
| `python3 -B …/shm1_start_244/context.py` | 0 | `MISSING 0`, `FROZEN_SOURCES 153 INTERSECTIONS 423` |
| `bash fixtures/ops_server/red_cikl_perezapuska_085.sh` | 0 | `итог 085: красных=0, стабы=46/46, диффпроба=33/33` |
| `bash fixtures/ops_server/red_server_obvjazka_074.sh` | 1 | `КРАСНО: cell_k5b` «станция /home/harness/bin/orch-loop разошлась со снимком 2026-10-02»; честная часть 7/7, стабы 8/8, к1b-каналы 6/6 |
| то же 074 на `origin/main` (`a400b111d`, временный worktree) | 1 | тот же единственный `КРАСНО: cell_k5b` |

074 k5b — сверка живой станции (`cell_k5b`, :597–610; в CI пропуск): живой `/home/harness/bin/orch-loop` sha256 =
`b0654be2…`, это loop до доставки 244. Краснота среды и И5, не диффа: на базе она та же, а пин репо `user/orch-loop`
зелёный (к5).

Своя мера счёта (jq, не вывод батареи): `.cases` = 45, уникальных 45, `.links` = 23, `.frozen` = 153.
`grep -c '^ПЕРЕСЕЧЕНИЕ'` в intersections.txt = 423 и в контракте = 423. Совпадает с SDACHA (45/23/153/423).

## 4. Не подогнано ли под код

- В production нет литералов батареи: `grep SHM_|shm1|launch-w8|SHM_MODE` по workshop/orch-loop/checker/connect нашёл
  только переменную `SHM_CHECK="$PSTATE/session-check"` (workshop:1378–1384). Это каталог фактов настоящего вызова
  сверщика до `exec omp`, ветвления по входу батареи там нет.
- Код orch-loop в v2 не менялся. Граница R-0826 («выбор ветви после receipt/зачистки при отсутствии старых
  MARK/GO/STOP», а не момент публикации журнала) соблюдена порядком строк :306 → :308 → :323. Новой метке после :323
  ничто не мешает: внутри ветви до `while` нет `rm -f "$MARK"`. Клетки `loop-marker-in-window` и
  `loop-marker-after-publication` зелёные, мутанты `rm-after-log` и `publication-only` живут в `model.py`, `--stabs`
  ZHIVYH 0.
- Ожидание. Время в цикле :325–328 не ограничено. Выход только по MARK (`rm -f "$MARK"; exec "$0"`) или по STOP
  (`exit 0`), сон 1 с. Это требование И4: «не запускает сессию вновь без маркера». Таймаут с перезапуском нарушил бы И4,
  поэтому отсутствие таймаута — не дефект. Ожидание не зависает намертво: оператор выходит из него стоп-файлом.
- Тесты под реализацию не переписаны: батарею меняет только architect (e19dbb78a, e5b77b6de). Implementer батарею
  244 не трогал, а в 074 изменил только пин и комментарий.

## 5. Остаток adversary (Adv244c-2): удаление зачистки потомков

Обязательство: И4 «… стоп-файл и зачистка потомков не обходятся». Production честен: `reap_session` (:306) вызывается
на любом исходе ДО выбора ветви. Одиночная батарея 244 на мутанте «`reap_session` → `:`» зелёная, это показал adversary.
Ловец в CI есть, своя мера: мутант `tmp/j/mut_noreap.py` (копия `ops/`, `reap_session   #` → `:   #`) и
`OPS093_ROOT=<мутант> bash fixtures/ops_granica/red_net_osirotevshih_detej.sh` → rc 1:
`КРАСНО(a)`/`КРАСНО(b)` «осиротевшие процессы живы». Честный OBJECT → rc 0 `ЗЕЛЁНО(093-7)`. Клетка подключена к CI:
`fixtures/_krasnye_093.sh:59 progon red_net_osirotevshih_detej.sh`, шаг
`check:granica-ispolneniya-093-family-selftest` (registry/ci-steps.tsv:245). Значит, это остаток теста с ловцом 093:
СОВЕТ С-1 (testFinding=residual), не FAIL. Не покрыта перестановка «ветвь rc1 выше `reap_session`»: 093-7 гоняет только
rc 0 и маркер. Это [INFERENCE], мутант не исполнялся. Входит в тот же совет architect.

СВЕРКА-СТАНДАРТОВ: н/п. AGENTS.md не объявляет docs/ARCHITECTURE.md и CODING-STANDARDS.md
(`grep -cE 'ARCHITECTURE\.md|CODING-STANDARDS' AGENTS.md` → 0).
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт: «АРХИТЕКТУРА: не применимо», операции 188 нет. Дифф не трогает bindings.json и
писателей модели, расширения долга нет, уровень diff модели — нет.

ОСТАТОК: К-16 — не укусил. Строка НЕ ЗАЩИЩАЕТ «умышленная подмена доверенных Git/node/установки…» (ловец
adversary/reviewer). Production-дифф v2 — комментарии orch-loop/README и пин 074, поверхность доверенной установки он
не трогает. Мои мутанты подменяли только одноразовые копии субъекта.

050, паразитная сложность. Новые и раздутые артефакты диффа:
(а) Семья клеток v2 батареи 244 (launch-*, session-*, loop-marker-*, связи в context.py/source.json). 1 — R-0827 И2/И3
живого launcher-а и R-0826 И4; 2 — состояние явное, в выводе `LAUNCH … RC/OMP/CHECK/REASON` и `SCHEDULE … PHASES`;
3 — меняются вместе context.py, source.json и intersections.txt (генерация `--catalog-write`), прежде было то же
число; 4 — интерфейс батареи прежний (`--repo/--model/--stabs/--catalog/--sintaksis/--case`); 5 — потребители
приёмка контракта и CI `check:shm1-start-244-family-selftest`. ESSENTIAL.
(б) Флаг `context.py --catalog-write`. 1 — К-15, каталог выводит механизм; 2 — пишет source.json и intersections.txt,
это видно в аргументе; 3 — уменьшает ручные правки двух файлов; 4 — флаг на работу генерации; 5 — потребитель
architect, без CI. ESSENTIAL: ручная правка трёх синхронных файлов не проходит сверку `context.py` rc 0.
(в) Режим `acceptance.py --v2`. 1 — свидетельство SDACHA v2; 2 — дописывает evidence.txt, видно; 3/4 — один флаг,
последовательность команд; 5 — SDACHA. ESSENTIAL.
Production-артефактов дифф не добавляет, только комментарии. ACCIDENTAL нет.

## Находки

Блокирующих нет, `.review/` не создавался.

- **СОВЕТ С-1** (architect, остаток теста, ловец 093-7 в CI). Батарея 244 не различает удаление зачистки
  потомков и [INFERENCE] перестановку ветви rc1 выше `reap_session`. Простая форма: клетка loop-* с сиротой стаб-omp на
  раннем rc1.
- **СОВЕТ С-2** (implementer). STOP, появившийся во время ожидания, даёт `exit 0` без снятия файла (`orch-loop:326`).
  Следующий запуск цикла снимет его и сразу выйдет (:95). README это описывает («стоп-файл в ожидании — выход rc 0»),
  обязательство 085 (г) касается выхода сессии. Нарушения нет, есть лишний холостой старт после паузы.
- **СОВЕТ С-3** (architect). `evidence.txt` содержит хвостовые пробелы сырого вывода, из-за них `git diff --check`
  e5b77b6de даёт rc 2.
- Тег `frozen/contracts/244/2` держится в `refs/frozen-hold` и не опубликован. При ленде его нужно опубликовать
  (оркестратор), иначе ссылки вердиктов на frozen/244/2 у других читателей не разрешатся.

## Проверено (команда → rc)

- pre_judge setup → 0; B --repo . → 0 (45/0); B --stabs → 0 (23/0); B --catalog → 0; B --sintaksis → 0;
  context.py → 0; 085 → 0; 074 → 1 (k5b, среда; база то же 1).
- Мутант Б-1 (`mut_b1.py`): `--case loop-early-marker-rc1` → 1 RED, `loop-stop-file-rc1` → 1 RED, `loop-clean` → 0,
  `loop-refusal` → 0.
- Мутант no-reap (`mut_noreap.py`): 093-7 → 1 КРАСНО(a,b); честный 093-7 → 0.
- `git diff frozen/contracts/244/2 e579e0b0c -- contract | wc -l` → 0; `git diff-tree --cc e579e0b0c` пуст;
  `git diff --check` по коммитам (см. п.2).

## Не проверено

- И5 (живая доставка loop, снятие указателя/сторожа, back/mob-циклы): недостижимо в изолированной копии. Это отдельное
  свидетельство консультанта до общего done.
- Полные 093 (`run-ops093-ci.sh`), 125, 136, 997 не прогонял. В v2 production изменил только комментарии orch-loop, а
  батареи 125/136 и сверщик/connect дифф не трогает. 093 проверена одной клеткой 7, мутантом.
- CI на OBJECT не смотрел. Ленд merge-коммитом на ушедший вперёд main (`a400b111d`) — у оркестратора.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Rev244c` → rc 0:

```
reviewer	anthropic/claude-opus-5-5	allowed	Rev244c	e579e0b0c95861dc282ed3cd269c89907f2392ec
reviewer	anthropic/claude-opus-5-5	allowed	Rev244c	e579e0b0c95861dc282ed3cd269c89907f2392ec
```

## Чего недостаёт до done

1. Ленд носителя PR #1726 (merge-коммит на текущий main) и публикация `frozen/contracts/244/2` (оркестратор).
2. Живое свидетельство И5 консультанта: sha256/cmp loop, `deployment.py --installed-loop`, снятие
   session-pointer/reseed-nudge из boot/sh1a, пробы back/mob.
3. Советы С-1…С-3 — по усмотрению адресатов, не блокируют.
