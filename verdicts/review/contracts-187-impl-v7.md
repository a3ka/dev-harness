accept
OBJECT=e08dec490bff4a4340fc841cfdeb9251bf0b8ffa

СУД: repo=dev-harness; предмет=187 v4 (frozen/contracts/187/4, допуск L3 по опубликованному решению владельца); роль=reviewer; вызов 1 (один полный, класс риска обычный, adversary нет); сессия=Rev187a; модель-план=openai-codex/gpt-6.1-terra (HANDOFF, СУД 08:50Z); модель-факт=anthropic/claude-opus-5-5 (фолбэк R-0842, `allowed`); SHA=e08dec490bff4a4340fc841cfdeb9251bf0b8ffa (tip origin/wip/int-187/impl/orchestrator, PR #1734); база=merge-base f85cb5750b; предыдущий по v4=нет; исключение=нет. Дата 2026-12-10.

ИМЯ НОСИТЕЛЯ. В задании указано `verdicts/review/contracts-187-impl-v1.md`, но этот файл уже лежит на HEAD: это FAIL Rev187v1 от 11.11 на OBJECT 834745ed88. Затирать чужой вердикт я не стал. Носитель назван следующим свободным номером, `contracts-187-impl-v7.md`. Поле `вызов=` в СУД намеренно не пишу: по `config/done_forms.json` (plain_call_from_record) оно подменило бы номер круга, и ключ совпал бы с impl-v1/impl-v3. [INFERENCE, done не запускал] Выбор свежего носителя в done по 187: и до этого вердикта ключи impl-v1/impl-v3 (вызов=1) и impl-v2/impl-v4 (вызов=2) совпадали, а самый большой ключ у `contracts-187-v8` (8). Поэтому done по 187 выберет не этот носитель. Как именовать носитель для done, решает оркестратор.

## Обоснование

Реализация закрывает обещание v4 в пределах зоны. L3 проходит дверь (make_task, freeze, check_architecture_contract) только при одной опубликованной записи `allow` на first-parent линии `refs/remotes/origin/main`, и все семь полей должны совпасть буквально. Во всех остальных случаях дверь отказывает с ARCH_OWNER rc 1 до выдачи пака и до frozen-тега. Остальные проверки не ослаблены. Батарея и контракт не подгонялись. Шесть собственных мутаций читателя краснят клетки батареи.

### 1. Область правки — соответствует
- `git log --format='%h %an %s' origin/main..HEAD`: 35ad191f0 (implementer), c3abcf371 (orchestrator, merge impl-a), d704573e8 (architect, census 235), e08dec490 (orchestrator, CI-строка).
- `git diff origin/main...HEAD --stat` (rc 0): scripts/check_architecture_contract.sh (406 строк), scripts/freeze_contract.sh, scripts/make_task.sh — это зона implementer 187. registry/ci-steps.tsv — строка orchestrator. fixtures/workshop_project/zakryt_spawn_235/context.json — census, коммит architect d704573e8, не судится. В двухточечном diff файл verdicts/arbitration/odin-klass-2026-12-10.md выглядит удалённым, но это артефакт сравнения: origin/main ушёл на 1 коммит вперёд, а трёхточечный diff его не содержит.
- `git diff origin/main...HEAD -- contracts/187-arhitektura-v-processe.md fixtures/workshop_project/architecture_process_187/ | wc -l` → 0.
- `git diff --stat frozen/contracts/187/4 HEAD -- fixtures/workshop_project/architecture_process_187/ contracts/187-arhitektura-v-processe.md` → пусто. Блоб контракта d621dc77 совпадает на теге и на HEAD.
- Строка CI — точный откат карантина 0b086fb95: до него было `… --repo .`, в карантине `--model && --stabs`, теперь снова `--repo .`.
- Норма не тронута: roles/ и contracts/ в diff отсутствуют.

### 2. Сырой вывод — перезапущен мной, соло, последовательно
Окружение: `env -i PATH HOME=<cwd>/tmp/h TMPDIR=<cwd>/tmp/t LANG=C.UTF-8 VALIDATE_STD_SHELLCHECK=…/shellcheck/0.11.0/shellcheck SDACHA_TIMEOUT_SEK=1800 SDACHA_BUDZHET_SEK=2700`.
- `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo .` → `CELLS=161 STABS=0 FAILURES=0`, rc=0 (397 с).
- `… --model` → `CELLS=161 STABS=0 FAILURES=0`, rc=0.
- `… --stabs` → `CELLS=161 STABS=151 FAILURES=0`, rc=0. ZHIV нет.
- `… --catalog` → `CELLS=161 STABS=151 DANGLING=[]`, rc=0.
- `bash fixtures/workshop_project/arch_component_170/red_arch_component_170.sh --repo .` → rc=0; `--model` → rc=0.
- `bash scripts/check_architecture_contract.sh --repo . contracts/187-arhitektura-v-processe.md` → `ARCH_187A_SKIP: проект не в режиме 187а`, rc=0.
- `bash scripts/gen_ci_steps.sh --check` → rc=0.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object e08dec490… --subject 187 --role reviewer` → rc=0.

Подсчёт своей мерой, импортом модулей батареи (`python3 -c 'import owner_decision, workflow_probe'`): owner_decision.SPECS=26 → CASES=50 (26 task + 24 freeze: subject-spoof/selector-mismatch только task; 50 совпадает с отбором `owner-*` из workflow_probe.CASES), owner STABS=17, workflow_probe.CASES=146. Сверх 146 идут клетки brief_stderr, brief_signals и самопроверка границы pin, что даёт CELLS=161. Отдельный прогон только owner-* клеток плюс brief дал CELLS=65.

### 3. Подгонка под код — нет. Мутации читателя `arch187_owner_l3`
Схема: копия дерева HEAD (`git archive`) в `<cwd>/tmp/mut`, в ней подменяется `scripts/check_architecture_contract.sh`. Запуск батареи 187 `--repo <mut>`, отобраны только owner-* клетки (драйвер `<cwd>/tmp/owner_only.py` заменяет `workflow_probe.CASES` фильтром, код батареи не трогается). Контроль без мутации: `CELLS=65 FAILURES=0` rc 0.
| мутант | правка | красные клетки | rc |
|---|---|---|---|
| M1 ослабить полное совпадение | убрано сравнение `cand2`/contractSha256 | owner-task-stale-contract, owner-freeze-stale-contract | 1 |
| M2 не first-parent | `git log` без `--first-parent` | owner-task-merge-record, owner-freeze-merge-record | 1 |
| M3 пропустить revoke | `revoke` принимается как `allow` | owner-task-revoked, owner-freeze-revoked | 1 |
| M4 дубликат записи | `cand_n -ne 1` → `-lt 1` | owner-task-duplicate-record, owner-freeze-duplicate-record | 1 |
| M5 локальный ref | `refs/remotes/origin/main` → `HEAD` | owner-task/freeze-unpublished, owner-task/freeze-no-refs | 1 |
| M6 допуск без refs | ветка «refs недоступны» → `return 0` | owner-task-no-refs, owner-freeze-no-refs | 1 |
Каждая мутация ловится клеткой и на task-, и на freeze-двери. Барьер «нет пака / нет frozen-тега при rc 1» проверяется самой батареей (PACK_MARKER, `frozen/contracts/777/*`).

Fail-closed, по чтению кода `arch187_owner_l3` (строки 1205–1370). Отказ ARCH_OWNER rc 1 выдаётся в каждом из случаев:
- нет текста, корня или пути контракта;
- нет HEAD-блоба;
- не вычислился sha256: проверяется реальный вызов и форма ответа;
- строка `АРХИТЕКТУРА-РЕШЕНИЕ:` отсутствует или встречается не ровно один раз;
- идентификаторы в контракте и в тексте не совпадают;
- repoId не прочитан или вне грамматики;
- subject вне `[0-9]{3}`;
- `SUBJECT=` расходится с предметом;
- lock без `.commit` или `.snapshotDigest` либо вне hex-грамматики;
- компоненты пусты;
- нет `refs/remotes/origin/main`;
- нет записи на first-parent;
- запись не одна, полей не 7 или нет буквального совпадения при allow.

Допуск стоит в `arch187_check_text` после грамматики строки и до `arch187_model_prepare`, членства и зон. Поэтому допуск не заменяет остальные проверки: клетки owner-*-unmapped/foreign-zone/duplicate краснеют своими PATH_WITHOUT_COMPONENT/ARCH_ZONE/ARCH_LINE_MISSING. Клетки l1/l2 зелёные без решения.

L1/L2, ARCH_PIN, ARCH_COMPONENT_NET и ARCH_DRAFT не ослаблены. Удалённые строки diff (`git diff origin/main...HEAD -- scripts | grep '^-'`) — это только безусловный отказ L3, вынос грамматики id в `arch187_id_conform` (case-шаблон байт в байт) и старые сигнатуры вызова. `ARCH_PIN|ARCH_COMPONENT_NET|ARCH_DRAFT` в diff встречаются 0 раз. Клетки pin-*/applicability-* в `--repo .` зелёные.

### 4. Границы
pre_critic зовёт дверь с `--model-only`, при этом строка и L3 не судятся — так было и до v4, файл не менялся. Контракт v4 наблюдает rc, пак make_task и frozen-тег, поэтому это не нарушение.

## СОВЕТЫ (не блок; testFinding=residual / cognitive)
- С-1 (production, совет). Новейшая запись пары с неверной разбивкой до поля предмета не считается записью пары: двойной пробел после префикса или отступ у строки. Тогда читатель уходит к старому `allow`. Проверено: `arch187_owner_fields " R-0830/V-0391 …"` → f0=[] (8 полей). Контракт запрещает fallback явно для «дублей/хвоста/лишнего поля», и эти случаи обработаны: хвост, CR и лишнее поле при буквальных f0/f1 дают отказ. Неконформная строка по грамматике контракта записью не является, поэтому это не нарушение. Но «испорченный revoke» молча не отзывает. Ловец — издатель и владелец (публикация через маршрут станции). Возможная мера на следующий v+1 — отказ на любую строку с префиксом в новейшем коммите, если она неконформна.
- С-2 (сложность, совет). `arch187_hex_conform` повторяет перечислительную проверку hex из `arch187_pin_full_sha`. Следующая правка грамматики hex затронет два места. Не блок, потому что более простая форма не названа приёмкой.
- С-3. Отсутствие строки `SUBJECT=` в тексте задания не отказ: предмет всё равно берётся из `--contract`, задание сменить его не может. Это соответствует «задание не может само сменить предмет».

## ПАРАЗИТНАЯ СЛОЖНОСТЬ (050)
- `arch187_owner_l3` + разбор полей (`arch187_owner_word`, `arch187_owner_fields`). (1) Свойство «СВИДЕТЕЛЬСТВО ВЛАДЕЛЬЦА ДЛЯ L3». (2) Состояние явное: аргументы text/repo/subject/cpath, выход rc и ARCH187_REFUSAL, записи состояния нет. (3) Связанных файлов 1 (дверь), вызывающие передают 2 аргумента. (4) Модуль глубокий: интерфейс из 4 аргументов и rc 0/1, за ним разбор семи полей и first-parent. (5) Потребитель — клетки owner-* батареи. ESSENTIAL.
- Грамматики полей (`arch187_decision_conform`, `_subject_conform`, `_hex_conform`, `_repo_id_conform`, `_id_conform`, `_sha256_file`). (1) Алфавиты полей контракта. (2) Состояния нет. (3) Файлов 1. (4) Каждая — предикат с rc. (5) Потребитель — owner_l3. `_id_conform` убирает прежнюю копию. ESSENTIAL, кроме совета С-2.
- `arch187_repo_id`, `arch187_owner_subject`. (1) Предмет `<repoId>/<subjectId>`. (2) ARCH187_REPO_ID явно. (3) Канал резолвера профиля тот же, что у scope. (4) и (5) — потребитель owner_l3. ESSENTIAL.
- Аргументы `[subject] [contract]` у `arch187_check_text`. (1) subject из `--contract` или имени контракта, редакция из HEAD-блоба. (3) Три вызывающих обновлены в одном diff. ESSENTIAL.

## СВЕРКА-АРХИТЕКТУРЫ: размещение — правило L3 живёт в одной реализации, двери (`check_architecture_contract.sh`, библиотечный режим для make_task и freeze), второй копии нет; зависимости — git, sha256sum, jq, profile_resolver (уже были в двери), новых нет; писатели — читатель ничего не пишет (временный файл блоба удаляется), токена и состояния нет; операции — git cat-file, rev-parse, log --first-parent, fetch не делается; `bindings.json` — в репозитории станции отсутствует (glob `**/bindings.json` пуст), сверять нечего; долг не расширен (копия грамматики id удалена); diff модели — нет, уровень L1 (механизм двери в рамках frozen 187/4); L2/L3 не затронуты.
СВЕРКА-СТАНДАРТОВ: AGENTS.md станции не объявляет docs/ARCHITECTURE.md и docs/CODING-STANDARDS.md (обоих файлов нет) — не применимо.
ОСТАТОК: 187/4 §v4 «НЕ ЗАЩИЩАЕТ» (компрометация origin/main, ложь издателя, клиентская отправка и runtime admission) — не укусил. В diff нет кода, который выдаёт атрибуцию коммита за личность владельца или разрешает отправку/admission. Допуск используется только в `arch187_check_text`.

## Проверено (команда → rc)
Перечислено выше в §1–3. Дополнительно:
- `git fetch origin wip/011/s1/orchestrator; git show FETCH_HEAD:HANDOFF.md | grep -n Rev187` → строка 8, СУД 08:50Z, сессия Rev187a, OBJECT совпадает.
- Мутанты M1–M6 → rc 1 каждый, контроль rc 0.

## Не проверено
- CI #1734 (run 48499267942) — со слов оркестратора, сам не смотрел.
- done по 187 не запускал, выбор носителя — [INFERENCE] выше.
- Живая запись Complior-back/106 не проверялась, она вне предмета.
- pre_critic с L3 отдельной клеткой не прогонялся, клетки нет и обязательства нет.

## Модельный след
`bash scripts/models_actual.sh --tsv --bind --session Rev187a` → rc 0:
```
reviewer	anthropic/claude-opus-5-5	allowed	Rev187a	e08dec490bff4a4340fc841cfdeb9251bf0b8ffa
reviewer	anthropic/claude-opus-5-5	allowed	Rev187a	e08dec490bff4a4340fc841cfdeb9251bf0b8ffa
```

## Чего недостаёт до done
- Слияние int-ветки (PR #1734) в main маршрутом станции.
- Носитель review для done: оркестратор решает, как done по 187 выберет этот вердикт (см. «ИМЯ НОСИТЕЛЯ»).
- ПРЕДПОСЫЛКА консультанта (вне зоны implementer 187, не блок): записи реестра L3 Complior-back 106 (`config/arch_l3_owner.tsv` из хотфикса stable/17–18) нужно перевести в опубликованную строку `РАЗРЕШИЛ-ВЛАДЕЛЕЦ: АРХИТЕКТУРА-L3 …` на first-parent origin/main продукта, с точным contractSha256, modelCommit, snapshotDigest и components. Пока этого нет, L3 106 в продукте получает ARCH_OWNER.
- Блокирующих находок нет, файл `.review/` не заводился.
