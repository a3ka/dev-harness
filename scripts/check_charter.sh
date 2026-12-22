#!/usr/bin/env bash
# Уставной документ не меняется без разрешения владельца. Требование владельца дословно:
# «уставные документы — описание проекта, архитектура, роадмап, майлстоуны, ред-тесты как контракт
# майлстоуна — после утверждения НИКОГДА не меняются без разрешения владельца, жёстче, чем просто
# заморозка».
#
# СОСТАВ УСТАВА ОБЪЯВЛЕН СПИСКОМ, И ЭТО НЕ НАРУШЕНИЕ ПРАВИЛА «область выводится из предмета».
# Состав устава — ВОЛЯ ВЛАДЕЛЬЦА, а не выводимое свойство дерева: никакой признак файла не
# говорит, объявил ли его владелец уставным. Выводить область здесь означало бы угадывать его
# волю. Список:
#
#   AGENTS.md          норма системы. Описание проекта и архитектура живут ВНУТРИ него: отдельных
#   ROADMAP.md         файлов сегодня нет (проверено деревом). Появятся — добавляются в этот
#                      список коммитом со строкой владельца, потому что шапка барьера сама лежит
#                      в scripts/ и правится по общим правилам зон и ревью.
#   plans/NNN-*.md     устав с момента ПЕРВОЙ заморозки каждого файла, не раньше: черновик пишется
#   contracts/NNN-*.md правками, и гейт, краснеющий на черновике, заставил бы морозить недописанное.
#
# Ред-тесты как контракт майлстоуна — это раздел критериев ВНУТРИ `contracts/NNN`, и он защищён
# вместе с файлом. Сами файлы фикстур уставом НЕ являются: они реализация, их меняют исполнители в
# зонах. Иначе ни одну находку адверсария нельзя было бы закрыть без владельца.
#
# ГРАММАТИКА РАЗРЕШЕНИЯ — литерал, ПЕРВАЯ КОЛОНКА тела коммита:
#
#   РАЗРЕШИЛ-ВЛАДЕЛЕЦ: <путь> <непустая причина>
#
# Путь с пробелом — в двойных кавычках. Образец разбора — `excuse_for()` в `check_protected.sh`,
# и оттуда же взяты три измеренных урока: строка обязана лежать в первой колонке (иначе цитата в
# теле коммита становится настоящим разрешением), обязана называть ПУТЬ (безымянное разрешение
# снимает защиту со всего дерева навсегда) и обязана называть ПРИЧИНУ (разрешение без причины
# неотличимо от опечатки).
#
# РАЗРЕШЕНИЕ ЛЕЖИТ В ТОМ ЖЕ КОММИТЕ, который меняет файл. Урок круга 2 по `ALLOW-ARTIFACT-DELETE`:
# разрешение, выданное заранее или задним числом, есть индульгенция — оно годилось повторно и его
# можно было положить в посторонний коммит, а потом изменить устав молча.
#
# `--diff-filter=MD` намеренно: ДОБАВЛЕНИЕ нового плана или контракта свободно, потому что
# черновики пишет архитектор. Изменение и удаление — нет.
#
# ОСТАТОЧНЫЙ РИСК, помечен `cognitive-only`: подлинность строки при одном uid механически не
# доказуема — это закоммиченный текст, тот же класс, что `ALLOW-ARTIFACT-DELETE` (принятый
# прецедент). Держится записанным запретом в норме и ролях (агенту писать её запрещено) плюс
# чтением истории ревьюером и адверсарием. Ужесточение — подписанные GPG-теги `ustav-ok/<коммит>`
# — включается словом владельца, в план 007 не входит.
#
# MERGE-КОММИТЫ (контракт 019, И-7). Прежде check_charter читал историю `rev-list --no-merges`
# и merge-коммит, вносивший уставную дельту ТОЛЬКО в результат слияния (родители файл не трогали),
# оставался невидим судье — обход CI check:charter и делегирования check_staged. После 019
# судимое множество = не-merge (как прежде) + merge-коммиты, судимые по дельте к ПЕРВОМУ
# родителю. Грамматика razreshil() и вердикты НЕ меняются: разрешённый merge несёт строку
# РАЗРЕШИЛ в теле merge-коммита, evil merge без строки — «изменён без разрешения владельца».
#
# РЕЕСТР ИСКЛЮЧЕНИЙ (контракт 228, Ш-3): прежние пары (SHA, путь) перенесены 1:1 в
# registry/owner-overrides.tsv (ключ check_charter/grandfather), читает их
# scripts/lib_owner.sh; SHA-литералы из кода дверей вынесены в данные (R-0102). Ниже —
# ИСТОРИЧЕСКОЕ ОБОСНОВАНИЕ каждой пары (слово владельца, контракт, дата) и её путь;
# сам SHA каждой пары — в строке реестра по этому пути.
#
# ГРАНДФАЗЕР-АЛЛОУЛИСТ (контракт 046, ветвь 1, узкий non-rewriteable; 8-я пара — контракт
# 065; 9-я/10-я — контракт 074; 11-я/12-я/13-я — Н-192, контракт 080; 14-я — squash-ленд
# 080, Б-6 ревьюера, слово владельца 2026-10-04; 15-я/16-я — Н-213, sync-merge 2c01b1e,
# слово владельца 2026-10-06; 17-я/18-я — контракт 084, И-12 перенос блока «Итоговый
# порядок» ROADMAP.md на генерацию из registry/plan.tsv, слово владельца 2026-10-07) —
# 18 пар (SHA, путь),
# санкционированных владельцем: 7 текстом в сессии 2026-09-25 (источник — аннотации тегов
# `frozen/contracts/037/2`, `frozen/contracts/043/2`, `frozen/contracts/045/2`), 8-я — прямым
# словом 2026-09-30, записанным строкой РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле коммита-носителя этой пары,
# 9-я/10-я — прямым словом 2026-10-03 (П3-двойники 074 по арбитражу 074-k1b), строкой
# РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле коммита-добавителя, 11-я/12-я/13-я — прямым словом 2026-10-03
# (Н-192: `frozen/contracts/080/1` указывает на коммит вне истории ветки `wip/080/architect`/
# main — форк `080-frozen-tag-disconnect`; блоб контракта идентичен v1, переморозка v2 не
# сдвигает якорь check_charter, т.к. он читает ТОЛЬКО `/1`, см. шапку выше), строкой
# РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле коммита-добавителя, 15-я/16-я — прямым словом 2026-10-06
# (Н-213: `2c01b1ed` — «Merge branch 'main' into wip/083/architect», ЛОКАЛЬНЫЙ коммит
# сломанного land_agent, никогда не пушен на origin; импортировал уже-разрешённые на main
# правки ROADMAP.md и contracts/082-... без переноса строки РАЗРЕШИЛ в сам merge; нового
# содержания нет — консультант подтвердил, verdicts/consultant/
# 083-charter-merge-false-positive-v1.md), строкой РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле
# коммита-добавителя. Эти коммиты несут уставную
# дельту, но не несут строки РАЗРЕШИЛ-ВЛАДЕЛЕЦ (по процедурным причинам, не из-за
# обхода); история неприкосновенна — коммиты НЕ редактируются задним числом,
# разрешение записано здесь как статическое допущение, и только для ровно этих
# 15 SHA (один SHA несёт два пути — 15-я/16-я пара). «Н-124 прецедент, узкий grandfather, не-переписываемый».
#
# Ровно 16 пар: 7 из этих тегов + 14-я (squash-ленд 080, слово владельца 2026-10-04) + 8-я пара (контракт 065 — merge-ленд wip/060/architect,
# санкция была строкой в веточном 7b0bc92, до переноса И-10) + 9-я/10-я пары (контракт 074 —
# П3-двойники одного содержания в разных ветках истории, обе без строки РАЗРЕШИЛ в теле;
# предписаны арбитражом 074-k1b и словом владельца 2026-10-03) + 11-я/12-я/13-я пары (Н-192,
# контракт 080 — три черновых коммита contracts/080-dver-bugfiks-perezapuska.md на ветке
# wip/080/architect, замороженной тегом frozen/contracts/080/1, который указывает на orphan-
# коммит вне истории ветки; блоб контракта побайтово идентичен v1; слово владельца 2026-10-03)
# + 15-я/16-я пары (Н-213, один SHA `2c01b1ed`, два пути — sync-merge main→wip/083/architect,
# слово владельца 2026-10-06) + 17-я/18-я пары (контракт 084, два SHA, оба путь ROADMAP.md —
# контракт 084 заменил прозаический блок «Итоговый порядок» генерируемым из
# registry/plan.tsv, по слову владельца в самом ROADMAP.md «после done реестра плана блок
# порядка генерируется из registry/plan.tsv»; дальнейшие правки блока — только через
# registry/plan.tsv со строкой владельца; слово владельца 2026-10-07):
#   0872189c654c9728f2753c36a48f99a0322ad2fd  contracts/037-samodostatochnyj-cwd-i-priemnik-task.md
#   19678a0034fba8906a4103965516494de2ae58d2  contracts/037-samodostatochnyj-cwd-i-priemnik-task.md
#   02f7b0cd0ce0172c66bdfe783648fa37cf853920  contracts/043-precizionnyj-prefriz-gejt.md
#   9906f63122278ba28ffd4fee9741ef94c5466a5a  contracts/043-precizionnyj-prefriz-gejt.md
#   4de64aa195acc309dd6d4cee876515ebeed28725  contracts/043-precizionnyj-prefriz-gejt.md
#   8766e76946658b548bb9d4be870dfcf0b97ef288  contracts/043-precizionnyj-prefriz-gejt.md
#   cea3a8f0c8194a8813b7d24503acc4e1686fbab0  contracts/045-pre-exchange-guard-gitw.md
#   f2b911fbcf00225416cf8e9ad79958f9543c3cdd  contracts/060-samodostatochnost-repo-mint-reestr-boli.md
#   9bf62dd40a82328a08eab7d6bcf0b9c3ebe299f8  contracts/074-server-obvjazka-edinyy-istochnik.md
#   a1957624004ec18025f3c681e5ece505a7e01288  contracts/074-server-obvjazka-edinyy-istochnik.md
#   27b1f05eec6bc8ac883f18f2943560c017a746a3  contracts/080-dver-bugfiks-perezapuska.md
#   152b97a3b52e63e4bf555d9dd9b2dacaf308a1fd  contracts/080-dver-bugfiks-perezapuska.md
#   abc4c60626ce0d3f89f41082f9092d0d6dcb9187  contracts/080-dver-bugfiks-perezapuska.md
#   c672f2b3d32c92023be4a0740842b1b2c3ee3bf5  contracts/080-dver-bugfiks-perezapuska.md
#   (14-я: squash-ленд батча 080 свернул строки РАЗРЕШИЛ коммитов цепочки 242910be/
#   d50c0976 — слово владельца 2026-10-04, дословно в теле коммита-добавителя)
#   2c01b1ed9c93f2ad14959f99511581de5526f68d  ROADMAP.md
#   2c01b1ed9c93f2ad14959f99511581de5526f68d  contracts/082-per-kejsnyj-dedlajn-verify-antiplacebo.md
#   (15-я/16-я: sync-merge main→wip/083/architect 2026-10-05 20:02, ЛОКАЛЬНЫЙ, никогда
#   не пушен на origin — импортировал уже подписанные на main правки без переноса строк
#   в сам merge; нового содержания нет; слово владельца 2026-10-06, Н-213)
#   6609f708e7a35a384308245b6f21522868ab8313  ROADMAP.md
#   797a3129410411f6e478c938e5218ada8ac1769d  ROADMAP.md
#   (17-я/18-я: контракт 084 заменил прозаический блок «Итоговый порядок» генерируемым
#   из registry/plan.tsv — по слову владельца в самом ROADMAP.md; дальнейшие правки блока
#   только через registry/plan.tsv со строкой владельца; слово владельца 2026-10-07)
#   50e020e92007aa3b91ca42f48393e0b198700028  contracts/026-zhnec-tmp.md
#   (19-я: откат оркестратором правки da38cc58 — текст возвращён к замороженной v4
#   без строки владельца; сама правка da38cc58 — нарушение правила 11; слово владельца 2026-10-07)
#   d5da7c9d7c37cb8843b0a8f7dc08e6b9001deb9f  ROADMAP.md
#   (20-я: РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле коммита назвал ДВА пути через «и» —
#   «registry/plan.tsv и ROADMAP.md (регенерация блока)»; razreshil() по грамматике
#   признаёт только первый токен строки как путь, ROADMAP.md вторым путём не покрыт;
#   грамматику razreshil() не менять, допущение — только для этой пары; слово
#   владельца 2026-10-08)
#   4734ef880e0f7d2cb5f756c98f17033c17fa9d54  contracts/090-fix-orch-peak-home-install-safe-dir.md
#   (21-я: откат оркестратором правки 4734ef88 — текст возвращён к замороженной v1
#   без строки владельца; сама правка 4734ef88 — нарушение правила 11; слово владельца 2026-10-08)
#   743f0e07cf6b2711ff686400a7b5c4f59e5652ff  ROADMAP.md
#   (22-я: РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле коммита назвал ДВА пути через «и» —
#   «registry/plan.tsv и ROADMAP.md»; razreshil() признаёт только первый токен как путь —
#   тот же дефект, что 20-я (d5da7c9d); регенерация ROADMAP из plan.tsv шла по стоячей
#   санкции владельца 2026-10-09; грамматику razreshil() не менять, допущение — только
#   для этой пары; слово владельца 2026-10-09)
#   41f80d3bcd41a9d73233689a39e329e9e034168e  contracts/094-prinyatie-i-publikatsiya-kandidata.md
#   (23-я: однострочная правка маркера ЗАЩИЩАЕТ по FAIL критика v2 без строки владельца
#   в теле; текст принят критиком v3 (ad74bba6) и заморожен frozen/contracts/094/2;
#   переписать коммит нельзя — на нём стоит тег v2; грамматику razreshil() не менять,
#   допущение — только для этой пары; слово владельца 2026-10-10)
#   b7a0c27612438b9768a084abe775baf12d9e4989  contracts/094-prinyatie-i-publikatsiya-kandidata.md
#   (24-я: merge ветки architect в wip/094/implementer-final; байты пути равны frozen/contracts/094/2 (блоб 40e8d790); грамматику razreshil() не менять, допущение только для этой пары; слово владельца 2026-10-11)
#   f946702428ec89df4cfdf6af7f1f2702d4e44ee0  ROADMAP.md
#   (25-я: sync-merge main в wip/092/implementer принёс регенерированный из plan.tsv блок ROADMAP, уже разрешённый на main; грамматику razreshil() не менять, допущение только для этой пары; слово владельца 2026-10-11)
#   ae8836c6b2bc930d6aa9a36a0d97a276aecbb431  contracts/095-profil-i-vhod-agenta-contextpack.md
#   (26-я: правка счётчиков 095 без строки; текст возвращается к frozen/contracts/095/1 отдельным коммитом со строкой владельца; грамматику razreshil() не менять, допущение только для этой пары; слово владельца 2026-10-11)
#   5c4752bc57c269f47fad43143c84d1acf2b53365  contracts/095-profil-i-vhod-agenta-contextpack.md
#   (27-я: перенос той же правки 095 оркестратором (ночной merge до accept ревьюера — нарушение, записано); грамматику razreshil() не менять, допущение только для этой пары; слово владельца 2026-10-11)
#   6d1d23d4320d126d7cdce048d7fee519aff74a5a  contracts/095-profil-i-vhod-agenta-contextpack.md
#   (28-я: merge той же правки 095 в main оркестратором (то же нарушение); грамматику razreshil() не менять, допущение только для этой пары; слово владельца 2026-10-11)
#   f97044d064d9022939db6e0a339eba0004b653b3  contracts/094-prinyatie-i-publikatsiya-kandidata.md
#   (29-я: текст 094 v3 (часть В нарезки Astra) закоммичен architect прямо в main до критика и без строки владельца;
#   владелец согласен с текстом при условии accept критика v3, далее заморозка v3 на main; грамматику razreshil()
#   не менять, допущение только для этой пары; слово владельца 2026-10-11)
#   8c734d93b91fb3ff38528d6591d519a5145de325  contracts/098-proizvodstvennye-dokazatelstva-do-publikacii.md
#   (30-я: материализация заморозки 098 в main перенесла текст, побайтово равный frozen/contracts/098/1,
#   без строки владельца в теле; грамматику razreshil() не менять, допущение только для этой пары;
#   слово владельца 2026-10-12)
#   f53ce955b5adef6d389df790d5ef3b48cf333504  ROADMAP.md
#   (31-я: регистрация 099 по стоячей санкции №1, но тело несёт одну самодельную строку вместо двух
#   дословных — ROADMAP не покрыт; тот же дефект, что пара 22 (743f0e07); содержание — регенерация блока
#   плана; грамматику razreshil() не менять, допущение только для этой пары; слово владельца 2026-10-12)
#   b0c39a58347eb5a8479473a05fd44b8be1ba2f15  ROADMAP.md
#   (32-я: merge канала владельца перенёс уже разрешённую правку 013ab88d — строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ
#   в нём — без переноса строки в тело merge-коммита; нового содержания нет; допущение только для
#   этой пары; слово владельца 2026-10-15)
#   59ae3562ed8bda92a5e7d5e30d38d7bffcc63fcb  ROADMAP.md
#   (33-я: merge PR#164 консультантом через GitHub перенёс уже разрешённую правку ROADMAP.md
#   (8e0b1226, строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в нём — регенерация блока плана 117/118) без переноса строки
#   в тело merge-коммита; нового содержания нет; допущение только для этой пары; слово владельца
#   2026-10-20 ~18:00 UTC, мандат консультанта на механику)
#   7597534f9859dc19b4f5089a6a182722fb4be96c  ROADMAP.md
#   (34-я: merge PR#501 через GitHub перенёс уже разрешённые правки ROADMAP.md (764d539b,
#   175b46e5, f65c169e — строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в каждом, регенерация блока плана 158–163) без
#   переноса строки в тело merge-коммита; нового содержания нет; тот же дефект, что пара 33;
#   допущение только для этой пары; слово владельца 2026-11-04 ~21:40 UTC через консультанта)
#   78d8e785181e07e11c222c197b993f2bc87f0ed5  contracts/157-spawn-guard-proektnye-sessii.md
#   (35-я: land-merge wip/157/critic перенёс в main текст контракта 157, побайтно равный
#   frozen/contracts/157/1 (блоб 440310bd) — v1, принятый владельцем «Принимаю А» 2026-11-04 ~20:40 UTC;
#   на main до merge лежал локальный черновик architect 8f544c1f (стенка «черновик в основном
#   чекауте», предмет 161) — строки в теле merge нет; нового содержания нет; допущение только для
#   этой пары; слово владельца 2026-11-05 ~01:55 Berlin «да» через консультанта)
#
#   97de545dd67a363e2b018204620ddaa01263f17a  contracts/161-revizija-mekhanizmov-proektnaja-raskladka.md
#   (36-я: GitHub merge-коммит PR #550 «Merge pull request #550» перенёс в main текст контракта 161,
#   побайтно равный frozen/contracts/161/1 (блоб 7d757bdaf); строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ есть во
#   влитом коммите владельца f022cb47, но не в теле merge-коммита GitHub (влит без --body);
#   нового содержания нет; допущение только для этой пары; слово владельца 2026-11-07 «да» через консультанта)
#
#   f9846bcaa3d609639d3b5de75869104e6cd1220e  contracts/158-ekrannyj-nabor.md
#   2c7abb6e6ac30cc7c848a0e1172a30ed94ebc54c  contracts/158-ekrannyj-nabor.md
#   0c7883891b14442963adf7fe9466ab8a5a0d2472  contracts/158-ekrannyj-nabor.md
#   (37–39-я: merge-коммиты f9846bca «land: wip/158/critic», 2c7abb6e «land: wip/161/architect (форма пробы)»
#   и 0c788389 «Merge pull request #538» внесли contracts/158 без строки РАЗРЕШИЛ в теле; во всех трёх
#   блоб побайтно равен frozen/contracts/158/1 (e75a9f47bc54); нового содержания нет; допущение только
#   для этих пар; слово владельца 2026-11-07 «да» через консультанта)
#
#   5d48155f2623b6f6cdc7b112fe42510c54f96b71  ROADMAP.md
#   (40-я: merge PR #624 консультантом через GitHub (ожидатель, обычный merge) перенёс уже разрешённую
#   правку ROADMAP.md (0c53191a, строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в нём — регенерация блока плана 168/169/170)
#   без переноса строки в тело merge-коммита; нового содержания нет; тот же дефект, что пары 33/34;
#   допущение только для этой пары; слово владельца 2026-11-09 через консультанта)
#
#   c1cf214080a5cf7bfc5bfa1060394543f05125be  contracts/162-standart-koda-mob.md
#   056c4c6a748f25330e200357488240b995b26b14  contracts/162-standart-koda-mob.md
#   78d8e785181e07e11c222c197b993f2bc87f0ed5  contracts/162-standart-koda-mob.md
#   2c7abb6e6ac30cc7c848a0e1172a30ed94ebc54c  contracts/162-standart-koda-mob.md
#   0c7883891b14442963adf7fe9466ab8a5a0d2472  contracts/162-standart-koda-mob.md
#   (41-я…45-я: заморозка 162/1 поставлена на боковой ветке wip/162/critic (430c44469); текст попал в main
#   этими пятью merge-лендами 2026-11-04/05 без строки РАЗРЕШИЛ в теле merge — та же схема, что пары 37–39
#   для 158; v+1 162 (accept критика 3/5, OBJECT 3f95c73c6) иначе красен на check:contract-frozen навсегда;
#   три SHA уже несли пару для 157/158 — их записи расширены вторым путём; нового содержания нет;
#   допущение только для этих пар; слово владельца 2026-11-10 «да» через консультанта)
#
#   241bff9933cc1382f7ddf3c7a38c4eb34e681275  contracts/195-potrebiteli-116-okno-pr-sliyanij.md
#   (46-я: land-merge wip/195/architect 2026-11-12 00:31 UTC принёс в main текст 195, замороженный
#   frozen/contracts/195/1 (464e9e4d8, второй родитель merge), без строки РАЗРЕШИЛ в теле merge — та же
#   схема, что пара 35 (157) и 37–39 (158); блоб на HEAD побайтно равен frozen/contracts/195/1 (a1fece736901);
#   нового содержания нет; PR-прогоны legkij красны на этом merge (#847, #899, #900); допущение только
#   для этой пары; слово владельца 2026-11-12 через консультанта)
#
#   9a27066e9aedb4dbf8ee15288ba6000a373a969d  contracts/140-odin-agent-na-predmet.md
#   (47-я: merge PR #956 консультантом через GitHub (gh pr merge --merge, слово владельца «2. да» 2026-11-15)
#   перенёс уже разрешённую правку contracts/140 (6bf8c96c и d0630668 — строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в них)
#   без переноса строки в тело merge-коммита; блоб 140 в merge побайтно равен 6bf8c96c (diff пуст);
#   нового содержания нет; тот же дефект, что пары 33/34/36/40; main и PR-прогоны legkij красны на этом
#   merge (#960); допущение только для этой пары; слово владельца 2026-11-15 через консультанта)
#
#   698060db450009698b3b9946552429a41f405871  contracts/999-cmp-mob-002-navigatsiya.md
#   (48-я: land-merge «land: wip/996/implementer» (2026-10-19) попадает в окно (б) check_contract_frozen
#   отбором по пути — не TREESAME ко второму родителю, — хотя diff к первому родителю по файлу ПУСТ
#   (`git diff 698060db45^1 698060db45 -- contracts/999-…` пуст); текст 999 не меняет; ложно валит носитель
#   999 v+1 (#966); допущение только для этой пары; слово владельца 2026-11-15 «пара 48 — да» через консультанта)
#
#   2defcc46a1e2b3bfe5d22cdbaf90912d64246f20  contracts/147-gespraech-vhod-menu.md
#   (49-я: merge PR #1003 (носитель 147 v5) консультантом через GitHub (gh pr merge --merge без --body)
#   перенёс уже разрешённую правку contracts/147 (df2d5dd9, d977ff97, 3ab61f29, 20f19ec3 — строка
#   РАЗРЕШИЛ-ВЛАДЕЛЕЦ в каждом) без переноса строки в тело merge-коммита; блоб 147 в merge побайтно равен
#   head PR 70ebf379 (33046971); нового содержания нет; тот же дефект, что пара 47; main и PR-прогоны legkij
#   красны на этом merge (#1004); допущение только для этой пары; слово владельца 2026-11-16 «пара 49 — да»
#   через консультанта)
#
#   be50743754cffbcd4e5a4741e9b9bd38838327c7  contracts/197-mob-ci-artefakty-lokalno.md
#   e642c62099a417a98149900ca8e4cb321e237912  contracts/197-mob-ci-artefakty-lokalno.md
#   4150211f935d0a0268c56387ec70f3d7d5d4ece9  contracts/197-mob-ci-artefakty-lokalno.md
#   (50-я/51-я/52-я: merge-коммиты носителя 186 v+1 («интеграция wip/186/architect», «интеграция wip/186/arbiter-v2e», «интеграция wip/186/critic-v2e»)
#   попадают в окно (б) check_contract_frozen для 197 отбором по пути (не TREESAME ко второму родителю), хотя
#   diff к первому родителю по contracts/197 ПУСТ у каждого (блоб = frozen/contracts/197/1 d511b5f5); текст 197 не
#   меняют; ложно валят носитель 197 v2 (#1019) — тот же класс, что пара 48; допущение только для этих трёх пар;
#   слово владельца 2026-11-17 «пары 50–52 — да» через консультанта после перепроверки на head #1019 9ce15544)
#
#   649777a14caebbf660931a2cfc97bf0fdacbadcb  contracts/197-mob-ci-artefakty-lokalno.md
#   8a01ad9996b5c5ee9300f446f5ec5fd20d0cb792  contracts/197-mob-ci-artefakty-lokalno.md
#   3718851c9ac1cedd1ccd360007423cce3c61f93c  contracts/197-mob-ci-artefakty-lokalno.md
#   123d63c7bff0a98778b4b138a78986609e2e9a5d  contracts/197-mob-ci-artefakty-lokalno.md
#   47a12d46a95dc8434c9bc759a43d479b412417e2  contracts/197-mob-ci-artefakty-lokalno.md
#   f1e7b54e0036ffc83fe7cd7b7e1d2cd4972213fd  contracts/197-mob-ci-artefakty-lokalno.md
#   735af7f633fce73bbd64dcba12f78ed8617f23d6  contracts/197-mob-ci-artefakty-lokalno.md
#   236c860415cdebd55df75bdf732e5f38aa9025e1  contracts/197-mob-ci-artefakty-lokalno.md
#   c4286a3b19ceb41667b6a8461fe0caa79b033fe9  contracts/197-mob-ci-artefakty-lokalno.md
#   e6371ce8caa91e9a275e49ecee5140870832d9e5  contracts/197-mob-ci-artefakty-lokalno.md
#   (53-я…62-я: merge-коммиты вливания носителей 999/188/196/129/187/195 в окне (б) check_contract_frozen для 197; diff к первому родителю по contracts/197 пуст у каждого; ложно валят носитель 197 v2 (#1043); класс пары 48; слово владельца 2026-11-17 через консультанта после проверки)
#   f59fd2e82f9633a351e60f7be9217822e835e78d  ROADMAP.md
#   (63-я: merge PR #1112 (строка плана 037) консультантом через GitHub (merge-on-green, gh pr merge
#   --merge без --body) перенёс уже разрешённую правку ROADMAP.md (f016d0a6 — строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ
#   в нём, регенерация блока плана gen_plan после строки 037) без переноса строки в тело merge-коммита;
#   блоб ROADMAP.md в merge побайтно равен head PR f016d0a6 (5b9ad30f); нового содержания нет; тот же
#   дефект, что пары 33/34/49; main и PR-прогоны legkij красны на этом merge; допущение только для этой
#   пары; слово владельца 2026-11-18 «пара 63 — да» через консультанта)
#   b428ff6d03f254f02a8ed3319f01abcf06f775e2  contracts/154-schet-vyzovov-kritika.md
#   (64-я: land wip/int-2048/architect (станция, 2026-11-19 01:58) внёс замороженный текст 154 v1 в main без
#   строки РАЗРЕШИЛ в теле merge; блоб пути в merge побайтно равен frozen/contracts/154/1 (dba9dc88) — содержание
#   разрешено заморозкой; нового содержания нет; тот же класс, что пары 33/49/63; полный check_charter на main
#   краснел только на этом merge; допущение только для этой пары; слово владельца 2026-11-19 «пара 64 — да»
#   через консультанта)
#   40a93f1da02d18d7323764007aac094989ee8c74  contracts/995-cmp-mob-001-android-pilot.md
#   8ef0e9b971993f079f65cd78f595fbbafcb37985  contracts/995-cmp-mob-001-android-pilot.md
#   a3665a5691bb6b6a85e6b703c10406bc05e10ca9  contracts/995-cmp-mob-001-android-pilot.md
#   a60dfde5370ffd66f0f4faf15aecd956758143af  contracts/995-cmp-mob-001-android-pilot.md
#   cf3742d171a0c2a0c672edfbad7a8402c7201573  contracts/995-cmp-mob-001-android-pilot.md
#   (65–69-я: черновые architect-коммиты ветки wip/995/architect (2026-10-18) до заморозки 995 v5, без строки
#   РАЗРЕШИЛ в теле; нетто-дельта int-ветки 995 (PR #1189) к main путь не меняет — блоб в main и на PR один
#   (bcb0e33fb7, frozen 995/5); переписать ветку нельзя без смены OBJECT суда e06e3a84cd; ровно эти пять пар
#   названы check_charter в CI #1189 (run 44935563048); слово владельца 2026-11-21 ~19:15 «1. да» через консультанта)
#
#   409836ed5d918d4ecb16f132b8f6e26d287b32cc  contracts/204-karta-vyzova-po-faze.md
#   (70-я: merge PR #1240 («Merge pull request #1240 from a3ka/wip/204/orch-freeze2») консультантом через GitHub
#   (sync-door) внёс в main текст контракта 204 v1 (int-ветка станции wip/int-204/orch-freeze2 = architect +
#   Crit204V3 accept + owner-переименование вердикта) ДО публикации frozen/contracts/204/1 (порядок «тег после
#   текста», контракт 130 И-8); блоб contracts/204 в merge побайтно равен frozen/contracts/204/1 (объект тега
#   58117ad6fc → fd294feda1); нового содержания нет; строки РАЗРЕШИЛ в теле GitHub-merge нет; полный check_charter
#   на main краснеет только на этом merge (sync-door Д3 #1243/#1241); тот же класс, что пары 36/37–39/46/64; допущение
#   только для этой пары; слово владельца 2026-11-22 «РАЗРЕШИЛ-ВЛАДЕЛЕЦ: scripts/check_charter.sh — grandfather merge
#   409836ed5d (#1240, текст контракта 204 внесён до публикации тега)» через консультанта)
#
#   66a37efff06a1da72febe8e36b9bb37f8ff6d3eb  contracts/204-karta-vyzova-po-faze.md
#   (71-я: merge «Merge branch 'main' into wip/205/orch-freeze3» — синхронизация PR #1241 с main через GitHub
#   (sync-door консультанта, родители 8cf449060c, 409836ed5d) принесла в ветку тот же текст контракта 204; блоб
#   contracts/204 в 66a37eff = 9288a6cd69 = блоб в frozen/contracts/204/1 и в 409836ed5d; нового содержания нет;
#   CI #1241 (run 45067553641) краснеет на этой паре и на паре 70; допущение только для этой пары; слово владельца
#   2026-11-22 «РАЗРЕШИЛ-ВЛАДЕЛЕЦ: scripts/check_charter.sh — grandfather merge 66a37eff (синхронизация #1241 с main
#   принесла тот же текст контракта 204, побайтно равный frozen-тегу)» через консультанта)
#
#   3f313c37cd336905a7a6621034889f8b9d0622c9  contracts/208-zamok-object-predok.md
#   c8711daa62892b1833472f6d54ac7e5a3d7d15c7  contracts/208-zamok-object-predok.md
#   3f25b7e6da54750e511dbd154f1d98d6c5e89765  contracts/208-zamok-object-predok.md
#   (72–74-я: «land: wip/int-208/orch-freeze» 3f313c37 внёс в main текст контракта 208 v1 до публикации
#   frozen/contracts/208/1 (порядок 130 И-8); c8711daa и 3f25b7e6 — синхронизации PR #1241 и #1246 с main через
#   GitHub (второй родитель 3f313c37) принесли тот же текст; блоб contracts/208 во всех трёх = 38743e669b = блоб в
#   frozen/contracts/208/1 (сверено API консультантом); нового содержания нет; CI #1241 (run 45082250035) и #1246
#   красны только на этих парах; стоячее слово владельца 2026-11-22 «До ленда задачи 210: grandfather-пары
#   check_charter для коммитов, внёсших текст контракта, побайтно равный опубликованному frozen-тегу этого
#   контракта, консультант вносит owner-PR без отдельного слова на каждую пару; равенство блоба проверяется и
#   пишется в журнал.»)
#   1fb51dc3378087bcfc9143d9e2a6aad103a00485  contracts/217-incr-pustoe-okno.md
#   8f2dc6c24f5b54425eb3e3a0106984f5edffc44c  contracts/143-mob-ci-razdelenie.md
#   (24.11: GitHub-merge носителя #1348 (217) и ленд 143 v5/v6 внесли в main текст контракта; блоб = блоб frozen/contracts/217/1
#   и frozen/contracts/143/6 (сверено консультантом); нового содержания нет; по стоячему слову владельца 2026-11-22 выше.)
#   52a60801aa27cb73b4e548ef0785f6662aeb62ce  contracts/140-odin-agent-na-predmet.md
#   2d0c5bfb32075d4ab061c831c6f23fc33f5632e5  contracts/140-odin-agent-na-predmet.md
#   (28.11: merge origin/main в wip/187 и wip/122 (норма 167) принесли к первому родителю текст контракта 140;
#   блоб = 8e7d5364d = блоб frozen/contracts/140/5, diff ко второму родителю (main) пуст (сверено консультантом);
#   нового содержания нет; по стоячему слову владельца 2026-11-22 выше и R-0212 п.2.)
#   52a60801aa27cb73b4e548ef0785f6662aeb62ce  contracts/193-svyazka-sdatochnyj-list.md
#   2d0c5bfb32075d4ab061c831c6f23fc33f5632e5  contracts/193-svyazka-sdatochnyj-list.md
#   856763e41ba924d35a854a470351651a224966a6  contracts/215-otkaz-po-soderzhaniyu-zapasnaya.md
#   (28.11: те же два merge норма-167 принесли к первому родителю текст 193: блоб = 7761b9cd9 = блоб
#   frozen/contracts/193/3; GitHub-merge #1387 (wip/215/orchestrator-f1) принёс текст 215: блоб = 145dc8987 =
#   blob frozen/contracts/215/1; diff ко второму родителю по пути пуст во всех трёх (сверено консультантом);
#   нового содержания нет; по стоячему слову владельца 2026-11-22 выше и R-0212 п.2.)
#
# НЕ добавлять новые записи без прямого слова владельца в НОВОМ коммите с обоснованием.
#
# is_charter_path (контракт 019, ветвь 1 — единый источник предиката). Staged-путь
# уставного класса — AGENTS.md/ROADMAP.md при живом теге ustav/1; plans/NNN-*.md/contracts/NNN-*.md
# при живом теге frozen/<dir>/<NNN>/1. Предикат экспортируется библиотекой и импортируется
# check_staged через `CHARTER_LIB=1 source check_charter.sh` — вторая реализация кольца
# запрещена (прецедент lib_zones/lib_registry).
#
#   bash scripts/check_charter.sh            проверить это дерево
#   bash scripts/check_charter.sh <корень>   проверить другое (так предъявляется красным)
#
# Коды возврата: 0 — устав не менялся без разрешения, 1 — менялся либо реестр недоступен,
# 2 — нечем проверить.
set -euo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
# РЕШЕНИЯ ВЛАДЕЛЬЦА — ДАННЫЕ, А НЕ SHA-ЛИТЕРАЛЫ В КОДЕ (контракт 228, Ш-3): исторические
# исключения читает scripts/lib_owner.sh из registry/owner-overrides.tsv. Импорт библиотеки
# определяет функции и ничего не запускает (ни чтения чужого ROOT, ни CLI).
if [ -f "$SELF_DIR/lib_owner.sh" ]; then
  # shellcheck disable=SC1091
  . "$SELF_DIR/lib_owner.sh"
