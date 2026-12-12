#!/usr/bin/env python3
"""Build honest and adversarial installations only in disposable Git worlds."""
import io
import json
from pathlib import Path
import subprocess
import tarfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = json.loads((HERE / 'source.json').read_bytes())['base']
ROLES = ('critic', 'orchestrator', 'reviewer', 'adversary', 'arbiter', 'architect')
HEADING = '## Повтор исправления доказанного дефекта (246)'
NORM = ('Повторная проверка исправления доказанного дефекта не расходует и не ограничивается '
        'бюджетом кругов: тот же класс судьи проверяет новый OBJECT по закоммиченному блоку '
        'предыдущего вердикта, воспроизведению и адресной дельте. Это исключение из всех '
        'счётных остановок этой роли, включая санкции и предел арбитража; оно не открывает '
        'новый полный поиск. Новый поиск — по прежнему бюджету, спорное или недоказанное — '
        'арбитру; независимость, ODIN-KLASS и обязательный accept сохраняются. '
        'Исчерпание счёта само по себе не требует слова владельца и не разрешает оставить доказанный дефект.')
G4_OLD = json.loads(subprocess.run(['git', '-C', str(ROOT), 'show', BASE + ':config/judges-policy.json'],
                                 capture_output=True, check=True).stdout)['norms']['roles/orchestrator.md']['Г-4']
G4_ADDITION = ('Подтверждённый повтор исправления доказанного дефекта (246) не расходует этот предел '
               'и не порождает ARBITRATION_REQUIRED; для нового поиска и спорного/недоказанного '
               'прежний маршрут арбитража сохраняется, accept из исключения не следует.')
# Г-4 мигрирует ТОЛЬКО расширением: каждое прежнее предложение 229 остаётся
# побайтно, добавляется одно предложение 246 (R-0833; блок К-03/К-08 Crit246a).
G4_NEW = G4_OLD + ' ' + G4_ADDITION


def one(text, before, after):
    if text.count(before) != 1:
        raise RuntimeError('MODEL_ANCHOR ' + repr(before[:100]) + ' count=' + str(text.count(before)))
    return text.replace(before, after)


def put(dest, path, text):
    p = dest / path
    p.parent.mkdir(parents=True, exist_ok=True)
    p.write_text(text)


def installation(dest):
    data = subprocess.run(['git', '-C', str(ROOT), 'archive', BASE, 'scripts', 'config',
                           'registry', 'roles', 'ops', 'harness.project.json',
                           'fixtures/freeze_contract'], capture_output=True, check=True).stdout
    dest.mkdir(parents=True)
    with tarfile.open(fileobj=io.BytesIO(data)) as archive:
        archive.extractall(dest, filter='data')
    subprocess.run(['git', 'init', '-q', str(dest)], check=True, capture_output=True)


