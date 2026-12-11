#!/usr/bin/env python3
# НЕ БАРЬЕР: модуль общего class-check (контракт 171), а не дверь: решение об отказе принимают
# вызывающие двери scripts/pre_critic.sh, scripts/pre_judge.sh и scripts/zamok_predmeta.sh (--sudit);
# приёмка предмета — батарея fixtures/workshop_project/klass_nahodki_171/red_klass_nahodki_171.sh,
# а не этот модуль; коды возврата перечислены в докстринге ниже.
"""ODIN-KLASS — общий class-check дверей харнесса (контракт 171).

Один расчёт по живому состоянию и ЗАКОММИЧЕННЫМ картам: повтор класса `блок`
между ДВУМЯ разными предметами одного scope. Незакрытый повтор (нет committed
записи арбитра `ОДИН-КЛАСС`) останавливает новый содержательный суд во всех
предметах scope. Арбитраж снимает ровно этот отказ и не даёт accept/санкцию.

Источники — штатные, копий правила нет:
  * проектный резолвер scripts/profile_resolver.sh (repoId, workflowPaths);
  * грамматика карты scripts/lib_karta_sdachi.sh (karta_proverit);
  * Git plumbing (история вердиктов под <workflowPaths.verdicts>).

Карта судится по СВОЕМУ committed blob (`<commit>:<path>`), разрешённому
установочным реестром 232: HEAD-версия пути карту не подменяет, и отказ
«вердикт не закоммичен» больше не означает «карта вне грамматики».

Новой базы, нового индекса и новых реестров нет. Учёт — одна строка
`ОДИН-КЛАСС: <JSON>` в committed-вердикте арбитра под
<workflowPaths.verdicts>/arbitration/.

Вызов:
  python3 scripts/lib_klass_nahodki.py --repo R --sostojanie S --role ROLE
  ROLE ∈ {critic, adversary, reviewer, arbiter}; arbiter — выход (его не блокирует).
  Необязательный `--object OBJECT` — полная штатная строка OBJECT задания судьи:
  часть ключа кеша карты (контракт 239). Без него — прежняя семантика: кеш не
  включается, разбор карты прежний.

Коды возврата:
  0 — отказа нет (повтор не найден, или арбитражная запись его сняла);
  1 — отказ: на stderr ровно строка `ОТКАЗ: ODIN_KLASS <К-NN,…>`;
  2 — нечем проверить: на stderr `NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE …`.
      Это НЕ обвинение в повторе (ошибка Git/профиля/state/ledger/карты/записи).

Историческая карта вне грамматики (контракт 171/7) отказа НЕ создаёт: карта
пропускается целиком, на stderr добавляется строка
`ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED {"commit":…,"path":…,"reason":…}` —
stdout и итоговый rc от пропуска не меняются.

Адресные предупреждения пропуска, напечатанные САМИМ инструментом карты
(контракт 251 И1, R-0843/V-0408 «в»), потребитель пробрасывает в свой stderr
как есть и отказом не считает: строка, начинающаяся ровно с
`ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ` (префикс в позиции 0), печатается
отдельной строкой stderr в прежнем порядке ровно один раз за использование
результата карты; прочие непустые строки stderr — настоящие ошибки
инструмента (прежний rc 2 `KARTA_UNAVAILABLE`), как и раньше. Пропуск целиком
при rc 1 сохраняется, а к отказу инструмента warning не приписывается.

Кеш карты (контракт 239): успешный (rc 0) полный раскрытый результат штатной
грамматики сохраняется во внешнем S (`<--sostojanie>/karta-cache`) под ключом
идентичности вычисления: OBJECT, идентичность R, HEAD и достижимая из HEAD
история, путь/фаза и исходный blob карты, состав вычисления (байты грамматики,
её нормализатора, установочных данных/схемы). Повторный вызов — другой ролью,
тем же ключом — читает результат без повторного запуска парсера; посторонние
refs на уже существующий недостижимый из HEAD commit ключа не меняют.

Кешируется ТОЛЬКО результат парсера. Итог allow/deny, ledger, арбитраж, живые
замки и бюджеты судятся заново при каждом вызове — сохранённая карта их не
заменяет. Кешируются ровно два вида результата парсера (контракт 245, И3):
успешная карта rc 0 и historical-invalid (rc 1, непустой stdout, пустой
stderr; отдельное пространство ключей, восстанавливается как rc 1 и заново
печатает адресное предупреждение). Полный warning-канал сохраняется вместе с
результатом (контракт 251 И3): успешная карта rc 0 с непустым stderr и
historical-invalid с warning лежат в том же кеше (у rc 0 с warning — под
отдельным пространством ключей) и восстанавливаются с тем же полным stderr —
тёплый путь не запускает парсер заново и не теряет предупреждение. Отказ
инструмента, таймаут (rc 2,
`ODIN_KLASS_UNAVAILABLE KARTA_TIMEOUT`, бюджет карты 1500 с) и текущий
allow/deny не кешируются. Пустая, усечённая или повреждённая запись
результатом не считается: тогда честный холодный расчёт (или прежний
именованный отказ инструмента), но не разрешение из непроверенного результата.
"""
import argparse
import hashlib
import json
import os
from pathlib import Path
import sqlite3
import subprocess
import sys
import threading

