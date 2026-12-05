FAIL
OBJECT=137667d4b68f3105955e99658d4eb073e8e4daa6
СУД: repo=dev-harness; предмет=181; фаза=реализация (frozen/contracts/181/1); роль=reviewer; вызов=1; сессия=Rev181a; модель-план=config/agent_models.json; SHA=137667d4b68f3105955e99658d4eb073e8e4daa6

Полный вызов reviewer по реализации 181 (рисковый класс; critic Crit181c и adversary Adv181b — accept на том же OBJECT). Один блок production: М1 нарушено на достижимом входе — два разных blob одного вызова, введённые ОДНИМ коммитом, принимаются, хотя ни один не строгий потомок другого (Б-1). Остальное — советы и тестовые остатки с ловцами.

## Объект и среда

- `git remote -v` — origin `ssh://git@github.com/a3ka/dev-harness.git`; `git fetch origin wip/181/architect-e wip/181/adversary`; `git rev-parse origin/wip/181/architect-e` = `137667d4b68f3105955e99658d4eb073e8e4daa6` = OBJECT; `git switch -C wip/181/reviewer 137667d4b…` rc 0.
- `bash scripts/pre_judge.sh setup --repo "$PWD" --object 137667d4b68f3105955e99658d4eb073e8e4daa6 --subject 181 --role reviewer` → rc 0, `JUDGE_BRANCH=wip/181/reviewer`, `JUDGE_SCRATCH=<копия>/tmp/j`.
- Копия: `/tmp/dev-harness-verify/dev-harness-worktrees/c907157c/Rev181a` (собственный `.git`). Все прогоны батарей — с `TMPDIR=<копия>/tmp/j`; батарея 181 сама пишет scratch в `<копия>/tmp/remont181`.
- Локаль сессии: `locale` → `LC_ALL=C.UTF-8`; в системе установлены `C`, `C.utf8`, `POSIX`, `en_US.utf8` (`locale -a`).

## Блоки

### Б-1. М1: пара разных blob из ОДНОГО коммита принимается (нет «строгого потомка»)

- ОБЯЗАТЕЛЬСТВО: frozen 181/1 М1 — «…а один коммит — строгий потомок другого… При отсутствии доказательства любого условия — прежний отказ «неоднозначный вызов N»»; R-0532 (1) «поздний — потомок раннего, иначе прежний отказ»; ЗАЩИЩАЕТ «…обхода коллизии несравнимых/чужих свидетельств».
- ОБХОД: `scripts/lib_karta_sdachi.sh:367-370` — `git merge-base --is-ancestor "$ka" "$kb"` при `ka == kb` возвращает 0 (коммит — предок самого себя), выбирается `b`. Проверки `[ "$ka" != "$kb" ]` нет; `blob_kommit` хранит introducing-коммит на blob (строка 295), и два blob, впервые введённые одним коммитом под двумя путями фазы, получают один и тот же `ka = kb`.
- СОСТОЯНИЕ (достижимое, конформное): один коммит судьи `critic-a <judge@local>` кладёт `verdicts/critic/contracts-777-v1-vyzov1.md` и `verdicts/critic/contracts-777-v1-vyzov1-side.md`, оба `СУД: предмет=777; роль=critic; вызов=1/3`, равные первая строка `FAIL` и `OBJECT=<baseline>`, разные блоки (К-02 и К-03); затем текущий вердикт вызова 2 со ссылкой «без изменений с вызова 1» и лист, закрывающий К-03. Мир строится функциями `probe.py` батареи 181 (`put/commit/verdict/sheet/install`), субъект — публичные `check_verdict_karta.sh` и `check_sdacha.sh --run`.
- НАБЛЮДЕНИЕ: `env TMPDIR=<копия>/tmp/j python3 tmp/rev181/same_commit.py` → rc 1 (`RED 8`), сырой вывод:

