'use strict';
// 257: точка входа стенда STEND-CHAT для сервиса api кандидата.
//
// Политика допуска хода и политика жизненного цикла — параметры start()
// продукта, а не ENV (R-1036: run() зовёт start() без аргументов, поэтому
// приём хода закрыт у ЛЮБОГО агента). Обёртка живёт вне репо бэка: она
// повторяет run() (start() → ConfigError/probs → SIGTERM/SIGINT → stop()) и
// читает политику из файла стенда.
//
// Значения политики в журнал и stdout не пишутся: наружу уходят только
// имена ошибок. Политика допуска для режима STAND_TEAM требует признаков
// актора стенда (isSyntheticSubject/isSyntheticStand) и party субъекта в
// roster.subjectIds — это данные стенда (продукт не правится).
const fs = require('node:fs');
const main = require('/app/server/main.js');
const errors = require('/app/server/lib/errors.js');

const POLICY_FILE = process.env.STAND_POLICY_FILE || '/stand/policy.json';

const loadPolicy = () => {
  const raw = JSON.parse(fs.readFileSync(POLICY_FILE, 'utf8'));
  const config = { ...raw.admission };
  const roster = raw.roster || {};
  return {
    conversationAdmissionPolicy: {
      config,
      resolveRoster: async () => ({ ...roster, subjectIds: [...(roster.subjectIds || [])] }),
    },
    runLifecyclePolicy: raw.runLifecycle || null,
  };
};

const run = async () => {
  let instance;
  try {
    instance = await main.start(loadPolicy());
  } catch (error) {
    const reason = errors.ConfigError && error instanceof errors.ConfigError
      ? error.problems.join('; ')
      : error.name;
    process.stderr.write('stand startup failed: ' + reason + '\n');
    process.exit(1);
  }
  let stopping = false;
  const shutdown = async (signal) => {
    if (stopping) return;
    stopping = true;
    const result = await main.stop(instance, signal);
    process.exit(result && result.ok ? 0 : 1);
  };
  process.on('SIGTERM', () => shutdown('SIGTERM'));
  process.on('SIGINT', () => shutdown('SIGINT'));
};

run();
