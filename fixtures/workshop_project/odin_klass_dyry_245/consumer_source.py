#!/usr/bin/env python3
"""Read installed consumer code; do not invent a signal-bearing hook context."""
import mmap
from pathlib import Path
import shutil


def sources():
    runtime = shutil.which('omp')
    if runtime is None:
        raise RuntimeError('OMP_RUNTIME_MISSING')
    with Path(runtime).open('rb') as source, mmap.mmap(source.fileno(), 0, access=mmap.ACCESS_READ) as data:
        marker = data.find(b'Symbol("extensionHandlerTimeout")')
        if marker < 0:
            raise RuntimeError('OMP_CONSUMER_SOURCE_UNAVAILABLE')
        start = data.rfind(b'// packages/', 0, marker)
        emit = data.find(b'async emitToolCall', marker)
        end = data.find(b'// @bun @bytecode', emit)
        if start < 0 or emit < 0 or end < 0:
            raise RuntimeError('OMP_RUNNER_SOURCE_UNAVAILABLE')
        runner = data[start:end].decode()
    begin, end = runner.index('function T('), runner.index('async function L(')
    module = ('const P = Symbol("extensionHandlerTimeout");\n'
              'const R = Symbol("extensionHandlerAborted");\n'
              + runner[begin:end] + '\nexport { H, U, P, R };\n')
    return runner, module


if __name__ == '__main__':
    print(sources()[0])
