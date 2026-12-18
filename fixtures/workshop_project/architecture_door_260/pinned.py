#!/usr/bin/env python3
"""Immutable 252 world and real judge tools, loaded from Git, never live refs."""
import subprocess
import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
BASE = '5c92b8c3c8b17b3e1cf65ae7c085ee1a8e33a962'
PREFIX = 'fixtures/workshop_project/architecture_actors_252/'


def blob(path):
    p = subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':' + path], capture_output=True)
    if p.returncode:
        raise RuntimeError('NOT_IMPLEMENTED: PINNED_OBJECT_UNAVAILABLE ' + path)
    return p.stdout.decode('utf-8')


def module(name, filename):
    m = types.ModuleType(name)
    m.__file__ = str(ROOT / PREFIX / filename)
    sys.modules[name] = m
    exec(compile(blob(PREFIX + filename), m.__file__, 'exec'), m.__dict__)
    return m


_current_build = sys.modules.get('build')
build252 = module('build', 'build.py')
probe252 = module('probe252_260', 'probe.py')
if _current_build is not None:
    sys.modules['build'] = _current_build
else:
    sys.modules.pop('build', None)
SUBJECT = build252.SUBJECT
DEPENDENCIES = build252.DEPENDENCIES


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('MODEL_ANCHOR ' + repr(old))
    return text.replace(old, new)
