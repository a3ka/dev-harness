// H/U are extracted byte-for-byte from installed omp by consumer_source.py.
// This intentionally does NOT invent ctx.signal: omp 18.18.8 exposes none.
import { pathToFileURL } from 'node:url';
import { readFileSync, existsSync, readdirSync } from 'node:fs';
import { setTimeout as sleep } from 'node:timers/promises';
import { performance } from 'node:perf_hooks';
const [hook, input, session, state, source] = process.argv.slice(2);
const consumerTimeoutMs = 5000;
const observeUntilMs = 7000; // Beyond the controlled door's 6500ms START.
globalThis.Bun = { sleep }; // H's sole Bun primitive is one scheduler turn.
const { H, U, P, R } = await import(pathToFileURL(source).href);
const mod = await import(pathToFileURL(hook).href);
let handler;
mod.default({on:(name, fn) => { if (name === 'tool_call') handler = fn; }});
if (!handler) throw Error('NO_HANDLER');
const event = JSON.parse(readFileSync(input, 'utf8'));
const ctx = {ui:{}, sessionManager:{getSessionFile:() => session}};
const ledger = () => existsSync('ledger') ? readFileSync('ledger','utf8') : '';
const pids = () => existsSync('pids') ? readFileSync('pids','utf8').trim().split(/\s+/) : [];
const live = () => pids().filter(pid => {
  try { return !['Z','X'].includes(readFileSync(`/proc/${pid}/stat`,'utf8').split(') ')[1][0]); }
  catch { return false; }
});
let pending;
let exposed = false;
const start = performance.now();
const result = await H(signal => {
  const actual = U(ctx, signal);
  exposed = actual.signal instanceof AbortSignal;
  pending = Promise.resolve(handler(event, actual));
  return pending;
}, consumerTimeoutMs);
const decisionMs = Math.round(performance.now() - start);
const decidedBy = result === P ? 'consumer-timeout' : result === R ? 'consumer-abort' : 'hook';
const decision = result === P ? {block:true,reason:'CONSUMER_TIMEOUT'} :
  result === R ? {block:true,reason:'CONSUMER_ABORT'} : result ?? null;
const atDecision = ledger();
const liveAtDecision = live();
const pidsAtDecision = pids();
const eventsAtDecision = readdirSync(state).filter(n => n.startsWith('.zamok140-event-'));
await sleep(Math.max(0, observeUntilMs - (performance.now() - start)));
const afterDecision = ledger();
const liveAfterDecision = live();
const hookLateResult = pending ? await pending : null;
console.log(JSON.stringify({consumerTimeoutMs, decisionMs, decidedBy, decision,
  atDecision, afterDecision, pidsAtDecision, liveAtDecision, liveAfterDecision,
  eventsAtDecision, hookLateResult:hookLateResult ?? null, exposed,
  events:readdirSync(state).filter(n => n.startsWith('.zamok140-event-'))}));