else
  # БАРЬЕР СКОПИРОВАН БЕЗ БИБЛИОТЕКИ ЧТЕНИЯ (инструмент 992, проба слабых реализаций и
  # проба 083 копируют барьер со СВОИМ списком библиотек): молчать о носителе ПОЛНОМОЧИЯ
  # нельзя. Реестр в судимом дереве ЕСТЬ — ОТКАЗ (fail-closed, И1/И3); реестра нет —
  # исключений нет (как при пустом файле). Это НЕ второй читатель: файл реестра здесь
  # не открывается — проверяется только его наличие.
  owner_override_stub() {  # <has|validate>
    if [ -e "${ROOT:-}/registry/owner-overrides.tsv" ]; then
      printf 'OWNER_OVERRIDES_INVALID: registry/owner-overrides.tsv:0: библиотека чтения реестра недоступна\n' >&2
      return 2
    fi
    if [ "${1:-}" = "validate" ]; then
      return 0
    fi
    return 1
  }
  owner_override_has()      { owner_override_stub has; }
  owner_override_validate() { owner_override_stub validate; }
fi
NEXT_ID_LIB=1
# shellcheck disable=SC1091
. "$SELF_DIR/next_id.sh"
# shellcheck disable=SC1091
. "$SELF_DIR/lib_registry.sh"
# ШОВ ОКНА ПРИНЯТОЙ ИСТОРИИ (контракт 236, Б5/Б6): полномочный owner-импорт
# освобождает пару «коммит-путь» — тем же швом, что и окно потребителей
# (delivery_window/delivery_import в scripts/lib_zones.sh). Второй читатель
# основания запрещён: отключение шва лишает полномочного импорта оба режима
# устава (быстрый и --oracle) и окно потребителей.
#
# БАРЬЕР СКОПИРОВАН БЕЗ БИБЛИОТЕКИ ОКНА (те же пробы, что и для lib_owner.sh
# выше): без библиотеки основания импорта нет — пара не освобождается.
if [ -f "$SELF_DIR/lib_zones.sh" ]; then
  # shellcheck disable=SC1091
  . "$SELF_DIR/lib_zones.sh"
  # lib_zones.sh снимает `set -e` своим `set -uo pipefail` — возвращаем флаг,
  # чтобы поведение импортирующих (check_zones, check_contract_frozen,
  # check_staged, pre-push) не изменилось.
  set -e
