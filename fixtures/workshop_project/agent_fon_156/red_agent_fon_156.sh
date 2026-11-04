#!/usr/bin/env bash
# Красная батарея 156 (agent-fon-zakrytie / fon-guard). Движок и грамматика
# режимов/кодов — докстринг probe.py рядом (единый источник); ожидания —
# source.json, честная модель — model/fon_guard_156.ts, обманные варианты —
# генераторы stabs/*.sh.
#   bash red_agent_fon_156.sh                    — субъект дерева (нет предмета: SUBJECT_ABSENT rc 1)
#   bash red_agent_fon_156.sh --model            — честная модель (rc 0)
#   bash red_agent_fon_156.sh --stabs            — обманные варианты (rc 0 = 0 непойманных)
#   bash red_agent_fon_156.sh --candidate <клон> — доставленное дерево implementer
#                                              (то же: позиционный <клон>)
# Домен — журналы-двойники в одноразовом каталоге; omp/эмуляторы не запускаются.
set -uo pipefail
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)" || exit 2
command -v python3 >/dev/null 2>&1 || { echo 'NOT_IMPLEMENTED: нет python3' >&2; exit 2; }
command -v node >/dev/null 2>&1 || { echo 'NOT_IMPLEMENTED: нет node' >&2; exit 2; }
PYTHONDONTWRITEBYTECODE=1 exec python3 "$HERE/probe.py" "$@"
