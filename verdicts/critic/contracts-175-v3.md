FAIL
OBJECT=53e8208fad46fccfc8ff21dde95c8c9ff273505b

СУД: repo=dev-harness; предмет=175; фаза=контракт v+1 (v3: строка потока «бэкенд» в табло определяется живым журналом сессии проекта; слово владельца V-0090 через консультанта m3717; правка автора по вердикту первого вызова: блок К-05 и совет «возраст простоя»); роль=critic; вызов=2/3 по v+1 (предмет заведён до 2026-10-24: прежний порядок «три круга по предмету с созывом арбитра»; нумерация относится к версии v3; первый вызов Crit175e — FAIL f8689ba2f на OBJECT 1e0e11496); модель-план=openai-codex/gpt-6.1-terra (назначение реестра critic); сессия=Crit175f; модель-факт=openai-codex/gpt-6.1-terra (по назначению реестра critic; подтверждается трассой models_actual --bind --session Crit175f — сверка ведущей сессии после старта); SHA=53e8208fad46fccfc8ff21dde95c8c9ff273505b; предыдущий=critic FAIL verdicts/critic/contracts-175-v3.md f8689ba2f (Crit175e); исключение=нет. Независимость (роли): автор правки — Architect175g (architect, openai-codex/gpt-6.1-sol), первоначальный автор — Architect175d; судья — роль critic; fallback не объявлен; совпадение модели отказа не даёт (контракт 166). Дальше (класс обычный): ТЫ → freeze 175/3 → production уже в 234 (implementer README — зона implementer) → reviewer.

Сверка: `bash scripts/models_actual.sh --tsv --bind --session Crit175f` rc 0: critic, openai-codex/gpt-6.1-terra, allowed, Crit175f, OBJECT (две одинаковые строки). Запись HANDOFF совпадает. Это scoped-повтор: атакованы новый документный предикат, закрытие прежнего К-05 и изменённый оракул возраста; прочие поверхности не исследованы заново.

## Находки

БЛОКИРУЕТ contracts/175-tablo-bez-demo.md:46–53 — повторный обход обязательства доказать описание свойств в README: новый предикат считает строки в HTML-комментарии видимым описанием, хотя читатель README их не видит.
ОБХОД: в указанном разделе README вместо описания поместить четыре строки канона между `<!--` и `-->`. Все четыре `check_readme.py --property ...` возвращают rc 0, хотя отображаемое описание всех четырёх свойств отсутствует. Источник входа — поддерживаемый Markdown README, механизм — введённый дельтой подсчёт точных строк без учёта HTML-комментариев (`check_readme.py:16–22`). Закрывающее свойство: различать доступное читателю описание и скрытые строки, сохраняя честную запись.
ПРОИСХОЖДЕНИЕ: узкое-закрытие
КЛАСС: К-05

Арбитр: созвать по повтору причины К-05, предмет спора — различающее доказательство документации против имитации скрытыми строками.

Ранее названный остаток возраста простоя закрыт для проверенных мутаций: точные ожидания и адресные стабы в `probe.py:237–240,363–369,692–703`, результаты ниже. База README законно даёт четыре красных: её правка в зоне implementer; честная копия с каноном зелёная. Таблица соответствует содержанию канона, но не гарантирует отображение содержимого читателю.

## Карта классов

К-01: чисто — `check_sdacha.sh . contracts/175-tablo-bez-demo.md --run` rc 0, 9 дверей; spec и grammar отдельно rc 0.
К-02: чисто — без изменений с вызова 1; вход V-0090 и предыдущее решение Crit175e.
К-03: чисто — без изменений с вызова 1; вход frozen/234/2 и СОВМЕСТИМОСТЬ.
К-04: чисто — `git diff --name-only 1e0e11496 53e8208fad46fccfc8ff21dde95c8c9ff273505b`: контракт и шесть файлов fixtures, все в зоне architect.
К-05: блок — скрытые канонические строки.
К-06: чисто — вход test_readme.py: отсутствие файла rc 2, контроль 33/33; в прошлой карте субъект отсутствует с rc 2.
К-07: чисто — `--repo .` rc 0 53/53; `--repo <scratch main>` rc 1 0/53; честный README с каноном четыре rc 0.
К-08: чисто — `--stabs` rc 0 57 caught; пять независимых мутаций возраста rc 1.
К-09: чисто — вход двух новых миров `back_idle_latest`, `back_idle_foreign`, `probe.py:237–240`.
К-10: чисто — вход `probe.py:363–369,541–549`, точная строка возраста; документный обход отнесён к К-05.
К-11: чисто — вход `probe.py:363–369`, ожидание события до запуска субъекта; канон загружается до README.
К-12: чисто — без изменений с вызова 1; вход грамматика строк табло и JSON-канон.
К-13: н/п — секреты и их вывод не предмет.
К-14: чисто — `--model` rc 0, четыре контроля по 53/53; честный README с каноном четыре rc 0.
К-15: чисто — `--repo .`, `--model`, `--stabs`, `test_readme.py`: 53/53, 4×53, 57/57, 33/33.
К-16: чисто — без изменений с вызова 1; вход contracts/175-tablo-bez-demo.md:4, модель угроз и ловцы.
К-17: н/п — продуктовая модель 188 для станции не объявлена; новых writers/consumes нет.

