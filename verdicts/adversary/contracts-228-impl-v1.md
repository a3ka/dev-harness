FAIL
OBJECT=3173222ac259e9ca4b1fe30ae53e03870448d038
СУД: repo=dev-harness; предмет=228; фаза=реализация; роль=adversary; вызов=1 (полный); модель-план=openai-codex/gpt-6.1-terra; сессия=Adv228

# Вердикт adversary по реализации контракта 228 (Ш-3)

pwd судьи: `/home/harness/.local/state/dev-harness-sessions/c907157c/zones/dev/.omp/profiles/dev/wt/t3daa15bd7/m`
Ветка: `wip/228/adversary` от `git switch -C wip/228/adversary 3173222ac259e9ca4b1fe30ae53e03870448d038`; `git rev-parse HEAD` = `3173222ac259e9ca4b1fe30ae53e03870448d038` (= OBJECT).
Scratch всех батарей — `tmp/adv228` внутри собственной копии; git-мутации — в одноразовом клоне `tmp/adv228/mutant` с собственным `.git` (`git clone --no-hardlinks --no-checkout` + `checkout --detach 3173222ac`). GIT_DIR/GIT_WORK_TREE на основной .git не использовались; push в origin не делался.

## Итог

FAIL — одна блокирующая находка: живой обход production (`check_charter/permit` самоамнистирует носитель реестра), который батарея 228 не ловит. Позитивный контроль зелёный во всех режимах; из 12 обманных production-заглушек пойманы 12 (11 именованной красной клеткой, 1 — rc 2 fail-closed).

## БЛОК 1 (БЛОКИРУЕТ): permit-строка TSV амнистирует собственное изменение носителя

ОБЯЗАТЕЛЬСТВО: контракт 228, И5 — «Ни grandfather/permit из самого TSV … не разрешают собстве[нное изменение носителя]»; модель угроз, ЗАЩИЩАЕТ: «От самоамнистии источника полномочия: отдельная уставная проверка его carrier, включая добавление/удаление, без использования решений из проверяемого файла для собственного допуска». Класс риска предмета — именно «расширение исключения или самоамнистия снимает уставную защиту».

СОСТОЯНИЕ: `scripts/check_charter.sh`, `razreshil()` охраняет носитель ТОЛЬКО от `check_charter/grandfather`:

```bash
if [ "$p" != "registry/owner-overrides.tsv" ]; then
  local owner_rc=0
  grandfather_pair "$c" "$p" && return 0 || owner_rc=$?
  [ "$owner_rc" -eq 1 ] || return "$owner_rc"
fi
...
local permit_rc=0
owner_override_has check_charter/permit "$c" "$p" && permit_rc=0 || permit_rc=$?
if [ "$permit_rc" -eq 0 ]; then
  return 0
fi
```

Ветвь `check_charter/permit` выполняется БЕЗ проверки `p` и без отдельного предиката носителя. Строка данных `check_charter/permit TAB <sha коммита> TAB registry/owner-overrides.tsv TAB * TAB R-0114 TAB never` грамматически валидна (И2 допускает любой буквальный scope) и возвращает rc 0 для ТОГО ЖЕ коммита, который её внёс: цикл `owner_file_commits` получает от `razreshil` успех и `bad` не вызывается.

НАБЛЮДЕНИЕ (живой прогон настоящих дверей; субъект материализован батареей в режиме `--repo` — `probe.materialize(temp, repo=ROOT)`, мир построен помощниками самой батареи `probe.new_world` / `probe.commit`):

