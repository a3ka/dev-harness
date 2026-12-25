#!/usr/bin/env python3
"""252 v2 reference delta: file transport only, never installed as production."""
import build

# Canonical transport reads one complete report, not npm's summary on stdout.
TRANSPORT = '''with tempfile.TemporaryDirectory(prefix='architecture-report-252-', dir=os.environ.get('TMPDIR')) as directory:
    report = Path(directory) / 'check.json'
    original_fd = os.open(report, os.O_CREAT | os.O_EXCL | os.O_RDWR, 0o600)
    original = os.fstat(original_fd)
    os.close(original_fd)
    check = subprocess.run(['npm', 'run', 'check', '--', '--base',
                            'governance/baseline/approved.json', '--report', str(report)],
                           cwd=project, text=True, capture_output=True)
    if check.returncode not in (0, 2):
        broken('npm run check: unsupported return code')
    try:
        report_fd = os.open(report, os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK)
        with os.fdopen(report_fd, 'r', encoding='utf-8') as stream:
            actual = os.fstat(stream.fileno())
            if (not stat.S_ISREG(actual.st_mode) or actual.st_nlink != 1
                    or (actual.st_dev, actual.st_ino) != (original.st_dev, original.st_ino)):
                broken('npm run check: report file replaced')
            status = json.loads(stream.read())
    except (OSError, ValueError, UnicodeError):
        broken('npm run check: invalid report file')
    if not isinstance(status, dict) or not isinstance(status.get('baseline'), dict):
        broken('npm run check: invalid report structure')
    baseline = status['baseline']
    findings = baseline.get('findings')
    if not isinstance(findings, list) or not all(isinstance(item, dict) for item in findings):
        broken('npm run check: invalid baseline findings')
    mismatches = [finding.get('section') for finding in findings
                  if finding.get('code') == 'BASELINE_MISMATCH']
    if not all(isinstance(section, str) for section in mismatches):
        broken('npm run check: invalid mismatch section')
    if mismatches:
        if any(section in protected_sections for section in mismatches):
            refuse('L3_OWNER_APPROVAL_REQUIRED')
        refuse('L2_OWNER_APPROVAL_REQUIRED')
    if baseline.get('status') != 'PASS':
        refuse('BASELINE_NOT_PASS')
    compatibility = baseline.get('compatibility')
    if compatibility is not None:
        if not isinstance(compatibility, dict) or not isinstance(compatibility.get('metrics'), dict):
            broken('npm run check: invalid compatibility report')
        incompatible = compatibility['metrics'].get('incompatibleContracts')
        if not isinstance(incompatible, list):
            broken('npm run check: invalid incompatible contracts')
        if incompatible:
            refuse('BASELINE_NOT_PASS')
    readiness = status.get('contractReadiness')
    if readiness is not None and not isinstance(readiness, dict):
        broken('npm run check: invalid contract readiness')
    if (readiness or {}).get('incompatibleContracts'):
        refuse('BASELINE_NOT_PASS')
'''


def replace_transport(text, replacement):
    start = text.index("check = subprocess.run(['npm', 'run', 'check'")
    end = text.index("\ncall(['gh', 'pr', 'merge'", start)
    return text[:start] + replacement + text[end:]


def model():
    text = build.model()
    text = build.replace(text, 'import json\n', 'import json\nimport stat\n')
    return replace_transport(text, TRANSPORT)


# Mutation -> distinguishing cell, honest neighbor, replacement primitive.
# Old stdout is the WHOLE pinned old transport, including its bare --report.
LINKS = {
    'old-stdout': ('live-cli', 'ci-red', None, None),
    'stdout-fallback': ('report-empty', 'report-rc0',
                        'status = json.loads(stream.read())',
                        'status = json.loads(stream.read() or check.stdout)'),
    'stdout-authority': ('report-stdout-conflict', 'report-rc0',
                         'status = json.loads(stream.read())',
                         'status = json.loads(check.stdout)'),
    'symlink-followed': ('report-symlink', 'report-rc0',
                         'os.O_RDONLY | os.O_NOFOLLOW | os.O_NONBLOCK',
                         'os.O_RDONLY | os.O_NONBLOCK'),
    'replacement-unchecked': ('report-replaced', 'report-rc0',
                              'or (actual.st_dev, actual.st_ino) != (original.st_dev, original.st_ino)',
                              'or False'),
    'hardlink-unchecked': ('report-hardlink', 'report-rc0',
                           'or actual.st_nlink != 1', 'or False'),
    'rc2-rejected': ('report-rc2', 'report-rc0',
                     'if check.returncode not in (0, 2):', 'if check.returncode != 0:'),
    'rc1-accepted': ('report-rc1', 'report-rc0',
                     'if check.returncode not in (0, 2):', 'if check.returncode not in (0, 1, 2):'),
    'l2-unchecked': ('l2', 'report-rc0',
                     "refuse('L2_OWNER_APPROVAL_REQUIRED')", 'pass'),
    'compatibility-unchecked': ('report-incompatible', 'report-rc0',
                                'if incompatible:', 'if False:'),
}


def mutate(text, name):
    if name == 'old-stdout':
        old = build.model()
        start = old.index("check = subprocess.run(['npm', 'run', 'check'")
        end = old.index("\ncall(['gh', 'pr', 'merge'", start)
        return build.replace(text, TRANSPORT, old[start:end])
    _, _, old, new = LINKS[name]
    text = build.replace(text, old, new)
    if name == 'symlink-followed':
        # A following reader with no identity check is the single defect.
        # Removing O_NOFOLLOW alone is still safe thanks to inode binding.
        text = build.replace(text,
                             'or (actual.st_dev, actual.st_ino) != (original.st_dev, original.st_ino)',
                             'or False')
    return text