else
  delivery_main_sha()     { return 2; }
  delivery_main_cached()  { return 2; }
  delivery_window()       { return 2; }
  delivery_import()       { return 1; }
  delivery_import_pair()  { return 1; }
  delivery_identity_exempt_sha() { return 1; }
fi
# Общая грамматика `--incr <кеш>` (контракт 083, инв. 6) — один источник
# для всех четырёх чеков. INCR_NAME обязан быть задан ДО source.
INCR_NAME=check_charter
# ФИКСТУРЫ-ДРИЛЛЫ КОПИРУЮТ БАРЬЕР В `$WORK/scripts/` БЕЗ `lib_incr.sh`
# (появилось в --incr-работе, контракт 083, инв. 6): барьер обязан остаться
# работоспособным в ПОЛНОМ режиме без `--incr`, иначе честный прогон дрилла
# краснеет не по предмету, а на отсутствующей библиотеке. Стабы — no-op-зеркало
# `incr_parse`/`incr_fail`/`incr_finish` для полного режима (INCR_CACHE пуст →
# incr_finish no-op, INCR_RC=0 → incr_fail не вызывается; incr_parse кладёт
# всё, что получил, в INCR_REST).
# shellcheck disable=SC1091
if [ -f "$SELF_DIR/lib_incr.sh" ]; then
  . "$SELF_DIR/lib_incr.sh"
else
  incr_parse() { INCR_CACHE=""; INCR_MODE="full"; INCR_BASE=""; INCR_HEAD=""; INCR_N=0; INCR_RC=0; INCR_REST=("$@"); }
  incr_fail() { :; }
  incr_finish() { :; }
fi

# ── БИБЛИОТЕЧНЫЕ ФУНКЦИИ (контракт 019, ветвь 1, И-7) ─────────────────────────
#
# is_charter_path <ПУТЬ> <КОРЕНЬ> — предикат уставного класса (rc 0/1/2).
#   AGENTS.md/ROADMAP.md при живом теге ustav/1;
#   plans/NNN-*.md/contracts/NNN-*.md при живом теге frozen/<dir>/<NNN>/1
#   (NNN — parse_artifact_basename rc 0, ровно три цифры);
#   registry/owner-overrides.tsv — уставной ИСТОЧНИК ПОЛНОМОЧИЯ (контракт 228,
#   И5): носитель устава уставен безусловно, теги для него не спрашиваются —
#   его правка требует строки РАЗРЕШИЛ-ВЛАДЕЛЕЦ (см. razreshil()).
#   Реализация — та же логика, что в построении $TMP/pairs ниже, вынесена чтобы
#   check_staged мог делегировать устав без своей копии кольца.
is_charter_path() {
  local path="$1" root="$2"
  local dir base nnn ARTIFACT_NUMBER_SAVED
  case "$path" in
    registry/owner-overrides.tsv)
      return 0
      ;;
    AGENTS.md|ROADMAP.md)
      git -C "$root" rev-parse --git-dir >/dev/null 2>&1 || return 2
      git -C "$root" rev-parse --verify --quiet 'refs/tags/ustav/1' >/dev/null
      ;;
    plans/*|contracts/*)
      git -C "$root" rev-parse --git-dir >/dev/null 2>&1 || return 2
      dir="${path%%/*}"; base="${path##*/}"
      [ "$dir/$base" = "$path" ] || return 1
      # parse_artifact_basename пишет в глобальный ARTIFACT_NUMBER (его контракт); сохраняем
      # и восстанавливаем, чтобы не вытекать в caller.
      ARTIFACT_NUMBER_SAVED="${ARTIFACT_NUMBER:-}"
      if ! parse_artifact_basename "$base" 2>/dev/null; then
        ARTIFACT_NUMBER="$ARTIFACT_NUMBER_SAVED"
        return 1
      fi
      if [ -z "${ARTIFACT_NUMBER:-}" ]; then
        ARTIFACT_NUMBER="$ARTIFACT_NUMBER_SAVED"
        return 1
      fi
      nnn="$(printf '%03d' "$ARTIFACT_NUMBER")"
      ARTIFACT_NUMBER="$ARTIFACT_NUMBER_SAVED"
      git -C "$root" rev-parse --verify --quiet "refs/tags/frozen/$dir/$nnn/1" >/dev/null
      ;;
    *)
      return 1
      ;;
  esac
}

# charter_diff_paths <КОММИТ> <КОРЕНЬ> — пути, изменённые/удалённые в коммите
# относительно ПЕРВОГО родителя (для merge) или единственного родителя (для
# не-merge). `git diff-tree <merge>` без явного родителя возвращает пусто (git
# optimization), и явный `^1 <merge>` нужен только для merge. Корневой коммит —
# без ^1, diff-tree против пустого дерева.
#
# ФОРМАТ ПОТОКА — NUL (контракт 210, арбитраж 23bec24cc): записи разделены
# байтом NUL, имя пути печатается ВЕРБАТИМ — сырыми байтами, включая кавычку,
# обратную косую, пробел, TAB, LF и прочие control-байты. Имя с NUL невозможно
# (git/POSIX это запрещают), значит NUL остаётся ЕДИНСТВЕННЫМ безопасным
# разделителем независимо от того, какие байты несёт само имя. Поток читают
# ТОЛЬКО как NUL-записи (`IFS= read -r -d ''`); прежняя построчная форма
# больше не действительна.
#
# `core.quotePath=false` НЕ применяется: он глушил бы только non-ASCII-подкласс
# (LF/TAB/кавычка/бэкслеш git квотирует ВСЕГДА), а двойной механизм (флаг и
# `-z`) не оставляем — арбитраж 23bec24cc.
charter_diff_paths() {
  local c="$1" root="$2"
  if git -C "$root" rev-parse --verify --quiet "${c}^1" >/dev/null 2>&1; then
    git -C "$root" diff-tree -r -z --no-commit-id --name-only --no-renames --diff-filter=MD "${c}^1" "$c" 2>/dev/null
  else
    git -C "$root" diff-tree -r -z --no-commit-id --name-only --no-renames --diff-filter=MD "$c" 2>/dev/null
  fi
}

# ── разрешение обязано лежать в ТОМ ЖЕ коммите ────────────────────────────────
# Разбор — по образцу `excuse_for()`: путь в кавычках либо до первого пробела, остаток — причина.
#
# ГРАММАТИКА razreshil — ЗАМОРОЖЕНА (065/019/074/080): тело коммита читается напрямую
# `g log -1 --format=%B`, побайтово как в базовом барьере (контракт 113, ПЕРЕСЕЧЕНИЕ :187 —
# «не трогая … грамматика razreshil»). Кеш тел НЕ вводится: `body="$( … )"` — это подоболочка,
# и запись в ассоциативный массив из неё теряется (кеш был бы мёртвым при любом объявлении),
# а починка требовала бы перенести чтение мимо `$( )`, то есть менять эту строку. Быстрый
# режим (в) обходится без него: повторных `git log -1` на живой истории единицы, а кеш
# состояния противоречит варианту (в) «не несёт состояния» (контракт 113, строка про (г)).
# ── ЧИСТЫЙ MERGE НОСИТЕЛЯ НАСЛЕДУЕТ РАЗРЕШЕНИЕ КОММИТОВ ВЕТКИ ──
# Слово владельца 2026-12-02 (owner-PR 228): сознательное ослабление И5 ТОЛЬКО для
# merge, который не вносит в registry/owner-overrides.tsv своих байтов; любой лишний
# байт — прежний отказ (своя строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле ТОГО ЖЕ merge-коммита).
# Зовёт её razreshil() для носителя — одно правило на все места суда. Реестр она не
# читает: носитель по-прежнему не амнистирует сам себя (И5), разрешение берётся только
# из тел коммитов ветки.
# chistyj_merge_nositelja <merge> → 0, только если ВСЁ верно:
#   (1) ровно два родителя;
#   (2) носитель в merge побайтно равен носителю второго родителя (tip ветки);
#   (3) первый родитель не менял носитель от merge-base, и merge-base ровно один;
#   (4) каждый коммит ветки (merge-base..второй родитель), менявший носитель против
#       своего первого родителя, — в том числе merge внутри ветки — несёт СВОЮ строку
#       РАЗРЕШИЛ-ВЛАДЕЛЕЦ (razreshil по телу ТОГО коммита). Наследование внутри этой
#       проверки не рекурсирует: local _chm_vnutri виден вызванной razreshil();
#   (5) merge меняет носитель против первого родителя, и множество коммитов (4) не
#       пусто: пустое множество — 1, как у эталона charter_merge_inherits (М2(3)
#       V2-DRAFT, К-09; слово владельца R-0445, V-0032/V-0037).
# Любой сбой git — 1 (fail-closed): merge судится прежним порядком.
chistyj_merge_nositelja() {
  local m="$1" n="registry/owner-overrides.tsv" p1="" p2="" extra="" mb="" sc="" rc=0 nositeli=0 _chm_vnutri=1
  read -r p1 p2 extra <<<"$(g show -s --format=%P "$m" 2>/dev/null)" || return 1
  [ -n "$p1" ] && [ -n "$p2" ] && [ -z "$extra" ] || return 1
  mb="$(g merge-base --all "$p1" "$p2" 2>/dev/null)" || return 1
  case "$mb" in "" | *[!0-9a-f]*) return 1 ;; esac
  g diff --quiet "$p2" "$m" -- "$n" || return 1
  g diff --quiet "$mb" "$p1" -- "$n" || return 1
  rc=0; g diff --quiet "$p1" "$m" -- "$n" || rc=$?
  [ "$rc" -eq 1 ] || return 1
  while IFS= read -r sc; do
    [ -n "$sc" ] || continue
    [ -n "$(g show -s --format=%P "$sc" 2>/dev/null)" ] || return 1
    rc=0; g diff --quiet "$sc^1" "$sc" -- "$n" || rc=$?
    [ "$rc" -eq 0 ] && continue
    [ "$rc" -eq 1 ] || return 1
    razreshil "$sc" "$n" || return 1
    nositeli=$((nositeli + 1))
  done <<<"$(g rev-list "$mb..$p2" 2>/dev/null || echo NE-PROCHITANO)"
  [ "$nositeli" -gt 0 ]
}

