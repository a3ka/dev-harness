accept
OBJECT=cd386e37743adb46ecfa1da5e747bf6facfd5baf
СУД: repo=dev-harness; предмет=256; фаза=реализация v1; роль=adversary; вызов=1; сессия=Adversary256a; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=cd386e37743adb46ecfa1da5e747bf6facfd5baf; предыдущий=нет.

## Обязательства

| Пункт | Проверка | Результат и граница |
|---|---|---|
| И1 | B --repo .: pinned, renamed-values, candidate-channel, head-differs, future-refs, clone-lock | Все GREEN; кандидат/HEAD отдельно мутированы ниже, legacy — зелёный сосед. |
| И2 | source-hash, source-unmerged, source-malformed, empty-channel | GREEN, первые три rc2 и без check; пустой штатный канал далее check rc1. Нечестный повреждённый код pin — за моделью угроз. |
| И3 | digest-mismatch, check-fail, check-unavailable, gate-not-pass, tool-input | GREEN с ожидаемыми rc 1, 1, 2, 2, 2; точный argv наблюдается fixture CLI. |
| И4 | fingerprint донора/продукта; наблюдение временного пути на вызове check; мутации cleanup и donor refs ниже | Измеренный успешный путь чист; обнаружена слепота теста к cleanup до check на отказе, а не дефект чистого OBJECT. Сигнал отдельно не испытывался. |
| И5 | legacy, renamed-values, --model/--stabs и совпадение контекста | Старый вызов без опции; граница синтетики — fixture CLI. sourceCanon не объявлен. |

## Контроль и мутации

B = `bash fixtures/workshop_project/approval_trust_256/red_approval_trust_256.sh`. Каждый тяжёлый прогон выполнялся отдельно с TMPDIR от `mktemp -d` вне /home/harness и `PYTHONDONTWRITEBYTECODE=1`. На OBJECT `B --repo .` rc0: CELLS 16 FAILURES 0. `B --model` rc0: CELLS 16 FAILURES 0. `B --stabs` rc0: STABS 10 ZHIVYH 0, все NAMED_RED True и HONEST_NEIGHBOR True. В том числе отказ, выглядящий успехом, кандидатный файл, donor HEAD, константный пустой trust, другой digest, игнор rc и отключение check обнаружены существующими стабами.

Собственные мутации одного production-файла по одной, затем восстановление оригинала; после каждой отдельно `B --repo . --case CASE` и зелёный сосед:

| Мутация | CASE: ошибки оракула, rc двери | Сосед |
|---|---|---|
| `trust_args` указывает `$repo/approval-trust.json` | candidate-channel: CANDIDATE_OR_DONOR_TRUST,TEMP_NOT_CLEANED, rc0 | legacy зелёный rc0 |
| pin для channel = `git -C "$root" rev-parse HEAD` | head-differs: RC,RESULT,PINNED_TRUST_BYTES, rc1 | legacy зелёный rc0 |
| return 0 вместо return 2 при ошибке channel | source-hash: RC,REASON,FALSE_GREEN, rc0 | pinned зелёный rc0 |
| digest из `$ARCH187_MODEL_DIR/expected-digest` вместо lock | digest-mismatch: RC,REASON,FALSE_GREEN,BASE_ARGV, rc0 | pinned зелёный rc0 |
| перед return 2 при ошибке channel очистить `ARCH187_MODEL_TMP` | source-hash: ошибок нет, rc2 | pinned зелёный rc0 |
| перед fetch передвинуть donor `refs/remotes/origin/main` на pin | future-refs: SOURCE_CHANGED, rc0 | pinned зелёный rc0 |
| после подготовки заменить JSON на пустые journal/releases | pinned: RC,RESULT,PINNED_TRUST_BYTES, rc1 | legacy зелёный rc0 |

**ОСТАТОК К-10, ловец architect**: отказ source-hash не создаёт trace check, а оракул проверяет исчезновение временных путей только в ветке с event. Поэтому мутант с потерей cleanup на отказе проходит свою клетку и честного соседа. Это измеренная слабость теста при честном production, не доказательство утечки честного OBJECT (judges.policy.testFinding=residual). Воспроизведение: в `arch187_model_check` перед `return 2` внутри `if [ "$trust_rc" -eq 2 ]` вставить `ARCH187_MODEL_TMP=""`; запустить `B --repo . --case source-hash` и `B --repo . --case pinned`. Вернуть файл после испытания.