try:
    from jsonschema import Draft202012Validator, ValidationError
except ImportError:                                   # движок — предпосылка станции
    Draft202012Validator = None

    class ValidationError(Exception):
        pass

HEX = r'[0-9a-f]{40}'
# Схема записи арбитра (контракт 171): ровно четыре поля, лишних нет.
RECORD = {'type': 'object', 'additionalProperties': False,
          'required': ['scope', 'repoId', 'class', 'verdicts'],
          'properties': {'scope': {'type': 'string', 'pattern': '^[0-9a-f]{64}$'},
                         'repoId': {'type': 'string', 'minLength': 1},
                         'class': {'enum': [f'К-{n:02}' for n in range(1, 18)]},
                         'verdicts': {'type': 'array', 'minItems': 2, 'maxItems': 2,
                                      'uniqueItems': True,
                                      'items': {'type': 'string', 'pattern': '^' + HEX + '$'}}}}

GIT_TIMEOUT = 60
# Бюджет вызова карты. Штатная грамматика не ограничивает время обхода ссылок
# (karta_index по committed-истории фазы), а контракт требует РАСКРЫТУЮ карту
# (И1): раскрытие реальной карты verdicts/critic (фаза 1) на живом репозитории
# — 71 с (замер: 2947 blob'ов фазы, каждый через установочный реестр 232).
# Бюджет покрывает штатное раскрытие ссылок; разбор самой карты — ~0.1 с.
KARTA_TIMEOUT = 1500

# Состав вычисления карты (контракт 239, И2): байты штатной грамматики, её
# нормализатора и установочных данных/схемы. Правка любого из них — новый
# ключ: старый hit на новой грамматике недопустим.
CACHE_SOSTAV = ('scripts/lib_karta_sdachi.sh', 'scripts/karta_registry.py',
                 'registry/karta-exceptions.json', 'registry/karta-exceptions.schema.json')
# Хранилище кеша — во внешнем S, отдельным служебным каталогом: не рядом с
# картой, не в R, не в индексе, контракте или вердикте (И3).
CACHE_KATALOG = 'karta-cache'
CACHE_FAJL = 'maps.sqlite3'
# Пространство ключей negative-записи historical-invalid (контракт 245 И3):
# отдельный префикс над тем же ключом 239 — запись rc 1 не маскируется rc 0.
NEGATIVE_PREFIKS = 'historical-invalid245:'
# Адресное предупреждение пропуска, печатаемое САМИМ инструментом карты
# (контракт 251 И1, R-0843/V-0408 «в»): точный префикс строки в позиции 0.
# Потребитель пробрасывает такую строку в свой stderr как есть и отказом
# инструмента её не считает; сходная строка без точного префикса — настоящая
# ошибка инструмента.
SKIP_PREFIX = 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED '
# Пространство ключей записи с warning-каналом (контракт 251 И3): тот же
# внешний S и та же таблица кеша 239, отдельный префикс над ключом. Под ним
# лежит успешная карта rc 0 с непустым stderr целиком (stdout и stderr), чтобы
# тёплый путь восстановил полный канал и не запускал парсер заново. Записи
# без warning остаются в прежних пространствах и читаются как прежде.
WARNING_PREFIKS = 'tool-warnings251:'


