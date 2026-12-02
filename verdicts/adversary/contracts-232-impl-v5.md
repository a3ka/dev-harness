FAIL
OBJECT=cdf5476caf8a7c0e107c05558ed71244f0e883ee
СУД: repo=dev-harness; предмет=232; фаза=реализация; роль=adversary; вызов=5 (scoped; слово владельца R-0429, SANKCIJA консультанта на OBJECT cdf5476caf8a7c0e107c05558ed71244f0e883ee); модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv232f; SHA=cdf5476caf8a7c0e107c05558ed71244f0e883ee; предыдущий=verdicts/adversary/contracts-232-impl-v4.md; исключение=слово владельца R-0429

## Область и независимость

Дельта `7c1266e2c..cdf5476ca`, закрытие К-02/К-09 и зависимый регресс. SourceCanon и продуктовая модель 188 не объявлены. Автор реализации — implementer MiniMax, архитектор — Sol; судья Terra не автор. Setup `bash scripts/pre_judge.sh setup --repo <своя-копия> --object cdf5476caf8a7c0e107c05558ed71244f0e883ee --subject 232 --role adversary` → rc 0, `JUDGE_BRANCH=wip/232/adversary`. Испытания — отдельный SSH-клон на OBJECT внутри своей копии, TMPDIR внутри копии.

## К-09 — БЛОКИРУЕТ: новая нештатная карта бескартного предмета проходит дверь

ПРОИСХОЖДЕНИЕ: дельта, зависимый регресс предиката обязательности. КЛАСС: К-09.

ОБЯЗАТЕЛЬСТВО: `contracts/232-gramm-karta-krome.md:39`, И7: для critic-ветки или critic-пути вызывается установленная дверь карты; новая нештатная карта получает rc 1, пустой stdout и `ОТКАЗ: KARTA_NE_SHTATNA`. При этом старые вердикты бескартных предметов без карты должны сохранять допуск.

СОСТОЯНИЕ: реальный отдельный SSH-клон OBJECT; `git switch -c wip/232/critic`; новый неиндексированный `verdicts/critic/contracts-001-invalid-test.md`, отсутствующий в HEAD. Контракт 001 не содержит СДАЧА. Вход (каждая строка ниже начинается после четырёх пробелов):

    accept
    СУД: repo=dev-harness; предмет=001; роль=critic; вызов=1
    ## Карта классов
    К-01: совсем не статус

НАБЛЮДЕНИЕ, R — корень клона, V — указанный файл:

```text
bash scripts/pre_judge.sh verdict --repo "$R" --file "$R/$V"
rc=0 stdout='VERDICT_BRANCH=wip/232/critic\n' stderr=''
bash scripts/check_verdict_karta.sh "$R" --file "$V"
rc=1 stdout='' stderr='ОТКАЗ: verdicts/critic/contracts-001-invalid-test.md: статус вне алфавита (чисто|блок|н/п|ссылка) или нет « — »: К-01: совсем не статус\n'
```

На тех же пути/СУД штатная карта из 17 строк `К-NN: чисто — evidence` даёт pre_judge rc 0 и независимой двери rc 0 `КАРТА: 17/17 зелёный`. Честный старый сосед без раздела карты даёт pre_judge rc 0. На `wip/001/critic` те же нештатные байты дают rc 0, `VERDICT_BRANCH=wip/001/critic`. Отказ новой нештатной карты не требует отказа бескартного соседа.

Причина: `scripts/pre_judge.sh` вычисляет обязательность только по СДАЧА двух идентичностей и заголовку HEAD; новая карта рабочего файла сама по себе предикат не включает. Поэтому новый рабочий файл с настоящей, но нештатной картой не достигает установленной двери. Изменённый в дельте предикат источника предмета проходит через эту же ветвь; проверка негативного соседа для бескартного предмета является зависимым регрессом и не требует нового полного поиска. Закрывающее свойство: новая предъявленная карта не может обойти штатную проверку из-за бескартного предмета; старый файл без карты по-прежнему допустим.

## Адресные входы К-02/К-09

На `wip/001/critic` новый `contracts-232-check Adv.md` с `СУД: ... предмет=232; роль=critic`, `СДАЧА: evidence`, без карты: `pre_judge verdict --repo R --file V` → rc 1, stdout пуст, stderr `ОТКАЗ: KARTA_NE_SHTATNA` и `вердикт без раздела`. Результат одинаков для абсолютного/относительного пути и staged/unstaged. После `git switch -c wip/232/critic` те же байты → тот же отказ. Имя `report-adv-edge.md`, единственный предмет в СУД 232 → rc 1. Вне effective critic-каталога → rc 1 `путь вердикта вне грамматики`.

Граничные входы на `wip/001/critic`, имя `contracts-001-probe-adv.md`, новый файл без карты: СУД с точным `предмет=232` → rc 1; `предмет=232; предмет=001` → rc 0; обратный порядок → rc 1; `предмет=232 ` с пробелом перед `;` → rc 0; без поля предмета → rc 0. Последние записи не предъявляются как отдельный блок: существующий `karta_metadannye` использует последнее точное поле, не расширяя грамматику СУД. Это наблюдение границы и потенциальной неоднозначности входа, не основание объявлять новый формат.

## Собственные контрольные дефекты

