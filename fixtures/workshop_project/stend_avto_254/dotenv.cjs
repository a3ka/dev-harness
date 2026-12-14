'use strict';
// Node's standard dotenv parser; fixture inputs exclude interpolation/escapes.
const {readFileSync} = require('node:fs');
const {parseEnv} = require('node:util');
process.stdout.write(JSON.stringify(parseEnv(readFileSync(0, 'utf8'))));
