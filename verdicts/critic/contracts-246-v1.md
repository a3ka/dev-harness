FAIL
OBJECT=26a59b597a3b559563aa5fdbce26e20d7fcc52c5

СУД: repo=dev-harness; предмет=246; фаза=контракт; роль=critic; вызов=1/2; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit246a; SHA=26a59b597a3b559563aa5fdbce26e20d7fcc52c5; предыдущий=нет; исключение=нет

# Контракт 246 — вердикт критика, вызов 1

Предмет закоммичен (26a59b597, ветка wip/246/critic), набор артефактов полон: предмет,
критерий готовности с rc-командами, исполнители и ЗОНА-строки, КЛАСС РИСКА, модель угроз,
ПРОВОДКА, census. Разбирался контракт `contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md`
и его батарея `fixtures/workshop_project/bjudzhet_krugov_246/`.

## Блокирующая находка

БЛОКИРУЕТ contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md:56 (также :27, :52, :124, :214;
fixtures/workshop_project/bjudzhet_krugov_246/build.py:23-26, :99, :103) — эталонная честная модель
мигрирует норму Г-4 вычитанием: G4_NEW удаляет из замороженной нормы 229 предложения, лежащие вне
границы 246.
ОБЯЗАТЕЛЬСТВО: контракт объявляет «прочее сохранено» для config/judges-policy.json и
roles/orchestrator.md в пересечениях 229 (:124, :214), «Мигрировать Г-4 нормы конфига и роли
одновременно» (:27), «Прежняя Г-4 семантика 229 сохранена» (И2, :52), «Г-4 конфига и orchestrator
мигрируют вместе» (И4, :56); слово владельца R-0833 снимает только счётный стоп для доказанного
ремонта и не разрешает сужать арбитражный маршрут 229.
СОСТОЯНИЕ: реализованный носитель, повторяющий эталон build.py (его благословляет приёмочная дверь
`B --model` → rc0 FAILURES 0), в котором Г-4 в config/judges-policy.json и roles/orchestrator.md
потеряла предложения «При ARBITRATION_REQUIRED созови arbiter автоматически с открытыми блоками и
позицией автора», «accept и ещё один critic из запроса арбитража не следуют», «Владельцу только
К ВЛАДЕЛЬЦУ», «повторный запрос одного адреса не порождает второго арбитра» — все 44 клетки батареи
при этом зелёные.
НАБЛЮДЕНИЕ: `git show 91c3fd1f10c9dabe7110a1b34535e04cf2b9c769:config/judges-policy.json | jq -r
'.norms["roles/orchestrator.md"]["Г-4"]'` даёт G4_OLD с четырьмя названными предложениями;
fixtures/workshop_project/bjudzhet_krugov_246/build.py:23-26 (G4_NEW) их не содержит; в BASE
roles/orchestrator.md эта строка ровно одна (строка 411), дублей нормы нет — после миграции
предложения исчезают из обоих носителей; в CASES/MUTATIONS (probe.py:20-36, build.py:108-139) нет
ни одной клетки или стаба по Г-4, существующая батарея 229 пинует свой снимок, а не живой конфиг.
ОБХОД: состояние «Г-4 = G4_NEW» удовлетворяет критерию (`--model` rc0, `--stabs` ЖИВЫХ 0,
`--repo .` красна ровно на 31 клетке границы), ничего не требуя о сохранении прежних предложений
Г-4, — критерий ложен ровно в той части, в которой он объявил «прочее сохранено».
КЛАСС: К-03 (чужие frozen-обязательства 229 сужены без полномочия) + К-08 (у миграции Г-4 нет
различающей клетки: удаление «прочего» невидимо батарее).
СВОЙСТВО ЗАКРЫТИЯ: миграция Г-4 получает различающую клетку/стаб — честный сосед хранит все прежние
предложения Г-4 и добавляет 246-предложение, мутация «удалить прежние предложения» красит клетку;
либо эталон build.py пинует дословный целевой текст Г-4, сохраняющий каждое прежнее предложение.

## Советы (не блокируют; закрываются по усмотрению автора)

