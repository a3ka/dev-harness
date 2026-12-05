#!/usr/bin/env bash
# lib_karta_sdachi.sh — ЕДИНЫЙ ИСТОЧНИК грамматики секции «## Карта классов»
# вердикта критика (контракт 193, Л2). Оба потребителя — scripts/check_verdict_karta.sh
# и scripts/check_sdacha.sh (покрытие дельты) — source этот файл; переизобретение
# грамматики в потребителе запрещено (норма единого источника, контракт 193 И7).
#
# Грамматика (заморожена нормой critic 192/1, roles/critic.md §Связка с автором):
#   секция  — строка, ровно равная «## Карта классов»;
#   строка  — «К-NN: СТАТУС — ХВОСТ», СТАТУС ∈ {чисто, блок, н/п}, ХВОСТ непуст
#             (после снятия хвостовых пробелов); «чисто» без хвоста — отказ
#             «чисто без команды или входа»;
#   классов — ровно К-01…К-17, каждый ровно один раз;
#   строки класса вне секции не судятся (проза вердикта вправе упоминать К-NN).
#
# karta_proverit <текст-вердикта>
#   rc 0 — карта валидна; stdout: 17 строк «К-NN<TAB>СТАТУС»;
#   rc 1 — stdout: одна строка — именованная первая ошибка.

karta_stroki() { # Синтаксис один для обеих дверей и исторических карт.
    local v_sekcii=0 videl=() klass status hvost rest stroka i
    local -A vidennye=()
    while IFS= read -r stroka || [ -n "$stroka" ]; do
        stroka="${stroka%$'\r'}"
        if [ "$stroka" = '## Карта классов' ]; then
            [ "$v_sekcii" -eq 0 ] || { printf 'дубль секции «## Карта классов»'; return 1; }
            v_sekcii=1
            continue
        fi
        case "$stroka" in
            '## '*) v_sekcii=0 ;;
        esac
        [ "$v_sekcii" -eq 1 ] || continue
        if [[ "$stroka" =~ ^К-[0-9][0-9] ]]; then
            case "$stroka" in
                'К-'*': '*) : ;;
                *) printf 'строка класса вне грамматики «К-NN: статус — хвост»: %s' "$stroka"; return 1 ;;
            esac
        fi
        case "$stroka" in
            'К-'*': '*)
                klass="${stroka%%:*}"
                if [[ ! "$klass" =~ ^К-(0[1-9]|1[0-7])$ ]]; then
                    printf 'класс вне К-01…К-17: %s' "$klass"
                    return 1
                fi
                if [ -n "${vidennye[$klass]:-}" ]; then
                    printf 'дубль класса: %s' "$klass"
                    return 1
                fi
                vidennye[$klass]=1
                rest="${stroka#*: }"
                case "$rest" in
                    'чисто — '|'блок — '|'н/п — '|'чисто —'|'блок —'|'н/п —')
                        printf '%s: %s без команды или входа' "$klass" "${rest%% — *}"
                        return 1 ;;
                    'без изменений с вызова '*|'без изменений с предыдущего вызова'*)
                        if [[ "$rest" =~ ^без\ изменений\ с\ вызова\ ([0-9]+)([.]|\ —\ .+)?$ ]]; then
                            status="${BASH_REMATCH[1]}"
                            while [[ "$status" == 0* ]]; do status="${status#0}"; done
                            [ -n "$status" ] || { printf '%s: номер вызова вне грамматики' "$klass"; return 1; }
                        elif [[ "$rest" =~ ^без\ изменений\ с\ предыдущего\ вызова([.]|\ —\ .+)?$ ]]; then
                            status="$(karta_predydushchij "$1")" \
                                || { printf '%s: %s' "$klass" "$status"; return 1; }
                        else
                            printf '%s: ссылка вне грамматики' "$klass"; return 1
                        fi
                        videl+=("$klass"$'\t'"ссылка:$status")
                        continue ;;
                    'чисто — '*|'блок — '*|'н/п — '*) : ;;
                    *) printf 'статус вне алфавита (чисто|блок|н/п|ссылка) или нет « — »: %s' "$stroka"; return 1 ;;
                esac
                status="${rest%% — *}"
                hvost="${rest#* — }"
                hvost="${hvost%"${hvost##*[![:space:]]}"}"
                if [ -z "$hvost" ]; then
                    printf '%s: %s без команды или входа' "$klass" "$status"
                    return 1
                fi
                videl+=("$klass"$'\t'"$status")
                ;;
        esac
    done <<< "$1"
    local netu=''
    for ((i = 1; i <= 17; i++)); do
        klass="$(printf 'К-%02d' "$i")"
        [ -n "${vidennye[$klass]:-}" ] || netu="$netu $klass"
    done
    if [ "${#videl[@]}" -ne 17 ] || [ -n "$netu" ]; then
        printf 'карта %d строк: нет:%s' "${#videl[@]}" "${netu:- <дубли>}"
        return 1
    fi
    printf '%s\n' "${videl[@]}"
    return 0
}

