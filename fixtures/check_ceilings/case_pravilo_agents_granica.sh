# ПРИЧИНА: 33281 байт
#
# Ветвь правил, AGENTS.md, пара границы (контракт 004 v1): РОВНО 33280 байт → 0;
# 33281 байт → 1 (V-0548). AGENTS.md — фиксированное имя ветви; независимость имён держит
# кейс omp_rules с порождаемым именем.
set -euo pipefail
. "$(dirname "$0")/_gen.sh"
R="$WORK/repo"
mkdir -p "$R"
make_bytes "$R/AGENTS.md" 33280
"$BARRIER" "$R"

make_bytes "$R/AGENTS.md" 33281
"$BARRIER" "$R"
