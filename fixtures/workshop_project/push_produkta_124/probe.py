#!/usr/bin/env python3
"""124 v3: actual Git refs + external gh seam; expectations captured before subject."""
import argparse
import ast
import copy
import json
import os
from pathlib import Path
import shlex
import shutil
import subprocess
import sys
import tempfile
import time

import build

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
GIT = shutil.which('git')
SUBJECTS = ('225', '226')
DEPENDENCY_CASES = {
    f'{fault}-{stage}': (fault, stage)
    for fault, stages in (
        ('schema-missing', ('g1', 'g2', 'g6', 'after')),
        ('jsonschema-missing', ('g1', 'g2', 'g6', 'after')),
        ('schema-unreadable', ('g2', 'after')),
        ('schema-invalid-json', ('g2', 'after')),
        ('jsonschema-import-error', ('after',)),
    )
    for stage in stages
}
CASES = (
    'first', 'repeat', 'duplicate-branch', 'duplicate-retitled', 'duplicate-page-two',
    'separate-phase', 'separate-judgement', 'separate-repository', 'separate-subject',
    'separate-frozen', 'closed-history', 'replacement', 'replacement-obligations',
    'replacement-comment-down', 'replacement-close-down', 'replacement-resume',
    'replacement-invalid', 'github-down', 'github-list-down', 'identity-missing',
    'identity-malformed', 'identity-object', 'identity-frozen', 'identity-unknown-pr',
    'reuse-object-drift', 'concurrent-clones', 'canonical-json-equivalent',
    'future-local-tags',
    'identity-no-file', 'identity-newline', 'identity-duplicate-json', 'identity-misplaced',
    'revision-stale', 'revision-old-open', 'revision-replacement',
    'revision-replacement-resume', 'registry-diverged', 'registry-unreadable',
    'registry-missing', 'registry-profile-path', 'revision-numeric-maximum',
    'revision-old-open-same-branch', 'foreign-local-tags',
    'priority-g1-no-identity', 'priority-g2-no-identity', 'priority-g6-no-identity',
    'priority-identity-after-g6',
) + tuple(DEPENDENCY_CASES) + ('transport-g1', 'transport-g2', 'transport-g6')


class Unavailable(RuntimeError):
    pass


class DependencyMismatch(AssertionError):
    """A calibrated subject-only dependency failure, not an arbitrary crash."""


def dependency_subject(door, directory, fault, env):
    if fault not in {form for form, _ in DEPENDENCY_CASES.values()}:
        raise Unavailable('DEPENDENCY_INJECTION_UNKNOWN: ' + fault)
    entry, schema = build.subject_copy(door, directory)
    subject_env = dict(env)
    python = [sys.executable]
    if fault == 'schema-missing':
        schema.unlink()
        check = 'from pathlib import Path; Path(__import__("sys").argv[1]).read_text()'
        signature = 'FileNotFoundError:'
    elif fault == 'schema-unreadable':
        schema.chmod(0)
        check = 'from pathlib import Path; Path(__import__("sys").argv[1]).read_text()'
        signature = 'PermissionError:'
    elif fault == 'schema-invalid-json':
        schema.write_text('{broken schema\n')
        check = 'import json; json.loads(open(__import__("sys").argv[1]).read())'
        signature = 'json.decoder.JSONDecodeError:'
    else:
        # Only descendants of the subject see this interpreter/import path.
        # gh and the fixture oracle retain their own working stdlib/validator.
        python.append('-S')
        check = 'import jsonschema'
        signature = "ModuleNotFoundError: No module named 'jsonschema'"
        if fault == 'jsonschema-import-error':
            shadow = directory / 'imports'
            shadow.mkdir()
            (shadow / 'jsonschema.py').write_text('raise ImportError("publication124 dependency injection")\n')
            subject_env['PYTHONPATH'] = str(shadow)
            signature = 'ImportError: publication124 dependency injection'
        wrapper = directory / 'bin'
        wrapper.mkdir()
        # The pinned transport's resolver validates judges.policy with Python.
        # That existing dependency is not the identity-validator under test.
        interpreter = shlex.quote(sys.executable)
        policy = shlex.quote(str(ROOT / 'scripts/judges_policy.py'))
        (wrapper / 'python3').write_text(
            '#!/bin/sh\nif [ "$1" = ' + policy + ' ]; then\n'
            '  exec env -u PYTHONPATH ' + interpreter + ' "$@"\nfi\n'
            'exec ' + interpreter + ' -S "$@"\n')
        (wrapper / 'python3').chmod(0o755)
        subject_env['PATH'] = str(wrapper) + ':' + env['PATH']
    calibration = run([*python, '-c', check, schema], directory, subject_env)
    if (calibration.returncode != 1 or calibration.stdout or
            not calibration.stderr.splitlines()[-1].startswith(signature)):
        raise Unavailable('DEPENDENCY_INJECTION_UNCONFIRMED: ' + fault)
    return entry, subject_env, calibration.stderr.splitlines()[-1]


