accept
OBJECT=2fe702aa6817a4838ab44f8fd0dbe9d20d350718
СУД: repo=dev-harness; предмет=261; фаза=контракт v1; роль=critic; вызов=3/3; модель-план=openai-codex/gpt-6.1-terra; сессия=Crit261c; модель-факт=openai-codex/gpt-6.1-terra; SHA=2fe702aa6817a4838ab44f8fd0dbe9d20d350718; предыдущий=verdicts/critic/contracts-261.md на 751246357, OBJECT 3a379d324eb9756e2f4536ff7829a062f53c7754; исключение=нет.

Копия: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t719647a53/m`, ветка `wip/261/critic`, HEAD=OBJECT. `bash scripts/models_actual.sh --tsv --bind --session Crit261c` rc0, две одинаковые строки `critic openai-codex/gpt-6.1-terra allowed Crit261c 2fe702aa6817a4838ab44f8fd0dbe9d20d350718`. Автор коммита OBJECT — architect; судья не автор. Записи этого вызова в доступном на OBJECT HANDOFF нет (файла HANDOFF в дереве предмета нет) — оркестратору сверить свою фактическую запись и модель-факт до материализации.

## Закрытие доказанного блока вызова 2 (К-09 literal host) — закрыт

Проба вызова 2 воспроизведена на OBJECT моим скриптом `python3 -B <scratch>/attack.py` (scratch `critic261.rYAuv05j` внутри собственной копии, каталоги сохранены). Вход — обычный валидный secret оператора, у authorizer URL изменён только host `@pg:` → `@PG:`; логины различны, прочие компоненты валидны. Сырые строки прогона (полный вывод в трейсе сессии):

```
ADJ host-PG | pat=0 | exp=0 | prep(rc=1,dir=0) | bootstrap(rc=1,w=0) | api(rc=1,w=0)
ADJ renewal-host-PG | pat=0 | exp=0 | prep(rc=1,dir=0) | bootstrap(rc=1,w=0) | api(rc=1,w=0)
ADJ host-Pg | pat=0 | exp=0 | prep(rc=1,dir=0) | bootstrap(rc=1,w=0) | api(rc=1,w=0)
ADJ ctrl-untouched | pat=1 | exp=1 | prep(rc=0,dir=1) | bootstrap(rc=0,w=0) | api(rc=0,w=0)
```

На всех трёх швах `PG`/`Pg`/`pG` дают rc1 `RENEWAL: SECRET_FORMAT` без candidateDir, событий и writes (проверено скриптом: events==[], writes==0, dir отсутствует); честный сосед с буквальным `pg` принимается: prepare rc0 PREPARED, bootstrap rc0 BOOTSTRAPPED writes 0, api rc0 с единственным execve и точными четырьмя SERVICE_* значениями из памяти проверяющего. Мутация «case-fold сырого authority перед shape-проверкой» (моя собственная, не стаб автора) красит ровно свои 6 клеток (см. ниже). ПРОИСХОЖДЕНИЕ: дельта; КЛАСС: К-09 — закрыт способом канон/инструмент: `$defs.urlShape.pattern` до urlsplit/WHATWG, побайтовая Node-копия, `--sintaksis` rc0 сверяет паритет.

## Класс, не точка: канонизация URL на трёх швах

`attack.py` прогнал 53 варианта (scheme регистр/`postgresql`/`postgre`, порт `:05432`/пустой/`:0`/`:5433`/`:65536`/с пробелом, пустые и непустые `?`/`#`, лишний сырой `@`, percent/IDN/trailing-dot/IPv6 host, path `//`/регистр/percent/trailing slash/пустой, ведущие space/NUL, TAB/LF в host, хвостовой CR, raw/encoded `@` и `%FF` в username, `%ZZ`/`%FF`/raw `@`/raw colon/пустой/пробел в password, обе стороны URL, положительные контроли) через публичные операции prepare/bootstrap/api. Результат: **все три шва согласны между собой на каждом входе**, решения соответствуют канону `$defs.urlShape.pattern` плюс заявленной LOGIN-грамматике декодированного username; расхождений Python↔Node↔контракт не найдено. Единственная строка DIFF моего оракула (`pass-bad-utf8` на authorizer: все швы rc1 SECRET_FORMAT) — не дефект, а заявленный контрактом выбор: строка 32 прямо требует «невалидный UTF-8 после однократного декодирования userinfo → rc1 SECRET_FORMAT до эффектов», положительный сосед `%C3%A9` зелёный (клетка identity-*-url-authorizer-password-unicode, --model rc0). Fail-closed выборы по ранее не оговорённым написаниям помечены в тексте (+2 строки, contracts/261-stend-prodlenie-dopuskov.md:32), прежнее обязательство строки 30 не сужено: дифф 3a379d324..OBJECT контракта — только вставка этих двух строк, ЗОНА (6) и ПЕРЕСЕЧЕНИЕ (63) не менялись, production `ops/` не менялся (пустой дифф).

## Мутации (свои, в одноразовых копиях scratch `nest-*/stend_renewal_261`)

`python3 -B <scratch>/mutate.py`; каждая мутация заменяет существующее решение на шве raw-shape в reference.py и renewal-runtime.cjs, затем полный `--model` из мутированной копии:

```
MUT casefold-authority   RED_CELLS [6 × identity-{prepare,bootstrap,api}-url-{renewal,authorizer}-host-uppercase] EXTRA_RED [] HONEST_GREEN True CELLS 242 FAILURES 6
MUT accept-empty-query   RED_CELLS [6 × identity-*-url-*-query-empty] EXTRA_RED [] HONEST_GREEN True CELLS 242 FAILURES 6
MUT normalize-zero-port  RED_CELLS [6 × identity-*-url-*-port-zeros] EXTRA_RED [] HONEST_GREEN True CELLS 242 FAILURES 6
MUTATIONS 3 SURVIVORS 0
```