# grandfather_pair <коммит> <путь> → 0, если пара входит в grandfather-аллоулист.
# СПИСОК ПЕРЕЕХАЛ В ДАННЫЕ (контракт 228, Ш-3): пары лежат в
# registry/owner-overrides.tsv (ключ check_charter/grandfather), читает их
# scripts/lib_owner.sh — тот же список читает check_contract_frozen.sh
# (условие (в) предстоящего v+1 не судит исторические grandfather-коммиты; слово владельца 2026-11-10).
grandfather_pair() {
  owner_override_has check_charter/grandfather "$1" "$2"
}

razreshil() {  # <коммит> <путь> → 0, если разрешение выдано ИМЕННО этим коммитом
  local c="$1" p="$2"
  # Чистый merge носителя наследует разрешение коммитов ветки (owner-PR 228; функция
  # chistyj_merge_nositelja выше). Любой лишний байт — прежний суд ниже.
  if [ "$p" = "registry/owner-overrides.tsv" ] && [ -z "${_chm_vnutri:-}" ] && chistyj_merge_nositelja "$c"; then
    return 0
  fi

  # ── ПОЛНОМОЧНЫЙ OWNER-ИМПОРТ (контракт 236, Б3/Б6) ──
  # Пара (коммит, путь) может быть привезена полномочной owner-поставкой:
  # поставка в ЖИВОМ main, принёсшая этот коммит, и строка разрешения в теле
  # поставки называет ЭТОТ ЖЕ путь. Основание — ОДИН шов (delivery_import из
  # scripts/lib_zones.sh); обход шва запрещён.
  #
  # Неизвестное основание (rc 2 — remote/объект недоступен) — НЕ освобождение:
  # суд продолжается прежней грамматикой (пара без санкции остаётся без
  # санкции). Освобождение даёт только rc 0.
  if [ "${DELIVERY_IMPORT_INNER:-0}" != "1" ]; then
    # ОСНОВАНИЕ — БЕЗ ПОДСТАНОВКИ: `delivery_main="$(delivery_main_cached …)"`
    # исполнил бы функцию в ПОДОБОЛОЧКЕ, где запись кеша теряется, и тогда
    # основание добывалось бы заново на КАЖДУЮ пару (коммит, путь) — тот же
    # класс Н-126, что и в окне зон (delivery_import_pair в lib_zones.sh).
    if delivery_main_cached "$ROOT" >/dev/null; then
      delivery_import "$ROOT" "$c" "$p" "$DELIVERY_MAIN" && return 0 || :
    fi
  fi

  # ── НОСИТЕЛЬ ПОЛНОМОЧИЯ НЕ САМОАМНИСТИЯЕТСЯ (контракт 228, И5) ──
  # Решение, взятое ИЗ САМОГО registry/owner-overrides.tsv, не снимает защиту с
  # самого носителя: носитель полномочия не выдаёт разрешение сам себе. Guard
  # стоит ДО обеих ветвей реестра (grandfather и permit) и не смотрит на область
  # строки — «*», префикс «registry/*» или точный путь: носитель отстраивается от
  # реестра целиком, по ЛЮБОМУ ключу. Для носителя нужна строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ,
  # НАЗЫВАЮЩАЯ registry/owner-overrides.tsv, в теле ТОГО ЖЕ коммита (грамматика
  # разбора тела — ниже, она прежняя).
  if [ "$p" != "registry/owner-overrides.tsv" ]; then
    # ── ГРАНДФАЗЕР-АЛЛОУЛИСТ (см. шапку, контракт 046, ветвь 1; 8-я пара — 065;
    # 9-я/10-я — 074, слово владельца 2026-10-03, двойники арбитража 074-k1b;
    # 11-я/12-я/13-я — Н-192, контракт 080, слово владельца 2026-10-03) ──
    # Проверяется ДО обычного разбора тела коммита. Список пар перенесён в ДАННЫЕ
    # (контракт 228, Ш-3): registry/owner-overrides.tsv, ключ check_charter/grandfather.
    local owner_rc=0
    grandfather_pair "$c" "$p" && return 0 || owner_rc=$?
    [ "$owner_rc" -eq 1 ] || return "$owner_rc"

    # ГРАНДФАЗЕР 116-цепочка (слово владельца 2026-10-23 ~10:00 UTC пункт 3 плана
    # пятницы, канал консультанта: «минт/уставные коммиты привести к тому, что
    # принимает CI, при необходимости отдельным коммитом») и ГРАНДФАЗЕР 117 (слово
    # владельца 2026-10-24 «да» через консультанта) — ПЕРЕНЕСЕНЫ В ДАННЫЕ
    # (контракт 228, Ш-3): пары лежат в registry/owner-overrides.tsv (ключ
    # check_charter/permit), читает их scripts/lib_owner.sh. Области прежние:
    # contracts/116-cmp-mob-005-mission.md и contracts/117-cmp-mob-vkhod-splash.md;
    # грамматика razreshil() и зоны не меняются.
    local permit_rc=0
    owner_override_has check_charter/permit "$c" "$p" && permit_rc=0 || permit_rc=$?
    if [ "$permit_rc" -eq 0 ]; then
      return 0
    fi
    [ "$permit_rc" -eq 1 ] || return "$permit_rc"
  fi

  local body line path reason
  body="$(g log -1 --format=%B "$c")"
  while IFS= read -r line; do
    if [ "${line:0:1}" = '"' ]; then
      path="${line:1}"; path="${path%%\"*}"
      reason="${line#\"$path\"}"
      # Разделитель после закрывающей кавычки ОБЯЗАТЕЛЕН. Адверсарий предъявил: строка
      # `"ROADMAP.md"причина` без пробела принималась — грамматика объявлена как
      # `<путь> <непустая причина>`, и форма без разделителя ею не покрыта. Принять её значило
      # бы расширить язык разрешения молча (правило 7 нормы).
      if [ -n "$reason" ] && ! [[ "$reason" == [[:space:]]* ]]; then
        bad "строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в ${c:0:8} вне грамматики: после закрывающей кавычки пути обязан стоять пробел-разделитель — «$line»"
        continue
      fi
    else
      path="${line%%[[:space:]]*}"
      reason="${line#"$path"}"
    fi
    reason="${reason#"${reason%%[![:space:]]*}"}"
    if [ -z "$path" ]; then
      bad "в коммите ${c:0:8} строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ не назвала путь — безымянное разрешение снимает защиту со всего устава навсегда"
    elif [ "$path" != "$p" ]; then
      continue
    elif [ -z "$reason" ]; then
      bad "разрешение РАЗРЕШИЛ-ВЛАДЕЛЕЦ для $path в ${c:0:8} без причины — разрешение без записанной причины неотличимо от опечатки"
    else
      return 0
    fi
  done < <(printf '%s\n' "$body" | awk 'sub(/^РАЗРЕШИЛ-ВЛАДЕЛЕЦ:[[:space:]]*/, "") { print }')
  return 1
}

# ── ОСВОБОЖДЕНИЕ ПУБЛИКАЦИИ ЗАМОРОЗКИ (контракт 210) ──────────────────────────
# charter_frozen_publication <коммит> <путь> <корень> — «уставная дельта внесена
# публикацией frozen-текста». Это НЕ разрешение владельца: освобождение возникает
# само по себе только когда внесённый блоб побайтово равен блобу ОПУБЛИКОВАННОЙ
# заморозки, принесён merge-ом со связанной с заморозкой историей, а основание
# (аннотированный тег /1) опубликовано на живом origin тем же объектом.
# Основание выпускается только по паре (коммит, путь): другая уставная дельта того
# же коммита освобождения не получает.
#
# Возвраты:
#   0 — освобождение (публикация заморозки);
#   1 — основания нет: действует прежний суд (нужна строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ);
#   2 — происхождение проверить НЕЛЬЗЯ (нет origin/связи/объекта) — fail-closed:
#       кандидат краснеет самостоятельной причиной, а не проходит молча.
# Только чтение git (rev-parse/cat-file/merge-base/ls-remote): ни HEAD, ни индекс,
# ни файлы судимого мира не меняются.
charter_frozen_publication() {
  local c="$1" p="$2" root="$3"
  local base nnn saved ref cb tb tc typ parent pb bound oid remote first mb fb
  local past past_c seen
  # И1: предмет — прямой путь contracts/NNN-<slug>.md в существующей грамматике
  # next_id. Планы, AGENTS.md и ROADMAP.md новым освобождением НЕ охватываются:
  # для них rc 1 — действует прежний суд.
  case "$p" in contracts/*) ;; *) return 1 ;; esac
  base="${p#contracts/}"
  case "$base" in */*) return 1 ;; esac
  # Номер NNN — тем же разбором, что is_charter_path: parse_artifact_basename пишет
  # в ARTIFACT_NUMBER, значение сохраняем и восстанавливаем (глобальное не течёт).
  saved="${ARTIFACT_NUMBER:-}"
  if ! parse_artifact_basename "$base" 2>/dev/null || [ -z "${ARTIFACT_NUMBER:-}" ]; then
    ARTIFACT_NUMBER="$saved"
    return 1
  fi
  nnn="$(printf '%03d' "$ARTIFACT_NUMBER")"
  ARTIFACT_NUMBER="$saved"
  # Основание — ПЕРВАЯ заморозка /1. Другой номер, /01, произвольная метка и
  # последующая /2 её не заменяют: ref собирается строго из NNN пути и версии 1.
  ref="refs/tags/frozen/contracts/$nnn/1"
  # Блоб в судимом коммите: пути нет (удаление) — прежний суд.
  cb="$(git -C "$root" rev-parse --verify --quiet "$c:$p" 2>/dev/null)" || return 1
  # И5: локальный /1 обязан быть АННОТИРОВАННЫМ тегом (тип tag) и разыменовываться
  # в коммит. Лёгкий тег основания не даёт (rc 1 — прежний суд); нечитаемое
  # основание — rc 2 (проверить нельзя).
  typ="$(git -C "$root" cat-file -t "$ref" 2>/dev/null)" || return 2
  [ "$typ" = tag ] || return 1
  tc="$(git -C "$root" rev-parse --verify --quiet "$ref^{commit}" 2>/dev/null)" || return 2
  tb="$(git -C "$root" rev-parse --verify --quiet "$tc:$p" 2>/dev/null)" || return 2
  # И2: побайтовое равенство блобов. Пустота, NUL, CRLF, объём и кодировка не
  # нормализуются: иной блоб (в том числе LF вместо CRLF) остаётся под прежним судом.
  [ "$cb" = "$tb" ] || return 1
  # Связанная с заморозкой история приносит блоб ВТОРЫМ родителем: у land-merge
  # второй родитель — предок коммита тега, у sync — потомок его. Обычный (не merge)
  # коммит второго родителя не имеет — основания нет.
  parent="$(git -C "$root" rev-parse --verify --quiet "$c^2" 2>/dev/null)" || return 1
  pb="$(git -C "$root" rev-parse --verify --quiet "$parent:$p" 2>/dev/null)" || return 1
  [ "$pb" = "$tb" ] || return 1
  # И3: Q сравним с T — Q предок T (land) либо T предок Q (sync). Связь с другим
  # родителем, общая когда-то база или боковая ветка сами по себе не основание.
  bound=0
  mb=0; git -C "$root" merge-base --is-ancestor "$parent" "$tc" 2>/dev/null || mb=$?
  case "$mb" in 0) bound=1 ;; 1) ;; *) return 2 ;; esac
  if [ "$bound" -eq 0 ]; then
    mb=0; git -C "$root" merge-base --is-ancestor "$tc" "$parent" 2>/dev/null || mb=$?
    case "$mb" in 0) bound=1 ;; 1) ;; *) return 2 ;; esac
  fi
  [ "$bound" -eq 1 ] || return 1
  # И3/И4: освобождается только ПЕРВИЧНАЯ публикация frozen-блоба в линию первого
  # родителя. Первый родитель, выводимый из T, уже прошёл заморозку: его линия
  # публиковала либо меняла путь после тега, и равный блоб в C восстанавливает
  # прежние байты вместо текущей разрешённой версии — это возврат, а не публикация;
  # такой merge судится прежним порядком, без освобождения. Обратная половина
  # того же критерия — ниже: первичности нет и тогда, когда T в линию первого
  # родителя не вошёл, а публиковал её предок T.
  first="$(git -C "$root" rev-parse --verify --quiet "$c^1" 2>/dev/null)" || return 1
  fb=0; git -C "$root" merge-base --is-ancestor "$tc" "$first" 2>/dev/null || fb=$?
  case "$fb" in 0) return 1 ;; 1) ;; *) return 2 ;; esac
  # И3/И4 (Adv210 Б-1): предковость T относительно первого родителя — НЕ
  # достаточное свидетельство первичной публикации. frozen-блоб мог быть уже
  # опубликован коммитом, который НЕ выводится из T: публиковал предок T с
  # боковой ветки, а сам T в линию первого родителя так и не вошёл. Тогда
  # равный frozen-блоб в C — возврат прежних байтов после иной разрешённой
  # правки, а не публикация: публикация уже была. Значит, судим не предковость,
  # а саму линию первого родителя — был ли блоб B(T,P) уже внесён в неё.
  # Коммиты, достижимые из T, из линии исключаются: до тега заморозка ещё не
  # публиковалась (там она только была создана).
  past="$(git -C "$root" rev-list --first-parent "$first" "^$tc" 2>/dev/null)" || return 2
  while IFS= read -r past_c; do
    [ -n "$past_c" ] || continue
    seen="$(git -C "$root" ls-tree --format='%(objectname)' "$past_c" -- ":(literal)$p" 2>/dev/null)" || return 2
    [ "$seen" != "$tb" ] || return 1
  done <<< "$past"
  # И5: основание ОПУБЛИКОВАНО — локальный ref /1 должен буквально совпадать
  # объектом с одноимённым ref живого настроенного origin. Сравнения peeled-коммитов,
  # числа или имён тегов и текста аннотации недостаточно: подменённая аннотация —
  # другой объект, а локальная копия чужого тега — не публикация.
  git -C "$root" remote get-url origin >/dev/null 2>&1 || return 2
  oid="$(git -C "$root" rev-parse --verify "$ref" 2>/dev/null)" || return 2
  remote="$(git -C "$root" ls-remote --refs --tags origin "$ref" 2>/dev/null)" || return 2
  [ "$remote" = "$oid"$'\t'"$ref" ] || return 2
  return 0
}

# ── ОКНО PR (контракт 218) ────────────────────────────────────────────────────
# Общая логика окна pull_request: барьер судит СВОЮ историю ветки относительно
# main, а не чужие коммиты main и поздние теги соседних контрактов.
#
# ОКНО = ancestors(HEAD) \ ancestors(main), где main — refs/remotes/origin/main,
# ПРОВЕРЕННЫЙ по живому настроенному origin (ls-remote). Это не first-parent и не
# «последние коммиты»: в окне остаются боковые (не-main) коммиты ветки и merge с
# собственным эффектом — дельта merge считается к КАЖДОМУ родителю (combined
# diff), поэтому импорт main (результат слияния, равный одному из родителей)
# собственной правкой НЕ является. Вне PR прежние полные потоки, решения и
# incr-семантика сохраняются (инвариант 7).
#
# ОБЩИЙ КОД ДЛЯ ОБОИХ БАРЬЕРОВ — ЗДЕСЬ: check_contract_frozen.sh импортирует этот
# файл библиотекой (CHARTER_LIB=1) — тем же приёмом, что razreshil,
# grandfather_pair и charter_diff_paths. Отдельный файл библиотеки был бы ВТОРЫМ
# источником того же кода: охранники копируются в окружение проверки ВМЕСТЕ С
# УЖЕ СУЩЕСТВУЮЩИМИ библиотеками (next_id.sh, lib_registry.sh, lib_incr.sh), и
# библиотеки, которой там нет, до первой команды git не дожить — барьер упал бы
# не по предмету, а по отсутствующему файлу.
#
# Имена функций и переменных окна — как в эталонной модели фикстуры 218
# (fixtures/workshop_project/okno_frozen_v_pr_218/model/pr_window.sh), чтобы
# реализацию можно было сверять с эталоном построчно; отличается только
# передача имени чека: аргументом, а не переменной другого файла.
#
# ОТКАЗЫ — ИМЕНОВАННЫЕ (rc 1), никогда пустое зелёное: неизвестная или
# подменённая основа, shallow и недоступный origin не превращаются в «чистое
# окно» (инвариант 2).
pr_refuse() { printf 'PR_WINDOW_%s\n' "$1" >&2; exit 1; }