# Индекс только достижимых из HEAD артефактов той же темы и роли.
# OBJECT — историческая запись, а НЕ ревизия, откуда следует читать карту.
karta_metadannye() {
    local stroka pole
    K193_TEMA='' K193_VYZOV='' K193_ROL=''
    while IFS= read -r stroka; do
        [[ "$stroka" == 'СУД: '* ]] || continue
        stroka="${stroka#СУД: }"
        local -a polja=()
        IFS=';' read -r -a polja <<< "$stroka"
        for pole in "${polja[@]}"; do
            pole="${pole#"${pole%%[![:space:]]*}"}"
            if [[ "$pole" =~ ^предмет=([0-9]+)$ ]]; then K193_TEMA="${BASH_REMATCH[1]}"; fi
            if [[ "$pole" =~ ^роль=critic$ ]]; then K193_ROL=critic; fi
            if [[ "$pole" =~ ^вызов=([0-9]+)([^0-9].*)?$ ]]; then
                K193_VYZOV="${BASH_REMATCH[1]}"
                while [[ "$K193_VYZOV" == 0* ]]; do K193_VYZOV="${K193_VYZOV#0}"; done
            fi
        done
    done <<< "$1"
}

karta_predydushchij() { # N−1 именно источника строки, не последнего вызова/HEAD.
    local nom nuli='' cifra
    karta_metadannye "$1"
    [ "$K193_ROL" = critic ] && [ -n "$K193_VYZOV" ] \
        || { printf 'предыдущий вызов требует СУД с роль=critic и номером вызова'; return 1; }
    [ "$K193_VYZOV" != 1 ] || { printf 'у вызова 1 нет предыдущего вызова'; return 1; }
    nom="$K193_VYZOV"
    # Номер — десятичная строка без ограничения разрядностью bash.
    while [[ "$nom" == *0 ]]; do nom="${nom%0}"; nuli="${nuli}9"; done
    cifra="${nom: -1}"
    nom="${nom%?}$((cifra - 1))$nuli"
    while [[ "$nom" == 0* ]]; do nom="${nom#0}"; done
    printf '%s' "$nom"
}

