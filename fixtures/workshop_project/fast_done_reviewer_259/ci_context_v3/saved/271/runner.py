#!/usr/bin/env python3
"""Единый список lanes CI Complior-back (CMP-BCK-130): одни и те же команды локально и в GitHub Actions.

  python3 tests/tools/run_backend_ci.py --local [--out DIR] [--donor DIR]   все lanes подряд (disposable PG18 в docker,
                                                                     если COMPLIOR_TEST_PG_ADMIN_URL не задан)
  python3 tests/tools/run_backend_ci.py --lane backend [--out DIR]           один lane (так его вызывает workflow ci.yml)
  python3 tests/tools/run_backend_ci.py --aggregate --harness-only true|false < needs.json
                                                                     итог required: 0 только если весь обязательный
                                                                     набор (scope, harness-fixtures + LANES) есть и
                                                                     дал ожидаемый результат: полный прогон — success
                                                                     у каждого; сокращённый (harness-only) — success
                                                                     у scope и harness-fixtures, skipped у тяжёлых
                                                                     lanes (failure/cancelled/неожиданный skipped/
                                                                     отсутствие/неизвестный job → 1)
  python3 tests/tools/run_backend_ci.py --list                               lanes и их команды

Каждая команда пишется в DIR/<lane>/NN.log, итог — DIR/summary.json: команда, rc, длительность, вид проверки
(static — без запуска сервиса и БД, runtime — живой процесс/БД/контейнер), версии инструментов, sha дерева.
Lane зелёный только если все его команды rc 0; NOT_RUN пишется отдельным статусом и за PASS не выдаётся.
validate_contract_v3_9 на 5.8.4 (CMP-BCK-133, контракт 106) — обязательная проверка, база сужена до пустого списка
2026-10-18: множество отказов обязано совпасть с базой известных отказов (tests/tools/contract-validator-known-failures.json);
новый отказ → rc 1; исправленный, но оставшийся в базе → rc 1 («убрать из базы»); совпадение → rc 0 со статусом
KNOWN_FAIL (не PASS). Статическая проверка не доказывает работу обработчиков. Предусловия lane (npm ci, pip install, сервис PG) готовит
workflow либо --local; обёртка не ставит зависимости молча, а отказывает с названной причиной.
Результат — код возврата: 0 — все lanes success, 1 — есть отказ, 2 — ошибка запуска.
"""
import argparse, datetime, hashlib, json, os, platform, shutil, socket, subprocess, sys, tempfile, time
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
PY = sys.executable
KNOWN_FAILURES = 'tests/tools/contract-validator-known-failures.json'
# Прежние расположения базы на origin/main: перенос файла (перестройка по эталону, 2026-10-20)
# не обнуляет доверенную точку — база по-прежнему сверяется с последней версией на main.
KNOWN_FAILURES_PRIOR = ('tools/contract-validator-known-failures.json',)
# sha256 исходной базы 5.8.3 — доверенная точка, пока на origin/main файла базы ещё нет (первое появление).
INITIAL_BASELINE_SHA256 = 'a3351793e2df97e64e05a103f0cb1733dbfc048447854857785ba37c110c5c81'
PG_IMAGE = 'postgres:18@sha256:74935e72241653ca55e0414067e6d8763aceb8a810eb51b452253ec3dcfc4336'
# Исходные миграции комплекта: на PR сверяются с базой переноса (новые изменения схемы — новыми номерами).
SQL_BASE = '842f4e99d6024ab62336a6a0be787ae667fb555b'
# Замороженные миграции: имя в базе SQL_BASE лежит в db/, текущее — в migrations/ (перестройка по эталону,
# 2026-10-20). Сверяются байты файла с блобом базы по прежнему пути, а не только diff одного пути.
SQL_FROZEN = [(f'db/{n}', f'migrations/{n}') for n in (
    '001_core.sql', '002_rls.sql', '003_finance.sql', '004_runtime_role_fixes.sql',
    '005_service_routing_and_effect_controls.sql', '006_deadline_basis_and_provenance.sql',
    '007_standalone_profile_assets.sql', '008_service_authorization_lifecycle.sql',
    '009_service_route_isolation.sql', '010_ux114_owners.sql', '011_profile_contact_extensions.sql',
    '012_evb_issuance_owner.sql', '013_profile_release_permissions.sql')]
AUDIT_EXCEPTIONS = 'audit-exceptions.json'
NPM = 'npm'


def npm(*args):
    return [NPM, 'run', '-s', *args]


# Контракт 230 (ПРОВОДКА): шаги публикации admitted chat wire. Их CLI (канон 230 и chat checker)
# работает не только в корне репо, но и в одноразовых каталогах/клонах, поэтому относительный
# ARCHITECTURE_ROOT (CI job arch: `.architecture`) там не разрешается — клетка отказа ловит не тот
# отказ. Контракт 233 (v2): юнит-гейт читает назначенную модель createRequire от корня —
# относительный корень там ERR_INVALID_ARG_VALUE, а не именованный отказ клетки. Раннер передаёт
# этим шагам АБСОЛЮТНЫЙ корень: относительный путь разрешается относительно корня репо.
# Абсолютный не меняется; отсутствующий/пустой не подставляется — шаг отказывает сам
# (rc 2), проверка не пропускается. Остальные шаги окружение не получают.
CHAT_WIRE_230_CHAT_M1 = [PY, 'tests/tools/check_client_snapshot.py', '--chat-m1', '--manifest',
                         'docs/contracts/chat-m1/publication.json']
CHAT_WIRE_230_BARE = ['bash', '.harness/fixtures/back_chat_wire_230/doors.sh', 'bare']
CHAT_WIRE_230_STEPS = (CHAT_WIRE_230_CHAT_M1, CHAT_WIRE_230_BARE)
# Контракт 233 (v2): пять SQL AST-site и native content-selection грузят модель kit через
# createRequire(path.join(root, 'package.json')) — корень обязан быть абсолютным.
UNIT_233_POLICY = ['node', '--test', 'tests/unit/233-document-policy.test.js']
UNIT_APPROVAL_TRUST = ['node', '--test', 'tests/unit/architecture-approval-trust.test.js']
# Контракт 240 (ПРОВОДКА-ЭНФОРСМЕНТ): native-батарея preview читает схемы и политику модели kit
# (model.cjs: git show по lock от ARCHITECTURE_ROOT) — только lane arch, корень абсолютный.
PREVIEW_240_BARE = ['bash', '.harness/fixtures/back_preview_240/doors.sh', 'bare']
# Контракт 235 (ПРОВОДКА-ЭНФОРСМЕНТ): e2e денежного контура исполняет product-копию канона
# 235 — тот же lock-пин модели (kit) читается по ARCHITECTURE_ROOT, поэтому шаг идёт с
# АБСОЛЮТНЫМ корнем (как шаги 230/240) и в полосе postgres, где kit выдаётся штатно.
E2E_235_MODEL_ATTEMPTS = [
    'node', '--test', '--test-concurrency=1', 'tests/e2e/235-model-attempts.test.js',
]
ABSOLUTE_ROOT_STEPS = (
    *CHAT_WIRE_230_STEPS,
    UNIT_233_POLICY,
    PREVIEW_240_BARE,
    E2E_235_MODEL_ATTEMPTS,
)


def absolute_architecture_root_env(cmd):
    """Окружение шага с назначенной архитектурой: абсолютный ARCHITECTURE_ROOT; None — как есть."""
    if not any(cmd is step for step in ABSOLUTE_ROOT_STEPS):
        return None
    root = os.environ.get('ARCHITECTURE_ROOT')
    if not root or os.path.isabs(root):
        return None
    env = dict(os.environ)
    env['ARCHITECTURE_ROOT'] = str((ROOT / root).resolve())
    return env


