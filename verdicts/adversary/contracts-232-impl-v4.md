FAIL
OBJECT=998cef734c2f19a3d3a76c7c6e86b2f5951293cc
СУД: repo=dev-harness; предмет=232; фаза=реализация; роль=adversary; вызов=4 (scoped; слово владельца R-0425, SANKCIJA m3461); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv232e; предыдущий=verdicts/adversary/contracts-232-impl-v3.md

## Область и независимость

Дельта `8b2de903f..998cef734`, закрытие Adv232c Б-1/Б-2/Б-3 и следствия нового предиката. Реализацию подписал implementer, автор этого вердикта — adversary. sourceCanon и продуктовая модель 188 не объявлены. Фактическую модель сверяет оркестратор. Setup в собственной копии: `bash scripts/pre_judge.sh setup --repo <своя-копия> --object 998cef734c2f19a3d3a76c7c6e86b2f5951293cc --subject 232 --role adversary` → rc 0, `JUDGE_BRANCH=wip/232/adversary`. Испытания — SSH-клоны внутри `.adv232-scratch`, каждый на OBJECT; TMPDIR внутри своей копии.

## К-02 — БЛОКИРУЕТ: предикат берёт чужой предмет из ветки

ПРОИСХОЖДЕНИЕ: дельта. КЛАСС: К-02 (также К-09).

ОБЯЗАТЕЛЬСТВО: `contracts/232-gramm-karta-krome.md:39`, И7 — для critic-ветки **или critic-пути** судится рабочий вердикт, новая нештатная карта получает `KARTA_NE_SHTATNA` до коммита; решения и вызовы одинаковы. Предмет с картой не может потерять обязательство из-за чужого имени ветки. Сдача дельты объявляет предметный предикат, не зависящий от заголовка рабочего вердикта.

СОСТОЯНИЕ: в одноразовом клоне OBJECT выбрана допустимая судейская ветка `wip/001/critic`; `contracts/001-fikstura-antiplacebo.md` не содержит строки `СДАЧА:`, а `contracts/232-gramm-karta-krome.md` содержит. Новый неиндексированный `verdicts/critic/contracts-232-cross-unstaged.md`: `accept`, OBJECT кандидата, `СУД: ... предмет=232; ... роль=critic`, `СДАЧА: evidence`, секции карты нет; пути нет в HEAD. Компонент critic находится в эффективном каталоге. Ветка и путь допускаются прежней грамматикой самой двери; отдельного барьера соответствия номера ветки и вердикта здесь нет.

НАБЛЮДЕНИЕ (R — корень клона, stdout/stderr показаны отдельно по содержимому):

```text
git ls-files --error-unmatch verdicts/critic/contracts-232-cross-unstaged.md
rc=1: pathspec ... did not match any file(s) known to git
bash scripts/pre_judge.sh verdict --repo "$R" --file "$R/verdicts/critic/contracts-232-cross-unstaged.md"
rc=0; stdout: VERDICT_BRANCH=wip/001/critic; stderr пуст
bash scripts/check_verdict_karta.sh "$R" --file verdicts/critic/contracts-232-cross-unstaged.md
rc=1; stdout пуст; stderr: ОТКАЗ: вердикт без раздела «## Карта классов»: verdicts/critic/contracts-232-cross-unstaged.md
```

Контроль тех же байтов на `wip/232/critic` получает rc 1 с `ОТКАЗ: KARTA_NE_SHTATNA`. В независимом Git-мире батареи аналогичная смена `wip/178/critic` на `wip/140/critic` без изменения вердикта и контракта 178 изменила отказ rc 1 на успех rc 0; бескартный 140 в этом мире является явным контрольным входом, не утверждением о живом контракте 140.

Класс причины: новый код `scripts/pre_judge.sh:482–485` получает `map_subject` исключительно из имени ветки, а не идентичности предъявленного предмета; при отсутствии СДАЧА у чужого предмета и отсутствующем HEAD-пути `karta_predmet=0`, поэтому установленная карта вообще не вызывается. Закрывающее свойство: при admissible critic-пути нельзя выключить обязательную для предмета проверяемого вердикта дверь выбором ветки другого предмета; честные прежние бескартные миры остаются доступны. Это не замечание только к тесту, а наблюдаемое нарушение production И7 на поддерживаемом входе.

