FAIL
OBJECT=8d193c420eb101e86c0e2376bd41c8f30cc68fae
СУД: repo=dev-harness; предмет=259; фаза=контракт v2; роль=critic; вызов=1/1; сессия=Crit259v2; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=8d193c420eb101e86c0e2376bd41c8f30cc68fae; предыдущий=нет; исключение=нет

Повторный вызов того же судьи на тот же OBJECT (первый заход Crit259v2 прерван блоком среды Н-85, замок освобождён --osvobodit, круг не потрачен). Вердикт вынесен заново, своим судом; находка прошлого захода (И5/reviewer2) перепроверена воспроизведением, не перенята на веру.

Копия: /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tcc09b5743/m, ветка wip/259/critic на OBJECT (сверено git rev-parse HEAD). Setup pre_judge rc0. Модельный след: bash scripts/models_actual.sh --tsv --bind --session Crit259v2 → `critic openai-codex/gpt-6.1-terra allowed Crit259v2 8d193c420eb101e86c0e2376bd41c8f30cc68fae` (назначение critic=apex-sol→@gpt-terra=openai-codex/gpt-6.1-terra по config/agent_models.json:103,60-61). Строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле 95a025b75 совпадает с /tmp/dev-harness-verify/orch/razreshil-259-v2.txt дословно (diff пуст, 1 вхождение). registry/plan.tsv:188 — 259 пара 3.

# Блокирующие находки

## Б-1 (К-14, К-09) — позднее переопределение lane проходит статику, тест фактически не исполняется

ОБЯЗАТЕЛЬСТВО: contracts/259-fast-done-reviewer-verdikt.md:34 (И7) — «тест в CI»: lane-шаг обязан свидетельствовать исполнение изменённого теста карточки.
СОСТОЯНИЕ: committed runner, в котором после единственного top-level присваивания LANES=dict стоит условное присваивание элемента (`if <cond>: LANES['postgres']=[]`); рабочий вызов `--lane postgres` исполняет пустой список, тест не запускается.
НАБЛЮДЕНИЕ: grammar И7 требует «ровно одно top-level присваивание LANES=dict» и не запрещает последующие statements; модель fixtures/workshop_project/fast_done_reviewer_259/v2.py:150-158 (lane_match) разбирает только top-level дерево и возвращает True для такого файла.
ОБХОД: скрипт /home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/tcc09b5743/m/tmp/j/reassign_attack.py (python3 -B, raw = top-level LANES с postgres-тройкой + `if True: LANES['postgres']=[]`): вывод `model= True` при фактическом `LANES['postgres'] == []` (exec того же файла). Источник входа — автор PR контролирует committed runner в diff(B,H) (regular blob, правка разрешена предметом); механизм — статический AST-предикат «одно top-level присваивание» без запрета повторных присваиваний/мутаций словаря; наблюдаемое нарушение — свидетельство «тест в CI» выдано, тест не исполнен. Клетки lane-late-override / lane-reassign в каталоге нет (cases: v2.py CASES, carrier_v2.py CASES — проверено grep и B --catalog).

## Б-2 (К-14, К-09) — continue-on-error на шаге теста превращает фактический провал теста в положительное свидетельство

ОБЯЗАТЕЛЬСТВО: contracts/259-fast-done-reviewer-verdikt.md:36 (И8) и :38 (И9) — свидетельство исполнения доказывает успех нужного шага.
СОСТОЯНИЕ: workflow-шаг теста с `continue-on-error: true`; тест реально падает (outcome=failure), GitHub маркирует шаг conclusion=success, job success, check-run success.
НАБЛЮДЕНИЕ: И8 перечисляет исключения (literal false, многострочные run, shell-обёртки, чужой working-directory), но continue-on-error не назван; контракт не содержит слова «continue» вовсе (grep: 0 вхождений). Модель v2.py:210-234 (execution_witness / required_test) проверяет только status/conclusion и не различает подавленный провал.
ОБХОД: скрипт tmp/j/coe_red.py: workflow со шагом `run: node --test tests/e2e/a.js` + `continue-on-error: true`, step conclusion=success → вывод `HONTEST GREEN: continue-on-error suppressed real red test and gate passed`. Тот же мир проходит и с мутацией v2-ignore-step-success (`MUTATED ALSO ACCEPTED`) — существующий стаб не закрывает класс. Источник входа — автор PR контролирует committed ci.workflow на H; механизм — свидетельство читает только conclusion шага; наблюдаемое нарушение — красный тест принят как зелёный. Независимый check_ci_gate («любой failure») здесь тоже молчит: check-run шага с continue-on-error имеет conclusion=success, подавление происходит раньше, на уровне шага.

