#!/usr/bin/env bash
# НЕ БАРЬЕР: субъект (SUBJECT) батареи fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh;
# её приёмка — проба красным на сам scripts/zamok_predmeta.sh (слой субъекта `--stabs`, `W` на дереве), не сам скрипт;
# контракт 140 §ПРОВОДКА: guard=fixtures/workshop_project/odin_agent_140/red_odin_agent_140.sh.
# Классификатор antiplacebo к субъекту неприменим: в области лежит барьер-guard, а не тестируемый им скрипт.
# ЗАМОК ПРЕДМЕТА (контракт 140 «odin-agent-na-predmet») — ПОСТАВЛЯЕМАЯ ДВЕРЬ
# харнесса: суд спавна «один рабочий агент на предмет», атомарный замок
# (repoId, subjectId) на batch целиком, единый учёт начатых предметов
# (лимиты harness 3 / mob 3 / back 3, START до первой раздачи, слот до
# done/ПАУЗЫ). Норма — контракт 140 (заморожен frozen/contracts/140/5);
# эталон той же семантики — fixtures/workshop_project/odin_agent_140/model/
# zamok_predmeta.sh, батарея судит ЭТОТ файл: безфлаговый режим — все
# клетки против поставленной двери, --stabs — та же матрица обманных
# дверей над её текстом (строгие якоря [Dn]/[X1]; потеря маркера = STAB_ZHIV).
# v+1 (слово владельца 2026-11-12, Sol S2 §2.1): сдача держателя — событие
# рантайма session_exit kind=normal (структурные поля ПОСЛЕДНЕЙ строки
# журнала) наравне с yield-литералом; класс риска судимого кандидата — из
# ДЕРЕВА закреплённого frozen его владельца, НЕ OBJECT/main/latest.
# v5 (слово владельца 2026-11-18 ~14:05 UTC, §4 батча №2; заявка контракта
# 199:19): у рабочего item события спавна обязателен реальный isolated
# === true из ПОЛЯ item; строка START несёт факт isolated ([D32]/[D33]).
# v6 (слово владельца 2026-11-21 «самое простое решение»): первый critic
# НОВОГО предмета — у которого у владельца НЕТ НИ ОДНОГО тега
# frozen/contracts/<NNN>/* — читает класс риска из ДЕРЕВА OBJECT ([D52]);
# иначе critic требует frozen, а freeze требует accept критика (цикл, боль
# 203). Bootstrap ТОЛЬКО при нуле frozen-тегов и ТОЛЬКО для critic/critic-sol;
# при живом frozen-теге pinned frozen обязателен как прежде (битый pin →
# KLASS_RISKA_NET), остальные роли (adversary/reviewer) — как прежде.
# v8 (слово владельца 2026-11-21 12:06 UTC, «замок: упростить одним проходом»):
# отказ — ТОЛЬКО за реальный вред (один рабочий на предмет, взаимное
# исключение, изоляция рабочего, судья до сдачи автора, порядок рискового
# предмета); остальное — ПРЕДУПРЕЖДЕНИЕ с записью в учёт (rc 0, START
# пишется). Одна ОБЩАЯ строка владельца
# `РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ЗАМОК: <NNN> <КОД> [<OBJECT 40hex>]` пропускает ровно
# один отказ (PAUZA_VLADELTSA, PEREDACHA_NEDOSTOVERNA, PEREDACHA_REMOTE) для
# предмета (и OBJECT, если указан) ОДИН раз; повторное использование той же
# строка — отказ; на неотменяемые отказы (изоляция, живой рабочий, мьютекс,
# живой судья, дубль пакета, живой автор, брошенный замок) строка не действует.
# Класс риска не определён — предмет считается РИСКОВЫМ (норма «нет записи —
# рисковый») с предупреждением. Частная строка `РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ПОВТОР` (D11)
# более не действует — её заменила общая строка.
# v9 (слово владельца 2026-11-21, Ш-2 «путь реестра и паузы из профиля»):
# путь файлов реестра/паузы и путь каталога контрактов — ДАННЫЕ ПРОФИЛЯ
# проекта (workflowPaths.registry, workflowPaths.contracts), а не жёсткий
# путь в дереве; без профиля — реестр и каталог контрактов репозитория.
# Чтение профиля — ТОЛЬКО существующим резолвером scripts/next_id.sh
# (project_paths_resolve): своих ключей профиля дверь не вводит.
# v10 (исправление FAIL Adv140A2, слово владельца 21.11 «самое простое
# решение» — три адресных дефекта двери OBJECT):
#   К-02 (порядок без автора): отсутствие автора (RABOCHEGO_NET) — только
#     предупреждение, но риск и порядок судей оно НЕ отменяет: автора нет —
#     закреплённого frozen нет — класс риска НЕ ОПРЕДЕЛЁН, предмет РИСКОВЫЙ,
#     поэтому ревьюер — только после завершённого адверсария
#     (ADVERSARIJ_DO_REVJUERA). Проверка порядка — ДО continue по
#     RABOCHEGO_NET; adversary/critic без автора — как прежде (предупреждение,
#     rc 0, START);
#   К-03 (профиль недоступен): ошибка чтения профиля НЕ есть «нет паузы» —
#     если путь реестра паузы удостоверить нельзя, спавн fail-closed отказом
#     PROFIL_NEDOSTUPEN (без START/override в учёте). Прежнее поведение «профиля
#     нет вовсе → реестр репозитория» сохранено;
#   К-04 (дубль общей строки): считаются ВСЕ строки с маркером
#     `РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ЗАМОК:`, а не только строки полной грамматики:
#     любая вторая строка маркера (даже вне грамматики) — отказ, разрешение
#     не расходуется.
# v11 (К-01, слово консультанта 2026-11-22 00:22): TTL-автоосвобождение
# брошенного замка ОТКЛОНЕНО (frozen 140/5 :46) — брошенный замок = именованный
# отказ ZAMOK_BROSHEN БЕЗ записей (нет RELEASE/START), занятие прежнего
# держателя сохраняется; выход из брошенного замка — только явный --osvobodit.
# Прочие упрощения v8 (предупреждение вместо отказа), общая строка владельца,
# пути реестра из профиля (Ш-2) и К-02…К-05 — как прежде.
# v12 (К-03б, FAIL Adv140A2b): «профиля нет» — ТОЛЬКО когда пути
# harness.project.json нет вовсе (ни файла, ни ссылки). Существующая запись
# профиля, которую читать нельзя (битая ссылка, цикл ссылок, каталог вместо
# файла), — НЕ отсутствие профиля: прежний признак ([ ! -f ]) путал её с
# отсутствием, и резервный реестр репозитория обходил ПАУЗУ предмета
# (rc 0 PUSCHEM со START). Теперь такая запись — fail-closed: путь реестра
# паузы не удостоверен → отказ PROFIL_NEDOSTUPEN (rc 1, без START/override);
# путь каталога контрактов не выводится → класс риска не определён (предмет
# рисковый). Валидный симлинк на профиль — как прежде (пауза →
# PAUZA_VLADELTSA; нет паузы → PUSCHEM). Прочие упрощения v8…v11 — как прежде.
# v13 (К-03б, A2f — слово владельца 22.11 ~12:09, [D63 pauza-trio]): источник
# паузы читается ТРЁХЗНАЧНО одной функцией na_pauze. ЕСТЬ — читаемый ФАЙЛ,
# цель всех ссылок внутри репо (readlink -f). НЕТ — лист заведомо отсутствует
# по ЗАМКНУТОМУ правилу (-e и -L ложь по листу; вся цепочка родителей до
# корня репо — настоящие каталоги без ссылок и с правом обхода; первый
# недостающий родитель правило не нарушает). НЕДОСТУПНО — всё иное (висячая
# ссылка или цикл на любом уровне, побег из репо, каталог вместо файла, нет
# прав, ошибка чтения) → именованный отказ PROFIL_NEDOSTUPEN (rc 1, учёт
# пуст, строка владельца не расходуется): «нет паузы» из ошибки чтения НЕ
# следует. Проверка и чтение — ОДНО открытие (TOCTOU). Прежние упрощения
# v8…v12 — как прежде.
# v208 (контракт 208, допуск судьи по предковому OBJECT — блоки D9/D11
# режима --sudit) поверх v8…v13. [D9a] OBJECT-предок кандидата и [D9b]
# OBJECT-потомок (кодовая граница) допускаются при опубликованности (main
# либо ветка предмета на origin, в носителе; fail-closed); [D9c] пустая
# дельта tip против первого родителя при merge — сам tip кандидат допуска;
# расхождение без предковости — отказ OBJECT_RASHODITSJA с причиной и
# выходом. Эти входы v8 переводил в предупреждения — 208 возвращает для
# них отказ (ПЕРЕСЕЧЕНИЕ 140↔208, вопрос оркестратору; контракт
# 208-zamok-object-predok.md). [D11b] повтор той же роли на том же OBJECT —
# допуск только по записанной в учёте санкции SANKCIJA (полный адрес
# repoId+subjectId+rol+object, krugov_suda == 1); строка
# РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ПОВТОР не действует (снята v8). Пустой НЕ-merge tip,
# VETKA_NEDOSTUPNA, RABOCHEGO_NET, KLASS_RISKA_NET, LIMIT_GRUPPY и
# предупреждения передачи — поведение v8…v13 без изменений.
# v211 (контракт 211, D64 bootstrap-sudej — слово владельца 22.11 «вариант А»)
# поверх v208…v13. [D64] Судья РЕАЛИЗАЦИИ (reviewer/adversary) при
# недоступном закреплённом frozen (строки <NNN> → <frozen tag-object> на HEAD
# репозитория владельца нет либо она указывает на id-тег минта) читает класс
# риска из ДЕРЕВА OBJECT — но только по УДОСТОВЕРЕННОМУ локальному frozen-тегу
# НОВОЙ версии предмета: annotated-тег под refs/tags/frozen/contracts/<NNN>/<v>
# в репозитории ВЛАДЕЛЬЦА (версия — числовая [1-9][0-9]*, выбор ТОЛЬКО новой
# версии — числовой максимум сравнением digit-строк штатной сортировкой;
# длина, затем порядок знаков в C — арифметики shell нет, версия любой длины
# сравнима), коммит заморозки — ПРЕДОК OBJECT, перечень и блобы
# <каталог>/<NNN>-*.md в OBJECT и в заморозке равны побайтно. Промах любого
# условия — прежнее поведение (KLASS_RISKA_NET, предмет рисковый). Дерево
# OBJECT читается в носителе автора (r_wt — там D9 сверил tip ветки с
# OBJECT), профиль каталога контрактов и legacy-реестр D30 — только у
# ВЛАДЕЛЬЦА (risk_repo): незакоммиченные файлы носителя класс не задают,
# пока правило базы выбирает как risk_repo репозиторий, отличный от носителя
# автора; если risk_repo — сам носитель (клон без origin либо с иным
# origin), его файлы класс задают — унаследованная граница базы (211:
# ГРАНИЦА ПРИНЯТА ВЛАДЕЛЬЦЕМ, слово 23.11; арбитраж 2353d9e0b8 §4).
# critic/critic-sol — как в D52 (bootstrap только при нуле frozen-тегов
# предмета); порядок судей рискового (D14/D59) — как прежде.
# [Б-1 адверсария 211] Порядок перечня klass_riska — как на базе 1ec472715:
# ключ «<mode> <tip> <sha>\t<имя>», сравнение байт в байт; равные ключи
# (одинаковое содержимое) разбирает ИМЯ, а не порядок записей дерева Git
# (каталог сравнивается как «имя/», а «/» больше «.» — каталоги-близнецы
# 211-a.md/ и 211-a.md.md/ на базе идут «211-a.md 211-a.md.md»).
# R-0210 (слово владельца — закрытие без done освобождает слот группы):
# предмет, закрытый без done-тега, слот группы НЕ занимает — как done и
# пауза. Источник закрытия — реестр владельца closed-without-done.tsv (путь
# reestr_put: workflowPaths.registry профиля; без профиля — registry/
# репозитория); при СТАНДАРТНОМ корневом пути и его удостоверенном
# отсутствии — запасной путь проекта .harness/registry/closed-without-done.tsv
# (путь workflowPaths.registry пользователя запасным НЕ заменяется; пустой
# корневой файл приоритетен). Чтение ТРЁХЗНАЧНОЕ, как na_pauze (D63): 0 —
# закрыт без done; 1 — закрытия нет (реестр прочитан, записи нет); 2 —
# реестр НЕ УДОСТОВЕРЕН (висячая ссылка, каталог вместо файла, побег из
# репо, нет прав) — ошибка чтения НЕ есть «не закрыт» (fail-closed): счётчик
# группы возвращает 2, --sudit отказывает PROFIL_NEDOSTUPEN (rc 1, без
# START/занятия), --uchet не печатает ложное число. Первое поле строки —
# номер предмета (TAB), сравнение литеральное: префикс, пробел и номер в
# другом поле закрытия не дают.
#
# ПИНЫ (инвариант 1): дверь вызывается расширением .omp/extensions/
# spawn-guard.ts по расположению расширения, а не по env; корни состояний
# (--sostojanie/--zhurnaly/--repo) выводит расширение из ЖИВОГО ctx сессии
# omp. Здесь env не читается: GIT_DIR/GIT_WORK_TREE и прочие снимаются.
# Преддверие судьи (scripts/pre_judge.sh) зовёт ту же дверь по соседству:
# --object — канонический OBJECT носителя, --snapshot — отдельный detached
# runtime-checkout этого OBJECT (runtime суда — не tip носителя).
#
# ВЫЗОВ (грамматика argv замкнута, шесть форм):
#   zamok_predmeta.sh --sudit     --sostojanie D --zhurnaly D --repo R <event.json>
#   zamok_predmeta.sh --osvobodit --sostojanie D --zhurnaly D --repo R <NNN> <holder>
#   zamok_predmeta.sh --uchet     --sostojanie D --zhurnaly D --repo R
#   zamok_predmeta.sh --peredat   --sostojanie D --zhurnaly D --repo R <NNN> <receipt commit>
#   zamok_predmeta.sh --object    --repo R <NNN> <BRANCH>
#   zamok_predmeta.sh --snapshot  --repo R <NNN> <BRANCH> <новый абсолютный runtime-worktree>
# --object и --snapshot — общий read-only resolver продукта: один и тот же
# канонический OBJECT для D9, проверяемой передачи и преддверия судьи;
# --snapshot создаёт ОТДЕЛЬНЫЙ detached worktree этого OBJECT (runtime суда),
# не сдвигая ветку носителя и не записывая учёт.
#
# ИСТОЧНИКИ СОБЫТИЙ (ось «источник»):
#   --sostojanie D — замки D/zamki/<repoId>/<NNN>/{mutex,zanyat}/holder.json и
#                    учёт D/uchet.jsonl (append-only, построчный JSON);
#   --zhurnaly  D  — журналы сессий станции …/<holder>.jsonl; сдача —
#                    литеральная строка `"toolName":"yield"` в журнале holder
#                    (факт отклика инструмента yield; orch-tablo читает тот же
#                    факт) ИЛИ [D2b] событие рантайма session_exit kind=normal
#                    (omp 18.18.8 завершает субагентов без yield);
#   --repo      R  — реестр: pauzy.tsv (ПАУЗА владельца), теги
#                    done/contracts/<NNN>/* (слот закрыт), risk-legacy.tsv
#                    (класс старых frozen по blob, [D30]); contracts.tsv
#                    закрепляет точный frozen владельца; путь реестра и путь
#                    каталога контрактов — из профиля проекта
#                    (workflowPaths.registry / workflowPaths.contracts), без
#                    профиля — репозитория; декларации OBJECT не меняют
#                    обязательства суда.
#
# ЗАМКНУТЫЕ АЛФАВИТЫ (норма 041; байты-разделители исключены из классов значений):
#   SUBJECT — строка задания `^SUBJECT=[0-9]{3}$`, ровно одна (/m, якорь ^…$);
#   OBJECT  — строка задания `^OBJECT=[0-9a-f]{40}$`, ровно одна (грамматика 104
#             Решение 5 — та же, что models_actual.sh --tsv --bind);
#   PIN     — пара строк `^WORKTREE=/[^TAB]+$` и `^BRANCH=wip/[0-9]{3}/[^TAB]+$`
#             (построчная форма грамматики 066; NNN ветки == SUBJECT; байт TAB
#             исключён из класса значения ЛИТЕРАЛЬНО — ERE-скобки не знают \t);
#   ЗАМОК-СТРОКА — необязательная строка задания (слово владельца 21.11 12:06)
#             `^РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ЗАМОК: [0-9]{3} [A-Z][A-Z_]*( [0-9a-f]{40})?$`;
#             ровно одна; адресное разрешение владельца на ОДИН отказ: предмет
#             (и OBJECT, если указан) — те же, что у события; отказ, который
#             строка разрешает, — только из перечня (PAUZA_VLADELTSA,
#             PEREDACHA_NEDOSTOVERNA, PEREDACHA_REMOTE); повторное использование
#             той же строки — отказ; строки вне формата, две и более строк,
#             чужие значения — разрешения НЕ дают, новых имён отказа не
#             добавляют; ДУБЛЬ-МАРКЕРА: считаются ВСЕ строки с маркером
#             `РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ЗАМОК:` — любая ВТОРАЯ такая строка (даже
#             вне грамматики) означает отказ (дубль/строка вне формата), и
#             разрешение не расходуется; частная строка
#             `РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ПОВТОР` (D11) более не действует — её
#             заменила общая строка;
#   ИМЯ     — [A-Za-z0-9._-]+ (грамматика session-id, норма 037);
#   ISOLATED — поле item события isolated: у рабочего — РЕАЛЬНОЕ булево
#             true (строгое === true, jq-сравнение); отсутствие поля, ложь и
#             любое иное значение — NE_IZOLIROVAN; судей требование не
#             касается, но факт записывается: строка START ЛЮБОЙ роли
#             несёт нормализованное значение ПОЛЯ item (=== true →
#             "isolated":true, иначе — "isolated":false, 199:34);
#             источник — нормализация стража спавна (ПОЛЕ item omp-события),
#             НЕ слово в тексте задания;
#   РОЛИ    — рабочие: architect implementer implementer-glm implementer-vision;
#             судьи:  critic critic-sol adversary reviewer;
#   ГРУППЫ  — harness mob back («-» = вне лимитов станции);
#   LEDGER  — строка uchet.jsonl {"t":…} (JSON: значения не сталкиваются
#             с разделителями — склейка полей исключена);
#   СРАВНЕНИЯ — только литеральные ([ = ] / grep -F); значения задания НИКОГДА
#             не попадают в regex/glob.
#
# ОТКАЗЫ rc 1 (именованные; первая причина; stderr «ОТКАЗ: <ИМЯ>: <детали>»):
#   BITYJ_VHOD — отказ ФОРМЫ задания/пина/имени/OBJECT. 229: двенадцать
#     прежних диагнозов формы (AGENT_NET, IMJA_NET, GRAMMATIKA_IMENI,
#     SUBJECT_NET_V_ZADANII, SUBEKT_DVA_V_ZADANII, GRAMMATIKA_SUBEKTA,
#     PIN_NET, GRAMMATIKA_PINA, RASHOZHDENIE_PINA, OBJECT_OTSTUTSVUET,
#     SUBEKT_DVA_OBJECTA, GRAMMATIKA_OBJECTA) объединены в ОДИН код: условия
#     отказа, rc и подробность в тексте отказа прежние — снятия защиты нет,
#     сжат АЛФАВИТ кодов, а не поведение. Тот же код несёт отказ
#     «judges.policy: POLICY_INVALID» (известное неверное значение политики
#     — fail-closed ДО START) и «judges.policy accounting unavailable».
#   DUBL_V_PAKETE RABOCHIJ_ZHIV SUDJA_ZHIV ZAMOK_BROSHEN ZANYATO_RESHENIEM
#   AVTOR_ESHCHO_RABOTAET
#   ADVERSARIJ_DO_REVJUERA PAUZA_VLADELTSA NE_IZOLIROVAN
#   PROFIL_NEDOSTUPEN (путь реестра паузы не удостоверен: битый/нечитаемый
#   профиль — fail-closed, «нет паузы» из ошибки чтения НЕ следует)
#   ZAMOK_ZHIV DERZHATEL_RASHODITSJA NET_ZAMKA
#   PEREDACHA_NEDOSTOVERNA PEREDACHA_REMOTE
# ПРЕДУПРЕЖДЕНИЯ v8 (stderr «ПРЕДУПРЕЖДЕНИЕ: <КОД>: <детали>», запись
# {"t":"warn",…} в uchet.jsonl, rc 0, START пишется):
#   KLASS_RISKA_NET OBJECT_RASHODITSJA VETKA_NEDOSTUPNA RABOCHEGO_NET
#   OBJECT_UZHE_SUZHEN LIMIT_GRUPPY PEREDACHA_AVTOR
# rc 0 — разрешено (замки заняты, START дописан ДО возврата) / исполнено / учёт.
# rc 2 — NOT_IMPLEMENTED (нет jq/git/find, мир нечитаем): fail-closed; вызов
#        расширением трактуется как блок «страж сломан» — молчаливого пропуска нет.
#
# [235] ДОПУСК ЗАКРЫТИЯ (контракт 235 «ZAKRYT-SPAWN»): предмет, адресованный
# закрытому номеру, не начинается ни одной ролью. Проверка идёт ПЕРВОЙ — до
# отбора ролей, до любых записей учёта и до особого прохода PROCESS-EKRANY:
# отказ одного закрытого item закрывает весь вызов, частичного START не бывает.
# Общая read-only дверь — scripts/check_closed_subject.sh (общий читатель
# scripts/lib_closed_subject.sh — ОДИН читатель на замок и дверь); сведения о
# закрытии берутся из СВОЕГО репозитория (--repo), не из установки и не из
# чужого проекта. Отказы closure-слоя: «ОТКАЗ: PREDMET_ZAKRYT: <NNN>: <причина>»
# (закрыт) и «ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: <NNN>» (реестр/профиль не
# удостоверены — тогда говорят прежние отказы двери, PROFIL_NEDOSTUPEN).
# Обхода нет: ни флаг, ни строка задания, ни переменная окружения закрытую
# строку не отменяют.
set -uo pipefail

unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES \
      GIT_LITERAL_PATHSPECS GIT_GLOB_PATHSPECS GIT_NOGLOB_PATHSPECS GIT_ICASE_PATHSPECS
export GIT_CONFIG_GLOBAL=/dev/null GIT_CONFIG_SYSTEM=/dev/null

# ── константы (канон; пин — source.json батареи 140) ─────────────────────────
WORKERS='architect implementer implementer-glm implementer-vision'
JUDGES='critic critic-sol adversary reviewer'
TAB=$'\t'
BROSHEN_TTL_MIN=60
MUTEX_STALE_MIN=5
# [235] ИМЯ каталога слоя ПРОЕКТА (не путь) перенесено в общий читатель
# scripts/lib_closed_subject.sh (KATALOG_SLOYA_PROEKTA): раскладку слоя знает
# только запасной путь реестра закрытия, а он живёт в общем читателе.

usage() {
  cat >&2 <<USAGE
использование:
  $0 --sudit     --sostojanie D --zhurnaly D --repo R <event.json>
  $0 --osvobodit --sostojanie D --zhurnaly D --repo R <NNN> <holder>
  $0 --uchet     --sostojanie D --zhurnaly D --repo R
  $0 --peredat  --sostojanie D --zhurnaly D --repo R <NNN> <receipt commit>
  $0 --object --repo R <NNN> <BRANCH>
  $0 --snapshot --repo R <NNN> <BRANCH> <новый абсолютный runtime-worktree>
rc 0 — разрешено/исполнено; rc 1 — именованный отказ; rc 2 — нечем проверить.
USAGE
  exit 2
}

otp()  { printf 'ОТКАЗ: %s: %s\n' "$1" "$2" >&2; exit 1; }
skip() { printf 'NOT_IMPLEMENTED: %s\n' "$1" >&2; exit 2; }

# ODIN-KLASS (контракт 171): общий class-check дверей. Правило (что считается
# повтором класса, что его снимает) живёт ОДИН раз — в
# scripts/lib_klass_nahodki.py; здесь только вызов шва. Шва в этой установке
# нет — class-check в этой установке не стоит: спавн идёт дальше.
# Четвёртый аргумент — OBJECT задания судьи: часть ключа кеша карты
# (контракт 239, И2). Пустой OBJECT — прежняя семантика helper'а (И1).
klass171() {
  local seam
  seam="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)/lib_klass_nahodki.py" || return 0
  [ -f "$seam" ] || return 0
  # -B: байткод рядом с модулями scripts/ не пишем (область-скан
  # verify_antiplacebo считает .pyc неклассифицированным файлом).
  python3 -B "$seam" --repo "$1" --sostojanie "$2" --role "$3" --object "${4:-}"
}

# ── группы предметов и лимиты слотов — ДАННЫЕ установки замка (234) ─────────
# Источник — config/subject-groups.json РЯДОМ с этим скриптом (установка
# замка), а не литералы в коде: repo — имя репозитория группы (сравнение
# basename буквальное), cap — лимит слотов группы (целое ≥1). Группы ровно
# harness/mob/back; repo уникально между группами.
# Отсутствие/невалидность данных — именованный отказ ДО любой записи и до
# START; предупреждение о лимите слотов отказом НЕ становится, судейский
# бюджет 229 этим файлом не задет.
command -v jq >/dev/null 2>&1 || skip 'нет jq'
_groups_file="$(dirname "${BASH_SOURCE[0]}")/../config/subject-groups.json"
if ! jq -e 'type == "object" and (keys|sort)==["back","harness","mob"]
  and ([.[].repo]|unique|length)==3
  and all(.[]; type=="object" and (keys|sort)==["cap","repo"]
    and (.cap|type)=="number" and .cap>=1 and .cap==(.cap|floor)
    and (.repo|type)=="string" and (.repo|test("^[A-Za-z0-9_.-]+$")))' \
  "$_groups_file" >/dev/null 2>&1; then
  printf 'ОТКАЗ: GROUP_CONFIG_INVALID\n' >&2
  exit 1
fi
CAP_HARNESS="$(jq -r '.harness.cap' "$_groups_file")"
CAP_MOB="$(jq -r '.mob.cap' "$_groups_file")"
CAP_BACK="$(jq -r '.back.cap' "$_groups_file")"
GRP_HARNESS_REPO="$(jq -r '.harness.repo' "$_groups_file")"
GRP_MOB_REPO="$(jq -r '.mob.repo' "$_groups_file")"
GRP_BACK_REPO="$(jq -r '.back.repo' "$_groups_file")"

# ── v8: предупреждение с записью и общая строка владельца ──────────────────
# Слово владельца 21.11 12:06: отказ — только за реальный вред; остальное —
# ПРЕДУПРЕЖДЕНИЕ с записью в учёт (rc 0, START пишется). Записи БУФЕРУЮТСЯ:
# отказ (rc 1) не меняет учёт — записи пишутся только при разрешённом спавне
# (инвариант «отказ не пишет в учёт»).
ZAPISI=''
zapis_dodat() { ZAPISI="${ZAPISI}${ZAPISI:+$'\n'}$1"; }
# Контекст проверки передачи: предмет, item события (для общей строки) и
# запрошенный OBJECT этого item.
PEREDACHA_N=''
PEREDACHA_IDX=''
PEREDACHA_OBJ=''
predupr() {  # <предмет> <КОД> <детали> [фактический OBJECT] [номер повтора]
  local n="$1" kod="$2" det="$3" ob="${4:-}" pov="${5:-}"
  printf 'ПРЕДУПРЕЖДЕНИЕ: %s: %s\n' "$kod" "$det" >&2
  zapis_dodat "$(jq -nc --arg t warn --arg r "$REPO_ID" --arg s "$n" --arg k "$kod" \
        --arg o "$ob" --arg p "$pov" --arg at "$(ts_now)" \
        '{t:$t,repoId:$r,subjectId:$s,kod:$k,at:$at} + (if $o == "" then {} else {object:$o} end) + (if $p == "" then {} else {povtor:($p|tonumber)} end)')"
}
# [D54 override-pisanie] применение общей строки владельца: запись в учёт и
# пометка «строка израсходована» (одноразовость — и в учёте, и в текущем
# решении: повторное применение той же строки в одном вызове — тоже отказ).
ZAMOK_STROKA_ISPOLNENO=''
zapis_override() {  # <предмет> <КОД> <OBJECT или '-'>
  ZAMOK_STROKA_ISPOLNENO="${ZAMOK_STROKA_ISPOLNENO}${ZAMOK_STROKA_ISPOLNENO:+$'\n'}$1|$2|$3"
  zapis_dodat "$(jq -nc --arg t override --arg r "$REPO_ID" --arg s "$1" --arg k "$2" \
        --arg o "$3" --arg at "$(ts_now)" \
        '{t:$t,repoId:$r,subjectId:$s,kod:$k,object:$o,at:$at}')"
}
# [D57 osvobozhdenie-broshennogo] RELEASE брошенного держателя пишется ТОЛЬКО
# явным --osvobodit (sudit-путь отказывает без записей: К-01, frozen 140/5 :46).
# Фактический OBJECT каждого item пакета (то, что пишется в START): буфер
# "idx|OBJECT" — решение по пакету принимается до раздачи, START пишется
# после, а фактический OBJECT известен только по итогам решения.
FAKT=''
fakt_zapis() { FAKT="${FAKT}${FAKT:+$'\n'}$1|$2"; }
fakt_dlya() {  # <idx> → фактический OBJECT (пусто, если нет)
  printf '%s\n' "$FAKT" | grep -E "^$1\|" | sed -n '1p' | cut -d'|' -f2
}
# 260: явный внешний triple предъявленного объекта (repository/pr) — буфер
# "idx|repository|pr". Заполняется ТОЛЬКО для судьи, чьё задание предъявило
# обе координаты; пустая запись означает «внутренний объект» — прежнее
# поведение D9 (поиск SHA в харнессе) сохраняется.
EXT=''
ext_zapis() {  # <idx> <repository> <pr>
  [ -n "$2" ] || return 0
  EXT="${EXT}${EXT:+$'\n'}$1|$2|$3"
}
ext_dlya() {  # <idx> → "repository|pr" (пусто, если внешнего предъявления нет)
  printf '%s\n' "$EXT" | grep -E "^$1\|" | sed -n '1p' | cut -d'|' -f2,3
}
# Отказы, которые общая строка владельца пропускает (слово владельца
# 21.11 12:06). Неотменяемые (изоляция, живой рабочий, мьютекс решения, живой
# судья, дубль пакета, живой автор, брошенный замок) в перечень НЕ входят —
# строка на них не действует.
ZAMOK_STROKA_RE='^РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ЗАМОК: [0-9]{3} [A-Z][A-Z_]*( [0-9a-f]{40})?$'
ZAMOK_STROKA_KODY='PAUZA_VLADELTSA PEREDACHA_NEDOSTOVERNA PEREDACHA_REMOTE'
zamok_stroka_iz() {  # <task> → "ok:<NNN>|<КОД>|<OBJECT или пусто>"|net
  local t="$1" c line
  # [D60 stroka-dubl] Считаются ВСЕ строки с маркером, а не только строки
  # полной грамматики: вторая строка маркера (даже вне грамматики) — отказ
  # (дубль/строка вне формата), разрешение не действует и не расходуется.
  c="$(kolvo_strok "$t" '^РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ЗАМОК:')"
  [ "$c" = '1' ] || { printf 'net'; return 0; }
  line="$(printf '%s\n' "$t" | grep -E "$ZAMOK_STROKA_RE" | sed -n '1p')"
  printf 'ok:%s' "$(printf '%s' "$line" | cut -d' ' -f2- | tr ' ' '|')"
}
# Разрешает ли общая строка владельца конкретный отказ: предмет совпадает,
# код — из разрешаемого перечня, OBJECT (если указан в строке) совпадает с
# OBJECT события, строка ещё не использована (одноразовая).
zamok_stroka_razreshayet() {  # <idx> <предмет> <КОД> <OBJECT события> → 0 да | 1 нет
  local idx="$1" n="$2" kod="$3" item_o="$4" task stroka sn sk so
  task="$(jq -r "(.tasks // [.])[$idx].task // \"\"" "$EVENT" 2>/dev/null)" || return 1
  stroka="$(zamok_stroka_iz "$task")"
  case "$stroka" in ok:*) : ;; *) return 1 ;; esac
  stroka="${stroka#ok:}"
  sn="${stroka%%|*}"; stroka="${stroka#*|}"
  sk="${stroka%%|*}"; so=''
  case "$stroka" in *\|*) so="${stroka#*|}" ;; esac
  [ "$sn" = "$n" ] || return 1
  [ "$sk" = "$kod" ] || return 1
  case " $ZAMOK_STROKA_KODY " in *" $kod "*) : ;; *) return 1 ;; esac
  if [ -n "$so" ]; then
    [ "$so" = "$item_o" ] || return 1
  fi
  # Строка уже израсходована — повторное использование той же строки отказ.
  ZAMOK_STROKA_OBJ="${so:--}"
  jq -se --arg r "$REPO_ID" --arg n "$n" --arg k "$kod" --arg o "$ZAMOK_STROKA_OBJ" \
    'any(.[]; .t == "override" and .repoId == $r and .subjectId == $n and .kod == $k and .object == $o)' \
    "$LEDGER" >/dev/null 2>&1 && return 1
  # Строка израсходована уже в текущем решении (буфер применений) — повтор отказ.
  case "$ZAMOK_STROKA_ISPOLNENO" in
    *"$n|$kod|$ZAMOK_STROKA_OBJ"*) return 1 ;;
  esac
  return 0
}

# Дельта tip всегда против первого родителя линии wip; root — против пустого дерева.
puti_kommita() {  # <worktree> <commit>
  local parent
  if parent="$(git -C "$1" rev-parse --verify "$2^1" 2>/dev/null)"; then
    git -C "$1" diff-tree --no-commit-id --name-only --no-renames -r "$parent" "$2"
  else
    git -C "$1" diff-tree --root --no-commit-id --name-only --no-renames -r "$2"
  fi
}

# [D45 verdict-path] Белый список вердиктных путей предмета — ОДИН предикат
# для резолвера и kodovaja_granica (инвариант 3: список D9b тот же, что у
# резолвера; третья копия грамматики разошлась — Б-1 Rev208).
verdikt_put() {  # <NNN> <path> → 0 вердиктный путь | 1 нет
  local n="$1" p="$2"
  [[ "$p" =~ ^verdicts/(critic|adversary|review)/contracts-$n(-[A-Za-z0-9._-]+)?\.md$ \
    || "$p" =~ ^\.review/[A-Za-z0-9._-]+\.md$ ]]
}

