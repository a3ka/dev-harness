#!/usr/bin/env python3
"""267: real Git worlds, pinned oracle in memory, public Bash subjects."""
import argparse
import ast
import io
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tarfile
import tempfile
import time
import signal
import shutil

import cases
import reference

ROOT = reference.ROOT
HERE = Path(__file__).resolve().parent


def environment():
    env = dict(os.environ, GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null',
               PYTHONDONTWRITEBYTECODE='1', CI_LEGKIJ_TIMEOUT_SECONDS='1')
    for key in ('GITHUB_EVENT_NAME', 'GIT_DIR', 'GIT_WORK_TREE', 'GIT_INDEX_FILE',
                'GIT_OBJECT_DIRECTORY', 'GIT_ALTERNATE_OBJECT_DIRECTORIES', 'HARNESS_PROJECT_LAYER_ROOT'):
        env.pop(key, None)
    return env


def run(argv, cwd, env=None):
    p = subprocess.run([str(x) for x in argv], cwd=cwd, env=env or environment(),
                       capture_output=True, text=True, timeout=60)
    return {'rc': p.returncode, 'stdout': p.stdout, 'stderr': p.stderr}


def checked(argv, cwd):
    result = run(argv, cwd)
    if result['rc']:
        raise RuntimeError('PREREQUISITE ' + json.dumps(result, ensure_ascii=False))
    return result['stdout'].strip()


def git(world, *args):
    return checked(['git', '-c', 'core.hooksPath=/dev/null', '-c', 'commit.gpgsign=false',
                    '-c', 'user.name=fixture267', '-c', 'user.email=fixture267@local',
                    '-C', world, *args], ROOT)


def commit(world, filename, content):
    (world / filename).write_text(content)
    git(world, 'add', '--', filename)
    git(world, 'commit', '-q', '-m', 'fixture 267 ' + filename)
    return git(world, 'rev-parse', 'HEAD')


def build_landmerge(scratch):
    world = scratch / 'landmerge'
    (world / 'plans').mkdir(parents=True)
    git(world, 'init', '-q', '-b', 'main')
    (world / 'AGENTS.md').write_text('agents\n')
    (world / 'ROADMAP.md').write_text('roadmap\n')
    git(world, 'add', '.')
    git(world, 'commit', '-q', '-m', 'introduce charter')
    git(world, 'tag', 'ustav/1')
    commit(world, 'plans/001-p.md', 'draft\n')
    git(world, 'checkout', '-q', '-b', 'freeze-side')
    commit(world, 'plans/001-p.md', 'frozen text\n')
    git(world, 'tag', 'frozen/plans/001/1')
    git(world, 'checkout', '-q', 'main')
    git(world, 'merge', '-q', '--no-ff', '-m', 'land frozen side', 'freeze-side')
    commit(world, 'other.txt', 'benign base\n')
    git(world, 'checkout', '-q', '-b', 'cached-line')
    cached = commit(world, 'cache.txt', 'foreign cache\n')
    git(world, 'checkout', '-q', 'main')
    commit(world, 'head.txt', 'independent head\n')
    cache = scratch / 'landmerge.cache'
    cache.write_text(cached + '\n')
    return world, cache


def build_after_b(scratch):
    world = scratch / 'after-B'
    world.mkdir()
    git(world, 'init', '-q', '-b', 'main')
    (world / 'AGENTS.md').write_text('agents\n')
    (world / 'ROADMAP.md').write_text('roadmap\n')
    git(world, 'add', '.')
    git(world, 'commit', '-q', '-m', 'introduce charter')
    git(world, 'tag', 'ustav/1')
    commit(world, 'other.txt', 'benign base\n')
    git(world, 'checkout', '-q', '-b', 'cached-line')
    cached = commit(world, 'cache.txt', 'foreign cache\n')
    git(world, 'checkout', '-q', 'main')
    (world / 'ROADMAP.md').write_text('roadmap v2\n')
    git(world, 'add', 'ROADMAP.md')
    # Reuse an existing authorized body, pinned inside reference.BASE's history;
    # no new owner words or owner identity are manufactured for this fixture.
    body = checked(['git', 'show', '-s', '--format=%B',
                    'bbc69be8014e5c9dac4aad75662d687e6227f7fb'], ROOT)
    git(world, 'commit', '-q', '-m', body)
    cache = scratch / 'after-B.cache'
    cache.write_text(cached + '\n')
    return world, cache