def run(argv, env=None):
    p = subprocess.run(argv, capture_output=True, text=True, timeout=GIT_TIMEOUT, env=env)
    if p.returncode:
        raise RuntimeError('TOOL_UNAVAILABLE ' + repr(argv) + ': ' + p.stderr.strip())
    return p.stdout


def git(repo, *args):
    return run(['git', '-C', str(repo), *args]).rstrip('\n')


def resolved(root, repo):
    """Профиль проекта — штатный резолвер (repoId, workflowPaths)."""
    layer = os.environ.get('HARNESS_PROJECT_LAYER_ROOT') or str(repo)
    data = json.loads(run(['bash', str(root / 'scripts/profile_resolver.sh'), '--repo', str(repo)],
                           env={**os.environ, 'HARNESS_PROJECT_LAYER_ROOT': layer}))
    return data


def history(repo, verdict_dir):
    """(коммит, автор, путь) всех файлов каталога вердиктов во всей истории.

    Один проход `git log --name-only` вместо тысяч вызовов plumbing: список
    имён ограничен pathspec-ом каталога, как и `git diff-tree` по каталогу.
    """
    out = git(repo, 'log', '--all', '--full-history',
              '--format=%x01%H%x02%an', '--name-only', '--', verdict_dir)
    commit = author = ''
    for line in out.splitlines():
        if line.startswith('\x01'):
            head = line[1:].split('\x02', 1)
            commit = head[0]
            author = head[1] if len(head) > 1 else ''
        elif line and commit:
            yield commit, author, line


def blob_stream(repo, pairs):
    """Байты файлов (коммит, путь) — одним `git cat-file --batch`.

    Ответы приходят в порядке запросов; отсутствующий путь (файл удалён этим
    коммитом) — пропуск, а не ошибка: судить нечего. Отдаётся и полный SHA
    blob'а: по нему карта разрешается установочным реестром 232. Байты
    отдаются сырыми: валидность UTF-8 судит `check` (слово владельца
    harness/ODIN-KLASS-UTF8).
    """
    if not pairs:
        return
    proc = subprocess.Popen(['git', '-C', str(repo), 'cat-file', '--batch'],
                            stdin=subprocess.PIPE, stdout=subprocess.PIPE)

    def feed():
        try:
            for commit, path in pairs:
                proc.stdin.write((commit + ':' + path + '\n').encode('utf-8', 'surrogateescape'))
            proc.stdin.close()
        except (BrokenPipeError, ValueError):
            pass

    writer = threading.Thread(target=feed, daemon=True)
    writer.start()
    out = proc.stdout
    for commit, path in pairs:
        header = out.readline().decode('utf-8', 'replace').split()
        if len(header) < 3 or header[1] != 'blob':
            continue                       # missing/ambiguous/не blob — судить нечего
        blob = header[0]                   # полный SHA blob'а карты
        size = int(header[2])
        body = out.read(size)
        out.read(1)                        # перевод строки после содержимого
        yield commit, path, blob, body
    out.close()
    proc.wait()
    writer.join(timeout=1)


def karta(root, repo, path, blob):
    """Карта классов вердикта — СЫРОЙ результат штатной грамматики karta_proverit.

    Судится committed blob карты (`<commit>:<path>`), а не HEAD-версия пути:
    текст blob разрешает установочный реестр 232 (`karta_tekst_bloha`), грамматику
    разбирает штатная `karta_proverit --content` — переданный текст уже разрешён,
    повторного чтения HEAD нет. Отказ инструмента (Git/реестр) отличается от
    отказа по содержимому отдельным кодом 3, чтобы его нельзя было принять за
    «карту вне грамматики» (И4 против политики 171/7).

    Отдаём процесс разбора, а не строки карты: политика исторических карт
    (контракт 171, инвариант 7) различает «карта вне грамматики» (rc 1, текст
    первой ошибки в stdout) и сбой инструмента карты — по коду возврата и
    stdout/stderr самого парсера.
    """
    try:
        return subprocess.run(
            ['bash', '-c',
             'source "$1"; text="$(karta_tekst_bloha "$2" "$3")" || { printf "%s" "$text"; exit 3; }; '
             'karta_proverit "$text" "$2" "$4" --content',
             'karta171', str(root / 'scripts/lib_karta_sdachi.sh'), str(repo), blob, path],
            capture_output=True, text=True, timeout=KARTA_TIMEOUT)
    except subprocess.TimeoutExpired:
        # Исчерпанный бюджет — отдельная операционная причина (контракт 245 И5):
        # не historical-invalid, не пропуск, не кеш; main() печатает её rc 2.
        raise RuntimeError('KARTA_TIMEOUT %s %s с' % (path, KARTA_TIMEOUT))


