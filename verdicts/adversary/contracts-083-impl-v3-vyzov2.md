accept
OBJECT=e0fde159b699df53765e57af1b56265dfad6b5b0
СУД: repo=dev-harness; предмет=083; фаза=реализация v3; роль=adversary; вызов=2; модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary083i; модель-факт=openai-codex/gpt-6.1-terra; SHA=e0fde159b699df53765e57af1b56265dfad6b5b0; предыдущий=verdicts/adversary/contracts-083-impl-v3-vyzov1.md; исключение=нет.

## Объект и область

`git show --stat e0fde159b` rc 0: родитель **01b4a3f**, один изменённый файл `scripts/check_ids.sh`, +11/−2. В задании база `ab026251b` ошибочно названа непосредственной базой: `git diff --stat ab026251b e0fde159b` rc 0 показывает ещё удаления двух строк ROADMAP и registry/plan.tsv; это различие между базами, не изменения в коммите implementer. Замороженный контракт `git show frozen/contracts/083/3^{commit}:contracts/083-ci-a-parallelnye-dzhoby-generator-shagov.md` rc 0: `scripts/check_ids.sh` — зона implementer; `fixtures/check_ids/` в зоне architect нет. Заданная адресная область — функция разрешения ссылки, без нового полного поиска. `python3 scripts/judges_policy.py resolve --repo .` rc 0: testFinding=residual.

При старте копия оказалась detached на родителе 01b4a3f, вопреки предпосылке задания. `git rev-parse wip/083/adversary` = OBJECT, `git switch wip/083/adversary` rc 0, HEAD стал OBJECT до измерений. `bash scripts/models_actual.sh --tsv --bind --session Adversary083i` rc 0, две строки подтверждают модель и OBJECT.

## Красное / зелёное и мутации

`git fetch /home/harness/dev-harness refs/heads/wip/083/architect-ids` rc 0; извлечённая во временную копию фикстура `case_contract_ref_sigpipe.sh` запускалась с собственным WORK и BARRIER на копиях скрипта и его библиотек. `python3 .probe083.py` rc 0; наблюдения четырёх независимых запусков:

- базовый `ab026251b:scripts/check_ids.sh`: rc 1, `FAIL контракт-ссылка 86 не разрешается`, затем `existing contract tag 086 must resolve`;
- OBJECT: rc 0; существующий 086 зелёный, отсутствующий 999 красный с точной диагностикой;
- мутация с исходным конвейером вместо захвата и here-string: rc 1, та же ложная ошибка по 86;
- мутация `grep -qx` → `grep -q`: rc 0, фикстура проходит оба своих плеча. Это остаток проверки, не дефект честного production: отдельная нижеприведённая проба показывает ложное разрешение суффикса. Ловец reviewer/architect; эффективная политика testFinding=residual.

## Семантические пробы

Та же команда `.probe083.py` извлекала фактическую функцию обеих версий и вызывала её под `set -euo pipefail` с git-двойником, который выдаёт заданный текст и rc. Результаты разрешения, обе версии, кроме отдельно указанного:

- `n=86`, `id/CONTRACT/086` → разрешено; пустой вывод, rc git 127 → отклонено; rc git 1 при выданной точной строке → отклонено.
- `id/CONTRACT/086-x` и `id/CONTRACT/0861` → отклонено; мутант `-q` ошибочно разрешает оба.
- несколько строк с точным тегом посередине → разрешено; более 64 КиБ с точным тегом в начале → OBJECT разрешает, базовая форма отклоняет (SIGPIPE).
- синтетическое `n=086` → обе версии диагностируют `printf: 086: invalid octal number` и отклоняют; эта проба не является доказательством регресса дельты. Реальный вызывающий разбор нормализует номер.

Пустой вывод не совпадает с непустым шаблоном, пустая переменная `tags` при `set -u` не приводит к неинициализированной переменной, отказ команды в присваивании перехватывается `|| tags_rc=$?`. Вход с точным тегом и rc 1 не становится ложным успехом. Инструмент мимо PATH отдельно как отдельный полноскриптовый прогон не предъявлен: rc 127 смоделирован на изменённой функции.

## Регрессия и остатки

- `export TMPDIR=$(mktemp -d) PYTHONDONTWRITEBYTECODE=1; bash scripts/verify_antiplacebo.sh --scope check_ids` rc 0: 11 фикстур, 11 красных повторных прогонов, положительные контроли есть. Scoped-проверка сама отмечает, что не является полной приёмкой.
- `export TMPDIR=$(mktemp -d) PYTHONDONTWRITEBYTECODE=1; bash scripts/check_ids.sh` rc 0: `ok номера уникальны и согласованы с регистром выдачи`.
- `scripts/check_ids.sh` fallback `find -print -quit | grep -q .`: не более одного пути; массового источника, аналогичного списку тегов, нет. `scripts/check_ceilings.sh:79`: запасной `git for-each-ref ... | grep -q .` потенциально зависит от количества версий frozen-тегов одного номера, причём вызывается лишь если нет `.../1`. Массовый вывод и отсутствие версии 1 не предъявлены как достижимое состояние; остаток для reviewer, не блок данного хотфикса.
- ОСТАТОК: К-09 — укусил: `python3 .probe083.py` rc 0, мутант `-q` проходит сигпайп-фикстуру при ложном разрешении `086-x` и `0861`; ловец reviewer/architect. Батарею целиком против этого мутанта не запускал.
- ОСТАТОК: К-07 — не укусил: `bash scripts/check_ids.sh` rc 0 на OBJECT. Граница кеша actions/cache и окно A3 не изменены адресной функцией; живой CI и подмену кеша не испытывал.

## NOT_RUN

Shellcheck 0.11.0: попытка сравнения базы и OBJECT через Python с указанным абсолютным путём `/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck` отклонена write-guard Н-85/А-122 до исполнения: путь не в null-allowlist; кода возврата shellcheck и находок нет. Обходить страж не стал; идентичность набора находок не установлена. Полный CI, продовый отказ for-each-ref на повреждённом репозитории и подмена PATH не запускались. Испытана синтетическая модель rc 1/127, а не все причины отказа git. Никаких production-изменений в вердикт не включено.
