accept
OBJECT=1b8b32d1d8776021f0965420aba305a803f33832
СУД: репо=dev-harness; предмет=218; фаза=v4; роль=adversary; вызов=по SANKCIJA 18:37:06Z, узкий; модель-план=openai-codex/gpt-6.1-terra (config/agent_models.json: adversary → advisor → @gpt-terra); сессия=Adv218d; предыдущий=FAIL Adv218c 4504994a7.

## Область и результат

Б-1 закрыт на предъявленных парных мирах и соседних мутациях: настоящий lib_owner.sh доставляется в World; по обоим CLI event/explicit × empty/valid/invalid проверены, а grandfather/permit × match/neighbor различаются. Предыдущие блоки чтения и приоритета не пересуждались: их клетки и адресные production-мутанты не потеряны. Нового доказанного нарушения в пределах санкции нет. SourceCanon не объявлен; продуктовая архитектура 188 не применима. Это не суд всей реализации за пределами санкции.

Рабочая копия: `/home/harness/.local/state/dev-harness-sessions/32bcfd57/zones/dev/.omp/profiles/dev/wt/te0eb7e279/m`; ветка `wip/218/adversary`; перед судом HEAD=OBJECT, author=committer architect; родитель e60a0bf35753399fee6b21b2e21ca5ea6709f4de implementer. Предыдущий отчёт `/tmp/dev-harness-verify/s2-adv218c-v3-fail.md` прочитан полностью. Frozen-теги 218/228/200/065/083/210/217/992/207 fetched. Scratch и TMPDIR внутри своей копии; двери и долгие прогоны — последовательно. Каждый запуск батареи с удалёнными GIT_AUTHOR_NAME, GIT_AUTHOR_EMAIL, GIT_COMMITTER_NAME, GIT_COMMITTER_EMAIL. Продакшн и фикстуры не менялись как исправление.

## Контроль и регресс

Пусть `W=bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh`, `P=python3 fixtures/workshop_project/okno_frozen_v_pr_218/production_mutants.py`. Все строки W/P ниже запущены с `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL TMPDIR="$PWD/tmp/adv218d"`; синтаксис дополнительно с `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck`.

```text
W --repo .       rc=0 CELLS=180 MUTATIONS=39 BINDINGS=74; KLETKI=180 ZELENYE=180 KRASNYE=0
W --model        rc=0 KLETKI=180 ZELENYE=180 KRASNYE=0
W --stabs        rc=0 STABY=39 SVJAZI=74 POIMANY=74 ZHIVYH=0
W --catalog      rc=0 CELLS=180 MUTATIONS=39 BINDINGS=74
W --sintaksis    rc=0 SYNTAX rc=0
P --candidate e60a0bf35753399fee6b21b2e21ca5ea6709f4de
                 rc=0 PRODUCTION_MUTANTS=3
P --candidate e60a0bf35753399fee6b21b2e21ca5ea6709f4de --adv218b-priority --only anchor-over-head
                 rc=0 PRODUCTION_MUTANTS=1
P --candidate e60a0bf35753399fee6b21b2e21ca5ea6709f4de --adv218c-owner
                 rc=0 PRODUCTION_MUTANTS=4
bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --repo .
                 rc=0 KLETKI=153 ZELENYE=153 KRASNYE=0
```

Production-мутанты предыдущих блоков: verdict-v1-only 172/180, hide-roadmap 178/180, delta-errors-clean 176/180; anchor-over-head 164/180; у каждого полный --repo rc=1 и адресный честный контроль GREEN / мутант RED. Приоритет: `frozen-evidence-contracts-v2-head-fail GREEN rc=1`, мутант `RED rc=0 DIAGNOSIS,RC`. В --stabs отказы Git с rc 127 дают соответствующие RED, не ложный успех, а поимка — rc 0 двери. Честный --repo — позитивный контроль, включая пустой реестр и пустое PR-окно.

Адресные production-мутанты 228: frozen validate-off 178/180, charter validate-off 178/180, grandfather-off 179/180, permit-off 179/180; все `repo_rc=1`, `honest_green=true`, `mutant_red=true`. Для invalid честный CLI rc=1 с `OWNER_OVERRIDES_INVALID: registry/owner-overrides.tsv:1: нужно ровно шесть TAB-полей`, мутант rc=0 и печатает чистое PR-окно; отдельные match — честный rc=0, mutant rc=1. Neighbor для обоих честно rc=1.

