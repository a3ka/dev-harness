#!/usr/bin/env node
'use strict';
// Execute the REAL probe response callback under Node; no Chromium/HTTP proof.
// A fake page emits candidate responses from each accepted origin, then a
// foreign origin. The subject still decides login/session and its final rc.
const fs = require('node:fs');
const vm = require('node:vm');
const path = require('node:path');
const os = require('node:os');

async function evaluate(source, responseOrigin, directory) {
  const descriptor = {
    mode: 'login', previewUrl: 'http://127.0.0.1:49101', apiUrl: 'http://127.0.0.1:29101',
    back: 'a'.repeat(40), mob: 'b'.repeat(40), email: 'fixture@example.test',
    secretFile: path.join(directory, 'password'), chromium: path.join(directory, 'chrome'),
    mobileRoot: directory, evidenceDir: directory,
  };
  fs.writeFileSync(descriptor.secretFile, 'synthetic-only\n', { mode: 0o600 });
  fs.writeFileSync(descriptor.chromium, '');
  fs.writeFileSync(path.join(directory, 'package.json'), '{}');
  const request = path.join(directory, 'request.json');
  fs.writeFileSync(request, JSON.stringify(descriptor));
  let response;
  const input = { click: async () => {}, type: async () => {} };
  const page = {
    on: (event, callback) => { if (event === 'response') response = callback; },
    goto: async () => {}, waitForSelector: async () => {},
    $: async () => ({ ...input, $: async () => input }),
    click: async () => {
      if (!response) throw new Error('RESPONSE_OBSERVER_MISSING');
      for (const endpoint of ['/api/auth/sign-in/email', '/v1/session']) {
        response({ url: () => responseOrigin + endpoint, status: () => 200,
          request: () => ({ method: () => endpoint.includes('sign-in') ? 'POST' : 'GET' }) });
      }
    },
    screenshot: async () => {},
  };
  const browser = { createBrowserContext: async () => ({ newPage: async () => page, close: async () => {} }), close: async () => {} };
  const fakeProcess = { argv: ['node', 'subject', request], exitCode: undefined };
  const context = {
    require: name => name === 'node:module'
      ? { createRequire: () => name => {
        if (name !== 'puppeteer-core') throw new Error('UNEXPECTED_REQUIRE');
        return { launch: async () => browser };
      } } : require(name),
    process: fakeProcess, URL, AbortSignal,
    console: { log: () => {}, error: () => {} },
    fetch: async () => ({ json: async () => ({ back: descriptor.back, mob: descriptor.mob }) }),
  };
  vm.runInNewContext(source, context, { filename: 'subject-login-home.cjs', timeout: 5000 });
  for (let tick = 0; tick < 100 && fakeProcess.exitCode === undefined; tick += 1) {
    await new Promise(resolve => setImmediate(resolve));
  }
  if (fakeProcess.exitCode === undefined) throw new Error('PROBE_NOT_SETTLED');
  return fakeProcess.exitCode;
}

async function main() {
  const control = process.argv[2] === '--control';
  const mutation = process.argv[3];
  // Minimal known-good origin predicate control; NEVER a live measurement.
  const original = control ? `
    const fs = require('node:fs');
    const d = JSON.parse(fs.readFileSync(process.argv[2]));
    const api = new URL(d.apiUrl), preview = new URL(d.previewUrl);
    const origins = new Set([api.origin, preview.origin]);
    require('node:module').createRequire(d.mobileRoot)('puppeteer-core').launch().then(async b => {
      const p = await (await b.createBrowserContext()).newPage();
      let login = false, session = false;
      p.on('response', r => {
        const u = new URL(r.url());
        if (!origins.has(u.origin)) return;
        if (u.pathname === '/api/auth/sign-in/email') login = true;
        if (u.pathname === '/v1/session') session = true;
      });
      await p.click(); process.exitCode = login && session ? 0 : 1;
    });` : fs.readFileSync(process.argv[2], 'utf8');
  const source = mutation === 'api-only-probe' ? original.replace('new Set([api.origin, preview.origin])', 'new Set([api.origin])') : original;
  const directory = fs.mkdtempSync(path.join(process.env.TMPDIR || os.tmpdir(), 'probe-origins254-'));
  try {
    // Expectations exist in memory before invoking the subject.
    const inputs = [['http://127.0.0.1:49101', 0], ['http://127.0.0.1:29101', 0], ['https://foreign.example.test', 1]];
    const actual = [];
    for (const [origin, expected] of inputs) actual.push((await evaluate(source, origin, directory)) === expected);
    return actual.every(Boolean) ? 0 : 1;
  } finally {
    fs.rmSync(directory, { recursive: true, force: true });
  }
}
main().then(rc => { process.exitCode = rc; }).catch(error => { console.error(error.message); process.exitCode = 2; });
