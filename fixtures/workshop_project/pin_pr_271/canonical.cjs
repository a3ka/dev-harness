'use strict';
// Canon of tooling/integration/verify-pin.js, published architecture 87c53b7c:
// recursively sorted object keys, preserved arrays, native JSON.stringify.
const fs = require('node:fs');
const crypto = require('node:crypto');
const canonicalize = value => {
  if (Array.isArray(value)) return value.map(canonicalize);
  if (!value || typeof value !== 'object') return value;
  return Object.fromEntries(Object.keys(value).sort().map(key => [key, canonicalize(value[key])]));
};
const bytes = JSON.stringify(canonicalize(JSON.parse(fs.readFileSync(0, 'utf8'))));
process.stdout.write(process.argv.includes('--bytes') ? bytes :
  crypto.createHash('sha256').update(bytes).digest('hex') + '\n');
