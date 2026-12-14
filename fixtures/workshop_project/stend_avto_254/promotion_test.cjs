#!/usr/bin/env node
'use strict';
// Tests the measurement oracle, NOT a substitute for --live Docker/browser evidence.
const {assess} = require('./promotion.cjs');
const target = {back:'a'.repeat(40), mob:'b'.repeat(40)};
function honest() {
  const state = {deployments:[{id:'old', image:'old-image'}], db:'c'.repeat(64), preview:'old-preview', checkpoint:'old-checkpoint', upstream:'old-upstream', served:{back:'d'.repeat(40), mob:'e'.repeat(40)}};
  return {before:structuredClone(state), redAfter:structuredClone(state), greenAfter:{deployments:[{id:'new', image:'new-image'}], db:'f'.repeat(64), served:{...target}, checkpoint:{...target}, previewPair:{...target}},
    calls:[{rc:1, out:'RED: HOME_FAILED\n'}, {rc:0, out:'BUILT\n'}], redReason:'HOME_FAILED', target:{...target}, redEvents:[],
    gate:'/gate', upstream:'/upstream', preview:'/preview', events:[{file:'/gate', event:'CLOSE_WRITE,CLOSE'}, {file:'/upstream', event:'MOVED_TO'}, {file:'/preview', event:'MOVED_TO'}]};
}
const cases = {
  'no-reconcile': ['RECONCILE_NOT_MEASURED', m => {m.calls=[];}],
  'no-count': ['MEASUREMENT_MISSING', m => {delete m.events;}],
  'zero-publications': ['PUBLICATION_COUNT', m => {m.events=m.events.filter(e => e.file !== m.upstream);}],
  'double-publication': ['PUBLICATION_COUNT', m => {m.events.push({...m.events[1]});}],
  'double-preview': ['PUBLICATION_COUNT', m => {m.events.push({...m.events[2]});}],
  'non-atomic-publication': ['PUBLICATION_COUNT', m => {m.events[1].event='CLOSE_WRITE,CLOSE';}],
  'red-db-changed': ['RED_CHANGED_PREVIOUS', m => {m.redAfter.db='0'.repeat(64);}],
  'red-deployment-changed': ['RED_CHANGED_PREVIOUS', m => {m.redAfter.deployments[0].id='changed';}],
  'red-preview-changed': ['RED_CHANGED_PREVIOUS', m => {m.redAfter.preview='changed';}],
  'red-published': ['PUBLICATION_COUNT', m => {m.redEvents.push({...m.events[1]});}],
  'db-unobserved': ['DB_DEPLOYMENT_NOT_MEASURED', m => {delete m.redAfter.db; delete m.before.db;}],
  'publication-before-home': ['PUBLICATION_BEFORE_LOGIN', m => {m.events.reverse();}],
  'wrong-pair': ['PUBLISHED_PAIR', m => {m.greenAfter.served.back='0'.repeat(40);}],
};
let failures = 0;
if (process.argv[2] === '--catalog') {
  for (const [name, [reason]] of Object.entries(cases)) console.log('LIVE_ORACLE_STAB', name, 'REASON', reason, 'NEIGHBOUR honest-reordered');
} else {
  // Honest equivalents reorder JSON keys and atomically replace the gate.
  const neighbour = honest();
  neighbour.greenAfter.served = {mob:target.mob, back:target.back};
  neighbour.events[0].event='MOVED_TO';
  const green = assess(honest()).length === 0 && assess(neighbour).length === 0;
  for (const [name, [reason, mutate]] of Object.entries(cases)) {
    const record = honest(); mutate(record);
    const errors = assess(record);
    const caught = errors.includes(reason) && green;
    failures += !caught;
    console.log('LIVE_ORACLE_STAB', name, 'NAMED_RED', errors.includes(reason), 'HONEST_NEIGHBOR', green, 'ERRORS', errors.join(','));
  }
  console.log('LIVE_ORACLE_STABS', Object.keys(cases).length, 'ZHIVYH', failures);
}
const controls = require('node:child_process').spawnSync(process.execPath,
  [require('node:path').join(__dirname, 'promotion_failure_test.cjs'), ...process.argv.slice(2)], {encoding:'utf8'});
process.stdout.write(controls.stdout || '');
process.stderr.write(controls.stderr || '');
failures += controls.status !== 0;
process.exitCode = failures ? 1 : 0;