# [D43 verdict-object] Один resolver для D9, передачи и pre_judge.
# Только линейный хвост обычных verdict-файлов этого предмета прозрачен.
object_kandidata() {  # <worktree> <NNN> <ref> → исходный OBJECT
  local wt="$1" n="$2" ref="$3" tip paths p base='' c parents role dir body value entries
  tip="$(git -C "$wt" rev-parse --verify "$ref^{commit}" 2>/dev/null)" || return 1
  paths="$(puti_kommita "$wt" "$tip")" || return 1
  [ -n "$paths" ] || return 1 # [D50 empty-tip]
  # Непредметный/смешанный коммит — новая кодовая граница, не вердиктный хвост.
  while IFS= read -r p; do
    verdikt_put "$n" "$p" \
      || { printf '%s\n' "$tip"; return 0; }
  done <<< "$paths"
  while IFS= read -r p; do
    [[ "$p" == .review/* ]] && continue
    body="$(git -C "$wt" show "$tip:$p" 2>/dev/null)" || return 1
    value="$(printf '%s\n' "$body" | grep '^OBJECT=')" || return 1
    [[ "$value" =~ ^OBJECT=[0-9a-f]{40}$ ]] || return 1
    value="${value#OBJECT=}"
    [ -z "$base" ] || [ "$base" = "$value" ] || return 1
    base="$value"
  done <<< "$paths"
  # .review-only не самодекларирует корень: наследует канонический OBJECT родителя.
  if [ -z "$base" ]; then
    base="$(object_kandidata "$wt" "$n" "$tip^1")" || return 1
  fi
  [ -n "$base" ] && [ "$base" != "$tip" ] || return 1
  git -C "$wt" merge-base --is-ancestor "$base" "$tip" 2>/dev/null || return 1
  # [D49 object-root] Строгий предок сам обязан быть кодовой границей.
  # Рекурсия убывает по ancestry; V1(OBJECT=C) не становится новым корнем V2.
  [ "$(object_kandidata "$wt" "$n" "$base")" = "$base" ] || return 1
  entries="$(git -C "$wt" rev-list "$base..$tip")" || return 1
  [ -n "$entries" ] || return 1
  while IFS= read -r c; do
    # [D44 verdict-history] Проверяется КАЖДЫЙ коммит, не нетто-diff.
    parents="$(git -C "$wt" show -s --format=%P "$c")" || return 1
    [[ "$parents" =~ ^[0-9a-f]{40}$ ]] || return 1
    paths="$(git -C "$wt" diff-tree --no-commit-id --name-only --no-renames -r "$c")" || return 1
    [ -n "$paths" ] || return 1
    while IFS= read -r p; do
      # [D45 verdict-path] Белый список, а не исключение «всё кроме scripts».
      verdikt_put "$n" "$p" || return 1
      dir="${p#verdicts/}"; dir="${dir%%/*}"
      case "$dir" in review|.review) role=reviewer ;; *) role="$dir" ;; esac
      # [D46 verdict-author] Автор и коммиттер того же судейского канала.
      [ "$(git -C "$wt" show -s --format=%an "$c")" = "$role" ] \
        && [ "$(git -C "$wt" show -s --format=%cn "$c")" = "$role" ] || return 1
      # [D47 verdict-blob] Не удаление/симлинк/исполняемый файл.
      [[ "$(git -C "$wt" ls-tree "$c" -- "$p")" == "100644 blob "* ]] || return 1
      [[ "$p" == .review/* ]] && continue
      body="$(git -C "$wt" show "$c:$p" 2>/dev/null)" || return 1
      value="$(printf '%s\n' "$body" | grep '^OBJECT=')" || return 1
      # [D48 verdict-binding] Ровно одна самостоятельная строка, тот же OBJECT.
      [ "$value" = "OBJECT=$base" ] || return 1
    done <<< "$paths"
  done <<< "$entries"
  printf '%s\n' "$base"
}

# ── [208] допуск судьи по предковости: публикация и кодовая граница ──────────
# Публикация OBJECT: main ЛИБО ветка предмета на origin, читается в НОСИТЕЛЕ
# (r_wt) — том же репозитории, где резолвился кандидат D9. Отсутствие/усталость
# origin-view носителя — отказ (fail-closed), не молчаливый допуск.
obj_opublikovan() {  # <worktree> <NNN> <object> → 0 опубликован | 1 нет
  local wt="$1" n="$2" o="$3" ref
  git -C "$wt" merge-base --is-ancestor "$o" refs/remotes/origin/main 2>/dev/null && return 0
  while IFS= read -r ref; do
    [ -n "$ref" ] || continue
    git -C "$wt" merge-base --is-ancestor "$o" "$ref" 2>/dev/null && return 0
  done < <(git -C "$wt" for-each-ref --format='%(refname)' "refs/remotes/origin/wip/$n/")
  return 1
}
# Кодовая граница [D9b]: дельта OBJECT против первого родителя содержит путь
# ВНЕ белого списка вердиктных артефактов предмета (тот же список, что у
# object_kandidata) — вердиктный хвост не становится объектом суда и «вперёд».
kodovaja_granica() {  # <worktree> <NNN> <object> → 0 граница | 1 нет
  local wt="$1" n="$2" o="$3" p
  while IFS= read -r p; do
    verdikt_put "$n" "$p" || return 0
  done < <(puti_kommita "$wt" "$o")
  return 1
}

command -v jq   >/dev/null 2>&1 || skip 'нет jq'
command -v git  >/dev/null 2>&1 || skip 'нет git'
command -v find >/dev/null 2>&1 || skip 'нет find'

MODE=''; SOST=''; ZHUR=''; REPO=''; EVENT=''; NNN_ARG=''; HOLDER_ARG=''
while [ "$#" -gt 0 ]; do
  case "$1" in
    --sudit|--osvobodit|--uchet|--peredat|--object|--snapshot) MODE="$1" ;;
    --sostojanie) SOST="${2:?}"; shift ;;
    --zhurnaly)   ZHUR="${2:?}"; shift ;;
    --repo)       REPO="${2:?}"; shift ;;
    --help|-h)    usage ;;
    *) if [ "$MODE" = '--sudit' ]; then EVENT="$1"
       elif [ "$MODE" = '--osvobodit' ] || [ "$MODE" = '--peredat' ] || [ "$MODE" = '--object' ] || [ "$MODE" = '--snapshot' ]; then
         if [ -z "$NNN_ARG" ]; then NNN_ARG="$1"
         elif [ -z "$HOLDER_ARG" ]; then HOLDER_ARG="$1"; else EVENT="$1"; fi
       else usage; fi ;;
  esac
  shift
done
[ -n "$MODE" ] || usage
if [ "$MODE" = '--snapshot' ]; then
  [[ "$NNN_ARG" =~ ^[0-9]{3}$ ]] && [[ "$HOLDER_ARG" =~ ^wip/$NNN_ARG/[^/]+$ ]] \
    && [[ "$EVENT" = /* ]] && [ ! -e "$EVENT" ] || usage
  resolved="$(object_kandidata "$REPO" "$NNN_ARG" "refs/heads/$HOLDER_ARG")" \
    || otp OBJECT_RASHODITSJA 'носитель не сохраняет судимый OBJECT'
  # [D51 runtime-object] Runtime получает checkout OBJECT, не checkout носителя.
  # Git создаёт отдельный detached worktree; ветка автора не сдвигается.
  git -C "$REPO" -c core.hooksPath=/dev/null worktree add --quiet --detach "$EVENT" "$resolved" \
    || skip 'не создан runtime-worktree OBJECT'
  printf 'OBJECT=%s\nRUNTIME_WORKTREE=%s\n' "$resolved" "$EVENT"
  exit 0
fi
if [ "$MODE" = '--object' ]; then
  [[ "$NNN_ARG" =~ ^[0-9]{3}$ ]] && [[ "$HOLDER_ARG" =~ ^wip/$NNN_ARG/[^/]+$ ]] || usage
  object_kandidata "$REPO" "$NNN_ARG" "refs/heads/$HOLDER_ARG" \
    || otp OBJECT_RASHODITSJA 'носитель не сохраняет судимый OBJECT'
  exit 0
fi
[ -n "$SOST" ] && [ -n "$ZHUR" ] && [ -n "$REPO" ] || usage
[ -d "$SOST" ] || skip "состояния нет: $SOST"
[ -d "$ZHUR" ] || skip "журналов нет: $ZHUR"
REPO="$(cd "$REPO" 2>/dev/null && pwd -P)" || skip "репо нет: $REPO"
git -C "$REPO" rev-parse --git-dir >/dev/null 2>&1 || skip "не репозиторий: $REPO"
LEDGER="$SOST/uchet.jsonl"
# [D34 uchet-lazy] Готовность без создания файла: отказ до записи не
# оставляет учёт; --uchet остаётся читающим.
if ! { [ -r "$LEDGER" ] || { [ ! -e "$LEDGER" ] && [ -w "$SOST" ]; }; }; then
  skip "учёт не создать: $LEDGER"
fi

# [D17 repo-id] repoId — пространство имён замка: репозиторий РЕЕСТРА предмета
# (--repo), литеральный basename origin; общий у рабочих и судей предмета.
REPO_URL="$(git -C "$REPO" remote get-url origin 2>/dev/null)" || REPO_URL=''
REPO_ID="${REPO_URL##*/}"; REPO_ID="${REPO_ID%.git}"
[ -n "$REPO_ID" ] || REPO_ID="$(basename "$REPO")"

# 229 (Г-8): эффективный judges.policy — из профиля, через существующий
# резолвер (не raw profile_get и не чтение битого JSON). Известное неверное
# значение — fail-closed ДО любой записи в учёт; отсутствие эффективного
# ключа — прежний режим (JUDGE_POLICY=null: кап и пороги не действуют).
# Числа политики — данные (config/judges-policy.json), в коде двери не зашиты.
JUDGE_POLICY="$(python3 -B "$(dirname "${BASH_SOURCE[0]}")/judges_policy.py" resolve --repo "$REPO")" \
  || otp BITYJ_VHOD 'judges.policy: POLICY_INVALID'

ts_now() { date -u '+%Y-%m-%dT%H:%M:%SZ'; }

# [D2 yield-istochnik] журнал: состояние holder; yield — литерал отклика
# инструмента; брошенность — молчание журнала дольше BROSHEN_TTL_MIN.
stare_holder() {  # <holder> → yield|bezhit|broshen|net_fajla
  local h="$1" jf
  case "$h" in
    ''|*[!A-Za-z0-9._-]*) printf 'net_fajla'; return 0 ;;
  esac
  jf="$(find "$ZHUR" -type f -name "${h}.jsonl" -print | sed -n '1p')"
  if [ -z "$jf" ]; then printf 'net_fajla'; return 0; fi
  if grep -Fq '"toolName":"yield"' "$jf"; then printf 'yield'; return 0; fi
  # [D2b session-exit] omp 18.18.8: субагент завершает работу БЕЗ инструмента
  # yield; рантайм пишет ПОСЛЕДНЕЙ строкой журнала событие завершения сессии
  # {"type":"custom","customType":"session_exit","data":{…,"kind":"normal"…}}
  # (замер 2026-11-12 по журналам станции: 2516 normal / 231 signal, все
  # записи — type=custom). Нормальное завершение = сдача (слово владельца
  # 2026-11-12). Маркер — ТОЛЬКО структурные поля события рантайма (jq select
  # ПОСЛЕДНЕЙ строки: .type=="custom" ∧ .customType=="session_exit" ∧
  # .data.kind=="normal"): литералы в теле ЧУЖОЙ записи (текст сообщения,
  # args инструмента, вложенные данные события иного типа) сдачей НЕ являются;
  # kind≠normal (аварийный/сигнальный выход) — не сдача.
  if tail -n 1 "$jf" | jq -e 'select(.type == "custom" and .customType == "session_exit" and .data.kind == "normal")' >/dev/null 2>&1; then
    printf 'yield'; return 0
  fi
  if [ -n "$(find "$jf" -mmin +"$BROSHEN_TTL_MIN" -print)" ]; then
    printf 'broshen'
  else
    printf 'bezhit'
  fi
}

# [235] ОБЩИЙ ЧИТАТЕЛЬ ЗАКРЫТИЯ — ОДНА КОПИЯ (scripts/lib_closed_subject.sh).
# Замок предмета и общая дверь спавна (scripts/check_closed_subject.sh) читают
# закрытие ОДНИМ и тем же читателем: profile_paths/profil_sostoyanie/
# reestr_put/list_sheet/predmet_zakryt перенесены МЕХАНИЧЕСКИ (тела прежние,
# правила чтения листа/профиля прежние, три знака прежние); второго парсера
# листа/профиля в дереве не заводится. na_pauze (пауза) читает тот же
# list_sheet — прежние трёхзначные результаты сохранены.
# Сосед берётся по расположению (тот же пин, что у соседа next_id.sh); если
# дверь запущена КОПИЕЙ вне своего scripts/ (обманные копии батареи 140) —
# сосед берётся из репозитория рабочего каталога, как у соседа next_id.sh.
# Соседа нет — дверь продолжает судить то, что от читателя НЕ зависит, и
# отвечает fail-closed там, где ВЕРДИКТ читателя нужен (заглушки ниже).
_closed_lib="$(cd "$(dirname "${BASH_SOURCE[0]}")" 2>/dev/null && pwd -P)/lib_closed_subject.sh"
if [ ! -r "$_closed_lib" ]; then
  _closed_top="$(git rev-parse --show-toplevel 2>/dev/null)" || _closed_top=''
  if [ -n "$_closed_top" ] && [ -r "$_closed_top/scripts/lib_closed_subject.sh" ]; then
    _closed_lib="$_closed_top/scripts/lib_closed_subject.sh"
  fi
fi
# [235-fix] ЧИТАТЕЛЬ НЕ ОБЯЗАТЕЛЕН ДЛЯ ЗАГРУЗКИ ДВЕРИ. Прежний отказ на
# загрузке (нет соседа-читателя → rc 2) ломал ГРАММАТИКУ двери в копии без
# соседа (обманные копии батареи 140: install без scripts/lib_closed_subject.sh):
# вместо отказа двери о предмету наблюдался чужой отказ «страж сломан».
# Читатель нужен не всюду: грамматика входа (BITYJ_VHOD и подобные) от него
# НЕ зависит, а там, где нужен его ВЕРДИКТ (пауза, класс риска, счёт
# слотов), дверь отвечает fail-closed. ЗАГЛУШКИ НИ ОДНОГО ФАЙЛА НЕ ЧИТАЮТ:
# каждая отвечает тем же знаком, что и общий читатель при недостоверенном
# реестре (2 — «недоступно»), поэтому второй парсер листа/профиля в дереве не
# заводится (И2): чтение — только в scripts/lib_closed_subject.sh.
_closed_reader=0
if [ -r "$_closed_lib" ]; then
  # shellcheck source=/dev/null
  . "$_closed_lib"
  # Читатель, который не подключился (битый сосед), — тот же случай, что его
  # нет: заглушки ниже, fail-closed там, где нужен вердикт.
  if command -v predmet_zakryt >/dev/null 2>&1 && command -v list_sheet >/dev/null 2>&1 \
     && command -v reestr_put >/dev/null 2>&1 && command -v profile_paths >/dev/null 2>&1 \
     && command -v profil_sostoyanie >/dev/null 2>&1; then
    _closed_reader=1
  fi
fi
if [ "$_closed_reader" = 0 ]; then
  profile_paths() { return 1; }      # путь реестра не выводится
  profil_sostoyanie() { return 2; }   # профиль НЕ удостоверен
  reestr_put() { return 1; }          # путь листа не выводится
  list_sheet() { return 2; }          # лист НЕ удостоверен
  predmet_zakryt() { return 2; }      # закрытие НЕ удостоверено
fi
# Требование читателя: 0 — читатель подключён; иначе вызывающий сам решает,
# чем ответить (fail-closed: отказ или «нечем проверить»).
closed_reader_trebovan() { [ "$_closed_reader" = 1 ]; }
# [registry-profile] Каталог контрактов кандидата: workflowPaths.contracts
# профиля владельца (без профиля — contracts/). Путь — относительный ко
# репозиторию: по нему ищем каталог в дереве OBJECT.
kontrakt_kat() {  # <репозиторий владельца> → относительный каталог | пусто
  local repo="$1" abs paths kat sost
  sost=0; profil_sostoyanie "$repo" || sost=$?
  case "$sost" in
    0) printf 'contracts'; return 0 ;;
    2) return 1 ;;
  esac
  abs="$(cd "$repo" 2>/dev/null && pwd -P)" || return 1
  paths="$(profile_paths "$repo")" || return 1
  kat="$(printf '%s\n' "$paths" | jq -er '.contracts')" || return 1
  printf '%s' "${kat#"$abs/"}"
}
# [D15 pauza] ПАУЗА владельца — строка pauzy.tsv в реестре профиля.
# [D61 profil-nedostupen] Коды возврата РАЗЛИЧНЫ: 0 — пауза есть; 1 — паузы
# нет (реестр прочитан); 2 — путь реестра НЕ УДОСТОВЕРЕН (битый/нечитаемый
# профиль) — ошибка чтения НЕ есть «нет паузы» (fail-closed).
# [D63 pauza-trio] Чтение источника паузы ТРЁХЗНАЧНО (К-03б, общий ремонт,
# слово владельца 22.11): (1) ЕСТЬ — лист существует или является ссылкой:
# удостоверен только читаемый ФАЙЛ, цель всех ссылок внутри репо
# (readlink -f); иначе НЕДОСТУПНО. (2) НЕТ — лист заведомо отсутствует по
# ЗАМКНУТОМУ правилу: -e ложно и -L ложь И вся цепочка родителей до корня
# репо — настоящие каталоги без ссылок и с правом обхода; первый
# отсутствующий родитель правила не нарушает (ниже него заведомо нет).
# (3) НЕДОСТУПНО — любое иное состояние: симлинк листа/родителя (висячий,
# цикл, побег из репо), каталог вместо файла, нет прав, ошибка чтения.
# Проверка и чтение — ОДНО открытие (TOCTOU): лист, исчезнувший между
# проверкой и чтением, не трактуется как «нет паузы».
# [D63 list-sheet] ЧТЕНИЕ ЛИСТА РЕЕСТРА — ОДНА механика для паузы и реестра
# закрытия (R-0210): тело читателя листа перенесено в общий читатель
# scripts/lib_closed_subject.sh (функция list_sheet) — якорей защит в дереве
# ровно один, второй копии правила нет. Прежние три знака (0 — строка есть,
# 1 — листа/строки нет, 2 — лист НЕ УДОСТОВЕРЕН) и прежнее правило
# удостоверения листа сохранены без изменений.
na_pauze() {  # <NNN> → 0 пауза | 1 нет паузы | 2 недоступно
  local f
  LISTA_PUT="$(reestr_put "$REPO" pauzy.tsv)" || return 2
  list_sheet "$1"
}
# [R-0210 zakryt-bez-done] Предмет, закрытый без done-тега, слот группы НЕ
# занимает (слово владельца R-0210) — как done и пауза. Источник закрытия —
# реестр владельца closed-without-done.tsv: путь reestr_put (workflowPaths.
# registry профиля; без профиля — registry/ репозитория). Правила удостоверения
# листа (R-0210 pust-lek/roditeli/zapasnoj-put), правило номера (pole-nomera:
# ПЕРВОЕ поле строки, TAB-разделитель, сравнение литеральное) и три знака
# чтения перенесены в общий читатель scripts/lib_closed_subject.sh (функция
# predmet_zakryt) — второй копии правила в дереве нет.
# [D18 done-uchet] done-тег закрывает слот предмета (локальные теги чекаута).
predmet_done() { [ -n "$(git -C "$REPO" tag -l "done/contracts/$1/*")" ]; }
# [D13 klass-riska] строка «КЛАСС РИСКА:» обязательна: нет декларации — класс
# не определён (fail-closed, слово владельца 24.10). [D31 frozen-risk]
# По слову 19.11 класс — дерево закреплённого frozen владельца предмета,
# не дерево OBJECT, main/latest или грязный рабочий каталог.
# Каталог контрактов кандидата — из профиля владельца: workflowPaths.contracts
# (без профиля — contracts/); путь относительный ко репозиторию, по нему
# ищем каталог в дереве закреплённого frozen. Записи не-blob (симлинк/каталог
# с именем <NNN>-*.md) — нечитаемая запись канона (как D36) → neodnoznachno.
# [D29 odnoznachnyj-istochnik-riska] класс читается по ВСЕМ файлам предмета:
# ноль файлов, нет строки в любом из них, значение вне алфавита (обычный|
# рисковый) или РАЗНЫЕ значения — класс не определён; «первый результат»
# не каноничен (вердикт адверсария 140 вызов 1/2: один «рисковый» файл среди
# шести молча определял класс «обычный» — ревьюер шёл без адверсария).
# Перечень сортируется КАК НА БАЗЕ: строки «<mode> <tip> <sha>\t<имя>» под
# LC_ALL=C sort — сначала mode, затем tip, затем sha, затем имя (байты).
# Порядок перечня определяет диагностику неоднозначности (первый файл задаёт
# значение класса, остальные попадают в список neodnoznachno), поэтому он
# обязан совпадать с базой байт-в-байт (адверсарий 211, Б-1).
# Декларация — в любой позиции строки, хвост-основание допустим (норма
# roles/architect.md), вторая декларация в файле — неоднозначность.
# [D64 bootstrap-sudej] (211) 4-й аргумент НЕОБЯЗАТЕЛЬНЫЙ — репозиторий
# ВЛАДЕЛЬЦА: из его рабочего дерева читаются профиль каталога контрактов
# (kontrakt_kat) и legacy-реестр D30. Вызовы D42/D52 его не передают —
# владелец = тот же <worktree>, поведение базы байт-в-байт; D64 читает
# ДЕРЕВО OBJECT в носителе (r_wt), а профиль и legacy-реестр — у владельца
# (risk_repo): рабочий каталог носителя автора класс не задаёт, пока
# правило базы выбирает как risk_repo репозиторий, отличный от носителя
# автора; если risk_repo — сам носитель (клон без origin либо с иным
# origin) — унаследованная граница базы (211: ГРАНИЦА ПРИНЯТА ВЛАДЕЛЬЦЕМ,
# слово 23.11; арбитраж 2353d9e0b8 §4).
# [Б-1 перечень NUL-безопасен] Перечень файлов предмета читается через
# kontrakt_zapisi: `git ls-tree -z` печатает имя БАЙТ-в-байт. Обычный
# ls-tree цитирует и octal-экранирует не-ASCII имя ЦЕЛИКОМ
# ("211-\321\200\321\240\321\201\321\272.md") — поле имени перестаёт
# начинаться с <NNN>-, и такой файл ВЫПАДАЛ из перечня: подмена класса риска
# после заморозки (добавление файла 211-риск.md) была невидимой, предмет
# допускался без адверсария (адверсарий 211, Б-1). Имя с пробелом, кавычкой,
# обратным слешем и управляющими символами — обычный файл, в перечень входит.
#
# [Б-3 порядок перечня — как на базе] Порядок даёт СОРТИРОВКА ПОТОКА
# (`ls-tree -z | LC_ALL=C sort -z`), как на базе (1ec472715) и в модели:
# сортируется ЦЕЛАЯ запись «<mode> <tip> <sha>\t<имя>» — сначала mode, затем
# tip, затем sha, затем имя (байты); имя в ключе входит ЦЕЛИКОМ, равные ключи
# (одинаковые mode/tip/sha — одинаковое содержимое) разбирает ИМЯ (тай-брейк
# базы). Порядок записей дерева Git для тай-брейка не годится: каталог
# сравнивается как «имя/», а «/» (0x2f) больше «.» (0x2e) — каталоги-близнецы
# 211-a.md/ и 211-a.md.md/ на базе идут «211-a.md 211-a.md.md», а по дереву —
# наоборот (адверсарий 211, Б-1). TAB/LF в имени сортировку не рвут: записи
# разделяет NUL (sort -z), а не перевод строки.
kontrakt_zapisi() {  # <репозиторий> <tree:каталог> <NNN> → поток NUL-полей
  local wt="$1" derevo="$2" n="$3" zap meta imya mode tip sha
  while IFS= read -r -d '' zap; do
    [ -n "$zap" ] || continue
    meta="${zap%%$'\t'*}"; imya="${zap#*$'\t'}"
    case "$imya" in
      "$n"-*.md) ;;
      *) continue ;;
    esac
    mode=''; tip=''; sha=''
    read -r mode tip sha <<< "$meta"
    printf '%s\0%s\0%s\0%s\0' "$imya" "$mode" "$tip" "$sha"
  done < <(git -C "$wt" ls-tree -z "$derevo" 2>/dev/null | LC_ALL=C sort -z)
}
klass_riska() {  # <NNN> <worktree> <OBJECT> [<репозиторий владельца>] → risikovyj|obychnyj|net_stroki:<…>|neodnoznachno:<файлы>
  local n="$1" wt="$2" obj="$3" owner kat imya mode tip_zap blob put val znach='' ploh='' schetchik=0
  owner="${4:-$wt}"  # отдельной строкой: слова local раскрываются ДО присваиваний wt
  kat="$(kontrakt_kat "$owner")" || kat=''
  if [ -z "$kat" ]; then
    printf 'net_stroki:каталог контрактов в профиле владельца не объявлен'
    return 0
  fi
  if [ "$(git -C "$wt" cat-file -t "$obj:$kat" 2>/dev/null)" != tree ]; then
    printf 'net_stroki:каталога %s в дереве %s нет' "$kat" "$obj"
    return 0
  fi
  # Перечень — NUL-безопасно (kontrakt_zapisi): имя файла печатается
  # байт-в-байт, обычный ls-tree цитирует не-ASCII имя целиком, и такой файл
  # выпадал из перечня (адверсарий 211, Б-1). Порядок перечня — сортировкой
  # потока в kontrakt_zapisi (ls-tree -z | LC_ALL=C sort -z), как на базе.
  #
  # [Б-1 Rev211 класс читается ПО ПУТИ] Класс файла предмета берётся из
  # «git show <OBJECT>:<каталог>/<имя>» — как на базе (1ec472715) и в модели.
  # Имя с «^-» (211-a^-b.md) git по пути не разрешает (rc 128) — класс такого
  # файла НЕ ОПРЕДЕЛЁН (fail-closed), предмет рисковый. Чтение по blob
  # (git cat-file blob) эту границу обходило: ревьюер рискового по базе
  # предмета проходил без адверсария (Rev211, Б-1).
  while IFS= read -r -d '' imya && IFS= read -r -d '' mode \
        && IFS= read -r -d '' tip_zap && IFS= read -r -d '' blob; do
    schetchik=$((schetchik + 1))
    put="$imya"
    # Запись предмета — обычный файл: симлинк (120000), gitlink (160000) и
    # каталог (040000) каноном не являются (D36) — класс по ним не читается.
    # Исполняемый бит (100644 против 100755) на канон не влияет: оба обычных
    # файла (адверсарий 211, Б-2).
    if [ "$tip_zap" != blob ] || { [ "$mode" != 100644 ] && [ "$mode" != 100755 ]; }; then
      ploh="${ploh:+$ploh }$put"; continue
    fi
    val="$(git -C "$wt" show "$obj:$kat/$put" 2>/dev/null \
          | grep -E -o 'КЛАСС РИСКА:[[:blank:]]*(обычный|рисковый)([[:blank:].,;]|$)' \
          | sed -E -e 's/^КЛАСС РИСКА:[[:blank:]]*//' -e 's/[[:blank:].,;]$//')"
    # [D30 risk-legacy] старый frozen без строки класса (до слова владельца 24.10):
    # класс — из registry/risk-legacy.tsv по blob файла (колонки: blob, класс,
    # основание, подтвердил; норма roles/orchestrator.md §«Порядок судей и класс
    # риска»). blob — записи ДЕРЕВА закреплённого frozen; сам реестр — $owner
    # владельца предмета (станции либо продукта, 0814d2f5a): при bootstrap
    # D64 это репозиторий ВЛАДЕЛЬЦА (risk_repo), а не носитель автора —
    # незакоммиченный реестр носителя класс не задаёт.
    # Литеральное сравнение blob (awk -F'\t' $1==b), нет записи — класс
    # не определён (fail-closed).
    if [ -z "$val" ] && [ -f "$owner/registry/risk-legacy.tsv" ]; then
      val="$(awk -F'\t' -v b="$blob" 'b!="" && $1==b {print $2; exit}' "$owner/registry/risk-legacy.tsv")"
    fi
    case "$val" in
      обычный)  val='obychnyj' ;;
      рисковый) val='risikovyj' ;;
      *)        ploh="${ploh:+$ploh }$put"; continue ;;
    esac
    if [ -z "$znach" ]; then znach="$val"
    elif [ "$znach" != "$val" ]; then ploh="${ploh:+$ploh }$put"; fi
  done < <(kontrakt_zapisi "$wt" "$obj:$kat" "$n")
  if [ "$schetchik" -eq 0 ]; then printf 'net_stroki:файлов %s/%s-*.md в дереве %s нет' "$kat" "$n" "$obj"; return 0; fi
  if [ -n "$ploh" ]; then printf 'neodnoznachno:%s' "$ploh"; return 0; fi
  printf '%s' "$znach"
}