def cache_sostav(root):
    """Отпечатки состава вычисления карты (И2): байты штатной грамматики, её
    нормализатора и установочных данных/схемы. Отсутствующий файл — метка
    «нет», а не ошибка: такой ключ просто не совпадёт с другим."""
    sostav = []
    for rel in CACHE_SOSTAV:
        path = root / rel
        try:
            digest = hashlib.sha256(path.read_bytes()).hexdigest() if path.is_file() else None
        except OSError:
            digest = None
        sostav.append([rel, digest])
    return sostav


def cache_kljuch(repo, object_id, head, istoriya, path, blob, sostav):
    """Ключ кеша карты (И2): идентичность R, OBJECT, HEAD и достижимая из HEAD
    история, путь/фаза и исходный blob карты, состав вычисления.

    Ключ — идентичность ВЫЧИСЛЕНИЯ, не имя файла и не срок: тот же ключ в
    другом процессе даёт тот же результат, иной контекст — иной ключ.
    """
    dannye = [str(repo.resolve()), object_id, head, sorted(istoriya), path, blob, sostav]
    return hashlib.sha256(json.dumps(dannye, ensure_ascii=False).encode()).hexdigest()


class KartaCache:
    """Кеш раскрытой карты во внешнем S (контракт 239).

    Хранится ТОЛЬКО полный результат штатной (rc 0; и 245 И3: historical-invalid rc 1 — под отдельным ключом)
    грамматики: итог allow/deny, ledger, арбитраж и живые замки не кешируются
    и судятся заново при каждом вызове (И5). Общие части ключа — HEAD,
    достижимая из HEAD история и состав вычисления — считаются один раз на
    вызов (И2). Посторонние refs на уже существующий недостижимый из HEAD
    commit ключа не меняют: история берётся достижимостью от HEAD.

    Запись цела лишь при совпадении отпечатка результата: пустая, усечённая
    или повреждённая запись успешным результатом не считается (И4) — тогда
    честный холодный расчёт. Отсутствие, нечитаемость или повреждение
    хранилища — тоже холодный расчёт, а не разрешение из непроверенного
    результата.
    """

    def __init__(self, root, repo, state, object_id):
        self.root = root
        self.repo = repo
        self.state = state
        self.object_id = object_id
        self._obshchie = None

    def _obshchie_chasti(self):
        """HEAD, достижимая из HEAD история и состав вычисления — один раз."""
        if self._obshchie is None:
            try:
                head = git(self.repo, 'rev-parse', 'HEAD')
                istoriya = git(self.repo, 'rev-list', 'HEAD').splitlines()
            except (RuntimeError, subprocess.SubprocessError):
                head, istoriya = '', []       # недостижимый HEAD — пустой контекст
            self._obshchie = (head, sorted(istoriya), cache_sostav(self.root))
        return self._obshchie

    def kljuch(self, path, blob):
        head, istoriya, sostav = self._obshchie_chasti()
        return cache_kljuch(self.repo, self.object_id, head, istoriya, path, blob, sostav)

    def _soedinenie(self):
        """Соединение с хранилищем; None — хранилища нет или оно нечитаемо."""
        connection = None
        try:
            katalog = self.state / CACHE_KATALOG
            katalog.mkdir(parents=True, exist_ok=True)
            connection = sqlite3.connect(str(katalog / CACHE_FAJL))
            connection.execute('CREATE TABLE IF NOT EXISTS maps '
                               '(key TEXT PRIMARY KEY, stdout TEXT NOT NULL, digest TEXT NOT NULL)')
        except (OSError, sqlite3.Error):
            if connection is not None:
                connection.close()
            return None
        return connection

    def prochitat(self, kljuch):
        """Запись кеша — только целая и непустая (И4); иначе холодный расчёт."""
        connection = self._soedinenie()
        if connection is None:
            return None
        try:
            row = connection.execute('SELECT stdout, digest FROM maps WHERE key = ?',
                                     (kljuch,)).fetchone()
        except sqlite3.Error:
            row = None
        finally:
            connection.close()
        if row is None:
            return None
        stdout, digest = row
        if not isinstance(stdout, str) or not stdout:
            return None
        if not isinstance(digest, str):
            return None
        if hashlib.sha256(stdout.encode()).hexdigest() != digest:
            return None                     # усечённая или подменённая запись
        return stdout

    def zapisat(self, kljuch, stdout):
        """Доверенная запись результата карты: одна транзакция, содержимое
        хранится данными и нигде не исполняется (И4)."""
        connection = self._soedinenie()
        if connection is None:
            return
        try:
            connection.execute('INSERT OR REPLACE INTO maps VALUES (?, ?, ?)',
                               (kljuch, stdout, hashlib.sha256(stdout.encode()).hexdigest()))
            connection.commit()
        except sqlite3.Error:
            pass
        finally:
            connection.close()


