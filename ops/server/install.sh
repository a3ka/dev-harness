#!/usr/bin/env bash
# ops/server/install.sh — установщик серверной обвязки из репо (контракт 074).
#
# Единый источник — ops/server/ в этом дереве; установленное == репо (sha256
# по каждому из 10 файлов). Подкоманды (ровно одна):
#   user  — копирует ops/server/user/orch-loop в $HOME/bin/orch-loop,
#           режим 755, перечитывает sha256 адресата против источника (rc 0 /
#           rc 1 с именем файла);
#   root  — копирует ops/server/root/orch-peak в /usr/local/sbin/orch-peak
#           (755, root:root) и 8 systemd-юнитов в /etc/systemd/system/
#           (644, root:root), перечитывает sha256 каждого; euid-гард под
#           harness отказывает rc 1 с фразой «root-часть требует euid 0»
#           ДО любых записей; при копировании bootstrap-библиотеки
#           lib_session.sh → <SBIN_DST>/lib_session.sh (644, root:root) пишет
#           её sha256-манифест <адресат>.sha256 (444, root:root) — доверенная
#           запись root-bootstrap orch-peak (И-1; А-1 круга 5); ПОСЛЕ
#           sha256-петли (контракт 081, И-1/И-2)
#           ставит `chattr +i` на <OPS_SERVER_MAIN>/.git/config (по умолчанию
#           /home/harness/dev-harness), если в config уже выполнены оба
#           предусловия — core.hooksPath ∈ {.githooks, realpath(<MAIN>/.githooks)}
#           и branch.autoSetupMerge=false (И-2). Предусловие нарушено — rc 1
#           ДО какого-либо chattr. Шов OPS_SERVER_MAIN (инвариант 6 074).
#           Контракт 093 И-6b: ДО копий сохраняет снимок ПРЕДЫДУЩЕЙ
#           установленной версии (orch-peak + lib_session.sh + 8 юнитов,
#           побайтово, атомарной заменой каталога) в
#           ${OPS_SERVER_ROLLBACK_BACKUP-<SBIN_DST>/.rollback} — со второй
#           установки (первой снимать нечего). Контракт 093 И-3: ПОСЛЕ
#           sha256-петли и блокировки провизионит system-user orchagent
#           (идемпотентно, БЕЗ группы harness — Рв2-6), /var/lib/orch-agent
#           (владелец orchagent), узкое sudoers-правило
#           /etc/sudoers.d/orch-agent-launcher (harness → orchagent
#           NOPASSWD для launcher-паттерна: workshop под uid агента через
#           `sudo -nu orchagent`) и — v2, Рв2-6 — исполняемый код агента
#           в /opt/orch-agent (зеркальная копия доверенного чекаута
#           OPS_SERVER_MAIN, rsync -a --delete --delete-excluded, root:root,
#           БЕЗ .env* (stale .env/.env.*/.ssh у получателя не переживают
#           повторную установку — adversary 093-v4): публикационный токен
#           агенту недоступен, И-4; пользовательские пути станции не
#           используются) — ТОЛЬКО в
#           производственном контуре (нет швов OPS_SERVER_SBIN_DST/
#           OPS_SERVER_ETC_DST); в шов-мире провизионинг ИДЕНТИЧНОСТИ
#           пропускается (тест-мир строит её сам, шимами getent/sudo
#           — 085), а провизионинг КОДА агента достижим в шов-мире при
#           ЯВНОМ шове OPS_SERVER_AGENT_ROOT (тест-шов поведенческой
#           клетки 9, adversary 093-v3: no-copy мутант обязан быть
#           различим в toy-мире, иначе клетка — только grep). Швы
#           OPS_SERVER_AGENT_USER / OPS_SERVER_AGENT_HOME
#           переопределяют идентичность; по умолчанию orchagent /
#           /var/lib/orch-agent. Шов OPS_SERVER_AGENT_ROOT переопределяет
#           корень кода агента (по умолчанию /opt/orch-agent).
#   verify — только читает: побайтно сверяет все 10 адресатов с источниками;
#             все равны — rc 0 и «сверка: 10/10»; любое расхождение — rc 1
#             с stderr «ОТКАЗ: расхождение <путь>».
#   verify-start — проверить, что поставленный юнит orch-peak@0 (или иное
#             имя через шов OPS_SERVER_UNIT) ЗАВЕРШИЛ НОВЫЙ запуск ЭТОЙ
#             пробы (контракт 093 v2, Рв2-5: юнит — ONESHOT, после успеха
#             ActiveState=inactive — НОРМА, не сбой): сам выдаёт
#             systemctl restart, затем требует Result=success И свежий
#             ExecMainExitTimestamp (позже момента запуска пробы — старый
#             успех за новый запуск не считается); rc 0 — завершён
#             успешно, свежий запуск; rc 1 — именованный отказ с указанием
#             имени юнита. И-6a контракта 093.
#   rollback — побайтно восстановить предыдущую установленную версию
#             (root-часть) из ${OPS_SERVER_ROLLBACK_BACKUP-<каталог>}/ :
#             orch-peak + lib_session.sh + 8 юнитов (что есть в снимке),
#             затем САМ выполнить `systemctl daemon-reload` и `systemctl
#             restart ${OPS_SERVER_UNIT-orch-peak@0}` (находка 2 круга 2:
#             без daemon-reload откат не активирует старый юнит) и
#             ДОКАЗАТЬ ЗАВЕРШЕНИЕ НОВОГО запуска тем же критерием oneshot
#             (Result=success И свежий ExecMainExitTimestamp позже T0
#             отката; ActiveState=inactive — норма). rc 0 — откат успешен
#             и юнит завершил новый запуск успешно; rc 1 — именованный
#             отказ (нет каталога/снимка, расхождение, запуск не завершён
#             успехом или не свеж); rc 2 — нет systemctl. И-6b, Рв2-5.
#
#   validators — поставить СТАНДАРТНЫЕ ВАЛИДАТОРЫ станции (контракт 189): читает
#           пины ops/server/validators.tsv (<инструмент><TAB><версия><TAB><sha256|->),
#           скачивает официальный архив релиза, сверяет sha256 РАСПАКОВАННОГО бинаря с
#           пином ДО установки и кладёт бинарь в
#           ${OPS_SERVER_VALIDATORS_DEST-$HOME/.local/state/dev-harness/validators}/<инструмент>/<версия>/<инструмент>
#           (755). Расхождение sha256 с пином — ИМЕНОВАННЫЙ отказ rc 1, и НИЧЕГО не
#           устанавливается (сверка всех строк идёт до установки). Строки с «-» —
#           пакеты python (версия), у них нет бинаря: установка не требуется.
#           verify дополнительно сверяет пины ↔ установленное (если валидаторы
#           установлены; станция без установки — не расхождение, а «не установлены»).
#
#   artifacts — поставить ЛОКАЛЬНОЕ ХРАНИЛИЩЕ АРТЕФАКТОВ CI станции (контракт 196):
#           euid-гард ДО любых записей (не-root — rc 1 «ОТКАЗ: artifacts-часть требует
#           euid 0»), затем предусловия ДО записей (четыре источника в ops/server/
#           — чистильщик, два юнита, drop-in моб-раннера — и учётные записи владельцев
#           корней getent'ом); копии с sha256-перечитыванием: скрипт →
#           <SBIN_DST>/ci-artifacts-clean (755 root:root), юниты ci-artifacts-clean
#           .service/.timer → <ETC_DST> (644 root:root); корни /var/lib/ci-artifacts
#           идемпотентно по факту станции (корни созданы оператором: база root:root
#           0755, корни репо 2750 с владельцами швов — существующий верный корень
#           принимается БЕЗ chown/chmod, расходящийся — именованный отказ);
#           drop-in'ы моб-раннеров (gh-runner-complior, gh-runner-complior-2) ставятся
#           по наличию юнита в <ETC_DST> (юнита нет — drop-in не ставится, это не
#           ошибка) и ДО daemon-reload; затем daemon-reload и
#           `enable --now ci-artifacts-clean.timer`. rc 0 — «установлено: ci-artifacts…».
#           verify дополнительно сверяет тройку (скрипт, service, timer) и корни репо
#           ПОБАЙТНО/ПО СВОЙСТВАМ; не установлено вовсе — rc 0 «ci-artifacts: не
#           установлены» (не расхождение, прецедент 189).
#
#   mob-tmpdir — TMPDIR моб-раннеров (боли Complior-mob, предмет 216):
#           euid-гард ДО любых записей (не-root — rc 1 «ОТКАЗ: mob-tmpdir
#           требует euid 0»), предусловия ДО записей (два источника drop-in'ов,
#           учётная запись владельца, корень моб-раннера — факт станции, его
#           chown/chmod не делается). По НАЛИЧИЮ юнита раннера в <ETC_DST>
#           (юнита нет — не применимо, это не ошибка, как у drop-in'ов 196):
#           каталог <MOBTMP_ROOT>/tmp1|tmp2 (владелец <владелец>, 700; создаётся
#           сразу в режиме 700, владелец ставится без следования по симлинку —
#           гонка в каталоге harness не отдаёт harness'у чужие файлы) и
#           drop-in <ETC_DST>/<юнит>.service.d/tmpdir.conf — байт-в-байт из
#           репо (Environment=TMPDIR=…, своё tmp-имя у каждого раннера),
#           644 root:root, с sha256-перечитыванием; затем daemon-reload
#           (рестарт раннеров, чтобы TMPDIR вступил в силу, — действие
#           оператора при простое раннеров). rc 0 — «установлено: mob-tmpdir …».
#           verify дополнительно сверяет drop-in'ы ПОБАЙТНО и каталоги ПО
#           СВОЙСТВАМ; юнитов нет — «не применимо» (не расхождение).
#
#   stend-avto — предмет 254 (STEND-AVTO: main бэка/моба → проверенный стенд):
#           ОПТ-IN установка файлов и юнитов, БЕЗ enable/start (включение и
#           запуск — оператор после станционной приёмки, И6). Копии: точка
#           входа <BIN_DST>/stend-avto (755), рантайм и юниты — из
#           <SRC_ROOT>/stend/ в <STEND_DST> (дерево файлов; 755 для файлов,
#           у которых в источнике бит исполнения У ВЛАДЕЛЬЦА — их зовёт
#           сервис как программы, 644 для прочих) и его .service/.timer —
#           в <STEND_UNIT_DST> (644, плоско, по имени).
#           Каждая копия атомарна (tmp + mv) и перечитывается sha256 против
#           источника (расхождение — именованный отказ rc 1). Ничего не
#           включается, не запускается и не удаляется: живой F0
#           (stand-f0-tunnel), expo-qr-go и прочие юниты не ставятся, не
#           редактируются и не останавливаются (И6). Состояние стенда
#           (stateDir) оператор создаёт сам и кладёт туда принятую пару.
#           В дерево рантайма входит и СВОЙ tunnel стенда (И11):
#           stend-avto-tunnel (запуск именованного tunnel'а — id и приватный
#           файл токена из файла параметров) и его юнит
#           stend-avto-tunnel.service — отдельный от stand-f0-tunnel; он
#           тоже НЕ включается автоматически.
#           Слой агента стенда (257) — часть того же инвентаря: каталог
#           <SRC_ROOT>/stend/agent/ (CLI агента, канон грамматики профиля,
#           точка входа стенда, переходник корневого пути модели) копируется
#           тем же правилом — sha256 и режим каждой копии, второй установщик
#           не нужен; порча любого файла или режима agent/ краснит
#           verify-stend-avto отдельно.
#   verify-stend-avto — только читает: побайтно сверяет установленную точку
#           входа, рантайм и юниты с источниками И сверяет режим каждой
#           копии (755 для файлов с битом исполнения у владельца в источнике,
#           644 для прочих); все равны — rc 0 и «сверка stend-avto: N/N»;
#           любое расхождение (правка, порча, недокачанный файл, сбитый
#           режим) — rc 1 с stderr «ОТКАЗ: расхождение <путь>».
#
# Швы (инвариант 6): OPS_SERVER_SRC (умолчание — каталог скрипта), адресаты
# OPS_SERVER_BIN_DST / OPS_SERVER_SBIN_DST / OPS_SERVER_ETC_DST, и OPS_SERVER_MAIN
# (081 — корень основного чекаута, по умолчанию /home/harness/dev-harness).
# Швы 189: OPS_SERVER_VALIDATORS_DEST (корень установки валидаторов) и
# OPS_SERVER_VALIDATORS_ARCHIVES (каталог с готовыми архивами официальных релизов;
# по умолчанию пусто — установщик сам скачивает архив по сети).
# Швы 196: OPS_SERVER_CI_ARTIFACTS (корень хранилища артефактов, по умолчанию
# /var/lib/ci-artifacts), OPS_SERVER_CI_ARTIFACTS_MOB_OWNER (harness),
# OPS_SERVER_CI_ARTIFACTS_BACK_OWNER (ci-back), OPS_SERVER_CI_ARTIFACTS_GROUP
# (harness), OPS_SERVER_SYSTEMCTL (система инициации, по умолчанию systemctl).
# Швы mob-tmpdir: OPS_SERVER_MOB_TMP (корень tmp-каталогов) и
# OPS_SERVER_MOB_TMP_OWNER (владелец каталогов); шов systemctl — общий.
# При шве скрипт не читает и не пишет умолчальный путь того же шва.
# Швы OPS_SERVER_AGENT_USER / OPS_SERVER_AGENT_HOME (093, И-3) переопределяют
# идентичность пользователя-агента; install.sh root провизионит их идемпотентно.
# Шов OPS_SERVER_AGENT_ROOT (093, И-3 v2, Рв2-6) переопределяет корень
# исполняемого кода агента (по умолчанию /opt/orch-agent).
# Швы 254 (STEND-AVTO): OPS_SERVER_STEND_DST (корень рантайма стенда, по
# умолчанию $HOME/.local/state/dev-harness/stend) и OPS_SERVER_STEND_UNIT_DST
# (адресат юнитов стенда, по умолчанию $HOME/.config/systemd/user — юниты
# пользовательские, системные права не нужны).
#
# Коды возврата:
#   0 — успех (или сверка чиста);
#   1 — именованный отказ (запись/расхождение/euid), в stderr имя файла или
#       путь;
#   2 — нечем проверить (NOT_IMPLEMENTED: …; нет sha256sum / нет источника).

