#!/usr/bin/env python3
"""254 adversary regressions at persistence and adapter external-command seams.

All external commands are intercepted; no Docker, browser or network is invoked.
Expectations and previous bytes are captured before invoking the subject.
"""
import hashlib
import importlib.util
import inspect
import json
from pathlib import Path
import subprocess
import tempfile
from unittest.mock import patch

HERE = Path(__file__).resolve().parent
WRITE_FAILURES = {
    'checkpoint-failed': ('checkpoint', False),
    'promote-preview-failed': ('preview', False),
    'promote-attempt-failed': ('attempt', False),
    'post-promote-preview-failed': ('preview', True),
    'post-promote-checkpoint-failed': ('checkpoint', True),
    'post-promote-attempt-failed': ('attempt', True),
}
CASES = tuple(WRITE_FAILURES) + (
    'publication-success', 'preview-write-failed', 'preview-write-success',
    'adapter-reload-failed', 'adapter-promote-success', 'candidate-identity',
    'candidate-repeat', 'candidate-discard', 'candidate-slot-collision',
    'station-ports-mismatch', 'station-ports-match',
    'published-slot-collision', 'published-slot-repeat')
# Mutation, distinguishing input, green neighbour, exact source edit.
ADAPTER_MUTATIONS = {
    'adapter-no-slot-check': ('published-slot-collision', 'published-slot-repeat',
                              '    check_published_slot(deploy, values)', '    pass'),
    'reload-no-rollback': ('adapter-reload-failed', 'adapter-promote-success',
                         '        temp.write_bytes(before)\n        os.replace(temp, upstream)', '        pass'),
    'fixed-candidate': ('candidate-identity', 'candidate-repeat',
                        "identity = hashlib.sha256((target['back'] + target['mob']).encode()).hexdigest()",
                        "identity = 'a' * 64"),
    'discard-active': ('candidate-discard', 'candidate-repeat',
                       "values = compose_values(deploy, target, deploy['image'])\n    subprocess.run",
                       "values = compose_values(deploy, {'back': 'a' * 40, 'mob': 'b' * 40}, deploy['image'])\n    subprocess.run"),
    'promote-no-publication': ('adapter-promote-success', 'candidate-repeat',
                             '    os.replace(temp, upstream)\n    try:', '    temp.unlink()\n    try:'),
    'promote-direct-write': ('adapter-promote-success', 'candidate-repeat',
                            '    os.replace(temp, upstream)\n    try:',
                            '    upstream.write_bytes(temp.read_bytes())\n    try:'),
    'colliding-slots': ('candidate-slot-collision', 'candidate-repeat',
                        '    slot = int(identity[:8], 16) % 20000',
                        '    slot = int(identity[:8], 16) % 10000'),
    'ignore-default-url-ports': ('station-ports-mismatch', 'station-ports-match',
                               "        port = parts.port or {'http': 80, 'https': 443}[parts.scheme]",
                               '        port = parts.port or document[port_key]'),
}


def load_module(path):
    spec = importlib.util.spec_from_file_location('subject254', path)
    module = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(module)
    return module


def subject_paths(command):
    entry = Path(command[-1])
    if entry.name == 'stend-avto':
        root = entry.parents[3]
        return root / 'ops/server/stend/stend_avto.py', root / 'ops/server/stend/adapter/stend_adapter.py'
    return entry, HERE / 'adapter_model.py'


