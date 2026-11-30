#!/usr/bin/env bash
# Reference candidate, not a production file or a byte-for-byte port requirement.
# The caller supplies existing g/bad/razreshil/publication predicates.
pr_refuse() { printf 'PR_WINDOW_%s\n' "$1" >&2; exit 1; }

# Tree absence, read failure, and an existing empty blob are distinct states.
# Globals avoid losing pr_refuse's status in a command-substitution subshell.
# PR_VERDICT_BODY is consumed by the calling frozen CLI.
# shellcheck disable=SC2034
pr_verdict() {
  local tree="$1" path="$2" row record metadata found_path mode type oid extra
  PR_VERDICT_PRESENT=0
  PR_VERDICT_BODY=""
  row="$(mktemp "$ROOT/tmp/pr-verdict.XXXXXX")" || pr_refuse TEMP_UNAVAILABLE
  if ! g ls-tree -r -z --full-tree "$tree" -- ":(literal)$path" > "$row"; then
    rm -f "$row"; pr_refuse TAG_UNREADABLE
  fi
  # Refusal deletes the private temporary and exits; it never rewrites input.
  # shellcheck disable=SC2094
  while IFS= read -r -d '' record; do
    [ "$PR_VERDICT_PRESENT" -eq 0 ] || { rm -f "$row"; pr_refuse TAG_UNREADABLE; }
    case "$record" in *$'\t'*) ;; *) rm -f "$row"; pr_refuse TAG_UNREADABLE ;; esac
    metadata="${record%%$'\t'*}"; found_path="${record#*$'\t'}"
    IFS=' ' read -r mode type oid extra <<< "$metadata"
    if [ "$found_path" != "$path" ] || [ "$type" != blob ] || [ -n "$extra" ] ||
       [[ ! "$oid" =~ ^[0-9a-f]{40,64}$ ]]; then
      rm -f "$row"; pr_refuse TAG_UNREADABLE
    fi
    case "$mode" in 100644|100755) ;; *) rm -f "$row"; pr_refuse TAG_UNREADABLE ;; esac
    PR_VERDICT_PRESENT=1
    PR_VERDICT_BODY="$(g cat-file -p "$oid")" || { rm -f "$row"; pr_refuse TAG_UNREADABLE; }
  done < "$row"
  rm -f "$row"
}

pr_prepare() {
  local shallow remote base head bases c row p
  local merge_mode=-c
  shallow="$(g rev-parse --is-shallow-repository)" || pr_refuse HISTORY_UNREADABLE
  [ "$shallow" = false ] || pr_refuse SHALLOW
  head="$(g rev-parse --verify 'HEAD^{commit}')" || pr_refuse HEAD_UNREADABLE
  base="$(g rev-parse --verify 'refs/remotes/origin/main^{commit}' 2>/dev/null)" || pr_refuse BASE_MISSING
  remote="$(g ls-remote --exit-code origin refs/heads/main)" || pr_refuse ORIGIN_UNAVAILABLE
  [ "$remote" = "$base"$'\trefs/heads/main' ] || pr_refuse BASE_UNTRUSTED
  bases="$(g merge-base --all "$base" "$head")" || pr_refuse BASE_UNRELATED
  case "$bases" in ''|*$'\n'*) pr_refuse BASE_AMBIGUOUS ;; esac
  PR_HEAD="$head"; PR_MAIN="$base"; PR_BASE="$bases"
  PR_COMMITS="$(g rev-list --reverse "$head" --not "$base")" || pr_refuse HISTORY_UNREADABLE
  declare -gA PR_PATHS=() PR_MD=() PR_CHANGE=()
  while IFS= read -r c; do
    [ -n "$c" ] || continue
    # -c lists only paths differing from every parent. Inherited main content
    # is not a new merge edit; every non-main side commit is still in PR_COMMITS.
    row="$(mktemp "$ROOT/tmp/pr-paths.XXXXXX")" || pr_refuse TEMP_UNAVAILABLE
    if ! g diff-tree --root -r "$merge_mode" --no-commit-id --no-renames --name-only -z "$c" > "$row"; then
      rm -f "$row"; pr_refuse DELTA_UNREADABLE
    fi
    while IFS= read -r -d '' p; do
      PR_PATHS["$p"]=1; PR_CHANGE["$c:$p"]=1
    done < "$row"
    if ! g diff-tree --root -r "$merge_mode" --no-commit-id --no-renames --diff-filter=MD --name-only -z "$c" > "$row"; then
      rm -f "$row"; pr_refuse DELTA_UNREADABLE
    fi
    while IFS= read -r -d '' p; do PR_MD["$c:$p"]=1; done < "$row"
    rm -f "$row"
  done <<< "$PR_COMMITS"
  printf 'pr: %s main=%s base=%s head=%s\n' "$PR_NAME" "$PR_MAIN" "$PR_BASE" "$PR_HEAD" >&2
}

