"""242: disposable CLI control and addressable mutations; never installed in scripts/."""

PREFIX = 'ПРЕДУПРЕЖДЕНИЕ: '
LINKS = {
    'foreign-refuses': ('foreign', 'own'),
    'similar-refuses': ('similar', 'own'),
    'main-warns': ('main', 'foreign'),
    'detached-warns': ('detached', 'foreign'),
    'non-wip-warns': ('non-wip', 'foreign'),
    'warning-no-record': ('foreign', 'own'),
    'silent-success': ('foreign', 'own'),
    'all-guard-removed': ('main', 'own'),
    'zone-lowered': ('foreign-outside', 'foreign'),
    'branch-error-open': ('branch-error', 'own'),
    'branch-error-output-trusted': ('branch-error-output', 'own'),
    'mint-exception-removed': ('mint-main', 'own'),
    'mint-wip-allowed': ('mint-wip', 'mint-main'),
}


def one(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR_NOT_UNIQUE ' + repr(old))
    return text.replace(old, new, 1)


READ = '  cur_branch="$(git -C "$ROOT" symbolic-ref --short HEAD 2>/dev/null || true)"\n'
SAFE_READ = '  cur_branch="$(git -C "$ROOT" symbolic-ref --short HEAD 2>/dev/null)" || cur_branch=""\n'
OLD = '''      printf 'ОТКАЗ: вне своей ветки wip/ — автор «%s» спавнен в worktree (жива wip/<NNN>/%s), но коммитит в «%s» (коммит-в-main / чужой worktree / detached) — это и есть «коммит мимо своего worktree»\\n' \\
        "$author" "$author" "$cur_descr" >&2
      exit 1
'''
NEW = '''      msg="вне своей ветки wip/ — автор «$author» спавнен в worktree (жива wip/<NNN>/$author), но коммитит в «$cur_descr» (коммит-в-main / чужой worktree / detached) — это и есть «коммит мимо своего worktree»"
      case "$cur_branch" in
        wip/*)
          warning="__PREFIX__$msg"
          printf '%s\\n' "$warning" >&2
          escaped="${warning//'%'/'%25'}"
          escaped="${escaped//$'\\r'/'%0D'}"
          escaped="${escaped//$'\\n'/'%0A'}"
          printf '::warning::%s\\n' "$escaped"
          ;;
        *) printf 'ОТКАЗ: %s\\n' "$msg" >&2; exit 1 ;;
      esac
'''.replace('__PREFIX__', PREFIX)


def honest(text):
    return one(one(text, READ, SAFE_READ), OLD, NEW)


def mutate(text, name):
    if name in ('foreign-refuses', 'similar-refuses'):
        branch = 'wip/018/architect' if name == 'foreign-refuses' else 'wip/018/implementerXyz'
        return one(text, '        wip/*)\n',
                   f'        {branch}) printf \'ОТКАЗ: %s\\n\' "$msg" >&2; exit 1 ;;\n        wip/*)\n')
    if name in ('main-warns', 'detached-warns', 'non-wip-warns'):
        pattern = {'main-warns': 'wip/*|main', 'detached-warns': 'wip/*|""',
                   'non-wip-warns': 'wip/*|feature/*'}[name]
        return one(text, '        wip/*)\n', f'        {pattern})\n')
    if name == 'warning-no-record':
        return one(text, '          printf \'::warning::%s\\n\' "$escaped"\n', ':\n')
    if name == 'silent-success':
        return one(text, NEW, '      case "$cur_branch" in wip/*) ;; *) printf \'ОТКАЗ: вне своей ветки wip/\\n\' >&2; exit 1 ;; esac\n')
    if name == 'all-guard-removed':
        return one(text, 'if [ "$has_own_wip" -eq 1 ]; then\n', 'if false; then\n')
    if name == 'zone-lowered':
        return one(text, '    rc=1\n  fi\ndone\n', '    rc=0\n  fi\ndone\n')
    if name == 'branch-error-open':
        return one(text, SAFE_READ, '  cur_branch="$(git -C "$ROOT" symbolic-ref --short HEAD 2>/dev/null)" || cur_branch="wip/error/other"\n')
    if name == 'branch-error-output-trusted':
        return one(text, SAFE_READ, READ)
    if name == 'mint-exception-removed':
        return one(text, '    if [ "$orchestrator_mint_path" -eq 0 ]; then\n', '    if true; then\n')
    if name == 'mint-wip-allowed':
        return one(text, '\n                if [ "$current_branch" != "main" ]; then\n', '\n                if false; then\n')
    raise RuntimeError('UNKNOWN_MUTATION ' + name)