set -u

# ── корни и швы ──────────────────────────────────────────────────────────────
SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
SRC_ROOT="${OPS_SERVER_SRC:-$SELF_DIR}"
# Швы-адресаты (инвариант 6): ${VAR-…} — пустая строка = значение (намеренный пустой OPS_SERVER_BIN_DST/ETC_DST/SBIN_DST = путь по умолчанию); источник SRC остаётся с :-(отсутствие SRC = дефолт).
BIN_DST="${OPS_SERVER_BIN_DST-$HOME/bin}"
SBIN_DST="${OPS_SERVER_SBIN_DST-/usr/local/sbin}"
ETC_DST="${OPS_SERVER_ETC_DST-/etc/systemd/system}"
# Один харнесс (слово владельца 2026-10-16): установка на ЛЮБУЮ машину — репо и пользователь
# берутся из места установки, а не из имён станции. Корень репо — два уровня над этим файлом.
REPO_ROOT="$(cd "$SELF_DIR/../.." && pwd)"
TARGET_USER="${OPS_SERVER_USER-$(stat -c %U "$REPO_ROOT")}"   # владелец чекаута = пользователь цикла
USER_CONF="${OPS_SERVER_USER_CONF-$HOME/.config/dev-harness/ops.env}"
MACHINE_CONF="${OPS_SERVER_MACHINE_CONF-/etc/dev-harness/ops.env}"
MAIN_DST="${OPS_SERVER_MAIN-$REPO_ROOT}"
UNITS='orch-peak@.service orch-peak-warn.timer orch-peak-stop.timer orch-peak-start.timer orch-peak-reenable.timer orch-peak-reenable.service orch-ctx.timer'
# Юнит страховки обзора архитектуры (контракт 186, §Предмет 6): таймер недели
# диспатчит orch-peak@architecture.service — сигнал «страховочный timer», первичным
# триггером он не становится. Ставится тем же root-проходом и сверяется тем же
# verify; список прежних юнитов выше не переписывается.
UNITS="$UNITS orch-architecture.timer"
# Контракт 093 И-6b: каталог предыдущей версии для rollback.
STATE_BACKUP_DIR="${OPS_SERVER_ROLLBACK_BACKUP-$SBIN_DST/.rollback}"
# Контракт 093 И-3: идентичность пользователя-агента (idempotent provisioning) — ОПЦИЯ: только при
# явном OPS_SERVER_AGENT_USER. По умолчанию агент работает под пользователем машины (решение
# владельца: orchagent не включается).
AGENT_USER="${OPS_SERVER_AGENT_USER-}"
AGENT_HOME="${OPS_SERVER_AGENT_HOME-/var/lib/orch-agent}"
SUDOERS_DROP="${OPS_SERVER_SUDOERS_DROP-/etc/sudoers.d/orch-agent-launcher}"
# Контракт 093 И-3 (Рв2-6, v2): корень исполняемого кода агента.
AGENT_ROOT="${OPS_SERVER_AGENT_ROOT-/opt/orch-agent}"
# Контракт 189: стандартные валидаторы станции. Пины — единственный источник
# (ops/server/validators.tsv); тот же файл читают scripts/validate_std.sh и
# scripts/validate_std_json.py. Корень установки — по умолчанию путь контракта.
VALIDATORS_PINS="$SRC_ROOT/validators.tsv"
VALIDATORS_DEST="${OPS_SERVER_VALIDATORS_DEST-$HOME/.local/state/dev-harness/validators}"
VALIDATORS_ARCHIVES="${OPS_SERVER_VALIDATORS_ARCHIVES-}"
# Временный каталог установки (глобальный: к нему обращается trap на выходе).
VALIDATORS_TMP=""
# ── контракт 196: локальное хранилище артефактов CI станции ──────────────────
# Швы адресатов и владельцев; умолчания — факт станции 2026-11-16 (корни уже
# созданы оператором: база root:root 0755, корни репо 2750 с владельцами швов).
CIART_ROOT="${OPS_SERVER_CI_ARTIFACTS-/var/lib/ci-artifacts}"
CIART_MOB_OWNER="${OPS_SERVER_CI_ARTIFACTS_MOB_OWNER-harness}"
CIART_BACK_OWNER="${OPS_SERVER_CI_ARTIFACTS_BACK_OWNER-ci-back}"
CIART_GROUP="${OPS_SERVER_CI_ARTIFACTS_GROUP-harness}"
CIART_SYSTEMCTL="${OPS_SERVER_SYSTEMCTL-systemctl}"
# Перечень юнитов предмета 196 — ОТДЕЛЬНАЯ переменная: строки UNITS= инвентаря
# 074 не трогаются (грабли-074: «таблица пинов == адресаты инвентаря»).
ARTIFACTS_UNITS='ci-artifacts-clean.service ci-artifacts-clean.timer'
# Юниты моб-раннера станции (вне репо): drop-in ставится по наличию юнита.
RUNNER_UNITS='gh-runner-complior gh-runner-complior-2'
# Источники и адресаты предмета 196 (источник — шов OPS_SERVER_SRC, как у 074).
CIART_CLEAN_SRC="$SRC_ROOT/root/ci-artifacts-clean"
CIART_SVC_SRC="$SRC_ROOT/root/systemd/ci-artifacts-clean.service"
CIART_TMR_SRC="$SRC_ROOT/root/systemd/ci-artifacts-clean.timer"
CIART_DROPIN_SRC="$SRC_ROOT/root/gh-runner-complior-ci-artifacts.conf"
CIART_CLEAN_DST="$SBIN_DST/ci-artifacts-clean"
CIART_SVC_DST="$ETC_DST/ci-artifacts-clean.service"
CIART_TMR_DST="$ETC_DST/ci-artifacts-clean.timer"
# TMPDIR моб-раннеров (боли Complior-mob, предмет 216): корень — факт станции
# (WorkingDirectory раннеров — $MOBTMP_ROOT/runner*), chown/chmod корня не
# делается; tmp1/tmp2 и drop-in'ы ставит mob-tmpdir, сверяет verify.
MOBTMP_ROOT="${OPS_SERVER_MOB_TMP-/var/lib/ci-runner}"
MOBTMP_OWNER="${OPS_SERVER_MOB_TMP_OWNER-harness}"
MOBTMP_SYSTEMCTL="${OPS_SERVER_SYSTEMCTL-systemctl}"
MOBTMP_CONF1_SRC="$SRC_ROOT/root/gh-runner-complior-tmpdir.conf"
MOBTMP_CONF2_SRC="$SRC_ROOT/root/gh-runner-complior-2-tmpdir.conf"
# ── контракт 254: STEND-AVTO (станционный стенд main бэка/моба) ───────────────
# Адресаты предметной установки: точка входа — в общий <BIN_DST>, рантайм и
# юниты стенда — в отдельные корни (по умолчанию пользовательские; системные
# права предмету не нужны). Всё ставится ОПТ-IN: enable/start не делаются.
STEND_DST="${OPS_SERVER_STEND_DST-$HOME/.local/state/dev-harness/stend}"
STEND_UNIT_DST="${OPS_SERVER_STEND_UNIT_DST-$HOME/.config/systemd/user}"

# ── зависимости и источник (fail-closed rc 2) ────────────────────────────────
command -v sha256sum >/dev/null 2>&1 \
  || { printf 'NOT_IMPLEMENTED: нет sha256sum\n' >&2; exit 2; }
[ -f "$SRC_ROOT/user/orch-loop" ] && [ -f "$SRC_ROOT/root/orch-peak" ] \
  || { printf 'NOT_IMPLEMENTED: нет источника ops/server (user/orch-loop, root/orch-peak)\n' >&2; exit 2; }

