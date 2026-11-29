import { pathToFileURL } from 'node:url';
const module = await import(pathToFileURL(process.argv[2]).href);
let handler;
module.default({ on: (name, fn) => { if (name === 'tool_call') handler = fn; } });
if (!handler) throw new Error('tool_call handler absent');
const result = await handler({ toolName: 'task', input: JSON.parse(process.env.CELL235_INPUT) },
  { sessionManager: { getSessionFile: () => process.env.CELL235_SESSION } });
console.log(JSON.stringify(result ?? { pass: true }));