# (вид, описание, команда) — команда либо argv, либо имя встроенной проверки ('@…').
LANES = {
    # Контракт 167: жёсткая полоса внешней архитектуры. Обёртка tests/tools/run-arch.js — побайтовая
    # копия закреплённого kit по architecture.lock.json: она сама читает verifier с protected main, сверяет пин и
    # гоняет model-fitness + code-ratchet против backend-owned tests/architecture/. Пин и baseline —
    # backend-owned; обёртка не выбирает доверенный пин сама.
    'arch': [
        ('static', 'страж литералов архитектуры', [PY, 'tests/tools/check_snapshot_literals.py']),
        # Титул полосы архитектуры намеренно без номера пина: лог CI не публикует
        # идентичность снимка внешней архитектуры (контракт 243, И2).
        ('static', 'архитектура: model fitness + code-ratchet',
         ['node', 'tests/tools/run-arch.js']),
        # Контракт 190: private native-схемы закрытой границы агента — из lock-pinned kit
        # (не ручной allowlist); шаг сверяет сгенерированный файл побайтово. Шаг идёт в том
        # же lane, где kit уже установлен (ARCHITECTURE_ROOT + его node_modules).
        ('static', 'private-схемы D1: пересборка из kit совпадает с app/schemas/agent-private.js',
         ['node', 'tests/tools/gen-agent-private-contracts.js', '--check']),
        # Контракт 230 (ПРОВОДКА): публикация admitted chat wire — chat checker и bare-дверь
        # канона 230 идут в lane arch, где CI уже даёт штатный ARCHITECTURE_ROOT пина (в job
        # package kit'а нет). Без ARCHITECTURE_ROOT шаги отказывают (rc 2), а не пропускают
        # проверку; новая CI job не нужна.
        ('static', 'chat-m1 230: опубликованный комплект = живым Git-входам пина (check_client_snapshot --chat-m1)',
         CHAT_WIRE_230_CHAT_M1),
        ('static', 'канон 230: bare-дверь публикации admitted chat wire', CHAT_WIRE_230_BARE),
        # Контракт 233 v2 (ПРОВОДКА): юнит-клетки, которым нужна назначенная модель — пять
        # закреплённых SQL AST-site равны source/function/site модели и фактический payload
        # content-порта валидируется native schema.DocumentContentSelection. Идут в lane arch
        # по образцу 190/230 (только здесь CI даёт штатный ARCHITECTURE_ROOT пина); в lane
        # backend без kit те же клетки дают BROKEN_ENV skip, а не молча зелёный пропуск.
        ('static', '233 v2: пять SQL AST-site = модели и native content-selection (unit, из kit)',
         UNIT_233_POLICY),
        ('static', 'architecture: native approval trust (unit, from kit)',
         UNIT_APPROVAL_TRUST),
        # Контракт 240 (ПРОВОДКА-ЭНФОРСМЕНТ): bare-дверь канона preview AG-205 — все native-клетки
        # против настоящего VM-владельца preview (rc 0), публикация двух JSON сверяется побайтно.
        # Идёт в lane arch рядом с 230/233: модель читается из kit. Reference канона продуктом не
        # подставляется, чужие шаги и lanes не меняются.
        ('static', 'канон 240: bare-дверь versioned ephemeral preview (native-клетки + публикация)',
         PREVIEW_240_BARE),
    ],
    'backend': [
        ('static', 'версия Node = .node-version', npm('check:node')),
        ('static', 'производный контракт = корневой OpenAPI', ['node', 'tests/tools/gen-contracts.js', '--check']),
        ('static', 'lint: eslint + prettier', npm('lint')),
        ('static', 'структура: пути, VM-слои, граф require', [PY, 'tests/tools/check_backend_structure.py']),
        ('runtime', 'npm test: unit, contract, logging, structure (VM load)', [NPM, 'test']),
        ('runtime', 'smoke:http (настоящий TCP)', npm('smoke:http')),
        # Контракт 006 (ПРОВОДКА): гейт фикстурного мока обязателен в lane backend и стоит
        # ПОСЛЕ smoke:http — тот же loopback TCP, без БД и внешних сервисов. argv — список
        # (npm без shell): отказ шага красит lane → aggregate → CI, маскировки отказа нет.
        ('runtime', 'test:mock: fixture-mock getSession/getDisclosure (контракт 006)',
         npm('test:mock')),
        ('runtime', 'smoke:lifecycle (дочерний процесс, SIGTERM)', npm('smoke:lifecycle')),
        ('static', 'npm audit: high/critical блокируют без действующего исключения владельца', '@audit'),
    ],
    'postgres': [
        # Контракт 243 (ПРОВОДКА-ЭНФОРСМЕНТ): отдельный шаг канона истории 227 — bare-дверь
        # предмета на настоящем продукте (composition root server/main.js, штатный владелец
        # Conversation, role-bound PG18). Шаг идёт в существующей полосе postgres, где CI
        # теперь выдаёт проверенный kit (ARCHITECTURE_ROOT) и штатный сервис PG18; прежние
        # шаги полосы не заменяются. Ненулевой rc шага красит lane → aggregate → required
        # CI: зелёного skip не бывает (CI=true).
        ('runtime', 'canonical history 227',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/227-history-messages.test.js']),
        ('static', 'манифест миграций = migrations/ (и копия API)', ['node', 'server/infrastructure/migrations/gen-manifest.js', '--check']),
        ('static', f'migrations/001–013 не изменены относительно {SQL_BASE[:9]}', '@sql-frozen'),
        ('runtime', 'ядро 001–004 для test:core: отдельная БД + раннер 129 --through 004',
         ['node', 'tests/integration/core/prepare_db.js']),
        ('runtime', 'test:core: RLS/immutable/finance_journal/admin_audit на native PG18 (ядро подготовлено)',
         ['bash', '-c', 'COMPLIOR_TEST_PG_ADMIN_URL="${COMPLIOR_TEST_PG_ADMIN_URL%/*}/'
                         '${COMPLIOR_TEST_CORE_DB:-yadro121_core}" exec npm run -s test:core']),
        ('runtime', 'освобождение кластера: БД с ядром снята (остальные шаги чистят роли brokeros_*)',
         ['node', 'tests/integration/core/prepare_db.js', '--drop']),
        # Контракт 002 (ПРОВОДКА): гейт native-инвариантов 005–009 обязателен в lane postgres и стоит
        # ПОСЛЕ test:core. Шаг идёт после освобождения кластера: migratedDatabase() снимает БД mig_*
        # и роли brokeros_*/hc_*, а БД с ядром держит на них объекты — до её снятия отказ был бы ложным.
        # COMPLIOR_TEST_PG_ADMIN_URL шаг получает из окружения lane (как test:integration), отказ
        # шага красит lane → aggregate → CI: argv выполняется без shell, маскировки отказа нет.
        ('runtime', 'check:native-service-isolation: инварианты service routing/lifecycle (005–009) на native PG18',
         npm('check:native-service-isolation')),
        # Контракт 003 (ПРОВОДКА): гейт native-инвариантов миграций 010–013 обязателен в lane postgres и
        # стоит ПОСЛЕ шага 002 — тем же argv-способом (без shell, маскировки отказа нет) и тем же
        # COMPLIOR_TEST_PG_ADMIN_URL из окружения lane; ненулевой rc шага красит lane → aggregate → CI.
        ('runtime', 'check:native-owners-grants-idp: инварианты owners/contact/eVB/column grants (010–013) на native PG18',
         npm('check:native-owners-grants-idp')),
        ('runtime', 'test:integration: раннер миграций и health на PG18', npm('test:integration')),
        # Контракт 004 (ПРОВОДКА): гейт auth обязателен в lane postgres и стоит ПОСЛЕ test:core.
        # argv — список (npm без shell), отказ шага красит lane → aggregate → CI. Гейт сам
        # поднимает базу на native PG18 из COMPLIOR_TEST_PG_ADMIN_URL (доменные миграции
        # 001–014, auth-цепочка, посевы) и снимает её; без PG18 он завершается rc 2.
        ('runtime', 'test:auth: пароль, F03.02, сессии и two-replica security (контракт 004)',
         npm('test:auth')),
        # Контракт 181 (ПРОВОДКА): батарея B-DEBT-AUTH/A обязательна в lane postgres и стоит
        # ПОСЛЕ test:auth — тем же argv-способом (список, без shell; маскировки отказа нет).
        # Шаг судит живые клетки k01/k02/k03/k05 на PG18: production auth-адаптер не
        # экспонирует писателей грантов, а тестовая composition (tests/auth/grant-writers.js)
        # сеет настоящие строки домена и отзывает свой контекст. Без живого PG18/Node
        # шаг завершается rc 2 — зелёного skip не бывает.
        ('runtime', 'батарея 181: тест-фасад грантов вне production auth (4 живые клетки на PG18)',
         ['bash', 'tests/ci-fixtures/back_bdebt_auth_a_181/red_bdebt_auth_a_181.sh',
          '--cells', 'live']),
        # Контракт 005 (ПРОВОДКА): гейт транспорта команд обязателен в lane postgres и стоит
        # ПОСЛЕ test:core. argv — список (npm без shell), отказ шага красит lane → aggregate → CI.
        # Гейт сам поднимает базу на native PG18 из COMPLIOR_TEST_PG_ADMIN_URL (миграции 001–014,
        # посев зонд-мира, одноразовый nonce) и снимает её; без PG18 он завершается rc 2.
        ('runtime', 'check:command-transport: транспорт команд (admission/CAS/CSRF/квитанции/outbox) на native PG18',
         npm('check:command-transport')),
        # Контракт 163 (ПРОВОДКА): гейт транзакционной основы и изоляции данных обязателен в lane
        # postgres и стоит ПОСЛЕ check:command-transport — тем же argv-способом (без shell,
        # маскировки отказа нет); ненулевой rc шага красит lane → aggregate → CI.
        # Шаг зовёт fixture runtime батареи 163 С САМЫМ субъектом дерева
        # (tests/tools/check_transaction_foundation.js): раннер поднимает свой одноразовый PG18
        # (пин образа), дважды прогоняет штатный раннер миграций и независимо пересчитывает
        # вердикты четырёх клеток в собственных SQL-сессиях и по серверному jsonlog. Модель
        # (--model) в CI не зовётся: эталон — образец поведения, а не предмет проверки.
        # Без живого PG18/Node 24.22.0 шаг завершается rc 2 — зелёного skip не бывает.
        ('runtime', 'батарея 163: транзакционная основа и изоляция данных (4 клетки на живом PG18)',
         [PY, 'tests/ci-fixtures/transaction163/run_live.py',
          'tests/tools/check_transaction_foundation.js']),
        # Контракт 170 (ПРОВОДКА): красная батарея ACCESS_CONTEXT обязательна в lane postgres и
        # стоит ПОСЛЕ шагов 005/163 — прежние шаги сохраняются. Шаг зовёт red-runner БЕЗ --model:
        # эталон --model не предмет CI-проводки (модель — образец поведения, а не проверка).
        # Батарея поднимает свой одноразовый PG18 (пин образа) и судит живые клетки транспорта
        # (типизированный владелец, свой поток, текущий допуск до replay, outbox без ресурса,
        # locator без фиктивного ресурса, ограниченный relay). Без живого PG18/Node 24.22.0
        # шаг завершается rc 2 — зелёного skip не бывает.
        ('static', 'батарея 170: ACCESS_CONTEXT в транспорте команд (red-runner без model)',
         ['bash', 'tests/ci-fixtures/back_access_context_170/red_back_access_context_170.sh']),
        # Контракт 173 (ПРОВОДКА): продуктовые e2e openConversation обязаны идти в lane
        # postgres ПОСЛЕ батареи 170 и НЕ заменять прежние шаги 005/163 — тот же argv-способ
        # (список, без shell; маскировки отказа нет). Файл поднимает свой одноразовый PG18
        # (пин образа) с полным журналом миграций и составом server/main: клетки без Р4
        # зелёные, зависимые от Р4 закрыты именованным отказом «Р4 не допущен» без эффекта.
        # Без живого PG18/Node 24.22.0 шаг завершается отказом — зелёного skip не бывает.
        ('runtime', 'e2e 173: openConversation writer/admission (клетки без Р4 + именованная граница Р4)',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/173-open-conversation.test.js']),
        # Контракт 188 (ПРОВОДКА, B-DEBT-ENTRY #771): продуктовые e2e cutover входной Mission —
        # девять command-путей и все query/safe-read consumer каталога на настоящем composition
        # root, штатном catalogue и role-bound PG18 (свой одноразовый кластер на файл, пин образа,
        # провижин под brokeros_provisioner без наследования). Шаг идёт ПОСЛЕ e2e 173 и НЕ
        # заменяет ни прежние шаги 005/163/170/173, ни красную батарею 188 (она судит reference
        # и D06/least-privilege отдельно): файлы без skip/todo, пустого набора и без
        # runtime-ссылок на каталог батарей. Без живого PG18/Node 24.22.0 шаг завершается
        # отказом — зелёного skip не бывает.
        ('runtime', 'e2e 188: entry cutover — command-пути и query-consumer без технической Mission',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/188-entry-commands.test.js',
          'tests/e2e/188-entry-catalogue.test.js']),
        # Контракт 001 (ПРОВОДКА): гейт покрытия e2e-ответов обязателен в lane postgres и стоит
        # ПОСЛЕ test:core — тем же argv-способом (без shell, маскировки отказа нет); ненулевой
        # rc шага красит lane → aggregate → CI. Гейт PG не требует (считает клетки реализованных
        # операций и запускает tests/e2e); на нулевом main шаг зелёный (инвариант И6 контракта).
        ('runtime', 'check:e2e-coverage: каждый объявленный ответ реализованной операции покрыт e2e (контракт 001)',
         npm('check:e2e-coverage')),
        # Контракт 190 (ПРОВОДКА): bare product e2e закрытой границы агента подключён в
        # существующую postgres-lane — настоящий composition root, role-bound пулы и life-cycle
        # tick на своём одноразовом PG18 (свой кластер: шаг создаёт и снимает логины ролей).
        # Шаг идёт ПОСЛЕ check:e2e-coverage: private-пути агента не входят в каталог операций
        # OpenAPI, поэтому счётчик клеток гейта 001 не меняется.
        ('runtime', 'e2e 190: закрытый вход агента (composition root, role-bound пулы, life-cycle tick)',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/190-agent-entry.test.js']),
        # Контракт 212 (ПРОВОДКА): продуктовые e2e listPolicies подключены в существующую
        # postgres-lane — настоящий composition root, штатный каталог и role-bound PG18
        # (свой одноразовый кластер на файл, пин образа; полисы сеет доверенный канал —
        # писателя полисов в дереве нет). Шаг идёт ПОСЛЕ check:e2e-coverage и НЕ заменяет
        # прежние шаги: гейт 001 сам прогоняет файл в discovery, здесь — адресные
        # HTTP/RLS-инварианты чтения (живой отзыв, текущая версия, отсутствие записей).
        # Без живого PG18/Node 24.22.0 шаг завершается отказом — зелёного skip не бывает.
        ('runtime', 'e2e 212: свои полисы — listPolicies на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/212-list-policies.test.js']),
        # Контракт 218 (ПРОВОДКА): продуктовые e2e списка и повторного открытия Conversation
        # подключены в существующую postgres-lane — настоящий composition root, штатный
        # каталог и role-bound PG18 (свой одноразовый кластер на файл, пин образа; память и
        # часы anchor'ов — приватный constructor input того же состава). Шаг идёт ПОСЛЕ
        # e2e 212 и НЕ заменяет прежние шаги: операции внутренние (wire h317 не опубликован),
        # поэтому гейт 001 их в знаменатель не берёт; здесь — адресные клетки чтения (живой
        # отзыв, пагинация курсором, 410 RESET_REQUIRED, отсутствие записей).
        # Без живого PG18/Node 24.22.0 шаг завершается отказом — зелёного skip не бывает.
        ('runtime', 'e2e 218: список и повторное открытие Conversation на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/218-conversation-list.test.js']),
        # Контракт 244 (ПРОВОДКА): продуктовый e2e newest-first истории и older keyset-курсора
        # listTurns подключён в существующую postgres-lane — настоящий composition root,
        # настоящий владелец app/application/conversation/list-turns.js и role-bound PG18
        # (свой одноразовый кластер на файл, пин образа). Шаг идёт ПОСЛЕ e2e 218 и НЕ заменяет
        # прежние шаги: операция внутренняя (wire h317 не опубликован), поэтому гейт 001 её в
        # знаменатель не берёт; здесь — адресные клетки порядка ingress.created_at DESC /
        # turn_id DESC, keyset-продолжения без OFFSET, границ 1…100, непрозрачного подписанного
        # курсора (RESET_REQUIRED) и живой перепроверки допуска на каждой странице.
        # Файл не импортирует .harness и не использует reference: зелёного skip не бывает.
        ('runtime', 'e2e 244: newest-first история и older keyset-курсор listTurns на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/244-history-order.test.js']),
        # Контракт 244 (ПРОВОДКА-ЭНФОРСМЕНТ): product-копия канона 244 исполняется в существующей
        # postgres-lane ПОСЛЕ e2e 244 и НЕ заменяет прежние шаги. Каталог
        # tests/ci-fixtures/back_history_order_244/ — исполняемая копия клеток канона (cases/run/
        # control/stabs/mirror) на настоящем владельце list-turns.js, настоящем composition root и
        # role-bound PG18 (свой одноразовый кластер на файл, пин образа); .harness не импортируется,
        # kit (ARCHITECTURE_ROOT) не требуется — job postgres его не получает. Клетка mirror-successor
        # сверяет successor-пары с каталогом по Git-объектам (fetch-depth: 0) и .harness-архивам как
        # данным. Отказ шага красит lane → aggregate → CI: зелёного skip не бывает.
        ('runtime', 'батарея 244: канон истории newest-first (product-копия) на живом PG18',
         ['node', 'tests/ci-fixtures/back_history_order_244/run.cjs', 'bare']),
        # Контракт 233 (ПРОВОДКА): приём документов и привязки чтения (AG-201) подключены в
        # существующую postgres-lane — native e2e на настоящем composition root, фиксированных
        # маршрутах существующего host и role-bound PG18 (свой одноразовый кластер на файл,
        # пин образа; синтетичен только внешний край хранилища). Шаг идёт ПОСЛЕ e2e 218 и НЕ
        # заменяет прежние шаги: каталожные getDocument/getDocumentContent обслуживаются
        # фиксированными маршрутами без дескриптора в дереве api, поэтому гейт 001 их в
        # знаменатель не берёт; здесь — адресные клетки карантина, release по evidence + CAS,
        # точных байтов, отзыва допуска, курсора, второго writer и replay/рестарта/отката.
        # Без живого PG18/Node 24.22.0 шаг завершается отказом — зелёного skip не бывает.
        ('runtime', 'e2e 233: приём документов и привязки чтения на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/233-document-ingestion.test.js']),
        # Контракт 233 (ПРОВОДКА-ЭНФОРСМЕНТ): scoped bare233 — native HTTP/PG/owner батарея из
        # 62 клеток против настоящего product (rc 0), отдельно от e2e: независимая проверка
        # одних и тех же инвариантов. Дверь поднимает свой PG18 (случайный порт) и читает
        # каталог батареи из .harness/fixtures/back_document_ingestion_233/. Kit для bare не
        # нужен (вход двери bare не требует ARCHITECTURE_ROOT); job postgres kit не получает.
        ('runtime', 'батарея 233: native HTTP/PG/owner приёма документов (scoped bare)',
         ['bash', '.harness/fixtures/back_document_ingestion_233/doors.sh', 'bare']),
        # Контракт 269 (ПРОВОДКА): делегированное чтение истории разговора и claim bootstrap —
        # native e2e на настоящем composition root, настоящей миграции 039 и role-bound PG18
        # (свой одноразовый кластер на файл, пин образа). Шаг идёт ПОСЛЕ e2e 233 и НЕ заменяет
        # прежние шаги: приватные пути агента не входят в каталог операций OpenAPI, поэтому гейт
        # 001 их в знаменатель не берёт; здесь — адресные клетки: public create → GENERAL-ресурс,
        # исходные ссылки допуска в намерении пробуждения, bootstrap только в CLAIMED,
        # делегированный контекст (acting party — исходная сторона, оба основания, права
        # conversation:read, ресурс — ровно один разговор) и именованные отказы без записи.
        # Без живого PG18/Node 24.22.0 шаг завершается отказом — зелёного skip не бывает.
        ('runtime', 'e2e 269: делегированная история разговора и bootstrap claim на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/269-agent-owner-channels.test.js']),
        # Контракт 266 (В24-10): owner-scoped getLetterRegistration для post:read — e2e на
        # настоящем composition root, role-bound PG18 (свой одноразовый кластер на файл,
        # пин образа) и настоящем HTTP; синтетичен только внешний край хранилища. Клетки:
        # своя доступная пара (MATERIALIZED/PENDING), непрозрачный 404 на отсутствующей/
        # чужой/неверной паре и недоступном источнике, неизменность пути documents:read и
        # прежнего 403 соседей, граница ролей, GET как чистое чтение. Шаг идёт в существующей
        # полосе postgres ПОСЛЕ батареи 233 и НЕ заменяет прежние шаги; зелёного пропуска нет.
        ('runtime', 'e2e 266: owner-scoped регистрация post-only на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/266-letter-registration.test.js']),
        # Контракт 248 (ПРОВОДКА-ЭНФОРСМЕНТ, редакция 2): e2e248 с настоящим bare — семь
        # role-сайтов транспорта (команда 005/170/188, admission 173/217/225, history 227,
        # чтение 218) не возвращают следующему потребителю пула API чужую роль, aborted tx
        # и мёртвого клиента. tests/e2e/248-role-leak.test.js запускает ТОТ ЖЕ bare-канон
        # в виде product-копии (tests/ci-fixtures/back_role_leak_248/run.cjs — байтовое
        # зеркало .harness/fixtures/back_role_leak_248 по mirror-catalog.json) на продукте:
        # без эталонной модели и без skip — rc 2 (BROKEN_ENV) краснит e2e, а не пропускает
        # шаг. Канон поднимает свой одноразовый PG18; kit НЕ требуется (факт CI #1327: job
        # postgres его не имеет) — дочерний процесс получает окружение без
        # ARCHITECTURE_ROOT/NODE_PATH, входы детерминированы самой копией
        # (admission-policy.json — часть зеркала). Шаг идёт ПОСЛЕ батареи 233 и НЕ заменяет
        # прежние шаги; зелёного пропуска нет.
        ('runtime', 'e2e 248: роль не возвращается в API pool после role-UoW (bare product-копия без kit)',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/248-role-leak.test.js']),
        # Контракт 240 (ПРОВОДКА-ЭНФОРСМЕНТ): e2e preview AG-205 на настоящем Fastify host и PG18
        # (свой одноразовый кластер на файл, пин образа): две scoped session, подписка до send,
        # duplicate/conflict, четыре предела, stop/revoke, expiry/restart, commit-before-FINISHED.
        # Шаг ПОСЛЕ батареи 233 и НЕ заменяет прежние. Без Node 24.22.0/живого PG18 — отказ, не skip.
        ('runtime', 'e2e 240: versioned ephemeral preview на живом PG18 (два маршрута существующего host)',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/240-preview.test.js']),
        # Контракт 106 (HA-108B): e2e напоминания о подтверждённом сроке — claim планировщика,
        # развёртывание намерения, шлюз эффекта и заблокированная клиентская отправка. Настоящий
        # composition root (server/main.js), настоящая role-bound БД (PostgreSQL 18, полный журнал
        # миграций) и настоящий порт deadline-mail; синтетичен только ВНЕШНИЙ край провайдера
        # (тестовая заглушка, независимая от продукта). Шаг ПОСЛЕ e2e 240 и НЕ заменяет прежние:
        # клетки адресные (claim/replay/конфликт/чужий скоуп/NOT_DUE/отзыв/профиль/сбои).
        # Без Node 24.22.0/живого PG18 — отказ, не skip.
        ('runtime', 'e2e 106: напоминание о подтверждённом сроке на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/106-deadline-mail.test.js']),
        # Контракт 256 (ПРОВОДКА-ЭНФОРСМЕНТ): продуктовый e2e канонической остановки поколения
        # Conversation подключён в существующую postgres-lane — настоящий composition root, штатный
        # каталог и role-bound PG18 (свой одноразовый кластер на файл, пин обража). Шаг идёт ПОСЛЕ
        # e2e 240 и НЕ заменяет прежние шаги: операции внутренние (wire h317 не опубликован), поэтому
        # гейт 001 их в знаменатель не берёт; здесь — адресные клетки остановки (реплей команды, CAS
        # поколения, гонка stop/accept, откат, роли и identity, terminal-only запись намерения
        # пробуждения). Без Node 24.22.0/живого PG18 шаг завершается отказом — зелёного skip не бывает.
        ('runtime', 'e2e 256: каноническая остановка поколения Conversation на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/256-stop.test.js']),
        # Контракт 263 (AG-102C, ПРОВОДКА-ЭНФОРСМЕНТ): продуктовый e2e committed-событий
        # разговора подключён в существующую postgres-lane — настоящий composition root, штатный
        # каталог и role-bound PG18 (свой одноразовый кластер на файл, пин образа). Шаг идёт ПОСЛЕ
        # e2e 256 и НЕ заменяет прежние шаги: операция внутренняя (wire h317 не опубликован),
        # поэтому гейт 001 её в знаменатель не берёт; здесь — адресные клетки страницы и потока
        # (порядок и дыры, курсор и reset, снимок и гонка, ACL и capability, квота, принятый
        # переход 231 с вычисленным outcome, исторический accepted без outcome, uncommitted).
        # Без Node 24.22.0/живого PG18 шаг завершается отказом — зелёного skip не бывает.
        ('runtime', 'e2e 263: committed-события разговора, курсор и поток на живом PG18',
         ['node', '--experimental-eventsource', '--test', '--test-concurrency=1',
          'tests/e2e/263-events.test.js']),
        # Контракт 270 (ПРОВОДКА): продуктовый e2e публичной HTTP-семьи chat-m1 (/v1/harness/*)
        # подключён в существующую postgres-lane — настоящий composition root, опубликованный
        # wire docs/contracts/chat-m1/openapi.json, native-сессия и role-bound PG18 (свой
        # одноразовый кластер на файл, пин образа). Шаг идёт ПОСЛЕ e2e 263 и НЕ заменяет
        # прежние шаги: десять операций семьи обслуживаются по опубликованным путям и схемам
        # (граница — одна точка wire-композиции поверх прежних внутренних швов Conversation и
        # disclosures). Здесь — адресные клетки публикации: bearer-путь по каждой операции,
        # 401 без сессии, cookie fail-closed (401 и 403 CSRF), неразличимость отсутствующего и
        # чужого объекта, неизвестные поля и неверная версия семейства, replay и конфликт
        # идемпотентности, If-Match (428/412), чистое чтение, настоящий SSE с курсором и
        # RESET_REQUIRED и освобождением места подписчика, отказ устаревшего показа notices.
        # Файл не импортирует оснастку .harness. Без Node 24.22.0/живого PG18 шаг завершается
        # отказом — зелёного skip не бывает.
        ('runtime', 'e2e 270: публичная HTTP-семья chat-m1 (/v1/harness/*) на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/270-chat-http.test.js']),
        # Контракт 249 (UDAL-VYGRUZKA, ПРОВОДКА, срез A): продуктовый e2e запросов прав
        # субъекта подключён в существующую postgres-lane — настоящий composition root,
        # штатный каталог (createDataRightsRequest/getDataRightsRequest, openapi.json 5.8.5)
        # и role-bound PG18 (свой одноразовый кластер на файл, пин образа, полный журнал
        # миграций). Шаг идёт ПОСЛЕ e2e 263 и НЕ заменяет прежние шаги: операции публикуются
        # дескрипторами дерева api (гейт 001 берёт их в знаменатель покрытия), здесь —
        # адресные клетки приёма/статуса (intake≠completion, intake≠purge, отказы ДО
        # записи, закрытый отказ, второй writer, атомарный откат, replay/conflict,
        # отображение типов, BLOCKED-ворота). Исполнение прав остаётся заблокированным
        # (RIGHTS_EXECUTION_BLOCKED): активаций в шаге нет, новые wire не публикуются.
        # Без Node 24.22.0/живого PG18 шаг завершается отказом — зелёного skip не бывает.
        ('runtime', 'e2e 249: intake/status запросов прав субъекта на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/249-data-rights.test.js']),
        # Контракт 265 (ПРОВОДКА): продуктовый e2e доказательной базы дела подключён в
        # существующую postgres-lane — настоящий composition root, штатный каталог и
        # role-bound PG18 (свой одноразовый кластер на файл, пин образа). Шаг идёт ПОСЛЕ
        # e2e 263 и НЕ заменяет прежние шаги: адресные клетки предмета — недоступный
        # источник исключается ДО пагинации (курсор по одной видимой популяции, лишнего
        # continuation нет), закрытая ссылка вне описи, недоступное дело — неразличимый 404,
        # клиентское закрытие не завершает дело, повтор той же команды возвращает исходную
        # квитанцию без второго эффекта, историческая строка не переписывается.
        # Без Node 24.22.0/живого PG18 шаг завершается отказом — зелёного skip не бывает.
        ('runtime', 'e2e 265: доказательная база дела — фильтр источников и клиентское закрытие на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/265-case-evidence-n24.test.js']),
        # Контракт 235 (AG-102D4, ПРОВОДКА-ЭНФОРСМЕНТ): продуктовый e2e денежного контура —
        # попытка модели, общий scope-cap (EUR cents, календарный день Europe/Berlin) и
        # терминальный расчёт — подключён в существующую postgres-lane: настоящий
        # composition root (server/main.js) с ВНУТРЕННИМ фасадом runLifecycle, штатный
        # каталог и role-bound PG18 (одноразовый кластер канона), миграция 036 и реальные
        # владельцы worker.run-state. Шаг идёт ПОСЛЕ e2e 263 и НЕ заменяет прежние шаги;
        # новых jobs и role-норм нет. reviewed-канон перенесён в
        # tests/ci-fixtures/back_attempts_235/ и исполняется как product-копия: эталонной
        # модели и skip нет — rc 2 (BROKEN_ENV) краснит шаг, а не пропускает его. Канон
        # читает модель по lock-пину, поэтому шаг идёт с АБСОЛЮТНЫМ ARCHITECTURE_ROOT
        # (как шаги 230/240) — полоса postgres выдаёт проверенный kit (контракт 243).
        ('runtime', 'e2e 235: попытка модели и общий денежный учёт на живом PG18',
         E2E_235_MODEL_ATTEMPTS),
        # Контракт 271 (FAST-TRACK R-1012): сквозной e2e каналов доставки агента pull/ack —
        # подключён в существующую postgres-lane: настоящий composition root (server/main.js)
        # с НАСТОЯЩИМ инвентарём владельцев (server/agent-owner-bindings.json — состав не
        # подменяется), штатный каталог и role-bound PG18 (одноразовый кластер на файл, пин
        # образа). Клетки: намерение пробуждения ставится штатным путём (владелец
        # worker.run-state в role-bound транзакции роли API), затем pull, подтверждение и
        # повтор той же квитанции; именованные отказы доставки — без эффекта. Шаг идёт ПОСЛЕ
        # e2e 235 и НЕ заменяет прежние шаги; новых jobs и role-норм нет.
        ('runtime', 'e2e 271: каналы доставки агента pull/ack на живом PG18',
         ['node', '--test', '--test-concurrency=1', 'tests/e2e/271-agent-owner-channels.test.js']),
        # Контракт 165 (ПРОВОДКА): страховочная сетка реализованных HTTP-операций обязательна
        # в lane postgres и стоит ПОСЛЕ check:e2e-coverage — существующий шаг 001 и шаг 163
        # остаются нетронутыми. check:e2e-coverage сам новый tests/e2e/165-characterization.test.js
        # ПОДКЛЮЧАЕТ, но клетки k01–k05 (независимый recorder, два одинаковых прогона, обратный
        # порядок регистрации, пять адресных проб мутированного ответа) не исполняет — их
        # исполняет красный runner батареи 165 в subject-режиме. Шаг поднимает свой одноразовый
        # PG18 (пин образа) через сам сценарий; без Node 24.22.0/живого PG18 шаг завершается
        # rc 2 — зелёного skip не бывает.
        ('runtime', 'батарея 165: страховочная сетка реализованных HTTP-операций (5 клеток на живом PG18)',
         '@char165'),
        # Контракт 186 (ПРОВОДКА): батарея B-DEBT-AUTH/B обязательна в lane postgres и стоит
        # В КОНЦЕ полосы — после шагов, снимающих свои БД (ядро, mig_*, реестры 152): свидетель
        # батареи чистит кластер от ролей brokeros_*/hc186_* под advisory lock, поэтому после
        # шагов, которым эти роли нужны, а не между ними. Шаг — встроенная проверка (образец
        # 165): она снимает COMPLIOR_TEST_PG_ADMIN_URL, чтобы свидетель поднял свой одноразовый
        # PG18 (общий кластер полосы после шагов e2e не чист — см. battery186()). Отказ шага
        # красит lane → aggregate → CI: маскировки отказа нет.
        ('runtime', 'батарея 186: независимое доказательство provisioning identity (7 клеток на живом PG18)',
         '@battery186'),
        # Контракт 186 v2 (ПРОВОДКА): положительный контроль — честная модель, построенная от
        # ЗАКРЕПЛЁННОГО эталона frozen/contracts/186/1 (дерево ДО реализации): тот же свидетель
        # на живом PG18 должен дать 7/7 зелёных и на модели. Без него шаг не отличает «годная
        # ветка» от «дефектная» (замечание адверсария contracts-186-impl-1 Б1). Модель строится
        # клоном дерева с откатом на тег — тег есть в checkout (fetch-depth: 0). Кластер — тот же
        # одноразовый, что и у соседнего шага: COMPLIOR_TEST_PG_ADMIN_URL снимается по той же
        # причине (свидетель чистит кластер от ролей brokeros_*). Отказ шага красит lane.
        ('runtime', 'батарея 186: честная модель (положительный контроль от эталона)',
         '@battery186-model'),
    ],
    'checks': [
        ('static', 'lint-стандарты 115: фикстуры правил краснеют ровно своим правилом', npm('test:standards-lint')),
        ('static', 'provenance', '@provenance'),
        ('static', 'стандарты', [PY, 'tests/tools/check_backend_standards.py', '--root', '.']),
        ('static', 'фикстуры стандартов (valid → 0, остальные → 1)', '@standards-fixtures'),
        # Контракт 187: локальные артефакты CI — батарея в lane checks (как 186 в postgres).
        ('static', 'локальные артефакты CI 187 (upload-artifact → локальный каталог)',
         [PY, 'tests/ci-fixtures/back_local_ci_artifacts_187/red_local_ci_artifacts_187.py']),
    ],
    'image': [
        ('runtime', 'smoke:image: docker build, non-root, liveness/readiness, SIGTERM', npm('smoke:image')),
    ],
    'package': [
        ('static', 'generate_derived в одноразовой копии: производные выходы = закоммиченным', '@derived'),
        # Контракт 162 (ПРОВОДКА): проверка снимка и красная батарея обязательны в lane package —
        # публикация не зеленее локальной приёмки. Шаги стоят после @derived: производные выходы
        # (включая манифест снимка) должны совпадать с закоммиченными.
        ('static', 'клиентский снимок 162: манифест = живым исходникам (check_client_snapshot)',
         [PY, 'tests/tools/check_client_snapshot.py', '--check', '--manifest', 'docs/backend/CLIENT-SNAPSHOT.json']),
        # Контракт 175 (ПРОВОДКА): сразу после проверки снимка package lane меряет покрытие
        # контекста каталога — любой SOURCE_HASH/FRAGMENT_HASH/PAYLOAD/COVERAGE отказ даёт
        # nonzero; публикация не зеленее локальной приёмки.
        ('static', 'покрытие контекста каталога (check_context_coverage)',
         [PY, 'tests/tools/check_context_coverage.py']),
        ('static', 'батарея 162: клиентский снимок интерфейса №1 (7 клеток)',
         [PY, 'tests/ci-fixtures/snapshot162/sverka_jadro.py']),
        # Контракт 166 (ПРОВОДКА): побайтовая сверка блока дельты 147 обязательна в lane
        # package — статический argv-шаг (без shell и без PostgreSQL) сразу после батареи
        # 162 и до verify_handoff. Согласованная правка блока 147 в core и published после
        # штатной пересборки иначе проходит gen-contracts --check и generate_derived --check
        # (долг 147 С4): шаг судит байты блока по неподвижному эталону валидатора.
        ('static', 'validate_import_315: байты дельты 147 в core и published',
         [PY, 'tests/spec-3.15/validate_import_315.py']),
        ('static', 'verify_handoff', [PY, 'tests/tools/verify_handoff.py']),
        ('static', 'validate_alignment_11782_31422', [PY, 'tests/tools/validate_alignment_11782_31422.py']),
        ('static', 'validate_invitation_target_31421', [PY, 'tests/tools/validate_invitation_target_31421.py']),
        ('static', 'verify_ux175', [PY, 'tests/tools/verify_ux175.py']),
        ('static', 'validate_contract_v3_9: обязательная проверка 5.8.4 (CMP-BCK-133, контракт 106)', '@contract-validator'),
    ],
    'historical': [
        ('runtime', 'tests/historical-server/ SYNTHETIC 3.9: npm test', [NPM, '--prefix', 'tests/historical-server', 'test']),
        ('runtime', 'tests/historical-server/ mock 5.8.2 по TCP: npm run test:mock', [NPM, '--prefix', 'tests/historical-server', 'run', 'test:mock']),
    ],
}
LOCAL_ORDER = ['arch', 'backend', 'checks', 'postgres', 'image', 'package', 'historical']
assert sorted(LOCAL_ORDER) == sorted(LANES)
# Обязательные job'ы CI рядом с тяжёлыми lanes (контракт 164): scope доказывает сокращённый
# прогон, harness-fixtures судит изменённые фикстуры `.harness/**` без PostgreSQL.
AGGREGATE_JOBS = ('scope', 'harness-fixtures')


