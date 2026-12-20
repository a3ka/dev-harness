'use strict';
// 261 STEND-RENEWAL — станционная обвязка: bootstrap роли продления и
// загрузчик штатной команды API.
//
// Два режима:
//   bootstrap — создаёт (идемпотентно) узкую LOGIN-роль продления и
//     проверяет её профиль и членство; чужие права НЕ чинит (И1);
//   api -- node ORIGINAL_SCRIPT [ARGS] — читает приватный секрет внутри
//     контейнера и заменяет себя исходной командой с четырьмя
//     SERVICE_* переменными; MIGRATION_DATABASE_URL в API не переносится,
//     исходная команда 257 (stand-entry) сохраняется (И2/И4).
//
// Секрет читается файлом (0600) внутри контейнера: URL и пароли не попадают
// ни в argv, ни в docker inspect, ни в SQL (только SCRAM-SHA-256 verifier),
// ни в вывод. Наружу — ровно одна строка закрытого алфавита RENEWAL:;
// stderr пуст, текст исключений наружу не перепечатывается (И3).
const fs = require('node:fs');
const crypto = require('node:crypto');
const ROLE = 'brokeros_service_renewal';
const SECRET = '/run/secrets/stend-renewal.json';
const FLAGS = 'rolcanlogin, rolsuper, rolcreatedb, rolcreaterole, rolreplication, rolbypassrls, rolinherit';
// Канон: renewal.schema.json $defs.urlShape.pattern — побайтовая копия.
// Сырая строка сверяется с ним ДО разбора URL: нормализация библиотеки
// (регистр host, порт, пробелы) скрыла бы неконформное написание.
const URL_PATTERN = "^postgres(?:ql)?://(?:[A-Za-z0-9._~!$&'()*+,;=-]|%[0-9A-Fa-f]{2})+:(?:[A-Za-z0-9._~!$&'()*+,;=:-]|%[0-9A-Fa-f]{2})+@pg(?::5432)?/[a-z][a-z0-9_]*(?![\\s\\S])";
const URL_SHAPE = new RegExp(URL_PATTERN);
const LOGIN_SHAPE = /^[a-z][a-z0-9_]{0,62}$/;
const PASSWORD_SHAPE = /^[\x21-\x7e]{32,128}$/;
const PRINCIPAL_SHAPE = /^[0-9a-f]{8}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{4}-[0-9a-f]{12}$/i;
const COMMAND_SHAPE = /^[A-Za-z0-9_.:-]{1,128}$/;

function load() {
  try {
    const value = JSON.parse(fs.readFileSync(SECRET, 'utf8'));
    if (Object.keys(value).sort().join(',') !== 'authorizerUrl,commandId,principalId,renewalUrl') throw Error('SECRET_FORMAT');
    const urls = ['renewalUrl', 'authorizerUrl'].map((key) => {
      const raw = value[key];
      if (typeof raw !== 'string' || !URL_SHAPE.test(raw)) throw Error('SECRET_FORMAT');
      const u = new URL(raw);
      if (!LOGIN_SHAPE.test(decodeURIComponent(u.username))) throw Error('SECRET_FORMAT');
      decodeURIComponent(u.password);
      return u;
    });
    if (!PASSWORD_SHAPE.test(decodeURIComponent(urls[0].password))) throw Error('SECRET_FORMAT');
    if (decodeURIComponent(urls[0].username) === decodeURIComponent(urls[1].username) ||
        urls[0].pathname !== urls[1].pathname ||
        !PRINCIPAL_SHAPE.test(value.principalId) || !COMMAND_SHAPE.test(value.commandId)) throw Error('SECRET_FORMAT');
    return value;
  } catch (error) {
    // Грамматика URL и декодирование — вход, а не отказ базы или рантайма.
    if (['URIError', 'TypeError', 'SyntaxError'].includes(error.name)) throw Error('SECRET_FORMAT');
    throw error;
  }
}

// SCRAM-SHA-256 verifier по стандарту PostgreSQL: открытый пароль в SQL
// не передаётся и станцией не печатается (И2).
function verifier(password) {
  const salt = crypto.randomBytes(16);
  const salted = crypto.pbkdf2Sync(password, salt, 4096, 32, 'sha256');
  const client = crypto.createHmac('sha256', salted).update('Client Key').digest();
  const stored = crypto.createHash('sha256').update(client).digest('base64');
  const server = crypto.createHmac('sha256', salted).update('Server Key').digest('base64');
  return `SCRAM-SHA-256$4096:${salt.toString('base64')}$${stored}:${server}`;
}