# ── учёт (jq над JSONL; значения из замкнутых алфавитов) ────────────────────
# [D34 uchet-lazy] Создание только перед первой записью START/RELEASE.
uchet_gotov() {  # 0 — запись возможна | 1 — нет
  if [ -e "$LEDGER" ]; then
    [ -f "$LEDGER" ] && [ -w "$LEDGER" ] || return 1
    return 0
  fi
  [ -w "$SOST" ] || return 1
  : >> "$LEDGER" 2>/dev/null || return 1
  return 0
}
poslednij_rabochij() {  # <NNN> → «holder<TAB>object<TAB>worktree<TAB>branch» | пусто
  jq -rs --arg r "$REPO_ID" --arg n "$1" '
    [ .[] | select(.t == "START" and .repoId == $r and .subjectId == $n and .klass == "rabochij") ]
    | last // empty
    | [ .holder, .object, .worktree, .branch ] | @tsv' "$LEDGER" 2>/dev/null
}

# v+1: последняя реальная работа остаётся START, передача — отдельный факт.
rabochij_json() {
  jq -cSrs --arg r "$REPO_ID" --arg n "$1" \
    '[.[] | select(.t=="START" and .repoId==$r and .subjectId==$n and .klass=="rabochij")] | last // empty' "$LEDGER"
}
# [registry-profile] Реестр контрактов владельца — файл РЕЕСТРА ПРОФИЛЯ
# (workflowPaths.registry); без профиля — реестр репозитория. Запасного пути
# нет: путь реестра — данные профиля, а не угадывание по дереву.
frozen_predmeta() {  # <NNN> <репозиторий владельца> → commit annotated frozen
  local row object ref owner put
  owner="$(cd "${2:-$REPO}" 2>/dev/null && pwd -P)" || return 1
  put="$(reestr_put "$owner" contracts.tsv)" || return 1
  put="${put#"$owner/"}"
  row="$(git -C "$owner" show "HEAD:$put" 2>/dev/null | grep -E "^$1 → [0-9a-f]{40}$")" || return 1
  [[ "$row" =~ ^$1\ →\ [0-9a-f]{40}$ ]] || return 1
  object="${row#* → }"
  [ "$(git -C "$owner" cat-file -t "$object" 2>/dev/null)" = tag ] || return 1
  while IFS= read -r ref; do
    if [ "$ref" = "$object" ]; then
      git -C "$owner" rev-parse --verify "$object^{commit}"
      return $?
    fi
  done < <(git -C "$owner" for-each-ref --format='%(objectname)' "refs/tags/frozen/contracts/$1/")
  return 1
}
# ── [D64 bootstrap-sudej] (211): класс судей реализации из ДЕРЕВА OBJECT ───────
# Слово владельца 22.11 (вариант А): когда закреплённый frozen недоступен
# (frozen_predmeta отказал: строки <NNN> → <frozen tag-object> на HEAD
# репозитория владельца нет, либо строка указывает не на frozen-тег), судья
# РЕАЛИЗАЦИИ (reviewer/adversary) читает класс риска из ДЕРЕВА OBJECT — но
# только по УДОСТОВЕРЕННОМУ локальному frozen-тегу предмета в репозитории
# ВЛАДЕЛЬЦА:
#   (б1) тег — annotated (объект-тег, не коммит) под
#        refs/tags/frozen/contracts/<NNN>/<v>, версия v — числовая
#        [1-9][0-9]*; выбор ТОЛЬКО новой версии — ЧИСЛОВОЙ максимум сравнением
#        digit-строк штатной сортировкой (сначала длина, затем порядок знаков в
#        C; арифметики shell нет — версия любой длины сравнима): живая /2
#        отменила /1, старая версия суд не удостоверяет; нечисловой суффикс
#        версии — пропуск (fail-closed);
#   (б2) коммит заморозки tag^{commit} — ПРЕДОК OBJECT (merge-base
#        --is-ancestor в носителе r_wt): заморозка входит в историю судимой
#        работы; заморозка с боковой линии не удостоверяет;
#   (б3) состав и блобы <каталог>/<NNN>-*.md в OBJECT и в коммите заморозки
#        равны ПОБАЙТОВО (перечень имён и blob-ша — как у klass_riska; blob-ша
#        в git и есть байты): подмена текста или строки класса в OBJECT после
#        заморозки различима; пустой перечень (файлов предмета нет) текста не
#        удостоверяет.
# Дерево OBJECT читается в носителе автора (r_wt — там D9 сверил tip ветки с
# OBJECT), профиль каталога контрактов и legacy-реестр D30 — из репозитория
# ВЛАДЕЛЬЦА (risk_repo): незакоммиченные файлы носителя класс не задают,
# пока правило базы выбирает как risk_repo репозиторий, отличный от носителя
# автора; если risk_repo — сам носитель (клон без origin либо с иным origin) —
# унаследованная граница базы (211: ГРАНИЦА ПРИНЯТА ВЛАДЕЛЬЦЕМ, слово 23.11;
# арбитраж 2353d9e0b8 §4).
# Промах любого условия — bootstrap НЕ применяется: прежнее поведение
# (KLASS_RISKA_NET, предмет считается рисковым). critic/critic-sol — как в
# D52 (bootstrap только при нуле frozen-тегов предмета); порядок судей
# рискового (D14/D59) не меняется — bootstrap лишь уточняет класс.
poslednj_frozen_teg() {  # <NNN> <репозиторий владельца> → tag-object новой версии | пусто
  local n="$1" owner="$2" teg
  teg="$(git -C "$owner" for-each-ref --format='%(refname)' "refs/tags/frozen/contracts/$n/" 2>/dev/null \
    | awk -v pre="refs/tags/frozen/contracts/$n/" '{ v = substr($0, length(pre) + 1); if (v ~ /^[1-9][0-9]*$/) print length(v) "\t" v "\t" $0 }' \
    | LC_ALL=C sort -t$'\t' -k1,1n -k2,2 | tail -n 1 | cut -f3)"
  [ -n "$teg" ] || return 1
  git -C "$owner" rev-parse --verify "$teg" 2>/dev/null || return 1
}
# Перечни файлов предмета двух деревьев равны побайтово (инвариант 1б3):
# сверка идёт по СТРОКАМ «%q имя sha», ОТСОРТИРОВАННЫМ (LC_ALL=C): в ключ
# сравнения mode НЕ входит (исполняемый бит не влияет на удостоверение:
# 100644 и 100755 — оба обычных файла, адверсарий 211, Б-2). Попарная
# сверка «запись к записи» в порядке ПЕРЕЧНЯ не годилась: порядок перечня
# начинается с mode (kontrakt_zapisi сортирует ЦЕЛУЮ запись ls-tree), и
# смена одного exec-бита после заморозки переставляла записи OBJECT
# относительно перечня заморозки — удостоверение снималось, хотя ни имя,
# ни blob-ша не разошлись (Rev211, Б-1). Записи — обычные файлы (тип blob,
# mode 100644/100755) с обеих сторон: симлинк (120000), gitlink (160000)
# и каталог (040000) перечень не удостоверяют; пустой перечень (файлов
# предмета нет) — тоже. Перечни читаются NUL-безопасно (kontrakt_zapisi),
# имя — байт-в-байт (адверсарий 211, Б-1).
kontrakt_perechen() {  # <репозиторий> <tree:каталог> <NNN> → «%q имя sha» по строке | rc 1 — запись не обычный файл
  local wt="$1" derevo="$2" n="$3" imya mode tip sha
  while IFS= read -r -d '' imya && IFS= read -r -d '' mode \
        && IFS= read -r -d '' tip && IFS= read -r -d '' sha; do
    [ "$tip" = blob ] || return 1
    { [ "$mode" = 100644 ] || [ "$mode" = 100755 ]; } || return 1
    printf '%q %s\n' "$imya" "$sha"
  done < <(kontrakt_zapisi "$wt" "$derevo" "$n")
}
perechen_kontrakta_raven() {  # <репозиторий> <treeO:каталог> <treeF:каталог> <NNN> → 0 равны | 1 нет
  local wt="$1" derevo_o="$2" derevo_f="$3" n="$4" spO spF
  spO="$(kontrakt_perechen "$wt" "$derevo_o" "$n")" || return 1
  spF="$(kontrakt_perechen "$wt" "$derevo_f" "$n")" || return 1
  # Пустой перечень текста не удостоверяет.
  [ -n "$spO" ] || return 1
  [ "$(printf '%s\n' "$spO" | LC_ALL=C sort)" = "$(printf '%s\n' "$spF" | LC_ALL=C sort)" ]
}
# Удостоверен ли frozen-тег новой версии для дерева OBJECT: 0 — да | 1 — нет.
frozen_udostoveren_objectu() {  # <NNN> <репозиторий владельца> <r_wt> <OBJECT> → 0 да | 1 нет
  local n="$1" owner="$2" wt="$3" obj="$4" teg F kat
  teg="$(poslednj_frozen_teg "$n" "$owner")" || return 1
  [ -n "$teg" ] || return 1
  [ "$(git -C "$owner" cat-file -t "$teg" 2>/dev/null)" = tag ] || return 1
  F="$(git -C "$owner" rev-parse --verify "$teg^{commit}" 2>/dev/null)" || return 1
  git -C "$wt" merge-base --is-ancestor "$F" "$obj" 2>/dev/null || return 1
  kat="$(kontrakt_kat "$owner")" || return 1
  perechen_kontrakta_raven "$wt" "$obj:$kat" "$F:$kat" "$n" || return 1
  return 0
}
peredacha_iz_ucheta() {
  jq -crs --arg r "$REPO_ID" --arg n "$1" '
    reduce .[] as $e (null;
      if $e.repoId!=$r or $e.subjectId!=$n then .
      elif $e.t=="START" and $e.klass=="rabochij" then null
      elif $e.t=="PEREDACHA" then $e else . end) // empty' "$LEDGER" 2>/dev/null
}
perenos_otkaz() {
  # Отказ проверяемой передачи. Общая строка владельца (одноразовая)
  # пропускает ровно этот отказ для этого предмета (и OBJECT, если указан):
  # тогда проверка прерывается (rc 1 от вызывающего), применение строки
  # пишется в учёт. Без строки — отказ как прежде.
  if [ -n "${PEREDACHA_IDX:-}" ] \
     && zamok_stroka_razreshayet "$PEREDACHA_IDX" "$PEREDACHA_N" "$1" "${PEREDACHA_OBJ:-}"; then
    zapis_override "$PEREDACHA_N" "$1" "$ZAMOK_STROKA_OBJ"
    PEREDACHA_PRORYVAN=1
    return 1
  fi
  mutexi_snyat_vse
  otp "$1" "проверяемая передача: $2"
}
# Предупреждение в проверке передачи (слово владельца 21.11 12:06): код —
# предупреждение, проверка продолжается, факт — в записи.
perenos_predupr() {  # <КОД> <детали>
  predupr "$PEREDACHA_N" "$1" "проверяемая передача: $2" "${P_OBJECT:-}"
}
proverit_peredachu() {  # <subject> <receipt commit>; результат — P_* в памяти
  local n="$1" c="$2" worker digest path reg reg_put ptag pobj pcommit
  PEREDACHA_N="$n"
  PEREDACHA_PRORYVAN=''
  [[ "$c" =~ ^[0-9a-f]{40}$ ]] \
    || perenos_otkaz PEREDACHA_NEDOSTOVERNA 'commit вне алфавита'
  # [D35 receipt-origin] Только неизменяемое свидетельство станции на origin/main.
  git -C "$REPO" merge-base --is-ancestor "$c" refs/remotes/origin/main 2>/dev/null \
    || perenos_otkaz PEREDACHA_NEDOSTOVERNA 'свидетельство не опубликовано на origin/main'
  [ "$(git -C "$REPO" show -s --format=%an "$c")" = orchestrator ] \
    && [ "$(git -C "$REPO" show -s --format=%cn "$c")" = orchestrator ] \
    || perenos_predupr PEREDACHA_AVTOR 'свидетельство не оркестратора'
  path="registry/dostavki/$n.json"
  [ "$(git -C "$REPO" ls-tree "$c" -- "$path" | cut -d' ' -f1)" = 100644 ] \
    || perenos_otkaz PEREDACHA_NEDOSTOVERNA 'свидетельство не обычный файл'
  P_JSON="$(git -C "$REPO" show "$c:$path" 2>/dev/null)" \
    || perenos_otkaz PEREDACHA_NEDOSTOVERNA 'нет свидетельства'
  # Формат судится JSON Schema стандартным движком, не набором shell-предикатов.
  local schema_rc=0
  python3 -c '
import json, sys
try:
    from jsonschema import Draft202012Validator
except ImportError:
    sys.exit(2)
n, r = sys.argv[2:4]
def string(pattern):
    return {"type":"string", "pattern":pattern+"(?![\\s\\S])"}
properties = {
    "version":{"const":1}, "repoId":{"const":r}, "subjectId":{"const":n},
    "holder":string("^[A-Za-z0-9._-]+$"),
    "author":{"enum":sys.argv[4].split()},
    "workerStart":string("^[0-9a-f]{64}$"), "object":string("^[0-9a-f]{40}$"),
    "frozenObject":string("^[0-9a-f]{40}$"), "frozenCommit":string("^[0-9a-f]{40}$"),
    "frozenTag":string("^frozen/contracts/"+n+"/[1-9][0-9]*$"),
    "branch":string("^wip/"+n+"/[A-Za-z0-9._-]+$"),
    "worktree":string("^/[^\\x00-\\x1f|]+$"),
    "canonicalRemote":string("^ssh://git@github[.]com/[A-Za-z0-9._-]+/[A-Za-z0-9._-]+[.]git$")
}
schema = {"type":"object", "additionalProperties":False,
          "properties":properties, "required":list(properties)}
try:
    document = json.loads(sys.argv[1])
except ValueError:
    sys.exit(1)
sys.exit(1 if next(Draft202012Validator(schema).iter_errors(document), None) else 0)
' "$P_JSON" "$n" "$REPO_ID" "$WORKERS" || schema_rc=$?
  case "$schema_rc" in
    0) : ;;
    1) perenos_otkaz PEREDACHA_NEDOSTOVERNA 'схема свидетельства' ;;
    *) mutexi_snyat_vse; skip 'JSON Schema: python3/jsonschema недоступны' ;;
  esac
  # [D55 override-abort] Общая строка владельца пропустила отказ выше — остальные
  # проверки передачи не выполняются (rc 1 вызывающему: поля берутся из заявки
  # в учёте, применение строки уже записано).
  [ -z "$PEREDACHA_PRORYVAN" ] || return 1
  worker="$(rabochij_json "$n")"
  [ -n "$worker" ] || perenos_predupr RABOCHEGO_NET 'нет реального рабочего START'
  digest="$(printf '%s' "$worker" | sha256sum | cut -d' ' -f1)"
  # [D36 receipt-worker] Свидетельство связано со всей исходной строкой START.
  [ "$digest" = "$(printf '%s' "$P_JSON" | jq -r .workerStart)" ] \
    && [ "$(printf '%s' "$worker" | jq -r .holder)" = "$(printf '%s' "$P_JSON" | jq -r .holder)" ] \
    || perenos_otkaz PEREDACHA_NEDOSTOVERNA 'последний START изменён или другой'
  [ "$(stare_holder "$(printf '%s' "$worker" | jq -r .holder)")" = yield ] \
    || perenos_otkaz AVTOR_ESHCHO_RABOTAET 'исходный автор не сдал'
  [ "$(printf '%s' "$worker" | jq -r .rol)" = "$(printf '%s' "$P_JSON" | jq -r .author)" ] \
    || perenos_predupr PEREDACHA_AVTOR 'роль исходного автора'
  P_WT="$(printf '%s' "$P_JSON" | jq -r .worktree)"
  P_BRANCH="$(printf '%s' "$P_JSON" | jq -r .branch)"
  P_OBJECT="$(printf '%s' "$P_JSON" | jq -r .object)"
  # [D55 override-abort] Отказ пропущен — проверка передачи прервана.
  [ -z "$PEREDACHA_PRORYVAN" ] || return 1
  # [D37 receipt-remote] CanonicalRemote удостоверен станцией, не basename продукта.
  [ "$(git -C "$P_WT" remote get-url origin 2>/dev/null)" = "$(printf '%s' "$P_JSON" | jq -r .canonicalRemote)" ] \
    || perenos_otkaz PEREDACHA_REMOTE 'origin продукта не канонический'
  # Пустой OBJECT свидетельства — дефект результата, не расхождение носителя.
  # Проверяем до resolver: [D50] иначе делает этот прежний отказ недостижимым.
  [ -n "$(puti_kommita "$P_WT" "$P_OBJECT")" ] \
    || perenos_otkaz PEREDACHA_NEDOSTOVERNA 'пустой продуктовый результат'
  [ "$(object_kandidata "$P_WT" "$n" "refs/heads/$P_BRANCH")" = "$P_OBJECT" ] \
    || perenos_predupr OBJECT_RASHODITSJA 'живой tip продукта изменился'
  [ "$(printf '%s' "$P_JSON" | jq -r .canonicalRemote)" != "$REPO_URL" ] \
    || perenos_otkaz PEREDACHA_REMOTE 'носитель не внешний продукт'
  # [D38 receipt-author] Доставлен настоящий непустой результат того же автора.
  [ "$(git -C "$P_WT" show -s --format=%an "$P_OBJECT" 2>/dev/null)" = "$(printf '%s' "$P_JSON" | jq -r .author)" ] \
    || perenos_predupr PEREDACHA_AVTOR 'автор продуктового коммита'
  ptag="$(printf '%s' "$P_JSON" | jq -r .frozenTag)"
  pobj="$(printf '%s' "$P_JSON" | jq -r .frozenObject)"
  pcommit="$(printf '%s' "$P_JSON" | jq -r .frozenCommit)"
  # [D39 receipt-frozen] Версия из реестра В ДЕРЕВЕ свидетельства, не latest/main.
  # [registry-profile] Путь реестра — тот же, что в frozen_predmeta: реестр
  # профиля (без профиля — реестр репозитория).
  reg_put="$(reestr_put "$REPO" contracts.tsv)" || reg_put=''
  reg_put="${reg_put#"$REPO/"}"
  reg=''
  if [ -n "$reg_put" ]; then
    reg="$(git -C "$REPO" show "$c:$reg_put" 2>/dev/null | LC_ALL=C grep -E "^$n → " )"
  fi
  # Неудостоверенная frozen-версия в учёт не идёт: класс риска дверь возьмёт
  # у владельца предмета (P_FROZEN остаётся пустым) — предупреждение с
  # записью, проверка продолжается.
  P_FROZEN=''
  [ "$reg" = "$n → $pobj" ] \
    && [ "$(git -C "$P_WT" rev-parse --verify "refs/tags/$ptag" 2>/dev/null)" = "$pobj" ] \
    && [ "$(git -C "$P_WT" cat-file -t "$pobj" 2>/dev/null)" = tag ] \
    && [ "$(git -C "$P_WT" rev-parse --verify "$pobj^{commit}" 2>/dev/null)" = "$pcommit" ] \
    && P_FROZEN="$pcommit" \
    || perenos_predupr KLASS_RISKA_NET 'точная frozen-версия не удостоверена'
  # [D55 override-abort] Отказ пропущен — проверка передачи прервана.
  [ -z "$PEREDACHA_PRORYVAN" ] || return 1
}