## Прямые проверки Б-1/Б-2/Б-3 и соседи

Второй SSH-клон на OBJECT, `git switch -c wip/232/critic`; команды `bash scripts/pre_judge.sh verdict --repo R --file V`:

```text
Б-1 новый файл без карты: rc=1 stdout='' stderr='ОТКАЗ: KARTA_NE_SHTATNA\nкарта не штатная: ОТКАЗ: вердикт без раздела «## Карта классов» ...'
Б-2 tmp/probes/critic/foreign.md: rc=1 stdout='' stderr='ОТКАЗ: KARTA_NE_SHTATNA\nкарта не штатная: путь вердикта вне грамматики verdicts/critic/… ...'
Б-3 каталог: rc=1 stdout='' stderr='ОТКАЗ: KARTA_NE_SHTATNA\nкарта не штатная: файл вердикта отсутствует или нечитаем ...'
Б-3 chmod 000: os.access(R_OK)=False; rc=1, тот же именованный отказ
штатная карта: rc=0 stdout='VERDICT_BRANCH=wip/232/critic\n' stderr=''
плохой статус К-01: rc=1, причина статус вне алфавита
старый HEAD-файл contracts-232-v1.md, заменённый бескартным рабочим: rc=1, причина без раздела
несуществующий файл: rc=1, причина отсутствует или нечитаем
```

Тем самым исходные три точных входа закрыты, но Б-1 не закрыт шире по К-02 выше. Честная карта без `СДАЧА:` в самом вердикте rc 0. Изменённый регистр заголовка и хвостовой пробел rc 1; полный заголовок и строки внутри code fence rc 0 — наблюдение действующего построчного парсера, не заявляю новое ограничение Markdown. Абсолютный и относительный путь с `..`, имя с пробелами и кириллицей, внутренний symlink на честный файл: rc 0. Symlink из critic в чужой каталог: rc 1 `путь вердикта вне грамматики`. После `git add` честные байты rc 0; дополнительный LF в рабочем файле при старом индексе rc 1 `индекс отличается от --file`. Клетки `pj-effective-*`, `pj-head-obligation`, `pj-legacy-*` исполнены в полном `--repo` и `--model` ниже.

## Собственные мутации и честный контроль

`TMPDIR=<scratch>/tmp python3 -B <scratch>/mutate.py`: копия production `pre_judge.sh` предъявлялась через `probe.py suite`, независимые Git-миры. Перед каждой мутацией честный production на обеих названных клетках давал 0 красных. Отдельно:

```text
never-map: pj-required-missing RED (PJ_RC,PJ_REASON,PJ_REFUSAL_FORM); honest_red=0 mutant_red=1
always-map: pj-legacy-new RED (PJ_RC,PJ_OUTPUT); honest_red=0 mutant_red=1
inverse: pj-required-missing и pj-legacy-new RED; honest_red=0 mutant_red=2
header-only: pj-required-missing RED; honest_red=0 mutant_red=1
ошибку grep HEAD считать отсутствием: pj-grep-error RED; honest_red=0 mutant_red=1
```

Сырые ложные успехи `never`, `inverse`, `header-only`, `grep-error`: rc 0, `VERDICT_BRANCH=wip/178/critic`, stderr пуст. Для always-map бескартный честный вход получил rc 1 `KARTA_NE_SHTATNA` вместо rc 0. Каждая мутация проверена независимо, а не все одновременно.

## Батареи и регресс

B = `bash fixtures/workshop_project/karta_krome_232/red_karta_krome_232.sh`; последовательный прогон в SSH-клоне на OBJECT:

```text
B --repo .     → rc 0 KLETKI 107 KRASNYH 0
B --model      → rc 0 KLETKI 107 KRASNYH 0
B --stabs      → rc 0 STABY 40 SVJAZI 74 ZHIVYH 0
B --catalog    → rc 0 KLETKI 107 STABY 40 SVJAZI 74
B --sintaksis  → rc 0 SINTAKSIS 27 SHELLCHECK 4 JSON_SCHEMA 1
```

