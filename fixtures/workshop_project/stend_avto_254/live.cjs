#!/usr/bin/env node
'use strict';
// Operator-only candidate acceptance; never a fixture/wire substitute.
const fs = require('node:fs');
const path = require('node:path');
const { createRequire } = require('node:module');
const crypto = require('node:crypto');

async function main() {
  let browser;
  try {
    const c = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
    if (c.candidate !== true || !/^[0-9a-f]{40}$/.test(c.back) || !/^[0-9a-f]{40}$/.test(c.mob) || !c.mobileRoot || !c.chromium || !c.secretFile || !c.evidenceDir) {
      console.log('UNMEASURABLE: NEEDS_ENV');
      return 2;
    }
    const preview = new URL(c.previewUrl);
    const api = new URL(c.apiUrl);
    // Legacy owner endpoint is not a candidate. No default live address exists.
    if (api.port === '18080' || !['http:', 'https:'].includes(api.protocol) || !['http:', 'https:'].includes(preview.protocol)) {
      console.log('RED: NOT_CANDIDATE');
      return 1;
    }
    const requireMobile = createRequire(path.join(c.mobileRoot, 'package.json'));
    const puppeteer = requireMobile('puppeteer-core');
    const password = fs.readFileSync(c.secretFile, 'utf8').trimEnd();
    if (!password || !c.email || !fs.existsSync(c.chromium)) {
      console.log('UNMEASURABLE: NEEDS_ENV');
      return 2;
    }
    browser = await puppeteer.launch({ executablePath: c.chromium, headless: true, args: ['--disable-dev-shm-usage'] });
    const versionResponse = await fetch(new URL('/__stend/version.json', preview), {signal: AbortSignal.timeout(10000)});
    const version = await versionResponse.json();
    if (version.back !== c.back || version.mob !== c.mob) throw new Error('CANDIDATE_SHA_MISMATCH');
    fs.mkdirSync(c.evidenceDir, {recursive: true, mode: 0o700});
    const observations = [];
    async function enter(value, expectedHome, label) {
      const context = await browser.createBrowserContext();
      try {
        const page = await context.newPage();
        let login = false;
        let session = false;
        page.on('response', response => {
          const url = new URL(response.url());
          if (url.origin !== api.origin) return;
          if (url.pathname === '/api/auth/sign-in/email' && response.request().method() === 'POST' && response.status() === 200) login = true;
          if (url.pathname === '/v1/session' && response.status() === 200) session = true;
        });
        await page.goto(preview.href, {waitUntil:'networkidle0', timeout:30000});
        const selector = id => `[data-testid="${id}"]`;
        const click = async id => { await page.waitForSelector(selector(id), {visible:true, timeout:15000}); await page.click(selector(id)); };
        await click('f0-a01-continue');
        await click('f0-a02-password');
        const fill = async (id, value) => {
          await page.waitForSelector(selector(id), {visible:true, timeout:15000});
          const host = await page.$(selector(id));
          const nested = await host.$('input');
          const input = nested || host;
          await input.click();
          await input.type(value);
        };
        await fill('f0-a05-email', c.email);
        await fill('f0-a05-password-field', value);
        await click('f0-a05-sign-in');
        if (expectedHome) {
          await page.waitForSelector(selector('f0-w01'), {visible:true, timeout:20000});
          if (!login || !session) throw new Error('CANDIDATE_HTTP_NOT_OBSERVED');
        } else {
          await page.waitForSelector(selector('f0-a05-step-rejected'), {visible:true, timeout:15000});
          if (await page.$(selector('f0-w01'))) throw new Error('BAD_PASSWORD_HOME');
        }
        await page.screenshot({path:path.join(c.evidenceDir, label + '.png'), fullPage:true});
        observations.push({label, login, session, home:expectedHome});
      } finally { await context.close(); }
    }
    const anonymous = await browser.createBrowserContext();
    try {
      const page = await anonymous.newPage();
      await page.goto(preview.href, {waitUntil:'networkidle0', timeout:30000});
      await page.waitForSelector('[data-testid="f0-a01-continue"]', {visible:true, timeout:15000});
      if (await page.$('[data-testid="f0-w01"]')) throw new Error('ANONYMOUS_HOME');
      observations.push({label:'anonymous', home:false});
    } finally { await anonymous.close(); }
    await enter(crypto.randomBytes(24).toString('hex'), false, 'wrong-password');
    await enter(password, true, 'login-home');
    fs.writeFileSync(path.join(c.evidenceDir, 'measurement.json'), JSON.stringify({version:1, back:c.back, mob:c.mob, previewUrl:c.previewUrl, apiUrl:c.apiUrl, at:new Date().toISOString(), observations, rc:0}) + '\n', {mode:0o600});
    console.log('MEASURED: LOGIN_HOME');
    return 0;
  } catch (error) {
    if (error.code === 'MODULE_NOT_FOUND' || error.code === 'ENOENT') {
      console.log('UNMEASURABLE: NEEDS_ENV');
      return 2;
    }
    // Closed public line: never expose arbitrary exception/URL/credentials.
    console.log('RED: LOGIN_HOME_FAILED');
    return 1;
  } finally { if (browser) await browser.close(); }
}
main().then(rc => { process.exitCode = rc; });
