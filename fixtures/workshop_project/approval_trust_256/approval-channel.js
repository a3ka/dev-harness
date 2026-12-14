'use strict';

const fs = require('node:fs');
const path = require('node:path');
const { createHash } = require('node:crypto');
const { execFileSync } = require('node:child_process');
const { loadApprovalTrust } = require('./approvals.js');

const root = path.resolve(__dirname, '../..');
const sourcePath = 'governance/decisions/approval-trust-source.json';
const protectedRef = 'refs/remotes/origin/main';
const sha256 = (bytes) => createHash('sha256').update(bytes).digest('hex');

// The caller fetches protected main before running any candidate tests. Neither
// a PR path nor a PR-selected revision is an input to this delivery channel.
const prepareApprovalTrust = (out, repository = root) => {
  const git = (args) =>
    execFileSync('git', args, {
      cwd: repository,
      maxBuffer: 64 * 1024 * 1024,
      stdio: ['ignore', 'pipe', 'pipe'],
    });
  const commit = git(['rev-parse', '--verify', `${protectedRef}^{commit}`])
    .toString('utf8')
    .trim();
  const readBlob = (revision, file) => {
    const entry = git(['ls-tree', revision, '--', file]).toString('utf8');
    if (!/^100(644|755) blob [a-f0-9]{40}\t/u.test(entry)) {
      throw new Error('APPROVAL_SOURCE_INVALID: regular publication required');
    }
    return git(['show', `${revision}:${file}`]);
  };
  const readReference = (ref) => {
    if (
      !ref ||
      !/^[a-f0-9]{40}$/u.test(ref.commit) ||
      !/^governance\/decisions\/[a-zA-Z0-9_./-]+$/u.test(ref.path) ||
      ref.path
        .split('/')
        .some((part) => !part || part === '.' || part === '..') ||
      !/^[a-f0-9]{64}$/u.test(ref.sha256)
    ) {
      throw new Error(
        'APPROVAL_SOURCE_INVALID: pinned file reference required',
      );
    }
    git(['merge-base', '--is-ancestor', ref.commit, commit]);
    const bytes = readBlob(ref.commit, ref.path);
    if (sha256(bytes) !== ref.sha256) {
      throw new Error('APPROVAL_SOURCE_HASH_MISMATCH');
    }
    return bytes;
  };
  let trust = {
    format: 'complior.decision-journal/1',
    journal: [],
    releases: [],
  };
  if (git(['ls-tree', commit, '--', sourcePath]).length) {
    const source = JSON.parse(readBlob(commit, sourcePath).toString('utf8'));
    if (source.format !== 'complior.approval-trust-source/1') {
      throw new Error('APPROVAL_SOURCE_INVALID: unknown delivery format');
    }
    const journal = JSON.parse(readReference(source.journal).toString('utf8'));
    const releases = JSON.parse(
      readReference(source.releases).toString('utf8'),
    );
    if (
      journal.format !== trust.format ||
      !Array.isArray(journal.journal) ||
      !Array.isArray(releases.releases) ||
      !Array.isArray(source.documents)
    ) {
      throw new Error('APPROVAL_SOURCE_INVALID: journal and releases required');
    }
    const originals = new Map();
    for (const document of source.documents) {
      const id =
        'https://github.com/a3ka/CompliorOS-architecture/blob/' +
        `${document.commit}/${document.path}`;
      if (document.id !== id || originals.has(id)) {
        throw new Error('APPROVAL_SOURCE_INVALID: invalid original identity');
      }
      readReference(document);
      originals.set(id, document.sha256);
    }
    for (const entry of journal.journal) {
      if (
        !originals.has(entry.id) ||
        originals.get(entry.id) !== entry.sha256
      ) {
        throw new Error(
          'APPROVAL_SOURCE_INVALID: missing or mismatched original',
        );
      }
      originals.delete(entry.id);
    }
    if (originals.size) {
      throw new Error('APPROVAL_SOURCE_INVALID: original missing from journal');
    }
    trust = { ...trust, journal: journal.journal, releases: releases.releases };
  }
  fs.writeFileSync(out, `${JSON.stringify(trust, null, 2)}\n`, { mode: 0o600 });
  // Reuse the existing trust loader and historical anchor. Authority interval,
  // exact scope, original snapshot and pin are checked by the common gate.
  loadApprovalTrust(out);
  return {
    commit,
    journal: trust.journal.length,
    releases: trust.releases.length,
  };
};

if (require.main === module) {
  if (process.argv.length !== 4 || process.argv[2] !== '--out') {
    throw new Error(
      'Usage: node tooling/checks/approval-channel.js --out FILE',
    );
  }
  console.log(prepareApprovalTrust(path.resolve(process.argv[3])));
}

module.exports = { prepareApprovalTrust };
