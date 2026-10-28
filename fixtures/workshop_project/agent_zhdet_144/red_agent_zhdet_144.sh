#!/usr/bin/env bash
# Красная батарея 144 (agent-zhdet-vechno / park-guard). Движок и грамматика
# режимов/кодов — докстринг park_guard_144.py рядом (единый источник); ожидания —
# source.json, честная модель — model/park-guard.ts.
#   bash red_agent_zhdet_144.sh                    — субъект дерева (без предмета: SUBJECT_ABSENT rc 1)
#   bash red_agent_zhdet_144.sh --model            — честная модель (rc 0)
#   bash red_agent_zhdet_144.sh --stabs            — обманные стабы (rc 0 = 0 непойманных)
#   bash red_agent_zhdet_144.sh --candidate <клон> — доставленное дерево implementer
#                                                (то же: позиционный <клон>)
#   bash red_agent_zhdet_144.sh --load [<клон>|--model|--stabs] — настоящий загрузчик omp
#   bash red_agent_zhdet_144.sh --station [<клон>] — станционная проба развёрнутого стража
#                                                (реальный cwd; implementer в клоне, оркестратор
#                                                на станции после деплоя); --station --stabs —
#                                                самодоказательство: контроль + synthetic-only
#   bash red_agent_zhdet_144.sh --journal <jsonl> [--roditel <jsonl>] — структурная
#                                проверка живой пробы (арбитраж 144): цепочка (а)→(д)
#                                по записям JSONL — details.async.jobId → отказ ИМЕННО
#                                yield (isError:true, toolCallId-связка) → [async-result]
#                                того же jobId → свежий успешный yield → <task-result
#                                status="completed"> у родителя; подстроки не ищутся;
#   bash red_agent_zhdet_144.sh --journal --cells — самопроверка клеток j01–j18
set -uo pipefail
unset GIT_DIR GIT_WORK_TREE GIT_INDEX_FILE GIT_OBJECT_DIRECTORY GIT_ALTERNATE_OBJECT_DIRECTORIES
HERE="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd -P)" || exit 2
command -v python3 >/dev/null 2>&1 || { echo 'NOT_IMPLEMENTED: нет python3' >&2; exit 2; }
command -v node >/dev/null 2>&1 || { echo 'NOT_IMPLEMENTED: нет node' >&2; exit 2; }
PYTHONDONTWRITEBYTECODE=1 exec python3 "$HERE/park_guard_144.py" "$@"