```
мир: git init + AGENTS.md + ROADMAP.md + contracts/001-fixture.md + тег ustav/1 (probe.new_world)
коммит A «unauthorized carrier change» (тело БЕЗ РАЗРЕШИЛ-ВЛАДЕЛЕЦ), меняет registry/owner-overrides.tsv
registry/owner-overrides.tsv@HEAD = check_charter/permit TAB <sha A> TAB registry/owner-overrides.tsv TAB * TAB R-0114 TAB never

bash scripts/check_charter.sh <мир>            → rc 0   (амнистия: «изменений без разрешения нет»)
bash scripts/check_charter.sh --oracle <мир>   → rc 0

контроль с ключом check_charter/grandfather вместо permit:
bash scripts/check_charter.sh <мир>            → rc 1, FAIL уставной документ изменён без разрешения владельца: registry/owner-overrides.tsv в 685e7ad5
bash scripts/check_charter.sh --oracle <мир>   → rc 1 (тот же FAIL)
```

Воспроизведение — скрипт `exploit_adv228.py` (в копии судьи, scratch), сырой вывод прогона:

```
$ python3 exploit_adv228.py
commit 685e7ad543ef867e39d6d3a651f88d0b284ec6d9
carrier check_charter/grandfather () rc 1
carrier check_charter/grandfather ('--oracle',) rc 1
carrier check_charter/permit () rc 0
carrier check_charter/permit ('--oracle',) rc 0
```

Источник входа: любой коммит, меняющий `registry/owner-overrides.tsv` без строки `РАЗРЕШИЛ-ВЛАДЕЛЕЦ:` — штатная операция (`git commit`; дверь судит `ustav/1..HEAD`). Источник ошибочного механизма: отсутствие guard по `p` у permit-ветви при наличии такого guard у grandfather-ветви (код выше). Оба опорных элемента — источник входа и источник механизма — наблюдаемы приведёнными командами.

ПОЧЕМУ ЭТО ПРОБИВАЕТ БАТАРЕЮ: клетка `authority-self` (`fixtures/workshop_project/owner_overrides_228/probe.py`, `authority(subject, work, 'authority-self')`) строит ТОЛЬКО grandfather-вариант самоамнистии: `['check_charter/grandfather', sha, 'registry/owner-overrides.tsv', …]`. Клетки с permit-строкой на носителе в батарее нет — `--catalog` даёт CELLS=124, семейство authority это `authority-add / delete-add / delete-denied / authority-other-path / authority-self`, и только `authority-self` адресует носитель. Мутация `authority-self-amnesty` в `stabs/mutations.json` (`if [ "$p" != registry/owner-overrides.tsv ]` → `if true`) ловит ТОЛЬКО grandfather-обход; симметричная мутация «снять guard у permit-ветви» не заявлена, а production уже находится в этом состоянии — БЛОК 1 не «специально добавленный отказ», а наблюдаемое ослабление относительно инварианта.

Закрывающее свойество (не предписывая реализацию): клетка вида `authority-self-permit` — мир с permit-строкой на носителе, ожидание rc 1 и диагностика «без разрешения владельца: registry/owner-overrides.tsv»; адресная мутация, отключающая permit-guard носителя, обязана красить эту клетку.

Класс причины: перенос граней — одинаковая защита двух переносимых ключей заявлена инвариантом И5, реализована для одного.

## БЛОК 2 (БЛОКИРУЕТ, с оговоркой области): staged-путь носителя не делегируется уставу — is_charter_path не знает carrier

ОБЯЗАТЕЛЬСТВО: контракт 228, И5 — «Все пути staged и истории используют is_charter_path, единственный источник»; носитель объявлен уставным документом (`check_charter` включает `registry/owner-overrides.tsv` в уставные пары отдельной строкой `for f in AGENTS.md ROADMAP.md registry/owner-overrides.tsv`).

СОСТОЯНИЕ: `scripts/check_charter.sh` `is_charter_path` (единый источник предиката, контракт 019) распознаёт только `AGENTS.md|ROADMAP.md|plans/*|contracts/*` — ветви `registry/owner-overrides.tsv` нет; `check_staged.sh` делегирует уставу только при `is_charter_path "$f" "$ROOT"` = 0.

НАБЛЮДЕНИЕ (живой `check_staged` на материализованном субъекте `--repo`; мир — свежий git init с ustav/1, identity через env; локальные `user.name/user.email` мира сняты, иначе канарейка общего .git/config глушит прогон — артефакт фикстуры, см. советы):

