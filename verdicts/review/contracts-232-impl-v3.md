accept
OBJECT=b5b22db54cbdd8938bcaa06ad8b20c93eb9ef350
СУД: repo=dev-harness; предмет=232; фаза=реализация; роль=reviewer; вызов=3 (финальный, узкий; слово владельца R-0240; reviewer 1+1+1); модель-план=anthropic/claude-opus-5-5; сессия=Rev232c; предыдущие=verdicts/review/contracts-232-impl-v2.md, verdicts/adversary/contracts-232-impl-v2.md; класс риска=рисковый
НАХОДКИ: новых нет, блоков 0, `.review/` в этом вызове не создавался. Советы С-1…С-5 Rev232b (`.review/2026-11-29-0121.md` на `archive/232/reviewer-v2-accept-088f328d9`) не изменились: OBJECT тот же, коммиты судей production и семью не трогают (п.3).
СВЕРКА-СТАНДАРТОВ: неприменимо — `AGENTS.md` станции не объявляет документ архитектуры и стандарт кода (`grep 'ARCHITECTURE\.md|CODING-STANDARDS' AGENTS.md` → 0 совпадений).
СВЕРКА-АРХИТЕКТУРЫ: н/п. Контракт: `АРХИТЕКТУРА: н/п — станционные двери, продуктовая модель 188 не объявлена`; `bindings.json` нет. Размещение, зависимости и писатели — те же, что принял Rev232b: `scripts/karta_registry.py` пишет implementer, семью `karta_krome_232/` — architect. Реестр и схема в дельте не менялись, долг не расширен, уровня diff модели нет. sourceCanon не объявлен.
ОСТАТОК: «ложное содержательное суждение критика» (ловцы critic/reviewer) — не укусил: в дельте 57eda4e29..OBJECT нет вердиктов critic.
ОСТАТОК: «историческая истинность call=6» (судит reviewer) — не укусил: `registry/` в дельте не менялся (24 пути, п. «Область»), live178 blob `0c079b17b3d1a3fee5cf58c5daf19ea9c156d713` подтверждён Adv232b; реестр на OBJECT тот же, что принял Rev232b.

## Основание и граница вызова

Вызов разрешён: арбитраж `a6b7a1e4f:verdicts/arbitration/predmet-228-232-granica-obekta.md` (§(а) 232, §Исполнение 2) и слово владельца R-0240. Это узкий вызов, а не новый полный суд. Он покрывает:
- ремонт Б-1/Б-2;
- зависимый регресс 193/224;
- финальную связку подписей;
- пункты (1)–(3) задания.

Неизменённые поверхности (CI вне шага 232, реестр, авторитет установки) заново не исследовались.

## Связка подписей

| Подпись | Коммит | Автор | Родитель | Время (UTC) | Строки 1–2 |
|---|---|---|---|---|---|
| Rev232b v2 | `088f328d9` | reviewer | OBJECT | 2026-11-29 01:25:46 | accept / OBJECT=b5b22db54… |
| арбитраж | `a6b7a1e4f` | arbiter | — | 2026-11-29 12:26:09 | требует Adv2 → Rev3 на одном OBJECT |
| Adv232b v2 | `512106d1f` | adversary | OBJECT | 2026-11-29 13:09:15 | accept / OBJECT=b5b22db54… |
| Rev232c v3 (этот) | — | reviewer | OBJECT | после Adv232b | accept / OBJECT=b5b22db54… |

Порядок adversary → reviewer на одном OBJECT соблюдён: этот вердикт вынесен после Adv232b и коммитится на OBJECT, как родителе. Rev232b остаётся историей и как финальная подпись не используется (так требует арбитраж). Коммит `512106d1f` меняет 1 файл — `verdicts/adversary/contracts-232-impl-v2.md`, +76. Production судьи не трогали.

## Область (п.4)

`git diff --name-only 57eda4e29 b5b22db54 | wc -l` → 24. После фильтра `grep -v '^fixtures/workshop_project/karta_krome_232/'` остаётся одна строка — `scripts/karta_registry.py`. Прочих путей 0.

`git patch-id --stable`:

| Коммит | Автор/коммиттер | patch-id |
|---|---|---|
| `19cc15628` (OBJECT~1) | implementer/orchestrator | `d4f0bb2362f7b5dd…` |
| `b5b22db54` (OBJECT) | architect/orchestrator | `b73c21b2183200d3…` |

Контракт: `git diff --quiet frozen/contracts/232/1 b5b22db54 -- contracts/232-gramm-karta-krome.md` → rc 0, на голове PR `14cd2b4ed` — тоже rc 0. Тег `refs/tags/frozen/contracts/232/1` = `27bdfae85`. Ref `refs/frozen-hold/contracts/232/1` в копии отсутствует (`fatal: bad revision`), сверка шла по тегу.

### (1) Содержание PR #1480 = OBJECT

Голова PR — `wip/232/c1/orchestrator` @ `14cd2b4edb42e60443830e708ced0e9da7d07753` (подтверждено `gh pr view 1480`: state OPEN).

