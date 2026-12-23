#!/usr/bin/env bash
# Fault only the named tree read; all other operations execute real Git.
set -eu
if [ "${1:-}" = ls-tree ]; then
  case "${FIXTURE_FAULT:?}" in
    all) exit 128 ;;
    station-first)
      if [ "${!#}" = "${FIXTURE_DIR:?}/" ] && mkdir "${FIXTURE_FAULT_MARKER:?}"; then
        exit 128
      fi ;;
    project)
      if [ "${!#}" = ".harness/${FIXTURE_DIR:?}/" ]; then exit 128; fi ;;
  esac
fi
exec "${FIXTURE_REAL_GIT:?}" "$@"