def run(argv, cwd, env, check=False):
    try:
        p = subprocess.run([str(x) for x in argv], cwd=cwd, env=env,
                           capture_output=True, text=True, timeout=60)
    except (OSError, subprocess.TimeoutExpired) as exc:
        raise Unavailable(str(exc)) from exc
    if check and p.returncode:
        raise Unavailable(f'{argv!r}: rc={p.returncode} {p.stderr}')
    return p


class World:
    def __init__(self, base):
        self.path = base
        for name in ('bin', 'gh', 'knob', 'log', 'home', 'tmp', 'remotes/a3ka'):
            (base / name).mkdir(parents=True, exist_ok=True)
        (base / 'home/.gitconfig').touch()
        self.env = {'PATH': str(base / 'bin') + ':/usr/local/bin:/usr/bin:/bin',
                    'HOME': str(base / 'home'), 'TMPDIR': str(base / 'tmp'),
                    'GIT_CONFIG_NOSYSTEM': '1', 'GIT_CONFIG_GLOBAL': str(base / 'home/.gitconfig'),
                    'PYTHONDONTWRITEBYTECODE': '1', 'LANG': 'C.UTF-8'}
        (base / 'real_git').write_text(GIT + '\n')
        (base / 'bin/git').symlink_to(HERE / 'dvoyniki/git')
        (base / 'bin/gh').symlink_to(HERE / 'gh_publication.py')
        self.git('init', '-q', '-b', 'main', base / 'clone')
        self.clone = base / 'clone'
        self.git('-C', self.clone, 'config', 'user.name', 'fixture124')
        self.git('-C', self.clone, 'config', 'user.email', 'fixture124@dev-harness.local')
        profile = {'schemaVersion': 1, 'repoId': 'Complior-mob', 'language': 'typescript',
                   'projectLayer': {'version': '1', 'profilePath': '.harness/project-layer.json'},
                   'workflowPaths': {'contracts': '.harness/contracts', 'verdicts': '.harness/verdicts',
                                     'registry': '.harness/registry', 'fixtures': '.harness/fixtures', 'state': '.harness'},
                   'commands': dict.fromkeys(('test', 'build', 'typecheck', 'lint'), 'true'),
                   'git': {'canonicalRemote': 'https://github.com/a3ka/Complior-mob.git'},
                   'ci': {'workflow': '.github/workflows/mobile.yml'}}
        (self.clone / '.harness').mkdir()
        (self.clone / '.harness/project-layer.json').write_text(json.dumps({
            'schemaVersion': 1, 'version': '1', 'projectId': 'Complior-mob', 'workspaceId': 'Complior-mob'}))
        self.profile = profile
        self.write_profile()
        (self.clone / '.github/workflows').mkdir(parents=True)
        (self.clone / '.github/workflows/mobile.yml').touch()
        (self.clone / 'work').write_text('base\n')
        self.git('-C', self.clone, 'add', '.')
        self.git('-C', self.clone, 'commit', '-qm', 'base')
        self.tags = {}
        for subject in SUBJECTS:
            for version in ('1', '2'):
                tag = f'frozen/contracts/{subject}/{version}'
                self.git('-C', self.clone, 'tag', '-a', tag, '-m', tag)
                self.tags[subject, version] = self.git('-C', self.clone, 'rev-parse', tag)
        self.registry = self.clone / '.harness/registry/contracts.tsv'
        self.registry.parent.mkdir()
        self.registry.write_text(''.join(f'{s} → {self.tags[s, "2"]}\n' for s in SUBJECTS))
        self.git('-C', self.clone, 'add', '.')
        (self.clone / 'work').write_text('implementation\n')
        self.git('-C', self.clone, 'commit', '-qam', 'implementation')
        self.sha = self.git('-C', self.clone, 'rev-parse', 'HEAD')
        self.previous = self.git('-C', self.clone, 'rev-parse', 'HEAD^')
        for repo in ('Complior-mob', 'Complior-back'):
            bare = base / 'remotes/a3ka' / (repo + '.git')
            self.git('init', '-q', '--bare', '-b', 'main', bare)
            self.git('-C', self.clone, 'push', '-q', bare, self.previous + ':refs/heads/main')
            self.git('-C', self.clone, 'push', '-q', bare, self.sha + ':refs/heads/old')
        self.info = {'subject': '225', 'version': '2', 'frozen': self.tags['225', '2'],
                     'phase': 'implementation', 'object': self.sha,
                     'obligations': ['criteria/a', 'criteria/b']}
        self.rows = []
        self.save()
        self.branch = 'work/new'
        self.slug = 'a3ka/Complior-mob'
        self.title = 'same subject; title is not identity'
        self.body = None
        self.no_file = False
        self.extra_argv = []

    def git(self, *args):
        return run([GIT, '-c', 'commit.gpgsign=false', *args], self.path, self.env, True).stdout.strip()

    def write_profile(self):
        (self.clone / 'harness.project.json').write_text(json.dumps(self.profile))

    def save(self):
        (self.path / 'gh/prs.json').write_text(json.dumps(self.rows))

    def load(self):
        return json.loads((self.path / 'gh/prs.json').read_text())

    def body_for(self, info):
        return '<!-- publication-124: ' + json.dumps(info, sort_keys=True, separators=(',', ':')) + ' -->\nHuman obligations remain here.\n'

    def old(self, **changes):
        info = {**self.info, **changes}
        row = {'repo': self.slug, 'number': len(self.rows) + 1, 'state': 'open',
               'head': {'ref': 'old', 'sha': info['object']}, 'base': {'ref': 'main'},
               'html_url': f'https://github.com/{self.slug}/pull/{len(self.rows) + 1}',
               'body': self.body_for(info), 'title': self.title, 'comments': [], 'merged_at': None,
               'reviews': [{'object': info['object'], 'accept': True}]}
        self.rows.append(row)
        self.save()
        return row

    def refs(self):
        return {repo.name: self.git('--git-dir=' + str(repo), 'for-each-ref', '--format=%(refname) %(objectname)')
                for repo in sorted((self.path / 'remotes/a3ka').glob('*.git'))}

    def invocation(self, door, clone=None, branch=None):
        bodyfile = self.path / ((branch or self.branch).replace('/', '_') + '.body')
        bodyfile.write_text(self.body if self.body is not None else self.body_for(self.info))
        argv = [door, '--repo', clone or self.clone, '--branch', branch or self.branch,
                '--sha', self.sha, '--title', self.title]
        return (argv if self.no_file else argv + ['--body-file', bodyfile]) + self.extra_argv