Отдельные замены копии production, настоящие Git-миры `probe.py suite`; перед каждой заменой честные клетки дали `honest_red=0`. `TMPDIR=<scratch>/tmp python3 -B <scratch>/mutate.py`:

```text
branch: pj-cross-unstaged, pj-subject-court-only, pj-subject-file-only RED; mutant_red=3
court-only: pj-subject-file-only RED; mutant_red=1
file-only: pj-subject-court-only RED; mutant_red=1
never: pj-cross-unstaged, pj-subject-court-only, pj-subject-file-only, pj-required-missing RED; mutant_red=4
always (подстановка предмета 178, не принудительное включение двери): mutant_red=0; это невалидный контроль always, поскольку контракт 178 отсутствует в legacy-мире.
```

`TMPDIR=<scratch>/tmp python3 -B <scratch>/mutate2.py` — исправленный независимый контроль `always` заменой условия вызова двери, а также header-only и чтение с ошибкой как отсутствие:

```text
always: pj-legacy-new RED PJ_RC,PJ_OUTPUT, rc=1; honest_red=0 mutant_red=1
header-only: pj-required-missing RED PJ_RC,PJ_REASON,PJ_REFUSAL_FORM, rc=0; honest_red=0 mutant_red=1
read-error-absent: pj-grep-error RED PJ_RC,PJ_REASON,PJ_REFUSAL_FORM, rc=0; honest_red=0 mutant_red=1
```

## Батареи и зависимый регресс

Последовательный прогон на OBJECT в SSH-клоне, `TMPDIR=<scratch>/tmp`, `VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck`, `SDACHA_TIMEOUT_SEK=1200 SDACHA_BUDZHET_SEK=2400`. B = `bash fixtures/workshop_project/karta_krome_232/red_karta_krome_232.sh`:

```text
B --repo .       rc=0 KLETKI 118 KRASNYH 0
B --model        rc=0 KLETKI 118 KRASNYH 0
B --stabs        rc=0 STABY 45 SVJAZI 85 ZHIVYH 0
B --catalog      rc=0 KLETKI 118 STABY 45 SVJAZI 85
B --sintaksis    rc=0 SINTAKSIS 32 SHELLCHECK 4 JSON_SCHEMA 1
python3 -B fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.py --repo
                 rc=0, включая judge_verdict
bash fixtures/workshop_project/sreda_sudji_206/red_sreda_sudji_206.sh --repo .
                 rc=0 KLETKI=2226 ZELENYE=2226 KRASNYE=0
bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo
                 rc=0, пять сценариев ZELENO
bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh --model
                 rc=0 MODEL_KLETKI 244 KRASNYH 0
bash fixtures/workshop_project/sdacha_193/red_sdacha_193.sh --repo .
                 rc=0 KLETKI=152 ZELENYE=152 KRASNYE=0
bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .
                 rc=0 KLETKI 100 KRASNYH 0
bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --repo .
                 rc=0 KLETKI=23 ZELENYE=23 KRASNYE=0
bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --model
                 rc=0 KLETKI=23 ZELENYE=23 KRASNYE=0
bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --stabs
                 rc=0 MUTACII=10 SVJAZI=12 POIMANY=12 ZHIVYH=0
bash scripts/check_sdacha.sh . contracts/232-gramm-karta-krome.md --run
                 rc=0 СДАЧА: лист зелёный (двери=7 карта=17/17 дельта=7)
```

Контроль синтаксиса карты этого вердикта: те же байты в одноразовом клоне под critic-путём, `check_verdict_karta.sh R --file V` → rc 0 `КАРТА: 17/17 зелёный`.

## Советы и остатки

Строк `НЕ ЗАЩИЩАЕТ` с ловцом adversary нет. К-09 выше — production-нарушение И7, а не только остаток проверки. Иные остатки: содержательность суждения — critic/reviewer; конкурентная замена после допуска — повтор двери судьёй и HEAD-only freeze. `judges.policy.testFinding=residual` не превращает воспроизведённый производственный ложный допуск в тестовый остаток.

## Карта классов

К-01: чисто — setup и check_sdacha --run rc 0.
К-02: чисто — прежний cross-branch вход rc 1 на обеих ветках.
К-03: чисто — бескартный старый сосед pre_judge rc 0.
К-04: чисто — изменения только вердикта, контрольные дефекты в одноразовом клоне.
К-05: чисто — прямые rc/stdout/stderr приведены выше.
К-06: н/п — вне дельты; результаты вызова 4 не пересматриваются.
К-07: чисто — честная карта 17/17 rc 0 и бескартный сосед rc 0.
К-08: чисто — контрольные дефекты и честный контроль приведены выше.
К-09: блок — нештатная новая карта бескартного предмета проходит pre_judge.
К-10: чисто — обе трубы и коды независимой двери и pre_judge приведены выше.
К-11: чисто — установленная дверь проверена независимо от pre_judge.
К-12: чисто — реальная установленная дверь и effective путь в клоне.
К-13: н/п — секреты и новый протокол не предмет дельты.
К-14: блок — бескартный предмет в сочетании с новой нештатной картой.
К-15: чисто — предметная батарея 118/45/85.
К-16: н/п — вне дельты; результаты вызова 4 не пересматриваются.
К-17: н/п — продуктовая модель 188 не объявлена.
