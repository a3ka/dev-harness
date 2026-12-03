accept
OBJECT=77f2266a9430956a9b9311097a38d83352b2357f
СУД: repo=dev-harness; предмет=238; фаза=реализация (ремонт двух блоков К-10 вердикта Adv238a: клетки Architect238d 6e2f80b4a, production Implementer238e 0cf4e4592, лист «после» Architect238e 77f2266a9); роль=adversary; вызов=2 (узкий исправительный по дельте ремонта; вызов 1 — Adv238a FAIL 22f846b81 на OBJECT 463d10146); модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv238b; SHA=77f2266a9430956a9b9311097a38d83352b2357f; предыдущий=verdicts/adversary/contracts-238-impl-v1.md (FAIL, Adv238a); исключение=нет

## Область и среда

Узкий повтор двух К-10 и последствий ремонта, не полный повтор вызова 1. Исходный HEAD сверян; `pre_judge.sh setup --repo <своя копия> --object 77f2266a9430956a9b9311097a38d83352b2357f --subject 238 --role adversary` rc 0. Воспроизведения — отдельный SSH-клон внутри копии, detached OBJECT; временные миры и TMPDIR внутри scratch. До корректного setup ошибочная команда без `--role` вернула rc 1 «роль вне алфавита»; корректная команда выше успешна. `gh pr checks 1614 --repo a3ka/dev-harness` rc 0: обязательные показанные проверки pass, vorota skipping; CI-носитель отдельно от OBJECT. `policy(Path.cwd())` rc 0: testFinding=residual. sourceCanon и архитектура 188 не объявлены.

`git diff --stat` и `--name-only 463d10146..77f2266a9` rc 0: три файла fixtures/workshop_project/land_generated_238 и scripts/land_agent.sh. `git show --stat 6e2f80b4a`, `0cf4e4592`, `77f2266a9` rc 0: ожидания и клетки раньше production; production-коммит только scripts/land_agent.sh; после него только лист. Frozen 238/1: implementer — scripts/land_agent.sh; architect — fixtures. Привязки LINKS/NEIGHBORS находятся в probe.py, не в прозе контракта (Н-39). `git diff 9189f2a0d 77f2266a9 -- scripts/land_agent.sh` rc 0: ordinary merge оставлен прежним путём; добавлены identity и конфликтная резолюция. Наличие кода само по себе не доказательство корректности: результаты ниже.

## Воспроизведение двух блоков и окружения

`python3 -B ctr-env.py` rc 0. Драйвер повторяет World/probe из Adv238a: `World(Path(tmp)/name, sources(repo), case, env)`, изменения только в `w.call_env` после подготовки мира, затем `w.execute()`, `git show --format=%an|%ae|%cn|%ce HEAD`, `w.judge(case,p)`. Контрольные значения — other / other@example.invalid. Для каждой строки ниже сырой итог в сокращённой форме; I = `orchestrator|orchestrator@dev-harness.local|orchestrator|orchestrator@dev-harness.local`, J = `[]`, L = `LANDED`.

| Вход | rc | identity | judge | вывод |
| --- | --- | --- | --- | --- |
| GIT_AUTHOR_NAME | 0 | I | J | L |
| GIT_AUTHOR_EMAIL | 0 | I | J | L |
| GIT_COMMITTER_NAME | 0 | I | J | L |
| GIT_COMMITTER_EMAIL | 0 | I | J | L |
| все четыре одновременно | 0 | I | J | L |
| GIT_CONFIG_COUNT=2, KEY/VALUE user.name и user.email | 0 | I | J | L |
| GIT_CONFIG_GLOBAL и GIT_CONFIG_SYSTEM с user.* | 0 | I | J | L |
| GIT_CONFIG_NOSYSTEM=1 | 0 | I | J | L |
| EMAIL | 0 | I | J | L |
| GIT_AUTHOR_DATE=2001-02-03T04:05:06+00:00 и GIT_COMMITTER_DATE=2002-03-04T05:06:07+00:00 | 0 | I | J | L |
| GIT_EDITOR=false, GIT_MERGE_AUTOEDIT=yes | 0 | I | J | L |
| пустой GIT_AUTHOR_NAME | 0 | I | J | L |
| generated-sanctions | 0 | I | J | L |

Точная проверка judge включает байты тела cat-file и завершающий LF, не только первые строки. Вывод message generated-sanctions: `land: wip/238/implementer\n\nLAND-GENERATED: .github/workflows/ci.yml; gen_ci_steps.sh --write; gen_ci_steps.sh --check rc=0\n\nРАЗРЕШИЛ-ВЛАДЕЛЕЦ: fixture-only exact bytes\nALLOW-ARTIFACT-DELETE: fixture-only exact bytes`. Оба прежних К-10 на этих достижимых входах закрыты. Даты здесь не ограничиваются контрактом; их пример проверяет неизменность следа.

`python3 -B ctr-refusal.py` rc 0: недопустимая дата author: subject rc 1, «identity оркестратора не применилась … merge не начат», HEAD прежний True, status `''`, MERGE_HEAD False, index.lock False, judge []; отказ check-fails: subject rc 1, `LAND_GENERATED: GENERATOR_CHECK_FAILED`, те же состояние и judge []. После merge код сверяет author name/email и committer name/email; для проверки post-check отдельно применён контрольный дефект ниже. Ordinary clean-merge и generated-only: полный --repo ниже rc 0, обе клетки subject rc 0; sanctions rc 0, frozen ожидаемый отказ rc 1.