# pr_verdict <дерево> <путь> — ТЕЛО ВЕРДИКТА ИЗ ЗАПИСИ ДЕРЕВА.
#
# ГРАНИЦА — доказанное отсутствие записи пути в УСПЕШНО прочитанном дереве, а не
# пустая строка тела и не любой ненулевой rc Git (arbiter 218, Б-1). Три состояния
# РАЗНЫ: записи нет · запись есть, но блоб непрочитан · запись есть и тело пусто.
# Канон чтения — `ls-tree -r -z --full-tree` с literal-pathspec: он отдаёт запись
# (режим, тип, OID) и НЕ читает сам блоб, поэтому отсутствие записи доказывается
# успешным чтением дерева, а отказ чтения дерева — отказом, а не отсутствием.
# Ошибка чтения дерева, разбора записи или блоба — именованный отказ
# PR_WINDOW_TAG_UNREADABLE (rc 1), а не пустое зелёное (инвариант 2).
#
# Результат — ГЛОБАЛЬНЫЕ PR_VERDICT_PRESENT (0 — записи нет, 1 — запись есть) и
# PR_VERDICT_BODY: команда в подстановке потеряла бы статус pr_refuse.
# shellcheck disable=SC2034
pr_verdict() {
  local tree="$1" path="$2" row record metadata found_path mode type oid extra
  PR_VERDICT_PRESENT=0
  PR_VERDICT_BODY=""
  row="$(mktemp "$ROOT/tmp/pr-verdict.XXXXXX")" || pr_refuse TEMP_UNAVAILABLE
  if ! g ls-tree -r -z --full-tree "$tree" -- ":(literal)$path" > "$row"; then
    rm -f "$row"; pr_refuse TAG_UNREADABLE
  fi
  # Отказ удаляет приватный временный файл и выходит; вход он не переписывает.
  # shellcheck disable=SC2094
  while IFS= read -r -d '' record; do
    # Ровно одна запись: две записи одного пути — неразобранное чтение, не вердикт.
    [ "$PR_VERDICT_PRESENT" -eq 0 ] || { rm -f "$row"; pr_refuse TAG_UNREADABLE; }
    case "$record" in *$'\t'*) ;; *) rm -f "$row"; pr_refuse TAG_UNREADABLE ;; esac
    metadata="${record%%$'\t'*}"; found_path="${record#*$'\t'}"
    IFS=' ' read -r mode type oid extra <<< "$metadata"
    if [ "$found_path" != "$path" ] || [ "$type" != blob ] || [ -n "$extra" ] ||
       [[ ! "$oid" =~ ^[0-9a-f]{40,64}$ ]]; then
      rm -f "$row"; pr_refuse TAG_UNREADABLE
    fi
    case "$mode" in 100644|100755) ;; *) rm -f "$row"; pr_refuse TAG_UNREADABLE ;; esac
    PR_VERDICT_PRESENT=1
    # Блоб читается по полученному OID, и его статус — часть решения: непрочитанный
    # блоб — отказ, а не пустое тело.
    PR_VERDICT_BODY="$(g cat-file -p "$oid")" || { rm -f "$row"; pr_refuse TAG_UNREADABLE; }
  done < "$row"
  rm -f "$row"
}

# pr_prepare <имя-чека> — зафиксировать окно PR: HEAD, main (origin), merge-base,
# свои коммиты и их дельты. Печатает свидетельство выбора режима (`pr: …`) в
# stderr; stdout остаётся пустым.
pr_prepare() {
  local name="$1"
  local shallow remote base head bases c row p
  local merge_mode=-c
  shallow="$(g rev-parse --is-shallow-repository)" || pr_refuse HISTORY_UNREADABLE
  [ "$shallow" = false ] || pr_refuse SHALLOW
  head="$(g rev-parse --verify 'HEAD^{commit}')" || pr_refuse HEAD_UNREADABLE
  base="$(g rev-parse --verify 'refs/remotes/origin/main^{commit}' 2>/dev/null)" || pr_refuse BASE_MISSING
  remote="$(g ls-remote --exit-code origin refs/heads/main)" || pr_refuse ORIGIN_UNAVAILABLE
  [ "$remote" = "$base"$'\trefs/heads/main' ] || pr_refuse BASE_UNTRUSTED
  bases="$(g merge-base --all "$base" "$head")" || pr_refuse BASE_UNRELATED
  case "$bases" in ''|*$'\n'*) pr_refuse BASE_AMBIGUOUS ;; esac
  PR_HEAD="$head"; PR_MAIN="$base"; PR_BASE="$bases"
  PR_COMMITS="$(g rev-list --reverse "$head" --not "$base")" || pr_refuse HISTORY_UNREADABLE
  declare -gA PR_PATHS=() PR_MD=() PR_CHANGE=()
  while IFS= read -r c; do
    [ -n "$c" ] || continue
    # -c: только пути, результат которых отличается от КАЖДОГО родителя. Импорт
    # main не является новой правкой PR; при этом все не-main боковые коммиты
    # остаются в PR_COMMITS.
    row="$(mktemp "$ROOT/tmp/pr-paths.XXXXXX")" || pr_refuse TEMP_UNAVAILABLE
    if ! g diff-tree --root -r "$merge_mode" --no-commit-id --no-renames --name-only -z "$c" > "$row"; then
      rm -f "$row"; pr_refuse DELTA_UNREADABLE
    fi
    while IFS= read -r -d '' p; do
      PR_PATHS["$p"]=1; PR_CHANGE["$c:$p"]=1
    done < "$row"
    # M/D — те же пути, что устава: добавление нового контракта свободно.
    if ! g diff-tree --root -r "$merge_mode" --no-commit-id --no-renames --diff-filter=MD --name-only -z "$c" > "$row"; then
      rm -f "$row"; pr_refuse DELTA_UNREADABLE
    fi
    while IFS= read -r -d '' p; do PR_MD["$c:$p"]=1; done < "$row"
    rm -f "$row"
  done <<< "$PR_COMMITS"
  printf 'pr: %s main=%s base=%s head=%s\n' "$name" "$PR_MAIN" "$PR_BASE" "$PR_HEAD" >&2
}

# pr_owner_carriers — СУД НОСИТЕЛЯ ПОЛНОМОЧИЯ В ОКНЕ PR (контракт 228, И5; Rev218 Б-1).
# registry/owner-overrides.tsv — уставный источник полномочия: его добавление,
# изменение, удаление, переименование и merge-дельта требуют строки РАЗРЕШИЛ-ВЛАДЕЛЕЦ
# с ЭТИМ путём в теле ТОГО ЖЕ коммита. Суд — ТЕМ ЖЕ предикатом razreshil, что и вне PR:
# для носителя razreshil не смотрит grandfather/permit самого реестра (guard выше), а
# публикационное освобождение 210 здесь не применяется вовсе. pr_charter носитель НЕ
# дублирует (там он пропущен): этот суд идёт БЕЗ MD-фильтра, поэтому добавление (A) и
# промежуточное внесение с последующим удалением не ускользают, как ускользали в
# pr_charter (Rev218 Б-1: ветка сама вносила реестр с permit на свою неразрешённую
# правку устава и амнистировала себя).
#
# ДЕЛЬТА MERGE — COMBINED КО ВСЕМ РОДИТЕЛЯМ (инвариант 3, И3): носитель судится
# той же combined-дельтой, что и перечисление окна в pr_prepare. У честной пары
# «разрешённая собственная правка + update-branch поверх main» combined-дельта
# merge пуста — rc 0 (И5): строка РАЗРЕШИЛ в теле такого merge не требуется.
# Чтение предковости родителей против main СОХРАНЯЕТСЯ fail-closed (С-7): rc > 1
# у merge-base --is-ancestor — именованный отказ PR_WINDOW_HISTORY_UNREADABLE,
# не молчаливый combined-fallback; сам результат предковости выбор дельты не
# меняет. Ошибки git — именованный отказ (инвариант 2), никогда не чистое окно.
#
# Имя отказа суда — СВОЁ (PR_WINDOW_CARRIER_UNREADABLE, а не DELTA_UNREADABLE
# pr_prepare): не прочитан ПЕРЕЧЕНЬ ДЕЛЬТЫ НОСИТЕЛЯ — другой предмет, чем перечисление
# окна в pr_prepare. Разные чтения не делят один диагноз: отказ суда не делает
# неотличимым мутант, снимающий отказ перечисления окна (production_mutants
# delta-errors-clean), и точнее называет свой предмет.
pr_owner_carriers() {
  local c parents parent owner_row p ancestor_rc
  local carrier=registry/owner-overrides.tsv
  g rev-parse --verify --quiet refs/tags/ustav/1 >/dev/null || return 0
  while IFS= read -r c; do
    [ -n "$c" ] || continue
    if g merge-base --is-ancestor "$c" refs/tags/ustav/1; then continue; fi
    parents="$(g show -s --format=%P "$c")" || pr_refuse HISTORY_UNREADABLE
    # Предковость родителей против main читается fail-closed (С-7): rc > 1 —
    # именованный отказ, не молчаливый combined-fallback. Результат предковости
    # дельту НЕ выбирает — носитель судится combined ко ВСЕМ родителям (И3).
    case "$parents" in
      *" "*)
        for parent in $parents; do
          ancestor_rc=0
          g merge-base --is-ancestor "$parent" "$PR_MAIN" || ancestor_rc=$?
          case "$ancestor_rc" in
            0) break ;;
            1) ;;
            *) pr_refuse HISTORY_UNREADABLE ;;
          esac
        done
        ;;
    esac
    owner_row="$(mktemp "$ROOT/tmp/pr-owner.XXXXXX")" || pr_refuse TEMP_UNAVAILABLE
    if ! g diff-tree --root -r -c --no-commit-id --no-renames --name-only -z "$c" -- "$carrier" > "$owner_row"; then
      rm -f "$owner_row"; pr_refuse CARRIER_UNREADABLE
    fi
    # Отказ удаляет приватный временный файл и выходит; вход он не переписывает.
    # shellcheck disable=SC2094
    while IFS= read -r -d '' p; do
      # Pathspec ограничен носителем: любая иная запись — сломанный протокол, не вердикт.
      [ "$p" = "$carrier" ] || { rm -f "$owner_row"; pr_refuse CARRIER_UNREADABLE; }
      if ! razreshil "$c" "$carrier"; then
        bad "уставной документ изменён без разрешения владельца: $carrier в ${c:0:8}"
      fi
    done < "$owner_row"
    rm -f "$owner_row"
  done <<< "$PR_COMMITS"
  # fails — счётчик отказов вызывающего барьера.
  # shellcheck disable=SC2154
  [ "$fails" -eq 0 ]
}

# pr_collect <каталог> <номер> [дерево] — пути замороженных артефактов этого
# номера в указанном дереве (по умолчанию — HEAD ветки; уже сужено до
# документов каталога и номера). Третий аргумент — дерево коммита-основания
# СОБСТВЕННОЙ заморозки: её артефакт не исчезает из области из-за отсутствия
# пути на HEAD (инвариант 4).
pr_collect() {
  local dir="$1" number="$2" row path tree="${3:-$PR_HEAD}"
  row="$(mktemp "$ROOT/tmp/pr-scope.XXXXXX")" || pr_refuse TEMP_UNAVAILABLE
  if ! g ls-tree -r -z --name-only "$tree" -- "$dir/" > "$row"; then
    rm -f "$row"; pr_refuse SCOPE_UNREADABLE
  fi
  while IFS= read -r -d '' path; do
    case "$path" in "$dir/$number-"*.md) PR_FROZEN_PATHS["$path"]=1 ;; esac
  done < "$row"
  rm -f "$row"
}

