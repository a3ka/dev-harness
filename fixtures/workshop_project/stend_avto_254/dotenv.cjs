'use strict';
// Deliberately noncanonical Compose reader, used only by legacy-parser stubs.
const {readFileSync} = require('node:fs');
const {parseEnv} = require('node:util');
process.stdout.write(JSON.stringify(parseEnv(readFileSync(0, 'utf8'))));