def karta_cached(root, repo, path, blob, kesh):
    """Карта вердикта — из кеша, если запись цела, иначе штатный разбор.

    Без кеша (нет OBJECT) — прежний путь. Промах, пустая, усечённая или битая
    запись — честный холодный разбор тем же штатным парсером. Кешируются
    ровно три вида полного результата (контракт 239 И4 + замена 245 И3 +
    251 И3): успешная карта rc 0 без warning-канала, historical-invalid (ровно
    rc 1, непустой stdout, без настоящих ошибок) и успешная карта rc 0 с
    непустым stderr — последняя под отдельным пространством ключей вместе с
    полным stderr, чтобы тёплый путь восстановил полный канал и не запускал
    парсер заново. Negative-запись восстанавливается именно как rc 1 (с тем
    же warning), а `check` заново печатает адресное предупреждение. Сбой
    инструмента и таймаут не кешируются: они не доходят сюда результатом.
    """
    if kesh is None:
        return karta(root, repo, path, blob)
    kljuch = kesh.kljuch(path, blob)
    warned = kesh.prochitat(WARNING_PREFIKS + kljuch)
    if warned is not None:
        result = warning_record(warned)
        if result is not None:
            return result
    stdout = kesh.prochitat(kljuch)
    if stdout is not None:
        return subprocess.CompletedProcess([], 0, stdout, '')
    nedejstvitelnyj_kljuch = NEGATIVE_PREFIKS + kljuch
    zapis = kesh.prochitat(nedejstvitelnyj_kljuch)
    if zapis is not None:
        rezultat = negative_razbor(zapis)
        if rezultat is not None:
            return rezultat
    result = karta(root, repo, path, blob)
    if result.returncode == 0 and result.stdout and result.stderr:
        # Канон BASE: любой rc 0 с непустым stdout кешируется независимо от
        # stderr (контракт 251 И3) — полный канал ложится под своим ключом.
        kesh.zapisat(WARNING_PREFIKS + kljuch, json.dumps(
            {'rc': 0, 'stdout': result.stdout, 'stderr': result.stderr}, ensure_ascii=False))
    elif result.returncode == 0 and result.stdout:
        kesh.zapisat(kljuch, result.stdout)
    elif result.returncode == 1 and result.stdout and warning_only(result.stderr):
        kesh.zapisat(nedejstvitelnyj_kljuch, json.dumps(
            {'rc': 1, 'stdout': result.stdout, 'stderr': result.stderr}, ensure_ascii=False))
    return result


def warning_only(stderr):
    """stderr без настоящих ошибок: пусто или только адресные warning.

    Префикс должен стоять в позиции 0 (контракт 251 И1): сходная строка без
    точного префикса — настоящая ошибка инструмента.
    """
    return all(not line.strip() or line.startswith(SKIP_PREFIX)
               for line in (stderr or '').splitlines())


