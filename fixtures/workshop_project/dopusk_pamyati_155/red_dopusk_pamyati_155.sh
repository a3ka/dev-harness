#!/usr/bin/env bash
# Контракт 155 (dopusk-pamyati-zamok): guard-канал §ПРОВОДКА — обёртка над
# probe.py; режим передаётся АРГУМЕНТОМ (до ленда реализации CI несёт --model
# либо --stabs; после ленда оркестратор переключает шаг на безфлаговый режим,
# где отсутствие носителя даёт красную клетку SUBJECT_ABSENT поимённо — зелень
# без субъекта невозможна):
#   (без флага)  — судит ПОСТАВЛЕННЫЕ носители дерева; красное до реализации
#                  — норма (W красен, пока нет scripts/dopusk_pamyati.sh,
#                  дельты pogib в zamok и OOMPolicy в orch-loop)
#   --model      — эталоны model/ батареи (контроль входов)
#   --stabs      — контроль + матрица обманных вариантов (SVJAZI N, живых 0)
#   --oracle-tamper — порча каждого носителя ловится пином ДО клеток
# Обёртка режим не подменяет и сама ничего не печатает; движок, оракул и
# перечень входов — probe.py и source.json рядом (единый источник).
# Коды возврата — коды probe.py: 0 — зелено; 1 — красная клетка либо выживший
# стаб; 2 — нечем проверить (нет bash/git/jq/flock, ORACLE_TAMPERED, дрейф
# канона батареи).
set -u
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)" || exit 2
command -v python3 >/dev/null 2>&1 || { echo 'NOT_IMPLEMENTED: нет python3' >&2; exit 2; }
PYTHONDONTWRITEBYTECODE=1 exec python3 "$HERE/probe.py" "$@"