peredat() {
  [[ "$NNN_ARG" =~ ^[0-9]{3}$ ]] || otp BITYJ_VHOD 'передача без NNN'
  # [235-fix] Читатель реестра для передачи ОБЯЗАТЕЛЕН: без него пауза
  # владельца и frozen-версия предмета не проверяются, а передача состоялась
  # бы. Fail-closed ДО любых записей (rc 2 — «нечем проверить»), а не
  # передача без проверок.
  closed_reader_trebovan || skip "нет общего читателя закрытия предмета: $_closed_lib"
  SUBJS="$NNN_ARG"
  mutex_zajavit "$NNN_ARG" || otp ZANYATO_RESHENIEM 'передача: предмет занят решением'
  na_pauze "$NNN_ARG" && perenos_otkaz PAUZA_VLADELTSA 'предмет на паузе'
  local z h
  z="$(zamok_dir "$NNN_ARG")/zanyat/holder.json"
  if [ -f "$z" ]; then
    h="$(jq -r .holder "$z")"
    [ "$(stare_holder "$h")" = yield ] \
      || perenos_otkaz ZAMOK_ZHIV 'передача при несданном держателе'
  fi
  proverit_peredachu "$NNN_ARG" "$HOLDER_ARG"
  uchet_gotov || { mutexi_snyat_vse; skip "учёт не создать: $LEDGER"; }
  # [D56 preduprezhdenie-zapis] Предупреждения проверки передачи пишутся в учёт
  # ПЕРЕД записью передачи (отказ до этого места учёт не меняет).
  [ -n "$ZAPISI" ] && printf '%s\n' "$ZAPISI" >> "$LEDGER"
  # [D40 receipt-append] Никакого START/RELEASE, смены занятия, ветки или счёта суда.
  jq -nc --arg r "$REPO_ID" --arg n "$NNN_ARG" --arg c "$HOLDER_ARG" \
    --argjson proof "$P_JSON" --arg at "$(ts_now)" \
    '{t:"PEREDACHA",repoId:$r,subjectId:$n,receipt:$c,proof:$proof,at:$at}' >> "$LEDGER"
  mutexi_snyat_vse
  printf 'PEREDANO %s/%s %s\n' "$REPO_ID" "$NNN_ARG" "$P_OBJECT"
}
gruppa_ledger() {  # <NNN> → группа последнего рабочего START предмета | -
  local g
  g="$(jq -rs --arg r "$REPO_ID" --arg n "$1" '
    [ .[] | select(.t == "START" and .repoId == $r and .subjectId == $n and .klass == "rabochij") ]
    | last // {group: "-"} | .group' "$LEDGER" 2>/dev/null)"
  [ -n "$g" ] || g='-'
  printf '%s' "$g"
}
# [D11 uzhe-suzhen] судья роли ROL сдал на предмете (yield в его журнале).
subekt_suzhen_sudej() {  # <NNN> <rol>
  local holders h
  holders="$(jq -rs --arg r "$REPO_ID" --arg n "$1" --arg rol "$2" '
    [ .[] | select(.t == "START" and .repoId == $r and .subjectId == $n
                   and .klass == "sudja" and .rol == $rol) ]
    | map(.holder) | .[]' "$LEDGER" 2>/dev/null)"
  [ -n "$holders" ] || return 1
  while IFS= read -r h; do
    [ -n "$h" ] || continue
    # 229 (Г-2): вердикт «БЛОК-СРЕДЫ» — не содержательный суд: такой держатель
    # не закрывает круг и не открывает reviewer после adversary. Проверка идёт
    # по ПОСЛЕДНЕМУ START этого держателя в том же repo/subject (до фильтра
    # роли/OBJECT) — тем же соотнесением, что и RELEASE в учёте.
    if [ "$JUDGE_POLICY" != null ]; then
      _judge_obj="$(jq -rs --arg h "$h" --arg r "$REPO_ID" --arg n "$1" '[.[] | select(.t=="START" and .holder==$h and .repoId==$r and .subjectId==$n)] | last | .object' "$LEDGER")"
      verdict_sessii "$1" "$h" "$2" "$_judge_obj"; _judge_rc=$?
      [ "$_judge_rc" = 3 ] && continue
    fi
    [ "$(stare_holder "$h")" = 'yield' ] && return 0
  done <<EOF
$holders
EOF
  return 1
}
# Сверка по учёту: судья РОЛИ на OBJECT сдал (аргументы jq — из замкнутых
# алфавитов: rol из JUDGES, object 40-hex, subjectId [0-9]{3}; сравнения
# литеральные в самом фильтре, склеек из чужого текста нет).
# [D11 uzhe-suzhen] Круг судейства состоялся, если судья этой роли на этом
# OBJECT дал START и его круг не закрыт собственным RELEASE `obryv_bez_verdikta`
# (контракт 167: оборванный судья — START без закоммиченного вердикта — круг D11
# не тратит; его release даёт ровно один повтор, а новый START повторного судьи
# снова учитывается). Первый запрос — «был ли START вообще»: без него круг не
# состоялся. Второй — общий счётчик кругов (krugov_suda): состоявшихся кругов
# ≥ 1. Признак и число — ОДНО свойство: расходиться им нельзя.
subekt_suzhen_sudej_obj() {  # <NNN> <rol> <object>
  jq -se --arg r "$REPO_ID" --arg n "$1" --arg roli "$2" --arg o "$3" 'any(.[]; .t == "START" and .repoId == $r and .subjectId == $n and .klass == "sudja" and .rol == $roli and .object == $o)' "$LEDGER" >/dev/null 2>&1 || return 1
  local krug
  krug="$(krugov_suda "$1" "$2" "$3")"
  case "$krug" in ''|*[!0-9]*) return 1 ;; esac
  [ "$krug" -ge 1 ]
}
# [D11 uzhe-suzhen] Круги суда роли ROL на OBJECT по предмету NNN — ЧИСЛОМ
# (учёт: START + его собственный RELEASE; оборванный судья — release
# `obryv_bez_verdikta` — круг не тратит, контракт 167; 229 (Г-2): и release
# `blok_sredy` — доказанный блок среды — круг содержательного суда тоже не
# тратит: это не суд, а невозможность суда). 1 — повтор ещё не
# использован (слово владельца 21.11 00:55 разрешает ровно один); 2 и больше —
# разрешение исчерпано. Счёт по учёту, не по наличию замка.
#
# КРУГ — ЗАПИСЬ START со своим состоянием, а НЕ карта «holder → состояние»:
# имя держателя не идентификатор круга (между сессиями имена не
# уникализируются, дверь пишет START по запрошенному имени ДО omp), поэтому
# повторное имя не должно стирать состоявшиеся круги и превращать исчерпанную
# строку РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ПОВТОР в бесконечное разрешение. RELEASE (роли и
# OBJECT не несёт) закрывает ПОСЛЕДНИЙ открытый START своего holder в том же
# repoId/subjectId — соотнесение идёт по последовательности START этого holder,
# включая промежуточный START иного OBJECT/роли/класса; фильтр по
# роли/OBJECT/class — ПОСЛЕ соотнесения (иначе RELEASE чужого круга закрыл бы
# старый открытый круг).
krugov_suda() {  # <NNN> <rol> <object> → число кругов
  jq -se --arg r "$REPO_ID" --arg n "$1" --arg roli "$2" --arg o "$3" '
    reduce .[] as $l
      ([];
        if $l.repoId != $r or $l.subjectId != $n then .
        elif $l.t == "START" then
          . + [{h: $l.holder, s: "open", r: $l.rol, o: $l.object, k: $l.klass}]
        elif $l.t == "RELEASE" then
          ([ to_entries[] | select(.value.h == $l.holder and .value.s == "open") ]
           | last | .key) as $i
          | if $i == null then .
            else .[$i].s = (if $l.prichina == "obryv_bez_verdikta" or $l.prichina == "blok_sredy" then "obryv" else "sud" end)
            end
        else . end
      )
    | [ .[] | select(.k == "sudja" and .r == $roli and .o == $o and .s != "obryv") ]
    | length' "$LEDGER" 2>/dev/null
}
# [D11b sankcija-v-uchete] (208) Санкция повтора в учёте: строка SANKCIJA с
# ПОЛНЫМ адресом (repoId, subjectId, rol, object), равными событию (замкнутые
# алфавиты: rol из JUDGES, object 40-hex, subjectId [0-9]{3}); сравнение
# литеральное jq-фильтром, склеек из чужого текста нет; SLOVO (лимит группы)
# санкцией повтора не является. Типизированная техническая SANKCIJA
# kind=tekhnicheskij-dopusk (229 v3) санкцией повтора тоже НЕ является:
# она снимает только технический отказ Г-3 в учёте (judges_policy.py) и
# содержательного круга по этому OBJECT не открывает.
sankcija_ucheta() {  # <NNN> <rol> <object> → 0 санкция есть | 1 нет
  jq -se --arg r "$REPO_ID" --arg n "$1" --arg roli "$2" --arg o "$3" \
    'any(.[]; .t == "SANKCIJA" and .repoId == $r and .subjectId == $n
              and .rol == $roli and .object == $o and .kind != "tekhnicheskij-dopusk")' \
    "$LEDGER" >/dev/null 2>&1
}
# [D16 slovo] СЛОВО владельца — строка SLOVO в учёте (санкция сверх лимита).
slovo_vladelca() {  # <NNN>
  jq -se --arg r "$REPO_ID" --arg n "$1" \
    'any(.[]; .t == "SLOVO" and .repoId == $r and .subjectId == $n)' "$LEDGER" >/dev/null 2>&1
}
# Активные предметы группы: START без последующего RELEASE; done/ПАУЗА слот
# освобождают (слово владельца 2026-10-24 п.2/2а).
zhivye_subekty_gruppy() {  # <group> → «repoId/subjectId» построчно
  jq -rs --arg g "$1" '
    reduce .[] as $l (
      {};
      if $l.t == "START" then .[$l.repoId + "/" + $l.subjectId] = $l.group
      elif $l.t == "RELEASE" then .[$l.repoId + "/" + $l.subjectId] = null
      else . end
    ) | to_entries | map(select(.value != null and .value == $g)) | map(.key) | .[]' \
    "$LEDGER" 2>/dev/null
}
# [R-0210 zakryt-bez-done] Счётчик группы: done, ПАУЗА и закрытый без done
# предмет слот НЕ занимают. Недоступный реестр закрытия — НЕ «не закрыт»:
# счётчик возвращает 2 (вызывающий отказывает), счёт не печатается.
zhivykh_v_gruppe() {  # <group> [iskljuchit-NNN] → число (без done, ПАУЗ и закрытых);
  # смена держателя предмета слот НЕ занимает второй раз (исключается сам предмет)
  local n s cnt=0 iskl="${2:-}"
  n="$(zhivye_subekty_gruppy "$1")"
  while IFS= read -r s; do
    [ -n "$s" ] || continue
    [ "${s#*/}" = "$iskl" ] && continue
    predmet_done "${s#*/}" && continue
    na_pauze "${s#*/}" && continue
    if predmet_zakryt "${s#*/}"; then
      continue
    else
      case "$?" in 1) ;; *) return 2 ;; esac
    fi
    cnt=$((cnt + 1))
  done <<EOF
$n
EOF
  printf '%s' "$cnt"
}

# ── замки ───────────────────────────────────────────────────────────────────
zamok_dir() { printf '%s/zamki/%s/%s' "$SOST" "$REPO_ID" "$1"; }
# [D22 atomarnost] мьютекс решения: mkdir атомарен между процессами; решение
# пакета целиком под мьютексами всех своих предметов.
mutex_zajavit() {  # <NNN> → 0 взят | 1 не взят
  local d i
  d="$(zamok_dir "$1")"
  mkdir -p "$d" 2>/dev/null || skip "замок не создать: $d"
  i=0
  while [ "$i" -lt 40 ]; do
    mkdir "$d/mutex" 2>/dev/null && return 0
    i=$((i + 1))
    sleep 0.05
  done
  return 1
}
mutexi_snyat_vse() {
  local s
  while IFS= read -r s; do
    [ -n "$s" ] && rmdir "$(zamok_dir "$s")/mutex" 2>/dev/null
  done <<EOF
$SUBJS
EOF
}
# [D19 gruppa-pina] группа — из remote origin worktree пина (единый источник git).
gruppa_iz_pina() {  # <worktree> → harness|mob|back|-
  local url base
  url="$(git -C "$1" remote get-url origin 2>/dev/null)" || url=''
  base="${url##*/}"; base="${base%.git}"
  if [ "$base" = "$GRP_HARNESS_REPO" ]; then printf 'harness'; return 0; fi
  if [ "$base" = "$GRP_MOB_REPO" ]; then printf 'mob'; return 0; fi
  if [ "$base" = "$GRP_BACK_REPO" ]; then printf 'back'; return 0; fi
  printf '-'
}

# ── разбор строк задания (грамматики 041; ровно одна строка каждого поля) ────
kolvo_strok() { printf '%s\n' "$1" | grep -cE "$2" || true; }
# [D5 jakor-subject] значение только из ЯКОРНОЙ строки ровно один раз.
predmet_iz() {  # <task> → «ok:<NNN>»|net|dva
  local t="$1" c v
  c="$(kolvo_strok "$t" '^SUBJECT=[0-9]{3}$')"
  if [ "$c" = '0' ]; then printf 'net'; return 0; fi
  if [ "$c" -gt 1 ]; then printf 'dva'; return 0; fi
  v="$(printf '%s\n' "$t" | grep -E '^SUBJECT=[0-9]{3}$' | sed -n '1p' | cut -c9-11)"
  printf 'ok:%s' "$v"
}
# [D8 object-objazatelnost] OBJECT — ровно одна якорная строка 40-hex.
object_iz() {  # <task> → «ok:<40hex>»|net|dva
  local t="$1" c v
  c="$(kolvo_strok "$t" '^OBJECT=[0-9a-f]{40}$')"
  if [ "$c" = '0' ]; then printf 'net'; return 0; fi
  if [ "$c" -gt 1 ]; then printf 'dva'; return 0; fi
  v="$(printf '%s\n' "$t" | grep -E '^OBJECT=[0-9a-f]{40}$' | sed -n '1p' | cut -c8-47)"
  printf 'ok:%s' "$v"
}
# [D7 pin] пара WORKTREE/BRANCH — построчная форма грамматики 066, ровно одна;
# байт TAB исключён из класса значения литерально (норма 041: ERE-скобки НЕ
# знают \t — класс строится из настоящего байта TAB, а не из написания «\t»).
pin_iz() {  # <task> → «ok:<wt>|<br>»|net|gramm
  local t="$1" wc bc w b rxw rxb
  rxw="^WORKTREE=/[^${TAB}]+$"
  rxb="^BRANCH=wip/[0-9]{3}/[^${TAB}]+$"
  wc="$(kolvo_strok "$t" "$rxw")"
  bc="$(kolvo_strok "$t" "$rxb")"
  if [ "$wc" = '0' ] || [ "$bc" = '0' ]; then printf 'net'; return 0; fi
  if [ "$wc" -gt 1 ] || [ "$bc" -gt 1 ]; then printf 'gramm'; return 0; fi
  w="$(printf '%s\n' "$t" | grep -E "$rxw" | sed -n '1p' | cut -c10-)"
  b="$(printf '%s\n' "$t" | grep -E "$rxb" | sed -n '1p' | cut -c8-)"
  printf 'ok:%s|%s' "$w" "$b"
}
# [D11 uzhe-suzhen] Частная строка `РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ПОВТОР` (слово владельца
# 21.11 00:55) УБРАНА: её заменила общая строка `РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ЗАМОК`
# (слово владельца 21.11 12:06, см. zamok_stroka_iz). Старая форма более не
# действует: повторный круг той же роли на том же OBJECT — ПРЕДУПРЕЖДЕНИЕ с
# записью (номер повтора в учёте), а не отказ; «исправительный круг — новый
# sha» остаётся правилом сверки, которое делает ревьюер по журналу.
# Разбор общей строки — ОТДЕЛЬНО от SUBJECT/OBJECT/PIN: прежние отказы
# грамматики (лишние/повторные строки иных ключей) не меняются, новых имён
# отказа не появляется; строка вне формата, две и более строк, чужие значения —
# разрешения НЕ дают (молчаливого пропуска нет).