# ── помощники ────────────────────────────────────────────────────────────────
usage() {
  printf 'NOT_IMPLEMENTED: использование: ops/server/install.sh user|root|verify|verify-start|rollback|validators|artifacts|mob-tmpdir|stend-avto|verify-stend-avto\n' >&2
  exit 2
}
die_write() {
  printf 'ОТКАЗ: запись %s\n' "$1" >&2
  exit 1
}
check_one() { # <адресат> <источник> — sha256 адресата vs источник
  [ -f "$1" ] || { printf 'ОТКАЗ: расхождение %s (нет файла)\n' "$1" >&2; return 1; }
  a="$(sha256sum <"$1" | cut -d' ' -f1)"
  b="$(sha256sum <"$2" | cut -d' ' -f1)"
  [ "$a" = "$b" ] || { printf 'ОТКАЗ: расхождение %s\n' "$1" >&2; return 1; }
}
check_mode() { # <адресат> <ожидаемый режим> — режим адресата vs ожидаемый
  local a
  [ -e "$1" ] || { printf 'ОТКАЗ: расхождение %s (нет файла)\n' "$1" >&2; return 1; }
  a="$(stat -c %a -- "$1" 2>/dev/null || printf '')"
  [ "$a" = "$2" ] || { printf 'ОТКАЗ: расхождение %s (режим %s, ожидался %s)\n' "$1" "$a" "$2" >&2; return 1; }
}
# ── контракт 189: стандартные валидаторы (пины — ops/server/validators.tsv) ────
# URL официального архива релиза: <инструмент> <версия> → URL; rc 1 — схема
# загрузки для этого инструмента не объявлена (тихих подмен нет: неизвестный
# инструмент — именованный отказ, а не «скачаю что найду»).
validator_archive_url() {
  case "$1" in
    actionlint)
      printf 'https://github.com/rhysd/actionlint/releases/download/v%s/actionlint_%s_linux_amd64.tar.gz\n' "$2" "$2" ;;
    shellcheck)
      printf 'https://github.com/koalaman/shellcheck/releases/download/v%s/shellcheck-v%s.linux.x86_64.tar.gz\n' "$2" "$2" ;;
    *) return 1 ;;
  esac
}
# Поля строки файла пинов: <инструмент> <версия> <sha256|-> (пустое — поля нет).
validator_pin_fields() { # <строка файла пинов>
  printf '%s\t%s\t%s\n' \
    "$(printf '%s' "$1" | cut -f1)" \
    "$(printf '%s' "$1" | cut -f2)" \
    "$(printf '%s' "$1" | cut -f3)"
}
# Число полей строки пина: формат замкнутый (ровно три) — иначе строка не пин.
validator_pin_nfields() { # <строка файла пинов>
  printf '%s' "$1" | awk -F'\t' '{ print NF }'
}
# Установка валидаторов: сначала сверка ВСЕХ строк пина (архив → распаковка →
# sha256 → сравнение с пином), потом установка сверенных бинарей. Расхождение на
# любой строке — именованный отказ rc 1, и НИЧЕГО не устанавливается.
install_validators() {
  local rc=0 line instrument version pin url name archive found fakt target
  command -v tar >/dev/null 2>&1 || { printf 'NOT_IMPLEMENTED: нет tar\n' >&2; return 2; }
  [ -f "$VALIDATORS_PINS" ] || { printf 'ОТКАЗ: нет файла пинов: %s\n' "$VALIDATORS_PINS" >&2; return 1; }
  VALIDATORS_TMP="$(mktemp -d)" || { printf 'ОТКАЗ: не создан временный каталог\n' >&2; return 1; }
  trap 'rm -rf "$VALIDATORS_TMP"' EXIT
  mkdir -p "$VALIDATORS_TMP/verified" || { printf 'ОТКАЗ: нет каталога %s\n' "$VALIDATORS_TMP/verified" >&2; return 1; }
  while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in ''|'#'*) continue ;; esac
    if [ "$(validator_pin_nfields "$line")" != 3 ]; then
      printf 'ОТКАЗ: строка пина вне формата (ожидаются 3 поля): %s\n' "$line" >&2
      rc=1
      continue
    fi
    IFS="$(printf '\t')" read -r instrument version pin <<< "$(validator_pin_fields "$line")"
    if [ "$pin" = '-' ]; then
      printf 'валидатор %s: пакет python версии %s — установка не требуется\n' "$instrument" "$version"
      continue
    fi
    case "$pin" in
      ''|*[!0-9a-f]*) printf 'ОТКАЗ: пин %s: не sha256 (%s)\n' "$instrument" "$pin" >&2; rc=1; continue ;;
    esac
    [ "${#pin}" -eq 64 ] || { printf 'ОТКАЗ: пин %s: не sha256 (%s)\n' "$instrument" "$pin" >&2; rc=1; continue; }
    url="$(validator_archive_url "$instrument" "$version")" || {
      printf 'ОТКАЗ: %s: схема загрузки не объявлена\n' "$instrument" >&2; rc=1; continue; }
    name="${url##*/}"
    archive="$VALIDATORS_TMP/$name"
    if [ -n "$VALIDATORS_ARCHIVES" ]; then
      if [ ! -f "$VALIDATORS_ARCHIVES/$name" ]; then
        printf 'ОТКАЗ: %s: нет архива %s в %s\n' "$instrument" "$name" "$VALIDATORS_ARCHIVES" >&2
        rc=1
        continue
      fi
      cp -- "$VALIDATORS_ARCHIVES/$name" "$archive" || { printf 'ОТКАЗ: %s: копия архива\n' "$name" >&2; rc=1; continue; }
    else
      command -v curl >/dev/null 2>&1 || { printf 'NOT_IMPLEMENTED: нет curl\n' >&2; return 2; }
      curl -fsSL -o "$archive" "$url" || {
        printf 'ОТКАЗ: %s: архив не скачан: %s\n' "$instrument" "$url" >&2; rc=1; continue; }
    fi
    mkdir -p "$VALIDATORS_TMP/разбор" || { printf 'ОТКАЗ: нет каталога разбора\n' >&2; return 1; }
    tar -xf "$archive" -C "$VALIDATORS_TMP/разбор" || {
      printf 'ОТКАЗ: %s: архив не распакован: %s\n' "$instrument" "$name" >&2; rc=1; continue; }
    found="$(find "$VALIDATORS_TMP/разбор" -type f -name "$instrument" -print -quit)"
    [ -n "$found" ] || {
      printf 'ОТКАЗ: %s: в архиве нет бинаря %s\n' "$instrument" "$name" >&2; rc=1; continue; }
    fakt="$(sha256sum <"$found" | cut -d' ' -f1)"
    if [ "$fakt" != "$pin" ]; then
      printf 'ОТКАЗ: VALIDATOR_PIN: %s: фактический %s ≠ пин %s\n' "$instrument" "$fakt" "$pin" >&2
      rc=1
      continue
    fi
    cp -- "$found" "$VALIDATORS_TMP/verified/$instrument" || { printf 'ОТКАЗ: %s: копия бинаря\n' "$instrument" >&2; rc=1; continue; }
  done < "$VALIDATORS_PINS"
  if [ "$rc" -ne 0 ]; then
    printf 'ОТКАЗ: валидаторы не установлены (расхождение с пином)\n' >&2
    return 1
  fi
  while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in ''|'#'*) continue ;; esac
    IFS="$(printf '\t')" read -r instrument version pin <<< "$(validator_pin_fields "$line")"
    [ "$pin" = '-' ] && continue
    target="$VALIDATORS_DEST/$instrument/$version/$instrument"
    mkdir -p "$(dirname "$target")" || die_write "$(dirname "$target")"
    cp -- "$VALIDATORS_TMP/verified/$instrument" "$target.new.$$" || die_write "$target.new.$$"
    chmod 755 "$target.new.$$" || die_write "$target.new.$$"
    mv -f -- "$target.new.$$" "$target" || die_write "$target"
    printf 'установлен: %s %s → %s\n' "$instrument" "$version" "$target"
  done < "$VALIDATORS_PINS"
  return 0
}
# Сверка пинов валидаторов с установленным (контракт 189): каждый пин обязан совпасть
# с байтами установленного бинаря. Валидаторы не установлены — сверка не выполняется
# (станция без установки — не расхождение, а «не установлены»).
check_validators() {
  local rc=0 line instrument version pin target fakt
  [ -f "$VALIDATORS_PINS" ] || { printf 'ОТКАЗ: нет файла пинов: %s\n' "$VALIDATORS_PINS" >&2; return 1; }
  if [ ! -d "$VALIDATORS_DEST" ]; then
    printf 'валидаторы: не установлены (%s) — сверка пинов не выполнялась\n' "$VALIDATORS_DEST"
    return 0
  fi
  while IFS= read -r line || [ -n "$line" ]; do
    case "$line" in ''|'#'*) continue ;; esac
    IFS="$(printf '\t')" read -r instrument version pin <<< "$(validator_pin_fields "$line")"
    [ "$pin" = '-' ] && continue
    target="$VALIDATORS_DEST/$instrument/$version/$instrument"
    if [ ! -f "$target" ]; then
      printf 'ОТКАЗ: расхождение %s (нет файла)\n' "$target" >&2
      rc=1
      continue
    fi
    fakt="$(sha256sum <"$target" | cut -d' ' -f1)"
    if [ "$fakt" != "$pin" ]; then
      printf 'ОТКАЗ: расхождение %s (sha256 %s ≠ пин %s)\n' "$target" "$fakt" "$pin" >&2
      rc=1
    fi
  done < "$VALIDATORS_PINS"
  [ "$rc" -eq 0 ] && printf 'валидаторы: пины совпали с установленным (%s)\n' "$VALIDATORS_DEST"
  return "$rc"
}
# Контракт 093 И-3: провизионирование пользователя-агента (idempotent).
# Создаёт system-user если отсутствует, /var/lib/orch-agent (владелец агент),
# узкое sudoers-правило для launcher-паттерна. Постусловие: всё на месте,
# sudoers-файл валиден (visudo -c). Любой отказ — rc 1 с именованной причиной.
provision_orchagent() {
  # 1) system-user (idempotent — getent passwd первым).
  if ! getent passwd "$AGENT_USER" >/dev/null 2>&1; then
    command -v useradd >/dev/null 2>&1 \
      || { printf 'NOT_IMPLEMENTED: нет useradd\n' >&2; exit 2; }
    useradd --system --shell /usr/sbin/nologin \
      --home-dir "$AGENT_HOME" --no-create-home "$AGENT_USER" \
      || die_write "useradd $AGENT_USER"
  fi
  # 2) HOME-каталог (владелец агент).
  mkdir -p "$AGENT_HOME" || die_write "mkdir $AGENT_HOME"
  chown "$AGENT_USER:$AGENT_USER" "$AGENT_HOME" 2>/dev/null \
    || die_write "chown $AGENT_HOME"
  chmod 755 "$AGENT_HOME" || die_write "chmod $AGENT_HOME"
  # 3) узкое sudoers-правило для launcher-паттерна: harness может запускать
  # `sudo -nu $AGENT_USER ...` без пароля. Узкое — target-специфичное
  # (только $AGENT_USER), НЕ «NOPASSWD: ALL» без адресата. Содержимое
  # отделяется от других sudoers-файлов и валидируется через visudo.
  command -v visudo >/dev/null 2>&1 \
    || { printf 'NOT_IMPLEMENTED: нет visudo\n' >&2; exit 2; }
  # Содержимое (перезаписывается идемпотентно — idem-флаг, стабильный формат).
  SUDOERS_CONTENT="# orch-agent-launcher — узкое правило для launcher-паттерна (контракт 093, И-3).
# harness → $AGENT_USER NOPASSWD: позволяет ops/server/user/orch-loop
# переключать uid на $AGENT_USER через sudo -nu (вместо широкого NOPASSWD: ALL).
# Узость: target=$AGENT_USER, не root; команда — любая (нужна для workshop
# с --yolo и аргументами автоперезапуска), но ТОЛЬКО от имени $AGENT_USER.
harness ALL=($AGENT_USER) NOPASSWD: ALL
"
  printf '%s\n' "$SUDOERS_CONTENT" > "$SUDOERS_DROP.tmp" \
    || die_write "$SUDOERS_DROP.tmp"
  chmod 440 "$SUDOERS_DROP.tmp" || die_write "chmod $SUDOERS_DROP.tmp"
  # постусловие: visudo -c -f ДО переименования (атомарность через mv).
  visudo -c -f "$SUDOERS_DROP.tmp" >/dev/null 2>&1 \
    || { printf 'ОТКАЗ: sudoers drop-in невалиден: %s\n' "$SUDOERS_DROP" >&2; \
         rm -f "$SUDOERS_DROP.tmp"; exit 1; }
  mv -f "$SUDOERS_DROP.tmp" "$SUDOERS_DROP" \
    || die_write "mv $SUDOERS_DROP"
  chown root:root "$SUDOERS_DROP" 2>/dev/null || true
  # Самопроверка: drop-in читаем, содержит ожидаемую строку.
  grep -q "^harness ALL=($AGENT_USER) NOPASSWD: ALL$" "$SUDOERS_DROP" \
    || { printf 'ОТКАЗ: sudoers drop-in не содержит ожидаемое правило\n' >&2; exit 1; }
}