def failure_operation(failure_id):
    """operationId отказа валидатора: «revokePartnerGrant_conditional_policy» → «revokePartnerGrant»."""
    return failure_id.split('_', 1)[0]


def load_baseline(text):
    """База известных отказов: уникальные ID и отпечаток каждой их операции, без лишних отпечатков."""
    base = json.loads(text)
    ids, fps = base['failure_ids'], base['fingerprints']
    if not (isinstance(ids, list) and all(isinstance(x, str) for x in ids)) or len(set(ids)) != len(ids):
        raise ValueError('failure_ids — список уникальных строк')
    ops = fingerprinted_operations(ids)
    if not isinstance(fps, dict) or set(fps) != ops or not all(isinstance(v, str) and len(v) == 64 for v in fps.values()):
        raise ValueError('fingerprints — ровно операции составных отказов (не *_source_consumers), sha256')
    return base


def fingerprinted_operations(ids):
    """Операции, чей допуск привязан к отпечатку: составные отказы (CAS, conditional policy и др.) зависят от объекта
    операции. *_source_consumers зависит от реестра потребителей, а не от объекта: частичная починка операции
    (например, CAS) при ещё ненайденном потребителе не должна блокироваться."""
    return {failure_operation(x) for x in ids if not x.endswith('_source_consumers')}


