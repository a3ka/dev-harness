#!/usr/bin/env python3
# НЕ БАРЬЕР: УСТАНОВОЧНЫЙ РЕЕСТР исторических исключений карты 193 (контракт 232,
# R-0168). Единственный читатель реестра — scripts/lib_karta_sdachi.sh и
# scripts/check_verdict_karta.sh. Реестр даёт ДАННЫЕ (адресная карта исторического
# вердикта), а не новый язык карты: грамматику 193 здесь не переизобретают.
#
# ИСТОЧНИК — УСТАНОВКА: <дом>/registry/karta-exceptions.json и
# <дом>/registry/karta-exceptions.schema.json, где <дом> — корень установки (тот,
# где лежит scripts/). Код/реестр из проверяемого ROOT, окружения, индекса или
# рабочего каталога автора запасным источником НЕ являются; флагов отключения
# карты нет.
#
# КЛЮЧ — полный Git blob исходных байтов вердикта (40 hex, нижний регистр).
# Совпадение буквальное: другой байт — другой blob — исключение не наследуется;
# путь в ключ не входит (тот же blob по другому пути — законен).
#
# 247: поле map НЕобязательно. Запись без map — не исключение карты (карта —
# груз 193, к done отношения не имеет): при выборе карты такая запись
# пропускается, носитель разбирается прежним путём.
#
# 255 (И2/И5): запись kind=numeric-conflict — адресное исключение ЧИСЛОВОГО
# конфликта имени и метки вызова (полный blob + буквальные carrier/role +
# call). Она карты 193 НЕ несёт (map при kind запрещён каноном) и этот
# читатель её не выбирает: числовой конфликт разрешает done-дверь
# (scripts/done_contract.sh) по опубликованному origin/main установки.
#
# ВЫЗОВ:
#   python3 -B karta_registry.py <корень> <blob>         текст закоммиченного blob
#   python3 -B karta_registry.py <корень> --file <путь>   текст рабочего файла
#
# stdout — текст вердикта для разбора карты: исходный, если blob не зарегистрирован;
# с адресной картой и адресным вызовом — если зарегистрирован. Исходные байты
# файла, OBJECT и первая строка решения (FAIL/accept) НЕ переписываются.
# rc 0 — текст выдан; rc 1 — «KARTA_REGISTRY_INVALID: <причина>» в stdout (дверь
# переносит сообщение в свой именованный отказ): реестр не читается, не проходит
# схему, содержит дубли, несёт элемент карты не как одну LF-строку, либо
# нормализация не совпадает с исходным blob.
import json
from pathlib import Path
import re
import subprocess
import sys

HOME = Path(__file__).resolve().parents[1]
POLICY = HOME / 'registry/karta-exceptions.json'
SCHEMA = HOME / 'registry/karta-exceptions.schema.json'

# 232 (Б-1): граница строки — ТОЛЬКО LF. Python считает разделителем строки ещё
# CR, CRLF, VT, FF, FS/GS/RS, NEL, U+2028, U+2029: разбиение по ним выдаёт
# карту, которой в исходных байтах нет (17 «К-NN» прячутся в одной LF-строке),
# — это перекраска. Поэтому исходник и карта реестра режутся строго по '\n', а
# элемент карты с иным разделителем — отказ.
RAZDELITELY = '\r\x0b\x0c\x1c\x1d\x1e\x85' + chr(0x2028) + chr(0x2029)


def stroki_lf(text):
    """Строки текста — строго по LF ('\\n'); хвостовой LF — не строка."""
    lines = text.split('\n')
    if lines and lines[-1] == '':
        lines.pop()
    return lines


def fail(why):
    print('KARTA_REGISTRY_INVALID: ' + why)
    raise SystemExit(1)


def git(root, *args):
    p = subprocess.run(['git', '-C', root, *args], capture_output=True)
    if p.returncode:
        fail('blob unavailable')
    return p.stdout


def pairs(items):
    """JSON без молчаливого переигрывания дублей: дубль ключа — отказ."""
    out = {}
    for key, value in items:
        if key in out:
            fail('duplicate JSON key')
        out[key] = value
    return out


def normalize(body):
    """Только прежнее письмо ссылки/статуса; ни номер вызова, ни прямую
    раскраску, ни доказательный хвост править нельзя.

    Разрешены ровно три замены (контракт 232 И5):
      «без изменений с вызова N, кроме X» → «без изменений с вызова N — кроме X»;
      «без изменений с вызова N; X»         → «без изменений с вызова N — X»;
      «чисто в измеренных границах — X»      → «чисто — X».

    Граница строки — ТОЛЬКО LF (232, Б-1): иной разделитель строк Python
    (CR, CRLF, VT, FF, FS/GS/RS, NEL, U+2028, U+2029) внутри исходной
    К-строки означает, что это не строка карты, а спрятанные классы.
    """
    lines = stroki_lf(body)
    active = False
    result = []
    for line in lines:
        if line == '## Карта классов':
            active = True
            continue
        if line.startswith('## '):
            active = False
        if active and re.match(r'^К-[0-9]{2}: ', line):
            if any(ch in line for ch in RAZDELITELY):
                fail('source map line carries a non-LF line separator')
            line = re.sub(r'^(К-[0-9]{2}: без изменений с вызова [0-9]+)(?:, (?=кроме )|; )(.+)$',
                          r'\1 — \2', line)
            line = re.sub(r'^(К-[0-9]{2}: чисто) в измеренных границах( — .+)$', r'\1\2', line)
            result.append(line)
    return result


