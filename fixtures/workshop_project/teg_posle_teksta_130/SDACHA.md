# Сдача 130 v2 — точный draft и проектный fallback

База своей копии: d6d67eb96438a29330de040af55555eb391969dc.
Предыдущая пачка aca759537b98ee17264645b96b9ae58676c44856 перенесена
в свою ветку коммитом 81ae97b12; ниже — адресная правка её FAIL.
Предмет: R-1135 п.6; правка листа поверх production 4d73554fe20902b0f7dfa9a9fe1ad572078f99d7.
scripts/gitw_teg_130.sh, scripts/gitw и замороженный контракт в этой пачке не меняются.
Проверки выполняются соло, при load1 < 24, TMPDIR — отдельный mktemp
с удалением; PYTHONDONTWRITEBYTECODE=1, shellcheck 0.11.0 задан check_v2.sh.
Две настоящие спецификации уже отвергаются текущим production: этот контроль
не объявляется красным. .md.bak и чужой NNN не совпадают с исходным фильтром.

## Двери

- Синтаксис · bash fixtures/workshop_project/teg_posle_teksta_130/check_v2.sh --syntax · 0 · 0
- Модель · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --model --seed 7 · 0 · 0
- Мутации · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --stabs --seed 7 · 0 · 0
- Каталог · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --catalog · 0 · 0
- Сохранение v1 · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --repo . --legacy --seed 7 · 0 · 0
- Production после v2 · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --repo . --seed 7 · 0 · 0
- Потолки · bash scripts/check_ceilings.sh . · 0 · 0
- Спецификация · bash scripts/check_spec_ready.sh . contracts/130-teg-posle-teksta.md · 0 · 0
- ПРОВОДКА грамматика · bash scripts/check_provodka.sh --grammar . contracts/130-teg-posle-teksta.md · 0 · 0
- Модель угроз · bash scripts/check_threat_model.sh . contracts/130-teg-posle-teksta.md · 0 · 0
- Precision · bash scripts/check_precision_gate.sh . contracts/130-teg-posle-teksta.md · 0 · 0
- Pre-critic · bash scripts/pre_critic.sh contracts/130-teg-posle-teksta.md · 0 · 0

## Карта классов

- К-01 · чисто · вход: штатные двери формы выше; отдельная дверь листа check_sdacha --run · - · -
- К-02 · чисто · вход: R-1135 п.6, task-130v2-fix.md; точная форма k>=2, область не расширена · - · -
- К-03 · чисто · вход: fallback до фильтрации, непустой корень приоритетен, проектный префикс текста и вердикта сохранён · - · -
- К-04 · чисто · вход: только контракт 130 и его fixtures; production implementer, новых CI/реестров нет · - · -
- К-05 · чисто · вход: команды приёмки имеют rc; production до/после различён явно · - · -
- К-06 · чисто · вход: неизвестная клетка даёт NOT_IMPLEMENTED rc2; ожидания новых случаев равны 0/1 с причиной и эффектом · - · -
- К-07 · чисто · вход: модель проходит проектную раскладку через настоящий Git/Bash CLI с собственным bare-origin · - · -
- К-08 · чисто · вход: удалённый fallback и соседние порчи префикса, выбора раскладки, blob/accept различаются после честного контроля · - · -
- К-09 · чисто · вход: корень и проект, настоящий+draft, два настоящих, только draft, обе смешанные раскладки · - · -
- К-10 · чисто · вход: полная строка причины с n=0/2 либо проектным путём и blob/вердиктом; объект цели/main/удержание · - · -
- К-11 · чисто · вход: expected/expected_line/tag_before/main_before в памяти до hold/publish · - · -
- К-12 · чисто · вход: validate_std bash — bash -n и pinned shellcheck; Git-объекты читает настоящий git · - · -
- К-13 · н/п · вход: синтетические данные собственного Git-мира, секретных входов нет · - · -
- К-14 · чисто · вход: честные v12/v02, чужой NNN/.md.bak, проектный publish и корневой при проектном draft зелены на модели · - · -
- К-15 · чисто · вход: --catalog считает CELLS/STABS из массивов кода; итог считает реально исполненное · - · -
- К-16 · чисто · вход: рисковая дверь публикации, доверенная Git-среда и остатки 130/1 сохранены · - · -
- К-17 · н/п · вход: станционный гард без продуктовой модели 188 · - · -

