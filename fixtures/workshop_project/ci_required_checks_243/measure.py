#!/usr/bin/env python3
"""243: real 227 report plus independent executable-token census in disposable model."""
import ast
import json
import os
from pathlib import Path
import re
import shlex
import sys
import tempfile

sys.dont_write_bytecode = True
import model
import probe


def executable_count(text):
    constants = []
    def python(match):
        constants.extend(node.value for node in ast.walk(ast.parse(match[1]))
                         if isinstance(node, ast.Constant) and isinstance(node.value, str))
        return 'python3 -c ""'
    shell = re.sub(r"python3 -c '\n(.*?)\n'", python, text, flags=re.S)
    constants.extend(shlex.split(shell, comments=True, posix=True))
    return sum('legkij' in token for token in constants)


def main():
    with tempfile.TemporaryDirectory(prefix='measure243-', dir=os.environ.get('TMPDIR')) as tmp:
        base = Path(tmp)
        installation = probe.install(base)
        probe.git(installation, 'init', '-q', '-b', 'main')
        probe.git(installation, 'add', '-A')
        gate = installation / 'scripts/check_ci_gate.sh'
        resolver = installation / 'scripts/profile_resolver.sh'
        before_gate = gate.read_text()
        before = probe.run(['bash', installation / 'scripts/report_zashivki.sh'])
        if before.returncode: raise RuntimeError(repr(before.stderr))
        gate_text, resolver_text = model.honest(before_gate, resolver.read_text())
        gate.write_text(gate_text); resolver.write_text(resolver_text)
        after = probe.run(['bash', installation / 'scripts/report_zashivki.sh'])
        if after.returncode: raise RuntimeError(repr(after.stderr))
        print('BEFORE_REPORT', before.stdout.decode().strip())
        print('AFTER_MODEL_REPORT', after.stdout.decode().strip())
        b, a = executable_count(before_gate), executable_count(gate_text)
        print('EXECUTABLE_LEGKIJ BEFORE', b, 'AFTER_MODEL', a)
        report_before, report_after = json.loads(before.stdout), json.loads(after.stdout)
        print('REPORT_LINES BEFORE', report_before['lines'], 'AFTER_MODEL', report_after['lines'])
        # 227's frozen vocabulary does not include this subject; do not broaden it to manufacture a decrement.
        if not b > 0 or a != 0: return 1
    return 0


if __name__ == '__main__':
    try:
        sys.exit(main())
    except (OSError, ValueError, RuntimeError) as error:
        print('NOT_IMPLEMENTED:', error, file=sys.stderr)
        sys.exit(2)
