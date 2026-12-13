#!/usr/bin/env python3
"""254/v3: static closure of candidate Node entry paths, never a live proof.

Dockerfile/.dockerignore are bytewise pinned to backend f7bd0cc8f17d.
Only that build grammar is interpreted; drift is NOT_IMPLEMENTED, not green.
YAML is read by PyYAML; short/long bind forms and command forms are equivalent.
"""
import argparse
import fnmatch
import json
import os
from pathlib import Path
import posixpath
import shlex
import shutil
import sys
import tempfile

import yaml

HERE = Path(__file__).resolve().parent
CANON = HERE / 'image_context'
ROLE = 'tests/tools/role-bootstrap.js'
BOOTSTRAP = 'server/infrastructure/deployment/bootstrap.js'
# Each mutant is observable on its own input; copied entry is its green neighbour.
MUTATIONS = {'wrong-source': 'MOUNT_SOURCE_MISMATCH', 'writable': 'MOUNT_NOT_READ_ONLY'}
CASES = ('image-closure', 'image-copied-neighbour', 'image-back-checkout')


def build_context(back):
    for name in ('Dockerfile', '.dockerignore'):
        if (back / name).read_bytes() != (CANON / name).read_bytes():
            raise ValueError('BUILD_CANON_CHANGED ' + name)
    # Not a Dockerfile validator: the complete bytes above select one known grammar.
    final = (back / 'Dockerfile').read_text().rsplit('\nFROM ', 1)[1]
    workdir = None
    copies = []
    default = None
    for line in final.splitlines():
        if line.startswith('WORKDIR '):
            workdir = shlex.split(line)[1]
        elif line.startswith('COPY ') and '--from=' not in line:
            args = [word for word in shlex.split(line)[1:] if not word.startswith('--')]
            for source in args[:-1]:
                destination = posixpath.normpath(posixpath.join(workdir, args[-1]))
                if args[-1].endswith('/'):
                    destination = posixpath.join(destination, posixpath.basename(source))
                copies.append((source, destination))
        elif line.startswith('CMD '):
            default = json.loads(line[4:])
    return workdir, copies, default


def included(relative):
    # These pinned patterns have no Docker/Git semantic ambiguity for entry files.
    allowed = False
    for line in (CANON / '.dockerignore').read_text().splitlines():
        if not line or line.startswith('#'):
            continue
        negate = line.startswith('!')
        pattern = line[1:] if negate else line
        if pattern == '*' or fnmatch.fnmatchcase(relative, pattern):
            allowed = negate
    return allowed


def argv(value):
    words = shlex.split(value) if isinstance(value, str) else value
    if not isinstance(words, list) or not words or not all(isinstance(x, str) for x in words):
        raise ValueError('COMMAND_GRAMMAR')
    # The candidate's backend services use Node exec-form entry files, not a shell.
    if words[0] != 'node' or len(words) < 2 or words[1].startswith('-'):
        raise ValueError('COMMAND_GRAMMAR')
    return words[1]


def mount(value):
    if isinstance(value, dict):
        return value.get('source', ''), value.get('target', ''), value.get('read_only') is True, value.get('type') == 'bind'
    parts = value.split(':')
    if len(parts) not in (2, 3):
        raise ValueError('MOUNT_GRAMMAR')
    return parts[0], parts[1], len(parts) == 3 and parts[2] == 'ro', True


def check(document, back, image='${IMAGE}'):
    workdir, copies, default = build_context(back)
    errors = []
    examined = 0
    for name, service in document['services'].items():
        if service.get('image') != image:
            continue
        examined += 1
        entry = argv(service.get('command') or default)
        if service.get('entrypoint'):
            raise ValueError('ENTRYPOINT_GRAMMAR')
        executable = posixpath.normpath(posixpath.join(service.get('working_dir', workdir), entry))
        mounts = []
        for value in service.get('volumes', []):
            source, target, readonly, bind = mount(value)
            target = posixpath.normpath(target)
            if executable == target or executable.startswith(target + '/'):
                mounts.append((len(target), source, target, readonly, bind))
        if mounts:
            _, source, target, readonly, bind = max(mounts)
            suffix = posixpath.relpath(executable, target)
            if not bind or not source.startswith('${BACK_CHECKOUT}/'):
                errors.append(name + ':MOUNT_SOURCE_MISMATCH')
                continue
            relative = source[len('${BACK_CHECKOUT}/'):]
            actual = (back / relative / suffix).resolve()
            expected = (back / posixpath.relpath(executable, workdir)).resolve()
            if actual != expected or not actual.is_relative_to(back.resolve()) or not actual.is_file():
                errors.append(name + ':MOUNT_SOURCE_MISMATCH')
            if not readonly:
                errors.append(name + ':MOUNT_NOT_READ_ONLY')
            continue
        copied = False
        for source, destination in copies:
            path = back / source
            if path.is_dir() and executable.startswith(destination + '/'):
                path = path / posixpath.relpath(executable, destination)
            elif executable != destination:
                continue
            if path.is_file() and included(path.relative_to(back).as_posix()):
                copied = True
        if not copied:
            errors.append(name + ':IMAGE_PATH_MISSING')
    if not examined:
        errors.append('NO_IMAGE_SERVICES')
    return errors