async function bootstrap() {
  const secret = load();
  const u = new URL(secret.renewalUrl);
  const name = decodeURIComponent(u.username);
  const password = decodeURIComponent(u.password);
  const { Client } = require('/app/node_modules/pg');
  const admin = new Client({ connectionString: process.env.MIGRATION_DATABASE_URL });
  await admin.connect();
  try {
    await admin.query('BEGIN');
    const exists = await admin.query('SELECT rolname FROM pg_catalog.pg_roles WHERE rolname=$1', [name]);
    if (!exists.rows.length) {
      await admin.query(`CREATE ROLE "${name}" LOGIN NOSUPERUSER NOCREATEDB NOCREATEROLE NOREPLICATION NOBYPASSRLS NOINHERIT PASSWORD '${verifier(password)}'`);
      await admin.query(`GRANT ${ROLE} TO "${name}" WITH ADMIN FALSE, INHERIT FALSE, SET TRUE`);
    }
    const profile = (await admin.query(`SELECT ${FLAGS} FROM pg_catalog.pg_roles WHERE rolname=$1`, [name])).rows[0];
    const members = (await admin.query('SELECT p.rolname, m.admin_option, m.inherit_option, m.set_option FROM pg_catalog.pg_auth_members m JOIN pg_catalog.pg_roles r ON r.oid=m.member JOIN pg_catalog.pg_roles p ON p.oid=m.roleid WHERE r.rolname=$1', [name])).rows;
    // Профиль и членство — строго: ровно одно членство с точным именем
    // роли, без ADMIN/INHERIT, с SET. Чужая роль даёт ROLE_NOT_MINIMAL
    // без «починки» её прав (И1).
    if (!profile || !profile.rolcanlogin || profile.rolsuper || profile.rolcreatedb || profile.rolcreaterole ||
        profile.rolreplication || profile.rolbypassrls || profile.rolinherit || members.length !== 1 ||
        members[0].rolname !== ROLE || members[0].admin_option || members[0].inherit_option ||
        !members[0].set_option) throw Error('ROLE_NOT_MINIMAL');
    await admin.query('COMMIT');
    // Роль годна: ею можно войти в базу продления.
    const runtime = new Client({ connectionString: secret.renewalUrl });
    try { await runtime.connect(); } finally { await runtime.end(); }
  } catch (error) {
    await admin.query('ROLLBACK').catch(() => undefined);
    throw error;
  } finally {
    await admin.end();
  }
}

function start(argv) {
  const secret = load();
  if (argv[0] !== 'node' || argv.length < 2) throw Error('CONFIG_FORMAT');
  const env = { ...process.env,
    SERVICE_RENEWAL_DATABASE_URL: secret.renewalUrl,
    SERVICE_AUTHORIZER_DATABASE_URL: secret.authorizerUrl,
    SERVICE_LIFECYCLE_PRINCIPAL_ID: secret.principalId,
    SERVICE_LIFECYCLE_COMMAND_ID: secret.commandId };
  delete env.MIGRATION_DATABASE_URL;
  process.execve(process.execPath, [process.execPath, ...argv.slice(1)], env);
}

async function main(argv = process.argv.slice(2)) {
  try {
    if (argv[0] === 'bootstrap') {
      await bootstrap();
      process.stdout.write('RENEWAL: BOOTSTRAPPED\n');
    } else if (argv[0] === 'api' && argv[1] === '--') {
      start(argv.slice(2));
    } else throw Error('CONFIG_FORMAT');
    return 0;
  } catch (error) {
    const reason = ['ROLE_NOT_MINIMAL', 'SECRET_FORMAT', 'CONFIG_FORMAT'].includes(error.message)
      ? error.message : 'RUNTIME_FAILED';
    process.stdout.write('RENEWAL: ' + reason + '\n');
    return 1;
  }
}

module.exports = { main, load, bootstrap, start, URL_PATTERN };
if (require.main === module) main().then((rc) => { process.exitCode = rc; });