## Б-3 (К-02) — И5 сужает слово владельца: только точное origin/wip/<NNN>/reviewer вместо reviewer*

ОБЯЗАТЕЛЬСТВО: слово владельца R-1079/m5390 (РАЗРЕШИЛ в 95a025b75, сверено дословно) — «identity reviewer доказывается равенством blob вердикта с коммитом автора reviewer в истории опубликованной ветки origin/wip/<NNN>/reviewer*» (glob: reviewer, reviewer2, …).
СОСТОЯНИЕ: честная опубликованная ветка wip/095/reviewer2 (живой факт: `git ls-remote --heads origin 'refs/heads/wip/*/reviewer2'` → b4580667476cb70046ba97cecfaeff0de6f7794d refs/heads/wip/095/reviewer2) с корректным reviewer-носителем.
НАБЛЮДЕНИЕ: contracts/259-fast-done-reviewer-verdikt.md:30 (И5) называет только S=origin/wip/<NNN>/reviewer без glob; модель fixtures/workshop_project/fast_done_reviewer_259/carrier_v2.py:94 (published_source) строит только точное имя. Воспроизведение tmp/j/reviewer2.py: curl вызван единожды на .../wip/777/reviewer, отказ `refusal (2, 'NOT_DETERMINED: verdict')` — допустимый владельцем носитель отвергнут. Сужение канона (прецедент 157 v4: честная модель должна проходить дополнительные входы владельца; отказ специально добавленным фильтром — блок); найдено прошлым заходом и подтверждено моим воспроизведением.

# Советы (не блокируют)

С-1: строка 52 контракта обещает `check_sdacha --run → rc0 при станционных лимитах 300 с/команду и 900 с/лист без ENV-повышения`; фактический прогон листа занял 2477 с и потребовал задокументированного ENV-шва (SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=600, контракт 193 И3/R-0102). Заявление и факт расходятся; привести текст или бюджет станции.

С-2: `B --catalog` без VALIDATE_STD_SHELLCHECK даёт rc2 VALIDATOR_MISSING; критерий строкой 45 требует env — корректно, но стоит явно указать rc2-поведение в SDACHA, чтобы зелёный лист не зависел от молчаливого окружения.

## Карта классов

К-01: чисто — вход: setup pre_judge rc0, spec/provodka/threat/precision rc0, SDACHA-лист rc0 17/17; сдаточный лист автора перезапущен, rc совпал
К-02: блок — Б-3 (сужение слова владельца R-1079: точное имя reviewer вместо reviewer*)
К-03: чисто — вход: diff v1→v2 только по объявленным заменам 258 И10б / 259 И2/И4/И5; полный путь done_contract.sh побайтово (клетка full-path-unchanged зелёная в листе)
К-04: чисто — вход: правки только в ЗОНА architect (контракт + семья 259 + перечисленные файлы 258), зоны не расширены; census context.py в листе rc0
К-05: чисто — вход: каждый пункт приёмки — команда с rc (каталог/синтаксис/лист/двери verify.py)
К-06: чисто — вход: NOT_DETERMINED rc2 в клетках (unknown-object, blob-symlink, reviews-*); нечитаемая публикация rc2 (воспроизведено в Б-3)
К-07: чисто — вход: обе публичные CLI — швы семьи, модель не устанавливается в scripts; лист прогнан на настоящем дереве
К-08: блок — Б-1 и Б-2: классы «позднее переопределение lane» и «continue-on-error» не имеют различающей красной клетки; существующие стабы эти ветви не красят
К-09: чисто — вход: 28 lane/witness-клеток каталога покрывают объявленные ветви; недостающие классы учтены в К-08
К-10: чисто — вход: свидетельство читает полный API-выход (total_count≠len → ValueError), не строку-маркер
К-11: чисто — вход: свидетельство — внешний GitHub API + опубликованный ref, не сам субъект
К-12: чисто — вход: ast.parse + literal_eval, yaml.safe_load, Git plumbing; самописного оракула формата нет
К-13: чисто — вход: whitelist выхода, synthetic credentials отсутствуют (hygiene-дверь листа зелёная)
К-14: блок — Б-1/Б-2: честная с виду запись (committed runner/witness) проходит при фактически неисполненном тесте
К-15: чисто — вход: CELLS 255 / STABS 24 / BEFORE_RED 14 пересчитаны независимо и совпали с SDACHA; --partitions/--partition-regression зелёные в листе
К-16: чисто — вход: КЛАСС РИСКА «рисковый» соответствует предмету (дверь закрытия); «Git author — не личность» назван в НЕ ЗАЩИЩАЕТ
К-17: н/п — станционная дверь, не продуктовая операция/новый writer

