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
CASES += ('cache/k01-a-b', 'cache/k02-success-unavailable-success',
          'cache/k02-failure-success', 'cache/reverse-b-a', 'cache/return-a-b-a',
          'cache/repeat-a-a', 'cache/many-pairs', 'cache/same-main-two-roots',
          'cache/charter-a-b-a', 'cache/charter-repeat')
CASES += ('cache/commit-cold-a', 'cache/commit-cold-b',
          'cache/commit-point-a-b-a', 'cache/commit-point-b-a-b',
          'cache/commit-batch-a-b-a', 'cache/commit-batch-b-a-b',
          'cache/commit-repeat-a', 'cache/commit-repeat-b',
          'cache/commit-point-two-commits', 'cache/commit-batch-two-commits')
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
    anchor = 'SELF_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"\n'
    if text.count(anchor) != 1:
        raise RuntimeError('ANCHOR_CHARTER_LIBRARY')
    text = text.replace(anchor, anchor + '. "$SELF_DIR/lib_zones.sh"\n')
    old = '  local c="$1" p="$2"\n'
    new = old + ('  if [ "${DELIVERY_REFERENCE_CHECK:-0}" != 1 ]; then\n'
                 '    local delivery_rc=0\n'
                 '    delivery_main_cached "$ROOT" >/dev/null || return 2\n'
                 '    delivery_import "$ROOT" "$c" "$p" "$DELIVERY_MAIN" && return 0 || delivery_rc=$?\n'
                 '    [ "$delivery_rc" = 1 ] || return "$delivery_rc"\n'
                 '  fi\n')
    if mutation == 'bypass-charter-import':
        new = new.replace('delivery_import "$ROOT" "$c" "$p" "$DELIVERY_MAIN"',
                          'python3 -B "$SELF_DIR/_reference236.py" import "$ROOT" "$c" "$p" "$DELIVERY_MAIN"')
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
    if name.startswith('cache/commit-'):
        return execute_commit_cache(root, name, api)
    if name.startswith('cache/'):
        return execute_cache(root, name, api)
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


