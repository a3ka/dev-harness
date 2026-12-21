#!/usr/bin/env bash
# lib_karta_sdachi.sh — ЕДИНЫЙ ИСТОЧНИК грамматики секции «## Карта классов»
# вердикта критика (контракт 193, Л2). Оба потребителя — scripts/check_verdict_karta.sh
# и scripts/check_sdacha.sh (покрытие дельты) — source этот файл; переизобретение
# грамматики в потребителе запрещено (норма единого источника, контракт 193 И7).
#
# НЕ БАРЬЕР: общая библиотека грамматики секции «## Карта классов» (И7) —
# подключается (source) из scripts/check_sdacha.sh и scripts/check_verdict_karta.sh,
# сама не исполняется и кодов возврата не объявляет.
#
# Грамматика (заморожена нормой critic 192/1, roles/critic.md §Связка с автором):
#   секция  — строка, ровно равная «## Карта классов»;
#   строка  — «К-NN: СТАТУС — ХВОСТ», СТАТУС ∈ {чисто, блок, н/п}, ХВОСТ непуст
#             (после снятия хвостовых пробелов); «чисто» без хвоста — отказ
#             «чисто без команды или входа»;
#   ссылка  — самостоятельный статус «без изменений с вызова N» либо
#             «без изменений с предыдущего вызова» (И5): класс наследует
#             статус ТОГО ЖЕ класса целевого вызова; хвост с пояснением после
#             прямого статуса («чисто — без изменений…») остаётся прямым
#             статусом — ссылка только самостоятельная;
#   классов — ровно К-01…К-17, каждый ровно один раз;
#   строки класса вне секции не судятся (проза вердикта вправе упоминать К-NN).
#
# 204 (И2/И3/И4): вызов идентифицируется тройкой (предмет, фаза, номер).
# Фаза выводится из ИМЕНИ файла (karta_faza_puti), не из прозы СУД и не по
# времени коммита. Индекс, раскрытие ссылок и последний FAIL ограничены
# фазой предъявленного вердикта: вызов, живущий только в другой фазе, для
# предъявленного вердикта ОТСУТСТВУЕТ; два разных blob-а одного номера
# внутри одной фазы — по-прежнему отказ «неоднозначный вызов N».
#
# API:
#   karta_stroki <текст-вердикта>
#     rc 0 — карта разобрана; stdout: 17 строк «К-NN<TAB>СТАТУС», где СТАТУС —
#     прямой («чисто»/«блок»/«н/п») либо «ссылка:<номер вызова>»;
#     rc 1 — stdout: одна строка — именованная первая ошибка.
#   karta_proverit <текст-вердикта> [<корень> <путь-вердикта>] [--содержимое]
#     rc 0 — карта валидна и (при наличии ссылок) раскрыта по закоммиченной
#     истории; stdout: 17 строк «К-NN<TAB>СТАТУС» с РАСКРЫТЫМ статусом;
#     rc 1 — stdout: одна строка — именованная первая ошибка. Раскрытие ссылок
#     требует корень и путь предъявленного вердикта (источник — git plumbing
#     достижимого HEAD; рабочий файл и индекс не спрашиваются).
#     232 (И4/И8): с корнем и путём текст предъявленного вердикта читается по его
#     HEAD-blob и разрешается установочным реестром (karta_tekst_bloha); с
#     --содержимое текст УЖЕ разрешён вызывающим по сырым рабочим байтам
#     (karta_tekst_fajla) и повторно по HEAD не читается.
#   karta_poslednij_fail <корень> <путь-вердикта> <текст-вердикта>
#     rc 0 — stdout: полная (раскрытая) карта последнего FAIL той же темы и
#     роли critic — по максимальному номеру вызова, а не по времени коммита и
#     не по номеру версии; пусто, если такого FAIL нет.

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

