"""140/7: only the 21 pre-235 refusal cells change their live-door oracle.

The historical --model/--stabs reference remains pre-235. The live CI path and
--closure-stabs use these same migrated cells; bindings are executable data.
"""
import shutil
import tempfile
from pathlib import Path

CELLS = (
    'k03b01-profil-dangl-symlink',
    'k03b02-profil-cikl-symlink',
    'k03b03-profil-katalog',
    'k03b04-profil-symlink-na-katalog',
    'k03b05-profil-bez-prav',
    'n01-registry-dangling',
    'n02-registry-cycle',
    'n03-registry-external-symlink',
    'n04-parent-dangling',
    'n05-parent-cycle',
    'n10-registry-dir-chmod000',
    'n11-registry-empty-string',
    'n12-registry-number',
    'n13-registry-array',
    'n14-registry-dotdot',
    'n15-registry-absolute-outside',
    'n17-profile-dangling',
    'n18-profile-invalid-json',
    'n21-registry-regular-file',
    'r14-profile-broken-pauza',
    'r15-profile-broken-bez-pauzy',
)


def refusal(p, result, world, before):
    """Frozen 235 И1: exact rc/stdout/stderr, with the old state oracle intact."""
    return [p.k_rc(result, 1, 'closure-235'),
            None if result.stdout == '' else 'closure-235: stdout не пуст',
            None if result.stderr == 'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN: 140\n'
            else 'closure-235: нет точного отказа: %r' % result.stderr,
            p.k_net_startov(world, 'closure-без-START/override'),
            None if p.snimok_fajlov(world.sost) == before
            else 'closure-235: отказ изменил состояние']


def mutations(z):
    return {
        'closure-old-order': lambda text: z(
            text,
            '      _closed_out="$(bash "$_closed_door" --repo "$REPO" --subject "${s#ok:}" 2>&1)" || _closed_rc=$?',
            '      _closed_out="ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра паузы предмета 140 не удостоверен"; _closed_rc=1'),
        'closure-truncated-refusal': lambda text: z(
            text,
            'printf \'%s\\n\' "$_closed_line" >&2; exit 1 ;;',
            'printf \'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN\\n\' >&2; exit 1 ;;'),
    }


# Н-39: each mutation is judged on every migrated input, never a union case.
BINDINGS = {name: CELLS for name in mutations(None)}
STAB_STDERR = {
    'closure-old-order': ('ОТКАЗ: PROFIL_NEDOSTUPEN: путь реестра паузы '
                          'предмета 140 не удостоверен\n'),
    'closure-truncated-refusal': 'ОТКАЗ: REESTR_ZAKRYTIJ_NEDOSTUPEN\n',
}


def stabs(p, cases):
    door = p.SUBJEKT_DVERI
    if not door.is_file():
        print('SUBJECT_ABSENT: %s' % door)
        return 1
    if not CELLS or not set(CELLS) <= set(cases):
        return p.oshibka_orakula('closure-235: пустые/неизвестные связи')
    # Honest original and identical installed copy must both pass first.
    base = door.read_text(encoding='utf-8')
    with tempfile.TemporaryDirectory(prefix='odin140-closure-') as tmp:
        root = Path(tmp)
        for rel in ('scripts/check_closed_subject.sh',
                    'scripts/lib_closed_subject.sh', 'scripts/next_id.sh',
                    'scripts/profile_resolver.sh', 'scripts/judges_policy.py',
                    'config/judges-policy.json'):
            target = root / rel
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(p.REEPOR / rel, target)
        copy = root / 'scripts/zamok_predmeta.sh'
        copy.write_text(base, encoding='utf-8')
        for control in (door, copy):
            for cell in CELLS:
                problems = p.progon(control, cell, cases[cell]['run'])
                if problems:
                    print('CLOSURE_CONTROL %s %s: %s' %
                          (control, cell, '; '.join(problems)))
                    return 2
        print('CLOSURE_CONTROL CELLS=%d COPIES=2 KRASNYH=0' % len(CELLS))
        links = alive = 0
        for name, mutate in mutations(p._z).items():
            try:
                copy.write_text(mutate(base), encoding='utf-8')
            except RuntimeError as error:
                return p.oshibka_orakula(str(error))
            syntax = p.run([p.BASH, '-n', str(copy)])
            if syntax.returncode:
                print('STAB_SYNTAX_INVALID: %s' % syntax.stderr)
                return 2
            for cell in BINDINGS[name]:
                problems = p.progon(copy, cell, cases[cell]['run'])
                links += 1
                if p.POLICY_OTKAZ_ZAKAZ in problems:
                    return p.oshibka_orakula('closure-235: отказ среды стаба')
                # Require the declared mutant result, not a syntax/runtime
                # failure which merely happens to make the cell red.
                if p.STDERKI_DVERI != [STAB_STDERR[name]]:
                    return p.oshibka_orakula(
                        'closure-235: неверное предъявление %s/%s: %r' %
                        (name, cell, p.STDERKI_DVERI))
                if not problems:
                    alive += 1
                    print('STAB_ZHIV: %s %s' % (name, cell))
                else:
                    print('CLOSURE_STAB %s %s KRASEN: %s' %
                          (name, cell, '; '.join(problems)))
        print('CLOSURE_SVJAZI %d ZHIVYH %d' % (links, alive))
        return int(alive != 0)
