# Сдача 130 v2 — точный draft вне счётчика

База: 3808345834962160e4d288ceaaa521679e741462 (origin/main).
Предмет: R-1135 п.6; scripts/gitw_teg_130.sh и scripts/gitw не изменены.
Проверки выполняются в своей копии, TMPDIR — отдельный mktemp с удалением,
PYTHONDONTWRITEBYTECODE=1; shellcheck 0.11.0 задан check_v2.sh.
Две настоящие спецификации уже отвергаются текущим production: этот контроль
не объявляется красным до реализации. .md.bak и чужой NNN не совпадают с
исходным фильтром: сохранён прежний исход, не расширена область счётчика.
Клетка — адресная проверка эффекта существующего CLI, а не новый форматный
парсер: снятие инварианта и сужение области не разрешены, канон синтаксиса
не доказывает выбор файла. Связи мутаций с входами находятся в podmena.py.

## Двери

- Синтаксис · bash fixtures/workshop_project/teg_posle_teksta_130/check_v2.sh --syntax · 0 · 0
- Модель · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --model --seed 7 · 0 · 0
- Мутации · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --stabs --seed 7 · 0 · 0
- Каталог · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --catalog · 0 · 0
- Сохранение v1 · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --repo . --legacy --seed 7 · 0 · 0
- Production до v2 · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --repo . --seed 7 · 1 · 1
- Потолки · bash scripts/check_ceilings.sh . · 0 · 0
- Спецификация · bash scripts/check_spec_ready.sh . contracts/130-teg-posle-teksta.md · 0 · 0
- ПРОВОДКА грамматика · bash scripts/check_provodka.sh --grammar . contracts/130-teg-posle-teksta.md · 0 · 0
- Модель угроз · bash scripts/check_threat_model.sh . contracts/130-teg-posle-teksta.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/130-teg-posle-teksta.md · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh contracts/130-teg-posle-teksta.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: штатные двери формы перечислены выше; отдельная дверь листа check_sdacha --run · - · -
- К-02 · чисто · вход: R-1135 п.6 и task-130v2-architect.md; точная форма имени с k>=2, исходный фильтр прочих имён сохранён · - · -
- К-03 · чисто · вход: меняется только исключение счётчика 130/1; прежние клетки и отказ 071 остаются; frozen 273/274 не тронуты · - · -
- К-04 · чисто · вход: контракт 130 и его fixtures; production implementer, новых CI/реестров нет · - · -
- К-05 · чисто · вход: команды приёмки v2 имеют rc; production до/после различён явно · - · -
- К-06 · чисто · вход: неизвестная клетка даёт NOT_IMPLEMENTED rc2; ожидания новых случаев равны строго 0/1 с причиной и эффектом · - · -
- К-07 · чисто · вход: модель и production используют настоящие Git/Bash CLI и собственный bare-origin, без сети · - · -
- К-08 · чисто · вход: каждая новая мутация STUBS проверяется после честной модели на своём входе · - · -
- К-09 · чисто · вход: настоящий+draft, два настоящих, только draft, похожие имена, версии 0/1/2/12/02 · - · -
- К-10 · чисто · вход: точная строка причины с n=0/2, объект цели/main, локальный тег и удержание · - · -
- К-11 · чисто · вход: expected/count/tag_before/main_before в памяти раннера до hold/publish · - · -
- К-12 · чисто · вход: validate_std bash использует bash -n и pinned shellcheck; Git-объекты читает настоящий git · - · -
- К-13 · н/п · синтетические данные собственного Git-мира, секретных входов нет · - · -
- К-14 · чисто · вход: разрешённые эквиваленты v12/v02 и чужой номер/.md.bak, а также прежний честный publish остаются зелёными на модели · - · -
- К-15 · чисто · вход: --catalog считает CELLS/STABS из массивов кода; итог прогона считает реально исполненные клетки/мутации · - · -
- К-16 · чисто · вход: рисковая дверь публикации, доверенная Git-среда и остатки 130/1 сохранены · - · -
- К-17 · н/п · станционный гард без продуктовой модели 188 · - · -

## Дельта

Первая сдача v2 по слову владельца, не исправление открытого вердикта v2.
Старые исторические FAIL v1 завершены accept contracts-130-v1.md.

## Измерения этой пачки

check_v2.sh --batteries → rc 0 (68.61 с): seed 7 и 42, модель 60/60,
мутации 41/41; --legacy production 48/48 и мутации 29/29. Каталог:
CELLS 60, STABS 41 (до дельты: 48/29, независимо предъявлено legacy-прогонами).
Полный production → rc 1, 56/60: расходятся только c49/c51/c59/c60.
Неизвестная клетка → rc 2 NOT_IMPLEMENTED.
check_v2.sh --gates → rc 0 (104.98 с): pre_critic, ceilings, spec_ready,
provodka --grammar, threat_model, precision и полная provodka — каждый rc 0.
Первый syntax-прогон выявил прежнее неиспользуемое rc в модели; мёртвое
значение удалено, поведение sostav не менялось. Финальный syntax входит
в штатный прогон check_sdacha --run.

| Клетка | rc publish до v2 | rc publish после v2 (модель) | rc клетки до/после |
|---|---:|---:|---|
| c49-kontrakt-i-draft | 1 | 0 | 1/0 |
| c50-dva-kontrakta | 1 | 1 (n=2) | 0/0 |
| c51-tolko-draft | 0 | 1 (n=0) | 1/0 |
| c52-draft-bak | 0 | 0 | 0/0 |
| c53-draft-registr | 1 | 1 (n=2) | 0/0 |
| c54-draft-bez-versii | 1 | 1 (n=2) | 0/0 |
| c55-draftx | 1 | 1 (n=2) | 0/0 |
| c56-chuzhoj-draft | 0 | 0 | 0/0 |
| c57-draft-v1 | 1 | 1 (n=2) | 0/0 |
| c58-draft-v0 | 1 | 1 (n=2) | 0/0 |
| c59-draft-v12 | 1 | 0 | 1/0 |
| c60-draft-v02 | 1 | 0 | 1/0 |

После production implementer переводит строку «Production до v2» дверей на
ожидаемый rc 0; предметные ожидаемые исходы клеток при этом не меняются.

## Наблюдение процесса

Требование задания «все три класса красные до production» несовместимо с
сохранением прежнего отказа двух настоящих контрактов: production уже честен
на этом входе. Н-39 запрещает искусственно красить такой контроль. Также
.md.bak и чужой NNN не совпадают с исходным фильтром: считать их вторым
контрактом означало бы расширить область вопреки «остальные как прежде».
Отражены реальные исходы выше, не ложная краснота. Начальный HEAD ветки был
8f9897bcf, не заявленный свежий main; штатный ff-only довёл собственную ветку
до 380834583. HANDOFF старее дерева. Общий А-журнал не менялся: он вне зоны
этой wip-пачки и допускает запись только в main.

Самостоятельный check_v2.sh --sdacha → rc 0 (88.80 с):
«СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=0)».
Вложенные синтаксис, все двери формы, модель, мутации, legacy и ожидаемо
красный production исполнены с заявленными rc. Последняя запись — только
фиксация этого вывода, команд/ожиданий листа она не меняет.