# ══════════════════════════════ --sudit ══════════════════════════════════════
sudit() {
  [ -n "$EVENT" ] && [ -f "$EVENT" ] || skip "события нет: $EVENT"
  # [D27 bityj-vhod] битое событие — именованный отказ, НЕ молчаливый пропуск.
  if ! N="$(jq -r '(.tasks // [.]) | length' "$EVENT" 2>/dev/null)"; then
    otp BITYJ_VHOD 'событие не разбирается (tasks/flat)'
  fi
  case "$N" in ''|*[!0-9]*) otp BITYJ_VHOD 'длина items не число' ;; esac
  [ "$N" -gt 0 ] || otp BITYJ_VHOD 'items пуст'

  # проход 1: грамматика всех gated items; НИ ОДНОЙ записи до полного решения
  GATED=''
  local i=0 agent name task in_w in_j s sv p wt br o obj obj171 klass rol r
  local pov psv2 prol2 pobj2
  # 260: явный внешний triple (repository/pr/head) — координаты внешнего
  # объекта и разобранный ответ живого PR.
  local ext ext_repo ext_pr ext_head ext_head_json ext_start xrepo xpr
  local transfer P_JSON P_WT P_BRANCH P_OBJECT P_FROZEN risk_repo
  local kl_bootstrap kl_frozen
  while [ "$i" -lt "$N" ]; do
    agent="$(jq -r "(.tasks // [.])[$i].agent // \"\"" "$EVENT" 2>/dev/null)" \
      || otp BITYJ_VHOD "item $i: agent не читается"
    name="$(jq -r "(.tasks // [.])[$i].name // \"\"" "$EVENT" 2>/dev/null)" \
      || otp BITYJ_VHOD "item $i: name не читается"
    task="$(jq -r "(.tasks // [.])[$i].task // \"\"" "$EVENT" 2>/dev/null)" \
      || otp BITYJ_VHOD "item $i: task не читается"
    [ -n "$agent" ] || otp BITYJ_VHOD "item $i: agent отсутствует"
    # [235] КАРДИНАЛЬНОСТЬ SUBJECT (контракт 235 «ZAKRYT-SPAWN», И3/И5): item с
    # несколькими строками SUBJECT= не адресует предмет однозначно — отказ
    # ВСЕХ ролей, включая арбитра и особый процесс: «строки задания,
    # отменяющей закрытие», не существует (И5). Проверка — ДО отбора ролей
    # ([D28 proch-agent]): старой грамматикой (BITYJ_VHOD «строк SUBJECT=
    # больше одной») арбитр и PROCESS-EKRANY проходили мимо.
    if [ "$(kolvo_strok "$task" '^SUBJECT=[0-9]{3}$')" -gt 1 ]; then
      otp BITYJ_VHOD "item $i: строк SUBJECT= больше одной"
    fi
    # [235] ДОПУСК ЗАКРЫТИЯ (контракт 235 «ZAKRYT-SPAWN», И3/И4): предмет,
    # адресованный закрытому номеру, не начинается ни одной ролью. Проверка
    # идёт ПЕРВОЙ — до отбора ролей, до любых записей учёта и до особого
    # прохода PROCESS-EKRANY: отказ одного закрытого item закрывает весь
    # вызов, частичного START не бывает. Общая дверь — та же, что у прочих
    # входов (scripts/check_closed_subject.sh); своего второго читателя
    # замок не заводит. Сведения о закрытии берутся из СВОЕГО репозитория
    # (--repo), не из установки и не из чужого проекта.
    s="$(predmet_iz "$task")"
    if [[ "$s" = ok:* ]]; then
      # Общей двери закрытия в этой установке нет — «нечем проверить» (rc 2),
      # а не пропуск и не чужой отказ: предмет с адресом закрытия не начинается.
      _closed_door="$(dirname "${BASH_SOURCE[0]}")/check_closed_subject.sh"
      [ -r "$_closed_door" ] || skip "нет общей двери закрытия предмета: $_closed_door"
      # Ответ двери — поимённо, и ЛЮБОЙ ненулевой ответ закрывает вызов
      # целиком (отказ одного item закрывает весь batch): «закрыт»
      # (PREDMET_ZAKRYT), «профиль не удостоверен» (PROFIL_NEDOSTUPEN) и
      # «реестр не удостоверен» (REESTR_ZAKRYTIJ_NEDOSTUPEN)
      # — неудостоверенное НЕ есть отсутствующее (И1/И2, модель угроз), предмет в
      # работу не идёт. Прочие ответы (дверь сломана) — fail-closed блок.
      _closed_rc=0
      _closed_out="$(bash "$_closed_door" --repo "$REPO" --subject "${s#ok:}" 2>&1)" || _closed_rc=$?
      _closed_line="$(printf '%s\n' "$_closed_out" | tail -n 1)"
      # Префикс кода ответа (1:) — у КАЖДОЙ альтернативы отдельно: в case список
      # «a|b|c» префикс относится только к первой альтернативе.
      case "${_closed_rc}:$_closed_line" in
        0:*) ;;
        1:'ОТКАЗ: PROFIL_NEDOSTUPEN:'*|1:'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN:'*|1:'ОТКАЗ: PREDMET_ZAKRYT:'*) printf '%s\n' "$_closed_line" >&2; exit 1 ;;
        *) printf '%s\n' "$_closed_out" >&2; exit 1 ;;
      esac
    fi
    # [D28 proch-agent] роли вне классов (scout/task/sonic/arbiter/…) — пропуск.
    in_w=0; in_j=0
    for r in $WORKERS; do [ "$r" = "$agent" ] && in_w=1; done
    for r in $JUDGES;  do [ "$r" = "$agent" ] && in_j=1; done
    if [ "$in_w" -eq 0 ] && [ "$in_j" -eq 0 ]; then i=$((i + 1)); continue; fi
    # [D4 imja] holder обязан быть именован — иначе журнал состояний нечитаем.
    case "$name" in
      ''|*[!A-Za-z0-9._-]*) otp BITYJ_VHOD "item $i: имя «$name» пусто/вне [A-Za-z0-9._-]" ;;
    esac
    # s — разбор SUBJECT уже сделан выше (кардинальность проверена ДО отбора
    # ролей); повторный разбор не нужен.
    case "$s" in
      ok:*) sv="${s#ok:}" ;;
      net)  otp BITYJ_VHOD "item $i: строка ^SUBJECT=[0-9]{3}\$ отсутствует" ;;
      dva)  otp BITYJ_VHOD "item $i: строк SUBJECT= больше одной" ;;
      *)    otp BITYJ_VHOD "item $i: SUBJECT вне грамматики [0-9]{3}" ;;
    esac
    # klass171-spawn (контракт 171): общий class-check ДО замков, D11 и любого
    # START — незакрытый повтор класса останавливает нового содержательного
    # судью во всех предметах scope. Правило (что считается повтором, что его
    # снимает) живёт ОДИН раз — в scripts/lib_klass_nahodki.py; здесь только
    # вызов шва. Шва в этой установке нет — class-check не стоит, спавн идёт.
    # Роль critic-sol — служебная роль харнеса (предзаморозочный гейт): судейской
    # веткой не считается (172) и отказом класса не блокируется.
    if [ "$in_j" -eq 1 ]; then
      case "$agent" in
        critic|adversary|reviewer)
          # OBJECT судьи — часть ключа кеша карты (контракт 239, И2). OBJECT
          # вне грамматики — пусто: helper'у достаётся прежняя семантика без
          # кеша (И1), а отказ по грамматике OBJECT остаётся прежним — он
          # предъявляется ниже, в ветке суда, и порядок отказов не меняется.
          obj171="$(object_iz "$task")"
          case "$obj171" in ok:*) obj171="${obj171#ok:}" ;; *) obj171='' ;; esac
          klass171 "$REPO" "$SOST" "$agent" "$obj171" || exit "$?" ;;
      esac
    fi
    if [ "$in_w" -eq 1 ]; then
      p="$(pin_iz "$task")"
      case "$p" in
        ok:*) wt="${p#ok:}"; wt="${wt%%|*}"; br="${p#ok:}"; br="${br#*|}" ;;
        net)  otp BITYJ_VHOD "item $i: пара ^WORKTREE=/… ^BRANCH=wip/<NNN>/… отсутствует" ;;
        *)    otp BITYJ_VHOD "item $i: пара пина вне грамматики (дубли строк)" ;;
      esac
      # [D6 pin-rashozhdenie] номер ветки == номер предмета.
      [ "$(printf '%s' "${br#wip/}" | cut -c1-3)" = "$sv" ] \
        || otp BITYJ_VHOD "item $i: BRANCH=wip/$(printf '%s' "${br#wip/}" | cut -c1-3)/… ≠ SUBJECT=$sv"
      [ -d "$wt" ] || skip "worktree пина нет: $wt"
      git -C "$wt" rev-parse --git-dir >/dev/null 2>&1 || skip "worktree пина не репо: $wt"
      # [D32 izolirovan-rabochego] v5 (слово владельца 2026-11-18 ~14:05 UTC,
      # §4 батча №2; заявка контракта 199:19): рабочий обязан нести РЕАЛЬНЫЙ
      # isolated === true из ПОЛЯ item события (поле проносит нормализация
      # стража спавна из omp task wire schema); слово в тексте задания
      # источником НЕ является. Отсутствие поля, ложь и любое иное значение
      # (строка «true» и прочее) — именованный отказ ДО START и любых записей;
      # судей (klass=sudja, ветка ниже) требование не касается.
      iz="$(jq -r "(.tasks // [.])[$i].isolated | if . == true then \"true\" else \"false\" end" "$EVENT" 2>/dev/null)" \
        || otp BITYJ_VHOD "item $i: isolated не читается"
      [ "$iz" = 'true' ] \
        || otp NE_IZOLIROVAN "item $i: рабочий $name без реального isolated === true в ПОЛЕ item события (слово в тексте задания источником не является)"
      obj='-'; klass='rabochij'; rol="$agent"
    else
      o="$(object_iz "$task")"
      case "$o" in
        ok:*) obj="${o#ok:}" ;;
        net)  otp BITYJ_VHOD "item $i: строка ^OBJECT=[0-9a-f]{40}\$ отсутствует" ;;
        dva)  otp BITYJ_VHOD "item $i: строк OBJECT= больше одной" ;;
        *)    otp BITYJ_VHOD "item $i: OBJECT вне грамматики 40-hex" ;;
      esac
      # 260: явный внешний triple (repository/pr/head) — форма внешнего объекта.
      # Обе координаты предъявляются самостоятельными строками рядом с OBJECT=;
      # половина тройки — не «внутренний объект», а битое предъявление.
      ext_repo="$(printf '%s\n' "$task" | grep -E '^REPOSITORY=[A-Za-z0-9._-]+/[A-Za-z0-9._-]+$' | sed -n '1p' | cut -d= -f2-)"
      ext_pr="$(printf '%s\n' "$task" | grep -E '^PR=[1-9][0-9]*$' | sed -n '1p' | cut -d= -f2-)"
      if [ -n "$ext_repo" ] || [ -n "$ext_pr" ]; then
        [ -n "$ext_repo" ] && [ -n "$ext_pr" ] \
          || otp BITYJ_VHOD "item $i: внешняя тройка неполна — REPOSITORY= и PR= предъявляются рядом с OBJECT="
      else
        ext_repo=''; ext_pr=''
      fi
      ext_zapis "$i" "$ext_repo" "$ext_pr"
      wt='-'; br='-'; klass='sudja'; rol="$agent"
    fi
    GATED="${GATED}${i}|${agent}|${name}|${sv}|${obj}|${wt}|${br}|${klass}|${rol}
"
    i=$((i + 1))
  done
  # gated нет — спавн вне участка (scout/task/sonic/…): пропуск БЕЗ записей
  if [ -z "$GATED" ]; then printf 'PROPUST: gated items нет\n'; exit 0; fi

  # ПАУЗА владельца — реестр; судится ДО замков, для всех gated предметов.
  # Общая строка владельца (одноразовая) пропускает ровно этот отказ: предмет
  # и OBJECT строки — те же, что у события; применение строки пишется в учёт.
  # [D61 profil-nedostupen] Путь реестра паузы НЕ удостоверен (битый профиль)
  # — именованный fail-closed отказ: «нет паузы» из ошибки чтения НЕ следует.
  # [D63 pauza-trio] Недоступен и сам источник паузы (висячая ссылка, цикл
  # ссылок, каталог вместо файла, нет прав, ошибка чтения) — тот же
  # именованный отказ PROFIL_NEDOSTUPEN, учёт пуст, строка владельца не
  # расходуется; «нет паузы» из ошибки чтения НЕ следует.
  while IFS='|' read -r pidx _ _ psv pobj _ _ _ _; do
    [ -n "$psv" ] || continue
    if na_pauze "$psv"; then
      :
    else
      case "$?" in
        1) continue ;;
        *) otp PROFIL_NEDOSTUPEN "путь реестра паузы предмета $psv не удостоверен" ;;
      esac
    fi
    if zamok_stroka_razreshayet "$pidx" "$psv" 'PAUZA_VLADELTSA' "$pobj"; then
      zapis_override "$psv" 'PAUZA_VLADELTSA' "$ZAMOK_STROKA_OBJ"
      continue
    fi
    otp PAUZA_VLADELTSA "предмет $psv стоит на ПАУЗЕ владельца (реестр профиля)"
  done <<EOF
$GATED
EOF

  # [D20 dubl-v-pakete] два gated item на один предмет в одном вызове.
  DUBL="$(printf '%s' "$GATED" | cut -d'|' -f4 | sort | uniq -d | sed -n '1p')"
  [ -z "$DUBL" ] || otp DUBL_V_PAKETE "два элемента пакета на предмет $DUBL"

  # мьютексы всех предметов пакета (отсортированы — общий порядок у конкурентов)
  SUBJS="$(printf '%s' "$GATED" | cut -d'|' -f4 | sort -u)"
  local ms
  while IFS= read -r ms; do
    [ -n "$ms" ] || continue
    if ! mutex_zajavit "$ms"; then
      mutexi_snyat_vse
      otp ZANYATO_RESHENIEM "предмет $ms: мьютекс решения занят (параллельный суд)"
    fi
  done <<EOF