```text
$ git diff --stat b5b22db54 14cd2b4ed -- scripts/karta_registry.py fixtures/workshop_project/karta_krome_232/
(пусто)  rc=0
$ git diff --stat b5b22db54 14cd2b4ed -- scripts/check_verdict_karta.sh scripts/lib_karta_sdachi.sh scripts/pre_judge.sh \
    registry/karta-exceptions.json registry/karta-exceptions.schema.json registry/ci-steps.tsv .github/workflows/ci.yml contracts/232-gramm-karta-krome.md
 .github/workflows/ci.yml | 14 +++++++-------
 registry/ci-steps.tsv    |  3 ++-
 rc=0
```

- **Production-путь и семья** совпадают по содержанию. Шире предписанного: совпадают также остальные двери 232 (`check_verdict_karta.sh`, `lib_karta_sdachi.sh`, `pre_judge.sh`), реестр со схемой и контракт.
- **Различия `ci.yml`/`ci-steps.tsv`** — не 232:
  - перераскладка генерируемых lane (083), т.к. база PR — более новый main;
  - чужие шаги: `odin-agent-140` изменён, `owner-overrides-228` добавлен.

  Строка шага `check:karta-krome-232-family-selftest` (`registry/ci-steps.tsv:320`) в обоих деревьях побайтно одна: вес 140, `B --repo . && B --model && B --stabs`.
- **patch-id переноса:** `c2ddd044d` = `d4f0bb2362f7b5dd…` (= `19cc15628`), `14cd2b4ed` = `b73c21b2183200d3…` (= `b5b22db54`). Значит, cherry-pick перенёс дельту ремонта без изменений. `b5b22db54` не является предком `14cd2b4ed` (`merge-base --is-ancestor` rc 1): это перенос, а не наследование.

### (2) CI-шаг `check:karta-krome-232-family-selftest` и `check_provodka` 232

Своя мера: раннер `tmp/rev232c/run.py`. Прогоны последовательные, по одному разу, `TMPDIR` внутри копии, логи в `tmp/rev232c/logs/`. stderr у всех прогонов — 0 байт.

На OBJECT (копия на `wip/232/reviewer` = b5b22db54):

```text
catalog  rc=0 sec=0   (87 строк: заголовок + 86 имён; последнее registry-u2028-pj)
B-repo   rc=0 sec=44  KLETKI 86 KRASNYH 0
B-model  rc=0 sec=41  KLETKI 86 KRASNYH 0
B-stabs  rc=0 sec=81  STABY 33 SVJAZI 57 ZHIVYH 0
provodka rc=0 sec=0   bash scripts/check_provodka.sh . contracts/232-gramm-karta-krome.md  (вывод пуст)
gen-ci   rc=0 sec=0   bash scripts/gen_ci_steps.sh --check  (вывод пуст)
R-193    rc=0 sec=50  ИТОГ 193: rc=0 KLETKI=152 ZELENYE=152 KRASNYE=0
R-224    rc=0 sec=159 KLETKI 100 KRASNYH 0
```

На голове PR `14cd2b4ed` — одноразовый клон `tmp/rev232c/pr` с собственным `.git`. Это ровно цепочка CI-шага:

```text
B-repo   rc=0 sec=44  KLETKI 86 KRASNYH 0
B-model  rc=0 sec=39  KLETKI 86 KRASNYH 0
B-stabs  rc=0 sec=78  STABY 33 SVJAZI 57 ZHIVYH 0
provodka rc=0         (вывод пуст)
gen-ci   rc=0         (вывод пуст)
```

Своя мера чисел (другой командой, не повтором):

| Что | Результат |
|---|---|
| `ast` по `probe.py` | 74 литеральных ключа `CASES` + 4×3 = 12 сгенерированных `registry-*` = 86 (= catalog) |
| `stabs.tsv` | 57 строк-связей, 33 различных стаба |
| `git ls-tree -d …/stabs/` | 33 каталога |
| `B-stabs.out` | 57 строк ` RED `, 33 различных стаба, 0 строк `CONTROL` |
| `R-193.out` | 152 строки `193 <имя> ok` |
| `R-224.out` | 100 строк `GREEN` |

С числами Adv232b (86/0, 33/57/0, 152/152, 100/0) совпадает.

`ПРОВОДКА:` контракта — `guard=fixtures/workshop_project/karta_krome_232/red_karta_krome_232.sh`. Этот guard и есть барьер предмета, его вызывает шаг `:320` во всех трёх режимах. `ПРОВОДКА-ЭНФОРСМЕНТ` обоснован как чистый энфорсмент существующей нормы карты, поведенческие роли не меняются; принимаю. Аргумент `check_provodka.sh` — путь контракта, не номер; это совет Adv232b, принимаю.

