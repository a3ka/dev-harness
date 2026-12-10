# СДАЧА 246 — бюджет кругов не останавливает починку

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-246-v1.md

Ремонт v1 по блоку К-03+К-08 Crit246a (R-0833): эталон мигрирует Г-4 расширением (build.py: G4_NEW = прежний G4_OLD побайтно + одно предложение 246), новые клетки norm-g4-config/norm-g4-role требуют равенства целевому тексту в обоих носителях; закрыты и советы вердикта: proof-stale-addressed (более новый вердикт внутри путей блока — STALE_VERDICT остаётся единственным различителем), freeze-invalid-receipt (rc1 «ОТКАЗ: JUDGES_REPAIR_INVALID» без тега), дословная цитата R-0833 зафиксирована в AGENTS_PROPOSAL.md. Production-before — исторический запуск ДО реализации: rc1, FAILURES 35; его сырые команды, rc и потоки сохранены в evidence.txt. Текущая дверь Production после реализации требует rc0, FAILURES 0. Production-файлы architect не меняет: для проверки подмешан патч implementer 3a1910d62dcdef9faf5f80bb005864578032a64c, не входящий в эту пачку. Честная модель и адресные стабы используют закреплённый installation BASE `91c3fd1f10c9dabe7110a1b34535e04cf2b9c769` из source.json.

Пересадка на обновлённый main: Г-4 246 добавлена к актуальной батарее 229 без удаления её новых grant/grafts-клеток и стабов; source.json переснят штатным build.py, исторические свидетельства обеих ветвей сохранены в evidence.txt. Импорт заимствованного probe 229 изолирует его sibling build от одноимённого build 246: добавление MUTATION_CONTROLS в 229 не должно ломать запуск батареи 246.

## Двери

- Catalog · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --stabs · 0 · 0
- Production · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --repo . · 0 · 0
- Context · fixtures/workshop_project/bjudzhet_krugov_246/context.py · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md · 0 · 0
- Wiring · bash scripts/check_provodka.sh --grammar . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: doors Catalog/Syntax/Model/Stabs/Context/Ceilings/Spec/Wiring и check_sdacha --run; pre_critic и платные суды — orchestrator · - · -
- К-02 · чисто · вход: слово R-0833/0ce2c935 процитировано дословно в контракте и зафиксировано в AGENTS_PROPOSAL.md §«Слово владельца R-0833»; границы предмета и цитированные Н-171/Н-57, арбитраж 243, adversary 245 vyzov2, review 244 vyzov1; новая общая Н-запись — orchestrator в main · - · -
- К-03 · чисто · вход: R-0833 меняет только счётную остановку доказанного ремонта; миграция Г-4 объявлена расширением — прежние предложения 229 побайтно в обоих носителях (И2/И4), 192/229/208/171 и D11/ODIN-KLASS/технический допуск сохранены, замены frozen-обязательств не объявлено · - · -
- К-04 · чисто · вход: context.py snapshot/check и симметричный census 223/449; зоны implementer включают общий helper, учёт, дверь замка, freeze, конфиг и шесть ролей · - · -
- К-05 · чисто · вход: исторический Production-before в evidence.txt — rc1, FAILURES 35 (31 прежних + norm-g4-config, norm-g4-role, proof-stale-addressed, freeze-invalid-receipt); текущая Production после реализации требует rc0, FAILURES 0; --model/--stabs/--catalog/--sintaksis/context rc0 · - · -
- К-06 · чисто · вход: отсутствующий snapshot/инструмент/субъект и crash каркаса дают rc2 NOT_IMPLEMENTED; честный сосед стаба падения среды не засчитывает · - · -
- К-07 · чисто · вход: настоящие judges_policy/zamok/freeze/profile_resolver и Git-миры с собственным bare origin; сборка только одноразовую installation BASE · - · -
- К-08 · чисто · вход: --stabs прогоняет 23 адресные мутации (19 прежних + g4-subtract-config, g4-subtract-role, stale-bypass, freeze-invalid-receipt-bypass), каждая NAMED_RED на своей клетке, честный сосед зелён · - · -
- К-09 · чисто · вход: repair/ordinary для трёх классов, история, freeze v1/v2, текст контракта, helper, D11, подделки адреса/автора/предка/diff/подстроки/повтора · - · -
- К-10 · чисто · вход: rc, stdout и stderr разделены; START/ledger и frozen-теги проверяются раздельно до/после · - · -
- К-11 · чисто · вход: ожидания — литералы в коде до вызова субъекта; диск субъекта оракулом не перечитывается; BASE и census pinned · - · -
- К-12 · чисто · вход: JSON Schema, git plumbing, существующий profile_resolver; второго JSON-парсера и нового журнала нет · - · -
- К-13 · н/п · секретов и живых credentials в предмете нет · - · -
- К-14 · чисто · вход: у каждой мутации честный сосед; конформные ordinary/D11/кап-соседи остаются зелёными · - · -
- К-15 · чисто · вход: --catalog сверяет CASES/STABS/PRODUCTION_RED из кода; context.py сверяет pinned sources/declarations · - · -
- К-16 · чисто · вход: класс обычный — счётная классификация повторов, не права/роли/деньги/ПД; fail-closed и независимость сохранены · - · -
- К-17 · н/п · инструмент станции; продуктовая операция/writers/scope_id модели 188 отсутствует · - · -

## Дельта

- К-03 · клетка · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --model --case norm-g4-config · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --stabs · 0 · 0
