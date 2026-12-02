FAIL
OBJECT=1e0e1149656b938c4fc3a9051cbaffba496be9cc

СУД: repo=dev-harness; предмет=175; фаза=контракт v+1 (v3: строка потока «бэкенд» в табло определяется живым журналом сессии проекта; слово владельца V-0090 через консультанта m3717; строгое правило заменяет переходные допуски миграции оракула R-0406); роль=critic; вызов=1/3 по v+1 (предмет заведён до 2026-10-24: прежний порядок «три круга по предмету с созывом арбитра»; нумерация относится к версии v3; прежние круги — по frozen/contracts/175/1 и 175/2); модель-план=openai-codex/gpt-6.1-terra (назначение реестра critic); сессия=Crit175e; модель-факт=openai-codex/gpt-6.1-terra (по назначению реестра critic; подтверждается трассой models_actual --bind --session Crit175e — сверка ведущей сессии после старта); SHA=1e0e1149656b938c4fc3a9051cbaffba496be9cc; предыдущий=нет (первый круг по v3); исключение=нет. Независимость (роли): автор — Architect175d (architect, openai-codex/gpt-6.1-sol; прежний запуск Architect175c-2 оборван провайдером без правок); судья — роль critic; fallback не объявлен; совпадение модели отказа не даёт (контракт 166). Дальше (класс обычный): ТЫ → freeze 175/3 → production уже в 234 (implementer не требуется) → reviewer.

Сверка: `bash scripts/models_actual.sh --tsv --bind --session Crit175e` rc 0: critic, openai-codex/gpt-6.1-terra, allowed, Crit175e, OBJECT (выведено дважды). HANDOFF-S2:372 совпадает. Автор — другая сессия; по трассе fallback не наблюдался.

## Находки

БЛОКИРУЕТ contracts/175-tablo-bez-demo.md:44 — документация обещает описание ОБОИХ потоков, их живого источника, отсутствия ведущего и PR, но единственная названная для неё команда проверяет только один литерал mob; это противоречит AGENTS.md:133–136 (готовность кодовой задачи доказывается различающей командой) и обязательному вопросу К-05.
ОБХОД: оставить в `ops/server/README.md` лишь строку `ведёт сессия проекта Complior-mob`, удалив описание бэкенда и остальных обещанных свойств. Указанный `grep -cF` возвращает 0 и 1, но требуемого описания нет; прочие команды батареи README не читают. Нужно исполняемое доказательство всего названного свойства, не обязательная конкретная реализация проверки.
КЛАСС: К-05

СОВЕТ contracts/175-tablo-bez-demo.md:21,35,41 — ОСТАТОК в очередь architect, ловец reviewer: батарея не различает неверный возраст простоя. При `judges.policy=station`, `testFinding=residual` (harness.project.json:11, config/judges-policy.json:10) это замечание к тесту при честном production, не блок. На production базы существующая операция `idle = f'{mins(last[s])} мин' if s in last else f'больше {WINDOW} мин'` заменена на `idle = '0 мин'`; на существующем мире `back_bez_sessii` нет событий станции, окно 20, честный вывод содержит `больше 20 мин`, мутант выводит `0 мин`, но батарея принимает 51/51. Вход — штатный уже имеющийся мир, механизм — замена существующего вычисления; оракул probe.py:258–261 и 516–525 допускает любое число. Проверять значение возраста против замороженного мира, включая отсутствие событий и реальное последнее событие; адресную мутацию добавить в стабы. Это не утверждение о дефекте честного production.

## Карта классов

К-01: чисто — `bash scripts/check_sdacha.sh . contracts/175-tablo-bez-demo.md --run` rc 0; `check_spec_ready` и `check_provodka --grammar` rc 0.
К-02: чисто — вход V-0090 в задании и коммите OBJECT; diff frozen/175/2 против OBJECT.
К-03: чисто — вход frozen/234/2 §Предмет 2 и подпачка B; источник остаётся профильным, v3 не предписывает зашитый путь в коде.
К-04: чисто — diff зон frozen/175/2; зона architect прежняя; `check_sdacha --run` исполнил precision rc 0.
К-05: блок — документация без различающей команды.
К-06: чисто — вход probe.py:709–717: отсутствующий субъект SUBJECT_ABSENT rc 2; предметные стабы в основном с rc субъекта 0.
К-07: чисто — `--repo .` rc 0, 51/51; `--repo .scratch175/main` rc 1, 0/51.
К-08: чисто — `--stabs` rc 0, 52 caught; остаток неточной проверки возраста простоя назван выше по политике residual.
К-09: чисто — вход BACK_WORLDS probe.py:209–230 и мутации поиска, границ и независимости ниже; нет утверждения о покрытии одновременной работы станции (явный остаток контракта).
К-10: чисто — вход probe.py:487–535 и атаки точной строки/счёта; остаток возраста простоя назван выше.
К-11: чисто — вход probe.py:325–343, ожидания до exec и синтетический профиль.
К-12: чисто — вход probe.py:258–271 и 487–535, существующая текстовая грамматика табло.
К-13: н/п — секреты и их вывод не предмет.
К-14: чисто — `--model` rc 0, четыре формы поиска по 51 миру.
К-15: чисто — `--repo .`, `--model`, `--stabs` rc 0: 51, 204, 52; вход исходной базы 15+11+6 и дельта 19 миров.
К-16: чисто — вход contracts/175-tablo-bez-demo.md:4,59–68: обычный риск; границы и ловцы названы.
К-17: н/п — продуктовая модель 188 для станции не объявлена, новых writers/consumes не вводится.