# 204 (И1): фаза вызова — из ИМЕНИ исторического/предъявленного файла, не из
# прозы СУД и не по времени коммита. База имени — `contracts-<NNN>-v<VERSION>`:
# фаза — захваченная десятичная строка целиком (без ведущих нулей; все нули →
# 0), суффикс после цифрового префикса версии в фазу не входит (`v2d` → 2).
# Имени без версионного префикса — историческая фаза 1.
karta_faza_puti() { # 204: версия имени; без версии — историческая фаза v1.
    local imja="${1##*/}" faza=1
    if [[ "$imja" =~ ^contracts-[0-9]+-v([0-9]+) ]]; then
        faza="${BASH_REMATCH[1]}"
        while [[ "$faza" == 0* ]] && [ "${#faza}" -gt 1 ]; do faza="${faza#0}"; done
    fi
    printf '%s' "$faza"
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

# Ровно одна самостоятельная строка OBJECT=<40 lowercase hex> в тексте вердикта.
# stdout — значение OBJECT; rc 1 — строки нет, их несколько или она не
# самостоятельная (значение — ровно строка, а не её начало). Завершающий CR —
# перевод строки CRLF, а не часть значения (первая строка вердикта при этом
# сравнивается ПОБАЙТОВО, вместе с CR — см. М1 ниже).
karta_object_standalon() {
    local text="$1" stroka chistaya schyot=0 znachenie=''
    while IFS= read -r stroka || [ -n "$stroka" ]; do
        chistaya="${stroka%$'\r'}"
        if [[ "$chistaya" =~ ^OBJECT=([0-9a-f]{40})$ ]]; then
            schyot=$(( schyot + 1 ))
            znachenie="${BASH_REMATCH[1]}"
        fi
    done <<< "$text"
    [ "$schyot" -eq 1 ] || return 1
    printf '%s' "$znachenie"
}

karta_index() { # ROOT, путь предъявленного вердикта, его неизменённый текст
    local root="$1" put="$2" tema f blob telo nom objects stroka faza
    karta_metadannye "$3"
    tema="$K193_TEMA"
    faza="$(karta_faza_puti "$put")"
    K193_POSLED_FAIL=''
    declare -gA K193_TEKST=() K193_BLOB=()
    [ -n "$tema" ] && [ "$K193_ROL" = critic ] || return 0
    local -A videli=()
    local -A put_videli=()
    local -A vvedeno=()
    local -A rodiki=()
    local -A avtor=()
    local -A blob_kommit=()
    local -A blob_avtor=()
    local -A blob_teksta=()
    # Путь введения блоба: путь, по которому introducing-коммит принёс этот
    # блоб. 263 (И3) сверяет его с путём позднего блоба — по нему же ищется
    # Git-rename между ранним и поздним introducing-коммитами.
    local -A blob_put=()
    # Любой путь каталога, по которому блоб встречался в первом обходе:
    # 263 (И1/И5) — запасной источник имени блоба, когда introducing-коммита
    # нет. Имя всегда буквальное (NUL-разделённая запись первого обхода).
    local -A blob_lyuboy=()
    local -A nom_blobov=()
    local -a puti=()
    local -a nom_poryadok=()
    local -a roditeli=()
    local -a bloby=()
    local field meta kommit rod avtor_kommit dst status sostoyanie=meta rest
    local kluc a b ka kb pervaia_a pervaia_b object_a object_b vybrannyy
    local razl_pervykh=0 ranniy_kommit pozdniy_kommit ranniy_put pozdniy_put
    local zapis istok cel svyaz
    local mark=$'\x01KARTA181\x01' rcmark=$'\x01KARTA181RC\x01' rc=0
    # Источники — закоммиченные артефакты critic-каталога предъявленного
    # вердикта и его достижимой из HEAD истории. Один обход git plumbing
    # (`rev-list --objects --full-history` по каталогу) перечисляет блобы
    # файлов каталога по ВСЕЙ достижимой истории, включая стороны слияний:
    # без этого флага git упрощает историю, и на слиянии, где каталог
    # совпадает с одним из родителей, обход идёт только по этому родителю —
    # последний FAIL с другой стороны слияния, достижимый из HEAD, выпадает
    # из индекса (Б-1 Rev193Impl; И5). Состав — тот же, что и поход по
    # коммитам с ls-tree, но без тысяч вызовов plumbing на реальном дереве.
    #
    # 204 (И1/И2/И5): индекс ограничен ФАЗОЙ предъявленного вердикта, а фаза
    # выводится из имени файла. Поэтому сначала собираются исторические ИМЕНА
    # и ПРОИСХОЖДЕНИЕ блобов, и только потом обходятся объекты по выбранным
    # путям: `rev-list --objects` печатает для общего blob-а лишь ОДНО имя,
    # и имя фазы иначе потерялось бы до выбора scope. Один blob вправе носить
    # имена разных фаз — фаза выбирается по именам ДО дедупликации объектов.
    #
    # 181 (М3): ровно ДВА plumbing-обхода истории. Первый —
    # `git log --raw --full-history -m --no-renames` — одним проходом несёт и
    # имена файлов фазы, и данные происхождения блоба (сам introducing-коммит,
    # его РОДИТЕЛИ и имя автора %an): `--raw` вместо голого `--name-only`
    # обогащает тот же обход, а не добавляет третий. Второй —
    # `git rev-list --objects --no-object-names --full-history` по выбранным
    # путям: имена объектов не печатаются (имя с LF иначе обрывается на LF),
    # а путь блоба берётся из первого обхода. ls-tree по каждому коммиту не
    # применяется (frozen 204/1 И5).
    #
    # 181 (М1): из двух РАЗНЫХ blob одного ключа (предмет, фаза, номер вызова)
    # допускается ПОЗДНИЙ, только если introducing-коммиты достижимы из HEAD,
    # имя автора (%an) буквально одинаковое, первые строки побайтно равны
    # (байты до первого LF, включая предшествующий CR), в каждом ровно одна
    # самостоятельная OBJECT=<40 hex> и OBJECT равны, а поздний — потомок
    # раннего. Иначе — прежний отказ «неоднозначный вызов N».
    #
    # 263 (И2/И3): прежний М1 не меняется — при ПОБАЙТНО равных первых строках
    # (включая CR до LF) действует прежнее правило. Единственное новое
    # допустимое неравенство — точная пара байтов «FAIL» и «accept» в любом
    # временном направлении: решение изменилось, значит это авторская
    # редакция ОДНОГО файла, и файловая непрерывность проверяется настоящим
    # Git-rename того же пути (или тем же самым путём), а не вторым обходом
    # истории. Пустая строка, CR-вариант и иное написание/решение этого
    # исключения не получают: строки не нормализуются, отказ прежний.
    #
    # 181 (М2): выбранный блоб становится источником и раскрытия ссылок, и
    # последнего FAIL; исчезнувшие ранние блоки не создают ложного долга.
    while IFS= read -r -d '' field; do
        case "$field" in
            "$mark"*)
                # заголовок коммита: <mark><коммит><US><родители><US><автор>
                rest="${field#"$mark"}"
                kommit="${rest%%$'\x01'*}"
                rest="${rest#*$'\x01'}"
                rod="${rest%%$'\x01'*}"
                rest="${rest#*$'\x01'}"
                avtor_kommit="${rest%$'\x01'}"
                IFS=' ' read -r -a roditeli <<< "$rod"
                rodiki[$kommit]="${#roditeli[@]}"
                [ "${rodiki[$kommit]}" -ge 1 ] || rodiki[$kommit]=1
                avtor[$kommit]="$avtor_kommit"
                sostoyanie=meta
                ;;
            "$rcmark"*)
                rc="${field#*"$rcmark"}"
                break
                ;;
            *)
                if [ "$sostoyanie" = put ]; then
                    # $field — путь записи --raw; $dst/$status — её новый блоб.
                    sostoyanie=meta
                    if [ -z "$dst" ] || [ "$status" = D ]; then continue; fi
                    if [ -z "${put_videli[$field]:-}" ]; then
                        if [[ "$field" == *.md ]] && [ "$(karta_faza_puti "$field")" = "$faza" ]; then
                            put_videli[$field]=1
                            puti+=("$field")
                        else
                            put_videli[$field]=0
                        fi
                    fi
                    [ "${put_videli[$field]}" = 1 ] || continue
                    # Имя блоба — буквальный путь из NUL-разделённой записи
                    # первого обхода: LF внутри имени — данные, а не конец
                    # строки (263 И1/И5).
                    if [ -z "${blob_lyuboy[$dst]:-}" ]; then
                        blob_lyuboy[$dst]="$field"
                    fi
                    # Блоб введён коммитом, только если он отличается от КАЖДОГО
                    # родителя (--raw -m показывает diff к каждому родителю).
                    kluc="$kommit|$field|$dst"
                    vvedeno[$kluc]=$(( ${vvedeno[$kluc]:-0} + 1 ))
                    if [ "${vvedeno[$kluc]}" -eq "${rodiki[$kommit]}" ] \
                       && [ -z "${blob_kommit[$dst]:-}" ]; then
                        blob_kommit[$dst]="$kommit"
                        blob_avtor[$dst]="${avtor[$kommit]}"
                        blob_put[$dst]="$field"
                    fi
                else
                    meta="${field##$'\n'}"
                    sostoyanie=put
                    dst=''
                    status=''
                    if [[ "$meta" =~ ^:([0-7]{6})\ ([0-7]{6})\ ([0-9a-f]{40})\ ([0-9a-f]{40})\ ([A-Z]+)$ ]]; then
                        dst="${BASH_REMATCH[4]}"
                        status="${BASH_REMATCH[5]}"
                    fi
                fi
                ;;
        esac
    done < <( { git -C "$root" log --reverse --topo-order --full-history -m --no-renames \
                    --root --raw --no-abbrev -z --format="$mark%H%x01%P%x01%an%x01" \
                    HEAD -- "${put%/*}/"
                _rc=$?; printf '%s\0' "${rcmark}${_rc}"; } )
    [ "$rc" = 0 ] || return 1
    [ "${#puti[@]}" -gt 0 ] || return 0
    objects="$(git -C "$root" rev-list --objects --no-object-names --full-history HEAD -- "${puti[@]}")" || return 1
    while IFS= read -r stroka; do
        # 263 (И1/И5): имена объектов НЕ печатаются — git печатает имя до
        # первого LF, и путь с LF (LF — допустимый байт имени) потерял бы
        # расширение, а с ним и сам блоб: подмена судьи и исчезнувший FAIL
        # исчезли бы из истории. Путь блоба берётся из ПЕРВОГО обхода
        # (`log --raw -z`, имена NUL-разделённые) — буквально, как байты.
        blob="$stroka"
        f="${blob_put[$blob]:-${blob_lyuboy[$blob]:-}}"
        [ -n "$f" ] || continue                # объект не файла каталога
        [[ "$f" == *.md ]] || continue
        [ -z "${videli[$blob]:-}" ] || continue
        videli[$blob]=1
        # 232 (И4): историческая карта берётся из установочного реестра — только по
        # ТОЧНОМУ исходному blob; не перечисленный blob идёт прежней грамматикой,
        # без нормализующего обхода. Байты читает сам читатель реестра (или Git,
        # если реестра в установке нет) — второго чтения blob здесь нет.
        rc=0
        telo="$(karta_tekst_bloha "$root" "$blob" --historical "${blob_kommit[$blob]:-}" "$f")" || rc=$?
        [ "$rc" != 3 ] || continue
        [ "$rc" = 0 ] || { printf '%s' "$telo"; return 1; }
        karta_metadannye "$telo"
        [ "$K193_TEMA" = "$tema" ] && [ "$K193_ROL" = critic ] \
            && [ -n "$K193_VYZOV" ] || continue
        nom="$K193_VYZOV"
        blob_teksta[$blob]="$telo"
        if [ -z "${nom_blobov[$nom]:-}" ]; then
            nom_poryadok+=("$nom")
            nom_blobov[$nom]="$blob"
        else
            nom_blobov[$nom]="${nom_blobov[$nom]} $blob"
        fi
    done <<< "$objects"
    # М1/М2: по одному блобу на вызов — как прежде; из двух разных — поздний
    # при условиях М1, иначе прежний отказ; больше двух — отказ (выбор не
    # определён).
    for nom in "${nom_poryadok[@]}"; do
        # 263 (И2/И3): «первые строки разошлись» — решение ОДНОГО вызова
        # (предмет, фаза, номер). Флаг живёт внутри пары и сбрасывается на
        # каждой: решение о проверке непрерывности путей вычисляется для
        # КАЖДОГО ключа независимо — равная пара другого вызова не судится
        # проверкой чужой пары.
        razl_pervykh=0
        IFS=' ' read -r -a bloby <<< "${nom_blobov[$nom]}"
        if [ "${#bloby[@]}" -eq 1 ]; then
            vybrannyy="${bloby[0]}"
        elif [ "${#bloby[@]}" -eq 2 ]; then
            a="${bloby[0]}"
            b="${bloby[1]}"
            ka="${blob_kommit[$a]:-}"
            kb="${blob_kommit[$b]:-}"
            if [ -z "$ka" ] || [ -z "$kb" ] \
               || [ "${blob_avtor[$a]}" != "${blob_avtor[$b]}" ]; then
                printf 'неоднозначный вызов %s' "$nom"; return 1
            fi
            pervaia_a="${blob_teksta[$a]%%$'\n'*}"
            pervaia_b="${blob_teksta[$b]%%$'\n'*}"
            if [ "$pervaia_a" != "$pervaia_b" ]; then
                # 263 (И2): из неравных первых строк допустима РОВНО одна пара —
                # побайтные «FAIL» и «accept» в любом временном направлении.
                # Пустая строка, CR-вариант, иное написание или иное решение
                # этого исключения не получают: прежний отказ.
                razl_pervykh=1
                case "$pervaia_a|$pervaia_b" in
                    'FAIL|accept'|'accept|FAIL') : ;;
                    *) printf 'неоднозначный вызов %s' "$nom"; return 1 ;;
                esac
            fi
            object_a="$(karta_object_standalon "${blob_teksta[$a]}")" || object_a=''
            object_b="$(karta_object_standalon "${blob_teksta[$b]}")" || object_b=''
            if [ -z "$object_a" ] || [ -z "$object_b" ] || [ "$object_a" != "$object_b" ]; then
                printf 'неоднозначный вызов %s' "$nom"; return 1
            fi
            # М1: поздний блоб — только СТРОГИЙ потомок раннего; один коммит,
            # введший оба блоба, — не строгий потомок (is-ancestor считает коммит
            # предком самого себя) → прежний отказ, как и при прочих отказах.
            if [ "$ka" = "$kb" ]; then
                printf 'неоднозначный вызов %s' "$nom"; return 1
            fi
            if git -C "$root" merge-base --is-ancestor "$ka" "$kb"; then
                vybrannyy="$b"
            elif git -C "$root" merge-base --is-ancestor "$kb" "$ka"; then
                vybrannyy="$a"
            else
                printf 'неоднозначный вызов %s' "$nom"; return 1
            fi
            if [ "$razl_pervykh" -eq 1 ]; then
                # 263 (И3): изменилось решение — это редакция ОДНОГО файла.
                # Файловая непрерывность: тот же путь либо настоящий Git-rename
                # ровно этого пути между ранним и поздним introducing-коммитами.
                # Переименование ищет сам Git (порог 50%, renameLimit=0, пути
                # читаются NUL-полями как литералы); pathspec до rename-detection
                # не сужает diff, иначе rename выродился бы в add/delete.
                # Копия (источник не удалён) rename не является.
                if [ "$vybrannyy" = "$b" ]; then
                    ranniy_kommit="$ka" pozdniy_kommit="$kb"
                    ranniy_put="${blob_put[$a]:-}" pozdniy_put="${blob_put[$b]:-}"
                else
                    ranniy_kommit="$kb" pozdniy_kommit="$ka"
                    ranniy_put="${blob_put[$b]:-}" pozdniy_put="${blob_put[$a]:-}"
                fi
                svyaz=1
                if [ "$ranniy_put" != "$pozdniy_put" ]; then
                    svyaz=0
                    while IFS= read -r -d '' zapis; do
                        IFS= read -r -d '' istok || break
                        case "$zapis" in
                            R[0-9]*)
                                IFS= read -r -d '' cel || break
                                if [ "$istok" = "$ranniy_put" ] && [ "$cel" = "$pozdniy_put" ]; then
                                    svyaz=1
                                fi ;;
                            C[0-9]*) IFS= read -r -d '' cel || break ;;
                        esac
                    done < <(git -C "$root" -c diff.renameLimit=0 diff --name-status -z \
                        --find-renames=50% "$ranniy_kommit" "$pozdniy_kommit" --)
                fi
                [ "$svyaz" -eq 1 ] || { printf 'неоднозначный вызов %s' "$nom"; return 1; }
            fi
        else
            printf 'неоднозначный вызов %s' "$nom"; return 1
        fi
        # Публичный индекс вызова: выбранный блоб и его текст — состояние,
        # читаемое потребителями библиотеки.
        # shellcheck disable=SC2034
        K193_BLOB[$nom]="$vybrannyy"
        K193_TEKST[$nom]="${blob_teksta[$vybrannyy]}"
        telo="${K193_TEKST[$nom]}"
        if [ "${telo%%$'\n'*}" = FAIL ]; then
            if [ "${#nom}" -gt "${#K193_POSLED_FAIL}" ] \
                || { [ "${#nom}" -eq "${#K193_POSLED_FAIL}" ] && [[ "$nom" > "$K193_POSLED_FAIL" ]]; }; then
                K193_POSLED_FAIL="$nom"
            fi
        fi
    done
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

