# СДАЧА 246 — бюджет кругов не останавливает починку

ПРЕДЫДУЩИЙ ВЕРДИКТ: verdicts/critic/contracts-246-v1.md

Исторический ремонт Crit246a и исходный Production-before сохранены в evidence.txt. До исправления R246-1 production `15823f627797d314406bc106e602d2d025afd7b4` давал rc1 на двух cross-клетках (Production-after-reviewer-red). После исправления implementer-ом текущий кандидат `e2a338a35e9ef8e434aef2133897a97bdca484e1` требует Production-after rc0, CELLS 53 FAILURES 0; честная модель и адресные стабы также требуют rc0. BASE installation остаётся `91c3fd1f10c9dabe7110a1b34535e04cf2b9c769` из source.json.

Пересадка на обновлённый main: Г-4 246 добавлена к актуальной батарее 229 без удаления её новых grant/grafts-клеток и стабов; source.json переснят штатным build.py, исторические свидетельства обеих ветвей сохранены в evidence.txt. Импорт заимствованного probe 229 изолирует его sibling build от одноимённого build 246: добавление MUTATION_CONTROLS в 229 не должно ломать запуск батареи 246.

С-2 Reviewer246a: прежняя пересадка source.json семьи 229 штатным build.py обновила соседний пин 224 с frozen/contracts/224/2 до /3 и добавила ПЕРЕСЕЧЕНИЕ 247. Это побочный эффект внутри зоны architect 229, не изменение обязательства 246; текущая пачка 229 не меняет. R246-2 выполнен implementer-ом: после `node scripts/gen-harness.ts` команда `npm run gen:harness -- --check` дала rc0 (коммит `e2a338a35e9ef8e434aef2133897a97bdca484e1`). Клеткой семьи это исправление не покрывается: в семье нет генерационного слоя.

Источник текущей дельты: reviewer `4b7ea59d9:verdicts/review/contracts-246-impl-v1.md` (R246-1 и ОСТАТОК-A); это не К-карта критика, её не подменяем прежним указателем.

## Двери

- Catalog · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --catalog · 0 · 0
- Syntax · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --sintaksis · 0 · 0
- Model · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --model · 0 · 0
- Stabs · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --stabs · 0 · 0
- Production-after · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --repo . · 0 · 0
- Context · fixtures/workshop_project/bjudzhet_krugov_246/context.py · 0 · 0
- Ceilings · bash scripts/check_ceilings.sh . · 0 · 0
- Spec · bash scripts/check_spec_ready.sh . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md · 0 · 0
- Wiring · bash scripts/check_provodka.sh --grammar . contracts/246-bjudzhet-krugov-ne-ostanavlivaet-pochinku.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: doors Catalog/Syntax/Model/Stabs/Context/Ceilings/Spec/Wiring и check_sdacha --run; pre_critic и платные суды — orchestrator · - · -
- К-02 · чисто · вход: слово R-0833/0ce2c935 процитировано дословно в контракте и зафиксировано в AGENTS_PROPOSAL.md §«Слово владельца R-0833»; границы предмета и цитированные Н-171/Н-57, арбитраж 243, adversary 245 vyzov2, review 244 vyzov1; новая общая Н-запись — orchestrator в main · - · -
- К-03 · чисто · вход: R-0833 меняет только счётную остановку доказанного ремонта; миграция Г-4 объявлена расширением — прежние предложения 229 побайтно в обоих носителях (И2/И4), 192/229/208/171 и D11/ODIN-KLASS/технический допуск сохранены, замены frozen-обязательств не объявлено · - · -
- К-04 · чисто · вход: context.py snapshot/check и симметричный census 223/449; зоны implementer включают общий helper, учёт, дверь замка, freeze, конфиг и шесть ролей · - · -
- К-05 · чисто · вход: текущий production e2a338a35 — rc0, CELLS 53 FAILURES 0; прежние две красные cross-клетки production 15823f627 сохранены как история до исправления в evidence.txt; --model/--stabs/--catalog/--sintaksis/context rc0 · - · -
- К-06 · чисто · вход: отсутствующий snapshot/инструмент/субъект и crash каркаса дают rc2 NOT_IMPLEMENTED; честный сосед стаба падения среды не засчитывает · - · -
- К-07 · чисто · вход: настоящие judges_policy/zamok/freeze/profile_resolver и Git-миры с собственным bare origin; сборка только одноразовую installation BASE · - · -
- К-08 · чисто · вход: --stabs прогоняет 25 адресных мутаций, включая foreign-role-blocks и any-judge-author; каждая NAMED_RED на своей клетке, HONEST_NEIGHBOR True; CELLS 53 · - · -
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
- К-09 · клетка · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --model --case cross-reviewer-after-adversary · 0 · 0
- К-14 · клетка · bash fixtures/workshop_project/bjudzhet_krugov_246/red_bjudzhet_krugov_246.sh --model --case proof-judge-author · 0 · 0