def build(tools, scratch, name, corpus):
    if corpus == 'landmerge':
        return build_landmerge(scratch)
    if corpus == 'after-B':
        return build_after_b(scratch)
    p = run(['bash', tools / 'fixtures/charter_fast_113/korpus_113.sh', scratch, corpus], ROOT)
    if p['rc']:
        raise RuntimeError('CORPUS ' + json.dumps(p, ensure_ascii=False))
    fields = dict(line.split('=', 1) for line in p['stdout'].splitlines() if '=' in line)
    world = Path(fields['ROOT'])
    cache = Path(fields.get('CACHE', str(world / 'cache.sha')))
    if name.startswith('foreign-legal-'):
        # Reuse the EXISTING authorized AGENTS edit; never manufacture owner words.
        git(world, 'checkout', '-q', '-B', 'main', 'HEAD^1')
    if name == 'foreign-clean-renamed':
        git(world, 'mv', 'plans/001-p.md', 'plans/046-другой.md')
        git(world, 'commit', '-q', '-m', 'equivalent fresh document name')
        git(world, 'tag', 'frozen/plans/046/1')
    if name == 'ahead-violation':
        base = git(world, 'merge-base', cache.read_text().strip(), 'HEAD')
        git(world, 'checkout', '-q', '-B', 'main', base)
    if name == 'ahead-clean':
        git(world, 'checkout', '-q', '-b', 'cached-ahead')
        cached = commit(world, 'cached-ahead.txt', 'cache ahead of checkout')
        git(world, 'checkout', '-q', 'main')
        cache.write_text(cached + '\n')
    if name.startswith('foreign-') or name.startswith('library-'):
        base = git(world, 'rev-parse', 'HEAD')
        git(world, 'checkout', '-q', '-b', 'cached-line')
        cached = commit(world, 'cached-line.txt', name)
        git(world, 'checkout', '-q', 'main')
        path = 'plans/001-p.md' if name in ('foreign-after-base', 'foreign-legal-after-base') else 'main-line.txt'
        commit(world, path, 'after merge-base ' + name)
        cache.write_text(cached + '\n')
        if git(world, 'merge-base', cached, 'HEAD') != base:
            raise RuntimeError('TOPOLOGY_FOREIGN')
    elif name.startswith('unrelated-'):
        git(world, 'checkout', '-q', '--orphan', 'unrelated')
        git(world, 'rm', '-rf', '--ignore-unmatch', '.')
        cached = commit(world, 'other.txt', 'unrelated history')
        git(world, 'checkout', '-q', 'main')
        cache.write_text(cached + '\n')
        if run(['git', '-C', world, 'merge-base', cached, 'HEAD'], ROOT)['rc'] != 1:
            raise RuntimeError('TOPOLOGY_UNRELATED')
    elif name == 'missing-object':
        cache.write_text('1' * 40 + '\n')
        if run(['git', '-C', world, 'cat-file', '-e', '1' * 40], ROOT)['rc'] == 0:
            raise RuntimeError('MISSING_OBJECT_COLLISION')
    elif name == 'corrupt-cache':
        cache.write_text('not-a-sha\n')
    elif name.startswith('ancestor-'):
        base = commit(world, 'filler.txt', 'advance beyond since')
        cache.write_text(base + '\n')
        filename = 'plans/001-p.md' if name == 'ancestor-violation' else 'other.txt'
        commit(world, filename, 'after valid cache')
    elif name == 'cache-start-head':
        cache.write_text(git(world, 'rev-parse', 'HEAD') + '\n')
    return world, cache


def fails(result):
    return sorted(set(line for line in (result['stdout'] + result['stderr']).splitlines()
                      if line.startswith('  FAIL ')))

