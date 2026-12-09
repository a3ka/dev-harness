"""245: construction changes only disposable installations; N-39 bindings are code."""
LINKS = {
    'zone-aborts': ('trace-mixed', 'trace-valid'),
    'quiet-skip': ('trace-mixed', 'trace-valid'),
    'explicit-skips': ('trace-explicit-bad', 'trace-valid'),
    'empty-green': ('trace-only-bad', 'trace-valid'),
    'newline-splice': ('bind-newline-basename', 'trace-valid'),
    'tab-warning-suppressed': ('bind-multi-bad-basename', 'trace-valid'),
    'selected-line-splice': ('bind-nested-lf-dir', 'trace-valid'),
    'selected-tsv-lines': ('bind-nested-lf-dir', 'trace-valid'),
    'selected-human-lines': ('bind-nested-lf-dir', 'trace-valid'),
    'basename-select-strips-lf': ('bind-trailing-lf-basename', 'trace-valid'),
    'basename-bind-strips-lf': ('bind-trailing-lf-basename', 'trace-valid'),
    'early-reader': ('gc-wide', 'gc-small'),
    'gc-swallow': ('gc-error', 'gc-small'),
    'invalid-not-cached': ('cache-invalid', 'cache-valid'),
    'cache-tool-error': ('cache-error', 'cache-valid'),
    'cache-timeout': ('cache-timeout', 'cache-valid'),
    'cache-skip-policy': ('cache-live-ledger', 'cache-valid'),
    'cache-ignore-object': ('cache-object', 'cache-valid'),
    'cache-ignore-content': ('cache-grammar', 'cache-valid'),
    'hook-synchronous': ('hook-responsive', 'hook-ok'),
    'warning-is-reason': ('hook-warning', 'hook-ok'),
    'generic-timeout': ('hook-map-timeout', 'hook-ok'),
    'timeout-open': ('hook-deadline', 'hook-ok'),
    'timeout-orphan': ('hook-deadline', 'hook-ok'),
    'no-deadline': ('hook-deadline', 'hook-ok'),
    'old-map-budget': ('cache-budget', 'cache-valid'),
    'timeout-config-open': ('hook-config', 'hook-config-equivalent'),
    'head-not-invalidated': ('cache-history', 'cache-valid'),
    'future-verdict-hidden': ('cache-future-verdict', 'cache-future'),
    'double-door': ('hook-once', 'hook-config'),
    'door-argv-changed': ('hook-once', 'hook-config'),
    'gc-exit-first': ('gc-empty-wide', 'gc-small'),
    'hook-warning-ok': ('hook-warning-only', 'hook-ok'),
    'kids-lines': ('kids-count', 'trace-valid'),
    'consumer-timeout-low': ('config-timeout-above-budget', 'hook-ok'),
    'cache-tool-failure': ('cache-error', 'cache-valid'),
    'hook-outlives-consumer': ('hook-consumer-race', 'hook-ok'),
    'start-after-consumer-decision': ('hook-consumer-race', 'hook-ok'),
}
FILES = ('scripts/models_actual.sh', 'scripts/gc_agent_branches.sh',
         'scripts/lib_klass_nahodki.py', '.omp/extensions/spawn-guard.ts', '.omp/config.yml')


