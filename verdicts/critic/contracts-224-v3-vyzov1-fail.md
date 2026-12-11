FAIL
OBJECT=af00d876ff8cac049c3cd1b4e5810458d9f4c309

СУД: repo=dev-harness; предмет=224; фаза=контракт v3; роль=critic; вызов=1; сессия=Crit224a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=af00d876ff8cac049c3cd1b4e5810458d9f4c309; предыдущий=нет (v3 — согласованный v+1 по R-0891 п.6, не исправительный круг; вердикты 224/1–224/2 судили прежние версии текста); исключение=нет.

## Граница поиска

Полный проход дельты v3 (И4, R-0891 п.6) против frozen 224/2. Дополнительный поиск связан с изменением семантики: инвариант 4 вводит адресное реестровое исключение, и его честный эталон — закреплённый снимок 247 e85b8e4ad — переиспользован предметом как обязательная модель правила И4 (`W --model`/`W --stabs` гоняют именно её по EXCEPTION247-клеткам).

## Блокирующие находки

БЛОКИРУЕТ contracts/224-svezhest-verdikta-done.md:50 — граница исключения И4 «только формы, объявляющие номер вызова в имени» не наблюдаема: обязательная честная модель снимка 247 сама допускает numbered-носитель с нечисловой меткой по записи реестра, и ни одна клетка репозитория этого не различает.
ОБЯЗАТЕЛЬСТВО: слово владельца R-0891 п.6 — исключение «только для нечисловой метки носителя, чей полный blob точно зарегистрирован… и чей call равен номеру вызова в имени»; 247 И59 (принято Crit247c, e85b8e4ad) — «исключение применяет ТОЛЬКО носитель, чья форма имени объявляет номер вызова (режимы explicit/legacy конфига форм 231)»; инвариант 4 v3 — «…номер берётся из реестра; все иные нечисловые метки — CONFLICT без тега».
СОСТОЯНИЕ: конформный одноразовый Git-мир батареи 247, изменено только имя review-носителя: `verdicts/review/contracts-777-impl-a3.md` (numbered-форма, config/done_forms.json pattern 3 — режим `numbered`, объявлен контрактом 224 положительным входом: клетка 201 impl-a1/impl-a2), нечисловая метка «вызов=узкий №3 (ОДИН узкий вызов)», точная запись опубликованного реестра 232 с call='3'.
НАБЛЮДЕНИЕ: честная модель снимка на этом входе возвращает rc 0 и ставит annotated done-тег (RAW_RC 0, TAG_ON_REFUSAL), а не CONFLICT без тега: ветка исключения модели отвергает только plain и пустой declared (`if [ "$plain" -eq 1 ] || [ -z "$declared" ]`), numbered с declared=номером поколения проходит к реестру. С объявлением «фаза=реализация v2» и записью call='4' (не равной номеру имени) модель также даёт rc 0 + тег — запись реестра напрямую задаёт ключ круга (2,4). Клетки «форма вне explicit/legacy с записью» нет ни в CASES exception247.py (4 клетки: hit-review, miss-other-blob-review, no-record-review, prefix-blob-review), ни в 24 клетках батареи 247 (все review-носители — impl-3/impl-v2-x); plain пойман стабом 247, numbered не пойман ничем. `W --model` rc 0 достижим при нарушенной границе инварианта 4: критерий не различает честную границу и дефект «допускать numbered с записью».
КЛАСС: К-08/К-09. Источник входа — поддерживаемая numbered-форма (коммитнутый конфиг форм 231; живая клетка 201) и штатная публикация записей 232 (review, И1 контракта 232). Источник ошибочного механизма — замена уже имеющейся предметной операции: реестровый допуск, ограниченный 247 И59 режимами explicit/legacy, расширен в модели на класс numbered-входов. ПРОИСХОЖДЕНИЕ: пропущен-ранее (дефект сидит в закреплённом снимке 247; предмет v3 делает его собственным обязательством и своим честным эталоном).
СВОЙСТВО ЗАКРЫТИЯ: на входе impl-aN + нечисловая метка + точная запись (call равен номеру поколения имени) дверь даёт rc 1 `done: VERDICT_ROUND_CONFLICT` без тега; честный допуск hit (impl-3 legacy, запись call=3) остаётся rc 0 с annotated done (двусторонность К-14); клетка входит в каталог W (переиспользованием батареи 247 после исправления её honest-модели либо собственной клеткой 224), стаб/мутант «допуск numbered» ловится этой клеткой.
ОБХОД: мир ATTACK-NUMBERED (команда ниже): реестровое исключение расширено на numbered-форму, honest-модель снимка даёт rc 0 + annotated done-тег; батареи 224 v3 (`W --model`, `W --stabs`) и 247 остаются зелёными, ProductionBefore красен только на hit-review — заморозка и done достижимы при границе шире слова владельца.