## Свидетельство атак

`bash scripts/check_sdacha.sh . contracts/175-tablo-bez-demo.md --run`: rc 0, сырой вывод `СДАЧА: лист зелёный (двери=8 карта=17/17 дельта=0)`. Отдельно `bash scripts/check_spec_ready.sh . contracts/175-tablo-bez-demo.md && bash scripts/check_provodka.sh --grammar . contracts/175-tablo-bez-demo.md`: rc 0, `OK`. Отдельно батарея `--repo .`: rc 0, `175 WORLDS cells=51 green=51 red=0`; `--model`: rc 0, четыре строки `175 CONTROL ctl-{glob,fullpath,find,walk} 51/51 ok`; `--stabs`: rc 0, `175 STABS 52 caught=52` (13 demo, 17 mob, 22 back). Стаб `pustoj_zhivoj` пойман исключением субъекта rc 2, а не предметным выводом; это унаследовано и не скрывается.

Мутации выполнены на отдельно извлечённой копии `ops/server/user/orch-tablo` из `83e2271b6` внутри scratch копии; `main` извлечён из локального `origin/main`, не из живого origin. Команда каждой атаки: `bash fixtures/workshop_project/tablo_demo_175/red_tablo_demo_175.sh --repo .scratch175/<имя>`. Ниже сырые итоги `175 WORLDS` и rc этой команды; замены относятся к существующим операциям production, не добавляют фильтр значений:

| имя | замена | cells green red; rc | различающий мир |
|---|---|---|---|
| main | неизменённый origin/main | 51 0 51; 1 | back_bez_sessii |
| base | неизменённая база 234 | 51 51 0; 0 | все |
| always | `proj_vedet=True` для back | 51 14 37; 1 | back_bez_sessii |
| never | `proj_vedet=False` для back | 51 37 14; 1 | back_session_zel_pr |
| foreign | back читает `project_journal_mtime('mob')` | 51 26 25; 1 | back_tolko_mob |
| prefix | удалить `short_repo` | 51 26 25; 1 | back_session_zel_pr |
| direct | sessions back `[:1]` | 51 50 1; 1 | back_tolko_vlozhennyj_zhurnal |
| nested | sessions back `[1:]` | 51 48 3; 1 | back_tolko_prjamoj_zhurnal |
| strict | `>=` заменить `>` | 51 49 2; 1 | back_granica_okna |
| wide | увеличить окно на 90 секунд | 51 49 2; 1 | back_za_granicej_okna |
| ceil | `// 60` заменить на потолок `-int(-delta // 60)` | 51 49 2; 1 | back_granica_minuty |
| count | увеличить `stoit` в ветви `elif proj_vedet` | 51 26 25; 1 | back_session_zel_pr |
| idle | вычисление `idle` заменить на `'0 мин'` | 51 51 0; 0 | зелёный обход, см. остаток |

Пример сырого вывода main: `175 demo_branch KRASNO ... back=['  бэкенд: ведёт сессия проекта Complior-back — станция его предметы НЕ исполняет'] ... err='' rc=0`; `175 WORLDS cells=51 green=0 red=51`. Пример сырого вывода idle: `175 back_bez_sessii ok rc=0`, `175 WORLDS cells=51 green=51 red=0`, rc 0. `git grep -n -a -E 'LEGACY_BACK_FACT|allowed_back|не обязательн' OBJECT -- fixtures/workshop_project/tablo_demo_175/` rc 1 без совпадений; `BACK_PRINT` оставлен только как намеренно обманный стаб.

Настоящий Git: в одноразовом локальном `git clone --shared` на OBJECT дважды запущен `bash fixtures/workshop_project/tablo_demo_175/red_tablo_demo_175.sh --model`, между запусками созданы annotated-теги `frozen/contracts/175/9999`, `frozen/contracts/998/9999` с датой 2040-01-01 и ref `refs/remotes/origin/wip/999/future`. Сырой итог: `before rc 0 after rc 0 stdout_equal True stderr_equal True`; четыре `175 CONTROL ... 51/51 ok`, stderr `''`. Оракул model.py закреплён на Git blob `24cc7ea9c`, не на выбираемом по дате теге; граничный сосед равной creatordate здесь не применим к такому способу выбора.

Не проверялись живая сеть GitHub, CI, freeze, прямой живой запуск табло и одновременная работа станции с внешним ведущим; последнее названо в НЕ ЗАЩИЩАЕТ с ловцом. Архитектурная модель 188 для станции не объявлена.