def certificate_environment(scratch, fault, world, event, base):
    """Prove both the fault and a non-fault control before invoking the subject."""
    shim = scratch / 'git-bin'
    shim.mkdir()
    executable = shim / 'git'
    executable.write_bytes((HERE / 'git_fault.py').read_bytes())
    executable.chmod(0o755)
    journal = scratch / 'git-calls.jsonl'
    env = dict(environment(), PATH=str(shim) + os.pathsep + os.environ['PATH'],
               CERT267_FAULT=fault, CERT267_EVENT=event, CERT267_B=base,
               CERT267_S=git(world, 'rev-parse', 'frozen/plans/001/1'),
               CERT267_JOURNAL=str(journal), CERT267_REAL_GIT=shutil.which('git'))
    if fault:
        command = (['log', '--name-only', 'HEAD'] if fault == 'index' else
                   ['merge-base', '--is-ancestor', event,
                    env['CERT267_S'] if fault == 'S' else base])
        control = run([executable, '-C', world, *command], world, env)
        if control['rc'] != (127 if fault == 'index' else 128):
            raise RuntimeError('FAULT_CONTROL ' + json.dumps(control))
    control = run([executable, '-C', world, 'rev-list', '--count', 'HEAD'], world, env)
    if control['rc'] or not control['stdout'].strip().isdigit():
        raise RuntimeError('GIT_NEIGHBOR_CONTROL ' + json.dumps(control))
    journal.write_text('')
    return env, journal



