#!/usr/bin/env python3
"""257: shared 248 grammar, pinned frozen-source census, no live ref oracle."""
import hashlib
import importlib.util
from pathlib import Path
import re

HERE = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('census248', HERE.parent / 'done_perenos_248/context.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
module.HERE = HERE
module.ROOT = HERE.parents[2]
module.CONTRACT = 'contracts/257-stend-agent.md'
module.declaration = lambda role, path, number: f'ПЕРЕСЕЧЕНИЕ {role}: {path} — {number} только станционный STEND-AGENT 257; чужие строки и обязательства сохраняются'
original_capture = module.capture


def capture(text):
    source = original_capture(text)
    source['sources'] = [row for row in source['sources'] if row['number'] != '257']
    # The reusable 248 capture excludes itself, not the current caller.
    tags = [tag for tag in module.git('tag', '-l', 'frozen/contracts/248/*').splitlines()
            if re.fullmatch(r'frozen/contracts/248/[0-9]+', tag)]
    if tags:
        tag = max(tags, key=lambda value: int(value.rsplit('/', 1)[1]))
        commit = module.git('rev-parse', tag + '^{commit}').strip()
        names = [name for name in module.git('ls-tree', '-r', '--name-only', commit, 'contracts').splitlines()
                 if re.fullmatch(r'contracts/248-[^/]+\.md', name)]
        if len(names) != 1:
            raise RuntimeError('FROZEN_CONTRACT_AMBIGUOUS')
        content = module.git('show', commit + ':' + names[0])
        if any(module.overlap(a, b) for _, a in module.zones(text) for _, b in module.zones(content)):
            source['sources'].append({'number': '248', 'ref': tag, 'commit': commit, 'path': names[0],
                'blob': module.git('rev-parse', commit + ':' + names[0]).strip(),
                'sha256': hashlib.sha256(content.encode()).hexdigest()})
    return source


module.capture = capture
if __name__ == '__main__':
    raise SystemExit(module.main())