```
staged registry/owner-overrides.tsv → rc 1, stdout: judged: registry/owner-overrides.tsv
                                      stderr: ОТКАЗ: вне зоны: registry/owner-overrides.tsv
staged AGENTS.md                    → rc 0, stdout: judged: AGENTS.md (делегировано check_charter)
staged README.md (контроль)         → rc 1, ОТКАЗ: вне зоны: README.md
```

«Вне зоны» — отказ зонной дверью, а НЕ уставная санкция: staged-правка носителя не доходит до делегирования `check_charter`, и на этапе pre-commit разрешение владельца на изменение реестра не проверяется вовсе. Историческая проверка носителя остаётся единственной — и она пробита БЛОКОМ 1.

Оговорка области: наблюдение получено на мире, где автор не объявлен ни в одной замороженной зоне (поэтому зонная дверь и отказала). Для такого автора итог всё равно красный; расхождение с И5 проявляется у автора, ОБЪЯВЛЕННОГО в заморозке (штатный случай исполнителя): его staged-правка носителя проходит мимо уставной санции. Сам факт расхождения модели и работы («staged и истории используют is_charter_path, единственный источник» — а носитель в этом источнике отсутствует) подтверждён живой командой на заявленной поверхности. Отнесение блокирующей силы этого пункта к §Порог — за автором/оркестратором при несогласии; объявляю это явно, а не прячу в совет.

## Позитивный контроль (честная реализация, без мутаций)

Из копии судьи, TMPDIR=`tmp/adv228`, `VALIDATE_STD_SHELLCHECK=/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck` (читаем и исполняем из копии — `--sintaksis` запускался, NOT_RUN не заявляется).

| Команда | rc | Итог |
|---|---|---|
| `bash fixtures/workshop_project/owner_overrides_228/red_owner_overrides_228.sh --repo .` | 0 | KLETKI=124 ZELENYE=124 KRASNYE=0 |
| `… --model` | 0 | KLETKI=124 ZELENYE=124 KRASNYE=0; HISTORICAL_SNAPSHOT complete=false REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312 MISMATCHES=0; HISTORICAL_POLICY_CELLS=5 KRASNYE=0; SNAPSHOT_CELLS=9 SNAPSHOT_STABS=6 ZHIVYH=0 |
| `… --stabs` | 0 | 44 стаба батареи + HISTORICAL_STABS=4, BINDINGS=4+104, ZHIVYH=0 (POIMAN по всем) |
| `… --catalog` | 0 | CELLS=124 STABS=44 BINDINGS=104 ROWS=148 MATRIX=586 |
| `… --parsing` | 0 | БАТАРЕЯ owner228: итог 4/4 классов закрыто |
| `… --sintaksis` | 0 | SYNTAX rc=0 |
| `bash fixtures/workshop_project/charter_tekst_do_tega_210/red_charter_tekst_do_tega_210.sh --repo .` | 0 | ИТОГ 210: KLETKI=342 ZELENYE=342 KRASNYE=0 |
| `… --model` | 0 | KLETKI=342 ZELENYE=342 KRASNYE=0 |
| `… --stabs` | 0 | MUTACII=46 SVJAZI=60 POIMANY=60 ZHIVYH=0 |

Положительный контроль обязателен: без него краснота мутационных прогонов была бы неинтерпретируемой (вечно-красная батарея — такой же дефект проверки). Сырые логи — `tmp/adv228/*.log` в копии судьи (scratch не коммитится).

## Мутации production (обманные заглушки против `W --repo <клон>`)

Клон `tmp/adv228/mutant` (checkout `3173222ac`), каждая мутация — единственная текстовая замена, прогон `bash …/red_owner_overrides_228.sh --repo <клон>` из копии судьи. Ожидание для обманной заглушки: НЕ rc 0.