```text
CANDIDATE production same-commit-karta-ab RED RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
CANDIDATE production same-commit-karta-ba RED RAW_RC 0 stdout='КАРТА: 17/17 зелёный\n' stderr='' UNCHANGED True
CANDIDATE production same-commit-sdacha-ab RED RAW_RC 1 stdout='' stderr='ОТКАЗ: блок К-02 предыдущего вердикта не закрыт в «## Дельта»\n' UNCHANGED True
CANDIDATE production same-commit-sdacha-ba RED RAW_RC 0 stdout='СДАЧА: лист зелёный (двери=1 карта=17/17 дельта=1)\n' stderr='' UNCHANGED True
CANDIDATE model same-commit-karta-ab RED RAW_RC 0 …   (то же для karta-ba, sdacha-ab rc 1 К-02, sdacha-ba rc 0)
CANDIDATE base3b86400f same-commit-karta-ab GREEN RAW_RC 1 stderr='ОТКАЗ: verdicts/critic/contracts-777-v1-vyzov2.md: неоднозначный вызов 1\n'
CANDIDATE base3b86400f same-commit-sdacha-ab GREEN RAW_RC 1 stderr='ОТКАЗ: предыдущий вердикт: неоднозначный вызов 1\n'
RED 8
```

  Ожидание (до запуска): rc 1 `ОТКАЗ: … неоднозначный вызов 1` на обеих дверях. Production до 181 (`3b86400f`) именно так и отказывает; production 181 даёт карте rc 0, а листу — выбор по порядку путей `rev-list`: при `ab` источником становится blob с К-02, при `ba` — blob с К-03, и лист зелёный, хотя блок К-02 второй редакции того же вызова нигде не закрыт. Это fail-open: долг несравнимого свидетельства скрыт произвольным выбором.
- Честная модель батареи (`model.py` INDEX, `ancestry(ca, cb)` при `ca == cb`) несёт тот же дефект — строки `model` выше; поэтому батарея его не различает. Модель — контроль, не норма: обязательство — текст М1.
- СВОЙСТВО ЗАКРЫТИЯ: при `ka == kb` (и вообще без строгого предка) — прежний отказ `неоднозначный вызов N`; тот же мир даёт rc 1 с этой строкой на обеих дверях, а линейный сосед `map-linear-*` остаётся rc 0. Адресная клетка «один коммит, две редакции» и стаб `ancestry → нестрогий` в батарее 181 — architect (модель исправляется тем же свойством). После правки перепрогнать 181 `--repo .`, 193 и 204 `--repo .`.

## Советы (не блок)

С-1. Д1, лишняя форма `SANKCIJA N/M`. `scripts/done_contract.sh:226-231`: префикс снимается до общей регулярки `^([1-9][0-9]*)(/([1-9][0-9]*))?$`, поэтому `вызов=SANKCIJA 5/5` принимается (`python3 tmp/rev181/done_forms.py`: `review-rv-pair RED … RAW_RC 0`, `adversary-rv-pair RED … RAW_RC 0`, ожидание было CONFLICT). Д1 называет только «SANKCIJA N»; ключ тот же (5), номер и имя сверяются, обхода согласования нет; честная модель несёт ту же строку. Решение — architect/владелец: принять как «явную пару» Д1 или сузить. Тот же прогон: `SANKCIJA 5 (санкция владельца)` rc 0, `SANKCIJA 123456789` при имени `v1-vyzov123456789` rc 0, `SANKCIJA  5`, `sankcija 5`, `SANKCIJA 1234567890`, `SANKCIJA SANKCIJA 5` — rc 1, свежий FAIL `SANKCIJA 6` — rc 1, для review и adversary одинаково (`RED 2` — только пара).

С-2. А1 зависит от локали процесса. `scripts/check_consumers.sh:291` — `[[ "$suffix" =~ ^[A-Za-z0-9][A-Za-z0-9._-]*$ ]]` под glibc `en_US.UTF-8` совпадает с `é ß Ａ ٣ ²`. `python3 tmp/rev181/locale_suffix.py` через публичный `check_consumers.sh`: под `LC_ALL=C.UTF-8` — `implementer-b` rc 0, `implementer-é/ß/Ａ/٣` rc 1 (`RED 0`, rc 0); под `LC_ALL=en_US.UTF-8` — те же четыре имени rc 0 без ПОТРЕБИТЕЛЬ-пробы (`RED 4`, rc 1). Не блок: станция и эта сессия работают в `C.UTF-8`, а подделка identity — НЕ ЗАЩИЩАЕТ (тот, кто выбирает имя автора, уже может взять допустимое `implementer-b`), новой способности нет. Детерминированная форма — `local LC_ALL=C` в предикате либо явный перечень ASCII.

