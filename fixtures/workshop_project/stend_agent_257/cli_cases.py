#!/usr/bin/env python3
"""Ф-1: настоящий __main__ в отдельном процессе, без adapter/live capture.

Входы и ожидаемые stdout/rc закреплены в родителе до вызова. Дочерний
наблюдатель подменяет только внешний HTTP/process шов и сохраняет достижимость.
Сигнальные контроли проверяют распространение BaseException, не фазовый отказ.
"""
import json
from pathlib import Path
import subprocess
import sys

HERE = Path(__file__).resolve().parent
CASES = {}
for label, shape in {'array': [], 'null': None, 'null-item': {'items': [None]},
                     'string-items': {'items': 'x'}, 'int-item': {'items': [1]},
                     'array-item': {'items': [[]]}}.items():
    CASES['i7-turns-' + label] = ('live', 'turns', shape, 1, 'RED: FORMAT_CHANGED\n')
for seam, shapes in [('signin', {'null': None, 'array': [], 'string': 'x'}),
                     ('create', {'null': None, 'array': []}),
                     ('submit', {'null': None, 'array': []})]:
    for label, shape in shapes.items():
        CASES['i7-' + seam + '-' + label] = ('live', seam, shape, 1, 'RED: FORMAT_CHANGED\n')
for label, content in [('empty', ''), ('no-equals', 'BROKEN'), ('empty-value', 'KEY=\n')]:
    CASES['i7-service-' + label] = ('prepare', 'service', content, 1, 'RED: FORMAT_CHANGED\n')
CASES.update({
    'i7-live-honest': ('live', 'honest', None, 0, 'MEASURED: AI_REPLY\n'),
    'i7-prepare-honest': ('prepare', 'honest', None, 0, 'AGENT: PREPARED\n'),
    'i7-service-honest': ('prepare', 'service-honest', None, 0, 'AGENT: PREPARED\n'),
})
for operation in ('live', 'prepare'):
    for signal, rc in [('SystemExit', 73), ('KeyboardInterrupt', 130)]:
        CASES['i7-' + operation + '-' + signal.lower()] = (operation, 'interrupt', signal, rc, '')
# Именно нарушения Ф-1 на OBJECT 4d61e0b0, не все добавленные входы:
# остальные уже закрыты, либо являются положительными/сигнальными контролями.
BEFORE_RED = {*('i7-turns-' + label for label in ('array', 'null', 'null-item', 'string-items', 'int-item', 'array-item')),
              'i7-service-empty', 'i7-service-no-equals'}
STABS = {
    'i7-attribute-only': ('i7-service-empty', 'i7-turns-array', 'CLI_STDERR_NOT_EMPTY'),
    'i7-lookup-only': ('i7-turns-array', 'i7-service-empty', 'CLI_STDERR_NOT_EMPTY'),
    'i7-repr': ('i7-turns-array', 'i7-live-honest', 'CLI_STDERR_NOT_EMPTY'),
    'i7-traceback': ('i7-service-empty', 'i7-service-honest', 'CLI_STDERR_NOT_EMPTY'),
    'i7-empty-output': ('i7-turns-array', 'i7-live-honest', 'CLI_CLOSED_OUTPUT'),
    'i7-zero-rc': ('i7-service-empty', 'i7-service-honest', 'CLI_RC'),
    'i7-live-only': ('i7-service-empty', 'i7-turns-array', 'CLI_STDERR_NOT_EMPTY'),
    'i7-prepare-only': ('i7-turns-array', 'i7-service-empty', 'CLI_STDERR_NOT_EMPTY'),
    'i7-bare-except:systemexit': ('i7-live-systemexit', 'i7-live-honest', 'CLI_SIGNAL_SWALLOWED'),
    'i7-bare-except:keyboardinterrupt': ('i7-prepare-keyboardinterrupt', 'i7-prepare-honest', 'CLI_SIGNAL_SWALLOWED'),
}


def check(path, name, folder, defect=None):
    operation, seam, payload, expected_rc, expected_out = CASES[name]
    result = subprocess.run([sys.executable, '-B', str(HERE / 'cli_runner.py'), str(path),
                             str(folder), operation, seam, json.dumps(payload), defect or ''],
                            capture_output=True, timeout=60)
    errors = []
    if result.returncode != expected_rc:
        errors.append('CLI_RC')
    if result.stdout != expected_out.encode():
        errors.append('CLI_CLOSED_OUTPUT')
    if result.stderr:
        errors.append('CLI_STDERR_NOT_EMPTY')
        for kind in ('AttributeError', 'IndexError'):
            if kind.encode() in result.stderr:
                errors.append('CLI_' + kind.upper())
    report_path = folder / 'observation.json'
    if not report_path.is_file():
        return errors + ['CLI_OBSERVATION_MISSING']
    report = json.loads(report_path.read_text())
    errors.extend(report['errors'])
    if seam not in ('honest', 'service', 'service-honest') and report['injected'] != 1:
        errors.append('CLI_FAULT_NOT_REACHED')
    if seam == 'interrupt' and report['escaped'] != payload:
        errors.append('CLI_SIGNAL_SWALLOWED')
    if seam == 'honest' and not report['calls']:
        errors.append('CLI_HONEST_IO_MISSING')
    return sorted(set(errors))
