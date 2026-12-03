accept
OBJECT=6b74ca139d2974c2623ca9daba63d33766e63534
СУД: repo=dev-harness; предмет=232; фаза=реализация; роль=adversary; вызов=6 (scoped; слово владельца R-0456, SANKCIJA консультанта m3785 на OBJECT 6b74ca139d2974c2623ca9daba63d33766e63534; вызовы 1–5 — последний v5 FAIL Adv232f cdf5476ca, блок К-09); модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; сессия=Adv232g; SHA=6b74ca139d2974c2623ca9daba63d33766e63534; предыдущий=verdicts/adversary/contracts-232-impl-v5.md; исключение=слово владельца R-0456

## Область и независимость

Узкий повтор: решение `verdicts/arbitration/contracts-232-b2.md` и названный зависимый регресс. База cdf5476ca, предмет 6b74ca139. `git log --reverse cdf5476ca..6b74ca139` → rc 0: c5363edc4 решение, a8b93479a клетки architect, 2cba9d1cf production implementer, 6b74ca139 лист architect. Ожидания добавлены до production. `git diff --name-only cdf5476ca 6b74ca139` и `git show frozen/contracts/232/1^{commit}:contracts/232-gramm-karta-krome.md` → rc 0: production-дельта только `scripts/pre_judge.sh`; другие изменения — решение и семья 232. Frozen содержит эту production-зону и зону architect для семьи. Н-39: привязки st46–st50 наблюдены в build.py и stabs.tsv, не в прозе контракта.

Авторы: implementer MiniMax, architect Sol, арбитр Astra; судья Terra, предмет не писал. Сверка трассы fallback остаётся оркестратору. Рабочая копия — своя изолированная; пробы — в отдельном SSH-клоне внутри неё. `git switch -c wip/232/adversary 6b74ca139d2974c2623ca9daba63d33766e63534`, `git rev-parse HEAD`, `bash scripts/pre_judge.sh setup --repo <копия> --object 6b74ca139d2974c2623ca9daba63d33766e63534 --subject 232 --role adversary`: rc 0; HEAD совпал, JUDGE_BRANCH=wip/232/adversary. SSH clone, fetch требуемых веток и checkout OBJECT: rc 0.

## Собственные пробы

`python3 -B .adv232-scratch/ctr-boundaries.py` → rc 0. Новый неиндексированный и staged `verdicts/critic/contracts-001-invalid-test.md`, обе судейские ветки 001/232, абсолютный/относительный --file: восемь вызовов rc 1, stdout пуст, stderr `ОТКАЗ: KARTA_NE_SHTATNA`, причина `статус вне алфавита`. Предмет 232 без карты: rc 1, причина `без раздела`. Честная карта из 17 строк и бескартный сосед 001: rc 0, stdout `VERDICT_BRANCH=wip/232/critic`, stderr пуст. Длинный заголовок, иной регистр, ведущий пробел, завершающий таб, цитата и CRLF: rc 0 для бескартного предмета; самостоятельный заголовок в блоке кода, повторный заголовок, заголовок в другом разделе и BOM перед первой строкой: rc 1 при нештатных К-строках. Каталог и отсутствующий симлинк: rc 1, `файл вердикта отсутствует или нечитаем`. Это буквальная грамматика строки, не новый Markdown-парсер. Штатные клетки отдельно предъявляют effective workflowPaths, reviewer-ветку, рабочую и HEAD-версии, прежние основания и индекс.

`python3 -B .adv232-scratch/ctr-contract-read.py` → rc 0; селективный grep контракта rc 127, дверь rc 1, stdout пуст, stderr `ОТКАЗ: KARTA_NE_SHTATNA` / `карта не штатна: контракт не прочитан`. Отказ сохранён; отличие текста от прежнего `карта не штатная` отмечено советом ниже.

`python3 -B .adv232-scratch/ctr-replacement.py` → rc 0; штатные байты дают rc 0; после замены тем же путём нештатными байтами повтор двери rc 1 с `KARTA_NE_SHTATNA` и причиной `статус вне алфавита`.

### Контрольные дефекты

`python3 -B .adv232-scratch/mut-controls.py` → rc 0; собственные изменения копии production, 21 адресная клетка на каждое изменение. Результаты раннера — число красных, а не rc субъекта:

- удалить рабочее основание: 8 красных, в том числе `pj-working-new-invalid` и staged: ошибочный субъект rc 0 `VERDICT_BRANCH=wip/232/critic` вместо отказа;
- требовать рабочий заголовок дополнительно к прежним основаниям: 2 красных `pj-required-missing`, `pj-head-obligation`, субъект rc 0 вместо отказа;
- считать подстроку заголовком: 2 красных, в том числе `pj-working-paragraph`, субъект rc 1 вместо допуска;
- игнорировать ошибку чтения рабочего заголовка: 1 красная `pj-working-read-error`, субъект rc 0 вместо отказа;
- читать HEAD вместо рабочего заголовка: 17 красных, среди них `pj-working-head-invalid` и staged с rc 0 вместо отказа. Часть остальных красных вызвана дополнительным stderr `fatal: path ... not in HEAD` у собственного носителя; они не считаются самостоятельным свидетельством корректной различимости.