**CI на GitHub для головы PR — КРАСНЫЙ.** Это записано как факт, причины известны и блоком этого суда не являются. Run `46261225199` (pull_request, `14cd2b4ed`) — failure. Упали 4 задания:
- **lane l4** (содержит шаг 232): `KLETKI 86 KRASNYH 41`, `lane: отказ ключа check:karta-krome-232-family-selftest (rc=1)`. Причина у каждой из 41 красной клетки одна: `KARTA_REGISTRY_INVALID: schema/read: ENGINE_VERSION: jsonschema 4.10.3 ≠ пин 4.26.0`. Отказ даёт `scripts/validate_std_json.py:82`. У раннера jsonschema 4.10.3, а локально (`/usr/bin/python3`) — 4.26.0 = пин. Отказ закрытый (fail-closed), ложного допуска нет. Шаг среды лежит в предмете 231, как и сказано в задании.
- **lane l7:** `check:sreda-sudji-206-family-selftest`, `KLETKI=2226 ZELENYE=2225 KRASNYE=1`. Красная клетка падает с `KARTA_NE_SHTATNA … contracts-206-v1.md: KARTA_REGISTRY_INVALID: schema/read: ENGINE_VERSION: jsonschema 4.10.3 ≠ пин 4.26.0`. Причина та же, что в l4, т.е. это следствие того же пина. На main (`369ab0e1e`, без 232) l4 и l7 зелёные.
- **legkij:** `check:charter` — `FAIL уставной документ изменён без разрешения владельца: … в 349d358c`. Это известная причина, её правит предмет 228.
- **obshchij:** `083-Г11 FAIL`. Падает так же на main без 232: run `46265062324` @ `e8e28d3d1` и run `46267412123` @ `369ab0e1e`, `obshchij failure` (`14cd2b4ed` не предок `369ab0e1e`). Значит, не 232.

Вывод: зелёный CI для PR #1480 НЕ подтверждён. Зелень шага 232 подтверждена только локально (OBJECT и голова PR, выше). Перед done эту зелень обязана дать штатная среда после пина 231. Этот вердикт её не заменяет.

### (3) Нет подгонки: красные клетки не ослаблены

- **Между Rev232b и OBJECT дельты нет.** Rev232b `088f328d9` — прямой потомок OBJECT и меняет только `.review/2026-11-29-0121.md` и `verdicts/review/contracts-232-impl-v2.md`. Adv232b `512106d1f` меняет только свой вердикт. Ни один судейский коммит не трогал production или семью. Судимое дерево у Rev232b, Adv232b и этого вызова одно и то же.
- **Дельта ремонта 57eda4e29..OBJECT по семье — только усиление:**
  - `probe.py`: +33/−0. Добавлены клетка `foreign-sha-last-hex` и 12 клеток `registry-{lf,cr,crlf,u2028}-{head,file,pj}`; ни одно прежнее ожидание (`rc`/`reason`) не удалено и не изменено.
  - `stabs.tsv`: +12/−0 (связь `st03-prefix → foreign-sha-last-hex`, `st31` ×9, `st32`, `st33`).
  - `build.py`: +9/−0.
  - `source.json`: −15 строк — это замена sha256 перегенерированных стабов и модели, не удаление обязательств.
  - Модель `model/karta_registry.py`: `splitlines()` → `split('\n')` (3 места). Это перенос того же LF-свойства в reference, не ослабление.
  - Implementer фикстур не касался: `19cc15628` меняет единственный путь `scripts/karta_registry.py`.
- **Красное на текущей батарее, своя мера.** Клон `tmp/rev232c/mut`, B `--repo .` из клона; восстановление `git checkout -- scripts/karta_registry.py`, после него `status --short` → 0 строк.

  ```text
  production 57eda4e29:scripts/karta_registry.py   rc=1 KLETKI 86 KRASNYH 9
    RED registry-cr-head, registry-cr-file, registry-cr-pj, registry-crlf-head, registry-crlf-file,
        registry-crlf-pj, registry-u2028-head, registry-u2028-file, registry-u2028-pj          (Б-1)
  x['blob'] == blob → x['blob'][:12] == blob[:12]  rc=1 KLETKI 86 KRASNYH 1
    RED foreign-sha-last-hex API_RC,API_REASON,CLI_RC,CLI_REASON rc= 0 stdout=«КАРТА: 17/17 зелёный»  (Б-2)
  ```

  Обе причины вызова 1 краснят поимённо. Дефектный читатель отдаёт ложный допуск rc 0, а не ошибку среды. Результат совпадает с Rev232b (OLD-production 9, M2 1) и с Adv232b (4/4 мутанта).

## Блоки

Нет.

## Советы

Новых нет. Действуют С-1…С-5 Rev232b: OBJECT тот же, поэтому их состояние не изменилось. С-5 (ветки `RAZDELITELY` не прижаты клеткой) арбитр оставил советом, вывод тот же.

## Паразитная сложность (050)

Новых артефактов в предмете нет: OBJECT и дельта те же, что разобрал Rev232b (`stroki_lf` — ESSENTIAL; `RAZDELITELY` с двумя ветками — ACCIDENTAL-совет С-5; семья `registry-*` — ESSENTIAL; `foreign-sha-last-hex` со стабами st31–st33 — ESSENTIAL). Артефакт этого вызова — только раннер `tmp/rev232c/run.py`. Он одноразовый, лежит вне дерева (`tmp/` в `.gitignore:20`) и не коммитится.

## Не делалось

- done 232 не запускался.
- Публикация не разрешается: это вердикт реализации, а GitHub CI красный (п.(2)).
- push не делался.