def prepare(w, name):
    expected = {'rc': 0, 'reason': None, 'mode': 'create'}
    if name in ('repeat', 'reuse-object-drift'):
        row = w.old(object=w.previous if name.endswith('drift') else w.sha)
        w.branch = 'old'
        expected['mode'] = 'reuse'
    elif name.startswith('duplicate'):
        if name == 'duplicate-page-two':
            for i in range(101):
                w.old(phase='contract', subject='226')
        w.old()
        if name == 'duplicate-retitled':
            w.title = 'arbitrary renamed branch publication'
    elif name in ('separate-phase', 'separate-judgement'):
        w.old(phase='contract' if name == 'separate-phase' else 'judgement')
    elif name == 'separate-subject':
        # Same exact frozen object is intentionally not used for a different
        # subject: that would be nonconformant tag identity. Check the key by
        # giving the old PR the other valid subject and its own exact frozen.
        w.old(subject='226', frozen=w.tags['226', '2'])
    elif name == 'separate-frozen':
        w.old()
        w.info.update(version='1', frozen=w.tags['225', '1'])
    elif name == 'separate-repository':
        w.old()
        w.slug = 'a3ka/Complior-back'
        w.profile['git']['canonicalRemote'] = 'https://github.com/' + w.slug + '.git'
        w.write_profile()
        w.git('-C', w.clone, 'add', '.')
        w.git('-C', w.clone, 'commit', '-qm', 'other repository profile')
        w.sha = w.git('-C', w.clone, 'rev-parse', 'HEAD')
        w.info['object'] = w.sha
    elif name == 'closed-history':
        w.old()['state'] = 'closed'
        w.save()
    elif name.startswith('replacement'):
        row = w.old(object=w.previous)
        w.info['replaces'] = row['number']
        expected['mode'] = 'replace'
        if name == 'replacement-obligations':
            w.info['obligations'] = ['criteria/a']
        if name in ('replacement-comment-down', 'replacement-close-down'):
            (w.path / 'knob' / ('comment-down' if 'comment' in name else 'close-down')).touch()
        if name in ('replacement-resume', 'replacement-invalid'):
            row['state'] = 'closed'
            if name == 'replacement-resume':
                row['comments'].append(json.dumps({'publication124Replacement': {
                    'branch': w.branch, 'object': w.sha, 'obligations': w.info['obligations'],
                    'previousObject': w.previous}}, sort_keys=True))
            w.save()
    elif name == 'github-down':
        (w.path / 'knob/github-down').touch()
    elif name == 'github-list-down':
        (w.path / 'knob/api-down').touch()
    elif name == 'identity-missing':
        w.body = 'human text only\n'
    elif name == 'identity-no-file':
        w.no_file = True
    elif name == 'identity-newline':
        w.body = w.body_for({**w.info, 'obligations': ['criteria/a\n']})
    elif name == 'identity-duplicate-json':
        w.body = w.body_for(w.info).replace('"subject":"225"', '"subject":"226","subject":"225"')
    elif name == 'identity-misplaced':
        w.body = 'prefix text\n' + w.body_for(w.info)
    elif name == 'identity-malformed':
        w.body = w.body_for({**w.info, 'subject': '225.*'})
    elif name == 'identity-object':
        w.info['object'] = w.previous
    elif name == 'identity-frozen':
        w.info['frozen'] = w.sha
    elif name == 'identity-unknown-pr':
        w.old()['body'] = 'unclassified legacy PR\n'
        w.save()
    elif name == 'concurrent-clones':
        (w.path / 'knob/race').touch()
    elif name == 'canonical-json-equivalent':
        w.body = '<!-- publication-124: ' + json.dumps(dict(reversed(list(w.info.items()))), ensure_ascii=True) + ' -->\nEquivalent JSON whitespace and order.\n'
    elif name == 'future-local-tags':
        w.git('-C', w.clone, 'tag', '-a', 'frozen/contracts/225/999', '-m', 'future version')
        w.git('-C', w.clone, 'tag', '-a', 'frozen/contracts/999/1', '-m', 'foreign subject')
    elif name == 'revision-stale':
        w.info.update(version='1', frozen=w.tags['225', '1'])
    elif name in ('revision-old-open', 'revision-old-open-same-branch'):
        w.old(version='1', frozen=w.tags['225', '1'])
        if name.endswith('same-branch'):
            w.branch = 'old'
    elif name in ('revision-replacement', 'revision-replacement-resume'):
        row = w.old(version='1', frozen=w.tags['225', '1'], object=w.previous)
        w.info['replaces'] = row['number']
        expected['mode'] = 'replace'
        if name.endswith('resume'):
            row['state'] = 'closed'
            row['comments'].append(json.dumps({'publication124Replacement': {
                'branch': w.branch, 'object': w.sha, 'obligations': w.info['obligations'],
                'previousObject': w.previous}}, sort_keys=True))
            w.save()
    elif name == 'registry-diverged':
        w.registry.write_text(f'225 → {w.tags["225", "1"]}\n')
    elif name == 'registry-unreadable':
        w.registry.chmod(0)
    elif name == 'registry-missing':
        w.registry.unlink()
    elif name == 'registry-profile-path':
        target = w.clone / '.harness/alternate/contracts.tsv'
        target.parent.mkdir()
        target.write_bytes(w.registry.read_bytes())
        w.registry.write_text(f'225 → {w.tags["225", "1"]}\n')
        w.profile['workflowPaths']['registry'] = '.harness/alternate'
        w.write_profile()
        w.git('-C', w.clone, 'add', '.')
        w.git('-C', w.clone, 'commit', '-qm', 'profile-selected registry')
        w.sha = w.git('-C', w.clone, 'rev-parse', 'HEAD')
        w.info['object'] = w.sha
    elif name == 'revision-numeric-maximum':
        for version in ('10', '9'):
            tag = f'frozen/contracts/225/{version}'
            w.git('-C', w.clone, 'tag', '-a', tag, '-m', tag)
        current = w.git('-C', w.clone, 'rev-parse', 'frozen/contracts/225/10')
        w.registry.write_text(f'225 → {current}\n')
        w.info.update(version='10', frozen=current)
    elif name == 'foreign-local-tags':
        w.git('-C', w.clone, 'tag', '-a', 'frozen/contracts/999/999', '-m', 'foreign frozen')
    elif name in DEPENDENCY_CASES or name.startswith('transport-'):
        stage = DEPENDENCY_CASES[name][1] if name in DEPENDENCY_CASES else name.removeprefix('transport-')
        expected.update(rc=2, reason='PUBLICATION_IDENTITY_UNAVAILABLE', mode='refuse')
        if stage == 'g1':
            w.extra_argv = ['--title', w.title]
            expected.update(rc=1, reason='аргумент вне грамматики: повтор --title')
        elif stage == 'g2':
            w.branch = 'main'
            expected.update(rc=1, reason='ветка защищена: main')
        elif stage == 'g6':
            head = w.sha
            w.sha = w.previous
            expected.update(rc=1, reason=f'HEAD клона ≠ --sha: HEAD {head}, заявлено {w.sha}')
    elif name.startswith('priority-'):
        w.no_file = True
        expected.update(rc=2, reason='PUBLICATION_IDENTITY_UNAVAILABLE', mode='refuse')
        if name == 'priority-g1-no-identity':
            w.extra_argv = ['--title', w.title]
            expected.update(rc=1, reason='аргумент вне грамматики: повтор --title')
        elif name == 'priority-g2-no-identity':
            w.branch = 'main'
            expected.update(rc=1, reason='ветка защищена: main')
        elif name == 'priority-g6-no-identity':
            head = w.sha
            w.sha = w.previous
            expected.update(rc=1, reason=f'HEAD клона ≠ --sha: HEAD {head}, заявлено {w.sha}')
    if name in ('revision-stale', 'separate-frozen'):
        expected.update(rc=1, reason='PUBLICATION_REVISION_STALE', mode='refuse')
    elif name in ('revision-old-open', 'revision-old-open-same-branch'):
        expected.update(rc=1, reason='PUBLICATION_DUPLICATE', mode='refuse')
    elif name in ('registry-diverged', 'future-local-tags'):
        expected.update(rc=2, reason='PUBLICATION_REVISION_DIVERGED', mode='refuse')
    elif name in ('registry-unreadable', 'registry-missing'):
        expected.update(rc=2, reason='PUBLICATION_REGISTRY_UNAVAILABLE', mode='refuse')
    if name.startswith('duplicate') or name == 'reuse-object-drift':
        expected.update(rc=1, reason='PUBLICATION_DUPLICATE', mode='refuse')
    elif name == 'replacement-obligations':
        expected.update(rc=1, reason='PUBLICATION_REPLACEMENT_OBLIGATIONS', mode='refuse')
    elif name == 'replacement-invalid':
        expected.update(rc=1, reason='PUBLICATION_REPLACEMENT_INVALID', mode='refuse')
    elif name.startswith('github-') or name in ('replacement-comment-down', 'replacement-close-down'):
        expected.update(rc=2, reason='PUBLICATION_GITHUB_UNAVAILABLE', mode='refuse')
    elif name.startswith('identity-'):
        expected.update(rc=2, reason='PUBLICATION_IDENTITY_UNAVAILABLE', mode='refuse')
    return expected


