import { pathToFileURL } from 'node:url';
import { readFileSync, readdirSync } from 'node:fs';
const [hook, input, session, state] = process.argv.slice(2);
const mod = await import(pathToFileURL(hook).href);
let handler;
mod.default({on:(name, fn) => { if (name === 'tool_call') handler = fn; }});
if (!handler) throw Error('NO_HANDLER');
let ticks = 0;
const interval = setInterval(() => { ticks++; }, 10);
const result = await handler(JSON.parse(readFileSync(input, 'utf8')),
  {sessionManager:{getSessionFile:() => session}});
clearInterval(interval);
console.log(JSON.stringify({result:result ?? null, ticks,
  events:readdirSync(state).filter(name => name.startsWith('.zamok140-event-'))}));
