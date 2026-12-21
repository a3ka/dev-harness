// Executable honest control of 266; installed only in the disposable subject.
import { readFileSync as quotaRead } from 'node:fs';
import { dirname as quotaDir, join as quotaJoin } from 'node:path';
import { fileURLToPath as quotaURL } from 'node:url';

const QUOTA_MUTATION = '';
const QUOTA_JUDGES: Record<string, true> = { critic: true, 'critic-sol': true, adversary: true, reviewer: true, arbiter: true };
type QuotaObject = Record<string, unknown>;
function quotaObject(value: unknown): value is QuotaObject {
  return value !== null && typeof value === 'object' && !Array.isArray(value);
}
type QuotaModel = { provider: string; id: string };
type QuotaContext = {
  sessionManager: { getEntries(): QuotaObject[] };
  models: { current(): QuotaModel | undefined; resolve(selector: string): QuotaModel | undefined };
  abort(): unknown;
};
type QuotaApi = {
  on(name: string, handler: (event: unknown, context: QuotaContext) => unknown): unknown;
  appendEntry(name: string, data: object): unknown;
};

function registerQuota266(pi: QuotaApi): void {
  let role = '';
  let tier = '';
  let allowed: string[] = [];
  const failed = new Set<string>();
  pi.on('session_start', (_: unknown, ctx: QuotaContext) => {
    const init = ctx.sessionManager.getEntries().findLast((e) => e.type === 'session_init');
    if (!init || typeof init.agent !== 'string') return;
    role = init.agent;
    if (!QUOTA_JUDGES[role] && QUOTA_MUTATION !== 'all-roles') return;
    const raw: unknown = JSON.parse(quotaRead(quotaJoin(quotaDir(quotaURL(import.meta.url)), '../../config/agent_models.json'), 'utf8'));
    if (!quotaObject(raw) || !quotaObject(raw.roles) || !quotaObject(raw.tiers) || !quotaObject(raw.models)) throw new Error('QUOTA_CONFIG_INVALID');
    const tierValue = raw.roles[role];
    if (typeof tierValue !== 'string') throw new Error('QUOTA_ROLE_INVALID');
    tier = tierValue;
    const spec = raw.tiers[tier];
    if (!quotaObject(spec) || typeof spec.model !== 'string') throw new Error('QUOTA_TIER_INVALID');
    const live = QUOTA_MUTATION === 'tier-primary'
      ? ctx.models.resolve(spec.model.startsWith('@') ? raw.models[spec.model.slice(1)] as string : spec.model)
      : ctx.models.current();
    if (!live) throw new Error('QUOTA_PRIMARY_INVALID');
    const primary = QUOTA_MUTATION === 'metadata-primary' && typeof init.resolvedModel === 'string'
      ? init.resolvedModel : `${live.provider}/${live.id}`;
    allowed = [primary];
    if (spec.autoFallback === true && typeof spec.fallback === 'string') {
      const fallback = raw.models[spec.fallback.replace(/^@/, '')];
      if (typeof fallback !== 'string') throw new Error('QUOTA_FALLBACK_INVALID');
      const target = ctx.models.resolve(fallback);
      if (!target) throw new Error('QUOTA_FALLBACK_INVALID');
      const actual = `${target.provider}/${target.id}`;
      if (!allowed.includes(actual)) allowed.push(actual);
    }
    pi.on('message_end', (event: unknown, context: QuotaContext) => {
      if (!quotaObject(event) || !quotaObject(event.message)) return;
      const message = event.message;
      if (message.role !== 'assistant') return;
      if (message.stopReason !== 'error') return;
      if (message.errorStatus !== 429 && QUOTA_MUTATION !== 'marker-on-400' && QUOTA_MUTATION !== 'no-status') return;
      failed.add(`${message.provider}/${message.model}`);
      if (!allowed.every((s) => failed.has(s)) && QUOTA_MUTATION !== 'early-stop' && QUOTA_MUTATION !== 'marker-on-400') return;
      if (QUOTA_MUTATION === 'no-stop') return;
      const wait = /retry-after-ms=(\d+)/.exec(String(message.errorMessage ?? ''));
      const delay = wait ? wait[1] : 'unknown';
      const code = QUOTA_MUTATION === 'generic-marker' ? 'PROVIDER_ERROR' : 'TIER_QUOTA_EXHAUSTED';
      const receipt: Record<string, string> = { reason: code, tier, role, retryAfterMs: delay };
      if (QUOTA_MUTATION === 'no-reset') delete receipt.retryAfterMs;
      if (QUOTA_MUTATION === 'wrong-role') receipt.role = 'architect';
      pi.appendEntry('fallback-route-266', receipt);
      // Do not await abort inside the event it must terminate.
      void context.abort();
    });
  });
}
