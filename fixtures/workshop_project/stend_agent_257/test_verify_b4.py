#!/usr/bin/env python3
"""Проверка самой двери; canned stdout НЕ является проверкой production."""
import contextlib
import io
from pathlib import Path
import subprocess
import tempfile
import unittest
from unittest.mock import patch

import verify_b4


class AcceptanceModeTests(unittest.TestCase):
    def run_door(self, before, implemented, mutation=None):
        rows = []
        for name in verify_b4.ALL_CASES:
            if not implemented and name in verify_b4.NEW:
                reason = 'PROXY_COMPONENT_MISSING' if name in verify_b4.proxy_cases.CASES else 'OPERATOR_CHECK_MISSING'
                rows.append('CELL ' + name + ' RED ' + reason)
            else:
                rows.append('CELL ' + name + ' GREEN')
        if mutation == 'missing':
            rows.pop()
        elif mutation == 'duplicate':
            rows[-1] = rows[0]
        elif mutation == 'unknown-color':
            rows[-1] = rows[-1].replace('GREEN', 'UNKNOWN')
        result = subprocess.CompletedProcess(['battery'], 0 if implemented else 1, '\n'.join(rows) + '\n', '')
        with tempfile.TemporaryDirectory(prefix='agent257-door-unit-') as folder:
            with (patch.object(verify_b4, 'HERE', Path(folder)),
                  patch.object(verify_b4, 'COMMANDS', [('repo', ['battery'], 0)]),
                  patch.object(verify_b4.subprocess, 'run', return_value=result),
                  contextlib.redirect_stdout(io.StringIO())):
                return verify_b4.main(['--before-implementation'] if before else [])

    def test_default_accepts_implemented(self):
        self.assertEqual(self.run_door(False, True), 0)

    def test_default_rejects_missing_implementation(self):
        self.assertEqual(self.run_door(False, False), 1)

    def test_explicit_before_accepts_exact_red_set(self):
        self.assertEqual(self.run_door(True, False), 0)

    def test_explicit_before_rejects_implemented(self):
        self.assertEqual(self.run_door(True, True), 1)

    def test_default_requires_complete_unique_green_catalog(self):
        for mutation in ('missing', 'duplicate', 'unknown-color'):
            with self.subTest(mutation=mutation):
                self.assertEqual(self.run_door(False, True, mutation), 1)


class I7ModeTests(unittest.TestCase):
    def run_i7(self, mutation=None, before=True):
        rows = []
        for name in verify_b4.ALL_CASES:
            if name in verify_b4.cli_cases.BEFORE_RED:
                kind = 'INDEXERROR' if name.startswith('i7-service-') else 'ATTRIBUTEERROR'
                rows.append('CELL ' + name + ' RED CLI_STDERR_NOT_EMPTY,CLI_' + kind)
            else:
                rows.append('CELL ' + name + ' GREEN')
        if mutation == 'fixed':
            rows = ['CELL ' + name + ' GREEN' for name in verify_b4.ALL_CASES]
        elif mutation == 'extra':
            rows[0] = rows[0].replace('GREEN', 'RED UNRELATED')
        elif mutation == 'missing':
            rows.pop()
        elif mutation == 'duplicate':
            rows[-1] = rows[0]
        elif mutation == 'wrong-diagnosis':
            rows = [row.replace('CLI_STDERR_NOT_EMPTY', 'SUBJECT_LOAD_FAILED') for row in rows]
        result = subprocess.CompletedProcess(['battery'], 0 if mutation == 'fixed' else 1,
                                             '\n'.join(rows) + '\n', '')
        with tempfile.TemporaryDirectory(prefix='agent257-i7-door-unit-') as folder:
            with (patch.object(verify_b4, 'HERE', Path(folder)),
                  patch.object(verify_b4, 'COMMANDS', [('repo', ['battery'], 0)]),
                  patch.object(verify_b4.subprocess, 'run', return_value=result),
                  contextlib.redirect_stdout(io.StringIO())):
                return verify_b4.main(['--before-i7'] if before else [])

    def test_explicit_before_i7_accepts_only_observed_defect_set(self):
        self.assertEqual(self.run_i7(), 0)
        for mutation in ('fixed', 'extra', 'missing', 'duplicate', 'wrong-diagnosis'):
            with self.subTest(mutation=mutation):
                self.assertEqual(self.run_i7(mutation), 1)

    def test_default_still_requires_fixed_product(self):
        self.assertEqual(self.run_i7(before=False), 1)
        self.assertEqual(self.run_i7('fixed', before=False), 0)


if __name__ == '__main__':
    unittest.main()