karta_proverit() { # текст; необязательные ROOT и путь для ссылок; --содержимое
    local ryady telo="$1" blob
    if [ "$#" -ge 3 ]; then
        # 232 (И8): без флага — текст предъявленного HEAD-вердикта, взятый по его
        # blob и разрешённый установочным реестром; с --содержимое — текст УЖЕ
        # разрешён вызывающим по СЫРЫМ рабочим байтам (объекта в Git может ещё не
        # быть), и повторное чтение HEAD не подменяет его.
        case "${4:-}" in
            '') blob="$(git -C "$2" rev-parse "HEAD:$3" 2>/dev/null)" \
                   || { printf 'вердикт не закоммичен (AGENTS п.9): %s нет на HEAD' "$3"; return 1; }
               telo="$(karta_tekst_bloha "$2" "$blob")" || { printf '%s' "$telo"; return 1; } ;;
            --content) : ;;
            *) printf 'неизвестный режим карты: %s' "${4:-}"; return 1 ;;
        esac
    fi
    ryady="$(karta_stroki "$telo")" || { printf '%s' "$ryady"; return 1; }
    if [[ "$ryady" == *$'\tссылка:'* ]]; then
        [ "$#" -ge 3 ] || { printf 'ссылка требует закоммиченного контекста'; return 1; }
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