def judge(command, name, base, adapter_path=None):
    # Import lazily to keep the shared World/CLI definition in one place.
    from probe import World
    runtime, adapter = subject_paths(command)
    with tempfile.TemporaryDirectory(prefix='regression254-', dir=base) as temp:
        folder = Path(temp)
        if name in WRITE_FAILURES or name == 'publication-success':
            world = World(folder)
            world.merge('back')
            paths = [folder / 'active.json', folder / 'state/preview.json',
                     folder / 'state/checkpoint.json', folder / 'upstream.caddy']
            paths[-1].write_bytes(b'# previous upstream\n')
            before = [path.read_bytes() for path in paths]
            if name in WRITE_FAILURES:
                field, delayed = WRITE_FAILURES[name]
                if delayed:
                    world.settings(block_after_promote=field)
                else:
                    (folder / ('state/' + field + '.tmp')).mkdir()
            result = world.invoke(command)
            errors = []
            if name == 'publication-success':
                if (result.returncode, result.stdout, result.stderr) != (0, 'BUILT\n', ''):
                    errors.append('PUBLICATION_SUCCESS_REASON')
                for path in paths[:3]:
                    value = json.loads(path.read_bytes())
                    if any(value.get(key) != sha for key, sha in world.target.items()):
                        errors.append('SUCCESS_PAIR_' + path.stem.upper())
                if paths[-1].read_bytes() == before[-1]:
                    errors.append('SUCCESS_UPSTREAM_UNCHANGED')
                return errors
            if (result.returncode, result.stdout, result.stderr) != (1, 'RED: PROMOTE_FAILED\n', ''):
                errors.append('WRITE_FAILURE_REASON')
            for path, previous in zip(paths, before):
                if path.read_bytes() != previous:
                    errors.append('PROMOTE_FAILED_CHANGED_' + path.stem.upper())
            operations = [event['operation'] for event in world.events()]
            if delayed and 'promote' not in operations:
                errors.append('POST_PROMOTE_NOT_REACHED')
            attempt_path = folder / 'state/attempt.json'
            # A blocked attempt writer cannot itself persist the failure receipt.
            if field != 'attempt':
                attempt = json.loads(attempt_path.read_text()) if attempt_path.exists() else {}
                if (attempt.get('rc'), attempt.get('reason')) != (1, 'PROMOTE_FAILED'):
                    errors.append('WRITE_FAILURE_ATTEMPT')
            if (folder / 'active-db').read_bytes() != b'old-database-stays':
                errors.append('PREVIOUS_DB_CHANGED')
            return errors
        if name.startswith('preview-write-'):
            module = load_module(runtime)
            path = folder / 'preview.json'
            previous = b'{"previous":"keep exact whitespace"}\n'
            path.write_bytes(previous)
            if name == 'preview-write-success':
                module.save(path, {'next': 'publication'})
                return [] if json.loads(path.read_bytes()) == {'next': 'publication'} else ['SAVE_SUCCESS']
            real_open = Path.open
            def interrupted_open(self, mode='r', *args, **kwargs):
                if self == path and any(flag in mode for flag in ('w', 'a', '+')):
                    with real_open(self, 'wb') as stream:
                        stream.write(b'{"partial":')
                    raise OSError('synthetic interrupted final-file write')
                return real_open(self, mode, *args, **kwargs)
            # Rename failure is the atomic writer's corresponding failure point.
            # Direct writers instead fail after truncation at the same FS boundary.
            with patch.object(Path, 'open', interrupted_open), patch.object(module.os, 'replace', side_effect=OSError('synthetic rename failure')):
                try:
                    module.save(path, {'next': 'publication'})
                except OSError:
                    pass
                else:
                    return ['WRITE_FAILURE_NOT_PROPAGATED']
            return [] if path.read_bytes() == previous else ['NONATOMIC_PREVIEW_WRITE']
        module = load_module(adapter_path or adapter)
        upstream = folder / 'upstream.caddy'
        before = b'# previous release\nreverse_proxy 127.0.0.1:10101\n'
        upstream.write_bytes(before)
        deploy = {'project': 'synthetic254', 'image': 'synthetic254', 'apiPort': 1234,
                  'previewPort': 1235, 'buildDir': str(folder / 'build'),
                  'upstreamFile': str(upstream), 'pgUser': 'u', 'pgDb': 'd',
                  'pgPassword': 'synthetic-only', 'apiEnv': {}}
        if name.startswith('published-slot-'):
            # Independent standard SHA256 calculation finds two conforming pairs;
            # never ask the subject to supply its own expected collision.
            seen = {}
            for index in range(1000):
                target = {'back': format(index, '040x'), 'mob': 'b' * 40}
                identity = hashlib.sha256((target['back'] + target['mob']).encode()).hexdigest()
                slot = int(identity[:8], 16) % 20000
                if slot in seen:
                    old_target, old_identity = seen[slot]
                    break
                seen[slot] = (target, identity)
            else:
                raise RuntimeError('FIXTURE_COLLISION_NOT_FOUND')
            if name == 'published-slot-repeat':
                target = old_target
            previous = ('# identity=' + old_identity + ' project=synthetic-active\n'
                        'reverse_proxy 127.0.0.1:10101\n').encode()
            upstream.write_bytes(previous)
            calls = []
            def stage_runner(argv, *args, **kwargs):
                calls.append(list(argv))
                return subprocess.CompletedProcess(argv, 0, '', '')
            refused = False
            with patch.object(module, 'run', stage_runner):
                try:
                    module.stage(deploy, target, 'synthetic:slot')
                except module.PhaseFailed as error:
                    refused = error.reason == 'STAGE_FAILED'
            errors = []
            if name == 'published-slot-collision':
                if not refused:
                    errors.append('PUBLISHED_SLOT_COLLISION_ACCEPTED')
                if calls:
                    errors.append('COMPOSE_BEFORE_SLOT_REFUSAL')
            elif refused or not any('up' in call for call in calls):
                errors.append('PUBLISHED_SLOT_REPEAT_REJECTED')
            if upstream.read_bytes() != previous:
                errors.append('PUBLISHED_SLOT_UPSTREAM_CHANGED')
            return errors
        if name.startswith('station-ports-'):
            errors = []
            for explicit in (False, True):
                document = dict(deploy, apiUrl='https://api.example.test',
                                previewUrl='http://preview.example.test')
                if explicit:
                    document.update(apiUrl='https://api.example.test:443',
                                    previewUrl='http://preview.example.test:80')
                if name == 'station-ports-match':
                    document.update(apiPort=443, previewPort=80)
                try:
                    module.check_station_ports(document)
                except (module.NeedsEnv, ValueError) as error:
                    if name == 'station-ports-match' or not str(error):
                        errors.append('MATCHING_STATION_PORTS_REJECTED')
                else:
                    if name == 'station-ports-mismatch':
                        errors.append('URL_PORT_MISMATCH_ACCEPTED')
            return errors
        if name == 'candidate-slot-collision':
            values = []
            for index in (113, 184):
                try:
                    values.append(dict(module.compose_values(
                        deploy, {'back': format(index, '040x'), 'mob': 'b' * 40},
                        'synthetic:collision')))
                except (module.NeedsEnv, module.PhaseFailed) as error:
                    # A closed, named refusal is also a valid collision policy.
                    reason = getattr(error, 'reason', '') or str(error)
                    return [] if reason else ['COLLISION_REFUSAL_UNNAMED']
            errors = []
            for key in ('API_PORT', 'PREVIEW_PORT'):
                if values[0][key] == values[1][key]:
                    errors.append('COLLIDING_' + key)
            if values[0]['PROJECT'] == values[1]['PROJECT']:
                errors.append('COLLIDING_PROJECT')
            return errors
        active = {'back': 'a' * 40, 'mob': 'b' * 40}
        successor = {'back': 'c' * 40, 'mob': 'd' * 40}
        calls = []
        def runner(argv, *args, **kwargs):
            calls.append([str(value) for value in argv])
            if name == 'adapter-reload-failed':
                raise module.PhaseFailed('PROMOTE_FAILED')
            return subprocess.CompletedProcess(argv, 0, '', '')
        if name.startswith('adapter-'):
            publications = []
            real_replace = module.os.replace
            def replace(source, destination):
                if Path(destination) == upstream:
                    publications.append(Path(source).read_bytes())
                return real_replace(source, destination)
            with patch.object(module, 'run', runner), patch.object(module.os, 'replace', replace):
                failed = False
                try:
                    module.promote(deploy, successor)
                except module.PhaseFailed as error:
                    failed = error.reason == 'PROMOTE_FAILED'
            if name == 'adapter-reload-failed':
                errors = [] if failed and calls else ['RELOAD_FAILURE_REASON']
                if upstream.read_bytes() != before:
                    errors.append('RELOAD_CHANGED_UPSTREAM')
                return errors
            errors = [] if not failed and calls and upstream.read_bytes() != before else ['PROMOTE_SUCCESS_PUBLICATION']
            if len(publications) != 1:
                errors.append('PROMOTE_NOT_ATOMIC')
            return errors
        first = dict(module.compose_values(deploy, active, 'synthetic:active'))
        again = dict(module.compose_values(deploy, active, 'synthetic:active'))
        next_values = dict(module.compose_values(deploy, successor, 'synthetic:next'))
        fields = ('PROJECT', 'NETWORK', 'VOLUME', 'API_PORT', 'PREVIEW_PORT', 'WEB_DIR')
        if name == 'candidate-repeat':
            return [] if first == again and all(first.get(key) for key in fields) else ['CANDIDATE_NOT_REPEATABLE']
        errors = []
        if name == 'candidate-identity':
            variants = [first, next_values]
            for pair in ({'back': active['back'], 'mob': successor['mob']},
                         {'back': successor['back'], 'mob': active['mob']}):
                variants.append(dict(module.compose_values(deploy, pair, 'synthetic:variant')))
            for key in fields:
                if len({value[key] for value in variants}) != len(variants):
                    errors.append('SHARED_' + key)
            with patch.object(module, 'run', runner):
                module.stage(deploy, successor, 'synthetic:next')
            if not any('--project-name' in call and call[call.index('--project-name') + 1] == next_values['PROJECT'] for call in calls):
                errors.append('STAGE_PLAN_NOT_BOUND')
            return errors
        # Observe actual stage/discard command addresses, not a fictional Docker.
        with patch.object(module, 'run', runner):
            module.stage(deploy, active, 'synthetic:active')
            module.stage(deploy, successor, 'synthetic:next')
        active_commands = calls[:1]
        calls.clear()
        with patch.object(module.subprocess, 'run', runner), patch.object(module, 'run', runner):
            if 'target' in inspect.signature(module.discard).parameters:
                module.discard(deploy, successor)
            else:
                module.discard(deploy)
        destructive = [call for call in calls if 'down' in call]
        if not destructive:
            errors.append('DISCARD_NOT_MEASURED')
        for call in destructive:
            project = call[call.index('--project-name') + 1] if '--project-name' in call else None
            if project != next_values['PROJECT'] or project == first['PROJECT']:
                errors.append('DISCARD_ACTIVE_PROJECT')
            if '--file' in call and active_commands:
                active_call = active_commands[0]
                if '--file' in active_call and call[call.index('--file') + 1] == active_call[active_call.index('--file') + 1]:
                    errors.append('DISCARD_ACTIVE_PLAN')
        if upstream.read_bytes() != before:
            errors.append('DISCARD_CHANGED_UPSTREAM')
        return errors


