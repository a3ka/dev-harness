#!/usr/bin/env python3
"""247: honest done-registry model, canonical schema and addressed deceptive stabs.

Единственный источник всех наблюдаемых связей (Н-39): модель = production
scripts/done_contract.sh на BASE плюс адресный механизм 247; стабы — по одному
дефекту, привязанному к ветви, где дефект НАБЛЮДАЕМ. Проза контракта носителей
не порождает."""
import hashlib
import json
import subprocess
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
BASE = '0217bfc6a1c922a98ae27b4216284aa7677f2f63'

# ── 247: загрузчик реестра исторических нечисловых меток (вставка перед 224) ──
LOADER = '''# ── 247: РЕЕСТР ИСТОРИЧЕСКИХ НЕЧИСЛОВЫХ МЕТОК ВЫЗОВА (m4510) ──────────────────
# Источник — опубликованный origin/main УСТАНОВКИ (корень git -C SELF_DIR),
# НЕ рабочее дерево установки, НЕ индекс, НЕ HEAD/дерево проверяемого ROOT и
# НЕ env: запись реестра публикуется штатным review (232 И1), автор
# проверяемого вердикта её себе не выписывает. Реестр — СУЩЕСТВУЮЩИЙ
# registry/karta-exceptions.json контракта 232, тот же формат записей; done
# читает из записи ТОЛЬКО поля blob и call. Любая неудача — нет origin/main,
# не читается, битый JSON, повтор ключа JSON, дубль blob, не прошла схема —
# исключений нет ВООБЩЕ: fail-closed к прежнему отказу VERDICT_ROUND_CONFLICT.
# Числовые метки реестр не читают вовсе (прежний путь без изменений).
_registry_loaded=0
_registry_rows=''
_load_registry() {
  [ "$_registry_loaded" -eq 0 ] || return 0
  _registry_loaded=1
  local __root='' __file='' __schema='' __dups=''
  __root="$(git -C "$SELF_DIR" rev-parse --show-toplevel 2>/dev/null)" || return 0
  [ -n "$__root" ] || return 0
  _new_done_tmp || return 0
  __file="$_DONE_TMP_LAST"
  _new_done_tmp || return 0
  __schema="$_DONE_TMP_LAST"
  git -C "$__root" show 'origin/main:registry/karta-exceptions.json' > "$__file" 2>/dev/null || return 0
  git -C "$__root" show 'origin/main:registry/karta-exceptions.schema.json' > "$__schema" 2>/dev/null || return 0
  python3 - "$__file" <<'PY_247_REGISTRY_KEYS' >/dev/null 2>&1 || return 0
import json
import sys


def unique(pairs):
    obj = dict(pairs)
    if len(obj) != len(pairs):
        raise ValueError("duplicate registry key")
    return obj


with open(sys.argv[1], encoding="utf-8") as stream:
    json.load(stream, object_pairs_hook=unique)
PY_247_REGISTRY_KEYS
  VALIDATE_STD_PINS="$__root/ops/server/validators.tsv" bash "$SELF_DIR/validate_std.sh" json "$__schema" "$__file" >/dev/null 2>&1 || return 0
  _registry_rows="$(jq -r '.exceptions[] | [.blob, .call] | @tsv' "$__file" 2>/dev/null)" || { _registry_rows=''; return 0; }
  __dups="$(printf '%s\\n' "$_registry_rows" | awk -F'\\t' 'seen[$1]++ {d=1} END {print d+0}')"
  [ "$__dups" -eq 0 ] || _registry_rows=''
  return 0
}

'''

# ── ветвь «вызов=»: производство (BASE) и модель 247 ──────────────────────────
BRANCH_OLD = '''            token="${token#SANKCIJA }"
            token="${token%% *}"
            [ -z "$call" ] || die "done: VERDICT_ROUND_CONFLICT: $role: $f"
            [[ "$token" =~ ^([1-9][0-9]*)(/([1-9][0-9]*))?$ ]] \\
              || die "done: VERDICT_ROUND_CONFLICT: $role: $f"
'''
BRANCH_NEW = '''            token="${token#SANKCIJA }"
            token="${token%% *}"
            [ -z "$call" ] || die "done: VERDICT_ROUND_CONFLICT: $role: $f"
            if ! [[ "$token" =~ ^([1-9][0-9]*)(/([1-9][0-9]*))?$ ]]; then
              # 247: историческая нечисловая метка вызова получает номер
              # ТОЛЬКО из записи реестра 232 по ТОЧНОМУ git blob-у носителя
              # на HEAD. Запись обязана назвать call, равный номеру вызова
              # в имени носителя, — эту сверку делают прежние проверки ниже
              # (legacy/explicit против declared), без ослабления. Формы,
              # которые вызова в имени не объявляют (plain), исключением
              # не покрываются. Нет записи/битый реестр/нет origin/main/
              # нет точного совпадения — прежний отказ VERDICT_ROUND_CONFLICT.
              if [ "$plain" -eq 1 ] || [ -z "$declared" ]; then
                die "done: VERDICT_ROUND_CONFLICT: $role: $f"
              fi
              _load_registry
              _reg_call=''
              if [ -n "$_registry_rows" ]; then
                _reg_blob="$(git -C "$ROOT" rev-parse --verify --quiet "HEAD:$f" 2>/dev/null || true)"
                if [ -n "$_reg_blob" ]; then
                  _reg_call="$(printf '%s\\n' "$_registry_rows" | awk -F'\\t' -v b="$_reg_blob" '$1 == b {print $2; exit}')"
                fi
              fi
              [ -n "$_reg_call" ] || die "done: VERDICT_ROUND_CONFLICT: $role: $f"
              token="$_reg_call"
              [[ "$token" =~ ^([1-9][0-9]*)(/([1-9][0-9]*))?$ ]] \\
                || die "done: VERDICT_ROUND_CONFLICT: $role: $f"
            fi
'''