Для `--sintaksis` задан `VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck`. Полный честный контроль модели выполнен батареей перед связями; `RED` в её выводе — обнаружение конкретного мутанта, не отказ батареи. В том числе st34–st40 пойманы своими клетками.

```text
python3 -B fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.py --repo → rc 0, 16 сценариев ok, включая judge_verdict
bash fixtures/workshop_project/sreda_sudji_206/red_sreda_sudji_206.sh --repo . → rc 0 KLETKI=2226 ZELENYE=2226 KRASNYE=0
bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo → rc 0, все 5 сценариев ZELENO
bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh --model → rc 0 MODEL_KLETKI 244 KRASNYH 0
bash fixtures/workshop_project/sdacha_193/red_sdacha_193.sh --repo . → rc 0 KLETKI=152 ZELENYE=152 KRASNYE=0
bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo . → rc 0 KLETKI 100 KRASNYH 0
bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --repo . → rc 0 KLETKI=23 ZELENYE=23 KRASNYE=0
bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --model → rc 0 KLETKI=23 ZELENYE=23 KRASNYE=0
bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --stabs → rc 0 MUTACII=10 SVJAZI=12 POIMANY=12 ZHIVYH=0
VALIDATE_STD_SHELLCHECK=<указанный выше> SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400 bash scripts/check_sdacha.sh . contracts/232-gramm-karta-krome.md --run → rc 0 СДАЧА: лист зелёный (двери=7 карта=17/17 дельта=7)
```

Первые ошибочные CLI-вызовы 172 и 185 с лишним `.` дали соответственно rc 2 `unrecognized arguments: .` и rc 1 `usage: probe.py [--repo|--model|--stabs]`; затем выполнены поддерживаемые формы из CLI выше. Первый запуск `check_sdacha --run` без `VALIDATE_STD_SHELLCHECK` вернул rc 1: строка 31, фактический rc 2 у `--sintaksis`; повтор с доступным указанным shellcheck дал зелёный результат выше. Это ошибка окружения первого запуска, не красная клетка и не скрытый отказ.

`bash scripts/check_verdict_karta.sh <probe-clone> --file verdicts/critic/contracts-232-adversary-mapcheck.md` на symlink к этому вердикту до дополнения раздела батарей: rc 0 `КАРТА: 17/17 зелёный`; сами 17 строк карты при дополнении не изменены.

## Советы и остатки

Строк `НЕ ЗАЩИЩАЕТ` с ловцом adversary у 232 нет. Содержательное суждение отнесено к critic/reviewer; конкурентная замена после успешного pre_judge — к повторной двери судьёй и HEAD-only freeze. `judges.policy.testFinding=residual`; К-02 выше не тестовый остаток, потому что ложный допуск воспроизведён на неизменённом production. Вопрос о достаточности формы fenced-секции — наблюдение старого парсера, не блок данного scoped-среза.

## Карта классов

К-01: чисто — setup rc 0; сдаточный лист rc 0 после установки shellcheck.
К-02: блок — допустимая critic-ветка другого предмета пропускает новый бескартный вердикт 232.
К-03: чисто — честный бескартный контроль pj-legacy-new и 172/185 выше.
К-04: чисто — производство и тесты не изменены; вердикт в зоне adversary.
К-05: чисто — И7 проверено прямыми командами с rc и обеими трубами.
К-06: чисто — chmod 000 действительно запрещает чтение и даёт rc 1.
К-07: чисто — положительная честная карта rc 0 и контроль каждой собственной мутации.
К-08: чисто — пять независимых мутантов дают красные адресные клетки.
К-09: блок — выбор обязательности берётся из чужой ветки вместо предъявленного предмета.
К-10: чисто — показаны rc/stdout/stderr и индексный контроль.
К-11: чисто — сравнение отдельной двери карты и pre_judge в Git-клоне.
К-12: чисто — путь effective critic и реальная установленная дверь, без нового парсера.
К-13: н/п — секреты и новый сетевой протокол не предмет дельты.
К-14: блок — комбинация бескартной ветки и картного вердикта обходит предикат.
К-15: чисто — предметные наблюдения и результаты мутаций перечислены выше.
К-16: чисто — на ветке 232 staged против рабочих сырых байтов различается.
К-17: н/п — архитектурная модель 188 не объявлена.