$SUBJS
EOF

  # [D26 paket-otkat] суд под мьютексами; записи — только после решения по ВСЕМУ пакету
  while IFS='|' read -r idx agent name sv obj wt br klass rol; do
    [ -n "$sv" ] || continue
    # 260: координаты внешнего объекта — по item'у: внутренний item не
    # наследует тройку предыдущего (иначе чужие repository/pr попали бы в его
    # START).
    ext=''; ext_repo=''; ext_pr=''
    # 258 FAST-TRACK (И9(в)): КАРТОЧНЫЙ ДОПУСК предмета. Предмет, у которого
    # нет frozen-контракта, начинается по committed карточке формата И1/И4 в
    # ветке автора: карточка обязана объявлять единственную самостоятельную
    # строку «КЛАСС РИСКА: быстрый», иметь форму И4 и область B..H, безопасную
    # по protectedPaths. Карточка небыстрого класса (обычный/рисковый/
    # неизвестный), рисковая по смыслу или область неопределённая — отказ
    # «контракт не заморожен»; полный путь с frozen-контрактом не меняется.
    # Класс быстрого предмета ИЗВЕСТЕН: предмет не рисковый полного пути, и
    # адверсарий ему не требуется (ниже kr=bystryj).
    _ft_fast=0
    _ft_repo=''; _ft_head=''; _ft_base=''; _ft_rab=''; _ft_rc=0; _ft_out=''
    if [ "$klass" = 'rabochij' ]; then
      _ft_repo="$wt"
    else
      _ft_rab="$(poslednij_rabochij "$sv")"
      if [ -n "$_ft_rab" ]; then
        _ft_repo="$(printf '%s' "$_ft_rab" | cut -f3)"
        _ft_branch="$(printf '%s' "$_ft_rab" | cut -f4)"
        if [ -n "$_ft_branch" ] && git -C "$_ft_repo" rev-parse --verify --quiet "$_ft_branch^{commit}" >/dev/null 2>&1; then
          _ft_head="$(git -C "$_ft_repo" rev-parse --verify --end-of-options "$_ft_branch^{commit}" 2>/dev/null || true)"
        fi
      else
        _ft_repo="$REPO"
      fi
    fi
    if [ -n "$_ft_repo" ]; then
      [ -n "$_ft_head" ] || _ft_head="$(git -C "$_ft_repo" rev-parse --verify --end-of-options 'HEAD^{commit}' 2>/dev/null || true)"
      _ft_base="$(git -C "$REPO" rev-parse --verify --end-of-options 'origin/main^{commit}' 2>/dev/null || true)"
    fi
    if [ -n "$_ft_repo" ] && [ -n "$_ft_head" ]; then
      # 268: класс события и кандидат OBJECT идут в допуск вместе с репозиторием
      # двери: только для судьи (--klass sudja) библиотека восстанавливает базу
      # B из истории ДОВЕРЕННОГО --main-repo (T=refs/remotes/origin/main, M —
      # единственный merge на first-parent линии T, B=M^1); рабочий и обычные
      # двери сохраняют прежнюю семантику (--base и origin клона не влияют).
      _ft_out="$(python3 -B "$(dirname "${BASH_SOURCE[0]}")/lib_fast_track.py" subject-admit \
                   --repo "$_ft_repo" --base "$_ft_base" --head "$_ft_head" --number "$sv" \
                   --klass "$klass" --main-repo "$REPO" --object "$obj" 2>&1)" || _ft_rc=$?
      if [ "$_ft_rc" -ne 0 ]; then
        mutexi_snyat_vse
        otp FAST_TRACK_CARD "предмет $sv: карточка быстрого маршрута не проходит допуск — контракт не заморожен: $sv"
      fi
      [ "$_ft_out" = "FAST" ] && _ft_fast=1
    fi
    unset _ft_repo _ft_head _ft_base _ft_rab _ft_rc _ft_out _ft_branch
    # Фактический OBJECT этого item (то, что попадёт в START): для рабочего —
    # прочерк, для судьи — канонический OBJECT либо tip автора (см. ниже).
    obj_fakt='-'
    zdir="$(zamok_dir "$sv")"
    if [ -d "$zdir/zanyat" ] && [ -f "$zdir/zanyat/holder.json" ]; then
      h_holder="$(jq -r '.holder // ""' "$zdir/zanyat/holder.json" 2>/dev/null)"
      h_klass="$(jq -r '.klass // ""' "$zdir/zanyat/holder.json" 2>/dev/null)"
      case "$(stare_holder "$h_holder")" in
        yield) : ;;
        bezhit)
          mutexi_snyat_vse
          if [ "$h_klass" = 'sudja' ]; then
            # [D21 vtoroj-sudja] живой судья — второй судья на предмет запрещён.
            otp SUDJA_ZHIV "предмет $sv: судья $h_holder бежит без сдачи — второй судья запрещён"
          fi
          # [D1 dubl-rabochego] живой рабочий — дубль запрещён (боль 122: v4+v4b).
          otp RABOCHIJ_ZHIV "предмет $sv: рабочий $h_holder бежит без сдачи — дубль запрещён"
          ;;
        broshen|net_fajla)
          mutexi_snyat_vse
          # [D3 broshennyj-zamok] рестарт ≠ разрешение: дубль после рестарта — отказ.
          otp ZAMOK_BROSHEN "предмет $sv: holder $h_holder без сдачи и без записей >${BROSHEN_TTL_MIN} мин — только --osvobodit, НЕ авто-перезапуск"
          ;;
      esac
    fi
    # 229 (Г-3): технический предел повторов и предупреждающий содержательный
    # предел (Г-4) считаются по адресу repoId/subjectId/роль/OBJECT — ДО
    # записи START. Исчерпание технического предела — отказ БЕЗ START (запрос
    # арбитра), а не бесконечный retry. Превышение содержательного предела —
    # предупреждение с записью в тот же журнал (rc 0, spawn не отказывается);
    # диагностику «ПРЕДУПРЕЖДЕНИЕ: ARBITRATION_REQUIRED …» печатает помощник.
    if [ "$klass" = sudja ] && [ "$JUDGE_POLICY" != null ]; then
      retry_status="$(python3 -B "$(dirname "${BASH_SOURCE[0]}")/judges_policy.py" accounting \
        --repo "$REPO" --ledger "$LEDGER" --repo-id "$REPO_ID" --subject "$sv" --role "$rol" --object "$obj")" || {
          mutexi_snyat_vse; otp BITYJ_VHOD 'judges.policy accounting unavailable'; }
      case "$retry_status" in
        ARBITRATION_REQUIRED|BUDGET_EXHAUSTED|JUDGES_REPAIR_INVALID*)
          # 246: неконформная строка допуска — именованный отказ ДО START, без
          # записи в учёт; удостоверенный повтор (`repair`) идёт обычным путём.
          mutexi_snyat_vse
          otp OBJECT_UZHE_SUZHEN "$retry_status repo=$REPO_ID subject=$sv role=$rol object=$obj"
          ;;
      esac
    fi
    # [D11 uzhe-suzhen] повторный круг ТОЙ ЖЕ РОЛИ на ТОМ ЖЕ OBJECT (208):
    # допуск ТОЛЬКО по записанной в учёте санкции SANKCIJA (полный адрес:
    # repoId+subjectId+rol+object) и только пока круг не исчерпан
    # (krugov_suda == 1). Строка задания РАЗРЕШИЛ-ВЛАДЕЛЕЦ-ПОВТОР (слово
    # 21.11 00:55) снята словом владельца 21.11 12:06 (v8: «частная строка
    # более не действует»); SLOVO санкцией повтора не является; иных
    # источников повтора нет. Иначе — именованный отказ с выходом (инвариант 6
    # контракта 208; вход, который v8 переводил в предупреждение, — см.
    # ПЕРЕСЕЧЕНИЕ 140↔208 в контракте). Другая роль тот же OBJECT судит
    # свободно (конвейер). Суд идёт и при освобождённом замке (контракт 167):
    # круг судейства считается по учёту (START и его собственный RELEASE), а
    # не по наличию замка.
    if [ "$klass" = 'sudja' ] && subekt_suzhen_sudej_obj "$sv" "$rol" "$obj"; then
      if [ "$(krugov_suda "$sv" "$rol" "$obj")" = '1' ] \
         && sankcija_ucheta "$sv" "$rol" "$obj"; then
        :
      else
        mutexi_snyat_vse
        otp OBJECT_UZHE_SUZHEN "предмет $sv: OBJECT $obj уже судился ролью $rol; исправительный круг — новый sha; повтор — записанная в учёте санкция SANKCIJA (один круг, пока не исчерпан)"
      fi
    fi
    if [ "$klass" = 'sudja' ]; then
      # 260: внешний объект — адресная замена D9-случая. Явный triple
      # (repository/pr/head) сверяется по ЖИВОМУ PR и по внешнему дереву
      # репозитория: SHA внешнего кандидата в харнессе не ищется и не обязан
      # там быть. Сверка — ДО START и ДО любых записей: чужой head отказывает
      # без занятия и без START.
      ext=''; ext_repo=''; ext_pr=''
      ext="$(ext_dlya "$idx")"
      if [ -n "$ext" ]; then
        ext_repo="$(printf '%s' "$ext" | cut -d'|' -f1)"
        ext_pr="$(printf '%s' "$ext" | cut -d'|' -f2)"
        command -v gh >/dev/null 2>&1 || { mutexi_snyat_vse; skip 'нет gh для сверки внешнего PR'; }
        if ! ext_head_json="$(gh pr view "$ext_pr" -R "$ext_repo" --json headRefOid 2>/dev/null)"; then
          mutexi_snyat_vse
          skip "внешний PR $ext_pr ($ext_repo) не прочитан"
        fi
        ext_head="$(printf '%s' "$ext_head_json" | jq -r '.headRefOid // ""' 2>/dev/null)"
        [ "$ext_head" = "$obj" ] || {
          mutexi_snyat_vse
          otp OBJECT_RASHODITSJA "предмет $sv: внешний OBJECT $obj ≠ head PR $ext_pr ($ext_repo): ${ext_head:-нет}"
        }
        if ! gh api "repos/$ext_repo/commits/$obj" >/dev/null 2>&1; then
          mutexi_snyat_vse
          otp OBJECT_RASHODITSJA "предмет $sv: внешний OBJECT $obj не читается в дереве репозитория $ext_repo"
        fi
      fi
      rab="$(poslednij_rabochij "$sv")"
      if [ -z "$rab" ]; then
        # [D12 rabochego-net] судья без автора предмета — ПРЕДУПРЕЖДЕНИЕ с
        # записью (слово владельца 21.11 12:06): спавн судьи не теряется молча
        # (START пишется), сверку «кто автор» ведёт ревьюер по журналу.
        predupr "$sv" 'RABOCHEGO_NET' "предмет $sv: рабочего START в учёте нет" "$obj"
        obj_fakt="$obj"
        fakt_zapis "$idx" "$obj_fakt"
        # [D59 porjadok-bez-avtora] Отсутствие автора НЕ отменяет ни риск, ни
        # порядок судей: автора нет — закреплённого frozen нет — класс риска
        # НЕ ОПРЕДЕЛЁН, предмет считается РИСКОВЫМ (норма «нет записи —
        # рисковый»), поэтому ревьюер — только после завершённого адверсария.
        # Проверка порядка — ДО continue по RABOCHEGO_NET (иначе ревьюер без
        # автора и без адверсария проходил бы по неопределённому риску).
        if [ "$rol" = 'reviewer' ] && ! subekt_suzhen_sudej "$sv" 'adversary'; then
          mutexi_snyat_vse
          otp ADVERSARIJ_DO_REVJUERA "предмет $sv: риск без автора неизвестен, завершённого адверсария нет"
        fi
        continue
      fi
      r_holder="$(printf '%s' "$rab" | cut -f1)"
      r_wt="$(printf '%s' "$rab" | cut -f3)"
      r_br="$(printf '%s' "$rab" | cut -f4)"
      # [D10 avtor-sdal] судья — только после сдачи автора (yield в журнале ИЛИ
      # [D2b] session_exit kind=normal — независимо от замка: замок мог быть
      # освобождён --osvobodit при живом авторе).
      [ "$(stare_holder "$r_holder")" = 'yield' ] || {
        mutexi_snyat_vse
        otp AVTOR_ESHCHO_RABOTAET "предмет $sv: автор $r_holder не сдал (yield в журнале отсутствует)"
      }
      P_FROZEN=''
      risk_repo="$REPO"
      if [ "$(git -C "$r_wt" remote get-url origin 2>/dev/null)" != "$REPO_URL" ]; then
        risk_repo="$r_wt"
      fi
      transfer="$(peredacha_iz_ucheta "$sv")"
      if [ -n "$transfer" ]; then
        # [D41 receipt-recheck] Ledger не оракул: proof сверяется с origin-свидетельством.
        # Общая строка владельца (одноразовая) пропускает ровно один отказ
        # передачи для этого предмета (и OBJECT, если указан) — тогда проверка
        # прерывается, поля берутся из заявки в учёте, а применение строки
        # пишется в учёт.
        transfer_ok=1
        PEREDACHA_IDX="$idx"; PEREDACHA_OBJ="$obj"
        proverit_peredachu "$sv" "$(printf '%s' "$transfer" | jq -r .receipt)" || transfer_ok=0
        if [ "$transfer_ok" = 0 ]; then
          P_WT="$(printf '%s' "$transfer" | jq -r .proof.worktree)"
          P_BRANCH="$(printf '%s' "$transfer" | jq -r .proof.branch)"
          P_OBJECT="$(printf '%s' "$transfer" | jq -r .proof.object)"
        else
          [ "$(printf '%s' "$transfer" | jq -cS .proof)" = "$(printf '%s' "$P_JSON" | jq -cS .)" ] \
            || perenos_otkaz PEREDACHA_NEDOSTOVERNA 'поля учёта изменены'
        fi
        PEREDACHA_IDX=''; PEREDACHA_OBJ=''
        r_wt="$P_WT"; r_br="$P_BRANCH"; risk_repo="$P_WT"
        [ "$obj" = "$P_OBJECT" ] \
          || perenos_predupr OBJECT_RASHODITSJA 'OBJECT не переданный результат'
      fi
      # [D9 object-sovpadaet] (208) Вердиктный хвост не становится новым
      # объектом суда. Допуск судьи решается ПРЕДКОВОСТЬЮ запрошенного OBJECT
      # с кандидатом K последнего рабочего START и опубликованностью OBJECT
      # (main либо ветка предмета на origin, в носителе), не только равенством
      # tip; расхождение вне предковости — именованный отказ с причиной и
      # выходом (инварианты 2–5 контракта 208). Для входов вне предмета 208
      # поведение двери A2 (v8) сохранено дословно.
      # 260: для ВНЕШНЕГО объекта этот случай ЗАМЕНЁН адресной сверкой выше
      # (живой PR и внешнее дерево): SHA внешнего кандидата в харнессе не
      # ищется, и опубликованность в харнессе от него не требуется.
      obj_fakt="$obj"; tip=''
      if [ -z "$ext_repo" ] && git -C "$r_wt" rev-parse --verify "$r_br^{commit}" >/dev/null 2>&1; then
        tip="$(object_kandidata "$r_wt" "$sv" "$r_br")" || tip=''
        if [ -z "$tip" ]; then
          # [D9c merge-porjadok] (208, боль 152/177): резолвер отверг ветку
          # из-за пустой дельты tip против первого родителя, а tip — merge
          # (родители 40-hex, ≥2) — сам tip является кандидатом допуска;
          # перестановка родителей merge решение не меняет. Пустой НЕ-merge
          # tip и прочие отказы резолвера — прежнее поведение двери A2:
          # предупреждение с записью, фактический OBJECT — tip автора.
          mtip="$(git -C "$r_wt" rev-parse --verify "$r_br^{commit}" 2>/dev/null)" || mtip=''
          if [ -n "$mtip" ] \
             && printf '%s' "$(git -C "$r_wt" show -s --format=%P "$mtip" 2>/dev/null)" \
                  | grep -Eq '^[0-9a-f]{40}( [0-9a-f]{40})+$' \
             && [ -z "$(puti_kommita "$r_wt" "$mtip")" ]; then
            tip="$mtip"
          else
            tip="$mtip"
            predupr "$sv" 'OBJECT_RASHODITSJA' "предмет $sv: вердиктный хвост не сохраняет OBJECT" "$tip"
            obj_fakt="$tip"
          fi
        fi
        if [ "$obj_fakt" = "$obj" ] && [ "$tip" != "$obj" ]; then
          # [D9a predok] (208, боль 179): OBJECT-предок кандидата допускается
          # при опубликованности — main либо ветка предмета на origin, в
          # носителе; отказ называет причину и выход.
          if git -C "$r_wt" merge-base --is-ancestor "$obj" "$tip" 2>/dev/null; then
            obj_opublikovan "$r_wt" "$sv" "$obj" || {
              mutexi_snyat_vse
              otp OBJECT_RASHODITSJA "предмет $sv: OBJECT $obj — предок кандидата $tip, но не опубликован (refs/remotes/origin/main и refs/remotes/origin/wip/$sv/* его не содержат); выход: fetch origin в носителе либо опубликовать работу"
            }
          elif git -C "$r_wt" merge-base --is-ancestor "$tip" "$obj" 2>/dev/null; then
            # [D9b vperjod] (208, боли 007/182): работа ушла вперёд START-ветки;
            # OBJECT обязан быть КОДОВОЙ границей (не вердиктным хвостом) и
            # опубликованным.
            kodovaja_granica "$r_wt" "$sv" "$obj" || {
              mutexi_snyat_vse
              otp OBJECT_RASHODITSJA "предмет $sv: OBJECT $obj впереди кандидата $tip, но не кодовая граница — вердиктный хвост не становится объектом суда; выход: OBJECT работы, не verdikt-коммит"
            }
            obj_opublikovan "$r_wt" "$sv" "$obj" || {
              mutexi_snyat_vse
              otp OBJECT_RASHODITSJA "предмет $sv: OBJECT $obj впереди кандидата $tip (кодовая граница), но не опубликован (refs/remotes/origin/main и refs/remotes/origin/wip/$sv/* его не содержат); выход: опубликовать работу в main либо ветке wip/$sv/* на origin"
            }
          else
            # [D9 mimo-raboty] (208, инвариант 5): не предок и не потомок —
            # отказ с причиной (кандидат K приведён) и выходом.
            mutexi_snyat_vse
            otp OBJECT_RASHODITSJA "предмет $sv: OBJECT задания $obj ≠ tip ветки $r_br ($tip) и не связан предковостью с работой последнего START; выход: новый OBJECT (исправительный круг) либо опубликовать ветку с этой работой"
          fi
        fi
      elif [ -z "$ext_repo" ]; then
        predupr "$sv" 'VETKA_NEDOSTUPNA' "предмет $sv: ветка $r_br в $r_wt не читается — OBJECT не сверить" "$obj"
      fi
      # [D42 frozen-risk] Всегда frozen соответствующего владельца, не OBJECT.
      # [D52 bootstrap-kritika] Первый critic НОВОГО предмета (ни одного
      # frozen/contracts/<NNN>/* у владельца) читает класс риска из OBJECT:
      # иначе critic требует frozen, а freeze требует accept критика — цикл
      # (боль 203; слово владельца 21.11 — «самое простое решение»). Bootstrap
      # ТОЛЬКО при НУЛЕ frozen-тегов и ТОЛЬКО для роли critic/critic-sol; при
      # живом frozen-теге pinned frozen обязателен как прежде (битый pin →
      # прежний отказ KLASS_RISKA_NET). Класс читается из ДЕРЕВА OBJECT в
      # репозитории носителя (r_wt — там D9 уже сверил tip ветки с OBJECT).
      kr=''; kl_bootstrap=0; kl_frozen=''; kr_det=''
      if [ -z "$P_FROZEN" ]; then
        case "$rol" in
          critic|critic-sol)
            kl_frozen="$(git -C "$risk_repo" for-each-ref --format='%(objectname)' \
                         "refs/tags/frozen/contracts/$sv/" 2>/dev/null)" || kl_frozen='NET'
            [ -n "$kl_frozen" ] || kl_bootstrap=1 ;;
        esac
      fi
      if [ "$kl_bootstrap" = 1 ]; then
        kr="$(klass_riska "$sv" "$r_wt" "$obj_fakt")"
      else
        if [ -z "$P_FROZEN" ]; then
          P_FROZEN="$(frozen_predmeta "$sv" "$risk_repo")" || { P_FROZEN=''; kr_det='закреплённый frozen недоступен'; }
        fi
        if [ -n "$P_FROZEN" ]; then
          kr="$(klass_riska "$sv" "$risk_repo" "$P_FROZEN")"
        elif [ "$rol" = reviewer ] || [ "$rol" = adversary ]; then
          # [D64 bootstrap-sudej] (211): закреплённый frozen недоступен, но
          # локальный frozen-тег новой версии удостоверен для дерева OBJECT
          # (предок + побайтовое равенство состава и блобов контракта) —
          # класс из ДЕРЕВА OBJECT (дерево — в носителе r_wt; профиль каталога
          # контрактов и legacy-реестр D30 — у владельца risk_repo), как у
          # critic-bootstrap; промах удостоверения — прежнее поведение
          # (kr='net_stroki', предупреждение KLASS_RISKA_NET ниже).
          if frozen_udostoveren_objectu "$sv" "$risk_repo" "$r_wt" "$obj_fakt"; then
            kr="$(klass_riska "$sv" "$r_wt" "$obj_fakt" "$risk_repo")"; kr_det=''
          else
            kr='net_stroki'
          fi
        else
          kr='net_stroki'
        fi
      fi
      # 258 FAST-TRACK: класс быстрого предмета ИЗВЕСТЕН (карточный допуск
      # выше прошёл) — предмет не рисковый полного пути: адверсарий ему не
      # требуется, и «нет frozen/неизвестный рисковый» в риск не превращается.
      if [ "$_ft_fast" = "1" ]; then kr='bystryj'; kr_det=''; fi
      case "$kr" in
        risikovyj|obychnyj|bystryj) : ;;
        *)
          # Класс не определён — предмет считается РИСКОВЫМ (норма «нет записи —
          # рисковый»), предупреждение с записью (слово владельца 21.11 12:06):
          # сверку ведёт ревьюер по журналу.
          [ -n "$kr_det" ] || kr_det="класс риска неоднозначно определён (${kr%%:*}); файлы: ${kr#*:}"
          predupr "$sv" 'KLASS_RISKA_NET' "предмет $sv: $kr_det — класс не определён, предмет считается рисковым" "$obj_fakt"
          kr='risikovyj'
          ;;
      esac
      # [D14 adv-do-rev] рисковый предмет: ревьюер — после завершённого адверсария.
      if [ "$kr" = 'risikovyj' ] && [ "$rol" = 'reviewer' ]; then
        if ! subekt_suzhen_sudej "$sv" 'adversary'; then
          mutexi_snyat_vse
          otp ADVERSARIJ_DO_REVJUERA "предмет $sv рисковый, завершённого адверсария в учёте нет — ревьюер раньше адверсария запрещён"
        fi
      fi
    else
      grp="$(gruppa_iz_pina "$wt")"
      case "$grp" in
        harness) cap="$CAP_HARNESS" ;;
        mob)     cap="$CAP_MOB" ;;
        back)    cap="$CAP_BACK" ;;
        *)       cap=0 ;;
      esac
      if [ "$cap" -gt 0 ]; then
        # [R-0210 zakryt-bez-done] Реестр закрытия недоступен — отказ
        # PROFIL_NEDOSTUPEN (rc 1, без START/занятия), как при неудостоверенной
        # паузе (D63).
        zhivo="$(zhivykh_v_gruppe "$grp" "$sv")" \
          || { mutexi_snyat_vse; otp PROFIL_NEDOSTUPEN "путь реестра закрытия предмета $sv не удостоверен"; }
        # [D25 limit-gruppy] слот 3/3/3 (слово владельца 2026-11-07 «по 3-4»); СЛОВО и done — в учёте (реестр).
        if [ "$zhivo" -ge "$cap" ] && ! slovo_vladelca "$sv"; then
          # Превышение лимита группы — ПРЕДУПРЕЖДЕНИЕ с записью (слово владельца
          # 21.11 12:06): слот всё равно занимается, сверку ведёт ревьюер.
          predupr "$sv" 'LIMIT_GRUPPY' "группа $grp: занято $zhivo из $cap (предмет $sv)" "$obj"
        fi
      fi
    fi
    fakt_zapis "$idx" "$obj_fakt"
  done <<EOF