## Дельта

Источник: закоммиченный 7b69c1748, wip/130/critic:verdicts/critic/contracts-130-v2.md,
OBJECT aca759537b98ee17264645b96b9ae58676c44856, вызов 1.
Вердикт прочитан целиком; отдельного файла v2 в HEAD своей копии нет,
чужой судейский путь из architect-зоны не создаётся.

- К-03 · клетка · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --model --seed 7 · 0 · 0
- К-07 · клетка · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --model --seed 42 · 0 · 0
- К-08 · клетка · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --stabs --seed 7 · 0 · 0
- К-09 · клетка · bash fixtures/workshop_project/teg_posle_teksta_130/red_teg_posle_teksta_130.sh --stabs --seed 42 · 0 · 0

## Обоснование и адресное доказательство

Снятие обещания и граница непригодны: проектный fallback — существующее
frozen-обязательство, не разрешённое сужение. Канон синтаксиса не доказывает
выбор файла; модель восстановила существующий алгоритм production,
а клетки предъявляют эффект настоящего CLI. Нового парсера формата нет.
Порча критика и соседняя порча префикса различимы на том же конформном входе;
точные привязки стабов к клеткам заданы только в podmena.py.

К-03: восстановлен поиск .harness/ при пустом исходном ls-tree, до draft-фильтра,
и префикс вердиктов. Обе смешанные раскладки проверяют границу приоритета.
К-07: c61 воспроизводит проектный контрпример критика через полный hold/publish.
До правки модели, --model --cell c61-proekt-kontrakt-i-draft --seed 7 → rc 1:
publish rc=1, n=0. После правки тот же вход в полном --model → publish rc=0,
клетка rc=0; исходный объект опубликован, удержание снято.
К-08: удаление fallback стало адресной мутацией; отдельно различаются
потеря префикса вердикта и неработающее проектное исключение draft.
К-09: проектные n=2/n=0, приоритет корня, неизменность blob и accept предъявлены
соседними входами; все прежние клетки сохранены. Для изменённой сверки полной
строки есть честные отказные контроли n=0/n=2, blob и отсутствующий вердикт;
пропуск проектного blob/accept красит соответствующий негативный контроль.

## Исторические измерения до production v2

check_v2.sh --batteries → rc 0 (97.51 с): seed 7 и 42, модель 67/67,
мутации 48/48; --legacy production 48/48 и мутации 29/29.
Каталог: CELLS 67, STABS 48; до исправительного круга — 60/41
(каталог предыдущей сдачи и вердикт критика); историческое v1 — 48/29.
Production до v2 на 6b16e2877c6f8561c67a379e53cbc8fbae6c8bd1 → rc 1:
клеток 67, сошлось 60, расхождений 7 — только c49/c51/c59/c60/c61/c63/c65.
Повторено при правке листа в одноразовом --no-hardlinks клоне этого снимка.
Два настоящих (c50/c62), приоритет корня (c64), проектные blob/вердикт
(c66/c67) уже сходятся до production v2 и не объявляются красными.
Неизвестная клетка → rc 2 NOT_IMPLEMENTED.

| Клетка | rc publish до v2 | rc publish модели | rc клетки до/после |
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
| c61-proekt-kontrakt-i-draft | 1 (n=2) | 0 | 1/0 |
| c62-proekt-dva-kontrakta | 1 | 1 (n=2) | 0/0 |
| c63-proekt-tolko-draft | 0 | 1 (n=0) | 1/0 |
| c64-koren-kontrakt-proekt-draft | 0 | 0 | 0/0 |
| c65-koren-draft-proekt-kontrakt | 0 | 1 (n=0) | 1/0 |
| c66-proekt-staryj-blob | 1 | 1 (blob) | 0/0 |
| c67-proekt-bez-verdikta | 1 | 1 (вердикт) | 0/0 |

