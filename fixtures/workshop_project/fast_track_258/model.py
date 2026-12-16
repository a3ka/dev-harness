#!/usr/bin/env python3
"""Honest fixture-only reference at the two public CLI seams; never installed."""
import argparse
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import jsonschema
from test_requirement import required_test

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
SCHEMA = json.loads((HERE / 'fast_track.schema.json').read_text())
MUTATION = os.environ.get('FAST258_MUTATION', '')  # fixture model only


class Refusal(Exception):
    def __init__(self, rc, reason):
        self.rc, self.reason = rc, reason


def run(argv, cwd=None):
    env = {k: v for k, v in os.environ.items() if not k.startswith('GIT_')}
    env.update(GIT_CONFIG_GLOBAL='/dev/null', GIT_CONFIG_SYSTEM='/dev/null')
    return subprocess.run(list(map(str, argv)), cwd=cwd, env=env, capture_output=True)


def git(repo, *args):
    p = run(['git', '-C', repo, *args])
    if p.returncode:
        raise Refusal(2, 'NOT_DETERMINED: git')
    return p.stdout


def unique(pairs):
    out = dict(pairs)
    if len(out) != len(pairs):
        raise ValueError('duplicate key')
    return out


def document(raw):
    return json.loads(raw, object_pairs_hook=unique)


def resolve(repo, ref, place):
    p = run(['git', '-C', repo, 'rev-parse', '--verify', '--end-of-options', ref + '^{commit}'])
    if p.returncode:
        raise Refusal(2, 'NOT_DETERMINED: refs.' + place)
    return p.stdout.decode().strip()


def profile(repo, sha, place):
    entry = git(repo, 'ls-tree', '-z', sha, '--', 'harness.project.json')
    try:
        if not entry.startswith(b'100644 blob ') and not entry.startswith(b'100755 blob '):
            raise ValueError('not regular')
        data = document(git(repo, 'show', sha + ':harness.project.json'))
        if MUTATION == 'empty-policy' and data.get('protectedPaths') == []:
            return []
        jsonschema.validate(data, SCHEMA)
        return data['protectedPaths']
    except (ValueError, KeyError, TypeError, jsonschema.ValidationError):
        raise Refusal(2, 'NOT_DETERMINED: profile.' + place)


def scope(repo, base, head):
    if MUTATION == 'always-green':
        return
    b, h = resolve(repo, base, 'base'), resolve(repo, head, 'head')
    if run(['git', '-C', repo, 'merge-base', '--is-ancestor', b, h]).returncode:
        raise Refusal(2, 'NOT_DETERMINED: refs.base')
    patterns = profile(repo, b, 'base') + profile(repo, h, 'head')
    patterns += ['AGENTS.md', 'ROADMAP.md', 'roles/**', 'harness.project.json']
    changed = git(repo, 'diff', '--name-only', '--no-renames', '-z', b, h, '--').split(b'\0')[:-1]
    for raw in changed:
        try:
            name = raw.decode('utf-8')
        except UnicodeDecodeError:
            raise Refusal(2, 'NOT_DETERMINED: diff')
        if MUTATION == 'ignore-space' and ' ' in name:
            continue
        if MUTATION == 'ignore-leading-dash' and name.startswith('-'):
            continue
        if MUTATION == 'ignore-deletion' and not git(repo, 'ls-tree', '-z', h, '--', name):
            continue
        if MUTATION == 'ignore-rename-source' and not git(repo, 'ls-tree', '-z', h, '--', name):
            continue
        if not re.fullmatch(r'[\w .@+/-]+', name) or any(x in ('', '.', '..') for x in name.split('/')):
            raise Refusal(2, 'NOT_DETERMINED: diff')
        for pattern in patterns:
            hit = git(repo, 'diff', '--name-only', '--no-renames', '-z', b, h, '--', ':(top,glob)' + pattern).split(b'\0')
            if raw in hit:
                raise Refusal(1, 'PROTECTED_PATH: ' + json.dumps(name, ensure_ascii=False))
        for sha in (b, h):
            mode = git(repo, 'ls-tree', '-z', sha, '--', name).split(b' ', 1)[0]
            if mode in (b'120000', b'160000'):
                raise Refusal(2, 'NOT_DETERMINED: ' + json.dumps(name, ensure_ascii=False))