$GATED
EOF

  # [D23 start-do-razdachi] решение «позволено ВСЕМ» → занятия + START, потом rc 0
  local grp2
  # [D34 uchet-lazy] После решения всего пакета, ДО занятия и START.
  if ! uchet_gotov; then
    mutexi_snyat_vse
    skip "учёт не создать: $LEDGER"
  fi
  # [D56 preduprezhdenie-zapis] Записи, накопленные решением (предупреждения,
  # освобождения брошенных замков, применения общей строки), пишутся в учёт
  # ПЕРЕД START — отказ (rc 1) до этого места учёт не меняет вовсе.
  [ -n "$ZAPISI" ] && printf '%s\n' "$ZAPISI" >> "$LEDGER"
  while IFS='|' read -r idx agent name sv obj wt br klass rol; do
    [ -n "$sv" ] || continue
    # [D58 preduprezhdenie-object] В START пишется ФАКТИЧЕСКИЙ OBJECT (канонический
    # либо tip автора), а не запрошенный: расхождение — предупреждение с
    # записью, сверку ведёт ревьюер по журналу.
    fakt="$(fakt_dlya "$idx")"
    [ -n "$fakt" ] && obj="$fakt"
    if [ "$klass" = 'rabochij' ]; then grp2="$(gruppa_iz_pina "$wt")"
    else grp2="$(gruppa_ledger "$sv")"; fi
    # [D33 start-fakt-izolirovan] v5: строка START ЛЮБОЙ роли несёт факт
    # isolated — нормализованное значение ПОЛЯ item события (=== true →
    # «true»; отсутствие поля/ложь/иное — «false», fail-closed; заморожено
    # 199:34): у рабочего факт всегда true (гейт [D32] уже пройден), у
    # судьи — записывается фактом события (требование не применяется).
    # Значение «net» (пропуск поля) у честной двери недостижимо — якорь
    # стабов s40/s43 в строке jq ниже.
    izl="$(jq -r "(.tasks // [.])[$idx].isolated | if . == true then \"true\" else \"false\" end" "$EVENT" 2>/dev/null)" \
      || izl='false'
    zdir="$(zamok_dir "$sv")"
    mkdir -p "$zdir/zanyat" 2>/dev/null || skip "занятие не создать: $zdir/zanyat"
    printf '{"holder":"%s","klass":"%s","rol":"%s","object":"%s","startedAt":"%s"}\n' \
      "$name" "$klass" "$rol" "$obj" "$(ts_now)" > "$zdir/zanyat/holder.json"
    # 260: внешний объект — в START сохраняются внешний OBJECT (поле object) и
    # координаты repository/pr. SHA носителя вердикта в START не попадает:
    # носитель — свидетельство суда, а не объект суда.
    ext_start="$(ext_dlya "$idx")"
    xrepo=''; xpr=''
    if [ -n "$ext_start" ]; then
      xrepo="$(printf '%s' "$ext_start" | cut -d'|' -f1)"
      xpr="$(printf '%s' "$ext_start" | cut -d'|' -f2)"
    fi
    jq -nc --arg t START --arg r "$REPO_ID" --arg s "$sv" --arg g "$grp2" \
          --arg h "$name" --arg k "$klass" --arg ro "$rol" --arg o "$obj" \
          --arg w "$wt" --arg b "$br" --arg at "$(ts_now)" --arg iz "$izl" \
          --arg xr "$xrepo" --arg xp "$xpr" \
      '{t:$t,repoId:$r,subjectId:$s,group:$g,holder:$h,klass:$k,rol:$ro,object:$o,worktree:$w,branch:$b,at:$at} + (if $iz == "true" then {isolated:true} elif $iz == "false" then {isolated:false} else {} end) + (if $xr != "" then {repository:$xr, pr:(($xp|tonumber?) // $xp)} else {} end)' \
      >> "$LEDGER"
    printf 'PUSCHEM %s %s/%s (%s/%s)\n' "$name" "$REPO_ID" "$sv" "$klass" "$rol"
  done <<EOF
$GATED
EOF

  mutexi_snyat_vse
  exit 0
}

# [D11 verdict-zakommiten] Истинность вердикта доказывается Git-коммитом в refs
# судейской ветки и его blob: первая строка `accept`/`FAIL`, самостоятельная
# строка `OBJECT=<sha>`, литеральные поля `роль=<роль>;` и `сессия=<holder>;`
# в строке `СУД:`, автор коммита — роль. Строка в ledger/журнале/рабочем файле
# без коммита доказательством не является. Локальные и опубликованные судейские
# refs синхронизируются ДО классификации (вызывающий освобождает — судья уже не
# пишет); недоступность refs — отказ NOT_IMPLEMENTED, а не разрешение повтора.
# 229 (Г-2): третья первая строка — `БЛОК-СРЕДЫ` (среда, а не содержательный
# суд): обязательны самостоятельные строки `СРЕДА-КОМАНДА: <команда>` и
# `СРЕДА-RC: <1…255>`. Возврат: 0 — вердикт закоммичен, 3 — доказанный
# БЛОК-СРЕДЫ, 1 — доказательства нет. Команду читатель не исполняет.
verdict_sessii() {  # <NNN> <holder> <rol> <OBJECT>
  local c path blob sud fields first dir
  local vbase paths sost
  # [180 verdict-sessii-profil] Каталог вердиктов — workflowPaths.verdicts
  # ЭФФЕКТИВНОГО профиля владельца --repo, разрешённый СУЩЕСТВУЮЩИМ
  # резолвером (profile_paths → next_id.sh project_paths_resolve): своего
  # резолвера дверь не заводит и каталог по дереву не угадывает. Записи
  # профиля нет — прежний корневой verdicts. Запись профиля ЕСТЬ, но профиль
  # не удостоверен/недоступен — это НЕ «вердикта нет»: rc 2 (вызывающий
  # --osvobodit печатает NOT_IMPLEMENTED, RELEASE не пишется, занятие и
  # байты учёта сохраняются). Каталог — ОДИН и тот же для имени файла,
  # diff-tree и log.
  sost=0; profil_sostoyanie "$REPO" || sost=$?
  case "$sost" in
    0) vbase=verdicts ;;
    2) return 2 ;;
    1)
      paths="$(profile_paths "$REPO")" || return 2
      vbase="$(printf '%s\n' "$paths" | jq -er '.verdicts | select(type == "string" and length > 0)')" || return 2
      case "$vbase" in "$REPO"/*) vbase="${vbase#"$REPO/"}" ;; *) return 2 ;; esac
      # [180 verdict-sessii-profil] Хвостовой `/` в workflowPaths.verdicts
      # резолвер (next_id.sh project_paths_resolve) отдаёт как есть: без
      # снятия каталог роли собирался бы как `<каталог>//critic`, и законный
      # путь `<каталог>/critic/…` не совпал бы НИКОГДА — доказанный вердикт
      # давал ложный obryv_bez_verdikta вместо verdikt_zakommiten/blok_sredy
      # (Б-1 ревьюера 180). Нормализация та же, что у соседних читателей того
      # же вывода резолвера (scripts/freeze_contract.sh:144,
      # scripts/done_contract.sh:475, scripts/check_verdict_karta.sh:90 —
      # приём `%/`).
      vbase="${vbase%/}"
      ;;
  esac
  case "$3" in critic|critic-sol) dir=critic ;; reviewer) dir=review ;; adversary) dir=adversary ;; *) return 1 ;; esac
  while IFS= read -r c; do
    [ -n "$c" ] || continue
    [ "$(git -C "$REPO" log -1 --format=%an "$c")" = "$3" ] || continue
    while IFS= read -r path; do
      # 233 (И1): вторая форма имени — вердикт фазы реализации
      # `contracts-<NNN>-impl-v<K>.md` рядом с прежней `contracts-<NNN>-v<K>.md`.
      # Шаблон АЛЬТЕРНАТИВНЫЙ: прежний glob не ужесточён и прежние вердикты не
      # переименованы; доказательство (коммит автора-роли, blob по пути, первая
      # строка accept|FAIL, самостоятельная OBJECT=<sha>, поля роли/сессии в СУД)
      # — прежнее и то же для обеих форм имени.
      # 260: третья форма имени — носитель вердикта архитектурного PR
      # `architecture-<PR>-<head>.md`, где <head> — ровно OBJECT доказанного
      # суда (привязку даёт и сам блоб). Прежние формы имени не ужесточены.
      case "$path" in
        "$vbase"/"$dir"/contracts-"$1"-v[0-9]*.md|"$vbase"/"$dir"/contracts-"$1"-impl-v[0-9]*.md) ;;
        "$vbase"/"$dir"/architecture-*-"$4".md) [ -n "$4" ] || continue ;;
        *) continue ;;
      esac
      blob="$(git -C "$REPO" show "$c:$path" 2>/dev/null)" || continue
      IFS= read -r first <<< "$blob"
      case "$first" in accept|FAIL|БЛОК-СРЕДЫ) ;; *) continue ;; esac
      printf '%s\n' "$blob" | grep -Fxq "OBJECT=$4" || continue
      sud="$(printf '%s\n' "$blob" | grep '^СУД: ')" || continue
      fields="${sud#СУД: }"
      printf '%s\n' "$fields" | tr ';' '\n' | sed 's/^ *//;s/ *$//' | grep -Fxq "роль=$3" || continue
      printf '%s\n' "$fields" | tr ';' '\n' | sed 's/^ *//;s/ *$//' | grep -Fxq "сессия=$2" || continue
      # 229 (Г-2): третий исход — «БЛОК-СРЕДЫ»: вердикт первой строкой, при
      # нём обязательны самостоятельные строки СРЕДА-КОМАНДА (непустая) и
      # СРЕДА-RC (1…255). Команду читатель НЕ исполняет: происхождение отказа
      # оценивает судья/reviewer. Без доказанной привязки (коммит/автор/роль/
      # сессия/OBJECT) это не БЛОК-СРЕДЫ — обычный отказ прежнего вида.
      if [ "$first" = 'БЛОК-СРЕДЫ' ]; then
        [ "$JUDGE_POLICY" != null ] || continue
        printf '%s\n' "$blob" | grep -Eq '^СРЕДА-КОМАНДА: .+$' || continue
        printf '%s\n' "$blob" | grep -Eq '^СРЕДА-RC: ([1-9]|[1-9][0-9]|1[0-9][0-9]|2[0-4][0-9]|25[0-5])$' || continue
        return 3
      fi
      return 0
    done < <(git -C "$REPO" diff-tree --root --no-commit-id --name-only -r "$c" -- "$vbase/$dir/")
  done < <(git -C "$REPO" log --all --format=%H -- "$vbase/$dir/")
  return 1
}
# ═════════════════════════════ --osvobodit ═══════════════════════════════════
osvobodit() {
  [ -n "$NNN_ARG" ] && [ -n "$HOLDER_ARG" ] || usage
  case "$NNN_ARG" in
    [0-9][0-9][0-9]) ;;
    *) otp BITYJ_VHOD "NNN «$NNN_ARG» вне [0-9]{3}" ;;
  esac
  case "$HOLDER_ARG" in
    ''|*[!A-Za-z0-9._-]*) otp BITYJ_VHOD "holder «$HOLDER_ARG» вне алфавита" ;;
  esac
  zdir="$(zamok_dir "$NNN_ARG")"
  [ -d "$zdir/zanyat" ] || otp NET_ZAMKA "предмет $NNN_ARG замка не держит"
  if ! mutex_zajavit "$NNN_ARG"; then
    # [D3b stale-mutex] мьютекс решения, переживший сбой, подбирается здесь.
    if [ -n "$(find "$zdir/mutex" -maxdepth 0 -mmin +"$MUTEX_STALE_MIN" -print 2>/dev/null)" ]; then
      rm -rf "$zdir/mutex"
      mutex_zajavit "$NNN_ARG" || otp ZANYATO_RESHENIEM "предмет $NNN_ARG: мьютекс занят и не подбирается"
    else
      otp ZANYATO_RESHENIEM "предмет $NNN_ARG: мьютекс решения занят (моложе ${MUTEX_STALE_MIN} мин — живой суд)"
    fi
  fi
  h_holder="$(jq -r '.holder // ""' "$zdir/zanyat/holder.json" 2>/dev/null)"
  if [ "$h_holder" != "$HOLDER_ARG" ]; then
    rmdir "$zdir/mutex" 2>/dev/null
    otp DERZHATEL_RASHODITSJA "в замке $h_holder, освободить просят $HOLDER_ARG"
  fi
  case "$(stare_holder "$h_holder")" in
    yield) prichina='yield' ;;
    broshen|net_fajla) prichina='broshen' ;;
    bezhit)
      rmdir "$zdir/mutex" 2>/dev/null
      # [D24 zhit-zamok] живой замок не освобождается — это и есть дубль-дверь.
      otp ZAMOK_ZHIV "holder $h_holder пишет в журнал свежее (без yield) — живой замок не освобождается"
      ;;
  esac
  # [D11 obryv-bez-verdikta] Причина освобождения судьи — по доказанному
  # коммиту вердикта, а не по вызову yield: `verdikt_zakommiten` — вердикт
  # данной роли/сессии/OBJECT закоммичен; `obryv_bez_verdikta` — доказано
  # отсутствие такого коммита (оборванный судья: круг D11 не тратит, повтор
  # разрешён один раз). Недоступность судейских refs — NOT_IMPLEMENTED: замок
  # не снимается, RELEASE не пишется (отсутствие доступа ≠ доказательство).
  h_klass="$(jq -r '.klass // ""' "$zdir/zanyat/holder.json" 2>/dev/null)"
  if [ "$h_klass" = 'sudja' ]; then
    if ! git -C "$REPO" ls-remote --heads origin >/dev/null 2>&1; then
      rmdir "$zdir/mutex" 2>/dev/null
      skip "judge refs недоступны"
    fi
    if ! git -C "$REPO" fetch -q --prune origin '+refs/heads/*:refs/remotes/origin/*' >/dev/null 2>&1; then
      rmdir "$zdir/mutex" 2>/dev/null
      skip "judge refs не синхронизированы"
    fi
    h_rol="$(jq -r '.rol // ""' "$zdir/zanyat/holder.json" 2>/dev/null)"
    h_obj="$(jq -r '.object // ""' "$zdir/zanyat/holder.json" 2>/dev/null)"
    verdict_sessii "$NNN_ARG" "$h_holder" "$h_rol" "$h_obj"; verdict_rc=$?
    if [ "$verdict_rc" = 2 ]; then
      # [180] Каталог вердиктов НЕ ОПРЕДЕЛЁН (битый/недоступный профиль) —
      # это не доказательство отсутствия вердикта: NOT_IMPLEMENTED (rc 2),
      # RELEASE не пишется, занятие и записанные байты учёта сохраняются,
      # мьютекс решения снимается.
      rmdir "$zdir/mutex" 2>/dev/null
      skip 'профиль вердиктов недоступен'
    elif [ "$verdict_rc" = 0 ]; then
      prichina='verdikt_zakommiten'
    elif [ "$verdict_rc" = 3 ]; then
      # 229 (Г-2): доказанный БЛОК-СРЕДЫ — ОТДЕЛЬНАЯ причина освобождения:
      # круг содержательного суда не тратится (как при обрыве), но и ошибкой
      # судьи не является — предмет ждёт повторного суда.
      prichina='blok_sredy'
    else
      prichina='obryv_bez_verdikta'
    fi
  fi
  # [D34 uchet-lazy] Готовность RELEASE — ДО снятия занятия.
  if ! uchet_gotov; then
    rmdir "$zdir/mutex" 2>/dev/null
    skip "учёт не создать: $LEDGER"
  fi
  rm -rf "$zdir/zanyat"
  jq -nc --arg t RELEASE --arg r "$REPO_ID" --arg s "$NNN_ARG" --arg h "$h_holder" \
        --arg p "$prichina" --arg at "$(ts_now)" \
    '{t:$t,repoId:$r,subjectId:$s,holder:$h,prichina:$p,at:$at}' >> "$LEDGER"
  rmdir "$zdir/mutex" 2>/dev/null
  printf 'OSVOBOZHDEN %s/%s holder=%s prichina=%s\n' "$REPO_ID" "$NNN_ARG" "$h_holder" "$prichina"
  exit 0
}

# ══════════════════════════════ --uchet ══════════════════════════════════════
uchet() {
  local aktiven r s g h k st nh nm nb
  # [R-0210 zakryt-bez-done] Реестр закрытия недоступен — отказ до вывода:
  # ложное число слотов не печатается (как при неудостоверенной паузе, D63).
  nh="$(zhivykh_v_gruppe harness)" || otp PROFIL_NEDOSTUPEN 'путь реестра закрытия не удостоверен'
  nm="$(zhivykh_v_gruppe mob)" || otp PROFIL_NEDOSTUPEN 'путь реестра закрытия не удостоверен'
  nb="$(zhivykh_v_gruppe back)" || otp PROFIL_NEDOSTUPEN 'путь реестра закрытия не удостоверен'
  aktiven="$(jq -rs '
    reduce .[] as $l (
      {};
      if $l.t == "START" then .[$l.repoId + "/" + $l.subjectId] = {repoId:$l.repoId, subjectId:$l.subjectId, group:$l.group, holder:$l.holder, klass:$l.klass}
      elif $l.t == "RELEASE" then .[$l.repoId + "/" + $l.subjectId] = null
      else . end
    ) | to_entries | map(select(.value != null)) | map(.value) | .[] |
    [ .repoId, .subjectId, .group, .holder, .klass ] | @tsv' "$LEDGER" 2>/dev/null)"
  while IFS="$(printf '\t')" read -r r s g h k; do
    [ -n "$s" ] || continue
    st="$(stare_holder "$h")"
    if predmet_done "$s"; then st='done'; fi
    if na_pauze "$s"; then st='pauza'; fi
    printf 'UCHET\t%s\t%s\t%s\t%s\t%s\t%s\n' "$r" "$s" "$g" "$h" "$k" "$st"
  done <<EOF
$aktiven
EOF
  printf 'GRP\tharness\t%s\t%s\n' "$nh" "$CAP_HARNESS"
  printf 'GRP\tmob\t%s\t%s\n'    "$nm" "$CAP_MOB"
  printf 'GRP\tback\t%s\t%s\n'   "$nb" "$CAP_BACK"
  exit 0
}

case "$MODE" in
  --sudit)     sudit ;;
  --osvobodit) osvobodit ;;
  --uchet)     uchet ;;
  --peredat)   peredat ;;
  *) usage ;;
esac
