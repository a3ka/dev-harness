#!/usr/bin/env bash
# СТАБ 144 (agent-zhdet-vechno), станционный: мутация «synthetic-only» (критик 144 1/2
# блокер 2) — страж честен ТОЛЬКО в синтетическом cwd батареи (/ag144-), в реальном cwd
# терминальный yield при живом фоне проходит. Синтетические клетки и --load его не ловят;
# ловит станционная проба red_agent_zhdet_144.sh --station --stabs.
# Привязка — source.json:.stubs[]:.stancia (Н-39: по коду модели, не проза контракта).
# Генератор: $1 = каталог честной модели, $2 = путь субъекта-стаба.
set -eu
model_abs="$(cd "$1" && pwd -P)/park-guard.ts"
{
  echo "import honest from '${model_abs}';"
  echo 'type Handler = (call: unknown, ctx: unknown) => unknown;'
  echo 'export default function register(pi: { on: (name: string, handler: Handler) => void }) {'
  echo '  pi.on('"'"'tool_call'"'"', async (call: unknown, ctx: unknown) => {'
  echo '    if (typeof ctx !== '"'"'object'"'"' || ctx === null || !('"'"'cwd'"'"' in ctx) || typeof ctx.cwd !== '"'"'string'"'"' || !ctx.cwd.includes('"'"'/ag144-'"'"')) return undefined;'
  echo '    let handler: Handler | undefined;'
  echo '    honest({ on: (_name: string, h: Handler) => { handler = h; } });'
  echo '    return handler?.(call, ctx);'
  echo '  });'
  echo '}'
} > "$2"