def charter(tools, oracle, scratch, name):
    corpus, mode, rc = cases.CHARTER[name]
    world, cache = build(tools, scratch, name, corpus)
    head = git(world, 'rev-parse', 'HEAD')
    before = cache.read_bytes() if cache.exists() else None
    # The oracle is run BEFORE the subject; both channels and expected cache
    # remain in memory. Candidate writes cannot redefine their own expectations.
    expected = run(['bash', oracle / 'scripts/check_charter.sh', '--oracle', world], world)
    if mode != 'corrupt' and expected['rc'] != rc:
        raise RuntimeError('ORACLE_CONTROL ' + name + ' ' + json.dumps(expected, ensure_ascii=False))
    base = None
    if mode in ('incr', 'certificate'):
        cached = before.decode().strip()
        base = git(world, 'merge-base', cached, head)
        count = int(git(world, 'rev-list', '--count', base + '..' + head))
    # Freeze all expected ranges/counters BEFORE the subject. Historical matches
    # retain only THEIR document's full range, never the entire check.
    ranges = {}
    landmerge = None
    if corpus == 'after-B':
        # Literal fixture topology: S < B < H, no ROADMAP event in S..B,
        # exactly one first-parent M after B, and C on a foreign branch.
        since = git(world, 'rev-parse', 'ustav/1')
        topology = (
            git(world, 'rev-parse', base + '^') == since
            and git(world, 'rev-parse', head + '^') == base
            and git(world, 'rev-parse', cached + '^') == base
            and git(world, 'diff', '--name-status', '--no-renames',
                    '--diff-filter=MD', since, base, '--', 'ROADMAP.md') == ''
            and git(world, 'diff-tree', '--no-commit-id', '--name-status', '-r',
                    '--no-renames', '--diff-filter=MD', base, head) == 'M\tROADMAP.md'
            and not fails(expected))
        if not topology:
            raise RuntimeError('AFTER_B_ORACLE_CONTROL ' + json.dumps(expected, ensure_ascii=False))
    if mode == 'certificate':
        # Literal fixture facts, checked before the candidate. The single FAIL
        # must name M, not just some unrelated historical violation.
        landmerge = git(world, 'rev-parse', head + '^^')
        since = git(world, 'rev-parse', 'frozen/plans/001/1')
        path = 'plans/001-p.md'
        topology = (
            git(world, 'rev-parse', landmerge + '^2') == since
            and run(['git', '-C', world, 'merge-base', '--is-ancestor', landmerge + '^1', since], ROOT)['rc'] == 0
            and git(world, 'rev-parse', landmerge + ':' + path) == git(world, 'rev-parse', since + ':' + path)
            and git(world, 'diff', '--name-only', landmerge + '^1', landmerge, '--', path) == path
            and base == git(world, 'rev-parse', head + '^')
            and run(['git', '-C', world, 'merge-base', '--is-ancestor', cached, head], ROOT)['rc'] == 1)
        prefix = f'  FAIL уставной документ изменён без разрешения владельца: {path} в {landmerge[:8]} — '
        if not topology or len(fails(expected)) != 1 or not fails(expected)[0].startswith(prefix):
            raise RuntimeError('LANDMERGE_ORACLE_CONTROL ' + json.dumps(expected, ensure_ascii=False))
    if base is not None:
        documents = [('AGENTS.md', 'ustav/1'), ('ROADMAP.md', 'ustav/1')]
        if corpus != 'after-B':
            documents.append(('plans/046-другой.md', 'frozen/plans/046/1')
                             if name == 'foreign-clean-renamed'
                             else ('plans/001-p.md', 'frozen/plans/001/1'))
        for path, since in documents:
            effective = since if path in cases.FULL_DOCUMENTS.get(name, ()) else base
            ranges[path] = (effective, int(git(world, 'rev-list', '--count', effective + '..' + head)))
    env, journal = environment(), None
    if name in cases.CERT_FAULTS:
        env, journal = certificate_environment(scratch, cases.CERT_FAULTS[name],
                                               world, landmerge, base)
    actual = run(['bash', tools / 'scripts/check_charter.sh', '--incr', cache, world], world, env)
    reasons = []
    if mode == 'corrupt':
        if actual['rc'] != 1 or 'кеш повреждён:' not in actual['stderr'] or str(cache) not in actual['stderr']:
            reasons.append('CORRUPT')
    elif name == 'cert-index-unreadable':
        # Contract fixes failure/ranges/cache, not the wording of this Git error.
        if actual['rc'] != rc:
            reasons.append('INDEX_REFUSAL')
    elif actual['rc'] != expected['rc'] or fails(actual) != fails(expected):
        reasons.append('VERDICT')
    if mode == 'full' and not any(line.startswith('incr: check_charter полный прогон (') for line in actual['stderr'].splitlines()):
        reasons.append('WINDOW')
    if mode == 'incr':
        pattern = rf'^incr: check_charter судит {base[:8]}\.\.{head[:8]} \({count} коммит(?:ов|а)?\)$'
        if not any(re.fullmatch(pattern, line) for line in actual['stderr'].splitlines()):
            reasons.append('WINDOW')
        if any(line.startswith('incr: check_charter полный прогон (') for line in actual['stderr'].splitlines()):
            reasons.append('WINDOW')
        # A marker alone is not evidence. Compare actual ok range AND raw count
        # for every green document against literals held before subject invocation.
        for path, (effective, scanned) in ranges.items():
            if any(path + ' в ' in line for line in fails(expected)):
                continue
            wanted = f'  ok   {path} — уставной с {effective}, коммитов в диапазоне {scanned}, изменений без разрешения нет'
            if wanted not in actual['stderr'].splitlines():
                reasons.append('WINDOW')
    calls = [] if journal is None else [json.loads(line) for line in journal.read_text().splitlines()]
    if name == 'cert-single-enumeration':
        enumerations = [call for call in calls if all(
            flag in call['args'] for flag in ('log', '--name-only', '--diff-merges=first-parent'))]
        if len(enumerations) != 1:
            reasons.append('CERT_ENUMERATION')
    if name.startswith('cert-ancestry-failclosed-'):
        full_range = 'frozen/plans/001/1..HEAD'
        if not any('rev-list' in call['args'] and full_range in call['args'] for call in calls):
            reasons.append('CERT_RANGE')
    if name == 'cert-index-unreadable':
        for path, (effective, scanned) in ranges.items():
            wanted = f'  ok   {path} — уставной с {effective}, коммитов в диапазоне {scanned}, изменений без разрешения нет'
            if wanted not in actual['stderr'].splitlines():
                reasons.append('CERT_RANGE')
    after = cache.read_bytes() if cache.exists() else None
    expected_cache = (head + '\n').encode() if rc == 0 else before
    if after != expected_cache:
        reasons.append('CACHE')
    return sorted(set(reasons)), {'subject': actual, 'oracle': expected, 'base': base, 'head': head,
                     'landmerge': landmerge,
                     'git_calls': calls,
                     'expected_ranges': ranges,
                     'cache_before': None if before is None else before.decode(),
                     'cache_after': None if after is None else after.decode()}