def exercise(name, directory, door):
    w = World(directory)
    expected = prepare(w, name)
    before = copy.deepcopy(w.load())
    refs_before = w.refs()
    dependency_signature = None
    subject_env = w.env
    if name in DEPENDENCY_CASES:
        door, subject_env, dependency_signature = dependency_subject(
            door, directory / 'subject', DEPENDENCY_CASES[name][0], w.env)
    if name == 'concurrent-clones':
        w.git('clone', '-q', w.clone, w.path / 'second')
        jobs = []
        for clone, branch in ((w.clone, w.branch), (w.path / 'second', 'work/parallel')):
            argv = w.invocation(door, clone, branch)
            jobs.append(subprocess.Popen([str(x) for x in argv], cwd=w.path, env=w.env,
                                         stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True))
        results = []
        for job in jobs:
            out, err = job.communicate(timeout=60)
            results.append((job.returncode, out, err))
        rows = w.load()
        assert sorted(rc for rc, _, _ in results) == [0, 1], ('CONCURRENT_RC', results)
        assert sum(r['state'] == 'open' for r in rows) == 1, ('CONCURRENT_DUPLICATE', rows)
        loser = next(err for rc, _, err in results if rc == 1)
        assert loser == 'push_product ОТКАЗ: PUBLICATION_DUPLICATE\n', ('CONCURRENT_REASON', loser)
        return
    argv = w.invocation(door)
    # Shell is needed only for a production .sh; reference has a shebang.
    if str(door).endswith('.sh'):
        argv.insert(0, 'bash')
    p = run(argv, w.path, subject_env)
    dependency_traceback = (
        dependency_signature is not None and p.returncode == 1 and not p.stdout and
        'Traceback (most recent call last)' in p.stderr and
        p.stderr.splitlines()[-1] == dependency_signature)
    if (('Traceback (most recent call last)' in p.stderr and not dependency_traceback) or
            p.returncode in (97, 126, 127)):
        raise Unavailable('SUBJECT_RUNTIME: ' + p.stderr)
    rows = w.load()
    calls = [json.loads(s) for s in (w.path / 'log/publication').read_text().splitlines()] if (w.path / 'log/publication').exists() else []
    # Effects are judged even when return code already disagrees: a current
    # production duplicate must report the actual second create, not argv noise.
    effects = f'PR_BEFORE={len(before)} PR_AFTER={len(rows)} CREATE={sum(c[:2] == ["pr", "create"] for c in calls)}'
    if dependency_traceback:
        git_calls = w.path / 'log/calls'
        lines = git_calls.read_text().splitlines() if git_calls.exists() else []
        if (rows != before or w.refs() != refs_before or
                any(c[:2] == ['pr', 'create'] for c in calls) or
                any('push' in line.split('\t')[1:] for line in lines)):
            raise Unavailable('DEPENDENCY_FAILURE_WITH_UNEXPECTED_EFFECT')
        raise DependencyMismatch(('DEPENDENCY_BOUNDARY', dependency_signature,
                                  'expected', expected['rc'], expected['reason']))
    assert p.returncode == expected['rc'], ('RC', p.returncode, expected['rc'], effects, p.stderr)
    if expected['mode'] == 'refuse':
        prefix = 'NEEDS_ENV' if expected['rc'] == 2 else 'ОТКАЗ'
        assert p.stdout == '' and p.stderr == f'push_product {prefix}: {expected["reason"]}\n', ('REASON', p.stdout, p.stderr)
        assert not any(c[:2] == ['pr', 'create'] for c in calls), ('CREATE_BEFORE_REFUSAL', effects)
        if name.startswith(('priority-', 'transport-')) or name in DEPENDENCY_CASES:
            git_calls = w.path / 'log/calls'
            lines = git_calls.read_text().splitlines() if git_calls.exists() else []
            assert not any('push' in line.split('\t')[1:] for line in lines), 'PUSH_BEFORE_REFUSAL'
        # Comment-success/close-failure legitimately appends history, never
        # closes or changes bodies/OBJECT/reviews. All other refusals are pure.
        if name == 'replacement-close-down':
            assert rows[0]['comments'] and rows[0]['state'] == 'open'
            rows[0]['comments'] = before[0]['comments']
        assert rows == before, ('PR_CHANGED_ON_REFUSAL', rows)
        assert w.refs() == refs_before, 'REF_CHANGED_ON_REFUSAL'
        return
    if expected['mode'] == 'reuse':
        assert rows == before and w.refs() == refs_before, 'REUSE_MUTATION'
        number, how = before[0]['number'], 'существует'
        assert not any(c[:2] == ['pr', 'create'] for c in calls), 'REUSE_CREATE'
    else:
        assert len(rows) == len(before) + 1, ('CREATE_COUNT', effects)
        number, how = rows[-1]['number'], 'создан'
        assert rows[-1]['body'] == (w.body if w.body is not None else w.body_for(w.info)), 'BODY_CHANGED'
        assert rows[-1].get('reviews', []) == [], 'ACCEPT_TRANSFERRED'
        assert rows[-1]['head']['sha'] == w.sha, 'WRONG_OBJECT'
        if expected['mode'] == 'replace':
            old = rows[0]
            assert old['state'] == 'closed' and old['comments'], 'REPLACEMENT_HISTORY'
            assert old['body'] == before[0]['body'] and old['reviews'] == before[0]['reviews'], 'OLD_EVIDENCE_CHANGED'
            if name not in ('replacement-resume', 'revision-replacement-resume'):
                close = next(i for i, c in enumerate(calls) if c[:2] == ['pr', 'close'])
                create = next(i for i, c in enumerate(calls) if c[:2] == ['pr', 'create'])
                assert close < create, 'SECOND_OPEN_BEFORE_CLOSE'
        else:
            assert rows[:-1] == before, 'UNRELATED_HISTORY_CHANGED'
        wanted = dict(refs_before)
        bare = w.slug.split('/')[1] + '.git'
        refs = dict(line.split(' ', 1) for line in wanted[bare].splitlines())
        refs['refs/heads/' + w.branch] = w.sha
        wanted[bare] = '\n'.join(k + ' ' + v for k, v in sorted(refs.items()))
        assert w.refs() == wanted, 'UNEXPECTED_REF_SET'
    assert p.stdout == f'push_product ОК: {w.slug} {w.branch} {w.sha} PR https://github.com/{w.slug}/pull/{number} {how}\n', ('STDOUT', p.stdout)