# 232 (И1): реестр исторических карт — УСТАНОВОЧНЫЙ источник рядом с этой
# библиотекой; проверяемый ROOT, окружение, индекс и рабочий каталог автора
# источником НЕ являются. Второй парсер карты здесь не появляется: реестр даёт
# ДАННЫЕ, а грамматику разбирает прежняя karta_stroki.
K232_SCRIPTS="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)"
K232_KOREN="$(cd "$K232_SCRIPTS/.." && pwd -P)"
K232_POLICY="$K232_KOREN/registry/karta-exceptions.json"

# Текст закоммиченного blob, разрешённый реестром (232 И4). Реестра в
# установке нет — исключений нет: прежняя грамматика, без нормализующего
# обхода. Реестр есть, а читателя нет — установка бита: именованный отказ,
# а не молчаливый обход (fail-closed).
karta_tekst_bloha() {
    if [ ! -e "$K232_POLICY" ]; then
        git -C "$1" cat-file -p "$2"
        return $?
    fi
    [ -r "$K232_SCRIPTS/karta_registry.py" ] \
        || { printf 'KARTA_REGISTRY_INVALID: нет читателя реестра: %s' "$K232_SCRIPTS/karta_registry.py"; return 1; }
    python3 -B "$K232_SCRIPTS/karta_registry.py" "$@"
}

# Текст рабочего файла, разрешённый реестром по blob СЫРЫХ байтов (232 И8).
karta_tekst_fajla() {
    if [ ! -e "$K232_POLICY" ]; then
        cat -- "$2"
        return $?
    fi
    [ -r "$K232_SCRIPTS/karta_registry.py" ] \
        || { printf 'KARTA_REGISTRY_INVALID: нет читателя реестра: %s' "$K232_SCRIPTS/karta_registry.py"; return 1; }
    python3 -B "$K232_SCRIPTS/karta_registry.py" "$1" --file "$2"
}
