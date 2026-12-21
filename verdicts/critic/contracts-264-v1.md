accept
OBJECT=024e7b0c35a34fa749e6e1f683cef6282e079343
СУД: repo=dev-harness; предмет=264; фаза=контракт v1; роль=critic; вызов=1; сессия=Crit264d; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=024e7b0c35a34fa749e6e1f683cef6282e079343; предыдущий=нет; исключение=технический допуск R-1216.

## Вердикт и граница

Содержательный полный проход. Класс рисковый соответствует безопасности приёмки. Независимость: кандидат — коммит architect, этот вердикт создаёт critic; `models_actual` разрешает фактическую модель. Эффективная станционная `config/judges-policy.json` устанавливает `testFinding=residual`: доказанный ниже недостаток только батареи при честной модели не превращается в FAIL; ловец reviewer, очередь architect. Это НЕ свидетельство правильности ещё не написанного production и не разрешение пропускать проверку каждого merge.

СОВЕТ contracts/264-fast-done-sync-main-posle-accept.md:34 — в `reference.py` шесть названий TREE_BLIND отключают один и тот же предикат равенства дерева, а не шесть разных операций; различаются входы. Не трактовать число 18 имён как число независимых реализаций мутаций. Привязка проверена по коду, а не выведена из прозы (Н-39).

ОСТАТОК: батарея не различает пропуск сравнения дерева промежуточного merge; К-08; ловец reviewer, адресовать architect до приёмки реализации. Подробное реальное воспроизведение ниже. И1–И3 контракта явно требуют сравнивать каждый merge, а честная модель его выполняет.

## Независимая атака на промежуточный merge

Источник входа: заявленные в контракте несколько sync и задокументированный автором реальный механизм evil-main-drop. В одноразовом клоне внутри собственной копии заменён существующий `reference.py:59`:

```
if expected != actual and mutation not in TREE_BLIND | {'allow-resolution'}:
```
на
```
if current == head and expected != actual and mutation not in TREE_BLIND | {'allow-resolution'}:
```

Это отключает именно существующее сравнение полных деревьев на промежуточных merge, а не добавляет фильтр входа. На неизменённой батарее `--model` завершился rc0 `CELLS 54 FAILURES 0`; `--stabs` завершился rc0 `ZHIVYH 0`, все 36 строк `CONTROL True NAMED_RED True HONEST_NEIGHBOR True`. Запуск: `python3 -B <pwd>/tmp/j/mutate264.py`, затем из клона `nice -n 10 bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh --model` и то же `--stabs` (общий rc0).

Затем в клоне изменён только мир `sync-main-twice`: существующая ветка удаления `app/upstream.txt` при `evil-main-drop` применяется также к первому merge этого мира; второй merge остаётся настоящим чистым Git merge. Так получается первый merge, потерявший main-only файл, и последующий канонический merge, который потерю сохраняет. Те же обе CLI: `bash <pwd>/tmp/j/counter264.sh`, сырой вывод:

```
WORLD: first sync drops main; second clean sync, canonical tree preserves drop
MUTANT lib
CELL lib/sync-main-twice GREEN  SUBJECT_RC 0
CELLS 1 FAILURES 0
RC=0
MUTANT shell
CELL shell/sync-main-twice GREEN  SUBJECT_RC 0
CELLS 1 FAILURES 0
RC=0
ORIGINAL restored
ORIGINAL lib
CELL lib/sync-main-twice RED RC,TAG_EFFECT,REFS_CHANGED SUBJECT_RC 1
FAST_TRACK_REVIEW tail
CELLS 1 FAILURES 1
RC=1
ORIGINAL shell
CELL shell/sync-main-twice RED RC,TAG_EFFECT,REFS_CHANGED SUBJECT_RC 1
FAST_TRACK_REVIEW tail
CELLS 1 FAILURES 1
RC=1
```

Здесь RED у оригинала — ожидаемое отклонение злого мира: временно использованная метка честной клетки всё ещё ожидает rc0. Сосед без удаления — `sync-main-twice` из исходного `--model`, rc0. Исправляющее свойство: адресный злой промежуточный merge с последующим честным merge должен отказывать на обеих CLI, при сохранении честного соседа. По Г-5 это остаток батареи, не production-блок.

## Проверки кандидата

Setup rc0: `bash scripts/pre_judge.sh setup --repo "$PWD" --object 024e7b0c35a34fa749e6e1f683cef6282e079343 --subject 264 --role critic`; зафиксированы OBJECT и `wip/264/critic`. До последовательной батареи load1=5.18 (<24). `VALIDATE_STD_SHELLCHECK` и `SDACHA_TIMEOUT_SEK=1200` заданы по заданию, `nice -n 10`; probe.py сам переназначает TMPDIR на `ROOT/tmp`, остающийся внутри копии, а не на переданный `tmp/j`.

Команды с сырыми rc и существенным выводом:

```
bash scripts/check_ceilings.sh .                                      RC=0  потолки в порядке
bash scripts/check_spec_ready.sh . contracts/264-fast-done-sync-main-posle-accept.md  RC=0  OK
bash scripts/check_provodka.sh --grammar . contracts/264-fast-done-sync-main-posle-accept.md  RC=0
bash scripts/check_threat_model.sh . contracts/264-fast-done-sync-main-posle-accept.md RC=0  ЗАЩИЩАЕТ 3 НЕ ЗАЩИЩАЕТ 4
bash scripts/check_precision_gate.sh . contracts/264-fast-done-sync-main-posle-accept.md RC=0 OK
bash scripts/check_sdacha.sh . contracts/264-fast-done-sync-main-posle-accept.md --run RC=0 СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)
B264 --catalog                  RC=0 CELLS 54 STABS 36
B264 --sintaksis                RC=0
B264 --model                    RC=0 CELLS 54 FAILURES 0
B264 --stabs                    RC=0 ZHIVYH 0
B264 --repo .                   RC=1 CELLS 54 FAILURES 20
B264 --repo . --before-implementation RC=0 BEFORE_EXACT True UNEXPECTED [] MISSING []
```

