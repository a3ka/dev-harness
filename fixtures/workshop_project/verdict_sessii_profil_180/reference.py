#!/usr/bin/env python3
"""180: build an honest control from immutable production, never install it."""
import hashlib
import io
from pathlib import Path
import subprocess
import tarfile

BASE = 'c2478996f5c7210ba3307e5e31ee75dbdc288d7f'
DOOR_HASH = 'e9926eef7c871ca5a4a1f2ce505bb37e42fa37966fb60a11b949b2604bdf4d21'


def replace(text, old, new):
    if text.count(old) != 1:
        raise ValueError('ANCHOR_COUNT ' + repr(old))
    return text.replace(old, new, 1)


RESOLVE = '''  local vbase paths sost
  sost=0; profil_sostoyanie "$REPO" || sost=$?
  case "$sost" in
    0) vbase=verdicts ;;
    2) return 2 ;;
    1)
      paths="$(profile_paths "$REPO")" || return 2
      vbase="$(jq -er '.verdicts | select(type == "string" and length > 0)' <<< "$paths")" || return 2
      case "$vbase" in "$REPO"/*) vbase="${vbase#"$REPO/"}" ;; *) return 2 ;; esac
      ;;
  esac
'''


def honest(text):
    if hashlib.sha256(text.encode()).hexdigest() != DOOR_HASH:
        raise ValueError('BASE_HASH')
    text = replace(text, '  local c path blob sud fields first dir\n',
                   '  local c path blob sud fields first dir\n' + RESOLVE)
    # Three consumers of the SAME resolved directory: name, diff-tree, log.
    old = 'verdicts/"$dir"/contracts-"$1"'
    if text.count(old) != 2:
        raise ValueError('PATH_ANCHOR_COUNT')
    text = text.replace(old, '"$vbase"/"$dir"/contracts-"$1"')
    if text.count('"verdicts/$dir/"') != 2:
        raise ValueError('GIT_PATH_ANCHOR_COUNT')
    text = text.replace('"verdicts/$dir/"', '"$vbase/$dir/"')
    text = replace(text, '    if [ "$verdict_rc" = 0 ]; then\n',
                   '''    if [ "$verdict_rc" = 2 ]; then
      rmdir "$zdir/mutex" 2>/dev/null
      skip 'профиль вердиктов недоступен'
    elif [ "$verdict_rc" = 0 ]; then
''')
    return text


def snapshot(root, destination, env):
    p = subprocess.run(['git', '-C', str(root), 'archive', BASE, 'scripts', 'config',
                        'registry/harness-project.json', 'fixtures/workshop_project/odin_agent_140'],
                       capture_output=True, env=env, timeout=60)
    if p.returncode:
        raise ValueError('SNAPSHOT_UNAVAILABLE ' + p.stderr.decode(errors='replace'))
    with tarfile.open(fileobj=io.BytesIO(p.stdout)) as archive:
        archive.extractall(destination, filter='data')
    door = Path(destination) / 'scripts/zamok_predmeta.sh'
    door.write_text(honest(door.read_text()))
    return door


def mutations():
    # (name, old, replacement, distinguishing cells, honest negative neighbour)
    return (
        ('root-only', RESOLVE, '  local vbase=verdicts\n',
         ('project-accept', 'project-impl-fail'), 'station-accept'),
        ('project-only', '0) vbase=verdicts ;;', '0) vbase=.harness/verdicts ;;',
         ('station-accept', 'station-impl-fail'), 'project-accept'),
        ('configured-root-decoy', 'vbase="${vbase#"$REPO/"}"', 'vbase=verdicts',
         ('project-root-decoy',), 'station-accept'),
        ('silent-invalid', '2) return 2 ;;', '2) vbase=verdicts ;;',
         ('profile-directory', 'profile-dangling'), 'station-accept'),
        ('silent-resolve-failure', 'paths="$(profile_paths "$REPO")" || return 2',
         'paths="$(profile_paths "$REPO")" || { vbase=verdicts; paths="{\\"verdicts\\":\\"$REPO/verdicts\\"}"; }',
         ('profile-broken', 'profile-layer-missing'), 'station-accept'),
        ('swallow-rc2', '[ "$verdict_rc" = 2 ]', '[ "$verdict_rc" = 22 ]',
         ('profile-broken', 'profile-directory'), 'project-absent'),
        ('critic-sol-directory', 'critic|critic-sol) dir=critic', 'critic) dir=critic ;; critic-sol) dir=critic-sol',
         ('project-critic-sol', 'station-critic-sol'), 'project-accept'),
        ('no-author', '[ "$(git -C "$REPO" log -1 --format=%an "$c")" = "$3" ] || continue', ':',
         ('project-wrong-author', 'station-wrong-author'), 'project-accept'),
        ('no-object', 'grep -Fxq "OBJECT=$4" || continue', 'grep -Fxq "OBJECT=$4" || :',
         ('project-wrong-object', 'station-wrong-object'), 'project-accept'),
        ('block-as-verdict', '        return 3\n', '        return 0\n',
         ('project-environment', 'station-environment'), 'project-accept'),
        ('block-without-proof', "grep -Eq '^СРЕДА-RC: ([1-9]|[1-9][0-9]|1[0-9][0-9]|2[0-4][0-9]|25[0-5])$' || continue",
         "grep -Eq '^СРЕДА-RC: ([1-9]|[1-9][0-9]|1[0-9][0-9]|2[0-4][0-9]|25[0-5])$' || :",
         ('project-environment-no-rc', 'station-environment-no-rc'), 'project-environment'),
        ('count-never', '| length\' "$LEDGER" 2>/dev/null', '| 0\' "$LEDGER" 2>/dev/null',
         ('project-round-spent', 'station-round-spent'), 'project-round-abort'),
        ('any-path', 'COMPOSITE_PATH', 'any',
         ('project-suffix-decoy', 'project-prefix-decoy', 'project-nested-decoy'), 'project-accept'),
        ('case-folding', 'COMPOSITE_PATH', 'icase',
         ('project-case-decoy',), 'project-accept'),
        ('no-session', 'grep -Fxq "сессия=$2" || continue', 'grep -Fxq "сессия=$2" || :',
         ('project-wrong-session', 'station-wrong-session'), 'project-accept'),
        ('no-role', 'grep -Fxq "роль=$3" || continue', 'grep -Fxq "роль=$3" || :',
         ('project-wrong-role', 'station-wrong-role'), 'project-accept'),
        ('no-command', "grep -Eq '^СРЕДА-КОМАНДА: .+$' || continue", "grep -Eq '^СРЕДА-КОМАНДА: .+$' || :",
         ('project-environment-no-command', 'station-environment-no-command'), 'project-environment'),
        ('legacy-only', '|"$vbase"/"$dir"/contracts-"$1"-impl-v[0-9]*.md', '',
         ('project-impl-fail', 'station-vyzov'), 'project-accept'),
        ('impl-only', '"$vbase"/"$dir"/contracts-"$1"-v[0-9]*.md|', '',
         ('project-accept', 'station-accept'), 'project-impl-fail'),
    )


def mutate(text, name, old, new):
    if name == 'any-path':
        return text.replace('"$vbase/$dir/"', '.').replace('"$vbase"/"$dir"/contracts-', '*/"$dir"/contracts-')
    if name == 'case-folding':
        text = replace(text, '  local c path blob sud fields first dir\n',
                       '  local c path blob sud fields first dir\n  shopt -s nocasematch\n')
        return text.replace('"$vbase/$dir/"', '":(icase)$vbase/$dir/"')
    return replace(text, old, new)