def kill_session(session):
    # timeout can create another process group inside our private session.
    # Snapshot all such groups BEFORE killing their parents, without touching
    # any process in the observer's own session.
    groups = {session}
    for path in Path('/proc').iterdir():
        if path.name.isdecimal():
            try:
                pid = int(path.name)
                if os.getsid(pid) == session:
                    groups.add(os.getpgid(pid))
            except ProcessLookupError:
                pass
    for group in groups:
        try:
            os.killpg(group, signal.SIGKILL)
        except ProcessLookupError:
            pass


def lane(tools, scratch, name, command_override=None, env_override=None,
         key_override=None, expected_stdout=None):
    kind, command, rc = cases.LANE[name]
    if command_override is not None:
        command = command_override
    world = scratch / 'lane'
    (world / 'registry').mkdir(parents=True)
    key = 'check:nonce-family-selftest' if name == 'timeout-selftest' else 'check:nonce'
    if name in ('lane-nested-timeout-137', 'lane-fake-escalation-stderr'):
        key += '-' + name
    if name == 'lane-own-rc124-not-escalation':
        key += '-' + name + '-' + scratch.name
    if key_override is not None:
        key = key_override
    (world / 'registry/ci-steps.tsv').write_text(
        kind + '\t' + key + '\t0\t' + command + '\nstep\tlater\t0\ttouch later\n')
    env = environment()
    env['CI_LEGKIJ_TIMEOUT_SECONDS'] = cases.LIMITS.get(name, '1')
    if env_override is not None:
        env = env_override.copy()
        env['CI_LEGKIJ_TIMEOUT_SECONDS'] = cases.LIMITS.get(name, '1')
    if name == 'lane-timer-still-english':
        env.update(LANG='C.UTF-8', LC_ALL='C.UTF-8')
    started = time.monotonic()
    seconds = cases.TIMEOUT_SECONDS.get(name, 1)
    deadline = 12 if name == 'timeout-config-decimal-ten' else max(6, seconds + 3)
    # A private session keeps even a mutant without kill-after bounded;
    # cleanup is the observer's deadline, never a subject success.
    p = subprocess.Popen(['bash', str(tools / 'scripts/run_ci_lane.sh'), key, 'later'],
                         cwd=world, env=env, stdout=subprocess.PIPE,
                         stderr=subprocess.PIPE, text=True, start_new_session=True)
    try:
        stdout, stderr = p.communicate(timeout=deadline)
        actual = {'rc': p.returncode, 'stdout': stdout, 'stderr': stderr}
    except subprocess.TimeoutExpired:
        kill_session(p.pid)
        stdout, stderr = p.communicate()
        actual = {'rc': None, 'stdout': stdout, 'stderr': stderr + '\nPROBE_DEADLINE'}
    finally:
        kill_session(p.pid)
    actual['seconds'] = time.monotonic() - started
    reasons = []
    if rc == 124 and name != 'lane-own-rc124-not-escalation':
        wanted = f'lane: LEGKIJ_TIMEOUT {key} ({seconds}s)'
        if actual['rc'] != 124 or wanted not in actual['stderr'].splitlines() or (world / 'later').exists() or not seconds <= actual['seconds'] < deadline:
            reasons.append('TIMEOUT')
        if name == 'lane-timer-still-english' and not {
                "timeout: sending signal TERM to command 'bash'",
                "timeout: sending signal TERM to command 'env'",
        }.intersection(actual['stderr'].splitlines()):
            reasons.append('TIMER_LANGUAGE')
    elif name.startswith('timeout-config-') and rc == 1:
        wanted = 'lane: LEGKIJ_TIMEOUT_CONFIG ' + key
        if actual['rc'] != 1 or wanted not in actual['stderr'].splitlines() or (world / 'started').exists() or (world / 'later').exists():
            reasons.append('CONFIG')
    else:
        if actual['rc'] != rc or (world / 'later').exists() != (rc == 0):
            reasons.append('LANE')
        if rc in (7, 124, 137) and 'lane: отказ ключа ' + key + f' (rc={rc})' not in actual['stderr'].splitlines():
            reasons.append('LANE')
        if rc in (7, 124, 137) and any(line.startswith('lane: LEGKIJ_TIMEOUT ') for line in actual['stderr'].splitlines()):
            reasons.append('LANE')
        if name == 'lane-own-rc124-not-escalation' and (
                not (world / 'started').exists() or actual['seconds'] >= 5):
            reasons.append('LANE')
        if rc == 0:
            if expected_stdout is None:
                if 'executed' not in actual['stdout']:
                    reasons.append('LANE')
            elif actual['stdout'].splitlines().count(expected_stdout) != 1:
                reasons.append('KEY_LOCALE')
    return reasons, actual