def execute_cache(root, name, api):
    """Один shell, настоящие origin, один и тот же разрешимый DAG в обоих корнях."""
    _, _, unchanged = api.import_world(root, 'owner-path')
    if not unchanged:
        raise RuntimeError('IMPORT_CHANGED_REFS')
    c = api.g(root, 'rev-parse', 'wip/777/implementer')
    main = api.g(root, 'rev-parse', 'main')
    absent = api.g(root, 'rev-parse', main + '^1')
    roots = {'A': root}
    for label in ('B', 'U', 'T'):
        other = api.clone(root, root.parent / (root.name + '-' + label))
        roots[label] = other
        if label == 'U':
            api.g(other, 'remote', 'remove', 'origin')
        else:
            api.live_origin(other, absent if label == 'B' else main)
    # Tracking одинаков и намеренно НЕ удостоверяет живое основание B/U.
    for r in roots.values():
        api.g(r, 'update-ref', 'refs/remotes/origin/main', main)
    if main == absent:
        raise RuntimeError('CACHE_WORLD_MAIN_NOT_DISTINCT')
    sequences = {
        'cache/k01-a-b': (('A', 0), ('B', 1)),
        'cache/k02-success-unavailable-success': (('A', 0), ('U', 2), ('A', 0)),
        'cache/k02-failure-success': (('U', 2), ('A', 0)),
        'cache/reverse-b-a': (('B', 1), ('A', 0)),
        'cache/return-a-b-a': (('A', 0), ('B', 1), ('A', 0)),
        'cache/repeat-a-a': (('A', 0), ('A', 0)),
        'cache/many-pairs': (('A', 0),) * 6,
        'cache/same-main-two-roots': (('A', 0), ('T', 0)),
        'cache/charter-a-b-a': (('A', 0), ('B', 1), ('A', 0)),
        'cache/charter-repeat': (('A', 0), ('A', 0)),
    }
    sequence = sequences[name]
    counts = {
        'cache/repeat-a-a': {'A': 1},
        'cache/many-pairs': {'A': 1},
        'cache/same-main-two-roots': {'A': 1, 'T': 1},
        'cache/charter-repeat': {'A': 1},
    }.get(name, {})
    # Ожидания rc/счётчика и refs сняты до запуска субъекта.
    expected = ''.join(f'STEP {i} RC {rc}\n' for i, (_, rc) in enumerate(sequence))
    expected += ''.join(f'FETCH {label} {count}\n' for label, count in counts.items())
    snapshots = {label: (api.g(r, 'show-ref'), api.g(r, 'rev-parse', 'HEAD'))
                 for label, r in roots.items()}
    origins = {label: api.g(r.parent / (r.name + '-origin'), 'show-ref')
               for label, r in roots.items() if label != 'U'}
    log = root.parent / (root.name + '-git-calls')
    log.write_text('')
    script = r'''
log="$3"
git() {
  if [ "$1" = -C ] && [ "${3:-}" = ls-remote ]; then
    printf '%s\n' "$2" >> "$log"
  fi
  command git "$@"
}
'''
    if '/charter-' in name:
        script += 'CHARTER_LIB=1; . "$1/scripts/check_charter.sh" || exit 2\n'
        script += 'g() { git -C "$ROOT" "$@"; }; bad() { :; }\n'
    else:
        script += '. "$1/scripts/lib_zones.sh" || exit 2\n'
    arguments = [root, c, log]
    for i, (label, _) in enumerate(sequence):
        arguments.append(roots[label])
        position = len(arguments)
        path = api.CONTRACT if name == 'cache/many-pairs' and i % 2 else 'ROADMAP.md'
        script += f'ROOT="${{{position}}}"; rc=0\n'
        operation = 'razreshil "$2"' if '/charter-' in name else 'delivery_import_pair "$ROOT" "$2"'
        script += f'{operation} "{path}" || rc=$?\n'
        script += f'printf "STEP {i} RC %s\\n" "$rc"\n'
    for label in counts:
        arguments.append(roots[label])
        position = len(arguments)
        script += f'count=0; while IFS= read -r entry; do\n'
        script += f'  if [ "$entry" = "${{{position}}}" ]; then count=$((count + 1)); fi\n'
        script += f'done < "$log"\nprintf "FETCH {label} %s\\n" "$count"\n'
    p = api.run(['bash', '-c', script, '236', *arguments], cwd=root)
    valid = p.returncode == 0 and p.stdout == expected.encode() and p.stderr == b''
    for label, r in roots.items():
        valid = valid and snapshots[label] == (api.g(r, 'show-ref'), api.g(r, 'rev-parse', 'HEAD'))
        if label in origins:
            valid = valid and origins[label] == api.g(r.parent / (r.name + '-origin'), 'show-ref')
    return p, valid