Отдельно синтетический pin с модулем `exports.prepareApprovalTrust = () => {};` возвращает rc0, не записав файл. Настоящая дверь всё же вызывает fixture check, итог rc2 `ARCH_NOT_EVALUATED: check --base отверг вход инструмента`; trace подтверждает вызов. Это не предъявляется блоком: намеренно изменённый код доверенной модели исключён моделью угроз, а не наблюдение штатного channel. Тем не менее архитекту полезно различать отсутствие результата подготовки и штатный пустой JSON.

## Дополнительные ограничения

Сравнение с e3dcd163d: production-дельта только `scripts/check_architecture_contract.sh`; остальные пути — CI/реестр и fixture 256. Собственный commit implementer 5f5e37af1 меняет только этот файл. В контракте 256 нет требования добавлять `--report`; измеряемый fixture CLI принимает семь аргументов с trust. Замечания shellcheck автора относятся к старым строкам, не заявляю их новыми из этой дельты. Компрометация Git/Node/PATH и закреплённого кода, ложь издателя и TOCTOU явно за моделью угроз; в том числе тест с намеренно отсутствующим инструментом 127 вне заявленной границы не проводился. Нет объявленной строки НЕ ЗАЩИЩАЕТ с именованным К-NN и ловцом только adversary; третья строка называет adversary/reviewer и не является проверяемым обещанием устойчивости к злонамеренному знанию fixture.

NOT_RUN: сеть, продуктовые репозитории и живой `merge_architecture_pr.sh`; отдельный сигнал на полпути; отрицательная команда PATH=127 и ложный соседний файл как отдельные пробы. `--pinned` использует синтетический продукт и установленную модель, не живой продукт.

## Остальные измеренные команды

- `B --catalog` rc0: `CELLS 16 STABS 10`; `B --sintaksis` rc0; `B --repo . --case pinned` rc0: `CELL pinned GREEN SUBJECT_RC 0`, `CELLS 1 FAILURES 0`.
- `python3 -B fixtures/workshop_project/approval_trust_256/context.py` rc0: `FROZEN 231 SOURCES 142 INTERSECTIONS 338 MISSING 0 EXTRA 0`.
- `B --pinned /tmp/dev-harness-verify/kit24` rc0: `ARCH_187A_OK`, `REAL_PIN 0609cecf3417a7b66cdc3d4597e5ab56271a40ca RC 0`.
- `bash fixtures/workshop_project/architecture_process_187/red_architecture_process_187.sh --repo .` rc0: `CELLS=161 STABS=0 FAILURES=0`; `bash fixtures/workshop_project/arch_door_profile_key_226/red_arch_door_profile_key_226.sh --repo .` rc0: `KLETKI 954 KRASNYH 0 SVJAZI 0 ZHIVYH 0`.
- `bash scripts/check_spec_ready.sh . contracts/256-door-187a-approval-trust.md` rc0 `OK`; `bash scripts/check_provodka.sh --grammar . contracts/256-door-187a-approval-trust.md` rc0; `bash scripts/check_threat_model.sh . contracts/256-door-187a-approval-trust.md` rc0: секция валидна, 3/3; `bash scripts/check_precision_gate.sh . contracts/256-door-187a-approval-trust.md` rc0 `OK`.
- `bash scripts/check_sdacha.sh . contracts/256-door-187a-approval-trust.md --run` при VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck, SDACHA_TIMEOUT_SEK=1800, SDACHA_BUDZHET_SEK=2700: rc0 `СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=0)`. После него `rmdir` временного TMPDIR отказал: каталог не пуст; две попытки удалить его были запрещены стражем Н-85, включая повтор с абсолютным cwd своей копии. Страж не обходился; этот временный каталог остался вне копии.
- `bash scripts/pre_judge.sh verdict --repo <своя-копия> --file <абсолютный-вердикт>` rc0 `VERDICT_BRANCH=wip/256/adversary`.