def main():
    root = sys.argv[1]
    if sys.argv[2] == '--file':
        # Ключ — Git blob СЫРЫХ рабочих байтов: объект в Git может ещё не exist.
        raw = Path(sys.argv[3]).read_bytes()
        p = subprocess.run(['git', '-C', root, 'hash-object', '--stdin'],
                           input=raw, capture_output=True, check=True)
        blob = p.stdout.decode().strip()
        body = raw.decode()
    else:
        blob = sys.argv[2]
        raw = git(root, 'cat-file', '-p', blob)
        try:
            body = raw.decode('utf-8')
        except UnicodeDecodeError as error:
            if len(sys.argv) != 6 or sys.argv[3] != '--historical':
                raise
            commit, path = sys.argv[4:6]
            # Never tolerate any blob still present in the current critic tree.
            entries = subprocess.run(['git', '-C', root, 'ls-tree', '-r', 'HEAD', '--',
                                      'verdicts/critic/'], capture_output=True, check=True).stdout
            if any(row.split(b'\t', 1)[0].split()[-1].decode() == blob
                   for row in entries.splitlines()):
                raise
            print('ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(
                {'commit': commit, 'path': path, 'blob': blob, 'reason': 'blob не UTF-8: ' + str(error)},
                ensure_ascii=False, separators=(',', ':')), file=sys.stderr)
            return 3
    if not POLICY.exists():
        print(body, end='')
        return 0
    # Формат — JSON Schema через штатный валидатор 189; движок и пины — его.
    p = subprocess.run(['bash', str(HOME / 'scripts/validate_std.sh'), 'json',
                        str(SCHEMA), str(POLICY)], capture_output=True)
    if p.returncode:
        fail('schema/read: ' + p.stderr.decode().strip())
    try:
        data = json.loads(POLICY.read_text(), object_pairs_hook=pairs)
    except (OSError, ValueError) as e:
        fail('JSON: ' + str(e))
    entries = data['exceptions']
    seen = set()
    for entry in entries:
        if entry['blob'] in seen:
            fail('duplicate blob')
        seen.add(entry['blob'])
        # 247: запись БЕЗ map — не исключение карты (map необязателен с 247:
        # карта — груз 193, к done отношения не имеет). Такая запись в карте
        # не участвует; пустой список элементов — не ошибка формата.
        # 232 (Б-1): элемент карты — ровно одна строка LF. Иной разделитель
        # строк внутри элемента (CR, CRLF, VT, FF, FS/GS/RS, NEL, U+2028,
        # U+2029) — отказ: иначе карта прячет классы в одной строке.
        for element in entry.get('map', []):
            if not isinstance(element, str) or '\n' in element \
                    or any(ch in element for ch in RAZDELITELY):
                fail('map element is not a single LF line')
    # 247: запись без map картой не является — при выборе карты она
    # пропускается, и носитель разбирается прежним путём (текст как есть).
    # 255: запись kind=numeric-conflict — тоже не карта (map при kind запрещён
    # каноном): числовой конфликт разрешает done-дверь, карта — нет.
    entry = next((x for x in entries if x['blob'] == blob and 'map' in x
                  and 'kind' not in x), None)
    if entry is None:
        print(body, end='')
        return 0
    # Карта реестра — побайтно детерминированная нормализация исходного blob:
    # перекраска, смена ссылки, цели, хвоста или класса не наследуются.
    if entry['map'] != normalize(body):
        fail('normalization differs from deterministic source')
    lines = stroki_lf(body)
    meta = next((x for x in lines if x.startswith('СУД: ')), '')
    current = re.search(r'(?:^|;)\s*вызов=([0-9]+)', meta)
    if current and str(int(current[1])) != entry['call']:
        fail('call changes numeric source')
    # Исторический нечисловой вызов получает адресную идентичность из реестра;
    # числовой вызов исходника заменять нельзя (проверка выше).
    effective = re.sub(r'(?<=; )вызов=[^;]*', 'вызов=' + entry['call'], meta, count=1)
    start = lines.index('## Карта классов')
    end = next((i for i in range(start + 1, len(lines)) if lines[i].startswith('## ')), len(lines))
    lines[start + 1:end] = [''] + entry['map']
    lines[lines.index(meta)] = effective
    print('\n'.join(lines) + '\n', end='')
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, KeyError, IndexError) as e:
        fail(str(e))
