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
# ВЫЗОВ:
#   python3 -B karta_registry.py <корень> <blob>         текст закоммиченного blob
#   python3 -B karta_registry.py <корень> --file <путь>   текст рабочего файла
#
# stdout — текст вердикта для разбора карты: исходный, если blob не зарегистрирован;
# с адресной картой и адресным вызовом — если зарегистрирован. Исходные байты
# файла, OBJECT и первая строка решения (FAIL/accept) НЕ переписываются.
# rc 0 — текст выдан; rc 1 — «KARTA_REGISTRY_INVALID: <причина>» в stdout (дверь
# переносит сообщение в свой именованный отказ): реестр не читается, не проходит
# схему, содержит дубли, либо нормализация не совпадает с исходным blob.
import json
from pathlib import Path
import re
import subprocess
import sys

HOME = Path(__file__).resolve().parents[1]
POLICY = HOME / 'registry/karta-exceptions.json'
SCHEMA = HOME / 'registry/karta-exceptions.schema.json'


def fail(why):
    print('KARTA_REGISTRY_INVALID: ' + why)
    raise SystemExit(1)


def git(root, *args):
    p = subprocess.run(['git', '-C', root, *args], capture_output=True)
    if p.returncode:
        fail('blob unavailable')
    return p.stdout.decode()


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
    """
    lines = body.splitlines()
    active = False
    result = []
    for line in lines:
        if line == '## Карта классов':
            active = True
            continue
        if line.startswith('## '):
            active = False
        if active and re.match(r'^К-[0-9]{2}: ', line):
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
        body = git(root, 'cat-file', '-p', blob)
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
    entry = next((x for x in entries if x['blob'] == blob), None)
    if entry is None:
        print(body, end='')
        return 0
    # Карта реестра — побайтно детерминированная нормализация исходного blob:
    # перекраска, смена ссылки, цели, хвоста или класса не наследуются.
    if entry['map'] != normalize(body):
        fail('normalization differs from deterministic source')
    meta = next((x for x in body.splitlines() if x.startswith('СУД: ')), '')
    current = re.search(r'(?:^|;)\s*вызов=([0-9]+)', meta)
    if current and str(int(current[1])) != entry['call']:
        fail('call changes numeric source')
    # Исторический нечисловой вызов получает адресную идентичность из реестра;
    # числовой вызов исходника заменять нельзя (проверка выше).
    effective = re.sub(r'(?<=; )вызов=[^;]*', 'вызов=' + entry['call'], meta, count=1)
    lines = body.splitlines()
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