def honest(entry=ROLE):
    service = {'image': '${IMAGE}', 'command': ['node', entry]}
    if entry == ROLE:
        service['volumes'] = ['${BACK_CHECKOUT}/tests/tools:/app/tests/tools:ro']
    return {'services': {'entry': service}}


def selftest():
    failures = 0
    base = Path(os.environ.get('TMPDIR') or '/tmp/dev-harness-verify')
    with tempfile.TemporaryDirectory(prefix='closure254-', dir=base) as temp:
        back = Path(temp) / 'checkout with spaces'
        shutil.copytree(CANON, back)
        for relative in (ROLE, BOOTSTRAP, 'server/main.js'):
            path = back / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('// entry fixture\n')
        # Expectations are literals held before checking the subject documents.
        cases = [('mounted', honest(), []), ('copied-neighbour', honest(BOOTSTRAP), [])]
        missing = honest()
        del missing['services']['entry']['volumes']
        cases.append(('missing', missing, ['entry:IMAGE_PATH_MISSING']))
        long_form = honest()
        long_form['services']['entry']['command'] = 'node /app/' + ROLE
        long_form['services']['entry']['volumes'] = [
            {'type': 'bind', 'source': '${BACK_CHECKOUT}/tests/tools',
             'target': '/app/tests/tools', 'read_only': True}]
        cases.append(('equivalent-long-absolute', long_form, []))
        for name, document, expected in cases:
            actual = check(yaml.safe_load(yaml.safe_dump(document)), back)
            failures += actual != expected
            print('IMAGE_CELL', name, 'GREEN' if actual == expected else 'RED', ','.join(actual))
        for name, reason in MUTATIONS.items():
            document = honest()
            document['services']['entry']['volumes'] = [
                '${BACK_CHECKOUT}/server:/app/tests/tools:ro' if name == 'wrong-source'
                else '${BACK_CHECKOUT}/tests/tools:/app/tests/tools:rw']
            actual = check(document, back)
            neighbour = check(honest(BOOTSTRAP), back)
            caught = actual == ['entry:' + reason] and not neighbour
            failures += not caught
            print('IMAGE_STAB', name, 'NAMED_RED', caught, 'HONEST_NEIGHBOR', not neighbour, 'ERRORS', ','.join(actual))
    print('IMAGE_CLOSURE_FAILURES', failures)
    return int(bool(failures))


def judge(command, name, base):
    """Same pinned build world for model and real compose/adapter, no Docker."""
    from regressions import load_module, subject_paths
    with tempfile.TemporaryDirectory(prefix='image254-', dir=base) as temp:
        back = Path(temp) / 'back checkout'
        shutil.copytree(CANON, back)
        for relative in (ROLE, BOOTSTRAP, 'server/main.js'):
            path = back / relative
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_text('// entry fixture\n')
        entry = Path(command[-1])
        production = entry.name == 'stend-avto'
        if name == 'image-back-checkout':
            adapter = load_module(subject_paths(command)[1])
            deploy = {'project': 'closure254', 'buildDir': str(Path(temp) / 'build'),
                      'backCheckout': str(back), 'pgUser': 'u', 'pgDb': 'd', 'pgPassword': 'p',
                      'apiRoleName': 'narrow_api', 'apiRolePassword': 'fixture-api',
                      'emailEnvFile': str(Path(temp) / 'private-email.env')}
            values = adapter.compose_values(deploy, {'back': 'a' * 40, 'mob': 'b' * 40}, 'backend:closure')
            return [] if values.get('BACK_CHECKOUT') == str(back) else ['BACK_CHECKOUT_NOT_DELIVERED']
        document = (yaml.safe_load((entry.parents[3] / 'ops/server/stend/compose/docker-compose.candidate.yml').read_text())
                    if production else honest())
        if name == 'image-copied-neighbour':
            document = {'services': {key: value for key, value in document['services'].items()
                                     if key != 'role-bootstrap'}} if production else honest(BOOTSTRAP)
        return check(document, back)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--selftest', action='store_true')
    parser.add_argument('--compose', type=Path)
    parser.add_argument('--back-checkout', type=Path)
    args = parser.parse_args()
    if args.selftest:
        return selftest()
    if not args.compose or not args.back_checkout:
        parser.error('--compose and --back-checkout required')
    errors = check(yaml.safe_load(args.compose.read_text()), args.back_checkout)
    print('RED: ' + ','.join(errors) if errors else 'IMAGE_CLOSURE 0')
    return int(bool(errors))


if __name__ == '__main__':
    try:
        raise SystemExit(main())
    except (OSError, ValueError, KeyError, TypeError, yaml.YAMLError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        raise SystemExit(2)