def lane_own_124(tools, scratch, name):
    reasons, observations = [], {}
    # Both variants are independently observed, even if the first is already red.
    for variant, command in cases.LANE_124_VARIANTS.items():
        home = scratch / variant
        home.mkdir()
        failures, detail = lane(tools, home, name, command)
        observations[variant] = {'reasons': failures, 'observation': detail}
        if failures:
            reasons.append('LANE_' + variant.upper())
    return reasons, observations


def lane_locale(tools, scratch, name):
    value, expected = cases.LOCALES[name]
    env = environment()
    env['LANG'] = 'C.UTF-8'
    env.pop('LC_ALL', None)
    if value is not None:
        if value == 'C':
            raise RuntimeError('LOCALE_CONTROL_MUST_DIFFER_FROM_C')
        env['LC_ALL'] = value
    reasons, observations = [], {}
    # Both case branches execute, even when the first branch is already red.
    for branch, key in (('ordinary', 'check:nonce'),
                        ('family', 'check:nonce-family-selftest')):
        home = scratch / branch
        home.mkdir()
        failures, detail = lane(tools, home, name, env_override=env,
                                key_override=key, expected_stdout=expected)
        observations[branch] = {'runner_lc_all': value, 'expected': expected,
                                'reasons': failures, 'observation': detail}
        reasons.extend(failures)
    return sorted(set(reasons)), observations


def library(tools, scratch, name):
    world, cache = build(tools, scratch, name, 'd0_chistoe')
    head = git(world, 'rev-parse', 'HEAD')
    cached = cache.read_text().strip()
    base = git(world, 'merge-base', cached, head)
    check = name[len('library-'):]
    script = 'INCR_NAME="$1"; source "$2"; incr_parse --incr "$3"; printf "%s\\n%s\\n%s\\n%s\\n" "$INCR_MODE" "$INCR_BASE" "$INCR_HEAD" "$INCR_N"'
    actual = run(['bash', '-c', script, 'probe', check, tools / 'scripts/lib_incr.sh', cache], world)
    expected = ('incr\n' + base + '\n' + head + '\n1\n' if check == 'check_charter'
                else 'full\n\n' + head + '\n0\n')
    return ([] if actual['rc'] == 0 and actual['stdout'] == expected else ['WINDOW']), actual


def cache_start(tools, scratch):
    world, cache = build(tools, scratch, 'cache-start-head', 'd0_chistoe')
    before = cache.read_bytes()
    script = 'INCR_NAME=race267; source "$1"; incr_parse --incr "$2"; git -c core.hooksPath=/dev/null -c commit.gpgsign=false -c user.name=fixture267 -c user.email=fixture267@local commit -q --allow-empty -m concurrent; incr_finish 0'
    actual = run(['bash', '-c', script, 'probe', tools / 'scripts/lib_incr.sh', cache], world)
    changed = (git(world, 'rev-parse', 'HEAD') + '\n').encode() != before
    if not changed:
        raise RuntimeError('RACE_DID_NOT_HAPPEN')
    return ([] if actual['rc'] == 0 and cache.read_bytes() == before else ['CACHE']), actual


