#!/usr/bin/env python3
"""Executable v3 design, fixture-only. Existing door remains the transport subject.

The schema is the single grammar source. No case names, expected states or test
knobs are read here. Git and gh are public seams, not a fixture state API.
"""
import fcntl
import hashlib
import json
from pathlib import Path
import subprocess
import re
import sys

HERE = Path(__file__).resolve().parent
PREFIX = '<!-- publication-124: '
SUFFIX = ' -->'
ROOT_LINE = 'ROOT="$(cd -- "$(dirname -- "${BASH_SOURCE[0]}")/.." && pwd -P)" \\\n  || die2 "корень двери не резолвится: $(dirname -- "${BASH_SOURCE[0]}")/.."'


class Refusal(Exception):
    def __init__(self, reason, rc=1):
        self.reason, self.rc = reason, rc


def command(args, input=None):
    return subprocess.run([str(x) for x in args], input=input, capture_output=True, text=True, timeout=30)


def gh(*args):
    p = command(['gh', *args])
    if p.returncode:
        raise Refusal('PUBLICATION_GITHUB_UNAVAILABLE', 2)
    return p.stdout


def unique(pairs):
    obj = {}
    for key, value in pairs:
        if key in obj:
            raise ValueError('duplicate JSON key')
        obj[key] = value
    return obj


def load_identity_validator():
    # This boundary is reached only after the canonical transport preflight.
    import jsonschema  # @validator-import
    schema = json.loads((HERE / 'publication.schema.json').read_text())  # @schema-load
    try:
        jsonschema.Draft202012Validator.check_schema(schema)
    except jsonschema.SchemaError as exc:
        raise ValueError('invalid publication schema') from exc
    return jsonschema.Draft202012Validator(schema)


def identity(body, validator):
    lines = body.splitlines()
    if not lines or not lines[0].startswith(PREFIX) or not lines[0].endswith(SUFFIX):
        raise Refusal('PUBLICATION_IDENTITY_UNAVAILABLE', 2)
    if sum(line.startswith(PREFIX) for line in lines) != 1:
        raise Refusal('PUBLICATION_IDENTITY_UNAVAILABLE', 2)
    try:
        obj = json.loads(lines[0][len(PREFIX):-len(SUFFIX)], object_pairs_hook=unique)
    except ValueError:
        raise Refusal('PUBLICATION_IDENTITY_UNAVAILABLE', 2) from None
    if not validator.is_valid(obj):  # @schema-validation
        raise Refusal('PUBLICATION_IDENTITY_UNAVAILABLE', 2)
    return obj


def key(slug, info):
    return (slug.lower(), info['subject'], info['frozen'], info['phase'])  # @key


def scope(slug, info):
    value = key(slug, info)
    return value[:2] + value[3:]


def current(repo, info, resolved):
    # Same profile registry as project_paths_resolve (station: registry/,
    # product: workflowPaths.registry); same numeric vmax as done/replace_line.
    try:
        registry = (Path(repo) / resolved['workflowPaths']['registry']['value'] /
                    'contracts.tsv').resolve()
        registry.relative_to(Path(repo).resolve())
        lines = registry.read_text().splitlines()
    except (OSError, ValueError, KeyError, TypeError):
        raise Refusal('PUBLICATION_REGISTRY_UNAVAILABLE', 2)  # @registry-read
    entries = [line for line in lines if line.startswith(info['subject'] + ' ')]
    if len(entries) != 1 or not re.fullmatch(r'[0-9]{3} → [0-9a-f]{40}', entries[0]):
        raise Refusal('PUBLICATION_REGISTRY_UNAVAILABLE', 2)
    registered = entries[0].split(' → ')[1]
    prefix = f"refs/tags/frozen/contracts/{info['subject']}/"
    refs = command(['git', '-C', repo, 'for-each-ref', '--format=%(refname)', prefix])
    versions = [int(ref[len(prefix):]) for ref in refs.stdout.splitlines()
                if ref.startswith(prefix) and re.fullmatch(r'[0-9]+', ref[len(prefix):])]
    if refs.returncode or not versions or max(versions) < 1:
        raise Refusal('PUBLICATION_REVISION_DIVERGED', 2)
    version = str(max(versions))  # @vmax
    actual = command(['git', '-C', repo, 'rev-parse', '--verify', prefix + version])
    kind = command(['git', '-C', repo, 'cat-file', '-t', prefix + version])
    if (actual.returncode or kind.returncode or kind.stdout.strip() != 'tag' or
            registered != actual.stdout.strip()):  # @registry-vmax
        raise Refusal('PUBLICATION_REVISION_DIVERGED', 2)
    if info['frozen'] != registered or info['version'] != version:  # @current
        raise Refusal('PUBLICATION_REVISION_STALE')


def pinned(repo, info, sha):
    tag = f"refs/tags/frozen/contracts/{info['subject']}/{info['version']}"
    actual = command(['git', '-C', repo, 'rev-parse', '--verify', tag])
    kind = command(['git', '-C', repo, 'cat-file', '-t', info['frozen']])
    ancestry = command(['git', '-C', repo, 'merge-base', '--is-ancestor', info['frozen'] + '^{commit}', sha])
    if (actual.returncode or actual.stdout.strip() != info['frozen'] or
            kind.returncode or kind.stdout.strip() != 'tag' or ancestry.returncode or
            info['object'] != sha):  # @pin
        raise Refusal('PUBLICATION_IDENTITY_UNAVAILABLE', 2)


