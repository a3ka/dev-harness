#!/usr/bin/env bash
# Fault only object-tree reads; every other operation is the real Git binary.
set -eu
if [ "${1:-}" = ls-tree ]; then
  exit 128
fi
exec "${FIXTURE_REAL_GIT:?}" "$@"