def warning_record(zapis):
    """Целая запись успешной карты с warning-каналом -> CompletedProcess rc 0;
    иное — None (холодный расчёт, не разрешение): точный состав полей, rc
    ровно 0, stdout непустой, stderr — строки инструмента как есть (при rc 0
    канон BASE кеширует результат независимо от stderr)."""
    try:
        record = json.loads(zapis)
    except ValueError:
        return None
    if (isinstance(record, dict) and set(record) == {'rc', 'stdout', 'stderr'}
            and type(record['rc']) is int and record['rc'] == 0
            and isinstance(record['stdout'], str) and record['stdout']
            and isinstance(record['stderr'], str) and record['stderr']):
        return subprocess.CompletedProcess([], 0, record['stdout'], record['stderr'])
    return None


def negative_razbor(zapis):
    """Целая negative-запись -> CompletedProcess rc 1; иное — None (холодный
    расчёт, не разрешение): точный состав полей, rc ровно 1, stdout непустой,
    stderr — пусто (старая запись) или только адресные warning (251 И3)."""
    try:
        record = json.loads(zapis)
    except ValueError:
        return None
    if (isinstance(record, dict) and set(record) == {'rc', 'stdout', 'stderr'}
            and type(record['rc']) is int and record['rc'] == 1
            and isinstance(record['stdout'], str) and record['stdout']
            and isinstance(record['stderr'], str) and warning_only(record['stderr'])):
        return subprocess.CompletedProcess([], 1, record['stdout'], record['stderr'])
    return None


def sud_fields(text):
    """Поля строки «СУД: …» — как в существующей грамматике вердикта."""
    fields = {}
    for line in text.splitlines():
        if line.startswith('СУД: '):
            fields.update(item.strip().split('=', 1) for item in line[5:].split(';') if '=' in item)
    return fields