С-3. Область 193/204 против текста frozen 181. `git diff --stat 3e24c2668 137667d4b` — только `fixtures/workshop_project/sdacha_193/{SDACHA.md,model/scripts/lib_karta_sdachi.sh,probe.py,stabs.tsv}` и `fixtures/workshop_project/karta_vyzova_204/{SDACHA.md,model/lib_karta_sdachi.sh,probe.py,stabs.tsv}`, автор `architect`; оба каталога — ЗОНА architect frozen 193/3 (`fixtures/workshop_project/sdacha_193/`) и 204/1 (`fixtures/workshop_project/karta_vyzova_204/`), проверено `git show frozen/contracts/{193/3,204/1}^{commit}:contracts/…` (строки ЗОНА). При этом frozen 181 §Существующее пишет «Старые frozen-тексты, вердикты и батарея 204 не переписываются; её прежние ожидания этих клеток не являются регрессией 181» и «Новая семья не меняет старые фикстуры». Правка выполнена по заданию оркестратора (`task-181-architect-e.md`), слова владельца, разрешающего её внутри 181, в `origin/main` не найдено (`git grep` по HANDOFF/контрактам). Содержательно правка честная (ниже); оркестратору — записать трактовку («не переписываются» = frozen-записи 204, а не CI-ожидания) словом владельца или арбитража, чтобы она не осталась молчаливой.

С-4 (тест, ловец architect). Моя мутация R2 — расширенное совпадение для ЛЮБОГО имени ЗОНА (`*) return 1 ;;` → `*) ;;`), т. е. зона `implementer-b` покрывает `implementer-b-c` — проходит consumer-батарею: `red_remont_181.sh --repo <копия>/tmp/mut/R2 --door consumer` → `KLETKI 14 KRASNYH 0`, rc 0. Production здесь честен (возврат 1 для небазовой зоны, `check_consumers.sh:286-288`); не хватает клетки «суффиксная зона × автор с ещё одним суффиксом».

## Неподгонка проверок

- `git diff ba92e6ed0 137667d4b -- contracts/ verdicts/ fixtures/workshop_project/remont_dverej_181` — пусто: frozen-текст 181, вердикты и батарея 181 после заморозки не менялись.
- Коммит `3e24c2668` (`--no-verify`): автор и коммиттер `implementer <implementer@dev-harness.local>`, `--stat` — ровно `scripts/check_consumers.sh`, `scripts/done_contract.sh`, `scripts/lib_karta_sdachi.sh` = ЗОНА implementer frozen 181/1; `git show 3e24c2668 | grep -P '[\x00-\x08\x0b\x0c\x0e-\x1f\x7f]'` — rc 1 (нет control-символов; `\x01` в lib — текстовые escape `$'\x01'`). `137667d4b`: автор/коммиттер `architect`, control-символов 0.
- Production 181 по done и consumers побайтно повторяет честную модель (`model.repair`: строка `token="${token#SANKCIJA }"`, `NORMALIZE`); karta_index — собственная bash-реализация тех же условий, сверена построчно с `model.py` INDEX (те же два обхода, счёт «отличается от КАЖДОГО родителя», `%an`, первая строка до LF с CR, OBJECT, ancestry, «>2 — отказ»).
- 193: r06/r55 остались отрицательными (вторая редакция меняет только первую строку accept→FAIL — нарушено ровно одно условие М1), добавлены положительные r58/r59; привязка REF-BEZ-ODNOZNACHNOSTI сохранена для r06 и добавлена r55; REF-VSEGDA-KOLLIZIJA — r58/r59. Клетки не удалены, `|| true` нет. 204: b1 (первая строка), g1/f4 (OBJECT) — отрицательные соседи, b3 (другой автор), b4 (sibling+merge) — новые отрицательные, b2/g4/f10 — положительные, b5 — источник позднего FAIL; PERVYJ-BLOB перенесён на b5, IZ-SUD/REGEX-ODNA-CIFRA остались на g1/f4 и там по-прежнему различают (мутант снимает коллизию → зелёный, честный — отказ). Прежняя проверка «пара blob без условий → отказ» не потеряна, ослабления ожиданий под код нет.

## Сырой вывод (свои прогоны)

`B = bash fixtures/workshop_project/remont_dverej_181/red_remont_181.sh`, все с `TMPDIR=<копия>/tmp/j`, по одному:

