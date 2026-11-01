#!/usr/bin/env bash
set -euo pipefail
src="${OPS_SERVER_SRC:?}/user"
dst="${OPS_SERVER_BIN_DST:?}"
case "${1:-}" in
  user)
    mkdir -p "$dst"
    cp "$src/orch-loop" "$dst/orch-loop"
    chmod 755 "$dst/orch-loop"
    rm -rf "$dst/dvojniki-strogo"
    cp -R "$src/dvojniki" "$dst/dvojniki-strogo"
    for f in "$dst"/dvojniki-strogo/*; do chmod 755 "$f"; done
    ;;
  verify)
    cmp -s "$src/orch-loop" "$dst/orch-loop" || { echo 'ОТКАЗ: расхождение orch-loop' >&2; exit 1; }
    for f in "$src"/dvojniki/*; do
      cmp -s "$f" "$dst/dvojniki-strogo/${f##*/}" || { echo "ОТКАЗ: расхождение ${f##*/}" >&2; exit 1; }
      [ -x "$dst/dvojniki-strogo/${f##*/}" ] || { echo "ОТКАЗ: mode-only дрейф ${f##*/}" >&2; exit 1; }
    done
    ;;
  *) echo 'NOT_IMPLEMENTED: user|verify' >&2; exit 2 ;;
esac
