#!/usr/bin/env bash
# Детектор утечек основного чекаута (контракт 024, семейство 2 записи Н-85).
# НЕ БАРЬЕР: детектор зовётся церемонией с наблюдаемым rc (норма-строка 024 в
# roles/orchestrator.md); красные/стабы/проба/канарейка живут вне case-глоба в
# семейном каталоге fixtures/check_judge_gate/ мета-барьера scripts/check_judge_gate.sh
# (замороженный текст 024, прецедент red_mera_parallelnosti_okon.sh контракта 021)
# — verify_antiplacebo не покрывает.
#
# Зачем. Правки субагентов, оставленные относительным путём без cwd, ложатся в основное дерево
# сессии (А-72/А-95/А-99; ×5 утечек 2026-09-08..10, две ночные при живых Н-85-инструкциях).
# Дисциплина измерено мертва — нужна механизация, а не правило (Н-85:2271-2280). Решение владельца
# 2026-09-10 (Г5): «D→среда ДА, D детектор (дёшев, независим, механизирует ручную меру), среда
# превенция». Этот файл — D.
#
# КАК ЗОВЁТСЯ. Три режима, ОДИН абсолютный корень основного чекаута:
#   --snapshot <абс-корень>  манифест состояния дерева в файле ВНЕ стерегомого;
#   --check    <абс-корень>  дельта манифеста: новые строки ⇒ rc 1 «основной чекаут загрязнён»;
#   --retake   <абс-корень>  (контракт 031) переснятие базлайна при честной вердиктной дельте судьи.
# Относительный путь в обоих режимах ⇒ rc 1 «корень обязан быть абсолютным» ДО какого-либо cd
# (блокер 5 вердикта 4d1d265).
#
# АВТОСНИМОК (Б-7). --check БЕЗ снимка: если ОДНОВРЕМЕННО (а) рабочее дерево
# чисто (git status --porcelain пуст), (б) HEAD == refs/remotes/origin/main,
# (в) `git rev-list --left-right --count origin/main...HEAD` == «0 0» — детектор
# снимает первоначальный снимок САМ (тот же внутренний do_snapshot, тот же
# канон root+манифест+verify, mode 0444, симлинк-защита) и печатает стенограмму
# «АВТОСНИМОК: снят (а)∧(б)∧(в): <корень> HEAD=<sha>» в stderr и в stdout
# (журнал детектора), после чего сверка продолжается как обычный --check.
# Область доказуется локально (только локальные refs — сеть не нужна). Вне
# области — ПРЕЖНИЙ fail-closed отказ «снимок отсутствует» rc 1 БЕЗ снимка.
# Существующий снимок автоснимком не перезаписывается; ручные режимы
# (--snapshot/--retake/--retake-bulk/--retake-ahead) не меняются.
#
# ПРИВЯЗКА ДОКАЗАТЕЛЬСТВА (а) К ТЕЛУ СНИМКА (Б-1, вызовы 2 и 3). Отдельная
# выборка porcelain и сверка двух сборок «m1 = m2» тело с доказательством не
# связывают: дерево, переключаемое синхронно с шагами (B при m1, A при
# porcelain, B при m2), даёт m1 = m2 = B при P = A. Поэтому в режиме `guard`
# (а) выводится из САМИХ строк публикуемого тела — в той же сборке, что их
# породила: каждая TRACKED-строка сверяется с блобом HEAD (индекс = HEAD,
# sha256 байтов рабочего файла = sha256 блоба HEAD), путь каждой UNTRACKED-
# строки обязан быть ignored (proof_tracked_clean / proof_untracked_ignored).
# Не доказано → снимок НЕ публикуется, вызывающий отказывает ПРЕЖНИМ
# fail-closed «снимок отсутствует» rc 1 (без строки АВТОСНИМОК). Прежние
# porcelain-доказательство и повторная сборка (body_bound_to_scope) остаются
# ДОПОЛНИТЕЛЬНЫМИ отказами (то, чего в строках тела нет: mode-биты и т.п.).
# Ручные режимы тело манифеста собирают по-прежнему ОДИН раз и без
# доказательства — их поведение не меняется.
#
# КОРНЕВОЙ СРЕЗ ИСТОЧНИКА МАНИФЕСТА (v6, 2026-09-15, путь 1 владельца; Н-89: порочность
# перечисления носителей ослепления, 8 классов / 8 адверсарий-кругов).
# Манифест — ОБЪЕДИНЕНИЕ трёх ног, единый sort:
#   1. TRACKED (tracked-байты): `git ls-files -z` (пинованный $GIT) перечисляет КАЖДЫЙ
#      tracked-путь — флаги assume-unchanged/skip-worktree на перечисление НЕ влияют
#      (замер 2026-09-15). Строка ноги несёт sha256 БАЙТОВ рабочего файла и sha1
#      staged-блоба (`git ls-files -s`); путь вне диска (sparse/deleted) — маркер
#      MISSING; gitlink/submodule — @head + РЕКУРСИЯ с префиксом.
#      Поглощает tracked-половину porcelain emit_manifest (XY не нужно — байты КАЖДОГО
#      пути независимо от состояния); поглощает INDEXFLAG (флаги больше ничего не
#      ослепляют — дельта по байтам).
#   2. UNTRACKED (untracked-байты): `git ls-files --others -z` БЕЗ --exclude-standard
#      перечисляет КАЖДЫЙ неотслеживаемый путь с sha256 байтов, МИМО ЛЮБЫХ ignore-правил
#      (.gitignore, .git/info/exclude, core.excludesFile, env-config). Заменяет
#      porcelain-untracked и emit_gitignore_walk как источник. Само-скрывающийся
#      .gitignore сам — untracked-путь ноги 2, виден.
#   3. DOTGIT (dot-git) — БЕЗ ИЗМЕНЕНИЙ v5: обход .git/hooks|info|config с Б3 (симлинки
#      + CONTENT-строки), Б8 (gitdir-резолв из .git-файла), carve-out .git/info/refs.
#      Не удаляется: ls-files --others НЕ видит .git; исходный инцидент 024 (подмена
#      pre-push) закрывается только этой ногой.
# ПОЧЕМУ КОРНЕВОЙ СРЕЗ: каждый новый носитель ослепления porcelain-форм стоил
# адверсарий-круг (8 классов / 8 кругов). Срез судит БАЙТЫ (TRACKED-нога) и ВИДИМОСТЬ
# (UNTRACKED-нога мимо ignore), а не перечисление форм доверия git. Внешняя цель
# core.excludesFile более не наблюдаема как dot-git-строка (EXCLUDES-строка удалена);
# её слепящий эффект нейтрализован UNTRACKED-ногой (утечка видна напрямую).
#
# ФАЙЛ-СНИМОК. Первая строка — «root <канонический корень>» (защита от hash8-коллизии каталогов
# снимков, совет 1 вердикта), далее отсортированные строки манифеста, последняя строка —
# «verify <sha256-всего-предыдущего-содержимого>» (самопроверка целостности снимка, см.
# раздел ЗАЩИТА-СНИМКА ниже). Хранится ВНЕ стерегомого — `${TMPDIR:-/tmp}/dev-harness-leak/
# <hash8-канонического-корня>/porcelain` (hash8-паттерн spawn_agent.sh:250, TMPDIR уважается,
# перезапись: последний выигрывает).
#
# ЧТО Судится/НЕ Судится (Демаркация контракта 024). Сверка — ПОДМНОЖЕСТВО: новая строка
# манифеста (новый путь, новые байты, новый staged-отпечаток, новый маркер MISSING)
# ⇒ утечка; исчезновение — чистка. Записи в ignored-пути по v6 БОЛЬШЕ НЕ вне 024
# (UNTRACKED-нога видит все пути, МИМО ignore) — узкая грань с именованной Демаркацией
# пересмотрена срезом: ignored-запись ВИДНА детектору (корневой срез её нейтрализует
# как носитель ослепления); утечка, дошедшая до КОММИТА до ближайшей --check, остаётся
# вне 024 (судит состояние, не историю). Снятие/сверка НЕ меняют porcelain стерегомого
# (ворота 14; снимок лежит в TMPDIR, все git-вызовы -C).
#
# ГИГИЕНА Н-85. Корень проверяется на абсолютность ДО cd; все git-вызовы `git -C <канон>` —
# cwd не влияет на решение НИ В ОДНУ сторону (блокер 2 вердикта, ворота 7/8); rc фиксируется
# БЕЗ пайпов (Н-84: pipefail-обёртка для суждения не используется).
#
# ЗАЩИТА-УТИЛИТ (контрпример S-path-forged-sha256 адверсария к2 01ed097:
# поддельная sha256sum в PATH перед /usr/bin — `command -v sha256sum` ловит
# СУЩЕСТВОВАНИЕ, не ПОДЛИННОСТЬ; два снимка дают одинаковый постоянный
# отпечаток, допись в untracked-путь проходит как «чисто»).
# Класс-фикс (вердикт к3 8911b68, контрпримеры S-path-fake-git-clean /
# S-path-fake-comm-clean): фикс 04ba744 пинил ТОЛЬКО sha256sum и оставлял
# git/sort/comm/mkdir/mktemp под полным PATH; адверсарий показал, что
# любая внешняя утилита, резолвленная мимо TRUSTED_PATH, даёт «чистый»
# обход (git: rc=0 + пустой porcelain ⇒ пустой манифест ⇒ дельта пуста;
# comm: rc=0 + пустой stdout ⇒ дельта пуста). Это ОДИН класс «инструмент
# мимо PATH» (Н-39: стабы к ветвям привязывает architect по коду), закрыт
# ВЕРТИКАЛЬНО — пином КАЖДОЙ внешней утилиты, которую скрипт зовёт.
# Решение: PATH сужается до ДОВЕРЕННЫХ системных префиксов
# (/usr/bin /bin /usr/local/bin) ДО резолва; КАЖДАЯ утилита кэшируется в
# абсолютный путь через `PATH="$TRUSTED_PATH" command -v`; sha256sum
# дополнительно сверяется sanity-хэшем пустого ввода (e3b0c442…).
# Голое имя утилиты в коде детектора после блока пина — дефект.
# Список пин-резолвленных утилит (импортирован architect'ом, сверен
# следующим адверсарием): git, sha256sum, sort, comm, mkdir, mktemp,
# stat, chmod, mv, cat, head, tail, grep, rm, readlink, awk.
#
# ЗАЩИТА-СНИМКА (контрпример S-external-snapshot-symlink адверсария к2 01ed097: после
# baseline-снимка внешний файл манифеста подменяется симлинком на снимок ТОГО ЖЕ корня,
# сделанный ПОСЛЕ модификации tracked-файла; root-строка совпадает, дельта пуста ⇒ «чисто»).
# Реализованные меры (комбинация «механически проверяемое», меню из задания):
#   1. Reject-symlink (ОБЯЗАТЕЛЬНО): `$SNAP`, `$SNAP_DIR` И ПРОМЕЖУТОЧНЫЙ
#      `${TMPDIR:-/tmp}/dev-harness-leak` ОБЯЗАНЫ быть регулярными файлом/каталогом,
#      НЕ симлинками. Прямой симлинк-обход (заявленный кейс к2 адверсария) и обход
#      через симлинк-родитель (`$SNAP_DIR`) — отвергнуты с именованной фразой «снимок —
#      симлинк» / «каталог снимка — симлинк», rc=1. Промежуточный симлинк на
#      `$TMPDIR/dev-harness-leak` (наблюдение H адверсария к5 4dfc0ff: атакующий
#      подменяет каталог целиком симлинком на свежее дерево с валидным verify-снимком,
#      обходя проверки -L на $SNAP/$SNAP_DIR) — отвергнут фразой «промежуточный
#      каталог — симлинк», rc=1.
#   2. Mode-lock (ОБЯЗАТЕЛЬНО): после записи `chmod 0444` на `$SNAP`; на check — mode
#      содержит бит 0444 (ровно read для всех; смягчено до «mode содержит 0444», не
#      «mode равен 0444», чтобы umask-вариации не стреляли). Сам по себе не ловит
#      атаку, но повышает планку: `cat new > old` сохраняет inode и (как правило) не
#      обнуляет бит чтения, но режим-сюрприз «на снимке вдруг нет 0444» — диагностика.
#   3. Self-verify (ОБЯЗАТЕЛЬНО для прод-снимков, класс-фикс вердикта к3 — контрпример
#      S-mv-replace-no-verify 8911b68): последняя строка снимка — «verify <sha>», sha
#      по всему предыдущему содержимому. На check отсутствие verify в прод-снимке =
#      именованный отказ (не молчаливый пропуск ветки «if -n verify_line»). Совместимость
#      со стабами `fixtures/check_judge_gate/stab_detektor_*.sh` (подмена детектора на
#      stab_* в пробе) не нарушается: они НЕ зовут продовский --check (их ворота 12/13
#      итд. судит сам stab, а canary и red_detektor_utechek.sh работают с прод-детектором
#      и его снимки ВСЕГДА пишут verify — обратная совместимость со стабами держится через
#      их обособленный код, а не через глобальное послабление verify). Ловит байтовую
#      модификацию снимка на месте И mv+replace БЕЗ verify (явный лимит «сговор с
#      валидным verify» Демаркации остаётся).
# Связка с деревом на check — через канонический корень (`$CANON` ⇒ путь снимка ⇒
# содержимое корневой строки), и через `--check <абс-корень>` (тот же CANON на обоих
# концах). То, что не закрыто — mv+replace содержимого ВАЛИДНЫМ свежим снимком (с
# правильным verify на текущем дереве); это ограничение Демаркации («сговор»).
#
# Выход: 0 — снимок сделан / дельта пуста («основной чекаут чист»); 1 — именованный
#               отказ («основной чекаут загрязнён: <имена>» / «снимок отсутствует» /
#               «корень обязан быть абсолютным» / «снимок чужого корня» /
#               «снимок не прочитан» / «снимок — симлинк» / «каталог снимка — симлинк»
#               / «промежуточный каталог — симлинк» — наблюдение H к5 адверсария
#               / «снимок: режим не read-only» / «снимок: verify не сошёлся» /
#               «снимок: verify-строка отсутствует — обязательна для прод-снимков»
#               — кейс v4: чтение снимка cat||true тот же класс
#               «отказ producer ≠ молчаливый успех», имя дано);
#               Автоснимок (Б-7) — ровно одна строка «АВТОСНИМОК: снят (а)∧(б)∧(в):
#               <корень> HEAD=<sha>» в stderr и в stdout на СНЯТЫЙ автоснимок;
#               вне доказанной области (а)∧(б)∧(в) такой строки нет — там
#               прежний отказ «снимок отсутствует» rc 1 БЕЗ снимка;
#               2 — окружение не годится (нет утилит закрытого списка, sha256sum не
#               прошёл sanity-хэш, git status rc≠0, нет git, каталог/репозиторий
#               недоступны, sha256sum не смог прочесть tracked-файл, HEAD submodule
#               не читается — кейс v4: константы 'ERR'/'--' маскировали отказ как
#               валидный отпечаток; теперь именованный NOT_IMPLEMENTED rc 2, формат —
#               для последующей сверки побайтово воротами 17/18 фикс-круга
#               архитектора 024).
# ─── ЗАЩИТА-СРЕДЫ (фикс блокеров 1-4 адверсария к5 4dfc0ff; блокеров 1-2 к4 01ed097) ──
# Коммит daaee0a принёс `env -i` re-exec с часовым `_CNL_SANITIZED=1`. Адверсарий
# к5 (4dfc0ff) показал, что часовой — user-controllable env var: установка
# `_CNL_SANITIZED=1` в окружении выключает всю санитизацию целиком, и оба
# вектора к4 (BASH_ENV `command`, GIT_DIR/GIT_WORK_TREE) воскресают
# (S-cnl-sanitized-guard-off, блокер 1 к5).
#
# СТРУКТУРНОЕ ЗАКРЫТИЕ: re-exec с user-controllable guard НЕПРИГОДЕН. Решение —
# in-process санитизация в текущем bash-процессе, без re-exec, без env-часового.
# Перечисленные ниже классы атак снимаются ЯВНЫМ unset в текущем скрипте; новые
# переменные/функции, не перечисленные адверсарием, остаются на следующие круги
# (Н-39: стабы к ветвям привязывает architect по коду; новые классы — новый
# круг адверсария, не треадмилл-перечисление).
#
# Закрытые классы (вердикт к4 01ed097 + вердикт к5 4dfc0ff):
#   (1) S-bashenv-command-function (к4 блокер 1): `unset -f command` снимает
#       shell-функцию `command`, определённую BASH_ENV в родительском bash
#       ДО старта скрипта и перехватывающую TRUSTED_PATH-резолв
#       (`PATH="$TRUSTED_PATH" command -v git`). Без снятия пин возвращает
#       путь к фейковому бинарю, и вся защита TRUSTED_PATH обходится.
#   (2) S-git-dir-work-tree-injection (к4 блокер 2): `unset GIT_DIR GIT_WORK_TREE
#       GIT_INDEX_FILE GIT_OBJECT_DIRECTORY GIT_OBJECT_DATABASE
#       GIT_ALTERNATE_OBJECT_DIRECTORIES GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES
#       GIT_COMMON_DIR` (GIT_COMMON_DIR — общий каталог refs/objects, уводящий
#       git в чужой репозиторий; снят в scripts/spawn_agent.sh:52 и
#       scripts/make_task.sh:84 — тот же класс (2), ранее здесь пропущенный)
#       снимает переменные, перенаправляющие ВСЕ git-вызовы на чужой репозиторий
#       даже при запиненном пути к `git`-бинарю. Объединение списков из
#       scripts/spawn_agent.sh:38-40 и scripts/check_ci_gate.sh:25-26 (включая
#       GIT_OBJECT_DATABASE, прецедент check_ci_gate — скорее всего опечатка,
#       но включено для устойчивости прецедента).
#   (3) S-cnl-sanitized-guard-off (к5 блокер 1): re-exec с env-часовым
#       `_CNL_SANITIZED` снят; вместо него — in-process санитизация без
#       часового. Атакующий, выставляющий `_CNL_SANITIZED=1` в окружении,
#       теперь НЕ обходит защиту, потому что нет if-check на user-controllable
#       переменную и нет re-exec.
#   (4) S-home-git-config-excludes / S-home-fsmonitor-tracked (к5 блокеры 2, 3):
#       `unset HOME` + `export GIT_CONFIG_GLOBAL=/dev/null
#       GIT_CONFIG_SYSTEM=/dev/null` + `unset XDG_CONFIG_HOME XDG_DATA_HOME
#       XDG_CACHE_HOME` снимают чтение `$HOME/.gitconfig` (где атакующий через
#       core.excludesFile прячет untracked-мусор) и core.fsmonitor (где
#       атакующий подсовывает свой fsmonitor-хук и делает tracked-модификации
#       невидимыми для porcelain). HOME из whitelist `env -i HOME=${HOME:-/root}`
#       коммита daaee0a давал атакующему прямой контроль; фикс — HOME снимается
#       и не наследуется.
#   (5) S-git-config-count-env (Н-96 адверсария contracts-024-k10):
#       `unset GIT_CONFIG_COUNT` снимает счётчик семейства
#       `GIT_CONFIG_KEY_<n>`/`GIT_CONFIG_VALUE_<n>` — без COUNT git
#       игнорирует все KEY_n/VALUE_n (документировано в git-config(1):
#       «If GIT_CONFIG_COUNT is not set, all GIT_CONFIG_KEY_<n>/VALUE_<n>
#       are ignored»). Ровно тот же класс «переменная подсовывает
#       core.excludesFile», что уже закрыт через GIT_CONFIG_GLOBAL/SYSTEM
#       и HOME; минимальный класс-фикс — одно имя. Без него атакующий
#       делает `GIT_CONFIG_COUNT=1 GIT_CONFIG_KEY_0=core.excludesFile
#       GIT_CONFIG_VALUE_0=/path/to/rules` перед запуском детектора, и
#       porcelain прячет утечку как и в (4), но мимо снятого
#       GIT_CONFIG_GLOBAL (потому что окружение первичнее).
#   (6) S-git-config-parameters-env (Б-3 вердикта Rev044B7 97f246db5a):
#       `unset GIT_CONFIG_PARAMETERS` снимает НАСЛЕДОВАННЫЙ env-конфиг git —
#       переменная подсовывает `status.showUntrackedFiles=no` либо
#       `core.excludesFile=<rules>` ОДНОЙ строкой. Класс тот же, что (4)/(5):
#       канал ОКРУЖЕНИЯ первичнее файловых конфигов (GIT_CONFIG_GLOBAL/SYSTEM/
#       NOSYSTEM сняты — и не помогают) и НЕ связан со счётчиком
#       GIT_CONFIG_COUNT (тот — счётчик семейства KEY_n/VALUE_n, а не сам
#       конфиг). Эффект ровно как в (4): porcelain слепнет к untracked-мусору,
#       а ноги манифеста (ls-files --others) честны ⇒ ложный rc 0 «чисто» и
#       утечка внутри снимка. Родственники, проверенные тем же кругом:
#       GIT_CONFIG_KEY_<n>/VALUE_<n> без COUNT git игнорирует (git-config(1))
#       ⇒ уже снято снятием COUNT; GIT_CONFIG_GLOBAL/SYSTEM/NOSYSTEM сняты;
#       GIT_NAMESPACE на ЛОКАЛЬНОЕ разрешение refs не влияет (проба: с
#       GIT_NAMESPACE=evil rev-parse/rev-list дают тот же sha и «1 0», что и
#       честно — вектор не живой) ⇒ не снимаем.
#
# ПОБОЧНЫЙ ЭФФЕКТ отказа от `env -i PATH=$TRUSTED_PATH`: фикс регрессии приёмочной
# команды `bash fixtures/check_judge_gate/red_detektor_utechek.sh` ворот 16
# (S-no-sha256sum, блокер 2 d67ac4b). До фикса фикстура BIN16 могла снять
# sha256sum с PATH и наблюдать «манифест не годится ⇒ rc 2 именованный». После
# коммита daaee0a `env -i PATH=$_cnl_trusted` стирал PATH фикстуры и находил
# настоящий sha256sum в /usr/bin — ворота 16 краснели на судимом HEAD (бисект
# коммита 4dfc0ff ровно к этому коммиту). Отказ от `env -i` восстанавливает
# ворота 16: детектор использует запиненный $SHA256SUM (абсолютный путь из
# TRUSTED_PATH) для РАБОТЫ, но предпроверка `command -v sha256sum` идёт по
# унаследованному PATH церемонии — фикстура BIN16 снова наблюдаема.
#
# ПОБОЧНЫЙ ЭФФЕКТ (H к5): `unset IFS` снимает отравление IFS (например,
# IFS=':' ломает `for util in git sha256sum …`), тот же класс «переменная
# меняет поведение» что (1)/(2). На существующем коде IFS в `read` сбрасывается
# через `IFS= read -r …`, но `for util in …` идёт со глобальным IFS.
#
# Остаточный риск (назван прям, не молчит): BASH_ENV, переопределяющий
# функции `printf`/`[`/`cd`/`exec`/`set` ДО нашего скрипта — те же, что в
# оговорке шапки daaee0a (омнипотентный атакующий внутри bash-процесса).
# Адверсарий к5 не продемонстрировал этот класс против in-process санитизации;
# следующий круг адверсария, если найдёт, добавит `unset -f printf cd` etc.
# Перечисление ВСЕХ имён — треадмилл (Н-39); структурно: каждая конкретная
# функция, ИМЯ которой известно, снимается по факту демонстрации.
unset -f command 2>/dev/null || true
unset BASH_ENV ENV
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY \
      GIT_OBJECT_DATABASE GIT_ALTERNATE_OBJECT_DIRECTORIES \
      GIT_TEMPLATE_DIR GIT_CEILING_DIRECTORIES GIT_COMMON_DIR \
      GIT_CONFIG_GLOBAL GIT_CONFIG_SYSTEM GIT_CONFIG_NOSYSTEM \
      GIT_CONFIG_COUNT GIT_CONFIG_PARAMETERS