def one(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR_NOT_UNIQUE ' + repr(old))
    return text.replace(old, new, 1)


TRACE_LINES = "  mapfile -t _tsv_traces < <(find \"$ZONE\" -name '*.jsonl' -printf '%T@ %p\\n' 2>/dev/null | sort -rn | cut -d' ' -f2)"
TRACE_NUL = "  mapfile -d '' -t _tsv_traces < <(find \"$ZONE\" -name '*.jsonl' -printf '%T@ %p\\0' 2>/dev/null | sort -zrn | cut -z -d' ' -f2-)"

SELECT_BASENAME = '    _basename="${f##*/}"; [ "$_basename" = .jsonl ] || _basename="${_basename%.jsonl}"\n    if [ "$_basename" = "$SESSION_ID" ]; then'
BIND_BASENAME = '      _session="${f##*/}"; [ "$_session" = .jsonl ] || _session="${_session%.jsonl}"'

CACHE = '''def karta_cached(root, repo, path, blob, kesh):
    if kesh is None:
        return karta(root, repo, path, blob)
    key = kesh.kljuch(path, blob)
    positive = kesh.prochitat(key)
    if positive is not None:
        return subprocess.CompletedProcess([], 0, positive, '')
    invalid_key = 'historical-invalid245:' + key
    raw = kesh.prochitat(invalid_key)
    if raw is not None:
        try:
            record = json.loads(raw)
            if (isinstance(record, dict) and set(record) == {'rc', 'stdout', 'stderr'}
                    and type(record['rc']) is int and record['rc'] == 1
                    and isinstance(record['stdout'], str) and record['stdout']
                    and record['stderr'] == ''):
                return subprocess.CompletedProcess([], 1, record['stdout'], '')
        except (ValueError, TypeError):
            pass
    result = karta(root, repo, path, blob)
    if result.returncode == 0 and result.stdout:
        kesh.zapisat(key, result.stdout)
    elif result.returncode == 1 and result.stdout and not result.stderr:  # cache-invalid245
        kesh.zapisat(invalid_key, json.dumps(dict(rc=1, stdout=result.stdout, stderr='')))
    return result


'''

ASYNC = '''// 245: terminal cause, not a preceding historical-map warning.
function terminalReason(text: string): string {
  return text.split('\\n').map(s => s.trim()).find(s =>
    s.startsWith('ОТКАЗ: ') || s.startsWith('NOT_IMPLEMENTED: ')) ?? '';
}

function judgeAsync(args: string[]): Promise<Block | undefined> {
  const raw = process.env.ODIN_KLASS_SPAWN_TIMEOUT_MS ?? '1800000';
  if (!/^[0-9]+$/.test(raw) || Number(raw) < 100 || Number(raw) > 1800000)
    return Promise.resolve({block:true, reason:'NOT_IMPLEMENTED: ODIN_KLASS_TIMEOUT_CONFIG'});
  return new Promise(resolve => {
    const child = spawn('bash', args, {detached:true, stdio:['ignore','pipe','pipe']});
    let stderr = '', timedOut = false;
    child.stdout.resume();
    child.stderr.on('data', data => { stderr += data.toString(); });
    const killGroup = (signal: NodeJS.Signals) => {
      try { if (child.pid) process.kill(-child.pid, signal); } catch { /* already reaped */ }
    };
    let killer: ReturnType<typeof setTimeout> | undefined;
    const timer = setTimeout(() => {
      timedOut = true;
      killGroup('SIGTERM');
      killer = setTimeout(() => killGroup('SIGKILL'), 100);
    }, Number(raw));
    child.on('error', () => {
      clearTimeout(timer);
      resolve({block:true, reason:`${ZAMOK_BROKEN}: дверь не исполнена`});
    });
    child.on('close', (status, signal) => {
      clearTimeout(timer);
      if (timedOut) {
        // Complete the group kill even if its shell has already exited.
        killGroup('SIGKILL');
        if (killer) clearTimeout(killer);
        resolve({block:true, reason:'NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT'});
      } else if (status === 0 && signal === null) resolve(undefined);
      else resolve({block:true, reason: terminalReason(stderr) || ZAMOK_BROKEN});
    });
  });
}

'''


def honest(files):
    files = dict(files)
    files['.omp/config.yml'] += '\nextensionHandlers:\n  toolCallTimeoutMs: 1900000\n'
    p = 'scripts/models_actual.sh'
    files[p] = one(files[p], TRACE_LINES, TRACE_NUL)
    files[p] = one(files[p], TRACE_LINES.removeprefix('  ').replace('_tsv_traces', 'traces'),
                   TRACE_NUL.removeprefix('  ').replace('_tsv_traces', 'traces'))
    files[p] = one(files[p], "      printf '%s\\n' \"$f\"", "      printf '%s\\0' \"$f\"")
    for indent in ('    ', '  '):
        files[p] = one(files[p], '\n'+indent+'mapfile -t _selected < <(',
                       '\n'+indent+"mapfile -d '' -t _selected < <(")
    files[p] = one(files[p], '    if [ "$(basename "$f" .jsonl)" = "$SESSION_ID" ]; then', SELECT_BASENAME)
    files[p] = one(files[p], '  local f\n', '  local f _basename\n')
    files[p] = one(files[p], '      _session="$(basename "$f" .jsonl)"', BIND_BASENAME)
    files[p] = one(files[p],
        "printf 'NOT_IMPLEMENTED: session-id вне алфавита [A-Za-z0-9._-]: %s\\n' \"$_session\" >&2; exit 2 ;;",
        "printf 'ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED %s\\n' \"$_session\" >&2; continue ;;")
    files[p] = one(files[p],
        'find "$kids_dir" -name \'*.jsonl\' 2>/dev/null | wc -l',
        'find "$kids_dir" -name \'*.jsonl\' -print0 2>/dev/null | tr -cd \'\\0\' | wc -c')
    p = 'scripts/gc_agent_branches.sh'
    # Drain both real Git producers: early awk exit is SIGPIPE under pipefail.
    old = '/^branch /   { if ($2 == br) { print wt; exit } }'
    if files[p].count(old) != 2:
        raise RuntimeError('GC_ANCHORS')
    files[p] = files[p].replace(old, '/^branch /   { if ($2 == br && !found) { print wt; found=1 } }')
    p = 'scripts/lib_klass_nahodki.py'
    begin, rest = files[p].split('def karta_cached(', 1)
    _, end = rest.split('def sud_fields(', 1)
    files[p] = begin + CACHE + 'def sud_fields(' + end
    files[p] = one(files[p], 'KARTA_TIMEOUT = 180', 'KARTA_TIMEOUT = 1500')
    # Timeout is a distinct terminal operational cause; no warning/skip.
    files[p] = one(files[p], "print('NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE ' + str(error), file=sys.stderr)",
        "print('NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE ' + ('KARTA_TIMEOUT ' if isinstance(error, subprocess.TimeoutExpired) else '') + str(error), file=sys.stderr)")
    p = '.omp/extensions/spawn-guard.ts'
    files[p] = one(files[p], "import { spawnSync } from 'node:child_process';", "import { spawn, spawnSync } from 'node:child_process';")
    files[p] = one(files[p], 'type PiLike = ', ASYNC + 'type PiLike = ')
    files[p] = one(files[p], 'Block | undefined => {', 'Block | undefined | Promise<Block | undefined> => {') if 'Block | undefined => {' in files[p] else files[p]
    files[p] = one(files[p], '      try {\n        // Каталог состояния замка', '      return (async () => { try {\n        // Каталог состояния замка')
    start = files[p].index('        const r = spawnSync(\n')
    end = files[p].index('      // [ZAMOK140] конец', start)
    files[p] = files[p][:start] + '''        return await judgeAsync([
          DOOR_PATH, '--sudit', '--sostojanie', join(roots.sost, 'zamok'),
          '--zhurnaly', roots.zhurnaly, '--repo', process.cwd(), eventFile,
        ]);
      } finally {
        rmSync(eventFile, { force: true });
      } })();
''' + files[p][end:]
    return files


def mutate(files, name, original):
    files = dict(files)
    trace, gc, lib, hook, config = FILES
    if name == 'zone-aborts': files[trace] = original[trace]
    elif name == 'quiet-skip':
        files[trace] = one(files[trace], "printf 'ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED %s\\n' \"$_session\" >&2; continue ;;", 'continue ;;')
    elif name == 'newline-splice':
        files[trace] = one(files[trace], TRACE_NUL, TRACE_LINES)
    elif name == 'selected-line-splice':
        files[trace] = one(files[trace], "      printf '%s\\0' \"$f\"", "      printf '%s\\n' \"$f\"")
        for indent in ('    ', '  '):
            files[trace] = one(files[trace], '\n'+indent+"mapfile -d '' -t _selected < <(",
                               '\n'+indent+'mapfile -t _selected < <(')
    elif name in ('selected-tsv-lines', 'selected-human-lines'):
        indent = '    ' if name == 'selected-tsv-lines' else '  '
        files[trace] = one(files[trace], '\n'+indent+"mapfile -d '' -t _selected < <(",
                           '\n'+indent+'mapfile -t _selected < <(')
    elif name == 'basename-select-strips-lf':
        files[trace] = one(files[trace], SELECT_BASENAME,
                           '    if [ "$(basename "$f" .jsonl)" = "$SESSION_ID" ]; then')
    elif name == 'basename-bind-strips-lf':
        files[trace] = one(files[trace], BIND_BASENAME, '      _session="$(basename "$f" .jsonl)"')
    elif name == 'tab-warning-suppressed':
        files[trace] = one(files[trace],
            "printf 'ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED %s\\n' \"$_session\" >&2; continue ;;",
            "case \"$_session\" in *$'\\t'*) ;; *) printf 'ПРЕДУПРЕЖДЕНИЕ: SESSION_ID_SKIPPED %s\\n' \"$_session\" >&2 ;; esac; continue ;;")
    elif name == 'explicit-skips':
        files[trace] = one(files[trace], '*[!A-Za-z0-9._-]*) printf', '*[!A-Za-z0-9._-]*) exit 0 ;;\n    impossible245) printf')
    elif name == 'empty-green':
        files[trace] = one(files[trace], '[ "$_tsv_found" -gt 0 ] ||', '[ "$_tsv_found" -ge 0 ] ||')
    elif name == 'kids-lines':
        files[trace] = one(files[trace],
            'find "$kids_dir" -name \'*.jsonl\' -print0 2>/dev/null | tr -cd \'\\0\' | wc -c',
            'find "$kids_dir" -name \'*.jsonl\' 2>/dev/null | wc -l')
    elif name == 'gc-exit-first':
        old = '/^branch /   { if ($2 == br && !found) { print wt; found=1 } }'
        if files[gc].count(old) != 2:
            raise RuntimeError('GC_ANCHORS')
        files[gc] = files[gc].replace(old, '/^branch /   { if ($2 == br) { print wt; exit } }', 1)
    elif name == 'early-reader': files[gc] = original[gc]
    elif name == 'gc-swallow':
        files[gc] = one(files[gc], '[ "$fails" -eq 0 ] && [ "$garbage_named" -eq 0 ] || exit 1', 'exit 0')
    elif name == 'invalid-not-cached':
        files[lib] = one(files[lib], 'elif result.returncode == 1 and result.stdout and not result.stderr:  # cache-invalid245', 'elif False:  # cache-invalid245')
    elif name == 'cache-tool-error':
        files[lib] = one(files[lib], '    if result.returncode == 0 and result.stdout:\n', "    if result.returncode not in (0, 1):\n        kesh.zapisat(key, 'К-06\\tн/п\\n')\n    if result.returncode == 0 and result.stdout:\n")
    elif name == 'cache-tool-failure':
        files[lib] = one(files[lib],
            "elif result.returncode == 1 and result.stdout and not result.stderr:  # cache-invalid245\n        kesh.zapisat(invalid_key, json.dumps(dict(rc=1, stdout=result.stdout, stderr='')))",
            "elif result.returncode != 0:\n        kesh.zapisat(invalid_key, json.dumps(dict(rc=1, stdout='tool-failure', stderr='')))")
    elif name == 'cache-timeout':
        files[lib] = one(files[lib], '    result = karta(root, repo, path, blob)\n    if result.returncode', "    try:\n        result = karta(root, repo, path, blob)\n    except subprocess.TimeoutExpired:\n        result = subprocess.CompletedProcess([], 1, 'cached timeout', '')\n    if result.returncode")
    elif name == 'cache-skip-policy':
        files[lib] = one(files[lib], "    events = [json.loads(line) for line in ledger.read_text().splitlines() if line]", "    try:\n        events = [json.loads(line) for line in ledger.read_text().splitlines() if line]\n    except ValueError:\n        if list(state.glob('karta-cache/*')): return 0\n        raise")
    elif name == 'cache-ignore-object':
        files[lib] = one(files[lib], 'str(repo.resolve()), object_id, head,', 'str(repo.resolve()), None, head,')
    elif name == 'cache-ignore-content':
        files[lib] = one(files[lib], 'path, blob, sostav]\n', 'path, blob, []]\n')
    elif name == 'hook-synchronous':
        files[hook] = one(original[hook], "firstLine(r.stderr ?? '')", "(r.stderr ?? '').split('\\n').find(s => s.startsWith('ОТКАЗ: ')) ?? ''")
    elif name == 'warning-is-reason':
        files[hook] = one(files[hook], 'terminalReason(stderr) || ZAMOK_BROKEN', 'firstLine(stderr) || ZAMOK_BROKEN')
    elif name == 'generic-timeout':
        files[hook] = one(files[hook], 'terminalReason(stderr) || ZAMOK_BROKEN', 'status === 2 ? ZAMOK_BROKEN : terminalReason(stderr) || ZAMOK_BROKEN')
    elif name == 'timeout-open':
        files[hook] = one(files[hook], "resolve({block:true, reason:'NOT_IMPLEMENTED: ODIN_KLASS_SPAWN_TIMEOUT'});", 'resolve(undefined);')
    elif name == 'timeout-orphan':
        files[hook] = one(files[hook], 'process.kill(-child.pid, signal)', 'process.kill(child.pid, signal)')
    elif name == 'hook-warning-ok':
        files[hook] = one(files[hook],
            "s.startsWith('ОТКАЗ: ') || s.startsWith('NOT_IMPLEMENTED: ')",
            "s.startsWith('ОТКАЗ: ') || s.startsWith('NOT_IMPLEMENTED: ') || s.startsWith('ПРЕДУПРЕЖДЕНИЕ: ')")
    elif name == 'no-deadline':
        files[hook] = one(files[hook], '}, Number(raw));', '}, 1800000);')
    elif name == 'consumer-timeout-low':
        files[config] = one(files[config], 'toolCallTimeoutMs: 1900000', 'toolCallTimeoutMs: 30000')
    elif name == 'hook-outlives-consumer':
        # 10000ms hook budget exceeds the real consumer's 5000ms deadline.
        files[hook] = one(files[hook], '}, Number(raw));', '}, 10000);')
    elif name == 'start-after-consumer-decision':
        # Budget fires, but without group termination the door writes late START.
        files[hook] = one(files[hook], 'process.kill(-child.pid, signal)', 'void signal')
    elif name == 'old-map-budget':
        files[lib] = one(files[lib], 'KARTA_TIMEOUT = 1500', 'KARTA_TIMEOUT = 180')
    elif name == 'timeout-config-open':
        files[hook] = one(files[hook], "return Promise.resolve({block:true, reason:'NOT_IMPLEMENTED: ODIN_KLASS_TIMEOUT_CONFIG'});", 'return Promise.resolve(undefined);')
    elif name == 'head-not-invalidated':
        files[lib] = one(files[lib], 'self._obshchie = (head, sorted(istoriya), cache_sostav(self.root))',
                        "self._obshchie = ('', [], cache_sostav(self.root))")
    elif name == 'future-verdict-hidden':
        files[lib] = one(files[lib], "'log', '--all', '--full-history'", "'log', 'HEAD', '--full-history'")
    elif name == 'double-door':
        files[hook] = one(files[hook], '        return await judgeAsync([\n',
            "        await judgeAsync([\n"
            "          DOOR_PATH, '--sudit', '--sostojanie', join(roots.sost, 'zamok'),\n"
            "          '--zhurnaly', roots.zhurnaly, '--repo', process.cwd(), eventFile,\n"
            "        ]);\n        return await judgeAsync([\n")
    elif name == 'door-argv-changed':
        files[hook] = one(files[hook], "'--zhurnaly', roots.zhurnaly, '--repo', process.cwd(), eventFile,",
            "'--zhurnaly', roots.sost, '--repo', process.cwd(), eventFile,")
    else: raise RuntimeError('UNKNOWN_MUTATION ' + name)
    if files == original: raise RuntimeError('NOOP_MUTATION ' + name)
    return files