# ── канон схемы реестра 247: ЕДИНСТВЕННАЯ дельта к production-схеме — map
# необязателен (запись без map — исключение только для done; запись 178 с
# map остаётся валидной). Всё прочее — побайтово смысл production-схемы 232.
SCHEMA_247 = {
    "$schema": "https://json-schema.org/draft/2020-12/schema",
    "type": "object", "additionalProperties": False,
    "required": ["version", "exceptions"],
    "properties": {
        "version": {"const": 1},
        "exceptions": {
            "type": "array",
            "items": {
                "type": "object", "additionalProperties": False,
                "required": ["blob", "call", "reason", "author", "date", "owner_ref"],
                "properties": {
                    "blob": {"type": "string", "minLength": 40, "maxLength": 40,
                             "pattern": "^[0-9a-f]{40}$"},
                    "call": {"type": "string", "pattern": "^[1-9][0-9]*$",
                             "not": {"pattern": "[^0-9]"}},
                    "map": {"type": "array", "minItems": 17, "maxItems": 17,
                            "items": {"type": "string",
                                      "pattern": "^К-(0[1-9]|1[0-7]): [^\\r\\n]+$"}},
                    "reason": {"type": "string", "minLength": 1},
                    "author": {"type": "string", "minLength": 1},
                    "date": {"type": "string", "minLength": 10, "maxLength": 10,
                             "pattern": "^[0-9]{4}-[0-9]{2}-[0-9]{2}$"},
                    "owner_ref": {"type": "string", "minLength": 6, "maxLength": 6,
                                  "pattern": "^R-[0-9]{4}$"}
                }
            }
        }
    }
}
LOOKUP_BLOCK = '''              if [ "$plain" -eq 1 ] || [ -z "$declared" ]; then
                die "done: VERDICT_ROUND_CONFLICT: $role: $f"
              fi
              _load_registry
              _reg_call=''
              if [ -n "$_registry_rows" ]; then
                _reg_blob="$(git -C "$ROOT" rev-parse --verify --quiet "HEAD:$f" 2>/dev/null || true)"
                if [ -n "$_reg_blob" ]; then
                  _reg_call="$(printf '%s\\n' "$_registry_rows" | awk -F'\\t' -v b="$_reg_blob" '$1 == b {print $2; exit}')"
                fi
              fi
              [ -n "$_reg_call" ] || die "done: VERDICT_ROUND_CONFLICT: $role: $f"
              token="$_reg_call"
'''
PLAIN_GUARD = '''              if [ "$plain" -eq 1 ] || [ -z "$declared" ]; then
                die "done: VERDICT_ROUND_CONFLICT: $role: $f"
              fi
'''
DUP_CHECK = '''  __dups="$(printf '%s\\n' "$_registry_rows" | awk -F'\\t' 'seen[$1]++ {d=1} END {print d+0}')"
  [ "$__dups" -eq 0 ] || _registry_rows=''
'''

