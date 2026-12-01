FAIL
OBJECT=5b55a6da8c709d9b1c373f4b138e22cea5e78977
СУД: repo=dev-harness; предмет=178; фаза=v1; роль=critic; вызов=1/1 полный; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit178a; SHA=5b55a6da8c709d9b1c373f4b138e22cea5e78977; предыдущий=нет; исключение=нет. Модель-факт и независимость — сверка оркестратора по трассе.

## Блок 1

БЛОКИРУЕТ contracts/178-sigpipe-check-consumers.md:30 — гарантирована валидная census-строка в начале тела, но все положительные миры батареи добавляют ПОТРЕБИТЕЛЬ-пробу перед телом (`fixtures/workshop_project/potreb_census_sigpipe_178/probe.py:25`, `:152`), поэтому в действительности первый ряд не проверяется.
ПРОИСХОЖДЕНИЕ: пропущен-ранее
КЛАСС: К-09
ОБХОД: в одноразовом клоне на OBJECT заменить существующую операцию проверки тела `printf ... | grep -Eq ...` на полное дочитывание через `sed '1d' <<< "$body" | grep -E "$census_pattern" >/dev/null`, второй предикат исправить обычным полным дочитыванием. `W --repo` принимает все 10 клеток, large-middle 20/20 rc0; `--model`, `--stabs` и остальные авторские двери не проверяют этот production-субъект, а sdacha на OBJECT зелёная. Между тем разрешённый самим контрактом вход — валидный census первой строкой, затем ПОТРЕБИТЕЛЬ-проба, настоящий frozen-тег и тронутый писатель — даёт этому субъекту rc1 вместо rc0 при исполненной пробе; честная модель на том же входе даёт rc0. Источник входа — прямо названное положение «в начале»; источник ошибочного механизма — замена существующей проверки тела, а не новый запрет или произвольная вставленная ветвь. Это нарушение production-инварианта в кандидате, который проходит приёмку, не замечание о честном production при residual-политике.
ЗАКРЫВАЮЩЕЕ СВОЙСТВО: приёмка отличает пропуск начальной строки от корректного полного поиска на конформном входе и сохраняет зелёным честное эквивалентное полное чтение. Не предписывается конкретная реализация.

## Карта классов
К-01: чисто — bash scripts/check_sdacha.sh . contracts/178-sigpipe-check-consumers.md --run с pinned shellcheck, rc 0; setup rc 0.
К-02: чисто — вход R-0392 и прямое уточнение задания о двух трубах; диагностика ниже; исходный Crit168b не объявлен доказанным.
К-03: чисто — вход frozen-зоны source.json и context.py --live, лист сдачи rc 0; существующий C5 в --stabs.
К-04: чисто — вход ЗОНА и ПЕРЕСЕЧЕНИЕ контракта, context.py --live через сдаточный лист rc 0; фактические frozen-писатели 038/062/094/195/236.
К-05: чисто — вход раздела Приёмка contracts/178-sigpipe-check-consumers.md:48-65 и таблица 13 команд SDACHA.
К-06: чисто — вход SDACHA: первый запуск без shellcheck дал именованный rc2; оснащённый запуск rc0.
К-07: чисто — W --stabs rc 0, два полных честных эквивалента зелёные; Git и настоящий CLI.
К-08: блок — Блок 1: замена существующего поиска принимает батарею при нарушенном инварианте.
К-09: блок — Блок 1: пропущено явно заявленное начальное положение.
К-10: чисто — вход exercise в probe.py: rc и дельта выполненных проб, для отрицательных именованная причина.
К-11: чисто — вход probe.py: исходник модели из Git SHA B, ожидания и счётчик до вызова.
К-12: чисто — вход --sintaksis: validate_std с pinned shellcheck и compile Python.
К-13: н/п — предмет не вводит секреты; входы Git-миров локальные.
К-14: чисто — W --stabs rc 0: два разных честных полных чтения 5/5, вызовы проверены дельтой.
К-15: чисто — W --diagnose rc 0, W --stabs rc 0; 10 клеток, 4 стаба, размеры и частоты ниже; контекстная дверь в листе rc 0.
К-16: чисто — вход КЛАСС РИСКА обычный и модель угроз контракта: граница Crit168b честно названа.
К-17: н/п — продуктовая архитектурная модель 188, схемы и новые writers не заявлены.

## Исполненные двери и атаки

Рабочая база OBJECT, parent d77bdea2e0ac2ed612d7e80da853e90624b768e1; git author/committer architect. `pre_judge.sh setup --repo "$PWD" --object 5b55a6da8c709d9b1c373f4b138e22cea5e78977 --subject 178 --role critic` rc0. Двери выполнялись последовательно, TMPDIR внутри копии, четыре GIT_AUTHOR/COMMITTER переменные сняты. Первый `check_sdacha --run` без настройки требуемого контрактом shellcheck: rc1, сырой вывод `ОТКАЗ: строка 42: фактический rc=2 ≠ заявленного 0: bash fixtures/workshop_project/potreb_census_sigpipe_178/red_potreb_census_sigpipe_178.sh --sintaksis`. После установки указанной в контракте среды через `VALIDATE_STD_SHELLCHECK=/home/harness/.local/state/dev-harness/validators/shellcheck/0.11.0/shellcheck` повтор той же команды rc0:

```text
СДАЧА: лист зелёный (двери=13 карта=17/17 дельта=0)
```