# Контракт 093 И-3 (Рв2-6, v2): исполняемый код агента — /opt/orch-agent.
# Провизионится ИЗ доверенного чекаута $MAIN_DST (root-оператор запускает
# установщик из него): зеркальная копия rsync -a --delete (идемпотентно),
# БЕЗ креденшл станции — .env/.env.* исключены ДО копии (публикационный
# токен агенту недоступен, И-4), а stale-носители .env/.env.*/.ssh,
# оставшиеся у ПОЛУЧАТЕЛЯ, удаляются (--delete-excluded, adversary
# 093-v4, арбитраж 093 Р-4(а)): credential-носитель не переживает
# повторную установку; зачистка ТОЛЬКО у получателя, источник $MAIN_DST
# не меняется ни на байт. Владелец root:root: код агентом НЕ
# перезаписывается (целостность кода); состояние/сессии агента —
# $AGENT_HOME (/var/lib/orch-agent), НЕ здесь. Постусловие: каталог на
# месте, workshop исполняем. Любой отказ — rc 1 с именованной причиной.
provision_agent_code() {
  [ -d "$MAIN_DST" ] \
    || { printf 'ОТКАЗ: нет источника кода агента: %s\n' "$MAIN_DST" >&2; return 1; }
  command -v rsync >/dev/null 2>&1 \
    || { printf 'NOT_IMPLEMENTED: нет rsync\n' >&2; exit 2; }
  mkdir -p "$AGENT_ROOT" || die_write "$AGENT_ROOT"
  rsync -a --delete --delete-excluded \
    --exclude='.env' --exclude='.env.*' --exclude='.ssh' \
    "$MAIN_DST"/ "$AGENT_ROOT"/ || die_write "$AGENT_ROOT"
  chown -R root:root "$AGENT_ROOT" 2>/dev/null || die_write "chown -R $AGENT_ROOT"
  chmod 755 "$AGENT_ROOT" || die_write "chmod $AGENT_ROOT"
  [ -x "$AGENT_ROOT/workshop" ] \
    || { printf 'ОТКАЗ: в %s нет исполняемого workshop\n' "$AGENT_ROOT" >&2; return 1; }
  printf 'провизионинг кода агента: %s (из %s, без .env*)\n' "$AGENT_ROOT" "$MAIN_DST"
}

