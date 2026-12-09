// H/U are extracted byte-for-byte from installed omp by consumer_source.py.
// This intentionally does NOT invent ctx.signal: omp 18.18.8 exposes none.
import { pathToFileURL } from 'node:url';
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { setTimeout as sleep } from 'node:timers/promises';
const [hook, input, session, state, source, mode] = process.argv.slice(2);
globalThis.Bun = { sleep }; // H's sole Bun primitive is one scheduler turn.
const { H, U, P, R } = await import(pathToFileURL(source).href);
const mod = await import(pathToFileURL(hook).href);
let handler;
mod.default({on:(name, fn) => { if (name === 'tool_call') handler = fn; }});
if (!handler) throw Error('NO_HANDLER');
const event = JSON.parse(readFileSync(input, 'utf8'));
const ctx = {ui:{}, sessionManager:{getSessionFile:() => session}};
const outer = new AbortController();
const ledger = () => existsSync('ledger') ? readFileSync('ledger','utf8') : '';
let pending;
let exposed = false;
const cancel = mode === 'abort' ? setTimeout(() => outer.abort(), 250) : undefined;
const result = await H(signal => {
  const actual = U(ctx, signal);
  exposed = actual.signal instanceof AbortSignal;
  pending = Promise.resolve(handler(event, actual));
  return pending;
}, mode === 'abort' ? 10000 : 250, outer.signal);
clearTimeout(cancel);
const decision = result === P ? {block:true,reason:'CONSUMER_TIMEOUT'} :
  result === R ? {block:true,reason:'CONSUMER_ABORT'} : result ?? null;
const atDecision = ledger();
const liveAtDecision = existsSync('pids') ? readFileSync('pids','utf8').trim().split(/\s+/).filter(pid => {
  try { return !['Z','X'].includes(readFileSync(`/proc/${pid}/stat`,'utf8').split(') ')[1][0]); }
  catch { return false; }
}) : [];
await sleep(1400);
const afterDecision = ledger();
const hookLateResult = pending ? await pending : null;
console.log(JSON.stringify({decision,atDecision,afterDecision,liveAtDecision,
  hookLateResult:hookLateResult ?? null, exposed,
  events:readdirSync(state).filter(n => n.startsWith('.zamok140-event-'))}));
