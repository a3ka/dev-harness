accept
OBJECT=1fcf14e31c26213f526b928105df7bfe88ec819d
ПРОДУКТ: станция
СУД: repo=dev-harness; предмет=016; фаза=реализация v5; роль=adversary; вызов=1; модель-план=openai-codex/gpt-6.1-terra; сессия=Adversary016b; SHA=1fcf14e31c26213f526b928105df7bfe88ec819d; предыдущий=нет; исключение=нет

## Основание

Кандидат HEAD в собственной копии, до опытов `git rev-parse HEAD` → указанный OBJECT, rc=0. Мутации только в отдельных одноразовых клонах с собственным `.git`; производство OBJECT не менялось. `config/judges-policy.json`: testFinding=residual. Блокирующее нарушение production на достижимом состоянии не обнаружено; слабости только теста ниже переданы architect, честность production — cognitive-only, ловец reviewer.

## Контроли и область

- Дословная команда И-5 из frozen 016/5 на `scripts/` → rc=0, вывод пуст. В toy-мире `git commit -m missing` и `git -C "$T_DIR" commit -q -m missing` → rc=1, обе строки напечатаны.
- `bash fixtures/check_hooks/probe_check_hooks_krasnyj.sh` → rc=0: честная форма, 11 case, поимённо пойманы декои хука/установщика, проба-слеп, ф1 и ф2; живая связь pre-commit и pre-push зелена. `bash scripts/verify_antiplacebo.sh --scope check_hooks` → rc=0, 11/11, включая `case_push_proba_noop` и отсутствие ref, sha, пути. Первый параллельный прогон был недостоверен: rc=1 «дерево изменилось вне $WORK» из-за одновременных собственных мутаций в вложенном клоне; приведён результат последовательного повтора.
- В клоне без `user.*` в `.git/config`, с пустым `GIT_CONFIG_GLOBAL`, `GIT_CONFIG_NOSYSTEM=1` и identity через `GIT_AUTHOR_*`/`GIT_COMMITTER_*`: `bash fixtures/check_staged/probe_check_staged_krasnyj.sh` → rc=0; фаза 1 33/33; пойманы зоны-слеп, грамматика-слеп, всё-красно и канарейка-слеп; живая фаза 3 зелена. Отдельный `bash scripts/verify_antiplacebo.sh --scope check_staged` в том же чистом окружении → rc=0, 33/33.
- `bash fixtures/spawn_agent/red_recovery_016.sh --repo .` → rc=0: `SPAWN_CONTROL`, `RECOVERY`, два `DOUBLE_SPAWN`, два `LIVE_RECOVERY`, два `MISSING_PACKET`, два `DUAL_CONTROL`, `RECOVERY_AFTER_REFUSALS`. Фактический tip отличался от main; probe сверяет bytes, HEAD, рефлог, пакет и отсутствие побочных эффектов.
- `bash scripts/verify_antiplacebo.sh --scope <key>`: `spawn_agent` rc=0 2/2; `land_agent` rc=0 9/9; `gc_agent_branches` rc=0 8/8; `check_zones` rc=0 42/42; `check_contract_frozen` rc=0 10/10.
- `git diff --name-only 023eff3da OBJECT` → только `fixtures/check_staged/probe_check_staged_krasnyj.sh`, `scripts/check_hooks.sh`, `scripts/pre_judge.sh`. `git log` дельты: 356f164ba implementer/implementer (hooks); cc62b23a1 architect/architect (probe); 1fcf14e31 implementer/implementer (pre_judge, 140). Последний файл — пересечение зоны 140/8, не расширение зоны 016.
- `TMPDIR=<копия>/tmp/j bash fixtures/_krasnye_080.sh` → rc=1, `stab-s1: stab_rc=0 clean_rc=0`, стабы 8/9, дифф 9/9, честная часть 31/31. Это известный Н-899, не приписывается 016. После проб glob `/tmp/probe016-*` пуст.

## Мутации

Команда проверки для первых четырёх строк — точный pipeline И-5 из frozen 016/5, запускаемый из отдельного клона; мутации по одной. Для recovery — `bash fixtures/spawn_agent/red_recovery_016.sh --repo .` в отдельном клоне. Для staged — указанная выше probe в чистом identity-окружении.