# Проверенное (команды и rc)

- `bash scripts/pre_judge.sh setup --repo $PWD --object <OBJECT> --subject 259 --role critic` → rc0.
- `SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=600 bash scripts/check_sdacha.sh . contracts/259-fast-done-reviewer-verdikt.md --run` → rc0, `СДАЧА: лист зелёный (двери=17 карта=17/17 дельта=0)`, 2476.95 с, свежий системный TMPDIR, PYTHONDONTWRITEBYTECODE=1. Шов выставлен и задокументирован заданием (лист тяжёлее станционного бюджета 900 с; сама дверь/лимиты не менялись).
- `bash scripts/check_spec_ready.sh . contracts/259-…` → rc0; `bash scripts/check_provodka.sh --grammar . contracts/259-…` → rc0; `bash scripts/check_threat_model.sh . …` → rc0 (ЗАЩИЩАЕТ 3 / НЕ ЗАЩИЩАЕТ 4); `bash scripts/check_precision_gate.sh . …` → rc0; `bash scripts/check_ceilings.sh .` → rc0.
- `B --catalog` (с VALIDATE_STD_SHELLCHECK) → rc0, CELLS 255 STABS 24, before_red 14; `B --sintaksis` → rc0. Независимый пересчёт: PYTHONPATH=fixtures/... python3 -c 'import cases,stabs' → CELLS 255, BEFORE_RED 14, LINKS 24.
- Атаки (каждая — файлом через write, затем python3 -B): tmp/j/lane_attacks.py (существующие стабы v2-lane-ignore-key / v2-lane-allow-prefix честно красные: honest=False, mutated=True), tmp/j/reassign_attack.py (Б-1), tmp/j/coe_red.py и tmp/j/coe_attack.py (Б-2), tmp/j/reviewer2.py (Б-3), tmp/j/conditional_lane.py (Б-1).
- `git log -3 --format='%h %an %s' OBJECT`; `git diff --stat origin/main OBJECT`; теги frozen/contracts/259/1 (1d7ec81a) и 258/2 (8cd44634) на месте, diff v1→v2 по контракту +40/−25; семья fast_track_258 затронута только SDACHA.md (+9) и probe.py (+22/−6, конверсия по объявленной ЗОНЕ architect — в границах замороженной зоны 259/1, расползания нет: AGENTS.md/roles/registry вне диффа).
- `git ls-remote --heads origin 'refs/heads/wip/*/reviewer2'` → wip/095/reviewer2 живая (Б-3).
- `bash scripts/models_actual.sh --tsv --bind --session Crit259v2` → openai-codex/gpt-6.1-terra allowed на OBJECT (приведён полностью выше).

# Непроверенное

- `B --repo .` на current production и verify.py --b4 --before-implementation отдельно мною не гонялись: обе Repo-двери входят в зелёный лист check_sdacha (17/17); before-множество (14 клеток) сверено каталогом.
- Живые прогоны против настоящего GitHub API не выполнялись (synthetic transport по конструкции семьи); достижимость шести старых mob-PR контрактом сама объявлена остатком, два живых блокера (mob279 СУД без вызов=; check_ci_gate «любой failure») корректно переданы оркестратору и не скрыты.

# Итог

Три блокирующих класса: два пропуска в границе клетки «тест в CI» (Б-1 позднее переопределение lane, Б-2 continue-on-error) и одно сужение против слова владельца (Б-3 reviewer*). Закрытие — адресными красными клетками и glob-механизмом published_source; форма контракта, зоны, сдаточный лист, модель угроз, проводка и счётчики возражений не вызвали.