def slot_mutant_check(repo, base):
    """Apply the reviewer's production mutation in memory, never edit ops/."""
    command = ['bash', str(repo / 'ops/server/user/stend-avto')]
    adapter = repo / 'ops/server/stend/adapter/stend_adapter.py'
    case, neighbour, before, after = ADAPTER_MUTATIONS['adapter-no-slot-check']
    original = adapter.read_text()
    if original.count(before) != 1:
        raise RuntimeError('PRODUCTION_SLOT_MUTATION_ANCHOR')
    with tempfile.TemporaryDirectory(prefix='slotmutant254-', dir=base) as temp:
        mutant = Path(temp) / 'adapter-no-slot-check.py'
        mutant.write_text(original.replace(before, after))
        # Preserve the adapter's real template location for stage().
        template = load_module(adapter)
        actual_load = load_module
        def relocated_load(path):
            module = actual_load(path)
            if Path(path) == mutant:
                for key in ('RUNTIME', 'COMPOSE_SOURCE', 'CADDY_SOURCE'):
                    setattr(module, key, getattr(template, key))
            return module
        honest = judge(command, case, base)
        with patch(__name__ + '.load_module', relocated_load):
            red = judge(command, case, base, adapter_path=mutant)
            green = judge(command, neighbour, base, adapter_path=mutant)
        print('PRODUCTION_STAB adapter-no-slot-check CASE', case,
              'HONEST_CONTROL', not honest, 'NAMED_RED', bool(red),
              'HONEST_NEIGHBOR', not green, 'ERRORS', ','.join(red),
              'NEIGHBOR_ERRORS', ','.join(green))
        return int(bool(honest) or not red or bool(green))


if __name__ == '__main__':
    import os
    import sys
    raise SystemExit(slot_mutant_check(Path(sys.argv[1]).resolve(),
                                      Path(os.environ['TMPDIR'])))