def api(url):
    p = run(['curl', '-fsS', '--max-time', '20', '-H', 'Accept: application/vnd.github+json', url])
    if p.returncode:
        raise Refusal(1, 'FAST_TRACK_PR')
    try:
        return document(p.stdout)
    except (ValueError, TypeError):
        raise Refusal(1, 'FAST_TRACK_PR')


def physical_lines(text):
    """И1: только LF/CRLF, остальные Unicode/control символы — данные."""
    return text.replace('\r\n', '\n').removesuffix('\n').split('\n') if text else []


def card_class(text):
    lines = physical_lines(text)
    declarations = [x for x in lines if x.startswith('КЛАСС РИСКА:')]
    preamble, opening, quoted = [], None, False
    for line in lines:
        if line.startswith('## '):
            break
        if opening is not None:
            if re.fullmatch(r' {0,3}' + re.escape(opening[0]) + '{' + str(len(opening)) + r',}[ \t]*', line):
                opening = None
            continue
        if re.match(r'^ {0,3}>', line):
            quoted = True
            continue
        marker = re.match(r'^ {0,3}(`{3,}|~{3,})(.*)$', line)
        if marker and marker[1][0] == '`' and '`' in marker[2]:
            marker = None  # CommonMark §4.5: это абзац, не fence.
        if quoted:
            if not line.strip() or marker or re.match(r'^ {0,3}#{1,6}(?:[ \t]|$)', line):
                quoted = False
            else:
                continue  # CommonMark §5.1: lazy continuation цитаты.
        if marker:
            opening = marker[1]
        else:
            preamble.append(line)
    if MUTATION == 'free-text-class' and 'КЛАСС РИСКА: быстрый' in text:
        return True
    if 'КЛАСС РИСКА: быстрый' not in preamble:
        return False
    if declarations != ['КЛАСС РИСКА: быстрый']:
        raise Refusal(1, 'FAST_TRACK_CLASS')
    return True