def consumer(tools, oracle, scratch, name):
    check, violation = cases.CONSUMERS[name]
    world = scratch / 'consumer'
    world.mkdir()
    (world / 'contracts').mkdir()
    (world / 'plans').mkdir()
    (world / 'tmp').mkdir()
    git(world, 'init', '-q', '-b', 'main')
    if check == 'check_zones':
        commit(world, 'contracts/090-demo.md',
               '# contract\n\nЗОНА fixture267: contracts/090-demo.md main-line.txt cached-line.txt\n')
        git(world, 'tag', 'frozen/contracts/090/1')
        if violation:
            commit(world, 'outside.txt', 'outside the declared zone')
    elif check == 'check_ids':
        commit(world, 'contracts/082-ok.md', 'allocated')
        git(world, 'tag', 'id/CONTRACT/082')
        if violation:
            commit(world, 'contracts/090-bad.md', 'unallocated')
    else:
        commit(world, 'plans/001-x.md', 'protected artifact')
        if violation:
            git(world, 'rm', '-q', 'plans/001-x.md')
            git(world, 'commit', '-q', '-m', 'artifact disappeared before B')
    base = git(world, 'rev-parse', 'HEAD')
    git(world, 'checkout', '-q', '-b', 'cached-line')
    cached = commit(world, 'cached-line.txt', 'main cache')
    git(world, 'checkout', '-q', 'main')
    commit(world, 'main-line.txt', 'local branch')
    cache = world / 'cache.sha'
    cache.write_text(cached + '\n')
    before = cache.read_bytes()
    head = git(world, 'rev-parse', 'HEAD')
    expected = run(['bash', oracle / ('scripts/' + check + '.sh'), world], world)
    if expected['rc'] != int(violation) or bool(fails(expected)) != violation:
        raise RuntimeError('CONSUMER_ORACLE_CONTROL ' + name + ' ' + json.dumps(expected, ensure_ascii=False))
    actual = run(['bash', tools / ('scripts/' + check + '.sh'), '--incr', cache, world], world)
    reasons = []
    if actual['rc'] != expected['rc'] or fails(actual) != fails(expected):
        reasons.append('VERDICT')
    if not any(line.startswith('incr: ' + check + ' полный прогон (') for line in actual['stderr'].splitlines()):
        reasons.append('WINDOW')
    if cache.read_bytes() != (before if violation else (head + '\n').encode()):
        reasons.append('CACHE')
    return reasons, {'subject': actual, 'oracle': expected, 'base': base}


def pr_cache(tools, scratch):
    world, cache = build(tools, scratch, 'pr-cache', 'd0_chistoe')
    cache.write_text('broken cache that PR must ignore\n')
    before = cache.read_bytes()
    script = 'INCR_NAME=check_charter; PR_ACTIVE=1; source "$1"; incr_parse --incr "$2"; incr_finish 0; printf "%s:%s:%s\\n" "$INCR_MODE" "$INCR_BASE" "$INCR_CACHE"'
    actual = run(['bash', '-c', script, 'probe', tools / 'scripts/lib_incr.sh', cache], world)
    ok = actual['rc'] == 0 and actual['stdout'] == 'full::\n' and not actual['stderr'] and cache.read_bytes() == before
    return ([] if ok else ['PR_CACHE']), actual


def suite(archive, files, names, scratch):
    rows = {}
    with tempfile.TemporaryDirectory(prefix='suite267.', dir=scratch) as temporary:
        home = Path(temporary)
        for dirname in ('subject', 'oracle'):
            target = home / dirname
            target.mkdir()
            with tarfile.open(fileobj=io.BytesIO(archive)) as tar:
                tar.extractall(target, filter='data')
        tools, oracle = home / 'subject', home / 'oracle'
        for path, text in files.items():
            (tools / path).write_text(text)
        for name in names:
            case_scratch = home / name
            case_scratch.mkdir()
            if name in cases.CHARTER:
                reasons, detail = charter(tools, oracle, case_scratch, name)
            elif name == 'lane-own-rc124-not-escalation':
                reasons, detail = lane_own_124(tools, case_scratch, name)
            elif name in cases.LOCALES:
                reasons, detail = lane_locale(tools, case_scratch, name)
            elif name in cases.LANE:
                reasons, detail = lane(tools, case_scratch, name)
            elif name in cases.LIBRARY:
                reasons, detail = library(tools, case_scratch, name)
            elif name in cases.CONSUMERS:
                reasons, detail = consumer(tools, oracle, case_scratch, name)
            elif name == 'pr-cache-independent':
                reasons, detail = pr_cache(tools, case_scratch)
            else:
                reasons, detail = cache_start(tools, case_scratch)
            rows[name] = reasons
            print(('RED' if reasons else 'GREEN'), name, json.dumps({'reasons': reasons, 'observation': detail}, ensure_ascii=False), flush=True)
    return rows