## Советы

СОВЕТ fixtures/workshop_project/svezhest_verdikta_done_224/exception247.py:14 — расширить CASES переиспользованием готовых клеток снимка 247 (call-mismatch-review, plain-marker-review, no-origin-review, worktree-registry-review, subject-registry-review, duplicate-key-registry, numeric-review): все уже в e85b8e4ad, переиспользование бесплатно и не дублирует оракул; сегодня эти границы для production держит только CI-семья 247 после её переключения на `--repo`.
СОВЕТ contracts/224-svezhest-verdikta-done.md:60 — приёмка, обещающая «красна только переиспользованная registered-hit клетка 247» верна для снятых миров; после закрытия Б-1 список красных ProductionBefore изменится — синхронизировать лист.

## Проверенное (команда + rc)

- `git remote add origin … && git fetch --no-tags origin main wip/224/critic wip/224/architect-a wip/247/architect-d && git switch -C wip/224/critic af00d876f…` rc 0; `git rev-parse HEAD origin/wip/224/critic` rc 0 — оба OBJECT.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object af00d876f… --subject 224 --role critic` rc 0 (JUDGE_SCRATCH в копии).
- ЗАПИСЬ СУД сверена: `git show origin/wip/011/s1/orchestrator:HANDOFF.md` rc 0 — строка 07:55Z 11.12: предмет=224; фаза=контракт v3; вызов=1 (из 2); модель-план=openai-codex/gpt-6.1-terra; сессия=Crit224a; SHA=OBJECT.
- `env -i … SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700 bash scripts/check_sdacha.sh "$PWD" contracts/224-svezhest-verdikta-done.md --run` rc 0: «СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)», ~1021 с; заявленный rc 0 совпал (К-01).
- `env -i … bash scripts/pre_critic.sh contracts/224-svezhest-verdikta-done.md` rc 0: «КРИТИК: дверь зелёная» (~1029 с; первый запуск оборван по таймауту 300 с среды судьи, повтор целиком).
- `bash scripts/check_precision_gate.sh "$PWD" contracts/224-svezhest-verdikta-done.md` rc 0: `OK`.
- `git diff frozen/contracts/224/2 HEAD -- contracts/224-svezhest-verdikta-done.md` rc 0: 10 строк, только И4-область (версия, Существующее 247, И4, приёмка, модель угроз, ПЕРЕСЕЧЕНИЕ 247); инварианты 1–3, 5–7 и 181/1 Д1 не тронуты. `git show af00d876 --stat` rc 0: 4 файла, все в ЗОНА architect (contracts/224…, SDACHA, exception247.py, probe.py); расхождение ci-steps/ci-zamery против origin/main — след более старой базы ветки (merge-base 3f8dbf110), не правка автора.
- Census: `cat scripts/consumers.d/*.tsv | wc -l` = 6 (заявлено 6); consumers.d не менялся — строки ПОТРЕБИТЕЛЬ/census по образцу 248 v2 не требуются.
- Атаки (одноразовые Git-миры под TMPDIR копии, model = model/done_contract.sh снимка 247):

```
$ env -i PATH="$PATH" HOME="$PWD/tmp/h" TMPDIR="$PWD/tmp/t" LANG=C.UTF-8 \
    GIT_CEILING_DIRECTORIES="$PWD/tmp" VALIDATE_STD_SHELLCHECK=… python3 -B tmp/attack-numbered.py
ATTACK-NUMBERED call-mismatch-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
(rc=1)
$ env -i … python3 -B tmp/attack-numbered-phase.py
ATTACK-NUMBERED-PHASE call-mismatch-review RED RC,DIAGNOSIS,TAG_ON_REFUSAL RAW_RC 0 b''
(rc=1)
```

Мир ATTACK-NUMBERED: make_world клетки call-mismatch-review снимка 247, имя review-носителя заменено на `impl-a3`, запись реестра — точный blob носителя с call='3'; ожидание клетки по границе — rc 1 CONFLICT. Мир ATTACK-NUMBERED-PHASE — то же плюс `фаза=реализация v2` в метке и call='4' в записи. Скрипты атак живут в tmp/ копии судьи (одноразовые).

## Непроверенное

- Живой перенос 7 записей 231, production-реализация двери (предметного кода нет — реализация в 247), подключение CI-шага orchestrator, живой done 231.
- Отдельные сырые списки `W --model/--stabs/--repo .` не снимались: их rc сверены сдаточным прогоном листа (правило 4а — судья не ищет то, что прогон показывает).

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit224a` rc 0, полный вывод:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit224a	af00d876ff8cac049c3cd1b4e5810458d9f4c309
critic	openai-codex/gpt-6.1-terra	allowed	Crit224a	af00d876ff8cac049c3cd1b4e5810458d9f4c309
```
Совпадение с моделью автора (architect, terra) отказа не даёт (контракт 166).

## Чего недостаёт для freeze

1. Закрыть Б-1: honest-модель правила И4 соблюдает «только explicit/legacy» (либо полномочное расширение границы словом владельца — на допуск numbered сегодня слова нет), различающая numbered-клетка в каталоге W, двусторонне с hit-допуском.
2. Повторный вызов критика 2/2 по дельта-листу автора (прежние поверхности — scoped).
3. Штатные условия заморозки: строка плана 224 есть, ПРОВОДКА/потребитель зелёны в листе; CI-шаг и замер подключает orchestrator после реализации.

## Карта классов

К-01: чисто — check_sdacha --run rc 0 (совпал с заявленным), pre_critic rc 0, precision-gate rc 0.
К-02: чисто — вход: слово владельца R-0891 п.6 (задание и дословная строка в коммите af00d876), дельта только И4.
К-03: чисто — вход: diff frozen 224/2 (10 строк, И4-область), 181/1 не тронут (--stat rc 0), ПЕРЕСЕЧЕНИЕ implementer 247 объявлено.
К-04: чисто — вход: git show af00d876 --stat rc 0 — 4 файла в ЗОНА architect; census 6/6.
К-05: чисто — вход: двери листа — команды с rc, sdacha --run сверил все 9.
К-06: чисто — вход: exception247.py ищет снимок по объектному SHA (git show SNAPSHOT:path); отсутствие объекта — rc 2 NOT_IMPLEMENTED.
К-07: чисто — вход: --model и --compatibility в сдаточном прогоне rc 0.
К-08: блок — Б-1: различающей клетки numbered-границы нет, honest-модель нарушает границу.
К-09: блок — Б-1: вид входа «форма вне explicit/legacy с записью» не покрыт ни в 224, ни в 247.
К-10: чисто — вход: suite снимка судит rc, обе трубы, annotated done-тег и HEAD (код прочитан).
К-11: чисто — вход: ожидания и blob-ключи снимаются в память до субъекта (make_world/install247).
К-12: чисто — вход: exception247 переиспользует suite/схему/стабы 247, второй оракул не пишется.
К-13: н/п — новых секретов и наружных каналов нет.
К-14: чисто — вход: CONTROL 247 hit-review GREEN RAW_RC 0 (вердикт Crit247c); отсутствующая двусторонность numbered-клетки входит в Б-1, отдельного блока нет.
К-15: чисто — вход: --catalog в листе rc 0; EXCEPTION247 census 4 клетки/2 стаба/2 связи сверен с кодом exception247.py.
К-16: чисто — вход: КЛАСС РИСКА рисковый совпадает с предметом (авторизация приёмки), модель угроз обновлена адресно, НЕ ЗАЩИЩАЕТ сохранено.
К-17: н/п — станционный предмет, продуктовая модель 188 не объявлена.
