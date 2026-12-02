accept
OBJECT=28742c76a40687e968584fc205180ab945f9183e
СУД: репо=dev-harness; предмет=233; фаза=impl-v1; роль=adversary; вызов=1 (полный; повтор после БЛОК-СРЕДЫ прошлого круга — круг не потрачен); модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adversary233c

## Основание

Содержательных блокирующих нарушений инвариантов не доказано. Судится неподвижный OBJECT PR #1560; CI success run 46738360769 — свидетельство задания, не мой прогон. `git diff 877c6c339 28742c76a -- scripts/zamok_predmeta.sh`: единственное изменение исполняемой строки — альтернатива glob в `verdict_sessii`; прочее тело, в том числе проверка автора, blob, OBJECT, роли, сессии и БЛОК-СРЕДЫ, не изменено. За пределами функции замок не менялся: мьютексы, TTL, START, D11/D9 и санкции не переписывались. Коммиты дельты: implementer|implementer 1ababc84d, orchestrator|orchestrator 28742c76a. SourceCanon не объявлен.

И1 явно требует именно Bash-шаблон `impl-v[0-9]*.md`; `*` включает суффикс и `/`. Потому найденные прошлым судьёй имена `...-impl-v1suffix.md`, `...-impl-v1.md.md`, `...-impl-v1/nested.md` входят в заявленный И1 язык, а не являются неизвестными именами по И2. И2 сохраняет доказательство коммита, автора, blob, OBJECT, роли и сессии; свидетельств их обхода этими именами нет. Требование только целых версий отнесено к положительным входам, не к сужению glob. Это остаточный риск неоднозначного имени, а не доказанный production-дефект; ловец reviewer и отдельный предмет при необходимости ужесточения.

## Проверки и атаки

Предыдущий суд на b6ba21872, с той же дельтой 233 (archive/233/adversary-v1-blok-sredy-cb9593b29), сообщил: W до реализации rc 1, 80/21; на кандидате rc 0, 80/0; `--model` rc 0, `--stabs` rc 0 (16 мутантов, 34 связи, 0 живых), `--catalog` rc 0. Прежние пять reference-мутантов и три собственные мутации пойманы; отсутствующая дверь rc 1 SUBJECT_ABSENT, выход 127 двери и Git вне PATH rc 2 NOT_IMPLEMENTED. Регресс 167/208/211/229/140 и gen/parity/ceilings rc 0. Это свидетельство прежнего судьи, не повторный прогон здесь.

В одноразовом клоне на OBJECT с origin/main:
- `bash fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.sh` rc 0: 16 положительных/отрицательных состояний и адресные STAB caught.
- `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo` и `--stabs` rc 0: чистый rc 0, грязный rc 1, отсутствие детектора rc 2, семь стабов caught.
- `bash scripts/check_provodka.sh . contracts/233-zamok-verdikt-impl-v.md` rc 0.
- `python3 fixtures/workshop_project/odin_agent_140/process_ekrany_140.py --repo . --evidence tmp/r0191-ci` не выполнено судьёй: среда (UNSAFE_SESSION_ROOT), по прямому указанию задания без обхода защиты. Независимое свидетельство оркестратора `/tmp/dev-harness-verify/evidence-233/ekrany.log`: этот OBJECT, process_ekrany_140 rc 0, F0_RESULTS CHECKS=33 BAD=0; там же 172/185 rc 0.
- Позитивный контроль на настоящей двери: `exercise` из семьи 233 на critic/critic-sol/adversary/reviewer × accept/FAIL, имя impl-v1 — все восемь `ok` (полный stdout, ledger и снятие holder/mutex). Тест строки БЛОК-СРЕДЫ без необходимых свидетельств и без включённой политики, отдельно для четырёх ролей — все `ok` на ожидаемом `obryv_bez_verdikta`; это не доказательство валидной среды.
- Две новые собственные мутации настоящей двери, `python3 mutants233.py`: замена сравнения автора роли на константу reviewer — W rc 1, `CELLS=80 KRASNYE=25`, включая critic-impl-accept-1 (`obryv_bez_verdikta` вместо `verdikt_zakommiten`); замена `grep -Fxq "сессия=$2"` на `grep -Fq` — W rc 1, `CELLS=80 KRASNYE=2`, клетки legacy-negative-session и impl-negative-session (`verdikt_zakommiten` вместо `obryv_bez_verdikta`). В обеих случаях синтаксис исполнялся батареей; это не мутации production в судейском дереве.
- Предварительная попытка адресных мутаций из `attack233.py` не считается пойманной: рядом со скопированной дверью не было `judges_policy.py`, положительный контроль также отказал POLICY_INVALID. Полноценные мутации выше используют соседний настоящий helper.

## Остатки и ловцы

ОСТАТОК: К-08 — не укусил; `python3 mutants233.py`, обе собственные мутации rc 1, 25 и 2 красные клетки; ловец architect. Зелёная честная дверь в позитивном контроле выше.

ОСТАТОК: К-11 — не укусил в заявленном периметре; прежний суд: Git 127 через PATH, `--model` rc 2 NOT_IMPLEMENTED, а не успех; доверенные author/refs/PATH и общий uid не защищены по контракту. Ловцы изоляция, origin/CI, adversary/reviewer. Компрометацию общего uid не выдаю за покрытую.

ОСТАТОК: К-09 — укусил как уточнение границы glob: прежний суд в локальных Git-мирах получил `verdikt_zakommiten` для вложенного пути и суффикса; это входы явно заданного Bash-шаблона, не нарушение И1/И2. Ловец reviewer; отсутствие адресных клеток — остаток architect при testFinding=residual.

ОСТАТОК: К-03 — иные старые дефекты поиска (включая merge), содержание суда и политика БЛОК-СРЕДЫ за рамкой изменения 233; ловцы 167/208/229 и reviewer. Команда прежнего суда 229 `--repo` rc 0, `--stabs` rc 0 (41/55, живых 0). Исторические три исходных вердикта в исходной копии недоступны; ловец сверки истории — orchestrator.

Стабы к ветвям привязывает architect по коду, НЕ проза контракта; контракт несёт инварианты + rc-команды. Не утверждаю, что непроверенный исход или отдельный тест окружения доказан зелёным.

Матрица валидного БЛОК-СРЕДЫ при включённой policy 229: `python3 envmatrix233.py` rc 0; critic, critic-sol, adversary, reviewer — каждый rc 0, stdout `OSVOBOZHDEN dev-harness/141 holder=Judge229 prichina=blok_sredy`, stderr пуст, один RELEASE `blok_sredy`. Поля доказательства: `СРЕДА-КОМАНДА: node --version`, `СРЕДА-RC: 127`; версия impl-v1. Предшествующая проба с `remote.git` rc 1 NET_ZAMKA не засчитана: имя origin давало другой repoId; исправлено на `dev-harness.git`. Непосредственный замер D11 после этого RELEASE отдельно не выполнялся; прежний регресс 229 и неизменённый код учёта — свидетельства неизменности, не новый замер.