# Один дефект — один стаб; клетка = вход, на котором дефект наблюдаем (Н-39).
MUTATIONS = {
    'no-registry-lookup': (
        LOOKUP_BLOCK,
        '              die "done: VERDICT_ROUND_CONFLICT: $role: $f"\n'
        '              token="$token"\n',
        ['hit-review', 'hit-adversary']),
    'prefix-match': (
        "-v b=\"$_reg_blob\" '$1 == b {print $2; exit}'",
        "-v b=\"$_reg_blob\" 'substr($1, 1, 8) == substr(b, 1, 8) {print $2; exit}'",
        ['prefix-blob-review']),
    'case-insensitive': (
        "-v b=\"$_reg_blob\" '$1 == b {print $2; exit}'",
        "-v b=\"$_reg_blob\" 'tolower($1) == tolower(b) {print $2; exit}'",
        ['uppercase-blob-review']),
    'worktree-registry': (
        "git -C \"$__root\" show 'origin/main:registry/karta-exceptions.json' > \"$__file\" 2>/dev/null || return 0",
        'cat "$__root/registry/karta-exceptions.json" > "$__file" 2>/dev/null || return 0',
        ['worktree-registry-review']),
    'subject-registry': (
        "git -C \"$__root\" show 'origin/main:registry/karta-exceptions.json' > \"$__file\" 2>/dev/null || return 0",
        'git -C "$ROOT" show "HEAD:registry/karta-exceptions.json" > "$__file" 2>/dev/null || return 0',
        ['subject-registry-review']),
    'call-mismatch-allowed': (
        '              token="$_reg_call"\n',
        '              token="$_reg_call"\n'
        '              declared=\'\'\n'
        '              legacy=0\n',
        ['call-mismatch-review']),
    'plain-covered': (
        PLAIN_GUARD,
        '              if false; then\n'
        '                die "done: VERDICT_ROUND_CONFLICT: $role: $f"\n'
        '              fi\n',
        ['plain-marker-review']),
    'duplicate-allowed': (
        DUP_CHECK,
        '  :  # 247 стаб: дубли blob допускаются\n',
        ['duplicate-blob-review']),
    'duplicate-key-allowed': (
        '  python3 - "$__file" <<\'PY_247_REGISTRY_KEYS\' >/dev/null 2>&1 || return 0\n',
        '  : <<\'PY_247_REGISTRY_KEYS\'\n',
        ['duplicate-key-registry']),
}


def one(text, old, new):
    if text.count(old) != 1:
        raise RuntimeError('ANCHOR ' + repr(old[:60]) + ': ' + str(text.count(old)))
    return text.replace(old, new)


def blob(ref, path):
    return subprocess.run(['git', '-C', str(ROOT), 'show', ref + ':' + path],
                          capture_output=True, check=True).stdout


def reference():
    text = blob(BASE, 'scripts/done_contract.sh').decode()
    marker = '# ── 224: ВЫБОР СВЕЖЕГО ВЕРДИКТА ПО КРУГУ'
    if text.count(marker) != 1:
        raise RuntimeError('HEADER ' + str(text.count(marker)))
    text = one(text, marker, LOADER + marker)
    text = one(text, BRANCH_OLD, BRANCH_NEW)
    return one(text, '#!/usr/bin/env bash\n',
               '#!/usr/bin/env bash\n# shellcheck disable=SC2030,SC2031,SC2034,SC2295,SC1010\n')


def main():
    import sys
    sys.dont_write_bytecode = True
    from probe import CASES
    model = reference()
    carriers = {'model/done_contract.sh': model.encode(),
                'model/karta-exceptions.schema.json':
                    (json.dumps(SCHEMA_247, ensure_ascii=False, indent=2) + '\n').encode()}
    links = []
    for name, (old, new, cells) in MUTATIONS.items():
        mutated = one(model, old, new)
        if name == 'case-insensitive':
            # Дефект класса «регистронезависимая идентичность» наблюдаем только
            # на записи с UPPERCASE-blob: схема её отвергает, поэтому дефектный
            # читатель обязан и схему пропустить — один связный дефект, две правки.
            mutated = one(mutated,
                          'VALIDATE_STD_PINS="$__root/ops/server/validators.tsv" bash "$SELF_DIR/validate_std.sh" json "$__schema" "$__file" >/dev/null 2>&1 || return 0',
                          ':  # 247 стаб: схема пропущена\n')
        path = 'stabs/' + name + '/done_contract.sh'
        carriers[path] = mutated.encode()
        for cell in cells:
            if cell not in CASES:
                raise RuntimeError('UNKNOWN_CASE ' + cell)
            links.append({'stab': path, 'case': cell})
    for path, content in carriers.items():
        dest = HERE / path
        dest.parent.mkdir(parents=True, exist_ok=True)
        dest.write_bytes(content)
    (HERE / 'source.json').write_text(json.dumps(
        {'base': BASE, 'kletki': len(CASES),
         'nositeli': {p: hashlib.sha256(c).hexdigest() for p, c in carriers.items()},
         'stab_vhod': links}, indent=2) + '\n')
    (HERE / 'stabs.tsv').write_text(''.join(x['stab'] + '\t' + x['case'] + '\n' for x in links))
    print('NOSITELI', len(carriers), 'STABY', len(MUTATIONS), 'SVJAZI', len(links))


if __name__ == '__main__':
    main()
