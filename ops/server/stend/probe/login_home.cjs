#!/usr/bin/env node
'use strict';
// 254 STEND-AVTO — браузерное доказательство входа и главной (контракт 254, И4).
//
// Вход настоящий: браузер против кандидата (web-export выбранного мобильного
// SHA), реальный кандидатный API, тестовый аккаунт из приватного ENV.
// A01→A02→A05: неверный пароль главную не открывает, верный даёт backend
// session и видимый f0-w01; свежий анонимный браузер главную не получает.
// Storage очищен между контролями (свой browser context на контроль).
// Пароль читается из приватного secretFile и в argv не попадает.
//
// Использование: node login_home.cjs <дескриптор.json>
// Дескриптор: mode (refusal|login), previewUrl, apiUrl, back, mob, email,
// secretFile, chromium, mobileRoot, evidenceDir.
// Коды: 0 — измерено; 1 — RED (излом входа/главной); 2 — NEEDS_ENV (среды нет).
const fs = require('node:fs');
const path = require('node:path');
const crypto = require('node:crypto');
const { createRequire } = require('node:module');

function needsEnv(reason) {
  console.log('UNMEASURABLE: NEEDS_ENV');
  console.error(reason);
  return 2;
}

function red(reason) {
  // Закрытая строка: содержимое исключения/URL/пароля наружу не уходит.
  console.log('RED: LOGIN_HOME_FAILED');
  console.error(reason);
  return 1;
}