def operation_fingerprints(root):
    """{operationId: sha256} — объект операции OpenAPI с методом, путём и раскрытыми $ref (рекурсивно)."""
    import yaml  # PyYAML — из requirements-validation.txt (lane package)
    doc = yaml.safe_load((Path(root) / 'docs/contracts/BrokerOS_Unified_OpenAPI_v3.yaml').read_text(encoding='utf-8'))

    def resolve(node, stack):
        if isinstance(node, dict):
            ref = node.get('$ref')
            if isinstance(ref, str) and ref.startswith('#/'):
                if ref in stack:
                    return {'$ref-cycle': ref}
                target = doc
                for part in ref[2:].split('/'):
                    target = target[part.replace('~1', '/').replace('~0', '~')]
                return {'$ref': ref, 'resolved': resolve(target, stack | {ref})}
            return {k: resolve(v, stack) for k, v in node.items()}
        if isinstance(node, list):
            return [resolve(v, stack) for v in node]
        return node

    out = {}
    for path, methods in doc['paths'].items():
        shared = methods.get('parameters') if isinstance(methods, dict) else None
        for method, op in methods.items():
            if not isinstance(op, dict) or 'operationId' not in op:
                continue
            obj = {'path': path, 'method': method, 'path_parameters': resolve(shared, frozenset()),
                   'operation': resolve(op, frozenset())}
            blob = json.dumps(obj, sort_keys=True, ensure_ascii=False, separators=(',', ':'), default=str)
            out[op['operationId']] = hashlib.sha256(blob.encode()).hexdigest()
    return out


