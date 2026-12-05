#!/usr/bin/env python3
"""Exercise the real README rc-command, including Crit175e's literal-only bypass."""
import json
from pathlib import Path
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
HEADING = '## Табло потоков ведущей сессии (orch-tablo)'


def main():
    canon = json.loads((HERE / 'readme_canon.json').read_text(encoding='utf-8'))
    honest = HEADING + '\n\n' + '\n\n'.join(canon.values()) + '\n'
    checks = []
    with tempfile.TemporaryDirectory(prefix='.175-readme-', dir=ROOT) as temp:
        readme = Path(temp) / 'README.md'
        for prop, line in canon.items():
            cases = [
                ('honest', honest, 0),
                ('unrelated-section', honest + '\n## Другое\nДругой текст\n', 0),
                ('missing-property', honest.replace(line, ''), 1),
                ('foreign-section', honest.replace(line, '') + '\n## Другое\n' + line + '\n', 1),
                ('substring', honest.replace(line, line + ' extra'), 1),
                ('duplicate-line', honest + line + '\n', 1),
                ('duplicate-heading', honest + HEADING + '\n', 1),
                ('critic-literal-only', 'ведёт сессия проекта Complior-mob\n', 1),
            ]
            for label, text, expected in cases:
                readme.write_text(text, encoding='utf-8')
                result = subprocess.run(
                    [sys.executable, str(HERE / 'check_readme.py'), '--property', prop,
                     '--readme', str(readme)], capture_output=True, text=True, check=False)
                ok = result.returncode == expected
                checks.append(ok)
                print(f'175 README_CASE {prop}/{label} rc={result.returncode} expected={expected}')
        missing = subprocess.run(
            [sys.executable, str(HERE / 'check_readme.py'), '--property', 'flows',
             '--readme', str(Path(temp) / 'absent.md')], capture_output=True, text=True, check=False)
        checks.append(missing.returncode == 2)
    print(f'175 README_CASES cells={len(checks)} matched={sum(checks)}')
    return 0 if all(checks) else 1


if __name__ == '__main__':
    raise SystemExit(main())