def reference(dest):
    put(dest, 'scripts/judges_repair.py', (HERE / 'repair_model.py').read_text())
    put(dest, 'config/judges-repair.schema.json', (HERE / 'repair.schema.json').read_text())
    p = dest / 'scripts/judges_policy.py'
    text = p.read_text()
    text = one(text, 'import sys\n', 'import sys\nfrom judges_repair import classify\n')
    text = one(text, '    value = policy(Path(args.repo))\n',
               '    try:\n'
               '        repair_kind = classify(args.repo, args.role, args.object, args.subject, args.repo_id)\n'
               '    except ValueError as error:\n'
               "        print('JUDGES_REPAIR_INVALID ' + str(error))\n"
               '        return 0\n'
               '    value = policy(Path(args.repo))\n')
    text = one(text, "    substantive = sum(s['state'] == 'verdikt_zakommiten' for s in phase)\n",
               "    phase = [s for s in phase if classify(args.repo, args.role, s['object'], args.subject, args.repo_id) != 'repair']\n"
               "    substantive = sum(s['state'] == 'verdikt_zakommiten' for s in phase)\n")
    text = one(text, "    if limit is not None and substantive + (args.phase == 'spawn') > limit:\n",
               "    if repair_kind != 'repair' and limit is not None and substantive + (args.phase == 'spawn') > limit:\n")
    text = one(text, "        print('retry')\n", "        print('repair' if repair_kind == 'repair' else 'retry')\n")
    p.write_text(text)
    p = dest / 'scripts/freeze_contract.sh'
    text = p.read_text()
    anchor = '      _first="$(printf \'%s\\n\' "$_body" | sed -n 1p | tr -d \'\\r\')"\n'
    addition = '''      _repair_object="$(printf '%s\\n' "$_body" | sed -n 's/^OBJECT=//p')"
      if [ -n "$_repair_object" ]; then
        _repair_kind="$(python3 "$SELF_DIR/judges_repair.py" --repo "$ROOT" --subject "$NNN" --role critic --object "$_repair_object" --freeze-contract "$TARGET")" || exit 1
        [ "$_repair_kind" != repair ] || continue
      fi
'''
    p.write_text(one(text, anchor, addition + anchor))
    p = dest / 'scripts/zamok_predmeta.sh'
    text = p.read_text()
    text = one(text,
               '      if [ "$retry_status" = ARBITRATION_REQUIRED ] || [ "$retry_status" = BUDGET_EXHAUSTED ]; then\n'
               '        mutexi_snyat_vse\n'
               '        otp OBJECT_UZHE_SUZHEN "$retry_status repo=$REPO_ID subject=$sv role=$rol object=$obj"\n'
               '      fi\n',
               '      case "$retry_status" in\n'
               '        ARBITRATION_REQUIRED|BUDGET_EXHAUSTED|JUDGES_REPAIR_INVALID*)\n'
               '          mutexi_snyat_vse\n'
               '          otp OBJECT_UZHE_SUZHEN "$retry_status repo=$REPO_ID subject=$sv role=$rol object=$obj"\n'
               '          ;;\n'
               '      esac\n')
    p.write_text(text)
    for role in ROLES:
        p = dest / ('roles/' + role + '.md')
        text = p.read_text()
        if role == 'orchestrator':
            text = one(text, G4_OLD, G4_NEW)
        p.write_text(text + '\n' + HEADING + '\n\n' + NORM + '\n')
    p = dest / 'config/judges-policy.json'
    data = json.loads(p.read_bytes())
    data['norms']['roles/orchestrator.md']['Г-4'] = G4_NEW
    p.write_text(json.dumps(data, ensure_ascii=False, indent=2) + '\n')


