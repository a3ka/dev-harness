#!/usr/bin/env python3
"""Reviewer171b Б-1/Б-2/О-1/О-2: real history and real Bash failures.

Expectations are literals plus pre-subject commit addresses, never subject output.
The api is the existing probe module; keeping it explicit avoids circular imports.
"""
import json

COMMITTED_CASES = (
    'blob-side-fail', 'blob-both-side-fail', 'blob-archive-fail',
    'blob-deleted-fail', 'blob-overwritten-fail', 'blob-heavy-head',
    'blob-side-accept', 'blob-archive-accept', 'blob-deleted-accept',
    'blob-invalid-side', 'blob-invalid-overwritten',
    'karta-tool-error', 'karta-stderr-error')


def committed_cell(source, name, base, api):
    repo, state = api.world(base)
    primary = api.git(repo, 'symbolic-ref', '--short', 'HEAD')
    if name == 'blob-both-side-fail':
        api.git(repo, 'switch', '-q', '-c', 'wip/361/critic')
    api.verdict(repo, state, '361', 1)
    if name == 'blob-both-side-fail':
        api.git(repo, 'switch', '-q', primary)
    side = name in ('blob-side-fail', 'blob-both-side-fail', 'blob-archive-fail',
                    'blob-side-accept', 'blob-archive-accept', 'blob-invalid-side')
    if side:
        api.git(repo, 'switch', '-q', '-c', 'wip/362/critic')
    invalid = name in ('blob-invalid-side', 'blob-invalid-overwritten', 'karta-stderr-error')
    transform = (lambda text: text.replace('К-17: н/п — вход 362',
                                          'К-17: проверены гейты выше')) if invalid else None
    accept = name.endswith('-accept')
    commit = api.verdict(repo, state, '362', 1, outcome='accept' if accept else 'FAIL',
                         transform=transform)
    path = 'verdicts/critic/contracts-362-v1.md'
    if side:
        api.git(repo, 'switch', '-q', primary)
    if name in ('blob-archive-fail', 'blob-archive-accept'):
        # A controlled remote archive ref, not the installation's moving origin.
        api.git(repo, 'update-ref', 'refs/remotes/origin/archive/362/critic-fail', commit)
        api.git(repo, 'branch', '-D', 'wip/362/critic')
    if name in ('blob-deleted-fail', 'blob-deleted-accept'):
        api.git(repo, 'rm', '-q', path)
        api.git(repo, 'commit', '-q', '-m', 'archive by deletion')
    if name in ('blob-overwritten-fail', 'blob-heavy-head', 'blob-invalid-overwritten'):
        overwritten = repo / path
        body = overwritten.read_text().replace('FAIL\n', 'accept\n', 1)
        body = body.replace('вызов=1;', 'вызов=2;').replace('К-06: блок —', 'К-06: чисто —')
        if invalid:
            # Invalid original blob stays invalid even when HEAD repairs its map.
            body = body.replace('К-17: проверены гейты выше', 'К-17: н/п — вход 362')
        if name == 'blob-heavy-head':
            # Same shape as the live regression: seven links in HEAD accept,
            # zero links in the committed FAIL under classification.
            for number in (1, 2, 3, 4, 5, 7, 8):
                body = body.replace(f'К-{number:02}: н/п — вход 362',
                                    f'К-{number:02}: без изменений с вызова 1')
        overwritten.write_text(body)
        api.git(repo, 'add', path)
        api.git(repo, 'commit', '-q', '-m', 'later accept at same path')

    expected_rc = 0 if accept or invalid else 1
    expected_stderr = '' if expected_rc == 0 else 'ОТКАЗ: ODIN_KLASS К-06\n'
    if invalid:
        reason = ('статус вне алфавита (чисто|блок|н/п|ссылка) или нет « — »: '
                  'К-17: проверены гейты выше')
        expected_stderr = 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED ' + json.dumps(
            {'commit': commit, 'path': path, 'reason': reason},
            ensure_ascii=False, separators=(',', ':')) + '\n'
    env = {'HARNESS_PROJECT_LAYER_ROOT': str(repo)}
    tool_error = name in ('karta-tool-error', 'karta-stderr-error')
    if tool_error:
        # BASH_ENV is Bash's real process-startup interface. No replacement
        # parser/Git/PATH and no edited subject files. Only the karta171 child
        # is faulted; the profile resolver and all fixture construction stay real.
        startup = base / 'bash-startup'
        startup.write_text('if [ "$0" = karta171 ]; then\n'
                           '  printf "%s\\n" KARTA_TEST_TOOL_FAILURE >&2\n' +
                           ('  exit 23\n' if name == 'karta-tool-error' else '') + 'fi\n')
        env['BASH_ENV'] = str(startup)
        expected_rc = 2
    head = api.git(repo, 'rev-parse', 'HEAD')
    before = (state / 'uchet.jsonl').read_bytes()
    helper = source / 'scripts/lib_klass_nahodki.py'
    if not helper.is_file():
        raise api.Red('CAPABILITY_ABSENT', str(helper))
    result = api.run(['python3', helper, '--repo', repo, '--sostojanie', state,
                      '--role', 'critic'], env=env)
    if tool_error:
        if result.stderr.startswith('Traceback (most recent call last):'):
            raise api.Infrastructure('SUBJECT_CRASH ' + result.stderr)
        if result.returncode != expected_rc:
            raise api.Red('RESULT_RC', repr((result.returncode, result.stdout, result.stderr)))
        prefix = 'NOT_IMPLEMENTED: ODIN_KLASS_UNAVAILABLE KARTA_'
        if result.stdout != '' or not result.stderr.startswith(prefix) or 'KARTA_SKIPPED' in result.stderr:
            raise api.Red('RESULT_DIAG', repr((result.stdout, result.stderr)))
    else:
        api.assertion(result, expected_rc, '', expected_stderr)
    if before != (state / 'uchet.jsonl').read_bytes() or head != api.git(repo, 'rev-parse', 'HEAD'):
        raise api.Red('STATE_CHANGED', 'committed blob check changed HEAD/ledger')