Честные контроли (prepare, role-repeat, api-secret-boundary, equivalent-json, tick-mixed) во всех трёх мутированных прогонах зелёные. Замечание среды, не предмета: первая раскладка копий легла на глубину, где probe ROOT=parents[2] не находил ops/ — bridge-клетки дали CHECKER_EXCEPTION:FileNotFoundError; копия переложена на каноническую глубину, после чего ложных краснот нет. Авторские стабы покрывают ту же поверхность: `--stabs` rc0 STABS 231 ZHIVYH 0 (каждый NAMED_RED/HONEST_NEIGHBOR True), включая стаб host-uppercase «case-fold перед shape-проверкой» — моя мутация подтверждает его независимо.

## Двери и числа — собственными прогонами на OBJECT

B = `bash fixtures/workshop_project/stend_renewal_261/red_stend_renewal_261.sh`.
- `B --model` rc0 CELLS 242 FAILURES 0; `B --stabs` rc0 STABS 231 ZHIVYH 0 (финальный честный контроль 242/0); `B --catalog` rc0 CELLS 242 STABS 231; `VALIDATE_STD_SHELLCHECK=<штатный путь> B --sintaksis` rc0 (паритет Node-копии канона подтверждён самой командой); `B --repo .` rc1 CELLS 242 FAILURES 241, зелён только bridge-disabled.
- `SDACHA_BUDZHET_SEK=2400 SDACHA_TIMEOUT_SEK=600 bash scripts/check_sdacha.sh . contracts/261-stend-prodlenie-dopuskov.md --run` rc0: `СДАЧА: лист зелёный (двери=10 карта=17/17 дельта=0)`.
- precision-gate rc0, threat-model rc0 (ЗАЩИЩАЕТ 4 / НЕ ЗАЩИЩАЕТ 5), provodka --grammar rc0, spec_ready rc0, ceilings rc0.
- Пересчёт чисел: catalog 242/231 сходится; evidence.txt финальные секции `CELLS 242 FAILURES 0`, `STABS 231 ZHIVYH 0`, `CELLS 242 FAILURES 241`; evidence-url-before.txt `CELLS 239 FAILURES 76` (= 242 − 3 ещё не добавленных положительных UTF-8 соседей, до правки); новых URL-клеток 117 = (18 renewal + 21 authorizer) × 3 шва. Все счётные утверждения SDACHA подтверждены.
- Регресс по клеткам вызова 2: дифф probe.py — только добавления URL_VARIANTS и адресных стабов, ожидания прежних 125 клеток не тронуты; --model зелёный на всех них.

Живые PG, Docker и стенд не запускались: NOT_RUN по контракту; выкладка — только по слову владельца.

## Карта классов

К-01: чисто — sdacha --run rc0 (двери=10 карта=17/17 дельта=0) с ENV-швом; двери продублированы собственными прогонами.
К-02: чисто — без изменений с вызова 2, вход: вердикт на 3a379d324; R-1168 и offline-граница неизменны.
К-03: чисто — без изменений с вызова 2; дополнительно дифф 3a379d324..OBJECT по ops/ пуст.
К-04: чисто — ЗОНА 6 / ПЕРЕСЕЧЕНИЕ 63 без изменений (grep по контракту), все 9 файлов дельты в зоне architect.
К-05: чисто — без изменений с вызова 2, вход: вердикт на 3a379d324.
К-06: чисто — без изменений с вызова 2, вход: вердикт на 3a379d324.
К-07: чисто — --model rc0 242/0 моим прогоном в собственной копии теми же командами контракта.
К-08: чисто — без изменений с вызова 2; membership-стабы в --stabs rc0 ZHIVYH 0.
К-09: чисто — блок literal host закрыт; 53-вариантная проба трёх швов согласована, три собственные мутации пойманы ровно своими клетками.
К-10: чисто — без изменений с вызова 2, вход: вердикт на 3a379d324.
К-11: чисто — без изменений с вызова 2, вход: вердикт на 3a379d324.
К-12: чисто — без изменений с вызова 2, вход: вердикт на 3a379d324.
К-13: чисто — без изменений с вызова 2, вход: вердикт на 3a379d324.
К-14: чисто — положительные эквиваленты (postgresql, отсутствие порта, encoded/UTF-8 password, raw colon в пароле) зелёные на всех швах моим прогоном и в --model.
К-15: чисто — 242/231/241/117/76 пересчитаны из --catalog/evidenceUrl/url-before.
К-16: чисто — без изменений с вызова 2; threat-model rc0.
К-17: н/п — станционная обвязка вне архитектуры продукта, sourceCanon не объявлен (как в SDACHA и вызове 2).

## Советы (не блокируют)

СОВЕТ fixtures/workshop_project/stend_renewal_261/SDACHA.md — строка «check_sdacha --run в исправительном круге не запускается по заданию» устарела: прогон с ENV-швом зелёный; при следующей правке семьи убрать оговорку.
СОВЕТ fixtures/workshop_project/stend_renewal_261/evidence.txt — файл смешивает исторические и финальные прогоны (726 строк CELL); финальный census остаётся последней секцией, но явные заголовки прогонов сняли бы двусмысленность при чтении.

## Итог

Доказанный блок вызова 2 закрыт шире исходного примера (обе стороны URL, все три шва, собственные мутации); новых блокирующих нарушений в дельте и её следствиях не найдено; двери и счётные утверждения подтверждены собственными прогонами. Повтора класса нет — арбитр не требуется. Заморозка разрешена; оставшиеся ограничения (живая выкладка NOT_RUN до слова владельца, origin census перед freeze — оркестратор) сохраняются.
