# Inserted inside the pinned door's Python body by build.model().
options = sys.argv[6:]
keys = ('--evidence-ref', '--verdict', '--author-session', '--critic-session', '--merger-session')
if len(options) != 10 or tuple(options[::2]) != keys:
    refuse('EVIDENCE_ARGUMENT_INVALID')
evidence_ref, verdict, author_session, critic_session, merger_session = options[1::2]
if not re.fullmatch(r'[1-9][0-9]*', number):
    refuse('EVIDENCE_ARGUMENT_INVALID')
if not sha_re.fullmatch(evidence_ref):
    refuse('EVIDENCE_ARGUMENT_INVALID')
if not re.fullmatch(r'verdicts/critic/architecture-[1-9][0-9]*-[0-9a-f]{40}\.md', verdict):
    refuse('EVIDENCE_ARGUMENT_INVALID')
if any(not re.fullmatch(r'[A-Za-z0-9._-]+', s)
       for s in (author_session, critic_session, merger_session)):
    refuse('EVIDENCE_ARGUMENT_INVALID')
harness = Path(registry_path).resolve().parent.parent


def git_evidence(*args):
    p = subprocess.run(['git', '-C', str(harness), *args], capture_output=True)
    if p.returncode:
        refuse('NO_COMMITTED_CRITIC_VERDICT')
    try:
        return p.stdout.decode('utf-8')
    except UnicodeDecodeError:
        refuse('CRITIC_VERDICT_INVALID')


admitted = all(subprocess.run(['git', '-C', str(harness), 'merge-base', '--is-ancestor',
                               evidence_ref, ref], capture_output=True).returncode == 0
               for ref in ('HEAD', 'refs/remotes/origin/main'))
if not admitted:
    refuse('EVIDENCE_REF_NOT_AUTHORIZED')
raw = git_evidence('show', evidence_ref + ':' + verdict)
# A symlink blob is not a verdict, even if its target in the checkout is valid.
entry = git_evidence('ls-tree', evidence_ref, '--', verdict).split()
if not entry or entry[0] != '100644':
    refuse('NO_COMMITTED_CRITIC_VERDICT')
if '\x00' in raw or raw.startswith('\ufeff'):
    refuse('CRITIC_VERDICT_INVALID')
lines = raw.split('\n')
if len(lines) < 7 or lines[6] != '':
    refuse('CRITIC_VERDICT_INVALID')
if lines[0] != 'accept':
    refuse('NO_CRITIC_ACCEPT_ON_HEAD')
if not lines[1].startswith('OBJECT='):
    refuse('CRITIC_VERDICT_INVALID')
evidence_object = lines[1][7:]
if evidence_object != sha:
    refuse('VERDICT_OBJECT_MISMATCH')
if lines[2:5] != ['REPOSITORY=' + repo, 'PR=' + number, 'AUTHOR_SESSION=' + author_session]:
    refuse('VERDICT_BINDING_MISMATCH')
if verdict != 'verdicts/critic/architecture-' + number + '-' + sha + '.md':
    refuse('VERDICT_BINDING_MISMATCH')
reserved = ('OBJECT=', 'REPOSITORY=', 'PR=', 'AUTHOR_SESSION=', 'СУД:')
if any(line.startswith(reserved) for line in lines[7:]):
    refuse('CRITIC_VERDICT_INVALID')
if not lines[5].startswith('СУД: '):
    refuse('CRITIC_VERDICT_INVALID')
# The field delimiter is not allowed inside a value. Names form a closed set;
# only horizontal padding AFTER the delimiter is representation, never data trim.
pairs = [part.lstrip(' \t').partition('=') for part in lines[5][5:].split(';')]
names = ('repo', 'предмет', 'фаза', 'роль', 'вызов', 'модель-план',
         'предыдущий', 'исключение', 'сессия', 'модель-факт', 'SHA')
if len(pairs) != len(names) or {p[0] for p in pairs} != set(names) or any(p[1] != '=' for p in pairs):
    refuse('CRITIC_VERDICT_INVALID')
fields = {name: value for name, _, value in pairs}
if (fields['repo'] != repo or fields['предмет'] != work_item_re.findall(title)[0]
        or fields['фаза'] != 'L1' or fields['роль'] != 'critic'
        or not re.fullmatch(r'[1-9][0-9]*/[1-9][0-9]*', fields['вызов'])
        or fields['сессия'] != critic_session or fields['SHA'] != sha
        or not re.fullmatch(r'(?:нет|verdicts/critic/[A-Za-z0-9._-]+\.md)', fields['предыдущий'])
        or not re.fullmatch(r'(?:нет|SANKCIJA-[A-Za-z0-9._-]+)', fields['исключение'])):
    refuse('CRITIC_VERDICT_INVALID')
if fields['модель-факт'] != critic_model:
    refuse('CRITIC_MODEL_MISMATCH')
if fields['модель-план'] != critic_model:
    refuse('CRITIC_MODEL_MISMATCH')
if len({author_session, critic_session, merger_session}) != 3:
    refuse('ACTORS_NOT_INDEPENDENT')
# Real adapter, real model gate. No second trace format or model resolver.
for session, roles in ((author_session, ('architect', 'architecture-steward')),
                       (critic_session, ('critic',)), (merger_session, ('orchestrator',))):
    result = subprocess.run(['bash', str(harness / 'scripts/models_actual.sh'),
                             '--tsv', '--bind', '--session', session],
                            capture_output=True, text=True)
    if result.returncode:
        broken('models_actual unavailable')
    rows = [tuple(line.split('\t')) for line in result.stdout.splitlines()]
    if not rows or any(len(row) != 5 for row in rows):
        broken('models_actual malformed')
    for row in rows:
        role = row[0]
        model = critic_model if session == critic_session else row[1]
        if role not in roles:
            refuse('ACTOR_TRACE_MISMATCH')
        expected_object = sha if session == critic_session else row[4]
        if expected_object != '-' and not sha_re.fullmatch(expected_object):
            refuse('ACTOR_TRACE_MISMATCH')
        if row != (role, model, 'allowed', session, expected_object):
            refuse('ACTOR_TRACE_MISMATCH')
    if session == critic_session:
        with tempfile.TemporaryDirectory(prefix='critic-252-', dir=os.environ.get('TMPDIR')) as directory:
            trace = Path(directory) / 'trace.tsv'
            trace.write_text(result.stdout)
            gate = subprocess.run(['bash', str(harness / 'scripts/check_sud_model.sh'),
                                   '--verdict', 'critic', '--trace', str(trace),
                                   '--object', sha, '--session', critic_session,
                                   '--root', str(harness)], capture_output=True, text=True)
        if gate.returncode == 2:
            broken('check_sud_model unavailable')
        if gate.returncode:
            refuse('CRITIC_TRACE_REJECTED')
