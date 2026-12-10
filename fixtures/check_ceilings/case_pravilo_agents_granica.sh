# ПРИЧИНА: 31745 байт
#
# Ветвь правил, AGENTS.md, пара границы (контракт 004 v1): РОВНО 31744 байт → 0;
# 31745 байт → 1 (V-0434). AGENTS.md — фиксированное имя ветви; независимость имён держит
# кейс omp_rules с порождаемым именем.
set -euo pipefail
. "$(dirname "$0")/_gen.sh"
R="$WORK/repo"
mkdir -p "$R"
make_bytes "$R/AGENTS.md" 31744
"$BARRIER" "$R"

make_bytes "$R/AGENTS.md" 31745
"$BARRIER" "$R"
