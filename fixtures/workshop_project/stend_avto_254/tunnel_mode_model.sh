#!/usr/bin/env bash
# Honest И11 permission model; never installed. Only synthetic operator input.
set -euo pipefail
mapfile -t fields < <(python3 -c 'import json,os; d=json.load(open(os.environ["STEND_AVTO_DEPLOY"])); print(d["tunnelId"]); print(d["tunnelTokenFile"])')
tunnel_id="${fields[0]}"
token_file="${fields[1]}"
mode="$(stat -c %a -- "$token_file")"
if (( (8#$mode & 8#077) != 0 )); then
  printf 'ОТКАЗ: файл токена tunnel доступен не только владельцу\n' >&2
  exit 2
fi
exec cloudflared tunnel --no-autoupdate --token-file "$token_file" run "$tunnel_id"