# 228 I5: carrier authority is never supplied by the carrier's own TSV data.
# Compare merge results with a main-side parent when present; inherited main
# content is harmless, but keeping own registry against main is an own delta.
pr_owner_carriers() {
  local c parents parent main_parent owner_row p
  local carrier=registry/owner-overrides.tsv
  g rev-parse --verify --quiet refs/tags/ustav/1 >/dev/null || return 0
  while IFS= read -r c; do
    [ -n "$c" ] || continue
    if g merge-base --is-ancestor "$c" refs/tags/ustav/1; then continue; fi
    parents="$(g show -s --format=%P "$c")" || pr_refuse HISTORY_UNREADABLE
    main_parent=""
    case "$parents" in
      *" "*)
        for parent in $parents; do
          if g merge-base --is-ancestor "$parent" "$PR_MAIN"; then main_parent="$parent"; break; fi
        done
        ;;
    esac
    owner_row="$(mktemp "$ROOT/tmp/pr-owner.XXXXXX")" || pr_refuse TEMP_UNAVAILABLE
    if [ -n "$main_parent" ]; then
      if ! g diff-tree -r --no-commit-id --no-renames --name-only -z "$main_parent" "$c" -- "$carrier" > "$owner_row"; then
        rm -f "$owner_row"; pr_refuse DELTA_UNREADABLE
      fi
    elif ! g diff-tree --root -r -c --no-commit-id --no-renames --name-only -z "$c" -- "$carrier" > "$owner_row"; then
      rm -f "$owner_row"; pr_refuse DELTA_UNREADABLE
    fi
    # Refusal unlinks the private input and exits; it never rewrites the stream.
    # shellcheck disable=SC2094
    while IFS= read -r -d '' p; do
      [ "$p" = "$carrier" ] || { rm -f "$owner_row"; pr_refuse DELTA_UNREADABLE; }
      if ! reference_razreshil "$c" "$carrier"; then
        bad "уставной документ изменён без разрешения владельца: $carrier в ${c:0:8}"
      fi
    done < "$owner_row"
    rm -f "$owner_row"
  done <<< "$PR_COMMITS"
  # shellcheck disable=SC2154
  [ "$fails" -eq 0 ]
}

pr_collect() {
  local dir="$1" number="$2" row path tree="${3:-$PR_HEAD}"
  row="$(mktemp "$ROOT/tmp/pr-scope.XXXXXX")" || pr_refuse TEMP_UNAVAILABLE
  if ! g ls-tree -r -z --name-only "$tree" -- "$dir/" > "$row"; then
    rm -f "$row"; pr_refuse SCOPE_UNREADABLE
  fi
  while IFS= read -r -d '' path; do
    case "$path" in "$dir/$number-"*.md) PR_FROZEN_PATHS["$path"]=1 ;; esac
  done < "$row"
  rm -f "$row"
}