| Мутация / вход | Наблюдение |
|---|---|
| Убрать оба `-c user.*` из `check_hooks.sh:349` | И-5 rc=1; печатает точную строку `git -C "$T_DIR" commit -q -m 'основание: подставной замороженный контракт'`. |
| То же `check_hooks.sh:362` | rc=1, напечатана мутированная строка нейтрального commit. |
| То же `check_hooks.sh:388` | rc=1, напечатана мутированная строка красного commit. |
| То же `pre_judge.sh:477` | rc=1, напечатан `git -C "$R" merge --ff-only origin/main`. |
| Toy `git \\` на одной строке и `commit -m missing` на следующей | И-5 rc=0, пусто: grep построчный. ОСТАТОК, не утверждение о наличии такого вызова в OBJECT. |
| Подмена grep в PATH программой `exit 127`, на toy-дереве есть нарушения | Дословный pipeline И-5 через отдельный bash: rc=0, пусто; отказ инструмента выглядит отсутствием нарушений. ОСТАТОК, проверка предполагает работоспособный grep. |
| `check_staged.sh`: заменить `if ! zones_match_path "$out" "$author" "$f"; then` на `if false; then` | probe rc=1, фаза 1: 11 именных FAIL, в том числе `case_staged_sentr_A/D/M/R`, `case_staged_vtoroj_vne_zony`, `case_vne_zon`: «красное не предъявлено»; 22/33. |
| `check_staged.sh`: обнулить вывод `git var GIT_AUTHOR_IDENT` и отключить fallback `GIT_AUTHOR_NAME` | probe rc=1, все 33 клетки «нет положительного контроля». Это all-red мутация, не доказательство различения только одной ветви fallback. |
| Старый probe из `023eff3da` на том же неизменённом production OBJECT и чистом env | rc=1, фаза 1: 0/33, 33 «барьер остался зелёным»; тот же старый probe с выключенным zones_match_path даёт те же 0/33 и rc=1. Нельзя считать старый красный rc различением мутанта: честный контроль тоже красный. Полный количественный сравнительный тест обеих мутаций на всей базе 023eff3da не выполнен. |
| Recovery: удалить проверку существования зарегистрированного `_rec_path` (`[ ! -e ... ] && [ ! -L ... ]`) | probe rc=0, все строки зелены: `LIVE_RECOVERY` ловит только занятый ожидаемый `$wt_path`, а не живой зарегистрированный путь в другом месте. Отдельная ранее стоящая проверка `$wt_path` остаётся. |
| Recovery: после вычисления `dual_result` принудительно `OK\|bypass` | rc=1 `DUAL_CONTROL[1]: expected rc=1 не выдан авторитетом; rc=0`, stdout содержит WORKTREE/BRANCH. |
| Recovery: отключить `i15_gate "$nnn_padded_gate"` | rc=1 `MISSING_PACKET[1]: rc=0`. |
| Recovery: при обнаружении существующей ветки принудительно `recover=1` и не требовать явный флаг | rc=1 `DOUBLE_SPAWN[1]: expected rc=1 уже существует; rc=1 ... ОТКАЗ: RECOVERY_LIVE`: ловится причина, не только общий rc. |
| Recovery: убрать только ранний отказ существующей ветки при `recover=0` | probe rc=0, `DOUBLE_SPAWN` остаётся красен из-за проверки существующего каталога. Это не доказательство успешного повторного спавна: остаётся и отказ `git branch`. |
| Recovery: `g worktree add --force "$wt_path" main` вместо своей ветки | rc=1 `RED_RECOVERY_016: RECOVERY: checkout branch`. |

## Находки и границы

ОСТАТОК К-08 — ловец architect: recovery probe не отличает удаление проверки живого зарегистрированного holder в альтернативном пути. Описанная выше мутация и команда дают rc=0. Обычный штатный живой путь покрыт; достижимость опасного состояния и нарушение production данной мутацией отдельно не предъявлены, поэтому это не блок.

ОСТАТОК К-08 — ловец architect: И-5 не обнаруживает вызов через перенос строки; точный toy-вход и rc=0 приведены выше. Отдельная форма `git -C ... commit` ловится. Источник production-вызова в изменённой дельте с переносом не обнаружен, поэтому не блок.

ОСТАТОК К-06 — ловец architect: отказ grep с rc=127 в PATH даёт канарейке rc=0 на заведомо нарушающем toy-входе. Окружение реального прогона имело работающий grep.

ОСТАТОК: у frozen 016/5 нет строк `НЕ ЗАЩИЩАЕТ` с ловцом adversary; адресных К-NN для атаки до остальных нет. Синтетическая пустота staged входит в положительный живой контроль, не является самостоятельным доказательством непустых проверок; 33 клетки предъявили непустые красные входы. Поддельный python3 exit 1 и отсутствие python3 проверены клетками staged, подмена grep на exit 127 показала ложное зелёное И-5.

НЕ ПРОВЕРЕНО: отдельный recovery-сценарий чужого зарегистрированного пути/ветки и недостающий манифест в сочетании с чужой веткой; поклеточное влияние удаления только fallback при исправном `git var`; две оставшиеся формы исторического сравнения на полном дереве 023eff3da; неизвестная новая форма архитектурного обхода 188 (данный предмет не вводит архитектурную модель). Живой GitHub/CI, сущность 140 и 234 и WT-071-234 — вне предмета.