async function main() {
  let browser;
  try {
    const descriptor = JSON.parse(fs.readFileSync(process.argv[2], 'utf8'));
    const required = ['mode', 'previewUrl', 'apiUrl', 'back', 'mob', 'email',
      'secretFile', 'chromium', 'mobileRoot', 'evidenceDir'];
    if (!required.every(name => typeof descriptor[name] === 'string' && descriptor[name])) {
      return needsEnv('дескриптор неполон');
    }
    if (!['refusal', 'login'].includes(descriptor.mode)) return needsEnv('неизвестный режим');
    if (!/^[0-9a-f]{40}$/.test(descriptor.back) || !/^[0-9a-f]{40}$/.test(descriptor.mob)) {
      return needsEnv('не пара SHA');
    }
    if (!fs.existsSync(descriptor.chromium)) return needsEnv('нет Chromium');
    if (!fs.existsSync(path.join(descriptor.mobileRoot, 'package.json'))) {
      return needsEnv('нет mobileRoot');
    }
    const password = fs.readFileSync(descriptor.secretFile, 'utf8').trimEnd();
    if (!password) return needsEnv('нет пароля в secretFile');
    const requireMobile = createRequire(path.join(descriptor.mobileRoot, 'package.json'));
    const puppeteer = requireMobile('puppeteer-core');
    const preview = new URL(descriptor.previewUrl);
    const api = new URL(descriptor.apiUrl);
    if (!['http:', 'https:'].includes(preview.protocol) || !['http:', 'https:'].includes(api.protocol)) {
      return needsEnv('не http(s)-адреса');
    }
    // И11: кандидат наблюдается на origin порта API и на origin превью
    // (API публикуется через Caddy кандидата — same-origin); чужой origin
    // ответом кандидата не считается.
    const origins = new Set([api.origin, preview.origin]);
    browser = await puppeteer.launch({
      executablePath: descriptor.chromium,
      headless: true,
      args: ['--disable-dev-shm-usage'],
    });
    const versionResponse = await fetch(new URL('/__stend/version.json', preview),
      { signal: AbortSignal.timeout(10000) });
    const version = await versionResponse.json();
    if (version.back !== descriptor.back || version.mob !== descriptor.mob) {
      return red('версия кандидата не совпала с парой');
    }
    fs.mkdirSync(descriptor.evidenceDir, { recursive: true, mode: 0o700 });
    const observations = [];
    const selector = id => `[data-testid="${id}"]`;

    async function fill(page, id, value) {
      await page.waitForSelector(selector(id), { visible: true, timeout: 15000 });
      const host = await page.$(selector(id));
      const nested = await host.$('input');
      const input = nested || host;
      await input.click();
      await input.type(value);
    }

    async function signIn(value, expectedHome, label) {
      const context = await browser.createBrowserContext();
      try {
        const page = await context.newPage();
        let login = false;
        let session = false;
        page.on('response', response => {
          const url = new URL(response.url());
          if (!origins.has(url.origin)) return;
          if (url.pathname === '/api/auth/sign-in/email'
              && response.request().method() === 'POST' && response.status() === 200) login = true;
          if (url.pathname === '/v1/session' && response.status() === 200) session = true;
        });
        await page.goto(preview.href, { waitUntil: 'networkidle0', timeout: 30000 });
        await page.waitForSelector(selector('f0-a01-continue'), { visible: true, timeout: 15000 });
        await page.click(selector('f0-a01-continue'));
        await page.waitForSelector(selector('f0-a02-password'), { visible: true, timeout: 15000 });
        await page.click(selector('f0-a02-password'));
        await fill(page, 'f0-a05-email', descriptor.email);
        await fill(page, 'f0-a05-password-field', value);
        await page.click(selector('f0-a05-sign-in'));
        if (expectedHome) {
          await page.waitForSelector(selector('f0-w01'), { visible: true, timeout: 20000 });
          if (!login || !session) return red('кандидатный API не наблюдался');
        } else {
          await page.waitForSelector(selector('f0-a05-step-rejected'), { visible: true, timeout: 15000 });
          if (await page.$(selector('f0-w01'))) return red('неверный пароль открыл главную');
        }
        await page.screenshot({
          path: path.join(descriptor.evidenceDir, label + '.png'), fullPage: true,
        });
        observations.push({ label, login, session, home: expectedHome });
        return 0;
      } finally {
        await context.close();
      }
    }

    if (descriptor.mode === 'refusal') {
      const anonymous = await browser.createBrowserContext();
      try {
        const page = await anonymous.newPage();
        await page.goto(preview.href, { waitUntil: 'networkidle0', timeout: 30000 });
        await page.waitForSelector(selector('f0-a01-continue'), { visible: true, timeout: 15000 });
        if (await page.$(selector('f0-w01'))) return red('анонимный браузер увидел главную');
        await page.screenshot({
          path: path.join(descriptor.evidenceDir, 'anonymous.png'), fullPage: true,
        });
        observations.push({ label: 'anonymous', home: false });
      } finally {
        await anonymous.close();
      }
      const refused = await signIn(crypto.randomBytes(24).toString('hex'), false, 'wrong-password');
      if (refused !== 0) return refused;
      console.log('MEASURED: REFUSAL');
      writeMeasurement(descriptor, observations);
      return 0;
    }

    const entered = await signIn(password, true, 'login-home');
    if (entered !== 0) return entered;
    console.log('MEASURED: LOGIN_HOME');
    writeMeasurement(descriptor, observations);
    return 0;
  } catch (error) {
    if (error.code === 'MODULE_NOT_FOUND' || error.code === 'ENOENT') {
      return needsEnv('нет puppeteer-core/Chromium: ' + error.code);
    }
    return red(String(error && error.message ? error.message : error));
  } finally {
    if (browser) await browser.close();
  }
}

function writeMeasurement(descriptor, observations) {
  const record = {
    version: 1,
    mode: descriptor.mode,
    back: descriptor.back,
    mob: descriptor.mob,
    previewUrl: descriptor.previewUrl,
    apiUrl: descriptor.apiUrl,
    at: new Date().toISOString(),
    observations,
    rc: 0,
  };
  fs.writeFileSync(path.join(descriptor.evidenceDir, 'measurement.json'),
    JSON.stringify(record) + '\n', { mode: 0o600 });
}

main().then(rc => { process.exitCode = rc; });