СОВЕТ fixtures/workshop_project/bjudzhet_krugov_246/probe.py:291 — клетка proof-stale остаётся зелёной
и без ветки STALE_VERDICT: вариант stale правит вердикт-файл между verdictCommit и OBJECT, и отказ
приходит из UNADDRESSED_DIFF, а не из проверки «более нового вердикта». Моя мутация (удаление
`raise ValueError('STALE_VERDICT')`) клетку не покраснела. Ловец: клетка/стаб, где более новый
вердикт того же класса лежит целиком внутри путей блока — тогда STALE_VERDICT остаётся единственным
различителем.
СОВЕТ fixtures/workshop_project/bjudzhet_krugov_246/build.py:74-79 — модель freeze-петли вызывает
judges_repair с `|| exit 1`: вердикт с OBJECT=, чей receipt неконформен, даёт freeze rc1
«ОТКАЗ: JUDGES_REPAIR_INVALID» — новое поведение двери, не покрытое клеткой и не названное в
«Прочие freeze-двери неизменны». Ловец: клетка freeze с неконформным receipt-OBJECT.
СОВЕТ контракта «Предмет и основание» — слово R-0833 (kontrol 0ce2c935) на HEAD не закоммичено ни в
docs/owner, ни в реестре (grep по дереву — только контракт и батарея); проверяемая фиксация слова
остаётся за orchestrator'ом в main вместе с общей Н-записью, как контракт и объявляет.

## Карта классов

К-01: чисто — `bash scripts/check_sdacha.sh . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md --run` rc0 «СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=0)»; `bash scripts/check_precision_gate.sh <копия> contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md` rc0 OK; pre_critic — ворота оркестратора, по заданию не повторялись.
К-02: чисто — вход: R-0833 процитирована дословно и совпадает со словом в задании оркестратора; первоисточники боли существуют на HEAD (verdicts/arbitration/predmet-243-kap-adversary.md, verdicts/adversary/contracts-245-impl-v1-vyzov2.md, verdicts/review/contracts-244-impl-v1-vyzov1.md); Н-171 и Н-57 найдены в NABLIUDENIA.md (строки 1406, 5034).
К-03: блок — «Блокирующая находка» выше: Г-4-миграция вычитает чужие frozen-обязательства 229.
К-04: чисто — вход: зоны architect/implementer/orchestrator/critic/adversary/reviewer покрывают все заявленные файлы (контракт+батарея; scripts+roles+config; registry/ci+workflow; verdicts); census 223/449 сгенерирован context.py по живым frozen-тегам и сверен с source.json (base 91c3fd1f…, pinned); строка реестра 246 закоммичена на BASE (91c3fd1f1).
К-05: чисто — вход: каждый пункт приёмочного критерия — команда с кодом возврата (--model rc0, --stabs rc0, --repo . rc1 ровно на границе, --catalog/--sintaksis/context.py/check_spec_ready/check_provodka rc0; --case даёт одиночную красную).
К-06: чисто — вход: probe.run() поднимает Infrastructure на Traceback субъекта, обёртка даёт rc2 NOT_IMPLEMENTED; отказ среды не засчитывается красной клеткой.
К-07: чисто — вход: клетки гоняют настоящие scripts/judges_policy.py, zamok_predmeta.sh --sudit, freeze_contract.sh, profile_resolver.sh в собственных Git-мирах с bare origin; установка собирается git archive из pinned BASE.
К-08: блок — у миграции Г-4 нет различающей клетки (см. находку); по остальным операциям: 19 стабов автора + 4 моих мутации, три пойманы именованным красным, четвёртая закрыта смежной клеткой через UNADDRESSED_DIFF (совет 1).
К-09: чисто — вход: repair/ordinary для трёх классов судей, история бюджета, freeze v1/v2/текст-контракта, helper valid/invalid, D11 same-object, подделки адреса/автора/предка/diff/подстроки/повтора/equal-object — 44 клетки каталога.
К-10: чисто — вход: rc/stdout/stderr проверяются раздельно; START-строки ledger и frozen-теги сверяются до/после субъекта.
К-11: чисто — вход: ожидания — литералы в коде до вызова субъекта; оракул не перечитывает диск субъекта; BASE и census pinned в source.json.
К-12: чисто — вход: JSON Schema (Draft202012Validator) + git plumbing + существующий profile_resolver; второй самописный JSON-парсер и новый журнал отсутствуют.
К-13: н/п — секретов и живых credentials в предмете нет (контракт: «Новых GitHub secrets/variables/environments/settings нет»).
К-14: чисто — вход: у каждого стаба честный сосед зелёный под той же мутацией (probe --stabs: HONEST_NEIGHBOR True ×19; мои атаки аналогично); конформные ordinary/D11/кап-соседи зелёные.
К-15: чисто — вход: CELLS 44 / STABS 19 / PRODUCTION_RED 31 из кода совпадают с SDACHA.md и evidence.txt; census FROZEN 223 / INTERSECTIONS 449 / MISSING 0; шесть role=строк ПРОВОДКИ дословно равны build.py:NORM, charter-строка входит в AGENTS_PROPOSAL.md (проверено скриптом сравнения).
К-16: чисто — вход: КЛАСС РИСКА «обыный» обоснован — счётная классификация повторов, не права/роли/деньги/ПД; модель угроз по форме 041, границы с ловцами названы.
К-17: н/п — инструмент станции; продуктовая операция/writers/scope_id модели 188 отсутствуют (контракт: АРХИТЕКТУРА не применимо).


