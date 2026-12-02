accept
OBJECT=342945e6c96ecbb2da91e18c1c5211eff7b6782d
СУД: repo=dev-harness; предмет=235; фаза=v2 (суд v+1 frozen-текста по слову владельца R-0445); роль=critic; вызов=2/2 (исправительный; вызов 1 — Crit235f, FAIL К-01 на сдаточной двери без содержательного суда; вызов 2 — последний); модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Crit235g; SHA=342945e6c96ecbb2da91e18c1c5211eff7b6782d; предыдущий=verdicts/critic/contracts-235-v2.md (FAIL К-01, Crit235f, OBJECT a7e1390c1; в OBJECT коммит d1a86a5c1); исключение=нет

## Область и решение

Повтор проверяет закрытие К-01 и дельту v1→v2 по R-0445: профиль/слой/конфиг перед closure, а closure перед эффектами. Вызов 1 не доходил до содержания, поэтому здесь исследованы также затронутые классы К-02…К-17. Неизменённые гарантии 235/1 повторно целиком не пересудились. Блокирующих нарушений в этой области не установлено. Это не приёмка готовой реализации: production варианта Б, развёртывание и четыре живые сессии остаются после freeze.

К-01 предыдущего FAIL закрыт на первом снимке реестра: в новом SSH-клоне после fetch --tags --force, OBJECT 342945e6c, 2026-12-02 18:04:20 UTC, 401 frozen-тег, `python3 -B fixtures/workshop_project/zakryt_spawn_235/context.py` rc 0: `FROZEN_SOURCES=135 INTERSECTIONS=353`. Полная сдаточная дверь также прошла на этом клоне; поздний дрейф не предъявлен как дефект кандидата.

Текстовая дельта `git diff c4635c686^ c4635c686 --stat` — один файл, 11 вставок и 11 удалений; изменены строки frozen 3, 24, 30, 34, 40, 42, 58, 60, 63, 64, 66. Исходный blob `c4635c686^:contracts/235-zakryt-spawn.md` и `frozen/contracts/235/1^{commit}:contracts/235-zakryt-spawn.md` совпали: `9efacf5858ea6be0f9e1384d8d6474d7a6df9211`; `git apply --reverse --check fixtures/workshop_project/zakryt_spawn_235/DRAFT_v2_B_cells/contract_v2_B.patch` на OBJECT rc 0. Закрытая строка не становится разрешением при ошибке профиля: И1/И4/И6 задают профиль → closure → эффект; при ошибке профиля требуется отказ. Проверенная конечная батарея не является доказательством всех возможных программ.

Живые тексты 095/1, 103/1, 104/2, 136/2, 140/8, 157/1, 161/1, 172/2, 199/1, 208/1, 211/1, 226/2, 229/1 прочитаны через `git show <tag>^{commit}:<path>`; 140/8 сохраняет оговорку closure 235. Пересечения production-путей и сериализация указаны в контракте; перепись включает новые 178/1 и 238/1 по общим CI-путям, 234/2 по общим production-путям. Содержательная сверка этих версий в `SDACHA_v2_B/DOORS.md` не показывает изменения профильного/closure порядка. Разрешение на v+1 140 уже материализовано frozen 140/7 и сохраняется в 140/8.

140: сравнение `git diff 25e512fc5^ HEAD -- fixtures/workshop_project/odin_agent_140/{matrix_nedostupnosti_140.py,probe.py,reestr_140.py}` показывает, что переключённый oracle ограничен `closure_235.CELLS`: n01, n10, n21; остальные 18 используют прежний oracle. Для 211 diff модели и `probe211.py` меняет текст отказа девяти входов на REESTR при сохранении rc 1 и проверок состояния; добавлены адресные стабы текста и усечения. Логи автора отдельно показывают до/после 235 26/0, 140 18/0 и 211 0/0: последние девять на базе уже выдавали REESTR и не называются красными до. Логи автора — не собственный прогон этих чужих полных CI-ключей.

## Команды и наблюдения

Все предметные запуски на одноразовом SSH-клоне внутри собственной копии, TMPDIR внутри неё; shellcheck v0.11.0 и `/usr/bin/python3`. Тяжёлые команды последовательно.

- `git switch -C wip/235/critic 342945e6c96ecbb2da91e18c1c5211eff7b6782d && git rev-parse HEAD && bash scripts/pre_judge.sh setup --repo <копия> --object 342945e6c96ecbb2da91e18c1c5211eff7b6782d --subject 235 --role critic` → rc 0, HEAD совпал, `JUDGE_BRANCH=wip/235/critic`.
- `git fetch origin --tags --force` → rc 0; `date -u` → `Wed Dec  2 18:04:20 UTC 2026`; `git for-each-ref refs/tags/frozen --format='%(refname)' | wc -l` → 401; context.py → rc 0, `FROZEN_SOURCES=135 INTERSECTIONS=353`.
- `SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=3600 bash scripts/check_sdacha.sh <клон> contracts/235-zakryt-spawn.md --run` → rc 0, `СДАЧА: лист зелёный (двери=14 карта=17/17 дельта=2)`. Дверь сама прогнала объявленные команды, в том числе pre_critic, model и stabs; время 3427.46 с.
- W = `bash fixtures/workshop_project/zakryt_spawn_235/red_zakryt_spawn_235.sh`. `W --repo .` → rc 1, `CELLS=366 KRASNYE=26`; красные — старый closure-first профильный диагноз, в частности `check-profile-broken ... REESTR_ZAKRYTIJ_NEDOSTUPEN: 118` и `make-station-closed ... PREDMET_ZAKRYT`, не сломанный runtime.
- `W --model` → rc 0, `CELLS=366 KRASNYE=0`.
- `W --stabs` → rc 0, `CELLS=366 KRASNYE=0`, каждая LINK rc 1, `MUTANTS=70 LINKS=70 ZHIVYH=0`.
- `W --catalog` → rc 0, `CELLS=366 MUTANTS=70 LINKS=70`; `W --sintaksis` → rc 0, вывод пуст.
- `bash scripts/check_precision_gate.sh . contracts/235-zakryt-spawn.md` → rc 0, `OK`; `bash scripts/check_provodka.sh --grammar . contracts/235-zakryt-spawn.md` → rc 0, вывод пуст.
- `bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta` → rc 0, `БАТАРЕЯ zamok_predmeta: итог 4/4 классов закрыто`.