class Run:
    def __init__(self, out, donor):
        self.out, self.donor = out, donor
        self.results = []

    def log(self, lane, idx, text):
        path = self.out / lane / f'{idx:02}.log'
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text(text, encoding='utf-8')
        return str(path.relative_to(self.out))

    def sh(self, argv, cwd=ROOT, env=None):
        if argv == ['node', 'tests/tools/run-arch.js']:
            # Контракт 264 (И6): допуск архитектуры подтверждает native-канал kit'а, а не текст
            # кандидата. Раннер провизионит приватный approval-trust.json вызовом
            # <kit>/tooling/checks/approval-channel.js --out из protected origin/main и перезаписывает
            # внешний COMPLIOR_APPROVAL_TRUST перед запуском канонической обёртки: подменённый или
            # кандидатный файл не потребляется, идентичность снимка не публикуется. Остальные байты
            # раннера, шаги, порядок, таймауты и canonical run-arch.js — побайтно прежние.
            # Контракт 264 (И6, блок 1): приватный файл доверия лежит ВНЕ дерева продукта и ВНЕ
            # артефактов полосы — независимо от того, куда указывает TMPDIR (штатная обёртка дверей
            # назначает TMPDIR внутри checkout, и тогда TemporaryDirectory по умолчанию положил бы
            # файл внутрь дерева). Базовый каталог выбирается из кандидатов (системный temp, /tmp,
            # /dev/shm) — только такой, чей realpath не лежит под корнем дерева и не под каталогом
            # артефактов полосы; подходящего нет — именованный отказ шага, а не молчаливое
            # размещение внутри дерева. Права каталога 0700 и удаление после шага — прежние.
            def trust_base_outside(candidate):
                real = Path(candidate).resolve()
                for blocked in (Path(ROOT).resolve(), Path(cwd).resolve(), self.out.resolve()):
                    if real == blocked or blocked in real.parents:
                        return False
                return True

            effective = dict(os.environ)
            if env:
                effective.update(env)
            root = effective.get('ARCHITECTURE_ROOT') or ''
            kit = (Path(cwd) / root).resolve() if root else None
            channel = kit / 'tooling' / 'checks' / 'approval-channel.js' if kit else None
            if channel is None or not channel.is_file():
                return 1, 'APPROVAL_CHANNEL_UNAVAILABLE: в назначенном kit нет канала доставки доверия\n'
            bases = []
            for candidate in (tempfile.gettempdir(), '/tmp', '/dev/shm'):
                if candidate and candidate not in bases:
                    bases.append(candidate)
            base = next((candidate for candidate in bases if trust_base_outside(candidate)), None)
            if base is None:
                return 1, ('APPROVAL_TRUST_LOCATION_UNAVAILABLE: нет внешнего каталога для приватного '
                           'доверия — вне дерева продукта и вне каталога артефактов\n')
            with tempfile.TemporaryDirectory(prefix='complior-approval-trust-', dir=base) as private:
                trust = Path(private) / 'approval-trust.json'
                delivered = subprocess.run(
                    ['node', str(channel), '--out', str(trust)],
                    cwd=kit, env=effective, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL,
                    timeout=120, check=False)
                if delivered.returncode or not trust.is_file():
                    return 1, ('APPROVAL_CHANNEL_UNAVAILABLE: канал доставки доверия отказал '
                               + '(rc=' + str(delivered.returncode) + ')\n')
                effective['COMPLIOR_APPROVAL_TRUST'] = str(trust)
                p = subprocess.run(argv, cwd=cwd, env=effective, stdout=subprocess.DEVNULL,
                                   stderr=subprocess.DEVNULL, text=True)
                return p.returncode, f'$ {" ".join(map(str, argv))}\n' + (
                    'ARCHITECTURE_CHECK_FAILED\n' if p.returncode else '')
        p = subprocess.run(argv, cwd=cwd, env=env, capture_output=True, text=True)
        return p.returncode, f'$ {" ".join(map(str, argv))}\n{p.stdout}{p.stderr}'

    # --- встроенные проверки ------------------------------------------------------------------
    def builtin(self, name):
        if name == '@contract-validator':
            return self.contract_validator()
        if name == '@sql-frozen':
            have = subprocess.run(['git', 'cat-file', '-e', f'{SQL_BASE}^{{commit}}'], cwd=ROOT,
                                  capture_output=True).returncode == 0
            if not have:
                return 1, f'нет коммита {SQL_BASE} в истории: нужна полная история (fetch-depth: 0)\n'
            changed = []
            for base_path, cur_path in SQL_FROZEN:
                base = subprocess.run(['git', 'show', f'{SQL_BASE}:{base_path}'], cwd=ROOT, capture_output=True)
                if base.returncode != 0:
                    return 1, f'{SQL_BASE}:{base_path} не читается — сверка невозможна\n'
                try:
                    cur = (ROOT / cur_path).read_bytes()
                except OSError as e:
                    return 1, f'{cur_path}: не читается ({e})\n'
                if cur != base.stdout:
                    changed.append(f'{cur_path} изменён относительно {SQL_BASE[:9]}:{base_path}\n')
            if changed:
                return 1, ''.join(changed)
            return 0, f'{len(SQL_FROZEN)} миграций совпадают байт-в-байт с {SQL_BASE[:9]} (db/ → migrations/)\n'
        if name == '@provenance':
            argv = [PY, 'tests/tools/check_backend_provenance.py'] + (['--donor', self.donor] if self.donor else [])
            return self.sh(argv)
        if name == '@standards-fixtures':
            lines, bad = [], 0
            for d in sorted((ROOT / 'tests/standards').iterdir()):
                if not d.is_dir():
                    continue
                rc, _ = self.sh([PY, 'tests/tools/check_backend_standards.py', '--root', str(d)])
                want = 0 if d.name == 'valid' else 1
                bad += rc != want
                lines.append(f'{d.name}: rc {rc}, ожидался {want}{"" if rc == want else "  ← ОТКАЗ"}')
            return (1 if bad or not lines else 0), '\n'.join(lines) + '\n'
        if name == '@audit':
            return self.audit()
        if name == '@derived':
            return self.derived()
        if name == '@char165':
            return self.char165()
        if name == '@battery186':
            return self.battery186()
        if name == '@battery186-model':
            return self.battery186_model()
        raise ValueError(name)

    def audit(self):
        p = subprocess.run([NPM, 'audit', '--json'], cwd=ROOT, capture_output=True, text=True)
        try:
            report = json.loads(p.stdout)
        except ValueError:
            return 1, f'npm audit: не JSON (rc {p.returncode})\n{p.stderr}'
        if 'vulnerabilities' not in report:
            return 1, f'npm audit: ответ без vulnerabilities (rc {p.returncode}): {p.stdout[:400]}{p.stderr[:400]}'
        exc_path = ROOT / AUDIT_EXCEPTIONS
        exceptions = json.loads(exc_path.read_text(encoding='utf-8'))['exceptions'] if exc_path.is_file() else []
        today = datetime.date.today()
        active = {}
        for e in exceptions:
            if not (e.get('package') and e.get('owner_basis') and e.get('expires')):
                return 1, f'{AUDIT_EXCEPTIONS}: исключению нужны package, owner_basis, expires: {e}\n'
            # Срок — только календарная дата ГГГГ-ММ-ДД; бессрочного исключения нет (never, пусто, иной формат → отказ).
            try:
                if not isinstance(e['expires'], str) or len(e['expires']) != 10:
                    raise ValueError
                expires = datetime.date.fromisoformat(e['expires'])
                if expires.isoformat() != e['expires']:
                    raise ValueError  # недельная/порядковая ISO-дата и прочие формы, кроме ГГГГ-ММ-ДД
            except ValueError:
                return 1, f'{AUDIT_EXCEPTIONS}: expires должен быть датой ГГГГ-ММ-ДД, получено {e["expires"]!r}\n'
            if expires >= today:
                active[e['package']] = e
        lines, blocking = [], 0
        for name, v in sorted(report['vulnerabilities'].items()):
            sev = v.get('severity')
            if sev not in ('high', 'critical'):
                lines.append(f'{name}: {sev} — не блокирует')
                continue
            if name in active:
                lines.append(f'{name}: {sev} — исключение владельца до {active[name]["expires"]}')
            else:
                blocking += 1
                lines.append(f'{name}: {sev} — БЛОКИРУЕТ')
        meta = report.get('metadata', {}).get('vulnerabilities', {})
        lines.append(f'итог npm audit: {json.dumps(meta, ensure_ascii=False)}; блокирующих {blocking}')
        return (1 if blocking else 0), '\n'.join(lines) + '\n'

    def contract_validator(self):
        """(rc, текст, статус): отказы валидатора спецификации против базы известных отказов.

        Три замка (Astra rev147b):
          * база только сужается: её ID и отпечатки сверяются с доверенной базой origin/main
            (до первого появления файла на main — с хэшем INITIAL_BASELINE_SHA256 в этом коде);
          * известный ID закрывает только неизменную операцию: отпечаток операции (объект OpenAPI с раскрытыми
            $ref) обязан совпасть с записанным — правка уже красной операции без её починки не наследует допуск;
          * код завершения валидатора согласован со статусом (FAIL_STATIC → 1, PASS_STATIC → 0).
        """
        try:
            base = load_baseline((ROOT / KNOWN_FAILURES).read_text(encoding='utf-8'))
        except (OSError, ValueError, KeyError, TypeError) as e:
            return 1, f'{KNOWN_FAILURES}: не читается ({e})\n'
        trusted_text = None
        for trusted_path in (KNOWN_FAILURES, *KNOWN_FAILURES_PRIOR):
            trusted_text = subprocess.run(['git', 'show', f'origin/main:{trusted_path}'], cwd=ROOT,
                                          capture_output=True, text=True)
            if trusted_text.returncode == 0:
                break
        lines = []
        if trusted_text.returncode == 0:
            try:
                trusted = load_baseline(trusted_text.stdout)
            except (ValueError, KeyError, TypeError) as e:
                return 1, f'origin/main:{trusted_path} не читается ({e})\n'
            widened = sorted(set(base['failure_ids']) - set(trusted['failure_ids']))
            moved = sorted(op for op, fp in base['fingerprints'].items() if trusted['fingerprints'].get(op) != fp)
            if widened or moved:
                return 1, ''.join(f'база расширена относительно origin/main: {x}\n' for x in widened) + ''.join(
                    f'отпечаток операции {x} изменён относительно origin/main: допуск не переносится\n' for x in moved)
            lines.append(f'база ⊆ origin/main:{trusted_path} ({len(trusted["failure_ids"])} ID)')
        else:
            has_main = subprocess.run(['git', 'rev-parse', '--verify', '-q', 'origin/main'], cwd=ROOT,
                                      capture_output=True).returncode == 0
            if not has_main:
                return 1, 'нет origin/main: доверенную базу не с чем сверить (в CI — git fetch origin main)\n'
            got = hashlib.sha256((ROOT / KNOWN_FAILURES).read_bytes()).hexdigest()
            if got != INITIAL_BASELINE_SHA256:
                return 1, f'на origin/main базы ещё нет; файл обязан совпасть с исходной базой (sha256 {got} ≠ зашитого)\n'
            lines.append('на origin/main базы ещё нет: файл равен исходной базе 5.8.3 (зашитый sha256)')
        try:
            spec_fp = operation_fingerprints(ROOT)
        except (OSError, ValueError, KeyError) as e:
            return 1, f'отпечатки операций не вычисляются ({e})\n'
        with tempfile.TemporaryDirectory(prefix='complior-contract-') as tmp:
            out = Path(tmp) / 'out'  # валидатор сам создаёт каталог отчёта и отказывает, если он уже есть
            rc, text = self.sh([PY, 'tests/spec-3.14/validate_contract_v3_9.py', '--out', str(out)])
            try:
                report = json.loads((out / 'contract-validation.json').read_text(encoding='utf-8'))
                status, current = report['status'], report['failure_ids']
            except (OSError, ValueError, KeyError) as e:
                return 1, text + f'валидатор не выдал отчёт contract-validation.json ({e}) — отказ, не известный остаток\n'
        known = base['failure_ids']
        new = sorted(set(current) - set(known))
        fixed = sorted(set(known) - set(current))
        changed = sorted(op for op in fingerprinted_operations(set(current) & set(known))
                         if spec_fp.get(op) != base['fingerprints'].get(op))
        lines.insert(0, f'validator rc {rc}, status {status}, отказов {len(current)}, в базе {len(known)}')
        lines += [f'НОВЫЙ отказ (нет в базе): {x}' for x in new]
        lines += [f'исправлен, но остаётся в базе — убрать из {KNOWN_FAILURES}: {x}' for x in fixed]
        lines += [f'операция {x} изменена, но её отказ остался — правка красной операции без починки' for x in changed]
        expected_rc = {'FAIL_STATIC': 1, 'PASS_STATIC': 0}.get(status)
        if expected_rc is None or (status == 'PASS_STATIC') != (not current) or rc != expected_rc:
            lines.append(f'статус {status}, отказов {len(current)} и код завершения {rc} не согласованы')
            return 1, text + '\n'.join(lines) + '\n'
        if new or fixed or changed:
            return 1, text + '\n'.join(lines) + '\n'
        if not current:
            return 0, text + '\n'.join(lines) + '\nотказов нет: проверка обязательная на 5.8.4 (CMP-BCK-133, контракт 106)\n'
        lines.append('совпадает с базой: KNOWN_FAIL, обязательная проверка 5.8.4 (CMP-BCK-133, контракт 106)')
        return 0, text + '\n'.join(lines) + '\n', 'KNOWN_FAIL'

    def derived(self):
        tracked = subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'], cwd=ROOT,
                                 capture_output=True, check=True).stdout.decode().split('\0')
        files = [f for f in tracked if f and (ROOT / f).is_file()]
        with tempfile.TemporaryDirectory(prefix='complior-derived-') as tmp:
            copy = Path(tmp) / 'repo'
            for f in files:
                (copy / f).parent.mkdir(parents=True, exist_ok=True)
                shutil.copy2(ROOT / f, copy / f)
            subprocess.run(['git', 'init', '-q'], cwd=copy, check=True)
            subprocess.run(['git', 'add', '-A'], cwd=copy, check=True)
            rc, text = self.sh([PY, 'tests/tools/generate_derived.py'], cwd=copy)
            if rc != 0:
                return rc, text
            changed = []
            for f in subprocess.run(['git', 'ls-files', '-z', '--cached', '--others', '--exclude-standard'],
                                    cwd=copy, capture_output=True, check=True).stdout.decode().split('\0'):
                if not f or f == 'FILES.sha256':
                    continue  # эталон хэшей пересчитывается генератором по всему дереву; его сверяет verify_handoff
                a, b = ROOT / f, copy / f
                if not a.is_file() or a.read_bytes() != b.read_bytes():
                    changed.append(f)
            text += ''.join(f'расходится с закоммиченным: {f}\n' for f in changed)
            text += f'производных расхождений: {len(changed)} (FILES.sha256 не сравнивается здесь)\n'
            return (1 if changed else 0), text

    def char165(self):
        """Батарея 165: страховочная сетка реализованных HTTP-операций (пять клеток).

        Красный runner батареи 165 в subject-режиме (без аргументов): он трижды прогоняет
        tests/e2e/165-characterization.test.js (два одинаковых и один с обратным порядком
        регистрации) и пять адресных проб мутированного HTTP-ответа — клетки k01–k05.
        Следы фикстура пишет сама в каталог, доступный раннеру ($TMPDIR, иначе $RUNNER_TEMP,
        иначе системный временный) — раннер её рабочие каталоги не создаёт: лишний каталог
        означал бы зависимость раннера от инфраструктуры станции вне его шага.
        Модель (--model) в CI не зовётся: эталон — образец поведения, а не предмет проверки.
        """
        return self.sh(['bash', 'tests/ci-fixtures/characterization165/'
                                   'red_back_strakhovochnaya_setka_165.sh'])

    def battery186(self):
        """Батарея 186: независимое доказательство provisioning identity (семь клеток).

        Раннер батареи поднимает СВОЙ одноразовый PG18 (закреплённый digest образа) — общий
        кластер полосы свидетелю не годится: после шагов e2e в нём остаются базы mig_* с
        объектами, принадлежащими ролям brokeros_*, а свидетель чистит кластер от ролей
        brokeros_*/hc186_* под advisory lock перед своим прогоном (DROP ROLE на таких объектах
        падает — отказ rc 2, а не «почти готово»). Поэтому COMPLIOR_TEST_PG_ADMIN_URL шагу НЕ
        передаётся: раннер батареи сам поднимает одноразовый кластер (штатный режим прогона
        свидетеля). Без живого PG18 шаг завершается rc 2 — зелёного skip не бывает.
        """
        env = {k: v for k, v in os.environ.items() if k != 'COMPLIOR_TEST_PG_ADMIN_URL'}
        return self.sh(
            ['bash', 'tests/ci-fixtures/back_bdebt_auth_b_186/red_bdebt_auth_b_186.sh'], env=env
        )

    def battery186_model(self):
        """Батарея 186 (v2): положительный контроль — честная модель от ЗАКРЕПЛЁННОГО эталона.

        Модель строится от freeze-тега frozen/contracts/186/1 (дерево ДО реализации): раннер
        клонирует дерево и откатывает клон на эталон, затем патчит честную модель «как после
        реализации». Свидетель — тот же, что и в соседнем шаге, и клетки те же: 7/7 зелёных.
        Кластер — свой одноразовый (COMPLIOR_TEST_PG_ADMIN_URL снят по той же причине, что и
        в соседнем шаге: свидетель чистит кластер от ролей brokeros_*). Пропавший тег эталона —
        rc 2 с именованной причиной (среда сломана), а не зелёный skip.
        """
        env = {k: v for k, v in os.environ.items() if k != 'COMPLIOR_TEST_PG_ADMIN_URL'}
        return self.sh(
            ['bash', 'tests/ci-fixtures/back_bdebt_auth_b_186/red_bdebt_auth_b_186.sh', '--model'],
            env=env,
        )

    # --- прогон --------------------------------------------------------------------------------
    def lane(self, name):
        status = 'success'
        for idx, (kind, title, cmd) in enumerate(LANES[name], 1):
            t0 = time.monotonic()
            override = None
            if isinstance(cmd, str):
                res = self.builtin(cmd)
                rc, text = res[0], res[1]
                override = res[2] if len(res) > 2 else None
                shown = cmd
            else:
                rc, text = self.sh(cmd, env=absolute_architecture_root_env(cmd))
                shown = ' '.join(map(str, cmd))
            rec = {'lane': name, 'n': idx, 'kind': kind, 'title': title, 'command': shown,
                   'rc': rc, 'status': override or ('NOT_RUN' if rc is None else ('PASS' if rc == 0 else 'FAIL')),
                   'seconds': round(time.monotonic() - t0, 1), 'log': self.log(name, idx, text)}
            self.results.append(rec)
            print(f'[{name}] {rec["status"]:10} rc={rc} {title} ({rec["seconds"]} с)', flush=True)
            if rc not in (0, None):
                status = 'failure'
                tail = text.strip().splitlines()[-12:]
                print('\n'.join(f'    {l}' for l in tail), flush=True)
        return status