## Независимая атака

В одноразовом `git clone --no-hardlinks` внутри `tmp/adv218d` по отдельности заменена ровно одна операция, перед следующей атакой исходник восстановлен. В каждом клоне запускалась та же дверь `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL TMPDIR=<своя-копия>/tmp/adv218d bash fixtures/workshop_project/okno_frozen_v_pr_218/red_okno_frozen_v_pr_218.sh --repo .` из корня клона. Никакой мутант не закоммичен.

```text
ATTACK charter-pr rc=1      KLETKI=180 ZELENYE=178 KRASNYE=2
ATTACK frozen-pr rc=1       KLETKI=180 ZELENYE=178 KRASNYE=2
ATTACK charter-event rc=1   KLETKI=180 ZELENYE=179 KRASNYE=1
ATTACK frozen-explicit rc=1  KLETKI=180 ZELENYE=179 KRASNYE=1
ATTACK grandfather rc=1     KLETKI=180 ZELENYE=179 KRASNYE=1
ATTACK permit rc=1          KLETKI=180 ZELENYE=179 KRASNYE=1
```

Воспроизводимые замены: у первых четырёх исходное `owner_override_validate || exit 1`; charter-pr и frozen-pr → `if [ "$PR_ACTIVE" = 1 ]; then :; else owner_override_validate || exit 1; fi` в соответствующем CLI; charter-event → `if [ "${GITHUB_EVENT_NAME:-}" = pull_request ]; then :; else owner_override_validate || exit 1; fi`; frozen-explicit → `if [ "$PR_ACTIVE" = 1 ] && [ "${GITHUB_EVENT_NAME:-}" != pull_request ]; then :; else owner_override_validate || exit 1; fi`. Grandfather: `owner_override_has check_charter/grandfather "$1" "$2"` → `[ "${PR_ACTIVE:-0}" != 1 ] && owner_override_has check_charter/grandfather "$1" "$2"`; permit: `owner_override_has check_charter/permit` → `[ "${PR_ACTIVE:-0}" != 1 ] && owner_override_has check_charter/permit`. Event/explicit — собственные соседние мутации, не только готовые JSON. При каждой мутации валидные клетки остались зелёными; у двух последних краснел именно соответствующий match, neighbor остался зелёной отказной клеткой.

Отдельный самостоятельный парный World-драйвер с настоящим lib_owner.sh, основанный на драйвере Adv218c, `env -u GIT_AUTHOR_NAME -u GIT_AUTHOR_EMAIL -u GIT_COMMITTER_NAME -u GIT_COMMITTER_EMAIL TMPDIR="$PWD/tmp/adv218d" python3 tmp/adv218d/paired.py` rc=0: `b'' honest rc=0`, `b'' mutant rc=0`, `b'invalid\n' honest rc=1`, `b'invalid\n' mutant rc=0`; stdout везде пуст, честный invalid stderr начинается OWNER_OVERRIDES_INVALID, мутант выдаёт `pr: check_charter` и чистое окно. Мутация меняла bytes словаря sources лишь для вызова субъекта; мир и реестр одинаковы. Это воспроизведение исходного ошибочного механизма, не утверждение о дефекте честного OBJECT.

## Остатки

ОСТАТОК: К-16 — укусил границу доверенной среды: `env CHARTER_LIB=1 GITHUB_EVENT_NAME=pull_request bash scripts/check_charter.sh --pr .` rc=0, stdout/stderr пусты. Подмена среды исключена 218, не блок.

ОСТАТОК: К-08 — не укусил в назначенной дельте: адресные проверки `W --stabs` rc=0 `STABY=39 SVJAZI=74 POIMANY=74 ZHIVYH=0`, включая Git-fault rc 127. Это не доказательство универсальной асимптотики или отсутствия ручного чтения objects: Trace2 ограничен доверенными Git-процессами.

ОСТАТОК: К-03 — не укусил проверяемую интеграцию 228: команда полной батареи 228 выше rc=0, 153/153. Независимые публикация, предполёт и Д4 этой командой не доказываются; они остались вне защиты 218 и вне узкой санкции.