## Собственные контрольные дефекты

В одноразовом scratch строилась reference `build.install(repo, core, True)`, далее `probe.exercise` на отдельном новом мире для каждой пробы; ожидание и снимки формируются штатным `setup` до субъекта. Команды `python3 -B .crit235-scratch/profile_attack.py`, `python3 -B .crit235-scratch/order_attack.py`, `python3 -B .crit235-scratch/attack.py` вернули rc 0. Скрипты временные; ниже операции и сырой вывод для воспроизведения.

1. На `unknown-sudit-arbiter-profile-broken-row` заменено существующее `profil_sostoyanie "$REPO" || profile=$?` на `... || profile=0`; отдельно `exit 1 # profile-denial-B` на `exit 0 # profile-denial-B`. Контроль и результаты:
```
honest: []
drop-profile-status: ["rc=1 stdout='' stderr='ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 118\\n'"]
permit-broken-profile: ["rc=0 stdout='PROPUST: gated items нет\\n' stderr='ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра паузы предмета 118 не удостоверен\\n'"]
```
2. Замена построенных файлов на `build.sources(repo, profile_first=False)` возвращает существующий порядок 235/1; честный сосед открыт:
```
honest unknown-hook-architect-batch-profile-broken-row []
honest known-hook-architect-batch-open []
closure-first unknown-hook-architect-batch-profile-broken-row ["verdict={'block': True, 'reason': 'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 910'}"]
closure-first known-hook-architect-batch-open []
```
3. Перед существующим профильным вызовом добавлено `mkdir -p "$REPO/.effect-before-profile"`; снимок различает ранний эффект:
```
honest: []
mutant: ['SIDE_EFFECT_BEFORE_DENIAL']
```

## Советы и остатки

СОВЕТ contracts/235-zakryt-spawn.md:30 — сохранённая историческая фраза о v+1 140 в конце документа читается вместе с уже выполненным frozen 140/7 и 140/8; при следующем несмысловом обслуживании можно уточнить её статус.

ОСТАТОК, ловец architect/reviewer: в вердикте Crit235f отдельно предъявлялась замена `||` на `&&` в предикате профиля; в каталоге нынешних 70 LINK отдельного предъявления именно этой замены не обнаружено. Соседние контрольные дефекты выше и closure-first пойманы; это замечание к батарее при честном reference, не доказанное нарушение production, согласно judges.policy.testFinding=residual. Живую установку, PROCESS-EKRANY и четыре сессии ловят adversary/reviewer и операторская приёмка, не этот синтетический прогон.

## Карта классов

К-01: чисто — context.py rc 0 на первом снимке, check_sdacha --run rc 0.
К-02: чисто — вход R-0445 и 11 адресных строк дельты; остальные запреты сохранены.
К-03: чисто — вход: git show живых frozen 095/1, 103/1, 104/2, 136/2, 140/8, 157/1, 161/1, 172/2, 199/1, 208/1, 211/1, 226/2, 229/1.
К-04: чисто — check_precision_gate rc 0; вход: зоны implementer и census.
К-05: чисто — вход: contracts/235-zakryt-spawn.md:58-66, команды и rc, живая доставка отделена.
К-06: чисто — вход: contracts/235-zakryt-spawn.md:51 и probe.py:699-759, runtime/ошибка инструмента не предметная краснота.
К-07: чисто — W --model rc 0, 366/0; честный сосед в контрольной пробе.
К-08: чисто — W --stabs rc 0, 70 LINK, ZHIVYH=0; остаток адресного стабa назван выше.
К-09: чисто — вход: клетки profiles row/no-row, batch, двери и 140/211, прежние поверхности без изменения.
К-10: чисто — вход: probe.py:260-450, полный отказ и снимки состояния; собственный ранний эффект красен.
К-11: чисто — вход: probe.py:151-220, ожидание создаётся до вызова субъекта.
К-12: чисто — W --sintaksis rc 0; parsing_hygiene rc 0.
К-13: н/п — дельта не обрабатывает секреты.
К-14: чисто — W --model rc 0; честный открытый сосед проходит при контрольной перестановке порядка.
К-15: чисто — W --catalog rc 0, 366/70/70; W --repo 26 красных и --stabs 0 живых.
К-16: чисто — вход: contracts/235-zakryt-spawn.md:4, модель угроз и неизменённая доверенная установка; риск спавна признан.
К-17: н/п — станционное ядро, продуктовая модель 188 и sourceCanon не объявлены.