def main():
    parser = argparse.ArgumentParser()
    mode = parser.add_mutually_exclusive_group(required=True)
    mode.add_argument('--repo', type=Path)
    for flag in ('model', 'stabs', 'catalog', 'sintaksis', 'design'):
        mode.add_argument('--' + flag, action='store_true')
    parser.add_argument('--case', choices=cases.CELLS)
    parser.add_argument('--before-implementation', action='store_true')
    args = parser.parse_args()
    if args.design:
        import design
        return design.main()
    if not cases.CELLS or len(set(cases.CELLS)) != len(cases.CELLS):
        raise RuntimeError('EMPTY_OR_DUPLICATE_CATALOG')
    if args.catalog:
        for red, green, _ in reference.LINKS.values():
            if set(reference.link_cases(red)) & set(reference.link_cases(green)) or any(
                    cell not in cases.CELLS for cell in reference.link_cases(red) + reference.link_cases(green)):
                raise RuntimeError('INVALID_LINK')
        print('CELLS', len(cases.CELLS), 'STABS', len(reference.LINKS))
        print('\n'.join(cases.CELLS))
        return 0
    scratch = ROOT / 'tmp/j'
    scratch.mkdir(parents=True, exist_ok=True)
    os.environ['TMPDIR'] = str(scratch)
    if args.sintaksis:
        for path in HERE.glob('*.py'):
            ast.parse(path.read_bytes(), str(path))
        for path in HERE.glob('*.sh'):
            result = run(['bash', ROOT / 'scripts/validate_std.sh', 'bash', path], ROOT)
            if result['rc']:
                print(json.dumps(result, ensure_ascii=False))
                return result['rc']
        print('SYNTAX')
        return 0
    archive = subprocess.check_output(['git', '-C', str(ROOT), 'archive', reference.BASE, 'scripts',
        'fixtures/charter_fast_113/korpus_113.sh', 'registry/owner-overrides.tsv'])
    if args.stabs:
        control = suite(archive, reference.honest(), cases.CELLS, scratch)
        if any(control.values()):
            raise RuntimeError('HONEST_CONTROL_FAILED')
        alive = 0
        for name, (red, green, reason) in reference.LINKS.items():
            reds, greens = reference.link_cases(red), reference.link_cases(green)
            result = suite(archive, reference.mutant(name), reds + greens, scratch)
            killed = all(set(reference.link_cases(reason)) <= set(result[cell]) for cell in reds)
            neighbor = all(not result[cell] for cell in greens)
            print('STAB', name, 'CONTROL', True, 'NAMED_RED', killed, 'HONEST_NEIGHBOR', neighbor,
                  'REDS', reds, 'GREENS', greens, flush=True)
            alive += not (killed and neighbor)
        print('STABS', len(reference.LINKS), 'ZHIVYH', alive)
        return int(bool(alive))
    files = reference.honest() if args.model else {p: (args.repo.resolve() / p).read_text() for p in reference.SUBJECTS}
    names = (args.case,) if args.case else cases.CELLS
    result = suite(archive, files, names, scratch)
    red = {name for name, reasons in result.items() if reasons}
    print('CELLS', len(names), 'FAILURES', len(red))
    if args.before_implementation:
        print('BEFORE_EXACT', red == cases.BEFORE_RED)
        return int(red != cases.BEFORE_RED)
    return int(bool(red))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, RuntimeError, ValueError, subprocess.SubprocessError, tarfile.TarError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