def check(root, repo, state, role, object_id=None):
    if role == 'arbiter':                # arbiter-escape: арбитраж не блокируется
        return 0
    if not state.is_dir():
        raise RuntimeError('STATE_UNAVAILABLE')
    ledger = state / 'uchet.jsonl'
    if not ledger.exists() and not ledger.is_symlink():
        return 0                         # удостоверенное отсутствие ledger = нет START
    events = [json.loads(line) for line in ledger.read_text().splitlines() if line]
    if not (repo / 'harness.project.json').is_file():
        return 0                         # в репо нет профиля проекта — области класса нет
    profile = resolved(root, repo)
    repo_id = profile['repoId']['value']
    verdict_dir = profile['workflowPaths']['verdicts']['value']
    starts = [e for e in events if e.get('t') == 'START' and e.get('repoId') == repo_id
              and e.get('klass') == 'sudja']   # own-repo
    if not starts:
        return 0                         # судейских START этого репо нет — повтора нет
    scope = hashlib.sha256(str(state.resolve(strict=True)).encode()).hexdigest()
    # Кеш карты (контракт 239): без OBJECT — прежняя семантика, кеша нет (И1).
    kesh = KartaCache(root, repo, state, object_id) if object_id else None

    pairs = []
    authors = {}
    for commit, author, path in history(repo, verdict_dir):
        if not path.endswith('.md'):
            continue
        pairs.append((commit, path))
        authors[(commit, path)] = author

    occurrences = {}
    receipts = []
    seen = set()
    for commit, path, blob, body in blob_stream(repo, pairs):
        author = authors.get((commit, path), '')
        text = body.decode('utf-8', 'replace')
        lines = text.splitlines()
        if author == 'arbiter':           # arbiter-author: запись арбитра
            if Path(path).is_relative_to(Path(verdict_dir) / 'arbitration'):  # receipt-path
                for line in lines:
                    if line.startswith('ОДИН-КЛАСС: '):
                        record = json.loads(line[len('ОДИН-КЛАСС: '):])
                        if Draft202012Validator is None:
                            raise RuntimeError('JSCHEMA_MISSING')
                        Draft202012Validator(RECORD).validate(record)
                        receipts.append((commit, record))
        if lines[0:1] != ['FAIL']:        # fail-only: accept и рабочий текст — не доказательство
            continue
        fields = sud_fields(text)
        if fields.get('роль') != author:
            continue
        matching = [e for e in starts if e.get('holder') == fields.get('сессия')
                    and e.get('subjectId') == fields.get('предмет')
                    and e.get('rol') == author
                    and ('OBJECT=' + e.get('object', '')) in lines]   # full-address
        if not matching:
            continue
        # Существующая грамматика, включая раскрытие ссылок по committed-фазе, — орфей.
        if '## Карта классов' not in lines:
            continue
        try:
            body.decode('utf-8')
        except UnicodeDecodeError as error:
            # Слово владельца harness/ODIN-KLASS-UTF8 (09.12): blob, не
            # декодируемый как UTF-8 (усечённая публикация), — историческая
            # карта вне грамматики по правилу 171/7: пропуск целиком с
            # адресным предупреждением, а не отказ инструмента.
            print('ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(
                {'commit': commit, 'path': path, 'reason': 'blob не UTF-8: ' + str(error)},
                ensure_ascii=False, separators=(',', ':')), file=sys.stderr)  # non-utf8-warning
            continue  # non-utf8-skip-whole
        p = karta_cached(root, repo, path, blob, kesh)
        # Контракт 251 И1: адресные предупреждения пропуска, напечатанные
        # самим инструментом карты, пробрасываются в stderr как есть, в
        # прежнем порядке и ровно один раз за использование результата; отказом
        # инструмента они не считаются. Прочие непустые строки stderr —
        # настоящие ошибки инструмента.
        tool_err = []
        for err_line in (p.stderr or '').splitlines():
            if err_line.startswith(SKIP_PREFIX):
                print(err_line, file=sys.stderr)  # tool-skip-warning
            elif err_line.strip():
                tool_err.append(err_line)
        if p.returncode == 1 and p.stdout and not tool_err:  # historical-invalid
            # Карта вне грамматики (старая форма вердикта) — пропуск ЦЕЛИКОМ:
            # ни один её класс не угадывается и не учитывается (в том числе
            # строки «блок» до ошибки). На месте пропуска — адресное
            # предупреждение; stdout и итоговый rc от пропуска не меняются.
            print('ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(
                {'commit': commit, 'path': path, 'reason': p.stdout.strip()},
                ensure_ascii=False, separators=(',', ':')), file=sys.stderr)  # historical-warning
            continue  # historical-skip-whole
        if p.returncode:
            # Отказ инструмента карты (Git/реестр/таймаут) — И4: rc 2, а не пропуск.
            raise RuntimeError('KARTA_UNAVAILABLE ' + p.stdout + '\n'.join(tool_err))
        for line in p.stdout.splitlines():
            klass, status = line.split('\t')
            if status != 'блок':         # block-status
                continue
            subject = fields['предмет']
            key = (klass, subject, commit)
            if key not in seen:          # distinct-subject
                seen.add(key)
                occurrences.setdefault(klass, []).append((subject, commit))

    blocked = []
    for klass, evidence in occurrences.items():
        if len({n for n, _ in evidence}) < 2:   # second-subject
            continue
        # Порядок SHA неважен; запись может закрыть любые два разных предмета.
        valid = False
        for _commit, record in receipts:
            ids = record['verdicts']
            subjects = {n for n, sha in evidence if sha in ids}
            if (record['scope'] == scope and record['repoId'] == repo_id   # receipt-scope
                    and record['class'] == klass and len(subjects) == 2):  # receipt-class
                valid = True
        if not valid:
            blocked.append(klass)
    if blocked:
        print('ОТКАЗ: ODIN_KLASS ' + ','.join(sorted(blocked)), file=sys.stderr)  # class-diagnosis
        return 1
    return 0


def main():
    p = argparse.ArgumentParser()
    p.add_argument('--repo', type=Path, required=True)
    p.add_argument('--sostojanie', type=Path, required=True)
    p.add_argument('--role', choices=['critic', 'adversary', 'reviewer', 'arbiter'], default='critic')
    p.add_argument('--object', default=None,
                   help='OBJECT задания судьи — часть ключа кеша карты (контракт 239); '
                        'без него кеш не включается')
    args = p.parse_args()
    try:
        return check(Path(__file__).resolve().parents[1], args.repo, args.sostojanie, args.role,
                     args.object or None)
    except (OSError, ValueError, RuntimeError, KeyError, ValidationError,
            subprocess.TimeoutExpired) as error:
        print('NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE ' + str(error), file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