def execute_commit_cache(root, name, api):
    """Независимые Git A/B: C есть только в A, ожидания — до source субъекта."""
    roots = {'A': root, 'B': root.parent / (root.name + '-B')}
    api.checked(['git', 'init', '-q', '-b', 'main', roots['B']])
    api.g(roots['B'], '-c', 'user.name=fixture', '-c', 'user.email=fixture@local',
          '-c', 'commit.gpgsign=false', 'commit', '-q', '--allow-empty', '-m', 'independent B')
    mains = {label: api.g(r, 'rev-parse', '--verify', 'HEAD^{commit}')
             for label, r in roots.items()}
    c, missing = mains['A'], mains['B']
    # Git удостоверяет матрицу разрешимости ДО субъекта, без клона/общих объектов.
    present = {}
    for label, r in roots.items():
        for sha in (c, missing):
            probe = api.run(['git', '-C', r, 'rev-parse', '--verify', '--quiet', sha + '^{commit}'])
            if probe.returncode not in (0, 1):
                raise RuntimeError('COMMIT_WORLD_GIT_FAILURE')
            present[label, sha] = probe.returncode == 0
    if (len(c) != 40 or len(missing) != 40 or c == missing or
            present != {('A', c): True, ('A', missing): False,
                        ('B', c): False, ('B', missing): True}):
        raise RuntimeError('COMMIT_WORLD_NOT_INDEPENDENT')
    sequences = {
        'cache/commit-cold-a': (('A', c),),
        'cache/commit-cold-b': (('B', c),),
        'cache/commit-point-a-b-a': (('A', c), ('B', c), ('A', c)),
        'cache/commit-point-b-a-b': (('B', c), ('A', c), ('B', c)),
        'cache/commit-batch-a-b-a': (('B', c), ('A', c), ('A', c)),
        'cache/commit-batch-b-a-b': (('A', c), ('B', c), ('B', c)),
        'cache/commit-repeat-a': (('A', c),) * 3,
        'cache/commit-repeat-b': (('B', c),) * 3,
        'cache/commit-point-two-commits': (('A', c), ('A', missing), ('A', c)),
        'cache/commit-batch-two-commits': (('A', c), ('A', missing), ('A', c)),
    }
    sequence = sequences[name]
    prepared = {}
    if name == 'cache/commit-batch-a-b-a':
        prepared = {'A': (c,)}
    elif name == 'cache/commit-batch-b-a-b':
        prepared = {'B': (c,)}
    elif name == 'cache/commit-batch-two-commits':
        prepared = {'A': (c, missing)}
    expected, expected_errors, expected_calls = [], [], []
    seen = set()
    operations = []
    for label, shas in prepared.items():
        file = root.parent / (root.name + '-commits')
        file.write_text(''.join(sha + '\n' for sha in shas))
        operations.append(('resolve', label, file))
        seen.update((label, sha) for sha in shas)
    operations += [('import', label, sha) for label, sha in sequence]
    for i, (operation, label, value) in enumerate(operations):
        if operation == 'resolve':
            rc = 0  # missing в обработанном списке НЕ ошибка самого resolve.
            expected_calls.append(f'{i} batch {roots[label]}\n')
        else:
            rc = 1 if present[label, value] else 2  # x не имеет санкции.
            if (label, value) not in seen:
                expected_calls.append(f'{i} point {roots[label]}\n')
                seen.add((label, value))
            if rc == 2:
                expected_errors.append(f'DELIVERY_BASIS_INVALID: коммит не разрешим: {value}\n')
        expected.append(f'STEP {i} RC {rc} STDOUT 0\n')
    snapshots = {label: (api.g(r, 'show-ref'), api.g(r, 'rev-parse', 'HEAD'))
                 for label, r in roots.items()}
    log = root.parent / (root.name + '-commit-calls')
    out = root.parent / (root.name + '-stdout')
    log.write_text('')
    script = r'''
log="$2"; out="$3"
git() {
  if [ "${1:-}" = -C ]; then
    if [ "${3:-}" = cat-file ] && [ "${4:-}" = --batch-check ]; then
      printf '%s batch %s\n' "$step" "$2" >> "$log"
    elif [[ " ${FUNCNAME[*]} " == *" delivery_commit_ok "* ]]; then
      printf '%s point %s\n' "$step" "$2" >> "$log"
    fi
  fi
  command git "$@"
}
. "$1/scripts/lib_zones.sh" || exit 2
'''
    arguments = [root, log, out]
    for i, (operation, label, value) in enumerate(operations):
        arguments.extend((roots[label], value, mains[label]))
        rpos, vpos, mpos = len(arguments) - 2, len(arguments) - 1, len(arguments)
        call = (f'delivery_commits_resolve "${{{rpos}}}" "${{{vpos}}}"' if operation == 'resolve'
                else f'delivery_import "${{{rpos}}}" "${{{vpos}}}" x "${{{mpos}}}"')
        script += f'step={i}; rc=0; {call} > "$out" || rc=$?\n'
        script += f'bytes="$(wc -c < "$out")"; printf "STEP {i} RC %s STDOUT %s\\n" "$rc" "$bytes"\n'
    # Каждый case — новый bash; внутри последовательности кеш не очищается.
    p = api.run(['bash', '-c', script, '236', *arguments], cwd=root)
    valid = (p.returncode == 0 and p.stdout == ''.join(expected).encode() and
             p.stderr == ''.join(expected_errors).encode() and
             log.read_text() == ''.join(expected_calls))
    if log.read_text() != ''.join(expected_calls):
        print('COMMIT_CALLS', name, repr(log.read_text()), 'EXPECTED', repr(''.join(expected_calls)))
    for label, r in roots.items():
        valid = valid and snapshots[label] == (api.g(r, 'show-ref'), api.g(r, 'rev-parse', 'HEAD'))
    return p, valid