# mutant -> (public distinguishing cell, honest neighbor, target, old, new, expected reason)
MUTATIONS = {
    'cap-still-blocks': ('account-critic-repair', 'account-critic-ordinary', 'scripts/judges_policy.py',
        "repair_kind != 'repair' and limit is not None", "limit is not None", 'REPAIR_WARNING'),
    'repair-spends-budget': ('account-history', 'account-critic-ordinary', 'scripts/judges_policy.py',
        "    phase = [s for s in phase if classify(args.repo, args.role, s['object'], args.subject, args.repo_id) != 'repair']\n", '', 'REPAIR_SPENT_BUDGET'),
    'unconditional-allow': ('proof-missing-block', 'proof-valid', 'scripts/judges_repair.py',
        "        raise ValueError('DEFECT_RECORD')", "        return 'repair'", 'PROOF_INVALID'),
    'substring-record': ('proof-substring', 'proof-valid', 'scripts/judges_repair.py',
        "selected = [line for line in lines if line.startswith(prefix)]",
        "selected = [line[line.index(prefix):] for line in lines if prefix in line]", 'PROOF_KIND'),
    'foreign-address': ('proof-foreign-subject', 'proof-valid', 'scripts/judges_repair.py',
        "(subject is not None and row['subjectId'] != subject)", 'False', 'PROOF_INVALID'),
    'foreign-role': ('proof-foreign-role', 'proof-valid', 'scripts/judges_repair.py',
        "proof_role = row['role']", 'proof_role = role', 'PROOF_INVALID'),
    'non-descendant': ('proof-non-descendant', 'proof-valid', 'scripts/judges_repair.py',
        "    require_ancestor(repo, commit, obj)\n", '', 'PROOF_INVALID'),
    'unaddressed-diff': ('proof-unaddressed', 'proof-valid', 'scripts/judges_repair.py',
        "not delta or not delta.issubset(set(defect['paths']))", 'False', 'PROOF_INVALID'),
    'accept-as-proof': ('proof-accept', 'proof-valid', 'scripts/judges_repair.py',
        "lines[:1] != ['FAIL']", 'False', 'PROOF_INVALID'),
    'wrong-author': ('proof-wrong-author', 'proof-valid', 'scripts/judges_repair.py',
        "git(repo, 'show', '-s', '--format=%an', commit).strip() != proof_role", 'False', 'PROOF_INVALID'),
    'unanchored-block': ('proof-block-substring', 'proof-valid', 'scripts/judges_repair.py',
        "    if lines.count(heading) != 1:\n", "    lines = [heading if heading in line else line for line in lines]\n    if lines.count(heading) != 1:\n", 'PROOF_INVALID'),
    'freeze-counts-repair': ('freeze-repair', 'freeze-ordinary-cap', 'scripts/freeze_contract.sh',
        '        [ "$_repair_kind" != repair ] || continue\n', '        :\n', 'FREEZE_REPAIR'),
    'freeze-drops-all': ('freeze-ordinary-cap', 'freeze-one', 'scripts/freeze_contract.sh',
        'if [ "$circles" -ge 3 ]; then', 'if false; then', 'FREEZE_CAP'),
    'g4-subtract-config': ('norm-g4-config', 'account-critic-ordinary', 'config/judges-policy.json',
        G4_NEW, G4_ADDITION, 'G4_MIGRATION_CONFIG'),
    'g4-subtract-role': ('norm-g4-role', 'account-critic-ordinary', 'roles/orchestrator.md',
        G4_NEW, G4_ADDITION, 'G4_MIGRATION_ROLE'),
    'stale-bypass': ('proof-stale-addressed', 'proof-valid', 'scripts/judges_repair.py',
        "raise ValueError('STALE_VERDICT')", 'pass', 'STALE_VERDICT'),
    'freeze-invalid-receipt-bypass': ('freeze-invalid-receipt', 'freeze-repair', 'scripts/freeze_contract.sh',
        '        _repair_kind="$(python3 "$SELF_DIR/judges_repair.py" --repo "$ROOT" --subject "$NNN" --role critic --object "$_repair_object" --freeze-contract "$TARGET")" || exit 1',
        '        _repair_kind="$(python3 "$SELF_DIR/judges_repair.py" --repo "$ROOT" --subject "$NNN" --role critic --object "$_repair_object" --freeze-contract "$TARGET")" || :',
        'FREEZE_INVALID_RECEIPT'),
    'foreign-role-blocks': ('cross-reviewer-after-adversary', 'account-adversary-repair',
        'scripts/judges_repair.py', "    if proof_role != role:\n        return 'ordinary'\n",
        "    if proof_role != role:\n        raise ValueError('ADDRESS')\n", 'CROSS_ROLE_ORDINARY'),
    'any-judge-author': ('proof-judge-author', 'proof-valid', 'scripts/judges_repair.py',
        "git(repo, 'show', '-s', '--format=%an', commit).strip() != proof_role",
        "git(repo, 'show', '-s', '--format=%an', commit).strip() not in ('critic', 'adversary', 'reviewer')",
        'VERDICT_AUTHOR'),
}
for role in ROLES:
    MUTATIONS['norm-' + role] = ('norm-' + role, 'account-critic-ordinary',
                               'roles/' + role + '.md', NORM + '\n', '', 'NORM_MISSING')


def mutate(dest, name):
    _, _, path, old, new, _ = MUTATIONS[name]
    p = dest / path
    p.write_text(one(p.read_text(), old, new))