После production строка «Production после v2» дверей и полный production
в check_v2.sh --batteries ожидают rc 0; предметные исходы клеток не меняются.

## Остаток за границей решения владельца

Зелёный publish не гарантирует done/ленд мобового 273. lib_zones.sh:465–477,600–603
и lib_fast_track.py:543–566 также читают NNN-*.md; check_contract_frozen.sh,
make_task.sh, lib_plan.sh:407–412, check_sdacha.sh:143–145, zamok_predmeta.sh —
другие читатели вне R-1135 п.6. Их исходы в живой цепочке здесь не измерены;
ловец — консультант, не расширение текущей пачки.

## Наблюдение процесса

Первая модель воспроизвела узкую дельту, но потеряла уже существующий
проектный путь. Контроль без этой раскладки был ложной гарантией сохранения
frozen-обязательств. В этом исправлении закрыто конформным проектным входом,
адресной мутацией критика и соседями границы выбора раскладки.
Общий А-журнал не менялся: он вне зоны этой wip-пачки и допускает запись только
в main. Также после удаления отдельного TMPDIR его экспорт остался в оболочке:
первый check_v2 отказал mktemp; env -u TMPDIR перед check_v2 восстановил
штатное создание временного корня. Это не подмена предметной проверки.

## Исторические результаты дверей до production v2

Последовательный прогон check_v2.sh --syntax, --gates, --sdacha → каждый rc 0
(суммарно 456.59 с). bash -n/shellcheck прошли на раннере, модели и check_v2.
pre_critic, ceilings, spec_ready, provodka --grammar, threat_model, precision
и полная provodka → каждый rc 0. check_sdacha --run:
«СДАЧА: лист зелёный (двери=12 карта=17/17 дельта=4)».
Эта запись фиксирует полученный вывод, машинные команды/ожидания листа
после прогона не менялись.

## Измерения после production v2

База production: 4d73554fe20902b0f7dfa9a9fe1ad572078f99d7.
check_v2.sh --batteries → rc 0 (84.40 с), CHECK_V2 mismatches 0:
--repo . --seed 7 — 67/67; --model seed 7 и 42 — 67/67;
--stabs seed 7 и 42 — 48/48; --catalog — CELLS 67, STABS 48;
--legacy production — 48/48, --stabs --legacy — 29/29.
Неизвестная клетка дала ожидаемый rc 2 NOT_IMPLEMENTED.
check_v2.sh --syntax → rc 0: стандартные bash -n/shellcheck для раннера,
модели и check_v2.sh. Все остальные двери --gates, кроме pre_critic,
выполнены последовательно отдельными командами с rc 0: ceilings,
spec_ready, provodka --grammar, threat_model, precision, полная provodka.

NOT_RUN: pre_critic, полный --gates, check_sdacha --run и --sdacha:
Pre-critic остаётся исполняемой дверью листа; её полный прогон поручен
оркестратору, а запуск check_sdacha --run также вызывает эту дверь.
Обхода или подмены pre_critic нет; историческая зелень выше не является
результатом этих команд после production.

Замороженный §Приёмочный критерий п.2 уже различает «Дано текущий
production до v2» и «После реализации implementer та же полная команда
→ rc 0». Строка служебного прогона сохраняет историческое описание
«включает ожидаемо красный production до v2»; лист теперь описывает
стадию после production. Контракт не менялся; предложение — читать
эту оговорку как историческую, не возвращать ложное ожидание rc 1.

Наблюдение процесса: задание требует check_sdacha --run и одновременно
запрещает полный pre_critic, хотя первый вызывает второй через дверь листа.
Цена — невозможность честно заявить зелень полного листа в этой пачке;
ловец и исполнитель полного прогона — оркестратор. Общий А-журнал
не менялся: запись в main вне зоны этой ветки.