| Команда | rc | Итог |
|---|---:|---|
| `B --repo .` | 0 | `KLETKI 51 KRASNYH 0`, 63 с |
| `B --model` | 0 | `KLETKI 51 KRASNYH 0`, 81 с |
| `B --catalog` | 0 | `KLETKI 51 STABY 15` |
| `B --stabs --door map` | 0 | `STABY 15 ZHIVYH 0`, 106 с |
| `B --stabs --door done` | 0 | `STABY 15 ZHIVYH 0`, 110 с |
| `B --stabs --door consumer` | 0 | `STABY 15 ZHIVYH 0`, 99 с |
| `bash fixtures/workshop_project/sdacha_193/red_sdacha_193.sh --repo .` | 0 | `ИТОГ 193: rc=0 KLETKI=156 ZELENYE=156 KRASNYE=0` (s13 `rc=2 NOT_IMPLEMENTED: нет git` — штатно) |
| `bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --repo .` | 0 | `ИТОГ 204: rc=0 KLETKI=29 ZELENYE=29 KRASNYE=0` |
| `bash fixtures/workshop_project/karta_krome_232/red_karta_krome_232.sh --repo .` | 0 | `KLETKI 136 KRASNYH 0`, 113 с |
| `bash scripts/check_ceilings.sh .` | 0 | `потолки в порядке` |

`--stabs` фактически игнорирует `--door`: `probe.py` main() вызывает `suite(honest, CASES, …)` и перебирает все `model.LINKS` (каждый из трёх прогонов печатает все 15 STAB, map/done/consumer). Адресный повтор по двери тем самым не существует; это инструмент, не production (остаток adversary (в) подтверждён чтением кода и выводом).

## Мутации (одноразовые каталоги `<копия>/tmp/mut/R*` с собственным `.git`, генератор `tmp/rev181/mkmut.py`)

| Мутант | Дверь | Итог | Пойман |
|---|---|---|---|
| R1: `%an` → `%ae` в формате первого обхода (`lib_karta_sdachi.sh:311`) | map | rc 1, `KLETKI 17 KRASNYH 2`: `map-other-judge RED RAW_RC 0`, `map-other-email-same-name RED RAW_RC 1` | да |
| R2: расширенное совпадение для любой зоны (`check_consumers.sh:287`) | consumer | rc 0, `KLETKI 14 KRASNYH 0` | нет — С-4 |
| R3: снятие `SANKCIJA ` ПОСЛЕ обрезки до пробела (`done_contract.sh:226-227` переставлены) | done | `KLETKI 20 KRASNYH 6` (sankcija/plain/late-fail × review/adversary); rc строки цикла в выводе фонового задания не напечатан | да |
| R4 (атака, не мутант): «один коммит — две редакции» | map | см. Б-1 | production не держит |

## Оценка остатков adversary

- (а) мутант `[[ "$suffix" != 9* ]] &&` проходит consumer-батарею: production честен (adversary: `implementer-9` rc 0; код `check_consumers.sh:289-291` не различает первую цифру) — остаток теста, ловец architect (клетка с цифровым началом суффикса). Не блок.
- (б) снятие запрета нуля не различается: `done_contract.sh:229` `^([1-9][0-9]*)` — нуль отвергается грамматикой; клетка `zero` красна и именем `vyzov5` ≠ 0, поэтому не отделяет грамматику от конфликта — остаток теста, ловец architect. Не блок.
- (в) `--stabs` игнорирует `--door` — подтверждено выше; контракт требует `--door` для `B --repo .`, не для `--stabs`. Инструмент, ловец architect. Не блок.

## Остаток контракта (192)

ОСТАТОК: К-16 — не укусил: НЕ ЗАЩИЩАЕТ «содержательная честность вердикта и достаточность ПОТРЕБИТЕЛЬ-пробы» — дифф `scripts/check_consumers.sh` (`zone_covers`/`attributed_out`) не освобождает по одному имени: `consumer-wrong-path`, `consumer-before-freeze`, `consumer-after-done` rc 1 в моём `B --repo .`; собственное покрытие приоритетно (`consumer-own-priority` rc 1, `consumer-own-probed` rc 0).
ОСТАТОК: К-16 — не укусил: НЕ ЗАЩИЩАЕТ «подделка identity/истории при общем uid» — дифф `scripts/lib_karta_sdachi.sh` опирается на `%an` как на станционную identity, как и требует М1; локалезависимость А1 (С-2) не даёт способности сверх уже допустимого имени.
ОСТАТОК: К-16 — не укусил: НЕ ЗАЩИЩАЕТ «другие причины отказа done 218/087» — дифф `scripts/done_contract.sh` меняет одну строку разбора; живые done 179/218/087 и `zamok_predmeta.sh --sudit` по заданию не запускались.

## Паразитная сложность (050)

