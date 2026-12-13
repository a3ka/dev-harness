#!/usr/bin/env node
'use strict';
// Synthetic IO only: exercises the real measure/main control flow and output
// mapping. This is not Docker, browser or inotify evidence for a live contour.
const fs = require('node:fs');
const path = require('node:path');
const vm = require('node:vm');
const assert = require('node:assert/strict');
const source = fs.readFileSync(path.join(__dirname, 'promotion.cjs'), 'utf8');
const target = {back:'a'.repeat(40), mob:'b'.repeat(40)};
const measured = {rc:0, out:'MEASURED: PROMOTION_LOGIN_HOME'};
const home = {rc:1, out:'RED: HOME_FAILED'};
const missing = {rc:2, out:'UNMEASURABLE: NEEDS_ENV: CANDIDATE_MEASUREMENT'};
const invalid = {rc:1, out:'RED: PROMOTION_MEASUREMENT_FAILED'};
const controls = {
  'green-home-failed': {call:{rc:1, out:'RED: HOME_FAILED\n'}, expected:home},
  'home-with-other-red-control': {redReason:'LOGIN_FAILED', call:{rc:1, out:'RED: HOME_FAILED\n'}, expected:home},
  success: {call:{rc:0, out:'BUILT\n'}, expected:measured},
  'needs-env': {call:{rc:2, out:'UNMEASURABLE: NEEDS_ENV\n'}, expected:missing},
  'home-published-upstream': {call:{rc:1, out:'RED: HOME_FAILED\n'}, event:'upstream', expected:invalid},
  'home-published-preview': {call:{rc:1, out:'RED: HOME_FAILED\n'}, event:'preview', expected:invalid},
  'home-changed-db': {call:{rc:1, out:'RED: HOME_FAILED\n'}, changed:'db', expected:invalid},
  'home-changed-preview': {call:{rc:1, out:'RED: HOME_FAILED\n'}, changed:'preview', expected:invalid},
  'other-phase': {call:{rc:1, out:'RED: LOGIN_FAILED\n'}, expected:invalid},
  'home-text-in-noise': {call:{rc:1, out:'noise RED: HOME_FAILED\n'}, expected:invalid},
  'home-extra-line': {call:{rc:1, out:'RED: HOME_FAILED\nextra\n'}, expected:invalid},
  'home-wrong-rc': {call:{rc:0, out:'RED: HOME_FAILED\n'}, expected:invalid},
  'home-wrong-failure-rc': {call:{rc:3, out:'RED: HOME_FAILED\n'}, expected:invalid},
};
// One mutant -> one distinguishing input and an unaffected honest neighbour.
const mutations = {
  'critic-generic-failure': ['green-home-failed', 'success',
    "error.message === 'HOME_FAILED' ? 'RED: HOME_FAILED' : 'RED: PROMOTION_MEASUREMENT_FAILED'",
    "'RED: PROMOTION_MEASUREMENT_FAILED'"],
  'guess-home-for-any-failure': ['other-phase', 'green-home-failed',
    "        throw new Error('PROMOTION_MEASUREMENT');", "        throw new Error('HOME_FAILED');"],
  'ignore-failed-state': ['home-changed-db', 'green-home-failed',
    'equal(before, failedAfter)', 'true'],
  'ignore-failed-publications': ['home-published-upstream', 'green-home-failed',
    'failedEvents.length === 0', 'true'],
  'substring-home': ['home-text-in-noise', 'green-home-failed',
    "result.out.toString() === 'RED: HOME_FAILED\\n'", "result.out.toString().includes('HOME_FAILED')"],
  'ignore-failed-status': ['home-wrong-failure-rc', 'green-home-failed',
    'result.rc === 1 &&', 'true &&'],
};
async function run(candidate, test) {
  const config = {candidate:true, disposable:true, reconcile:'/fixture/reconcile',
    redConfig:'/fixture/red.json', greenConfig:'/fixture/green.json',
    oldContainers:['old-api', 'old-db'], greenContainers:['new-api', 'new-db'],
    oldDbContainer:'old-db', greenDbContainer:'new-db', oldDbUser:'synthetic', oldDbName:'synthetic',
    email:'synthetic@example.test', mobileRoot:'/fixture/mobile', chromium:'/fixture/chromium',
    secretFile:'/fixture/secret', upstreamFile:'/fixture/upstream', evidenceDir:'/fixture/evidence',
    previewUrl:'https://new.example.test', apiUrl:'https://new-api.example.test',
    oldPreviewUrl:'https://old.example.test', oldApiUrl:'https://old-api.example.test',
    redReason:test.redReason || 'HOME_FAILED', ...target};
  const files = new Map([
    ['/fixture/live.json', JSON.stringify(config)],
    ...['red', 'green'].map(name => ['/fixture/' + name + '.json', JSON.stringify({stateDir:'/fixture/state',
      previewUrl:config.previewUrl, apiUrl:config.apiUrl, adapter:'/fixture/adapter'})]),
  ]);
  let context;
  const io = {
    readFileSync: file => {assert(files.has(file), 'fixture file missing: ' + file); return files.get(file);},
    mkdtempSync: () => '/fixture/temp', chmodSync: () => {}, mkdirSync: () => {}, rmSync: () => {},
    writeFileSync: (file, value) => {
      files.set(file, value);
      if (path.basename(file) === 'fence') context.monitor.events.push({file, event:'CLOSE_WRITE,CLOSE'});
    },
  };
  context = vm.createContext({module:{exports:{}}, __filename:path.join(__dirname, 'promotion.cjs'), __dirname,
    Buffer, URL, process:{execPath:process.execPath}, console,
    require: name => name === 'node:fs' ? io : require(name),
    fixtureJSON:JSON.stringify(test), configJSON:JSON.stringify(config)});
  vm.runInContext(candidate + `
    const fixture = JSON.parse(fixtureJSON), config = JSON.parse(configJSON);
    const old = {deployments:[{id:'old', image:'old-image'}], db:'c'.repeat(64),
      preview:'old-preview', checkpoint:'old-checkpoint', upstream:'old-upstream',
      served:{back:'d'.repeat(40), mob:'e'.repeat(40)}};
    var monitor = {events:[], child:{exitCode:null, signalCode:null}, healthy:() => true,
      stop:async () => {monitor.child.exitCode=0;}};
    watch = async () => monitor;
    let calls = 0;
    snapshot = async () => {
      const state = JSON.parse(JSON.stringify(old));
      if (calls === 2 && fixture.changed) state[fixture.changed] = 'changed';
      if (calls === 2 && fixture.call.rc === 0 && fixture.call.out === 'BUILT\\n') {
        state.db='f'.repeat(64); state.deployments=[{id:'new', image:'new-image'}];
        state.served={back:config.back, mob:config.mob};
      }
      return state;
    };
    exec = async () => {
      calls++;
      if (calls === 1) return {rc:1, out:Buffer.from('RED: ' + config.redReason + '\\n'), err:Buffer.alloc(0)};
      if (fixture.event) monitor.events.push({file:fixture.event === 'preview' ? '/fixture/state/preview.json' : config.upstreamFile, event:'MOVED_TO'});
      if (fixture.call.rc === 0 && fixture.call.out === 'BUILT\\n') {
        for (const file of ['/fixture/temp/gate', config.upstreamFile, '/fixture/state/preview.json']) monitor.events.push({file, event:'MOVED_TO'});
        fs.writeFileSync('/fixture/state/preview.json', JSON.stringify({back:config.back, mob:config.mob}));
        fs.writeFileSync('/fixture/state/checkpoint.json', JSON.stringify({back:config.back, mob:config.mob}));
      }
      return {rc:fixture.call.rc, out:Buffer.from(fixture.call.out), err:Buffer.alloc(0)};
    };
  `, context);
  const result = await context.module.exports.main('/fixture/live.json');
  return JSON.parse(JSON.stringify(result));
}
async function main() {
  if (process.argv[2] === '--catalog') {
    for (const name of Object.keys(controls)) console.log('PROMOTION_RESULT_CELL', name);
    for (const [name, [input, neighbour]] of Object.entries(mutations)) console.log('PROMOTION_RESULT_STAB', name, 'CASE', input, 'NEIGHBOUR', neighbour);
    return;
  }
  let failures = 0;
  for (const [name, control] of Object.entries(controls)) {
    const result = await run(source, control);
    const green = JSON.stringify(result) === JSON.stringify(control.expected);
    failures += !green;
    console.log('PROMOTION_RESULT_CELL', name, green ? 'GREEN' : 'RED', JSON.stringify(result));
  }
  for (const [name, [input, neighbour, before, after]] of Object.entries(mutations)) {
    assert.equal(source.split(before).length - 1, 1, 'MUTATION_ANCHOR ' + name);
    const mutant = source.replace(before, after);
    const result = await run(mutant, controls[input]);
    const adjacent = await run(mutant, controls[neighbour]);
    const red = JSON.stringify(result) !== JSON.stringify(controls[input].expected);
    const green = JSON.stringify(adjacent) === JSON.stringify(controls[neighbour].expected);
    failures += !(red && green);
    console.log('PROMOTION_RESULT_STAB', name, 'CASE', input, 'NAMED_RED', red, 'HONEST_NEIGHBOR', green, 'ACTUAL', JSON.stringify(result));
  }
  console.log('PROMOTION_RESULT_CONTROLS', Object.keys(controls).length, 'STABS', Object.keys(mutations).length, 'FAILURES', failures);
  process.exitCode = failures ? 1 : 0;
}
main().catch(error => {console.error(error); process.exitCode=1;});