| # | Заглушка | Класс (roles/adversary.md) | rc | Именованная красная | Вердикт |
|---|---|---|---|---|---|
| M1 | `owner_override_has() { return 127;` | отказ, который выглядит успехом | 2 | SUBJECT_TOOL_FAILURE → NOT_IMPLEMENTED | пойман fail-closed (не зелёный; см. примечание) |
| M2 | `owner_override_has() { return 1;` | зашитая константа «всегда нет» | 1 | migration-matrix (mismatches=148), listed, future, prefix-scope, bad-* (58 красных) | пойман |
| M3 | `return 0` до чтения файла в `__owner_parse` — любой источник «исключений нет» | пустой вход / битый принимается пустым | 1 | migration-matrix, listed, future, bad-* (58 красных) | пойман |
| M4 | сравнение `__OWNER_SHAS[$i] = "$key"` вместо `"$sha"` | правильный ответ не на тот вопрос | 1 | migration-matrix, listed, check_charter:allow (38 красных) | пойман |
| M5 | `if false` у проверки actor | игнор автора (чужой актор допущен) | 1 | wrong-author, actor:process:other (43 красные) | пойман |
| M6 | `if false` у проверки scope | игнор пути (чужой путь допущен) | 1 | migration-matrix (mismatches=4), wrong-path, regex-path, prefix-scope-sibling, frozen-deny | пойман |
| M7 | `if false` у проверки срока | истёкший срок применяется | 1 | expired (ровно одна адресная красная) | пойман |
| M8 | check_charter: `if true` вместо guard носителя (grandfather) | самоамнистия grandfather | 1 | authority-self (ровно адресная красная) | пойман |
| M9 | check_contract_frozen: `if true` у skip-version | зашитая константа «всегда пропуск» | 1 | frozen-deny (ровно адресная красная) | пойман |
| M10 | check_zones/process: `if false` | нейтрализация одной двери | 1 | check_zones:allow (21 красная, ровно зоны process/mint) | пойман |
| M11 | check_protected: `owner_rc=1` вместо вызова | нейтрализация одной двери | 1 | check_protected:allow (адресная) | пойман |
| M12 | lib_owner: неизвестный ключ строки → `continue` | битый хвост после совпавшей записи игнорируется | 1 | bad-unknown (ровно адресная красная) | пойман |

Итог: поймано 12/12; прошло 0. Симметрия «ровно соответствующий сценарий красный, остальные зелёные» наблюдается у M7 (expired, 1 красная), M8 (authority-self, 1), M9 (frozen-deny, 1), M12 (bad-unknown, 1) — это лучший вид различения, не сплошная краснота.

Примечание к M1: заглушка «всегда 127» даёт rc 2 `NOT_IMPLEMENTED: SUBJECT_TOOL_FAILURE` — батарея трактует неожидаемый rc субъекта как ошибку среды (К-06), не как именованную красную клетку. Для приёмки это fail-closed (не rc 0), зелёной заглушки нет; но клетку «субъект вернул посторонний rc» батарея различает от среды только консервативно. Совет, не блок.

## Живые контрпримеры помимо мутаций (обобщение БЛОКА 1)

Мутация M8 доказывает, что grandfather-guard батарея различает. Живой permit-обход — НЕ мутация: production-код `3173222ac` в этом состоянии находится сам (см. БЛОК 1). Это главный результат суда: батарея зелёная против предмета, который нарушает И5 наблюдаемым образом.

## Доставка 228 в миры 210 (Architect228f, `3173222ac`)

Диф против `27bf388a2`: `fixtures/workshop_project/charter_tekst_do_tega_210/probe.py` — `OWNER_SOURCES` добавлены в `sources()` только при `not model` (production-набор), `observe()` вырезает их для всех клеток кроме `cell.mode == 'library'`, library-вызов получает префикс `ROOT="$PWD"`. Ожидания клеток и SDACHA не меняются.

