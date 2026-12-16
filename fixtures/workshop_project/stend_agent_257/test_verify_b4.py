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


if __name__ == '__main__':
    unittest.main()
