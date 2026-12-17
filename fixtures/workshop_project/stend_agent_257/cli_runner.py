#!/usr/bin/env python3
"""Изолированный IO-мир для runpy(__main__); исключения продукта не скрываются."""
import base64
import json
from pathlib import Path
import runpy
import subprocess
import sys
from unittest.mock import patch
from urllib.parse import urlparse

from cases import Response, World, inspect_prepare


def main():
    subject, folder, operation, seam, payload, defect = sys.argv[1:]
    subject, folder, payload = Path(subject), Path(folder), json.loads(payload)
    world = World(folder, None)
    if seam in ('service', 'service-honest'):
        candidate = Path(world.config['candidateDir'])
        candidate.mkdir(mode=0o700)
        content = (world.config['host']['serviceEnvName'] + '=' +
                   base64.urlsafe_b64encode(bytes(range(32))).decode().rstrip('=') + '\n'
                   if seam == 'service-honest' else payload)
        (candidate / 'service.env').write_text(content)
        (candidate / 'service.env').chmod(0o600)
    injected = 0
    escaped = None

    def http(request, **kwargs):
        nonlocal injected
        response = world.http(request, **kwargs)
        path = urlparse(request.full_url).path
        target = ('signin' if path == '/api/auth/sign-in/email' else
                  'create' if path == '/v1/harness/conversations' else
                  'submit' if request.data is not None else 'turns')
        if target == seam:
            injected += 1
            return Response(json.dumps(payload).encode(), response.headers)
        return response

    def process(argv, **kwargs):
        nonlocal injected
        if seam == 'interrupt':
            injected += 1
            if payload == 'SystemExit':
                raise SystemExit(73)
            raise KeyboardInterrupt()
        return world.process(argv, **kwargs)

    sys.argv = [str(subject), operation, '--config', str(world.path)]
    # Исключительно внешняя оболочка измерителя переводит KeyboardInterrupt в
    # rc130, чтобы проверить тип, не печатая её собственный traceback. Обычные
    # AttributeError/IndexError остаются необработанными и видны в stderr ОС.
    try:
        with (patch.object(subprocess, 'run', process), patch('urllib.request.urlopen', http),
              patch('time.monotonic', world.clock), patch('time.sleep', lambda _: None)):
            runpy.run_path(str(subject), run_name='__main__', init_globals={'I7_DEFECT': defect or None})
    except KeyboardInterrupt:
        escaped = 'KeyboardInterrupt'
        raise SystemExit(130) from None
    except SystemExit as error:
        if seam == 'interrupt' and error.code == 73:
            escaped = 'SystemExit'
        raise
    finally:
        if escaped is None and seam in ('honest', 'service-honest'):
            if operation == 'prepare':
                world.errors.extend(inspect_prepare(world))
            elif not world.submitted or not any(method == 'GET' and path.endswith('/turns')
                                                for method, path, _, _ in world.http_calls):
                world.errors.append('CLI_HONEST_CHAT_MISSING')
        (folder / 'observation.json').write_text(json.dumps({
            'injected': injected, 'escaped': escaped, 'errors': world.errors,
            'calls': len(world.calls), 'http_calls': len(world.http_calls)}))


if __name__ == '__main__':
    main()