def versions():
    def out(argv):
        try:
            return subprocess.run(argv, capture_output=True, text=True, cwd=ROOT).stdout.strip().splitlines()[0]
        except (OSError, IndexError):
            return None
    return {'node': out(['node', '--version']), 'npm': out([NPM, '--version']), 'python': platform.python_version(),
            'docker': out(['docker', '--version']), 'git_sha': out(['git', 'rev-parse', 'HEAD']),
            'tree_dirty': bool(out(['git', 'status', '--porcelain']))}


def free_port():
    with socket.socket() as s:
        s.bind(('127.0.0.1', 0))
        return s.getsockname()[1]


def start_pg():
    """Одноразовый PG18 в docker; возвращает (url, имя контейнера)."""
    port, name = free_port(), f'complior-ci-pg-{os.getpid()}'
    password = hashlib.sha256(os.urandom(16)).hexdigest()[:24]
    subprocess.run(['docker', 'run', '-d', '--rm', '--name', name, '-e', f'POSTGRES_PASSWORD={password}',
                    '-p', f'127.0.0.1:{port}:5432', PG_IMAGE], check=True, capture_output=True)
    for _ in range(120):
        if subprocess.run(['docker', 'exec', name, 'pg_isready', '-U', 'postgres', '-h', '127.0.0.1'],
                          capture_output=True).returncode == 0:
            return f'postgres://postgres:{password}@127.0.0.1:{port}/postgres', name
        time.sleep(0.5)
    subprocess.run(['docker', 'rm', '-f', name], capture_output=True)
    raise RuntimeError('PG18 не стал готов за 60 с')