# ── И-6 v2 (Рв2-5, слово владельца 2026-10-12): доказательство завершения ───
# oneshot-запуска. Юнит — oneshot: ActiveState=inactive после успеха — НОРМА;
# критерий завершённости — Result=success И СВЕЖИЙ ExecMainExitTimestamp
# (позже t0 — момента start/restart ЭТОЙ пробы: старый успех за новый запуск
# не считается — обманный стаб s8 «stale-запуск»). Формат штампа: ns-целое
# (systemctl-шимы тест-миров, date +%s%N) либо дата systemd живой станции
# («Sun 2026-04-05 20:57:59 UTC») — обе формы приводятся к наносекундам и
# сравниваются с t0. Печатает именованную причину отказа (имя юнита
# добавляет вызывающий).
oneshot_new_run_done() { # <юнит> <t0-ns>: rc 0 ⟺ Result=success И штамп>t0
  local unit="$1" t0="$2" props result stamp stamp_ns
  props="$("$SYSTEMCTL" show "$unit" -p Result -p ExecMainExitTimestamp 2>&1)" \
    || { printf 'не прочитаны свойства завершения'; return 1; }
  result="$(printf '%s\n' "$props" | sed -n 's/^Result=//p' | tail -n 1)"
  stamp="$(printf '%s\n' "$props" | sed -n 's/^ExecMainExitTimestamp=//p' | tail -n 1)"
  if [ "$result" != success ]; then
    printf 'Result=%s' "${result:-<пусто>}"
    return 1
  fi
  case "$stamp" in
    '') printf 'нет ExecMainExitTimestamp'
        return 1 ;;
    *[!0-9]*)
        # живая станция: дата systemd → наносекунды
        stamp_ns="$(date -d "$stamp" +%s%N 2>/dev/null || true)"
        case "$stamp_ns" in
          ''|*[!0-9]*) printf 'ExecMainExitTimestamp не разобран: %s' "$stamp"
                       return 1 ;;
        esac
        stamp="$stamp_ns" ;;
  esac
  if [ "$stamp" -le "$t0" ]; then
    printf 'успех СТАРЫЙ: ExecMainExitTimestamp не свежий'
    return 1
  fi
  return 0
}
# ── контракт 196: локальное хранилище артефактов CI станции ──────────────────
# Существующий каталог уже годен (режим/владелец верны) — не трогаем его: факт
# станции 2026-11-16 — корни созданы оператором, дрейф chown/chmod запрещён;
# владелец/группа читаются stat'ом (в шов-мире — шим конфигурации мира).
ciart_matches() { # <каталог> <режим> <владелец:группа>
  [ "$(stat -c %a -- "$1")" = "$2" ] || return 1
  [ "$(stat -c %U:%G -- "$1")" = "$3" ] || return 1
  return 0
}
ciart_refuse_existing() { # <путь> — расходящийся существующий корень
  printf 'ОТКАЗ: существующий корень расходится: %s\n' "$1" >&2
  exit 1
}
# Родительский корень артефактов: root:root 0755 (факт станции).
ciart_provision_base() { # <каталог>
  if [ -L "$1" ]; then
    printf 'ОТКАЗ: репо — символьная ссылка: %s\n' "$1" >&2; exit 1
  fi
  if [ -e "$1" ]; then
    [ -d "$1" ] || { printf 'ОТКАЗ: репо — символьная ссылка: %s\n' "$1" >&2; exit 1; }
    ciart_matches "$1" 755 root:root || ciart_refuse_existing "$1"
  else
    mkdir -p -- "$1" || die_write "$1"
    chown root:root -- "$1" || die_write "chown $1"
    chmod 755 -- "$1" || die_write "chmod $1"
  fi
}
# Корень репо: <владелец>, группа шва, режим 2750 (setgid: созданное писателями
# наследует группу; группа читает, чужие — нет). Существующий верный корень
# принимается идемпотентно БЕЗ chown/chmod; расходящийся — именованный отказ
# без молчаливого переформатирования.
ciart_provision_root() { # <каталог> <владелец>
  if [ -L "$1" ]; then
    printf 'ОТКАЗ: репо — символьная ссылка: %s\n' "$1" >&2; exit 1
  fi
  if [ -e "$1" ]; then
    [ -d "$1" ] || { printf 'ОТКАЗ: репо — символьная ссылка: %s\n' "$1" >&2; exit 1; }
    ciart_matches "$1" 2750 "$2:$CIART_GROUP" || ciart_refuse_existing "$1"
  else
    mkdir -p -- "$1" || die_write "$1"
    chown "$2:$CIART_GROUP" -- "$1" || die_write "chown $1"
    chmod 2750 -- "$1" || die_write "chmod $1"
  fi
}
# Сверка корня репо (режим 2750, владелец и группа шва — оси независимы).
ciart_check_root() { # <каталог> <владелец>
  if [ ! -d "$1" ] || [ "$(stat -c %a -- "$1")" != "2750" ]; then
    printf 'ОТКАЗ: расхождение ci-artifacts: %s\n' "$1" >&2
    return 1
  fi
  if [ "$(stat -c %U:%G -- "$1")" != "$2:$CIART_GROUP" ]; then
    printf 'ОТКАЗ: расхождение ci-artifacts: %s\n' "$1" >&2
    return 1
  fi
  return 0
}
# Drop-in моб-раннера: ставится ТОЛЬКО при наличии юнита-раннера в $ETC_DST
# (юнита нет — drop-in не ставится, это не ошибка); содержимое — байт-в-байт из
# репо-источника (ровно ReadWritePaths на корень моба: без него
# ProtectSystem=strict даёт EROFS записи CI моба), 644 root:root.
ciart_install_dropin() { # <юнит>
  local dropin_dir="$ETC_DST/$1.service.d"
  local dropin_dst="$dropin_dir/ci-artifacts.conf"
  mkdir -p -- "$dropin_dir" || die_write "$dropin_dir"
  cp -- "$CIART_DROPIN_SRC" "$dropin_dst" || die_write "$dropin_dst"
  chmod 644 -- "$dropin_dst" || die_write "$dropin_dst"
  chown root:root -- "$dropin_dst" || die_write "$dropin_dst"
  check_one "$dropin_dst" "$CIART_DROPIN_SRC" || exit 1
}
# Установка предмета 196: euid-гард и предусловия — ДО любых записей; копии с
# sha256-перечитыванием; корни идемпотентно; drop-in'ы по наличию юнита —
# ДО daemon-reload; затем daemon-reload и enable таймера.
install_ci_artifacts() {
  local src unit
  # euid-гард ДО любых записей.
  if [ "$(id -u)" -ne 0 ]; then
    printf 'ОТКАЗ: artifacts-часть требует euid 0\n' >&2
    exit 1
  fi
  # Предусловия ДО записей: четыре источника (включая drop-in-источник —
  # предусловие безусловно) и три учётные записи.
  for src in "$CIART_CLEAN_SRC" "$CIART_SVC_SRC" "$CIART_TMR_SRC" "$CIART_DROPIN_SRC"; do
    [ -f "$src" ] || { printf 'ОТКАЗ: нет источника: %s\n' "$src" >&2; exit 1; }
  done
  getent passwd "$CIART_MOB_OWNER" >/dev/null 2>&1 \
    || { printf 'ОТКАЗ: нет пользователя: %s\n' "$CIART_MOB_OWNER" >&2; exit 1; }
  getent passwd "$CIART_BACK_OWNER" >/dev/null 2>&1 \
    || { printf 'ОТКАЗ: нет пользователя: %s\n' "$CIART_BACK_OWNER" >&2; exit 1; }
  getent group "$CIART_GROUP" >/dev/null 2>&1 \
    || { printf 'ОТКАЗ: нет группы: %s\n' "$CIART_GROUP" >&2; exit 1; }
  # Копии с sha256-перечитыванием.
  mkdir -p -- "$SBIN_DST" "$ETC_DST" || die_write "$SBIN_DST $ETC_DST"
  cp -- "$CIART_CLEAN_SRC" "$CIART_CLEAN_DST" || die_write "$CIART_CLEAN_DST"
  chmod 755 -- "$CIART_CLEAN_DST" || die_write "$CIART_CLEAN_DST"
  chown root:root -- "$CIART_CLEAN_DST" || die_write "$CIART_CLEAN_DST"
  check_one "$CIART_CLEAN_DST" "$CIART_CLEAN_SRC" || exit 1
  cp -- "$CIART_SVC_SRC" "$CIART_SVC_DST" || die_write "$CIART_SVC_DST"
  chmod 644 -- "$CIART_SVC_DST" || die_write "$CIART_SVC_DST"
  chown root:root -- "$CIART_SVC_DST" || die_write "$CIART_SVC_DST"
  cp -- "$CIART_TMR_SRC" "$CIART_TMR_DST" || die_write "$CIART_TMR_DST"
  chmod 644 -- "$CIART_TMR_DST" || die_write "$CIART_TMR_DST"
  chown root:root -- "$CIART_TMR_DST" || die_write "$CIART_TMR_DST"
  check_one "$CIART_SVC_DST" "$CIART_SVC_SRC" || exit 1
  check_one "$CIART_TMR_DST" "$CIART_TMR_SRC" || exit 1
  # Корни идемпотентно, по факту станции (существующие верные — без chown/chmod).
  ciart_provision_base "$CIART_ROOT"
  ciart_provision_root "$CIART_ROOT/Complior-mob" "$CIART_MOB_OWNER"
  ciart_provision_root "$CIART_ROOT/Complior-back" "$CIART_BACK_OWNER"
  # Drop-in'ы моб-раннера по наличию юнита — ДО daemon-reload.
  for unit in $RUNNER_UNITS; do
    if [ -f "$ETC_DST/$unit.service" ]; then
      ciart_install_dropin "$unit"
    fi
  done
  # Включение таймера: daemon-reload, ЗАТЕМ enable (порядок судится журналом).
  command -v "$CIART_SYSTEMCTL" >/dev/null 2>&1 \
    || { printf 'NOT_IMPLEMENTED: нет %s\n' "$CIART_SYSTEMCTL" >&2; exit 2; }
  "$CIART_SYSTEMCTL" daemon-reload >/dev/null 2>&1 \
    || { printf 'ОТКАЗ: systemctl daemon-reload\n' >&2; exit 1; }
  "$CIART_SYSTEMCTL" enable --now ci-artifacts-clean.timer >/dev/null 2>&1 \
    || { printf 'ОТКАЗ: ci-artifacts-clean.timer не включён\n' >&2; exit 1; }
  printf 'установлено: ci-artifacts (скрипт + 2 юнита + корни %s)\n' "$CIART_ROOT"
  exit 0
}
# Сверка предмета 196 (прецедент 189 — условность): не установлено вовсе — не
# расхождение; частичная установка и дрейф — именованный отказ с путём.
verify_ci_artifacts() {
  local rc=0 unit
  if [ ! -e "$CIART_CLEAN_DST" ] && [ ! -e "$CIART_SVC_DST" ] && [ ! -e "$CIART_TMR_DST" ]; then
    printf 'ci-artifacts: не установлены (sudo bash ops/server/install.sh artifacts)\n'
    return 0
  fi
  check_one "$CIART_CLEAN_DST" "$CIART_CLEAN_SRC" || rc=1
  check_one "$CIART_SVC_DST" "$CIART_SVC_SRC" || rc=1
  check_one "$CIART_TMR_DST" "$CIART_TMR_SRC" || rc=1
  [ "$rc" -eq 0 ] || return 1
  ciart_check_root "$CIART_ROOT/Complior-mob" "$CIART_MOB_OWNER" || return 1
  ciart_check_root "$CIART_ROOT/Complior-back" "$CIART_BACK_OWNER" || return 1
  # Drop-in'ы моб-раннера — условная сверка: юнит есть → сверяется sha256 с
  # репо-источником, юнита нет → не расхождение.
  for unit in $RUNNER_UNITS; do
    if [ -f "$ETC_DST/$unit.service" ]; then
      check_one "$ETC_DST/$unit.service.d/ci-artifacts.conf" "$CIART_DROPIN_SRC" || return 1
    fi
  done
  printf 'ci-artifacts: сверка 3/3\n'
  return 0
}
# ── TMPDIR моб-раннеров (боли Complior-mob, предмет 216) ─────────────────────
# ci-inventar.sh моба падает под set -u без TMPDIR; у бэкенд-раннеров TMPDIR
# задан в юните, у моб-раннеров форма — drop-in из репо (прецедент 196).
# Существующий верный каталог принимается идемпотентно БЕЗ chown/chmod,
# расходящийся — именованный отказ (как у корней 196).
mobtmp_dir() { # <tmp-каталог>
  if [ -L "$1" ]; then
    printf 'ОТКАЗ: tmp-каталог — символьная ссылка: %s\n' "$1" >&2; exit 1
  fi
  if [ -e "$1" ]; then
    [ -d "$1" ] || { printf 'ОТКАЗ: не каталог: %s\n' "$1" >&2; exit 1; }
    ciart_matches "$1" 700 "$MOBTMP_OWNER:$MOBTMP_GROUP" \
      || { printf 'ОТКАЗ: существующий tmp-каталог расходится: %s\n' "$1" >&2; exit 1; }
  else
    # Каталог СОЗДАЁТСЯ сразу в режиме 700, а владелец меняется БЕЗ следования
    # по симлинку (chown -h): родитель /var/lib/ci-runner принадлежит harness,
    # поэтому гонка mkdir→chown→chmod по пути отдала бы harness'у любой файл
    # станции (Б-1, ревьюер 074). Отдельного chmod по пути нет — режим задан
    # при создании; mkdir -p нет: уже подменённый путь — именованный отказ,
    # а не молчаливое принятие чужого каталога.
    mkdir -m 700 -- "$1" || die_write "$1"
    chown -h "$MOBTMP_OWNER:$MOBTMP_GROUP" -- "$1" || die_write "chown $1"
  fi
}
# Drop-in + каталог одного моб-раннера: ставятся ТОЛЬКО при наличии юнита в
# $ETC_DST (юнита нет — молча, это не ошибка); содержимое drop-in'а байт-в-байт
# из репо-источника (Environment=TMPDIR=…), 644 root:root, sha256-перечитывание.
mobtmp_install_unit() { # <юнит> <tmp-имя> <conf-источник>
  local dropin_dir="$ETC_DST/$1.service.d"
  local dropin_dst="$dropin_dir/tmpdir.conf"
  local tmpdir="$MOBTMP_ROOT/$2"
  [ -f "$ETC_DST/$1.service" ] || return 0
  mobtmp_dir "$tmpdir"
  mkdir -p -- "$dropin_dir" || die_write "$dropin_dir"
  cp -- "$3" "$dropin_dst" || die_write "$dropin_dst"
  chmod 644 -- "$dropin_dst" || die_write "$dropin_dst"
  chown root:root -- "$dropin_dst" || die_write "$dropin_dst"
  check_one "$dropin_dst" "$3" || exit 1
  printf 'установлено: %s (TMPDIR=%s)\n' "$dropin_dst" "$tmpdir"
}
# Сверка одного моб-раннера: drop-in ПОБАЙТНО, каталог ПО СВОЙСТВАМ.
mobtmp_check_unit() { # <юнит> <tmp-имя> <conf-источник>
  local rc=0
  check_one "$ETC_DST/$1.service.d/tmpdir.conf" "$3" || rc=1
  if [ ! -d "$MOBTMP_ROOT/$2" ] \
     || [ "$(stat -c %a -- "$MOBTMP_ROOT/$2")" != 700 ] \
     || [ "$(stat -c %U:%G -- "$MOBTMP_ROOT/$2")" != "$MOBTMP_OWNER:$MOBTMP_GROUP" ]; then
    printf 'ОТКАЗ: расхождение mob-tmpdir: %s\n' "$MOBTMP_ROOT/$2" >&2
    rc=1
  fi
  return "$rc"
}
# Установка предмета: euid-гард и предусловия ДО записей; юнит-пары — по
# наличию юнита; затем daemon-reload. Рестарт раннеров НЕ делается (действие
# оператора при простое).
install_mob_tmpdir() {
  local src n=0 unit
  if [ "$(id -u)" -ne 0 ]; then
    printf 'ОТКАЗ: mob-tmpdir требует euid 0\n' >&2
    exit 1
  fi
  for src in "$MOBTMP_CONF1_SRC" "$MOBTMP_CONF2_SRC"; do
    [ -f "$src" ] || { printf 'ОТКАЗ: нет источника: %s\n' "$src" >&2; exit 1; }
  done
  getent passwd "$MOBTMP_OWNER" >/dev/null 2>&1 \
    || { printf 'ОТКАЗ: нет пользователя: %s\n' "$MOBTMP_OWNER" >&2; exit 1; }
  MOBTMP_GROUP="$(id -gn "$MOBTMP_OWNER" 2>/dev/null)" \
    || { printf 'ОТКАЗ: нет группы пользователя: %s\n' "$MOBTMP_OWNER" >&2; exit 1; }
  [ -d "$MOBTMP_ROOT" ] \
    || { printf 'ОТКАЗ: нет корня моб-раннера: %s\n' "$MOBTMP_ROOT" >&2; exit 1; }
  for unit in $RUNNER_UNITS; do
    [ -f "$ETC_DST/$unit.service" ] && n=$((n + 1))
  done
  if [ "$n" -eq 0 ]; then
    printf 'mob-tmpdir: юниты моб-раннеров отсутствуют — не применимо (нечего ставить)\n'
    exit 0
  fi
  mobtmp_install_unit gh-runner-complior tmp1 "$MOBTMP_CONF1_SRC"
  mobtmp_install_unit gh-runner-complior-2 tmp2 "$MOBTMP_CONF2_SRC"
  command -v "$MOBTMP_SYSTEMCTL" >/dev/null 2>&1 \
    || { printf 'NOT_IMPLEMENTED: нет %s\n' "$MOBTMP_SYSTEMCTL" >&2; exit 2; }
  "$MOBTMP_SYSTEMCTL" daemon-reload >/dev/null 2>&1 \
    || { printf 'ОТКАЗ: systemctl daemon-reload\n' >&2; exit 1; }
  printf 'установлено: mob-tmpdir (юнитов моб-раннеров: %d)\n' "$n"
  exit 0
}
# Сверка предмета (прецедент 196 — условность): юнитов нет — не расхождение;
# расхождение drop-in'а или каталога — именованный отказ с путём.
verify_mob_tmpdir() {
  local rc=0 n=0
  MOBTMP_GROUP="$(id -gn "$MOBTMP_OWNER" 2>/dev/null || true)"
  if [ -f "$ETC_DST/gh-runner-complior.service" ]; then
    n=$((n + 1))
    mobtmp_check_unit gh-runner-complior tmp1 "$MOBTMP_CONF1_SRC" || rc=1
  fi
  if [ -f "$ETC_DST/gh-runner-complior-2.service" ]; then
    n=$((n + 1))
    mobtmp_check_unit gh-runner-complior-2 tmp2 "$MOBTMP_CONF2_SRC" || rc=1
  fi
  if [ "$n" -eq 0 ]; then
    printf 'mob-tmpdir: не применимо (юниты моб-раннеров отсутствуют)\n'
  elif [ "$rc" -eq 0 ]; then
    printf 'mob-tmpdir: сверка %d/%d\n' "$n" "$n"
  fi
  return "$rc"
}
# ── контракт 254: STEND-AVTO — установка и сверка ─────────────────────────────
# Файлы источника рантайма: ops/server/stend/** — каждый файл копируется в
# <STEND_DST> по тому же относительному пути; его .service/.timer — ещё и в
# <STEND_UNIT_DST> (плоско, по имени файла). Точка входа — <BIN_DST>/stend-avto.
stend_files() { # перечень файлов рантайма (исходник → построчно, стабильный порядок)
  find "$SRC_ROOT/stend" -type f | LC_ALL=C sort
}
stend_units() { # перечень юнитов рантайма (.service/.timer)
  find "$SRC_ROOT/stend" -type f \( -name '*.service' -o -name '*.timer' \) | LC_ALL=C sort
}
stend_rel() { # <путь файла в src> — путь относительно ops/server/stend
  printf '%s' "${1#"$SRC_ROOT/stend/"}"
}
# Исполняемость источника: сервис зовёт adapter и пробу как программы, поэтому
# файл, у которого у ВЛАДЕЛЬЦА стоит бит исполнения, ставится 755, а прочие —
# 644 (как раньше). Решение принимается по биту владельца (0100) в источнике,
# а не по umask, не по правам читателя и не по битам группы/прочих.
stend_owner_exec() { # <путь> — 0, если у владельца файла стоит бит исполнения (0100)
  local mode
  mode="$(stat -c %a -- "$1" 2>/dev/null || printf '')"
  case "$mode" in
    '' | *[!0-7]*) return 1 ;;
  esac
  [ $(( 0$mode & 0100 )) -ne 0 ]
}
stend_mode() { # <источник> — режим установки: 755 либо 644
  if stend_owner_exec "$1"; then printf '755'; else printf '644'; fi
}
# Атомарная копия (tmp + mv): читающий процесс не видит файл наполовину.
stend_copy() { # <источник> <адресат> <режим>
  local src="$1" dst="$2" mode="$3" tmp
  tmp="$(dirname "$dst")/.$(basename "$dst").new.$$"
  rm -f -- "$tmp"
  cp -- "$src" "$tmp" || { rm -f -- "$tmp"; die_write "$dst"; }
  chmod "$mode" "$tmp" || { rm -f -- "$tmp"; die_write "$dst"; }
  mv -f -- "$tmp" "$dst" || { rm -f -- "$tmp"; die_write "$dst"; }
}
install_stend_avto() {
  local src rel dst
  [ -f "$SRC_ROOT/user/stend-avto" ] \
    || { printf 'ОТКАЗ: нет источника %s\n' "$SRC_ROOT/user/stend-avto" >&2; return 1; }
  [ -d "$SRC_ROOT/stend" ] \
    || { printf 'ОТКАЗ: нет источника %s\n' "$SRC_ROOT/stend" >&2; return 1; }
  mkdir -p "$BIN_DST" || die_write "$BIN_DST"
  mkdir -p "$STEND_DST" || die_write "$STEND_DST"
  mkdir -p "$STEND_UNIT_DST" || die_write "$STEND_UNIT_DST"
  stend_copy "$SRC_ROOT/user/stend-avto" "$BIN_DST/stend-avto" 755
  while IFS= read -r src; do
    rel="$(stend_rel "$src")"
    dst="$STEND_DST/$rel"
    mkdir -p "$(dirname "$dst")" || die_write "$dst"
    stend_copy "$src" "$dst" "$(stend_mode "$src")"
  done < <(stend_files)
  while IFS= read -r src; do
    stend_copy "$src" "$STEND_UNIT_DST/$(basename "$src")" 644
  done < <(stend_units)
  # Перечитывание sha256 адресата против источника (И6).
  check_one "$BIN_DST/stend-avto" "$SRC_ROOT/user/stend-avto" || return 1
  while IFS= read -r src; do
    rel="$(stend_rel "$src")"
    check_one "$STEND_DST/$rel" "$src" || return 1
  done < <(stend_files)
  while IFS= read -r src; do
    check_one "$STEND_UNIT_DST/$(basename "$src")" "$src" || return 1
  done < <(stend_units)
  printf 'установлено: %s/stend-avto + %s (юниты: %s; таймер НЕ включён)\n' \
    "$BIN_DST" "$STEND_DST" "$STEND_UNIT_DST"
}
verify_stend_avto() {
  local rc=0 n=0 src rel
  [ -f "$SRC_ROOT/user/stend-avto" ] \
    || { printf 'ОТКАЗ: нет источника %s\n' "$SRC_ROOT/user/stend-avto" >&2; return 1; }
  n=$((n + 1))
  check_one "$BIN_DST/stend-avto" "$SRC_ROOT/user/stend-avto" || rc=1
  check_mode "$BIN_DST/stend-avto" 755 || rc=1
  while IFS= read -r src; do
    rel="$(stend_rel "$src")"
    n=$((n + 1))
    check_one "$STEND_DST/$rel" "$src" || rc=1
    check_mode "$STEND_DST/$rel" "$(stend_mode "$src")" || rc=1
  done < <(stend_files)
  while IFS= read -r src; do
    n=$((n + 1))
    check_one "$STEND_UNIT_DST/$(basename "$src")" "$src" || rc=1
    check_mode "$STEND_UNIT_DST/$(basename "$src")" 644 || rc=1
  done < <(stend_units)
  [ "$rc" -eq 0 ] && printf 'сверка stend-avto: %d/%d\n' "$n" "$n"
  return "$rc"
}
# ── разбор подкоманды ────────────────────────────────────────────────────────
[ $# -eq 1 ] || usage
case "$1" in
  user)
    # user-часть: orch-loop → ~/bin, режим 755, sha256 против источника.
    # Атомарно (tmp + mv): работающий цикл читает свой файл по ходу исполнения — перезапись
    # того же inode подменила бы ему текст на полуслове. Временный файл тоже назван orch-loop
    # (в своём каталоге) — запись в него видна тем же проверкам, что и запись в адресат.
    mkdir -p "$BIN_DST" || die_write "$BIN_DST"
    NEW_DIR="$BIN_DST/.orch-loop.new.$$"
    rm -rf -- "$NEW_DIR"; mkdir -p "$NEW_DIR" || die_write "$NEW_DIR"
    cp -- "$SRC_ROOT/user/orch-loop" "$NEW_DIR/orch-loop" \
      || { rm -rf -- "$NEW_DIR"; die_write "$BIN_DST/orch-loop"; }
    chmod 755 "$NEW_DIR/orch-loop" || { rm -rf -- "$NEW_DIR"; die_write "$BIN_DST/orch-loop"; }
    mv -f -- "$NEW_DIR/orch-loop" "$BIN_DST/orch-loop" || { rm -rf -- "$NEW_DIR"; die_write "$BIN_DST/orch-loop"; }
    rmdir -- "$NEW_DIR" 2>/dev/null || true
    check_one "$BIN_DST/orch-loop" "$SRC_ROOT/user/orch-loop" || exit 1
    printf 'установлено: %s/orch-loop\n' "$BIN_DST"
    # Конфиг машины для цикла: репо установки + самосверка на старте. Шов-мир (задан
    # OPS_SERVER_BIN_DST без OPS_SERVER_USER_CONF) конфиг не пишет — песочница не трогает $HOME.
    if [ -z "${OPS_SERVER_BIN_DST:-}" ] || [ -n "${OPS_SERVER_USER_CONF:-}" ]; then
      mkdir -p "$(dirname "$USER_CONF")" || die_write "$USER_CONF"
      printf ': "${ORCH_REPO:=%s}"\nORCH_SELF_UPDATE=1\n' "$REPO_ROOT" >"$USER_CONF.new.$$" \
        && mv -f -- "$USER_CONF.new.$$" "$USER_CONF" || die_write "$USER_CONF"
      printf 'конфиг: %s (ORCH_REPO=%s)\n' "$USER_CONF" "$REPO_ROOT"
    fi
    ;;
  root)
    # euid-гард: под harness отказываем rc 1 ДО mkdir/cp по швовым путям.
    if [ "$(id -u)" -ne 0 ]; then
      printf 'ОТКАЗ: root-часть требует euid 0\n' >&2
      exit 1
    fi
    # ── И-6b (093): снимок ПРЕДЫДУЩЕЙ установленной версии ДО копий ───────
    # Побайтово: orch-peak + lib_session.sh + 8 юнитов; атомарная замена
    # каталога (tmp + mv). rollback восстанавливает ИМЕННО этот снимок —
    # «v1 → v2 → rollback → на месте v1». Первая установка: снимать нечего,
    # каталог не создаётся (Р1-1 круга 1: прежний код снимок не писал,
    # README обещал несуществующее).
    prev=0
    for f in "$SBIN_DST/orch-peak" "$SBIN_DST/lib_session.sh"; do
      [ -f "$f" ] && prev=1
    done
    for u in $UNITS; do [ -f "$ETC_DST/$u" ] && prev=1; done
    if [ "$prev" -eq 1 ]; then
      SNAP="$STATE_BACKUP_DIR.new.$$"
      rm -rf "$SNAP"; mkdir -p "$SNAP" || die_write "$SNAP"
      snap_cp() { # <адресат>: в снимок, если существует
        [ -f "$1" ] || return 0
        cp -- "$1" "$SNAP/${1##*/}" || die_write "$SNAP/${1##*/}"
      }
      snap_cp "$SBIN_DST/orch-peak"; snap_cp "$SBIN_DST/lib_session.sh"
      for u in $UNITS; do snap_cp "$ETC_DST/$u"; done
      rm -rf "$STATE_BACKUP_DIR"
      mv -- "$SNAP" "$STATE_BACKUP_DIR" || die_write "$STATE_BACKUP_DIR"
      printf 'снимок предыдущей версии: %s\n' "$STATE_BACKUP_DIR"
    fi
    mkdir -p "$SBIN_DST" "$ETC_DST" || die_write "$SBIN_DST $ETC_DST"
    cp -- "$SRC_ROOT/root/orch-peak" "$SBIN_DST/orch-peak" \
      || die_write "$SBIN_DST/orch-peak"
    chmod 755 "$SBIN_DST/orch-peak" || die_write "$SBIN_DST/orch-peak"
    chown root:root "$SBIN_DST/orch-peak" || die_write "$SBIN_DST/orch-peak"
    rc=0
    check_one "$SBIN_DST/orch-peak" "$SRC_ROOT/root/orch-peak" || rc=1
    # Контракт 093 И-1: bootstrap-библиотека — установленный root:root файл
    # рядом с orch-peak. Источник — scripts/lib_session.sh из репо (читается
    # только при установке, в root-режиме); orch-peak в root-контексте читает
    # ТОЛЬКО установленный путь, не ${REPO}.
    BOOTSTRAP_SRC="$SRC_ROOT/../../scripts/lib_session.sh"
    BOOTSTRAP_DST="$SBIN_DST/lib_session.sh"
    if [ -f "$BOOTSTRAP_SRC" ]; then
      # прежняя версия уже в $STATE_BACKUP_DIR (снимок И-6b выше); отдельная
      # .bak-копия рядом с адресатом удалена (мёртвый вес, Р1-1 круга 1)
      cp -- "$BOOTSTRAP_SRC" "$BOOTSTRAP_DST" || die_write "$BOOTSTRAP_DST"
      chmod 644 "$BOOTSTRAP_DST" || die_write "$BOOTSTRAP_DST"
      chown root:root "$BOOTSTRAP_DST" || die_write "$BOOTSTRAP_DST"
      check_one "$BOOTSTRAP_DST" "$BOOTSTRAP_SRC" || rc=1
      # А-1 (adversary 093-v2, круг 5): sha256-манифест установленной
      # bootstrap-библиотеки — доверенная запись root-bootstrap orch-peak
      # (И-1: подмена sha256 → именованный отказ сторожа ДО source).
      # Атомарная замена (tmp + mv): повторной установке не нужно право
      # записи в сам 444-файл; root:root 444 — перезапись не-root'ом
      # невозможна.
      BOOTSTRAP_SHA="$BOOTSTRAP_DST.sha256"
      BOOTSTRAP_SHA_NEW="$BOOTSTRAP_SHA.new.$$"
      if sha256sum <"$BOOTSTRAP_DST" | cut -d' ' -f1 > "$BOOTSTRAP_SHA_NEW" && [ -s "$BOOTSTRAP_SHA_NEW" ]; then
        chmod 444 "$BOOTSTRAP_SHA_NEW" || { rm -f "$BOOTSTRAP_SHA_NEW"; die_write "$BOOTSTRAP_SHA"; }
        chown root:root "$BOOTSTRAP_SHA_NEW" || { rm -f "$BOOTSTRAP_SHA_NEW"; die_write "$BOOTSTRAP_SHA"; }
        mv -f -- "$BOOTSTRAP_SHA_NEW" "$BOOTSTRAP_SHA" || die_write "$BOOTSTRAP_SHA"
      else
        rm -f "$BOOTSTRAP_SHA_NEW"
        printf 'ОТКАЗ: не записан sha256-манифест %s\n' "$BOOTSTRAP_SHA" >&2
        rc=1
      fi
    fi
    for u in $UNITS; do
      cp -- "$SRC_ROOT/root/systemd/$u" "$ETC_DST/$u" \
        || die_write "$ETC_DST/$u"
      chmod 644 "$ETC_DST/$u" || die_write "$ETC_DST/$u"
      chown root:root "$ETC_DST/$u" || die_write "$ETC_DST/$u"
      check_one "$ETC_DST/$u" "$SRC_ROOT/root/systemd/$u" || rc=1
    done
    [ "$rc" -eq 0 ] && printf 'установлено: root-часть (orch-peak + 8 юнитов)\n'

    # ── контракт 081, И-1/И-2: блокировка <MAIN>/.git/config ядром ФС ────────
    # Исполняется ТОЛЬКО при rc=0 (копия+sha256 чисты) и при выполненных ОБОИХ
    # предусловиях (И-2): нарушение любого — именованный отказ rc 1 ДО chattr.
    # Постусловие И-1: атрибут `i` СТОИТ после выхода (lsattr-self-check).
    if [ "$rc" -eq 0 ]; then
      GIT_DIR_MAIN="$MAIN_DST/.git"
      CFG_MAIN="$GIT_DIR_MAIN/config"

      # структура основного чекаута
      if [ ! -d "$GIT_DIR_MAIN" ] || [ ! -f "$CFG_MAIN" ]; then
        printf 'ОТКАЗ: не основной чекаут — %s\n' "$MAIN_DST" >&2
        exit 1
      fi

      # предусловие 1: core.hooksPath ∈ {.githooks, realpath(<MAIN>/.githooks)}.
      # Fail-closed И-2: пустой hooks_path (ключ не задан) — именованный отказ
      # ДО chattr; пустой hooks_real (realpath отказал) — допускается ТОЛЬКО
      # литерал `.githooks` (а не совпадение пустого с пустым: case "" in "")
      # в bash истинно и ранее делало предусловие зелёным без ключа).
      hooks_path="$(git config --file "$CFG_MAIN" --get core.hooksPath 2>/dev/null || true)"
      hooks_real="$(realpath "$MAIN_DST/.githooks" 2>/dev/null || true)"
      if [ -z "$hooks_path" ]; then
        printf 'ОТКАЗ: core.hooksPath не установлен; установите через npm run hooks:install ДО блокировки\n' >&2
        exit 1
      fi
      case "$hooks_path" in
        .githooks) ;;
        *) if [ -n "$hooks_real" ] && [ "$hooks_path" = "$hooks_real" ]; then
             :
           else
             printf 'ОТКАЗ: core.hooksPath не установлен (%s); установите через npm run hooks:install ДО блокировки\n' "$hooks_path" >&2
             exit 1
           fi ;;
      esac

      # предусловие 2: branch.autoSetupMerge = false явно
      auto_merge="$(git config --file "$CFG_MAIN" --type=bool --get branch.autoSetupMerge 2>/dev/null || true)"
      if [ "$auto_merge" != "false" ]; then
        printf 'ОТКАЗ: branch.autoSetupMerge не false (%s); выполните `git config branch.autoSetupMerge false` ДО блокировки\n' "${auto_merge:-<пусто>}" >&2
        exit 1
      fi

      # блокировка: chattr +i ровно один раз на CFG_MAIN (контракт 081, И-1).
      # Без `--`: журнал вызовов и батарея судят ровно форму `+i <путь>`.
      chattr +i "$CFG_MAIN" \
        || { printf 'ОТКАЗ: chattr +i на %s\n' "$CFG_MAIN" >&2; exit 1; }

      # постусловие: lsattr показывает `i` в поле флагов. Без флага — отказ
      # (критик Б1: «+i, сразу за ним -i» НЕ считается успехом).
      lsattr_out="$(lsattr -- "$CFG_MAIN" 2>/dev/null || true)"
      flags="$(printf '%s\n' "$lsattr_out" | awk 'NR==1{print $1; exit}')"
      case "$flags" in
        *i*) printf 'установлено: +i на %s\n' "$CFG_MAIN" ;;
        *)   printf 'ОТКАЗ: chattr +i на %s — атрибут не стоит после установки\n' "$CFG_MAIN" >&2
             exit 1 ;;
      esac
    fi

    # Контракт 093 И-3: провизионирование system-user orchagent ПОСЛЕ копий
    # и блокировки .git/config, ТОЛЬКО в производственном контуре — когда
    # НЕ заданы швы адресатов root-части (OPS_SERVER_SBIN_DST/ETC_DST).
    # В шов-мире (песочницы 074/081/090/093-клеток) настоящий useradd и
    # /etc/sudoers.d из тест-мира ломали бы его rc (регрессия 081-И2 круга
    # 1: rc установщика в песочнице становился 1) — тест-мир строит
    # идентичность агента сам (шимы getent/sudo, прецедент 085).
    # Исполняется ТОЛЬКО если rc=0 на этой точке; отказ provisioning —
    # rc=1 (без прямого exit), затем общий exit "$rc".
    if [ "$rc" -eq 0 ]; then
      if [ -n "${OPS_SERVER_SBIN_DST:-}" ] || [ -n "${OPS_SERVER_ETC_DST:-}" ]; then
        # Провизионинг КОДА агента в шов-мире: при ЯВНО заданном шове
        # OPS_SERVER_AGENT_ROOT (тест-шов поведенческой клетки 9, adversary
        # 093-v3: no-copy мутант обязан быть различим в toy-мире — без шова
        # клетка вырождается в grep по тексту субъекта). Идентичность и в
        # этом случае строит тест-мир; производственный контур не меняется.
        if [ -n "${OPS_SERVER_AGENT_ROOT:-}" ]; then
          printf 'шов-мир: идентичность %s — тест-мир; код агента — по шову OPS_SERVER_AGENT_ROOT\n' "$AGENT_USER"
          provision_agent_code || rc=1
        else
          printf 'шов-мир: провизионинг %s и кода агента пропущен (тест-мир по швам адресатов)\n' "$AGENT_USER"
        fi
      else
        # Конфиг машины для сторожа: пользователь и репо установки (root:root 644 — сторож
        # читает его только в такой форме и не исполняет).
        mkdir -p "$(dirname "$MACHINE_CONF")" || die_write "$MACHINE_CONF"
        # Каталог сессий omp назван по пути, где цикл запускает workshop (корень репо):
        # /home/harness/dev-harness → --home-harness-dev-harness--. Сторож читает его отсюда.
        TARGET_HOME="$(getent passwd "$TARGET_USER" | cut -d: -f6)"
        [ -n "$TARGET_HOME" ] || { printf 'ОТКАЗ: домашний каталог %s не найден\n' "$TARGET_USER" >&2; exit 1; }
        SESS_PROJ="--$(printf '%s' "${REPO_ROOT#/}" | tr '/' '-')--"
        SESS_GLOB_M="$TARGET_HOME/.local/state/dev-harness-sessions/*/zones/dev/.omp/profiles/dev/agent/sessions/$SESS_PROJ/*.jsonl"
        printf 'ORCH_USER=%s\nORCH_REPO=%s\nORCH_SESS_GLOB=%s\n' "$TARGET_USER" "$REPO_ROOT" "$SESS_GLOB_M" >"$MACHINE_CONF.new.$$" \
          && chmod 644 "$MACHINE_CONF.new.$$" && chown root:root "$MACHINE_CONF.new.$$" \
          && mv -f -- "$MACHINE_CONF.new.$$" "$MACHINE_CONF" || die_write "$MACHINE_CONF"
        printf 'конфиг: %s (ORCH_USER=%s ORCH_REPO=%s ORCH_SESS_GLOB=%s)\n' "$MACHINE_CONF" "$TARGET_USER" "$REPO_ROOT" "$SESS_GLOB_M"
        # Прежний станционный потолок памяти (orch-memcap, вне репо) заменён scope-потолком цикла.
        if [ -f "$ETC_DST/orch-memcap.timer" ] || [ -f "$SBIN_DST/orch-memcap" ]; then
          systemctl disable --now orch-memcap.timer >/dev/null 2>&1 || true
          rm -f -- "$ETC_DST/orch-memcap.timer" "$ETC_DST/orch-memcap.service" \
            "$SBIN_DST/orch-memcap" "$SBIN_DST"/orch-memcap.bak-* || die_write "orch-memcap"
          printf 'убран прежний orch-memcap (потолок памяти — в цикле)\n'
        fi
        systemctl daemon-reload || { printf 'ОТКАЗ: systemctl daemon-reload\n' >&2; rc=1; }
        systemctl enable --now orch-ctx.timer >/dev/null 2>&1 \
          || { printf 'ОТКАЗ: orch-ctx.timer не включён\n' >&2; rc=1; }
        # Страховка обзора архитектуры (контракт 186): недельный таймер, первичным
        # триггером обзора он не становится — страхует только пропущенные события.
        systemctl enable --now orch-architecture.timer >/dev/null 2>&1 \
          || { printf 'ОТКАЗ: orch-architecture.timer не включён\n' >&2; rc=1; }
        if [ -n "$AGENT_USER" ]; then
          provision_orchagent || rc=1
          provision_agent_code || rc=1
        else
          printf 'агент — под пользователем %s; отдельный uid не заводится (OPS_SERVER_AGENT_USER не задан)\n' "$TARGET_USER"
        fi
      fi
    fi
    exit "$rc"
    ;;
  verify)
    rc=0
    check_one "$BIN_DST/orch-loop" "$SRC_ROOT/user/orch-loop" || rc=1
    check_one "$SBIN_DST/orch-peak" "$SRC_ROOT/root/orch-peak" || rc=1
    for u in $UNITS; do
      check_one "$ETC_DST/$u" "$SRC_ROOT/root/systemd/$u" || rc=1
    done
    [ "$rc" -eq 0 ] && printf 'сверка: 10/10\n'
    # Контракт 189: сверка пинов валидаторов ↔ установленного (если установлены).
    check_validators || rc=1
    # Контракт 196: сверка локального хранилища артефактов CI (условная: не
    # установлено вовсе — не расхождение).
    verify_ci_artifacts || rc=1
    # TMPDIR моб-раннеров (предмет 216): условная сверка (юнитов нет — не
    # расхождение, прецедент 196).
    verify_mob_tmpdir || rc=1
    exit "$rc"
    ;;
  artifacts)
    # Контракт 196: локальное хранилище артефактов CI станции — отдельная
    # root-подкоманда (не расширение root-прохода: у неё свои предусловия и
    # свой отказ, базовая установка станции от неё не зависит).
    install_ci_artifacts
    exit $?
    ;;
  mob-tmpdir)
    # TMPDIR моб-раннеров (боли Complior-mob, предмет 216) — отдельная
    # root-подкоманда (как artifacts: свой гард и свой отказ, базовая
    # установка станции от неё не зависит).
    install_mob_tmpdir
    exit $?
    ;;
  stend-avto)
    # Контракт 254: файлы и юниты стенда — ОПТ-IN, без enable/start (включение
    # и запуск — оператор после приёмки; живой F0 и expo-qr-go не трогаются).
    install_stend_avto
    exit $?
    ;;
  verify-stend-avto)
    # Контракт 254: только читает — сверка установленного с источниками.
    verify_stend_avto
    exit $?
    ;;
  validators)
    # Контракт 189: стандартные валидаторы по пинам ops/server/validators.tsv.
    install_validators
    exit $?
    ;;
  verify-start)
    # И-6a контракта 093 v2 (Рв2-5): юнит — ONESHOT; ActiveState=inactive
    # после успеха — НОРМА, не сбой. Установка root-части завершена ⟺ юнит
    # ЗАВЕРШИЛ НОВЫЙ запуск ЭТОЙ пробы: сами выдаём restart, затем требуем
    # Result=success И свежий ExecMainExitTimestamp (позже T0 пробы).
    # Швы OPS_SERVER_UNIT (умолчание orch-peak@0) и OPS_SERVER_SYSTEMCTL
    # (умолчание systemctl) — для тест-миров с systemctl-шимом.
    UNIT="${OPS_SERVER_UNIT-orch-peak@0}"
    SYSTEMCTL="${OPS_SERVER_SYSTEMCTL-systemctl}"
    command -v "$SYSTEMCTL" >/dev/null 2>&1 \
      || { printf 'NOT_IMPLEMENTED: нет %s\n' "$SYSTEMCTL" >&2; exit 2; }
    t0="$(date +%s%N)"
    "$SYSTEMCTL" restart "$UNIT" >/dev/null 2>&1 \
      || { printf 'юнит не стартует: %s (restart отказал)\n' "$UNIT" >&2; exit 1; }
    why="$(oneshot_new_run_done "$UNIT" "$t0")" \
      || { printf 'юнит не стартует: %s (%s)\n' "$UNIT" "$why" >&2; exit 1; }
    printf 'установлено: юнит %s завершён успешно, свежий запуск (Result=success; ActiveState=inactive — норма oneshot)\n' "$UNIT"
    exit 0
    ;;
  rollback)
    # И-6b контракта 093 v2 (Рв2-5): побайтное восстановление предыдущей
    # установленной версии (снимок пишется `install.sh root` ДО копий — см.
    # шапку). Откат САМ несёт `systemctl daemon-reload` (находка 2 круга 2:
    # без daemon-reload откат не активирует старый юнит), перезапускает юнит
    # и ДОКАЗЫВАЕТ ЗАВЕРШЕНИЕ НОВОГО запуска критерием oneshot (И-6:
    # Result=success + свежий ExecMainExitTimestamp; ActiveState=inactive —
    # норма). Последовательность приёма: v1 → v2 → rollback (БЕЗ install
    # между) → юнит завершил новый запуск успешно ИМЕННО на v1.
    if [ "$(id -u)" -ne 0 ]; then
      printf 'ОТКАЗ: rollback требует euid 0\n' >&2
      exit 1
    fi
    BACKUP="${OPS_SERVER_ROLLBACK_BACKUP-$SBIN_DST/.rollback}"
    UNIT="${OPS_SERVER_UNIT-orch-peak@0}"
    SYSTEMCTL="${OPS_SERVER_SYSTEMCTL-systemctl}"
    if [ ! -d "$BACKUP" ]; then
      printf 'ОТКАЗ: нет каталога предыдущей версии: %s\n' "$BACKUP" >&2
      exit 1
    fi
    # пустой снимок = предыдущей версии нет (первая установка не снимает)
    have=0
    for f in orch-peak lib_session.sh; do [ -f "$BACKUP/$f" ] && have=1; done
    for u in $UNITS; do [ -f "$BACKUP/$u" ] && have=1; done
    if [ "$have" -eq 0 ]; then
      printf 'ОТКАЗ: нет предыдущей версии: снимок пуст: %s\n' "$BACKUP" >&2
      exit 1
    fi
    if [ -f "$BACKUP/orch-peak" ]; then
      cp -- "$BACKUP/orch-peak" "$SBIN_DST/orch-peak" \
        || { printf 'ОТКАЗ: запись %s/orch-peak\n' "$SBIN_DST" >&2; exit 1; }
      chmod 755 "$SBIN_DST/orch-peak" || die_write "$SBIN_DST/orch-peak"
      chown root:root "$SBIN_DST/orch-peak" || die_write "$SBIN_DST/orch-peak"
    fi
    if [ -f "$BACKUP/lib_session.sh" ]; then
      cp -- "$BACKUP/lib_session.sh" "$SBIN_DST/lib_session.sh" \
        || { printf 'ОТКАЗ: запись %s/lib_session.sh\n' "$SBIN_DST" >&2; exit 1; }
      chmod 644 "$SBIN_DST/lib_session.sh" || die_write "$SBIN_DST/lib_session.sh"
      chown root:root "$SBIN_DST/lib_session.sh" || die_write "$SBIN_DST/lib_session.sh"
      # А-1 (круг 5): манифест пишется заново под восстановленную библиотеку —
      # v1-библиотека с v2-манифестом = отказ И-1 у сторожа; откат обязан
      # вернуть РАБОТОСПОСОБНУЮ версию. Атомарная замена, как при установке.
      ROLL_SHA="$SBIN_DST/lib_session.sh.sha256"
      ROLL_SHA_NEW="$ROLL_SHA.new.$$"
      if sha256sum <"$SBIN_DST/lib_session.sh" | cut -d' ' -f1 > "$ROLL_SHA_NEW" && [ -s "$ROLL_SHA_NEW" ]; then
        chmod 444 "$ROLL_SHA_NEW" || { rm -f "$ROLL_SHA_NEW"; die_write "$ROLL_SHA"; }
        chown root:root "$ROLL_SHA_NEW" || { rm -f "$ROLL_SHA_NEW"; die_write "$ROLL_SHA"; }
        mv -f -- "$ROLL_SHA_NEW" "$ROLL_SHA" || die_write "$ROLL_SHA"
      else
        rm -f "$ROLL_SHA_NEW"
        printf 'ОТКАЗ: не записан sha256-манифест %s\n' "$ROLL_SHA" >&2
        exit 1
      fi
    fi
    n_units=0
    for u in $UNITS; do
      if [ -f "$BACKUP/$u" ]; then
        cp -- "$BACKUP/$u" "$ETC_DST/$u" \
          || { printf 'ОТКАЗ: запись %s/%s\n' "$ETC_DST" "$u" >&2; exit 1; }
        chmod 644 "$ETC_DST/$u" || die_write "$ETC_DST/$u"
        chown root:root "$ETC_DST/$u" || die_write "$ETC_DST/$u"
        n_units=$((n_units + 1))
      fi
    done
    # Откат — единый акт: reload + restart + доказательство ЗАВЕРШЕНИЯ
    # НОВОГО запуска (И-6b v2, Рв2-5: юнит oneshot, ActiveState=inactive —
    # норма; Result=success И свежий ExecMainExitTimestamp позже T0 отката —
    # старый успех не считается; переустановка ПОСЛЕ отката маскирует
    # неработоспособность — находка 2 круга 2; отказ — именованный).
    command -v "$SYSTEMCTL" >/dev/null 2>&1 \
      || { printf 'NOT_IMPLEMENTED: нет %s\n' "$SYSTEMCTL" >&2; exit 2; }
    t0="$(date +%s%N)"
    "$SYSTEMCTL" daemon-reload >/dev/null 2>&1 \
      || { printf 'ОТКАЗ: rollback: daemon-reload не удался\n' >&2; exit 1; }
    "$SYSTEMCTL" restart "$UNIT" >/dev/null 2>&1 \
      || { printf 'ОТКАЗ: rollback: restart %s не удался\n' "$UNIT" >&2; exit 1; }
    why="$(oneshot_new_run_done "$UNIT" "$t0")" \
      || { printf 'ОТКАЗ: юнит не завершил новый запуск после отката: %s (%s)\n' "$UNIT" "$why" >&2; exit 1; }
    # Самопроверка: адресаты побайтово = BACKUP. Без install между откатом и
    # наблюдением.
    rc=0
    for f in orch-peak lib_session.sh; do
      if [ -f "$BACKUP/$f" ]; then check_one "$SBIN_DST/$f" "$BACKUP/$f" || rc=1; fi
    done
    for u in $UNITS; do
      if [ -f "$BACKUP/$u" ]; then check_one "$ETC_DST/$u" "$BACKUP/$u" || rc=1; fi
    done
    # А-1 (круг 5): манифест согласован с установленной библиотекой — иначе
    # откат оставил бы сторожа, который откажется стартовать (И-1).
    if [ -f "$SBIN_DST/lib_session.sh.sha256" ]; then
      [ "$(cut -d' ' -f1 "$SBIN_DST/lib_session.sh.sha256")" = "$(sha256sum <"$SBIN_DST/lib_session.sh" | cut -d' ' -f1)" ] \
        || { printf 'ОТКАЗ: расхождение %s\n' "$SBIN_DST/lib_session.sh.sha256" >&2; exit 1; }
    fi
    if [ "$rc" -ne 0 ]; then
      printf 'ОТКАЗ: откат не восстановил адресаты побайтово\n' >&2
      exit 1
    fi
    printf 'откат выполнен: orch-peak + %d юнитов из %s; юнит завершил новый запуск успешно (Result=success, свежий ExecMainExitTimestamp)\n' "$n_units" "$BACKUP"
    exit 0
    ;;
  *) usage ;;
esac