karta_index() { # Модель 193 сохраняет фазовый ключ 204 и авторскую правку 181.
    local root="$1" put="$2" tema rows nom blob telo
    karta_metadannye "$3"
    tema="$K193_TEMA"
    K193_POSLED_FAIL=''
    declare -gA K193_TEKST=() K193_BLOB=()
    [ -n "$tema" ] && [ "$K193_ROL" = critic ] || return 0
    rows="$(python3 - "$root" "${put%/*}/" "$put" "$tema" <<'PY_INDEX_181'
import re
import subprocess
import sys
root, directory, current, topic = sys.argv[1:]
def git(*args):
    return subprocess.check_output(['git', '-C', root, *args])
def ancestry(a, b):
    rc = subprocess.run(['git', '-C', root, 'merge-base', '--is-ancestor', a, b], capture_output=True).returncode
    if rc not in (0, 1):
        raise RuntimeError('GIT_ANCESTRY')
    return rc == 0
def phase(name):
    match = re.match(r'contracts-[0-9]+-v([0-9]+)', name.rsplit('/', 1)[-1])
    return str(int(match[1])) if match else '1'
paths, changes, authors, parent_counts = {}, {}, {}, {}
history = git('log', '--reverse', '--topo-order', '--full-history', '-m',
              '--no-renames', '--root', '--raw', '--no-abbrev', '-z',
              '--format=%x00COMMIT181%x00%H%x00%P%x00%an%x00',
              'HEAD', '--', directory)
for record in history.split(b'\0COMMIT181\0')[1:]:
    commit, parents, author, delta = record.split(b'\0', 3)
    authors[commit] = author
    parent_counts[commit] = max(1, len(parents.split()))
    fields = iter(delta.split(b'\0'))
    for field in fields:
        if not field.lstrip(b'\n').startswith(b':'):
            continue
        meta = field.strip().split()
        path = next(fields).decode()
        if not path.endswith('.md') or phase(path) != phase(current):
            continue
        paths[path] = None
        blob = meta[3].decode()
        if meta[4] != b'D':
            key = (commit, path, blob)
            changes[key] = changes.get(key, 0) + 1
origins = {}
for (commit, path, blob), count in changes.items():
    if count == parent_counts[commit]:
        origins.setdefault(blob, []).append(commit)
blobs = {}
objects = git('rev-list', '--objects', '--full-history', 'HEAD', '--', *paths) if paths else b''
seen = set()
for record in objects.splitlines():
    parts = record.split(b' ', 1)
    if len(parts) != 2 or not parts[1].endswith(b'.md'):
        continue
    blob = parts[0].decode()
    if blob in seen:
        continue
    seen.add(blob)
    raw = git('cat-file', '-p', blob).decode()
    records = [line for line in raw.splitlines() if line.startswith('СУД: ')]
    fields = [part.strip() for line in records for part in line[5:].split(';')]
    if 'предмет=' + topic not in fields or 'роль=critic' not in fields:
        continue
    call = next((re.match(r'вызов=([0-9]+)(?:[^0-9].*)?$', f) for f in fields if f.startswith('вызов=')), None)
    if not call or int(call[1]) == 0:
        continue
    number = str(int(call[1]))
    blobs.setdefault(number, {})[blob] = raw
for number, group in blobs.items():
    entries = list(group)
    selected = entries[0]
    if len(entries) > 1:
        valid = len(entries) == 2
        if valid:
            a, b = entries
            ca, cb = origins[a][0], origins[b][0]
            author_a, author_b = authors[ca], authors[cb]
            first_a, first_b = group[a].encode().split(b'\n', 1)[0], group[b].encode().split(b'\n', 1)[0]
            objects_a = [s for s in group[a].splitlines() if re.fullmatch(r'OBJECT=[0-9a-f]{40}', s)]
            objects_b = [s for s in group[b].splitlines() if re.fullmatch(r'OBJECT=[0-9a-f]{40}', s)]
            valid = (author_a == author_b and first_a == first_b
                     and len(objects_a) == len(objects_b) == 1 and objects_a == objects_b)
            if valid and ancestry(ca, cb):
                selected = b
            elif valid and ancestry(cb, ca):
                selected = a
            else:
                valid = False
        if not valid:
            print('неоднозначный вызов ' + number, end='')
            sys.exit(1)
    print(number + '\t' + selected)
PY_INDEX_181
)" || { printf '%s' "$rows"; return 1; }
    while IFS=$'\t' read -r nom blob; do
        [ -n "$nom" ] || continue
        telo="$(git -C "$root" cat-file -p "$blob")" || return 1
        # Публичный словарь индекса, доступный потребителям библиотеки.
        # shellcheck disable=SC2034
        K193_BLOB[$nom]="$blob"
        K193_TEKST[$nom]="$telo"
        if [ "${telo%%$'\n'*}" = FAIL ]; then
            if [ "${#nom}" -gt "${#K193_POSLED_FAIL}" ] \
                || { [ "${#nom}" -eq "${#K193_POSLED_FAIL}" ] && [[ "$nom" > "$K193_POSLED_FAIL" ]]; }; then
                K193_POSLED_FAIL="$nom"
            fi
        fi
    done <<< "$rows"
}

karta_klass() { # класс, статус, стек пар вызов:класс; индекс уже в памяти
    local klass="$1" status="$2" stek="$3" nom ryady k s
    case "$status" in
        ссылка:*)
            nom="${status#ссылка:}"
            case "$stek" in
                *"|$nom:$klass|"*) printf 'цикл ссылок: %s вызов %s' "$klass" "$nom"; return 1 ;;
            esac
            [ -n "${K193_TEKST[$nom]:-}" ] || { printf 'отсутствует вызов %s (%s)' "$nom" "$klass"; return 1; }
            ryady="$(karta_stroki "${K193_TEKST[$nom]}")" || { printf 'вызов %s: %s' "$nom" "$ryady"; return 1; }
            while IFS=$'\t' read -r k s; do
                [ "$k" = "$klass" ] || continue
                karta_klass "$klass" "$s" "$stek|$nom:$klass|"
                return $?
            done <<< "$ryady"
            printf 'вызов %s: нет %s' "$nom" "$klass"; return 1 ;;
        *) printf '%s' "$status" ;;
    esac
}

karta_raskryt() {
    local ryady="$1" klass status resolved nom sledujushchie i=0 result=()
    local -a ochered=("$1")
    local -A videli=()
    # Проверяем всю карту каждого достигнутого источника, а не только класс
    # исходной ссылки. Очередь обходит карты один раз; karta_klass отдельно
    # различает циклы пар вызов/класс, не запрещая честные встречные ссылки.
    while (( i < ${#ochered[@]} )); do
        ryady="${ochered[$i]}"
        i=$((i + 1))
        while IFS=$'\t' read -r klass status; do
            resolved="$(karta_klass "$klass" "$status" '')" || { printf '%s' "$resolved"; return 1; }
            if [ "$i" -eq 1 ]; then
                result+=("$klass"$'\t'"$resolved")
            fi
            case "$status" in
                ссылка:*)
                    nom="${status#ссылка:}"
                    [ -z "${videli[$nom]:-}" ] || continue
                    videli[$nom]=1
                    sledujushchie="$(karta_stroki "${K193_TEKST[$nom]}")" \
                        || { printf 'вызов %s: %s' "$nom" "$sledujushchie"; return 1; }
                    ochered+=("$sledujushchie")
                    ;;
            esac
        done <<< "$ryady"
    done
    printf '%s\n' "${result[@]}"
}

karta_proverit() { # текст; необязательные ROOT и путь для ссылок
    local ryady
    ryady="$(karta_stroki "$1")" || { printf '%s' "$ryady"; return 1; }
    if [[ "$ryady" == *$'\tссылка:'* ]]; then
        [ "$#" -eq 3 ] || { printf 'ссылка требует закоммиченного контекста'; return 1; }
        karta_index "$2" "$3" "$1" || return 1
        karta_raskryt "$ryady"
    else
        printf '%s\n' "$ryady"
    fi
}

karta_poslednij_fail() { # ROOT, путь, текст; полный последний FAIL, не указанный старый accept
    karta_index "$1" "$2" "$3" || return 1
    [ -n "$K193_POSLED_FAIL" ] || return 0
    local ryady
    ryady="$(karta_stroki "${K193_TEKST[$K193_POSLED_FAIL]}")" \
        || { printf 'последний FAIL %s: %s' "$K193_POSLED_FAIL" "$ryady"; return 1; }
    karta_raskryt "$ryady"
}