def aggregate(stdin, harness_only):
    """Итог job required: 0 только если весь обязательный набор на месте и дал ожидаемый результат.

    Обязательный набор — лёгкие jobs `scope` и `harness-fixtures` плюс тяжёлые lanes (LANES).
    Полный прогон: каждый из них success. Сокращённый прогон (harness_only): scope и
    harness-fixtures — success, тяжёлые lanes — строго skipped (намеренный пропуск, доказанный
    самим scope). Любой иной результат, отсутствие обязательного job или неизвестный
    дополнительный job — отказ (rc 1) с именем виновного.
    """
    try:
        needs = json.loads(stdin)
    except ValueError as exc:
        print('needs.json нечитаем: %s' % exc, file=sys.stderr)
        return 2
    results = {k: (v or {}).get('result') for k, v in needs.items()}
    required = set(LANES) | set(AGGREGATE_JOBS)
    expected = {name: ('skipped' if harness_only and name in LANES else 'success') for name in required}
    missing = sorted(required - set(results))
    extra = sorted(set(results) - required)
    bad = {k: v for k, v in results.items() if k in expected and v != expected[k]}
    print('lanes:', json.dumps(results, ensure_ascii=False))
    print('режим:', 'сокращённый (harness-only)' if harness_only else 'полный')
    if missing:
        print('нет обязательных jobs:', ', '.join(missing))
    if extra:
        print('jobs вне обязательного набора:', ', '.join(extra))
    if bad:
        print('не ожидаемый результат:', json.dumps(bad, ensure_ascii=False))
    return 1 if missing or extra or bad else 0


