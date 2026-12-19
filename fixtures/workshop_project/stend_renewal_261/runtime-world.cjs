'use strict';
// No pg, network or Docker: record actual runtime calls in a fresh VM.
const fs = require('node:fs');
const vm = require('node:vm');
const input = JSON.parse(fs.readFileSync(0, 'utf8'));
const code = fs.readFileSync(process.argv[2], 'utf8');
const events = [];
let output = '';
let writes = 0;
let exists = Boolean(input.exists);
const profile = { rolcanlogin: true, rolsuper: false, rolcreatedb: false,
  rolcreaterole: false, rolreplication: false, rolbypassrls: false, rolinherit: false,
  ...(input.profile || {}) };
const members = input.members || [{ rolname: 'brokeros_service_renewal',
  admin_option: false, inherit_option: false, set_option: true }];
let committed = exists;
class Client {
  constructor(options) { this.options = options; }
  async connect() {
    events.push({ type: 'connect', url: this.options.connectionString });
    if (input.fault === 'connect' || (this.options.connectionString === input.secret.renewalUrl && !committed))
      throw Error(input.marker);
  }
  async end() { events.push({ type: 'end' }); }
  async query(sql, params) {
    events.push({ type: 'query', sql, params });
    if (input.fault === 'query') throw Error(input.marker);
    if (sql === 'COMMIT') committed = true;
    if (sql.startsWith('CREATE ROLE')) { exists = true; writes++; }
    if (sql.startsWith('GRANT ') || sql.startsWith('ALTER ') || sql.startsWith('REVOKE ')) writes++;
    if (sql.startsWith('SELECT rolname')) return { rows: exists ? [{ rolname: 'present' }] : [] };
    if (sql.startsWith('SELECT rolcanlogin')) return { rows: [profile] };
    if (sql.startsWith('SELECT p.rolname')) return { rows: members };
    return { rows: [] };
  }
}
const fakeProcess = {
  env: { MIGRATION_DATABASE_URL: 'postgres://fixture-admin:fixture-admin@pg/stand', KEEP: 'untouched' },
  execPath: '/usr/local/bin/node', argv: ['node', 'runtime.cjs'],
  stdout: { write: (text) => { output += text; } },
  stderr: { write: (text) => { output += 'STDERR:' + text; } },
  execve: (binary, argv, env) => { events.push({ type: 'execve', binary, argv, env }); },
};
const box = { module: { exports: {} }, exports: {}, process: fakeProcess, URL, console,
  require: (name) => {
    if (name === 'node:crypto') return require('node:crypto');
    if (name === 'node:fs') return { readFileSync: () => JSON.stringify(input.secret) };
    if (name === '/app/node_modules/pg') return { Client };
    throw Error('UNEXPECTED_IMPORT');
  } };
(async () => {
  try {
    vm.runInNewContext(code, box, { filename: 'runtime.cjs', timeout: 5000 });
    const rc = await box.module.exports.main(input.operation === 'api'
      ? ['api', '--', 'node', '/stand/stand-entry.js'] : ['bootstrap']);
    const firstWrites = writes;
    if (input.repeat && rc === 0) {
      await box.module.exports.main(['bootstrap']);
      events.push({ type: 'repeat', writes: writes - firstWrites });
    }
    process.stdout.write(JSON.stringify({ rc, output, events, writes }));
  } catch (error) {
    process.stdout.write(JSON.stringify({ infrastructure: error.name }));
    process.exitCode = 2;
  }
})();
