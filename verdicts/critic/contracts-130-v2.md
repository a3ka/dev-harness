accept
OBJECT=71471505538885513870e3e1c91fbc292fb81829
СУД: repo=dev-harness; предмет=130; фаза=контракт v2; роль=critic; вызов=2/2; сессия=Crit130v2b; модель-план=openai-codex/gpt-6.1-terra; модель-факт=openai-codex/gpt-6.1-terra; SHA=71471505538885513870e3e1c91fbc292fb81829; предыдущий=083d2fda8d2001a21ad9e05a684bca8e41ce0166

## Основание и граница повтора

Предыдущий FAIL — 083d2fda8d2001a21ad9e05a684bca8e41ce0166, копия 60078a54b7df646f9ebac64db3a8df3f1301bf9d. Проверены его блок К-03/К-07/К-08/К-09 и последствия исправления de0c2b2346b337a52ac77600c6de6806d957a792 → 71471505538885513870e3e1c91fbc292fb81829, не новый полный суд. Снятие: модель восстанавливает fallback и префикс вердикта; c61 различает все три адресные порчи, c64/c65 — приоритет корня, c66/c67 — blob и accept. Выбор `.harness/` до фильтрации при пустом корневом ls-tree и префикс вердикта совпадают с текущим production `scripts/gitw_teg_130.sh:78-94`. Ожидания c64/c65 заданы до hold/publish в `red_teg_posle_teksta_130.sh:444-515` в соответствии с этим выбором.

В обоих коммитах architect есть строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ R-1135 п.6; предмет — исключение точного draft из счётчика, иные читатели не меняются. Diff от предыдущего вердикта: контракт и пять файлов его fixtures; AGENTS.md, роли, реестр, план и production не изменены. Production до реализации намеренно красный; два настоящих контракта c50/c62 уже отвергаются и не объявлены красными.

ОСТАТОК: publish не доказывает сквозной done/ленд 273; другие читатели `lib_zones.sh`, `lib_fast_track.py`, `check_contract_frozen.sh`, `make_task.sh`, `lib_plan.sh`, `check_sdacha.sh`, `zamok_predmeta.sh` вне этой дельты; исход всей цепочки не измерен; К-02; ловец — консультант и reviewer интеграции (`contracts/130-teg-posle-teksta.md`, R-4).

## Карта классов

К-01: чисто — check_sdacha --run rc 0, двери 12, карта 17/17, дельта 4; двери формы ниже.
К-02: без изменений с вызова 1 — см. остаток.
К-03: чисто — проектный fallback и приоритет до фильтра, прямая проба и c61/c64/c65.
К-04: чисто — diff 083d2fda..OBJECT, зона architect в contracts/130-teg-posle-teksta.md.
К-05: без изменений с вызова 1 — критерий содержит команды и rc.
К-06: без изменений с вызова 1 — отдельный отказ среды не исследован.
К-07: чисто — прямая проектная проба model rc 0, c61 в полной модели сошлась.
К-08: чисто — s45/s46/s47 и соседняя мутация c65 пойманы.
К-09: чисто — c61–c67: проектный, смешанные раскладки, blob и вердикт.
К-10: чисто — c61–c67 сравнивают rc, полную причину и состояние цели/удержания.
К-11: чисто — ожидаемые rc, строка и объекты фиксируются до hold/publish; собственный bare origin.
К-12: без изменений с вызова 1 — новая каноническая схема не вводится.
К-13: без изменений с вызова 1 — секретные входы не заявлены.
К-14: чисто — модель c61 и c65 зелёные; соседняя порча c65 красная.
К-15: чисто — собственный подсчёт массивов 67 клеток и 48 стабов, каталог rc 0.
К-16: без изменений с вызова 1 — рисковый класс и граница гарда заявлены.
К-17: без изменений с вызова 1 — продуктовая модель 188 не предъявлена.

## Выполнено

`pre_judge.sh setup` rc 0, HEAD OBJECT, ветка wip/130/critic. `check_sdacha.sh . contracts/130-teg-posle-teksta.md --run` rc 0: `СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=4)`. Отдельно `check_ceilings.sh .`, `check_spec_ready.sh . contracts/130-teg-posle-teksta.md`, `check_provodka.sh --grammar . contracts/130-teg-posle-teksta.md`, `check_threat_model.sh . contracts/130-teg-posle-teksta.md`, `check_precision_gate.sh . contracts/130-teg-posle-teksta.md` — каждый rc 0. `B --catalog` rc 0; собственный Python-подсчёт CELLS и STUBS: 67 и 48. Здесь B — `bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh`.

`B --model --seed 7` rc 0: 67/67; `B --stabs --seed 7` rc 0: 48/48; `B --repo . --seed 7` rc 1: 60/67, расхождения только c49/c51/c59/c60/c61/c63/c65. Для c49/c59/c60/c61 — прежний счётчик n=2; для c51/c63/c65 — прежний счётчик допускает единственный draft. c50/c62 сошлись. Legacy и seed 42 входят в сдаточный лист, повторённый выше.

Прямая проба `PYTHONDONTWRITEBYTECODE=1 python3 tmp/j/probe130v2.py` rc 0: настоящий Git-коммит с `.harness/contracts/273-real.md`, `273-v2-draft.md`, `.harness/verdicts/critic/contracts-273-v1.md` (accept), без корневого contracts; вызов действительной функции judge_tag. Сырой вывод:
```
model rc 0 stderr: 
production rc 1 stderr: gitw ТЕГ-ОТКАЗ: frozen/contracts/273/1: текст не в main цели: под тегом файлов contracts/273-*.md: 2 (нужен ровно один)
```