pr_files() {
  local p c t n dir tags
  declare -gA PR_FROZEN_PATHS=()
  for p in "${!PR_PATHS[@]}"; do
    case "$p" in
      contracts/*.md|plans/*.md) PR_FROZEN_PATHS["$p"]=1 ;;
      verdicts/critic/contracts-*-v*.md|verdicts/critic/plans-*-v*.md)
        n="${p#verdicts/critic/}"; dir="${n%%-*}"; n="${n#*-}"; n="${n%%-*}"
        pr_collect "$dir" "$n"
        pr_collect "$dir" "$n" "$PR_BASE"
        while IFS= read -r c; do
          [ -z "$c" ] || pr_collect "$dir" "$n" "$c"
        done <<< "$PR_COMMITS"
        ;;
    esac
  done
  # A tag anchored on an own PR commit is itself in scope even when that commit
  # only added a verdict/code. Tags anchored exclusively on main are not.
  tags="$(g for-each-ref --format='%(refname)' refs/tags/frozen/)" || pr_refuse TAGS_UNREADABLE
  while IFS= read -r t; do
    [ -n "$t" ] || continue
    c="$(g rev-parse --verify "$t^{commit}")" || pr_refuse TAG_UNREADABLE
    case $'\n'"$PR_COMMITS"$'\n' in *$'\n'"$c"$'\n'*)
      n="${t#refs/tags/frozen/}"; dir="${n%%/*}"; n="${n#*/}"; n="${n%%/*}"
      pr_collect "$dir" "$n" "$c"
      ;;
    esac
  done <<< "$tags"
  for p in "${!PR_FROZEN_PATHS[@]}"; do
    printf '%s\n' "$p"
  done | LC_ALL=C sort
}

pr_tags() {
  local t dir n f found tags
  tags="$(g for-each-ref --format='%(refname)' refs/tags/frozen/)" || pr_refuse TAGS_UNREADABLE
  while IFS= read -r t; do
    [ -n "$t" ] || continue
    n="${t#refs/tags/frozen/}"; dir="${n%%/*}"; n="${n#*/}"; n="${n%%/*}"
    found=0
    while IFS= read -r f; do
      case "$f" in "$dir/$n-"*.md) found=1 ;; esac
    done < "$TMP/files"
    [ "$found" -eq 0 ] || printf '%s\n' "$t"
  done <<< "$tags"
}

pr_changes() {
  local c
  while IFS= read -r c; do
    [ -n "$c" ] || continue
    [ -n "${PR_CHANGE[$c:$f]+set}" ] || continue
    # vmax belongs to the calling frozen guard's artifact loop.
    # shellcheck disable=SC2154
    if g merge-base --is-ancestor "$c" "refs/tags/frozen/$dir/$NNN/$vmax"; then continue; fi
    printf '%s\n' "$c"
  done <<< "$PR_COMMITS"
}

pr_charter() {
  local c p since n publication_rc membership_rc
  g rev-parse --verify --quiet refs/tags/ustav/1 >/dev/null || skip 'устав не введён'
  while IFS= read -r c; do
    [ -n "$c" ] || continue
    for p in "${!PR_PATHS[@]}"; do
      [ "$p" != registry/owner-overrides.tsv ] || continue
      [ -n "${PR_MD[$c:$p]+set}" ] || continue
      membership_rc=0; is_charter_path "$p" "$ROOT" || membership_rc=$?
      [ "$membership_rc" -ne 2 ] || pr_refuse SCOPE_UNREADABLE
      [ "$membership_rc" -eq 0 ] || continue
      case "$p" in
        AGENTS.md|ROADMAP.md) since=refs/tags/ustav/1 ;;
        *) n="${p##*/}"; n="${n%%-*}"; since="refs/tags/frozen/${p%%/*}/$n/1" ;;
      esac
      if g merge-base --is-ancestor "$c" "$since"; then continue; fi
      if razreshil "$c" "$p"; then
        ok "уставной документ изменён с разрешения владельца: $p в ${c:0:8}"
      else
        publication_rc=0; charter_frozen_publication "$c" "$p" "$ROOT" || publication_rc=$?
        if [ "$publication_rc" -eq 0 ]; then
          ok "уставной документ внесён публикацией заморозки: $p в ${c:0:8}"
        elif [ "$publication_rc" -eq 2 ]; then
          bad "не могу проверить публикацию заморозки: $p в ${c:0:8}"
        else
          bad "уставной документ изменён без разрешения владельца: $p в ${c:0:8}"
        fi
      fi
    done
  done <<< "$PR_COMMITS"
  # fails is the existing caller-owned guard counter.
  # shellcheck disable=SC2154
  [ "$fails" -eq 0 ]
}