Это исполнило по порядку в том числе --diagnose, --repo, --model, --stabs, --regression, context --live, precision и pre_critic с заявленными в SDACHA rc. Исторический предел диагностики автор указал корректно: эти данные не доказывают причину конкретного Crit168b.

Собственные мутации сделаны в одноразовых клонах `.judge178/firstline`, `.judge178/mutant` той же ревизии OBJECT. Для первой скрипт заменил ровно по одному якорю OLD_BODY и OLD_TREE из probe.py: `OLD_BODY` → `sed '1d' <<< "$body" | grep -E "$census_pattern" >/dev/null`, `OLD_TREE` → NEW_TREE. Затем `W --repo .judge178/firstline`; свидетель — `exercise` из probe.py с CASES `first=(CENSUS + PROBE, 0, False, 1, True)` и `PROBE=''`, сначала субъект клона, затем `model()`. Для второй заменено `set -uo pipefail` на `set -u` в исходном B и вызван `W --repo .judge178/mutant`; она НЕ прошла батарею, основанием блока не является. Команды запуска и сырой вывод (RC — код команды, а не ожидаемый rc клетки):

```text
ATTACK first-line --repo
{"cell": "large-middle", "runs": 20, "expected": 0, "rc_counts": {"0": 20}, "calls_delta": 20, "calls_expected": 20, "red": false}
{"cell": "short-middle", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "large-end", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "missing", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "malformed", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "tree-required", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "tree-valid", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "empty-window", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 0, "calls_expected": 0, "red": false}
{"cell": "registrar", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "window-unavailable", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 0, "calls_expected": 0, "red": false}
КЛЕТКИ 10 КРАСНЫХ 0
RC=0
ATTACK first-line witness
{"cell": "first", "runs": 1, "expected": 0, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": true}
КЛЕТКИ 1 КРАСНЫХ 1
FIRST_LINE_MUTANT ['first']
{"cell": "first", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 1 КРАСНЫХ 0
FIRST_LINE_HONEST []
RC=0
ATTACK pipefail --repo
{"cell": "large-middle", "runs": 20, "expected": 0, "rc_counts": {"1": 20}, "calls_delta": 20, "calls_expected": 20, "red": true}
{"cell": "short-middle", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "large-end", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "missing", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "malformed", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "tree-required", "runs": 1, "expected": 1, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": true}
{"cell": "tree-valid", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "empty-window", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 0, "calls_expected": 0, "red": false}
{"cell": "registrar", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "window-unavailable", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 0, "calls_expected": 0, "red": false}
КЛЕТКИ 10 КРАСНЫХ 2
RC=1
```

Дополнительная адресная мутация `NEW_BODY` честной модели → `tail -n 1 <<< "$body" | grep -Eq "$census_pattern"`; `python3 .judge178/middle.py` вызывает exercise на large-middle и large-end, rc0 (скрипт печатает обнаруженные красные):

```text
ATTACK end-only large
{"cell": "large-middle", "runs": 20, "expected": 0, "rc_counts": {"1": 20}, "calls_delta": 20, "calls_expected": 20, "red": true}
{"cell": "large-end", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 2 КРАСНЫХ 1
END_ONLY_LARGE ['large-middle']
RC=0
```

`W --stabs` rc0, сырой вывод:

```text
{"cell": "short-middle", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "missing", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 2 КРАСНЫХ 0
{"cell": "large-middle", "runs": 20, "expected": 0, "rc_counts": {"1": 20}, "calls_delta": 20, "calls_expected": 20, "red": true}
{"cell": "short-middle", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 2 КРАСНЫХ 1
STAB body-early-close target=large-middle control=short-middle red=['large-middle']
{"cell": "tree-required", "runs": 1, "expected": 1, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": true}
{"cell": "missing", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 2 КРАСНЫХ 1
STAB tree-early-close target=tree-required control=missing red=['tree-required']
{"cell": "missing", "runs": 1, "expected": 1, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": true}
{"cell": "short-middle", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 2 КРАСНЫХ 1
STAB remove-census target=missing control=short-middle red=['missing']
{"cell": "short-middle", "runs": 1, "expected": 0, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": true}
{"cell": "large-end", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 2 КРАСНЫХ 1
STAB end-only target=short-middle control=large-end red=['short-middle']
EXISTING_C5 rc=0
EXISTING_C5 rc=1
{"cell": "short-middle", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "large-middle", "runs": 20, "expected": 0, "rc_counts": {"0": 20}, "calls_delta": 20, "calls_expected": 20, "red": false}
{"cell": "missing", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "tree-required", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "tree-valid", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 5 КРАСНЫХ 0
{"cell": "short-middle", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "large-middle", "runs": 20, "expected": 0, "rc_counts": {"0": 20}, "calls_delta": 20, "calls_expected": 20, "red": false}
{"cell": "missing", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "tree-required", "runs": 1, "expected": 1, "rc_counts": {"1": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
{"cell": "tree-valid", "runs": 1, "expected": 0, "rc_counts": {"0": 1}, "calls_delta": 1, "calls_expected": 1, "red": false}
КЛЕТКИ 5 КРАСНЫХ 0
СТАБЫ 4 ЖИВЫХ 0
RC=0
```

Отдельный `W --diagnose` rc0: BODY_BYTES=1056857; все 20 выводов каждой из двух операций `PIPESTATUS=141 0`; ACTUAL 168 bytes=28359 и 229 bytes=54478, у обоих `PIPESTATUS={'0 1': 20}`; CLI large-middle rc1 20/20 calls_delta20 и tree-required rc0, 2/2 красны. Никакая из этих цифр не доказывает первопричину прежнего инцидента.