## Проверено (команда + rc; всё в чистой среде env -i PATH HOME TMPDIR LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=0.11.0, scratch вне копии)

- `bash scripts/check_sdacha.sh . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md --run` → rc0, 409 c, «двери=9 карта=17/17 дельта=0» (внутри прогнаны каталог, синтаксис, модель 44/0, стабы 19/0, production rc1 ровно 31, census, ceilings, spec, wiring) — заявленный rc 0 совпал.
- `bash scripts/check_precision_gate.sh /tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Crit246a contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md` → rc0 OK (норма 043: контракт вводит новые ЗОНА-строки и семью case-файлов).
- `jq -r '.base, (.sources|length), (.declarations|length)' fixtures/workshop_project/bjudzhet_krugov_246/source.json` → 91c3fd1f10c9dabe7110a1b34535e04cf2b9c769 / 223 / 449; intersections.txt — 449 строк.
- `git show 91c3fd1f…:config/judges-policy.json | jq -r '.norms["roles/orchestrator.md"]["Г-4"]'` → G4_OLD (опора блокирующей находки); grep BASE roles/orchestrator.md — одно вхождение (строка 411).
- Скрипт сравнения: 6 тел role= ПРОВОДКА == build.NORM (True), charter-строка ∈ AGENTS_PROPOSAL.md (True).
- AGENTS.md: правило 12 (~:250), шаги 5–7 (~:167–174), фраза после шага 8 (~:178) — соответствуют адресам AGENTS_PROPOSAL.md; контракт устав не правит (диф OBJECT — только контракт и батарея).
- Мои мутации против честной модели (одноразовые установки из BASE, команда:
  `env -i … python3 -B <копия>/tmp/j/attack_critic246.py` и `…attack_critic246b.py`):
  - ATTACK critic246-freeze-text-bypass NAMED_RED True HONEST_NEIGHBOR True (FREEZE_CAP) — удаление `if freeze_contract in delta: return 'ordinary'` поймано клеткой freeze-text-repair;
  - ATTACK critic246-duplicate-bypass NAMED_RED True HONEST_NEIGHBOR True (PROOF_INVALID) — удаление DUPLICATE_RECORD поймано клеткой proof-duplicate;
  - ATTACK critic246-zamok-pattern-removed NAMED_RED True HONEST_NEIGHBOR True (LOCK_PROOF) — выбрасывание JUDGES_REPAIR_INVALID* из case замка поймано клеткой lock-invalid;
  - ATTACK critic246-stale-bypass NAMED_RED False (клетка зелёная через UNADDRESSED_DIFF) — совет 1.

## Непроверенное

- pre_critic.sh — официальные ворота оркестратора, повтор не требовался (по заданию).
- Поведение реализованного носителя (implementer ещё не работал): production-дверь после реализации, judge_gate/done_contract на слитом кандидате, CI-step и gen_ci_steps — вне этого вызова.
- Платные судьи не вызывались; консультант не требовался (находка одного класса, инженерная).
- Семантическая достаточность evidence внутри JUDGES_DEFECT — cognitive-only по модели угроз; ловец — тот же класс судьи на месте, здесь не проверяема.

## Модельный след

`bash scripts/models_actual.sh --tsv --bind --session Crit246a` → rc0, полностью:

```
critic	openai-codex/gpt-6.1-terra	allowed	Crit246a	26a59b597a3b559563aa5fdbce26e20d7fcc52c5
critic	openai-codex/gpt-6.1-terra	allowed	Crit246a	26a59b597a3b559563aa5fdbce26e20d7fcc52c5
critic	zai/glm-5.3	denied	Crit246a	26a59b597a3b559563aa5fdbce26e20d7fcc52c5
```

Фактическая модель судьи — openai-codex/gpt-6.1-terra (allowed, привязана к OBJECT); строка
zai/glm-5.3 — denied, fallback не состоялся. Совпадение с моделью автора отказа не даёт (контракт
166). Вердикт коммичен identity critic в собственной копии; push не делался.