B264 = `bash fixtures/workshop_project/fast_done_sync_264/red_fast_done_sync_264.sh`. Независимый `ast.literal_eval` словарей `catalog.py`: `CASES 27 CELLS 54 MUTATIONS 18 PRESENTATIONS 36`, rc0. До реализации 18 красных — девять честных sync на двух CLI, `FAST_TRACK_REVIEW tail`; ещё две — существующий пропуск evil-main-drop: `SUBJECT_RC 0`, `v1`, `TAG_BEFORE_DENIAL`. Это не ошибка тестового входа. После реализации регрессии 258/259 и полный done проверяет implementer после явно требуемого done 259/2; здесь они не заявлены выполненными.

На честной модели обе CLI: evil-merge, evil-main-drop, evil-reviewed-drop, foreign-parent, reversed-parents, octopus, conflict-resolution, nonancestor, code-before/after-merge, reviewer-merge, self-carrier и late-fail — `GREEN SUBJECT_RC 1`; missing-object — `GREEN SUBJECT_RC 2`; sync-main-twice и verdict-only — `GREEN SUBJECT_RC 0`. `foreign-parent` сохраняет H≤M и использует независимый B; отдельного случая Q новее B в каталоге нет, а сам предикат Q≤B в И2 его исключает. Снимок product object DB проверяет probe.py; replay в reference.py создаёт отдельную bare .git с read-only alternates. Контроль materiality/identity унаследован от 259, не заменён успехом replay.

Живые `git show frozen/contracts/258/2^{commit}:contracts/258-fast-track.md` и `git show frozen/contracts/259/2^{commit}:contracts/259-fast-done-reviewer-verdikt.md` rc0: оба владеют общей зоной; соответствующие две ПЕРЕСЕЧЕНИЕ implementer строки присутствуют. CI-пути объявлены зоной orchestrator и census-строками. `context.py` фиксирует peeled commit и сверяет записи реальным `git show`; облегчённые теги копии не выдаются за tag-object. Проводка guard существует; до подключения orchestrator полный check_provodka может быть красным по неподключённому CI: по 038 нужен полный зелёный гейт до done, а до freeze проверяется грамматика; роль-каналы здесь не добавлены, поскольку контракт объявляет чистый enforcement без новой поведенческой нормы.

Свидетельство оркестратора, не повторялось: в отдельном SSH-клоне на OBJECT настоящий census 235 вернул `AssertionError: NEW_INTERSECTION_MISSING frozen/contracts/261/1 registry/ci-steps.tsv`, CENSUS_RC=1. Это старый 261/1 на OBJECT до заморозки 261/2; не приписывается 264.

Атака будущими тегами на настоящий Git в одноразовом клоне: `bash <pwd>/tmp/j/tag264.sh`, добавлены `frozen/contracts/264/99` и чужой `frozen/contracts/777/99` на HEAD. Сырой вывод:
```
BEFORE
FROZEN_SOURCES 150 INTERSECTIONS 358 PINNED_TAGS 454
RC=0
AFTER
FROZEN_SOURCES 150 INTERSECTIONS 358 PINNED_TAGS 454
RC=0
SAME=yes
```
Это проверка стабильности закреплённого census, не утверждение о работе production.

## Карта классов

К-01: чисто — `check_sdacha --run`, precision/spec/grammar rc0.
К-02: чисто — вход R-1204/Unaided 151 и контракт §Существующее/Frontier.
К-03: чисто — git show frozen 258/2 и 259/2, И4 и сохранённые И2/И5.
К-04: чисто — §Зоны и живые frozen 258/259; контекст census и оговорённая чужая краснота 261.
К-05: чисто — приёмочный критерий, B264 и названные rc-команды.
К-06: чисто — `--model`, обе `missing-object` SUBJECT_RC 2.
К-07: чисто — `--model` 54/54 и честные sync-соседи.
К-08: чисто — честная модель проверяет каждый merge; тестовый остаток и воспроизведение выше, reviewer/architect.
К-09: чисто — входы catalog.py и живые обе CLI; непойманный порядок нескольких merge указан как К-08 остаток.
К-10: чисто — observer259.evaluate_world и object_snapshot, model rc0.
К-11: чисто — ожидания catalog.py и снимки до вызова observer259.
К-12: чисто — reference.py: настоящий Git merge-tree и полное дерево.
К-13: чисто — observer259 whitelist, model rc0.
К-14: чисто — --stabs rc0, честные соседи обеих CLI.
К-15: чисто — независимый AST-счёт 27/54/18/36 и --catalog rc0.
К-16: чисто — §Модель угроз, risk security, check_threat_model rc0.
К-17: н/п — станционная Git-дверь, не продуктовая операция/схема.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit264d`, rc0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit264d	024e7b0c35a34fa749e6e1f683cef6282e079343
critic	openai-codex/gpt-6.1-terra	allowed	Crit264d	024e7b0c35a34fa749e6e1f683cef6282e079343
```