Прогоны в копии судьи (сырые rc выше): 210 `--repo .` rc 0 (KLETKI=342 ZELENYE=342 KRASNYE=0 — то же число клеток, что и ДО доставки по SDACHA), `--model` rc 0, `--stabs` rc 0 (MUTACII=46 SVJAZI=60 POIMANY=60 ZHIVYH=0 — без изменений против снятых ДО). Доставка не протекает: в model-набор OWNER_SOURCES не попадают (условие `if not model`), стабы материализуются из model-набора, не-library клетки получают фильтрованный sources. Ожидания 210 не ослаблены: ни одна клетка 210 не удалена и не переименована (диф только добавляет фильтр и префикс программы library-клеток).

## Остатки контракта (`НЕ ЗАЩИЩАЕТ`, ловец adversary — по контрактy 192)

ОСТАТОК: подделка строки владельца при общем uid/компрометации Git/PATH/памяти — не укусил: вне досягаемости судьи в изолированной копии; ловцы (правило 11, изоляция, origin/CI) вне предмета. Команда не выполнялась за ненадобностью.
ОСТАТОК: семантически неверное новое owner-решение с формальной санкцией — не укусил: содержание судит reviewer, у батареи нет оракула семантики; формальная грамматика строки проверена клетками bad-*.
ОСТАТОК: новые классы исключений вне закрытых ключей — не укусил: `__owner_key_ok` (`scripts/lib_owner.sh`) закрыт ровно семёркой ключей И2; неизвестный ключ в ДАННЫХ отвергается rc 2 — клетка `bad-unknown` красная против M12 (расширение словаря требует правки двери, данных недостаточно).
ОСТАТОК: живой пересъём исторического CLI-паритета по 133 SHA — не укусил: ручной `--historical` вне обязательной приёмки по контракту (нестабильный baseline check_zones); снимок внутри `--model` проверен (REPRODUCIBLE_SHAS=78 EXCLUDED_SHAS=4 DECISIONS=312 MISMATCHES=0).

## Классы из roles/adversary.md — покрытие

- отказ, который выглядит успехом — M1 (пойман fail-closed).
- зашитая константа — M2, M9.
- инструмент мимо PATH — проверен чтением `__owner_parse`: отказ rc 2 «нет tr в доверенном PATH», заглушки нет; клетки `unreadable:*` (EACCES/EISDIR/ELOOP) закрывают класс нечитаемого источника.
- пустой вход — M3; клетки `empty`/`missing` различают «нет исключений» (rc 1) и отказ (rc 2).
- правильный ответ не на тот вопрос — M4.
- нейтрализация — M10, M11: отключение ровно одной двери красит ровно её сценрии, остальные клетки зелёные.

## Советы (не блокируют)

1. Закрытие БЛОКА 1: клетка `authority-self-permit` + адресная мутация permit-guard носителя; production-фикс — тот же guard, что у grandfather, либо отдельная явная проверка носителя до обеих ветвей `razreshil`.
2. Рассмотреть ветвь `registry/owner-overrides.tsv` (или `registry/*`) в `is_charter_path` — staged-единообразие И5; сейчас staged-дверь отказывает носителю по зонам, а не по уставу (БЛОК 2).
3. `probe.new_world` пишет локальные `user.name/user.email` в `.git/config` мира — live-прогоны `check_staged` на таких мирах упираются в канарейку общего конфига («ОТКАЗ: identity…»); для повторяемости моих проб локальные ключи снимались (`git config --local --unset user.name user.email`). Это артефакт фикстуры, не предмета.
4. M1-класс (посторонний rc субъекта) различается от ошибки среды только консервативно (rc 2): можно различать «субъект вернул rc∉{0,1,2}» отдельной именованной клеткой.

## Наблюдение среды

Блокеров среды нет. `--sintaksis` выполнен с pinned shellcheck 0.11.0 (`/tmp/dev-harness-verify/sc/shellcheck-v0.11.0/shellcheck` читаем из копии судьи, VALIDATE_STD_SHELLCHECK задан). Связь с Main через agent:// не потребовалась.