def main():
    parser = argparse.ArgumentParser()
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument('--repo', type=Path, default=ROOT)
    modes.add_argument('--model', action='store_true')
    modes.add_argument('--stabs', action='store_true')
    modes.add_argument('--baseline-model', action='store_true')
    modes.add_argument('--catalog', action='store_true')
    modes.add_argument('--sintaksis', action='store_true')
    modes.add_argument('--environment-checks', action='store_true')
    parser.add_argument('--cell', choices=CASES)
    args = parser.parse_args()
    if args.catalog:
        for name in CASES:
            print('CELL', name)
        for name, (_, _, cell) in build.MUTATIONS.items():
            assert cell in CASES
            print('LINK', name, cell)
        print(f'KLETKI={len(CASES)} STABY={len(build.MUTATIONS)} SVYAZI={len(build.MUTATIONS)}')
        return 0
    try:
        import jsonschema
    except ImportError as exc:
        raise Unavailable('ORACLE_IDENTITY_ENVIRONMENT: ' + str(exc)) from exc
    try:
        jsonschema.Draft202012Validator.check_schema(json.loads((HERE / 'publication.schema.json').read_text()))
    except (OSError, ValueError, jsonschema.SchemaError) as exc:
        raise Unavailable('ORACLE_IDENTITY_ENVIRONMENT: ' + str(exc)) from exc
    if args.sintaksis:
        for path in (HERE / 'probe.py', HERE / 'build.py', HERE / 'reference.py',
                     HERE / 'gh_publication.py', HERE / 'legacy.py', HERE / 'measure.py'):
            ast.parse(path.read_text(), filename=str(path))
        import jsonschema
        jsonschema.Draft202012Validator.check_schema(json.loads((HERE / 'publication.schema.json').read_text()))
        print('SINTAKSIS=0 JSON_SCHEMA=0')
        return 0
    started = time.monotonic()
    red = 0
    with tempfile.TemporaryDirectory(prefix='p124-v3-', dir=os.environ.get('TMPDIR')) as tmp:
        tmp = Path(tmp)
        if args.environment_checks:
            isolated = tmp / 'import-only'
            isolated.mkdir()
            shutil.copyfile(HERE / 'reference.py', isolated / 'reference.py')
            shutil.copyfile(HERE / 'build.py', isolated / 'build.py')
            p = run([sys.executable, '-S', '-c', 'import build; print("IMPORT_SAFE")'],
                    isolated, os.environ)
            if (p.returncode, p.stdout, p.stderr) != (0, 'IMPORT_SAFE\n', ''):
                raise Unavailable('MODULE_IMPORT_UNSAFE: ' + p.stderr)
            p = run([sys.executable, '-S', '-B', HERE / 'probe.py', '--model'],
                    ROOT, os.environ)
            if (p.returncode != 2 or p.stdout or
                    not p.stderr.startswith('NOT_IMPLEMENTED: ORACLE_IDENTITY_ENVIRONMENT:')):
                raise Unavailable('ORACLE_FAILURE_NOT_DEMARCATED')
            candidate = build.build(tmp / 'crash')
            source = candidate.parent / 'reference.py'
            source.write_text(build.replace_once(source.read_text(),
                'p = preflight(transport, argv)  # @preflight',
                'raise RuntimeError("unrelated subject crash")'))
            try:
                exercise('schema-missing-after', tmp / 'crash-world', candidate)
            except Unavailable as exc:
                if not str(exc).startswith('SUBJECT_RUNTIME:'):
                    raise
            else:
                raise Unavailable('GENERAL_CRASH_ACCEPTED_AS_MUTATION')
            # Execute a broken injector in an isolated oracle process.
            copied = tmp / 'injection'
            shutil.copytree(HERE, copied)
            source = copied / 'probe.py'
            source.write_text(build.replace_once(source.read_text(), '        schema.' + 'unlink()',
                                                '        schema.touch()'))
            p = run([sys.executable, '-B', source, '--repo', ROOT, '--cell', 'schema-missing-after'],
                    ROOT, os.environ)
            if (p.returncode != 2 or p.stdout or
                    'DEPENDENCY_INJECTION_UNCONFIRMED' not in p.stderr):
                raise Unavailable('BROKEN_INJECTION_ACCEPTED_AS_MUTATION')
            print('IMPORT_SAFE=0 ORACLE_UNAVAILABLE=2 GENERAL_CRASH=2 BROKEN_INJECTION=2')
            return 0
        model = build.build(tmp / 'honest') if args.model or args.stabs or args.baseline_model else None
        if args.baseline_model:
            snapshot = run([GIT, '-C', ROOT, 'show',
                            'd47de4221e5ea98ac22e7fc4d5e53b227ecaf305:' +
                            str(HERE.relative_to(ROOT) / 'reference.py')], ROOT, os.environ, True)
            (model.parent / 'reference.py').write_text(snapshot.stdout)
        cells = (args.cell,) if args.cell else CASES
        for index, name in enumerate(cells):
            directory = tmp / f'control-{index}'
            try:
                exercise(name, directory, model or args.repo.resolve() / 'scripts/push_product.sh')
                print('CELL', name, 'OK', flush=True)
            except AssertionError as exc:
                red += 1
                print('CELL', name, 'KRASNAYA', str(exc), flush=True)
        if args.stabs:
            if red:
                print('NOT_IMPLEMENTED: HONEST_CONTROL')
                return 2
            alive = 0
            for name, (_, _, cell) in build.MUTATIONS.items():
                mutant = build.build(tmp / ('model-' + name), name)
                for neighbor in build.GREEN_NEIGHBORS.get(name, ()):
                    try:
                        exercise(neighbor, tmp / ('neighbor-' + name + '-' + neighbor), mutant)
                    except AssertionError as exc:
                        raise Unavailable('MUTANT_HONEST_NEIGHBOR: ' + str(exc)) from exc
                    print('NEIGHBOR', name, neighbor, 'OK neighbour=True', flush=True)
                for index, witness in enumerate((cell, *build.MUTATION_WITNESSES.get(name, ()))):
                    label = 'LINK' if index == 0 else 'WITNESS'
                    try:
                        exercise(witness, tmp / ('mutant-' + name + '-' + witness), mutant)
                        alive += 1
                        print(label, name, witness, 'STAB_ZHIV', flush=True)
                    except AssertionError as exc:
                        if name in build.DEPENDENCY_MUTATIONS and not isinstance(exc, DependencyMismatch):
                            raise Unavailable('MUTATION_FAILURE_NOT_DEPENDENCY: ' + str(exc)) from exc
                        print(label, name, witness, 'POIMAN', str(exc), flush=True)
            print(f'STABY={len(build.MUTATIONS)} ZHIVYH={alive} SEK={time.monotonic() - started:.2f}')
            return int(bool(alive))
    print(f'KLETKI={len(cells)} KRASNYE={red} SEK={time.monotonic() - started:.2f}')
    return int(bool(red))


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (Unavailable, RuntimeError, subprocess.SubprocessError, OSError) as exc:
        print('NOT_IMPLEMENTED:', exc, file=sys.stderr)
        sys.exit(2)