- `consumer_author_matches` (`check_consumers.sh:282-292`): (1) А1/А2; (2) состояния нет, аргументы → rc; (3) одна функция для обоих мест — число совместно меняемых файлов не выросло; (4) интерфейс 2 аргумента/rc при реальной работе (литеральный префикс + набор ролей + грамматика S) — глубокий; (5) потребитель — consumer-клетки 181, второй грамматики зон нет (zones_load единственный). ESSENTIAL.
- `karta_object_standalon` (`lib_karta_sdachi.sh:184-195`): (1) М1 OBJECT; (2) без состояния; (3) 1 файл; (4) 1 аргумент → stdout/rc; (5) map-other-object/map-no-object. ESSENTIAL.
- Обогащённый первый обход и семь ассоциативных массивов в `karta_index` (`:205-372`): (1) М1/М3 прямо требуют `--raw`-обогащения того же обхода; (2) состояние локально функции, наружу — прежние `K193_*`; (3) 1 файл; (4) интерфейс функции не изменился; (5) map-клетки 181, 193, 204, 232. ESSENTIAL; протокол маркеров `\x01KARTA181\x01`/`RC` нужен для rc процесса-подстановки — проще без потери rc не выходит.
- Строка `token="${token#SANKCIJA }"` (`done_contract.sh:226`): Д1. ESSENTIAL.
- Семьи клеток 193 (r58/r59) и 204 (b2–b5, g4, f10) с привязками: положительные/отрицательные соседи М1 для CI-шагов старых семей. ESSENTIAL (см. С-3 о полномочии).

СВЕРКА-СТАНДАРТОВ: н/п — `AGENTS.md` dev-harness не объявляет документ архитектуры и стандарт кода (`grep ARCHITECTURE|CODING-STANDARDS` пусто).
СВЕРКА-АРХИТЕКТУРЫ: н/п — контракт 181 «АРХИТЕКТУРА: не применимо»; дифф не трогает модель 188, `bindings.json`, писателей/операции модели; новых долгов модели нет, уровень diff модели — нулевой.

## Карта классов

К-01: ссылка — pre_judge setup rc 0, `B --catalog` rc 0, `check_ceilings.sh .` rc 0; полный сдаточный лист и `--sintaksis` не перепрогонялись.
К-02: блок — Б-1: слово R-0532 «поздний — потомок раннего, иначе прежний отказ» не выполнено для двух редакций одного коммита.
К-03: ссылка — С-3: батареи 193/204 переписаны внутри 181 при тексте «батарея 204 не переписываются»; 193 156/156 и 204 29/29 rc 0.
К-04: чисто — `git diff --stat ba92e6ed0 3e24c2668` только три scripts зоны implementer 181; `3e24c2668..137667d4b` только каталоги зон architect 193/3 и 204/1.
К-05: чисто — каждая строка таблицы сырого вывода — команда и rc.
К-06: ссылка — отказ среды: 193 s13 `rc=2 NOT_IMPLEMENTED: нет git` в моём прогоне; exit 127 → rc 2 — замер adversary.
К-07: чисто — `B --repo .` rc 0 51/0 и `B --model` rc 0 51/0 на настоящих CLI в собственных Git-мирах.
К-08: ссылка — R1 и R3 пойманы, R2 жив (С-4); остатки adversary (а), (б) — тестовые.
К-09: блок — Б-1: ветвь «оба blob введены одним коммитом» конформного входа не покрыта ни production, ни моделью, ни клеткой.
К-10: чисто — клетки сравнивают rc, полный stdout/stderr и UNCHANGED HEAD/refs/index/файлы; done — annotated tag.
К-11: чисто — миры и установки строятся вне проверяемого дерева (`tmp/remont181`, `tmp/j`); ожидания заданы до запуска.
К-12: н/п — новый форматный оракул в дельте не вводится.
К-13: н/п — секреты не предмет 181.
К-14: чисто — честные соседи зелёные: `implementer-b` rc 0 (обе локали), `map-linear-*` rc 0, `SANKCIJA 5 (санкция владельца)` и девятизначный номер rc 0.
К-15: чисто — числа взяты из вывода прогонов этой копии (51, 15, 156, 29, 14, 17, 20).
К-16: ссылка — С-2 (локаль) и строки ОСТАТОК выше; риск авторизации объявлен в контракте.
К-17: н/п — контракт 181: «АРХИТЕКТУРА: не применимо».

## Не проверено

- Живые done 179/218/087, `check_sdacha` 179, `zamok_predmeta.sh --sudit` — запрещены заданием.
- `B --sintaksis`, `context.py`, `check_spec_ready/check_provodka/pre_critic` по 181, `--stabs` семей 193/204, соседи 231/224 — не перепрогонялись (свидетельство автора/adversary, не замена).
- rc мутанта R3 не напечатан фоновым заданием (виден итог `KLETKI 20 KRASNYH 6`).