def main():
    ap = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    g = ap.add_mutually_exclusive_group(required=True)
    g.add_argument('--local', action='store_true')
    g.add_argument('--lane', choices=sorted(LANES))
    g.add_argument('--aggregate', action='store_true')
    g.add_argument('--list', action='store_true')
    ap.add_argument('--out', type=Path)
    ap.add_argument('--donor', help='клон донора: provenance сверяет и байты донора')
    ap.add_argument('--harness-only', choices=('true', 'false'),
                    help='режим required: true — сокращённый прогон (тяжёлые lanes skipped), '
                         'false — полный (все обязательные jobs success)')
    ap.add_argument('--results', help='JSON needs (toJSON(needs)) аргументом вместо stdin')
    a = ap.parse_args()
    if a.list:
        for lane in LOCAL_ORDER:
            for kind, title, cmd in LANES[lane]:
                print(f'{lane}\t{kind}\t{title}\t{cmd if isinstance(cmd, str) else " ".join(map(str, cmd))}')
        return 0
    if a.aggregate:
        if a.harness_only is None:
            print('нужен --harness-only true|false: без него не известен ожидаемый результат тяжёлых lanes',
                  file=sys.stderr)
            return 2
        payload = a.results if a.results is not None else sys.stdin.read()
        return aggregate(payload, a.harness_only == 'true')
    out = (a.out or Path(tempfile.mkdtemp(prefix='complior-ci-'))).resolve()
    out.mkdir(parents=True, exist_ok=True)
    run = Run(out, a.donor)
    lanes = LOCAL_ORDER if a.local else [a.lane]
    pg = None
    statuses = {}
    try:
        if a.local:
            if not (ROOT / 'node_modules').is_dir() or not (ROOT / 'tests' / 'historical-server' / 'node_modules').is_dir():
                print('нужен npm ci в корне и в tests/historical-server для historical', file=sys.stderr)
                return 2
            if not os.environ.get('COMPLIOR_TEST_PG_ADMIN_URL'):
                url, pg = start_pg()
                os.environ['COMPLIOR_TEST_PG_ADMIN_URL'] = url
                print(f'disposable PG18: {PG_IMAGE} ({pg})', flush=True)
        for lane in lanes:
            statuses[lane] = run.lane(lane)
    finally:
        if pg:
            subprocess.run(['docker', 'rm', '-f', pg], capture_output=True)
    summary = {'mode': 'local' if a.local else f'lane:{a.lane}', 'versions': versions(),
               'utc': datetime.datetime.now(datetime.timezone.utc).isoformat(timespec='seconds'),
               'lanes': statuses, 'results': run.results}
    (out / 'summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    failed = [k for k, v in statuses.items() if v != 'success']
    print(f'итог: {"отказ — " + ", ".join(failed) if failed else "все lanes success"}; evidence: {out}')
    return 1 if failed else 0


if __name__ == '__main__':
    sys.exit(main())
