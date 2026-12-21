/* Polar: license key check (server side, organization token kept as a Worker secret)
   and webhook signature check (Standard Webhooks).
   Docs: https://polar.sh/docs/api-reference/license-keys/validate
         https://polar.sh/docs/integrate/webhooks/delivery */
import { b64u, hmac, utf8 } from './crypto.js';

const api = env => (env.POLAR_API || 'https://api.polar.sh').replace(/\/+$/, '');

/* Returns { status: 'granted', id, benefit_id, customer_id, email, name }
   or { status: 'missing' } (unknown, revoked, disabled or expired key),
   or throws when Polar cannot be reached (the caller answers "server"). */
export async function validateKey(env, key) {
  if (!env.POLAR_TOKEN || !env.POLAR_ORG_ID) throw new Error('polar not configured');
  const r = await fetch(api(env) + '/v1/license-keys/validate', {
    method: 'POST',
    headers: { 'Authorization': 'Bearer ' + env.POLAR_TOKEN, 'Content-Type': 'application/json', 'Accept': 'application/json' },
    body: JSON.stringify({ key, organization_id: env.POLAR_ORG_ID })
  });
  if (r.status === 404 || r.status === 422) return { status: 'missing' };
  if (!r.ok) throw new Error('polar ' + r.status);
  const j = await r.json();
  if (j.status !== 'granted') return { status: 'missing' };
  const c = j.customer || {};
  return { status: 'granted', id: j.id, benefit_id: j.benefit_id, customer_id: j.customer_id || c.id || null, email: c.email || null, name: c.name || null };
}

/* Standard Webhooks: signed content "<webhook-id>.<webhook-timestamp>.<raw body>", HMAC-SHA256,
   header "webhook-signature: v1,<base64> [v1,<base64> ...]".
   Polar secrets look like "whsec_...": secrets made on or after 8 Sep 2026 are used as Standard
   Webhooks secrets (base64 after the prefix); older ones use the UTF-8 bytes of the whole string.
   Both are tried. Timestamps older or newer than 5 minutes are refused. */
export async function verifyWebhook(env, req, raw) {
  const secret = String(env.POLAR_WEBHOOK_SECRET || '');
  const id = req.headers.get('webhook-id'), ts = req.headers.get('webhook-timestamp'), sigs = req.headers.get('webhook-signature');
  if (!secret || !id || !ts || !sigs) return false;
  const now = Math.floor(Date.now() / 1000);
  if (!/^\d+$/.test(ts) || Math.abs(now - Number(ts)) > 300) return false;
  const candidates = [];
  try { candidates.push(b64u.dec(secret.replace(/^whsec_/, '').replace(/\+/g, '-').replace(/\//g, '_'))); } catch {}
  candidates.push(utf8(secret));
  const msg = utf8(`${id}.${ts}.${raw}`);
  const given = sigs.split(' ').map(s => s.split(',')).filter(p => p[0] === 'v1').map(p => p[1]);
  for (const key of candidates) {
    const mac = btoa(String.fromCharCode(...await hmac(key, msg)));
    if (given.some(g => g === mac)) return true;
  }
  return false;
}