Отдельный положительный контроль — честная production-батарея `--repo .` ниже. В штатных стабах отдельно проверены потеря рабочего основания, сохранение прежних оснований, подстрока, ошибка grep, избыточная обязательность; также константа st02, пустой реестр live-empty, чужой файл st26 и отключение двери st12. Каждая заявленная связь выполнялась отдельно; код 127 не принимался за успешное отсутствие совпадения.

## Батареи и регресс

Все тяжёлые батареи выполнялись последовательно в клоне; TMPDIR внутри своей копии, Python /usr/bin/python3, shellcheck 0.11.0. B = `bash fixtures/workshop_project/karta_krome_232/red_karta_krome_232.sh`:

- B `--repo .` → rc 0, `KLETKI 136 KRASNYH 0`.
- B `--model` → rc 0, `KLETKI 136 KRASNYH 0`.
- B `--stabs` → rc 0, `STABY 50 SVJAZI 96 ZHIVYH 0`; st46: пять красных связей, st47: две, st48: одна, st49: одна, st50: две; полный честный контроль зелёный.
- B `--catalog` → rc 0, `KLETKI 136 STABY 50 SVJAZI 96`.
- B `--sintaksis` → rc 0, `SINTAKSIS 37 SHELLCHECK 4 JSON_SCHEMA 1`.
- `python3 -B fixtures/dver_pered_kritikom/predverie_172/red_predverie_172.py --repo` → rc 0, все 16 строк `ok`, последняя `archive_attached ok (rc=1)`.
- `bash fixtures/workshop_project/sreda_sudji_206/red_sreda_sudji_206.sh --repo .` → rc 0, `KLETKI=2226 ZELENYE=2226 KRASNYE=0`.
- `bash fixtures/workshop_project/pre_judge_leak_185/red_pre_judge_leak_185.sh --repo` → rc 0, пять `ZELENO`, в том числе `missing_harness ... rc=2`.
- `bash fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh --model` → rc 0, `MODEL_KLETKI 244 KRASNYH 0`.
- `bash fixtures/workshop_project/sdacha_193/red_sdacha_193.sh --repo .` → rc 0, `ИТОГ 193: rc=0 KLETKI=152 ZELENYE=152 KRASNYE=0`.
- `bash fixtures/workshop_project/svezhest_verdikta_done_224/red_svezhest_verdikta_done_224.sh --repo .` → rc 0, `KLETKI 100 KRASNYH 0`.
- `bash fixtures/workshop_project/karta_vyzova_204/red_karta_vyzova_204.sh --repo .` → rc 0, `ИТОГ 204: rc=0 KLETKI=23 ZELENYE=23 KRASNYE=0`.

В задании 172 и 185 приведены с аргументом `<корень>` после `--repo`. Так вызванные команды дали соответственно rc 2 `unrecognized arguments` и rc 1 `usage: probe.py [--repo|--model|--stabs]`; ни одна батарея при этом не запускалась. Их реальные интерфейсы принимают `--repo` без значения и используют корень собственного скрипта. После чтения интерфейса выполнены корректные однократные прогоны выше именно из клона.

## Блоки

Нет установленных блокирующих нарушений в названной области.

## Советы и остатки

СОВЕТ К-10, ловец implementer: в ветви отказа на ошибке grep контракта дельта меняет прежнее `карта не штатная` на `карта не штатна`. Код и именованный отказ не изменены; в этой пробе вызова двери карты нет. Поведение наблюдено выше, отдельного блокирующего обязательства о второй строке именно на этой ошибке не установлено.

ОСТАТОК: К-16 — укусил: `python3 -B .adv232-scratch/ctr-replacement.py`, rc 0: после допуска рабочие байты можно заменить; повтор двери отказывает. Ловец — повтор двери судьёй после изменения и HEAD-only freeze; атомарности между допуском и заменой контракт не обещает.

## Карта классов

К-01: чисто — setup и B --repo . rc 0.
К-02: чисто — решение contracts-232-b2 и собственная пара рабочего заголовка.
К-03: чисто — старый бескартный сосед rc 0 и регресс 193/224 rc 0.
К-04: чисто — git diff --name-only cdf5476ca 6b74ca139 и frozen/contracts/232/1.
К-05: чисто — восемь предъявлений нештатной карты rc 1.
К-06: чисто — grep rc 127, дверь rc 1.
К-07: чисто — положительная контрольная карта и B --repo . rc 0.
К-08: чисто — B --stabs rc 0 и пять собственных контрольных дефектов.
К-09: чисто — вход v5 staged и unstaged на обеих ветках rc 1.
К-10: чисто — stdout и stderr указаны для независимых проб.
К-11: чисто — собственные входы независимо от штатной батареи.
К-12: чисто — production вызывает существующий check_verdict_karta.sh.
К-13: н/п — новых сетевых протоколов и секретов в дельте нет.
К-14: чисто — абсолютный и относительный --file, обе ветки, staged и unstaged.
К-15: чисто — каталог 136/50/96, model и repo 136/0, stabs 50/96/0.
К-16: чисто — изменение после допуска обнаруживается повторной дверью; атомарность вынесена в остаток.
К-17: н/п — продуктовая модель 188 не объявлена.