# pr_files — ОБЛАСТЬ ЗАМОРОЗКИ PR: планы и контракты, затронутые СОБСТВЕННОЙ
# историей ветки, плюс артефакты затронутых вердиктов и заморозок, чей
# коммит-основание сам принадлежит окну. Нетронутый старый черновик на
# отстающей ветке в область не попадает и поздним тегом соседнего main не
# сверяется (инвариант 4).
pr_files() {
  local p c t n dir tags
  declare -gA PR_FROZEN_PATHS=()
  for p in "${!PR_PATHS[@]}"; do
    case "$p" in
      contracts/*.md|plans/*.md) PR_FROZEN_PATHS["$p"]=1 ;;
      verdicts/critic/contracts-*-v*.md|verdicts/critic/plans-*-v*.md)
        n="${p#verdicts/critic/}"; dir="${n%%-*}"; n="${n#*-}"; n="${n%%-*}"
        pr_collect "$dir" "$n"
        ;;
    esac
  done
  # Заморозка, поставленная на СОБСТВЕННЫЙ коммит ветки, — сама в области:
  # её основание принадлежит окну.
  tags="$(g for-each-ref --format='%(refname)' refs/tags/frozen/)" || pr_refuse TAGS_UNREADABLE
  while IFS= read -r t; do
    [ -n "$t" ] || continue
    c="$(g rev-parse --verify "$t^{commit}")" || pr_refuse TAG_UNREADABLE
    case $'\n'"$PR_COMMITS"$'\n' in *$'\n'"$c"$'\n'*)
      n="${t#refs/tags/frozen/}"; dir="${n%%/*}"; n="${n#*/}"; n="${n%%/*}"
      pr_collect "$dir" "$n"
      # И ДЕРЕВО СОБСТВЕННОГО ОСНОВАНИЯ: импорт main может удалить артефакт с
      # HEAD, и без этого своя заморозка исчезла бы из области только из-за
      # отсутствия пути на HEAD (инвариант 4).
      pr_collect "$dir" "$n" "$c"
      ;;
    esac
  done <<< "$tags"
  for p in "${!PR_FROZEN_PATHS[@]}"; do
    printf '%s\n' "$p"
  done | LC_ALL=C sort
}

# pr_tags — теги заморозок, ЧЬИ артефакты в области PR. Остальные (чужие,
# поздние) в суд не входят: в области нет артефакта — нет и его заморозки.
pr_tags() {
  local t dir n f found tags
  tags="$(g for-each-ref --format='%(refname)' refs/tags/frozen/)" || pr_refuse TAGS_UNREADABLE
  while IFS= read -r t; do
    [ -n "$t" ] || continue
    n="${t#refs/tags/frozen/}"; dir="${n%%/*}"; n="${n#*/}"; n="${n%%/*}"
    found=0
    while IFS= read -r f; do
      case "$f" in "$dir/$n-"*.md) found=1 ;; esac
    done < "$TMP/files"
    [ "$found" -eq 0 ] || printf '%s\n' "$t"
  done <<< "$tags"
}

# pr_changes — НОСИТЕЛИ правки пути $f: собственные коммиты окна, менявшие
# этот путь и не предшествующие заморозке v$vmax. $f, $dir, $NNN и $vmax —
# переменные цикла вызывающего барьера (динамическая область bash).
pr_changes() {
  local c
  while IFS= read -r c; do
    [ -n "$c" ] || continue
    [ -n "${PR_CHANGE[$c:$f]+set}" ] || continue
    # shellcheck disable=SC2154
    if g merge-base --is-ancestor "$c" "refs/tags/frozen/$dir/$NNN/$vmax"; then continue; fi
    printf '%s\n' "$c"
  done <<< "$PR_COMMITS"
}

# pr_charter — суд устава по окну PR: те же библиотечные предикаты (уставной
# класс, разрешение владельца, освобождение публикацией заморозки) и та же
# per-document точка отсчёта (первая заморозка файла), что и вне PR. Собственная
# правка без разрешения — отказ; разрешение на одном пути не оправдывает другой.
pr_charter() {
  local c p since n membership_rc publication_rc
  local changes=0 excused=0
  declare -gA PR_DOCS=()
  g rev-parse --verify --quiet refs/tags/ustav/1 >/dev/null || skip 'устав не введён'
  while IFS= read -r c; do
    [ -n "$c" ] || continue
    for p in "${!PR_PATHS[@]}"; do
      # НОСИТЕЛЬ ПОЛНОМОЧИЯ (контракт 228, И5) здесь НЕ судится: у него отдельный
      # суд pr_owner_carriers — без MD-фильтра (A/M/D, combined-дельта merge) и без
      # публикационного освобождения, которое этому пути запрещено.
      [ "$p" != registry/owner-overrides.tsv ] || continue
      [ -n "${PR_MD[$c:$p]+set}" ] || continue
      membership_rc=0; is_charter_path "$p" "$ROOT" || membership_rc=$?
      [ "$membership_rc" -ne 2 ] || pr_refuse SCOPE_UNREADABLE
      [ "$membership_rc" -eq 0 ] || continue
      PR_DOCS["$p"]=1
      case "$p" in
        AGENTS.md|ROADMAP.md) since=refs/tags/ustav/1 ;;
        *) n="${p##*/}"; n="${n%%-*}"; since="refs/tags/frozen/${p%%/*}/$n/1" ;;
      esac
      if g merge-base --is-ancestor "$c" "$since"; then continue; fi
      changes=$((changes + 1))
      if razreshil "$c" "$p"; then
        excused=$((excused + 1))
        ok "уставной документ изменён с разрешения владельца: $p в ${c:0:8}"
      else
        publication_rc=0; charter_frozen_publication "$c" "$p" "$ROOT" || publication_rc=$?
        if [ "$publication_rc" -eq 0 ]; then
          excused=$((excused + 1))
          ok "уставной документ внесён публикацией заморозки: $p в ${c:0:8}"
        elif [ "$publication_rc" -eq 2 ]; then
          bad "не могу проверить публикацию заморозки: $p в ${c:0:8} — проверьте origin, тег и объекты git"
        else
          bad "уставной документ изменён без разрешения владельца: $p в ${c:0:8} — тело коммита обязано нести строку «РАЗРЕШИЛ-ВЛАДЕЛЕЦ: $p <причина>» в первой колонке"
        fi
      fi
    done
  done <<< "$PR_COMMITS"
  printf '\nуставных документов в окне PR: %d · изменений в них: %d · с разрешения: %d\n' \
    "${#PR_DOCS[@]}" "$changes" "$excused" >&2
  # fails — счётчик отказов вызывающего барьера.
  # shellcheck disable=SC2154
  [ "$fails" -eq 0 ]
}

# ── ИМПОРТ КАК БИБЛИОТЕКА ────────────────────────────────────────────────────
# Когда скрипт импортируется (`CHARTER_LIB=1 source check_charter.sh`),
# определяются функции `is_charter_path`, `charter_diff_paths`, `razreshil`,
# `charter_frozen_publication`
# и работа завершается. Иначе — основной код. `set -e` основного скрипта НЕ
# снимается: check_staged не должен падать на rc=1 от `razreshil` (это «нет
# разрешения», а не сбой).
if [ "${CHARTER_LIB:-}" = "1" ]; then
  return 0 2>/dev/null || exit 0
fi

# ── РЕЖИМ PR (контракт 218, инвариант 1) ─────────────────────────────────────
# Режим выбирает СОБЫТИЕ или явный --pr; имя ветки, владелец и detached HEAD на
# решение не смотрят. Push и локальный вызов без --pr сохраняют прежний режим
# (полный обход, --oracle, --incr) — здесь ничего не меняется.
# Явный --pr снимается из аргументов: иначе он стал бы позиционным корнем и
# «cd: --: invalid option».
PR_ACTIVE=0
[ "${GITHUB_EVENT_NAME:-}" != pull_request ] || PR_ACTIVE=1
__pr_args=()
for __pr_arg in "$@"; do
  if [ "$__pr_arg" = --pr ]; then PR_ACTIVE=1; else __pr_args+=("$__pr_arg"); fi
done
set -- "${__pr_args[@]}"
unset __pr_args __pr_arg

# Режимы (контракт 113, инв. 1): `--oracle <корень>` — ПРЕСЛОВУТЫЙ ПОЛНЫЙ ОБХОД
# (бывшая единственная семантика; эталон дифференциала, инструмент судей/аудита);
# умолчание и `--incr <кеш>` — БЫСТРЫЙ режим (вариант (в): одиночный
# `git log --name-only --no-renames --diff-filter=MD --diff-merges=first-parent`).
# `--oracle` снимается ДО разбора `--incr` (ордера не смешиваются: `--oracle`
# читает всю историю — окно кеша к нему не применяется; хук check_staged и CI
# legkij-лейн зовут барьер БЕЗ `--oracle` и БЕЗ пересечения).
ORACLE=0
__charter_args=()
for __arg in "$@"; do
  case "$__arg" in
    --oracle) ORACLE=1 ;;
    *)         __charter_args+=("$__arg") ;;
  esac
done
set -- "${__charter_args[@]}"
unset __charter_args __arg

# Разбор `--incr <кеш>` из аргументов. Кеш-отказ — именованный rc 1.
# Грамматика `--incr` (включая (в′) — кеш сторонней линии) живёт В lib_incr.sh
# (контракт 083, инв. 6: «грамматика живёт в scripts/lib_incr.sh, чеки несут
# её побайтово через вызов библиотеки; переизобретение в чеке = провал»).
# Раньше здесь был локальный pre-parse для ветви (в′) — убран: incr_parse теперь
# сам обрабатывает (в′) (полный прогон с маркером, INCR_CACHE сохраняется для
# incr_finish — сеяние свой линии на зелёном).
incr_parse "$@"
[ "$INCR_RC" -eq 0 ] || { incr_fail; exit 1; }
set -- "${INCR_REST[@]}"

ROOT="$(cd "${1:-"$SELF_DIR/.."}" && pwd)"
INCR_GIT_ROOT="$ROOT"

fails=0
ok()   { printf '  ok   %s\n' "$*" >&2; }
bad()  { fails=$((fails + 1)); printf '  FAIL %s\n' "$*" >&2; }
skip() { printf 'NOT_IMPLEMENTED: %s\n' "$*" >&2; exit 2; }

command -v git >/dev/null 2>&1 || skip "нет git — историю устава прочитать нечем"
git -C "$ROOT" rev-parse --git-dir >/dev/null 2>&1 || skip "$ROOT не репозиторий git"
git -C "$ROOT" rev-parse --verify HEAD >/dev/null 2>&1 || skip "в $ROOT нет ни одного коммита"

g() { git -C "$ROOT" "$@"; }

# ИСТОЧНИК ПОЛНОМОЧИЯ ПРОВЕРЯЕТСЯ ДО СУДА (контракт 228, И3): битый или нечитаемый
# реестр — ОТКАЗ, а не «исключений нет». Проверка идёт ДО применения любого
# исключения, и поздняя ошибка не скрывается ранним совпадением.
owner_override_validate || exit 1

# ── ОКНО PR — СУД СВОЕЙ ИСТОРИИ (контракт 218) ───────────────────────────────
# В PR-режиме судится СВОЁ окно ветки (merge-base..HEAD против origin/main), а не
# обход всей истории до HEAD: чужие коммиты main и поздние теги соседей в суд не
# входят, а собственные правки — входят, включая боковые коммиты и merge с
# собственным эффектом. Восстановленный --incr-кеш окно PR не сужает и не
# продвигается (разделение PR/full в scripts/lib_incr.sh).
if [ "$PR_ACTIVE" = "1" ]; then
  mkdir -p "$ROOT/tmp"
  pr_prepare check_charter
  # НОСИТЕЛЬ ПОЛНОМОЧИЯ — ДО обычного уставного суда (контракт 228, И5): отказ
  # его суда выходит сразу, суд pr_charter поверх амнистированного носителя
  # не начинается.
  pr_owner_carriers || exit 1
  pr_charter
  exit $?
fi

# Устав не введён — «нечем проверить», а не «проверено». Это ЕДИНСТВЕННАЯ законная двойка барьера:
# до акта введения у него нет точки, с которой считать историю.
g rev-parse --verify --quiet 'refs/tags/ustav/1' >/dev/null \
  || skip "устав не введён — создайте тег ustav/1 последним коммитом документных правок"

# ── ПУСТОЕ ОКНО — РАННИЙ ВЫХОД (контракт 217) ────────────────────────────────
# Валидированное инкрементальное окно, у которого БАЗА равна зафиксированному
# HEAD, судить нечего: множество коммитов пусто. Тогда область устава НЕ строится
# вовсе — ни ls-tree документов, ни обход тегов реестра (for-each-ref), ни git log
# истории: стоимость пустого окна не зависит ни от числа уставных документов, ни
# от длины истории.
#
# УСЛОВИЕ — РОВНО равенство валидированных INCR_BASE и INCR_HEAD, а не «INCR_N=0»:
# счётчик не доказательство, а полный режим (INCR_MODE=full) с начальным N=0
# пустым окном НЕ является. Строгий предок HEAD — непустое окно: суд идёт ниже,
# без этого раннего выхода. Ветвь допуска требует ОДНОВРЕМЕННО успешного разбора
# --incr (INCR_RC=0 выше) и равенства базы зафиксированному HEAD; неизвестный
# объект, не-предок и отсутствующий кеш разобраны в lib_incr и сюда не доходят.
#
# Кеш-семантика прежняя (контракт 083): штатный атомарный писатель incr_finish 0
# перезаписывает кеш ровно на `<полный HEAD>\n` (нормализация: и HEAD с LF, и
# HEAD без LF дают один и тот же кеш — наблюдается байт кеша, не mtime/inode).
# stdout пуст; stderr — ровно прежний маркер 083
# «incr: check_charter судит <base:8>..<head:8> (0 коммитов)»: его печатает
# incr_parse, новых строк здесь не печатается.
#
# Перед ранним выходом остаются ДЕШЁВЫЕ отказы (нет git / не репозиторий / нет
# HEAD / устав не введён): они O(1) и историю не обходят. Обход тегов реестра и
# разведка документов — ЗА ранним выходом.
#
# СТОРОННЯЯ ЛИНИЯ (контракт 267, И1): при кеше сторонней линии база окна — merge-base
# (кеш, HEAD), и она МОЖЕТ совпасть с HEAD (кес впереди HEAD, H≤C → B=H). Тогда
# «пустое окно» НЕ доказуемо: база — не свидетельство прежнего суда ни одного
# сегодняшнего документа, и early-выход 217 здесь был бы амнистией. Поэтому при
# INCR_FOREIGN=1 ранний выход НЕ применяется — суд идёт по общему правилу Frontier
# (сертификат документа → диапазон f), и решает не «окно пусто», а документ.
if [ "${INCR_MODE:-full}" = "incr" ] && [ "$INCR_BASE" = "$INCR_HEAD" ] \
   && [ "${INCR_FOREIGN:-0}" != "1" ]; then
  incr_finish 0
  exit 0
fi

for prefix in ustav/ frozen/; do
  state="$(registry_state "$ROOT" "$prefix")"
  case "$state" in
    full|unknown-remote) ;;
    *)
      printf 'ОТКАЗ: реестр устава (refs/tags/%s*) недоступен: %s\n' "$prefix" "$state" >&2
      printf 'Лечится: %s\n' "$(registry_cure "$state")" >&2
      exit 1
      ;;
  esac
done

mkdir -p "$ROOT/tmp"
TMP="$(mktemp -d "$ROOT/tmp/charter.XXXXXX")"
trap 'rm -rf "$TMP"' EXIT


# ── область: файл → диапазон, с которого он уставной ──────────────────────────
# У AGENTS.md и ROADMAP.md точка одна — тег `ustav/1`. У планов и контрактов своя у каждого:
# ПЕРВАЯ его заморозка. Общий диапазон здесь был бы ложью о предмете: до заморозки файл черновик.
#
# ФОРМАТ ФАЙЛА ПАР — NUL (контракт 210): пара «путь, since» записывается двумя
# NUL-записями подряд. Имя пути с TAB/LF/кавычкой не может разорвать пару и не
# может стать вторым полем: читается `IFS= read -r -d ''` по записям.
: > "$TMP/pairs"
# Реестр решений владельца — ТОЖЕ уставный документ (контракт 228, И5): его правка
# требует разрешения владельца, как правка любого другого устава.
for f in AGENTS.md ROADMAP.md registry/owner-overrides.tsv; do
  g cat-file -e "HEAD:$f" 2>/dev/null || continue
  printf '%s\0%s\0' "$f" 'ustav/1' >> "$TMP/pairs"
done

# Ошибка ls-tree — именованный отказ, не пустая область: непрочитанное дерево
# plans/contracts не равно «уставных документов там нет» (контракт 992).
# Имена области читаются NUL-транспортом (`ls-tree -z`, контракт 210): запись с
# кавычкой/пробелом/control-байтом остаётся ОДНИМ именем, а не текстом с
# кавычками (прежний `core.quotePath=false` закрывал только non-ASCII-подкласс —
# двойной механизм не оставляем).
lt_rc=0
g ls-tree -r -z --name-only HEAD -- ':(literal)plans/' ':(literal)contracts/' > "$TMP/ls-raw" 2>/dev/null || lt_rc=$?
if [ "$lt_rc" -ne 0 ]; then
  bad "область устава (plans/, contracts/) не читается (ls-tree rc=$lt_rc): проверить невозможно — git fsck и повтор"
  incr_finish 1
  exit 1
fi
LC_ALL=C sort -z "$TMP/ls-raw" > "$TMP/docs"
while IFS= read -r -d '' f; do
  [ -n "$f" ] || continue
  case "$f" in *.md) ;; *) continue ;; esac
  dir="${f%%/*}"; base="${f##*/}"
  [ "$dir/$base" = "$f" ] || continue
  ARTIFACT_NUMBER=""
  rc=0
  parse_artifact_basename "$base" || rc=$?
  [ "$rc" -eq 0 ] && [ -n "${ARTIFACT_NUMBER:-}" ] || continue
  NNN="$(printf '%03d' "$ARTIFACT_NUMBER")"
  # Уставным файл становится с ПЕРВОЙ заморозки; нет её — он черновик и здесь не предмет.
  g rev-parse --verify --quiet "refs/tags/frozen/$dir/$NNN/1" >/dev/null || continue
  printf '%s\0%s\0' "$f" "frozen/$dir/$NNN/1" >> "$TMP/pairs"
done < "$TMP/docs"

# ── обход ─────────────────────────────────────────────────────────────────────
# Два режима (контракт 113, инвариант 1): `--oracle` — побайтово прежний обход
# (полный О(уставные пары × коммиты), эталон дифференциала и судей; вызовы
# приёмки `_krasnye_113.sh` через `--oracle`); умолчание/быстрый — вариант (в):
# одиночный `git log --name-only --no-renames --diff-filter=MD
# --diff-merges=first-parent HEAD` с матчингом per-document (зеркало 083:
# окно кеша ПО ДОКУМЕНТУ, глобальная обрезка запрещена). Общая пред-разведка
# (пары, реестр, ustav/1) — выше, без изменений: она ОБЩАЯ для обоих режимов.
# УСТАВНЫЙ ИСТОЧНИК ПОЛНОМОЧИЯ (контракт 228, И5): registry/owner-overrides.tsv —
# не данные, а уставный документ. Его добавление, изменение, удаление, переименование
# и merge-дельта требуют строки РАЗРЕШИЛ-ВЛАДЕЛЕЦ, НАЗЫВАЮЩЕЙ ЭТОТ ПУТЬ, в теле
# ТОГО ЖЕ коммита; разрешение другого пути не годится. Проверка ОТДЕЛЬНАЯ от пар-списка:
# строка данных о самом носителе разрешением НЕ является — носитель полномочия не
# снимает защиту с себя сам.
# ПЕРЕЧИСЛЕНИЕ НОСИТЕЛЯ — СТРОГИЙ SHA-ПРОТОКОЛ (контракт 228, Б-1):
# `-s` ОБЯЗАТЕЛЕН: `--diff-merges=first-parent` включает печать патчей merge-коммитов
# к %H, и патчные строки попадали бы в перечень носителей мусором — каждая no-op'ом
# (rev-parse отказа: «fatal: ambiguous argument …»), но перечень обязан быть перечнем
# КОММИТОВ, а не «строк, из которых выживают только похожие на хеш». Тот же флаг и та
# же причина — в scripts/check_zones.sh и scripts/check_contract_frozen.sh.
# `--diff-merges=first-parent` сохранён: merge-дельта носителя обязана пройти суд
# носителем — своя строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле ТОГО ЖЕ merge-коммита (И5);
# дельта из суда НЕ исключается.
# Протокол перечисления — тот же, что в быстром режиме ниже: строка записи = ПОЛНЫЙ
# SHA коммита (40 hex sha1 либо 64 hex sha256); строка, которая не SHA, — не
# идентичность коммита: судить её как коммит нельзя, и молчать о ней нельзя (сломанный
# протокол перечисления — непроверенная история, а не «история без нарушений»).
owner_log_rc=0
owner_file_commits="$(g log --format=%H -s --no-renames --diff-merges=first-parent ustav/1..HEAD -- registry/owner-overrides.tsv 2>/dev/null)" || owner_log_rc=$?
if [ "$owner_log_rc" -ne 0 ]; then
  bad "перечисление коммитов носителя не читается (git log rc=$owner_log_rc): проверить невозможно — git fsck и повтор"
  owner_file_commits=""
