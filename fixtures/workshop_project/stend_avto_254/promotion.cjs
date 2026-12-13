#!/usr/bin/env node
'use strict';
// Trusted, operator-provisioned disposable contour only. Never installed.
const fs = require('node:fs');
const os = require('node:os');
const path = require('node:path');
const crypto = require('node:crypto');
const {spawn} = require('node:child_process');
const {isDeepStrictEqual: equal} = require('node:util');
const digest = value => crypto.createHash('sha256').update(value).digest('hex');
const read = file => fs.readFileSync(file, 'utf8');
const json = file => JSON.parse(read(file));
function exec(program, args, input, timeout = 1200000) {
  return new Promise((resolve, reject) => {
    const child = spawn(program, args, {stdio:['pipe', 'pipe', 'pipe']});
    const out = [], err = [];
    const timer = setTimeout(() => { child.kill('SIGKILL'); reject(new Error('TIMEOUT')); }, timeout);
    child.on('error', error => { clearTimeout(timer); reject(error); });
    child.stdout.on('data', data => out.push(data));
    child.stderr.on('data', data => err.push(data));
    child.on('close', rc => { clearTimeout(timer); resolve({rc, out:Buffer.concat(out), err:Buffer.concat(err)}); });
    child.stdin.on('error', () => {});
    child.stdin.end(input);
  });
}
async function checked(program, args) {
  const r = await exec(program, args, undefined, 120000);
  if (r.rc) throw new Error('NEEDS_ENV');
  return r.out;
}
async function version(url) {
  const response = await fetch(new URL('/__stend/version.json', url), {signal:AbortSignal.timeout(10000)});
  if (!response.ok) throw new Error('HTTP_UNAVAILABLE');
  const v = await response.json();
  return {back:v.back, mob:v.mob};
}
async function snapshot(c, state) {
  const deployments = [];
  for (const container of c.oldContainers) {
    const value = JSON.parse((await checked('docker', ['inspect', container])).toString())[0];
    if (!value.State.Running) throw new Error('OLD_DEPLOYMENT_UNAVAILABLE');
    deployments.push({id:value.Id, image:value.Image, started:value.State.StartedAt, mounts:value.Mounts});
  }
  const ready = await fetch(new URL('/health/ready', c.oldApiUrl), {signal:AbortSignal.timeout(10000)});
  if (!ready.ok) throw new Error('OLD_API_UNAVAILABLE');
  return {deployments, db:digest(await checked('docker', ['exec', c.oldDbContainer, 'pg_dump', '--restrict-key=stend254', '--no-owner', '--no-acl', '--username', c.oldDbUser, '--dbname', c.oldDbName])),
    preview:digest(read(path.join(state, 'preview.json'))), checkpoint:digest(read(path.join(state, 'checkpoint.json'))),
    upstream:digest(read(c.upstreamFile)), served:await version(c.oldPreviewUrl)};
}
async function watch(files) {
  const events = [];
  let unhealthy = false;
  const child = spawn('inotifywait', ['--monitor', '--event', 'close_write,moved_to,delete,moved_from', '--format', '%w%f|%e', ...new Set(files.map(file => path.dirname(file)))]);
  let pending = '';
  child.stdout.on('data', data => {
    pending += data.toString();
    const lines = pending.split('\n'); pending = lines.pop();
    for (const line of lines) {
      const split = line.lastIndexOf('|');
      if (/OVERFLOW/i.test(line)) unhealthy = true;
      const file = line.slice(0, split), event = line.slice(split + 1);
      if (files.includes(file)) events.push({file, event});
    }
  });
  child.stderr.on('data', data => { if (/overflow|error|failed/i.test(data.toString())) unhealthy = true; });
  await new Promise((resolve, reject) => {
    const timer = setTimeout(() => { child.kill(); reject(new Error('NEEDS_ENV')); }, 10000);
    const fail = () => { clearTimeout(timer); reject(new Error('NEEDS_ENV')); };
    child.once('error', fail); child.once('exit', fail);
    child.stderr.on('data', data => { if (data.toString().includes('Watches established.')) { clearTimeout(timer); resolve(); } });
  });
  return {events, child, healthy:() => !unhealthy, stop:() => new Promise(resolve => { child.once('close', resolve); child.kill('SIGTERM'); })};
}
function assess(m) {
  if (!m.before || !m.redAfter || !m.greenAfter || !Array.isArray(m.events) || !Array.isArray(m.calls) || !Array.isArray(m.redEvents)) return ['MEASUREMENT_MISSING'];
  const errors = [];
  for (const state of [m.before, m.redAfter, m.greenAfter]) {
    if (!/^[a-f0-9]{64}$/.test(state.db || '') || !Array.isArray(state.deployments) || !state.deployments.length) errors.push('DB_DEPLOYMENT_NOT_MEASURED');
  }
  if (!equal(m.calls, [{rc:1, out:'RED: ' + m.redReason + '\n'}, {rc:0, out:'BUILT\n'}])) errors.push('RECONCILE_NOT_MEASURED');
  if (!equal(m.before, m.redAfter)) errors.push('RED_CHANGED_PREVIOUS');
  // Atomic renames have distinct kernel cookies; direct close-write events can
  // coalesce, so they cannot prove an exact publication count.
  const writes = file => m.events.filter(e => e.file === file && /^MOVED_TO(,|$)/.test(e.event));
  const publication = writes(m.upstream), preview = writes(m.preview);
  const gate = m.events.filter(e => e.file === m.gate && /^(CLOSE_WRITE|MOVED_TO)(,|$)/.test(e.event));
  const nonAtomic = m.events.some(e => [m.upstream, m.preview].includes(e.file) && !/^MOVED_TO(,|$)/.test(e.event));
  if (nonAtomic || m.redEvents.length || publication.length !== 1 || preview.length !== 1 || gate.length !== 1) errors.push('PUBLICATION_COUNT');
  const index = event => m.events.indexOf(event);
  if (gate.length !== 1 || publication.some(e => index(e) <= index(gate[0])) || preview.some(e => index(e) <= index(gate[0])) || (publication.length && preview.length && index(preview[0]) <= index(publication[0]))) errors.push('PUBLICATION_BEFORE_LOGIN');
  if (!equal(m.greenAfter.served, m.target) || !equal(m.greenAfter.checkpoint, m.target) || !equal(m.greenAfter.previewPair, m.target)) errors.push('PUBLISHED_PAIR');
  return errors;
}
async function adapter(jobFile) {
  const job = json(jobFile);
  let input = '';
  for await (const data of process.stdin) input += data;
  const request = JSON.parse(input);
  const result = await exec(job.adapter, [], input);
  let response = JSON.parse(result.out.toString());
  if (job.live && request.operation === 'home' && response.ok && result.rc === 0) {
    const probe = await exec(process.execPath, [path.join(__dirname, 'live.cjs'), job.live]);
    if (probe.rc) response = {version:1, ok:false, reason:probe.rc === 2 ? 'NEEDS_ENV' : 'HOME_FAILED', candidate:response.candidate};
    else fs.writeFileSync(job.gate, 'LOGIN_HOME\n', {mode:0o600});
  }
  process.stdout.write(JSON.stringify(response) + '\n');
  process.exitCode = result.rc || 0;
}
async function measure(c) {
  if (c.candidate !== true || c.disposable !== true || !Array.isArray(c.oldContainers) || !c.oldContainers.length) throw new Error('NEEDS_ENV');
  for (const key of ['oldDbContainer', 'greenDbContainer', 'oldDbUser', 'oldDbName', 'email', 'mobileRoot', 'chromium', 'secretFile']) if (typeof c[key] !== 'string' || !c[key]) throw new Error('NEEDS_ENV');
  if (!Array.isArray(c.greenContainers) || !c.greenContainers.length) throw new Error('NEEDS_ENV');
  for (const key of ['reconcile', 'redConfig', 'greenConfig', 'upstreamFile', 'evidenceDir']) if (!path.isAbsolute(c[key] || '') || /[\r\n]/.test(c[key])) throw new Error('NEEDS_ENV');
  // Every address is explicit; reject the owner's legacy listener before effects.
  for (const key of ['previewUrl', 'apiUrl', 'oldPreviewUrl', 'oldApiUrl']) {
    const url = new URL(c[key]);
    if (!['http:', 'https:'].includes(url.protocol) || url.port === '18080') throw new Error('NEEDS_ENV');
  }
  if (!/^(BUILD|STAGE|READY|LOGIN|HOME|PROMOTE)_FAILED$/.test(c.redReason) || !/^[a-f0-9]{40}$/.test(c.back) || !/^[a-f0-9]{40}$/.test(c.mob)) throw new Error('NEEDS_ENV');
  const configs = [json(c.redConfig), json(c.greenConfig)];
  if (configs[0].stateDir !== configs[1].stateDir || configs[0].previewUrl !== configs[1].previewUrl) throw new Error('NEEDS_ENV');
  const state = configs[0].stateDir;
  const temp = fs.mkdtempSync(path.join(os.tmpdir(), 'live254-'));
  fs.chmodSync(temp, 0o700);
  let monitor;
  try {
    // Capture independent external state BEFORE invoking either subject.
    const before = await snapshot(c, state);
    const preview = path.join(state, 'preview.json'), gate = path.join(temp, 'gate'), fence = path.join(temp, 'fence');
    monitor = await watch([c.upstreamFile, preview, gate, fence]);
    async function flush() {
      const count = monitor.events.filter(e => e.file === fence).length;
      fs.writeFileSync(fence, 'fence\n', {mode:0o600});
      const deadline = Date.now() + 10000;
      while (monitor.events.filter(e => e.file === fence).length === count) {
        if (Date.now() > deadline) throw new Error('NEEDS_ENV');
        await new Promise(resolve => setTimeout(resolve, 10));
      }
      if (!monitor.healthy()) throw new Error('NEEDS_ENV');
    }
    const live = path.join(temp, 'browser.json');
    fs.writeFileSync(live, JSON.stringify(c), {mode:0o600});
    const calls = [];
    let redAfter, redEvents;
    for (let i = 0; i < configs.length; i++) {
      const job = path.join(temp, 'job' + i + '.json'), wrapper = path.join(temp, 'adapter' + i);
      fs.writeFileSync(job, JSON.stringify({adapter:configs[i].adapter, live:i === 1 ? live : null, gate}), {mode:0o600});
      fs.writeFileSync(wrapper, '#!' + process.execPath + '\nrequire(' + JSON.stringify(__filename) + ').adapter(' + JSON.stringify(job) + ').catch(() => {process.exitCode=2;});\n', {mode:0o700});
      const config = path.join(temp, 'config' + i + '.json');
      fs.writeFileSync(config, JSON.stringify({...configs[i], adapter:wrapper}), {mode:0o600});
      const result = await exec('bash', [c.reconcile, 'reconcile', '--config', config]);
      calls.push({rc:result.rc, out:result.out.toString()});
      if (result.err.length) throw new Error('SUBJECT_OUTPUT');
      if (result.rc === 2) throw new Error('NEEDS_ENV');
      if (i === 0) {
        redAfter = await snapshot(c, state);
        await flush();
        redEvents = monitor.events.filter(e => e.file !== fence);
        if (!equal(before, redAfter) || result.rc !== 1 || result.out.toString() !== 'RED: ' + c.redReason + '\n' || redEvents.length) throw new Error('RED_EFFECT');
      } else if (result.rc !== 0) {
        const failedAfter = await snapshot(c, state);
        await flush();
        await monitor.stop();
        const failedEvents = monitor.events.filter(e => e.file !== fence);
        // Forward only the exact closed reconcile result, after independently
        // proving preservation and zero publication events on the failed run.
        if (result.rc === 1 && result.out.toString() === 'RED: HOME_FAILED\n' &&
            equal(before, failedAfter) && failedEvents.length === 0) throw new Error('HOME_FAILED');
        throw new Error('PROMOTION_MEASUREMENT');
      }
    }
    const publication = json(preview);
    const active = await snapshot({...c, oldContainers:c.greenContainers, oldDbContainer:c.greenDbContainer, oldApiUrl:configs[1].apiUrl, oldPreviewUrl:configs[1].previewUrl}, state);
    const greenAfter = {...active, checkpoint:json(path.join(state, 'checkpoint.json')), previewPair:{back:publication.back, mob:publication.mob}};
    await flush();
    // Closing the watcher drains its output before evaluating counts/order.
    await monitor.stop();
    const measurement = {before, redAfter, greenAfter, calls, events:monitor.events.filter(e => e.file !== fence), redEvents, redReason:c.redReason, upstream:c.upstreamFile, preview, gate, target:{back:c.back, mob:c.mob}};
    const errors = assess(measurement);
    if (errors.length) throw new Error('PROMOTION_MEASUREMENT');
    fs.mkdirSync(c.evidenceDir, {recursive:true, mode:0o700});
    fs.writeFileSync(path.join(c.evidenceDir, 'promotion.json'), JSON.stringify({...measurement, rc:0}) + '\n', {mode:0o600});
    return 0;
  } finally {
    if (monitor && monitor.child.exitCode === null && monitor.child.signalCode === null) await monitor.stop();
    fs.rmSync(temp, {recursive:true, force:true});
  }
}
async function main(configFile) {
  try {
    const rc = await measure(json(configFile));
    return {rc, out:'MEASURED: PROMOTION_LOGIN_HOME'};
  } catch (error) {
    const missing = ['ENOENT', 'MODULE_NOT_FOUND'].includes(error.code) || error.message === 'NEEDS_ENV';
    return {rc:missing ? 2 : 1, out:missing ? 'UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT' :
      error.message === 'HOME_FAILED' ? 'RED: HOME_FAILED' : 'RED: PROMOTION_MEASUREMENT_FAILED'};
  }
}
module.exports = {assess, adapter, measure, main};
if (require.main === module) {
  main(process.argv[2]).then(result => {console.log(result.out); process.exitCode=result.rc;});
}
