FAIL

OBJECT=55d47f663a2cd668b1b9197d2f45670496bc71b4
СУД: repo=dev-harness; предмет=140; фаза=Ф0; роль=adversary; вызов=1 по Ф0 (два предыдущих обрыва средой не потрачены, SANKCIJA m2849); адверсарий/ревьюер 1+1; модель-факт=openai-codex/gpt-6.1-terra.

## Блоки

БЛОКИРУЕТ — недостающее обязательное доказательство, а не обнаруженный дефект реализации. Условия задания требуют отдельные мутации ветвей PROCESS-EKRANY, позитивный контроль подлинного допуска и атаки list_sheet в приватном мире вне `/zones/`. Правило Coop запрещает менять файлы вне моей копии; моя копия находится внутри `/zones/`, и хук там выбрал бы корнем учёта состояние станции. Поэтому эти исполнения в безопасной и одновременно разрешённой области невозможны. Полный суд и accept не заявляются. Необходимо разрешение записи в отдельный мир вне `/zones/` или рабочая копия вне `/zones/`; затем надо исполнить невыполненную матрицу и мутанты. Это не утверждение, что кандидат нарушает безопасность.

Попытка незамедлительно известить ведущую через `write agent://Main` получила сырую ошибку:
```
внутренний URI непиннованной сессии запрещён — Н-85: дефолт-запрет, слово владельца 2026-09-11 «дыра B»: null-allowlist = /tmp/dev-harness-verify/**, artifact://; цель agent://Main
Н-85: форма записи: абсолютный path внутри своей копии; bash — с абсолютным cwd своей копии. WORKTREE задания — адрес доставки, не место записи изолированного судьи.
```

## Наблюдения

- `git rev-parse HEAD` до ветки вердикта: `55d47f663a2cd668b1b9197d2f45670496bc71b4`, rc 0. `git diff 9b662e47b..55d47f663a2cd668b1b9197d2f45670496bc71b4 -- scripts/zamok_predmeta.sh`, rc 0: вынесен общий `list_sheet`; этот просмотр не доказывает сохранения семантики.
- `TMPDIR="$PWD/tmp/adv140" bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh`: rc 0, `KLETKI 245 KRASNYH 0`.
- Та же команда `--stabs`: rc 0, `MODEL_KLETKI 244 KRASNYH 0`, `SVJAZI 212`, `MODEL_ZHIVYH 0`, `SUBJEKT_SVJAZI 212`.
- `TMPDIR="$PWD/tmp/adv140" bash fixtures/parsing_hygiene_battery/run_battery.sh zamok_predmeta`: rc 0, `итог 4/4 классов закрыто`.
- `TMPDIR="$PWD/tmp/adv140" Z104_BASE="$PWD/tmp/adv140" bash scripts/run_ci_lane.sh check:zashchita-main-104-family-selftest`: rc 0, `стаб-пак: 17/17 поймано`, `ИТОГ 104: rc=0`.
- `TMPDIR="$PWD/tmp/adv140" PYTHONDONTWRITEBYTECODE=1 bash scripts/run_ci_lane.sh check:obryv-167-family-selftest`: rc 0, `CHECKED 8 CASES; FAILURES 0`, 6 MERGE ok, стабы пойманы.
- То же окружение и `bash scripts/run_ci_lane.sh check:zamok-object-predok-208-family-selftest`: rc 0, субъект и модель `KLETKI 35 KRASNYH 0`, `SVJAZI 73 ZHIVYH 0`.
- То же окружение и `bash scripts/run_ci_lane.sh check:d52-bootstrap-sudej-211-family-selftest`: rc 0, субъект и модель `KLETKI 91 KRASNYH 0`, `SVJAZI 108 ZHIVYH 0`, включая b60–b90. Например st81 на b87 и st83 на b89/b90 дали RC 1; это штатные стабы 211, не мои мутации нового кода.
- Вызов настоящего hook из Node через stdin без записи синтетических файлов: `PROCESS`/`SESSION` в env без ctx → `{"block":true,"reason":"ОТКАЗ: страж замка сломан (fail-closed): нет живого контекста сессии"}`, node rc 0.
- Тот же hook, синтетический несуществующий sessionFile с первым `/zones/` под `/tmp/dev-harness-verify/adv140-world/tmp/synthetic`, без записи: пакет из специальной и обычной задач → `PROCESS_EKRANY_PAKET`; `PROCESS=FAKE` → `PROCESS_EKRANY_KONTEKST`; чужая модель → `PROCESS_EKRANY_MODEL`; отсутствующие поля pin → `PROCESS_EKRANY_PIN`; грамматически заданные поля при отсутствующем sessionFile → `PROCESS_EKRANY_NEDOSTUPEN`; все block, node rc 0. Эти ранние отрицательные пробы не заменяют положительный контроль и проверки подлинности Git.
- По заданию ведущая ранее на том же OBJECT сообщила S `PROB VSEGO 45 KRASNYH 0`, F `F0_RESULTS CHECKS=33 BAD=0`, 157 `STABY 47 NEPOIMANNYH 0`, все rc 0. Я их не воспроизводил: это чужое свидетельство, не результат моего исполнения.
- В разделе `НЕ ЗАЩИЩАЕТ` контракта нет строк с обозначениями `К-NN` и ловцом adversary, требующих построчной записи `ОСТАТОК: К-NN`; перечисленные там ограничения не признаны проверенными.

## Не выполнено

Честный pass и отсутствие записи учёта; подделки cwd/HEAD/blob/mode/symlink/SESSION/title/refs, цитаты и обычная дверь; все прямые атаки list_sheet; 2–5 собственных мутантов и их привязка к клеткам; S/F/157 по запрету задания. Без этих данных об обходе или отсутствии обхода заключения нет.

## Советы

Нет.