def done(repo, target, reason):
    h = resolve(repo, 'HEAD', 'head')
    try:
        text = git(repo, 'show', h + ':' + target).decode()
    except (Refusal, UnicodeDecodeError):
        raise Refusal(1, 'FAST_TRACK_CARD')
    if git(repo, 'hash-object', '--', target).decode().strip() != git(repo, 'rev-parse', h + ':' + target).decode().strip():
        raise Refusal(1, 'FAST_TRACK_CARD')
    if not card_class(text):
        # The reference delegates the full legacy route to the real historical door.
        p = run(['bash', ROOT / 'scripts/done_contract.sh', target, reason, repo])
        sys.stdout.buffer.write(p.stdout)
        sys.stderr.buffer.write(p.stderr)
        raise Refusal(p.returncode, '')
    lines = physical_lines(text)
    meta = physical_lines(text.split('\n## ', 1)[0])
    if not 15 <= len(lines) <= 30 or not reason.strip():
        raise Refusal(1, 'FAST_TRACK_CARD')
    for field in ('ЦЕЛЬ', 'КОД', 'ТЕСТ', 'SCOPE'):
        values = [x[len(field) + 2:] for x in meta if x.startswith(field + ': ')]
        if len(values) != 1 or not values[0].strip():
            raise Refusal(1, 'FAST_TRACK_CARD')
        if field == 'ТЕСТ' and not re.fullmatch(r'(integration|e2e) .+', values[0]):
            raise Refusal(1, 'FAST_TRACK_CARD')
    n = re.fullmatch(r'([0-9]{3})-[^/]+\.md', Path(target).name)
    if not n:
        raise Refusal(1, 'FAST_TRACK_CARD')
    tag = 'done/contracts/' + n[1] + '/1'
    if run(['git', '-C', repo, 'rev-parse', '--verify', 'refs/tags/' + tag]).returncode == 0:
        raise Refusal(1, 'FAST_TRACK_TAG_EXISTS')
    p = document(git(repo, 'show', h + ':harness.project.json'))
    remote = p['git']['canonicalRemote']
    m = re.fullmatch(r'https://github\.com/([\w.-]+/[\w.-]+?)(?:\.git)?', remote)
    if not m:
        raise Refusal(1, 'FAST_TRACK_PR')
    name = m[1]
    prefix = 'https://api.github.com/repos/' + name
    prs = api(prefix + '/commits/' + h + '/pulls')
    if not isinstance(prs, list):
        raise Refusal(1, 'FAST_TRACK_PR')
    def eligible(pr, detailed=False):
        merged = pr.get('merged') is True if detailed else bool(pr.get('merged_at'))
        return (merged and pr.get('head', {}).get('sha') == h
                and pr.get('base', {}).get('ref') == 'main'
                and all(pr.get(side, {}).get('repo', {}).get('full_name') == name for side in ('base', 'head')))
    prs = [x for x in prs if isinstance(x, dict) and eligible(x)]
    if len(prs) != 1:
        raise Refusal(1, 'FAST_TRACK_PR')
    pr = prs[0]
    fresh = api(prefix + '/pulls/' + str(pr['number']))
    if not eligible(fresh, detailed=True) or fresh['number'] != pr['number'] or fresh['base']['sha'] != pr['base']['sha']:
        raise Refusal(1, 'FAST_TRACK_PR')
    b = fresh['base']['sha']
    try:
        scope(repo, b, h)
    except Refusal as error:
        if error.rc == 2:
            raise
        raise Refusal(1, 'FAST_TRACK_SCOPE ' + error.reason)
    if run(['git', '-C', repo, 'merge-base', '--is-ancestor', h, 'refs/remotes/origin/main']).returncode:
        raise Refusal(1, 'FAST_TRACK_PR')
    checks = api(prefix + '/commits/' + h + '/check-runs?per_page=100')
    if not isinstance(checks, dict) or not checks.get('check_runs'):
        raise Refusal(1, 'FAST_TRACK_CI')
    required_test(repo, b, h, text, p, git, Refusal, MUTATION, api, prefix, checks)
    ci = run(['bash', ROOT / 'scripts/check_ci_gate.sh', repo, h])
    if ci.returncode:
        raise Refusal(1, 'FAST_TRACK_CI')
    checks = api(prefix + '/commits/' + h + '/check-runs?per_page=100')
    if not isinstance(checks, dict) or not checks.get('check_runs') or any(row.get('head_sha') != h for row in checks['check_runs']):
        raise Refusal(1, 'FAST_TRACK_CI')
    reviews = api(prefix + '/pulls/' + str(pr['number']) + '/reviews?per_page=100')
    try:
        if not isinstance(reviews, list) or len(reviews) >= 100:
            raise Refusal(2, 'NOT_DETERMINED: reviews')
        if len({x['id'] for x in reviews}) != len(reviews):
            raise ValueError('duplicate review')
        latest = {}
        for row in sorted(reviews, key=lambda x: x['id']):
            if type(row['id']) is not int or row['state'] not in ('APPROVED', 'CHANGES_REQUESTED', 'DISMISSED', 'COMMENTED', 'PENDING'):
                raise ValueError('invalid review')
            if row['state'] not in ('COMMENTED', 'PENDING'):
                latest[row['user']['login']] = row
        approved = any(x['state'] == 'APPROVED' and x['commit_id'] == h and user != pr['user']['login'] for user, x in latest.items())
        blocked = any(x['state'] == 'CHANGES_REQUESTED' for x in latest.values())
        if MUTATION == 'no-review':
            approved, blocked = True, False
        if MUTATION == 'stale-review':
            approved = any(x['state'] == 'APPROVED' for x in latest.values())
        if not approved or blocked:
            raise Refusal(1, 'FAST_TRACK_REVIEW')
    except (KeyError, TypeError, ValueError):
        raise Refusal(1, 'FAST_TRACK_REVIEW')
    result = run(['git', '-C', repo, '-c', 'user.name=Fixture', '-c', 'user.email=fixture@local', 'tag', '-a', tag, '-m', reason, h])
    if result.returncode:
        raise Refusal(1, 'FAST_TRACK_TAG')
    print('v1')


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('mode', choices=('scope', 'done'))
    parser.add_argument('--repo', required=True)
    parser.add_argument('--base')
    parser.add_argument('--head')
    parser.add_argument('--card')
    parser.add_argument('--reason', default='fixture closure')
    args = parser.parse_args()
    try:
        if args.mode == 'scope':
            scope(args.repo, args.base, args.head)
            print('FAST_TRACK_SCOPE 0')
        else:
            done(args.repo, args.card, args.reason)
        return 0
    except Refusal as error:
        if error.reason:
            print(error.reason, file=sys.stderr)
        return error.rc
    except (KeyError, TypeError, ValueError):
        print('NOT_DETERMINED: input', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main())