fi
while IFS= read -r owner_c; do
  [ -n "$owner_c" ] || continue
  case "${#owner_c}:$owner_c" in
    40:*|64:*) case "$owner_c" in *[!0-9a-f]*) bad "неверный коммит git log носителя: «$owner_c»"; continue ;; esac ;;
    *) bad "неверный коммит git log носителя: «$owner_c»"; continue ;;
  esac
  # НОСИТЕЛЬ — ЭТО ФАКТИЧЕСКАЯ ДЕЛЬТА, А НЕ САМО ПЕРЕЧИСЛЕНИЕ (контракт 228, И5):
  # `git log --diff-merges=first-parent` называет и merge-коммиты, чья дельта
  # относительно ПЕРВОГО родителя ПУСТА — носитель пришёл в merge из побочной
  # ветки и против первого родителя не менялся. Такой merge носителем НЕ
  # является: судить его нечем, а требование строки РАЗРЕШИЛ-ВЛАДЕЛЕЦ в его теле
  # было бы ложным обвинением merge-коммита, который файл не менял (живой
  # пример: 349d358c8 — дельта носителя пришла из побочной ветки, first-parent
  # diff пуст).
  # Merge, который носитель ПРОТИВ первого родителя МЕНЯЕТ, судится как прежде:
  # своя строка РАЗРЕШИЛ-ВЛАДЕЛЕЦ в теле ТОГО ЖЕ merge-коммита (И5), дельта из
  # суда НЕ исключается. Коммиты побочной ветки перечисляются и судятся САМИ:
  # санкция merge не заменяет санкцию коммита, который носитель менял.
  # Направление fail-closed сохранено: НЕПРОЧИТАННАЯ дельта (git diff rc>1) НЕ
  # пропускает носитель молча — такой merge судится как прежде, и «git не смог
  # сравнить» не превращается в «файл не менялся».
  case "$(g show -s --format=%P "$owner_c")" in
    *" "*)
      if g diff --quiet "$owner_c^1" "$owner_c" -- registry/owner-overrides.tsv; then
        continue
      fi
      ;;
  esac
  if ! razreshil "$owner_c" registry/owner-overrides.tsv; then
    bad "уставной документ изменён без разрешения владельца: registry/owner-overrides.tsv в ${owner_c:0:8}"
  fi
done <<<"$owner_file_commits"
# ── ИНДЕКС ИСТОРИИ 113 — ОДИН обход, ДВА потребителя ─────────────────────────
# Контракт 267, Frontier: «Production переиспользует индекс 113, не делает новый
# log на каждую пару». Индекс — перечень событий истории (first-parent M/D, без
# pathspec), построенный ОДИН раз и читаемый ДВУМЯ потребителями: сертификатом
# Frontier (кеш сторонней линии) и быстрым судом ниже. Прежняя форма делала
# ВТОРОЙ обход той же достижимой истории (`git log … <B>` ради сертификата) — на
# чужом кеше одна и та же история обходилась дважды. Теперь обход ОДИН, а
# принадлежность события окну S..B решается дешёвыми проверками достижимости.
#
# Файл индекса — единственный источник событий для обеих ветвей. В режиме
# --oracle индекс нужен сертификату (тот же предикат Frontier); собственный
# побайтовый обход оракула остаётся независимой моделью и свой перечень строит
# сам, по парам.
__ch_lr=0
if [ "$ORACLE" != "1" ] || [ "${INCR_FOREIGN:-0}" = "1" ]; then
  g log -z --format=%x00%H --name-only \
      --no-renames --diff-filter=MD --diff-merges=first-parent HEAD \
      > "$TMP/log-data" 2>/dev/null || __ch_lr=$?
fi
# СЕРТИФИКАТ ПРИЗНАЧНОСТИ ОКНА (контракт 267, Frontier): база окна при кеше сторонней
# линии — merge-base(кеш, HEAD), но это кандидат базы, а НЕ свидетельство прежнего
# суда каждого сегодняшнего документа. Для документа f с since=S: при S≤B и
# отсутствии судимых first-parent M/D f в S..B диапазон f — B..H; иначе f сохраняет
# S..H (законная правка A≤B пересуживается в полном диапазоне, чистый D сужается).
# Ошибка чтения сертификата — fail-closed: диапазон f остаётся полным.
#
# ПЕРЕЧИСЛЕНИЕ СОБЫТИЙ — ТОТ ЖЕ ИНДЕКС 113, что у суда (построен ОДИН раз выше):
# дельта merge считается по ПЕРВОМУ родителю (`--diff-merges=first-parent`), фильтр
# M/D, `--no-renames`. Отличие от прежней формы — ОТСУТСТВИЕ pathspec: с pathspec Git
# упрощает историю (TREESAME) и прячет land-merge `--no-ff` (M^1 — предок заморозки
# S, M^2 = S, дерево M по пути равно S). Такой merge судит полный обход (дельта по
# первому родителю), а pathspec-перечисление его НЕ видит — и нарушение выпадало из
# окна: кеш сторонней линии давал rc 0 и писал кеш=HEAD там, где полный суд даёт
# rc 1. Поэтому события берутся ИЗ ИНДЕКСА 113 (тот же перечень, что читает быстрый
# суд) и фильтруются по документу В ПАМЯТИ: свой перечень сертификат НЕ строит —
# ни новый log на пару, ни второй обход истории.
# Per-документно проверяется одно: есть ли коммит события В ОКНЕ S..B — тогда
# документ сохраняет полный диапазон. Граница окна — дешёвые проверки
# достижимости (merge-base --is-ancestor от B и от S), а не перечисление истории.
# rc merge-base > 1 — тоже «событие есть»: непрочитанная связь не равна её
# отсутствию.
declare -A __incr_full_doc=()
declare -A __incr_base_ok=()
if [ "${INCR_FOREIGN:-0}" = "1" ]; then
  __cert_ok=1
  declare -A __cert_doc_commits=()
  if [ "$__ch_lr" -ne 0 ]; then
    # Индекс истории не прочитан — сертификат не прочитан (fail-closed ниже).
    __cert_ok=0
  else
    # ПРОТОКОЛ `git log -z --format=%x00%H --name-only` — тот же, что у индекса 113:
    # запись формата даёт ПУСТУЮ запись, следующую — sha коммита; имя пути идёт
    # следующей записью, и у ПЕРВОГО пути каждого коммита перед именем стоит ровно
    # один служебный LF от git. Имена читаются NUL-транспортом (контракт 210): имя с
    # control-байтом не может выдать себя за sha коммита.
    declare -A __cert_is_doc=()
    while IFS= read -r -d '' __cert_f && IFS= read -r -d '' __cert_since; do
      [ -n "$__cert_f" ] || continue
      __cert_is_doc["$__cert_f"]=1
    done < "$TMP/pairs"
    __cert_c=""
    # ЧТЕНИЕ ПРОТОКОЛА — ОДНИМ mapfile: NUL-записи берутся на C-скорости, разбор
    # идёт по тому же протоколу, что у индекса 113 (пустая запись → sha коммита,
    # дальше — имена путей; у ПЕРВОГО пути каждого коммита служебный LF).
    declare -a __cert_recs=()
    mapfile -d '' -t __cert_recs < "$TMP/log-data" || __cert_ok=0
    __cert_i=0
    while [ "$__cert_ok" -eq 1 ] && [ "$__cert_i" -lt "${#__cert_recs[@]}" ]; do
      __cert_rec="${__cert_recs[$__cert_i]}"
      __cert_i=$((__cert_i + 1))
      if [ -z "$__cert_rec" ]; then
        [ "$__cert_i" -lt "${#__cert_recs[@]}" ] || { __cert_ok=0; break; }
        __cert_rec="${__cert_recs[$__cert_i]}"
        __cert_i=$((__cert_i + 1))
        case "${#__cert_rec}:$__cert_rec" in
          40:*|64:*) case "$__cert_rec" in *[!0-9a-f]*) __cert_ok=0; break ;; esac ;;
          *) __cert_ok=0; break ;;
        esac
        __cert_c="$__cert_rec"
        continue
      fi
      [ -n "$__cert_c" ] || { __cert_ok=0; break; }
      __cert_p="${__cert_rec#$'\n'}"
      [ -n "${__cert_is_doc[$__cert_p]+set}" ] || continue
      __cert_doc_commits["$__cert_p"]="${__cert_doc_commits[$__cert_p]:-}$__cert_c"$'\n'
    done
  fi
  if [ "$__cert_ok" -ne 1 ]; then
    # Непрочитанный сертификат — fail-closed: КАЖДЫЙ документ сохраняет полный диапазон.
    while IFS= read -r -d '' __cert_f && IFS= read -r -d '' __cert_since; do
      [ -n "$__cert_f" ] || continue
      __incr_full_doc["$__cert_f"]=1
    done < "$TMP/pairs"
  else
    # Per-документно: (1) S≤B — документ вообще может сузиться до B; (2) есть ли
    # коммит события В ОКНЕ S..B — событие лежит в S..B, и документ сохраняет
    # полный диапазон. Факт (1) запоминается в __incr_base_ok: сужение проверяет
    # РОВНО тот же признак, поэтому второй раз он не спрашивается у git.
    #
    # СОБЫТИЕ ЛЕЖИТ В ОКНЕ S..B ⟺ оно достижимо из B и НЕ достижимо из S. Обе
    # связи — дешёвые вопросы git'у (merge-base --is-ancestor), а НЕ перечисление
    # истории: прежняя форма спрашивала только про S, потому что события были взяты
    # из отдельного обхода по B; теперь перечень — общий индекс 113 (события новее
    # B тоже в нём есть), и границу окна держит проверка достижимости от B.
    # rc merge-base: 0 — достижимо, 1 — недостижимо, >1 — связь НЕ прочитана →
    # fail-closed («событие есть», диапазон f полный): непрочитанная связь не
    # равна её отсутствию.
    #
    # ДЕШЁВЫЙ КЭШ достижимости от B: один коммит события встречается у нескольких
    # документов, а вопрос к git'у — один на коммит.
    declare -A __cert_in_b=()
    while IFS= read -r -d '' __cert_f && IFS= read -r -d '' __cert_since; do
      [ -n "$__cert_f" ] || continue
      if ! g merge-base --is-ancestor "$__cert_since" "$INCR_BASE" 2>/dev/null; then
        __incr_base_ok["$__cert_f"]=0
        __incr_full_doc["$__cert_f"]=1
        continue
      fi
      __incr_base_ok["$__cert_f"]=1
      __cert_hit=0
      while IFS= read -r __cert_cc; do
        [ -n "$__cert_cc" ] || continue
        # (a) событие ВНЕ окна, если оно НЕ достижимо из базы окна B
        __cert_b="${__cert_in_b[$__cert_cc]:-}"
        if [ -z "$__cert_b" ]; then
          __cert_brc=0
          g merge-base --is-ancestor "$__cert_cc" "$INCR_BASE" 2>/dev/null || __cert_brc=$?
          case "$__cert_brc" in
            0) __cert_b=1 ;;
            1) __cert_b=0 ;;
            *) __cert_b=2 ;;
          esac
          __cert_in_b["$__cert_cc"]="$__cert_b"
        fi
        [ "$__cert_b" -eq 0 ] && continue
        if [ "$__cert_b" -eq 2 ]; then
          # Связь с базой окна не прочитана — fail-closed: событие есть.
          __cert_hit=1
          break
        fi
        # (b) событие достижимо из B; в окне S..B оно, если НЕ достижимо из S
        __cert_src=0
        g merge-base --is-ancestor "$__cert_cc" "$__cert_since" 2>/dev/null || __cert_src=$?
        if [ "$__cert_src" -ne 0 ]; then
          __cert_hit=1
          break
        fi
      done <<< "${__cert_doc_commits[$__cert_f]:-}"
      [ "$__cert_hit" -eq 0 ] || __incr_full_doc["$__cert_f"]=1
    done < "$TMP/pairs"
  fi
  unset __cert_is_doc __cert_doc_commits __cert_recs __cert_in_b
fi
# ПРИЗНАК «S≤B» (сужение до базы окна для документа допустимо) — ОДИН вопрос на
# документ: сертификат сторонней линии уже спросил git и запомнил ответ в
# __incr_base_ok; в прочих режимах (кеш-предок, полный прогон) спрашиваем сами.
# Второй вопрос git'у означал бы удвоенную работу на той же истории.
__incr_since_le_base() {  # <путь> <since> → 0, если since — предок INCR_BASE
  if [ -n "${__incr_base_ok[$1]+set}" ]; then
    if [ "${__incr_base_ok[$1]}" = "1" ]; then return 0; fi
    return 1
  fi
  g merge-base --is-ancestor "$2" "$INCR_BASE" 2>/dev/null
}
docs=0; changes=0; excused=0
if [ "$ORACLE" = "1" ]; then
  # ── оракул: побайтово прежний (медленный) цикл по парам × коммиты ──
  while IFS= read -r -d '' f && IFS= read -r -d '' since; do
    [ -n "$f" ] || continue
    docs=$((docs + 1))
    doc_fails_before="$fails"
    # В incr-режиме (контракт 083, инв. 6) кеш = последний проверенный sha, и судимое
    # окно сужается до cache..HEAD. Полнота проверки та же — для каждого коммита
    # в окне проверяется та же логика, что и в полном режиме. «Since» уступает
    # место кешу, чтобы не смотреть заново уже проверенную историю.
    if [ "${INCR_MODE:-full}" = "incr" ]; then
      # Н-?? (контракт 083): since — ПЕРВАЯ заморозка ЭТОГО файла, INCR_BASE — общий
      # кеш чека. Если файл заморожен ПОСЛЕ кеша (since НЕ предок INCR_BASE), окно
      # обязано начинаться с заморозки, а не с кеша — иначе черновые commits ДО
      # заморозки попадут в проверяемое окно как «уставные без разрешения».
      # Сертификат Frontier (контракт 267): документ, в диапазоне since..INCR_BASE
      # которого есть судимые M/D, сохраняет свой диапазон — сужение не его.
      if [ -z "${__incr_full_doc[$f]+set}" ] \
         && __incr_since_le_base "$f" "$since"; then
        since="$INCR_BASE"
      fi
    fi
    # Все коммиты ВКЛЮЧАЯ merge (И-7). Удалён `--no-merges` — merge-коммит, вносящий уставную
    # дельту ТОЛЬКО в результат слияния, теперь судим по diff с ПЕРВЫМ родителем через
    # charter_diff_paths (там явный `<merge>^1 <merge>`; для не-merge это эквивалент
    # `diff-tree <c>`).
    # Ошибка rev-list — именованный FAIL, не пустой диапазон: непрочитанная история не равна
    # истории без нарушений (аудит 2026-10-16, тот же класс, что fail-open pre-push 9b14bac6).
    rl_rc=0
    g rev-list "$since..HEAD" > "$TMP/commits" 2>/dev/null || rl_rc=$?
    if [ "$rl_rc" -ne 0 ]; then
      bad "$f — история $since..HEAD не читается (rev-list rc=$rl_rc): проверить невозможно — git fetch и повтор"
      continue
    fi
    while IFS= read -r c; do
      [ -n "$c" ] || continue
      # `--no-renames` намеренно: иначе вердикт зависел бы от `diff.renames` в конфиге машины, то
      # есть мера меняла бы результат от настроек читателя.
      # Ошибка diff-tree — именованный FAIL, не «файл не менялся»: непрочитанная
      # дельта коммита не равна отсутствию изменений (контракт 992).
      dt_rc=0
      charter_diff_paths "$c" "$ROOT" > "$TMP/dpaths" 2>/dev/null || dt_rc=$?
      if [ "$dt_rc" -ne 0 ]; then
        bad "$f — дельта коммита ${c:0:8} не читается (diff-tree rc=$dt_rc): проверить невозможно — git fsck и повтор"
        continue
      fi
      # Членство в дельте — по NUL-ЗАПИСЯМ, не по строкам: имя с кавычкой,
      # пробелом или control-байтом не должно ни совпасть с посторонней
      # строкой, ни выпасть из дельты (прежний `grep -qxF` по строкам читал
      # дельту как текст).
      found=0
      while IFS= read -r -d '' dp; do
        [ "$dp" != "$f" ] || found=1
      done < "$TMP/dpaths"
      [ "$found" -eq 1 ] || continue
      changes=$((changes + 1))
      if razreshil "$c" "$f"; then
        excused=$((excused + 1))
        ok "уставной документ изменён с разрешения владельца: $f в ${c:0:8}"
      else
        # Освобождение публикации заморозки (контракт 210) — тот же предикат, что и
        # в быстром режиме и в pre-push: один библиотечный предикат на обе ветви.
        publication_rc=0; charter_frozen_publication "$c" "$f" "$ROOT" || publication_rc=$?
        if [ "$publication_rc" -eq 0 ]; then
          excused=$((excused + 1))
          ok "уставной документ внесён публикацией заморозки: $f в ${c:0:8}"
        elif [ "$publication_rc" -eq 2 ]; then
          bad "не могу проверить публикацию заморозки: $f в ${c:0:8} — проверьте origin, тег и объекты git"
        else
          bad "уставной документ изменён без разрешения владельца: $f в ${c:0:8} — тело коммита обязано нести строку «РАЗРЕШИЛ-ВЛАДЕЛЕЦ: $f <причина>» в первой колонке"
        fi
      fi
    done < "$TMP/commits"
    # Зелёное НАЗЫВАЕТСЯ, и с числом просмотренных коммитов. Барьер, молча проходящий по уставному
    # документу, не даёт доказательств, ЧТО он проверил: молчаливое зелёное неотличимо от барьера,
    # который файл вовсе не увидел, — и это класс пусто-зелёного, а не мелочь оформления.
    scanned="$(wc -l < "$TMP/commits" | tr -d ' ')"
    if [ "$fails" -eq "$doc_fails_before" ]; then
      ok "$f — уставной с $since, коммитов в диапазоне $scanned, изменений без разрешения нет"
    fi
  done < "$TMP/pairs"
