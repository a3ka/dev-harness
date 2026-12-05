"""241: executable control patches a pinned disposable CLI, never production."""

PREFIX = 'ПРЕДУПРЕЖДЕНИЕ: КОММИТ_ВНЕ_ЗОНЫ_В_ИСТОРИИ '
REMAINDER = ' — соответствие исторического коммита зоне не является условием допуска; свежие коммиты проверяются прежним отказом'

# N-39: each mutation is bound only where its defect is observable.
LINKS = {
    'history-refuses': ('history-zone', 'fresh-zone'),
    'fresh-warns': ('fresh-zone', 'fresh-inside'),
    'warning-no-record': ('history-zone', 'fresh-inside'),
    'empty-green': ('registry-missing', 'empty-window'),
    'head-only-fresh': ('fresh-parent-zone', 'fresh-inside'),
    'all-failures-warn': ('history-no-declaration', 'history-zone'),
    'history-mint-refuses': ('history-mint-invalid', 'fresh-mint-invalid'),
    'no-history-text': ('history-zone', 'fresh-zone'),
    'incomplete-registry-ignored': ('history-origin-future-tags', 'history-zone'),
    'incomplete-registry-green': ('fresh-origin-future-tags', 'fresh-zone'),
}


def one(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR_NOT_UNIQUE ' + repr(old))
    return text.replace(old, new, 1)


WARNING = r'''
zone_history_241() {
  local main="" msg="$1" escaped=""
  # Existing authority seam: no tracking-ref or timestamp is an acceptance proof.
  delivery_main_cached "$ROOT" >/dev/null 2>&1 || return 1
  main="$DELIVERY_MAIN"
  g merge-base --is-ancestor "$c" "$main" 2>/dev/null || return 1
  case "$msg" in
    "коммит вне зоны: "*) ;;
    *) return 1 ;;
  esac
  msg="__PREFIX__${msg}__REMAINDER__"
  printf '%s\n' "$msg" >&2
  # Standard GitHub workflow command: durable warning annotation in existing CI log.
  escaped="${msg//'%'/'%25'}"
  escaped="${escaped//$'\r'/'%0D'}"
  escaped="${escaped//$'\n'/'%0A'}"
  printf '::warning::%s\n' "$escaped"
}
'''.replace('__PREFIX__', PREFIX).replace('__REMAINDER__', REMAINDER)


def honest(text):
    text = one(text, 'zones_replay() {\n', WARNING + '\nzones_replay() {\n')
    return one(text, '        bad "$zmsg"\n',
               '        zone_history_241 "$zmsg" || bad "$zmsg"\n')


def mutate(text, name):
    if name == 'history-refuses':
        return one(text, '        zone_history_241 "$zmsg" || bad "$zmsg"\n',
                   '        bad "$zmsg"\n')
    if name == 'fresh-warns':
        return one(text, '  g merge-base --is-ancestor "$c" "$main" 2>/dev/null || return 1\n', ':\n')
    if name == 'warning-no-record':
        return one(text, '  printf \'::warning::%s\\n\' "$escaped"\n', ':\n')
    if name == 'empty-green':
        return one(text, '    printf \'ОТКАЗ: реестр заморозок', '    exit 0\n    printf \'ОТКАЗ: реестр заморозок')
    if name == 'head-only-fresh':
        return one(text, '  g merge-base --is-ancestor "$c" "$main" 2>/dev/null || return 1\n',
                   '  [ "$c" != "$(g rev-parse HEAD)" ] || return 1\n')
    if name == 'all-failures-warn':
        return one(text, 'bad() {\n',
                   'bad() {\n  case "$*" in "коммит вне зоны: "*) ;; *) printf \'ПРЕДУПРЕЖДЕНИЕ: %s\\n\' "$*" >&2; return 0 ;; esac\n')
    if name == 'history-mint-refuses':
        return one(text, '    "коммит вне зоны: "*) ;;',
                   '    "коммит вне зоны: "*"/contracts.tsv "*) return 1 ;;\n    "коммит вне зоны: "*) ;;')
    if name == 'no-history-text':
        return one(text, REMAINDER, '')
    if name == 'incomplete-registry-ignored':
        return one(text, 'case "$state" in\n',
                   'case "$state" in\n  missing-remote) exit 0 ;;\n')
    if name == 'incomplete-registry-green':
        return one(text,
                   '    printf \'Без реестра зоны не читаются, и барьер стал бы пусто-зелёным.\\n\' >&2\n    exit 1\n',
                   '    printf \'Без реестра зоны не читаются, и барьер стал бы пусто-зелёным.\\n\' >&2\n    exit 0\n')
    raise RuntimeError('UNKNOWN_MUTATION ' + name)