`B --stabs --cell c61-proekt-kontrakt-i-draft --seed 7` rc 0, сырой вывод:
```
СТАБ s45-bez-proektnogo-fallback (клетка c61-proekt-kontrakt-i-draft): ПОЙМАН — publish rc=1, ожидался 0; stderr: gitw ТЕГ-ОТКАЗ: frozen/contracts/244/1: текст не в main цели: под тегом файлов contracts/244-*.md: 0 (нужен ровно один)
СТАБ s46-bez-prefiksa-verdikta (клетка c61-proekt-kontrakt-i-draft): ПОЙМАН — publish rc=1, ожидался 0; stderr: gitw ТЕГ-ОТКАЗ: frozen/contracts/244/1: вердикт критика не в main цели: verdicts/critic/contracts-244-v1.md в main цели eab87260093d: нет (нужно accept)
СТАБ s47-proektnyj-draft-schitaetsya (клетка c61-proekt-kontrakt-i-draft): ПОЙМАН — publish rc=1, ожидался 0; stderr: gitw ТЕГ-ОТКАЗ: frozen/contracts/244/1: текст не в main цели: под тегом файлов contracts/244-*.md: 2 (нужен ровно один)
ИТОГ 130 (стабы): стабов 3, поймано 3, непойманных 0 (seed 7)
```

Соседняя собственная мутация в scratch: существующую проверку пустоты корня в модели заменил на `if [ -z "$names" ] || [[ "$names" =~ ^${dir}/${nnn}-v0*2-draft[.]md$ ]]; then`, то есть разрешил fallback также при одном корневом draft. `B --model --cell c65-koren-draft-proekt-kontrakt --seed 7` rc 0; `B --repo tmp/j/neighbor130 --cell c65-koren-draft-proekt-kontrakt --seed 7` rc 1. Сырой вывод:
```
КЛЕТКА c65-koren-draft-proekt-kontrakt: СОШЛОСЬ
ИТОГ 130 (модель): клеток 1, сошлось 1, расхождений 0 (seed 7, NNN 244, v 1)
КЛЕТКА c65-koren-draft-proekt-kontrakt: РАСХОЖДЕНИЕ — publish rc=0, ожидался 1; stderr: To /tmp/tmp.ztfXphCFO6/teg130.3M7DRS/c65-koren-draft-proekt-kontrakt.7409/b.git
 * [new tag]         frozen/contracts/244/1 -> frozen/contracts/244/1
ИТОГ 130 (продукт): клеток 1, сошлось 0, расхождений 1 (seed 7, NNN 244, v 1)
```

Будущие refs: в scratch-копии раннера c61 до hold/publish в bare origin добавлены `frozen/contracts/244/99` и чужой `frozen/contracts/999/99`, указывающие на тот же main; сравнение с запуском без них (`INJECT_FUTURE=0/1 bash tmp/j/futureworld/fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --model --cell c61-proekt-kontrakt-i-draft --seed 7`), каждый rc 0. Ожидание исходного объекта сохранено до субъекта. Сырой вывод (пути разных одноразовых миров закономерно различаются):
```
SUBJECT rc=0 stdout=[] stderr=[To /tmp/tmp.m30TIX9SLN/tmp.pJ5Xtu1lhQ/tmp.05qLI9h8uL/tmp.Trs1BeZP4U/teg130.FdXGAH/c61-proekt-kontrakt-i-draft.7409/b.git
 * [new tag]         frozen/contracts/244/1 -> frozen/contracts/244/1] target=original hold=absent
КЛЕТКА c61-proekt-kontrakt-i-draft: СОШЛОСЬ
ИТОГ 130 (модель): клеток 1, сошлось 1, расхождений 0 (seed 7, NNN 244, v 1)
SUBJECT rc=0 stdout=[] stderr=[To /tmp/tmp.m30TIX9SLN/tmp.pJ5Xtu1lhQ/tmp.05qLI9h8uL/tmp.Trs1BeZP4U/teg130.FCmXxa/c61-proekt-kontrakt-i-draft.7409/b.git
 * [new tag]         frozen/contracts/244/1 -> frozen/contracts/244/1] target=original hold=absent
КЛЕТКА c61-proekt-kontrakt-i-draft: СОШЛОСЬ
ИТОГ 130 (модель): клеток 1, сошлось 1, расхождений 0 (seed 7, NNN 244, v 1)
```
Отдельная прямая проба `python3 tmp/j/future130.py` rc 0, до и после двух локальных будущих refs judge_tag вернул 0, stdout/stderr пусты, HEAD не изменился. В модели этой батареи нет снимка creatordate, поэтому сосед на равенство даты неприменим. Ошибочная первая команда с опечаткой в пути второй копии вернула rc 127; приведён корректный повтор.

`git fetch --no-tags origin main` rc 0. Запрошенный fetch тега rc 1: локальный одноимённый lightweight ref отличался от аннотированного объекта origin; без перезаписи локального ref аннотированный объект получен в `refs/critic/130/frozen-v1`, оба peel в d21816fc33bd76c8a90b37e681d0045547544ca4. Живой стенд не трогался.

Модельный след `bash scripts/models_actual.sh --tsv --bind --session Crit130v2b` rc 0, полностью:
```
critic	openai-codex/gpt-6.1-terra	allowed	Crit130v2b	71471505538885513870e3e1c91fbc292fb81829
critic	openai-codex/gpt-6.1-terra	allowed	Crit130v2b	71471505538885513870e3e1c91fbc292fb81829
```

Не проверено: полноценный живой done/ленд 273; реализация v2 ещё не выполнена. Суд ограничен предъявленным OBJECT и указанной дельтой.