## Свидетельство атак

`bash scripts/check_sdacha.sh . contracts/175-tablo-bez-demo.md --run` rc 0, сырой вывод `СДАЧА: лист зелёный (двери=9 карта=17/17 дельта=1)`. Отдельно `bash scripts/check_spec_ready.sh . contracts/175-tablo-bez-demo.md && bash scripts/check_provodka.sh --grammar . contracts/175-tablo-bez-demo.md` rc 0, `OK`. `python3 fixtures/workshop_project/tablo_demo_175/test_readme.py` rc 0, `175 README_CASES cells=33 matched=33`.

README-атаки: настоящий `check_readme.py --property <flows|source|absent|pr> --readme <scratch>` вызван для каждого свойства на копии production README с заменённым разделом; scratch внутри копии. Сырой итог для каждого свойства (порядок flows, source, absent, pr):

```
base:    rc 1 CANON_MISMATCH; rc 1 CANON_MISMATCH; rc 1 CANON_MISMATCH; rc 1 CANON_MISMATCH
honest:  rc 0 ok; rc 0 ok; rc 0 ok; rc 0 ok
literal: rc 1 CANON_MISMATCH; rc 1 CANON_MISMATCH; rc 1 CANON_MISMATCH; rc 1 CANON_MISMATCH
hidden:  rc 0 ok; rc 0 ok; rc 0 ok; rc 0 ok
```

Дополнительно на синтетическом README: канон в чужом разделе — все rc 1; дубликат flows — flows rc 1, остальные rc 0; только flows — flows rc 0, остальные rc 1; раздел переименован — все rc 1. Контроль честной записи: все rc 0. `hidden` — сохранённый настоящий README с заменой всего целевого раздела на заголовок и четыре строки канона внутри HTML-комментария; прочие разделы не содержат этого описания.

Батарея: `bash fixtures/workshop_project/tablo_demo_175/red_tablo_demo_175.sh --repo .` rc 0, `175 WORLDS cells=53 green=53 red=0`. Тот же вызов на scratch с `git show origin/main:ops/server/user/orch-tablo` rc 1, `175 WORLDS cells=53 green=0 red=53`; `back_bez_sessii KRASNO`, субъект rc 0, stderr пуст, напечатана старая постоянная строка. `--model` rc 0: `175 CONTROL ctl-glob 53/53 ok`, аналогично ctl-fullpath, ctl-find, ctl-walk. `--stabs` rc 0: `175 STABS 57 caught=57`. Diff model.py/probe.py прочитан целиком: прежние миры не удалены, общий regex возраста заменён точным ожиданием; добавлены два мира и пять стабов. Связь конкретного стаба и мира проверена по коду, а не по прозе.

Мутации на отдельных scratch-копиях production OBJECT, по очереди та же команда `red_tablo_demo_175.sh --repo <scratch>`; менялись существующие операции, не дополнительные фильтры:

```
idle = '0 мин'                                             rc 1  175 WORLDS cells=53 green=14 red=39
минуты вверх вместо mins(last[s])                           rc 1  175 WORLDS cells=53 green=51 red=2
mins(max(last.values())) вместо mins(last[s])               rc 1  175 WORLDS cells=53 green=52 red=1
idle = f'больше {WINDOW} мин'                               rc 1  175 WORLDS cells=53 green=51 red=2
min(last.get(s, ts_n[0]), min(ts_n)) вместо max/max         rc 1  175 WORLDS cells=53 green=52 red=1
```

Сырые различающие наблюдения: `back_idle_latest KRASNO` с `6 мин` вместо 5 при округлении вверх, `10 мин` вместо 5 при старшем событии, `больше 20 мин` вместо 5 при безусловном больше; `back_idle_foreign KRASNO` с `1 мин` вместо 10 при чужом событии; `back_bez_sessii KRASNO` с `0 мин` вместо `больше 20 мин`. Во всех перечисленных случаях субъект rc 0, stderr пуст.

Не проверялись живая сеть GitHub, CI, freeze, прямой живой запуск табло и одновременная работа станции с внешним ведущим; последнее названо в НЕ ЗАЩИЩАЕТ с ловцом. Теги будущего не атакованы повторно: закреплённый модельный источник не менялся в дельте.