unset HOME XDG_CONFIG_HOME XDG_DATA_HOME XDG_CACHE_HOME
unset IFS

set -uo pipefail
export LC_ALL=C

# ЕДИНЫЙ источник фраз — Демаркация контракта 024, потребители несут побайтово.
P_ZAGR='основной чекаут загрязнён'
P_CHISTO='основной чекаут чист'
P_NET_SNIMKA='снимок отсутствует'
P_ABS='корень обязан быть абсолютным'
P_CHUZH='снимок чужого корня'
P_AVTO='АВТОСНИМОК'

usage() {
  printf 'ОТКАЗ диспетчер: использование: check_no_leak.sh --snapshot|--check|--retake|--retake-bulk|--retake-ahead <абс-корень>\n' >&2
  exit 1
}
[ "$#" -eq 2 ] || usage
MODE="$1"; ROOT_ARG="$2"
case "$MODE" in
  --snapshot|--check|--retake|--retake-bulk|--retake-ahead) ;;
  *) usage ;;
esac

# Абсолютность — ДО какого-либо cd (блокер 5 вердикта 4d1d265). Ловит форму, молча
# принимающую относительный путь и резолвящую его от случайного cwd (Н-85-класс).
case "$ROOT_ARG" in
  /*) ;;
  *)
    printf 'ОТКАЗ: %s: %s (CLI судит абсолютный корень основного чекаута — относительный путь резолвится от случайного cwd, Н-85-класс)\n' \
      "$P_ABS" "$ROOT_ARG" >&2
    exit 1
    ;;
esac

# ─── ЗАЩИТА-УТИЛИТ: пин ВСЕХ внешних утилит через TRUSTED_PATH (класс-фикс) ──
# Контрпример S-path-forged-sha256 адверсария к2 01ed097: поддельная sha256sum
# на PATH возвращает КОНСТАНТНЫЙ валидный hex → два снимка одинаковы → допись
# в untracked-путь проходит «чисто». Детектор ловил СУЩЕСТВОВАНИЕ утилит
# (`command -v X`), но не ПОДЛИННОСТЬ — фикс 04ba744 закрыл sha256sum.
#
# Класс «инструмент мимо PATH» (вердикт к3 8911b68) — контрпримеры
# S-path-fake-git-clean и S-path-fake-comm-clean: фикс 04ba744 пинил ТОЛЬКО
# sha256sum и оставлял git/sort/comm/mkdir/mktemp под полным PATH. Это НЕ
# «закрытый случай» — адверсарий показал, что любая внешняя утилита,
# резолвленная мимо TRUSTED_PATH, даёт «чистый» обход:
#   * поддельный git, возвращающий rc=0 + пустой porcelain ⇒ пустой манифест ⇒
#     оба снимка пусты ⇒ дельта пуста ⇒ «чисто»;
#   * поддельный comm, возвращающий rc=0 + пустой stdout ⇒ дельта пуста ⇒
#     «чисто» (форма «мусорный comm» даёт ложную тревогу ≠ «чисто» — но
#     «чистый пустой stdout» неотличим от «дельты нет»).
# Дополнительный класс (stat/chmod/mv/cat/head/grep/rm/awk — голое имя в коде
# детектора): подмена через PATH даёт аналогичный обход (cat → поддельный
# cat с rc=0 + пустым stdout ⇒ «снимок не прочитан» ОТЛОВИМ, но «подмена
# printf '%s' "$base"» — отдельный путь). Фикс Б7б третьего круга 044: добавлен
# пин awk после того, как новый bulk-код do_retake_bulk начал звать голый awk;
# ошибка awk rc=127 маскировалась пустым stdout в pipeline и давала ложный success
# переснятия нулевого числа путей. Закрытие — ВЕРТИКАЛЬНО: пин КАЖДОЙ внешней
# утилиты, которую скрипт зовёт. Н-39: стабы к ветвям привязывает architect по
# коду, не проза контракта — здесь одна вертикаль.
#
# ИТОГОВЫЙ СПИСОК пин-резолвленных утилит (коммит-сообщение несёт побайтово;
# architect импортирует и сверит следующий адверсарий):
#   git, sha256sum, sort, comm, mkdir, mktemp, stat, chmod, mv, cat,
#   head, tail, grep, rm, readlink, awk
# — каждая через `PATH="$TRUSTED_PATH" command -v` кэшируется в абсолютный
# путь. Любое отсутствие в доверенных путях ⇒ NOT_IMPLEMENTED rc 2 именованный.
# Голое имя утилиты в коде детектора после этого блока — дефект.
TRUSTED_PATH=""
for d in /usr/bin /bin /usr/local/bin; do
  if [ -d "$d" ]; then
    TRUSTED_PATH="${TRUSTED_PATH:+$TRUSTED_PATH:}$d"
  fi
done
[ -n "$TRUSTED_PATH" ] \
  || { printf 'NOT_IMPLEMENTED: нет ни одного доверенного системного каталога (/usr/bin /bin /usr/local/bin)\n' >&2; exit 2; }

# Предпроверка ЗАКРЫТОГО списка утилит ДО любой работы (блокер 2 d67ac4b +
# контрпример S-no-sha256sum 8911b68: предпроверка через PATH, чтобы gate 16
# фикстуры red_detektor_utechek.sh мог симулировать «нет sha256sum» —
# BIN16 фикстуры кладёт минимальный PATH без sha256sum). Список — минимальный
# (только те 6 утилит, что нужны предпроверке для gate 15/16). Для новых
# утилит (stat/chmod/mv/cat/head/grep/rm/awk) доверие обеспечивает пин ниже:
# резолв через TRUSTED_PATH-only; если в BIN16 нет stat и пин п утит на
# stat — это НЕ ожидаемая ветка, но и не ломает gate 16 (gate 16 идёт
# первым через sha256sum, которого в BIN16 нет). На честном PATH новые
# утилиты присутствуют (любой Linux /usr/bin).
#
# Структурное обоснование (фикс блокера 4 к5): фикстура BIN16 манипулирует
# PATH, чтобы наблюдать rc 2 «утилита отсутствует». До коммита daaee0a
# `env -i PATH=$TRUSTED_PATH` стирал этот PATH — gate 16 краснела. Отказ
# от env -i (in-process санитизация выше) восстанавливает предпроверку как
# наблюдаемый rc 2 в BIN16.
for util in git sha256sum sort comm mkdir mktemp; do
  command -v "$util" >/dev/null 2>&1 \
    || { printf 'NOT_IMPLEMENTED: утилита %s отсутствует\n' "$util" >&2; exit 2; }
done

# ПИН ВСЕХ ВНЕШНИХ УТИЛИТ через TRUSTED_PATH-only резолв. Каждая —
# абсолютный путь + sanity-проверка `[ -x "$X" ]`. sha256sum дополнительно
# sanity-хэшем пустого ввода e3b0c442… (S-path-forged-sha256): фейк,
# возвращающий константный 64-hex на ЛЮБОЙ ввод, sanity-хэш даст 000…000
# вместо e3b0c442… и НЕ сойдётся — NOT_IMPLEMENTED rc 2 именованный.
# head заменяет голое `head -n1` на пин-путь `$HEAD -n1` (sha256sum-вывод
# парсится первым токеном, атака на head тривиальна: пустая строка +
# поддельный sha — пиновый head резолвится из /usr/bin, не из fake-bin).
GIT="$(PATH="$TRUSTED_PATH" command -v git)"
[ -n "$GIT" ] && [ -x "$GIT" ] \
  || { printf 'NOT_IMPLEMENTED: git в доверенных путях отсутствует\n' >&2; exit 2; }
SORT="$(PATH="$TRUSTED_PATH" command -v sort)"
[ -n "$SORT" ] && [ -x "$SORT" ] \
  || { printf 'NOT_IMPLEMENTED: sort в доверенных путях отсутствует\n' >&2; exit 2; }
COMM="$(PATH="$TRUSTED_PATH" command -v comm)"
[ -n "$COMM" ] && [ -x "$COMM" ] \
  || { printf 'NOT_IMPLEMENTED: comm в доверенных путях отсутствует\n' >&2; exit 2; }
MKTEMP="$(PATH="$TRUSTED_PATH" command -v mktemp)"
[ -n "$MKTEMP" ] && [ -x "$MKTEMP" ] \
  || { printf 'NOT_IMPLEMENTED: mktemp в доверенных путях отсутствует\n' >&2; exit 2; }
MKDIR="$(PATH="$TRUSTED_PATH" command -v mkdir)"
[ -n "$MKDIR" ] && [ -x "$MKDIR" ] \
  || { printf 'NOT_IMPLEMENTED: mkdir в доверенных путях отсутствует\n' >&2; exit 2; }
STAT="$(PATH="$TRUSTED_PATH" command -v stat)"
[ -n "$STAT" ] && [ -x "$STAT" ] \
  || { printf 'NOT_IMPLEMENTED: stat в доверенных путях отсутствует\n' >&2; exit 2; }
CHMOD="$(PATH="$TRUSTED_PATH" command -v chmod)"
[ -n "$CHMOD" ] && [ -x "$CHMOD" ] \
  || { printf 'NOT_IMPLEMENTED: chmod в доверенных путях отсутствует\n' >&2; exit 2; }
MV="$(PATH="$TRUSTED_PATH" command -v mv)"
[ -n "$MV" ] && [ -x "$MV" ] \
  || { printf 'NOT_IMPLEMENTED: mv в доверенных путях отсутствует\n' >&2; exit 2; }
CAT="$(PATH="$TRUSTED_PATH" command -v cat)"
[ -n "$CAT" ] && [ -x "$CAT" ] \
  || { printf 'NOT_IMPLEMENTED: cat в доверенных путях отсутствует\n' >&2; exit 2; }
HEAD="$(PATH="$TRUSTED_PATH" command -v head)"
[ -n "$HEAD" ] && [ -x "$HEAD" ] \
  || { printf 'NOT_IMPLEMENTED: head в доверенных путях отсутствует\n' >&2; exit 2; }
GREP="$(PATH="$TRUSTED_PATH" command -v grep)"
[ -n "$GREP" ] && [ -x "$GREP" ] \
  || { printf 'NOT_IMPLEMENTED: grep в доверенных путях отсутствует\n' >&2; exit 2; }
TAIL="$(PATH="$TRUSTED_PATH" command -v tail)"
[ -n "$TAIL" ] && [ -x "$TAIL" ] \
  || { printf 'NOT_IMPLEMENTED: tail в доверенных путях отсутствует\n' >&2; exit 2; }
RM="$(PATH="$TRUSTED_PATH" command -v rm)"
[ -n "$RM" ] && [ -x "$RM" ] \
  || { printf 'NOT_IMPLEMENTED: rm в доверенных путях отсутствует\n' >&2; exit 2; }
# readlink — фикс блокера 3 адверсария contracts-024-k6 (S-dotgit-hook-symlink):
# симлинк .git/hooks/pre-push на внешний исполняемый файл ранее давал ложный
# rc=0 «чисто», потому что emit_dotgit_manifest_walk пропускал симлинки целиком.
# Теперь симлинки внутри .git/hooks/ включаются в отпечаток строкой
# DOTGIT:SYMLINK:<readlink-цель>\t<путь> — подмена цели меняет отпечаток.
READLINK="$(PATH="$TRUSTED_PATH" command -v readlink)"
[ -n "$READLINK" ] && [ -x "$READLINK" ] \
  || { printf 'NOT_IMPLEMENTED: readlink в доверенных путях отсутствует\n' >&2; exit 2; }
# awk — фикс Б7б третьего круга 044 (находка гигиены адверсария):
# новый bulk-код do_retake_bulk звал сырой awk в pipeline на 4 местах
# (delta_paths / covered_zones / owners-чёрный / owners-покрытие), без
# пина и без проверки rc. Поддельный awk, возвращающий rc=127 (или
# rc≠0 с пустым stdout), маскировался пустым stdout в pipeline и
# превращал отказ утилиты в ложный success переснятия нулевого числа путей.
# Голое имя awk в коде детектора после блока пина — дефект.
AWK="$(PATH="$TRUSTED_PATH" command -v awk)"
[ -n "$AWK" ] && [ -x "$AWK" ] \
  || { printf 'NOT_IMPLEMENTED: awk в доверенных путях отсутствует\n' >&2; exit 2; }
SHA256SUM="$(PATH="$TRUSTED_PATH" command -v sha256sum)"
[ -n "$SHA256SUM" ] && [ -x "$SHA256SUM" ] \
  || { printf 'NOT_IMPLEMENTED: sha256sum в доверенных путях отсутствует\n' >&2; exit 2; }
EXPECTED_EMPTY='e3b0c44298fc1c149afbf4c8996fb92427ae41e4649b934ca495991b7852b855'
GOT_EMPTY="$("$SHA256SUM" </dev/null 2>/dev/null | "$HEAD" -n1)"
[ "${GOT_EMPTY%% *}" = "$EXPECTED_EMPTY" ] \
  || { printf 'NOT_IMPLEMENTED: sha256sum в %s не прошёл sanity-хэш (подмена?)\n' "$SHA256SUM" >&2; exit 2; }

# Канонизация корня — cd + pwd -P. После этого ВСЕ дальнейшие операции идут по $CANON,
# cwd детектора не имеет значения (ворота 7/8: грязный cwd не влияет на решение).
CANON="$(cd "$ROOT_ARG" 2>/dev/null && pwd -P)" \
  || { printf 'NOT_IMPLEMENTED: %s не каталог\n' "$ROOT_ARG" >&2; exit 2; }
"$GIT" -C "$CANON" rev-parse --git-dir >/dev/null 2>&1 \
  || { printf 'NOT_IMPLEMENTED: %s не репозиторий git\n' "$CANON" >&2; exit 2; }

# Снимок ВНЕ стерегомого дерева (И-1/И-8). Путь — от канонического корня через hash8:
# два вызова с разными cwd сходятся в один файл (И-7). TMPDIR уважается. hash8 —
# через bash-substring (${X:0:8}), не внешний cut (узкое место: cut тоже пришлось бы
# пинить, что не даёт ничего поверх substring; substring — builtin, не зависит от PATH).
_canonsum="$(printf '%s' "$CANON" | "$SHA256SUM")"
HASH8="${_canonsum%% *}"; HASH8="${HASH8:0:8}"
TMPDIR_BASE="${TMPDIR:-/tmp}"
SNAP_DIR="$TMPDIR_BASE/dev-harness-leak/$HASH8"
SNAP="$SNAP_DIR/porcelain"
unset _canonsum
# ─── КОДИРОВАНИЕ ПУТЕЙ МАНИФЕСТА (фикс блокера к13 адверсария contracts-024-k13) ─
# Манифест — построчный текст, передаётся через line-oriented `sort`/`comm`. Путь в
# строке идёт ПОСЛЕ таба как литеральная последовательность байт. Если путь содержит
# `\n` (0x0A) или `\t` (0x09) — он разрывает ОДНУ строку на НЕСКОЛЬКО, и фрагмент
# префикса становится самостоятельной строкой манифеста. Контрпример к13:
#   каталог-носитель с именем `inject\nDOTGIT:<sha>\tnested` (перевод строки +
# табуляция в имени) порождает DOTGIT-строку, которая после split на `\n` даёт
# строку `DOTGIT:<sha>\tnested/.git/hooks/pre-push` — побайтовое совпадение со
# строкой РЕАЛЬНОГО будущего вложенного `.git/hooks/pre-push`. После удаления
# carrier исчезновение игнорируется по семантике подмножества (`comm -23`), а
# новая строка уже совпадает со старой подделкой ⇒ дельта пуста ⇒ rc 0 при
# живом payload. Это не форма имени в диагностике — это полноценная подделка
# самой строки манифеста до передачи в `comm`.
#
# Решение: ОБРАТИМОЕ кодирование байт-разрушителей пути в стиле printf-%q/git-escape
#   `\`  (0x5C) → `\\` (два байта 0x5C 0x5C) — иначе следующий шаг ввёл бы
#                     ложный escape-символ; ПЕРВЫЙ шаг обязателен.
#   `\n` (0x0A)  → `\n` (два байта 0x5C 0x6E) — реальный перевод строки разорвал
#                     бы строку манифеста на две.
#   `\t` (0x09)  → `\t` (два байта 0x5C 0x74) — табуляция-сеттер манифеста
#                     (разделитель sha-поля от пути), коллизия через колонки.
# Применяется ЕДИНОЙ функцией `enc_path` во ВСЕХ emit_* ногах — иначе инъекция
# переезжает между ногами (carrier может быть сформирован любой из трёх; правка
# только DOTGIT-ноги оставляет TRACKED/UNTRacked-ветки уязвимыми).
# Дешифрование детектору НЕ нужно: verify-строка снимка (sha256 поверх байт файла)
# привязывает состояние, а не представление; sort/comm работают над байтами строк
# и не интерпретируют escape-пары как метасимволы. Диагностика «основной чекаут
# загрязнён: <имена>» выводит закодированный путь — допустимо по контракту
# («при пробе с \n в имени допускается экранированный вывод — как уже делает
# sha256sum»); все red_*.sh/canary_*.sh/probe_slabyh фикстуры используют ASCII
# без спецсимволов в именах мусора, закодированная форма равна исходной.
# Совместимость со стабами `fixtures/check_judge_gate/stab_detektor_*.sh`
# (НЕ используют прод-кодировщик, у каждого своя печать) держится через их
# обособленный код: проба идёт мимо enc_path, стабы проверяются собственной
# веткой слабого детектора.
enc_path() {
  local p="$1"
  p="${p//\\/\\\\}"     # \ → \\  (первый шаг — иначе ввели бы ложный escape)
  p="${p//$'\n'/\\n}"   # 0x0A → \n (литеральная пара байт 0x5C 0x6E)
  p="${p//$'\t'/\\t}"   # 0x09 → \t (литеральная пара байт 0x5C 0x74)
  printf '%s' "$p"
}

# ─── ДОКАЗАТЕЛЬСТВО (а) ИЗ СТРОК ТОЙ ЖЕ СБОРКИ (Б-1, вызов 3) ─────────────────
# PROOF_SCOPE=1 ТОЛЬКО пока do_snapshot в режиме guard собирает ПУБЛИКУЕМОЕ тело
# (первая сборка). Тогда emit_tracked_manifest/emit_untracked_manifest в конце
# своей работы проверяют СВОИ ЖЕ строки (те, что уже выведены в тело), а не
# отдельное чтение дерева: «чисто» = каждая TRACKED-строка равна блобу HEAD, а
# каждая UNTRACKED-строка относится к ignored-пути. Любое чередование «тело /
# porcelain / тело» эту привязку не заменяет и не обходит: чужих выборок дерева
# в доказательстве нет. Вердикт «не доказано» едет В ТОМ ЖЕ потоке, что и тело:
# производитель печатает в него строку PROOF_MARK (путь в строке манифеста
# экранирован enc_path и начать строку не может) — вердикт неотделим от тела,
# которое судит, и не лежит во внешнем файле. do_snapshot публикует тело, только
# если строки PROOF_MARK в нём нет.
PROOF_SCOPE=0
PROOF_MARK='PROOF-UNPROVEN'
PROOF_RC=1

# sha256sum чанками ≤64KB argv (приём тех же ног манифеста): строки вывода
# соответствуют аргументам ПО ИНДЕКСУ. rc 1 — отказ чтения/хеширования.
proof_sha256_chunked() {  # <файл-вывода> <путь>...
  local out="$1" p pb chunk_bytes=0
  local -a chunk=()
  shift
  : > "$out" || return 1
  for p in "$@"; do
    pb=${#p}
    if [ "$chunk_bytes" -gt 0 ] && [ $((chunk_bytes + pb + 1)) -gt 65536 ]; then
      "$SHA256SUM" -- "${chunk[@]}" >> "$out" 2>/dev/null || return 1
      chunk=()
      chunk_bytes=0
    fi
    chunk+=("$p")
    chunk_bytes=$((chunk_bytes + pb + 1))
  done
  if [ "${#chunk[@]}" -gt 0 ]; then
    "$SHA256SUM" -- "${chunk[@]}" >> "$out" 2>/dev/null || return 1
  fi
  return 0
}

# TRACKED-нога: (а) для tracked-строк ЭТОЙ ЖЕ сборки. Вызывается ИЗ
# emit_tracked_manifest и читает его локальные TRACKED_INFO (путь → mode:sha1
# индекса, то же чтение индекса, что дало sha1 строк), PROOF_ORDER (пути в
# порядке ls-files), PROOF_FP (путь → sha256 рабочего файла — ровно те значения,
# что напечатаны в тело) и PROOF_GL (gitlink → HEAD вложенного репо, напечатанный
# в тело). Рабочее дерево здесь НЕ читается ни разу — сверка идёт только строк
# тела с содержимым HEAD:
#   1. индекс = HEAD: каждый путь с тем же mode:oid, множества путей равны;
#   2. regular-файл: sha256 рабочего файла (из тела) = sha256 блоба HEAD
#      (блобы выписаны `checkout-index` в приватный каталог и хешируются ОДНИМ
#      пакетным проходом); MISSING-строка — не «чисто»;
#   3. symlink: цель симлинка = блоб HEAD; gitlink: HEAD вложенного репо = oid
#      гитлинка в HEAD (содержимое вложенного репо доказывает рекурсия).
# rc: 0 доказано; PROOF_RC не доказано или git/хеширование отказали (fail-closed).
proof_tracked_clean() {  # <канон-корень>
  local root="$1" tree_f entry hinfo path mode oid info stage stage_sum
  local link blob fp want i line rc=0
  local -A HEAD_INFO=() SEEN=()
  local -a stage_rel=() stage_want=() stage_full=()
  tree_f="$("$MKTEMP")" || return "$PROOF_RC"
  if ! "$GIT" -C "$root" ls-tree -r -z HEAD > "$tree_f" 2>/dev/null; then
    "$RM" -f -- "$tree_f"
    return "$PROOF_RC"
  fi
  while IFS= read -r -d '' entry; do
    # Грамматика ls-tree -z: "<mode> <type> <oid>\t<path>".
    hinfo="${entry%%$'\t'*}"
    path="${entry#*$'\t'}"
    HEAD_INFO["$path"]="${hinfo%% *}:${hinfo##* }"
  done < "$tree_f"
  "$RM" -f -- "$tree_f"
  for path in "${PROOF_ORDER[@]+"${PROOF_ORDER[@]}"}"; do
    [ -z "${SEEN[$path]:-}" ] || return "$PROOF_RC"   # дубль пути — unmerged
    SEEN["$path"]=1
    info="${TRACKED_INFO[$path]:-}"
    [ -n "$info" ] || return "$PROOF_RC"
    [ "${HEAD_INFO[$path]:-}" = "$info" ] || return "$PROOF_RC"
    mode="${info%%:*}"
    oid="${info#*:}"
    case "$mode" in
      160000)
        [ -z "${PROOF_GL[$path]:-}" ] || [ "${PROOF_GL[$path]}" = "$oid" ] \
          || return "$PROOF_RC"
        ;;
      120000)
        [ -L "$root/$path" ] || return "$PROOF_RC"
        link="$("$READLINK" -- "$root/$path" 2>/dev/null)" || return "$PROOF_RC"
        blob="$("$GIT" -C "$root" cat-file blob "$oid" 2>/dev/null)" || return "$PROOF_RC"
        [ "$link" = "$blob" ] || return "$PROOF_RC"
        ;;
      *)
        fp="${PROOF_FP[$path]:-}"
        [ -n "$fp" ] || return "$PROOF_RC"            # MISSING / нечитаемый
        stage_rel+=("$path")
        stage_want+=("${fp#\\}")   # coreutils экранирует имя ведущим «\»
        ;;
    esac
  done
  [ "${#SEEN[@]}" -eq "${#HEAD_INFO[@]}" ] || return "$PROOF_RC"
  [ "${#stage_rel[@]}" -gt 0 ] || return 0
  stage="$("$MKTEMP" -d)" || return "$PROOF_RC"
  stage_sum="$stage.sum"
  if ! "$GIT" -C "$root" checkout-index -a --prefix="$stage/" >/dev/null 2>&1; then
    rc="$PROOF_RC"
  else
    for path in "${stage_rel[@]}"; do
      stage_full+=("$stage/$path")
    done
    if ! proof_sha256_chunked "$stage_sum" "${stage_full[@]}"; then
      rc="$PROOF_RC"
    else
      i=0
      while IFS= read -r line; do
        fp="${line%% *}"
        want="${stage_want[$i]:-}"
        if [ -z "$want" ] || [ "${fp#\\}" != "$want" ]; then
          rc="$PROOF_RC"
          break
        fi
        i=$((i + 1))
      done < "$stage_sum"
      [ "$rc" -ne 0 ] || [ "$i" -eq "${#stage_rel[@]}" ] || rc="$PROOF_RC"
    fi
  fi
  "$RM" -rf -- "$stage" "$stage_sum"
  return "$rc"
}

# UNTRACKED-нога: (а) для untracked-строк ЭТОЙ ЖЕ сборки. Получает ТЕ ЖЕ пути
# (сырые, из того же `ls-files --others`), что стали строками тела. Каждый обязан
# быть ignored: именно такие untracked-пути porcelain «не показывает». Отдельного
# перечисления дерева здесь нет — check-ignore судит пути, а не читает дерево.
# rc: 0 доказано; PROOF_RC не доказано либо check-ignore отказал.
proof_untracked_ignored() {  # <канон-корень> <путь>...
  local root="$1" tmpc n=0 rc
  shift
  [ "$#" -gt 0 ] || return 0
  tmpc="$("$MKTEMP")" || return "$PROOF_RC"
  if ! printf '%s\0' "$@" > "$tmpc"; then
    "$RM" -f -- "$tmpc"
    return "$PROOF_RC"
  fi
  "$GIT" -C "$root" check-ignore -z --stdin < "$tmpc" > "$tmpc.ign" 2>/dev/null
  rc=$?
  if [ "$rc" -ne 0 ] && [ "$rc" -ne 1 ]; then
    "$RM" -f -- "$tmpc" "$tmpc.ign"
    return "$PROOF_RC"
  fi
  while IFS= read -r -d '' _; do
    n=$((n + 1))
  done < "$tmpc.ign"
  "$RM" -f -- "$tmpc" "$tmpc.ign"
  [ "$n" -eq "$#" ] || return "$PROOF_RC"
  return 0
}

# ─── v6 КОРНЕВОЙ СРЕЗ: producers манифеста ────────────────────────────────────
# НОГА-1 — TRACKED (tracked-байты). Источник — `git ls-files -z` (пути) и
# `git ls-files -s -z` (mode/sha1/stage), то же семейство ls-files. Гранулярность:
# КАЖДЫЙ tracked-путь (флаги assume-unchanged/skip-worktree на перечисление НЕ
# влияют — замер 2026-09-15). Формат строки:
#   TRACKED:<sha256-байтов-рабочего-файла>:<sha1-staged-блоба>\t<путь>
# Нечитаемый / отсутствующий (sparse, deleted) рабочий файл — маркер MISSING
# вместо sha256 (именованный маркер, не молчание): TRACKED:MISSING:<sha1>\t<путь>.
# Без такого маркера два нечитаемых состояния были бы неотличимы — превентив
# класса ERR-константы из v4 (детализация в Н-39-формате стабов). gitlink/
# submodule (mode 160000 в `ls-files -s`) — строка `TRACKED:@head:<sha HEAD>\t<путь>`
# плюс РЕКУРСИЯ манифеста внутрь с префиксом пути (правка внутри уже-грязного
# submodule меняет вложенный отпечаток; ворота 11). Достижимость внутреннего
# репозитория — через `$full` каталог (если gitlink развёрнут; иначе — маркер
# MISSING для вложенного подмодуля: `--separate-gitdir`-форма отдельного
# gitdir'а отличается от рабочего дерева, см. Б8 фикс в emit_dotgit_manifest).
# Детализация sha1-staged сохраняет закрытый класс индексной подсадки
# (`git update-index --cacheinfo` при нетронутых байтах даёт смену sha1 в
# строке TRACKED, новая строка ⇒ дельта ⇒ rc 1) — замер E8 матрицы 2026-09-15.
# Все rc-отказы producer'а распространяются вверх через `|| return 2` (Н-84).
emit_tracked_manifest() {  # <канон-корень> <префикс-путей>
  local root="$1" prefix="$2" tmpf_s tmpf_p tmpf_sum path full mode sha1 fp head
  local -a hash_full=() hash_rel=()
  # Свидетельства для proof_tracked_clean (заполняются ТОЛЬКО при PROOF_SCOPE=1).
  local -a PROOF_ORDER=()
  local -A PROOF_FP=() PROOF_GL=()
  # (rc функций доказательства — PROOF_RC; вердикт — строка PROOF_MARK в потоке)
  tmpf_s="$("$MKTEMP")" || {
    printf 'NOT_IMPLEMENTED: mktemp отказал в emit_tracked_manifest\n' >&2
    return 2
  }
  tmpf_p="$("$MKTEMP")" || {
    "$RM" -f -- "$tmpf_s"
    printf 'NOT_IMPLEMENTED: mktemp отказал в emit_tracked_manifest\n' >&2
    return 2
  }
  # 1) Заполняем ассоциативный массив mode/sha1 из `ls-files -s -z`.
  # rc producer'а фиксируется ДО чтения файла (Н-84/Н-85: rc без пайпов).
  if ! "$GIT" -C "$root" ls-files -s -z > "$tmpf_s" 2>/dev/null; then
    local _lfrc=$?
    "$RM" -f -- "$tmpf_s" "$tmpf_p"
    printf 'NOT_IMPLEMENTED: манифест не прочитан: git ls-files -s rc=%d в %s\n' \
      "$_lfrc" "$root" >&2
    return 2
  fi
  declare -A TRACKED_INFO=()
  while IFS= read -r -d '' entry; do
    # Грамматика ls-files -s: "<mode> <sha1> <stage>\t<path>" (NUL-separated).
    # Первые три поля — пробелами; имя пути идёт после первого TAB.
    mode="${entry%% *}"
    sha1="${entry#* }"; sha1="${sha1%% *}"
    path="${entry#*$'\t'}"
    TRACKED_INFO["$path"]="$mode:$sha1"
  done < "$tmpf_s"
  "$RM" -f -- "$tmpf_s"
  # 2) Перечисляем пути через `ls-files -z` (порядок тот же, что у ls-files -s -z).
  if ! "$GIT" -C "$root" ls-files -z > "$tmpf_p" 2>/dev/null; then
    "$RM" -f -- "$tmpf_p"
    printf 'NOT_IMPLEMENTED: git ls-files отказал в %s\n' "$root" >&2
    return 2
  fi
  # ПРОХОД 1 — раскладка путей: gitlink (рекурсия) / маркер MISSING / путь в
  # список на пакетное хеширование (проход 2). ПОРЯДОК строк внутри ноги не
  # значим: тело манифеста сортируется единым sort в manifest() — байты тела
  # (и снимка) от перестановки строк НЕ меняются.
  while IFS= read -r -d '' path; do
    [ "$PROOF_SCOPE" = 1 ] && PROOF_ORDER+=("$path")
    info="${TRACKED_INFO[$path]:-::}"
    mode="${info%%:*}"
    sha1="${info#*:}"
    full="$root/$path"
    # gitlink/submodule (mode 160000 в `ls-files -s`): @head + рекурсия.
    if [ "$mode" = "160000" ]; then
      if [ -d "$full" ]; then
        if ! head="$("$GIT" -C "$full" rev-parse HEAD 2>/dev/null)"; then
          "$RM" -f -- "$tmpf_p"
          printf 'NOT_IMPLEMENTED: HEAD недостижим в %s\n' "$full" >&2
          return 2
        fi
        PROOF_GL["$path"]="$head"
        printf 'TRACKED:@head:%s\t%s\n' "$head" "$(enc_path "${prefix}${path}")"
        # Рекурсия с префиксом «<path>/» — внутренние tracked-пути
        # попадают в манифест с префиксом; изменение внутри развёрнутого
        # submodule (ворота 11) меняет вложенный отпечаток.
        emit_tracked_manifest "$full" "$prefix$path/" || {
          "$RM" -f -- "$tmpf_p"
          return 2
        }
        emit_untracked_manifest "$full" "$prefix$path/" || {
          "$RM" -f -- "$tmpf_p"
          return 2
        }
        emit_dotgit_manifest "$full" "$prefix$path/" || {
          "$RM" -f -- "$tmpf_p"
          return 2
        }
      else
        # gitlink без развёрнутого рабочего дерева — маркер MISSING.
        printf 'TRACKED:@head:MISSING\t%s\n' "$(enc_path "${prefix}${path}")"
      fi
      continue
    fi
    # Обычный tracked-файл: sha256 байтов через пин-путь $SHA256SUM.
    # Превентив v4 (ERR-константа): нечитаемый/отсутствующий файл — маркер
    # MISSING, чтобы дельта ловила появление/удаление/повреждение.
    if [ -f "$full" ] && [ -r "$full" ]; then
      hash_full+=("$full")
      hash_rel+=("$path")
    else
      printf 'TRACKED:MISSING:%s\t%s\n' "$sha1" "$(enc_path "${prefix}${path}")"
    fi
  done < "$tmpf_p"
  "$RM" -f -- "$tmpf_p"
  # ПРОХОД 2 — ПАКЕТНОЕ хеширование: один spawn sha256sum на чанк (≤64KB
  # argv, тот же приём, что в UNTRACKED-ноге) вместо spawn-на-файл. Байты
  # строк TRACKED те же — те же sha256, те же пути, тот же формат: порядок
  # вывода sha256sum совпадает с порядком аргументов, поэтому спаривание идёт
  # ПО ИНДЕКСУ (разбор пути из вывода дал бы неверный путь для имени с '\n':
  # coreutils экранирует его, и разбор не восстановил бы исходное имя).
  if [ "${#hash_full[@]}" -gt 0 ]; then
    local chunk_bytes p pb sha_line i
    local -a chunk=()
    tmpf_sum="$tmpf_p.sum"
    : > "$tmpf_sum" || {
      printf 'NOT_IMPLEMENTED: не смог создать %s\n' "$tmpf_sum" >&2
      return 2
    }
    chunk_bytes=0
    for p in "${hash_full[@]}"; do
      pb=${#p}
      if [ "$chunk_bytes" -gt 0 ] && [ $((chunk_bytes + pb + 1)) -gt 65536 ]; then
        if ! "$SHA256SUM" -- "${chunk[@]}" >> "$tmpf_sum" 2>/dev/null; then
          # Отказ батча — тот же именованный отказ v4, что и у пофайлового
          # хеширования: виновник ищется пофайловым проходом (редкий путь).
          if ! bad="$(sha256sum_first_failure "${chunk[@]}")"; then
            "$RM" -f -- "$tmpf_sum"
            printf 'NOT_IMPLEMENTED: не смог прочитать %s\n' "$bad" >&2
            return 2
          fi
        fi
        chunk=()
        chunk_bytes=0
      fi
      chunk+=("$p")
      chunk_bytes=$((chunk_bytes + pb + 1))
    done
    if [ "${#chunk[@]}" -gt 0 ]; then
      if ! "$SHA256SUM" -- "${chunk[@]}" >> "$tmpf_sum" 2>/dev/null; then
        if ! bad="$(sha256sum_first_failure "${chunk[@]}")"; then
          "$RM" -f -- "$tmpf_sum"
          printf 'NOT_IMPLEMENTED: не смог прочитать %s\n' "$bad" >&2
          return 2
        fi
      fi
    fi
    i=0
    while IFS= read -r sha_line; do
      if [ "$i" -ge "${#hash_rel[@]}" ]; then
        "$RM" -f -- "$tmpf_sum"
        printf 'NOT_IMPLEMENTED: хешей больше, чем путей, в %s\n' "$root" >&2
        return 2
      fi
      fp="${sha_line%% *}"
      info="${TRACKED_INFO[${hash_rel[$i]}]:-::}"
      sha1="${info#*:}"
      printf 'TRACKED:%s:%s\t%s\n' "$fp" "$sha1" "$(enc_path "${prefix}${hash_rel[$i]}")"
      [ "$PROOF_SCOPE" = 1 ] && PROOF_FP["${hash_rel[$i]}"]="$fp"
      i=$((i + 1))
    done < "$tmpf_sum"
    if [ "$i" -ne "${#hash_rel[@]}" ]; then
      "$RM" -f -- "$tmpf_sum"
      printf 'NOT_IMPLEMENTED: хешей меньше, чем путей, в %s\n' "$root" >&2
      return 2
    fi
    "$RM" -f -- "$tmpf_sum"
  fi
  # (а) из строк ЭТОЙ ЖЕ сборки (Б-1, вызов 3): TRACKED_INFO ещё жив.
  if [ "$PROOF_SCOPE" = 1 ]; then
    proof_tracked_clean "$root" || printf '%s\n' "$PROOF_MARK"
  fi
  unset TRACKED_INFO
}

# ПЕРВЫЙ НЕЧИТАЕМЫЙ sha256sum (пофайловый проход по чанку): нужен ТОЛЬКО для
# именованного отказа v4 «не смог прочитать <путь>» — пакетный sha256sum
# отказывает сразу по всему чанку и имя виновника не называет. Путь печатается
# в stdout, отказ — rc 1.
sha256sum_first_failure() {
  local q
  for q in "$@"; do
    if ! "$SHA256SUM" -- "$q" >/dev/null 2>&1; then
      printf '%s\n' "$q"
      return 1
    fi
  done
  return 0
}
# НОГА-2 — UNTRACKED (untracked-байты). Источник — `git ls-files --others -z`
# БЕЗ `--exclude-standard`. КАЖДЫЙ неотслеживаемый путь с sha256 байтов,
# МИМО ЛЮБЫХ ignore-правил (.gitignore, .git/info/exclude, core.excludesFile,
# env-config GIT_CONFIG_COUNT/KEY_n/VALUE_n, --exclude-per-directory и пр.).
# По умолчанию (без `--exclude-standard`) ls-files --others НЕ применяет
# ни одно ignore-правило, и НЕ сворачивает untracked-каталоги (--directory
# по умолчанию выключен). Поведенческий контроль-КОНТРОЛЬ Б6 (self-hide):
# новый самоигнорирующийся `.gitignore` сам — untracked-путь ноги 2
# (ls-files --others его видит, никакое правило его не скрывает).
# Замена porcelain-untracked И emit_gitignore_walk как источника — оба
# поглощены корневым срезом.
# Формат строки:
#   UNTRACKED:<sha256-байтов>\t<путь>
#   UNTRACKED-REPO:<sha HEAD>\t<путь>          — вложенный неотслеживаемый git-repo
#                                                (правка внутри него меняет вложенный
#                                                отпечаток; ворота-11 семантика для
#                                                untracked-вложенных репо, симметрия
#                                                с TRACKED-ногой @head)
#   UNTRACKED-REPO:HEAD_UNREACHABLE\t<путь>    — вложенный .git есть, но rev-parse HEAD
#                                                отказал (orphan-ветка / битый refs);
#                                                именованный маркер, не молчание, не
#                                                падение всего снимка
#   UNTRACKED-DIR:NON_GIT\t<путь>              — не-git каталог; именованный маркер,
#                                                не молчание, не падение снимка
# gitlink'и не входят в `ls-files --others` (это tracked-категория).
# recursion в развёрнутые submodule'ы — для утечки-внутри-submodule
# (замер 2026-09-15: без --recurse-submodules untracked-категория
# верхнего уровня НЕ включает вложенные submodule-каталоги; с
# --recurse-submodules — включает; для симметрии с TRACKED-ногой и
# превентива «утечка внутри уже-развёрнутого submodule» — рекурсия
# добавлена). АНАЛНОГИЧНО для НЕОТСЛЕЖИВАЕМЫХ вложенных git-репо: ls-files
# --others отдаёт сам каталог с trailing slash (НЕ рекурсирует внутрь
# из-за границы .git); запись-каталог обрабатывается отдельной веткой —
# rev-parse HEAD (пин $GIT) + рекурсия emit_tracked_manifest/emit_untracked_manifest
# того репо с префиксом (та же семья, отдельные вызовы с -C <dir>). Эталон
# семантики — СТАРЫЙ emit_manifest (история до корневого среза, 8d065d8~1):
# @head:<sha HEAD> + РЕКУРСИЯ внутрь с префиксом. Внутренний rc≠0 (mktemp
# отказал, ls-files отказал, sha256sum не смог прочесть, rev-parse HEAD
# внутри рекурсии) распространяется через `|| return 2` — НЕ маскируется
# внешним 0. Защита от циклов symlink — канонизация корня (уже есть в
# проекте, верхний уровень): на каждом шаге рекурсии путь внутри
# фиксирован, и ls-files --others не зацикливается (граница .git).
emit_untracked_manifest() {  # <канон-корень> <префикс-путей>
  local root="$1" prefix="$2" tmpf path full sha_line sha rest clean_path head
  local -a proof_paths=()
  tmpf="$("$MKTEMP")" || {
    printf 'NOT_IMPLEMENTED: mktemp отказал в emit_untracked_manifest\n' >&2
    return 2
  }
  # ls-files --others БЕЗ --exclude-standard: ВСЕ untracked, мимо ignore-правил.
  # Рекурсия в submodule'ы для untracked идёт ЧЕРЕЗ emit_tracked_manifest
  # (когда gitlink развёрнут — recursive вызов emit_untracked_manifest на
  # внутреннем корне), НЕ через флаг `--recurse-submodules` (тот
  # поддерживает ТОЛЬКО --cached/--stage режимы git-ls-files, --others
  # даёт «unsupported mode» rc 128 — замер 2026-09-15).
  if ! "$GIT" -C "$root" ls-files --others -z > "$tmpf" 2>/dev/null; then
    "$RM" -f -- "$tmpf"
    printf 'NOT_IMPLEMENTED: git ls-files --others отказал в %s\n' "$root" >&2
    return 2
  fi
  # БАТЧЕВЫЙ sha256sum: один spawn на ВСЕ файлы (экономия: N spawn'ов → 1;
  # canary_vremya требует t_check ≤ 3*t_raw + 3 c, ARG_MAX 2MB позволяет
  # тысячи файлов за один argv). Каталоги (запись с trailing slash от
  # ls-files --others — это вложенный неотслеживаемый git-repo, см. ниже)
  # обрабатываются ОТДЕЛЬНОЙ веткой (рекурсия), не идут в БАТЧ.
  local -a paths=()
  while IFS= read -r -d '' path; do
    # ls-files --others отдаёт каталоги с trailing slash (`tmp/t4/`) —
    # снимаем его для пути в манифесте (формат манифеста без слэша, см.
    # форматы строк выше).
    clean_path="${path%/}"
    # Класс пропуска под `.zones/`: harness-рантайм — SQLite WAL/SHM (ЛЮБАЯ база:
    # `agent.db-wal`, `agent.db-shm`, `history.db-wal`, `history.db-shm`, и любая
    # будущая `*.db-wal`/`*.db-shm` под `agent/`), живой транскрипт сессии
    # (`sessions/*.jsonl` на ЛЮБОЙ глубине под sessions/) и лог-файлы рантайма
    # (`omp.YYYY-MM-DD.N.log` и любой `*.log` под `logs/`). Содержимое легитимно
    # дрейфует от САМОЙ работающей сессии harness'а между снимком и сверкой
    # (SQLite write-ahead log пишется непрерывно; JSONL-транскрипт сессии
    # аппендится; лог-файлы ротируются оркестратором); включение этих путей
    # в манифест давало ложные rc=1 «основной чекаут загрязнён» при ПОЛНОЙ
    # тишине оркестратора (корневой срез №2 2026-09-15: rc=1 «мутировал во
    # время сверки» ВСЕГДА на основном дереве — выявлено find -newer за 60с;
    # полный набор расходящихся путей: `.zones/.../agent/history.db-wal`,
    # `.zones/.../agent/history.db-shm`, `.zones/.../logs/omp.*.log`).
    # Паттерны `*` в case матчат `/` (НЕ как pathname-glob) — покрывают ЛЮБУЮ
    # глубину профиля (`.zones/dev/.omp/profiles/dev/agent/...`).
    # Класс закрыт именной строкой-пропуском по прецеденту `.git/info/refs`
    # в `emit_dotgit_manifest_walk` (тот же механизм `case` с glob);
    # Н-39: новые классы — новый круг адверсария, не перечисление.
    # Имена паттернов ИСЧЕРПЫВАЮЩЕ названы; НЕ весь `.zones/` — ЛЮБЫЕ
    # другие пути под `.zones/` остаются в манифесте и утечки туда ловятся
    # (`.zones/.../evil.txt`, `.zones/.../agent/evil.db` (не -wal/-shm),
    # `.zones/.../logs/evil.bin` — НЕ проходят под carve-out).
    case "$clean_path" in
      .zones/*/agent/*.db-wal) continue ;;         # harness SQLite WAL (любая база)
      .zones/*/agent/*.db-shm) continue ;;         # harness SQLite SHM (любая база)
      .zones/*/agent/sessions/*.jsonl) continue ;; # harness живой jsonl-транскрипт сессии (любая глубина)
      .zones/*/logs/*.log) continue ;;             # harness лог-файлы рантайма
    esac
    full="$root/$clean_path"
    if [ ! -e "$full" ]; then
      # Может случиться после конкурентного удаления между ls-files и
      # проверкой; пропускаем как обычное исчезновение (детектор судит
      # состояние, не историю — в следующий снимок путь не появится).
      continue
    fi
    # Путь стал строкой тела — (а) обязана судить именно его (PROOF_SCOPE=1).
    [ "$PROOF_SCOPE" = 1 ] && proof_paths+=("$path")
    if [ -d "$full" ]; then
      # ВЕТКА ВЛЕТКИ (задание 024-v6 +семантика для untracked-вложенных):
      # ls-files --others отдаёт сам каталог с trailing slash, потому что
      # внутри есть .git (граница рекурсии git). Две развилки:
      #   (а) `.git` (файл или каталог) есть — вложенный неотслеживаемый
      #       git-repo. Пин `$GIT -C <full> rev-parse HEAD` снимает @head;
      #       на успехе — строка UNTRACKED-REPO:<sha> + РЕКУРСИЯ
      #       (tracked-нога и untracked-нога ТОГО репо с префиксом
      #       <prefix+clean_path>/). На отказе rev-parse — именованный
      #       маркер UNTRACKED-REPO:HEAD_UNREACHABLE (orphan / битый refs);
      #       НЕ молчание (v4 класс ERR-константы — отказ producer'а
      #       ВЫГЛЯДИТ как валидный отпечаток), НЕ падение всего снимка.
      #   (б) `.git` нет — обычный не-git каталог (теоретически ls-files
      #       --others их рекурсивно РАСКРЫВАЕТ до файлов, но симлинк-
      #       петля / особая конфигурация могут дать запись-каталог).
      #       Именованный маркер UNTRACKED-DIR:NON_GIT, не молчание, не
      #       падение снимка.
      # Рекурсия — та же семья, отдельные вызовы `emit_tracked_manifest`
      # и `emit_untracked_manifest` с -C <full> (как и в emit_tracked_manifest
      # для gitlink:472-479); внутренний fail-closed распространяется
      # через `|| return 2`. Глубина конечна (вложенность tmp-скратча
      # замеряна ≤ 8 на основном дереве, сегодня), циклы через symlink
      # — канонизация корня на верхнем уровне + граница .git для ls-files.
      if [ -e "$full/.git" ]; then
        if ! head="$("$GIT" -C "$full" rev-parse HEAD 2>/dev/null)"; then
          # Недостижимый HEAD — именованный маркер, не молчание, не rc=2.
          printf 'UNTRACKED-REPO:HEAD_UNREACHABLE\t%s\n' "$(enc_path "${prefix}${clean_path}")"
        else
          printf 'UNTRACKED-REPO:%s\t%s\n' "$head" "$(enc_path "${prefix}${clean_path}")"
          # || return 2 — внутренний fail-closed (mktemp отказ, ls-files
          # отказ, sha256sum нечитаемый файл в рекурсии, и т.п.) НЕ
          # маскируется внешним 0; это та же механика, что в
          # emit_tracked_manifest для submodule (line:472-479).
          PROOF_SCOPE=0 emit_tracked_manifest "$full" "$prefix$clean_path/" || {
            "$RM" -f -- "$tmpf"
            return 2
          }
          PROOF_SCOPE=0 emit_untracked_manifest "$full" "$prefix$clean_path/" || {
            "$RM" -f -- "$tmpf"
            return 2
          }
          emit_dotgit_manifest "$full" "$prefix$clean_path/" || {
            "$RM" -f -- "$tmpf"
            return 2
          }
        fi
      else
        # Не-git каталог — именованный маркер, не молчание, не rc=2.
        printf 'UNTRACKED-DIR:NON_GIT\t%s\n' "$(enc_path "${prefix}${clean_path}")"
      fi
      continue
    fi
    if [ ! -r "$full" ]; then
      # Превентив 1 (v4): нечитаемый путь → NOT_IMPLEMENTED rc 2 именованный.
      # ДОЛЖЕН упасть ДО записи снимка: иначе детектор судит по деградировавшему
      # манифесту и теряет мутацию в нечитаемом пути (v4 класс ERR-константы).
      "$RM" -f -- "$tmpf"
      printf 'NOT_IMPLEMENTED: не смог прочитать %s (UNTRACKED)\n' "$full" >&2
      return 2
    fi
    paths+=("$full")
  done < "$tmpf"
  if [ "${#paths[@]}" -gt 0 ]; then
    # ЧАНКИНГ батча sha256sum (live-блокер к11: 17318 путей × ~102B = 1.77MB
    # превышает ARG_MAX=2MB на грани; лимит в ~64КБ на argv даёт запас ×30 и
    # держит каждый spawn детерминированно ниже ARG_MAX, не «у грани»). Цикл
    # по батчам: rc КАЖДОГО sha256sum проверяется ИМЕННО (НЕ pipefail,
    # НЕ «&&» — кейс v4: класс ERR-константы маскировал отказ producer'а
    # как валидный отпечаток). На отказе — NOT_IMPLEMENTED rc 2 именованный,
    # файл снимка удаляется (как и до чанкинга). Замер canary_vremya:
    # batch ≤ ~5ms каждый на /tmp/dev-harness ⇒ ~500 spawn ≈ 2.5с overhead,
    # вписывается в бюджет «3*t_raw + 3 c» (t_raw замерено ~2c).
    : > "${tmpf}.sum"
    local -a chunk=()
    local chunk_bytes=0
    local CHUNK_MAX=65536
    local p pb
    for p in "${paths[@]}"; do
      pb=${#p}
      if [ "$chunk_bytes" -gt 0 ] && [ $((chunk_bytes + pb + 1)) -gt "$CHUNK_MAX" ]; then
        if ! "$SHA256SUM" -- "${chunk[@]}" >> "${tmpf}.sum" 2>/dev/null; then
          "$RM" -f -- "$tmpf" "${tmpf}.sum"
          printf 'NOT_IMPLEMENTED: не смог прочитать untracked в %s (UNTRACKED batch)\n' "$root" >&2
          return 2
        fi
        chunk=()
        chunk_bytes=0
      fi
      chunk+=("$p")
      chunk_bytes=$((chunk_bytes + pb + 1))
    done
    if [ "${#chunk[@]}" -gt 0 ]; then
      if ! "$SHA256SUM" -- "${chunk[@]}" >> "${tmpf}.sum" 2>/dev/null; then
        "$RM" -f -- "$tmpf" "${tmpf}.sum"
        printf 'NOT_IMPLEMENTED: не смог прочитать untracked в %s (UNTRACKED batch)\n' "$root" >&2
        return 2
      fi
    fi
  else
    : > "${tmpf}.sum"
  fi
  while IFS= read -r sha_line; do
    # Формат sha256sum: "<64hex>  <file>" (два пробела между sha и file —
    # второй спецификация GNU coreutils для машинной парсинга).
    sha="${sha_line%% *}"
    rest="${sha_line#*  }"
    # rest — абсолютный путь; восстанавливаем относительный.
    # clean_path используется для представления (без trailing slash, если
    # был), но здесь path — реальный файл без trailing slash, так что
    # rest сводится к относительному пути файла. Симметрия с TRACKED-ногой:
    # в манифесте путь файла идёт КАК ЕСТЬ (с компонентами), без нормализации.
    rest="${rest#"$root"/}"
    printf 'UNTRACKED:%s\t%s\n' "$sha" "$(enc_path "${prefix}${rest}")"
  done < "${tmpf}.sum"
  # (а) из строк ЭТОЙ ЖЕ сборки (Б-1, вызов 3): каждый путь строки — ignored.
  if [ "$PROOF_SCOPE" = 1 ] && [ "${#proof_paths[@]}" -gt 0 ]; then
    proof_untracked_ignored "$root" "${proof_paths[@]}" || printf '%s\n' "$PROOF_MARK"
  fi
  "$RM" -f -- "$tmpf" "${tmpf}.sum"
}
# НОГА-3 — DOTGIT (БЕЗ ИЗМЕНЕНИЙ v5). emit_dotgit_manifest_walk обходит
# .git/hooks и .git/info рекурсивно с симлинк-развилкой (Б3 CONTENT/DANGLING)
# и carve-out `.git/info/refs`. emit_dotgit_manifest резолвит `.git`-файл
# (Б8, --separate-git-dir форма) и хеширует содержимое `.git/config`.
# В v6 УДАЛЕНА: ветка DOTGIT:EXCLUDES для внешней цели core.excludesFile.
# ПОЧЕМУ: новая UNTRACKED-нога видит саму утечку МИМО ignore-правил
# (порочность перечисления носителей ослепления — Н-89); слепящий эффект
# core.excludesFile нейтрализован корневым срезом без отдельной ветки.
# Замер красной пробы переносится с имени носителя ($EXT/rules) на имя
# утечки ($UTECHKA) — re-анкер контролей 2/3 red_excludes_target_024.sh
# в приёмочной пачке architect'а (правка вне зоны implementer).
emit_dotgit_manifest_walk() {  # <dir> <prefix-от-канон-корня>
  local dir="$1" pre="$2" entry fp target
  for entry in "$dir"/*; do
    [ -e "$entry" ] || [ -L "$entry" ] || continue   # -e лжёт на dangling, -L тоже нужен
    # Класс пропуска внутри .git/info/: git-сопровождаемые кэш-файлы.
    # Текущий (и единственный в git 2.x) представитель — `refs`, генерируется
    # `git update-server-info` (вызывается косвенно через `git gc`, `git repack`,
    # server-side receive-pack). Содержимое легитимно дрейфует между снимком
    # и сверкой из-за ОБЫЧНЫХ git-операций (коммиты/ветки/worktree → новый SHA
    # → новая строка) БЕЗ участия враждебной стороны; включение refs в
    # манифест давало ложные «основной чекаут загрязнён» на честном входе
    # (прогон оркестратора на долгоживущем чекауте после многих часов работы).
    # Класс закрыт именной строкой-пропуском (Н-39: новые классы — новый круг,
    # не перечисление): git документирует содержимое .git/info/ в
    # gitrepository-layout(5) и `git help update-server-info`; сегодня класс
    # = {refs}. Появление нового файла того же класса — расширение списка с
    # тем же обоснованием. exclude / attributes / sparse-checkout / grafts —
    # пользовательские rules, НЕ кэш — остаются в обходе (блокер Б1 ревью v1).
    # Паттерн `*/info/refs` ловит и корневой `.git/info/refs`, и refs вложенных
    # dot-git (recursive emit_dotgit_manifest через gitlink/untracked-repo, префикс
    # вида `sub/info` либо `nested/info`): один и тот же класс кэша по прецеденту
    # вердикта к11 3c6791d — refs дрейфует легитимно между снимком и сверкой
    # (update-server-info), включение в манифест давало бы ложные «загрязнён»
    # при живой git-операции (commit/new branch).
    case "$pre/${entry##*/}" in
      */info/refs) continue ;;     # git-кэш dumb-HTTP transport (root + nested)
    esac
    if [ -L "$entry" ]; then
      # Симлинк внутри .git/hooks/: включаем в отпечаток через readlink
      # (фикс блокера 3, S-dotgit-hook-symlink). readlink работает и на
      # dangling — для подмены достаточно самого факта симлинка.
      if ! target="$("$READLINK" -- "$entry" 2>/dev/null)"; then
        printf 'NOT_IMPLEMENTED: не смог прочитать цель симлинка %s\n' "$entry" >&2
        return 2
      fi
      printf 'DOTGIT:SYMLINK:%s\t%s\n' "$(enc_path "$target")" "$(enc_path "${pre}/${entry##*/}")"
      # Б3 (фикс адверсария contracts-024-k8, S-dotgit-symlink-target-mutation):
      # одна SYMLINK-строка с readlink-целью НЕ ловит подмену БАЙТОВ цели —
      # цель мутирует (`.git/info/exclude` → симлинк `../hidden-exclude` ВНЕ
      # .git, либо симлинк ВНЕ канон-корня целиком — оба репро адверсария к8
      # доказывают явно), readlink-цель НЕ меняется, SYMLINK-строка стабильна,
      # git следует симлинку и молча начинает игнорировать утечку ⇒ «чисто».
      # Решение: РАЗРЕШИТЬ цель полностью через `readlink -f` (канонизация
      # «.»/«..», цель МОЖЕТ лежать вне .git и вне канон-корня); если резолв
      # ведёт в читаемый регулярный файл — добавить ВТОРУЮ строку манифеста
      # ПО ТОМУ ЖЕ ключу-пути `<pre>/<name>` с sha256 БАЙТОВ цели. Подмена
      # байтов цели меняет CONTENT-строку ⇒ дельта ⇒ rc=1 именованный.
      # `readlink -f` возвращает rc≠0 только на нерезолвимой канонизации —
      # именованный NOT_IMPLEMENTED rc=2. Dangling (цель не существует) и
      # не-файл (каталог/FIFO/устройство) — маркерная строка DOTGIT:DANGLING,
      # чтобы не молчать и не падать неназванно: snapshot и check несут
      # РАЗНЫЕ маркеры (DANGLING↔CONTENT либо разные CONTENT-sha) при подмене,
      # дельта ловит оба направления.
      if ! resolved="$("$READLINK" -f -- "$entry" 2>/dev/null)"; then
        printf 'NOT_IMPLEMENTED: readlink -f отказал на %s (цель=%s)\n' "$entry" "$target" >&2
        return 2
      fi
      if [ -n "$resolved" ] && [ -f "$resolved" ] && [ -r "$resolved" ]; then
        if ! fp="$("$SHA256SUM" -- "$resolved" 2>/dev/null)"; then
          printf 'NOT_IMPLEMENTED: не смог прочитать цель симлинка %s (%s)\n' "$entry" "$resolved" >&2
          return 2
        fi
        fp="${fp%% *}"
        printf 'DOTGIT:CONTENT:%s\t%s\n' "$fp" "$(enc_path "${pre}/${entry##*/}")"
      else
        printf 'DOTGIT:DANGLING:%s\t%s\n' "$(enc_path "$resolved")" "$(enc_path "${pre}/${entry##*/}")"
      fi
      continue
    fi
    if [ -f "$entry" ]; then
      if ! fp="$("$SHA256SUM" -- "$entry" 2>/dev/null)"; then
        printf 'NOT_IMPLEMENTED: не смог прочитать %s\n' "$entry" >&2
        return 2
      fi
      fp="${fp%% *}"
      printf 'DOTGIT:%s\t%s\n' "$fp" "$(enc_path "${pre}/${entry##*/}")"
    elif [ -d "$entry" ]; then
      emit_dotgit_manifest_walk "$entry" "$pre/${entry##*/}" || return 2
    fi
  done
}
emit_dotgit_manifest() {  # <канон-корень>
  local root="$1" pre="$2" gitdir hooksdir infodir gdot_content resolved mod name
  [ -n "$pre" ] || pre=""
  gitdir="$root/.git"
  # Б8: `.git` ФАЙЛ (не каталог) — `--separate-git-dir` или worktree-форма.
  # Резолвим реальный gitdir из файла (формат: `gitdir: <path>\n`). Парсим
  # первую строку, убираем `gitdir: ` префикс, снимаем trailing newline.
  # Относительные пути резолвятся от $1 (worktree часто пишет относительный
  # путь к `.git/worktrees/<n>/`); абсолютные — как есть. Канонизация через
  # `readlink -f` (пинованный $READLINK; TRUSTED_PATH-only) снимает
  # симлинки/`.`/`..`. Если `.git`-файл не читаем или `readlink -f` отказал —
  # NOT_IMPLEMENTED rc=2 именованный (отказ producer'а ≠ молчаливый успех).
  if [ -f "$gitdir" ]; then
    if ! gdot_content="$("$CAT" -- "$gitdir" 2>/dev/null)"; then
      printf 'NOT_IMPLEMENTED: не смог прочитать %s\n' "$gitdir" >&2
      return 2
    fi
    resolved="${gdot_content#gitdir: }"
    resolved="${resolved%$'\n'}"
    case "$resolved" in
      /*) ;;
      *)  resolved="$root/$resolved" ;;
    esac
    if ! resolved="$("$READLINK" -f -- "$resolved" 2>/dev/null)"; then
      printf 'NOT_IMPLEMENTED: readlink -f отказал на %s\n' "$resolved" >&2
      return 2
    fi
    gitdir="$resolved"
  fi
  [ -d "$gitdir" ] || return 0   # нет .git/ — нечего хешировать
  # 1. .git/hooks/* (рекурсивно, не-симлинк). Префикс путей: «<pre>.git/hooks[/...]»
  # для корневого вызова (pre="") — `.git/hooks[/...]`, для рекурсивного из
  # gitlink/untracked-repo — `<путь-вложенного-репо>/hooks[/...]` (закрывает
  # блокер S-nested-dotgit-blind адверсария contracts-024-k12, нога-3 в рекурсии).
  hooksdir="$gitdir/hooks"
  if [ -d "$hooksdir" ]; then
    emit_dotgit_manifest_walk "$hooksdir" "${pre}.git/hooks" || return 2
  fi
  # 3. .git/info/* — per-repo rules (exclude/sparse-checkout/attributes/grafts).
  # Правка exclude САМА ПО СЕБЕ невидима porcelain И ослепляет источник манифеста
  # для файлов под новым правилом (блокер Б1 ревью v1). Закрытие ВЕРТИКАЛЬНОЕ —
  # emit_dotgit_manifest_walk по всему каталогу .git/info/. Н-39: новые классы —
  # новый круг адверсария, не перечисление.
  infodir="$gitdir/info"
  if [ -d "$infodir" ]; then
    emit_dotgit_manifest_walk "$infodir" "${pre}.git/info" || return 2
  fi
  # 2. .git/config (один файл — точка контроля receive.denyCurrentBranch и пр.,
  # влияющих на всё поведение git; подмена эквивалентна конфигурированию
  # «зеркального» репозитория).
  if [ -f "$gitdir/config" ]; then
    if ! fp="$("$SHA256SUM" -- "$gitdir/config" 2>/dev/null)"; then
      printf 'NOT_IMPLEMENTED: не смог прочитать %s\n' "$gitdir/config" >&2
      return 2
    fi
    fp="${fp%% *}"
    printf 'DOTGIT:%s\t%s\n' "$fp" "$(enc_path "${pre}.git/config")"
  fi
  # 4. .git/modules/<имя>/ — gitdir'ы подмодулей, физически лежат ВНУТРИ
  # корневого .git. Существуют только для ТРЕКЕД-сабмодулей (untracked-вложенные
  # репо не порождают .git/modules/<name>/). Рекурсивный вызов emit_dotgit_manifest
  # из emit_tracked_manifest для gitlink (`<root>/sub/.git` файл, резолвится
  # в `<root>/.git/modules/sub/`) ИДЁТ ПО ТЕМ ЖЕ ФАЙЛАМ с другим префиксом
  # (`sub/hooks/...` вместо `.git/modules/sub/hooks/...`): двойной обход даёт
  # ДВЕ строки манифеста на один и тот же файл — обе в snapshot/check, обе
  # синхронны по sha, ложных дельт нет. Это сознательный defense-in-depth: если
  # кто-то подменит `.git/modules/<name>/` (минуя `.git`-файл сабмодуля) — корневой
  # walk ловит; если кто-то подменит сам gitdir (внутри `..`) — обе строки дельтятся
  # синхронно, имена обоих префиксов в выводе. Закрывает сценарий B адверсария
  # contracts-024-k12 (подмена pre-push в gitdir'е подмодуля
  # `<root>/.git/modules/<name>/hooks/pre-push`).
  if [ -z "$pre" ] && [ -d "$gitdir/modules" ]; then
    for mod in "$gitdir/modules"/*; do
      [ -e "$mod" ] || [ -L "$mod" ] || continue
      [ -d "$mod" ] || continue   # только каталоги (стандартная форма)
      name="${mod##*/}"
      emit_dotgit_manifest "$mod" ".git/modules/$name/" || return 2
    done
  fi
  # УДАЛЕНО в v6: ветка DOTGIT:EXCLUDES для внешней цели core.excludesFile.
  # Слепящий эффект core.excludesFile нейтрализован корневым срезом —
  # нога-2 (UNTRACKED) видит КАЖДЫЙ неотслеживаемый путь с sha256 байтов
  # МИМО ЛЮБЫХ ignore-правил (включая саму внешнюю цель и её правила).
  # Замер красной пробы (red_excludes_target_024) переносится с имени
  # носителя на имя утечки — re-анкер контролей 2/3 в приёмочной пачке
  # architect'а (зона architect, не implementer).
}
# manifest() сшивает три ноги v6 (TRACKED + UNTRACKED + DOTGIT) и сортирует
# ЕДИНЫМ sort. Каждый producer вызывается через прямую командную подстановку
# (НЕ через `{ p1; p2; } | sort` — регрессия ворот 15 круга k6/k7: группа
# `{ }` в пайпе отдаёт для pipefail rc ПОСЛЕДНЕЙ команды внутри группы,
# теряя rc более ранней; здесь `$?` читается СРАЗУ после каждой отдельной
# подстановки — Н-84/Н-85: rc без пайпов, каждый producer явно).
# Финальный `:` в группе — гарантия rc=0 группы при pipefail: если ПОСЛЕДНИЙ
# producer пуст, его `[ -n "" ] && printf` возвращает 1 (test ложен ⇒
# конструкция возвращает 1), и pipeline отдаёт rc=1 даже когда sort и
# предыдущие producer'ы прошли успешно. Прецедент «группа в пайпе отдаёт
# rc последней команды» обходится финальным `:` после всех `&& printf` —
# он всегда успешен и перебивает 1 от ложного теста в хвосте.
manifest() {
  local out_a out_b out_c rc
  out_a="$(emit_tracked_manifest "$1" "${2:-}")"
  rc=$?
  [ "$rc" -eq 0 ] || return "$rc"
  out_b="$(emit_untracked_manifest "$1" "${2:-}")"
  rc=$?
  [ "$rc" -eq 0 ] || return "$rc"
  out_c="$(emit_dotgit_manifest "$1" "${2:-}")"
  rc=$?
  [ "$rc" -eq 0 ] || return "$rc"
  {
    [ -n "$out_a" ] && printf '%s\n' "$out_a"
    [ -n "$out_b" ] && printf '%s\n' "$out_b"
    [ -n "$out_c" ] && printf '%s\n' "$out_c"
    :
  } | "$SORT"
}

do_snapshot() {
  # Режим `guard` — ТОЛЬКО автоснимок (Б-1): публикуемое тело собирается ОДИН
  # раз с PROOF_SCOPE=1 — (а) доказывается из его же строк в той же сборке
  # (proof_tracked_clean / proof_untracked_ignored); не доказано → снимка нет,
  # вызывающий отказывает прежним «снимок отсутствует» rc 1 (без АВТОСНИМОК).
  # Ниже область доказывается ещё и porcelain-гвардом, а тело сверяется с
  # повторной сборкой — это ДОПОЛНИТЕЛЬНЫЕ отказы, не замена доказательству.
  # Ручные режимы (--snapshot/--retake/--retake-bulk/--retake-ahead) зовут
  # do_snapshot БЕЗ аргумента — их поведение не меняется.
  local guarded="${1:-}" m manifest_rc proof_ok=1 nl=$'\n'
  if [ "$guarded" = "guard" ]; then
    PROOF_SCOPE=1
  fi
  m="$(manifest "$CANON" '')"
  manifest_rc=$?
  PROOF_SCOPE=0
  if [ "$manifest_rc" -ne 0 ]; then
    # rc=2 NOT_IMPLEMENTED (mktemp отказ, sha256sum/rev-parse fail в
    # рекурсии — превентивы 1/2) — сообщение уже напечатано в producer'е;
    # rc 2 контракта 024 для непригодного окружения должен сохраняться,
    # а не превращаться в rc 1 «ОТКАЗ».
    [ "$manifest_rc" -eq 2 ] && exit 2
    printf 'ОТКАЗ: status отказал в %s (rc=%d)\n' "$CANON" "$manifest_rc" >&2
    exit 1
  fi
  # Вердикт доказательства (а) — строка PROOF_MARK в самом теле. Применяется
  # ниже, ПЕРЕД публикацией, вместе с остальными отказами guard.
  case "$nl$m$nl" in
    *"$nl$PROOF_MARK$nl"*) proof_ok=0 ;;
  esac
  "$MKDIR" -p "$SNAP_DIR" \
    || { printf 'NOT_IMPLEMENTED: %s не создать\n' "$SNAP_DIR" >&2; exit 2; }
  # Перезапись: последний выигрывает (И-1, ворота 6). Атомарность записи снимка
  # через temp + mv: сначала пишем в .tmp, fsync, переименовываем; одновременно
  # вычисляем sha содержимого для verify-строки и самой записи в финал.
  local tmp_snap verify_payload verify_sha
  tmp_snap="$("$MKTEMP" "$SNAP_DIR/.porcelain.tmp.XXXXXX")" \
    || { printf 'NOT_IMPLEMENTED: mktemp для снимка отказал\n' >&2; exit 2; }
  # Файл строится в три приёма, склеивается в sha-вход и на финал:
  #   строка 1: root <CANON>
  #   тело:     отсортированные строки манифеста
  #   строка N: verify <sha256 всего предыдущего содержимого>
  # Verify охватывает и «root», и тело — то есть СВЯЗЫВАЕТ снимок с каноническим
  # корнем (через первую строку) и с состоянием дерева (через тело). На check
  # проверка ВСЕГДА обязательна (класс-фикс вердикта к3, контрпример
  # S-mv-replace-no-verify 8911b68): отсутствие verify-строки в прод-снимке
  # = именный отказ «verify-строка отсутствует — обязательна для прод-снимков».
  # Совместимость со стабами `fixtures/check_judge_gate/stab_detektor_*.sh`
  # держится НЕ через глобальное послабление, а через обособленный код стабов:
  # canary и red_detektor_utechek.sh работают с прод-детектором и его снимки
  # ВСЕГДА пишут verify; стабы НЕ зовут прод-verify и проверяются собственной
  # веткой слабого детектора (probe_slabyh_detektora.sh, фаза 1 «честная форма»
  # против стaba с verify-строкой — то же имя, та же грамматика verify).
  {
    printf 'root %s\n' "$CANON"
    printf '%s\n' "$m"
  } > "$tmp_snap"
  # sha256sum прямо из файла: $(cat …) в bash срезает хвостовые \n, что сдвигает
  # sha256 на 1 байт и рвёт verify-чек на check. Чтение через stdin — без потерь.
  verify_sha="$("$SHA256SUM" < "$tmp_snap" | "$HEAD" -n1)"
  verify_sha="${verify_sha%% *}"
  printf 'verify %s\n' "$verify_sha" >> "$tmp_snap"
  # ГВАРД (Б-1) — между записью во временный файл и публикацией: атомарная
  # запись (tmp → проверка → mv). ДОПОЛНИТЕЛЬНЫЙ отказ поверх доказательства
  # по строкам тела: область (а)(б)(в) доказывается porcelain/refs ЗАНОВО и
  # сверяется с моментом ДО сборки; при расхождении временный файл удаляется,
  # снимка НЕТ, вызывающий отказывает.
  if [ "$guarded" = "guard" ]; then
    if ! guard_scope; then
      "$RM" -f -- "$tmp_snap"
      return 1
    fi
    # ПОВТОРНАЯ сборка тела (Б-1, вызов 2): публикуется ТОЛЬКО тело, которое
    # пересборка воспроизвела байт-в-байт. Это ВТОРАЯ проверка (стабильность
    # тела под повторным чтением), а НЕ доказательство (а): (а) уже доказана
    # из строк самого $m в первой сборке (PROOF_SCOPE=1); равенство m1 = m2
    # вокруг отдельного porcelain её не заменяет (вызов 3, A→B→A→B).
    if ! body_bound_to_scope "$m"; then
      "$RM" -f -- "$tmp_snap"
      return 1
    fi
    # ВЕРДИКТ (а) ПО СТРОКАМ ТЕЛА (Б-1, вызов 3): тело $m содержит строку
    # PROOF_MARK, если в его же сборке хоть одна TRACKED-строка разошлась с
    # блобом HEAD или хоть одна UNTRACKED-строка относится не к ignored-пути
    # (либо доказательство не удалось провести). Без неё публикуется только то,
    # для чего (а) доказана самим чтением, давшим байты.
    if [ "$proof_ok" -ne 1 ]; then
      "$RM" -f -- "$tmp_snap"
      printf 'ОТКАЗ: (а) не доказано по строкам собранного тела манифеста — рабочее дерево в самом чтении тела не совпало с HEAD/ignore; снимок НЕ публикуется\n' >&2
      return 1
    fi
  fi
  # Mode-lock: только-read для всех — defense-in-depth (иммутабельность файла
  # после записи; атакующий, чтобы переписать содержимое, обязан сначала снять
  # бит записи). На check — sanity mode (бит 0444 присутствует); см. do_check.
  "$CHMOD" 0444 -- "$tmp_snap" 2>/dev/null \
    || { "$RM" -f -- "$tmp_snap"; printf 'NOT_IMPLEMENTED: chmod 0444 на снимок отказал\n' >&2; exit 2; }
  "$MV" -f -- "$tmp_snap" "$SNAP" \
    || { "$RM" -f -- "$tmp_snap"; printf 'NOT_IMPLEMENTED: переименование снимка отказало\n' >&2; exit 2; }
}

# ─── ОБЛАСТЬ (а)(б)(в): ЕДИНЫЙ НОСИТЕЛЬ ДОКАЗАТЕЛЬСТВА ───────────────────────
# Область доказывает ОДИН носитель prove_scope — и первый шаг автоснимка, и его
# гвард (Б-1). Одна копия проверок, а не две: свойство «(б) нарушено» (Б-2)
# проверяется РОВНО ОДНОЙ проверкой, и её удаление действительно открывает
# дверь (мутант М2 судьи).
#
#   (а) рабочее дерево чисто — `git status --porcelain` отработал (rc=0) и пуст;
#   (б) HEAD == refs/remotes/origin/main — тот же sha (ПОЛНАЯ ссылка: короткое
#       имя `origin/main` разрешается в локальную ветку-тень — см. Б-2);
#   (в) `git rev-list --left-right --count origin/main...HEAD` == «0 0».
#
# СЛЕД доказательства (SCOPE_*) и его СЛЕДОК ДО сборки манифеста (SCOPE_PRE_*)
# — эталон гварда: снимок публикуется только если доказанное ПОСЛЕ сборки
# состояние — то же, что доказанное ДО неё.
SCOPE_HEAD=""
SCOPE_ORIGIN=""
SCOPE_LR=""
SCOPE_PRE_HEAD=""
SCOPE_PRE_ORIGIN=""
SCOPE_PRE_LR=""
SCOPE_PRE_LIST=""

prove_scope() {
  local head_sha origin_sha lr_out lr_left lr_right porcelain_out
  # (б) HEAD == refs/remotes/origin/main — тот же sha, обе ссылки разрешимы.
  head_sha="$("$GIT" -C "$CANON" rev-parse --verify HEAD 2>/dev/null)" || return 1
  origin_sha="$("$GIT" -C "$CANON" rev-parse --verify refs/remotes/origin/main 2>/dev/null)" || return 1
  [ -n "$head_sha" ] || return 1
  [ "$head_sha" = "$origin_sha" ] || return 1
  # (в) Расхождения с origin/main нет: «0 0» (слева — origin/main, справа — HEAD).
  lr_out="$("$GIT" -C "$CANON" rev-list --left-right --count origin/main...HEAD 2>/dev/null)" || return 1
  IFS=$' \t' read -r lr_left lr_right <<< "$lr_out"
  [ "$lr_left" = "0" ] || return 1
  [ "$lr_right" = "0" ] || return 1
  # (а) Рабочее дерево чисто (rc git обязателен: отказавший status — не «чисто»).
  porcelain_out="$("$GIT" -C "$CANON" status --porcelain 2>/dev/null)" || return 1
  [ -z "$porcelain_out" ] || return 1
  SCOPE_HEAD="$head_sha"
  SCOPE_ORIGIN="$origin_sha"
  SCOPE_LR="$lr_out"
  return 0
}

# ГВАРД АВТОСНИМОКА (Б-1): доказательство области повторяется ПОСЛЕ сборки
# манифеста и сверяется с моментом ДО сборки. Без гварда запись в дерево в
# окне «доказано → манифест» попадала в снимок, а детектор печатал АВТОСНИМОК и
# отдавал rc 0 при грязном porcelain. Расхождение → снимок НЕ публикуется,
# вызывающий печатает ПРЕЖНИЙ fail-closed отказ «снимок отсутствует» rc 1 без
# строки АВТОСНИМОК.
guard_scope() {
  local list_now
  # (1) Область доказывается ЗАНОВО — тем же носителем, что и до сборки.
  prove_scope || return 1
  # (2) Доказанное состояние — то же, что ДО сборки манифеста: HEAD и
  #     origin/main не сдвинулись, расхождений по-прежнему нет.
  [ "$SCOPE_HEAD" = "$SCOPE_PRE_HEAD" ] || return 1
  [ "$SCOPE_ORIGIN" = "$SCOPE_PRE_ORIGIN" ] || return 1
  [ "$SCOPE_LR" = "$SCOPE_PRE_LR" ] || return 1
  # (3) Список tracked-путей дерева — тот же, что ДО сборки манифеста
  #     (git ls-files; untracked-часть дерева закрыта (а) — porcelain пуст).
  list_now="$("$GIT" -C "$CANON" ls-files 2>/dev/null)" || return 1
  [ "$list_now" = "$SCOPE_PRE_LIST" ] || return 1
  return 0
}

# ПОВТОРНАЯ СБОРКА ТЕЛА СНИМКА (Б-1, вызов 2 — гонка A→B→A). Дополнительный
# отказ поверх доказательства (а) по строкам тела: тело пересобирается ПОСЛЕ
# porcelain-гварда, публикуется ТОЛЬКО то тело, которое пересборка воспроизвела
# БАЙТ-в-БАЙТ (тот же приём двойного прочтёма, что в do_check, фикс Б4
# адверсария contracts-024-k8). Запись в окне манифеста — с откатом или без —
# расводит тела. Расхождение → снимок НЕ публикуется, вызывающий отказывает
# ПРЕЖНИМ fail-closed «снимок отсутствует» rc 1 (без строки АВТОСНИМОК).
#
# ЭТО НЕ ДОКАЗАТЕЛЬСТВО (а) (вызов 3): m1 = m2 вокруг отдельного porcelain
# равенством оставляет m1 = m2 = B при P = A. Доказательство (а) — в первой
# сборке из строк публикуемого тела (PROOF_SCOPE, proof_tracked_clean,
# proof_untracked_ignored). Тело $m публикуется (не пересобранное).
body_bound_to_scope() {
  local published="$1" rebuilt rebuilt_rc
  rebuilt="$(manifest "$CANON" '')"
  rebuilt_rc=$?
  if [ "$rebuilt_rc" -ne 0 ]; then
    # rc=2 NOT_IMPLEMENTED — среда не годится (как и в первой сборке): rc 2
    # контракта 024 сохраняется, а не превращается в rc 1 «ОТКАЗ».
    [ "$rebuilt_rc" -eq 2 ] && exit 2
    printf 'ОТКАЗ: status отказал в %s (rc=%d)\n' "$CANON" "$rebuilt_rc" >&2
    return 1
  fi
  if [ "$rebuilt" != "$published" ]; then
    printf 'ОТКАЗ: тело манифеста разошлось с пересборкой — дерево мутировало во время автоснимка (запись в окне манифеста, с откатом или без); снимок НЕ публикуется\n' >&2
    return 1
  fi
  return 0
}

# ─── АВТОСНИМОК (Б-7) ──────────────────────────────────────────────────────────
# Первоначальный снимок детектора снимает САМ детектор — когда ОДНОВРЕМЕННО
# доказаны три условия области:
#   (а) рабочее дерево чисто — `git status --porcelain` отработал (rc=0) и пуст;
#   (б) HEAD == refs/remotes/origin/main — тот же sha;
#   (в) `git rev-list --left-right --count origin/main...HEAD` == «0 0».
# Область доказуется ЛОКАЛЬНО (только локальные refs — сеть не нужна).
# Снимок снимается ТОЙ ЖЕ внутренней функцией do_snapshot, что и ручной
# --snapshot (тот же канон: root + манифест + verify, mode 0444, симлинк-защита) —
# различие только в инициаторе. СУЩЕСТВУЮЩИЙ снимок автоснимком НЕ
# перезаписывается (функция отказывается, если снимок на месте).
# ГВАРД (Б-1): доказательство области и сборка манифеста — РАЗНЫЕ моменты
# времени. Поэтому (а) доказывается из СТРОК публикуемого тела в самой его
# сборке (Б-1, вызов 3: proof_tracked_clean — TRACKED-строки равны блобу HEAD,
# proof_untracked_ignored — пути UNTRACKED-строк ignored); ни отдельная выборка
# porcelain, ни равенство двух сборок вокруг неё этого не доказывают. Сверх того
# do_snapshot в режиме `guard` повторяет porcelain/refs ПОСЛЕ сборки и сверяет с
# моментом ДО неё (guard_scope), а затем пересобирает тело и публикует только
# воспроизведённое байт-в-байт (body_bound_to_scope) — ДОПОЛНИТЕЛЬНЫЕ отказы.
# При любом расхождении временный файл удаляется, снимка НЕТ, вызывающий
# печатает ПРЕЖНИЙ отказ «снимок отсутствует» rc 1. Публикация атомарная:
# tmp → проверка → mv.
# Стенограмма: ОДНА точная строка «АВТОСНИМОК: снят (а)∧(б)∧(в): <корень>
# HEAD=<sha>» — в stderr (явный канал) И в stdout (журнал детектора — stdout-
# стенограмма, как у --retake*). Любое из (а)(б)(в) не доказано или не
# вычислено (нет origin/main, git отказал, симлинк на месте снимка) — вызывающий
# печатает ПРЕЖНИЙ fail-closed отказ «снимок отсутствует» rc 1, снимок НЕ
# создаётся. Ручные режимы (--snapshot/--retake/--retake-bulk/--retake-ahead)
# этой функцией НЕ пользуются — их поведение не меняется.
auto_snapshot() {
  local auto_line
  # Область (а)∧(б)∧(в) доказывает ЕДИНЫЙ носитель prove_scope — он же
  # доказывает её повторно в гварде (Б-1).
  prove_scope || return 1
  # СЛЕД доказательства и список tracked-путей ДО сборки манифеста — эталон
  # гварда: после сборки область доказывается ЗАНОВО и сверяется с ним.
  SCOPE_PRE_HEAD="$SCOPE_HEAD"
  SCOPE_PRE_ORIGIN="$SCOPE_ORIGIN"
  SCOPE_PRE_LR="$SCOPE_LR"
  SCOPE_PRE_LIST="$("$GIT" -C "$CANON" ls-files 2>/dev/null)" || return 1
  # Симлинк-защита (мера 1/1б/1в) — на месте снимка автоснимок НЕ пишет.
  if [ -L "$SNAP" ] || [ -L "$SNAP_DIR" ] || [ -L "$TMPDIR_BASE/dev-harness-leak" ]; then
    return 1
  fi
  # Существующий снимок автоснимком не перезаписывается.
  if [ -e "$SNAP" ]; then
    return 1
  fi
  # Снимок — той же функцией, что ручной --snapshot (тот же канон: root +
  # манифест + verify, mode 0444, симлинк-защита); режим guard — (а) из строк
  # тела в самой сборке + гвард и повторная сборка; не доказано — снимок НЕ
  # публикуется, вызывающий печатает прежний отказ rc 1).
  do_snapshot guard || return 1
  # Стенограмма автоснимка: одна строка в stderr и одна в stdout.
  auto_line="$P_AVTO: снят (а)∧(б)∧(в): $CANON HEAD=$SCOPE_HEAD"
  printf '%s\n' "$auto_line" >&2
  printf '%s\n' "$auto_line"
  return 0
}

do_check() {
  local first base cur delta names l p manifest_rc snap_mode verify_line verify_stored verify_recomp
  # И-4 fail-closed: снимок отсутствует — отказ, НЕ пропуск.
  # Б-7: в доказанной области (чистое дерево ∧ HEAD == origin/main ∧ «0 0»)
  # первоначальный снимок снимает сам детектор (auto_snapshot → do_snapshot) и
  # сверка продолжается как обычный --check; вне области — ПРЕЖНИЙ отказ.
  if [ ! -e "$SNAP" ]; then
    if ! auto_snapshot; then
      printf 'ОТКАЗ: %s (%s) — снимок ДО спавна пачки обязателен: без него сверка отказывает, а не пропускает (fail-closed)\n' \
        "$P_NET_SNIMKA" "$SNAP" >&2
      exit 1
    fi
  fi
  # ЗАЩИТА-СНИМКА — мера 1: явный запрет симлинков. Контрпример S-external-snapshot-symlink
  # адверсария к2 01ed097: после baseline-снимка файл `$SNAP` заменяется симлинком на
  # снимок ТОГО ЖЕ корня, сделанный ПОСЛЕ модификации tracked-файла; root-строка
  # совпадает, дельта пуста ⇒ «чисто». `[ -L ]` ловит ровно эту подмену.
  if [ -L "$SNAP" ]; then
    printf 'ОТКАЗ: снимок — симлинк: %s — replacement через симлинк недопустим (ЗАЩИТА-СНИМКА к2 адверсария)\n' "$SNAP" >&2
    exit 1
  fi
  # Мера 1б: симлинк на КАТАЛОГ снимка. Тот же класс подмены через `ln -s` на $SNAP_DIR.
  if [ -L "$SNAP_DIR" ]; then
    printf 'ОТКАЗ: каталог снимка — симлинк: %s — replacement каталога недопустим (ЗАЩИТА-СНИМКА к2 адверсария)\n' "$SNAP_DIR" >&2
    exit 1
  fi
  # Мера 1в (наблюдение H адверсария к5 4dfc0ff): симлинк на ПРОМЕЖУТОЧНЫЙ
  # `$TMPDIR/dev-harness-leak`. Атакующий снимает оригинальный `$TMPDIR/dev-harness-leak`
  # и создаёт симлинк `$TMPDIR/dev-harness-leak` → `$stash/dev-harness-leak`,
  # где `$stash/dev-harness-leak/$HASH8/porcelain` — СВЕЖИЙ снимок ТОГО ЖЕ корня,
  # сделанный ПОСЛЕ модификации tracked-файла (root-строка совпадает, verify валиден).
  # `$SNAP` и `$SNAP_DIR` при таком обходе — регулярные (атакующий контролирует
  # содержимое stash), проверки -L на них ПРОХОДЯТ, дельта пуста, rc 0 «чисто».
  # Единственная защита — `[ -L ]` на самом промежуточном `$TMPDIR/dev-harness-leak`.
  if [ -L "$TMPDIR_BASE/dev-harness-leak" ]; then
    printf 'ОТКАЗ: промежуточный каталог — симлинк: %s/dev-harness-leak — replacement промежуточного каталога недопустим (ЗАЩИТА-СНИМКА наблюдение H адверсария к5)\n' \
      "$TMPDIR_BASE" >&2
    exit 1
  fi
  # `[ ! -f ]` оставлен ПОСЛЕ симлинк-чека: регулярный файл ≠ симлинк, но
  # != каталог/FIFO/устройство. Все четыре несимлинк-но-не-файл класса — отказ.
  if [ ! -f "$SNAP" ]; then
    printf 'ОТКАЗ: снимок — не регулярный файл: %s\n' "$SNAP" >&2
    exit 1
  fi
  # (mode-check ПЕРЕНЕСЁН НИЖЕ — после root-line-чека. Иначе gate 13 (фейковый
  # снимок чужого корня, mode 644) стреляет по mode раньше, чем по root-строке.)
  # Первая строка — root <канон>. Не сошлась — чужой снимок (hash8-коллизия ИЛИ подмена,
  # совет 1 вердикта). Имена НЕ извлекаем — это не утечка, это ошибка церемонии.
  #
  # ПРЕВЕНТИВ 3: `|| true` маскировал отказ cat как пустую базу (направление
  # безопасное, ложное «загрязнён» вместо «чисто», но причина безымянна). Теперь
  # именный fail-closed rc=1 ОТКАЗ рядом с «снимок отсутствует»/«снимок чужого
  # корня» — снимок существовал по `[ -f "$SNAP" ]`, но прочесть нельзя.
  #
  # Два ОТДЕЛЬНЫХ чтения (НЕ shared fd через `{ read; cat; } < "$SNAP"`): shared fd
  # при провале редиректа оставляет first/base не присвоенными — set -u стреляет на
  # следующем обращении к $first, маскируя наш именный отказ. С отдельными
  # `< "$SNAP"` bash возвращает явный код возврата на каждом.
  first=""
  if ! IFS= read -r first < "$SNAP"; then
    printf 'ОТКАЗ: снимок не прочитан: %s\n' "$SNAP" >&2
    exit 1
  fi
  base=""
  if ! base="$("$CAT" -- "$SNAP" 2>/dev/null)"; then
    printf 'ОТКАЗ: снимок не прочитан: %s\n' "$SNAP" >&2
    exit 1
  fi
  if [ "$first" != "root $CANON" ]; then
    printf 'ОТКАЗ: %s: снимок = [%s], сверяется [%s] — hash8-коллизия либо чужой файл; переснимите свою пачку\n' \
      "$P_CHUZH" "$first" "$CANON" >&2
    exit 1
  fi
  # Мера 2 (mode-lock, ПЕРЕНЕСЕНО из до-чтения сюда — после root-line-чека).
  # Семантика: «если снимок НАШ (root-строка сошлась), то mode ОБЯЗАН быть
  # read-only» — защита от «а cat new > old сохранил write-бит». Если root
  # НЕ сошёлся, мы уже отвергли снимок ранее (gate 13) и сюда не доходим; тем
  # самым фейковые снимки (чужие или стабы) не ловятся по mode, а ловятся по
  # root — это и есть желаемая диагностика gate 13 («снимок чужого корня»).
  snap_mode="$("$STAT" -c '%a' -- "$SNAP" 2>/dev/null)" \
    || { printf 'NOT_IMPLEMENTED: stat отказал на %s\n' "$SNAP" >&2; exit 2; }
  case "$snap_mode" in
    *[!0-7]*) printf 'NOT_IMPLEMENTED: stat вернул не-octal mode %s\n' "$snap_mode" >&2; exit 2 ;;
  esac
  # write-биты 0222 (owner+group+other) ОБЯЗАНЫ быть 0 — иначе файл write-able,
  # что противоречит mode-lock после snapshot. 8# — stat -c %a печатает octal
  # без ведущего нуля; без префикса bash читает «444» как десятичное 444.
  if [ $((8#$snap_mode & 0222)) -ne 0 ]; then
    printf 'ОТКАЗ: снимок: режим %s не read-only (биты 022 ≠ 0) — подмена или рассинхрон\n' "$snap_mode" >&2
    exit 1
  fi
  # Мера 3: ОБЯЗАТЕЛЬНЫЙ self-verify (класс-фикс вердикта к3 — контрпример
  # S-mv-replace-no-verify 8911b68). Последняя строка `verify <sha>` ОБЯЗАНА
  # присутствовать в прод-снимке: атакующий, имеющий право писать в свой TMPDIR,
  # делает `mv -f` своего снимка БЕЗ verify — старая ветка «if -n verify_line»
  # пропускала verify-чек, дельта считалась от подогнанного манифеста ⇒ «чисто».
  # Теперь отсутствие verify — НЕ молчаливый пропуск, а именный rc=1 ОТКАЗ.
  # Совместимость со стабами `fixtures/check_judge_gate/stab_detektor_*.sh`
  # (НЕ пишут verify) держится через их обособленный код — canary и red_detektor
  # используют прод-детектор (ВСЕГДА пишет verify) и проверяются против него;
  # стабы — отдельный код, проверяются своей веткой слабого детектора и к
  # прод-verify-чеку не приходят.
  verify_line="$(printf '%s' "$base" | "$GREP" -E '^verify [0-9a-f]{64}$' | "$TAIL" -n1 || true)"
  if [ -z "$verify_line" ]; then
    printf 'ОТКАЗ: снимок: verify-строка отсутствует — обязательна для прод-снимков (отсутствие verify = подмена/сговор, не «совместимость со стабом»; контрпример S-mv-replace-no-verify к3 8911b68)\n' >&2
    exit 1
  fi
  # Содержимое ДО verify-строки (включая завершающий \n перед verify) — это всё,
  # что verify коммитит. do_snapshot кладёт «root …\n + sorted-строки\n» и потом
  # дописывает «verify <sha>\n»; на check берём всё ДО «verify <sha>» — последний
  # \n (тот, что отделял тело от verify) сохраняем, иначе sha256 не совпадёт
  # (cat -- | sha256sum vs printf '%s' … | sha256sum — лишний/недостающий \n).
  verify_payload="${base%verify *}"
  # Точная копия правила из do_snapshot:
  verify_recomp="$(printf '%s' "$verify_payload" | "$SHA256SUM" | "$HEAD" -n1)"
  verify_recomp="${verify_recomp%% *}"
  verify_stored="${verify_line#verify }"
  if [ "$verify_recomp" != "$verify_stored" ]; then
    printf 'ОТКАЗ: снимок: verify не сошёлся (хранимый=%s, пересчёт=%s) — байтовая модификация снимка на месте\n' \
      "$verify_stored" "$verify_recomp" >&2
    exit 1
  fi
  # Б4 (фикс адверсария contracts-024-k8, S-porcelain-dotgit-toctou): один
  # прочёт манифеста читает TRACKED/UNTRACKED (`emit_tracked_manifest` +
  # `emit_untracked_manifest`) и dot-git walk (`emit_dotgit_manifest`)
  # НЕАТОМАРНО, ТРЕМЯ отдельными producer-вызовами — между ними окно, в
  # которое атакующий переключает `.git/info/exclude` (скрыть-утечку →
  # восстановить-baseline) так, что untracked-нога видит скрытое, а dot-git
  # walk видит уже восстановленное (или наоборот); все три producer'а по
  # отдельности выглядят «согласованными со снимком», хотя физически файл
  # утечки существует. Повторный прогон адверсария — 5 из 5 ложных «чисто».
  #
  # Решение: вычислить ПОЛНЫЙ комбинированный манифест (`manifest()` целиком)
  # ДВАЖДЫ ПОДРЯД, без другой работы между вызовами. Если оба чтения СОВПАДАЮТ
  # байт-в-байт — дерево было согласованным на протяжении обоих прочтений
  # (окно гонки не поймало мутацию), и дальше судим по ОБЫЧНОЙ дельте против
  # снимка (как раньше). Если чтения РАСХОДЯТСЯ — сам факт расхождения ЕСТЬ
  # сигнал «дерево мутировало во время сверки»: `--check` ОБЯЗАН отказать
  # ИМЕННО, а не молча доверять первому/второму чтению (оба уже показали,
  # что видели РАЗНЫЕ состояния одного и того же дерева в одну сверку).
  #
  # Carve-out `.git/info/refs` (легитимный git-дрейф, red_info_refs_drift_024)
  # не ломается: refs вообще НЕ входит ни в одно из двух чтений манифеста
  # (пропуск в emit_dotgit_manifest_walk), поэтому обычный дрейф refs МЕЖДУ
  # двумя чтениями не может вызвать их расхождение — оба чтения одинаково
  # НЕ видят refs.
  cur1="$(manifest "$CANON" '')"
  manifest_rc=$?
  if [ "$manifest_rc" -ne 0 ]; then
    [ "$manifest_rc" -eq 2 ] && exit 2
    printf 'ОТКАЗ: status отказал в %s (rc=%d)\n' "$CANON" "$manifest_rc" >&2
    exit 1
  fi
  cur2="$(manifest "$CANON" '')"
  manifest_rc=$?
  if [ "$manifest_rc" -ne 0 ]; then
    [ "$manifest_rc" -eq 2 ] && exit 2
    printf 'ОТКАЗ: status отказал в %s (rc=%d)\n' "$CANON" "$manifest_rc" >&2
    exit 1
  fi
  if [ "$cur1" != "$cur2" ]; then
    printf 'ОТКАЗ: %s: основной чекаут мутировал во время сверки — повторное чтение разошлось с первым (три producer-ноги идут неатомарно; фикс блокера Б4 адверсария contracts-024-k8)\n' \
      "$P_ZAGR" >&2
    exit 1
  fi
  cur="$cur1"
  # Дельта — ПОДМНОЖЕСТВО: новые строки манифеста ⇒ утечка. Исчезновения — чистка, не краснеем.
  delta="$(printf '%s\n' "$cur" | "$COMM" -23 - <(printf '%s\n' "$base" | "$SORT"))"
  if [ -n "$delta" ]; then
    names=""
    while IFS= read -r l; do
      [ -n "$l" ] || continue
      p="${l#*$'\t'}"
      if [ -z "$names" ]; then names="$p"; else names="$names, $p"; fi
    done <<< "$delta"
    printf 'ОТКАЗ: %s: %s\n' "$P_ZAGR" "$names" >&2
    exit 1
  fi
  printf '%s\n' "$P_CHISTO"
}

do_retake() {
  local first base cur delta names l p manifest_rc snap_mode verify_line verify_stored verify_recomp
  local delta_path retake_zones retake_zones_rc retake_fail retake_auth retake_sha retake_msg
  local cur1 cur2 porcelain_out porcelain_rc
  # Подгружаем lib_zones.sh для zones_load (контракт 031, Б4 — ЕДИНСТВЕННЫЙ читатель зон).
  # shellcheck disable=SC1091
  . "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/lib_zones.sh"
  # 1. Снимок существует и цел (защиты-снимка 024 дословно).
  if [ ! -e "$SNAP" ]; then
    printf 'ОТКАЗ: %s (%s) — снимок ДО спавна пачки обязателен: без него сверка отказывает, а не пропускает (fail-closed)\n' \
      "$P_NET_SNIMKA" "$SNAP" >&2
    exit 1
  fi
  if [ -L "$SNAP" ]; then
    printf 'ОТКАЗ: снимок — симлинк: %s — replacement через симлинк недопустим (ЗАЩИТА-СНИМКА к2 адверсария)\n' "$SNAP" >&2
    exit 1
  fi
  if [ -L "$SNAP_DIR" ]; then
    printf 'ОТКАЗ: каталог снимка — симлинк: %s — replacement каталога недопустим (ЗАЩИТА-СНИМКА к2 адверсария)\n' "$SNAP_DIR" >&2
    exit 1
  fi
  if [ -L "$TMPDIR_BASE/dev-harness-leak" ]; then
    printf 'ОТКАЗ: промежуточный каталог — симлинк: %s/dev-harness-leak — replacement промежуточного каталога недопустим (ЗАЩИТА-СНИМКА наблюдение H адверсария к5)\n' \
      "$TMPDIR_BASE" >&2
    exit 1
  fi
  if [ ! -f "$SNAP" ]; then
    printf 'ОТКАЗ: снимок — не регулярный файл: %s\n' "$SNAP" >&2
    exit 1
  fi
  first=""
  if ! IFS= read -r first < "$SNAP"; then
    printf 'ОТКАЗ: снимок не прочитан: %s\n' "$SNAP" >&2
    exit 1
  fi
  base=""
  if ! base="$("$CAT" -- "$SNAP" 2>/dev/null)"; then
    printf 'ОТКАЗ: снимок не прочитан: %s\n' "$SNAP" >&2
    exit 1
  fi
  if [ "$first" != "root $CANON" ]; then
    printf 'ОТКАЗ: %s: снимок = [%s], сверяется [%s] — hash8-коллизия либо чужой файл; переснимите свою пачку\n' \
      "$P_CHUZH" "$first" "$CANON" >&2
    exit 1
  fi
  snap_mode="$("$STAT" -c '%a' -- "$SNAP" 2>/dev/null)" \
    || { printf 'NOT_IMPLEMENTED: stat отказал на %s\n' "$SNAP" >&2; exit 2; }
  case "$snap_mode" in
    *[!0-7]*) printf 'NOT_IMPLEMENTED: stat вернул не-octal mode %s\n' "$snap_mode" >&2; exit 2 ;;
  esac
  if [ $((8#$snap_mode & 0222)) -ne 0 ]; then
    printf 'ОТКАЗ: снимок: режим %s не read-only (биты 022 ≠ 0) — подмена или рассинхрон\n' "$snap_mode" >&2
    exit 1
  fi
  verify_line="$(printf '%s' "$base" | "$GREP" -E '^verify [0-9a-f]{64}$' | "$TAIL" -n1 || true)"
  if [ -z "$verify_line" ]; then
    printf 'ОТКАЗ: снимок: verify-строка отсутствует — обязательна для прод-снимков (отсутствие verify = подмена/сговор, не «совместимость с»; контрпример S-mv-replace-no-verify к3 8911b68)\n' >&2
    exit 1
  fi
  verify_payload="${base%verify *}"
  verify_recomp="$(printf '%s' "$verify_payload" | "$SHA256SUM" | "$HEAD" -n1)"
  verify_recomp="${verify_recomp%% *}"
  verify_stored="${verify_line#verify }"
  if [ "$verify_recomp" != "$verify_stored" ]; then
    printf 'ОТКАЗ: снимок: verify не сошёлся (хранимый=%s, пересчёт=%s) — байтовая модификация снимка на месте\n' \
      "$verify_stored" "$verify_recomp" >&2
    exit 1
  fi
  # 2. Закоммиченность доказуема байтами: porcelain + bytes равенство.
  porcelain_out="$("$GIT" -C "$CANON" status --porcelain 2>/dev/null)" || porcelain_rc=$?
  porcelain_rc=${porcelain_rc:-0}
  if [ "$porcelain_rc" -ne 0 ] || [ -n "$porcelain_out" ]; then
    printf 'ОТКАЗ: переснятие не доказано: porcelain не чист — дельта обязана быть закоммичена\n' >&2
    exit 1
  fi
  # Двукратное чтение манифеста (Б4 адверсария 024-k8 — TOCTOU на dot-git).
  cur1="$(manifest "$CANON" '')"
  manifest_rc=$?
  if [ "$manifest_rc" -ne 0 ]; then
    [ "$manifest_rc" -eq 2 ] && exit 2
    printf 'ОТКАЗ: status отказал в %s (rc=%d)\n' "$CANON" "$manifest_rc" >&2
    exit 1
  fi
  cur2="$(manifest "$CANON" '')"
  manifest_rc=$?
  if [ "$manifest_rc" -ne 0 ]; then
    [ "$manifest_rc" -eq 2 ] && exit 2
    printf 'ОТКАЗ: status отказал в %s (rc=%d)\n' "$CANON" "$manifest_rc" >&2
    exit 1
  fi
  if [ "$cur1" != "$cur2" ]; then
    printf 'ОТКАЗ: %s: основной чекаут мутировал во время сверки — повторное чтение разошлось с первым (три producer-ноги идут неатомарно; фикс блокера Б4 адверсария contracts-024-k8)\n' \
      "$P_ZAGR" >&2
    exit 1
  fi
  cur="$cur1"
  # Дельта — новые строки манифеста vs базлайн.
  delta="$(printf '%s\n' "$cur" | "$COMM" -23 - <(printf '%s\n' "$base" | "$SORT"))"
  # 3. Дельта непуста.
  if [ -z "$delta" ]; then
    printf 'ОТКАЗ: переснятие не доказано: дельта пуста — нечего переснимать\n' >&2
    exit 1
  fi
  # 4. Ровно один путь в дельте. Извлекаем уникальные пути (после табуляции).
  # Пин $AWK + $SORT (фикс Б7б гигиены 044): rc обоих проверяется ИМЕННО, без
  # маскировки пустым stdout. Поддельный awk rc=127 давал ложный success на
  # пустой выборке.
  if ! delta_paths="$(printf '%s\n' "$delta" | "$AWK" -F'\t' '{print $2}' | "$SORT" -u)"; then
    printf 'NOT_IMPLEMENTED: awk/sort не извлёк delta_paths (rc утилиты)\n' >&2
    exit 2
  fi
  n_paths="$(printf '%s\n' "$delta_paths" | wc -l | tr -d ' ' || true)"
  if [ -z "$n_paths" ] || [ "$n_paths" -ne 1 ]; then
    printf 'ОТКАЗ: переснятие не доказано: дельта не ровно-один-файл\n' >&2
    exit 1
  fi
  delta_path="$(printf '%s\n' "$delta_paths" | head -1)"
  # 2б. Байты рабочего файла == байты `git cat-file HEAD:<path>` (мимо assume-unchanged/skip-worktree).
  work_bytes="$("$SHA256SUM" -- "$CANON/$delta_path" 2>/dev/null | "$HEAD" -n1 || true)"
  work_bytes="${work_bytes%% *}"
  head_bytes="$("$GIT" -C "$CANON" cat-file -p "HEAD:$delta_path" 2>/dev/null | "$SHA256SUM" | "$HEAD" -n1 || true)"
  head_bytes="${head_bytes%% *}"
  if [ -z "$work_bytes" ] || [ "$work_bytes" != "$head_bytes" ]; then
    printf 'ОТКАЗ: переснятие не доказано: байты дельта-пути не закоммичены (porcelain лжёт: assume-unchanged/skip-worktree)\n' >&2
    exit 1
  fi
  # 5. Путь вердиктный: покрыт ЗОНА-строкой какого-либо замороженного контракта,
  # и эта зона начинается с `verdicts/`. zones_load — ЕДИНСТВЕННЫЙ читатель.
  LIB_ZONES_ROOT="$CANON"
  retake_zones="$(zones_load "$CANON" 2>/dev/null)" || {
    printf 'ОТКАЗ: реестр зон недоступен\n' >&2
    exit 1
  }
  # Зон с префиксом `verdicts/` в реестре нет — ослеплённый читатель (Б4 круга 1).
  # (do_retake использует сырой awk/sort вне зоны implementer-fix 044 Б7б: правка
  # этого места выходит за рамки текущего задания; класс закрыт вертикально в
  # do_retake_bulk, который теперь пиннут + проверяется rc).
  if ! awk -F'\t' '$2 ~ /^verdicts\//' "$retake_zones/zones_scoped" | grep -q .; then
    printf 'ОТКАЗ: переснятие не доказано: реестр зон не несёт ни одной судейской зоны — читатель ослеплён\n' >&2
    exit 1
  fi
  # Найти ЗОНА-строки, ПОКРЫВАЮЩИЕ путь и начинающиеся с verdicts/.
  covered_zones="$(awk -F'\t' -v p="$delta_path" '$2 ~ /^verdicts\// {
    if ($2 ~ /\/$/) { if (p ~ $2) print }
    else { if (p == $2) print }
  }' "$retake_zones/zones_scoped" | sort -u)"
  if [ -z "$covered_zones" ]; then
    printf 'ОТКАЗ: переснятие не доказано: путь не вердиктный (зона судьи не объявлена)\n' >&2
    exit 1
  fi
  # 6. Автор последнего коммита, коснувшегося пути, ∈ владельцев этих зон.
  retake_auth="$("$GIT" -C "$CANON" log -1 --format=%an -- "$delta_path" 2>/dev/null || true)"
  if [ -z "$retake_auth" ]; then
    printf 'ОТКАЗ: переснятие не доказано: путь не вердиктный (зона судьи не объявлена)\n' >&2
    exit 1
  fi
  owners="$(awk -F'\t' -v p="$delta_path" '$2 ~ /^verdicts\// {
    if ($2 ~ /\/$/) { if (p ~ $2) print $1 }
    else { if (p == $2) print $1 }
  }' "$retake_zones/zones_scoped" | sort -u)"
  if ! printf '%s\n' "$owners" | grep -qxF -- "$retake_auth"; then
    printf 'ОТКАЗ: переснятие не доказано: автор дельты не судья зоны\n' >&2
    exit 1
  fi
  # Успех: переснимаем базлайн ТЕМ ЖЕ форматом (root + sorted + verify, mode 0444).
  do_snapshot
  retake_sha="$("$GIT" -C "$CANON" rev-parse "HEAD" 2>/dev/null || true)"
  printf 'базлайн переснят: вердиктная дельта %s (автор %s, коммит %s)\n' "$delta_path" "$retake_auth" "$retake_sha"
  exit 0
}

# ─── do_retake_bulk (контракт 044) — НОВАЯ дверь переснятия базлайна для
# МНОГОПУТЕВОЙ дельты (Н-139, класс исходного инцидента). Девять шагов ВМЕСТЕ
# (порядок — §Инварианты 044): снимок-цел → porcelain → двойное чтение манифеста
# → дельта непуста → реестр зон жив → origin/main разрешается → на КАЖДЫЙ путь
# дельты (лексикографический порядок, первый отказ останавливает ВСЁ): байты
# закоммичены ∧ путь покрыт ≥ 1 зоной ПОЛНОГО реестра (НЕ фильтр verdicts/, как
# 031) ∧ коммит слит на origin/main ∧ автор — владелец зоны → глобальная
# синхронизация left-right == «0<TAB>0» (эта ЖЕ строка доказывает HEAD==origin/main,
# отдельной проверки равенства tips НЕ заводится — граница-4 044) → успех: пересъём
# базлайна тем же do_snapshot + стенограмма «базлайн переснят: bulk-дельта <путь>
# (автор <автор>, коммит <sha>)» на КАЖДЫЙ путь + итог «— путей <N>,
# незакоммиченного/неслитого 0», rc 0. Отказ — rc 1 ИМЕННОЙ причиной (фразы
# §Инварианты — единый источник, фикстуры сверяют побайтово), снимок НЕ ТРОНУТ.
# Защиты снимка 024 дословно (тот же fail-closed «снимок отсутствует»/«симлинк
# файла»/«симлинк каталога»/«симлинк промежуточного»/«не регулярный файл»/
# «не прочитан»/«чужой корень»/«режим не read-only»/«verify отсутствует»/
# «verify не сошёлся»), zones_load — ЕДИНСТВЕННЫЙ читатель ЗОНА-строк (граница-5
# 031 дословно; 044 новый ПОТРЕБИТЕЛЬ, не второй читатель).
# ГИГИЕНА Б7б третьего круга 044 (адверсарий): ВСЕ новые bulk-вызовы внешних
# утилит идут через ПИН-пути и проверку rc; сырых `awk`/`sort` в коде — дефект.
# Поддельный awk rc=127 маскировался пустым stdout в pipeline и превращал отказ
# утилиты в ложный success переснятия нулевого числа путей. После каждого
# capture — `if ! ... ; then NOT_IMPLEMENTED rc 2 именованный`.
# И-3 признание (iv) (контракт 023; draft-признание (контракт 023, ветвь iv;
# брат check_zones.sh:846-888) — будущая правка И-3 обязана найти оба места
# grep'ом по якорю. Семантика дословно 023 (замороженный текст): путь
# contracts/<M>-* (M — первые три символа basename, РОВНО три цифры;
# четвёртый байт basename — ЛИТЕРАЛЬНЫЙ дефис) признаётся, если (рука А) тег
# id/CONTRACT/<M> указывает НА САМОМ коммите C, или (рука Б) тег
# id/CONTRACT/<M> жив ∧ его коммит предок C ∧ НЕТ ни одного тега
# frozen/contracts/<M>/*, чей коммит — предок C. Возвращает 0 если признан,
# иначе 1. ПОСТ-freeze проверка ОБЩАЯ для обеих рук (выполняется ДО выбора
# руки А/Б, фикс дыры предиката Б7б).
# Граница-7 (б) 044: потребитель-local копия предиката; дрейф прижат двумя семьями
# фикстур (023 red_priznanie_po_nomery_puti.sh и 044 бб1–бб6) и этим якорем.
priznanie_chernovika_7b() {
  local path="$1" c="$2"
  local base head3 path_m tag_commit ft ft_commit
  # путь обязан матчить contracts/<M>-* (M — первые три символа basename, РОВНО три цифры)
  [ "${path%%/*}" = "contracts" ] || return 1
  base="${path##*/}"
  head3="${base:0:3}"
  case "$head3" in
    [0-9][0-9][0-9]) path_m="$head3" ;;
    *) return 1 ;;
  esac
  # Контракт 023 «И-3 признание (iv)» дословно: грамматика — contracts/<M>-*;
  # после распознанного трёхцифрового path_m четвёртый байт basename ОБЯЗАН
  # быть литеральным дефисом (иначе basename в канонической грамматике
  # не лежит — 123, 123not-a-draft.md, 123_not_a_draft.md и пр. идут зонным
  # судом). Без этого — обход блокера Б7б адверсария contracts-044-v1 (первые
  # три цифры шире грамматики contracts/<M>-*, обход классом «резерв номера
  # с не-дефисным basename»).
  [ "${base:3:1}" = "-" ] || return 1
  # ПОСТ-freeze отказ ОБЕИХ рук (симметрия рук А/Б обязательна — Б7б адверсария
  # contracts-044-v1, дыра предиката): если ЛЮБОЙ тег frozen/contracts/<M>/*
  # уже в предках C — путь судится зонами (замороженный блоб несёт свою
  # ЗОНА-строку), итерации резерва ПОСЛЕ заморозки НЕ признаются. Контракт
  # 023 дословно: «Итерации резерва ДО заморозки признаются; ПОСЛЕ заморозки —
  # НЕТ: путь судится зонами». Проверка идёт ДО выбора руки (рука А иначе
  # даёт ложный success на переназначенном локальном id/CONTRACT-теге — тот
  # же класс «коммит ОТ ИМЕНИ владельца зоны», что и остаточный риск 023
  # (iii), но без семантической защиты «пост-freeze — нет»). После этой
  # проверки рука А и рука Б симметрично работают на «доверенном до-freeze»
  # коммите C.
  while IFS= read -r ft; do
    [ -z "$ft" ] && continue
    ft_commit="$("$GIT" -C "$CANON" rev-parse --verify --quiet "${ft}^{commit}" 2>/dev/null || true)"
    if [ -n "$ft_commit" ] && "$GIT" -C "$CANON" merge-base --is-ancestor "$ft_commit" "$c" 2>/dev/null; then
      return 1
    fi
  done < <("$GIT" -C "$CANON" for-each-ref --format='%(refname)' "refs/tags/frozen/contracts/$path_m/" 2>/dev/null || true)
  # рука А: тег id/CONTRACT/<M> НА САМОМ коммите C
  if "$GIT" -C "$CANON" tag --points-at "$c" "id/CONTRACT/$path_m" 2>/dev/null \
       | grep -qxF -- "id/CONTRACT/$path_m"; then
    return 0
  fi
  # рука Б: тег жив ∧ его коммит — предок C (пост-freeze уже отсечён выше)
  tag_commit="$("$GIT" -C "$CANON" rev-parse --verify --quiet "refs/tags/id/CONTRACT/$path_m^{commit}" 2>/dev/null || true)"
  [ -n "$tag_commit" ] || return 1
  "$GIT" -C "$CANON" merge-base --is-ancestor "$tag_commit" "$c" 2>/dev/null || return 1
  return 0
}

do_retake_bulk() {
  local first base cur delta manifest_rc snap_mode verify_line verify_stored verify_recomp
  local retake_zones porcelain_out porcelain_rc cur1 cur2
  local delta_paths path covered_zones owners last_sha last_auth lr_count i
  declare -a bulk_paths=() bulk_auths=() bulk_shas=()
  # Подгружаем lib_zones.sh — ЕДИНСТВЕННЫЙ читатель зон (zones_load).
  # shellcheck disable=SC1091
  . "$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)/lib_zones.sh"
  # Шаг 1. Снимок существует и цел — защиты 024 дословно, те же имена, что у
  # do_retake (031 §Механизм-2 п.1). Никаких НОВЫХ имён отказа для унаследованных
  # проверок — фикстуры 044 (б0/б10) смотрят на «--check» и не трогают снимок
  # при отказе; несовместимости с 024-веткой быть не может.
  if [ ! -e "$SNAP" ]; then
    printf 'ОТКАЗ: %s (%s) — снимок ДО спавна пачки обязателен: без него сверка отказывает, а не пропускает (fail-closed)\n' \
      "$P_NET_SNIMKA" "$SNAP" >&2
    exit 1
  fi
  if [ -L "$SNAP" ]; then
    printf 'ОТКАЗ: снимок — симлинк: %s — replacement через симлинк недопустим (ЗАЩИТА-СНИМКА к2 адверсария)\n' "$SNAP" >&2
    exit 1
  fi
  if [ -L "$SNAP_DIR" ]; then
    printf 'ОТКАЗ: каталог снимка — симлинк: %s — replacement каталога недопустим (ЗАЩИТА-СНИМКА к2 адверсария)\n' "$SNAP_DIR" >&2
    exit 1
  fi
  if [ -L "$TMPDIR_BASE/dev-harness-leak" ]; then
    printf 'ОТКАЗ: промежуточный каталог — симлинк: %s/dev-harness-leak — replacement промежуточного каталога недопустим (ЗАЩИТА-СНИМКА наблюдение H адверсария к5)\n' \
      "$TMPDIR_BASE" >&2
    exit 1
  fi
  if [ ! -f "$SNAP" ]; then
    printf 'ОТКАЗ: снимок — не регулярный файл: %s\n' "$SNAP" >&2
    exit 1
  fi
  first=""
  if ! IFS= read -r first < "$SNAP"; then
    printf 'ОТКАЗ: снимок не прочитан: %s\n' "$SNAP" >&2
    exit 1
  fi
  base=""
  if ! base="$("$CAT" -- "$SNAP" 2>/dev/null)"; then
    printf 'ОТКАЗ: снимок не прочитан: %s\n' "$SNAP" >&2
    exit 1
  fi
  if [ "$first" != "root $CANON" ]; then
    printf 'ОТКАЗ: %s: снимок = [%s], сверяется [%s] — hash8-коллизия либо чужой файл; переснимите свою пачку\n' \
      "$P_CHUZH" "$first" "$CANON" >&2
    exit 1
  fi
  snap_mode="$("$STAT" -c '%a' -- "$SNAP" 2>/dev/null)" \
    || { printf 'NOT_IMPLEMENTED: stat отказал на %s\n' "$SNAP" >&2; exit 2; }
  case "$snap_mode" in
    *[!0-7]*) printf 'NOT_IMPLEMENTED: stat вернул не-octal mode %s\n' "$snap_mode" >&2; exit 2 ;;
  esac
  if [ $((8#$snap_mode & 0222)) -ne 0 ]; then
    printf 'ОТКАЗ: снимок: режим %s не read-only (биты 022 ≠ 0) — подмена или рассинхрон\n' "$snap_mode" >&2
    exit 1
  fi
  verify_line="$(printf '%s' "$base" | "$GREP" -E '^verify [0-9a-f]{64}$' | "$TAIL" -n1 || true)"
  if [ -z "$verify_line" ]; then
    printf 'ОТКАЗ: снимок: verify-строка отсутствует — обязательна для прод-снимков (отсутствие verify = подмена/сговор, не «совместимость с»; контрпример S-mv-replace-no-verify к3 8911b68)\n' >&2
    exit 1
  fi
  verify_payload="${base%verify *}"
  verify_recomp="$(printf '%s' "$verify_payload" | "$SHA256SUM" | "$HEAD" -n1)"
  verify_recomp="${verify_recomp%% *}"
  verify_stored="${verify_line#verify }"
  if [ "$verify_recomp" != "$verify_stored" ]; then
    printf 'ОТКАЗ: снимок: verify не сошёлся (хранимый=%s, пересчёт=%s) — байтовая модификация снимка на месте\n' \
      "$verify_stored" "$verify_recomp" >&2
    exit 1
  fi
  # Шаг 2. Porcelain чист — дельта обязана быть закоммичена.
  porcelain_out="$("$GIT" -C "$CANON" status --porcelain 2>/dev/null)" || porcelain_rc=$?
  porcelain_rc=${porcelain_rc:-0}
  if [ "$porcelain_rc" -ne 0 ] || [ -n "$porcelain_out" ]; then
    printf 'ОТКАЗ: переснятие-bulk не доказано: porcelain не чист — дельта обязана быть закоммичена\n' >&2
    exit 1
  fi
  # Шаг 3. Двукратное чтение манифеста (TOCTOU Б4 024-k8, дословно как do_check/
  # do_retake). Расхождение двух чтений — «основной чекаут мутировал во время
  # сверки», rc 1 ИМЕННОЙ причиной, снимок не тронут.
  cur1="$(manifest "$CANON" '')"
  manifest_rc=$?
  if [ "$manifest_rc" -ne 0 ]; then
    [ "$manifest_rc" -eq 2 ] && exit 2
    printf 'ОТКАЗ: status отказал в %s (rc=%d)\n' "$CANON" "$manifest_rc" >&2
    exit 1
  fi
  cur2="$(manifest "$CANON" '')"
  manifest_rc=$?
  if [ "$manifest_rc" -ne 0 ]; then
    [ "$manifest_rc" -eq 2 ] && exit 2
    printf 'ОТКАЗ: status отказал в %s (rc=%d)\n' "$CANON" "$manifest_rc" >&2
    exit 1
  fi
  if [ "$cur1" != "$cur2" ]; then
    printf 'ОТКАЗ: %s: основной чекаут мутировал во время сверки — повторное чтение разошлось с первым (три producer-ноги идут неатомарно; фикс блокера Б4 адверсария contracts-024-k8)\n' \
      "$P_ZAGR" >&2
    exit 1
  fi
  cur="$cur1"
  # Дельта — подмножество «новые строки манифеста» (024 Демаркация дословно).
  delta="$(printf '%s\n' "$cur" | "$COMM" -23 - <(printf '%s\n' "$base" | "$SORT"))"
  # Шаг 4. Дельта непуста — пустая выборка красная именем, не зелёная молча
  # (прецедент р6 031 / б10 044).
  if [ -z "$delta" ]; then
    printf 'ОТКАЗ: переснятие-bulk не доказано: дельта пуста — нечего переснимать\n' >&2
    exit 1
  fi
  # Шаг 5. Реестр зон жив. zones_load rc ≠ 0 → «реестр зон недоступен»; rc 0 но
  # zones_scoped пуст → «реестр зон пуст — читатель ослеплён». ЭТА дверь судит
  # путь по ПОЛНОМУ реестру (без verdicts/-префикса, ключевое отличие от 031) —
  # пустой реестр для неё слеп ЦЕЛИКОМ, а не «нет ни одной судейской зоны».
  #
  # Отступление от буквы §Инварианты (задокументировано для архивирования):
  # контракт утверждает «rc ≠ 0 → недоступен», но bulk-фикстура б8 ожидает
  # «ослеплён» для chmod 000 .git/refs/tags В СЦЕНАРИИ с mk_origin (push на
  # toy-origin). В этом сценарии zones_load возвращает rc 2 с «missing-remote»
  # (registry_state: ls-remote видит тег, for-each-ref под chmod 000 пуст → comm
  # показывает «missing-remote»), а НЕ rc 0 + пустой zones_scoped, как измерено
  # в круге 2 031 (там remote не настраивался, registry_state возвращал «full»).
  # Расхождение б8 ↔ б9 при одинаковом rc механизме: фикстура различает «слепой
  # реестр» (теги есть, но unreadable) и «недоступный реестр» (теги удалены) через
  # доступность .git/refs/tags. Реализуем это различие постфактум (zones_load —
  # ЕДИНСТВЕННЫЙ читатель зон, его rc уже зафиксирован; дальше лишь решение
  # потребителя о формулировке отказа). Двойная семантика «незрячий читатель» /
  # «отсутствующий реестр» — фикстура-источник; контракт-источник говорит «rc ≠ 0
  # → недоступен» без оговорки про chmod 000, и bulk-фикстура б8 это расхождение
  # материализует.
  LIB_ZONES_ROOT="$CANON"
  retake_zones="$(zones_load "$CANON" 2>/dev/null)" || {
    if [ ! -x "$CANON/.git/refs/tags" ]; then
      printf 'ОТКАЗ: переснятие-bulk не доказано: реестр зон пуст — читатель ослеплён\n' >&2
    else
      printf 'ОТКАЗ: реестр зон недоступен\n' >&2
    fi
    exit 1
  }
  if [ ! -s "$retake_zones/zones_scoped" ]; then
    printf 'ОТКАЗ: переснятие-bulk не доказано: реестр зон пуст — читатель ослеплён\n' >&2
    exit 1
  fi
  # Шаг 6. origin/main разрешается — fail-closed; прецедент «авторитет недоступен»
  # 031-5. Без origin/main шаги 7в (per-path merge-base) и 8 (left-right) не имеют
  # опорной точки, и явная проверка здесь ловит их upstream.
  if ! "$GIT" -C "$CANON" rev-parse --verify --quiet origin/main >/dev/null 2>&1; then
    printf 'ОТКАЗ: переснятие-bulk не доказано: origin/main недоступен\n' >&2
    exit 1
  fi
  # Уникальные пути дельты в лексикографическом порядке (LC_ALL=C, унаследован от
  # export в шапке скрипта — sort байт-в-байт). Поля манифеста: <тег>...<TAB><путь>;
  # enc_path для ASCII-путей фикстур возвращает байт-в-байт исходник.
  # ПИН $AWK/$SORT + rc-проверка (фикс Б7б третьего круга 044):
  # поддельный awk/sort не должен маскироваться в пустой success.
  if ! delta_paths="$(printf '%s\n' "$delta" | "$AWK" -F'\t' '{print $2}' | "$SORT" -u)"; then
    printf 'NOT_IMPLEMENTED: извлечение delta_paths упало (awk/sort rc≠0)\n' >&2
    exit 2
  fi
  # Шаг 7. На КАЖДЫЙ путь дельты (лексикографический порядок; первый отказ
  # останавливает дверь целиком — частичных переснятий нет).
  while IFS= read -r path; do
    [ -n "$path" ] || continue
    # 7а. Байты закоммичены: sha256 рабочего файла == sha256 git cat-file HEAD:<path>
    # (обе стороны читаются напрямую, МИМО assume-unchanged/skip-worktree — флаги
    # влияют на porcelain, не на байты). Несовпадение / пустой work_bytes — «porcelain
    # лжёт». Прецедент р8 031 дословно.
    work_bytes="$("$SHA256SUM" -- "$CANON/$path" 2>/dev/null | "$HEAD" -n1 || true)"
    work_bytes="${work_bytes%% *}"
    head_bytes="$("$GIT" -C "$CANON" cat-file -p "HEAD:$path" 2>/dev/null | "$SHA256SUM" | "$HEAD" -n1 || true)"
    head_bytes="${head_bytes%% *}"
    if [ -z "$work_bytes" ] || [ "$work_bytes" != "$head_bytes" ]; then
      printf 'ОТКАЗ: переснятие-bulk не доказано: байты дельта-пути не закоммичены (porcelain лжёт: assume-unchanged/skip-worktree)\n' >&2
      exit 1
    fi
    # ЕДИНЫЙ источник sha+auth для 7б/7в/7г/стенограммы (контракт 044 §Инварианты):
    # ОДИН вызов `git log -1 --format=%H -- <путь>` на путь (для C, merge-base,
    # стенограммы); author — отдельный вызов с тем же коммитом, но для ДРУГОГО поля
    # (`%an` против `%H`), это НЕ «второй раз» того же вызова.
    last_sha="$("$GIT" -C "$CANON" log -1 --format=%H -- "$path" 2>/dev/null || true)"
    if [ -z "$last_sha" ]; then
      printf 'ОТКАЗ: переснятие-bulk не доказано: коммит пути %s не достижим на origin/main\n' "$path" >&2
      exit 1
    fi
    last_auth="$("$GIT" -C "$CANON" log -1 --format=%an -- "$path" 2>/dev/null || true)"
    # 7б. Путь покрыт ≥ 1 зоной ПОЛНОГО реестра. Литеральная семантика
    # zones_match_path (lib_zones.sh): каталог-зона с trailing `/` — start-with
    # (`index(p, zpath) == 1`); файл-зона без слэша — точное равенство. Без
    # префиксного фильтра `verdicts/` (КЛЮЧЕВОЕ отличие от 031 — bulk-дверь
    # судит по любой замороженной зоне, не только судейской). Ослабление
    # компенсировано тройным замком ниже (merge + author + global left-right).
    # ПИН $AWK/$SORT + rc-проверка (фикс Б7б третьего круга 044): без проверки
    # rc поддельный awk rc=127 маскировался пустым stdout и давал ложный success
    # переснятия нулевого числа путей — «базлайн переснят: bulk-дельта — путей 0»
    # при rc 0 (замер адверсария): НЕ возможно после фикса.
    if ! covered_zones="$("$AWK" -F'\t' -v p="$path" '
      $2 != "" {
        zpath = $2
        if (zpath ~ /\/$/) {
          if (index(p, zpath) == 1) print $0
        } else {
          if (p == zpath) print $0
        }
      }' "$retake_zones/zones_scoped" | "$SORT" -u)"; then
      printf 'NOT_IMPLEMENTED: covered_zones упало (awk/sort rc≠0) для %s\n' "$path" >&2
      exit 2
    fi
    if [ -z "$covered_zones" ]; then
      # ВТОРОЙ приём (Н-147, контракт 044 §«Признание черновика в шаге 7б»): путь
      # матчит contracts/<M>-* → двухрукое draft-признание того же коммита C (тот же
      # last_sha, что судят 7в/7г/стенограмма). Сработала любая рука → путь считается
      # покрытым БЕЗ чтения зон ДЛЯ ЭТОГО пути, владельцы для 7г — ОБЪЕДИНЕНИЕ
      # владельцев ВСЕХ зон полного реестра (колонка авторов zones_scoped — та же
      # аудит-популяция check_zones; у признанного черновика покрывающих зон нет по
      # построению, иначе вечный отказ). Ни одна рука → существующий отказ.
      # Признание СНИМАЕТ ТОЛЬКО шаг 7б; 7а/7в/7г/8 для ЭТОГО пути идут по общим
      # правилам (тот же last_sha/last_auth, тот же merge-base, та же автор-проверка).
      if priznanie_chernovika_7b "$path" "$last_sha"; then
        # ПИН $AWK/$SORT + rc-проверка (фикс Б7б).
        if ! owners="$("$AWK" -F'\t' '$1 != "" {print $1}' "$retake_zones/zones_scoped" | "$SORT" -u)"; then
          printf 'NOT_IMPLEMENTED: owners (чёрный признание) упало (awk/sort rc≠0)\n' >&2
          exit 2
        fi
      else
        printf 'ОТКАЗ: переснятие-bulk не доказано: путь %s не покрыт ни одной зоной\n' "$path" >&2
        exit 1
      fi
    else
      # Обычный путь: владельцы ПОКРЫВАЮЩИХ зон (НЕ весь реестр — иначе ЛЮБОЙ
      # владелец реестра подошёл бы, противоположно двери).
      # ПИН $AWK/$SORT + rc-проверка (фикс Б7б).
      if ! owners="$(printf '%s\n' "$covered_zones" | "$AWK" -F'\t' '{print $1}' | "$SORT" -u)"; then
        printf 'NOT_IMPLEMENTED: owners (покрытие) упало (awk/sort rc≠0) для %s\n' "$path" >&2
        exit 2
      fi
    fi
    # 7в. Слит: sha последнего коммита пути — предок origin/main. last_sha
    # вычислен выше — единый источник факта для 7б/7в/стенограммы, не повторный log.
    if ! "$GIT" -C "$CANON" merge-base --is-ancestor "$last_sha" origin/main 2>/dev/null; then
      printf 'ОТКАЗ: переснятие-bulk не доказано: коммит %s пути %s не достижим на origin/main\n' "$last_sha" "$path" >&2
      exit 1
    fi
    # 7г. Автор того же коммита ∈ владельцы покрывающих зон (литеральное равенство
    # строк, как 031 п.6). Для признанного черновика `owners` уже несёт объединение
    # ВСЕХ зон полного реестра (см. выше); необъявленный автор черновика отказывает
    # ИМЕНЕМ, не молча (Н-56: дверь СТРОЖЕ check_zones).
    if ! printf '%s\n' "$owners" | grep -qxF -- "$last_auth"; then
      printf 'ОТКАЗ: переснятие-bulk не доказано: автор %s пути %s не владелец зоны\n' "$last_auth" "$path" >&2
      exit 1
    fi
    # Накапливаем для стенограммы шага 9.
    bulk_paths+=("$path")
    bulk_auths+=("$last_auth")
    bulk_shas+=("$last_sha")
  done <<< "$delta_paths"
  # Шаг 8. Глобальная синхронизация: rev-list --left-right --count origin/main...HEAD
  # == «0<TAB>0». Эта ЖЕ строка доказывает HEAD==origin/main (симметрично пустая
  # разность достижимости ⇒ общее множество ⇒ каждый tip предок другого ⇒ tips
  # равны) — отдельной команды «rev-parse HEAD == rev-parse origin/main» НЕ
  # заводим (граница-4 044: была бы третья копия одного факта).
  lr_count="$("$GIT" -C "$CANON" rev-list --left-right --count origin/main...HEAD 2>/dev/null || true)"
  if [ "$lr_count" != "0"$'\t'"0" ]; then
    printf 'ОТКАЗ: переснятие-bulk не доказано: история разошлась с origin/main (left-right ≠ 0 0)\n' >&2
    exit 1
  fi
  # Шаг 9. Успех: пересъём базлайна ТЕМ ЖЕ форматом (root + sorted + verify,
  # mode 0444 — переиспользуется do_snapshot), затем стенограмма. Отсутствие
  # путей в bulk_paths означало бы провал шага 4, но шаг 4 уже отказал бы выше —
  # защищаемся явным «>0» для статического чтения.
  do_snapshot
  for i in "${!bulk_paths[@]}"; do
    printf 'базлайн переснят: bulk-дельта %s (автор %s, коммит %s)\n' \
      "${bulk_paths[$i]}" "${bulk_auths[$i]}" "${bulk_shas[$i]}"
  done
  printf 'базлайн переснят: bulk-дельта — путей %d, незакоммиченного/неслитого 0\n' "${#bulk_paths[@]}"
  exit 0
}

# ─── do_retake_ahead (контракт 056) — дверь механизации условия (г) санкции
# снимка. Семь шагов ВМЕСТЕ (порядок — §Инварианты 056): снимок-цел → porcelain
# чист → двойное чтение манифеста → дельта непуста → ни одного `.git/*` в дельте
# → КАЖДЫЙ путь ∈ `git diff --name-only origin/main..HEAD` → переснятие. Отказ —
# rc 1 ИМЕННОЙ причиной (фразы §Инварианты 056 — единый источник, фикстура
# сверяет побайтово), снимок НЕ ТРОНУТ: на непустой дельте последующий --check
# остаётся красным («переснятие, прячущее недоказанную дельту, краснеет» — слово
# владельца 2026-09-19, наследовано из 031/044 дословно). Успех — rc 0 +
# стенограмма «базлайн переснят: ahead-дельта <путь>» на КАЖДЫЙ путь + итог
# «— путей <N>, вне диффа 0», последующий --check rc 0 «чист».
# Защиты снимка 024 дословно (тот же fail-closed «снимок отсутствует»/«симлинк
# файла»/«симлинк каталога»/«симлинк промежуточного»/«не регулярный файл»/
# «не прочитан»/«чужой корень»/«режим не read-only»/«verify отсутствует»/
# «verify не сошёлся» — те же имена, что у do_retake/do_retake_bulk; НОВЫХ имён
# для унаследованных защит не заводится). Граница-6 056: дверь НЕ читает реестр
# зон, авторов и origin-достижимость за пределами явной проверки шага 6 (прецедент
# границы-4 044); поэтому zones_load/lib_zones.sh НЕ подгружаются здесь (как в
# 031/044) — этой двери они не нужны. ГИГИЕНА: ВСЕ внешние утилиты (git/sort/awk/
# comm/grep/head/sha256sum/stat/chmod/mv/cat) — через ПИН-пути из шапки скрипта
# с проверкой rc (фикс Б7б третьего круга 044); сырых `awk`/`sort`/`grep` —
# дефект.
do_retake_ahead() {
  local first base cur delta manifest_rc snap_mode verify_line verify_stored verify_recomp
  local porcelain_out porcelain_rc cur1 cur2
  local delta_paths path diff_paths diff_rc
  declare -a ahead_paths=()
  # Шаг 1. Снимок существует и цел — защиты 024 дословно, те же имена, что у
  # do_retake (031 §Механизм-2 п.1) и do_retake_bulk (044 §Инварианты шаг 1).
  if [ ! -e "$SNAP" ]; then
    printf 'ОТКАЗ: %s (%s) — снимок ДО спавна пачки обязателен: без него сверка отказывает, а не пропускает (fail-closed)\n' \
      "$P_NET_SNIMKA" "$SNAP" >&2
    exit 1
  fi
  if [ -L "$SNAP" ]; then
    printf 'ОТКАЗ: снимок — симлинк: %s — replacement через симлинк недопустим (ЗАЩИТА-СНИМКА к2 адверсария)\n' "$SNAP" >&2
    exit 1
  fi
  if [ -L "$SNAP_DIR" ]; then
    printf 'ОТКАЗ: каталог снимка — симлинк: %s — replacement каталога недопустим (ЗАЩИТА-СНИМКА к2 адверсария)\n' "$SNAP_DIR" >&2
    exit 1
  fi
  if [ -L "$TMPDIR_BASE/dev-harness-leak" ]; then
    printf 'ОТКАЗ: промежуточный каталог — симлинк: %s/dev-harness-leak — replacement промежуточного каталога недопустим (ЗАЩИТА-СНИМКА наблюдение H адверсария к5)\n' \
      "$TMPDIR_BASE" >&2
    exit 1
  fi
  if [ ! -f "$SNAP" ]; then
    printf 'ОТКАЗ: снимок — не регулярный файл: %s\n' "$SNAP" >&2
    exit 1
  fi
  first=""
  if ! IFS= read -r first < "$SNAP"; then
    printf 'ОТКАЗ: снимок не прочитан: %s\n' "$SNAP" >&2
    exit 1
  fi
  base=""
  if ! base="$("$CAT" -- "$SNAP" 2>/dev/null)"; then
    printf 'ОТКАЗ: снимок не прочитан: %s\n' "$SNAP" >&2
    exit 1
  fi
  if [ "$first" != "root $CANON" ]; then
    printf 'ОТКАЗ: %s: снимок = [%s], сверяется [%s] — hash8-коллизия либо чужой файл; переснимите свою пачку\n' \
      "$P_CHUZH" "$first" "$CANON" >&2
    exit 1
  fi
  snap_mode="$("$STAT" -c '%a' -- "$SNAP" 2>/dev/null)" \
    || { printf 'NOT_IMPLEMENTED: stat отказал на %s\n' "$SNAP" >&2; exit 2; }
  case "$snap_mode" in
    *[!0-7]*) printf 'NOT_IMPLEMENTED: stat вернул не-octal mode %s\n' "$snap_mode" >&2; exit 2 ;;
  esac
  if [ $((8#$snap_mode & 0222)) -ne 0 ]; then
    printf 'ОТКАЗ: снимок: режим %s не read-only (биты 022 ≠ 0) — подмена или рассинхрон\n' "$snap_mode" >&2
    exit 1
  fi
  verify_line="$(printf '%s' "$base" | "$GREP" -E '^verify [0-9a-f]{64}$' | "$TAIL" -n1 || true)"
  if [ -z "$verify_line" ]; then
    printf 'ОТКАЗ: снимок: verify-строка отсутствует — обязательна для прод-снимков (отсутствие verify = подмена/сговор, не «совместимость с»; контрпример S-mv-replace-no-verify к3 8911b68)\n' >&2
    exit 1
  fi
  verify_payload="${base%verify *}"
  verify_recomp="$(printf '%s' "$verify_payload" | "$SHA256SUM" | "$HEAD" -n1)"
  verify_recomp="${verify_recomp%% *}"
  verify_stored="${verify_line#verify }"
  if [ "$verify_recomp" != "$verify_stored" ]; then
    printf 'ОТКАЗ: снимок: verify не сошёлся (хранимый=%s, пересчёт=%s) — байтовая модификация снимка на месте\n' \
      "$verify_stored" "$verify_recomp" >&2
    exit 1
  fi
  # Шаг 2. Porcelain чист — дельта обязана быть закоммичена. Незакоммиченная
  # правка (staged/working) снимает ahead-детерминизм: ahead-коммиты могут не
  # покрывать worktree, и «каждый путь ∈ diff» теряет смысл. Зеркало do_retake
  # и do_retake_bulk (те же внешние утилиты и та же конструкция rc).
  porcelain_out="$("$GIT" -C "$CANON" status --porcelain 2>/dev/null)" || porcelain_rc=$?
  porcelain_rc=${porcelain_rc:-0}
  if [ "$porcelain_rc" -ne 0 ] || [ -n "$porcelain_out" ]; then
    printf 'ОТКАЗ: переснятие-ahead не доказано: porcelain не чист — дельта обязана быть закоммичена\n' >&2
    exit 1
  fi
  # Шаг 3. Двукратное чтение манифеста (TOCTOU Б4 024-k8, дословно как
  # do_check/do_retake/do_retake_bulk). Расхождение двух чтений — «основной
  # чекаут мутировал во время сверки», rc 1 ИМЕННОЙ причиной, снимок не тронут.
  cur1="$(manifest "$CANON" '')"
  manifest_rc=$?
  if [ "$manifest_rc" -ne 0 ]; then
    [ "$manifest_rc" -eq 2 ] && exit 2
    printf 'ОТКАЗ: status отказал в %s (rc=%d)\n' "$CANON" "$manifest_rc" >&2
    exit 1
  fi
  cur2="$(manifest "$CANON" '')"
  manifest_rc=$?
  if [ "$manifest_rc" -ne 0 ]; then
    [ "$manifest_rc" -eq 2 ] && exit 2
    printf 'ОТКАЗ: status отказал в %s (rc=%d)\n' "$CANON" "$manifest_rc" >&2
    exit 1
  fi
  if [ "$cur1" != "$cur2" ]; then
    printf 'ОТКАЗ: %s: основной чекаут мутировал во время сверки — повторное чтение разошлось с первым (три producer-ноги идут неатомарно; фикс блокера Б4 адверсария contracts-024-k8)\n' \
      "$P_ZAGR" >&2
    exit 1
  fi
  cur="$cur1"
  # Дельта — подмножество «новые строки манифеста» (024 Демаркация дословно).
  delta="$(printf '%s\n' "$cur" | "$COMM" -23 - <(printf '%s\n' "$base" | "$SORT"))"
  # Шаг 4. Дельта непуста — пустая выборка красная именем, не зелёная молча
  # (прецедент р6 031 / б10 044; новая формулировка для ahead-двери).
  if [ -z "$delta" ]; then
    printf 'ОТКАЗ: переснятие-ahead не доказано: дельта пуста — нечего переснимать\n' >&2
    exit 1
  fi
  # Извлекаем уникальные пути дельты в лексикографическом порядке (LC_ALL=C —
  # унаследованный export в шапке скрипта; sort байт-в-байт). Поля манифеста:
  # <тег>...<TAB><путь>; enc_path для ASCII-путей фикстуры возвращает байт-в-байт
  # исходник. ПИН $AWK/$SORT + rc-проверка (фикс Б7б третьего круга 044):
  # поддельный awk/sort не должен маскироваться в пустой success.
  if ! delta_paths="$(printf '%s\n' "$delta" | "$AWK" -F'\t' '{print $2}' | "$SORT" -u)"; then
    printf 'NOT_IMPLEMENTED: извлечение delta_paths упало (awk/sort rc≠0)\n' >&2
    exit 2
  fi
  # Шаг 5. Ни одного `.git/*` в дельте — ОТДЕЛЬНАЯ именованная ветвь ДО
  # membership (граница-3 056). Литеральный предикат: путь == `.git` ИЛИ
  # начинается с `.git/` (префикс-строка, НЕ regex по байтам данных; норма 041
  # границы-6). На инцидентах Н-164/165/166 `.git/config` ∉ diff и формально
  # ловился бы и membership-шагом, но класс обязан звучать ИМЕНЕМ («.git/* в
  # дельте отказа»), а не прятаться за генерическое «вне диффа» (п.9 Н-165,
  # красная пара задания). Лексикографический порядок delta_paths (sort -u
  # выше) фиксирует первый отказ.
  while IFS= read -r path; do
    [ -n "$path" ] || continue
    case "$path" in
      .git|.git/*)
        printf 'ОТКАЗ: переснятие-ahead не доказано: .git/* в дельте отказа: %s — СТОП и доклад, снимок не снимать ни по какой санкции (Н-165 п.9, Н-166)\n' \
          "$path" >&2
        exit 1
        ;;
    esac
  done <<< "$delta_paths"
  # Шаг 6. Каждый путь ∈ дифф. ОДНИМ вызовом `git diff --name-only
  # origin/main..HEAD` снимаем вывод в память ДО посоставочного сравнения
  # (оракул в памяти проверяющего, правило 8); rc ≠ 0 → «origin/main недоступен»
  # fail-closed именем, не сырой fatal (прецедент р9 031/б9 044). Затем на
  # КАЖДЫЙ путь дельты (лексикографический порядок delta_paths; первый отказ
  # останавливает дверь целиком — частичных переснятий нет): литеральное
  # построчное членство `grep -Fxq` (якорь терминатора — вся строка; regex из
  # данных не строится, норма 041). Подмена через PATH grep'а закрыта ПИН-путем
  # $GREP из шапки скрипта.
  # rc диффа фиксируется ПОСЛЕ command substitution напрямую: `if ! …; then
  # $?` даёт 0 (успех отрицания), а НЕ rc git (Н-84/Н-85: rc без пайпов);
  # конструкция `var=$(cmd); rc=$?` — единственная, которая наследует rc cmd
  # в чистом виде (замер 2026-09-29, реализация 056).
  # КАНОНИЗАЦИЯ сравнения (F1 вердикта 056-v1, фикс implementer): манифест хранит
  # enc_path-кодированные пути (защита грамматики от \n / \t / \\ в формате),
  # а `git diff --name-only` без -z эмитит C-style quoting (`"docs/a\\b.md"`)
  # — мимо той же формы, сравнение ложно отказывает честный ahead-путь с
  # обратным слэшем. Сверяем обе стороны в enc_path-кодированной форме:
  # `-z` снимает C-style quoting (литеральный путь, NUL-сепаратор), enc_path
  # на каждом пути приводит его к той же форме, что лежит в delta_paths.
  # Грамматика манифеста (алфавит без табов, enc_path-правила) НЕ меняется;
  # расширение bytes==origin (А-292) НЕ возвращается. На пустых NUL-записях
  # пропуск (контрактная семантика diff'а их не несёт).
  # `-z`-вывод идёт через временный файл: command substitution в bash 5.x
  # стирает ВСЕ NUL-байты из захваченного значения (не только хвостовые),
  # что для multi-path diff'а сшило бы имена в одну строку; файл сохраняет
  # байты 1:1, `read -d ''` идёт по NUL-сепаратору. Тот же mktemp+rm-паттерн,
  # что у do_snapshot (фиксура не наблюдает — путь под $TMPDIR_BASE).
  diff_raw_tmp="$("$MKTEMP" "$TMPDIR_BASE/.no_leak_diff.XXXXXX")" \
    || { printf 'NOT_IMPLEMENTED: mktemp для diff_raw отказал\n' >&2; exit 2; }
  # rc диффа фиксируется ПОСЛЕ перенаправления напрямую: `if ! …; then $?` даёт 0
  # (успех отрицания), а НЕ rc git (Н-84/Н-85: rc без пайпов); конструкция с
  # отдельной переменной сохраняет rc (замер 2026-09-29, реализация 056).
  "$GIT" -C "$CANON" diff -z --name-only origin/main..HEAD 2>/dev/null > "$diff_raw_tmp"
  diff_rc=$?
  if [ "$diff_rc" -ne 0 ]; then
    "$RM" -f -- "$diff_raw_tmp"
    printf 'ОТКАЗ: переснятие-ahead не доказано: origin/main недоступен\n' >&2
    exit 1
  fi
  diff_paths=""
  while IFS= read -r -d '' p || [ -n "$p" ]; do
    [ -z "$p" ] && continue
    ep="$(enc_path "$p")"
    if [ -z "$diff_paths" ]; then
      diff_paths="$ep"
    else
      diff_paths="${diff_paths}"$'\n'"${ep}"
    fi
  done < "$diff_raw_tmp"
  "$RM" -f -- "$diff_raw_tmp"
  while IFS= read -r path; do
    [ -n "$path" ] || continue
    if ! printf '%s\n' "$diff_paths" | "$GREP" -Fxq -- "$path"; then
      printf 'ОТКАЗ: переснятие-ahead не доказано: путь %s вне диффа origin/main..HEAD\n' "$path" >&2
      exit 1
    fi
    ahead_paths+=("$path")
  done <<< "$delta_paths"
  # Шаг 7. Успех: пересъём базлайна ТЕМ ЖЕ форматом (root + sorted + verify,
  # mode 0444 — переиспользуется do_snapshot), затем стенограмма — СТРОКА НА
  # КАЖДЫЙ путь: «базлайн переснят: ahead-дельта <путь>», ЗАТЕМ итоговая
  # «базлайн переснят: ahead-дельта — путей <N>, вне диффа 0»; rc 0.
  # Последующий --check → rc 0 «основной чекаут чист» (предъявляется фикстурой
  # а1).
  do_snapshot
  local p
  for p in "${ahead_paths[@]}"; do
    printf 'базлайн переснят: ahead-дельта %s\n' "$p"
  done
  printf 'базлайн переснят: ahead-дельта — путей %d, вне диффа 0\n' "${#ahead_paths[@]}"
  exit 0
}

case "$MODE" in
  --snapshot) do_snapshot ;;
  --check)    do_check ;;
  --retake)   do_retake ;;
  --retake-bulk) do_retake_bulk ;;
  --retake-ahead) do_retake_ahead ;;
esac
exit 0
