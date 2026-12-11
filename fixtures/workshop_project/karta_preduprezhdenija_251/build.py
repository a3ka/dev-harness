#!/usr/bin/env python3
"""251: bounded delta on the current pinned consumer, never on production."""
import io
from pathlib import Path
import shutil
import subprocess
import tarfile

BASE = '1304c788278bb0efbb53eec3a9cfaaef6b9fdcbf'
SUBJECT = 'scripts/lib_klass_nahodki.py'
PREFIX = 'ПРЕДУПРЕЖДЕНИЕ: ODIN_KLASS_KARTA_SKIPPED '
LINKS = {
    'warning-means-success': ('warning-rc2-empty', 'warning-valid'),
    'silent-warning': ('warning-valid', 'clean'),
    'ignore-tool-error': ('mixed-invalid', 'warning-invalid'),
    'substring-prefix': ('embedded-prefix', 'warning-invalid'),
    'cache-loses-warning': ('cache-valid', 'clean'),
    'negative-cache-miss': ('cache-invalid', 'warning-invalid'),
    'mixed-rc0-cache-miss': ('cache-mixed-rc0', 'cache-valid'),
    'mixed-rc0-cache-reject': ('cache-mixed-rc0', 'cache-valid'),
}


def replace(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('MODEL_DELTA_NOT_UNIQUE ' + repr(old))
    return text.replace(old, new)


def model(text, stab=None):
    text = replace(text, "NEGATIVE_PREFIKS = 'historical-invalid245:'", "NEGATIVE_PREFIKS = 'historical-invalid245:'\nWARNING_PREFIKS = 'tool-warnings251:'\nSKIP_PREFIX = " + repr(PREFIX) + '''


def warning_only(stderr):
    return all(not line.strip() or line.startswith(SKIP_PREFIX)
               for line in (stderr or '').splitlines())


def warning_record(zapis):
    try:
        record = json.loads(zapis)
    except ValueError:
        return None
    if (isinstance(record, dict) and set(record) == {'rc', 'stdout', 'stderr'}
            and type(record['rc']) is int and record['rc'] in (0, 1)
            and isinstance(record['stdout'], str) and record['stdout']
            and isinstance(record['stderr'], str)
            and (record['rc'] == 0 or warning_only(record['stderr']))):
        return subprocess.CompletedProcess([], record['rc'], record['stdout'], record['stderr'])
    return None
''')
    text = replace(text, '    stdout = kesh.prochitat(kljuch)\n', '''    warned = kesh.prochitat(WARNING_PREFIKS + kljuch)
    if warned is not None:
        result = warning_record(warned)
        if result is not None and result.returncode == 0:
            return result
    stdout = kesh.prochitat(kljuch)
''')
    text = replace(text, '    if result.returncode == 0 and result.stdout:\n', '''    if result.returncode == 0 and result.stdout and result.stderr:
        kesh.zapisat(WARNING_PREFIKS + kljuch, json.dumps(
            {'rc': 0, 'stdout': result.stdout, 'stderr': result.stderr}))
    elif result.returncode == 0 and result.stdout and not result.stderr:
''')
    text = replace(text, '    elif result.returncode == 1 and result.stdout and not result.stderr:',
                   '    elif result.returncode == 1 and result.stdout and warning_only(result.stderr):')
    text = replace(text, "json.dumps({'rc': 1, 'stdout': result.stdout, 'stderr': ''}))",
                   "json.dumps({'rc': 1, 'stdout': result.stdout, 'stderr': result.stderr}))")
    text = replace(text, "            and record['stderr'] == ''):\n        return subprocess.CompletedProcess([], 1, record['stdout'], '')",
                   "            and isinstance(record['stderr'], str) and warning_only(record['stderr'])):\n        return subprocess.CompletedProcess([], 1, record['stdout'], record['stderr'])")
    text = replace(text, '        if p.returncode == 1 and p.stdout and not p.stderr:  # historical-invalid', '''        tool_err = []
        for err_line in (p.stderr or '').splitlines():
            if err_line.startswith(SKIP_PREFIX):
                print(err_line, file=sys.stderr)  # tool-skip-warning
            elif err_line.strip():
                tool_err.append(err_line)
        if p.returncode == 1 and p.stdout and not tool_err:  # historical-invalid''')
    text = replace(text, "raise RuntimeError('KARTA_UNAVAILABLE ' + p.stdout + p.stderr)",
                   "raise RuntimeError('KARTA_UNAVAILABLE ' + p.stdout + '\\n'.join(tool_err))")
    if stab == 'warning-means-success':
        text = replace(text, '        if p.returncode:','        if p.returncode and not (p.stderr or "").startswith(SKIP_PREFIX):')
    elif stab == 'silent-warning':
        text = replace(text, '                print(err_line, file=sys.stderr)  # tool-skip-warning','                pass  # tool-skip-warning')
    elif stab == 'ignore-tool-error':
        text = replace(text, '        if p.returncode == 1 and p.stdout and not tool_err:  # historical-invalid',
                       '        if p.returncode == 1 and p.stdout:  # historical-invalid')
    elif stab == 'substring-prefix':
        text = replace(text, '            if err_line.startswith(SKIP_PREFIX):','            if SKIP_PREFIX in err_line:')
    elif stab == 'cache-loses-warning':
        text = replace(text, "return subprocess.CompletedProcess([], record['rc'], record['stdout'], record['stderr'])",
                       "return subprocess.CompletedProcess([], record['rc'], record['stdout'], '')")
    elif stab == 'negative-cache-miss':
        text = replace(text, '    elif result.returncode == 1 and result.stdout and warning_only(result.stderr):',
                       '    elif result.returncode == 1 and result.stdout and not result.stderr:')
    elif stab == 'mixed-rc0-cache-miss':
        text = replace(text, '    if result.returncode == 0 and result.stdout and result.stderr:',
                       '    if result.returncode == 0 and result.stdout and result.stderr and warning_only(result.stderr):')
    elif stab == 'mixed-rc0-cache-reject':
        text = replace(text, "(record['rc'] == 0 or warning_only(record['stderr']))",
                       "warning_only(record['stderr'])")
    return text


def install(repo, target, is_model=False, stab=None):
    paths = ('scripts', 'registry', 'config', 'ops/server/validators.tsv', 'harness.project.json',
             'fixtures/workshop_project/karta_utf8_249/build.py')
    data = subprocess.run(['git', '-C', str(repo), 'archive', BASE, *paths],
                          capture_output=True, check=True).stdout
    target.mkdir()
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        archive.extractall(target, filter='data')
    subject = target / SUBJECT
    if is_model:
        subject.write_text(model(subject.read_text(), stab))
    else:
        # Only the subject comes from the candidate. Dependencies stay pinned.
        shutil.copyfile(repo / SUBJECT, subject)
