#!/usr/bin/env python3
"""236: потребители/устав/живая коллизия/исторические права — реальные CLI."""

CASES = ('consumer/own-land', 'consumer/foreign-owner', 'consumer/no-land',
         'consumer/edit-revert', 'consumer/forged-offmain',
         'charter/owner-path', 'charter/owner-new-local', 'charter/owner-offmain',
         'live/missing-overlap', 'live/declared-overlap', 'zones/range-not-window')
CASES += ('charter/owner-path-oracle', 'charter/owner-new-local-oracle',
          'zones/owner-import-full', 'zones/owner-import-incr',
          'zones/new-local-full', 'zones/new-local-incr')
CASES += ('basis/missing-main', 'basis/missing-freeze')
CASES += ('charter/seam-fast', 'charter/seam-oracle')
LINKS = {
    'no-consumer-wire': ('consumer/own-land', 'consumer/foreign-owner'),
    'no-charter-wire': ('charter/owner-path', 'charter/owner-path-oracle'),
    'no-live-collision': ('live/missing-overlap',),
    'no-zones-wire': ('zones/owner-import-full', 'zones/owner-import-incr'),
    'empty-on-error': ('basis/missing-main', 'basis/missing-freeze'),
    'disabled-import': ('import/owner-path', 'charter/owner-path', 'charter/owner-path-oracle',
                        'zones/owner-import-full', 'zones/owner-import-incr'),
    'bypass-charter-import': ('charter/seam-fast', 'charter/seam-oracle'),
}


def install(source, target, mutation):
    # Модель меняет только копии; source в scripts/.githooks не редактируется.
    consumer = target / 'scripts/check_consumers.sh'
    text = consumer.read_text()
    old = 'if ! git -C "$ROOT" rev-list --no-merges "$last_frozen..HEAD" 2>/dev/null | sort -u > "$_commits_tmp"; then'
    new = ('delivery_main="$(git -C "$ROOT" ls-remote origin refs/heads/main)" || die "DELIVERY_BASIS_INVALID"\n'
           'delivery_main="${delivery_main%%[[:space:]]*}"\n'
           'if ! delivery_window "$ROOT" "$n" "${last_frozen##*/}" "$(git -C "$ROOT" rev-parse HEAD)" "$delivery_main" | tr "\\0" "\\n" | sort -u > "$_commits_tmp"; then')
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR_CONSUMER_WINDOW')
    if mutation != 'no-consumer-wire':
        text = text.replace(old, new)
        # Старый land-маркер без аттестации больше не режет историю второй раз.
        old_loop = 'git -C "$ROOT" rev-list --merges "$last_frozen..HEAD" 2>/dev/null | while IFS= read -r mc; do'
        if text.count(old_loop) != 1:
            raise RuntimeError('ANCHOR_CONSUMER_LEGACY')
        text = text.replace(old_loop, 'printf "" | while IFS= read -r mc; do')
    consumer.write_text(text)
    charter = target / 'scripts/check_charter.sh'
    text = charter.read_text()
    old = '  local c="$1" p="$2"\n'
    new = old + ('  if [ "${DELIVERY_REFERENCE_CHECK:-0}" != 1 ]; then\n'
                 '    local delivery_main delivery_rc=0\n'
                 '    . "$SELF_DIR/lib_zones.sh"\n'
                 '    delivery_main="$(git -C "$ROOT" ls-remote origin refs/heads/main)" || return 2\n'
                 '    delivery_main="${delivery_main%%[[:space:]]*}"\n'
                 '    delivery_import "$ROOT" "$c" "$p" "$delivery_main" && return 0 || delivery_rc=$?\n'
                 '    [ "$delivery_rc" = 1 ] || return "$delivery_rc"\n'
                 '  fi\n')
    if mutation == 'bypass-charter-import':
        new = new.replace('delivery_import "$ROOT" "$c" "$p" "$delivery_main"',
                          'python3 -B "$SELF_DIR/_reference236.py" import "$ROOT" "$c" "$p" "$delivery_main"')
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR_CHARTER_IMPORT')
    if mutation != 'no-charter-wire':
        text = text.replace(old, new)
    charter.write_text(text)
    zones = target / 'scripts/check_zones.sh'
    text = zones.read_text()
    old = '      [ -n "$f" ] || continue\n      # draft-признание'
    new = ('      [ -n "$f" ] || continue\n'
           '      if [ -z "${DELIVERY_MAIN236:-}" ]; then\n'
           '        DELIVERY_MAIN236="$(git -C "$ROOT" ls-remote origin refs/heads/main)" || exit 2\n'
           '        DELIVERY_MAIN236="${DELIVERY_MAIN236%%[[:space:]]*}"\n'
           '      fi\n'
           '      delivery_import "$ROOT" "$c" "$f" "$DELIVERY_MAIN236" && continue\n'
           '      # draft-признание')
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR_ZONES_IMPORT')
    if mutation != 'no-zones-wire':
        text = text.replace(old, new)
    zones.write_text(text)
    if mutation == 'no-live-collision':
        precision = target / 'scripts/check_precision_gate.sh'
        text = precision.read_text()
        old = '      die "зона-коллизия: $p заявлен $a (этот контракт, NNN $NNN), уже в union под NNN $coll_nnn для $coll_author — нужна строка ПЕРЕСЕЧЕНИЕ $a: $p — $coll_nnn <причина>"'
        if text.count(old) != 1:
            raise RuntimeError('ANCHOR_PRECISION_LIVE')
        precision.write_text(text.replace(old, '      : # мутация: коллизия пропущена'))


