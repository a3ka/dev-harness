#!/usr/bin/env bash
# ПРИЧИНА: контракт-ссылка 999 не разрешается
# ОКРУЖЕНИЕ: PATH=$WORK/shim:$PATH
# Регрессия: найденный тег 086 обязан разрешаться и при разорванной выдаче
# for-each-ref (>4096 байт). Пауза после первого блока даёт grep -q закрыть
# pipe до записи остатка; pipefail прежде превращал совпадение в отказ.
# PATH объявлен и для раннера: он запускает настоящий барьер вне процесса кейса.
# Без contracts/086-*.md зелёный контроль проверяет именно разрешение по тегу.
set -euo pipefail

real_git="$(command -v git)"
cd "$WORK"
git init -q .
git config user.email "fixture@test"
git config user.name "fixture"
git config commit.gpgsign false
git config core.hooksPath /dev/null
mkdir -p "$WORK/verdicts/arbitration" "$WORK/shim"
printf '## Решение по 086\n' > "$WORK/verdicts/arbitration/086-test.md"
git add verdicts/
git commit -q -m "arbitration contract 086, resolved only by tag"
for ((n = 1; n <= 300; n++)); do
  git tag "$(printf 'id/CONTRACT/%03d' "$n")"
done
tags="$("$real_git" for-each-ref --format='%(refname:short)' refs/tags/id/CONTRACT/)"
if [ "${#tags}" -le 4096 ]; then
  printf 'fixture: tag output must exceed 4096 bytes\n' >&2
  exit 1
fi

{
  printf '#!/usr/bin/env bash\nset -euo pipefail\nreal_git=%q\n' "$real_git"
  cat <<'SHIM'
for_each_ref=0
contract_refs=0
for arg in "$@"; do
  case "$arg" in
    for-each-ref) for_each_ref=1 ;;
    refs/tags/id/CONTRACT/) contract_refs=1 ;;
  esac
done
if [ "$for_each_ref" -eq 1 ] && [ "$contract_refs" -eq 1 ]; then
  tmp="$(mktemp "${0%/*}/refs.XXXXXX")"
  trap 'rm -f "$tmp"' EXIT
  "$real_git" "$@" > "$tmp"
  head -c 4096 "$tmp"
  sleep 0.5
  tail -c +4097 "$tmp"
else
  exec "$real_git" "$@"
fi
SHIM
} > "$WORK/shim/git"
chmod +x "$WORK/shim/git"

rc=0
out="$(PATH="$WORK/shim:$PATH" "$BARRIER" "$WORK" 2>&1)" || rc=$?
printf '%s\n' "$out"
if [ "$rc" -ne 0 ]; then
  printf 'fixture: existing contract tag 086 must resolve (expected rc 0, got %s)\n' "$rc" >&2
  exit 1
fi

# Настоящее отсутствие обязано остаться красным, а не теряться вместе с SIGPIPE.
printf '## Решение по отсутствующему 999\n' > "$WORK/verdicts/arbitration/999-x.md"
git add verdicts/
git commit -q -m "arbitration contract 999 is absent"
rc=0
out="$(PATH="$WORK/shim:$PATH" "$BARRIER" "$WORK" 2>&1)" || rc=$?
printf '%s\n' "$out"
if [ "$rc" -ne 1 ]; then
  printf 'fixture: missing contract 999 must be rejected (expected rc 1, got %s)\n' "$rc" >&2
  exit 1
fi
expected='  FAIL контракт-ссылка 999 не разрешается (нет id/CONTRACT/999 и нет contracts/999-*.md): verdicts/arbitration/999-x.md'
grep -Fxq -- "$expected" <<<"$out"