else
  # ── быстрый режим (вариант (в), контракт 113) ─────────────────────────
  # Один проход `git log` со штатными флагами mergediff/renames/filter
  # строится ровно один раз и используется всеми документами. Транспорт имён —
  # NUL (контракт 210): разделителя-маркера в строках больше нет, разбор идёт
  # по структуре протокола (пустая запись → sha коммита → записи путей), поэтому
  # имя с control-байтом (SOH/TAB/LF) не может выдать себя за заголовок коммита.
  # Карты ниже — состояние ПРОЦЕССА (не на диске): вариант (в) не несёт состояния между
  # прогонами, и проверка не пишет в судимое дерево ничего (см. шаг 3).
  declare -A __ch_doc_eff=()    # путь → эффективная since (с подменой INCR_BASE там, где законно)
  declare -A __ch_doc_changes=()
  declare -A __ch_doc_excused=()
  declare -A __ch_doc_failed=()
  declare -A __ch_eff_scanned=()
  declare -A __ch_eff_rlrc=()
  # 1. Карта документ → эффективная since (per-document incr-подмена, инв. 3):
  #    «Since» — ПЕРВАЯ заморозка ЭТОГО файла; INCR_BASE — общий кеш чека.
  #    Если файл заморожен ДО кеша (since — предок INCR_BASE), окно сужается
  #    до кеша; иначе остаётся since (черновики ДО заморозки не попадают в
  #    проверяемое окно как «уставные без разрешения» — прецедент 083 И-15).
  while IFS= read -r -d '' f && IFS= read -r -d '' since; do
    [ -n "$f" ] || continue
    docs=$((docs + 1))
    eff="$since"
    # Сертификат Frontier (контракт 267): при кеше сторонней линии документ, в
    # диапазоне since..INCR_BASE которого есть судимые M/D, сохраняет свой диапазон
    # (сужение не его); остальные документы сужаются до INCR_BASE.
    if [ "${INCR_MODE:-full}" = "incr" ] \
       && [ -z "${__incr_full_doc[$f]+set}" ] \
       && __incr_since_le_base "$f" "$since"; then
      eff="$INCR_BASE"
    fi
    __ch_doc_eff["$f"]="$eff"
  done < "$TMP/pairs"
  # 2. Счётчики «коммитов в диапазоне» по эффективной since — кешируются, чтобы
  #    одна rev-list на уникальную since, а не на каждый документ (на живой
  #    истории это сокращает сотни вызовов до десятков).
  #    Ошибка rev-list — ИМЕНОВАННЫЙ отказ по документу, а не «0» (контракт 992,
  #    класс fail-open `|| echo 0`, тот же, что у оракула :534-539 и у diff-tree
  #    :546-550): непрочитанный диапазон не равен диапазону без нарушений. Кеш rc
  #    (по уникальной since) + проверка в шаге 4 — зеркало оракула: тот же текст
  #    отказа на каждый документ этого диапазона, тот же rc 1.
  for __ch_eff in "${__ch_doc_eff[@]}"; do
    [ -n "${__ch_eff_scanned[$__ch_eff]+set}" ] && continue
    __ch_rl_rc=0
    __ch_rl_n="$(g rev-list --count "${__ch_eff}..HEAD" 2>/dev/null)" || __ch_rl_rc=$?
    if [ "$__ch_rl_rc" -ne 0 ]; then
      __ch_eff_rlrc["$__ch_eff"]="$__ch_rl_rc"
      continue
    fi
    __ch_eff_scanned["$__ch_eff"]="$__ch_rl_n"
  done
  # Здесь НЕТ прежней строки `__ch_eff="$__ch_eff"` (no-op ради SC2155): на дереве
  # с ustav/1 и НУЛЕМ уставных документов цикл выше не выполняется, и такое
  # присваивание читало бы неинициализированную переменную под `set -u` — быстрый
  # режим падал бы (rc=1) там, где оракул честно зелёный (rc=0). Далее `__ch_eff`
  # присваивается перед каждым чтением: шаг 3 — из карты по пути, шаг 4 — то же.
  # 3. Одиночный проход истории. Перечень построен ОДИН раз ВЫШЕ (индекс 113) и
  #    переиспользован сертификатом Frontier: второй обход той же истории не
  #    делается. Ошибка `git log` — именованный FAIL, не
  #    молчаливое зелёное: непрочитанная история не равна истории без нарушений
  #    (контракт 992); ok-строки с числом просмотренного (В-клетка + обманка
  #    s8) ниже выдаются ИЗ посчитанного $TMP/commits, не из этого прохода.
  #
  # ПРОВЕРКА НЕ ПИШЕТ СОСТОЯНИЕ (вариант (в), контракт 113: «(в) не несёт состояния»,
  # (г) отклонён за состояние на диске). Поэтому здесь НЕТ `git commit-graph write
  # --reachable`: он оставлял `objects/info/commit-graph` в git-common-dir СУДИМОГО
  # дерева — побочный эффект проверки, наблюдаемый на свежем клоне. Замер холодного
  # клона `git clone --local` без него: rc=0 за 6.2 с (бюджет В-клетки 60 с).
  #
  # Имена путей в этом проходе читаются NUL-транспортом (`-z`): имя печатается
  # вербатим (сырые байты), записи разделены NUL. Прежний `core.quotePath=false`
  # закрывал только non-ASCII-подкласс — двойной механизм (флаг и `-z`) не
  # оставляем (арбитраж 23bec24cc).
  if [ "$__ch_lr" -ne 0 ]; then
    bad "история не читается (git log rc=$__ch_lr): проверить невозможно — git fsck и повтор"
  else
    __ch_c=""
    __ch_line=""
    # ПРОТОКОЛ `git log -z --format=%x00%H --name-only` (живой замер, od -c):
    # запись формата даёт ПУСТУЮ запись, следующую — sha коммита; имя пути идёт
    # следующей записью, и у ПЕРВОГО пути каждого коммита перед именем стоит
    # ровно один служебный LF от git. Метаданные и пути разбираются по СТРУКТУРЕ
    # протокола, а не по догадке, что control-байт в имени невозможен: имя с
    # SOH/LF/TAB остаётся одной записью и не может выдать себя за sha.
    #
    # ГРАММАТИКА SHA — НЕ 40: инвариант 1 «на любом дереве», а дерево бывает
    # `--object-format=sha256`, где `%H` = 64 hex. Принимаем 40 hex (sha1) и
    # 64 hex (sha256).
    __ch_state=header
    while IFS= read -r -d '' __ch_line; do
      case "$__ch_state:$__ch_line" in
        header:)
          IFS= read -r -d '' __ch_c <&0 || { bad "оборвана запись коммита git log"; break; }
          case "${#__ch_c}:$__ch_c" in
            40:*|64:*) case "$__ch_c" in *[!0-9a-f]*) bad "неверный коммит git log"; break ;; esac ;;
            *) bad "неверный коммит git log"; break ;;
          esac
          __ch_state=first
          ;;
        first:|paths:)
          __ch_state=header
          IFS= read -r -d '' __ch_c || { bad "оборвана запись коммита git log"; break; }
          case "${#__ch_c}:$__ch_c" in
            40:*|64:*) case "$__ch_c" in *[!0-9a-f]*) bad "неверный коммит git log"; break ;; esac ;;
            *) bad "неверный коммит git log"; break ;;
          esac
          __ch_state=first
          ;;
        *)
          if [ "$__ch_state" = first ]; then
            case "$__ch_line" in
              $'\n'*) __ch_line="${__ch_line:1}" ;;
              *) bad "неверная запись пути git log"; break ;;
            esac
            __ch_state=paths
          fi
          __ch_p="$__ch_line"
          __ch_eff="${__ch_doc_eff[$__ch_p]:-}"
          [ -n "$__ch_eff" ] || continue   # путь не уставной — пропускаем без шума
          # Включаем матч (commit, документ), если commit НЕ предок eff
          # (т.е. commit принадлежит диапазону eff..HEAD, который проверял старый
          # обход через `rev-list eff..HEAD`). Прецедент: direction merge-base
          # проверялась живьём (контроль честности s7/d8 в клетках батареи 113);
          # тут — зеркало клетки st113_sudim_default() в
          # `fixtures/charter_fast_113/_karkas_staba.sh`.
          # Корректность (для предков в терминах git = ancestors):
          #   c ∈ [eff..HEAD] ⟺ (ancestors(HEAD) \ ancestors(eff)) ∋ c.
          # reachable-from-H для коммитов из git log всегда true; остаётся
          # ¬ancestor(eff, c) ⟺ merge-base --is-ancestor c eff возвращает rc!=0.
          # Итого: пропускаем (continue) iff c — предок eff (т.е. коммит был ДО
          # since, не наш случай).
          if g merge-base --is-ancestor "$__ch_c" "$__ch_eff" 2>/dev/null; then
            continue
          fi
          __ch_doc_changes["$__ch_p"]=$(( ${__ch_doc_changes["$__ch_p"]:-0} + 1 ))
          if razreshil "$__ch_c" "$__ch_p"; then
            __ch_doc_excused["$__ch_p"]=$(( ${__ch_doc_excused["$__ch_p"]:-0} + 1 ))
            ok "уставной документ изменён с разрешения владельца: $__ch_p в ${__ch_c:0:8}"
          else
            # Освобождение публикации заморозки (контракт 210): тот же предикат, что
            # в оракуле и в pre-push, — на зелёном incr кеш равен проверенному HEAD.
            __ch_publication_rc=0; charter_frozen_publication "$__ch_c" "$__ch_p" "$ROOT" || __ch_publication_rc=$?
            if [ "$__ch_publication_rc" -eq 0 ]; then
              __ch_doc_excused["$__ch_p"]=$(( ${__ch_doc_excused["$__ch_p"]:-0} + 1 ))
              ok "уставной документ внесён публикацией заморозки: $__ch_p в ${__ch_c:0:8}"
            else
              __ch_doc_failed["$__ch_p"]=1
              if [ "$__ch_publication_rc" -eq 2 ]; then
                bad "не могу проверить публикацию заморозки: $__ch_p в ${__ch_c:0:8} — проверьте origin, тег и объекты git"
              else
                bad "уставной документ изменён без разрешения владельца: $__ch_p в ${__ch_c:0:8} — тело коммита обязано нести строку «РАЗРЕШИЛ-ВЛАДЕЛЕЦ: $__ch_p <причина>» в первой колонке"
              fi
            fi
          fi
          ;;
      esac
    done < "$TMP/log-data"
    # Пустой или оборванный протокол — ИМЕНОВАННЫЙ отказ, а не «чистая область»:
    # непрочитанная история не равна истории без нарушений (контракт 992).
    #
    # НО «пустой» ≠ «непрочитанный». `git log --diff-filter=MD` на истории, где
    # НЕТ ни одного коммита, меняющего или удаляющего путь (только ДОБАВЛЕНИЯ —
    # свежий мир с корневым коммитом), печатает ПУСТОЙ вывод ШТАТНО: коммиты без
    # совпавших путей не показываются. Это ЛЕГАЛЬНО пустой результат, а не
    # оборванный протокол, и отказывать здесь — ложный красный (замерено: свежий
    # мир из одного корневого коммита «основание»). Поэтому пустота оправдывается
    # НЕЗАВИСИМЫМ дешёвым вопросом, который НЕ читает тот же поток: есть ли в
    # истории хоть один коммит под тем же фильтром (отдельный вызов `git log -1`
    # БЕЗ `-z`: rc 0 и ПУСТОЙ вывод = совпавших коммитов нет).
    # Если такой коммит ЕСТЬ, а основной поток пуст/оборван — протокол оборван:
    # отказ как раньше. Оборванный хвост (`__ch_line` не пуст) — отказ как раньше.
    if [ -n "$__ch_line" ]; then
      bad "пустой или оборванный протокол git log: проверить невозможно"
    elif [ -z "$__ch_c" ]; then
      __ch_pr=0
      __ch_pmatch="$(g log -1 --format=%H --no-renames --diff-filter=MD --diff-merges=first-parent HEAD 2>/dev/null)" || __ch_pr=$?
      if [ "$__ch_pr" -ne 0 ] || [ -n "$__ch_pmatch" ]; then
        bad "пустой или оборванный протокол git log: проверить невозможно"
      fi
    fi
  fi
  unset __ch_c __ch_line __ch_p __ch_eff __ch_lr __ch_state __ch_pr __ch_pmatch
  # 4. Зелёные ОК с числом просмотренного — барьер, молча проходящий по уставному
  #    документу, не даёт доказательств, ЧТО он проверил (прецедент В-клетки +
  #    обманка s8). Счётчик берётся из посчитанного `rev-list --count` (зеркало
  #    wc -l < rev-list $since..HEAD оракула); per-doc — один ОК при отсутствии
  #    FAIL на документе.
  while IFS= read -r -d '' f && IFS= read -r -d '' since; do
    [ -n "$f" ] || continue
    __ch_eff="${__ch_doc_eff[$f]:-}"
    [ -n "$__ch_eff" ] || continue
    # Непрочитанный диапазон — именованный отказ по этому документу, ровно как в
    # оракуле: ни счётчика, ни «изменений без разрешения нет» (ok-строка про
    # просмотренное обязана опираться на ПРОЧИТАННОЕ).
    __ch_rlrc="${__ch_eff_rlrc[$__ch_eff]:-0}"
    if [ "$__ch_rlrc" -ne 0 ]; then
      bad "$f — история $__ch_eff..HEAD не читается (rev-list rc=$__ch_rlrc): проверить невозможно — git fetch и повтор"
      continue
    fi
    __ch_scanned="${__ch_eff_scanned[$__ch_eff]:-0}"
    changes=$((changes + ${__ch_doc_changes[$f]:-0}))
    excused=$((excused + ${__ch_doc_excused[$f]:-0}))
    if [ -z "${__ch_doc_failed[$f]+set}" ]; then
      ok "$f — уставной с $__ch_eff, коммитов в диапазоне $__ch_scanned, изменений без разрешения нет"
    fi
  done < "$TMP/pairs"
  unset __ch_eff __ch_scanned __ch_rlrc __ch_rl_rc __ch_rl_n
fi

printf '\nуставных документов: %d · изменений в них: %d · с разрешения: %d\n' \
  "$docs" "$changes" "$excused" >&2

if [ "$fails" -eq 0 ]; then
  incr_finish 0
  exit 0
fi
incr_finish 1
exit 1