def preflight(transport, argv):
    # Execute the pinned transport's actual г1–г6, without г7/г8 effects.
    prefix, marker, _ = transport.read_text().partition('# ── г7 push:')
    if not marker:
        raise RuntimeError('NOT_IMPLEMENTED: TRANSPORT_PREFLIGHT_BOUNDARY')
    prefix = prefix.replace(ROOT_LINE, 'ROOT=' + repr(str(transport.resolve().parents[1])))
    return command(['bash', '-s', '--', *argv], input=prefix + '\nexit 0\n')


def main(transport, argv):
    try:
        p = preflight(transport, argv)  # @preflight
        if p.returncode:
            sys.stdout.write(p.stdout)
            sys.stderr.write(p.stderr)
            return p.returncode
        validator = load_identity_validator()  # @dependency-boundary
        args = dict(zip(argv[::2], argv[1::2]))
        repo, branch, sha = args['--repo'], args['--branch'], args['--sha']
        body = Path(args['--body-file']).read_text() if '--body-file' in args else ''
        info = identity(body, validator)
        pinned(repo, info, sha)
        # Same resolver and canonical HTTPS representation as the product door.
        resolved = command(['env', f'HARNESS_PROJECT_LAYER_ROOT={repo}', 'bash',
                            str(transport.parent / 'profile_resolver.sh'), '--repo', repo])
        if resolved.returncode:
            raise Refusal('PUBLICATION_IDENTITY_UNAVAILABLE', 2)
        resolved = json.loads(resolved.stdout)
        canonical = resolved['git']['value']['canonicalRemote']
        if not canonical.startswith('https://github.com/') or not canonical.endswith('.git'):
            raise Refusal('PUBLICATION_IDENTITY_UNAVAILABLE', 2)
        slug = canonical[len('https://github.com/'):-4]
        # One inode per canonical repository, not per clone, branch or TMPDIR.
        locks = Path.home() / '.local/state/dev-harness/publication-124'
        locks.mkdir(parents=True, exist_ok=True)
        lockpath = locks / (hashlib.sha256(slug.lower().encode()).hexdigest() + '.lock')
        with lockpath.open('a') as lock:
            fcntl.flock(lock, fcntl.LOCK_EX)  # @lock
            current(repo, info, resolved)
            # --paginate emits adjacent arrays; --slurp produces one JSON value.
            pages = json.loads(gh('api', '--paginate', '--slurp',
                                  f'repos/{slug}/pulls?state=open&per_page=100'))
            rows = [row for page in pages for row in page]
            matches = []
            for row in rows:
                old = identity(row['body'], validator)
                if scope(slug, old) == scope(slug, info):  # @match
                    matches.append((row, old))
            if len(matches) > 1:
                raise Refusal('PUBLICATION_DUPLICATE')
            if matches:
                row, old = matches[0]
                same = row['head']['ref'] == branch
                if same and old['object'] == sha and key(slug, old) == key(slug, info):  # @reuse
                    print(f"push_product ОК: {slug} {branch} {sha} PR {row['html_url']} существует")
                    return 0
                if info.get('replaces') != row['number']:  # @duplicate
                    raise Refusal('PUBLICATION_DUPLICATE')
                if not set(old['obligations']).issubset(info['obligations']):  # @obligations
                    raise Refusal('PUBLICATION_REPLACEMENT_OBLIGATIONS')
                # Preserve the old body, old OBJECT and its reviews. Comment is
                # append-only history; close happens before any new create.
                note = json.dumps({'publication124Replacement': {'branch': branch,
                                   'object': sha, 'obligations': info['obligations'],
                                   'previousObject': old['object']}}, sort_keys=True)
                gh('pr', 'comment', str(row['number']), '--repo', slug, '--body', note)  # @history
                gh('pr', 'close', str(row['number']), '--repo', slug)  # @close
            elif 'replaces' in info:
                # A failed create after a successful close may be resumed only
                # from the matching durable transition, never arbitrary closed PR.
                row = json.loads(gh('api', f"repos/{slug}/pulls/{info['replaces']}"))
                old = identity(row['body'], validator)
                comments = json.loads(gh('api', '--paginate', '--slurp',
                                        f"repos/{slug}/issues/{info['replaces']}/comments?per_page=100"))
                notes = [c['body'] for page in comments for c in page]
                wanted = json.dumps({'publication124Replacement': {'branch': branch,
                                    'object': sha, 'obligations': info['obligations'],
                                    'previousObject': old['object']}}, sort_keys=True)
                if (row['state'] != 'closed' or row.get('merged_at') or
                        scope(slug, old) != scope(slug, info) or wanted not in notes or
                        not set(old['obligations']).issubset(info['obligations'])):
                    raise Refusal('PUBLICATION_REPLACEMENT_INVALID')
            # Keep the transaction through the actual list/create of the door.
            p = command(['bash', transport, *argv])
            sys.stdout.write(p.stdout)
            sys.stderr.write(p.stderr)
            return p.returncode
    except Refusal as exc:
        prefix = 'NEEDS_ENV' if exc.rc == 2 else 'ОТКАЗ'
        print(f'push_product {prefix}: {exc.reason}', file=sys.stderr)
        return exc.rc
    except (ImportError, OSError, ValueError, KeyError, TypeError, subprocess.TimeoutExpired):  # @dependency-failure
        print('push_product NEEDS_ENV: PUBLICATION_IDENTITY_UNAVAILABLE', file=sys.stderr)
        return 2


if __name__ == '__main__':
    sys.exit(main(Path(sys.argv[1]), sys.argv[2:]))