## Контрольные дефекты

`python3 -B mut-controls.py` rc 0; каждый раз независимая копия production, затем полный `bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh --repo <копия>`:

| Изменение | rc двери | хвост |
| --- | --- | --- |
| удалить exports author name/email | 1 | КЛЕТКИ 20 КРАСНЫХ 18; author-env и committer-env зелёные через атомарный отказ, прочие часто красные раньше своей ветви |
| удалить exports committer name/email | 1 | КЛЕТКИ 20 КРАСНЫХ 18, те же ограничения различимости |
| оставить post-check только committer | 0 | КЛЕТКИ 20 КРАСНЫХ 0 |
| убрать пустую строку перед санкциями | 1 | generated-sanctions KRASNO subject_rc=0 resolution-paragraph; КРАСНЫХ 1 |
| переставить санкции перед следом | 1 | generated-sanctions KRASNO subject_rc=0 resolution-paragraph; КРАСНЫХ 1 |
| убрать вызов проверки identity до merge | 0 | КЛЕТКИ 20 КРАСНЫХ 0 |

Две зелёные мутации — остаток проверки, не доказанный дефект честного production: post-check и pre-check в OBJECT присутствуют, а четыре поля принудительно заданы. Различение только post-check требует достижимого расхождения после успешного pre-check при сохранённых остальных операциях; такой вход здесь не предъявлен. Для pre-check существующий invalid-date вход выше отличает место отказа, но этот вход не включён в батарею. Класс К-08, ловец architect; оценка честности reviewer. На --stabs модельные committer-only и glued-sanctions дают `WEAK_ORACLE ... accepted; exact judge rejected`, и адресные клетки красные; 12/0 не доказывают отдельных двух зелёных production-мутаций.

## Двери

Команды последовательно с настоящим shellcheck v0.11.0, VALIDATE_STD_PYTHON=/usr/bin/python3 и TMPDIR внутри scratch. Для двух соседних дверей узкая обёртка mktemp переносила только их жёсткие /tmp-шаблоны в TMPDIR; Git и предмет настоящие. B = bash fixtures/workshop_project/land_generated_238/red_land_generated_238.sh.

- `B --repo .` → rc 0 → КЛЕТКИ 20 КРАСНЫХ 0.
- `B --model` → rc 0 → КЛЕТКИ 20 КРАСНЫХ 0, положительный контроль.
- `B --stabs` → rc 0 → МУТАЦИИ 12 ЖИВЫХ 0.
- `B --catalog` → rc 0 → КЛЕТКИ 20 МУТАЦИИ 12 СВЯЗИ 16.
- `B --sintaksis` → rc 0, без вывода.
- `python3 -B fixtures/workshop_project/land_generated_238/context.py` → rc 0 → ИСТОЧНИКИ 128 ДЕКЛАРАЦИИ 73.
- `bash fixtures/land_agent/red_knopka_github_069.sh` → rc 0 → красных предъявлено 2 из 2, зелёных контролей 1 из 1.
- `bash fixtures/land_agent/red_push_net_avtopusha.sh` → rc 0, без вывода.
- `bash scripts/verify_antiplacebo.sh . --scope land_agent` → rc 0 → барьеров 1, фикстур 9, предъявлено красным 9.
- `bash scripts/check_sdacha.sh . contracts/238-land-generated.md --run` при SDACHA_TIMEOUT_SEK=1200 и SDACHA_BUDZHET_SEK=2400 → rc 0 → `СДАЧА: лист зелёный (двери=11 карта=17/17 дельта=0)`.

## Блоки, советы и остатки

Блоков нет. Доказанного нового нарушения production на исследованных входах нет. Контрактные НЕ ЗАЩИЩАЕТ с ловцом adversary не найдены: генератор/хук и полномочная правка main — PR-CI и роли; остальные строки — code-review/CI, оркестратор или reviewer. Произвольные ENV и все эквивалентные представления не исчерпаны: остаток К-08/К-10, ловец architect и reviewer; конкретного поля не-оркестратора при LANDED не получено. Остатки границ frozen, недоступности origin, конкуренции и иных файлов остаются за указанными контрактом ловцами. Совет architect: адресно измерять pre-check и post-check независимо, не считать зелёность модельных стабов доказательством различимости конкретных production-операций.

## Карта классов

К-01: чисто — check_sdacha --run rc 0, 11 дверей 17/17.
К-02: без изменений с вызова 1
К-03: чисто — --repo rc 0, clean-merge, sanctions и frozen.
К-04: чисто — git show --stat 0cf4e4592 rc 0, production только scripts/land_agent.sh.
К-05: чисто — --repo, --model, --stabs и прочие двери rc 0.
К-06: без изменений с вызова 1
К-07: чисто — --model 20/0 и --repo 20/0, rc 0.
К-08: чисто — мутации измерены; две зелёные оставлены в очереди architect согласно testFinding=residual.
К-09: без изменений с вызова 1
К-10: чисто — ctr-env.py rc 0; автор и тело санкций проверены отдельно, judge [].
К-11: чисто — World фиксирует ожидания до execute; --repo rc 0.
К-12: чисто — настоящий Git, generator и cat-file; --repo rc 0.
К-13: без изменений с вызова 1
К-14: чисто — --stabs rc 0, контрольные дефекты и честный сосед.
К-15: чисто — --catalog 20/12/16 и context 128/73, rc 0.
К-16: без изменений с вызова 1
К-17: без изменений с вызова 1
