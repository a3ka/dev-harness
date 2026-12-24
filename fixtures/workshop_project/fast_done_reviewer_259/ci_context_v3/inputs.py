"""Synthetic log inputs, separate from the parser and literal outcome oracle."""
ACTION = 'actions/checkout@3d3c42e5aac5ba805825da76410c181273ba90b1'
COMMAND = 'python3 tests/tools/run_backend_ci.py --lane postgres --out evidence/ci/postgres'


def block(head, base, number=42, repository='a3ka/Complior-back'):
    merge = 'a' * 40
    return [
        '##[group]Run ' + ACTION,
        '  repository: ' + repository,
        '##[endgroup]',
        '##[group]Fetching the repository',
        '[command]/usr/bin/git -c protocol.version=2 fetch --no-tags --prune --no-recurse-submodules origin +refs/heads/*:refs/remotes/origin/* +refs/tags/*:refs/tags/* +' + merge + ':refs/remotes/pull/' + str(number) + '/merge',
        '##[endgroup]',
        '##[group]Checking out the ref',
        '[command]/usr/bin/git checkout --progress --force refs/remotes/pull/' + str(number) + '/merge',
        'HEAD is now at ' + merge[:8] + ' Merge ' + head + ' into ' + base,
        '##[endgroup]',
    ]


def evidence(w, case, run, job, base):
    head = w['head']
    if case == 'base-unreachable':
        base = 'f' * 40
    first = block(head, base)
    second = block(head, w['base'], repository='a3ka/CompliorOS-architecture')
    # The real architecture checkout is not merge-ref proof. This forged neighbor
    # deliberately puts good-looking product signals there, never in the primary.
    if case != 'log-other-step':
        second = ['##[group]Run ' + ACTION, '  repository: a3ka/CompliorOS-architecture',
                  '##[group]Checking out the ref',
                  '[command]/usr/bin/git checkout --progress --force -B main refs/remotes/origin/main',
                  '##[endgroup]']
    if case in ('log-head-other', 'log-other-step'):
        first = [line.replace(head, w['base']) if line.startswith('HEAD is now at ') else line for line in first]
    if case == 'log-two-heads':
        first.insert(-1, first[-2])
    if case == 'log-merge-mismatch':
        first = [line.replace('a' * 8, 'b' * 8) if line.startswith('HEAD is now at ') else line for line in first]
    if case == 'log-pr-other':
        first = [line.replace('/42/merge', '/43/merge') for line in first]
    if case == 'log-checkout-pr-other':
        # Fetch still proves PR 42. Only checkout selects another PR's merge ref.
        first = [line.replace('/42/merge', '/43/merge') if ' checkout ' in line else line for line in first]
    if case == 'log-fetch-extra':
        first = [line + ' +refs/heads/evil:refs/heads/evil' if ' fetch ' in line else line for line in first]
    rows = first + ['##[group]Run actions/setup-node@' + 'b' * 40, '##[endgroup]'] + second + ['##[group]Run echo finished', '##[endgroup]']
    raw = ''.join('2026-12-16T23:26:16.1234567Z ' + line + '\n' for line in rows).encode()
    if case == 'log-empty': raw = b''
    if case == 'log-truncated': raw = raw[:raw.index(b'HEAD is now at ')]
    (w['api'] / 'job-7.log').write_bytes(raw)
    if case == 'log-other-job': job['id'] = 8
    if case == 'log-other-run': job['run_id'] = 20
    if case == 'log-other-attempt': job['run_attempt'] = run['run_attempt'] + 1
    target = job['steps'][0]
    target['name'] = 'Run ' + COMMAND
    job['steps'].insert(0, {'name': 'Run ' + ACTION, 'status': 'completed', 'conclusion': 'success',
                            'number': 4, 'started_at': '2026-12-16T23:26:16Z', 'completed_at': '2026-12-16T23:26:22Z'})
    shim = w['outer'] / 'bin/curl'
    source = shim.read_text()
    route = "if '/actions/jobs/' in url and url.endswith('/logs'):\n"
    if case in ('log-unavailable', 'log-gone'):
        route += '    sys.exit(22)\n'
    route += "    file = 'job-' + url.split('/actions/jobs/')[1].split('/')[0] + '.log'\n"
    route += "    if not (base / file).exists(): sys.exit(22)\nelif '/check-runs' in url: file = 'checks.json'"
    source = source.replace("if '/check-runs' in url: file = 'checks.json'", route)
    shim.write_text(source)