def execute(root, name, api):
    family, kind = name.split('/')
    if family == 'consumer':
        for writer in ('freeze_contract.sh', 'lib_registry.sh', 'done_contract.sh'):
            api.put(root, 'scripts/consumers.d/' + writer + '__check_charter_sh.tsv',
                    'scripts/' + writer + '\tscripts/check_charter.sh\n')
        api.window_world(root, kind)
        main = api.g(root, 'rev-parse', 'main')
        if kind in ('no-land', 'edit-revert', 'forged-offmain'):
            # Неполномочный merge остаётся в локальном графе, но не в авторитетном main.
            main = api.g(root, 'rev-parse', 'main^1')
        api.live_origin(root, main)
        expected = 1 if kind in ('no-land', 'edit-revert', 'forged-offmain') else 0
        command = ['bash', root / 'scripts/check_consumers.sh', root, api.CONTRACT]
        token = 'нет ПОТРЕБИТЕЛЬ-пробы'.encode() if expected else None
    elif family == 'charter':
        disabled = kind.startswith('seam-')
        if disabled:
            # Меняем реальный общий шов, не маркер вызова; оба CLI должны потерять импорт.
            lib = root / 'scripts/lib_zones.sh'
            lib.write_text(lib.read_text() + '\ndelivery_import() { return 1; }\n')
        oracle = kind.endswith('-oracle')
        if oracle:
            kind = kind[:-len('-oracle')]
        if disabled:
            kind = 'owner-path'
        _, _, unchanged = api.import_world(root, kind)
        if not unchanged:
            raise RuntimeError('IMPORT_CHANGED_REFS')
        expected = 0 if kind == 'owner-path' and not disabled else 1
        command = ['bash', root / 'scripts/check_charter.sh', root]
        if oracle:
            command.append('--oracle')
        token = 'без разрешения владельца'.encode() if expected else None
    elif family == 'live':
        # Будущий тег объявляет новую зону; история старой батареи здесь не пишется.
        api.put(root, 'package.json', '{"scripts":{"check:toy":"git diff --exit-code"}}\n')
        api.put(root, 'config/ci_parity_exceptions.txt', '')
        api.put(root, '.github/workflows/test.yml',
                'name: toy\non: [push]\njobs:\n  test:\n    runs-on: ubuntu-latest\n'
                '    steps:\n      - run: npm run check:toy\n')
        api.commit(root, 'contracts/779-new.md', '# Новый сосед\nЗОНА architect: scripts/done_contract.sh\n', 'architect')
        api.g(root, 'tag', '-a', 'frozen/contracts/779/1', '-m', 'новый frozen')
        draft = ('# Следующий предмет\nЗОНА implementer: scripts/done_contract.sh\n')
        if kind == 'declared-overlap':
            draft += 'ПЕРЕСЕЧЕНИЕ implementer: scripts/done_contract.sh — 779 новое пересечение\n'
        api.put(root, 'contracts/780-next.md', draft)
        expected = 1 if kind == 'missing-overlap' else 0
        command = ['bash', root / 'scripts/check_precision_gate.sh', root, 'contracts/780-next.md']
        token = 'зона-коллизия: scripts/done_contract.sh'.encode() if expected else None
    elif family == 'zones' and kind != 'range-not-window':
        # Сначала опубликованный owner-импорт, затем собственная WIP-линия.
        api.import_world(root, 'owner-path')
        main = api.g(root, 'rev-parse', 'HEAD')
        api.g(root, 'checkout', '-q', 'wip/777/implementer')
        own = api.commit(root, 'src/own', 'честная своя дельта\n')
        merged = api.merge(root, own, main, 'полная синхронизация')
        api.g(root, 'reset', '--hard', merged)
        expected = int(kind.startswith('new-local'))
        if expected:
            api.commit(root, 'ROADMAP.md', 'своя новая неразрешённая дельта\n')
        command = ['bash', root / 'scripts/check_zones.sh', root]
        if kind.endswith('incr'):
            cache = root / 'tmp/zones.sha'
            api.put(root, 'tmp/zones.sha', api.g(root, 'rev-parse', 'frozen/contracts/777/1^{commit}') + '\n')
            command += ['--incr', cache]
        token = 'коммит вне зоны: implementer'.encode() if expected else None
    elif family == 'basis':
        main = api.g(root, 'rev-parse', 'HEAD')
        api.live_origin(root, main)
        version = '99' if kind == 'missing-freeze' else '1'
        bad_main = 'f' * 40 if kind == 'missing-main' else main
        command = ['bash', '-c', '. "$1/scripts/lib_zones.sh"; '
                   'if ! declare -F delivery_window >/dev/null; then '
                   'printf "NOT_IMPLEMENTED: delivery_window\\n" >&2; exit 2; fi; '
                   'delivery_window "$1" 777 "$2" "$3" "$4"', '236', root, version, main, bad_main]
        expected, token = 2, b'DELIVERY_BASIS_INVALID:'
    else:
        api.window_world(root, 'own-land')
        api.live_origin(root, api.g(root, 'rev-parse', 'main'))
        command = ['bash', '-c', '. "$1/scripts/lib_zones.sh"; '
                   'LIB_ZONES_ROOT="$1"; out="$(zones_load "$1")" || exit 2; '
                   'cat "$out/ranges"; __lib_zones_cleanup', '236', root]
        expected, token = 0, None
    before = api.g(root, 'show-ref')
    head = api.g(root, 'rev-parse', 'HEAD')
    p = api.run(command, cwd=root)
    valid = p.returncode == expected
    if token:
        valid = valid and token in p.stderr
    if family == 'consumer':
        valid = valid and p.stdout == b''
    if family == 'zones' and kind == 'range-not-window':
        valid = valid and b'777\tfrozen/contracts/777/1\n' in p.stdout
        valid = valid and b'778\tfrozen/contracts/778/1\n' in p.stdout
    valid = valid and api.g(root, 'show-ref') == before and api.g(root, 'rev-parse', 'HEAD') == head
    return p, valid
